#!/usr/bin/env python3
"""Montaz sceny 7, WERSJA v6 (0 USD, bez API, v1-v5 nietkniete). Zmiana wzgledem v5: TYLKO obraz - UJ8-04 -> UJ8-04_r2_lokalny_v1 (wstawki reakcji Very z istniejacych klipow
zaslaniaja fragmenty P2-002 z zamknietymi ustami Marka, lokalne_poprawki_sc7_montaz_v6.py); audio (offsety, drzwi, smiech) identyczne jak v5. Opis v5; zmiany wzgledem v4: (a) P2-002 w dwoch fazach (offsety_kwestii_v6.json: A +0,955, B +0,78,
podzial w ciszy 23,28 s pliku v6) - start glosu 23,08 s = otwarcie ust Marka; (b) UJ8-03_lokalny_v2 (korekta koloru wstawki Marka), mapowanie v5;
reszta (drzwi, smiech, zastepcze UJ8-09) bez zmian. Zmiany v4 wzgledem v3:
(1) klipy wg mapowanie_klipow_lokalnych_v6.json: UJ8-02_r2, UJ8-03_lokalny_v1 (r3 od kl. 36 + zasloniecie martwych ust wstawka Marka),
    UJ8-18_lokalny_v2 (krotszy hold), UJ8-29_r2, UJ8-30_lokalny_v1 (r2 + zblizenie z UJ8-26); reszta jak v3 (UJ8-04_r2 w calosci z
    dissolve 6 kl., UJ8-25_r2_lokalny_v1, UJ8-26 lokalny v1, UJ8-01/19 lokalne v1, UJ8-09 zastepcze);
(2) offsety kwestii z offsety_kwestii_v6.json (jak v3; P2-001 offset 0 po przycieciu r3 od kl. 36);
(3) dzwiek: drzwi UJ8-18 - ogon otwarcia po cieciu usuniety, zamkniecie przesuniete na ciecie (os 88,667 s); smiech Agi (ECHO-328/329):
    P2_smiech_dziewczynki_v1 fragment 1,5-3,5 s od otwarcia ust Agi (UJ8-28 kl. 133 = 138,333 s) + 2. wybuch (0-1,0 s pliku, przenikanie
    0,1 s), poziom +6 dB wzgledem v6, bez ciszenia/wyciecia do ciszy;
(4) audio przesuwane w osi miksu, wideo i os czasu bez zmian dlugosci.
Uzycie: python3 -I media/E01_sc7/montaz/zloz_sc7_v6.py"""
import hashlib, json, os, subprocess, sys, tempfile
import numpy as np
from scipy.signal import butter, sosfilt
KAT = 'media/E01_sc7'; AU = 'media/audio_scen/E01/'
OS = AU + 'E01_SCENA07_os_v6.json'
MON = f'{KAT}/montaz/'
FPS, SR = 24, 48000
OUT_MIX = MON + 'E01_SCENA07_audio_v6_offsety.flac'
OUT_STEM = MON + 'E01_SCENA07_stem_mowa_v6_offsety.flac'
OUT_VID = MON + 'E01_SCENA07_v6_zastepcze_UJ8-09.mp4'
TAB = MON + 'offsety_kwestii_v6.json'
DISSOLVE = {'UJ8-04': 6}
CIECIE_UJ8_18 = 86.9167 + 42 / FPS          # klatka 42 klipu (twarde ciecie: Vera znika, drzwi zamkniete) = 88,667 s osi
USTA_AGI = 133 / FPS + 132.7917             # UJ8-28 kl. 133: pierwsze rozwarcie ust Agi = 138,333 s osi
GAIN_SMIECH_PLUS = 6.0                       # ECHO-329: ok. +6 dB wzgledem v6
TABELA = {t['id']: t for t in json.load(open(TAB, encoding='utf-8'))['offsety']}
OFFSETY = {k: v['offset_s'] for k, v in TABELA.items()}
for p in (OUT_MIX, OUT_VID):
    if os.path.exists(p): sys.exit(f'{p} istnieje - nie nadpisuje')
def raw(path):
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-'],
                                        capture_output=True, check=True).stdout, '<f4').copy()
