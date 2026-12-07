#!/usr/bin/env python3
"""Scena 5 v7 (runda 6, ECHO-183): jak v6, zmieniona TYLKO kwestia 005 (UJ3-08) - frazy rozlozone wzgledem ruchu ust
(usta 35,79-36,09 / 36,50-40,38 / 40,87-43,13 s): 'Tak.' jak najwczesniej (>= 0,1 s po 004), 'Przyjechalam ... wirusologii'
na srodku 2. odcinka ruchu ust (ograniczone oddechem po 'Tak.'), 3. fraza na srodku 3. odcinka, ostatnia fraza
na miejscu z v5/v6 (luka L5 <= 1,0 s). Ciecia w ciszy pliku (0,83 / 5,67 / 7,00 s), bez time-stretchu.
Pomiar: docs/produkcja/wideo/PLAN_skrocenia_pauz_scena5.md, sekcje Runda 4 i Runda 5. Dalej jak v5: ten sam montaz co podglad v1 (zloz_wideo_S5_podglad.sh + zloz_audio_S5_podglad.py),
ale klipy przyciete tylko tam, gdzie trwa rozmowa: skracana wylacznie cisza miedzy koncem kwestii a poczatkiem
odpowiedzi (L2, L4, L5, L7-L11 oraz czysta cisza na poczatku UJ3-03 w L1). Ujecia i fragmenty bez dialogu (UJ3-01,
koniec UJ3-02, koniec UJ3-04 ze skladaniem mapy, UJ3-05, poczatek UJ3-06/07, koniec UJ3-09, UJ3-10, UJ3-16 po kwestii,
UJ3-17, UJ3-18-20) maja dlugosc i tresc 1:1 jak w v1 (ECHO-176).
Plan i uzasadnienia: docs/produkcja/wideo/PLAN_skrocenia_pauz_scena5.md.
Kazda kwestia i efekt sa przypiete do swojego klipu: czas = nowy start klipu + (czas w klipie - in), wiec przesuniecie
dzwieku wzgledem obrazu klipu jest takie samo jak w filmie v1. Ciecia na pelnych klatkach (24 kl/s). Tlo ciagle.
Uruchamiac z katalogu repozytorium: python3 -I media/blokP1/montaz/zloz_S5_v7.py
Wynik: media/blokP1/montaz/SCENA5_v7_bez_napisu.mp4, S5_audio_v7.wav, S5_os_v7.json oraz (napis_czasu.sh)
media/E01_ADAM_sceny_finalne/E01_SCENA05_ADAM_UW_Vera_i_Dabrowski_v7.mp4"""
import json, os, subprocess, tempfile
FPS = 24
W = 'media/blokP1/wideo/'; OUT = 'media/blokP1/montaz/'
H = 'media/elevenlabs_historia/'; N = 'media/elevenlabs_nowe/'
FINAL = 'media/E01_ADAM_sceny_finalne/E01_SCENA05_ADAM_UW_Vera_i_Dabrowski_v7.mp4'
# (ujecie, plik klipu, in [klatka], out [klatka, wylacznie]); v1: in=0, out=dlugosc karty
UJ = [('UJ3-01', 'UJ3-01_v2', 0, 96), ('UJ3-02', 'UJ3-02_v3', 0, 216), ('UJ3-03', 'UJ3-03', 0, 119),
      ('UJ3-04', 'UJ3-04_v2', 31, 168), ('UJ3-05', 'UJ3-05_v2', 0, 120), ('UJ3-06/07', 'UJ3-06-07_v3', 0, 169),
      ('UJ3-08', 'UJ3-08_v2', 48, 276), ('UJ3-09', 'UJ3-09_v2', 34, 168), ('UJ3-10', 'UJ3-10', 0, 144),
      ('UJ3-11', 'UJ3-11', 0, 146), ('UJ3-12', 'UJ3-12', 35, 76), ('UJ3-13', 'UJ3-13_v2', 28, 269),
      ('UJ3-14', 'UJ3-14', 59, 104), ('UJ3-15', 'UJ3-15_v2', 46, 127), ('UJ3-16', 'UJ3-16_v3', 25, 216),
      ('UJ3-17', 'UJ3-17_v3', 0, 96), ('UJ3-18', 'UJ3-18_v2', 0, 144), ('UJ3-19', 'UJ3-19_v2', 0, 144),
      ('UJ3-20', 'UJ3-20_v2', 0, 120)]
