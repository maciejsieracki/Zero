# EVAL_a — UJ8-11 START v2 (GRAF-API-009, węzeł a, runda 1)

**Rola:** Evaluator, niezależny. **Klatka:** `media/grafika_wyniki/E01_sc7_sc8/poprawki_paczka_01/uj8_11_v2/E01_SC07_UJ8-11_start_v2.png` @ 4ec48ea (cd04f9a), SHA-256 `55073494…fabe4`. **Przebieg:** 2 z 5 (paczka 01 §3.3, blok 10, K4).
**Werdykt zapisany przed przeczytaniem plików .md wykonawcy** (ORKIESTRACJA §4).

## WERDYKT: **BLOCK**

1. **V-03 (C) / V-62, B-234, B-190: ślad starych ust w łacie R7.** Wewnątrz maski ust Very zostały półprzezroczyste resztki dolnej wargi z R5. Kropka na eksporcie przy x≈585–589, y≈431–435 (natywnie x 510–512, y 376–378, luminancja 149 przy skórze 164, w R5 było tam 116–128). Pod cieniem wargi jest też słaby łuk przy x≈570–580, y≈437–440 (natywnie y 382–383, Δ≈5–8). Na wycinku ×3 z podniesionym kontrastem (metoda V-03) ślad jest widoczny. Przy 1:1 go nie widać, ale według B-242 i K-50 potrzebne powiększenie nie obniża wagi. §0.4 mówi wprost: przy jakimkolwiek duchu łatę się odrzuca.
2. **Metoda niezgodna z §3.3(c).** §3.3 wymaga pełnej regeneracji: „No masks M1/M2”, a M2 to dawna maska ust Very. §0.4 dopuszcza edycję lokalną tylko tam, gdzie plik ją przewiduje. Dostarczony obraz to pełna regeneracja R5, na którą nałożono łatę ust R7 przez maskę (611 px). Właśnie ta łata zostawiła ślad z pkt 1.

## Pomiary własne (python3 -I, PIL; wycinki w scratchpad `eval_11v2/`)

| Kontrola | Wynik |
|---|---|
| SHA-256 (sha256sum -c, 7 plików PNG) | zgodne z SHA256SUMS i MANIFEST |
| Format V-01 | 1920×1080, RGB, bez alfy, bez pasów — TRUE |
| Skala eksportu K-49 (581464d) | natywny 1672×941 → ×1,148, bez kadrowania; Lanczos(native) = eksport, maxdiff 0 — TRUE |
| R5 a baza P01 | różni się w 1 571 613 z 1 573 352 px (średnio 26,6), więc to nowy obraz, nie powiększenie P01 — TRUE (V-63) |
| Native a R5 | 574 zmienione px, wszystkie w masce, 0 poza nią. Według V-62 to nie dowodzi poprawności treści (zob. BLOCK 1) |
| Szew na granicy maski | średni skok 6,3 (w R5 7,2): brak twardego szwu, problemem jest duch wewnątrz maski |

## §3.3 punkt po punkcie (wymaganie → obraz)

| Wymaganie §3.3 (b)/(g), K-005 | Pomiar na eksporcie | Ocena |
|---|---|---|
| Drzwi w LEWEJ połowie kadru, za Verą (kanon widok_S, 17309b6/e573de6) | futryna x≈467–936, skrzydło x≈500–907; całość < 960 | TRUE |
| Krawędź zawiasowa z ościeżnicą x≈450 | futryna 467, krawędź skrzydła ≈500 | ~TRUE (+17/+50) |
| Krawędź klamki z ościeżnicą x≈860 | krawędź skrzydła ≈907, futryna ≈936 | **FALSE przy ścisłym odczycie** (+47/+76, więcej niż ±35) |
| Klamka x≈800, y≈510, między głowami | dźwignia x≈812–888 (rozeta ≈873), y≈475; leży między włosami Very (≈625) a włosami Marka (≈1150) | położenie ~ (+73/−35); widoczność TRUE |
| Szerokość skrzydła ≈410 ±35 | ≈407 px | TRUE |
| Szerokość / (góra–klamka) ≈0,9 jak w UJ8-12 | 407 / 411 ≈ 0,99 (z 0,9 wynika 370 ±35, czyli granica 405) | na granicy, +2 px |
| Proporcje fizyczne (V-05, V-33) | skrzydło: góra y≈64, próg ≈1035, wysokość ≈971 px; przy 2 m szerokość ≈0,84 m | TRUE |
| ≥60 px ściany między ościeżem okna a futryną | ościeże kończy się przy x≈333, futryna przy 467, czyli ≈134 px | TRUE |
| Jedno skrzydło, zawiasy z lewej, klamka z prawej, drzwi zamknięte (V-29–V-32) | jedno skrzydło. Górny zawias widać przy x≈497, y≈120; dolny zasłania Vera (naturalnie). Klamka dźwigniowa z prawej, drzwi zamknięte | TRUE |
| Prawa połowa (x 960–1920): gładka ściana, bez futryny i ducha (×3) | gładka ściana, ciepła, ton zbliżony do ściany przy oknie | TRUE |
| E2: usta Very neutralne, kąciki poziomo | linia prosta, wargi razem; szerokość 40–41 px (x 549–589, y≈426). Ślad łaty, zob. BLOCK 1 | kształt TRUE, technika FALSE |
| K-17/K-51 (48eb079): nikt nie mówi | blok 10 „Czy mówi: nie”; karta P2 „NIGDY: nikt nie mówi”. Vera ≈40 px, Marek ≈73 px; oboje usta zamknięte | TRUE |
| Pełna regeneracja, nie wycinek P01 | R5 to nowy obraz, ale z łatą maską (BLOCK 2) | FALSE (metoda) |
| Eksport 1920×1080 RGB | zob. wyżej | TRUE |

