# EVAL — PORZADKI-sc7-sc8-05, rundy 3 + 4 (Evaluator AutoBot)

Wytwór: r3 3411ae6 + 1f05e98, r4 784c0d1; raporty `RAPORT_PORZADKI_sc7_sc8_05_r3.md` (+ `_r3_tabela.md`) i `_r4.md`. Punkt odniesienia:
- FC r2 `FC_PORZADKI_sc7_sc8_05.md` (b438e53, ODRZUCONA, 6 punktów zakresu r3);
- noty 7fff26e (zakres r3) i a1d2de9 (r4: EDIT SCOPE §3.4 (d) według FIX FC GRAF-API-008 §6);
- FC GRAF-API-008 `media/grafika_api/2026-12-10_weryfikacja_UJ8-12v3_UJ8-02v2/FC.md` §6.

Diff liczony od 020c22c do 784c0d1. Paczka na HEAD jest identyczna z 784c0d1. `git pull` wykonany, wszystko sprawdzone od zera własnymi skryptami.

**WERDYKT: FAIL**

## Wynik po kryteriach

| # | Kryterium | Wynik | Dowód |
|---|---|---|---|
| 1 | FC pkt 1, §3.7 (b)(c)(d)(g): baza = START v3, nigdy v2 | TAK | W tekście czynnym §3.7 (po usunięciu śladów) nie ma już `start_v2` ani „START v2” jako wejścia. Jedyne trafienie to zdanie w (f) „v2 … is never an input”. (b), (c), (g) i EDIT SCOPE (d) wskazują przyjęty `E01_SC07_UJ8-23_start_v3.png`. (c): „Make it after START v3 is accepted”. Każda zmiana ma ślad z pełnym tekstem. |
| 2 | FC pkt 2 i nota r4, §3.4 (d)(g): v3_native i 3 obszary FIX 008 §6 | **NIE (współrzędne)** | Liczby w EDIT SCOPE i (g) zgadzają się z FIX 008 §6 znak w znak: 872-1705 / 610-700; 1565-1610 / 668-680; 1440-1560 / 485-510, szew x≈1442. Zakaz Vera, lampa, kartki, drzwi, tablica, kadr też się zgadza. Te liczby są jednak w pikselach eksportu 1920×1080, a paczka przykłada je do pliku natywnego 1672×941. Szczegóły w sekcji F1. |
| 3 | FC pkt 3, §0.6 „Chains” | TAK | Łańcuch brzmi: START v3 → KONIEC v2 → 24 START v2. UJ8-01 robi się jako v4 (v3 FAIL). Blok 18 czeka na przyjęcie UJ8-01 „v4 or later”. Ślady pełne. |
| 4 | FC pkt 4, „Dispatch priority” | TAK | (1) zostaje tylko eksport UJ8-10, bo 22, 26 i 30 są przyjęte. (4) UJ8-20: „complete the v2 package only, no new image”. Ślad pełny. |
| 5 | FC pkt 5, K-003 „Stan” | TAK | „przebieg 2 z 5 według STATUS…; paczka 02 = przebieg 1 z 5, FAIL (FC_P02)”. Deklaracja autora „4 z 5” trafiła do śladu. |
| 6 | FC pkt 6, N1 | TAK | §0.1 w. 9 „(after #8 is accepted)”, §1 w. 9 „yes, after #8 is accepted”. Ślady pod tabelami, tabele ciągłe. |
| 7 | Bloki kodu | TAK | 20/20 bloków. Zmieniły się tylko 2 bloki: §3.4 (d) (zdanie EDIT SCOPE) i §3.7 (d) (nazwa pliku `_v2` → `_v3`). Tekst po „. STYLE:” jest w obu identyczny (porównanie skryptem), negatywy nietknięte. |
| 8 | Brak regresji r1–r2 | TAK | Whitelist, pola (h), §0.1 i §1 (poza w. 9) oraz §2 są bez zmian. REJESTR_UWAG: Operator zmienił tylko K-003. Dopis UJ9-16 v2 w rejestrze pochodzi z commita właściciela b02b7bf, nie od Operatora. Żaden plik z (h) nie istnieje na żadnej gałęzi `origin`. |
| 9 | Narzędzia | TAK | `macierz_zaleznosci.py check`: DIFF RAZEM = 0. `skan_zestawu.py`: polecenie (błąd) 0. |
| 10 | Raporty | TAK | GOAL dosłownie w r3 i r4. Liczba słów bez znaczników: r3 384 (`wc -w` 395), r4 282 (289), tabela r3 184. |

## F1 (blokujące): współrzędne FIX 008 w złym układzie pikseli dla bazy v3_native

- **Układ współrzędnych FIX 008.** FIX FC 008 §6 nosi tytuł „FIX for E01_SC07_UJ8-12_start_v3.png”, czyli dotyczy eksportu 1920×1080. Jego współrzędne są w pikselach HD. Dowód z samego FC 008, l. 20: „natywnie x 1366–1400, y 585–589, czyli HD x≈1569–1608, y≈671–676”. To dokładnie obszar 2 FIX (1565-1610 / 668-680). Plik `E01_SC07_UJ8-12_start_v3_native.png` ma 1672×941 (sprawdzone PIL).
- **Co robi paczka.** §3.4 (c), (d) i (g) każą edytować v3_native i podają współrzędne HD bez wskazania układu. Paczka sama ustala w l. 59: „Coordinates in this file are pixels of the package-01 file … (1672×941…)”. Wykonawca odczyta więc te liczby jako natywne.
- **Skutek na obrazie.** Narysowałem prostokąty na v3_native według literalnych liczb i obejrzałem przez Read:
  - prostokąt „worktop” (y 610–700) obejmuje fronty szafek i szuflady pod blatem, a nie blat (blat natywnie leży przy y≈531–610) i wychodzi poza obraz (x 1705 > 1672);
  - prostokąt „wall” (1440–1560, 485–510) leży na lewej ramie tablicy, tuż nad półką z kredami, a tablica jest chroniona;
  - prostokąt „junction” trafia w front szafki.
  Na eksporcie HD te same prostokąty leżą dokładnie na blacie, styku listwy i plamie światła na ścianie.
- **Dlaczego blokuje.** Klatka jest READY (priorytet 3) i FC r2 wskazał ją jako najsłabszy element. Zdanie EDIT SCOPE, wklejane dosłownie, i lista (g) prowadzą do edycji szafek i tablicy zamiast blatu, czyli do naruszenia FIX („Do NOT touch … blackboard”). To ta sama klasa błędu co P1: sekcja kieruje do złego miejsca. Błąd powstał w r2 w (c), a r3 i r4 przeniosły go do (g) i (d). Kryterium FC b438e53 („(c), (d), (f), (g) zgodne ze sobą” i zgodne z FIX) jest spełnione tylko co do tekstu, nie co do treści.
- **Naprawa (ta sama pozycja, runda 5).** W §3.4 (c), (d) i (g) podać współrzędne w układzie bazy natywnej (×1672/1920, ×941/1080) i dopisać, że FIX 008 podaje je w pikselach eksportu HD:
  - blat x≈759–1485, y≈531–610;
  - styk listwy i blatu x≈1363–1402, y≈582–592 (FC 008 l. 20 podaje natywnie 1366–1400 / 585–589);
  - ściana x≈1254–1358, y≈423–444, szew x≈1256.
  Dopuszczalny jest też wariant odwrotny: zostawić liczby HD z jawnym „(pixels of the 1920×1080 export; on the native file multiply x by 0.8708, y by 0.8713)”. Ślady pełne, poza blokami kodu. Zmiana w bloku (d) wymaga noty orkiestratora (zakres a1d2de9 to „możliwie dosłownie”). To samo dotyczy K-006 „Stan”, jeśli wpis będzie podawał liczby.
- **Do orkiestratora / sesji graficznej.** STATUS_WERYFIKACJI sekcja C (UJ8-12) ma ten sam rozjazd: „Wejście: v3_native” przy liczbach HD. Leży poza tym tematem. Proponuję dopisek w STATUS albo w FC.

## Uwagi (nieblokujące)
- N1: §3.4 (c) kończy się zdaniem „Prompt (d) describes the pass-2 edit of the package-01 file; where it differs, the FIX wins.” Po r4 ono już nie obowiązuje, bo (d) opisuje teraz przebieg 4. Poprawić razem z F1.
- N2: §3.4 (b) (E1 szafki, E2 mikroskop) nadal opisuje cele przebiegu 2. Przy edycji z „change ONLY” według FIX może to mylić. Warto dopisać, że dla przebiegu 4 wiąże FIX 008 §6.
- N3: §3.7 wiąże bazę z konkretnym plikiem `E01_SC07_UJ8-23_start_v3.png`, zgodnie z notą 7fff26e. Jeśli v3 dostanie FAIL, sekcja znów będzie nieaktualna. Bezpieczniej: „the accepted UJ8-23 START (v3 or later)”, tak jak w §0.6 dla UJ8-01.
- N4 (poza tematem): wpis właściciela b02b7bf w REJESTR_UWAG mówi, że istnieje UJ9-16 START v2 (natywny `067c98a8…`, eksport `d55bf2af…`), którego nie ma w repo. §3.10 (h) każe zapisać `E01_SC08_UJ9-16_start_v2.png` jako nowe wyjście 2/5. Jeśli ten plik trafi do repo albo zostanie oceniony, (h) wskaże istniejący plik albo licznik się rozjedzie. Do decyzji orkiestratora.
