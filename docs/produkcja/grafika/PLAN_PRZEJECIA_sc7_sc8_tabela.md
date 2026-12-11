# Plan przejęcia klatek sc. 7–8: tabela (ECHO-279, stan 2026-12-11)

Stan liczony z plików: INWENTARZ_KLATEK_sc7_sc8.md, STATUS sek. G, bramka_klatek.py (8 przyjęć), rejestr wydatków (6,191 USD wg cennika). Przyjęte i niepowtarzane: UJ8-10, -20, -22, -25, -26, -30, UJ9-15, UJ9-17. UJ8-14 (obraz OK, tylko braki w paczce) zostaje przy odbiorze, nie jest w planie. Model: wszędzie Seedream 5.5 z referencjami; Flash tylko w teście ECHO-281 (inwentarz sc. 7–8 nie wskazuje Flasha). Koszt = 0,035 + 0,008 × liczba referencji; 1 próba / 1,5 próby / 3 próby (maks. wg ECHO-280).

Lekcje pilotów (FC 712f243, 6/6 FAIL): obraz wadliwy jako obraz 1 kopiuje pozę, kamerę i meble; Flash niszczy postacie; wymiary w px nie działają. Dlatego: rysunek od nowa, bez wadliwego obrazu; referencja = lokalny wycinek pokoju dla danego kadru (nie cała baza), postacie z przyjętych referencji, „exactly ONE” przy liczbie osób i rekwizytów, odległości słowami.

## Paczka A — Laboratorium K1/K3 (Vera, tablica)

| Klatka | Stan | Powód odrzucenia / blokady | Referencje | Zależność | Refs | 1 próba USD | 1,5 próby | 3 próby | Uwaga |
|---|---|---|---|---|---|---|---|---|---|
| UJ8-01 S | odrz 3/5 | szara linia na krawędzi ramy; konflikt źródeł G; pełna regeneracja | M09_glowny (wycinek tablicy A); półka z kredą | — | 2 | 0.051 | 0.076 | 0.153 | K3 insert; rozstrzygnąć KONFLIKT ZRODEL w G (0 USD) |
| UJ8-02 S | odrz 2/5 | Vera za daleko od tablicy; drzwi i blat zamienione ścianami (K1) | K1_R2_V1 (wycinek kadru); TABLICA_B_v3 (treść tablicy); VERA_P2_35_glowny; DABROWSKI_P2_41_glowny | — | 4 | 0.067 | 0.101 | 0.201 | blat tylko pod ścianą W (ECHO-263) |
| UJ8-03 S | odrz 1/5 | druga kreda, geometria K1, inny schemat tablicy | K1_R2_V1 (wycinek kadru); VERA_P2_35_glowny; TABLICA_B_v3 (treść tablicy) | — | 3 | 0.059 | 0.088 | 0.177 | blokada SEEDREAM-UJ8-03-PRZEKLAD (przekład z wymogiem kredy Marka); Vera sama |
| UJ8-05/06 S | odrz 2/5 | ściany K1 (B-228), krzesła ok. 3 m zamiast 1,5 m | K1_R2_V1 (wycinek kadru); TABLICA_B_v3 (treść tablicy); VERA_P2_35_glowny; DABROWSKI_P2_41_glowny | — | 4 | 0.067 | 0.101 | 0.201 | krzesła 1,5 m słowami |
| UJ8-09 S | odrz 1/5 | puste krzesło Marka w kadrze (B-010) | K1_R2_V1 (wycinek kadru); VERA_P2_35_glowny | — | 2 | 0.051 | 0.076 | 0.153 | G: drobna/DU-3; tu od nowa; opcja najpierw edycja lokalna 0 USD |
| UJ8-12 S | odrz 3/5 | blat, styk listwy, szew ściany (K-52) | K1_R2_V1 (wycinek kadru); VERA_P2_35_glowny | — | 2 | 0.051 | 0.076 | 0.153 | G: edycja lokalna; tu od nowa dopiero po nieudanej edycji lokalnej |
| UJ8-17 S | odrz 1/5 | trzy okna, tablica bez stanu B, krzesła | K1_R2_V1 (wycinek kadru); TABLICA_B_v3 (treść tablicy); VERA_P2_35_glowny; DABROWSKI_P2_41_glowny | — | 4 | 0.067 | 0.101 | 0.201 | start trybu klatek |
| UJ8-17 K | brak obrazu | zależy od 17 S | UJ8-17 S (przyjęta); VERA_P2_35_glowny; DABROWSKI_P2_41_glowny | 17 S | 3 | 0.059 | 0.088 | 0.177 | Vera wstaje, idzie ku drzwiom |
| UJ8-19 S | wstrzymana | insert tablicy B; czeka na przyjętą UJ8-01 | TABLICA_B_v3 (treść tablicy); M09_glowny (wycinek) | UJ8-01 S | 2 | 0.051 | 0.076 | 0.153 | K3 insert |

