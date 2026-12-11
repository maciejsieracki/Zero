# Audyt kompletu klatek graficznych, sceny 7–10 (E01)

Stan repo: gałąź `claude/friendly-franklin-mn4e88`, odczyt 2026-12-11. Audyt tylko do odczytu: nic nie generowano, nic nie publikowano, koszt 0.

## Reguła i metoda

- Klatka jest „przyjęta” (ZAAKCEPTOWANA albo Z ZASTRZEŻENIEM) tylko wtedy, gdy w repo leży (śledzony przez git, niepusty) plik obrazu **i** istnieje wpis o akceptacji: FC albo decyzja orkiestratora lub właściciela w `autobot/DECYZJE.md`. Sam EVAL nie wystarcza.
- Wykaz klatek z kart: START dla każdego ujęcia, KONIEC tylko w trybie klatek (karty UJ8-07, -15, -17, -23, -24, -27; UJ9-03, -08, -14; UJ13-10; UJ11-08b i UJ11-35). UJ8-05/06 i UJ9-11/12 to po jedna klatka.
- Stany: ZAAKCEPTOWANA i Z ZASTRZEŻENIEM = plik + wpis o akceptacji; BRAK OCENY = plik bez EVAL/FC/decyzji; BRAK PLIKU = klatka z karty bez pliku, bez znanej blokady decyzyjnej; CZEKA NA DECYZJĘ WŁAŚCICIELA = klatka z karty bez pliku, wstrzymana decyzją właściciela (BV1–BV4, FA); CZEKA FORMALNIE = jest plik (i zwykle dobry obraz albo triaż „przyjąć”), ale brak formalnego wpisu o akceptacji lub wpis wskazuje nieistniejący plik.
- „PWN” = PASS-WITH-NOTES. „brak dowodu” = nie znalazłem zapisu w repo.
- Skróty ścieżek w tabelach: `P/` = `media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/`; `W/` = `media/grafika_wyniki/E01_sc7_sc8/`; `S/` = `media/grafika_seedream/E01_sc9_sc10/`. FC_* bez ścieżki leżą obok EVAL-i: sceny 7–8 w `media/grafika_seedream/E01_sc7_sc8/`, sceny 9–10 w `media/grafika_seedream/E01_sc9_sc10/` (montaż: `S/montaz/FC_MONTAZ_14_r1.md`); „…zalegle_1434”, „…D2_eksporty”, „…odbior_grafik_5”, „…UJ8-10_eksport”, „…P02” to katalogi `media/grafika_api/2026-12-10_weryfikacja_*` i `2026-12-10_odbior_grafik_5`.

## Podsumowanie liczbowe

| Scena | Klatek z kart | ZAAKCEPTOWANA | Z ZASTRZEŻENIEM | BRAK OCENY | BRAK PLIKU | CZEKA NA DECYZJĘ WŁAŚCICIELA | CZEKA FORMALNIE | w tym bez pliku w repo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Scena 7 (UJ8-01…30) | 35 | 13 | 21 | 0 | 0 | 0 | 1 | 0 |
| Scena 8 (UJ9-01…17) | 19 | 10 | 9 | 0 | 0 | 0 | 0 | 0 |
| Scena 9 (UJ13-01…12 i B2) | 14 | 1 | 9 | 0 | 0 | 2 | 2 | 2 |
| Scena 10 (UJ11-01…44) | 47 | 9 | 17 | 0 | 0 | 20 | 1 | 20 |
| **Razem** | **115** | **33** | **56** | **0** | **0** | **22** | **4** | **22** |

Przyjęte (ZAAKCEPTOWANA + Z ZASTRZEŻENIEM): 89 z 115 klatek. Scena 9 liczy B2 jako klatkę (14 pozycji: 12 START UJ13, KONIEC UJ13-10, B2); baza B1 (`E01_SC09_BAZA_widok_od_drzwi_v5_pas.png`, EVAL PWN: EVAL_BAZA_Q106_v5) nie była w zakresie zlecenia i nie jest liczona.

### Klatki, które NIE są przyjęte

- **Scena 7 (UJ8-01…30)** (1): UJ8-14 START
- **Scena 9 (UJ13-01…12 i B2)** (4): UJ13-05 START, UJ13-07 START, UJ13-09 START, UJ13-10 KONIEC
- **Scena 10 (UJ11-01…44)** (21): UJ11-08a START, gabinet Very bez pliku: UJ11-26…44 START (19) i UJ11-35 KONIEC (razem 20)

## Rozbieżności i sprawy do rozstrzygnięcia

