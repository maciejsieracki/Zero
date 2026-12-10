# RAPORT KLATKI-sc7-sc8-SEEDREAM-PRZYG r1

**STATUS:** READY_FOR_REVIEW
**DOMAIN:** grafika / przygotowanie zleceń Seedream 5.5
**TEMAT:** KLATKI-sc7-sc8-SEEDREAM-PRZYG (ECHO-253), runda 1

**GOAL (dosłownie):** Dla każdej klatki sc7–sc8, która ma obraz na Git i nie jest PRZYJĘTA, istnieje gotowe zlecenie Seedream 5.5. Zlecenie zawiera wadliwy obraz, zaakceptowane referencje pokoju i postaci, prompt z poprawkami wziętymi wyłącznie z FIX sesji weryfikacyjnej oraz negatyw. Dry-run pokazuje, że każde zlecenie jest kompletne i nie wysyła nic do sieci.

## ZMIANY (tylko `media/grafika_seedream/E01_sc7_sc8/`)
- `zlecenia_seedream_sc7_sc8.py`: buduje i sprawdza zlecenia. FIX i negatyw są czytane dosłownie z linii źródła (plik:linia + kotwica). Robi to jedna funkcja `fixy()`, którą przełącza się na STATUS sek. F (`--fix-z F`).
- `ZLECENIA_sc7_sc8.json`: 32 zlecenia.
- `README.md`: lista klatek z SHA, referencje z odbiorem, parametry API ze źródłami, koszt, zapis, że generacja czeka na sek. F i jej FC.

**Zlecenia: 32** (38 klatek z obrazem − 6 PRZYJĘTYCH; UJ8-10 przyjęta wg STATUS w. 25; UJ9-17 w wersji R3 wg STATUS w. 160). Obrazów wejściowych 100, w jednym zleceniu najwyżej 9, limit 10 (`seedream_client.py` w. 14, 57). Rozmiar 2560×1440.

**Koszt** (NIEPOTWIERDZONY, `budget_guard.py` w. 108–110): 1 podejście 1,44–1,92 USD; 3 podejścia 4,32–5,76 USD.

**Referencje z odbiorem:** UJ8-10 (FC_r3 w. 9), UJ8-22/-25/-26/-30 i UJ9-15 (`bramka_klatek.py` `ODBIORY`, w. 22–34), Aga A–D (`AGA_P2_mala_zatwierdzenie.md` w. 5–8, DECYZJE w. 1272), plansza sali (DECYZJE w. 926). Pełne SHA są w README.

## TESTY
- `unshare -rn` dry-run: Błędy kompletności 0, Żądania sieciowe 0, kod 0.
- `--generuj` bez `--limit-usd` i bez `--tylko`: kod 2. Według `-X importtime` nie ładuje socket, urllib ani ssl.
- `--fix-z F`: błąd „brak sekcji F”. Sekcji F nie ma na `origin` po `git fetch`.
- `macierz_zaleznosci.py check`: DIFF RAZEM = 0. `skan_zestawu.py`: polecenie (błąd) 0.

## BLOKADY
1. Nie znalazłem zapisu odbioru dla M09, M10_mirrored (nie ma go na Git), VERA_P2_35, DABROWSKI_P2_41, MARTA_38 ani UJ7-01_start_v5. Dlatego nie są dołączone, mimo że FIX je wskazuje (np. STATUS w. 47, 93, 126). Decyzja należy do orkiestratora.
2. UJ8-14 i UJ8-20 mają stan WAIT procesowy i nie mają FIX obrazu (STATUS w. 31, 105).
3. UJ9-04, -05, -06, -10: FIX P01 mówi „czekać na D6”. UJ8-23 KONIEC, UJ8-24 i UJ8-29 mają zależności z inwentarza.
4. Ceny Seedream są niepotwierdzone.

## NASTĘPNY KROK
Evaluator. Potem czekamy na sekcję F i jej FC (GRAF-API-016), przebudowa z `--fix-z F` i zgoda Q96 na kwotę i listę `--tylko`.

## DEPLOY
Brak.

PUSH: NIE WYKONANO