IN = {u: a / FPS for u, f, a, b in UJ}
START = {}; t = 0.0
for u, f, a, b in UJ: START[u] = t; t += (b - a) / FPS
TOTAL = t
# ponizej bez zmian z zloz_audio_S5_podglad.py (v1)
OFF = {'UJ3-03': 0.5, 'UJ3-04': 0.25, 'UJ3-06/07': 1.75, 'UJ3-08': 1.0, 'UJ3-11': 0.5, 'UJ3-12': 0.5, 'UJ3-14': 1.5,
       'UJ3-15': 0.25, 'UJ3-16': 0.0}
KW = [('E01-P1-001', 'VERA', H + '037_1795782942_SqYxswpn1mk9xEOsveEG.mp3', 0.17, 'UJ3-02', 2.00),
      ('E01-P1-002', 'STUDENTKA', H + '043_1795782952_4Oyd1yhyPIxNnwHnRtD0.mp3', 0.01, 'UJ3-03', 1.50),
      ('E01-P1-003', 'VERA', N + 'E01_P1_vera/E01-P1-003_VERA_dziekuje_bardzo_take2.mp3', 0.13, 'UJ3-04', 1.50),
      ('E01-P1-004', 'DABROWSKI', N + 'E01_P1_dabrowski/E01-P1-004_DABROWSKI_Vera_Strand_przyciete.mp3', 0.04, 'UJ3-06/07', 4.00),
      ('E01-P1-005', 'VERA', H + '041_1795782950_UePv0087Q941YxQcLS5s.mp3', 0.06, 'UJ3-08', 1.50),
      ('E01-P1-006', 'DABROWSKI', H + '036_1795782941_qbR1zaKSHbOnZrItu4jk.mp3', 0.12, 'UJ3-09', 2.00),
      ('E01-P1-007', 'DABROWSKI', N + 'E01_P1_dabrowski/E01-P1-007_DABROWSKI_Czytalem_propozycje_przyciete.mp3', 0.18, 'UJ3-11', 2.50),
      ('E01-P1-008', 'VERA', H + '048_1795782970_0oKDRbBjLwjawRzqKM4L.mp3', 0.18, 'UJ3-12', 1.50),
      ('E01-P1-009', 'DABROWSKI', H + '049_1795782979_Zw1zmrYntr3J3HLQtCJW.mp3', 0.04, 'UJ3-13', 1.50),
      ('E01-P1-010', 'VERA', H + '046_1795782959_V4s1JwppYkpxWFTjffjw.mp3', 0.10, 'UJ3-14', 1.50),
      ('E01-P1-011', 'DABROWSKI', H + '045_1795782956_t8AwcpfIeDRE0LQS2UTy.mp3', 0.10, 'UJ3-15', 2.00),
      ('E01-P1-012', 'VERA', N + 'E01_P1_vera/E01-P1-012_VERA_tata_z_Polski_take2.mp3', 0.04, 'UJ3-16', 1.50),
      ('E01-P1-013', 'DABROWSKI', N + 'E01_P1_dabrowski/E01-P1-013_DABROWSKI_zaczynamy_spokojnie_take2.mp3', 0.10, 'UJ3-18', 1.50)]
