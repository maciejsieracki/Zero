# EVAL_a — GRAF-API-012, węzeł a (Evaluator, runda 1)

Źródła: kopia gałęzi produkcyjnej w scratchpadzie (`src7`), pełna lista z ORKIESTRACJA §2. Wycinki, diffy i skrypty: `/tmp/claude-0/s/401935945138/scratchpad/eval_012a/`. Werdykt zapisano przed przeczytaniem raportów `.md` wykonawcy. Nie robiłem commita i nie używałem płatnego API.

| Klatka | SHA-256 (odczyt) | Rozmiar | Werdykt |
|---|---|---|---|
| E01_SC07_UJ8-01_start_v3.png | a6dc9087…d81 (= MANIFEST) | 1920×1080 RGB | **BLOCK** (V-03/V-62) + WAIT procesowy |
| E01_SC07_UJ8-20_start_v2.png | f35f496f…0f4 (= MANIFEST) | 1920×1080 RGB | **WAIT** (procesowy, 695da97; K-007 otwarte) |

Bazy P01 mają SHA zgodne z paczką 01 §3.1/§3.5 (c585a724…, bf0cdd7a…).

---

## 1. UJ8-01 START v3 (blok 1, K3, insert tablicy, przebieg 3 z 5)

**Skala i siatka:** brak skalowania (×1,0), ta sama siatka co P01. Diff v3–P01: 23 425 zmienionych px, obwiednia x 56–1867, y 79–991. Wnętrze tablicy (x 110–1815, y 105–945), obie kredy i ściana dalej niż 20 px od ramy mają **0 zmian**. Zmiany leżą tylko na obrysie ramy i w pasie y 961–962 pod kredami (`u01_diff.png`).

**Checklista (A–K)**
- A: V-01 TRUE (16:9, bez pasów). V-02 TRUE. **V-03 FALSE** (F1). **V-04 FALSE**, bo poprawka nie objęła całego zleconego zakresu (F1); poza tym bez regresji. V-05 N/D (brak postaci i mebli do skali).
- B: V-06 TRUE (rysunek jak P01, anime). V-07 TRUE (ciepła ochra; lampa z lewej, prawa strona w cieniu). V-08 TRUE.
- C: V-09 TRUE (0 osób, 0 dłoni, 0 cieni postaci). V-10–V-22 N/D (nikogo w kadrze).
- D: V-23 TRUE (1 tablica, 1 biała i 1 żółta kreda). V-24 TRUE. V-25 TRUE (stan A: brak strzałki i żółtego znaku między środkowymi prostokątami; obie kredy na półce). V-26 N/D. V-27 TRUE.
- E: V-28 mapa M09 (K3 na wprost tablicy). V-29–V-34 N/D (drzwi poza kadrem). V-35 N/D (okna poza kadrem). V-36–V-40 N/D lub TRUE (brak uchwytów nad ramą). V-41 TRUE (ściana i drewno jak M09). V-42/V-43 N/D.
- F: V-44 TRUE (×3 na całym schemacie: tylko prostokąty, strzałki i kółko, bez znaków). V-45 TRUE.
- G: V-46/V-47 N/D. V-48 TRUE (D4: biała i żółta).
- H: V-49 TRUE (K3, na wprost, statyczna). V-50 TRUE (inny kadr niż K1/K2).
- I: V-51 TRUE dla treści bloku. V-52 TRUE.
- J: V-53 TRUE (brak wstrzymania). V-54 N/D (START).
- K: V-55/V-56 TRUE (rogi ramy i oba końce półki na tych samych pikselach co w P01, diff 0 poza obrysem). V-57–V-61 N/D. **V-62 FALSE** (F1, geometria maski). **V-63 WAIT** (brak pliku maski i SHA maski). V-64 N/D. V-65 WAIT (brak parametrów).
- K-17: N/D (nikogo w kadrze).

**Status dawnych zarzutów (FC P01-a, K-001)**
- E1 (szary pas pod kredami): **USUNIĘTY.** Wiersze y 961–962 pod kredami mają teraz RGB ≈214/139/85 i 198/129/81, a sąsiednie drewno półki ≈210/136/84 i 185/120/77. W P01 było tu ≈154/117/100. Wycinek ×4 `c01_ledge.png`: kredy leżą wprost na drewnie.
- E2, górna krawędź (y=81): **USUNIĘTA.** W P01 było 1600 szarych px w wierszu, teraz 0 (`grey.py`).
- E2, prawa krawędź (x≈1846): **USUNIĘTA.** Średnia kolumny zmieniła się z 38/39/44 (szaroniebieska) na 51/40/28 (brąz). Wycinki `c01_tr.png`, `c01_br.png`.
- E2, lewa krawędź: **ZOSTAJE** (F1).

