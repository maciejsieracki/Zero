# Zlecenia Seedream — E01 sc7–sc8 (KLATKI-sc7-sc8-SEEDREAM-PRZYG, ECHO-253), runda 2

Przygotowanie bez kosztów. **Generacja czeka na sekcję F w STATUS i jej FC (GRAF-API-016)** oraz na zgodę właściciela na kwotę (Q96). Skrypt odmawia `--generuj` bez `--fix-z F` (kod 2).

## Pliki
- `zlecenia_seedream_sc7_sc8.py`: dry-run (domyślnie), `--zapisz`, `--model {5.5,5.0-flash}` (domyślnie 5.5), `--fix-z F`, `--generuj --limit-usd N --tylko ID[,ID]`. Wszystkie FIX czyta jedna funkcja `fixy()`.
- `ZLECENIA_sc7_sc8.json`: 28 zleceń. Każdy punkt ma `tekst_zrodla` (dosłownie z linii źródła), `tekst_en` (przekład do promptu) i `zrodlo` (plik:linia). Instrukcje procesu (maski, paczka, „jak u Evaluatora”) nie trafiają do promptu.
- `REJESTR_WYDATKOW_SEEDREAM.json`: wspólny rejestr wydatków obu modeli. `--generuj` odmawia z kodem 2, gdy rejestr + bieżące uruchomienie > 7 USD (ECHO-254).

## Zestaw generacji: 28 zleceń
32 klatki z obrazem i bez PRZYJĘTEJ (inwentarz + STATUS w. 25) − 4 poza Seedream = 28. Współrzędne: w klatkach 1672×941 są natywne (wstęp promptu i JSON `uklad_wspolrzednych`), w pozostałych HD.

