#!/usr/bin/env python3
"""Miks dzwieku SCENY 9, wersja v5b (0 USD, wylacznie istniejace pliki repo; bez muzyki, bez generowania; os przesunieta o +1,5 s po 14 s: trzy ujecia wydruku 3 x 2,5 s zamiast jednego 6 s).
Wymaga wczesniej wyrenderowanego obrazu (bez dzwieku): bash media/E01_sc9/montaz/zloz_sc9_v5b.sh (tworzy E01_SCENA09_v5b_bez_dzwieku_tmp.mp4) (plik tmp kasowany po miksie).
Uzycie (z korzenia repo):  python3 -I media/E01_sc9/montaz/zloz_dzwiek_sc9_v5b.py
Wyniki: tymczasowy miks WAV (kasowany), E01_SCENA09_v5b_z_dzwiekiem.mp4 (obraz z v1 skopiowany bez rekodowania),
        E01_SCENA09_dzwiek_v5b.json (pomiary + lista plikow ze zrodlem).  Status: NIEZATWIERDZONY (ECHO-314).
"""
import json, os, re, shutil, subprocess, hashlib, numpy as np
SR, DUR = 48000, 58.5
SHIFT = 1.5   # wydruk: 7,5 s zamiast 6,0 s (ujecia W1-W3 po 2,5 s); wszystkie zdarzenia po 14 s przesuniete o +1,5 s
M = 'media/E01_sc9/montaz'
V1 = M + '/E01_SCENA09_v5b_bez_dzwieku_tmp.mp4'
WAV, MP4, JS = M + '/E01_SCENA09_dzwiek_v5b.wav', M + '/E01_SCENA09_v5b_z_dzwiekiem.mp4', M + '/E01_SCENA09_dzwiek_v5b.json'
PODGLAD = 'media/E01_ADAM_do_testow/E01_SCENA09_ADAM_podglad_v5b.mp4'
run = lambda c: subprocess.run(c, capture_output=True, text=True)
EL = 'ElevenLabs (generator efektow, wlasnosc projektu)'

def dec(path, af=None, ch=2):
    c = ['ffmpeg', '-v', 'error', '-i', path] + (['-af', af] if af else []) + ['-f', 'f32le', '-ac', str(ch), '-ar', str(SR), '-']
    a = np.frombuffer(subprocess.run(c, capture_output=True).stdout, dtype=np.float32)
    return a.reshape(-1, ch)
db = lambda x: 10 ** (x / 20)

