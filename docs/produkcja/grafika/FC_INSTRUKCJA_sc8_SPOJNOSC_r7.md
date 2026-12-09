# FC: INSTRUKCJA-sc8-SPOJNOSC r7 (5f21d6b)

**Werdykt: PRZYJĘTA.**

| Pkt | Wynik | Dowód |
|---|---|---|
| 1 | TAK | INDEKS.txt z rozpakowanego ZIP (HEAD) = INDEKS.txt w repo (`diff`). L. 9–11: B2 ma status „REPLACED … not made”. Wpis M10 (l. 66–68): „ORIGINAL … only the source … attach to: NEVER”. Wpis `M10_mirrored.png` (l. 144–147): FIRST MESSAGE, bloki 19–29. Plik M10 w ZIP to tylko źródło odbicia. |
| 2 | TAK | Moja lista materiałów agenta: INSTRUKCJA, brief, INDEKS, ZIP, POPRAWKI (krok 4), INSTRUKCJA_WERYFIKACJI (krok 6), karty P2 i scena6, R01/R02, A01–A06, rejestry i checklisty („other material”), REF_MALA_AGA, a z paczki 01 pliki FC/OCENA P01, stary plik poprawek i REJESTR_UWAG. To jest zgodne z 38 plikami `skan_zestawu.py`. Mój grep (B2, BAZA_kuchnia, M10_KUCHNIA, poszerz, widened, kitchen base) bez wierszy ZASTĄPIONY/źródło/ślad daje 0 poleceń drugiej bazy. Reszta trafień to DECYZJE, oceny P01, R02 i karta P2. |
| 3 | TAK | Kolejność pracy agenta: STYL; brief (§0 pkt 2 odsyła do kroku 4); INDEKS (l. 6–11 też odsyła do kroku 4); referencje (oryginał M10 „never attach”); B1; `M10_mirrored` (§0.6 słowo w słowo); 4 eksporty; 10 klatek z 3.1–3.10; tabela A. Na starcie i w blokach 19–29 tylko `M10_mirrored`. Sprzeczności brak. |
| 4 | TAK | Zarzut r2: w tabeli A nie ma bloków 9, 21, 25, 29 ani żadnej klatki przyjętej lub poprawianej (0 trafień). Zarzut r3: tabela A zaczyna się od B1, a B2 jest w tabeli B. Zarzut r6: INDEKS i ZIP są poprawione. `check`: DIFF RAZEM = 0. Tabela B ma 22 wiersze, tyle samo co domknięcie, bez promptów. |
| 5 | TAK | Nota 08137af (22:43:44) jest wcześniejsza niż 5f21d6b (22:46:52). Zmiana podejścia zgodna z ECHO-240 pkt 3. Licznik 7, ID stałe. SHA-256 ZIP w HEAD = 5f21d6b = plik na dysku (`f210ea23…`). ZIP ma 28 MB, czyli poniżej 90 MB. Diff jest w zakresie noty (INDEKS, ZIP, zbuduj_paczke.py, INSTRUKCJA_WERYFIKACJI, skrypt skanu). Paczka 01 bez zmian. Brak sekretów, identyfikatorów modeli i wieku Agi liczbą. |

## Najsłabszy element

Karta sceny 7 `KARTY_UJEC_P2.md`, l. 182 i 427, nadal nazywa bazę kuchni `M10…glowny_lustro` („poszerzony”, sek. 5). Agent dostaje ją tylko jako materiał pomocniczy, a instrukcja zastrzega, że „The brief and its „Dołącz” fields always win”. Nie blokuje. Proponuję osobny temat porządkowy, który ujednolici nazwę na `M10_mirrored.png`.

Klasy „inne” i „ślad” w `skan_zestawu.py` opierają się na regex; mój grep potwierdza 0.
