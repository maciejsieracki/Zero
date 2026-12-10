# EVAL PORZADKI-sc7-sc8-05, runda 7

Data: 2026-12-10. Evaluator: niezależny (adwokat diabła).

Oceniam commit Operatora 87edb5b wobec noty 66b9ce0. Nota zmienia podejście: stan klatki wiąże według STATUS. Wszystko sprawdziłem od zera własnymi skryptami, po `git pull` i `git fetch origin` (3 gałęzie origin).

## Werdykt: PASS-WITH-NOTES

Wszystkie 5 punktów noty jest wykonanych. Kryteria GOAL, dowodu, zakresu i granic są spełnione. Uwagi poniżej nie blokują.

## Sprawdzenia

| # | Kryterium | Wynik |
|---|---|---|
| 1 | Nota pkt 1: zasada nadrzędna w §0 | OK. Akapit „OVERRIDING RULE — STATUS binds the frame state” zawiera dosłowny cytat PL z noty, odsyłacz do STATUS i wymóg daty odczytu. Ślad „was: none” jest. |
| 2a | §3.4: obszary edycji i chronione = `FC_FIX_UJ8-12_korekta.md` (664c160) | OK. Skrypt porównał każdą grupę liczb z bloku FIX korekty z §3.4. W (b) brak 0 grup natywnych i 0 grup HD. W (c) brak 0 grup obszarów. W EDIT SCOPE (d) brak 0 grup natywnych. Wielokąt natywny (762,531)…(762,614) występuje w (b), (c), (d) i (g), a wielokąt HD w (b), (c) i (g). (g) obszary chronione podaje odsyłaczem „every PROTECTED area of (b)”. Odsyłacz do pliku korekty i data „read 2026-12-10” są. |
| 2b | §3.4 (d): zmienione tylko zdanie EDIT SCOPE | OK. Bloki kodu: 20/20, zmieniony tylko blok nr 6. Tekst przed „EDIT SCOPE” i od „STYLE:” do końca jest identyczny. Pełne stare zdanie jest w śladzie r7. |
| 2c | Dowód wizualny | OK. Sam narysowałem wszystkie obszary na `E01_SC07_UJ8-12_start_v3_native.png` (1672×941, sha256 0b220c11…faef9) i obejrzałem wycinki, także narożnik ×3. Wielokąt obejmuje płaszczyznę i ciemną przednią krawędź blatu, do y 678 przy x 1487, i omija narożnik półki (wcięcie x 1465 do y 566, półka od x≈1470). Obszary chronione leżą dokładnie na lampie, podstawie (1080–1170 / 532–585), kablu i kartkach (≈905–1057). Moje rysunki zgadzają się z `dowody_PORZADKI_05_r7/`. |
| 3 | UJ8-10 w 4 miejscach (§0 w.46, §1 w.187, Dispatch (1), §2 w.228) | OK. Tekst noty „BLOCK GRAF-API-014: file in repo truncated; re-push full file (SHA per MANIFEST) with Git read-back; see STATUS” pada 4 razy, z odsyłaczem do STATUS sekcja A i datą. Nigdzie poza śladami nie zostało „under verification” ani „do not re-export”. |
| 4 | §3.1 (w.300) | OK: „the accepted UJ8-01 v4 or later … v3 has FAIL, FC GRAF-API-012”. Ślad pełny. |
| 5 | §4 UJ8-25 | OK: „ACCEPTED — do not generate”, ze źródłem FC GRAF-API-006 i STATUS. Ślad pełny. |
| 6 | 0 istniejących plików jako nowe wyjście | OK: 0. Mój skrypt sprawdził 3518 nazw z 3 gałęzi origin; bloki kodu i ślady pominął. Nowe wyjścia z whitelisty, §1 i każdego (h) są wolne. UJ8-20 v2 to „no new image”. UJ8-10 `_1920x1080` to ponowny push tego samego pliku, nie nowe wyjście. Plik `_sprawdzenie.txt` daje ten sam wynik, a N4 z r6 jest usunięte (wolne nazwy nie są oznaczane jako „not new”). |
| 7 | Ślady | OK. Wszystkie 22 usunięte linie są w śladach: 16 w całości, 6 przez dosłowny ślad zmienionego fragmentu (Dispatch, §2 Task, §0 eksporty, §4, (d)). |
| 8 | Regresje r1–r6 | Brak. Diff paczki dotyczy tylko punktów 1–5 noty. Stare współrzędne r5 zostały tylko w śladach. |
| 9 | Macierz / skan | DIFF RAZEM = 0; polecenie (błąd) 0. |
| 10 | Raport | 365 słów bez znaczników (`wc -w` 392), czyli ≤400. GOAL zgodny dosłownie z `autobot/zlecenia/PORZADKI-sc7-sc8-05.md`. |