1. **UJ13-10 KONIEC.** ECHO-290 („klatka r2 przyjęta z zastrzeżeniem”) wskazuje wersję, której nie ma: w repo, w `log_wywolan.jsonl` i w rejestrze wydatków jest tylko `UJ13-10_KONIEC_v1` (FC_SC9_r1: ZWROT). Do sprostowania, czy chodzi o v1. Do tego czasu CZEKA FORMALNIE.
2. **UJ13-05 START v3 i UJ11-08a START v3.** Mają plik, ale jedyny zapis o przyjęciu to `TRIAZ_OTWARTE_KLATKI_r1.md` („(a) PRZYJĄĆ”); w `DECYZJE.md` ECHO-292 obejmuje tylko UJ13-03 i UJ11-23, a pytania o UJ13-05 i UJ11-08a v3 są tam wymienione jako otwarte. Ostatni niezależny EVAL UJ13-05 v3 to FAIL; dla UJ11-08a v3 niezależnego EVAL brak (EVAL v2: FAIL).
3. **UJ13-07 i UJ13-09** (zdjęcie w telefonie): karta wymaga klatek, pliku brak (raport fali Q106: klatki „pominięte”); DECYZJE.md w. 1841 trzyma je jako blokadę FA (akceptacja wyglądu przez właściciela).
4. **Gabinet Very, UJ11-26…44 (19 klatek START) i UJ11-35 KONIEC:** karty są, plików brak, prompty wstrzymane (ON HOLD) do akceptacji BV1–BV4; w repo nie ma ani jednego obrazu BV. DECYZJE.md w. 1841 liczy „20 klatek gabinetu”, co zgadza się z tym audytem (19 + 1).
5. **UJ8-14 START:** plik jest, obraz uznany za dobry (ECHO-287), ale FC kończy się WAIT procesowym (brak pliku natywnego i masek) i EVAL r2 ma BLOCK; formalnego odbioru brak.
6. **UJ8-12 START:** przyjęta jest wersja `v4_lokalny` (FC_SC7_r2 Z ZASTRZEŻENIEM). W repo leży też `v5_lokalny` (EVAL PWN, zalecenie „przyjąć v5”) bez FC i bez decyzji o zamianie; `FC_UJ8-28_START_r1` zapisuje „v5 w toku, nie oceniam”.
7. **UJ8-23 KONIEC i UJ8-27 KONIEC:** ostatni FC to ZWROT dla r1; dla r2 jest tylko EVAL PWN i zapis orkiestratora w DECYZJE.md („przyjęte z zastrzeżeniem, bez rundy 3”). Liczone jako Z ZASTRZEŻENIEM na podstawie tego zapisu.
8. **UJ11-06 START v3 i UJ11-23 START v3:** FC je odrzucił (3/3), przyjęcie wynika wyłącznie z decyzji (ECHO-278 właściciel; ECHO-292 orkiestrator). UJ13-03 START v2_lokalny: brak FC, akceptacja z ECHO-292. UJ8-17 START: EVAL FAIL, FC Z ZASTRZEŻENIEM, przyjęta decyzją właściciela (ECHO-284).
9. **UJ8-18 START:** karta opisuje kamerę K2, przyjęty obraz (i UJ8-17) to K1b; korekta karty proponowana w FC_SC7_r2, niewykonana.
10. **Klatki UJ8-10, -14, -20, -22, -25, -26, -30, UJ9-15, UJ9-17** nie mają EVAL/FC w katalogu `E01_sc7_sc8`; dowody są w starszym potoku `media/grafika_api/…` i w `media/E01_wspolne/bramka_klatek.py` (ODBIORY). Ich pliki leżą w `media/grafika_wyniki/`, nie w `…/wyniki/przejecie/`.
11. **Pliki bez karty w tych katalogach:** brak osieroconych numerów UJ8/UJ9/UJ11/UJ13 (każdy numer z nazwy pliku ma kartę). Poza zakresem tej tabeli leżą: klatki UJ10-01…07 (karta w `KARTY_UJEC_wstawka_T7.md`, wstawka T−7, to nie sceny 7–10 z zadania), obrazy bazowe kuchni K1, K2 (BLOCK, nieprzyjęta), K3, bazy B1 i B2 sceny 9, `BAZA_apteka_stojak`, `BAZA_stacja2/3`, pliki pilotażowe `wyniki/pilot/` (UJ8-02, UJ8-16, UJ9-01; modele porównawcze), starsze rundy (r1, r2, v1, v2) zastąpione wersjami z tabel oraz referencja `M09_UW_LABORATORIUM_TABLICA_K2_wejscie_UJ8-10.jpg`.
12. **Nieaktualne dokumenty pomocnicze (nie używać jako źródła stanu):** `RAPORT_WIDEO_sc7_sc8_PRZYG_01_r1_tabela.md` (wszystko „OCZEKUJE”), `PRZEGLAD_SC7_STAN.md` i `PRZEGLAD_SC7_LUKI.md` (wymieniają UJ8-09, -12, -18, -28 jako brakujące; od tego czasu mają pliki), `README.md` zleceń („28 zleceń”; `ZLECENIA_P0_sc7_sc8.json` ma 45), `KOSZT_SC7.md`.

## Scena 7 (UJ8-01…30)

Karta: `docs/produkcja/wideo/KARTY_UJEC_P2.md`. Klatek: 35.

