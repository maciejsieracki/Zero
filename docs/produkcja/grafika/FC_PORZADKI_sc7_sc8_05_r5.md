# FC PORZADKI-sc7-sc8-05 — rundy 3–5 (Final Control)

Zakres oceny:
- moje FC r2 (b438e53): ODRZUCONA;
- noty: 7fff26e (przed r3), a1d2de9 (przed r4), e6f3366 (przed r5);
- commity Operatora: r3 3411ae6 i 1f05e98, r4 784c0d1, r5 6d6888f;
- dowody w `dowody_PORZADKI_05_r5/`;
- Eval r3+r4 3aefdca: FAIL (F1); Eval r5 5d12a3a: PASS-WITH-NOTES.

Punktem odniesienia jest wytwór (`POPRAWKI_PACZKA_01_sc7_sc8.md`, `REJESTR_UWAG_WIDEO_DO_KLATEK.md`), porównany ze STATUS (a901899) i z FC GRAF-API-008 i -012. Przed pracą `git pull` przeszedł czysto, a `.git/MERGE_HEAD` nie było.

**WERDYKT: ODRZUCONA — wymagana runda 6 o wąskim zakresie (eksport UJ8-10, pkt 4).** Pozostała część wytworu jest gotowa do przyjęcia.

## 1. Proces (FC 1–7)
1. **Zlecenie i GOAL** bez zmian (47c5bd0). ID jest jedno.
2. **Noty przed rundami.** Każda nota poprzedza rundę, którą otwiera:

   | Nota | Czas | Runda | Czas |
   |---|---|---|---|
   | 7fff26e | 15:36:00 | r3 (3411ae6) | 15:37:46 |
   | a1d2de9 | 15:38:18 | r4 (784c0d1) | 15:38:43 |
   | e6f3366 | 15:42:04 | r5 (6d6888f) | 15:44:11 |

   Noty przed rundami powyżej 3 są obecne (ECHO-240). W r4 i r5 zmieniono podejście: najpierw całe zdanie EDIT SCOPE, potem dowód wizualny.
3. **Licznik rund:** 5, jawny w notach i commitach.
4. **Allowlista.** Operator trzymał się not:
   - r3: §3.7, §3.4 (d) w zakresie nazwy pliku i (g), §0.6, Dispatch, K-003, wiersz 9;
   - r4: zdanie EDIT SCOPE;
   - r5: §3.4 (b)(c)(d)(g), §3.7, §3.10 (h) i katalog dowodów.
   W blokach kodu (20/20) zmieniły się tylko bloki 6 (§3.4 d) i 12 (§3.7 d). W obu tekst od „STYLE:” jest identyczny z 020c22c (sprawdziłem skryptem) i żaden blok nie zawiera śladu.
5. **Werdykty Evaluatora opierają się na artefaktach.** FAIL F1 w r3+r4 był trafny. W r5 Evaluator słusznie zauważył, że eksport UJ8-10 już istnieje. Kwalifikuję to jednak inaczej niż on (pkt 4).
6. **Skrypty:** macierz `check` daje DIFF RAZEM = 0, `skan_zestawu` daje polecenie (błąd) 0.
7. **Rejestr tematów,** w. 160: „w toku, runda 5 (Operator 6d6888f) → EVAL r5”, werdykt „—”. Brakuje Eval r3+r4 FAIL (3aefdca) i Eval r5 PwN (5d12a3a). Nie poprawiałem tego.

## 2. Moje 6 punktów zakresu r3 — stan na HEAD
| # | Punkt | Wynik |
|---|---|---|
| 1 | §3.7 (b)(c)(d)(g): baza to przyjęty START v3 lub późniejszy | TAK. Poza śladami i zdaniem „v2 … is never an input” nie ma `start_v2` ani „START v2” jako wejścia. EDIT SCOPE: „the accepted UJ8-23 START image (…_v3.png or a later accepted version)”. |
| 2 | §3.4: EDIT SCOPE na v3_native, (g) według FIX 008 | TAK. (b), (c), (d) i (g) mają 3 obszary FIX. (c) nie zawiera już zdania „Prompt (d) describes the pass-2 edit”. Checklista (g) nie wspomina M1/M2 ani mikroskopu. |
| 3 | §0.6 Chains | TAK: „UJ8-23 START v3 → KONIEC v2 → UJ8-24 START v2; UJ8-01 v4 is made in this file”. Blok 18 czeka na „UJ8-01 (v4 or later)”. |
| 4 | Dispatch priority | Częściowo. UJ8-20 ma „complete the v2 package only, no new image”, a eksporty 22/26/30 są oznaczone jako przyjęte. Pozycja (1) „the export of UJ8-10” jest dziś jednak nieaktualna (pkt 4). |
| 5 | K-003 Stan | TAK: przebieg 2 z 5 według STATUS, P02 = 1/5 FAIL. Deklaracja „4 z 5” została w śladzie. |
| 6 | N1, wiersz 9 | TAK: „after #8 is accepted” w §0.1 i §1. Ślady stoją pod tabelami. |

Pole §3.10 (h) dla UJ9-16 to `_v2`, zgodnie ze STATUS. Dopisek „next free `_vN`” jest. Pliku `E01_SC08_UJ9-16_start_v*` nie ma na żadnej gałęzi. Wszystkie 9 nazw z pól (h) jest wolnych (sprawdzone w FC r2; od tamtej pory zmieniło się tylko §3.10).

## 3. F1 — własny rysunek prostokątów
Przeliczyłem obszary z FIX FC 008 §6 (HD) na układ natywny ×1672/1920 i ×941/1080:

