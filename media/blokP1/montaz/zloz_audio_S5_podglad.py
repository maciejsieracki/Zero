#!/usr/bin/env python3
"""PODGLAD sceny 5 (dawny P1): audio pod przyciete klipy. Pelne audio bloku P1 (E01) pod karty ujec KARTY_UJEC_P1.md (134 s, 19 klipow).
Kwestie wstawione tak, by mowa zaczynala sie dokladnie na poczatku okna ust z karty.
Efekty na czasach z kart (do korekty na zmierzonych klatkach po wygenerowaniu wideo).
Uruchamiac z katalogu repozytorium: python3 -I media/blokP1/audio/zloz_audio_P1.py"""
import json, subprocess, os
H='media/elevenlabs_historia/'; N='media/elevenlabs_nowe/'; OUT='media/blokP1/montaz/'
# PODGLAD sceny 5 (ECHO-135): dlugosci = przyciete klipy z montazu; UJ3-06/07 do 8,25 s (picie od 8,5 s),
# UJ3-09 do 5,3 s (blad drzwi od 5,4 s). OFF = przesuniecie kwestii do zmierzonego ruchu ust (co 0,25 s).
UJ=[('UJ3-01',4),('UJ3-02',9),('UJ3-03',6),('UJ3-04',7),('UJ3-05',5),('UJ3-06/07',10),('UJ3-08',12),('UJ3-09',7),
    ('UJ3-10',6),('UJ3-11',8),('UJ3-12',5),('UJ3-13',12),('UJ3-14',6),('UJ3-15',7),('UJ3-16',9),('UJ3-17',4),
    ('UJ3-18',6),('UJ3-19',6),('UJ3-20',5)]
# ECHO-138: nowe klipy 06/07_v2, 08_v2, 09_v2, 13_v2, 15_v2, 16_v2 - OFF z pomiaru ust co 0,25 s
OFF={'UJ3-03':0.5,'UJ3-04':0.25,'UJ3-06/07':1.75,'UJ3-08':1.0,'UJ3-11':0.5,'UJ3-12':0.5,'UJ3-14':1.5,'UJ3-15':0.25,'UJ3-16':0.0}
START={}; t=0
for u,d in UJ: START[u]=t; t+=d
TOTAL=t
# (id, postac, plik, poczatek mowy w pliku [s], ujecie, poczatek okna ust w klipie [s])
KW=[('E01-P1-001','VERA',H+'037_1795782942_SqYxswpn1mk9xEOsveEG.mp3',0.17,'UJ3-02',2.00),
    ('E01-P1-002','STUDENTKA',H+'043_1795782952_4Oyd1yhyPIxNnwHnRtD0.mp3',0.01,'UJ3-03',1.50),
    ('E01-P1-003','VERA',N+'E01_P1_vera/E01-P1-003_VERA_dziekuje_bardzo_take2.mp3',0.13,'UJ3-04',1.50),  # ECHO-115: neutralnie, bez powtorzenia
    ('E01-P1-004','DABROWSKI',N+'E01_P1_dabrowski/E01-P1-004_DABROWSKI_Vera_Strand_przyciete.mp3',0.04,'UJ3-06/07',4.00),
    ('E01-P1-005','VERA',H+'041_1795782950_UePv0087Q941YxQcLS5s.mp3',0.06,'UJ3-08',1.50),
    ('E01-P1-006','DABROWSKI',H+'036_1795782941_qbR1zaKSHbOnZrItu4jk.mp3',0.12,'UJ3-09',2.00),
    ('E01-P1-007','DABROWSKI',N+'E01_P1_dabrowski/E01-P1-007_DABROWSKI_Czytalem_propozycje_przyciete.mp3',0.18,'UJ3-11',2.50),
    ('E01-P1-008','VERA',H+'048_1795782970_0oKDRbBjLwjawRzqKM4L.mp3',0.18,'UJ3-12',1.50),
    ('E01-P1-009','DABROWSKI',H+'049_1795782979_Zw1zmrYntr3J3HLQtCJW.mp3',0.04,'UJ3-13',1.50),
    ('E01-P1-010','VERA',H+'046_1795782959_V4s1JwppYkpxWFTjffjw.mp3',0.10,'UJ3-14',1.50),
    ('E01-P1-011','DABROWSKI',H+'045_1795782956_t8AwcpfIeDRE0LQS2UTy.mp3',0.10,'UJ3-15',2.00),
    ('E01-P1-012','VERA',N+'E01_P1_vera/E01-P1-012_VERA_tata_z_Polski_take2.mp3',0.04,'UJ3-16',1.50),  # ECHO-147: 'Uczylam sie przed wyjazdem. Poza tym moj tata pochodzi z Polski.' (4,27 s, okno ust 1,5-6,25)
    ('E01-P1-013','DABROWSKI',N+'E01_P1_dabrowski/E01-P1-013_DABROWSKI_zaczynamy_spokojnie_take2.mp3',0.10,'UJ3-18',1.50)]  # ECHO-118: spokojnie, take2 wybrany przez wlasciciela