| Klatka | Obraz wadliwy (od `media/grafika_wyniki/E01_sc7_sc8/`) | SHA-256 | Układ | FIX | Obrazy wej. | Źródło FIX |
|---|---|---|---|---:|---:|---|
| UJ8-01 START | `poprawki_paczka_01/E01_SC07_UJ8-01_start_v3.png` | `a6dc9087a00a…` | HD 1920x1080 | 1 | 5 | STATUS_WERYFIKACJI_2026-12-10.md |
| UJ8-02 START | `poprawki_paczka_02/E01_SC07_UJ8-02_start_v2.png` | `9c85ecf306c8…` | HD 1920x1080 | 2 | 5 | STATUS_WERYFIKACJI_2026-12-10.md |
| UJ8-03 START | `paczka_02_16_do_weryfikacji/E01_SC07_UJ8-03_start.png` | `75f84bfe8cf4…` | HD 1920x1080 | 1 | 5 | STATUS_WERYFIKACJI_2026-12-10.md |
| UJ8-04 START | `poprawki_paczka_01/uj8_04_v2/E01_SC07_UJ8-04_start_v2.png` | `6b3a259bc3a9…` | HD 1920x1080 | 2 | 5 | STATUS_WERYFIKACJI_2026-12-10.md |
| UJ8-05/06 START | `poprawki_paczka_02/uj8_05_06_v2/E01_SC07_UJ8-05-06_start_v2.png` | `9fa4943c781c…` | HD 1920x1080 | 3 | 5 | STATUS_WERYFIKACJI_2026-12-10.md |
| UJ8-08 START | `paczka_02_16_do_weryfikacji/E01_SC07_UJ8-08_start.png` | `6916311871d5…` | HD 1920x1080 | 1 | 5 | STATUS_WERYFIKACJI_2026-12-10.md |
| UJ8-09 START | `paczka_02_16_do_weryfikacji/E01_SC07_UJ8-09_start_1920x1080.png` | `ad2130efccd3…` | HD 1920x1080 | 1 | 5 | STATUS_WERYFIKACJI_2026-12-10.md |
| UJ8-11 START | `poprawki_paczka_01/uj8_11_v2/E01_SC07_UJ8-11_start_v2.png` | `55073494c7ef…` | HD 1920x1080 | 3 | 5 | STATUS_WERYFIKACJI_2026-12-10.md |
| UJ8-13 START | `paczka_02_16_do_weryfikacji/E01_SC07_UJ8-13_start.png` | `6d7737e872f3…` | HD 1920x1080 | 1 | 5 | STATUS_WERYFIKACJI_2026-12-10.md |
| UJ8-15 START | `paczka_02_16_do_weryfikacji/E01_SC07_UJ8-15_start.png` | `8eb927c00c92…` | HD 1920x1080 | 1 | 5 | STATUS_WERYFIKACJI_2026-12-10.md |
| UJ8-16 START | `paczka_02_16_do_weryfikacji/E01_SC07_UJ8-16_start.png` | `582565ae43e7…` | HD 1920x1080 | 1 | 5 | STATUS_WERYFIKACJI_2026-12-10.md |
| UJ8-17 START | `paczka_02_16_do_weryfikacji/E01_SC07_UJ8-17_start.png` | `0d044eb2649e…` | HD 1920x1080 | 1 | 5 | STATUS_WERYFIKACJI_2026-12-10.md |
| UJ8-18 START | `paczka_02_16_do_weryfikacji/E01_SC07_UJ8-18_start.png` | `18ca1ddf4c72…` | HD 1920x1080 | 1 | 5 | STATUS_WERYFIKACJI_2026-12-10.md |
| UJ8-21 START | `poprawki_paczka_02/E01_SC07_UJ8-21_start_v2.png` | `8a9169734df9…` | HD 1920x1080 | 1 | 7 | STATUS_WERYFIKACJI_2026-12-10.md |
| UJ8-23 START | `poprawki_paczka_01/E01_SC07_UJ8-23_start_v2.png` | `d91d95f00579…` | HD 1920x1080 | 1 | 7 | STATUS_WERYFIKACJI_2026-12-10.md |
| UJ8-23 KONIEC | `paczka_01_21_do_weryfikacji/E01_SC07_UJ8-23_koniec.png` | `ad9dced1136c…` | natywne 1672x941 | 3 | 7 | FC_KLATEK_sc7_sc8_P01_b.md |
| UJ8-24 START | `paczka_01_21_do_weryfikacji/E01_SC07_UJ8-24_start.png` | `c1a80f4fcf1a…` | natywne 1672x941 | 3 | 7 | FC_KLATEK_sc7_sc8_P01_b.md |
| UJ8-27 START | `klatki_d2_do_weryfikacji/uj8_27_r8/E01_SC07_UJ8-27_start_r8.png` | `9a361ef24d79…` | HD 1920x1080 | 3 | 9 | STATUS_WERYFIKACJI_2026-12-10.md |
| UJ8-29 START | `paczka_01_21_do_weryfikacji/E01_SC07_UJ8-29_start.png` | `84599290f2ab…` | natywne 1672x941 | 4 | 9 | FC_KLATEK_sc7_sc8_P01_c.md |
| UJ9-01 START | `poprawki_paczka_02/uj9_01_v2/E01_SC08_UJ9-01_start_v2.png` | `a2d3169b9f88…` | HD 1920x1080 | 3 | 4 | STATUS_WERYFIKACJI_2026-12-10.md |
| UJ9-02 START | `paczka_01_21_do_weryfikacji/E01_SC08_UJ9-02_start.png` | `ad6d1a167fb4…` | natywne 1672x941 | 5 | 4 | FC_KLATEK_sc7_sc8_P01_d.md |
| UJ9-03 START | `paczka_02_16_do_weryfikacji/E01_SC08_UJ9-03_start_1920x1080.png` | `20f5c217ea85…` | HD 1920x1080 | 1 | 4 | STATUS_WERYFIKACJI_2026-12-10.md |
| UJ9-04 START | `paczka_01_21_do_weryfikacji/E01_SC08_UJ9-04_start.png` | `98a05252f313…` | natywne 1672x941 | 2 | 4 | FC_KLATEK_sc7_sc8_P01_d.md; OCENA_KLATEK_sc7_sc8_P01_d_r1.md |
| UJ9-05 START | `paczka_01_21_do_weryfikacji/E01_SC08_UJ9-05_start.png` | `39933eb6c668…` | natywne 1672x941 | 2 | 4 | FC_KLATEK_sc7_sc8_P01_d.md; OCENA_KLATEK_sc7_sc8_P01_d_r1.md |
| UJ9-06 START | `paczka_01_21_do_weryfikacji/E01_SC08_UJ9-06_start.png` | `5ccc2d904d1c…` | natywne 1672x941 | 2 | 4 | FC_KLATEK_sc7_sc8_P01_d.md; OCENA_KLATEK_sc7_sc8_P01_d_r1.md |
| UJ9-07 START | `paczka_01_21_do_weryfikacji/E01_SC08_UJ9-07_start.png` | `32eb9ab903e7…` | natywne 1672x941 | 1 | 4 | FC_KLATEK_sc7_sc8_P01_d.md |
| UJ9-10 START | `paczka_01_21_do_weryfikacji/E01_SC08_UJ9-10_start.png` | `60f473e59d3b…` | natywne 1672x941 | 2 | 4 | FC_KLATEK_sc7_sc8_P01_d.md; OCENA_KLATEK_sc7_sc8_P01_d_r1.md |
| UJ9-16 START | `paczka_01_21_do_weryfikacji/E01_SC08_UJ9-16_start.png` | `7fba9c5a8116…` | HD 1920x1080 | 4 | 4 | FC_KLATEK_sc7_sc8_P01_d.md |

