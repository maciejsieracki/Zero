# EVAL r1 — KLATKI-sc7-sc8-SEEDREAM-PRZYG (1bf08cd, 83e9313)

**Werdykt: FAIL** (dwie poprawki punktowe).

## Sprawdzone
- **Lista:** 38 klatek z obrazem − 5 z bramki − UJ8-10 (STATUS w. 25) = 32. Zgadza się z JSON: brak 0, nadmiar 0. UJ9-17 = R3.
- **SHA:** zgodne dla 32 obrazów wadliwych i 11 referencji.
- **FIX:** 107 punktów (FIX i negatyw) jest dosłownie w linii źródła. Brak poprawek dopisanych przez Operatora.
- **Odbiory referencji:** bramka w. 22–34, FC_r3 w. 9, zatwierdzenie Agi w. 5–8, DECYZJE w. 926. Najwięcej obrazów w zleceniu 9, limit 10.
- **Sieć** (`unshare -rn`): dry-run wykonuje 0 żądań. `--generuj` bez limitu, `--tylko` albo `F` daje kod 2, bez importu socket, ssl i urllib.
- Wieku nie ma liczbą. Diff mieści się w allowliście. DIFF RAZEM = 0, polecenie (błąd) 0. GOAL jest dosłowny.

## Do poprawy
1. `zlecenia_seedream_sc7_sc8.py` w. 401: `os.environ.get('ARK_API_KEY', 'proxy-injected')` wyśle prawdziwy klucz, jeśli jest ustawiony. Wymagany jest wyłącznie `Bearer proxy-injected`, czyli stała.
2. UJ8-23 KONIEC, UJ8-24 i UJ9-02 mają obraz 1672×941. Ich FIX z FC P01 podaje współrzędne natywne (np. P01_d w. 26–27). WRAP (w. 64) każe je czytać jako 1920×1080. Trzeba oznaczyć te punkty jako natywne albo zmienić WRAP.

## Uwagi
- **N1.** Cena oznaczona jako „NIEPOTWIERDZONA”, a RESEARCH-010 EVAL_r1 w. 11 ją potwierdza: 0,035 USD + 0,008 USD za obraz wejściowy. Rachunek: 32×0,035 + 100×0,008 = 1,92 USD, 3 podejścia 5,76 USD < 7 USD. Spójny, trzeba tylko przepiąć źródło.
- **N2.** Brakujące referencje. M09 i UJ7-01_start_v5 mają status „kanon” w FC GRAF-API-009 w. 25 i STATUS w. 70, a STATUS w. 126 wymaga M09 jako wejścia. Vera i Marek: `FC_GRAF_sc7_D2_BRIEF.md` w. 39 („wejścia … przyjęte”). Dla Marty nie znalazłem odbioru, M10_mirrored nie ma na Git. Brak osłabia zlecenia: tożsamość niesie tylko wadliwy obraz, a FIX UJ8-12 i UJ8-27 odwołują się do M09/M10. Decyzja należy do orkiestratora.
- **N3.** UJ8-14 i UJ8-20 nie mają FIX, a obraz jest dobry. Proponuję wyłączyć je z `--tylko`.
- **N4.** FIX pikselowe (UJ9-17, UJ8-12) są napisane pod maskę, a Seedream przerysuje cały kadr.
- **N5.** Negatyw „Retusz maską…” to instrukcja procesu, a po „Avoid:” odwraca sens. Prompty są w dużej części po polsku.
- **N6.** `--limit-usd` działa na jedno uruchomienie. Brak licznika łącznego 7 USD.