| ID | plik | EVAL (ostatni) | FC (ostatni) | stan | uwagi / podstawa akceptacji |
|---|---|---|---|---|---|
| UJ8-01 START | `P/UJ8-01_START_5.5_r3_lokalny.png` | PWN (r3, źródło lokalnego; EVAL_UJ8-01_START_r3) | ZAAKCEPTOWANA (FC_PACZKA_A_r1: „używać r3_lokalny”) | **ZAAKCEPTOWANA** | EVAL osobno dla wersji lokalnej: brak dowodu |
| UJ8-02 START | `P/UJ8-02_START_5.5_r3.png` | PWN (r3) | Z ZASTRZEŻENIEM (FC_PACZKA_A_r1) | **Z ZASTRZEŻENIEM** | rundy 3/3 |
| UJ8-03 START | `P/UJ8-03_START_5.5_r2.png` | PWN (r2) | Z ZASTRZEŻENIEM (FC_PACZKA_A_r1) | **Z ZASTRZEŻENIEM** |  |
| UJ8-04 START | `P/UJ8-04_START_5.5_r3_lokalny.png` | PWN (r3_lokalny) | Z ZASTRZEŻENIEM (FC_PACZKA_B_r1) | **Z ZASTRZEŻENIEM** |  |
| UJ8-05/06 START | `P/UJ8-05-06_START_5.5_r3.png` | PWN (r3) | ZAAKCEPTOWANA (FC_PACZKA_A_r1) | **ZAAKCEPTOWANA** | jeden klip, jedna klatka |
| UJ8-07 START | `P/UJ8-07_START_5.5_r2_lokalny.png` | PWN (r2; dla wersji lokalnej osobny EVAL: brak dowodu) | Z ZASTRZEŻENIEM (FC_PACZKA_B_r1, r2 lokalny) | **Z ZASTRZEŻENIEM** |  |
| UJ8-07 KONIEC | `P/UJ8-07_KONIEC_5.5_r2.png` | PWN (r2) | Z ZASTRZEŻENIEM (FC_PACZKA_B_r1) | **Z ZASTRZEŻENIEM** |  |
| UJ8-08 START | `P/UJ8-08_START_5.5_r3.png` | PWN (r3) | Z ZASTRZEŻENIEM (FC_PACZKA_B_r1) | **Z ZASTRZEŻENIEM** |  |
| UJ8-09 START | `P/UJ8-09_START_5.5_r3.png` | PWN (r3) | Z ZASTRZEŻENIEM (FC_SC7_r2) | **Z ZASTRZEŻENIEM** | wyjątek ECHO-286 |
| UJ8-10 START | `W/eksporty_hd_paczka_01/UJ8-10_START_v2/E01_SC07_UJ8-10_start_1920x1080.png` | CLEAR (media/grafika_api/…UJ8-10_eksport/EVAL_r3.md) | CLEAR = przyjęta (media/grafika_api/…UJ8-10_eksport/FC_r3.md) | **ZAAKCEPTOWANA** | starszy potok; bramka_klatek.py |
| UJ8-11 START | `P/UJ8-11_START_5.5_r2.png` | PWN (r2) | Z ZASTRZEŻENIEM (FC_PACZKA_B_r1) | **Z ZASTRZEŻENIEM** |  |
| UJ8-12 START | `P/UJ8-12_START_v4_lokalny.png` | PWN (v4_lokalny); nowszy v5_lokalny też PWN, EVAL zaleca v5 | Z ZASTRZEŻENIEM (FC_SC7_r2, tylko v4); FC dla v5: brak dowodu | **Z ZASTRZEŻENIEM** | v5_lokalny.png leży w repo bez FC i bez decyzji o zamianie (patrz rozbieżności) |
| UJ8-13 START | `P/UJ8-13_START_5.5_r2_lokalny.png` | PWN (r2, warunek retuszu lokalnego) | ZAAKCEPTOWANA (FC_PACZKA_B_r1) | **ZAAKCEPTOWANA** |  |
| UJ8-14 START | `W/paczka_02_16_do_weryfikacji/E01_SC07_UJ8-14_start.png` | BLOCK (EVAL_P02_b_r2_UJ8-14, g-08 drzwi; potem obraz uznany za dobry) | WAIT (FC_P02_r2_UJ8-14); WAIT procesowy: brak pliku natywnego i masek | **CZEKA FORMALNIE** | ECHO-287: obraz dobry, czeka na formalny odbiór; brak wpisu akceptacji |
| UJ8-15 START | `P/UJ8-15_START_5.5_r1.png` | PWN (r1) | Z ZASTRZEŻENIEM (FC_PACZKA_B_r1) | **Z ZASTRZEŻENIEM** |  |
| UJ8-15 KONIEC | `P/UJ8-15_KONIEC_5.5_r1.png` | PWN (r1) | ZAAKCEPTOWANA (FC_PACZKA_B_r1) | **ZAAKCEPTOWANA** |  |
| UJ8-16 START | `P/UJ8-16_START_5.5_r2.png` | PWN (r2) | Z ZASTRZEŻENIEM (FC_PACZKA_B_r1) | **Z ZASTRZEŻENIEM** |  |
| UJ8-17 START | `P/UJ8-17_START_5.5_r3.png` | FAIL (r3, 3/3) | Z ZASTRZEŻENIEM (FC_SC7_r1) | **Z ZASTRZEŻENIEM** | ECHO-284 (właściciel: przyjąć z zastrzeżeniem, nadmiar kredy) |
| UJ8-17 KONIEC | `P/UJ8-17_KONIEC_5.5_r2.png` | PWN (r2) | Z ZASTRZEŻENIEM (FC_SC7_r1) | **Z ZASTRZEŻENIEM** |  |
| UJ8-18 START | `P/UJ8-18_START_5.5_r3_lokalny_v2.png` | PWN (r3_lokalny_v2) | ZAAKCEPTOWANA (FC_SC7_r2) | **ZAAKCEPTOWANA** | karta opisuje K2, przyjęty obraz to K1b (patrz rozbieżności) |
| UJ8-19 START | `P/UJ8-19_START_5.5_r2_lokalny.png` | PASS (r2_lokalny) | ZAAKCEPTOWANA (FC_SC7_r1) | **ZAAKCEPTOWANA** |  |
| UJ8-20 START | `W/poprawki_paczka_02/UJ8-20_START_R3/E01_SC07_UJ8-20_start_v3.png` | PASS + uwaga (media/grafika_api/…odbior_grafik_5/EVAL.md) | PRZYJĘTA (media/grafika_api/…odbior_grafik_5/FC_ODBIOR_GRAFIK_5_r1.md) | **ZAAKCEPTOWANA** | starszy potok |
| UJ8-21 START | `P/UJ8-21_START_5.5_r3.png` | PWN (r3) | Z ZASTRZEŻENIEM (FC_PACZKA_C_r1) | **Z ZASTRZEŻENIEM** |  |
| UJ8-22 START | `W/eksporty_hd_paczka_01/E01_SC07_UJ8-22_start_1920x1080.png` | CLEAR (…zalegle_1434/EVAL_d.md) | CLEAR = przyjęta (…zalegle_1434/FC.md) | **ZAAKCEPTOWANA** | starszy potok; bramka_klatek.py |
| UJ8-23 START | `P/UJ8-23_START_5.5_r2.png` | PWN (r2) | Z ZASTRZEŻENIEM (FC_PACZKA_C_r1) | **Z ZASTRZEŻENIEM** |  |
| UJ8-23 KONIEC | `P/UJ8-23_KONIEC_5.5_r2.png` | PWN (r2) | ZWROT (FC_PACZKA_C_r1, dotyczy r1); r2: FC brak dowodu | **Z ZASTRZEŻENIEM** | akceptacja z zastrzeżeniem: DECYZJE.md „Stan wykonania — paczki A–E” (paczka C zamknięta, bez rundy 3) |
| UJ8-24 START | `P/UJ8-24_START_5.5_r1.png` | PWN (r1) | ZAAKCEPTOWANA (FC_PACZKA_C_r1) | **ZAAKCEPTOWANA** |  |
| UJ8-24 KONIEC | `P/UJ8-24_KONIEC_5.5_r1.png` | PWN (r1) | Z ZASTRZEŻENIEM (FC_PACZKA_C_r1) | **Z ZASTRZEŻENIEM** |  |
| UJ8-25 START | `W/poprawki_paczka_01/E01_SC07_UJ8-25_start_v2.png` | WAIT (…D2_eksporty/EVAL_a.md) | CLEAR = przyjęta (…D2_eksporty/FC.md) | **ZAAKCEPTOWANA** | starszy potok; bramka_klatek.py |
| UJ8-26 START | `W/eksporty_hd_paczka_01/E01_SC07_UJ8-26_start_1920x1080.png` | CLEAR (…zalegle_1434/EVAL_d.md) | CLEAR = przyjęta (…zalegle_1434/FC.md) | **ZAAKCEPTOWANA** | starszy potok; bramka_klatek.py |
| UJ8-27 START | `P/UJ8-27_START_5.5_r1.png` | PWN (r1) | Z ZASTRZEŻENIEM (FC_PACZKA_C_r1) | **Z ZASTRZEŻENIEM** |  |
| UJ8-27 KONIEC | `P/UJ8-27_KONIEC_5.5_r2.png` | PWN (r2) | ZWROT (FC_PACZKA_C_r1, dotyczy r1); r2: FC brak dowodu | **Z ZASTRZEŻENIEM** | akceptacja z zastrzeżeniem: DECYZJE.md „Stan wykonania — paczki A–E” (bez rundy 3) |
| UJ8-28 START | `P/UJ8-28_START_5.5_r6_lokalny_v3.png` | PWN (r6_lokalny_v3) | Z ZASTRZEŻENIEM (FC_UJ8-28_START_r1) | **Z ZASTRZEŻENIEM** | rundy 6/6 (ECHO-285) |
| UJ8-29 START | `P/UJ8-29_START_5.5_r1.png` | PWN (r1) | Z ZASTRZEŻENIEM (FC_PACZKA_C_r1) | **Z ZASTRZEŻENIEM** |  |
| UJ8-30 START | `W/eksporty_hd_paczka_01/E01_SC07_UJ8-30_start_1920x1080.png` | CLEAR (…zalegle_1434/EVAL_d.md) | CLEAR = przyjęta (…zalegle_1434/FC.md) | **ZAAKCEPTOWANA** | starszy potok; bramka_klatek.py |