E2=N+'efekty/'; D='media/dzwieki_dodatkowe/'; K='media/blokP1/audio/efekty_syntetyczne/'; F='media/elevenlabs_nowe/efekty_S5/'
# (opis, plik, moment zdarzenia w pliku [s], ujecie, moment w klipie [s], glosnosc)
EF=[('pukniecie 1',K+'pukniecie.wav',0.0,'UJ3-05',3.6,0.5),('pukniecie 2',K+'pukniecie.wav',0.0,'UJ3-05',3.9,0.5),
    ('pukniecie 3',K+'pukniecie.wav',0.0,'UJ3-05',4.2,0.5),
    ('klamka i otwieranie drzwi',E2+'S2_drzwi_otwarcie.mp3',0.30,'UJ3-06/07',1.0,0.35),
    ('zamkniecie drzwi',E2+'S2_drzwi_zamkniecie.mp3',0.07,'UJ3-10',2.4,0.5),
    ('kubek na blacie',K+'kubek.wav',0.0,'UJ3-10',3.3,0.35),
    ('szelest papierow',E2+'S2_teczka_papiery.mp3',0.77,'UJ3-11',0.5,0.35),
    ('szelest papierow 2',E2+'S2_teczka_papiery.mp3',0.77,'UJ3-11',1.4,0.3),
    # ECHO-143: nowe efekty ElevenLabs (bez pstrykniec), timing z klatek co 0.1-0.25 s
    ('fotel na kolkach odsuniecie',F+'S5_fotel_kolka_odsuniecie_v2.mp3',0.05,'UJ3-18',4.0,0.45),
    ('fotel siadanie',F+'S5_fotel_siadanie_v2.mp3',0.05,'UJ3-18',4.6,0.5),
    ('fotel na kolkach przysuniecie',F+'S5_fotel_kolka_przysuniecie_v2.mp3',0.05,'UJ3-18',5.4,0.5),
    ('plecak o podloge',F+'S5_plecak_podloga_v1.mp3',0.05,'UJ3-19',1.3,0.4),
    ('krzeslo drewniane szuranie',F+'S5_krzeslo_drewniane_szuranie_v2.mp3',0.05,'UJ3-19',1.65,0.35),
    ('krzeslo drewniane siadanie',F+'S5_krzeslo_drewniane_siadanie_v1.mp3',0.05,'UJ3-19',3.05,0.5),
    ('krzeslo drewniane dosuwanie',F+'S5_krzeslo_drewniane_dosuwanie_v1.mp3',0.05,'UJ3-19',3.6,0.35),
    ('zeszyt na blat',F+'S5_zeszyt_na_blat_v2.mp3',0.05,'UJ3-19',5.5,0.5),
    ('kartki na blacie',E2+'S2_teczka_papiery.mp3',0.77,'UJ3-20',1.25,0.25),
    ('pioro pisanie',F+'S5_pioro_pisanie_v2.mp3',0.05,'UJ3-20',3.0,0.0105),
    ('pioro pisanie cd',F+'S5_pioro_pisanie_v1.mp3',0.05,'UJ3-20',4.3,0.009)]
TLA=[('media/elevenlabs_projekt/tla/S3_tlo_korytarz_uczelni_2026-11-27T12-35-42.mp3',0,START['UJ3-10'],0.6),
     ('media/elevenlabs_projekt/tla/S3_tlo_gabinet_2026-11-27T12-35-42.mp3',START['UJ3-10'],TOTAL,0.35)]

