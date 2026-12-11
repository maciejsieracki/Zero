#!/usr/bin/env python3
"""Pomiary montazu sceny 7 v6 (0 USD): obraz=audio, kolejnosc/nakladanie kwestii P2-001..018, LUFS mowy (ECHO-199), TP, przestery,
luki ciszy, szwy/ciecia (roznica klatek). Uzycie: python3 -I pomiar_montazu_sc7_v6.py [plik.mp4] -> pomiar_montazu_sc7_v6.json"""
import json, os, re, subprocess, sys, cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); SR, FPS = 48000, 24
VID = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, 'E01_SCENA07_v6_zastepcze_UJ8-09.mp4')
OS = json.load(open(os.path.join(H, '../../audio_scen/E01/E01_SCENA07_os_v6.json'), encoding='utf-8'))
TAB = {t['id']: t for t in json.load(open(os.path.join(H, 'offsety_kwestii_v6.json'), encoding='utf-8'))['offsety']}
STEM = os.path.join(H, 'E01_SCENA07_stem_mowa_v6_offsety.flac')
run = lambda c: subprocess.run(c, capture_output=True, text=True)
R = {}
# 1) obraz = audio
def pr(sel, ent):
    return run(['ffprobe', '-v', 'error', '-select_streams', sel, '-show_entries', ent, '-of', 'csv=p=0', VID]).stdout.split()
nfr = int(run(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v:0', '-show_entries', 'stream=nb_read_frames', '-of', 'csv=p=0', VID]).stdout)
dv, da = float(pr('v:0', 'stream=duration')[0]), float(pr('a:0', 'stream=duration')[0])
R['dlugosc'] = dict(klatek=nfr, obraz_s=dv, audio_s=da, os_s=OS['dlugosc_s'], roznica_obraz_audio_s=round(dv - da, 4), roznica_klatek_os=nfr - round(OS['dlugosc_s'] * FPS))
# 2) kolejnosc i nakladanie (mowa_od/do z osi + offsety); kontrola w stemie: poczatek mowy kwestii w sygnale
x = np.frombuffer(run_b := subprocess.run(['ffmpeg', '-v', 'error', '-i', STEM, '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-'], capture_output=True).stdout, '<f4')
def poczatek_w_stemie(t0, t1):
    n = SR // 100; a = int(t0 * SR)
    for i in range(a, int(t1 * SR) - n, n):
        if 20 * np.log10(np.sqrt((x[i:i + n] ** 2).mean()) + 1e-9) > -45: return i / SR
kw = sorted(OS['kwestie'], key=lambda k: k['id']); tab = []; prev_end = -9
for k in kw:
    off = TAB.get(k['id'], {}).get('offset_s', 0.0); od, do = k['mowa_od_s'] + off, k['mowa_do_s'] + TAB.get(k['id'], {}).get('offset_B_s', off)
    u = [u for u in OS['ujecia'] if u['ujecie'] == k['ujecie']][0]
    zm = poczatek_w_stemie(od - 0.3, od + 0.6)
    tab.append(dict(id=k['id'], ujecie=k['ujecie'], offset_s=off, od_s=round(od, 3), do_s=round(do, 3), przerwa_od_poprzedniej_s=round(od - prev_end, 3) if prev_end > 0 else None,
                    w_ujeciu=bool(od >= u['start_s'] - 1e-3 and do <= u['koniec_s'] + 0.1), poczatek_w_stemie_s=None if zm is None else round(zm, 3)))
    prev_end = do
R['kwestie'] = tab
R['kolejnosc_P2_001_018'] = [t['id'] for t in tab] == [f'E01-P2-{i:03d}' for i in range(1, 19)] and all(tab[i]['od_s'] > tab[i - 1]['do_s'] for i in range(1, 18))
# 3) poziomy
def ebur(p, af=''):
    r = run(['ffmpeg', '-nostats', '-i', p, '-af', (af + ',' if af else '') + 'ebur128=peak=true', '-f', 'null', '-']).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1]), float(re.findall(r'Peak:\s+(-?[\d.inf]+) dBFS', r)[-1])
okna = '+'.join(f"between(t,{t['od_s']},{t['do_s']})" for t in tab)
im, _ = ebur(STEM, f"aselect='{okna}',asetpts=N/SR/TB")
iv, tpv = ebur(VID)
# poziomy kazdej kwestii osobno (stem mono +3,01 dB = odpowiednik stereo)
pk = {}
for t in tab:
    pk[t['id']] = round(ebur(STEM, f"atrim={t['od_s']}:{t['do_s']},asetpts=N/SR/TB")[0] + 3.01, 1)
a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', VID, '-vn', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-'], capture_output=True).stdout, '<f4')
sd = run(['ffmpeg', '-nostats', '-i', VID, '-vn', '-af', 'silencedetect=n=-60dB:d=0.1', '-f', 'null', '-']).stderr
vd = run(['ffmpeg', '-nostats', '-i', VID, '-vn', '-af', 'volumedetect', '-f', 'null', '-']).stderr
R['poziomy'] = dict(mowa_w_oknach_LUFS=round(im + 3.01, 2), cel_LUFS=-20.5, tolerancja=1.0, kwestie_LUFS=pk, calosc_LUFS=iv, TP_dBFS=tpv,
                    probki_ge_0_999=int((np.abs(a) >= 0.999).sum()), maks_probka=round(float(np.abs(a).max()), 4),
                    cisza_ponizej_minus60dB=re.findall(r'silence_(?:start|duration): ([\d.]+)', sd), volumedetect=re.findall(r'(mean_volume|max_volume): (-?[\d.]+) dB', vd))
# 4) szwy i ciecia: roznica kolejnych klatek (szarosc, 854x480)
cap = cv2.VideoCapture(VID); prev = None; d = []
while True:
    ok, f = cap.read()
    if not ok: break
    g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).astype(np.float32)
    d.append(0.0 if prev is None else float(np.abs(g - prev).mean())); prev = g
d = np.array(d); szwy = [u['in_klatka'] and 0 or 0 for u in []]
poz = []; t = 0
for u in OS['ujecia']:
    poz.append((round(t), u['ujecie'])); t += u['out_klatka'] - u['in_klatka']
sz = [dict(klatka=k, ujecie=n, roznica=round(float(d[k]), 1)) for k, n in poz[1:]]
szs = {s['klatka'] for s in sz}
inne = [dict(klatka=int(i), t_s=round(i / FPS, 3), roznica=round(float(d[i]), 1)) for i in np.where(d > 12)[0] if int(i) not in szs]
diss = [round(float(v), 1) for v in d[int(round(28.9167 * FPS)) - 8:int(round(28.9167 * FPS)) + 3]]
R['szwy'] = dict(liczba_szwow=len(sz), szwy=sz, twarde_ciecia_roznica_gt_12=sum(1 for s in sz if s['roznica'] > 12),
                 skoki_poza_szwami_gt_12=inne, dissolve_UJ8_04_do_05_06_roznice_klatek=diss, maks_roznica_poza_szwami=round(float(max(v for i, v in enumerate(d) if i not in szs)), 1))
json.dump(R, open(os.path.join(H, 'pomiar_montazu_sc7_v6.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in R.items() if k not in ('szwy', 'kwestie')}, ensure_ascii=False, indent=1))
for t in tab: print(t)
print({k: v for k, v in R['szwy'].items() if k != 'szwy'}); print([ (s['klatka'], s['ujecie'], s['roznica']) for s in sz])
