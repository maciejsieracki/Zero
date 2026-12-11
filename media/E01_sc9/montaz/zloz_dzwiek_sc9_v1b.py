#!/usr/bin/env python3
"""Miks dzwieku SCENY 9, wersja v1b (0 USD, wylacznie istniejace pliki repo; bez muzyki, bez generowania).
Uzycie (z korzenia repo):  python3 -I media/E01_sc9/montaz/zloz_dzwiek_sc9_v1b.py
Wyniki: tymczasowy miks WAV (kasowany), E01_SCENA09_v1b_z_dzwiekiem.mp4 (obraz z v1 skopiowany bez rekodowania),
        E01_SCENA09_dzwiek_v1b.json (pomiary + lista plikow ze zrodlem).  Status: NIEZATWIERDZONY (ECHO-314).
"""
import json, os, re, shutil, subprocess, hashlib, numpy as np
SR, DUR = 48000, 57.0
M = 'media/E01_sc9/montaz'
V1 = M + '/E01_SCENA09_v1_z_dzwiekiem.mp4'
WAV, MP4, JS = M + '/E01_SCENA09_dzwiek_v1b.wav', M + '/E01_SCENA09_v1b_z_dzwiekiem.mp4', M + '/E01_SCENA09_dzwiek_v1b.json'
PODGLAD = 'media/E01_ADAM_do_testow/E01_SCENA09_ADAM_podglad_v1b.mp4'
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
bed *= db(25.5)                                  # zrodlo ok. -58 dBFS po filtrze -> tlo ok. -27 LUFS
# obwiednia (dB wzgledem tla pokoju): cisza pokoju = -3 dB, UJ13-11 (miasto wyrazniej) = +3 dB; rampy 0,5 s
SEG = [(0, 14, 0), (14, 20, -3), (20, 27, 0), (27, 43, -3), (43, 47, 0), (47, 50, 3), (50, 57, -3)]
t = np.arange(n) / SR
env = np.zeros(n)
for (s, e, g) in SEG:
    env[(t >= s) & (t < e)] = g
k = int(0.5 * SR); env = np.convolve(np.pad(env, (k, k), mode='edge'), np.ones(2 * k + 1) / (2 * k + 1), mode='same')[k:-k]
bed *= db(env)[:, None]
fi = int(1.0 * SR); bed[:fi] *= np.linspace(0, 1, fi)[:, None]
fo = int(1.5 * SR); bed[-fo:] *= np.linspace(1, 0, fo)[:, None]

# --- efekty (czas zdarzenia z karty / spec: dzwiek_zdarzenia). (plik, zrodlo, poczatek_w_pliku_s, dlugosc_s, fade_out_s, szczyt_docelowy_dBFS, czas_w_scenie_s, opis)
EF = [
 ('media/elevenlabs_nowe/efekty/S2_teczka_papiery.mp3', 'sc.2 UJ2 G, ElevenLabs sound-generation, filtr 120 Hz', 0.35, 1.1, 0.35, -14, 20.5, 'szelest papieru: zsuniecie (UJ13-05, 20,5 s)'),
 ('media/audio_scen/E01/sfx/P2_kartki_stos_stukniecie_v1.mp3', 'AUDIO-016 (ECHO-204/205), ElevenLabs sound-generation 1,5 s, 17 kr.', 0.05, 0.35, 0.15, -16, 22.7, 'szelest/stuk papieru: polozenie pliku (UJ13-05, 22,7 s)'),
 ('media/elevenlabs_nowe/efekty_S5/S5_zeszyt_na_blat_v2.mp3', 'sc.5 (ECHO-143), ElevenLabs sound-generation', 0.03, 0.45, 0.2, -18, 40.45, 'ZAMIENNIK stuku telefonu o blat (UJ13-09, 40,45 s)'),
 ('media/elevenlabs_nowe/efekty_S5/S5_fotel_kolka_odsuniecie_v2.mp3', 'sc.5 (ECHO-143), ElevenLabs sound-generation', 0.0, 0.7, 0.25, -15, 43.3, 'przesuniecie krzesla (UJ13-10, 43,3 s)'),
]
mix = bed.copy()
uzyte = [dict(plik=A, zrodlo='sc.0, ElevenLabs sound-generation (commit 95a0cad, 2026-12-05); 12,04 s; filtr 200 Hz, gain +25,5 dB, petla tam-i-z-powrotem', rola='tlo pokoju + miasto (cala scena), -3 dB w "ciszy pokoju", +3 dB UJ13-11')]
for (p, zr, st, ln, fo_s, pk, ts, opis) in EF:
    x = dec(p)[int(st * SR): int((st + ln) * SR)].copy()
    f = int(fo_s * SR); x[-f:] *= np.linspace(1, 0, f)[:, None]
    x[:48] *= np.linspace(0, 1, 48)[:, None]
    x *= db(pk) / np.max(np.abs(x))
    i0 = int(ts * SR); mix[i0:i0 + len(x)] += x
    uzyte.append(dict(plik=p, zrodlo=zr, rola=opis, wyciete_s=[st, st + ln], szczyt_dBFS=pk, czas_w_scenie_s=ts))