def run(a): subprocess.run(a,check=True)
def synt():
    os.makedirs(K,exist_ok=True)
    S={'pukniecie.wav':"aevalsrc='(sin(2*PI*190*t)+0.6*sin(2*PI*410*t)+0.5*(random(0)-0.5))*exp(-55*t)':s=48000:d=0.18",
       'kubek.wav':"aevalsrc='(0.7*sin(2*PI*240*t)+0.3*(random(0)-0.5))*exp(-45*t)+0.25*sin(2*PI*1900*t)*exp(-30*t)':s=48000:d=0.3",
       'plecak.wav':"aevalsrc='(random(0)-0.5)*exp(-14*t)*(1-exp(-200*t))':s=48000:d=0.45",
       'notatnik.wav':"aevalsrc='(0.5*sin(2*PI*150*t)+(random(0)-0.5))*exp(-35*t)':s=48000:d=0.2",
       'dlugopis.wav':"aevalsrc='0.25*(random(0)-0.5)*(0.6+0.4*sin(2*PI*7*t))':s=48000:d=2.5"}
    F={'pukniecie.wav':'lowpass=f=1800','kubek.wav':'lowpass=f=4000','plecak.wav':'lowpass=f=900',
       'notatnik.wav':'lowpass=f=1500','dlugopis.wav':'highpass=f=2500,lowpass=f=7000,volume=0.5'}
    for n,s in S.items(): run(['ffmpeg','-v','error','-y','-f','lavfi','-i',s,'-af',F[n],K+n])
def main():
    ins=['-f','lavfi','-t',str(TOTAL),'-i','anullsrc=r=48000:cl=stereo']; fl=[]; lab=['[0]']; i=1; oś=[]
    for f,a,b,v in TLA:
        ins+=['-stream_loop','-1','-i',f]
        fl.append(f'[{i}]atrim=0:{b-a},asetpts=PTS-STARTPTS,highpass=f=120,aresample=48000,volume={v},afade=t=in:d=1,afade=t=out:st={b-a-1}:d=1,adelay={int(a*1000)}|{int(a*1000)}[t{i}]'); lab.append(f'[t{i}]'); i+=1
    for k,p,f,on,u,w in KW:
        w=w+OFF.get(u,0); st=START[u]+w-on
        ins+=['-i',f]; fl.append(f'[{i}]highpass=f=70,aresample=48000,pan=stereo|c0=c0|c1=c0,volume=0.8,adelay={int(st*1000)}|{int(st*1000)}[k{i}]'); lab.append(f'[k{i}]')
        oś.append({'rodzaj':'kwestia','id':k,'postac':p,'plik':f,'ujecie':u,'start_pliku_s':round(st,3),'mowa_od_s':round(START[u]+w,3)}); i+=1
    for o,f,on,u,w,v in EF:
        st=max(0,START[u]+w-on)
        ins+=['-i',f]; fl.append(f'[{i}]aresample=48000,pan=stereo|c0=c0|c1=c0,volume={v},adelay={int(st*1000)}|{int(st*1000)}[e{i}]'); lab.append(f'[e{i}]')
        oś.append({'rodzaj':'efekt','opis':o,'plik':f,'ujecie':u,'zdarzenie_s':round(START[u]+w,3)}); i+=1
    fl.append(''.join(lab)+f'amix=inputs={len(lab)}:normalize=0:duration=first,alimiter=limit=0.9[a]')
    run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(fl),'-map','[a]','-c:a','pcm_s16le',OUT+'S5_audio_podglad.wav'])
    run(['ffmpeg','-v','error','-y','-i',OUT+'S5_audio_podglad.wav','-c:a','libmp3lame','-b:a','192k',OUT+'S5_audio_podglad.mp3'])
    json.dump({'opis':'Pelne audio bloku P1 pod KARTY_UJEC_P1.md','dlugosc_s':TOTAL,
               'ujecia':[{'ujecie':u,'start_s':START[u],'dlugosc_s':d} for u,d in UJ],'zdarzenia':oś},
              open(OUT+'S5_audio_podglad.json','w'),ensure_ascii=False,indent=1)
    print('dlugosc',TOTAL)
main()