## Poza Seedream
| Klatka | Powód | Źródło |
|---|---|---|
| UJ8-14 START | brak FIX obrazu, obraz dobry (WAIT procesowy, STATUS w. 31); odbior przez sesje weryfikacyjna | autobot/DECYZJE.md:1646 |
| UJ8-20 START | brak FIX obrazu, obraz dobry (WAIT procesowy, STATUS w. 104-105); odbior przez sesje weryfikacyjna | autobot/DECYZJE.md:1646 |
| UJ8-12 START | FIX pikselowy pod maske (FC_FIX_UJ8-12_korekta.md); zostaje przy edycji lokalnej | autobot/DECYZJE.md:1647 |
| UJ9-17 START | FIX pikselowy pod maske (FC R3 w. 34-38); zostaje przy edycji lokalnej | autobot/DECYZJE.md:1647 |

## Referencje (z odbiorem)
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
| SALA_PSE | `media/referencje/miejsca/REF_sala_pelna_FINAL_do_akceptacji.jpg` | `fd3b6d016546fc0312ccb17bbd61190e9153765c01162e23be72c617e92c0e19` | autobot/DECYZJE.md:926 |
| M09 | `media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg` | `ad7fd961cb01f482026fd932ac35f9bdade2195261a6551e63f6118d5f41f1d3` | media/grafika_api/STATUS_WERYFIKACJI_2026-12-10.md:126, autobot/DECYZJE.md:1643 |
| UJ7-01_v5 | `media/scena5/klatki/UJ7-01_start_v5.jpg` | `fc33ca868552b1fbee6ff59fee405a89b9b025901a398ea25d8c70152e9d605f` | media/grafika_api/2026-12-10_weryfikacja_UJ8-11v2_UJ9-01v2/FC.md:25, media/grafika_api/STATUS_WERYFIKACJI_2026-12-10.md:70, autobot/DECYZJE.md:1643 |
| VERA_P2 | `media/referencje/postacie/VERA_P2_35_glowny.jpg` | `37afe0fd25e56af4a15bdf9d4c126081837a73da163142e353a40786f7688c4e` | docs/produkcja/grafika/FC_GRAF_sc7_D2_BRIEF.md:39, autobot/DECYZJE.md:1644 |
| MAREK_P2 | `media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg` | `ea67f06512b3dbf29015e1b9307a5e3af0a08c89c1dd7c1b9aae6275e6a076be` | docs/produkcja/grafika/FC_GRAF_sc7_D2_BRIEF.md:39, autobot/DECYZJE.md:1644 |

Przydział: laboratorium → UJ8-10, M09, Vera, Marek; kuchnia → UJ8-22, -25, -26, -30, Vera, Marek (+ Aga B i A przy UJ8-27 i UJ8-29; A–D przekroczyłyby limit 10); sala → UJ9-15, plansza sali, UJ7-01_start_v5. Nie dołączone: Marta (brak odbioru), M10_mirrored (brak na Git), DECYZJE w. 1645. Najwięcej obrazów w zleceniu: 9 (limit 10).