Razem paczka A: 9 klatek, 0.523 / 0.784 / 1.569 USD.

## Paczka B — Laboratorium K2/K4 (Marek, blat, drzwi)

| Klatka | Stan | Powód odrzucenia / blokady | Referencje | Zależność | Refs | 1 próba USD | 1,5 próby | 3 próby | Uwaga |
|---|---|---|---|---|---|---|---|---|---|
| UJ8-04 S | odrz 2/5 | ślady maski, proporcja filar/okno 0,41–0,45 | UJ8-10 (wycinek K2, ściana okien); DABROWSKI_P2_41_glowny; M09_glowny (wycinek okien) | — | 3 | 0.059 | 0.088 | 0.177 | od nowa, bez v2 jako załącznika |
| UJ8-07 S | brak obrazu | nigdy nie wygenerowana (12 klatek STYL > limit 5 obrazów grafika) | K2_V2 (tylko ściany); TABLICA_B_v3 (treść tablicy); VERA_P2_35_glowny; DABROWSKI_P2_41_glowny | — | 4 | 0.067 | 0.101 | 0.201 | oboje stoją z kredą, krzesła puste |
| UJ8-07 K | brak obrazu | zależy od 07 S | UJ8-07 S (przyjęta); VERA_P2_35_glowny; DABROWSKI_P2_41_glowny | 07 S | 3 | 0.059 | 0.088 | 0.177 | oboje siedzą |
| UJ8-08 S | odrz 1/5 | krzesła, tablica w stanie A, czółenka zamiast płaskich butów | UJ8-10 (wycinek K2, ściana okien); K4_V3 (wycinek); VERA_P2_35_glowny; DABROWSKI_P2_41_glowny | — | 4 | 0.067 | 0.101 | 0.201 | Vera nieostra z lewej |
| UJ8-11 S | odrz 2/5 | łata ust, położenie drzwi i klamki | K4_V3 (wycinek); M09_widok_S (drzwi); VERA_P2_35_glowny; DABROWSKI_P2_41_glowny | — | 4 | 0.067 | 0.101 | 0.201 | pełna regeneracja, bez łaty |
| UJ8-13 S | odrz 1/5 | puste oparcie krzesła Very (B-010) | UJ8-10 (wycinek K2, ściana okien); DABROWSKI_P2_41_glowny | — | 2 | 0.051 | 0.076 | 0.153 | G: drobna/DU-3; tu od nowa |
| UJ8-15 S | odrz 1/5 | brak stolika z lampką, rozstaw krzeseł | K4_V3 (wycinek); VERA_P2_35_glowny; DABROWSKI_P2_41_glowny | — | 3 | 0.059 | 0.088 | 0.177 | start trybu klatek |
| UJ8-15 K | brak obrazu | zależy od 15 S | UJ8-15 S (przyjęta); VERA_P2_35_glowny; DABROWSKI_P2_41_glowny | 15 S | 3 | 0.059 | 0.088 | 0.177 | Marek wstaje |
| UJ8-16 S | odrz 1/5 | krzesła 0,3–0,4 m od tablicy, czółenka, usta ok. 30 px | UJ8-10 (wycinek K2, ściana okien); M09_glowny (wycinek blatu); VERA_P2_35_glowny; DABROWSKI_P2_41_glowny | — | 4 | 0.067 | 0.101 | 0.201 | blokada pilota w kodzie (l. 559); pierwsza do próby |
| UJ8-18 S | odrz 1/5 | brązowa łata na Verze, stolik, krzesła | UJ8-10 (wycinek K2, ściana okien); M09_widok_S (drzwi); VERA_P2_35_glowny; DABROWSKI_P2_41_glowny | — | 4 | 0.067 | 0.101 | 0.201 | drzwi się otwierają |

Razem paczka B: 10 klatek, 0.622 / 0.933 / 1.866 USD.

## Paczka C — Kuchnia M10 (Aga, Vera, Marek)

