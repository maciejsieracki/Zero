#!/usr/bin/env python3
"""Montaz wstawki T-10 v6 (ZERO-E01-T10-WIDEO-010 runda 6; ECHO-194). Koszt 0. Zmiany wzgledem v5 (reszta identyczna):
 1. Pasek "WHO — POSIEDZENIE KRYZYSOWE" tylko do ciecia na UJ6-03 (klatka 402 = 16,750 s); od zblizenia do konca bez paska.
 2. Koniec: ciecie w UJ6-04 przed poczatkiem obrotu glowy (pomiar_obrotu_T10_UJ604.py): pierwsza klatka ruchu twarzy =
    klatka 45 klipu (1,875 s); zostaja klatki 0-44 (odwrocenie i odlozenie kartki, wzrok przed siebie). UJ6-04 zaczyna sie
    na klatce 563 wstawki -> koniec na klatce 608 = 25,333 s. Ujecia nie sa przesuwane ani zwalniane (oś jak v3-v5).
 Dzwiek: mowa i dzingiel jak v5 (dzingiel v2a, -18,8 dB, rampa 20 ms); tlo studia wyciszone 0,4 s do ciecia; szelest
 odlozenia (plik 1,05-1,36 s, uderzenie 1,15-1,30 s) caly przed cieciem (konczy sie 25,33 s), bez wyciszania.
Uzycie: python3 -I media/wstawkaT10/montaz/zloz_T10_v6.py"""
import json, os, subprocess, sys, tempfile
sys.path.insert(0, 'media/wstawkaT10/montaz')
import zloz_T10_v3 as V3

FPS, W, H = V3.FPS, V3.W, V3.H
JING = 'media/muzyka/E01/E01_M_wstawkaT10_dzingiel_TV_v2a.mp3'
OUT = 'media/E01_ADAM_sceny_finalne/E01_WSTAWKA_T10_ADAM_serwis_TV_v6'
BEZ = 'media/wstawkaT10/montaz/T10_v6_bez_muzyki.mp4'
OS = 'media/wstawkaT10/montaz/T10_os_v6.json'
F_UJ603 = 402            # pierwsza klatka UJ6-03 w wstawce (114 + 288)
F_UJ604 = 563            # pierwsza klatka UJ6-04 (402 + 161)
K_OBROT = 45             # pierwsza klatka obrotu glowy w klipie UJ6-04 (pomiar)
NF = F_UJ604 + K_OBROT   # 608 klatek
T = NF / FPS             # 25,333 s
PAP2 = (1.05, 1.36, V3.PAP2[2], V3.PAP2[3])
FADE_TLO = 0.4


