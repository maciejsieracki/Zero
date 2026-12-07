#!/usr/bin/env python3
"""Scena z Karolina i Michalem: audio v10 pod obraz v20 (K04_v2 tempo naturalne). Tylko starty / glosnosc / fade, bez zmian tempa w K04.
Pomiar obrazu v20 (zblizenia ust co 1/8 s, t = 19 + n/8) - pierwsza / ostatnia klatka z otwartymi ustami:
  Karolina 'Skad ty...'           19,875 - 22,125 (zamkniete 22,25)
  Michal 'Mama kupila...'         22,875 - 25,000 (zamkniete 25,125)
  Michal 'Powiedzialem...'        26,875 - 28,000 (zamkniete 28,125)
  Karolina 'Mikolaj przynosi...'  28,875 - 32,250 (zamkniete 32,375)
  Michal 'A mi przynosi...'       33,125 - 36,875 (zamkniete 37,000)
v9 zaczynalo 4 z 5 kwestii 0,1-0,33 s za pozno (mowa przy zamknietych ustach na koncu).
Start pliku = start ust - poczatek mowy w pliku (obwiednia RMS: 006 0,18; cz1 0,18; cz2 0,17; 012 0,13; 016 0,08).
Smiech Karoliny = przymkniecie oczu / pochylenie glowy 37,8; smiech Michala = zamkniecie oczu 38,3 (potem bierze ja za reke 38,9-39,6);
wibracja = rozswietlenie ekranu telefonu 41,15 (pomiar jasnosci ekranu).
Glosnosc: kwestie na ekranie ok. -26 LUFS, Marta przez telefon ok. -28 LUFS (v9: rozrzut -20,6 ... -36,3; Michal 'Powiedzialem' = poziom tla).
Wibracja z -14 do ok. -22 LUFS. K05-K0708: czasy jak v9/v8 (wzgledem klipu bez zmian)."""
import sys; sys.path.insert(0,'narzedzia')
import zloz_audio_scen as Z
H=Z.hist; T=Z.T; PH=Z.PHONE
K04L=24.583
K04,K05=19,19+K04L
K06=K05+22; K07=K06+5.5; TOTAL=K07+10
NP='media/elevenlabs_nowe/E01_S1_przytulenie/'
def dl(n,start,tempo,who,gain,**k):
    return dict(path=H(n),start=start,tempo=tempo,kind='dialog',who=who,gain=gain,**k)
ev=[
 dl(6, 19.875-0.18,1.0,'KAROLINA',-5.4),
 dict(path=NP+'E01-S1_MICHAL_mama_kupila_cz1.mp3',start=22.875-0.18,tempo=1.0,kind='dialog',who='MICHAL',gain=4.6),
 dict(path=NP+'E01-S1_MICHAL_powiedzialem_ze_ladny_cz2.mp3',start=26.875-0.17,tempo=1.0,kind='dialog',who='MICHAL',gain=10.3),
 dl(12,28.875-0.13,1.0,'KAROLINA',0.3),
 dl(16,33.125-0.08,1.0,'MICHAL',6.5),
 Z.fx('S1_smiech_Karolina_krotki_delikatny',37.80-0.02,target=-14),
 dict(path='media/elevenlabs_nowe/Michal_smiech_delikatny_takeA.mp3',start=38.30,target=-17,fade_in=0.02),
 Z.fx('S1_telefon_wibracja',41.15,target=-20,fade_in=0.01),
 dl(7, K05+1.80,1.30,'KAROLINA',5.2,trim=1.75,fade_out=0.15),
 dl(14,K05+3.46,1.40,'MICHAL',12.8,fade_out=0.05),
 dl(11,K05+6.71,1.20,'KAROLINA',-1.8),
 dl(18,K05+9.30,1.20,'MARTA',-1.0,filt=PH,trim=2.0,fade_out=0.25),
 dl(13,K05+11.20,1.25,'KAROLINA',-1.9),
 dl(10,K05+14.80,1.00,'MARTA',8.2,filt=PH),
 dl(9, K06+0.08,1.00,'MICHAL',4.0),
 dl(17,K06+3.68,1.30,'KAROLINA',3.3),
 Z.fx('S1_smiech_Karolina_krotki_delikatny',K07+2.4,target=-14),
]
if __name__=='__main__':
    Z.build('media/scena1/SCENA1_audio_pod_wideo_v10.mp3',TOTAL,T+'S1_tlo_ulica_Warszawa_tramwaj_2026-11-27T14-20-08.mp3',-4,[],ev)
