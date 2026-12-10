# RAPORT — PORZADKI-sc7-sc8-05, runda 3 (Operator)

**GOAL:** każda sekcja §3 paczki 01 oraz tabele §0.1 i §1 podają przebieg i nazwę pliku wyniku zgodne ze STATUS_WERYFIKACJI_2026-12-10 i ze stanem plików w repo, a żadne pole (h) nie wskazuje istniejącego pliku jako nowego wyniku.

**Podstawa:** FC `docs/produkcja/grafika/FC_PORZADKI_sc7_sc8_05.md` (b438e53, ODRZUCONA) i nota orkiestratora przed r3 w `autobot/DECYZJE.md` (6 punktów, poszerzona allowlista).

**STATUS:** DONE, z jedną sprawą do decyzji (niżej).

**Tabela kontrolna:** [RAPORT_PORZADKI_sc7_sc8_05_r3_tabela.md](RAPORT_PORZADKI_sc7_sc8_05_r3_tabela.md).

## Zmiany
Każda zmiana ma ślad z pełnym poprzednim tekstem, poza blokami kodu i pod tabelami.
1. **§3.7 (b), (c), (g):** bazą jest przyjęty `E01_SC07_UJ8-23_start_v3.png`. W prompcie (d) zmieniłem tylko nazwę pliku w EDIT SCOPE (`start_v2` → `start_v3`), a ślad stoi pod blokiem.
2. **§3.4 (d):** w EDIT SCOPE zmieniłem tylko nazwę pliku: `E01_SC07_UJ8-12_start_v3_native.png`, bez „from package 01”. Ślad jest pod blokiem.
3. **§3.4 (g):** lista sprawdza 3 obszary FIX z FC GRAF-API-008 §6 oraz diff względem v3_native i maski. Wycofałem z niej M1/M2, mikroskop i kotwice P01.
4. **§0.6:** łańcuch to teraz START v3 → KONIEC v2 → UJ8-24 START v2. UJ8-01 robi się jako v4, a blok 18 czeka na przyjęcie UJ8-01 v4 lub późniejszej.
5. **Dispatch priority:** z eksportów zostaje tylko UJ8-10. Przy UJ8-20 jest tylko uzupełnienie paczki v2, bez nowego obrazu.
6. **§0.1 i §1, wiersz 9:** „after #8 is accepted”.
7. **REJESTR_UWAG K-003, pole „Stan”:** przebieg 2 z 5 według STATUS (P02 = 1/5 FAIL). Deklaracja autora „4 z 5” jest w śladzie.

## Kontrole
- Skrypt nie znalazł w §3.4, §3.7 i §0.6 żadnego pliku z FAIL (P01 UJ8-12, UJ8-23 start_v2, UJ8-01 v3) użytego jako wejście lub baza. Zostały dwa wystąpienia, ale żadne nie jest wejściem: opis ocenianego pliku i zakaz w (f).
- `macierz_zaleznosci.py check`: DIFF RAZEM = 0.
- `skan_zestawu.py`: polecenie (błąd) 0.
- Bloki kodu są domknięte (40 znaczników). Poza nazwami plików prompty i negatywy są nietknięte.

## Do decyzji
- **§3.4 (d):** dalsza część zdania EDIT SCOPE nadal mówi „repaint only the bench cabinets … and the spot … where the instrument stood”. Opisuje to obszary z przebiegu 2, a nie 3 obszary FIX z FC 008. FC r2 chciał w EDIT SCOPE także tych obszarów. Reguła rundy pozwala jednak zmienić w bloku kodu tylko nazwę pliku. Sekcja (c) mówi, że FIX wygrywa, ale wykonawca, który wklei (d), dostanie sprzeczny opis obszaru. Potrzebna jest zgoda na zmianę tego fragmentu promptu.
- **§3.4 (a)/(b):** nadal opisują błędy z P01 (szafki, mikroskop). To zastany kontekst, poza zakresem r3.

**Pliki:** paczka, REJESTR_UWAG, raport i tabela. **Allowlista:** według noty r3.
**PUSH:** wykonany (hash w odpowiedzi Operatora).
