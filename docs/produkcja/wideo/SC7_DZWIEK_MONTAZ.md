# SC7 dzwiek i montaz

**Dzwiek: 29 z 29 ujec gotowych (UJ8-09 ma nagranie Very `E01-P2-006_v2.mp3`, uzyte w miksie v6, ocena dogran: Vera 5/5; czeka tylko na decyzje wlasciciela Q25, ktora blokuje generowanie tego ujecia), 0 USD.** Miks v6 (kontrola koncowa PASS): `media/audio_scen/E01/E01_SCENA07_audio_v6.flac` i `.mp3`, 147,79 s, os `E01_SCENA07_os_v6.json` (24 kl/s, 29 ujec).

- 18 kwestii P2-001..018, wszystkie gotowe, takze P2-006 (UJ8-09): v2 glosem Very (stary plik 031 z glosem Tomka juz nieuzywany); Q25 to otwarta decyzja wlasciciela, nie brak nagrania. Pliki w `media/audio_scen/E01/nagrania/`; Aga wariantem A (ECHO-212, 214).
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

Przed odbiorem wypełnij [obowiązkowe testy E01](../CHECKLISTY_KONTROLI_E01.md#kontrola-ciaglosci), w tym W-34–38, A-28–32 i T-11–14. Brak ruchu ust wymaga korekty obrazu. Przesunięcie ścieżki stosuj wyłącznie przy potwierdzonym stałym przesunięciu.

1. Po kazdym klipie: wykadry ust co 0,1 s, porownanie z oknami z planu; |Delta startu| <= 0,15 s.
2. Rozjazd poprawiac przesunieciem dzwieku, nigdy rozciaganiem.
3. Po miksie: ffprobe, volumedetect, ebur128; plik <= 90 MB.
4. Odsluch pelnej sceny z kontrola miejsc ciec i wejsc kwestii.

## Kontrola po montażu sceny 7 · 14 grudnia 2026

Stosuj [§21 instrukcji wideo](INSTRUKCJA_unikanie_bledow_generowania_wideo.md#sc7-qc) i [odbiór klatek](../../../media/grafika_brief/INSTRUKCJA_WERYFIKACJI_ZDJEC.md). Wersje v12–v15 mają czasy liczone od zera przy 24 kl./s. Po zmianie osi przelicz zakresy. Sprawdź pełną scenę z miksem, potem każde cięcie z zapasem po obu stronach.

- UJ8-24 · utrzymaj naprawę wzrostu z v15. Porównaj położenie garnka i gest łyżką z 23 i 25.
- UJ8-28 · 131,50–138,50 s, koniec wyłączny. Wera gotuje także podczas obu fraz ojca. Sprawdź trzy postacie i rzeczywisty ruch w każdym ujęciu 27–29.
- W raporcie rozdziel przesunięcie audio, brak artykulacji oraz zasłonięte usta. Nie przesuwaj całej ścieżki dla lokalnej wady obrazu.

### UJ8-18 · rytm obrazu i efekty po zmianie cięcia

Po usunięciu czynności sprawdź jej dźwięki także w kolejnych planach. W v18 pozostały klik klamki, odgłos otwierania i zamknięcie drzwi mimo usunięcia ruchu skrzydła. Przy montażu v19 zachowaj 89 klatek 2086–2174 jako jeden plan profesora po wyjściu Wery. Pierwsza klatka tablicy to 2175. Nie wydłużaj muzyki ani pauzy w dialogu.

Źródła to [skrypt v12](../../../media/E01_sc7/montaz/zloz_sc7_v12.py) i [efekty v6](../../../media/audio_scen/E01/E01_SCENA07_stem_efekty_v6.flac). Uwzględnij +0,55 s dla klamki oraz cięcie 62 000 próbek przy 48 kHz. Sprawdź sygnał w okolicy 86,96 s, 87,51 s i 88,26–88,81 s, razem z wybrzmieniem. Usuń tylko odpowiednie efekty. Porównaj tło i muzykę przed i po, odsłuchaj przejście do kuchni i potwierdź zgodność czasu następnej kwestii. Unikaj wyciszenia całego miksu.
