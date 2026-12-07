#!/usr/bin/env python3
"""ECHO-146: K04_v2 - Seedance skrocil okna mowy wzgledem nagran ElevenLabs. Zamiast przyspieszac glos,
SPOWALNIAMY OBRAZ tylko w oknach mowy (kamera statyczna), tak by dlugosc ruchu ust = naturalna dlugosc kwestii.
Okna ust = mowa Seedance (STT, ta sama sciezka co usta). Wynik: media/scena1/wideo/S1-K04_v2_tempo_naturalne.mp4 + mapa czasu (json)."""
import json, subprocess
SRC='media/scena1/wideo/S1-K04_v2.mp4'; OUT='media/scena1/wideo/S1-K04_v2_tempo_naturalne.mp4'
# (poczatek, koniec segmentu w klipie Seedance, mnoznik dlugosci)
SEG=[(0,0.9,1),(0.9,2.9,1.3),(2.9,3.3,1),(3.3,5.1,1.34),(5.1,6.6,1),(6.6,7.8,1.21),(7.8,8.4,1),
     (8.4,11.3,1.28),(11.3,12.1,1),(12.1,15.7,1.07),(15.7,22.048,1)]
def mapa(t):
    n=0
    for a,b,f in SEG:
        if t<=b: return n+(t-a)*f
        n+=(b-a)*f
    return n
if __name__=='__main__':
    f=[];lab=''
    for i,(a,b,k) in enumerate(SEG):
        f.append(f'[0:v]trim={a}:{b},setpts=(PTS-STARTPTS)*{k}[s{i}]'); lab+=f'[s{i}]'
    f.append(f'{lab}concat=n={len(SEG)}:v=1:a=0,fps=24,format=yuv420p[v]')
    subprocess.run(['ffmpeg','-v','error','-y','-i',SRC,'-filter_complex',';'.join(f),'-map','[v]','-an','-c:v','libx264','-crf','18',OUT],check=True)
    print('dlugosc', round(mapa(22.048),3))