# --- tlo: miasto za szyba (scena 0, A), filtr gornoprzepustowy 200 Hz (regula: bez buczenia < 200 Hz), petla "tam-i-z-powrotem" (bez szwu)
A = 'media/scena0/tlo/tlo_A_miasto_za_szyba.mp3'
a = dec(A, 'highpass=f=200:poles=2,highpass=f=200:poles=2')
a = a[: int(11.8 * SR)]
pal = np.concatenate([a, a[::-1]])
n = int(DUR * SR)
bed = np.tile(pal, ((n // len(pal)) + 2, 1))[:n].copy()
bed_raw = bed.copy()
bed *= db(26.5)                                  # zrodlo ok. -58 dBFS po filtrze -> tlo ok. -27 LUFS
# obwiednia (dB wzgledem tla pokoju): cisza pokoju = -3 dB, UJ13-11 (miasto wyrazniej) = +3 dB; rampy 0,5 s
SEG = [(0, 14, 0), (14, 21.5, -3), (21.5, 28.5, 0), (28.5, 44.5, -3), (44.5, 48.5, 0), (48.5, 51.5, 3), (51.5, 58.5, -3)]
t = np.arange(n) / SR
env = np.zeros(n)
for (s, e, g) in SEG:
    env[(t >= s) & (t < e)] = g
k = int(0.5 * SR); env = np.convolve(np.pad(env, (k, k), mode='edge'), np.ones(2 * k + 1) / (2 * k + 1), mode='same')[k:-k]
bed *= db(env)[:, None]
fi = int(1.0 * SR); bed[:fi] *= np.linspace(0, 1, fi)[:, None]
fo = int(1.5 * SR); bed[-fo:] *= np.linspace(1, 0, fo)[:, None]

# --- efekty (czas zdarzenia z karty / spec: dzwiek_zdarzenia). (plik, zrodlo, poczatek_w_pliku_s, dlugosc_s, fade_out_s, szczyt_docelowy_dBFS, czas_w_scenie_s, opis)
D9 = 'media/E01_sc9/dzwiek/'
EL9 = 'ElevenLabs sound-generation, runda R2 sc.9 (dzwiek/gen_efekty_sc9.py, log efekty_sc9_koszt_log.json)'
# (plik, zrodlo, poczatek_s, dlugosc_s|None=caly, fade_out_s, szczyt_docelowy_dBFS, czas_w_scenie_s, opis, wyrownaj_do_poczatku_dzwieku)
EF = [
 (D9 + 'S9_klik_touchpada_v1.mp3', EL9, 0.0, None, 0.08, -20.5, 1.5, 'klik touchpada (UJ13-01, 1,5 s)', True),
 (D9 + 'S9_oddech_cichy_v1.mp3', EL9, 0.0, None, 0.35, -23, 12.5, 'cichy oddech (UJ13-03, 12,5 s); zrodlo -50 LUFS (szczyt -38,7), podniesiony do szczytu -23 dBFS (ok. -34 LUFS, ok. 6 dB pod tlem)', False),
 ('media/elevenlabs_nowe/efekty/S2_teczka_papiery.mp3', 'sc.2 UJ2 G, ElevenLabs sound-generation', 0.35, 1.1, 0.35, -14, 22.0, 'szelest papieru: zsuniecie (UJ13-05, 22,0 s)', False),
 ('media/audio_scen/E01/sfx/P2_kartki_stos_stukniecie_v1.mp3', 'AUDIO-016 (ECHO-204/205), ElevenLabs sound-generation 1,5 s, 17 kr.', 0.05, 0.35, 0.15, -16, 24.2, 'szelest/stuk papieru: polozenie pliku (UJ13-05, 24,2 s)', False),
 (D9 + 'S9_telefon_z_blatu_v1.mp3', EL9, 0.0, None, 0.25, -16, 26.3, 'telefon unoszony z blatu (UJ13-06, 26,3 s)', True),
 (D9 + 'S9_wdech_ledwo_v1.mp3', EL9, 0.0, None, 0.12, -22.5, 32.8, 'ledwo slyszalny wdech (UJ13-08, 32,8 s)', True),
 ('media/elevenlabs_nowe/efekty_S5/S5_zeszyt_na_blat_v2.mp3', 'sc.5 (ECHO-143), ElevenLabs sound-generation', 0.03, 0.45, 0.2, -9.5, 41.95, 'ZAMIENNIK stuku telefonu o blat (UJ13-09, 41,95 s), wzmocniony w v5b (szczyt ok. +9 dB nad tlem)', False),
 ('media/elevenlabs_nowe/efekty_S5/S5_fotel_kolka_odsuniecie_v2.mp3', 'sc.5 (ECHO-143), ElevenLabs sound-generation', 0.0, 0.7, 0.25, -15, 44.8, 'przesuniecie krzesla (UJ13-10, 44,8 s)', False),
]
def _rms10(x):
    m = x.mean(axis=1); w = int(0.01 * SR); k = len(m) // w
    return 20 * np.log10(np.sqrt((m[:k * w].reshape(k, w) ** 2).mean(axis=1)) + 1e-9)
mix = bed.copy()
uzyte = [dict(plik=A, zrodlo='sc.0, ElevenLabs sound-generation; 12,04 s; filtr 200 Hz, gain +26,5 dB, petla tam-i-z-powrotem (ciaglosc na laczeniach)', rola='tlo pokoju + miasto (cala scena), -3 dB w "ciszy pokoju", +3 dB UJ13-11')]
for (p, zr, st, ln, fo_s, pk, ts, opis, wyr) in EF:
    x = dec(p)
    x = x[int(st * SR):] if ln is None else x[int(st * SR): int((st + ln) * SR)]
    x = x.copy()
    ons = 0
    if wyr:
        m = np.max(np.abs(x), axis=1); ons = max(0, int(np.argmax(m > 0.2 * m.max())) - int(0.02 * SR))
        x = x[ons:]
    f = min(int(fo_s * SR), len(x)); x[-f:] *= np.linspace(1, 0, f)[:, None]
    x[:48] *= np.linspace(0, 1, 48)[:, None]
    x *= db(pk) / np.max(np.abs(x))
    i0 = int(ts * SR); mix[i0:i0 + len(x)] += x
    _e = _rms10(np.pad(x, ((0, 0), (0, 0))))
    _ea = float(_e.max())
    uzyte.append(dict(efekt_RMS10ms_max_dB=round(_ea, 1), plik=p, zrodlo=zr, rola=opis, wyciete_s=[st + ons / SR, st + ons / SR + len(x) / SR], szczyt_dBFS=pk, czas_w_scenie_s=ts))
_rm, _rb = _rms10(mix), _rms10(bed)
OBW = []
for u in uzyte[1:]:
    ts = u['czas_w_scenie_s']; ln = u['wyciete_s'][1] - u['wyciete_s'][0]
    i0, i1 = int(ts * 100), int((ts + ln) * 100)
    ref = float(np.median(_rb[max(0, i0 - 200):i1 + 200]))
    u['obwiednia_nad_tlem_dB'] = round(float(_rm[i0:i1].max()) - ref, 1)   # max RMS 10 ms (mix) - mediana RMS 10 ms samego tla w oknie +-2 s
    u['tlo_RMS10ms_mediana_dB'] = round(ref, 1)
    u['efekt_sam_nad_tlem_dB'] = round(u['efekt_RMS10ms_max_dB'] - ref, 1)  # max RMS 10 ms samego efektu - mediana RMS 10 ms tla
# --- v5b: poziom docelowy -20,5 LUFS (ECHO-199; v4: -28,3 LUFS). Jedno wspolne wzmocnienie calego miksu (balans tlo/efekty bez zmian, bez limitera); szczyt <= -1 dBTP,
# a gdy nie miesci sie w limicie, wzmocnienie jest zmniejszane i zgloszone.
def _meas_arr(x):
    r = subprocess.run(['ffmpeg', '-nostats', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'ebur128=peak=true', '-f', 'null', '-'], input=x.astype('<f4').tobytes(), capture_output=True).stderr.decode()
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r)[-1])
CEL_LUFS, TP_MAX = -20.5, -1.3   # margines 0,3 dB na kodowanie AAC (po AAC TP rosnie o ok. 0,2 dB)
_I0, _TP0 = _meas_arr(mix)
GAIN = CEL_LUFS - _I0
if _TP0 + GAIN > TP_MAX: GAIN = TP_MAX - _TP0 - 0.05
mix = mix * db(GAIN)
_I1, _TP1 = _meas_arr(mix)
print(f'[poziom v5b] przed: {_I0:.2f} LUFS, TP {_TP0:.2f} dBTP; wzmocnienie {GAIN:+.2f} dB; po: {_I1:.2f} LUFS, TP {_TP1:.2f} dBTP (cel {CEL_LUFS}, limit TP {TP_MAX})')
mix = np.clip(mix, -1, 1)
os.makedirs(M, exist_ok=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_s16le', WAV], input=mix.astype('<f4').tobytes(), check=True)

# --- mux: obraz skopiowany (-c:v copy), audio AAC
if os.path.exists(MP4): os.remove(MP4)
r = run(['ffmpeg', '-v', 'error', '-i', V1, '-i', WAV, '-map', '0:v:0', '-map', '1:a:0', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
         '-t', '58.5', '-movflags', '+faststart', MP4]); assert r.returncode == 0, r.stderr
shutil.copyfile(MP4, PODGLAD)

# --- pomiary
def ffdur(p, s): return float(run(['ffprobe', '-v', 'error', '-select_streams', s, '-show_entries', 'stream=duration', '-of', 'csv=p=0', p]).stdout.split()[0])
def md5v(p): return run(['ffmpeg', '-v', 'error', '-i', p, '-map', '0:v:0', '-c', 'copy', '-f', 'md5', '-']).stdout.strip()
def meas(p):
    r = run(['ffmpeg', '-nostats', '-i', p, '-map', '0:a:0', '-af', 'ebur128=peak=true', '-f', 'null', '-']).stderr
    I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1]); TP = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r)[-1])
    v = run(['ffmpeg', '-nostats', '-i', p, '-map', '0:a:0', '-af', 'volumedetect', '-f', 'null', '-']).stderr
    sil = run(['ffmpeg', '-nostats', '-i', p, '-map', '0:a:0', '-af', 'silencedetect=n=-60dB:d=0.05', '-f', 'null', '-']).stderr
    return dict(LUFS=I, TP_dBFS=TP, mean_dB=float(re.findall(r'mean_volume: (-?[\d.]+)', v)[0]), max_dB=float(re.findall(r'max_volume: (-?[\d.]+)', v)[0]),
                cisza_ponizej_60dB_odcinki=len(re.findall('silence_start', sil)))