## Scena 8 (UJ9-01…17)

Karta: `docs/produkcja/wideo/KARTY_UJEC_scena6.md`. Klatek: 19.

| ID | plik | EVAL (ostatni) | FC (ostatni) | stan | uwagi / podstawa akceptacji |
|---|---|---|---|---|---|
| UJ9-01 START | `P/UJ9-01_START_5.5_r2.png` | PWN (r2) | Z ZASTRZEŻENIEM (FC_PACZKI_D_E_r1) | **Z ZASTRZEŻENIEM** |  |
| UJ9-02 START | `P/UJ9-02_START_5.5_r2.png` | PWN (r2) | Z ZASTRZEŻENIEM (FC_PACZKI_D_E_r1) | **Z ZASTRZEŻENIEM** |  |
| UJ9-03 START | `P/UJ9-03_START_5.5_r1.png` | PWN (r1) | Z ZASTRZEŻENIEM (FC_PACZKI_D_E_r1) | **Z ZASTRZEŻENIEM** |  |
| UJ9-03 KONIEC | `P/UJ9-03_KONIEC_5.5_r2.png` | PWN (r2) | ZAAKCEPTOWANA (FC_PACZKI_D_E_r1) | **ZAAKCEPTOWANA** |  |
| UJ9-04 START | `P/UJ9-04_START_5.5_r1.png` | PWN (r1) | Z ZASTRZEŻENIEM (FC_PACZKI_D_E_r1) | **Z ZASTRZEŻENIEM** |  |
| UJ9-05 START | `P/UJ9-05_START_5.5_r1.png` | PWN (r1) | ZAAKCEPTOWANA (FC_PACZKI_D_E_r1) | **ZAAKCEPTOWANA** |  |
| UJ9-06 START | `P/UJ9-06_START_5.5_r2.png` | PWN (r2) | Z ZASTRZEŻENIEM (FC_PACZKI_D_E_r1) | **Z ZASTRZEŻENIEM** |  |
| UJ9-07 START | `P/UJ9-07_START_5.5_r2_lokalny.png` | PWN (r2_lokalny) | ZAAKCEPTOWANA (FC_SC8_r2) | **ZAAKCEPTOWANA** |  |
| UJ9-08 START | `P/UJ9-08_START_5.5_r3_lokalny_v2.png` | PWN (r3_lokalny_v2) | ZAAKCEPTOWANA (FC_SC8_r1) | **ZAAKCEPTOWANA** | ECHO-283 (wariant A właściciela) |
| UJ9-08 KONIEC | `P/UJ9-08_KONIEC_5.5_r2.png` | PWN (r2) | ZAAKCEPTOWANA (FC_SC8_r1) | **ZAAKCEPTOWANA** |  |
| UJ9-09 START | `P/UJ9-09_START_5.5_r1_lokalny_v2.png` | PWN (r1_lokalny_v2) | Z ZASTRZEŻENIEM (FC_SC8_r2) | **Z ZASTRZEŻENIEM** |  |
| UJ9-10 START | `P/UJ9-10_START_5.5_r1.png` | PWN (r1) | ZAAKCEPTOWANA (FC_SC8_r2) | **ZAAKCEPTOWANA** | ECHO-288 (wariant B) |
| UJ9-11/12 START | `P/UJ9-11-12_START_5.5_r1.png` | PWN (r1) | ZAAKCEPTOWANA (FC_SC8_r1) | **ZAAKCEPTOWANA** | jeden klip, jedna klatka |
| UJ9-13 START | `P/UJ9-13_START_5.5_r2.png` | PWN (r2) | Z ZASTRZEŻENIEM (FC_SC8_r2) | **Z ZASTRZEŻENIEM** |  |
| UJ9-14 START | `P/UJ9-14_START_5.5_r1.png` | PWN (r1) | Z ZASTRZEŻENIEM (FC_PACZKI_D_E_r1) | **Z ZASTRZEŻENIEM** |  |
| UJ9-14 KONIEC | `P/UJ9-14_KONIEC_5.5_r2.png` | PWN (r2) | Z ZASTRZEŻENIEM (FC_PACZKI_D_E_r1) | **Z ZASTRZEŻENIEM** |  |
| UJ9-15 START | `W/poprawki_paczka_02/E01_SC08_UJ9-15_start_v2.png` | CLEAR (…zalegle_1434/EVAL_c.md) | CLEAR = przyjęta (…zalegle_1434/FC.md) | **ZAAKCEPTOWANA** | starszy potok; bramka_klatek.py |
| UJ9-16 START | `P/UJ9-16_START_5.5_r2.png` | PWN (r2) | ZAAKCEPTOWANA (FC_PACZKI_D_E_r1) | **ZAAKCEPTOWANA** |  |
| UJ9-17 START | `W/poprawki_paczka_02/UJ9-17_START_R4/E01_SC08_UJ9-17_start_v4.png` | PASS (…odbior_grafik_5/EVAL.md) | PRZYJĘTA (…odbior_grafik_5/FC_ODBIOR_GRAFIK_5_r1.md) | **ZAAKCEPTOWANA** | starszy potok |

