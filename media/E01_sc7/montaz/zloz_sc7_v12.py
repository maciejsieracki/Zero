#!/usr/bin/env python3
"""Montaz sceny 7, WERSJA v12 (0 USD, bez API; v1-v11b nietkniete). Zmiana wzgledem v11b (ECHO-370): twarde ciecie przeskoku UJ8-17 -> UJ8-18 przy ok. 1:27:
z obrazu wycinam kl. 2086-2116 filmu v11b (= kl. 0-30 klipu UJ8-18, szeroki "dograny" fragment, 31 kl. = 1,2917 s), film idzie od UJ8-17 wprost w zblizenie na Marka
(kl. 31 UJ8-18, 88,208 s osi v11b). Dzwiek: ten sam odcinek [86,9167; 88,2083) s wyciety z KAZDEJ sciezki skladowej (mowa, tlo, efekty, muzyka) = 62000 probek,
cisza dialogowa 83,63-101,2 s (zadne slowo nie jest przecinane); tlo i muzyka z przenikaniem 100 ms konczacym sie w punkcie ciecia (bez trzasku), efekty i mowa ciecie proste
(efekt drzwi: pierwsze 58 ms segmentu klamki z ciszy wstepnej wyciete, szczyt kliku i zatrzask zachowane). Wszystko po ciecie przesuniete o 1,2917 s, rowno w obrazie i w dzwieku.
Stemy rekonstruowane kodem v8 (offsety kuchni, drzwi, smiech Agi); kontrola: miks przed cieciem == audio v8 (po FLAC s16).
Uzycie: python3 -I media/E01_sc7/montaz/zloz_sc7_v12.py"""
import hashlib, json, os, subprocess, sys, tempfile
import numpy as np
from scipy.signal import butter, sosfilt
KAT = 'media/E01_sc7'; AU = 'media/audio_scen/E01/'
OS = AU + 'E01_SCENA07_os_v6.json'
MON = f'{KAT}/montaz/'
FPS, SR = 24, 48000
OUT_MIX = MON + 'E01_SCENA07_audio_v12_offsety.flac'
OUT_VID = MON + 'E01_SCENA07_v12_zastepcze_UJ8-09.mp4'
TAB = MON + 'offsety_kwestii_v7.json'
DISSOLVE = {'UJ8-04': 6}
CIECIE_UJ8_18 = 86.9167 + 31 / FPS
USTA_AGI = 133 / FPS + 132.7917
GAIN_SMIECH_PLUS = 6.0
# --- v12: parametry ciecia ---
KL_A, KL_B = 2086, 2117                       # wyciete kl. [2086, 2117) filmu v11b
A, B = KL_A * (SR // FPS), KL_B * (SR // FPS)  # probki 4172000, 4234000 (klatka = 2000 probek)
CUT = B - A                                   # 62000 probek = 1,291667 s
XF = int(0.100 * SR)                          # przenikanie tla i muzyki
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
GAIN_KWESTII = {'E01-P2-012': -0.7}   # dB, clip gain jednej kwestii (margines TP); poza tym mowa bez zmian
segs = []   # (poczatek w pliku, segment, offset); kwestia z 'podzial_pliku_s' = dwie fazy z roznymi offsetami (cisza miedzy frazami)
for k, off in OFFSETY.items():
    g = 10 ** (GAIN_KWESTII.get(k, 0.0) / 20)
    a, b = int(round(kw[k]['start_pliku_s'] * SR)), int(round(kw[k]['koniec_pliku_s'] * SR))
    pc = TABELA[k].get('podzial_pliku_s')
    if pc is None:
        segs.append((a, mowa[a:b] * g, off))
    else:
        c = int(round(pc * SR)); segs.append((a, mowa[a:c] * g, off)); segs.append((c, mowa[c:b] * g, TABELA[k]['offset_B_s']))
    mowa[a:b] = 0
for a, seg, off in segs:
    i = a + int(round(off * SR)); mowa[i:i + len(seg)] += seg
# --- efekty: drzwi UJ8-18 ---
ef = st['efekty'].copy()
# ECHO-343: segment klamki/otwarcia [87,60-88,60 s] (klik 87,70; zatrzask 88,25) przesuniety o +0,55 s: klik 88,25 s = po chwycie klamki (kl. 28-30 UJ8-18 = 88,08-88,17 s; ciecie 88,208 s);
# zamkniecie drzwi (89,55-90,1 s) bez przesuniecia: w v7 drzwi nie sa pokazane, dzwiek za kadrem
SHIFT_DRZWI = 0.55
a0, a1 = int(87.60 * SR), int(88.60 * SR)
klik = ef[a0:a1].copy(); klik[:int(0.005 * SR)] *= np.linspace(0, 1, int(0.005 * SR)); klik[-int(0.02 * SR):] *= np.linspace(1, 0, int(0.02 * SR))
assert np.abs(ef[a1:int(89.45 * SR)]).max() < 10 ** (-66 / 20), 'cisza miedzy otwarciem a zamknieciem'
ef[a0:a1] = 0
j = a0 + int(round(SHIFT_DRZWI * SR)); ef[j:j + len(klik)] += klik
i_cut = int(round(CIECIE_UJ8_18 * SR))
on = int(np.argmax(np.abs(klik) > 10 ** (-40 / 20)))
t0 = j + on
przes_drzwi = SHIFT_DRZWI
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

# --- kontrola: miks przed cieciem == audio v8 ---
def s16(x2):
    return subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'flac', '-f', 'flac', '-'],
                          input=np.repeat(x2[:, None], 2, 1).astype('<f4').tobytes(), capture_output=True, check=True).stdout
