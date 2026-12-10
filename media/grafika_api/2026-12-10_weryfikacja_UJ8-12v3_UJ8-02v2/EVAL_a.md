# EVAL_a: GRAF-API-008, węzeł a, UJ8-12 START v3 (Evaluator, runda 1)

Źródła: kopia gałęzi @ 5a730ce (scratchpad `src4`), pełny zakres ORKIESTRACJA §2. Wycinki, diff, nakładki: `scratchpad/eval_12v3/` (`full_v3.png`, `overlay_full.png`, `c_worktop.png`, `c_lampbase_x3.png`, `c_strip.png`, `c_wall.png`, `c_bs_v3_x4.png`, `c_mouth_x3.png`). Werdykt zapisany przed lekturą plików .md wykonawcy (Krok 8 na końcu).

| Plik | px | SHA-256 | Werdykt |
|---|---|---|---|
| `uj8_12_v3/E01_SC07_UJ8-12_start_v3.png` | 1920×1080 RGB | `539b5e44…52d5ee94` (zgodny z SHA256SUMS) | **BLOCK (FAIL §7)** |
| `…_v3_native.png` | 1672×941 | `0b220c11…0faef9` | — |
| v2 / baza P01 | 1920×1080 / 1672×941 | `d7ad12c9…` / `7afe329a…` (zgodne) | — |

**Główny powód:** blat to nadal łata. Niebieskoszara, płaska plama z twardą wielokątną krawędzią wokół podstawy lampy i kabla. Za nią pomarańczowe „wyspy” starego blatu. Pod świecącą lampą nie ma ciepłego światła (V-03, V-62, V-07). FIX pkt 2 niewykonany.

**Licznik:** ocenione przebiegi: P01 = 1, v2 = 2, v3 = **3 z 5**. Manifest nazywa kandydata `v3/run5` (RUN4 i RUN5 to wewnętrzne próby bez oceny). Pytanie do orkiestratora: który licznik obowiązuje. Przy „run5” limit byłby wyczerpany i potrzebne jest pytanie A/B/C do właściciela.

## Diff i maski (własne liczenie)
- `sha256sum -c`: 14/14 OK.
- **Eksport:** `Lanczos(v3_native → 1920×1080)` daje dokładnie eksport (max Δ = 0, Pillow). Tak samo dla v2. Skala ×1,148 (1920/1672), bez wycinka, ≤ ×1,5. Wskaźnik „zmniejsz ×1,5 i wróć”: 0,597. K-49 TRUE.
- v3_native vs RUN4: 1 453 px, x 743–781, y 635–722 (pas przy Verze), co odpowiada `RUN5_MASK_NATIVE_DELTA`.
- v3_native vs v2_native: 152 690 px. **0 px poza V3_M1 ∪ V3_M2 ∪ RUN5_ALLOWED.** Deklaracja zgodna.
- v3_native vs baza P01: 197 530 px, równe `RUN5_MASK_BASE_EXACT`. Ta „maska” jest więc mapą różnic, nie maską roboczą (K-31: nie wyznaczać maski z diffu).
- **Poza wszystkimi dostarczonymi maskami i M1/M2 z §3.4 (skumulowane względem P01): 1 029 px >0, 169 px >20.** Leżą w natywnym x 1366–1400, y 585–589, czyli HD x≈1569–1608, y≈672–677 (styk listwy przyściennej z blatem). To pozostałość edycji v2, której nie objął żaden plik maski.
- Strefy chronione względem P01 (HD): tablica x>1710: 0, drzwi x<400: 0. Vera: 0 px zmian na włosach i bluzce (nakładka `ov_left.png`). 976 px natywnych x 743–756 (HD x≈853–868) zmieniono jednak w tle przy jej konturze. FIX mówił „Vera x<869 pixel-identical”. Literalnie naruszone, ale treściowo postać nietknięta.