## Scena 9 (UJ13-01…12 i B2)

Karta: `docs/produkcja/wideo/KARTY_UJEC_scena8.md`. Klatek: 14.

| ID | plik | EVAL (ostatni) | FC (ostatni) | stan | uwagi / podstawa akceptacji |
|---|---|---|---|---|---|
| B2 (baza, widok z narożnika) | `S/E01_SC09_BAZA_widok_z_naroznika_v2.png` | PWN (EVAL_BAZA_B2_v2) | Z ZASTRZEŻENIEM (FC_SC9_r1) | **Z ZASTRZEŻENIEM** | baza, nie ujęcie |
| UJ13-01 START | `S/E01_SC09_UJ13-01_start_v1.png`<br>montaż: `S/montaz/E01_SC09_UJ13-01_start_v1_przyciete.png` | PWN (EVAL_UJ13-01_v1; przycięcie: EVAL_MONTAZ_UJ13-01 PWN) | Z ZASTRZEŻENIEM (FC_SC9_r1; przycięcie bez FC) | **Z ZASTRZEŻENIEM** |  |
| UJ13-02 START | `S/E01_SC09_UJ13-02_start_v2.png`<br>montaż: `S/montaz/E01_SC09_UJ13-02_start_v2_montaz.png` | PWN (EVAL_FALA2A_UJ13-02_r2) | Z ZASTRZEŻENIEM (FC_FALA2_KLATKI_A_r2; montaż: FC_MONTAZ_14_r1 ZZ) | **Z ZASTRZEŻENIEM** |  |
| UJ13-03 START | `S/E01_SC09_UJ13-03_start_v2_lokalny.png` | PWN (EVAL_UJ13-03_START_v2_lokalny) | brak FC (brak dowodu) | **Z ZASTRZEŻENIEM** | akceptacja: ECHO-292 (decyzja orkiestratora); stan = z zastrzeżeniem wg EVAL PWN |
| UJ13-04 START | `S/E01_SC09_UJ13-04_start_v1.png`<br>montaż: `S/montaz/E01_SC09_UJ13-04_start_v1_montaz.png` | PWN (EVAL_FALA2A_UJ13-04_r1) | Z ZASTRZEŻENIEM (FC_FALA2_KLATKI_A_r1; montaż: FC_MONTAZ_14_r1 ZZ) | **Z ZASTRZEŻENIEM** |  |
| UJ13-05 START | `S/E01_SC09_UJ13-05_start_v3.png` | FAIL (EVAL_UJ13-05_v3, 3/3) | brak FC (brak dowodu) | **CZEKA FORMALNIE** | tylko TRIAZ_OTWARTE_KLATKI_r1: „(a) PRZYJĄĆ”; w DECYZJE.md brak wpisu akceptacji dla tej klatki |
| UJ13-06 START | `S/E01_SC09_UJ13-06_start_v1.png`<br>montaż: `S/montaz/E01_SC09_UJ13-06_start_v1_przyciete.png` | PWN (EVAL_UJ13-06_v1; przycięcie: EVAL_MONTAZ_UJ13-06 PWN) | Z ZASTRZEŻENIEM (FC_SC9_r1; przycięcie bez FC) | **Z ZASTRZEŻENIEM** |  |
| UJ13-07 START | brak pliku | brak dowodu | brak dowodu | **CZEKA NA DECYZJĘ WŁAŚCICIELA** | brak pliku: klatka pominięta w generacji; blokada FA (ECHO-230, DECYZJE.md w. 1841): właściciel ma zaakceptować wygląd zdjęcia w telefonie |
| UJ13-08 START | `S/E01_SC09_UJ13-08_start_v2.png` | PASS (EVAL_UJ13-08_v2) | ZAAKCEPTOWANA (FC_SC9_r1) | **ZAAKCEPTOWANA** |  |
| UJ13-09 START | brak pliku | brak dowodu | brak dowodu | **CZEKA NA DECYZJĘ WŁAŚCICIELA** | brak pliku: jak UJ13-07 (blokada FA, DECYZJE.md w. 1841) |
| UJ13-10 START | `S/E01_SC09_UJ13-10_start_v1.png` | PWN (EVAL_UJ13-10_start_v1) | Z ZASTRZEŻENIEM (FC_SC9_r1) | **Z ZASTRZEŻENIEM** |  |
| UJ13-10 KONIEC | `S/E01_SC09_UJ13-10_koniec_v1.png` | PWN (EVAL_UJ13-10_koniec_v1) | ZWROT (FC_SC9_r1) | **CZEKA FORMALNIE** | ECHO-290 przyjmuje „klatkę r2”, której nie ma w repo, w logu ani w rejestrze (jedyna wersja: v1, FC ZWROT); wymaga sprostowania |
| UJ13-11 START | `S/E01_SC09_UJ13-11_start_v2.png`<br>montaż: `S/montaz/E01_SC09_UJ13-11_start_v2_montaz.png` | PWN (EVAL_FALA2A_UJ13-11_r2) | Z ZASTRZEŻENIEM (FC_FALA2_KLATKI_A_r3; montaż: FC_MONTAZ_14_r1 ZZ) | **Z ZASTRZEŻENIEM** |  |
| UJ13-12 START | `S/E01_SC09_UJ13-12_start_v1.png` | PWN (EVAL_FALA2A_UJ13-12_r1) | Z ZASTRZEŻENIEM (FC_FALA2_KLATKI_A_r1) | **Z ZASTRZEŻENIEM** |  |

