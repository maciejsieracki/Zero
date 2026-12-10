# FC — GRAF-API-010 (UJ8-04 START v2, UJ8-27 START r8)

Final Control, runda 1. Nie byłem Evaluatorem ani zlecającym. Źródła: kopia src6. Klatki otwierałem przez Read, a wycinki i pomiary robiłem w `python3 -I` + PIL. Zapisane są w `/tmp/claude-0/s/401935945138/scratchpad/fc_010/`.

## Werdykty

| Klatka | EVAL | **FC** | Przebieg |
|---|---|---|---|
| UJ8-04 START v2 (blok 4) | BLOCK | **BLOCK** | 2/5 (następny 3/5) |
| UJ8-27 START r8 (blok 26) | BLOCK + DECISION (talerz) + WAIT | **BLOCK** (talerz = FAIL) + WAIT ciągłości | 2/5 (następny 3/5) |

Zmiana: talerz w UJ8-27 przechodzi z DECISION_REQUIRED na **FAIL**. Podstawa: rozstrzygnięcie orkiestratora Q1 = TAK, przekazane do FC w trakcie oceny (poprawka briefu PORZADKI-sc7-sc8-03, zlecenie df28fdb). W src6 nie ma jeszcze noty w DECYZJE ani zmiany bloku 26. Werdykty klatek się nie zmieniają.

## 1. Zlecenie przed ocenami

Kolejność commitów: ZLECENIE 7dd57c7 (14:56:38) → EVAL_a w a31e3ae (15:01:21) → EVAL_b 7687ca1 (15:04:05). ID GRAF-API-010, węzły a i b oraz pliki są spójne. **TRUE.**

## 2. UJ8-04 START v2

Porównanie bazy P01 (Lanczos do 1920) z v2 w plikach `a_*.png`:

- **Obwódka przy lewym barku: POTWIERDZONA** (`a_lbark.png`). Nad konturem koszuli, x≈700–900, y≈690–780, biegnie beżowy pas szerokości ok. 10–15 px w kolorze dawnej ściany, a przy nim pionowe smugi „grzebienia”. Odpowiada to B-234, B-236 / K-45 i V-64.
- **Duch słupka w lewym oknie: POTWIERDZONY** (`a_lokno.png`, `a_lokno_boost.png`). Profil w pliku natywnym przy y=300: szyba 35, plateau 42–45 na x 378–426, słupek 54–75 na x 434–490. Słupek jest podwojony i rozmyty, a kolumny szyb nierówne (≈240 / ≈176 px nat.). Odpowiada to B-190 i V-03.
- **Resztki ramy przy prawym barku: POTWIERDZONE** (`a_pbark.png`). Ciepłe fragmenty leżą na linii barku, x≈1560–1607, y≈758–785.
- **Ściana w szczelinie kępki: POTWIERDZONA** (`a_kepka.png`). W szczelinie x≈1250–1300, y≈10–50 widać beż, a tuż obok, poza włosami, jest granatowa szyba. Pionowe przejście przy x≈1203 to nowa krawędź filara, a nie szew.
- **Proporcja: POTWIERDZONA.** Mój profil przy nat. y=20:
  - ściana filara ≈ x 816–1030 (215 px), z półcieniem do ≈1090;
  - lewe okno ≈ x 112–810 (≈700), stosunek 0,31–0,34;
  - prawe okno ≈ x 1100–1630 (≈530), stosunek **0,41–0,45**.
  - Przedział 0,27–0,36 pochodzi z warunku zaliczenia **K-004** i z POPRAWKI_PACZKA_01 §3.2(b). Wyprowadzono go z UJ8-10 (≈0,27) i z celu „≈1/3 okna” FC P01-a. M09 ma 0,4–0,6, ale K-004 jest wiążący dla każdego okna. Sama proporcja nie byłaby jedyną przyczyną BLOCK, bo ślady maski wystarczają.
- **Przyczyna źródłowa:** §3.2(c) kazał zostawić 4–6 px pas tła przy konturze; po zamianie ściany na szybę pas stał się halo (sprzeczne z K-45). Zob. pkt 5.
- **Licznik:** P01 = przebieg 1, v2 = przebieg 2/5 (K-004 „W POPRAWIE, przebieg 2 z 5”). **TRUE.**

## 3. UJ8-27 START r8

