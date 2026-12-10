# Status weryfikacji klatek E01 sc. 7–8 — 2026-12-10

Weryfikację prowadzi sesja graficzna (AutoBot: osobny Evaluator, potem osobny Final Control, ocena na obrazie). Źródło każdego werdyktu to plik FC we wskazanym katalogu `media/grafika_api/…` na gałęzi `claude/grafika-api` (scalane przez orkiestratora do `claude/friendly-franklin-mn4e88`).
Licznik prób: liczą się tylko przebiegi ocenione, a nie próby wewnętrzne wykonawcy. Limit wynosi 5.

## Przyjęte, gotowe
| Klatka | Wersja | Uwagi | Źródło |
|---|---|---|---|
| UJ8-25 START | v2 | Przyjęta przez orkiestratora. Mała Aga zgodna z wzorcami A–D | GRAF-API-006 FC |

## Obraz dobry, brak tylko metadanych (WAIT procesowy)
| Klatka | Co dopisać | Źródło |
|---|---|---|
| Eksporty HD UJ8-22, UJ8-26, UJ8-30 | Do manifestu dopisać `scale: 1.1483 × 1.1477` i `export: 1920×1080`. PNG zostaje bez zmian, ponowna ocena obrazu niepotrzebna | GRAF-API-006 FC |
| UJ8-14 START (P02) | Dostarczyć plik natywny i maski (paczka według DECYZJE 695da97). Krzesła i drzwi są już w porządku | GRAF-API-002 FC_P02_r2_UJ8-14 |

## Do poprawki: klatki drugiej sesji (poprawki w toku)
| Klatka | Przebieg | Co poprawić | Szczegółowy FIX |
|---|---|---|---|
| UJ8-12 START | v3 = **3/5** | 1) Blat x 872–1705, y 610–700: jeden ciągły jasnoszary blat jak w M09, z ciepłą plamą światła lampy wokół jej podstawy. Bez niebieskoszarego odcienia, bez pomarańczowych wysp, bez krawędzi maski wokół lampy i kabla. 2) Styk ściany i blatu x 1565–1610, y 668–680: prosta, czysta krawędź, zapisana w masce. 3) Ściana x 1440–1560, y 485–510: wygładzić. Paczka: brak liczbowych parametrów retuszu | `2026-12-10_weryfikacja_UJ8-12v3_UJ8-02v2/FC.md` §6 |
| UJ8-02 START | v2 = **2/5** | 1) Vera w zasięgu ręki od tablicy, ok. 0,5 m (teraz ok. 1,05 m), naprzeciw przerwy między środkowymi prostokątami. Krzesła zostają za nią. 2) Geografia K1: drzwi w ścianie po LEWEJ kadru, naprzeciw tablicy. Blat z szufladami wzdłuż dalszej ściany, która styka się ze ścianą tablicy w narożniku. Teraz drzwi i blat są zamienione ścianami. Wzór układu ścian: UJ8-12 v3 | tamże, §6 |
| UJ8-27 START | R4 (= przebieg **1/5**, następny 2/5) | Prompt i negatyw bloku 26 brać dosłownie. Kamera KA szeroka, cała kuchenka w kadrze po lewej, nikt blisko kamery, Vera przy kuchence w głębi, Aga po jej prawej. Nikt nie patrzy w obiektyw (B-068). Na stole 3 kartki, krzesło Marka odsunięte i puste. Paczka: baza, donor, maski, prompt i negatyw każdego wywołania, SHA. **Wersja r8 jest już w ocenie** | `2026-12-10_weryfikacja_D2_eksporty/FC.md` „FIX — UJ8-27” |
| UJ8-11 START | v2: EVAL **BLOCK**, FC w toku | Wstępnie: pod łatą ust zostały resztki starej wargi (x≈587, y≈433; x≈575, y≈438), a §3.3(c) wyklucza łatanie maską. Paczka bez promptu, negatywu i parametrów R5. Klamka i krawędź drzwi poza tolerancją (≈812–888 / ≈907 zamiast ≈800 / ≈860). Drzwi po lewej są OK | `2026-12-10_weryfikacja_UJ8-11v2_UJ9-01v2/EVAL_a.md`; FC w toku |
| UJ9-01 START | v2: EVAL **BLOCK**, FC w toku | Wstępnie: urwany przewód z ciemną plamą po usuniętym telefonie (x≈1095–1140, y≈720–745). Długopis w LEWEJ ręce Marty (FC sprawdza, czy źródło określa rękę). Brakujący rząd i obsadzone biurka są już OK | `…/EVAL_b.md`; FC w toku |
| UJ8-04 START | v2: **w ocenie** | — | GRAF-API-010 (w toku) |

## Do poprawki: pozostałe klatki paczki 02 (FC_P02, nikt ich jeszcze nie poprawił)
| Klatka | Co poprawić |
|---|---|
| UJ8-03 | Usunąć drugą białą kredę z półki (x≈1518–1571, y≈785–815); drzwi i blat na osobnych ścianach (jak UJ8-02) |
| UJ8-05-06 | Drzwi i blat na dwóch ścianach z narożnikiem (karta §1 K1), nie na jednej ciągłej ścianie (B-228) |
| UJ8-08 | Krzesło Very obok krzesła Marka (ok. 0,5 m między środkami siedzisk), ok. 1,5 m od tablicy. Tablica w stanie B (biała strzałka + żółte ✓, B-239). Vera w płaskich butach, nie w czółenkach |
| UJ8-09 | Usunąć puste krzesło Marka z kadru (x 1185–1490), Marek siedzi gdzie indziej (B-010) |
| UJ8-13 | Usunąć puste oparcie krzesła Very przy tablicy (x 225–350, y 930–1080) (B-010) |
| UJ8-15 | Dodać stolik z lampką przed oknami w lewej części kadru, jak w UJ8-14 i M09 (B-022); rozstaw krzeseł jak w UJ8-14 |
| UJ8-16 | Krzesła ok. 1,5 m od tablicy (teraz 0,3–0,4 m); Vera w płaskich butach |
| UJ8-17 | Dwa okna zamiast trzech (B-228); tablica w stanie B; krzesło Marka obok Very |
| UJ8-18 | Usunąć brązową schodkową łatę zasłaniającą biodro i nogę Very (x≈1565–1675, y 500–700); stolik w tym samym miejscu co w UJ8-16 |
| UJ8-21 | Marek na tylnym krześle przed kredensem (jak UJ8-20/-23); eksport bez powiększenia małego wycinka (teraz 960×540 ×2, limit ×1,5) |
| UJ9-03 | Marta na wprost swoich monitorów (teraz na prawym końcu blatu); jej telefon po prawej jak w UJ9-01; usunąć kartkę z pustego biurka |
| UJ9-15 | Usunąć ostrą schodkową krawędź w rozmytym tle przy włosach (x≈995–1045, y≈520–645, B-236); eksport z pliku natywnego, bez wycinka ×1,667 |
| UJ9-17 | Jak UJ9-15 (ta sama krawędź tła) + oczyścić ślady maski pod tęczówką lewego oka i obrys tęczówki prawego (B-234/B-190) |

Paczka każdej poprawki według DECYZJE 695da97: plik natywny, maski i łaty, prompt i negatyw dosłownie, parametry, skala eksportu, SHA-256. Brak któregokolwiek z tych elementów daje WAIT procesowy.

## W toku (wyniki zostaną dopisane)
- GRAF-API-009 FC: UJ8-11 v2, UJ9-01 v2.
- GRAF-API-010 EVAL + FC: UJ8-04 v2, UJ8-27 r8.

Plik aktualizuje sesja graficzna po każdym FC.