def lufs_win(s, e):
    r = run(['ffmpeg', '-nostats', '-ss', str(s), '-t', str(e - s), '-i', WAV, '-af', 'ebur128', '-f', 'null', '-']).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])
R = dict(poziom=dict(cel_LUFS=CEL_LUFS, przed_LUFS=_I0, przed_TP_dBTP=_TP0, wzmocnienie_dB=GAIN, po_LUFS=_I1, po_TP_dBTP=_TP1, uwaga='ECHO-199: -20,5 LUFS dotyczy mowy; w sc. 9 brak mowy, cel zastosowany do calosci wg zlecenia'), status='NIEZATWIERDZONY (ECHO-314), wymaga Evaluatora i FC', muzyka='brak (sprzecznosc zrodel, patrz raport)',
         wideo=MP4, obraz_s=ffdur(MP4, 'v:0'), audio_s=ffdur(MP4, 'a:0'),
         strumien_wideo_md5_v1=md5v(V1), strumien_wideo_md5_v1b=md5v(MP4), rozmiar_MB=round(os.path.getsize(MP4) / 1e6, 2),
         sha256_v1b=hashlib.sha256(open(MP4, 'rb').read()).hexdigest(),
         miks_wav=meas(WAV) if False else None, film=meas(MP4),
         LUFS_okna={'0-14 s (tlo)': lufs_win(0, 14), '14-21,5 s (wydruk, cisza pokoju)': lufs_win(14, 21.5), '48,5-51,5 s (miasto wyrazniej)': lufs_win(48.5, 51.5)},
         uzyte_pliki=uzyte,
         brakujace=[],
         nieuzyte=['media/scena0/tlo/tlo_B_pusty_pokoj.mp3 (-69,6 LUFS, prawie sam szum <200 Hz)', 'S3_tlo_gabinet (zegar, gwar korytarza)', 'S2_tlo_biuro_bez_buczenia (klawiatury, gwar biura)'])
