SZKIC, temat przerwany decyzją właściciela 2026-12-10; nie generować z tego skryptu bez nowego zlecenia.

# Zlecenia Seedream 5.5 — E01 sc7–sc8 (KLATKI-sc7-sc8-SEEDREAM-PRZYG, ECHO-253)

Przygotowanie bez kosztów. Generowanie wymaga zgody właściciela na kwotę (Q96).

## Pliki
- `zlecenia_seedream_sc7_sc8.py` — buduje i sprawdza zlecenia (dry-run domyślnie), `--zapisz` zapisuje JSON, `--generuj --limit-usd N --tylko ID[,ID]` to ścieżka płatna.
- `ZLECENIA_sc7_sc8.json` — 32 zleceń: obraz wadliwy z SHA, referencje z SHA i odbiorem, FIX i negatyw dosłownie z linii źródła (plik:linia), prompt, `size`, model.

## Liczba zleceń: 32
Klatki z obrazem na Git i bez PRZYJĘTEJ według `media/grafika_api/INWENTARZ_KLATEK_sc7_sc8.md` (tabela) i STATUS: 38 z obrazem − 6 PRZYJĘTYCH (UJ8-10 wg STATUS w. 25, UJ8-22, -25, -26, -30, UJ9-15) = 32. Skrypt porównuje ten zbiór z inwentarzem przy każdym uruchomieniu. UJ9-17: obraz R3 zamiast v2 z tabeli (STATUS w. 160–164).