E2 = N + 'efekty/'; K = 'media/blokP1/audio/efekty_syntetyczne/'; F = 'media/elevenlabs_nowe/efekty_S5/'
EF = [('pukniecie 1', K + 'pukniecie.wav', 0.0, 'UJ3-05', 3.6, 0.5), ('pukniecie 2', K + 'pukniecie.wav', 0.0, 'UJ3-05', 3.9, 0.5),
      ('pukniecie 3', K + 'pukniecie.wav', 0.0, 'UJ3-05', 4.2, 0.5),
      ('klamka i otwieranie drzwi', E2 + 'S2_drzwi_otwarcie.mp3', 0.30, 'UJ3-06/07', 1.0, 0.35),
      ('zamkniecie drzwi', E2 + 'S2_drzwi_zamkniecie.mp3', 0.07, 'UJ3-10', 2.4, 0.5),
      ('kubek na blacie', K + 'kubek.wav', 0.0, 'UJ3-10', 3.3, 0.35),
      ('szelest papierow', E2 + 'S2_teczka_papiery.mp3', 0.77, 'UJ3-11', 0.5, 0.35),
      ('szelest papierow 2', E2 + 'S2_teczka_papiery.mp3', 0.77, 'UJ3-11', 1.4, 0.3),
      ('fotel na kolkach odsuniecie', F + 'S5_fotel_kolka_odsuniecie_v2.mp3', 0.05, 'UJ3-18', 4.0, 0.45),
      ('fotel siadanie', F + 'S5_fotel_siadanie_v2.mp3', 0.05, 'UJ3-18', 4.6, 0.5),
      ('fotel na kolkach przysuniecie', F + 'S5_fotel_kolka_przysuniecie_v2.mp3', 0.05, 'UJ3-18', 5.4, 0.5),
      ('plecak o podloge', F + 'S5_plecak_podloga_v1.mp3', 0.05, 'UJ3-19', 1.3, 0.4),
      ('krzeslo drewniane szuranie', F + 'S5_krzeslo_drewniane_szuranie_v2.mp3', 0.05, 'UJ3-19', 1.65, 0.35),
      ('krzeslo drewniane siadanie', F + 'S5_krzeslo_drewniane_siadanie_v1.mp3', 0.05, 'UJ3-19', 3.05, 0.5),
      ('krzeslo drewniane dosuwanie', F + 'S5_krzeslo_drewniane_dosuwanie_v1.mp3', 0.05, 'UJ3-19', 3.6, 0.35),
      ('zeszyt na blat', F + 'S5_zeszyt_na_blat_v2.mp3', 0.05, 'UJ3-19', 5.5, 0.5),
      ('kartki na blacie', E2 + 'S2_teczka_papiery.mp3', 0.77, 'UJ3-20', 1.25, 0.25),
      ('pioro pisanie', F + 'S5_pioro_pisanie_v2.mp3', 0.05, 'UJ3-20', 3.0, 0.0105),
      ('pioro pisanie cd', F + 'S5_pioro_pisanie_v1.mp3', 0.05, 'UJ3-20', 4.3, 0.009)]
# tlo korytarza wygasa w 1. sekundzie UJ3-10 rownoczesnie z narastaniem tla gabinetu (przenikanie 1 s, bez dziury;
# w v1 oba wyciszenia stykaly sie na granicy ujec i dawaly spadek do ok. -85 dBFS)
# runda 4-5: przesuniecia kwestii wzgledem ust [s] (wielokrotnosci klatki) i podzial fraz (miejsce ciecia w pliku [s], dodatkowe przesuniecie)
SHIFT = {'E01-P1-002': -2 / FPS, 'E01-P1-003': 2 / FPS, 'E01-P1-008': 2 / FPS,
         'E01-P1-013': 10 / FPS}
