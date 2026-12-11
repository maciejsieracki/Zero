#!/usr/bin/env python3
"""Pomiar filmu sceny 8 v4 (0 USD): jak pomiar v3 (dlugosci, ebur128, przestery, luki, kolejnosc kwestii, synchronizacja ust 001-005, 007, 008 na klatkach filmu),
plus: (a) linia 006 z wstawkami: zgodnosc ust Marty z mowa TYLKO w klatkach, w ktorych Marta jest widoczna (mapa_klatek_sc8_v4.json), z tolerancja 0,2 s,
porownanie z v3 (cala 006 widoczna); okna otwartych ust = odczyt z arkusza ust klipu UJ9-10_r3 (krok 0,125 s, dokladnosc ok. +-0,1 s; proxy pikseli
zawodzi przy ruchu glowy); (b) poczatek i koniec dzwieku (RMS co 0,25 s, najnizszy poziom ramek 0,25 s w ostatnich 2 s i pierwszych 1 s); (c) rytm: dlugosc
bezkwestiowego odcinka miedzy kwestiami 002 i 003 oraz czas zbliżeń Marty z telefonem (UJ9-05, 06, 07). Zapis: pomiar_sc8_v4.json.
Uzycie: python3 -I media/E01_sc8/montaz/pomiar_sc8_v4.py [FILM.mp4]"""
import json, os, re, subprocess, sys, tempfile
import numpy as np
from PIL import Image
ROOT = subprocess.run(['git', 'rev-parse', '--show-toplevel'], capture_output=True, text=True,
                      cwd=os.path.dirname(os.path.abspath(__file__))).stdout.strip()
os.chdir(ROOT)
sys.path.insert(0, 'media/audio_scen/E01')
import wspolne_audio as W  # noqa: E402
FILM = sys.argv[1] if len(sys.argv) > 1 else 'media/E01_sc8/montaz/E01_SCENA08_v4_z_dzwiekiem.mp4'
OS = json.load(open('media/audio_scen/E01/E01_SCENA08_os_v7.json', encoding='utf-8'))
SR, FPS = 48000, 24
run = lambda c: subprocess.run(c, capture_output=True, text=True)
R = {}
# 1) dlugosci
pr = json.loads(run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type,duration,width,height,r_frame_rate,nb_frames,sample_rate,channels',
                     '-show_entries', 'format=duration,size', '-of', 'json', FILM]).stdout)
v = [s for s in pr['streams'] if s['codec_type'] == 'video'][0]; a = [s for s in pr['streams'] if s['codec_type'] == 'audio'][0]
R['dlugosci'] = dict(obraz_s=float(v['duration']), audio_s=float(a['duration']), klatek=int(v['nb_frames']), kontener_s=float(pr['format']['duration']),
                     roznica_ms=round((float(v['duration']) - float(a['duration'])) * 1000, 1), rozmiar_MB=round(int(pr['format']['size']) / 1048576, 2),
                     wideo=f"{v['width']}x{v['height']} {v['r_frame_rate']}", audio=f"{a['sample_rate']} Hz, {a['channels']} kan.")
# 2) audio filmu
x = W.load(FILM, mono=False)      # [n,2]
mono = x.mean(1)
o = run(['ffmpeg', '-hide_banner', '-nostats', '-i', FILM, '-af', 'ebur128=peak=true', '-f', 'null', '-']).stderr
R['ebur128'] = dict(I_LUFS=float(re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1]), LRA=float(re.findall(r'LRA:\s+(-?[\d.]+) LU', o)[-1]),
                    TP_dBTP=float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', o)[-1]))
R['przestery'] = dict(probki_ge_0_999=int((np.abs(x) >= 0.999).sum()), szczyt_probki_dBFS=round(float(20 * np.log10(np.abs(x).max())), 2))
# lag film vs miks (kontrola synchronizacji audio=obraz): korelacja na obwiedni 10 ms
mix = W.load(OS['pliki']['mix'])
n = min(len(mix), len(mono)); e1 = W.frames_db(mix[:n]); e2 = W.frames_db(mono[:n])
lags = range(-10, 11); cc = [float(np.corrcoef(e1[max(0, l):len(e1) + min(0, l)], e2[max(0, -l):len(e2) - max(0, l)])[0, 1]) for l in lags]
R['lag_film_vs_miks_ms'] = int(list(lags)[int(np.argmax(cc))] * 10)
# 3) mowa: LUFS na oknach mowy (sciezka mowy i dzwiek filmu), kolejnosc kwestii
stem = W.load(OS['pliki']['stemy']['mowa'])
tmp = tempfile.mkdtemp()
def lufs_okna(sig, okna, stereo_corr):
    af = 'aselect=' + "'" + '+'.join(f'between(t,{a_},{b_})' for a_, b_ in okna) + "',asetpts=N/SR/TB"
    p = os.path.join(tmp, 's.wav'); W.write_wav(p, sig, codec='pcm_f32le')
    r = run(['ffmpeg', '-nostats', '-i', p, '-af', af + ',ebur128=peak=true', '-f', 'null', '-']).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1]) + stereo_corr
