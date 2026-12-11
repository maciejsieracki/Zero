# RAPORT GEN SC9 R2 (Operator)

Wynik NIEZATWIERDZONY do czasu Evaluatora i FC. Montażu nie robiłem.

## A) UJ13-06_r2 (regeneracja po FAIL: drugi telefon na biurku, ekran zamiast tyłu)
- Skrypt `zbuduj_spec_sc9.py` dostał `--sufiks _rN` (wzór sc. 7): zły format i istniejący plik to odmowa przed siecią, dopisek do promptu tylko przy sufiksie. Dopisek: jeden telefon unosi Vera, na biurku nie zostaje drugi, uniesiony pokazuje kamerze tył, dłoń nie zasłania drugiego. Cztery nowe testy, razem 38 OK.
- Polecenie: `--generuj UJ13-06 --sufiks _r2 --limit-usd 0.35`. Koszt: 4 s × 0,0675 = **0,27 USD**. Zadanie: cgt-20261212030918-1gcbf, status succeeded.
- Plik `wideo/UJ13-06_r2.mp4` (oryginał nietknięty): ffprobe h264, 854x480, 24 kl./s, 4,042 s, bez audio. SHA256 `a9e87b498e668806…` (pełny: sha256sum pliku).
- Podgląd 4 klatek (1/s): jeden telefon uniesiony pod koniec, drugiego na biurku nie widać. Ekran uniesionego telefonu wygląda na podświetlony. Do oceny Evaluatora.

## B) Efekty ElevenLabs (sound-generation, po 1 wywołaniu)
Prompty pełne w `RAPORT_DZWIEK_SC9.md` sekcja C. Skrypt `dzwiek/gen_efekty_sc9.py`, log `dzwiek/efekty_sc9_koszt_log.json`.
Koszt: **61 kredytów** (nagłówki 11+22+17+11; licznik konta nie drgnął), limit 80.
| plik | czas ffprobe | LUFS | szczyt dBFS | SHA256 (12) |
|---|---|---|---|---|
| S9_klik_touchpada_v1 | 1,045 s | -32,4 | -5,2 | e79765547c50 |
| S9_oddech_cichy_v1 | 2,038 s | -50,1 | -38,7 | 4ef75f7db659 |
| S9_telefon_z_blatu_v1 | 1,515 s | -23,3 | -2,3 | 90aa928b3602 |
| S9_wdech_ledwo_v1 | 1,045 s | -34,2 | -23,7 | eff2ed029bf9 |
Nieodsłuchane.

## Kontrole
Wyniki poleceń z korzenia w końcowej wiadomości do zlecającego.
