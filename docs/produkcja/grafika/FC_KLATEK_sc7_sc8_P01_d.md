# Final Control: klatki sc. 8, paczka 01, węzeł P01-d

- **Podstawa:** siedem PNG E01_SC08_* obejrzanych w całości i na własnych cropach (scratchpad, poza repo). Ocena Evaluatora: `OCENA_KLATEK_sc7_sc8_P01_d_r1.md`.
- **Techniczne:** SHA-256 = `SHA256SUMS.txt`. UJ9-16 ma 1920×1080, reszta 1672×941 (V-01 FALSE).
- **Wzorce:** karta sc. 6, brief bloki 31, 33–36, 39, 44, V-01…V-65, B-227…B-237, K-002, `MARTA_38_*`, `DYZURNA_30_*`, `glowny_v6`, `widok_S_v5`, S2-H 3,5 s.
- **UJ9-03:** brak w paczce.
- **D6:** otwarta, więc bloki 33–36 i 39 = HELD (V-53).

| Klatka | Evaluator | FC |
|---|---|---|
| UJ9-02 | BLOCK | **ODRZUCONA** (zgoda + F1, F2) |
| UJ9-04 | BLOCK | **ODRZUCONA** (zgoda) |
| UJ9-05 | BLOCK | **ODRZUCONA** (zgoda) |
| UJ9-06 | BLOCK | **ODRZUCONA** (zgoda) |
| UJ9-07 | BLOCK | **ODRZUCONA** (zgoda + F3) |
| UJ9-10 | BLOCK | **ODRZUCONA** (zgoda) |
| UJ9-16 | CLEAR | **ODRZUCONA** (niezgoda, F4) |

## UJ9-02
- **Potwierdzam:** puste oparcie x≈37–130 (`c02_left` ×3) i łatę, czyli pasy i schodkowy bark przy x≈640–745 (`c02_patch` ×4).
- **F1 (V-36):** rudowłosa, blondynka i mężczyzna w marynarce siedzą przodem do kamery. Łysy operator, operator ze słuchawkami i siwy operator siedzą tyłem, monitory mają przy tylnej ścianie.
- **F2 (K-002, B-231):** puste krzesło x≈860–1220 stoi przy stanowisku siwego operatora (`c02_desk` ×2). Własnego biurka dyżurnej nie widać.
- **Poprawka:**
  - wszyscy operatorzy przodem do kamery;
  - przed pustym krzesłem fragment biurka dyżurnej z jej monitorem, a siwy operator przy innym biurku;
  - usunąć oparcie x≈37–130;
  - przemalować x≈620–800, y≈530–630;
  - eksport 1920×1080.

## UJ9-04
- **Potwierdzam:** HELD, V-01, „LG” (`c04_logo` ×4), operatorzy zwróceni od telebimu.
- **Zgodne:** telefon z 5 przyciskami i słuchawką na widełkach z prawej (`c04_phone` ×2).
- **Poprawka:** jak u Evaluatora.

## UJ9-05
- **Potwierdzam:** HELD. Trzy opuszki bez dłoni (`c05_hand` ×3, B-233).
- **Poprawka:** jak u Evaluatora, jednoznaczna.

## UJ9-06
- **Potwierdzam:** HELD, czytelna mapa, drugi aparat (`c06_bg` ×4), puste krzesła, cała dłoń.
- **Poprawka:** jak u Evaluatora, jednoznaczna.

## UJ9-07
- **Potwierdzam:** HELD i V-01.
- **Zgodne:** dłoń połączona z przedramieniem, usta wolne (`c07_hand` ×2).
- **F3 (V-24/V-60, B-232):** podstawa aparatu ma inny model niż w UJ9-04:
  - hak na górze zamiast wnęki ze słuchawką z prawej;
  - przewód wychodzi z lewego dołu;
  - słuchawka kanciasta.
- **Poprawka:** po D6 aparat jak w UJ9-04 (pusta wnęka z prawej, gładka jasnoszara słuchawka) i eksport 1920×1080.

## UJ9-10
- **Potwierdzam:** HELD i V-01.
- **Zgodne:** twarz i strój jak `MARTA_38_3_4_lewo`.
- **Poprawka:** eksport 1920×1080.

## UJ9-16
- **Zgodne:**
  - dwa uchwyty (`c16_handles` ×2,5), skrzynka (`c16_box` ×3), gładka tabliczka (`c16_plate` ×3), szafa jak w S2-H;
  - skrzydła domknięte, brak teczki, osób i tekstu;
  - roślina z lewej, mapa z prawej.
- **F4 (V-51, V-55, B-227):** blok 44 wymaga kamery „od strony biurka Marty”. Marta siedzi w prawej połowie sali, przy oknach, a w UJ9-15 patrzy w LEWO. Klatka pokazuje szafę z LEWEJ:
  - widać lewy bok (`c16_side` ×2, x≈330–460);
  - prawego boku brak (`c16_topR` ×3);
  - górna krawędź opada w prawo, od y≈45 przy x≈440 do y≈135 przy x≈1410.

  Linia wzroku 15→16 się odwraca. Evaluator sprawdził tylko kolejność roślina–szafa–telebim, która jest taka sama z obu stron.
- **Poprawka:** ta sama szafa z przodu-prawej, z wysokości siedzącej osoby, lekko z dołu:
  - widoczny wąski pas prawego boku, lewy bok niewidoczny;
  - górna krawędź lekko opada w lewo;
  - roślina z lewej, nieostry skraj zielonej mapy przy prawej krawędzi.

## Uwagi niebokujące
- **Rozdzielczość:** węzeł P01-c przyjmował klatki 1672×941. Orkiestrator powinien ujednolicić regułę V-01.
- **UJ9-04, -05, -10:** w oknie widać rozpoznawalny Pałac Kultury (V-45?). Do decyzji.

## Najsłabsza klatka
**UJ9-06:** cztery niezależne błędy i do tego HELD D6.