## Status zarzutów v2 / FIX
| Zarzut | Status v3 |
|---|---|
| Kremowy schodkowy fragment przy ramieniu Very | **usunięty** (`c_strip.png`). Zamiast niego jest miękka, rozmyta granica ciemnego pasa, odbiegająca od cel shadingu. Kosmetyczne, w V-03. |
| Niebieskoszara plama blatu (M09) | **NIE usunięta, zmieniła kształt.** Plama pokrywa teraz prawie cały blat (≈150/134/117, chłodna wobec otoczenia). Wokół podstawy lampy i kabla oraz pasem przy listwie zostały pomarańczowe fragmenty starego blatu (≈110/70/41) z ostrą, schodkową granicą maski. Widać to w 1:1 (`c_worktop_v3_1x.png`, `c_lampbase_x3.png`). Lampa świeci, ale blat pod nią nie ma światła. M09: blat jasny w ciepłym świetle (≈207/170/107). |
| Szafki jak M09 (ciemne drewno) | **częściowo.** Brąz ciemniejszy niż v2 (prawe 99/62/40 wobec 128/87/60), ale nadal pomarańczowy, ok. 2,5× jaśniejszy niż M09 (35/25/18). |
| Ślad łaty y≈495 | **nadal jest.** Kolumna x 1450: 191→183 w y 494–502, w bazie płasko (192–194). Brak zmian v3 w tym miejscu. |
| Zmiany poza maską x 1568–1610 | **częściowo.** Dostarczono `V3_M2_SHADOW_RESIDUAL` (HD x≈1562–1627, y≈528–671). Pozostało 169 px >20 poza każdą maską (wyżej). Górna krawędź listwy w tym pasie ma schodki (aliasing, `c_bs_v3_x4.png`). |
| Niekompletna paczka | w dużej części uzupełniona (plik natywny, maski, transformacja, SHA). Szczegóły niżej. |

## Checklista §3 A–K
**A.** V-01 TRUE (1920×1080, bez pasów). V-02 TRUE. **V-03 FALSE (C):** łata blatu, obca chłodna barwa, wyspy starego koloru wokół lampy, brak światła lampy. **V-04 FALSE (C):** 169 px >20 poza maskami; schodki na krawędzi listwy. V-05 TRUE (drzwi ≈0,9 m).
**B.** V-06 TRUE. **V-07 FALSE (C):** blat bez ciepłego światła lampy stojącej na nim, chłodny odcień. V-08 TRUE.
**C.** V-09 TRUE (1 osoba). V-10 TRUE. V-11–V-14 TRUE: piksele twarzy, włosów i bluzki identyczne z bazą, zgodne z `VERA_P2_35_glowny`. V-15 n/d (brak tła z ludźmi). V-16 n/d (dłonie poza kadrem). V-17 TRUE: usta zamknięte, szerokość ≈89 px (x 770–859) ≥ 40 px (48eb079), niezasłonięte. Okno mowy 1,51–4,02 s. V-18–V-21 TRUE (poważna, siedzi, patrzy w prawo, lewa strona kadru). V-22 n/d.
**D.** V-23 TRUE (1 lampa, 1 stos kartek, mikroskopu brak, kreda biała i żółta na półce). V-24 TRUE. V-25 TRUE. V-26 n/d. V-27 TRUE.
**E.** V-28 TRUE (mapa: karta P2 §1, K1). V-29–V-33 TRUE (1 drzwi, klamka po prawej, zamknięte, 0 px zmian). V-34 n/d. V-35 TRUE (drzwi w lewej części kadru, 17309b6). **V-36 FALSE (C):** blat w dwóch tonach z łatą. V-37 n/d. V-38–V-40 TRUE. **V-41 FALSE (C):** blat i szafki niezgodne z M09. V-42, V-43 n/d.
**F.** V-44 TRUE (tablica: prostokąty i strzałki bez znaków). V-45 TRUE.
**G.** V-46–V-48 TRUE.
**H.** V-49 TRUE. V-50: kadr bez zmian. UJ8-11 i UJ8-13 nie są przyjęte, więc porównanie z sąsiadami pozostaje WAIT (nie blokuje).
**I.** **V-51 FALSE:** zdanie „light-grey worktop” nie jest spełnione. V-52 TRUE.
**J.** V-53 TRUE (blok 11 zwolniony w §3.4). V-54 n/d.
**K.** V-55, V-56 TRUE (kotwice: drzwi, tablica, koniec blatu bez zmian). V-57–V-61 n/d. **V-62 FALSE (C):** granica maski blatu widoczna w 1:1. **V-63 FALSE (C):** `BASE_EXACT` to diff, nie maska; 169 px poza maskami. V-64 n/d. V-65 TRUE (wszystkie PNG dekodowalne, SHA zgodne).
**Checklisty 2026-12-10:** K-47 WAIT (brak przyjętej UJ8-01; tablica bez zmian od bazy). K-48 TRUE. K-49 TRUE (×1,148, Lanczos potwierdzony). K-50 n/d (nie CLEAR). K-51 n/d (zbliżenie; usta ≥40 px). K-52: patrz niżej.