## Modele i API
- Endpoint `https://ark.ap-southeast.bytepluses.com/api/v3/images/generations`; 5.5 = `dola-seedream-5-5-261028` (`media/scena5/klatki/gen_obrazy_S6_r6c.py` w. 12–13; `narzedzia/zero_gen/seedream_client.py` w. 48).
- 5.0 Flash = `dola-seedream-5-0-flash-260915`. Identyfikator potwierdził właściciel w konsoli BytePlus (`autobot/DECYZJE.md` w. 1662–1664, „Seedream 5.0 Flash aktywowany”). Model jest też w cenniku model-pricing (odczyt 2026-12-10) i w `zestawienie.md` w. 127. **Endpoint to ZAŁOŻENIE:** jest ten sam co dla 5.5, a skrypt wypisuje to przed wywołaniem. Pierwszy błąd (np. modelu) przerywa partię bez ponawiania (kod 5).
- Obrazy: pole `image` jako lista data-URL (seedream_client.py w. 114–125); rozmiar `2560x1440` (16:9; seedream_client.py w. 21–22, 61–62). Limit 10 obrazów wejściowych w obu modelach (seedream_client.py w. 14, 57; EVAL RESEARCH-010 r1 w. 11).
- Nagłówek stały: `Authorization: Bearer proxy-injected` (bez zmiennych środowiska).

## Koszt (`docs/research/ZERO-RESEARCH-010-klatki-alternatywy/EVAL_r1.md` w. 11)
- 5.5: 0,035 USD za obraz 2K + 0,008 USD za obraz wejściowy (147 wejść). 1 podejście **2.156 USD**, 3 podejścia **6.468 USD**.
- 5.0 Flash: 0,018 USD za obraz (EVAL RESEARCH-010 r1 w. 11), wejścia bez opłaty (cennik model-pricing, odczyt 2026-12-10; ECHO-257, DECYZJE w. 1661). 1 podejście **0.504 USD**, 3 podejścia **1.512 USD**.

## Plan porównania 5.5 i 5.0 Flash
Te same 3 klatki w obu modelach, po 1 podejściu, z tym samym promptem i referencjami: UJ8-02 START, UJ8-16 START, UJ9-01 START.
- Strona 5.5: 0.217 USD (UJ8-02_START 0.075, UJ8-16_START 0.075, UJ9-01_START 0.067).
- Strona 5.0 Flash: 0.054 USD (UJ8-02_START 0.018, UJ8-16_START 0.018, UJ9-01_START 0.018).
- Razem 0.271 USD, wpisane do wspólnego rejestru (limit 7 USD). Warunki: zgoda Q96; tryb `--pilot` (3 klatki, bez sekcji F) albo sekcja F i jej FC. Każdy wynik ocenia osobny Evaluator, potem FC (DECYZJE w. 1650).

## Domyślny model (ECHO-257)
Według ECHO-257 Seedream 5.5 służy do nowych referencji pomieszczeń i postaci, a 5.0 Flash do wszystkich klatek, jeśli porównanie wypadnie pozytywnie. Domyślny model zleceń klatek zmienia się na `5.0-flash` dopiero po wyniku porównania 3 klatek opisanego wyżej. Do tego czasu w kodzie domyślny jest 5.5 (`MODEL = '5.5'`).

## Blokada D6
UJ9-04, -05, -06, -07 i -10 mają w JSON pole `blokada` (HELD D6, `FC_KLATEK_sc7_sc8_P01_d.md` w. 31, 36, 40, 44, 53). `--generuj` odmawia ich z kodem 2, dopóki w `BLOKADY_ZDJETE` nie pojawi się zdjęcie blokady z przypisem.

## Pilot (`--generuj --pilot`)
Tryb pilotażowy używa FIX z C/D, czyli działa bez sekcji F. Warunki:
- `--tylko` ma najwyżej 3 klatki;
- każda klatka ma przekład EN;
- żadna nie ma blokady D6;
- limit łączny 7 USD z rejestru;
- `--model` 5.5 albo 5.0-flash.

Wyniki: `wyniki/pilot/<klatka>_<model>_v1.png`. Istniejący plik daje odmowę z kodem 2, a zapis używa trybu `x`. Po zapisie skrypt liczy SHA i dopisuje wpis do rejestru. Bez `--pilot` nadal obowiązuje wymóg sekcji F. Generacji nie uruchamiano.

---

