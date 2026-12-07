#!/usr/bin/env python3
"""Scena z Karolina i Michalem: audio v9 (ECHO-146) pod K02_v2 + K04_v2 (przytulenie, 22 s).
K04_v2: kwestie BEZ przyspieszania (tempo 1.0), start = okno ust z promptu/pomiaru - poczatek mowy w pliku.
K05-K0708 bez zmian wzgledem v8, przesuniete o +2 s. Calosc ok. 81,1 s."""
import sys; sys.path.insert(0,'narzedzia')
import zloz_audio_scen as Z
H=Z.hist; T=Z.T; PH=Z.PHONE
K04L=24.583
K04,K05=19,19+K04L
K06=K05+22; K07=K06+5.5; TOTAL=K07+10
# K04_v2 po spowolnieniu obrazu w oknach mowy (narzedzia/k04_v2_naturalne_tempo.py, mapa czasu):
# poczatek mowy = poczatek mowy Seedance po przeliczeniu; (s w klipie, poczatek mowy w pliku)
NP='media/elevenlabs_nowe/E01_S1_przytulenie/'
def dl(n,start,tempo,who,**k):
    return dict(path=H(n),start=start,tempo=tempo,kind='dialog',who=who,target=(-12 if n in Z.OVERRIDE else None),**k)
ev=[
 dl(6, K04+1.16-0.18,1.0,'KAROLINA'),
 dict(path=NP+'E01-S1_MICHAL_mama_kupila_cz1.mp3',start=K04+4.11-0.13,tempo=1.0,kind='dialog',who='MICHAL'),
 dict(path=NP+'E01-S1_MICHAL_powiedzialem_ze_ladny_cz2.mp3',start=K04+7.96-0.18,tempo=1.0,kind='dialog',who='MICHAL'),
 dl(12,K04+9.99-0.14,1.0,'KAROLINA'),
 dl(16,K04+14.46-0.09,1.0,'MICHAL'),
 Z.fx('S1_smiech_Karolina_krotki_delikatny',K04+18.53,target=-14),
 dict(path='media/elevenlabs_nowe/Michal_smiech_delikatny_takeA.mp3',start=K04+19.83,target=-17),
 Z.fx('S1_telefon_wibracja',K04+22.73,target=-12),
 dl(7, K05+1.80,1.30,'KAROLINA',trim=1.75,fade_out=0.15),
 dl(14,K05+3.46,1.40,'MICHAL'),
 dl(11,K05+6.71,1.20,'KAROLINA'),
 dl(18,K05+9.30,1.20,'MARTA',filt=PH,trim=2.0,fade_out=0.25),
 dl(13,K05+11.20,1.25,'KAROLINA'),
 dl(10,K05+14.80,1.00,'MARTA',filt=PH),
 dl(9, K06+0.08,1.00,'MICHAL'),
 dl(17,K06+3.68,1.30,'KAROLINA'),
 Z.fx('S1_smiech_Karolina_krotki_delikatny',K07+2.4,target=-14),
]
Z.build('media/scena1/SCENA1_audio_pod_wideo_v9.mp3',TOTAL,T+'S1_tlo_ulica_Warszawa_tramwaj_2026-11-27T14-20-08.mp3',-4,[],ev)