**Ustalenia**
- **F1 (V-03 C, V-62 C, B-234; nowe ID w tym przebiegu):** jasna, odbarwiona linia na zewnętrznej lewej krawędzi ramy, x=75.
  - Zostaje na ok. 620 px długości: y≈241–587 i y≈665–950, RGB ≈234/223/200 (nasycenie ok. 31–34), obok pomarańczowo-brązowe drewno ≈212/145/98.
  - Poprawka trafiła tylko w fragmenty: y 95–223 oraz krótkie odcinki w y 588–664. W y 588–664 linia jest przez to przerywana: y=620 ma 255/222/154, y=600 ma 234/223/200 (`c01_left.png` ×5, `c01_left3r.png` ×3).
  - Paczka §3.1(b) wymaga „the full left edge … one clean line”, a §3.1(c) maski M2 w postaci zamkniętego pasa ok. 12 px wzdłuż całego obwodu. Rzeczywiste zmiany to rozproszone piksele, a na x=75 zmieniono tylko 180 z 860 wierszy. Geometria maski nie jest więc zgodna z V-62.
- **P1 (procesowy, 695da97):** w paczce są tylko PNG, `.md` i MANIFEST z polami image, sha256, report. Brakuje pliku maski M1/M2, promptu i negatywu, parametrów oraz skali eksportu. Bazy P01 nie wpisano jako pliku natywnego.

**Werdykt: BLOCK (FAIL, przebieg 3 z 5) oraz WAIT procesowy.** WIDEO-E01-K-001 pozostaje otwarte.

**Minimalny FIX**
```text
FIX for E01_SC07_UJ8-01_start_v3.png: change ONLY the following and keep everything else exactly identical:
1. Outer LEFT edge of the wooden frame, x 72–79, y 95–955: the pale cream/grey 1-px line (≈234/223/200) and the dashed yellow patches -> one continuous warm brown-orange edge line, same colour family as the inner highlight at x=77 (≈212/145/98) and as the corrected right edge; no grey, no dashes.
Do NOT: touch the board, drawing, chalk, ledge (already correct), top/right edges or the wall.
Input: E01_SC07_UJ8-01_start_v3.png. Deliver: native = v3, mask file (closed band ≥12 px along the whole left edge), prompt+negative, parameters, scale ×1.0, SHA-256 of all files.
```

---

## 2. UJ8-20 START v2 (blok 19, KA, kuchnia, przebieg 2 z 5)

**Skala i siatka:** plik natywny 1672×941. Diff natywnego z bazą P01: 9 434 zmienionych px, obwiednia x 1215–1318, y 335–450, czyli dokładnie maska głowy z §3.5(c). Poza nią **0 zmian**. Eksport v2 to dokładnie `resize(1920×1080, LANCZOS)` z pliku natywnego (maksymalna różnica 0). Skala ×1,148 mieści się w progu ≤ ×1,5 (581464d). Manifest nie podaje jednak skali liczbowo.

**Checklista (A–K)**
- A: V-01 TRUE (1920×1080). V-02 TRUE. V-03 TRUE: przy ×4 na granicy maski (`c20_maskzone.png`) brak halo i szwu, półka kredensu i kołnierz są ciągłe. V-04 TRUE (0 zmian poza maską). V-05 TRUE.
- B: V-06, V-07 i V-08 TRUE (niezmienione względem P01).
- C:
  - V-09 TRUE (2 osoby).
  - V-10 TRUE.
  - V-11 TRUE: kanciasta twarz, mocne brwi, ciemne oczy (najciemniejsze px tęczówki ≈24/17/13), gładko ogolony, jak `DABROWSKI_P2_41_glowny`. Włosy są nieco obfitsze niż w P01.
  - V-12 TRUE z uwagą: twarz czyta się raczej na ok. 35 niż 41 lat. Tak samo było w P01, czyli bez regresji.
  - V-13 TRUE. V-14 TRUE (szarooliwkowa koszula z kieszenią, podwinięte rękawy).
  - V-15 N/D. V-16 TRUE (5 palców na każdej widocznej dłoni, `c20_marek_v2.png`).
  - V-17 TRUE: usta zamknięte, szerokość ok. 10 px. Marek nie mówi, więc wystarczy, że są zamknięte (48eb079).
  - V-18 TRUE z uwagą: lekko uniesiona brew daje cień zadumy, ale to wciąż spokój.
  - V-19 TRUE.
  - **V-20 TRUE warunkowo:** głowa skręcona w prawo kadru i lekko pochylona, tęczówki w prawych kącikach, powieki przymknięte (`c20_eyes_v2.png`). Kierunek prawo-dół wskazuje kartki (x≈1490–1570, y≈525–600). Wzrok wydaje się trochę wyżej niż środek kartek. FC powinien to potwierdzić.
  - V-21 TRUE (Vera z lewej, Marek z prawej).
  - V-22 TRUE: łyżka w dalszej, czyli prawej dłoni Very; kartki w lewej dłoni Marka po prawej stronie kadru.