def lufs(x):
    d = tempfile.mkdtemp(); p = os.path.join(d, 'm.wav'); pad = np.zeros(SR // 2, np.float32)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', p],
                   input=np.concatenate([pad, x, pad]).astype('<f4').tobytes(), check=True)
    import re
    r = subprocess.run(['ffmpeg', '-nostats', '-i', p, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])
HP70 = butter(2, 70, 'hp', fs=SR, output='sos')
o = json.load(open(OS, encoding='utf-8')); kw = {k['id']: k for k in o['kwestie']}
st = {n: raw(f'{AU}E01_SCENA07_stem_{n}_v6.flac') for n in ('mowa', 'tlo', 'efekty', 'muzyka')}
# --- mowa: offsety ---
mowa = st['mowa'].copy()
segs = []   # (poczatek w pliku, segment, offset); kwestia z 'podzial_pliku_s' = dwie fazy z roznymi offsetami (cisza miedzy frazami)
for k, off in OFFSETY.items():
    a, b = int(round(kw[k]['start_pliku_s'] * SR)), int(round(kw[k]['koniec_pliku_s'] * SR))
    pc = TABELA[k].get('podzial_pliku_s')
    if pc is None:
        segs.append((a, mowa[a:b].copy(), off))
    else:
        c = int(round(pc * SR)); segs.append((a, mowa[a:c].copy(), off)); segs.append((c, mowa[c:b].copy(), TABELA[k]['offset_B_s']))
    mowa[a:b] = 0
for a, seg, off in segs:
    i = a + int(round(off * SR)); mowa[i:i + len(seg)] += seg
# --- efekty: drzwi UJ8-18 ---
ef = st['efekty'].copy()
i_cut = int(round(CIECIE_UJ8_18 * SR))
zam = ef[int(89.40 * SR):int(91.15 * SR)].copy()                       # zamkniecie drzwi v6 (89,547-91,027 s)
on = int(np.argmax(np.abs(zam) > 10 ** (-52 / 20)))                     # poczatek uderzenia (szczyt > -52 dBFS)
ef[i_cut - int(0.02 * SR):int(89.40 * SR)] *= np.linspace(1, 0, int(89.40 * SR) - i_cut + int(0.02 * SR)) ** 4   # ogon otwarcia po cieciu: wyciszony (byl -75...-150 dBFS)
ef[int(89.40 * SR):int(91.15 * SR)] = 0
t0 = i_cut - on                                                          # uderzenie zamkniecia na ciecie
ef[t0:t0 + len(zam)] += zam
przes_drzwi = (t0 - int(89.40 * SR)) / SR
# --- efekty: smiech Agi ---
ef[int(136.9 * SR):] = 0                                                 # stary smiech (137,04-139,84 i 139,79-141,29) usuniety
f = raw('media/audio_scen/E01/sfx/P2_smiech_dziewczynki_v1.mp3')
f = sosfilt(HP70, f).astype(np.float32)                                  # filtr jak w v6 (hp70)
old = f[:int(2.8 * SR)].copy(); old[:int(0.005 * SR)] *= np.linspace(0, 1, int(0.005 * SR)); old[-int(0.3 * SR):] *= np.linspace(1, 0, int(0.3 * SR))
g_old = -30.0 - lufs(old)                                                # wzmocnienie v6 (LUFS -30 na fragmencie 0-2,8 s), bez -3,01 dB
EF_DB = -3.01
g_new = g_old + GAIN_SMIECH_PLUS + EF_DB
L1 = f[int(1.5 * SR):int(3.5 * SR)].copy(); L2 = f[0:int(1.0 * SR)].copy()   # 2 s ciaglego smiechu + 2. wybuch z naturalnym wygasnieciem
L1[:int(0.005 * SR)] *= np.linspace(0, 1, int(0.005 * SR)); L2[-int(0.02 * SR):] *= np.linspace(1, 0, int(0.02 * SR))
xf = int(0.1 * SR); w = np.linspace(0, 1, xf)
sm = np.concatenate([L1[:-xf], L1[-xf:] * np.cos(w * np.pi / 2) + L2[:xf] * np.sin(w * np.pi / 2), L2[xf:]]) * 10 ** (g_new / 20)
i0 = int(round(USTA_AGI * SR)); ef[i0:i0 + len(sm)] += sm
# --- miks ---
mix = mowa + st['tlo'] + ef + st['muzyka']
def flac(x, p, ch):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', str(ch), '-i', '-', '-c:a', 'flac', p],
                   input=(np.repeat(x[:, None], 2, 1) if ch == 2 else x).astype('<f4').tobytes(), check=True)