## Kompletność paczki (695da97)
Jest: plik natywny 1672×941 (siatka P01, nie surowe wyjście generatora, co przy edycji lokalnej jest zrozumiałe), maski M1, M2, ALLOWED, PROTECTED, NATIVE_DELTA, HD, `export_transform` (Lanczos, ×1,148, crop null), SHA-256 każdego pliku (14/14). Prompt, negatyw i parametry: sprawdzone w Kroku 8.

## NOWE BŁĘDY
- **N-a1 (kandydat, do FC; pokrewne B-234/B-190):** maska zmiany koloru płaszczyzny omija obiekty stojące na niej (podstawę lampy, kabel, stos kartek) prostokątnymi wycięciami. Wokół nich zostaje stary kolor jako wyspy z ostrą krawędzią, a nowa barwa nie dostaje światła sceny (lampa świeci, blat ciemny). Reguła generowania: przy przemalowaniu płaszczyzny maska sięga do konturu stojących obiektów, a oświetlenie od źródła na płaszczyźnie odtwarza się w nowym kolorze. Reguła weryfikacji: wycinek ×3 wokół każdego obiektu na zmienionej płaszczyźnie i próbka jasności w promieniu światła lampy; skok koloru lub brak plamy światła = FAIL V-03/V-07. Najpewniej dopis do B-234, nie nowy numer.
- **N-a2 (kandydat; pokrewne B-235/K-31):** „maska” `BASE_EXACT` jest mapą różnic względem bazy, a skumulowane zmiany z poprzedniej wersji wykonanej bez masek (v2) nie są objęte żadną maską roboczą. Reguła weryfikacji: liczyć skumulowany diff do zamrożonej bazy względem sumy masek roboczych wszystkich wersji, nie tylko ostatniej rundy.

## Krok 8 (pliki .md wykonawcy, przeczytane po werdykcie)
- Raport twierdzi: „blat spójny i jasnoszary w ciepłym świetle, fronty ciemnobrązowe”. Obraz temu przeczy (wycinki wyżej). Werdykt bez zmian.
- Generatora nie użyto: są tylko deterministyczne operacje RGB8, a polecenie i wykluczenia podano dosłownie. Prompt i negatyw generatora są więc n/d z powodem. **Brakuje parametrów liczbowych** operacji (oś, promień i waga mieszania) oraz skryptu. Retuszu nie da się odtworzyć, możliwa jest tylko kontrola diffem. K-52: do decyzji FC, czy to WAIT procesowy. Na BLOCK obrazowy nie ma to wpływu.
- `RUN5_MASK_PROTECTED_LOCK` ma odwróconą paletę (indeks 0 = biały). Zmiany ostatniej rundy leżą w indeksie 1, a „zero w masce chronionej” jest prawdziwe tylko przy definicji wizualnej. Definicja zera nie jest zapisana (K-44).

## FIX (dla Obrony)
```text
FIX for E01_SC07_UJ8-12_start_v3.png: change ONLY the worktop top surface x 872-1705, y 610-700 (incl. around the lamp base, cable and sheets, and the strip under the backsplash) and keep everything else identical:
1. One continuous light warm-grey worktop as in M09, with the warm pool of light from the desk lamp around its base; no blue-grey tint, no leftover orange islands, no mask edges.
2. Clean straight top edge of the backsplash at x 1560-1620, y 605-680 (no stair steps).
3. Optionally: cabinet fronts a darker brown closer to M09.
Do NOT: touch Vera, lamp, sheets, door, blackboard, framing; do not resize again.
Input images: E01_SC07_UJ8-12_start_v3_native.png + M09_UW_LABORATORIUM_TABLICA_glowny.jpg.
```

DEPLOY/PUSH: NIE WYKONANO