| Obszar | HD | Natywnie |
|---|---|---|
| blat | 872–1705 / 610–700 | 759,4–1484,8 / 531,5–609,9 |
| styk | 1565–1610 / 668–680 | 1362,8–1402,0 / 582,0–592,5 |
| ściana | 1440–1560 / 485–510 | 1254,0–1358,5 / 422,6–444,4 |
| szew | 1442 | 1255,7 |

Te liczby zgadzają się z paczką w (b), (c), (d) i (g).

Narysowałem prostokąty na `uj8_12_v3/E01_SC07_UJ8-12_start_v3_native.png` (1672×941) i na `E01_SC07_UJ8-12_start_v3.png` (1920×1080), w liczbach HD. Oba wycinki obejrzałem narzędziem Read. Treść w prostokątach jest na obu plikach identyczna:
- blat obejmuje listwę przyścienną, tylny pas blatu, podstawę lampy, kabel i kartki;
- styk leży na linii listwa/blat;
- ściana to plama światła nad lampą;
- szew przypada na lewą krawędź obszaru ściany;
- Vera i drzwi są poza prostokątami.

Układ współrzędnych jest więc poprawny, a F1 jest zamknięte.

**Uwaga dla sesji graficznej (poza tematem, dotyczy samego FIX 008).** Dolna krawędź obszaru blatu (natywnie y 610, HD 700) przecina górną płaszczyznę blatu mniej więcej w połowie. Przednia część blatu, natywnie y ≈ 610–655, ma ten sam niebieskoszary odcień i leży poza obszarem. Cel „one continuous light warm-grey worktop … no blue-grey tint” może być przez to nieosiągalny wewnątrz prostokąta. Do tego dochodzi N1 Evaluatora o półce tablicy. Paczka wiernie przenosi FIX, więc to nie jest błąd tego tematu.

## 4. Eksport UJ8-10 — rozstrzygnięcie: GOAL wymaga rundy 6
- **Fakty z repo:**
  - plik `eksporty_hd_paczka_01/UJ8-10_START_v2/E01_SC07_UJ8-10_start_1920x1080.png` dodano w 16bddfd o 15:40:01 UTC (commit ma +0100), a jego bajty poprawiono w c04f983 o 15:43:49 UTC;
  - **plik istniał już przed notą r5** (e6f3366, 15:42:04), a nie dopiero „po starcie r5”;
  - STATUS (w. 25 i 132) nadal podaje „brak eksportu … do zrobienia”.
- **Co mówi paczka na HEAD.** Trzy miejsca wskazują tę istniejącą nazwę jako zadanie do wykonania:
  - §2, w. 220: „export → `E01_SC07_UJ8-10_start_1920x1080.png` — STILL TO DO”;
  - Dispatch (1): „the export of UJ8-10”;
  - §0, w. 42: „The four lossless exports … are allowed”.
  Wiersz §1, w. 183 podaje tę nazwę jako wyjście bez słowa o dostawie.
- **GOAL** wymaga zgodności „ze STATUS_WERYFIKACJI **i ze stanem plików w repo**” oraz tego, by żadne pole wyjścia nie wskazywało istniejącego pliku jako nowego wyniku. Pole „export →” w §2 pełni dla eksportów rolę (h). Na dziś paczka narusza drugi warunek GOAL. Właśnie przed takim ryzykiem nadpisania temat miał chronić (§0.2).
- **Dlaczego wpis w kanale (b717f8d) nie wystarcza.** Kanał to osobny plik. Paczka pozostaje instrukcją wiążącą, a jej §2 i Dispatch mówią coś odwrotnego niż kanał. Wpis w kanale ogranicza ryzyko w praktyce, ale nie usuwa sprzeczności w wytworze.
- **Dlaczego to nie musi czekać na odbiór.** Do poprawy nie trzeba zmieniać statusu na „przyjęty”. Wystarczy stan zgodny jednocześnie ze STATUS i z repo: „delivered (16bddfd, bytes c04f983), under verification; do not re-export, do not overwrite”. Odbiór i zmiana na ACCEPTED to później osobny krok porządkowy.
- **Zakres rundy 6.** Wymaga noty przed rundą, z licznikiem rund 6. Zmiany ze śladem „było → jest” z pełnym poprzednim tekstem, pod tabelami:
  1. §2, wiersz UJ8-10, kolumna „Task”: „STILL TO DO” zamienić na „delivered … under verification; do not re-export or overwrite”;
  2. Dispatch (1): bez eksportu do zrobienia, tylko „UJ8-10 export delivered, under verification”;
  3. §0, w. 42 oraz §1, w. 183: przy UJ8-10 dopisek „delivered, under verification”;
  4. kryterium: żadne pole wyjścia w paczce nie wskazuje pliku istniejącego w repo jako zadania; macierz daje DIFF 0, skan daje 0.

  Nic poza tym. §3.4, §3.7, §0.6, K-003 i pozostałe pola są przyjęte w obecnym brzmieniu.

## 5. PwN r5 a GOAL
Uwagi N1 (półka tablicy) i N2 (`_vN` dla UJ9-16) nie dotyczą GOAL, a ich rozwiązanie jest właściwe. Ukryta była natomiast kwalifikacja UJ8-10: Evaluator opisał ryzyko nadpisania, ale uznał je za zmianę statusu poza tematem. W rzeczywistości to warunek GOAL (pkt 4).

## 6. Najsłabszy element
§2 i Dispatch (1) paczki nadal zlecają eksport UJ8-10 pod nazwą pliku, który już jest w repo, a jedyną ochroną przed jego nadpisaniem jest wpis w osobnym kanale.
