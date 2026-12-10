# RAPORT — PORZADKI-sc7-sc8-05, runda 7 (Operator)

**GOAL:** „każda sekcja §3 paczki 01 oraz tabele §0.1 i §1 podają przebieg i nazwę pliku wyniku zgodne ze STATUS_WERYFIKACJI_2026-12-10 i ze stanem plików w repo, a żadne pole (h) nie wskazuje istniejącego pliku jako nowego wyniku.”

**Zakres:** nota 66b9ce0, pkt 1–5, w `media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md`; każda zmiana ma pełny ślad „r7: was …” pod tabelą lub blokiem.

| # | Punkt | Zrobione |
|---|---|---|
| 1 | §0 zasada nadrzędna | Akapit „OVERRIDING RULE — STATUS binds the frame state” (EN + dosłowny cytat PL), z odsyłaczem i datą odczytu |
| 2 | §3.4 UJ8-12 | (b), (c), (g) i nagłówek (c): obszary 1/1a/1b/2/3 oraz PROTECTED dosłownie z FC_FIX_UJ8-12_korekta.md (664c160), natywnie z HD w nawiasie, odsyłacz, „read 2026-12-10”. Blok (d): zmienione tylko zdanie EDIT SCOPE (natywnie, bo dołączany plik ma 1672×941). Skrypt: pozostała treść 20 bloków bez zmian |
| 3 | UJ8-10 w 4 miejscach | §0 akapit eksportów, §1 w.3, Dispatch (1), §2 kolumna Task: „BLOCK GRAF-API-014: … see STATUS” + STATUS sekcja A |
| 4 | §3.1 zależność | „the accepted UJ8-01 v4 or later” |
| 5 | §4 UJ8-25 | v2 „ACCEPTED — do not generate”, zamiast „pass 2 of 5” |

**Dowód wizualny (pkt 2):** wielokąt, prostokąty i obszary chronione narysowane na `v3_native` i na HD, obejrzane. Wielokąt obejmuje przednią krawędź blatu, omija narożnik półki; obszary chronione leżą na lampie, podstawie, kablu i kartkach. Pliki: `docs/produkcja/grafika/dowody_PORZADKI_05_r7/` (4 JPG poniżej 1 MB oraz skrypt).

**Kontrola wyjść:** skrypt `sprawdz_wyjscia_r7.py` uruchomiony na pobranym `origin` (3 gałęzie) tuż przed commitem; wynik w `RAPORT_PORZADKI_sc7_sc8_05_r7_sprawdzenie.txt`:
- 45 nazw, 0 istniejących plików wskazanych jako nowy wynik.
- 0 wolnych nazw oznaczonych jako „not new” (N4). Klasyfikacja po klauzuli nazwy, nie po oknie znaków; test: (h) `…_v4.png`; never overwrite `…_v3.png` → v4 NEW (okno r6 dawało „not new”).
- UJ8-10 ma osobną klasę: „RE-PUSH same file (BLOCK GRAF-API-014)”.

**Testy:** macierz DIFF RAZEM = 0; skan „polecenie (błąd) 0”. ZIP/INDEKS nieobjęte.

**Uwagi:**
- (U1) 615cae6 nie wspomina UJ8-25; zacytowano FC GRAF-API-006 (`2026-12-10_weryfikacja_D2_eksporty/FC.md`, 9d8979f) i STATUS sekcja A.
- (U2) §3.4 (h) nadal podaje „FIX of FC GRAF-API-008 §6”. (poza zakresem r7; §0 i (c) kierują do korekty).
- (U3) STATUS podaje przednią krawędź „do y≈673”, a wielokąt FC kończy się na 678. — przybliżenie; przyjęto FC.
- (U4) Cudze zmiany w drzewie (`media/E01_sc7/`, `E01_sc8/`, `E01_wspolne/`) niecommitowane.

**PUSH:** origin/claude/friendly-franklin-mn4e88 — wykonany (hash w odpowiedzi koordynatorowi).
