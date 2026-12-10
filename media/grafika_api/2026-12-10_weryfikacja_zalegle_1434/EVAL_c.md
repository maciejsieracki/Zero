# EVAL c — GRAF-API-012, węzeł c: UJ9-15 START v2 i UJ9-17 START v2

Evaluator niezależny (adwokat diabła), runda 1. Kopia tylko do odczytu `src7`. Źródła §2 ORKIESTRACJI przeczytane: INSTRUKCJA_WERYFIKACJI_ZDJEC (§3 A–K, §5–§7), skill zero-weryfikacja, CHECKLISTY (K-17, K-43…K-52), REJESTR (B-190, B-234, B-236, B-241, B-242), INSTRUKCJA klatek §11, brief bloki 43/45 i §3/§4.3, karta sc. 8 (`KARTY_UJEC_scena6.md`: UJ9-15/-17 bez mowy, wycinka nie przewiduje), DECYZJE (581464d skala ×1,5, nota „pełna lista elementów paczki”, nota K-17 szerokość ust), wzorce `MARTA_38_glowny`/`_3_4_lewo`, kanon tła `UJ7-11_start_v5.jpg`. Dowody (wycinki, profile, skrypty): `/tmp/claude-0/s/401935945138/scratchpad/eval_012c/`.

**Sekcja 1–3 zapisana PRZED lekturą plików .md wykonawcy.**

## 1. Tożsamość plików (SHA-256 zgodne z manifestami)

| Plik | Wymiar | SHA-256 |
|---|---|---|
| UJ9-15_start_v2.png | 1920×1080 RGB | 67fca974…87486e ✔ |
| UJ9-15_start_v2_native.png | 1672×941 | b50929eb…a80274 ✔ |
| UJ9-17_start_v2.png | 1920×1080 RGB | 188e1807…6797f2 ✔ |
| UJ9-17_start_v2_native.png | 1672×941 | 295f3da5…7eac ✔ |
| UJ9-17_start_v2_maska.png | 1672×941 L (0/255) | afa0b5bb…fb3c ✔ |

Pomiary techniczne:
- Eksport = natywny ×1,148 (1920/1672; 1080/941 = 1,148) Lanczos, różnica 0 (max 0) dla obu klatek. **Skala ≤ ×1,5 — OK (581464d).**
- Test „×1,5 i powrót”: eksport v2 0,662 / 0,661 (v1: 0,294 / 0,295); natywny 0,947 — nie jest prostym powiększeniem.
- v2 ma **dokładnie ten sam kadr co v1** (najlepsze przesunięcie 0,0 px; różnica tylko tonalna/detal). Natywny 1672×941 powstał więc z tego samego wycinka co v1 (re-render), a nie z nowej generacji planu → pochodzenie natywnego musi opisać paczka (pkt 4).
- UJ9-17 vs UJ9-15 (siatka natywna): 1618 zmienionych px, **wszystkie w masce, 0 poza maską**; maska = 2 obszary dokładnie w szparach powiek (L: x 1008–1040, y 408–433; P: x 1111–1168, y 403–426 natywnie; eksport ok. 1158–1194 × 468–497 i 1276–1341 × 463–489).

## 2. Checklista §3 (UJ9-15 / UJ9-17)