# kawalki pliku: (poczatek kawalka w pliku [s], dodatkowe przesuniecie kawalka [s]); kawalek trwa do poczatku nastepnego
SPLIT = {'E01-P1-001': [(0.0, 0.0),            # 'Przepraszam...' na miejscu
                        (1.00, 24 / FPS),      # 'gabinet' +1,000 s (usta od 7,95 s, zamkniete 8,44-8,90 s)
                        (1.78, 31 / FPS),      # 'profesora Dabrowskiego?' +1,292 s (cisza 1,76-1,80 s pliku)
                        (3.36, 26 / FPS)],     # 'Numer...' +1,083 s (jak v5; cisza 3,31-3,53 s pliku)
         'E01-P1-005': [(0.0, -17 / FPS),      # 'Tak.' + oddech: start 35,50 s (004 konczy 35,38 s przy -45 dB)
                        (0.83, -18 / FPS),     # 'Przyjechalam na -- stypendium doktoranckie. Departament wirusologii'
                        (5.67, -9 / FPS),      # 3. fraza na srodku odcinka ust 40,87-43,13 s
                        (7.00, 0.0)]}          # ostatnia fraza jak v5/v6 (L5)
TLA = [('media/elevenlabs_projekt/tla/S3_tlo_korytarz_uczelni_2026-11-27T12-35-42.mp3', 0, START['UJ3-10'] + 1.0, 0.6),
       ('media/elevenlabs_projekt/tla/S3_tlo_gabinet_2026-11-27T12-35-42.mp3', START['UJ3-10'], TOTAL, 0.35)]


def run(a): subprocess.run(a, check=True)


def na_osi(u, w):
    """czas w klipie -> czas w scenie v2 (None, jesli poza przycietym zakresem)"""
    a = [x for x in UJ if x[0] == u][0]
    if w < a[2] / FPS - 1e-9 or w > a[3] / FPS + 1e-9: return None
    return START[u] + w - IN[u]


def audio(wav):
    ins = ['-f', 'lavfi', '-t', f'{TOTAL:.6f}', '-i', 'anullsrc=r=48000:cl=stereo']; fl = []; lab = ['[0]']; i = 1; os_ = []
    for f, a, b, v in TLA:
        ins += ['-stream_loop', '-1', '-i', f]
        fl.append(f'[{i}]atrim=0:{b - a:.6f},asetpts=PTS-STARTPTS,highpass=f=120,aresample=48000,volume={v},afade=t=in:d=1,'
                  f'afade=t=out:st={b - a - 1:.6f}:d=1,adelay={a * 1000:.3f}|{a * 1000:.3f}[t{i}]'); lab.append(f'[t{i}]'); i += 1
        os_.append({'rodzaj': 'tlo', 'plik': f, 'od_s': round(a, 3), 'do_s': round(b, 3), 'glosnosc': v})
    for k, p, f, on, u, w in KW:
        w = w + OFF.get(u, 0) + SHIFT.get(k, 0); m = na_osi(u, w); st = m - on
        if k in SPLIT:
            kaw = SPLIT[k]; opis = []
            for j, (c, d) in enumerate(kaw):
                e = kaw[j + 1][0] if j + 1 < len(kaw) else None; t0 = st + c + d
                tr = f'atrim=start={c}' + (f':end={e}' if e is not None else '') + ',asetpts=PTS-STARTPTS,'
                fi = ('afade=t=in:d=0.01,' if c > 0 else '') + (f'afade=t=out:st={e - c - 0.01:.3f}:d=0.01,' if e is not None else '')
                ins += ['-i', f]
                fl.append(f'[{i}]highpass=f=70,aresample=48000,pan=stereo|c0=c0|c1=c0,volume=0.8,{tr}{fi}'
                          f'adelay={t0 * 1000:.3f}|{t0 * 1000:.3f}[k{i}]'); lab.append(f'[k{i}]'); i += 1
                opis.append({'od_pliku_s': c, 'do_pliku_s': e, 'przesuniecie_kawalka_s': round(d, 4), 'start_kawalka_na_osi_s': round(t0, 3)})
            os_.append({'rodzaj': 'kwestia', 'id': k, 'postac': p, 'plik': f, 'ujecie': u, 'start_pliku_s': round(st, 3),
                        'mowa_od_s_plan': round(m, 3), 'w_klipie_s': round(w, 3), 'przesuniecie_s': round(SHIFT.get(k, 0), 4),
                        'kawalki': opis})
            continue
        ins += ['-i', f]; fl.append(f'[{i}]highpass=f=70,aresample=48000,pan=stereo|c0=c0|c1=c0,volume=0.8,'
                                     f'adelay={st * 1000:.3f}|{st * 1000:.3f}[k{i}]'); lab.append(f'[k{i}]')
        os_.append({'rodzaj': 'kwestia', 'id': k, 'postac': p, 'plik': f, 'ujecie': u, 'start_pliku_s': round(st, 3),
                    'mowa_od_s_plan': round(m, 3), 'w_klipie_s': round(w, 3), 'przesuniecie_s': round(SHIFT.get(k, 0), 4)}); i += 1
    for o, f, on, u, w, v in EF:
        m = na_osi(u, w)
        if m is None: raise SystemExit(f'efekt poza zakresem klipu: {o}')
        st = max(0, m - on)
        ins += ['-i', f]; fl.append(f'[{i}]aresample=48000,pan=stereo|c0=c0|c1=c0,volume={v},'
                                     f'adelay={st * 1000:.3f}|{st * 1000:.3f}[e{i}]'); lab.append(f'[e{i}]')
        os_.append({'rodzaj': 'efekt', 'opis': o, 'plik': f, 'ujecie': u, 'zdarzenie_s': round(m, 3)}); i += 1
    fl.append(''.join(lab) + f'amix=inputs={len(lab)}:normalize=0:duration=first,alimiter=limit=0.9[a]')
    run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fl), '-map', '[a]', '-c:a', 'pcm_s16le', wav])
    return os_