| Klatka | Stan | Powód odrzucenia / blokady | Referencje | Zależność | Refs | 1 próba USD | 1,5 próby | 3 próby | Uwaga |
|---|---|---|---|---|---|---|---|---|---|
| UJ8-21 S | odrz 2/5 | Marek nie na tylnym krześle, geometria ściany, krzesełko dziecięce | M10_mirrored (wycinek); DABROWSKI_P2_41_glowny; UJ8-30/-26 (kuchnia, wycinek) | — | 3 | 0.059 | 0.088 | 0.177 | kuchnia KB |
| UJ8-23 S | odrz 2/5 | wzrok Marka na blat zamiast na kartki (V-20/V-51) | M10_mirrored (wycinek); DABROWSKI_P2_41_glowny; VERA_P2_35_glowny; UJ8-30/-26 (kuchnia, wycinek) | — | 4 | 0.067 | 0.101 | 0.201 | G: drobna/DU-3; tu od nowa |
| UJ8-23 K | odrz 1/5 | najsłabsza klatka węzła b; czeka na START | UJ8-23 S (przyjęta); VERA_P2_35_glowny; M10_mirrored (wycinek) | 23 S | 3 | 0.059 | 0.088 | 0.177 | bez Marka w kadrze |
| UJ8-24 S | odrz 1/5 | druga próba czeka na zależność | M10_mirrored (wycinek); VERA_P2_35_glowny; UJ8-30/-26 (kuchnia, wycinek) | — | 3 | 0.059 | 0.088 | 0.177 | tylko Vera przy kuchence |
| UJ8-24 K | wstrzymana | czeka na 24 S | UJ8-24 S (przyjęta); AGA_P2_mala_glowny; VERA_P2_35_glowny | 24 S | 3 | 0.059 | 0.088 | 0.177 | Aga obok Very |
| UJ8-27 S | odrz 2/5 | proporcje Agi ok. 5,2 głowy, brak talerza, ślad krzesła | M10_mirrored (wycinek); AGA_P2_mala_glowny; AGA_P2_mala_sylwetka; VERA_P2_35_glowny | — | 4 | 0.067 | 0.101 | 0.201 | G: drobna/DU-3; tu od nowa |
| UJ8-27 K | brak obrazu | zależy od 27 S | UJ8-27 S (przyjęta); DABROWSKI_P2_41_glowny; AGA_P2_mala_glowny | 27 S | 3 | 0.059 | 0.088 | 0.177 | Marek w przejściu |
| UJ8-28 S | brak obrazu | nigdy nie wygenerowana | M10_mirrored (wycinek); DABROWSKI_P2_41_glowny; AGA_P2_mala_glowny | — | 3 | 0.059 | 0.088 | 0.177 | KB, Marek–Aga |
| UJ8-29 S | wstrzymana | czeka na 24 S; wersja P01 odrzucona (K-012) | UJ8-24 S (przyjęta); DABROWSKI_P2_41_glowny; AGA_P2_mala_glowny; VERA_P2_35_glowny | 24 S | 4 | 0.067 | 0.101 | 0.201 | kluczowy kadr sceny |

Razem paczka C: 9 klatek, 0.555 / 0.832 / 1.665 USD.

## Paczka D — Sala PSE: Marta, konsola, tryb 03–14

| Klatka | Stan | Powód odrzucenia / blokady | Referencje | Zależność | Refs | 1 próba USD | 1,5 próby | 3 próby | Uwaga |
|---|---|---|---|---|---|---|---|---|---|
| UJ9-03 S | odrz 1/5 | Marta nie przed swoimi monitorami, telefon po lewej | REF_sala_pelna (wycinek); UJ7-01_v5 (konsola); UJ9-15_v2 (twarz Marty) | — | 3 | 0.059 | 0.088 | 0.177 | G: od nowa |
| UJ9-03 K | brak obrazu | zależy od 03 S | UJ9-03 S (przyjęta); UJ9-15_v2 (twarz Marty); UJ7-01_v5 (konsola) | 03 S | 3 | 0.059 | 0.088 | 0.177 | dwa kroki w lewo |
| UJ9-04 S | odrz 1/5 | pełna regeneracja (K-013), Pałac w oknie (ECHO-264: bez) | UJ9-03 K (przyjęta); UJ7-05_v4 (Marta 3/4); UJ9-15_v2 (twarz Marty) | 03 K | 3 | 0.059 | 0.088 | 0.177 | dyżurna oddaje słuchawkę (ECHO-266) |
| UJ9-05 S | odrz 1/5 | K-014, Pałac w oknie | UJ9-04 S (przyjęta); UJ9-15_v2 (twarz Marty) | 04 S | 2 | 0.051 | 0.076 | 0.153 | zbliżenie |
| UJ9-06 S | odrz 1/5 | cztery błędy (K-015) | UJ9-04 S (przyjęta); UJ9-15_v2 (twarz Marty) | 04 S | 2 | 0.051 | 0.076 | 0.153 | duże zbliżenie |
| UJ9-07 S | odrz 1/5 | telefon wg S3 (czarny, słuchawka po lewym boku) | UJ9-04 S (przyjęta); UJ9-15_v2 (twarz Marty) | 04 S | 2 | 0.051 | 0.076 | 0.153 | profil |
| UJ9-10 S | odrz 1/5 | K-017; DU-2 domyślnie „nie” — wymaga potwierdzenia | UJ9-04 S (przyjęta); UJ9-15_v2 (twarz Marty) | 04 S | 2 | 0.051 | 0.076 | 0.153 | potwierdzić nową klatkę vs eksport |
| UJ9-13 S | brak obrazu | zależy od 10 | UJ9-10 S (przyjęta); UJ9-15_v2 (twarz Marty) | 10 S | 2 | 0.051 | 0.076 | 0.153 |  |
| UJ9-14 S | brak obrazu | zależy od 03 S i 03 K | UJ9-03 S (przyjęta); UJ9-03 K (przyjęta); UJ9-15_v2 (twarz Marty) | 03 S, 03 K | 3 | 0.059 | 0.088 | 0.177 | start trybu klatek |
| UJ9-14 K | brak obrazu | zależy od 14 S | UJ9-14 S (przyjęta); UJ9-03 K (przyjęta); UJ9-15_v2 (twarz Marty) | 14 S | 3 | 0.059 | 0.088 | 0.177 | Marta siada |

