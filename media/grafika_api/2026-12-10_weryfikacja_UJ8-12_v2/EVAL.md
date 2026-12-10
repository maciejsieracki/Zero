# EVAL: GRAF-API-005, UJ8-12 START v2 (Evaluator, runda 1)

Źródła: kopia gałęzi produkcyjnej (scratchpad `src2`), pełny zakres z ORKIESTRACJA §2. Wycinki i diff: `scratchpad/eval_12/`. Raport wykonawcy (`E01_SC07_UJ8-12_start_v2.md`) przeczytałem dopiero po zapisaniu werdyktu (sekcja „Krok 8”).

| Plik | px | SHA-256 | Werdykt |
|---|---|---|---|
| `poprawki_paczka_01/E01_SC07_UJ8-12_start_v2.png` | 1920×1080 RGB, bez alfy | `d7ad12c9150910a192a2755cc3cd19059cbd32a7f2fca21ef1818dab05ece855` | **BLOCK** (+ WAIT procesowy paczki) |
| baza P01 `E01_SC07_UJ8-12_start.png` | 1672×941 | `7afe329a5005f489423f4e5983372ae04b530da538470fadd12c46494f849d49` (zgodny) | — |

**Główny powód:** łata nie jest czysta. Widać ślady maski (V-03, V-04, V-62; B-234), a poza deklarowaną maską M2 też są zmiany. Paczka jest niekompletna (K-52): brak pliku natywnego, masek, promptu i parametrów.

## Diff względem bazy (baza ×1,148 Lanczos → 1920×1080, ta sama siatka)
- Wszystkie zmienione piksele: 248 816 (próg >0). Przy progu >20 jest ich 176 657, obwiednia x 869–1709, y 443–1079.
- Strefa chroniona Very (x < 869): **0 zmian**. Tablica i kreda (x > 1710): **0 zmian**. Drzwi: 0 zmian.
- Poza M1 ∪ M2 z §3.4(c), przeliczonymi na 1920 (M1 x 872–1728, y 677–1080; M2 x 1395–1567, y 447–723), jest ok. 4 000 px >20. Prawie wszystkie leżą w pasie **x 1567–1625, y 520–680** (cień mikroskopu na ścianie, na prawo od M2), kilka przy x 871. Cień należał do problemu E2, więc kierunek zmiany jest słuszny. Tego obszaru nie ma jednak w deklarowanej masce, a pliku maski nie dostarczono, więc „0 zmian poza maską” jest niesprawdzalne.
- Krawędź maski M1 to prosta pozioma linia y ≈ 677–685: zmienia się na niej odsetek zmienionych pikseli w wierszu (0,23 → 0,56).
- Pozostałe zmiany: dolny brzeg stosu kartek y 681–699 i poświata lampy x 1401–1449, y 494–669. Korpus lampy i kartki wizualnie bez zmian.
- Skala eksportu: 1672→1920 = **×1,148** (≤ ×1,5, cały kadr, bez wycinka). Wskaźnik „zmniejsz ×1,5 i wróć”: 0,60.

## Status starych zarzutów (FC P01-a, Eval P01-a r1, §3.4)
| ID | Zarzut | Status |
|---|---|---|
| E1 | kremowobiałe szafki (V-41/V-36) | **częściowo**: szafki przebarwione na jasny, pomarańczowy brąz (średnio RGB 128/87/60). W M09 są ciemnobrązowe (44/29/20). Przy Verze został kremowy fragment (pkt NOWY-1), a blat nie jest jednolicie jasnoszary (NOWY-2). |
| E2 | mikroskop (V-23/V-25) | **usunięty** razem z cieniem na ścianie. Na blacie: 1 lampka i 1 stos kartek (policzone). |
| V-01 | 1672×941 | **usunięty**: 1920×1080 |

