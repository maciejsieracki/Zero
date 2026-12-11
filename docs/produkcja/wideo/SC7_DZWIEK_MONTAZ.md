# SC7 dzwiek i montaz

**Dzwiek: 28 z 29 ujec gotowych, brakuje 1: UJ8-09 (P2-006, glos Tomka zamiast Very; karta: BRAK AUDIO, czeka Q25/ECHO-201), 0 USD.** Miks v6 (kontrola koncowa PASS): `media/audio_scen/E01/E01_SCENA07_audio_v6.flac` i `.mp3`, 147,79 s, os `E01_SCENA07_os_v6.json` (24 kl/s, 29 ujec).

- 18 kwestii P2-001..018, z czego P2-006 (UJ8-09) bez wlasciwego glosu: wg karty (A0.2) plik to glos Tomka, nagranie Very czeka na Q25; pozostale 17 gotowe. Pliki w `media/audio_scen/E01/nagrania/`; Aga wariantem A (ECHO-212, 214).
- 26 efektow (smiech Agi i zabawa dziecka sa).
- Tlo: laboratorium 0-95,917 s, kuchnia 95,917-147,792 s; za sciana dziecko do ok. 115,14 s.
- Muzyka: wariant A, TM-02 w.2, w kuchni wersja od 91,917 s.
- Poziomy: mowa -20,6 LUFS ze scena (-20,5 bez muzyki), caly miks -21,8 LUFS, TP -1,3 dBTP, bez limitera. Cel -20,5 LUFS (ECHO-199).
- Ewentualne nagranie wszystkich 18 kwestii od nowa: 740 znakow, 0,059 USD za podejscie (ok. 0,18 USD za trzy).

## Montaz
Skrypt: `bash media/E01_sc7/montaz/zloz_sc7.sh [--dry-run]`. Tnie klipy `media/E01_sc7/wideo/<ID>.mp4` wg osi (in/out), sklada w 854x480, 24 kl/s, dokleja miks v6 i napis "WARSAW. 29 YEARS AGO" (0,5-4,5 s). Sprawdza TP <= -1 dBTP, mowa -20,5 +-0,5 LUFS, plik < 90 MB. Przejscia: ciecia proste, tlo i muzyka ciagle ponad ciecami (os v6).

Wyjscie robocze: `media/E01_sc7/montaz/E01_SCENA07_v1.mp4`. Plik do pokazania wlascicielowi: `media/E01_ADAM_do_testow/E01_SCENA07_ADAM_..._podglad_v1.mp4` (konwencja nazw jak sc. 5; 148 s w 480p to ok. 26-60 MB, limit 90 MB). Dostarczenie przez commit i push, nie przez Artifact.

Stan: dry-run OK (os, spec, audio zgodne); klipow wideo brak 29 z 29, wiec montazu nie wykonano.

## Kontrola synchronizacji
1. Po kazdym klipie: wykadry ust co 0,1 s, porownanie z oknami z planu; |Delta startu| <= 0,15 s.
2. Rozjazd poprawiac przesunieciem dzwieku, nigdy rozciaganiem.
3. Po miksie: ffprobe, volumedetect, ebur128; plik <= 90 MB.
4. Odsluch pelnej sceny z kontrola miejsc ciec i wejsc kwestii.