Razem paczka D: 10 klatek, 0.550 / 0.825 / 1.650 USD.

## Paczka E — Sala PSE: UJ9-01, Tomek, dyżurna, szafa

| Klatka | Stan | Powód odrzucenia / blokady | Referencje | Zależność | Refs | 1 próba USD | 1,5 próby | 3 próby | Uwaga |
|---|---|---|---|---|---|---|---|---|---|
| UJ9-01 S | odrz 2/5 | długopis w lewej ręce, przewód, brak R8/R9 | REF_sala_pelna (wycinek); UJ7-01_v5 (konsola); UJ9-15_v2 (twarz Marty); TOMEK sc.2 B (kadr wideo) | — | 4 | 0.067 | 0.101 | 0.201 | G: drobna/DU-3; tu od nowa |
| UJ9-02 S | odrz 2/5 | pełna regeneracja (§3.9; dwie łaty zostawiły ślady) | widok_S_v5 (tylna ściana); DYZURNA_30 (wariant wybrany przez Evaluatora); REF_sala_pelna (wycinek) | wybór wariantu (0 USD) | 3 | 0.059 | 0.088 | 0.177 | ECHO-265/268/270 |
| UJ9-08 S | brak obrazu | zależy od UJ9-01 i 03 K | UJ9-01 S (przyjęta); UJ9-03 K (przyjęta); TOMEK sc.2 B (kadr wideo); UJ9-15_v2 (twarz Marty) | 01 S; 03 K (paczka D) | 4 | 0.067 | 0.101 | 0.201 | jedyna zależność międzypaczkowa |
| UJ9-08 K | brak obrazu | zależy od 08 S | UJ9-08 S (przyjęta); TOMEK sc.2 B (kadr wideo); UJ9-15_v2 (twarz Marty) | 08 S | 3 | 0.059 | 0.088 | 0.177 | Tomek 4 kroki |
| UJ9-09 S | brak obrazu | zależy od 08 K | UJ9-08 K (przyjęta); TOMEK sc.2 B (kadr wideo); UJ9-15_v2 (twarz Marty) | 08 K | 3 | 0.059 | 0.088 | 0.177 |  |
| UJ9-11/12 S | brak obrazu | zależy od 08 K | UJ9-08 K (przyjęta); TOMEK sc.2 B (kadr wideo) | 08 K | 2 | 0.051 | 0.076 | 0.153 | Tomek sam |
| UJ9-16 S | odrz 1/5 | kamera po złej stronie szafy (§3.10) | S2-H_klatka_3.5s (szafa); M02_v6 (sala); REF_sala_pelna (wycinek) | — | 3 | 0.059 | 0.088 | 0.177 | insert, bez ludzi |

Razem paczka E: 7 klatek, 0.421 / 0.631 / 1.263 USD.

## Sumy
45 klatek: 1 próba 2.671 USD, 1,5 próby 4.006 USD, 3 próby 8.013 USD (wg cennika, nie wg faktury).

Brakujące referencje: brak nowych do wygenerowania (K1 r2 v1, K2 v2, K4 v3, tablica B v3, M10_mirrored, VERA, MAREK, AGA A/B, klatki sc. 2 i 6, SALA, UJ9-15 v2, 7 wariantów dyżurnej — ECHO-263/268/270). Wymagana praca 0 USD: wycinki kadrów z tych referencji.

Klatki „drobna” w G (UJ8-09, -12, -13, -15 S, -23 S, -24 S, -27 S, -29 S, UJ9-01): plan zakłada rysunek od nowa; edycja lokalna 0 USD jest dozwolona jako pierwsza próba, jeśli operator jest w stanie ją wykonać bez przerysowania kadru.
