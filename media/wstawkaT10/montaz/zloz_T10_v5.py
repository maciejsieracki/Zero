#!/usr/bin/env python3
"""Montaz wstawki T-10 v5 (ZERO-E01-T10-WIDEO-010 runda 5; ECHO-193). Koszt 0. Jedyna zmiana wzgledem v4: rampa wejscia
dzingla v2a 0,5 s -> 0,02 s (pierwsze uderzenie w pelnym poziomie); poziom -18,8 dB bez zmian, bez limitera.
Opis v4:
Jedyna zmiana wzgledem v3: dzingiel E01_M_wstawkaT10_dzingiel_TV_v2a.mp3 zamiast v2c (-18,8 dB wzgledem pliku, bez filtra
i limitera, rampa wejscia 0,5 s, wygaszenie 3,9-4,0 s; v2a wybrzmiewa do ok. 2,5 s, plik 4,0 s - konczy sie przed mowa 5,26 s).
Obraz: strumien wideo v3 kopiowany bez ponownego kodowania. Mowa/tlo/szelesty: sciezka bez muzyki zbudowana tym samym kodem co v3
(zloz_T10_v3.py); wersja bez muzyki = T10_v3_bez_muzyki.mp4 (bez zmian). Uzycie: python3 -I media/wstawkaT10/montaz/zloz_T10_v5.py"""
import json, os, subprocess, sys, tempfile
sys.path.insert(0, 'media/wstawkaT10/montaz')
import zloz_T10_v3 as V3

JING = 'media/muzyka/E01/E01_M_wstawkaT10_dzingiel_TV_v2a.mp3'
SRC = V3.OUT + '.mp4'
OUT = 'media/E01_ADAM_sceny_finalne/E01_WSTAWKA_T10_ADAM_serwis_TV_v5'


def main():
    tmp = tempfile.mkdtemp(prefix='t10v4_'); T = V3.T; run = V3.run; ms = lambda s: int(round(s * 1000))
    # sciezka bez muzyki - ten sam graf co v3
    fl = [f'[1]atrim=0:{T},asetpts=PTS-STARTPTS,aresample=48000,volume={V3.TLO_V},afade=t=in:d=0.3,afade=t=out:st={T - 0.5}:d=0.5[tlo]']
    lab = ['[tlo]']
    for k, (a, b, st, v) in enumerate((V3.PAP1, V3.PAP2)):
        fl.append(f'[3]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,volume={v},afade=t=in:d=0.03,afade=t=out:st={b - a - 0.1:.2f}:d=0.1,adelay={ms(st)}|{ms(st)}[p{k}]')
        lab.append(f'[p{k}]')
    for i, (src, a, b, st, v) in enumerate(V3.VOICE):
        idx = 2 if src == V3.G else 4
        fl.append(f'[{idx}]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,volume={v},aformat=channel_layouts=stereo,adelay={ms(st)}|{ms(st)}[g{i}]')
        lab.append(f'[g{i}]')
    base = ['-f', 'lavfi', '-t', str(T), '-i', 'anullsrc=r=48000:cl=stereo', '-stream_loop', '-1', '-i', V3.TLO, '-i', V3.G, '-i', V3.PAP, '-i', V3.G2]
    a_bez = os.path.join(tmp, 'a_bez.wav')
    run(['ffmpeg', '-v', 'error', '-y'] + base + ['-filter_complex', ';'.join(fl) + ';[0]' + ''.join(lab) +
         f'amix=inputs={len(lab) + 1}:normalize=0:duration=first,alimiter=limit=0.9:level=0[a]', '-map', '[a]', a_bez])
    jg = 10 ** (V3.JING_DB / 20)
    a_muz = os.path.join(tmp, 'a_muz.wav')
    run(['ffmpeg', '-v', 'error', '-y', '-i', a_bez, '-i', JING, '-filter_complex',
         f'[1]aresample=48000,volume={jg:.6f},afade=t=in:d=0.02,afade=t=out:st=3.9:d=0.1,apad[j];[0][j]amix=inputs=2:normalize=0:duration=first[a]',
         '-map', '[a]', '-c:a', 'pcm_f32le', a_muz])
    run(['ffmpeg', '-v', 'error', '-y', '-i', SRC, '-i', a_muz, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac',
         '-b:a', '192k', '-t', str(T), '-movflags', '+faststart', OUT + '.mp4'])
    j = json.load(open(V3.OUT + '.json'))
    j.update(plik=os.path.basename(OUT) + '.mp4', wersja='v5', skrypt='media/wstawkaT10/montaz/zloz_T10_v5.py', obraz='strumien wideo z v3 (kopia)',
             bez_muzyki=V3.BEZ, decyzja='ECHO-192, ECHO-193')
    j['dzingiel'] = dict(j['dzingiel'], plik=JING, rampa_wejscia_s=0.02)
    json.dump(j, open(OUT + '.json', 'w'), ensure_ascii=False, indent=1)
    print('OK', OUT + '.mp4')


if __name__ == '__main__':
    main()