- D: V-23 TRUE (1 łyżka, 1 garnek z pokrywką na blacie, 1 puste krzesełko, 3 krzesła). **V-57 TRUE:** 3 kartki z trzema krawędziami, prawa dłoń płasko na stole. V-24 i V-25 TRUE. V-26 N/D. V-27 TRUE.
- E: V-28 mapa M10_mirrored. V-29 TRUE (przejście bez drzwi, drzwi w głębi). V-32 TRUE (drzwi zamknięte). V-30, V-31, V-33 i V-34 N/D (dotyczą drzwi laboratorium i akcji UJ8-18). V-35 TRUE (okno i zlew po prawej). V-36–V-41 TRUE (bez zmian względem P01, które FC uznał w tych punktach). V-42 i V-43 N/D.
- F: V-44 TRUE (kartki puste, ×3). V-45 TRUE.
- G: V-46 i V-47 TRUE. V-48 TRUE.
- H: V-49 i V-50 TRUE (siatka P01 bez zmian).
- I: V-51 TRUE: miesza w garnku i czyta kartki, krzesełko puste. V-52 TRUE.
- J: V-53 TRUE. V-54 N/D.
- K: V-55 i V-56 TRUE (kotwice: przejście, róg kredensu i krawędź stołu na tych samych px co P01, diff 0). **V-62 i V-63 WAIT:** brak pliku maski i jej SHA, choć obwiednia diffu zgadza się z maską z paczki. V-65 WAIT (brak parametrów).

**Status dawnych zarzutów (FC P01-b, K-007)**
- E1 (Marek nie czyta): **USUNIĘTY na obrazie.** Głowa i oczy są skierowane w prawo w dół, na kartki. Reszta została zachowana (diff).
- V-01 (1672×941): **USUNIĘTY.** Jeden eksport Lanczos do 1920×1080, sprawdzony bitowo.

**Ustalenia**
- **P1 (procesowy, 695da97):** paczka zawiera PNG, plik natywny i MANIFEST z SHA obu plików. Brakuje pliku maski, promptu i negatywu, parametrów oraz skali w manifeście. To WAIT procesowy.
- **P2:** WIDEO-E01-K-007 ma nadal stan W POPRAWIE. Otwarta uwaga z rejestru nie może współistnieć z CLEAR.
- Uwaga dla FC: kierunek wzroku V-20 potwierdzić w ×3.

**Werdykt: WAIT (procesowy).** Na obrazie nie stwierdziłem FALSE w punkcie krytycznym. Po uzupełnieniu paczki i potwierdzeniu V-20 przez FC klatka jest kandydatem do CLEAR bez ponownej generacji.

**Minimalny FIX (tylko proces):** dołączyć plik maski głowy z SHA, prompt i negatyw dosłownie, parametry, a w MANIFEST `export_transform` (Lanczos 1672×941 → 1920×1080, ×1,148). Obrazu nie zmieniać.

---

## 3. Po zapisaniu werdyktu: raporty wykonawcy

- **UJ8-01 v3 `.md`:** zgadzają się SHA i liczba 23 425 zmienionych px. Teza „clean wood/plaster edge” jest **obalona**: lewa krawędź x=75 nadal ma jasną linię (F1). Raport wspomina „two approved masks”, ale plików masek w paczce nie ma, a własny PASS wykonawcy nie jest dowodem. Werdykt bez zmian.
- **UJ8-20 v2 `.md`:** zgadzają się SHA, 9 434 px w obszarze głowy, Lanczos i ×1,148. Raport nie wymienia niczego, czego nie sprawdziłem. Brak masek, promptu i parametrów się potwierdza. Werdykt bez zmian.

DEPLOY/PUSH: NIE WYKONANO.