## Ocena uwag Operatora

- **U1: słuszna.** 615cae6 (GRAF-API-012) zmienia tylko DECYZJE i OD_ORKIESTRATORA i nie dotyczy UJ8-25. Akceptację UJ8-25 v2 daje FC GRAF-API-006 (9d8979f, CLEAR, „PRZYJĘTA”), a STATUS w.24 podaje ten sam FC. Odsyłacz w nocie był błędny; Operator poprawnie użył źródła z STATUS, zgodnie z zasadą §0.
- **U2: niespójność bez wpływu na GOAL, nie blokuje.** (h) w.584 nadal mówi „binding fix list … FIX of FC GRAF-API-008 §6”. Tymczasem (b) i (c) w tej samej sekcji, oraz STATUS w.43 („KOREKTA FIX obowiązuje zamiast punktów 1–3”), wskazują korektę. GOAL obejmuje przebieg i nazwę wyniku, a w (h) oba są poprawne (v4, 4 of 5, zakaz nadpisania v2 i v3). Pkt 2 noty wymienia (b), (c), (d) i (g), nie (h), więc zmiana (h) wyszłaby poza zakres. Konflikt rozstrzyga §0 (wygrywa STATUS) i (c) („Binding for this pass: … korekta”). Zalecenie: przy najbliższej zmianie dopisać w (h) „as corrected by FC_FIX_UJ8-12_korekta.md”.
- **U3: to nie sprzeczność.** y≈673 to zmierzony dół krawędzi (pomiar w korekcie i STATUS). 678 to wierzchołek wielokąta FIX w tym samym pliku FC, z ok. 5 px zapasu; HD 778 = 678×1080/941. Na wycinku dół krawędzi leży powyżej linii wielokąta. Paczka dosłownie kopiuje wielokąt FC, zgodnie z notą.

## Uwagi niekrytyczne (kosmetyczne / osobny temat)

- **K1.** EDIT SCOPE w (d) podaje tylko współrzędne natywne, bez HD w nawiasie. Nota prosiła o HD w nawiasie „w (b), (c), (d) w zdaniu EDIT SCOPE i w (g)”. Odstępstwo uzasadniam: prompt opisuje piksele dołączonego pliku 1672×941, liczby HD wprowadziłyby generator w błąd, a takie samo podejście przyjęto w r5. Wartości HD są w (b).
- **K2.** §0.2 „Do not overwrite … any existing file” formalnie koliduje z ponownym pushem UJ8-10, który zastępuje obcięty plik. Rozstrzyga to zasada §0 (STATUS / GRAF-API-014). Do rozważenia w osobnym temacie: wyjątek w §0.2 dla naprawy uszkodzonego commita.
- **K3 (cecha FC, nie Operatora).** Obszary 1 i 1b zachodzą na obszary chronione podstawy lampy, kabla i kartek, a szew (x od 1248) zachodzi na klosz (do x 1255). Zdanie „excluded from every mask” rozstrzyga to jednoznacznie: maska to obszar minus część chroniona.
- **K4.** Zmiany innych osób w drzewie (`media/E01_sc7/`, `E01_sc8/`, `E01_wspolne/`) nie są commitowane i nie należą do tematu (U4 Operatora).

## Rekomendacja

PASS-WITH-NOTES. Można przekazać do FC. Poprawka U2 w (h) i K2 nadają się na osobny drobny temat.
