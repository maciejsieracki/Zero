# EVAL r1 — KLATKI-sc7-sc8-SEEDREAM-PRZYG (1bf08cd, 83e9313)

**Werdykt: FAIL** (dwie poprawki punktowe, reszta zgodna).

## Sprawdzone własnymi narzędziami
- **Lista:** inwentarz ma 38 klatek z obrazem. Po odjęciu 5 PRZYJĘTYCH z bramki i UJ8-10 (STATUS w. 25, FC_r3) zostają 32. Zbiór jest identyczny z JSON: brak 0, nadmiar 0. UJ9-17 to R3 (60dfb966).
- **SHA:** `sha256` zgodne dla 32 obrazów wadliwych i 11 referencji.
- **FIX:** 107 punktów FIX i negatywu jest dosłownie w podanej linii źródła (po zdjęciu `**`). Żadnej poprawki wymyślonej.
- **Referencje:** odbiory potwierdzone (bramka w. 22–34, FC_r3 w. 9, zatwierdzenie Agi w. 5–8, DECYZJE w. 926). Najwięcej obrazów wejściowych w zleceniu: 9, limit 10 (seedream_client.py w. 14).
- **Sieć** (`unshare -rn`): dry-run nie wysłał nic i zgłosił 0 błędów. `--generuj` bez limitu, bez `--tylko` albo bez `--fix-z F` kończy się kodem 2, a `-X importtime` nie pokazuje socket, ssl ani urllib.
- **Wiek** dziecka: nigdzie nie ma liczby. **Diff** obejmuje tylko katalog z allowlisty. **Macierz:** DIFF RAZEM = 0. **Skan:** polecenie (błąd) 0. **GOAL** w raporcie jest identyczny ze zleceniem.

## Do poprawy (FAIL)
1. `zlecenia_seedream_sc7_sc8.py` w. 401: `os.environ.get('ARK_API_KEY', 'proxy-injected')`. Gdy w środowisku jest prawdziwy klucz, skrypt go wyśle. Kryterium 4 wymaga wyłącznie `Bearer proxy-injected`, więc nagłówek ma być stały. Raport opisuje to niezgodnie ze stanem kodu.
2. Współrzędne są pomieszane. Klatki UJ8-23 KONIEC, UJ8-24 START i UJ9-02 START mają obraz 1672×941, a ich FIX z FC P01 podaje współrzędne natywne (np. P01_d w. 26–27, x≈37–130). WRAP (w. 64) mówi modelowi, że współrzędne dotyczą „1920x1080 unless marked native”. Trzeba te punkty oznaczyć jako natywne albo zmienić WRAP dla obrazów 1672×941.

## Uwagi
- **N1.** Cena: README i JSON piszą „NIEPOTWIERDZONA” i podają przedział 0,02–0,035 USD. RESEARCH-010 EVAL_r1 w. 11 potwierdza 0,035 USD za obraz i 0,008 USD za obraz wejściowy. Rachunek jest spójny: 32×0,035 + 100×0,008 = 1,92 USD, a 3 podejścia to 5,76 USD, czyli mniej niż 7 USD. Trzeba przepiąć źródło ceny.
- **N2.** Brakujące referencje. Dla M09 i UJ7-01_start_v5 nie ma osobnego ECHO. Jest jednak status „kanon” albo „zatwierdzony”: FC GRAF-API-009 FC.md w. 25, STATUS w. 70, FC_PORZADKI_sc7_sc8_02 w. 37, a STATUS w. 126 każe wprost „Wejście: v2 + M09”. Referencje Very i Marka mają odbiór pośredni w `FC_GRAF_sc7_D2_BRIEF.md` w. 39. Dla Marty go nie znalazłem. M10_mirrored nie ma na Git (BAZA-KUCHNI-SHA). Brak tych referencji osłabia zlecenia: tożsamość postaci niesie tylko wadliwy obraz, a FIX dla UJ8-12 i UJ8-27 odwołują się do M09 i M10. Decyzja należy do orkiestratora.
- **N3.** UJ8-14 i UJ8-20 nie mają żadnego FIX, a obraz jest dobry. Regeneracja może go tylko pogorszyć. Proponuję wyłączyć je z `--tylko`.
- **N4.** FIX pikselowe (UJ9-17, UJ8-12) są napisane pod edycję maską. Pełne przerysowanie przez Seedream nie gwarantuje, że reszta kadru zostanie bez zmian.
- **N5.** W każdym negatywie jest punkt 3 STATUS („Retusz maską…”). To instrukcja procesu, a po „Avoid:” odwraca sens. Prompty są w dużej części po polsku.
- **N6.** Limit `--limit-usd` działa na jedno uruchomienie. Brak licznika wydatków dla łącznego budżetu 7 USD (ECHO-254).