## Checklista §3 A–K
**A.** V-01 TRUE (16:9, bez pasów). V-02 TRUE. **V-03 FALSE (C):** kremowy schodkowy fragment szafki x ≈ 872–905, y ≈ 700–830 (wycinek `c_seam_left.png`, ×3) oraz niebieskoszara plama blatu x ≈ 1180–1705, y ≈ 680–760 o falistej granicy (`c_worktop.png`, `c_rightedge.png`). **V-04 FALSE (C):** zmiany poza deklarowanym M2 (x 1567–1625), widoczny ślad na brzegu M1. V-05 TRUE (drzwi ≈ 0,9 m).
**B.** V-06 TRUE. V-07 TRUE (ciepła lampka, bez świetlówek). Plama blatu ma za to zimny odcień niezgodny ze światłem, ujęta w V-03. V-08 TRUE (gniazdka ścienne to nie elektronika).
**C.** V-09 TRUE (1 osoba). V-10 TRUE. V-11–V-14 TRUE: twarz, ok. 35 lat, włosy, granatowa bluzka zgodne z `VERA_P2_35_glowny`; piksele identyczne z bazą, którą FC uznała. V-15 n/d (brak tła z ludźmi). V-16 n/d (dłonie poza kadrem). **V-17 TRUE:** usta zamknięte, szerokość ≈ 89 px (x 770–859) ≥ 40 px (K-17), widoczne i niezasłonięte. Wysokość warg ≈ 26 px. K-51 dotyczy planów średnich, a to jest zbliżenie, więc n/d. Odnotowuję to dla FC. V-18 TRUE (poważna, cicha). V-19 TRUE (siedzi). V-20 TRUE (patrzy w prawo kadru). V-21 TRUE (Vera po lewej). V-22 n/d (brak rekwizytu w ręku).
**D.** V-23 TRUE (1 lampka, 1 stos kartek, kreda biała i żółta na półce). V-24 TRUE. V-25 TRUE (kreda na półce, zgodnie z siedzeniem od UJ8-07). V-26 n/d. V-27 TRUE.
**E.** V-28 TRUE (mapa: karta P2 §1, K1 patrzy na SW). V-29 TRUE (1 drzwi). V-30 TRUE (klamka po prawej, zawiasy po lewej). V-31 TRUE. V-32 TRUE (zamknięte). V-33 TRUE. V-34 n/d (brak akcji z drzwiami). V-35 TRUE: z K1 drzwi są w ścianie S, na wschód od środka (17309b6), więc w lewej części kadru. Tak jest (x ≈ 45–345), a blat zachodni widać w tle po prawej od środka. Okna wschodnie są za kamerą. V-36 FALSE (C): blat dwutonowy, szafki jaśniejsze niż w M09. V-37 n/d. V-38 TRUE. V-39 TRUE. V-40 TRUE (mikroskopu już nie ma). **V-41 FALSE (C):** szafki i blat nie odpowiadają M09 (ciemne drewno, jasnoszary blat). V-42 n/d (laboratorium). V-43 n/d.
**F.** V-44 TRUE (tablica ×2: same prostokąty i strzałki, brak znaków). V-45 TRUE.
**G.** V-46 TRUE. V-47 TRUE. V-48 TRUE (D4: kolory kredy nie są zgłaszane).
**H.** V-49 TRUE (K1, zbliżenie, tablica przy prawej krawędzi). V-50 TRUE względem bazy, kadr bez zmian. Sąsiednie UJ8-11 v2 i UJ8-13 nie są przyjęte, więc porównanie z sąsiadami czeka (WAIT, nie blokuje).
**I.** V-51 FALSE: zdanie „brown wooden drawer cabinets … light-grey worktop” nie jest spełnione w całości. V-52 TRUE.
**J.** V-53 TRUE (blok 11 zwolniony w §3.4). V-54 n/d (START).
**K.** V-55 TRUE: kotwice (narożnik drzwi, krawędź tablicy, koniec blatu) mają te same piksele. V-56 TRUE. V-57 n/d. V-58 n/d. V-59 n/d. V-60 n/d. V-61 n/d. **V-62 FALSE (C):** ślad łaty przy Verze i na blacie. **V-63 FALSE (C):** brak SHA maski i pliku natywnego, obszar zmian nieuzgodniony z deklaracją. V-64 n/d. V-65 n/d (plik jest i daje się zdekodować).
**Checklisty 2026-12-10:** K-47 WAIT: widać tylko fragment tablicy, a przyjętej UJ8-01 brak; piksele bez zmian od bazy. K-48 TRUE. K-49 TRUE (×1,148, ale zapis skali jest w paczce niekompletny, patrz K-52). K-50 n/d (to nie jest CLEAR). K-51 n/d (zbliżenie). **K-52 FALSE → WAIT procesowy:** brak pliku natywnego po edycji, masek M1/M2, promptu i negatywu, parametrów, zapisu skali eksportu i SHA-256 tych plików. Manifest nie ma `pass`, `method`, `replaces`, `export_transform`. Folder `poprawki_paczka_01/` zamiast `paczka_02_do_weryfikacji/` (§0.2).