def wideo(wav, mp4):
    ins = []; f = ''; c = ''
    for n, (u, plik, a, b) in enumerate(UJ):
        ins += ['-i', W + plik + '.mp4']
        f += f'[{n}:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS,fps=24,format=yuv420p[v{n}];'; c += f'[v{n}]'
    n = len(UJ)
    run(['ffmpeg', '-v', 'error', '-y', *ins, '-i', wav, '-filter_complex', f + c + f'concat=n={n}:v=1:a=0[v]',
         '-map', '[v]', '-map', f'{n}:a', '-c:v', 'libx264', '-crf', '20', '-preset', 'medium', '-c:a', 'aac', '-b:a', '192k',
         '-shortest', mp4])


def main():
    wav = OUT + 'S5_audio_v7.wav'; mp4 = OUT + 'SCENA5_v7_bez_napisu.mp4'
    os_ = audio(wav)
    run(['ffmpeg', '-v', 'error', '-y', '-i', wav, '-c:a', 'libmp3lame', '-b:a', '192k', OUT + 'S5_audio_v7.mp3'])
    wideo(wav, mp4)
    run(['bash', 'narzedzia/napis_czasu.sh', mp4, FINAL, 'WARSAW. 40 YEARS AGO', '0.5', '4.5'])
    json.dump({'opis': 'Scena 5 v7 (runda 6, ECHO-183: 005 rozlozona wzgledem ust): skrocona tylko cisza miedzy kwestia a odpowiedzia; akcja 1:1 jak v1; kwestie i efekty przypiete do klipow',
               'plan': 'docs/produkcja/wideo/PLAN_skrocenia_pauz_scena5.md', 'kl_s': FPS, 'dlugosc_s': round(TOTAL, 4),
               'film': FINAL, 'bez_napisu': mp4, 'audio': wav,
               'ujecia': [{'ujecie': u, 'klip': p, 'in_klatka': a, 'out_klatka': b, 'in_s': round(a / FPS, 4),
                           'out_s': round(b / FPS, 4), 'start_s': round(START[u], 4), 'dlugosc_s': round((b - a) / FPS, 4)}
                          for u, p, a, b in UJ],
               'zdarzenia': os_}, open(OUT + 'S5_os_v7.json', 'w'), ensure_ascii=False, indent=1)
    print('dlugosc', round(TOTAL, 3))


if __name__ == '__main__':
    main()