| Pkt | UJ9-15 | UJ9-17 | Dowód |
|---|---|---|---|
| V-01 16:9, bez pasów | T | T | 1920×1080, brzegi czyste |
| V-02 jeden kadr | T | T | — |
| V-03 brak śladów edycji | T | **F** | 17: resztki starego obrysu tęczówki pod maską (pkt 3) |
| V-04 lokalność poprawki | n/d (re-render całości) | T | 0 px poza maską; kadr = v1 |
| V-05 bryły/skala | T | T | — |
| V-06/07 styl, światło | T | T | anime, popołudnie, ciepłe smugi z okien |
| V-08 epoka | T | T | — |
| V-09/10 1 osoba, nic przy obiektywie | T | T | monitor+telefon w rogu = plan biurka, < ¼ kadru |
| V-11–14 twarz, wiek, włosy, strój | T | T | vs `MARTA_38_glowny`/`_3_4_lewo`: brązowe oczy, NISKI luźny kok z pasmami, grafitowa kurtka ze stójką, ciemna koszulka; wiek ~38 |
| V-15 statyści ≠ bohaterowie | T | T | nieostrzy, bez koka/kucyka bohaterek |
| V-16 dłonie | n/d | n/d | brak dłoni w kadrze |
| V-17/K-17 usta | T | T | zamknięte; szerokość od kącika do kącika ok. 100 px (x≈1216–1316); bez mowy |
| V-18 emocja | T | T | neutralna; 17: cień w oczach |
| V-20 wzrok | T | T | 15: tęczówki w lewo na monitor; 17: w lewo-w górę (górna powieka nachodzi na tęczówkę) |
| V-21 strona | T | T | twarz w prawej połowie, 3/4 w lewo |
| V-23–25 rekwizyty | T | T | 1 telefon biurkowy (słuchawka wzdłuż lewego boku) przy monitorze, jak kanon UJ7-11 |
| V-35/41/43 geografia | T | T | ściana czołowa z ciemnym panelem po lewej, potem rząd okien — zgodnie z UJ7-11; telebim poza kadrem |
| V-42 obsada | T (z zastrzeżeniem rozmycia) | T | nad każdym widocznym oparciem głowa operatora; nikt nie stoi |
| V-44/45 tekst, logo | T | T | wyświetlacz i klawisze telefonu puste, ekrany bez znaków |
| V-46/47 ukłon, gesty | T | T | — |
| V-49/50 kamera, plan | T | T | zbliżenie z przodu-lewej; 17 = kadr 15 |
| V-53/54 HELD, para | n/d | n/d | blok 43/45 „gotowy”; nie TRYB KLATEK |
| V-62/K-43 (B-234) | n/d | **F** | pkt 3 |
| V-63/K-44 | n/d | T | ta sama siatka, SHA bazy/maski/wyniku |
| V-64/K-45 (B-236) | **T** | **T** | pkt 3 |
| K-49 skala | T (×1,148) | T (×1,148) | pkt 1 |
| K-52 paczka | pkt 4 | pkt 4 | — |

## 3. Dawne zarzuty FC_P02 — stan na v2

| Zarzut | Stan | Dowód |
|---|---|---|
| UJ9-15/-17: ostra schodkowa krawędź tła x≈995–1045, y≈520–645 (B-236) | **USUNIĘTY** | `15v2_seam_x3.png`, `_ac.png` vs `15v1_seam_x3.png`: ukośna granica zniknęła; mapa krawędzi `15v2_edges.png` bez ostrych wysp w tle; zamglony pas z v1 usunięty |
| UJ9-15/-17: eksport z wycinka 1152×648 ×1,667, brak natywnego (B-241) | **USUNIĘTY co do skali** (×1,148, natywny w paczce) | pkt 1; pochodzenie natywnego — pkt 4 |
| UJ9-17: ciemne punkty pod tęczówką lewego oka (B-234/B-190) | **NADAL WIDOCZNY** (mniejszy) | Pierwszy wiersz pod dolną krawędzią maski, natywny x 1020–1028, y≈433 (eksport ≈1171–1180, 497): L = 40–93 przy sąsiadach 150–220; to niezmieniony fragment dolnego obrysu STAREJ tęczówki z UJ9-15 tuż za maską, teraz pod białkiem. `L_eye_15vs17_x12.png`, `17_eyes_export_x4_annot.png` |
| UJ9-17: ubytek obrysu tęczówki prawego oka | **Obrys tęczówki poprawiony**, ale ten sam mechanizm: ciemna „wcinka” w linii dolnej powieki natywny x 1127–1131, y 426 (eksport ≈1294–1299, 489): L 79–105 przy linii powieki 128–154 — resztka dolnego obrysu starej tęczówki | `R_eye_15vs17_x12.png` |

Maska kończy się na linii powieki zamiast obejmować cały ślad starej tęczówki (B-234: „maska obejmowała część widocznego śladu”). Widoczne w ×3–×4; według B-242 powiększenie nie obniża wagi.

## WERDYKT OBRAZOWY (przed lekturą .md)