# test szwow petli tla: skok miedzy probkami na laczeniach vs mediana |diff|
_d = np.abs(np.diff(bed_raw, axis=0)).max(axis=1); _med = float(np.median(_d))
_j = [int(len(pal) * i) for i in range(1, int(DUR * SR) // len(pal) + 1) if len(pal) * i < len(bed_raw) - 2]
_j += [len(a) + len(pal) * i for i in range(0, int(DUR * SR) // len(pal) + 1) if len(a) + len(pal) * i < len(bed_raw) - 2]
R['szwy_petli'] = dict(laczenia_n=len(_j), max_skok_na_laczeniu=max(float(_d[i]) for i in _j), mediana_skoku=_med, max_skok_wszedzie=float(_d.max()), okres_petli_s=len(pal) / SR)
R['obraz_rowna_audio'] = abs(R['obraz_s'] - R['audio_s']) < 0.05
R['strumien_wideo_identyczny'] = R['strumien_wideo_md5_v1'] == R['strumien_wideo_md5_v1b']
json.dump(R, open(JS, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
os.remove(WAV)
print(json.dumps({k: R[k] for k in ('szwy_petli', 'obraz_s', 'audio_s', 'rozmiar_MB', 'film', 'LUFS_okna', 'strumien_wideo_identyczny', 'obraz_rowna_audio')}, ensure_ascii=False, indent=1))