| Klatka | Obraz wadliwy (od `media/grafika_wyniki/E01_sc7_sc8/`) | SHA-256 | FIX | Obrazy wejściowe | Źródło FIX |
|---|---|---|---:|---:|---|
| UJ8-01 START | `poprawki_paczka_01/E01_SC07_UJ8-01_start_v3.png` | `a6dc9087a00a…` | 1 | 2 | STATUS_WERYFIKACJI_2026-12-10.md |
| UJ8-02 START | `poprawki_paczka_02/E01_SC07_UJ8-02_start_v2.png` | `9c85ecf306c8…` | 2 | 2 | STATUS_WERYFIKACJI_2026-12-10.md |
| UJ8-03 START | `paczka_02_16_do_weryfikacji/E01_SC07_UJ8-03_start.png` | `75f84bfe8cf4…` | 1 | 2 | STATUS_WERYFIKACJI_2026-12-10.md |
| UJ8-04 START | `poprawki_paczka_01/uj8_04_v2/E01_SC07_UJ8-04_start_v2.png` | `6b3a259bc3a9…` | 2 | 2 | STATUS_WERYFIKACJI_2026-12-10.md |
| UJ8-05/06 START | `poprawki_paczka_02/uj8_05_06_v2/E01_SC07_UJ8-05-06_start_v2.png` | `9fa4943c781c…` | 2 | 2 | STATUS_WERYFIKACJI_2026-12-10.md |
| UJ8-08 START | `paczka_02_16_do_weryfikacji/E01_SC07_UJ8-08_start.png` | `6916311871d5…` | 1 | 2 | STATUS_WERYFIKACJI_2026-12-10.md |
| UJ8-09 START | `paczka_02_16_do_weryfikacji/E01_SC07_UJ8-09_start_1920x1080.png` | `ad2130efccd3…` | 1 | 2 | STATUS_WERYFIKACJI_2026-12-10.md |
| UJ8-11 START | `poprawki_paczka_01/uj8_11_v2/E01_SC07_UJ8-11_start_v2.png` | `55073494c7ef…` | 3 | 2 | STATUS_WERYFIKACJI_2026-12-10.md |
| UJ8-12 START | `poprawki_paczka_01/uj8_12_v3/E01_SC07_UJ8-12_start_v3.png` | `539b5e44d685…` | 7 | 2 | FC_FIX_UJ8-12_korekta.md |
| UJ8-13 START | `paczka_02_16_do_weryfikacji/E01_SC07_UJ8-13_start.png` | `6d7737e872f3…` | 1 | 2 | STATUS_WERYFIKACJI_2026-12-10.md |
| UJ8-14 START | `paczka_02_16_do_weryfikacji/E01_SC07_UJ8-14_start.png` | `515c31f21a0f…` | 0 | 2 | WAIT procesowy, bez FIX obrazu (STATUS_WERYFIKACJI_2026-12-10.md:31) |
| UJ8-15 START | `paczka_02_16_do_weryfikacji/E01_SC07_UJ8-15_start.png` | `8eb927c00c92…` | 1 | 2 | STATUS_WERYFIKACJI_2026-12-10.md |
| UJ8-16 START | `paczka_02_16_do_weryfikacji/E01_SC07_UJ8-16_start.png` | `582565ae43e7…` | 1 | 2 | STATUS_WERYFIKACJI_2026-12-10.md |
| UJ8-17 START | `paczka_02_16_do_weryfikacji/E01_SC07_UJ8-17_start.png` | `0d044eb2649e…` | 1 | 2 | STATUS_WERYFIKACJI_2026-12-10.md |
| UJ8-18 START | `paczka_02_16_do_weryfikacji/E01_SC07_UJ8-18_start.png` | `18ca1ddf4c72…` | 1 | 2 | STATUS_WERYFIKACJI_2026-12-10.md |
| UJ8-20 START | `poprawki_paczka_01/E01_SC07_UJ8-20_start_v2.png` | `f35f496f0610…` | 0 | 5 | WAIT procesowy, bez FIX obrazu (STATUS_WERYFIKACJI_2026-12-10.md:105) |
| UJ8-21 START | `poprawki_paczka_02/E01_SC07_UJ8-21_start_v2.png` | `8a9169734df9…` | 1 | 5 | STATUS_WERYFIKACJI_2026-12-10.md |
| UJ8-23 START | `poprawki_paczka_01/E01_SC07_UJ8-23_start_v2.png` | `d91d95f00579…` | 1 | 5 | STATUS_WERYFIKACJI_2026-12-10.md |
| UJ8-23 KONIEC | `paczka_01_21_do_weryfikacji/E01_SC07_UJ8-23_koniec.png` | `ad9dced1136c…` | 3 | 5 | FC_KLATEK_sc7_sc8_P01_b.md |
| UJ8-24 START | `paczka_01_21_do_weryfikacji/E01_SC07_UJ8-24_start.png` | `c1a80f4fcf1a…` | 3 | 5 | FC_KLATEK_sc7_sc8_P01_b.md |
| UJ8-27 START | `klatki_d2_do_weryfikacji/uj8_27_r8/E01_SC07_UJ8-27_start_r8.png` | `9a361ef24d79…` | 3 | 7 | STATUS_WERYFIKACJI_2026-12-10.md |
| UJ8-29 START | `paczka_01_21_do_weryfikacji/E01_SC07_UJ8-29_start.png` | `84599290f2ab…` | 4 | 9 | FC_KLATEK_sc7_sc8_P01_c.md |
| UJ9-01 START | `poprawki_paczka_02/uj9_01_v2/E01_SC08_UJ9-01_start_v2.png` | `a2d3169b9f88…` | 3 | 3 | STATUS_WERYFIKACJI_2026-12-10.md |
| UJ9-02 START | `paczka_01_21_do_weryfikacji/E01_SC08_UJ9-02_start.png` | `ad6d1a167fb4…` | 5 | 3 | FC_KLATEK_sc7_sc8_P01_d.md |
| UJ9-03 START | `paczka_02_16_do_weryfikacji/E01_SC08_UJ9-03_start_1920x1080.png` | `20f5c217ea85…` | 1 | 3 | STATUS_WERYFIKACJI_2026-12-10.md |
| UJ9-04 START | `paczka_01_21_do_weryfikacji/E01_SC08_UJ9-04_start.png` | `98a05252f313…` | 2 | 3 | FC_KLATEK_sc7_sc8_P01_d.md; OCENA_KLATEK_sc7_sc8_P01_d_r1.md |
| UJ9-05 START | `paczka_01_21_do_weryfikacji/E01_SC08_UJ9-05_start.png` | `39933eb6c668…` | 2 | 3 | FC_KLATEK_sc7_sc8_P01_d.md; OCENA_KLATEK_sc7_sc8_P01_d_r1.md |
| UJ9-06 START | `paczka_01_21_do_weryfikacji/E01_SC08_UJ9-06_start.png` | `5ccc2d904d1c…` | 2 | 3 | FC_KLATEK_sc7_sc8_P01_d.md; OCENA_KLATEK_sc7_sc8_P01_d_r1.md |
| UJ9-07 START | `paczka_01_21_do_weryfikacji/E01_SC08_UJ9-07_start.png` | `32eb9ab903e7…` | 1 | 3 | FC_KLATEK_sc7_sc8_P01_d.md |
| UJ9-10 START | `paczka_01_21_do_weryfikacji/E01_SC08_UJ9-10_start.png` | `60f473e59d3b…` | 2 | 3 | FC_KLATEK_sc7_sc8_P01_d.md; OCENA_KLATEK_sc7_sc8_P01_d_r1.md |
| UJ9-16 START | `paczka_01_21_do_weryfikacji/E01_SC08_UJ9-16_start.png` | `7fba9c5a8116…` | 4 | 3 | FC_KLATEK_sc7_sc8_P01_d.md |
| UJ9-17 START | `poprawki_paczka_02/UJ9-17_START_R3/E01_SC08_UJ9-17_start_v3.png` | `60dfb9664a99…` | 2 | 2 | FC.md |