flac(mowa, OUT_STEM, 1); flac(mix, OUT_MIX, 2)
json.dump(dict(smiech=dict(start_s=round(USTA_AGI, 3), koniec_s=round((i0 + len(sm)) / SR, 3), dlugosc_s=round(len(sm) / SR, 3),
               fragmenty_pliku_s=[[1.5, 3.5], [0.0, 1.0]], przenikanie_s=0.1, gain_v6_dB=round(g_old, 2), gain_v5_dB=round(g_new, 2),
               poziom_fragmentu_LUFS_mono_po_gainie=round(lufs(sm), 2)),
               drzwi=dict(ciecie_s=round(CIECIE_UJ8_18, 3), uderzenie_zamkniecia_s=round(t0 / SR + on / SR, 3), przesuniecie_zamkniecia_s=round(przes_drzwi, 3))),
          open(MON + 'dzwiek_v6_parametry.json', 'w'), indent=1)
print('audio OK; smiech', USTA_AGI, '->', (i0 + len(sm)) / SR, 'gain v6', round(g_old, 2), 'v5', round(g_new, 2), '; drzwi przesuniete o', round(przes_drzwi, 3))
# --- wideo ---
mp = json.load(open(f'{MON}mapowanie_klipow_lokalnych_v6.json', encoding='utf-8'))['mapowanie']
uj = o['ujecia']
def klip(cid):
    if cid in mp:
        p = f'{KAT}/wideo/{mp[cid]}'
        assert hashlib.sha256(open(p, 'rb').read()).hexdigest() == json.load(open(p[:-4] + '.meta.json', encoding='utf-8'))['wynik_sha256'], cid
        return p
    return f"{KAT}/wideo/{cid.replace('/', '-')}.mp4"
wej, filt, N = [], '', len(uj)
for n, u in enumerate(uj):
    wej += ['-i', klip(u['ujecie'])]
    pre = DISSOLVE.get(uj[n - 1]['ujecie'], 0) if n else 0
    if u['ujecie'] == 'UJ8-09':
        filt += f"[{n}:v]fps={FPS},trim=start_frame=0:end_frame={u['out_klatka'] - u['in_klatka']},setpts=PTS-STARTPTS,scale=854:480,setsar=1,format=yuv420p[v{n}];"
    else:
        assert u['in_klatka'] >= pre, u['ujecie']
        filt += (f"[{n}:v]fps={FPS},trim=start_frame={u['in_klatka'] - pre}:end_frame={u['out_klatka']},setpts=PTS-STARTPTS,"
                 f"scale=854:480,setsar=1,format=yuv420p[v{n}];")
etyk, n = [], 0
while n < N:
    u = uj[n]
    if u['ujecie'] in DISSOLVE:
        d = DISSOLVE[u['ujecie']]; len_a = u['out_klatka'] - u['in_klatka']
        filt += f"[v{n}][v{n+1}]xfade=transition=fade:duration={d/FPS:.6f}:offset={(len_a - d)/FPS:.6f}[x{n}];"
        etyk.append(f'x{n}'); n += 2
    else:
        etyk.append(f'v{n}'); n += 1
filt += ''.join(f'[{e}]' for e in etyk) + f'concat=n={len(etyk)}:v=1:a=0[v]'
dur = sum(u['out_klatka'] - u['in_klatka'] for u in uj) / FPS
bez = OUT_VID.replace('.mp4', '_tmp_bez_napisu.mp4')
r = subprocess.run(['ffmpeg', '-v', 'error', '-y', *wej, '-i', OUT_MIX, '-filter_complex', filt, '-map', '[v]', '-map', f'{N}:a',
    '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-t', f'{dur:.4f}',
    '-movflags', '+faststart', bez], capture_output=True, text=True)
if r.returncode: sys.exit(r.stderr)
r = subprocess.run(['bash', 'narzedzia/napis_czasu.sh', bez, OUT_VID, 'WARSAW. 29 YEARS AGO', '0.5', '4.5'], capture_output=True, text=True)
if r.returncode: sys.exit(r.stderr)
os.remove(bez)
print('OK', OUT_VID, f'{dur:.4f} s', f'{os.path.getsize(OUT_VID)/1048576:.1f} MB')