## NOWE BŁĘDY (spoza rejestru; do potwierdzenia przez FC)
- **NOWY-1: niedomalowany brzeg maski przy sylwetce.** Opis: między ramieniem Very a szafką (x ≈ 872–905, y ≈ 700–830) został kremowy fragment starej szafki w kształcie schodków. Przyczyna: maska M1 kończy się na granicy chronionej sylwetki (x 869), a przebarwienie nie objęło pasa przy konturze. Reguła generowania: maska obiektu przy chronionej postaci sięga do jej konturu; pas przy sylwetce pokrywa się osobną, dokładną maską konturową, nie prostokątem. Reguła weryfikacji: wycinek ×3 wzdłuż całego konturu postaci na granicy maski; resztka koloru sprzed zmiany = FAIL V-03. Pokrewne: B-234.
- **NOWY-2: przebarwienie zamiast przemalowania („recolor”) powierzchni ciągłej.** Opis: blat ma trzy tony: brąz po lewej, niebieskoszarą plamę od frontu i jasny beż za lampką. Granica plamy jest falista, a jej zimny odcień nie pasuje do ciepłego światła. Przyczyna: maska przecina jedną płaszczyznę (blat) w połowie, a zmiana koloru objęła tylko jej część. Reguła generowania: zmiana koloru mebla obejmuje całą płaszczyznę do naturalnych krawędzi (cały blat albo nic), w świetle sceny. Reguła weryfikacji: próbka koloru w ≥3 punktach tej samej płaszczyzny; skok odcienia bez przyczyny w świetle = FAIL V-03/V-36.
- **NOWY-3: zmiany poza deklarowaną maską bez pliku maski.** Opis: ok. 4 000 px zmian w pasie x 1567–1625, poza M2. Przyczyna: wykonawca poszerzył obszar (cień), nie dołączył maski i nie zapisał zmiany. Reguła generowania: każde poszerzenie maski zapisać w raporcie i dołączyć plik maski. Reguła weryfikacji: diff na wspólnej siatce porównany z deklarowaną maską; rozbieżność bez pliku maski = V-04 FALSE (pokrewne B-235).

## Kierunek poprawki (§7)
Całe szafki x≈872–1728, y≈677–1080 ciemne drewno jak M09, łącznie z pasem przy ramieniu Very; cały blat jednym jasnoszarym tonem w ciepłym świetle; reszta identyczna. Jeśli szew zostaje, to pełna regeneracja (§0.4). Dostarczyć komplet K-52.

## Krok 8 (raport wykonawcy, przeczytany po werdykcie)
Raport ma „PASS” od Evaluatora i FC wykonawcy. Nie wspomina kremowego fragmentu przy Verze ani niebieskoszarej plamy blatu, a ja oba ślady widzę na obrazie. Werdykt się nie zmienia. Raport podaje, że były „recorded native correction masks” i „two final wall repairs” (765 px). Te naprawy tłumaczą zmiany w pasie x 1567–1625 (NOWY-3). Masek i pliku natywnego jednak nie ma w paczce, więc K-52 pozostaje WAIT. Szerokość ust wykonawcy: ≈ 77 px, mój pomiar: ≈ 89 px. Oba wyniki są ≥ 40 px.