## Referencje (tylko z zapisanym odbiorem)
| ID | Plik | SHA-256 | Odbiór (plik:linia) |
|---|---|---|---|
| UJ8-10_START | `media/grafika_wyniki/E01_sc7_sc8/eksporty_hd_paczka_01/UJ8-10_START_v2/E01_SC07_UJ8-10_start_1920x1080.png` | `eed8e95ee368bf5ce1e93d4d1c1f303346ae299a811557bdd977b7ca62e5b474` | media/grafika_api/2026-12-10_weryfikacja_UJ8-10_eksport/FC_r3.md:9, media/grafika_api/STATUS_WERYFIKACJI_2026-12-10.md:25 |
| UJ8-22_START | `media/grafika_wyniki/E01_sc7_sc8/eksporty_hd_paczka_01/E01_SC07_UJ8-22_start_1920x1080.png` | `a6eba8784608a11927c6b3fe687ce2c0d9949d76c824f33e1bdd533c2e1d1470` | media/E01_wspolne/bramka_klatek.py:22 |
| UJ8-25_START | `media/grafika_wyniki/E01_sc7_sc8/poprawki_paczka_01/E01_SC07_UJ8-25_start_v2.png` | `18ef01cd62324d4ea55da805c46d82853e8fc37f721f636f0f463345073e3149` | media/E01_wspolne/bramka_klatek.py:25 |
| UJ8-26_START | `media/grafika_wyniki/E01_sc7_sc8/eksporty_hd_paczka_01/E01_SC07_UJ8-26_start_1920x1080.png` | `a4c39a0cf887a460a7c6fb3fc982da6c0ae79ca403c76978742df039c61e630b` | media/E01_wspolne/bramka_klatek.py:28 |
| UJ8-30_START | `media/grafika_wyniki/E01_sc7_sc8/eksporty_hd_paczka_01/E01_SC07_UJ8-30_start_1920x1080.png` | `4e9895fa1f5640b0e389d6846a1ab6e4a135434c10d05947bd92442d3995f920` | media/E01_wspolne/bramka_klatek.py:31 |
| UJ9-15_START | `media/grafika_wyniki/E01_sc7_sc8/poprawki_paczka_02/E01_SC08_UJ9-15_start_v2.png` | `67fca97492100d0f007ec154de94ab245082c48727a550bd2021957db087486e` | media/E01_wspolne/bramka_klatek.py:34 |
| AGA_A | `media/referencje/postacie/AGA_P2_mala_glowny.png` | `36f5b46ae5c4bdbff09c4d024f92ff028f2d1bb15d77fb9cd09715972cc1d6d2` | media/referencje/postacie/AGA_P2_mala_zatwierdzenie.md:5, autobot/DECYZJE.md:1272 |
| AGA_B | `media/referencje/postacie/AGA_P2_mala_sylwetka.png` | `2f90d50e68a1a97effa75971e7f1364ffba978d151f78db5e681c32658f5efbe` | media/referencje/postacie/AGA_P2_mala_zatwierdzenie.md:6, autobot/DECYZJE.md:1272 |
| AGA_C | `media/referencje/postacie/AGA_P2_mala_3_4_lewo.png` | `93db9810082930342c42731d2cba14fa3de6d239afce44729c1481ed22c44b36` | media/referencje/postacie/AGA_P2_mala_zatwierdzenie.md:7, autobot/DECYZJE.md:1272 |
| AGA_D | `media/referencje/postacie/AGA_P2_mala_ekspresja.png` | `9c91c2aa23ae03169b4021c4e4732522c885a3e3e867ea41bcbac7bb856dfc0d` | media/referencje/postacie/AGA_P2_mala_zatwierdzenie.md:8, autobot/DECYZJE.md:1272 |
| SALA_PSE | `media/referencje/miejsca/REF_sala_pelna_FINAL_do_akceptacji.jpg` | `fd3b6d016546fc0312ccb17bbd61190e9153765c01162e23be72c617e92c0e19` | autobot/DECYZJE.md:926 |