okna = [(k['mowa_od_s'], k['mowa_do_s']) for k in OS['kwestie']]
R['mowa_lufs'] = dict(sciezka_mowy_stereo_rownowaznik=round(lufs_okna(stem, okna, 3.01), 2), dzwiek_filmu_na_oknach_mowy=round(lufs_okna(mono, okna, 0.0) if False else lufs_okna(x.mean(1), okna, 0.0), 2),
                      cel='-20,5 +-1 (ECHO-199); kwestie z korekta -1,5 dB (cicho): 003, 008')
# film stereo: mono=L=R => ebur na dwoch kanalach; liczymy na stereo
p = os.path.join(tmp, 'st.wav'); W.write_wav(p, x, codec='pcm_f32le')
af = 'aselect=' + "'" + '+'.join(f'between(t,{a_},{b_})' for a_, b_ in okna) + "',asetpts=N/SR/TB"
rr = run(['ffmpeg', '-nostats', '-i', p, '-af', af + ',ebur128=peak=true', '-f', 'null', '-']).stderr
R['mowa_lufs']['dzwiek_filmu_na_oknach_mowy'] = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', rr)[-1])
kw = []
for k in OS['kwestie']:
    a0, b0 = k['mowa_od_s'], k['mowa_do_s']
    seg = (np.stack([stem, stem], 1))[int(a0 * SR):int(b0 * SR)]
    pp = os.path.join(tmp, 'k.wav'); W.write_wav(pp, np.concatenate([np.zeros((SR // 2, 2), np.float32), seg, np.zeros((SR // 2, 2), np.float32)]), codec='pcm_f32le')
    ro = run(['ffmpeg', '-nostats', '-i', pp, '-af', 'ebur128=peak=true', '-f', 'null', '-']).stderr
    kw.append(dict(id=k['id'], I_LUFS_stereo=float(re.findall(r'I:\s+(-?[\d.]+) LUFS', ro)[-1]), TP_dBTP=float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', ro)[-1])))
R['kwestie_poziomy'] = kw
sg = W.speech_segments(stem); m = []
for a_, b_ in sg:
    if m and a_ - m[-1][1] < 0.12: m[-1][1] = b_
    else: m.append([a_, b_])
R['kolejnosc'] = dict(oczekiwana=[k['id'] for k in OS['kwestie']], liczba_odcinkow_mowy_w_stemie=len(m),
                      odcinki_s=[[round(a_, 2), round(b_, 2)] for a_, b_ in m],
                      kwestie_rosnaco=all(OS['kwestie'][i]['mowa_od_s'] < OS['kwestie'][i + 1]['mowa_od_s'] for i in range(7)),
                      bez_nakladania=all(OS['kwestie'][i]['mowa_do_s'] < OS['kwestie'][i + 1]['mowa_od_s'] for i in range(7)))
R['przerwy_kwestii_s'] = [round(OS['kwestie'][i + 1]['mowa_od_s'] - OS['kwestie'][i]['mowa_do_s'], 2) for i in range(7)]
# 4) luki (ciche): ramki 10 ms ponizej -50 dBFS dluzsze niz 0,3 s w dzwieku filmu
db = W.frames_db(mono); low = db < -50; luki = []; i = 0
while i < len(low):
    if low[i]:
        j = i
        while j < len(low) and low[j]: j += 1
        if (j - i) * 0.01 >= 0.3: luki.append([round(i * 0.01, 2), round(j * 0.01, 2)])
        i = j
    else: i += 1
R['luki_ponizej_-50dBFS_ge_0_3s'] = luki
vd = run(['ffmpeg', '-hide_banner', '-nostats', '-i', FILM, '-af', 'volumedetect', '-f', 'null', '-']).stderr
R['volumedetect'] = dict(mean_dB=float(re.findall(r'mean_volume:\s+(-?[\d.]+)', vd)[-1]), max_dB=float(re.findall(r'max_volume:\s+(-?[\d.]+)', vd)[-1]))
# 5) synchronizacja: ruch ust wykryty od nowa na klatkach filmu
fd = tempfile.mkdtemp()
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', FILM, '-vf', 'fps=24', os.path.join(fd, '%05d.png')], check=True)
frame = lambda t: Image.open(os.path.join(fd, f'{int(round(t * FPS)) + 1:05d}.png')).convert('RGB')
ROI = {'E01-S06-001': ((355, 105, 415, 150), 'dark'), 'E01-S06-002': ((525, 130, 575, 175), 'red'),
       'E01-S06-003': ((440, 235, 550, 310), 'dark'), 'E01-S06-004': ((605, 198, 660, 235), 'diff'),
       'E01-S06-005': ((305, 165, 375, 215), 'dark'),        'E01-S06-007': ((285, 165, 360, 225), 'dark'), 'E01-S06-008': ((510, 130, 585, 190), 'dark')}
def proxy(roi, kind, ts):
    out = []; prev = None
    for t in ts:
        a_ = np.asarray(frame(t).crop(roi)).astype(float)
        if kind == 'dark': out.append(((a_[:, :, 0] < 140) & (a_[:, :, 1] < 80)).sum())
        elif kind == 'red': out.append(((a_[:, :, 0] < 150) & (a_[:, :, 1] < 90) & (a_[:, :, 0] - a_[:, :, 1] > 25)).sum())
        else:
            g = a_.mean(2); out.append(0.0 if prev is None else np.abs(g - prev).mean()); prev = g
    return np.array(out, float)
sync = []
for k in OS['kwestie']:
    if k['id'] == 'E01-S06-006': continue   # 006: pomiar osobny nizej (wstawki)
    roi, kind = ROI[k['id']]; t_a = k.get('zakotwiczenie_s', k['mowa_od_s'])
    u0 = next(u['start_s'] for u in OS['ujecia'] if u['ujecie'] == k['ujecie'])   # okno nie przekracza ciecia ujecia
    ts = np.arange(max(u0 + 0.02, t_a - 0.9), min(OS['dlugosc_s'] - 0.1, t_a + 1.2), 1 / FPS)
    s = proxy(roi, kind, ts)
    if kind == 'diff': base, thr = 0.3, 1.0
    else:
        base = float(np.median(s[:max(4, int(0.5 * FPS))])); thr = base + 0.25 * (float(np.percentile(s, 95)) - base)
    idx = np.where(s > thr)[0]
    # pierwszy kadr z ruchem ust, po ktorym ruch trwa (>= 3 z 5 kolejnych klatek)
    on = next((ts[i] for i in idx if (s[i:i + 5] > thr).sum() >= 3), None)
    sync.append(dict(id=k['id'], ujecie=k['ujecie'], poczatek_mowy_s=t_a, kotwica_druga_fraza=('zakotwiczenie_s' in k and k['zakotwiczenie_s'] != k['mowa_od_s']), koniec_mowy_s=k['mowa_do_s'],
                     poczatek_ruchu_ust_w_filmie_s=None if on is None else round(float(on), 3),
                     roznica_start_s=None if on is None else round(t_a - float(on), 3)))
R['synchronizacja_ust'] = sync

# 6) v4: usta vs mowa w 006 z wstawkami (tylko klatki z Marta), porownanie z v3 (wszystko widoczne)
MAPA = json.load(open('media/E01_sc8/montaz/mapa_klatek_sc8_v4.json', encoding='utf-8'))['kawalki']
u10 = [u for u in OS['ujecia'] if u['ujecie'] == 'UJ9-10'][0]
k6 = [k for k in OS['kwestie'] if k['id'] == 'E01-S06-006'][0]
OFF = u10['start_s'] - 49.0   # okna ust odczytane w czasie v3 (UJ9-10 od 49,0 s)
USTA_V3 = [[50.75, 51.90], [53.00, 53.97], [55.15, 55.75]]   # otwarte usta (odczyt wizualny, krok 0,125 s)
usta = [[a_ + OFF, b_ + OFF] for a_, b_ in USTA_V3]
widoczna = [(m['od_s'], m['do_s']) for m in MAPA if m['rodzaj'] == 'Marta']
vis = lambda t, W_: any(a_ <= t < b_ for a_, b_ in W_)
def bilans(W_vis, tol=0.2):
    dt = 0.01; zle_mowa = zle_usta = mowa_w = usta_w = 0.0
    for t in np.arange(u10['start_s'], u10['koniec_s'], dt):
        if not vis(t, W_vis): continue
        mowa_t = any(a_ <= t < b_ for a_, b_ in k6['frazy_s']); usta_t = any(a_ <= t < b_ for a_, b_ in usta)
        mowa_bl = any(a_ - tol <= t < b_ + tol for a_, b_ in k6['frazy_s']); usta_bl = any(a_ - tol <= t < b_ + tol for a_, b_ in usta)
        if mowa_t: mowa_w += dt; zle_mowa += dt * (not usta_bl)
        if usta_t: usta_w += dt; zle_usta += dt * (not mowa_bl)
    return dict(widoczne_s=round(sum(b_ - a_ for a_, b_ in W_vis), 2), mowa_przy_widocznej_Marcie_s=round(mowa_w, 2),
                mowa_przy_zamknietych_ustach_s=round(zle_mowa, 2), usta_otwarte_widoczne_s=round(usta_w, 2), usta_otwarte_bez_mowy_s=round(zle_usta, 2))
R['usta_vs_mowa_006'] = dict(metoda='mowa (frazy z osi v7) vs usta otwarte (okna), tolerancja 0,2 s; "przy zamknietych" = brak otwartych ust w +-0,2 s',
                             okna_ust_film_s=[[round(a_, 2), round(b_, 2)] for a_, b_ in usta], frazy_mowy_s=k6['frazy_s'],
                             widoczna_Marta_s=[[round(a_, 3), round(b_, 3)] for a_, b_ in widoczna],
                             v4=bilans(widoczna), v3_cala_006_widoczna=bilans([(u10['start_s'], u10['koniec_s'])]),
                             wstawki_s=[[m['od_s'], m['do_s'], m['opis']] for m in MAPA if m['rodzaj'] == 'wstawka'])
# poczatek i koniec dzwieku
rms = lambda a_, b_: round(float(20 * np.log10(np.sqrt((mono[int(a_ * SR):int(b_ * SR)] ** 2).mean()) + 1e-9)), 1)
Ld = OS['dlugosc_s']
R['poczatek_koniec_dzwieku'] = dict(rms_poczatek_dBFS_co_0_25s=[rms(a_, a_ + 0.25) for a_ in np.arange(0, 2.0, 0.25)],
                                    rms_koniec_dBFS_co_0_25s=[[round(a_, 2), rms(a_, a_ + 0.25)] for a_ in np.arange(Ld - 3.0, Ld - 0.2, 0.25)],
                                    min_rms_ostatnie_2s_bez_ostatnich_0_35s=min(rms(a_, a_ + 0.25) for a_ in np.arange(Ld - 2.0, Ld - 0.6, 0.05)),
                                    min_rms_pierwsza_1s=min(rms(a_, a_ + 0.25) for a_ in np.arange(0.0, 0.75, 0.05)))
# rytm
po = {u['ujecie']: u for u in OS['ujecia']}
k2, k3 = OS['kwestie'][1], OS['kwestie'][2]
R['rytm'] = dict(zblizenia_Marty_z_telefonem_s=[[u_, po[u_]['start_s'], po[u_]['koniec_s'], round(po[u_]['koniec_s'] - po[u_]['start_s'], 2)] for u_ in ('UJ9-05', 'UJ9-06', 'UJ9-07')],
                 przerwa_002_003_s=round(k3['mowa_od_s'] - k2['mowa_do_s'], 2), dlugosc_sceny_s=Ld)
u2 = [u for u in OS['ujecia'] if u['ujecie'] == 'UJ9-02'][0]
# usta Dyzurnej: ROI ust, piksele ciemne (g<70, %) i roznica klatek w ostatnich 8 klatkach UJ9-02 przed ciecieniem
_ts = np.arange(u2['koniec_s'] - 8 / FPS, u2['koniec_s'] - 1 / FPS + 1e-6, 1 / FPS)
_g = [np.asarray(frame(t).crop((362, 118, 406, 152)).convert('L')).astype(float) for t in _ts]
s1 = [round(float((g_ < 70).mean() * 100), 1) for g_ in _g]
R['linia_001'] = dict(ciecie_na_Marte_s=u2['koniec_s'], fraza1_mowa_s=OS['kwestie'][0]['frazy_s'][0], numer_trzy_s=OS['kwestie'][0]['frazy_s'][1],
                      ciemne_piksle_ust_proc_ostatnie_8_klatek_UJ9_02=s1, ujecie_po_ciecieniu=OS['ujecia'][1 + [u['ujecie'] for u in OS['ujecia']].index('UJ9-02')]['ujecie'])
sz = []
for u in OS['ujecia'][1:]:
    t = u['start_s']; f0 = np.asarray(frame(t - 1 / FPS).convert('L')).astype(float); f1 = np.asarray(frame(t).convert('L')).astype(float)
    f2 = np.asarray(frame(t + 1 / FPS).convert('L')).astype(float)
    sz.append(dict(ujecie=u['ujecie'], start_s=u['start_s'], roznica_klatek_na_szwie=round(float(np.abs(f1 - f0).mean()), 1), roznica_w_ujeciu=round(float(np.abs(f2 - f1).mean()), 1)))
R['szwy'] = sz
R['kolejnosc_ujec'] = [u['ujecie'] for u in OS['ujecia']]
json.dump(R, open('media/E01_sc8/montaz/pomiar_sc8_v4.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in R.items() if k != 'synchronizacja_ust'}, ensure_ascii=False, indent=1))
for q in sync: print(q)
print(json.dumps({k: R[k] for k in ('usta_vs_mowa_006', 'poczatek_koniec_dzwieku', 'rytm', 'linia_001')}, ensure_ascii=False))
