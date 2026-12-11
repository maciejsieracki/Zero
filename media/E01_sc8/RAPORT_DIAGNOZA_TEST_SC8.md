# Diagnoza: test_sc8.py i bramka klatek UJ9-15

**Werdykt: brak realnego rozjazdu. Test nie pada.**

## Fakty
- `python3 -I media/E01_sc8/test_sc8.py`: „Ran 29 tests ... OK”, exit code 0 (29/29, jak po 60c99ae).
- Linie „ODMOWA bramki ... UJ9-15 start: SHA pliku ... != pelny SHA odbioru eeee...” pochodzą z testów negatywnych: `test_zla_suma_kod2_przed_siecia`, `test_audio_echo218_nie_omija_bramki` i wariant `_r2`. Każdy podstawia `mock.patch.dict(BR.ODBIORY, sha256='e'*64)` i oczekuje odmowy (kod 2, brak wywołań sieci). Odmowa jest oczekiwanym wynikiem, a „e…e” to atrapa testowa, nie zapis odbioru.
- Prawdziwy odbiór UJ9-15 START v2 w `media/E01_wspolne/bramka_klatek.py`: SHA 67fca974…87486e (źródło: EVAL_c, FC GRAF-API-012 CLEAR). SHA pliku `E01_SC08_UJ9-15_start_v2.png` jest identyczne.

## Kto i kiedy
- Klatka PNG: ostatnio zmieniona w 39dd4dc (poprawki UJ9-15). Rejestr bramki: a1670b8 (19 klatek sc. 8).
- Commit 5f6b756 (statusy gabinetu, sc. 9/10) nie dotknął żadnego pliku UJ9 ani bramki.
- Nowsze zmiany w media/E01_sc8 (9b94c2c, montaż v2) nie dotyczą SHA klatek.

## Przyczyna zgłoszenia
Odczyt linii negatywnych testów jako wyniku końcowego. Uwaga: ostrzeżenia ResourceWarning w teście są nieszkodliwe.

## Poprawka
Niepotrzebna; nie zmieniano odbiorów ani SHA. Opcjonalnie (do zatwierdzenia przez właściciela testów, FC): w teście prefiksować wydruk negatywny napisem „[OCZEKIWANA ODMOWA]”, by uniknąć pomyłek.
