#!/usr/bin/env python3
"""Scena 1: audio dopasowane do WIDEO (Seedance), ECHO-088.
Czasy poczatku kwestii z pomiaru ruchu ust i mowy Seedance w klipach K04-K06 (media/scena1/wideo).
Kwestie ElevenLabs sa przyspieszane (atempo) tak, by miescily sie w oknie ruchu ust."""
import sys; sys.path.insert(0,'narzedzia')
import zloz_audio_scen as Z
H=Z.hist; T=Z.T; PH=Z.PHONE
K04,K05,K06,K07=19,39,61,66.5
def dl(n,start,tempo,who,**k):
    return dict(path=H(n),start=start,tempo=tempo,kind='dialog',who=who,target=(-12 if n in Z.OVERRIDE else None),**k)
ev=[
 dl(6, K04+0.40,1.30,'KAROLINA'),
 dl(8, K04+2.60,1.25,'MICHAL'),
 dl(12,K04+7.05,1.15,'KAROLINA'),
 dl(16,K04+10.60,1.17,'MICHAL'),
 Z.fx('S1_smiech_Karolina_krotki_delikatny',K04+14.3,target=-14),
 dict(path='media/elevenlabs_nowe/Michal_smiech_delikatny_takeA.mp3',start=K04+15.7,target=-17),
 Z.fx('S1_telefon_wibracja',K04+18.8,target=-12),
 dl(7, K05+1.92,1.30,'KAROLINA',trim=1.75,fade_out=0.15),
 dl(14,K05+3.10,1.30,'MICHAL'),
 dl(11,K05+6.50,1.00,'KAROLINA'),
 dl(18,K05+9.30,1.20,'MARTA',filt=PH,trim=2.0,fade_out=0.25),
 dl(13,K05+11.05,1.25,'KAROLINA'),
 dl(10,K05+14.80,1.00,'MARTA',filt=PH),
 dl(9, K06+0.40,1.20,'MICHAL'),
 dl(17,K06+3.90,1.30,'KAROLINA'),
 Z.fx('S1_smiech_Karolina_krotki_delikatny',K07+2.4,target=-14),
]
Z.build('media/scena1/SCENA1_audio_pod_wideo_v6.mp3',76.5,T+'S1_tlo_ulica_Warszawa_tramwaj_2026-11-27T14-20-08.mp3',-4,[],ev)