Przydział: laboratorium → UJ8-10; kuchnia → UJ8-22, -25, -26, -30 (+ Aga A–D przy UJ8-29; przy UJ8-27 Aga B i A wg STATUS w. 93); sala → UJ9-15 + plansza sali; UJ9-17 tylko UJ9-15 (FC R3 w. 41).
**Nie dołączone, bo nie znaleziono zapisu odbioru:** M09, M10_mirrored (brak na Git), VERA_P2_35_*, DABROWSKI_P2_41_*, MARTA_38_*, UJ7-01_start_v5.

## Parametry API (źródła w repo)
- Endpoint `https://ark.ap-southeast.bytepluses.com/api/v3/images/generations`, model `dola-seedream-5-5-261028` (`media/scena5/klatki/gen_obrazy_S6_r6c.py` w. 12–13; `narzedzia/zero_gen/seedream_client.py` w. 48).
- Wiele obrazów: pole `image` jako lista data-URL w kolejności (seedream_client.py w. 114–125). Brak pola negatywu: negatyw idzie na koniec promptu jako „Avoid:”.
- Rozmiar `2560x1440` (16:9; zakres pikseli [1280×720, 2880×2880], seedream_client.py w. 21–22, 61–62).
- Limit referencji: 10 obrazów wejściowych (seedream_client.py w. 14 i 57; `narzedzia/zero_gen/README.md` w. 190–191). Maksimum w zleceniach: 9.
- Klucz: `Bearer proxy-injected`.

## Koszt (cena NIEPOTWIERDZONA)
Stawka: 0,02–0,035 USD za obraz wyjściowy + 0,008 USD za obraz wejściowy (`narzedzia/zero_gen/budget_guard.py` w. 108–110, NIEPOTWIERDZONE, założenie ECHO-075). Obrazów wejściowych łącznie: 100.
- 1 podejście: 32 obrazów, **1.44–1.92 USD**.
- 3 podejścia: 96 obrazów, **4.32–5.76 USD**.
Dla porównania stawka 0,04 USD/obraz (`gen_obrazy_S6_r6c.py` w. 14, bez opłat za wejście): 1.28 / 3.84 USD.

## Generacja czeka na sekcję F STATUS i jej FC
Sesja weryfikacyjna przygotowuje w GRAF-API-016 sekcję F `STATUS_WERYFIKACJI`: tabelę z jednym wierszem na klatkę. Prompty mają powstawać z sekcji F, a nie z C/D. Runda 1 czyta FIX z C/D i wskazanych FC (stan na `git fetch` przed commitem: sekcji F brak). Wszystkie FIX są czytane przez jedną funkcję `fixy()`. Przełącza ją stała `ZRODLO_FIX` albo flaga `--fix-z F`. `--generuj` bez `--fix-z F` kończy się kodem 2.