## Checklista §3 A–K (skrót)

- **A:** V-01 TRUE; V-02 TRUE; **V-03 FALSE (C)**; V-04: n/d w sensie edycji obszaru, bo to nowa generacja; lista TRUE z P01 zachowana (Vera po lewej, Marek po prawej, okno z lewej, krzesła, ubrania); V-05 TRUE.
- **B:** V-06 TRUE (anime, cel shading, malowane tło), V-07 TRUE (ciepłe lampki, ciemne okno ze światłami miasta, bez świetlówek), V-08 TRUE (brak urządzeń).
- **C:** V-09 TRUE (dokładnie 2 osoby). V-10 TRUE. V-11 i V-12 TRUE: twarze zgodne z `VERA_P2_35_glowny` i `DABROWSKI_P2_41_glowny` (zestawienie `identity.png`), wiek zgodny. V-13 TRUE. V-14 TRUE: granat Very, oliwkowa koszula Marka z kieszenią po jego lewej (kadr-prawo), rękawy podwinięte. Uwaga kosmetyczna: rękawy Very sięgają nadgarstków, jak w P01. V-16: dłonie ucięte dolną krawędzią, palców nie widać, nie ma czego liczyć. V-17 TRUE. V-18 TRUE (Vera neutralna, Marek neutralny). V-19, V-20, V-21 TRUE. V-22 n/d (brak rekwizytów w dłoniach).
- **D:** V-23 TRUE (2 krzesła; tablica i kreda poza kadrem K4). V-24–V-27 TRUE.
- **E:** mapa K4 (patrzy na S, wschód po lewej): okna wschodnie z lewej, drzwi na wschód od środka, czyli kadr-lewo. V-29–V-33 TRUE. V-35 TRUE. V-36 TRUE. V-40 TRUE (brak tablicy na ścianie bocznej). V-41 TRUE. V-42 n/d (laboratorium). Koniec blatu zachodniego z prawej (karta w. 176) nie jest widoczny; lista TRUE §3.3 dopuszcza to w tym ciasnym planie.
- **F:** V-44 i V-45 TRUE (×3: okno, futryna, klamka; brak znaków).
- **G:** V-46 i V-47 TRUE.
- **H:** V-49 TRUE (K4, bliska dwójka na wprost). V-50 TRUE. V-55 (K-36): kotwice to krawędź okna (szpros x≈140, rama ≈255), oparcia krzeseł (x≈155–200, 800–840, 940–985, 1720–1765) i futryna drzwi. Kadr zgodny z P01 po przeskalowaniu, postacie nieco większe (ciaśniej). Klamka zgodnie z §3.3 nie jest tam, gdzie w P01.
- **I:** V-51 TRUE dla treści bloku (Vera patrzy na Marka, Marek na tablicę nad obiektywem, drzwi zamknięte, oboje siedzą). V-52 TRUE.
- **J:** V-53 TRUE (blok zwolniony, PORZADKI-sc7-sc8-02 zamknięte). V-54 n/d (START).
- **K:** **V-62 i V-63 FALSE**: duch w masce, łata wbrew metodzie §3.3. Komplet paczki (K-52, 695da97) sprawdzam po werdykcie, zob. niżej.

## Kierunek poprawy (przebieg 3 z 5)

- Pełna regeneracja według §3.3(d)/(e) bez żadnej łaty, z neutralnymi ustami Very już w generacji.
- Drzwi bliżej współrzędnych: krawędź zawiasowa ≈450, krawędź klamki ≈860, klamka ≈800/510, stosunek ≈0,9.
- Jeżeli orkiestrator dopuści jednak edycję lokalną ust (decyzja techniczna, nie moja), maska musi objąć cały dawny kształt warg i ich cienia z R5 (natywnie co najmniej x 488–522, y 358–386). Potem kontrola ×3 z kontrastem: zero resztek.

DEPLOY/PUSH: NIE WYKONANO. Commit: nie wykonano.

---
## Po werdykcie: pliki .md wykonawcy (werdykt bez zmian)
- Raport v2 opisuje przebieg jako „poprawkę ust Very” na R5 („mask… 611 px, poza maską zero”). To potwierdza BLOCK 2: §3.3 przewiduje pełną regenerację bez masek. Liczba „0 poza maską” nie dowodzi treści (V-62), a duch z BLOCK 1 leży wewnątrz maski. Prompt R7 zawiera nawet zdanie „do not retain the old sloped line or its remnants”, a resztki zostały.
- **K-52 (695da97): paczka niekompletna.** Prompt i negatyw R7 są dosłownie, ale prompt, negatyw i parametry generacji **R5**, czyli pełnej regeneracji, z której pochodzi cała klatka, nie występują w żadnym pliku paczki (MANIFEST nie ma takich pól). Seed, model i siła R7 są opisane jako „unknown”. Samo to dałoby WAIT procesowy; werdykt BLOCK go obejmuje.
- Werdykt końcowy bez zmian: **BLOCK** (V-03/V-62/V-63 C; B-234, B-190; metoda §3.3(c)); dodatkowo K-52 niespełniony.
