#!/usr/bin/env python3
"""Pomiar S6 v3 vs v2 (ECHO-185): tlo poza kwestiami/efektami, mowa w oknach kwestii, start rampy muzyki. Z katalogu repozytorium."""
import json, subprocess, numpy as np
def dec(p): return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','48000','-f','f32le','-']),np.float32).astype(float)
R='media/scena5/montaz/'; F='media/E01_ADAM_sceny_finalne/E01_SCENA06_ADAM_PSE_Marta_i_Karolina_'
v2=dec(R+'SCENA6_v2_bez_muzyki.mp4'); v3=dec(R+'SCENA6_v3_bez_muzyki.mp4'); n=min(len(v2),len(v3)); v2,v3=v2[:n],v3[:n]
os3=json.load(open(R+'S6_os_v3.json')); ev=os3['zdarzenia']
busy=np.zeros(n,bool); sp=np.zeros(n,bool)
for e in ev:
    if e['rodzaj']=='kwestia':
        d=e['czas_pliku_do_s']-e['czas_pliku_od_s']; a,b=e['start_s'],e['start_s']+d
        sp[int(a*48000):int(b*48000)]=1
    else: a,b=e['start_s'],e['koniec_s']
    busy[max(0,int((a-0.3)*48000)):int((b+0.3)*48000)]=1
busy[:int(2*48000)]=1; busy[-int(2.5*48000):]=1
def db(x): return 10*np.log10(np.mean(x**2)+1e-20)
q=~busy; print('tlo (bez kwestii i efektow) %.1f s: v2 %.2f v3 %.2f roznica %.2f dB'%(q.sum()/48000,db(v2[q]),db(v3[q]),db(v3[q])-db(v2[q])))
# dialog: regresja v3 na v2 w oknach mowy nie da sie rozdzielic; uzyj roznicy: d=v2-v3 = (1-g)*tlo -> odejmij tlo
g=10**(-6/20); tlo2=(v2-v3)/(1-g); dial2=v2-tlo2; dial3=v3-g*tlo2
print('tlo v2 w oknach mowy %.2f dB, mowa v2 %.2f dB'%(db(tlo2[sp]),db(v2[sp])))
print('mowa (okna kwestii) v2 %.2f v3 %.2f roznica %.3f dB; skladowa nie-tlo v2 vs v3 %.3f dB'%(db(v2[sp]),db(v3[sp]),db(v3[sp])-db(v2[sp]),db(dial3[sp])-db(dial2[sp])))
# rampa muzyki w gotowym v3 vs v2: muzyka = final - bez_muzyki
for v in ('v2','v3'):
    fin=dec(F+v+'.mp4'); bez=dec(R+'SCENA6_%s_bez_muzyki.mp4'%v); k=min(len(fin),len(bez)); m=fin[:k]-bez[:k]
    fr=480; e=10*np.log10((m[:k//fr*fr].reshape(-1,fr)**2).mean(1)+1e-20)
    pk=np.median(e[200:500])
    print(v,'muzyka: pierwsze >-60 dBFS %.2f s; osiaga poziom (-1 dB od mediany 2-5 s) %.2f s; mediana 2-5 s %.1f dB; 0.87 s %.1f, 1.12 s %.1f, 1.37 s %.1f'%(np.argmax(e>-60)/100,np.argmax(e>pk-1)/100,pk,e[87],e[112],e[137]))