## Scena 10 (UJ11-01…44)

Karta: `docs/produkcja/wideo/KARTY_UJEC_P3.md`. Klatek: 47.

| ID | plik | EVAL (ostatni) | FC (ostatni) | stan | uwagi / podstawa akceptacji |
|---|---|---|---|---|---|
| UJ11-01 START | `S/E01_SC10_UJ11-01_start_v1.png` | PWN (EVAL_FALA2A_UJ11-01_r1) | Z ZASTRZEŻENIEM (FC_FALA2_KLATKI_A_r1) | **Z ZASTRZEŻENIEM** |  |
| UJ11-02 START | `S/E01_SC10_UJ11-02_start_v3.png`<br>montaż: `S/montaz/E01_SC10_UJ11-02_start_v3_montaz.png` | PWN (EVAL_FALA2A_UJ11-02_r3; EVAL_MONTAZ_UJ11-02) | Z ZASTRZEŻENIEM (FC_FALA2_KLATKI_A_r3; FC_MONTAZ_14_r1 ZZ) | **Z ZASTRZEŻENIEM** |  |
| UJ11-03 START | `S/E01_SC10_UJ11-03_start_v2.png` | PWN (EVAL_FALA2A_UJ11-03_r2) | ZAAKCEPTOWANA (FC_FALA2_KLATKI_A_r2) | **ZAAKCEPTOWANA** |  |
| UJ11-04 START | `S/E01_SC10_UJ11-04_start_v2.png` | PWN (EVAL_FALA2A_UJ11-04_r2) | Z ZASTRZEŻENIEM (FC_FALA2_KLATKI_A_r2) | **Z ZASTRZEŻENIEM** |  |
| UJ11-05 START | `S/E01_SC10_UJ11-05_start_v2.png` | PWN (EVAL_FALA2A_UJ11-05_r2) | Z ZASTRZEŻENIEM (FC_FALA2_KLATKI_A_r2) | **Z ZASTRZEŻENIEM** |  |
| UJ11-06 START | `S/E01_SC10_UJ11-06_start_v3.png` | FAIL (EVAL_FALA2A_UJ11-06_r1); r2/r3: tylko OCENA operatora „ODRZUCONY” (niezależny EVAL: brak dowodu) | odrzucona 3/3 (FC_FALA2_KLATKI_A_r3) | **Z ZASTRZEŻENIEM** | akceptacja: ECHO-278 (Q107 = B: przyjęta bez poprawek) |
| UJ11-07 START | `S/E01_SC10_UJ11-07_start_v2.png` | PWN (EVAL_FALA2A_UJ11-07_r2) | Z ZASTRZEŻENIEM (FC_FALA2_KLATKI_A_r2) | **Z ZASTRZEŻENIEM** |  |
| UJ11-08a START | `S/E01_SC10_UJ11-08a_start_v3.png` | v2: FAIL (EVAL_UJ11-08a_v2); v3: niezależny EVAL brak dowodu (OCENA operatora: „nie kandydat”) | brak FC (brak dowodu) | **CZEKA FORMALNIE** | tylko TRIAZ_OTWARTE_KLATKI_r1: „(a) PRZYJĄĆ”; w DECYZJE.md brak wpisu akceptacji (jest tylko pytanie otwarte) |
| UJ11-08b START | `S/E01_SC10_UJ11-08b_start_v1.png` | PWN (EVAL_FALA2A_UJ11-08b_r1) | Z ZASTRZEŻENIEM (FC_FALA2_KLATKI_A_r1) | **Z ZASTRZEŻENIEM** |  |
| UJ11-08b KONIEC | `S/E01_SC10_UJ11-08b_koniec_v1.png` | PWN (EVAL_FALA3B_UJ11-08b-KONIEC_r1) | ZAAKCEPTOWANA (FC_FALA3_KLATKI_B_r1) | **ZAAKCEPTOWANA** |  |
| UJ11-09 START | `S/E01_SC10_UJ11-09_start_v2.png` | PWN (EVAL_FALA2A_UJ11-09_r2) | Z ZASTRZEŻENIEM (FC_FALA2_KLATKI_A_r2) | **Z ZASTRZEŻENIEM** |  |
| UJ11-10 START | `S/E01_SC10_UJ11-10_start_v2.png`<br>montaż: `S/montaz/E01_SC10_UJ11-10_start_v2_montaz.png` | PWN (EVAL_FALA2A_UJ11-10_r2; EVAL_MONTAZ_UJ11-10) | Z ZASTRZEŻENIEM (FC_FALA2_KLATKI_A_r2; FC_MONTAZ_14_r1 ZZ) | **Z ZASTRZEŻENIEM** |  |
| UJ11-11 START | `S/E01_SC10_UJ11-11_start_v3.png`<br>montaż: `S/montaz/E01_SC10_UJ11-11_start_v3_montaz.png` | PWN (EVAL_FALA3B_UJ11-11_r3; EVAL_MONTAZ_UJ11-11) | Z ZASTRZEŻENIEM (FC_FALA3_KLATKI_B_r1; FC_MONTAZ_14_r1 ZZ) | **Z ZASTRZEŻENIEM** |  |
| UJ11-12 START | `S/E01_SC10_UJ11-12_start_v2.png`<br>montaż: `S/montaz/E01_SC10_UJ11-12_start_v2_montaz.png` | PWN (EVAL_FALA3B_UJ11-12_r2; EVAL_MONTAZ_UJ11-12) | Z ZASTRZEŻENIEM (FC_FALA3_KLATKI_B_r1; FC_MONTAZ_14_r1 ZZ) | **Z ZASTRZEŻENIEM** |  |
| UJ11-13 START | `S/E01_SC10_UJ11-13_start_v2.png`<br>montaż: `S/montaz/E01_SC10_UJ11-13_start_v2_montaz.png` | PWN (EVAL_FALA3B_UJ11-13_r2; EVAL_MONTAZ_UJ11-13) | ZAAKCEPTOWANA (FC_MONTAZ_14_r1, po montażu; wcześniej FC_FALA3_KLATKI_B_r1 ZZ) | **ZAAKCEPTOWANA** |  |
| UJ11-14 START | `S/E01_SC10_UJ11-14_start_v3.png` | PWN (EVAL_FALA3B_UJ11-14_r3) | Z ZASTRZEŻENIEM (FC_FALA3_KLATKI_B_r1b) | **Z ZASTRZEŻENIEM** | ECHO-275 |
| UJ11-15 START | `S/E01_SC10_UJ11-15_start_v3.png`<br>montaż: `S/montaz/E01_SC10_UJ11-15_start_v3_montaz.png` | PWN (EVAL_FALA3B_UJ11-15_r3; EVAL_MONTAZ_UJ11-15) | ZAAKCEPTOWANA (FC_MONTAZ_14_r1, po montażu; wcześniej FC_FALA3_KLATKI_B_r1 ZZ) | **ZAAKCEPTOWANA** |  |
| UJ11-16 START | `S/E01_SC10_UJ11-16_start_v1.png` | PWN (EVAL_FALA3B_UJ11-16_r1) | ZAAKCEPTOWANA (FC_FALA3_KLATKI_B_r1) | **ZAAKCEPTOWANA** |  |
| UJ11-17 START | `S/E01_SC10_UJ11-17_start_v3.png` | PWN (EVAL_FALA3B_UJ11-17_r3) | ZAAKCEPTOWANA (FC_FALA3_KLATKI_B_r1) | **ZAAKCEPTOWANA** |  |
| UJ11-18 START | `S/E01_SC10_UJ11-18_start_v1.png`<br>montaż: `S/montaz/E01_SC10_UJ11-18_start_v1_montaz.png` | PWN (EVAL_FALA3B_UJ11-18_r1; EVAL_MONTAZ_UJ11-18) | Z ZASTRZEŻENIEM (FC_FALA3_KLATKI_B_r1; FC_MONTAZ_14_r1 ZZ) | **Z ZASTRZEŻENIEM** |  |
| UJ11-19 START | `S/E01_SC10_UJ11-19_start_v2.png`<br>montaż: `S/montaz/E01_SC10_UJ11-19_start_v2_montaz.png` | PWN (EVAL_FALA3B_UJ11-19_r2; EVAL_MONTAZ_UJ11-19) | Z ZASTRZEŻENIEM (FC_FALA3_KLATKI_B_r1; FC_MONTAZ_14_r1 ZZ) | **Z ZASTRZEŻENIEM** |  |
| UJ11-20 START | `S/E01_SC10_UJ11-20_start_v1.png`<br>montaż: `S/montaz/E01_SC10_UJ11-20_start_v1_montaz.png` | PWN (EVAL_FALA3B_UJ11-20_r1; EVAL_MONTAZ_UJ11-20) | Z ZASTRZEŻENIEM (FC_FALA3_KLATKI_B_r1; FC_MONTAZ_14_r1 ZZ) | **Z ZASTRZEŻENIEM** |  |
| UJ11-21 START | `S/E01_SC10_UJ11-21_start_v3.png` | PWN (EVAL_FALA3B_UJ11-21_r3) | ZAAKCEPTOWANA (FC_FALA3_KLATKI_B_r1) | **ZAAKCEPTOWANA** |  |
| UJ11-22 START | `S/E01_SC10_UJ11-22_start_v2.png` | PWN (EVAL_FALA3B_UJ11-22_r2) | ZAAKCEPTOWANA (FC_FALA3_KLATKI_B_r1) | **ZAAKCEPTOWANA** | ECHO-275 |
| UJ11-23 START | `S/E01_SC10_UJ11-23_start_v3.png` | v3 pełna: odrzucona 3/3 (OCENA_FALA3_KLATKI_B_r3); przycięcie: PWN (EVAL_MONTAZ_UJ11-23) | odrzucona (FC_FALA3_KLATKI_B_r1); przycięcie ZZ (FC_MONTAZ_14_r1) | **Z ZASTRZEŻENIEM** | akceptacja: ECHO-292 (pełna klatka v3; przycięcie _kadr odrzucone, zapas) |
| UJ11-24 START | `S/E01_SC10_UJ11-24_start_v1.png` | PWN (EVAL_FALA3B_UJ11-24_r1) | Z ZASTRZEŻENIEM (FC_FALA3_KLATKI_B_r1) | **Z ZASTRZEŻENIEM** |  |
| UJ11-25 START | `S/E01_SC10_UJ11-25_start_v1.png` | PASS (EVAL_FALA0_r2) | ZAAKCEPTOWANA (FC_FALA0_r3: „PRZYJĘTA”) | **ZAAKCEPTOWANA** |  |
| UJ11-26 START | brak pliku | brak dowodu | brak dowodu | **CZEKA NA DECYZJĘ WŁAŚCICIELA** | gabinet Very: brak pliku; ON HOLD do akceptacji BV1–BV4 (ECHO-228; DECYZJE.md w. 1841, 1955); brak nawet obrazów BV w repo |
| UJ11-27 START | brak pliku | brak dowodu | brak dowodu | **CZEKA NA DECYZJĘ WŁAŚCICIELA** | gabinet Very: brak pliku; ON HOLD do akceptacji BV1–BV4 (ECHO-228; DECYZJE.md w. 1841, 1955); brak nawet obrazów BV w repo |
| UJ11-28 START | brak pliku | brak dowodu | brak dowodu | **CZEKA NA DECYZJĘ WŁAŚCICIELA** | gabinet Very: brak pliku; ON HOLD do akceptacji BV1–BV4 (ECHO-228; DECYZJE.md w. 1841, 1955); brak nawet obrazów BV w repo |
| UJ11-29 START | brak pliku | brak dowodu | brak dowodu | **CZEKA NA DECYZJĘ WŁAŚCICIELA** | gabinet Very: brak pliku; ON HOLD do akceptacji BV1–BV4 (ECHO-228; DECYZJE.md w. 1841, 1955); brak nawet obrazów BV w repo |
| UJ11-30 START | brak pliku | brak dowodu | brak dowodu | **CZEKA NA DECYZJĘ WŁAŚCICIELA** | gabinet Very: brak pliku; ON HOLD do akceptacji BV1–BV4 (ECHO-228; DECYZJE.md w. 1841, 1955); brak nawet obrazów BV w repo |
| UJ11-31 START | brak pliku | brak dowodu | brak dowodu | **CZEKA NA DECYZJĘ WŁAŚCICIELA** | gabinet Very: brak pliku; ON HOLD do akceptacji BV1–BV4 (ECHO-228; DECYZJE.md w. 1841, 1955); brak nawet obrazów BV w repo |
| UJ11-32 START | brak pliku | brak dowodu | brak dowodu | **CZEKA NA DECYZJĘ WŁAŚCICIELA** | gabinet Very: brak pliku; ON HOLD do akceptacji BV1–BV4 (ECHO-228; DECYZJE.md w. 1841, 1955); brak nawet obrazów BV w repo |
| UJ11-33 START | brak pliku | brak dowodu | brak dowodu | **CZEKA NA DECYZJĘ WŁAŚCICIELA** | gabinet Very: brak pliku; ON HOLD do akceptacji BV1–BV4 (ECHO-228; DECYZJE.md w. 1841, 1955); brak nawet obrazów BV w repo |
| UJ11-34 START | brak pliku | brak dowodu | brak dowodu | **CZEKA NA DECYZJĘ WŁAŚCICIELA** | gabinet Very: brak pliku; ON HOLD do akceptacji BV1–BV4 (ECHO-228; DECYZJE.md w. 1841, 1955); brak nawet obrazów BV w repo |
| UJ11-35 START | brak pliku | brak dowodu | brak dowodu | **CZEKA NA DECYZJĘ WŁAŚCICIELA** | gabinet Very: brak pliku; ON HOLD do akceptacji BV1–BV4 (ECHO-228; DECYZJE.md w. 1841, 1955); brak nawet obrazów BV w repo |
| UJ11-35 KONIEC | brak pliku | brak dowodu | brak dowodu | **CZEKA NA DECYZJĘ WŁAŚCICIELA** | tryb klatek (karta); jak wyżej |
| UJ11-36 START | brak pliku | brak dowodu | brak dowodu | **CZEKA NA DECYZJĘ WŁAŚCICIELA** | gabinet Very: brak pliku; ON HOLD do akceptacji BV1–BV4 (ECHO-228; DECYZJE.md w. 1841, 1955); brak nawet obrazów BV w repo |
| UJ11-37 START | brak pliku | brak dowodu | brak dowodu | **CZEKA NA DECYZJĘ WŁAŚCICIELA** | gabinet Very: brak pliku; ON HOLD do akceptacji BV1–BV4 (ECHO-228; DECYZJE.md w. 1841, 1955); brak nawet obrazów BV w repo |
| UJ11-38 START | brak pliku | brak dowodu | brak dowodu | **CZEKA NA DECYZJĘ WŁAŚCICIELA** | gabinet Very: brak pliku; ON HOLD do akceptacji BV1–BV4 (ECHO-228; DECYZJE.md w. 1841, 1955); brak nawet obrazów BV w repo |
| UJ11-39 START | brak pliku | brak dowodu | brak dowodu | **CZEKA NA DECYZJĘ WŁAŚCICIELA** | gabinet Very: brak pliku; ON HOLD do akceptacji BV1–BV4 (ECHO-228; DECYZJE.md w. 1841, 1955); brak nawet obrazów BV w repo |
| UJ11-40 START | brak pliku | brak dowodu | brak dowodu | **CZEKA NA DECYZJĘ WŁAŚCICIELA** | gabinet Very: brak pliku; ON HOLD do akceptacji BV1–BV4 (ECHO-228; DECYZJE.md w. 1841, 1955); brak nawet obrazów BV w repo |
| UJ11-41 START | brak pliku | brak dowodu | brak dowodu | **CZEKA NA DECYZJĘ WŁAŚCICIELA** | gabinet Very: brak pliku; ON HOLD do akceptacji BV1–BV4 (ECHO-228; DECYZJE.md w. 1841, 1955); brak nawet obrazów BV w repo |
| UJ11-42 START | brak pliku | brak dowodu | brak dowodu | **CZEKA NA DECYZJĘ WŁAŚCICIELA** | gabinet Very: brak pliku; ON HOLD do akceptacji BV1–BV4 (ECHO-228; DECYZJE.md w. 1841, 1955); brak nawet obrazów BV w repo |
| UJ11-43 START | brak pliku | brak dowodu | brak dowodu | **CZEKA NA DECYZJĘ WŁAŚCICIELA** | gabinet Very: brak pliku; ON HOLD do akceptacji BV1–BV4 (ECHO-228; DECYZJE.md w. 1841, 1955); brak nawet obrazów BV w repo |
| UJ11-44 START | brak pliku | brak dowodu | brak dowodu | **CZEKA NA DECYZJĘ WŁAŚCICIELA** | gabinet Very: brak pliku; ON HOLD do akceptacji BV1–BV4 (ECHO-228; DECYZJE.md w. 1841, 1955); brak nawet obrazów BV w repo |