# Zlecenia Seedream wg sekcji G (KLATKI-sc7-sc8-SEEDREAM-G, ECHO-258), runda 3

Nowe pliki obok starych (stary skrypt, `ZLECENIA_sc7_sc8.json` i `wyniki/pilot/` bez zmian):
- `zlecenia_seedream_G.py`: dry-run wszystkich 32 wierszy G (domyślnie), `--zapisz`, `--pilot --tylko ID,ID,ID` (dry-run pilota z kosztem i obrazami żądań), `--generuj --pilot --fix-z G --limit-usd 0.30 --tylko …` (płatne).
- `ZLECENIA_G_sc7_sc8.json`: komórki wierszy G dosłownie, tryb, blokada, konflikty, podstawienia, poprawki z `fragment_zrodla`, referencje z rolą, prompt, obrazy żądania z SHA.
- `PROMPTY_PILOT_G.md`: pełne prompty 3 klatek pilota.
- `test_zlecenia_G.sh`: testy bez sieci (`unshare -rn bash …`), w tym atrapa API, test nienadpisywania i ponowień na kopii w scratchpadzie sesji (`T=…` zmienia katalog).

Tryb `od_nowa` (19 klatek G): bez obrazu GPT tej klatki. Opis kadru = prompt bloku briefu albo paczki poprawek 01 (plik:linia), z jawnymi podstawieniami (piksele usunięte, odległości słownie, „black flat shoes”, nazwy plików i niedołączone obrazy usunięte) i poprawkami z wiersza G (każda z dosłownym fragmentem źródła). Referencje tylko z wiersza G, każda z rolą (tożsamość postaci / wygląd miejsca / model obiektu).

Prompt (r2, EVAL_G_r1 U1): MODE, REQUIRED (poprawki z G), IMAGES (role), DESCRIPTION (opis źródła ze skrótami z listy `skroty`), Avoid. Twardy limit 650 słów (kod 2; decyzja A, DEC w. 1751; w repo brak limitu Seedream). Skróty w `skroty` zmieniają tylko sformułowanie; zdanie źródła znika tylko, gdy każdy jego warunek stoi dosłownie w G albo w innym miejscu promptu. Wierny prompt UJ8-02 ma 645 słów i mieści się w limicie; pilot 3 klatek: 0,177 USD. Kuchnia (UJ8-21): `ref_pochodne/M10_mirrored.png`, odbicie lustrzane `M10_glowny` (`--pochodne`, meta z SHA źródła; DEC w. 1746). Marta: przyjęta klatka sc. 6 `UJ7-05_start_v4.jpg` (DEC w. 1717); dla stojącej Marty (UJ9-04…-07) kadr wideo sc. 2 `MARTA_38_sc2_H_37s.png` oczekuje na plik (kod 2). Telefon wg S3: czarny, słuchawka wzdłuż LEWEGO boku, spiralny przewód (UJ9-07; UJ9-01 po zdjęciu DU-3).

Blokady w kodzie (kod 2): UJ8-03, 8 klatek DU-3, UJ8-23 KONIEC, UJ9-10 (DU-2), 4 klatki „NIE”, UJ9-02/-04/-05 (pytania do właściciela, inwentarz §6), konflikt źródeł UJ8-01 (UJ9-04 ma też konflikt rąk), prompt ponad limit słów, brak pliku referencji, klatka spoza listy `PILOT` oraz bramka ECHO-259 (generacja czeka na komplet referencji; `ECHO_259_KOMPLET_REFERENCJI`). D6 zdjęte dla UJ9-04…-07. `--generuj` tylko z `--pilot`, tylko model 5.5, tylko klatki z listy `PILOT`, limit pilota 0,30 USD i łączny 7 USD; pilot wymaga referencji z odbiorem. Wyniki: `wyniki/pilot_g/<klatka>_5.5_v1.png` (zapis `xb`, SHA i wpis w rejestrze). Nieudane wywołanie: wpis `status: blad`, 0 USD; ponowienie tej klatki i modelu tylko z jawnym `--ponow`, a po wpisie udanym nigdy. Nagłówek stały `Authorization: Bearer proxy-injected`.

Pilot: UJ8-02 START, UJ8-16 START, UJ9-16 START; 3 × 0,059 = 0,177 USD.