- **Szew pod oprawą: POTWIERDZONY** (`b_szew.png`, R6 nad r8, ×4). Pod oprawą, x≈1400–1435, y≈810–820, leżą szare drobiny siedziska usuniętego krzesła. Granica jest schodkowa, a przy prawej nodze stołu (x≈1433) biegnie jasny pionowy pasek. Odpowiada to B-234 / K-43 i V-62. Maska (eksport) ma zakres x 1307–1476, y 565–922.
- **Proporcje Agi: POTWIERDZONE co do kierunku, z korektą opisu.** Mierzyłem tak samo na obu obrazach: czubek (z kosmykami) → broda = 1 głowa.
  - **Wzorzec B:** czubek 31, broda 570, głowa 539 px. Rąbek 1288 (2,33 gł.), podeszwy ≈2258 (**4,13 gł.**). Przy czubku 45 bez kosmyków: 4,22.
  - **r8:** czubek 470, broda 570, głowa ≈100 px. Rąbek 746 (2,76 gł.), podeszwy ≈994 (**5,24 gł.**). EVAL podał 5,10, różnica mieści się w ±1 px odczytu.
  - **Perspektywa:** futryna i lodówka są pionowe, więc kamera jest poziomo i rzut postaci zachowuje proporcje; szeroki kąt poza osią powiększyłby głowę, nie zmniejszył. Nie tłumaczy różnicy.
  - **Poza:** głowa jest odchylona w górę, w ¾. Daję hojną korektę skrótu +5–10%: głowa 105–110 px, czyli **4,8–5,0 gł.**, nadal o 13–20% więcej niż B. Dla porównania R4 odbiegał od B tylko o ≈+4% (rąbek 2,46 wobec 2,36).
  - **Korekta EVAL:** udział nóg w wysokości (B 0,44, r8 0,47) i tułowia (0,32 / 0,34) jest prawie taki sam jak we wzorcu B. Odchylenie wynika głównie ze **zbyt małej głowy względem ciała**, a nie z „dłuższych nóg”. Narusza to zdanie bloku 26 „a large head in relation to the body” i negatyw „adult proportions”. Postać czyta się jako starsze dziecko niż „young child” z B. Różnica wykracza poza rozrzut obserwowany w R4. V-11/V-12: **FALSE.** Q3 (tolerancja liczbowa) pozostaje zasadne.
- **Talerz: FAIL** (rozstrzygnięcie Q1). Stół jest w kadrze (x≈1075–1505, y≈680–790). Są na nim 3 kartki i kubek, a nie ma talerza, podkładki ani sztućców. Zarzut ten jest powodem BLOCK na równi z F1 i F2.
- **Ciągłość z UJ8-24 START v2: WAIT** (B-230), bo poprzednik nie jest przyjęty. **TRUE.**
- **Dawne zarzuty usunięte:**
  - kadr KA obejmuje całą kuchnię, kuchenka mieści się w całości (x≈12–315) i nikt nie stoi przy obiektywie (B-227);
  - Vera patrzy w dół na garnek, Aga w górę ku Verze (B-068/070);
  - łyżka w prawej dłoni; paczka K-52 kompletna.
- **Licznik:** FC D2 ustaliło, że R4 = przebieg 1/5. R5–R7 to próby wewnętrzne (B-237), więc r8 = **przebieg 2/5. TRUE.**

## 4. BLOCK zamiast WAIT i ukryte uwagi

- Oba BLOCK mają podstawę obrazową; żaden nie powinien być WAIT. WAIT w UJ8-27 dotyczy tylko ciągłości; Q2 (usta Agi ≈16 px w oknie mowy) dotyczy klipu i END.
- Brak CLEAR, więc B-242 / K-50 bez zastosowania. Brak skryptu kompozytu UJ8-04 to uwaga procesowa, bez WAIT.

## 5. Nowe błędy i duplikaty

- UJ8-04 F1/F2/F4 i szew UJ8-27 = **duplikat B-234** (UJ8-04 także B-236/K-45); bez nowego numeru. Dopis do B-234: *rób* — przy zmianie jasności tła za konturem prowadź maskę do konturu albo regeneruj; *nie rób* — nie zostawiaj pasa starego tła; *sprawdź* — wycinek ×2 wzdłuż konturu. Poprawić też §3.2(c) paczki 01.
- UJ8-04 F3 = B-190, F5 = B-228. Talerz = B-030/B-230 (rozstrzygnięty Q1).
- **Nowy wpis (do tematu reguł):** proporcje małej Agi — głowa mniejsza niż na wzorcu B; *sprawdź* wysokość w głowach tą samą metodą na wzorcu i klatce, z korektą pozy; próg ustala orkiestrator (Q3).

## 6. FIX

**UJ8-04 START v2 → v3 (przebieg 3/5):** blok FIX z EVAL_a przyjmuję bez zmian (pełna regeneracja bloku 4 albo nowa maska do samego konturu, bez pasa 4–6 px). Dopisuję jeden warunek: „pillar/window 0.27–0.36 for EACH window, measured at native y=20”.

**UJ8-27 START r8 → przebieg 3/5:**
```text
FIX for E01_SC07_UJ8-27_start_r8.png: keep KA framing, camera, Vera, kitchen, light and props identical, change ONLY:
1. Aga: a young child exactly as AGA_P2_mala_sylwetka (B): a LARGER head in relation to the body (whole figure about 4 heads tall, sweater hem about 2.4 head-heights below the crown); same face, hair, clothes, pose, gaze up at Vera.
2. On the round table: one plate on a placemat with a fork, as in M10 and UJ8-24 START v2, next to the three sheets and the pencil cup.
3. Under the table apron (frame-right): no trace of the removed chair; floor and apron shadow continuous, no grey specks, no stepped edge, no light strip at the right table leg.
Do NOT: move the camera, change Vera, add a bow or clip, add text.
Input: r8 + AGA_P2_mala_sylwetka + AGA_P2_mala_glowny + M10_mirrored.
```
Przy retuszu punktu 3 maska ma inną geometrię i obejmuje cały ślad z marginesem (K-43).

## 7. Najsłabszy węzeł

**Węzeł b.** Zarzut proporcji jest słuszny, ale opisany przez „dłuższe nogi”, bez korekty pozy, a obraz wskazuje na zbyt małą głowę. Szew opisano trafnie. W procesie najsłabszym punktem nie jest jednak ocena, tylko **instrukcja §3.2(c)**: jej pas ochronny wytworzył halo w UJ8-04.

DEPLOY/PUSH: NIE WYKONANO (bez commita, bez płatnego API).