mix = np.clip(mix, -1, 1)
os.makedirs(M, exist_ok=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_s16le', WAV], input=mix.astype('<f4').tobytes(), check=True)

# --- mux: obraz skopiowany (-c:v copy), audio AAC
if os.path.exists(MP4): os.remove(MP4)
r = run(['ffmpeg', '-v', 'error', '-i', V1, '-i', WAV, '-map', '0:v:0', '-map', '1:a:0', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
         '-t', '57', '-movflags', '+faststart', MP4]); assert r.returncode == 0, r.stderr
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
R = dict(status='NIEZATWIERDZONY (ECHO-314), wymaga Evaluatora i FC', muzyka='brak (sprzecznosc zrodel, patrz raport)',
         wideo=MP4, obraz_s=ffdur(MP4, 'v:0'), audio_s=ffdur(MP4, 'a:0'),
         strumien_wideo_md5_v1=md5v(V1), strumien_wideo_md5_v1b=md5v(MP4), rozmiar_MB=round(os.path.getsize(MP4) / 1e6, 2),
         sha256_v1b=hashlib.sha256(open(MP4, 'rb').read()).hexdigest(),
         miks_wav=meas(WAV) if False else None, film=meas(MP4),
         LUFS_okna={'0-14 s (tlo)': lufs_win(0, 14), '14-20 s (cisza pokoju)': lufs_win(14, 20), '47-50 s (miasto wyrazniej)': lufs_win(47, 50)},
         uzyte_pliki=uzyte,
         brakujace=[dict(id='UJ13-01 klik touchpada', t_s=1.5), dict(id='UJ13-03 oddech', t_s=12.5), dict(id='UJ13-06 podniesienie telefonu', t_s=24.8), dict(id='UJ13-08 wdech', t_s=31.3)],
         nieuzyte=['media/scena0/tlo/tlo_B_pusty_pokoj.mp3 (-69,6 LUFS, prawie sam szum <200 Hz)', 'S3_tlo_gabinet (zegar, gwar korytarza)', 'S2_tlo_biuro_bez_buczenia (klawiatury, gwar biura)'])
R['obraz_rowna_audio'] = abs(R['obraz_s'] - R['audio_s']) < 0.05
R['strumien_wideo_identyczny'] = R['strumien_wideo_md5_v1'] == R['strumien_wideo_md5_v1b']
json.dump(R, open(JS, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps({k: R[k] for k in ('obraz_s', 'audio_s', 'rozmiar_MB', 'film', 'LUFS_okna', 'strumien_wideo_identyczny', 'obraz_rowna_audio')}, ensure_ascii=False, indent=1))
