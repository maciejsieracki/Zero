#!/usr/bin/env python3
"""Scena z Karolina i Michalem: audio v9 (ECHO-146) pod K02_v2 + K04_v2 (przytulenie, 22 s).
K04_v2: kwestie BEZ przyspieszania (tempo 1.0), start = okno ust z promptu/pomiaru - poczatek mowy w pliku.
K05-K0708 bez zmian wzgledem v8, przesuniete o +2 s. Calosc 78,5 s."""
import sys; sys.path.insert(0,'narzedzia')
import zloz_audio_scen as Z
H=Z.hist; T=Z.T; PH=Z.PHONE
K04,K05,K06,K07=19,41,63,68.5
# okna ust w K04_v2 (s od poczatku klipu) i poczatek mowy w pliku (pomiar RMS)
W={6:(0.50,0.18),8:(3.30,0.13),12:(8.00,0.14),16:(11.90,0.09)}
def dl(n,start,tempo,who,**k):
    return dict(path=H(n),start=start,tempo=tempo,kind='dialog',who=who,target=(-12 if n in Z.OVERRIDE else None),**k)
def nat(n,who): w,o=W[n]; return dl(n,K04+w-o,1.0,who)
ev=[
 nat(6,'KAROLINA'), nat(8,'MICHAL'), nat(12,'KAROLINA'), nat(16,'MICHAL'),
 Z.fx('S1_smiech_Karolina_krotki_delikatny',K04+16.0,target=-14),
 dict(path='media/elevenlabs_nowe/Michal_smiech_delikatny_takeA.mp3',start=K04+17.3,target=-17),
 Z.fx('S1_telefon_wibracja',K04+20.2,target=-12),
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
Z.build('media/scena1/SCENA1_audio_pod_wideo_v9.mp3',78.5,T+'S1_tlo_ulica_Warszawa_tramwaj_2026-11-27T14-20-08.mp3',-4,[],ev)