def dekod(flac_bytes_or_path):
    cmd = ['ffmpeg', '-v', 'error', '-i', flac_bytes_or_path if isinstance(flac_bytes_or_path, str) else '-', '-f', 's16le', '-']
    return subprocess.run(cmd, input=None if isinstance(flac_bytes_or_path, str) else flac_bytes_or_path, capture_output=True, check=True).stdout
mix8 = mowa + st['tlo'] + ef + st['muzyka']
h_stare = hashlib.sha256(dekod(s16(mix8))).hexdigest(); h_v8 = hashlib.sha256(dekod(MON + 'E01_SCENA07_audio_v8_offsety.flac')).hexdigest()
print('kontrola miks==v8:', h_stare == h_v8, h_v8[:12])
assert h_stare == h_v8, 'rekonstrukcja stemow rozna od audio v8'
# --- ciecie [A,B) ---
dbf = lambda x: float(20 * np.log10(np.abs(x).max() + 1e-12))
assert np.abs(mowa[A - int(2.0 * SR):B + int(2.0 * SR)]).max() == 0, 'mowa w poblizu ciecia'          # cisza dialogowa +-2 s
mow_pierwsza_po = next(i for i in range(B, len(mowa)) if mowa[i] != 0) / SR
mow_ostatnia_przed = max(i for i in range(0, A) if mowa[i] != 0) / SR
print('mowa: ostatnia przed cieciem', round(mow_ostatnia_przed, 3), 's, pierwsza po', round(mow_pierwsza_po, 3), 's')
def tnij_prosto(x, fade=int(0.003 * SR)):
    y = np.concatenate([x[:A], x[B:]]).copy()
    y[:A][-fade:] *= np.linspace(1, 0, fade)          # (efekty zerowe w A; zabezpieczenie)
    y[A:A + fade] *= np.linspace(0, 1, fade)
    return y
def tnij_przenikanie(x):
    w = np.linspace(0, 1, XF); a_, b_ = np.cos(w * np.pi / 2), np.sin(w * np.pi / 2)
    return np.concatenate([x[:A - XF], x[A - XF:A] * a_ + x[B - XF:B] * b_, x[B:]])
lvl = dict(efekty_w_A_dBFS=round(dbf(ef[A - 480:A + 480]), 1), efekty_w_B_dBFS=round(dbf(ef[B:B + 480]), 1),
           efekty_wycinek_max_dBFS=round(dbf(ef[A:B]), 1))
print('poziomy efektow przy ciecie', lvl)
mowa2 = tnij_prosto(mowa); ef2 = tnij_prosto(ef); tlo2 = tnij_przenikanie(st['tlo']); muz2 = tnij_przenikanie(st['muzyka'])
mix = mowa2 + tlo2 + ef2 + muz2
NS = (3547 - 31) * (SR // FPS)                 # 7032000 probek = 146,5 s = 3516 kl.
assert len(mix) - NS in (0, 1), len(mix)
mix = mix[:NS]
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'flac', OUT_MIX],
               input=np.repeat(mix[:, None], 2, 1).astype('<f4').tobytes(), check=True)
json.dump(dict(wyciete_klatki_v11b=[KL_A, KL_B - 1], wyciete_s=[KL_A / FPS, KL_B / FPS], dlugosc_wyciecia_s=CUT / SR, probki=CUT,
               przenikanie_tlo_muzyka_s=XF / SR, mowa_ostatnia_przed_s=round(mow_ostatnia_przed, 3), mowa_pierwsza_po_s_v11b=round(mow_pierwsza_po, 3),
               poziomy=lvl, miks_v8_hash_s16=h_v8), open(MON + 'dzwiek_v12_parametry.json', 'w'), indent=1)
print('audio OK', len(mix) / SR, 's')
# --- wideo ---
mp = json.load(open(f'{MON}mapowanie_klipow_lokalnych_v11b.json', encoding='utf-8'))['mapowanie']
uj = o['ujecia']
OVR = {'UJ8-22': (31, 120), 'UJ8-18': (31, 120)}   # UJ8-18: v12 start od kl. 31 (zblizenie na Marka), kl. 0-30 wyciete
for u in uj:
    if u['ujecie'] in OVR: u['in_klatka'], u['out_klatka'] = OVR[u['ujecie']]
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