- **UJ9-15 START v2: obraz CLEAR** — wszystkie punkty T lub n/d z powodem; zarzut B-236 usunięty, skala ×1,148. Status końcowy zależy od kompletności paczki (pkt 4).
- **UJ9-17 START v2: BLOCK** — V-03/V-62 FALSE (B-234/B-190): resztki obrysu starej tęczówki na dolnej granicy maski w obu oczach. Ocena: przebieg kolejny tej klatki (licznik kontynuowany przez orkiestratora).

## 4. Paczka (K-52) — czytane PO zapisaniu werdyktu obrazowego

| Element | UJ9-15 | UJ9-17 |
|---|---|---|
| plik natywny | jest (1672×941) | jest |
| maski/łaty | n/d („no masks or patches”) | jest maska (SHA ✔) |
| prompt i negatyw dosłownie | jest (`_produkcja.md`) | **BRAK** (brak `_produkcja.md`; raport tylko opisuje zmianę) |
| parametry | jest (imagegen, 1 wywołanie, referencje z SHA; seed niepodany przez narzędzie — zaznaczone) | **BRAK** (narzędzie, wywołanie, wejścia edycji) |
| skala | jest w raporcie (×1,14833 / ×1,14772); manifest JSON bez pola skali | w raporcie „około ×1,148”; manifest bez skali |
| SHA-256 | jest | jest |

Raport UJ9-15 tłumaczy identyczny kadr z v1: stara klatka była wejściem „tylko do kompozycji”, nowa generacja natywna. Zgadza się to z moim pomiarem (natywny nie jest prostym powiększeniem: 0,947). Raporty nie zmieniają werdyktów obrazowych. „PASS” wykonawcy dla UJ9-17 nie odnosi się do resztek obrysu na granicy maski.

## 5. Werdykty końcowe

| Klatka | Werdykt | Powód |
|---|---|---|
| **UJ9-15 START v2** | **CLEAR** | Checklista T/n/d; B-236 usunięty; ×1,148 z natywnym; paczka kompletna. Uwaga formalna bez numeru rejestru: manifest JSON nie ma pola skali (skala jest w raporcie). |
| **UJ9-17 START v2** | **BLOCK** + WAIT procesowy | V-03/V-62 FALSE (B-234/B-190): resztki dolnego obrysu starej tęczówki tuż za dolną granicą maski w obu oczach. Do tego K-52: brak promptu/negatywu i parametrów edycji. |

## 6. Minimalny FIX

```text
FIX dla E01_SC08_UJ9-15_start_v2.png: brak zmian w obrazie. Formalnie dopisz do MANIFEST_UJ9-15.json pole "export_scale": [1.14833, 1.14772] i "crop": [0,0,1672,941].
```

```text
FIX dla E01_SC08_UJ9-17_start_v2.png: zmień TYLKO poniższe, a wszystko inne zostaw identyczne (kadr, kamera, twarz, włosy, tło, siatka 1672×941, eksport ×1,148 Lanczos):
1. Lewe oko (kadr-lewo): poszerz maskę o 2–3 px w dół pod dolną krawędzią szpary, natywnie x 1017–1030, y 431–435 (eksport ≈1168–1183 × 495–500). Zamaluj ciemny odcinek po starej tęczówce (L 40–93) kolorem i jasnością sąsiedniej linii dolnej powieki (L ok. 150–180), linia ciągła jak dalej w prawo.
2. Prawe oko (kadr-prawo): to samo, natywnie x 1125–1133, y 425–428 (eksport ≈1292–1301 × 488–492); linia powieki jak w x 1117–1125 (L ok. 130–150).
Nie: nie ruszaj tęczówek, białek, rzęs ani powiek poza tymi pasami; 0 zmian poza nową maską.
Wejścia: UJ9-15_start_v2_native.png (baza, SHA b50929eb…) + obecny UJ9-17_start_v2_native.png + nowa maska.
Paczka: dołącz E01_SC08_UJ9-17_start_v2_produkcja.md z narzędziem, wywołaniem, promptem i negatywem dosłownie, SHA nowej maski i wyniku; pole skali w manifeście.
```

Licznik przebiegów UJ9-17 prowadzi orkiestrator (bez zerowania). UJ9-17 dziedziczy z bloku 43, a UJ9-15 v2 jest CLEAR, więc poprawka dotyczy tylko oczu.

DEPLOY/PUSH: NIE WYKONANO. Bez commita, bez płatnego API.