def main():
    tmp = tempfile.mkdtemp(prefix='t10v6_'); run = V3.run; ms = lambda s: int(round(s * 1000))
    png = os.path.join(tmp, 'pasek.png'); V3.pasek(png)
    parts = []
    a, b, L = V3.U1; q = os.path.join(tmp, 'u1.mp4')
    run(['ffmpeg', '-v', 'error', '-y', '-i', V3.V + 'UJ6-01_v1.mp4', '-filter_complex',
         f'[0]fps={FPS},trim={a}:{b},setpts=PTS-STARTPTS,split=2[f][r0];[r0]reverse[r];[f][r]concat=n=2,split=2[c1][c2];'
         f'[c1][c2]concat=n=2,scale={W}:{H},setsar=1[o]', '-map', '[o]', '-frames:v', str(round(L * FPS)),
         '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', q])
    parts.append(q)
    for i, (u, f, sp, a, b, st) in enumerate(V3.SHOTS):
        q = os.path.join(tmp, f'{i}.mp4'); n = round((b - a) * FPS)
        run(['ffmpeg', '-v', 'error', '-y', '-i', V3.V + f, '-vf',
             (f'setpts={sp}*PTS,{V3.MCI},' if sp != 1.0 else f'fps={FPS},') + f'trim={a}:{b + 1},setpts=PTS-STARTPTS,scale={W}:{H},setsar=1',
             '-an', '-frames:v', str(n), '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', q])
        parts.append(q)
    lst = os.path.join(tmp, 'l.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    raw = os.path.join(tmp, 'raw.mp4'); run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', raw])
    vid = os.path.join(tmp, 'v.mp4')
    run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-loop', '1', '-framerate', str(FPS), '-i', png, '-filter_complex',
         f"[0][1]overlay=0:0:shortest=1:enable='lt(n,{F_UJ603})',format=yuv420p[o]", '-map', '[o]', '-frames:v', str(NF),
         '-c:v', 'libx264', '-crf', '18', '-preset', 'slow', '-pix_fmt', 'yuv420p', vid])
    fl = [f'[1]atrim=0:{T},asetpts=PTS-STARTPTS,aresample=48000,volume={V3.TLO_V},afade=t=in:d=0.3,afade=t=out:st={T - FADE_TLO:.3f}:d={FADE_TLO}[tlo]']
    lab = ['[tlo]']
    for k, (a, b, st, v) in enumerate((V3.PAP1, PAP2)):
        fl.append(f'[3]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,volume={v},afade=t=in:d=0.03,afade=t=out:st={b - a - 0.06:.2f}:d=0.06,adelay={ms(st)}|{ms(st)}[p{k}]')
        lab.append(f'[p{k}]')
    for i, (src, a, b, st, v) in enumerate(V3.VOICE):
        idx = 2 if src == V3.G else 4
        fl.append(f'[{idx}]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,volume={v},aformat=channel_layouts=stereo,adelay={ms(st)}|{ms(st)}[g{i}]')
        lab.append(f'[g{i}]')
    base = ['-f', 'lavfi', '-t', f'{T:.4f}', '-i', 'anullsrc=r=48000:cl=stereo', '-stream_loop', '-1', '-i', V3.TLO, '-i', V3.G, '-i', V3.PAP, '-i', V3.G2]
    a_bez = os.path.join(tmp, 'a_bez.wav')
    run(['ffmpeg', '-v', 'error', '-y'] + base + ['-filter_complex', ';'.join(fl) + ';[0]' + ''.join(lab) +
         f'amix=inputs={len(lab) + 1}:normalize=0:duration=first,alimiter=limit=0.9:level=0[a]', '-map', '[a]', a_bez])
    jg = 10 ** (V3.JING_DB / 20)
    a_muz = os.path.join(tmp, 'a_muz.wav')
    run(['ffmpeg', '-v', 'error', '-y', '-i', a_bez, '-i', JING, '-filter_complex',
         f'[1]aresample=48000,volume={jg:.6f},afade=t=in:d=0.02,afade=t=out:st=3.9:d=0.1,apad[j];[0][j]amix=inputs=2:normalize=0:duration=first[a]',
         '-map', '[a]', '-c:a', 'pcm_f32le', a_muz])
    for a, o in ((a_bez, BEZ), (a_muz, OUT + '.mp4')):
        run(['ffmpeg', '-v', 'error', '-y', '-i', vid, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac',
             '-b:a', '192k', '-t', f'{T:.4f}', '-movflags', '+faststart', o])
    os3 = json.load(open(V3.OS))
    os3['ujecia'][-1].update(do_s=round(T, 3), wycinek_klipu_s=[0.0, round(K_OBROT / FPS, 3)], uwaga='ciecie przed obrotem glowy (klatka 45 klipu)')
    os3.update(opis='Wstawka T-10 v6: os montazu (ZERO-E01-T10-WIDEO-010 runda 6, ECHO-194)', dlugosc_s=round(T, 3), klatek=NF,
               pasek=dict(os3['pasek'], do_s=round(F_UJ603 / FPS, 3), do_klatki=F_UJ603),
               dzingiel=dict(os3['dzingiel'], plik=JING, rampa_wejscia_s=0.02),
               tlo=dict(os3['tlo'], wyciszenie_do_ciecia_s=[round(T - FADE_TLO, 3), round(T, 3)]),
               szelest=[os3['szelest'][0], dict(os3['szelest'][1], wycinek_s=[PAP2[0], PAP2[1]], koniec_s=round(PAP2[2] + PAP2[1] - PAP2[0], 3))])
    json.dump(os3, open(OS, 'w'), ensure_ascii=False, indent=1)
    json.dump(dict(plik=os.path.basename(OUT) + '.mp4', temat='ZERO-E01-T10-WIDEO-010', wersja='v6', decyzja='ECHO-194', os=OS, bez_muzyki=BEZ,
                   skrypt='media/wstawkaT10/montaz/zloz_T10_v6.py', **{k: os3[k] for k in ('dlugosc_s', 'pasek', 'dzingiel', 'tlo')}),
              open(OUT + '.json', 'w'), ensure_ascii=False, indent=1)
    print('OK', OUT + '.mp4', round(T, 3))


if __name__ == '__main__':
    main()
