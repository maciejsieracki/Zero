# Ocena klatek sc. 7, paczka 01, węzeł P01-c, runda 1 (niezależny Evaluator)

- **Etap:** INDEPENDENT; raporty i manifest czytane po werdyktach.
- **Materiał:** `paczka_01_21_do_weryfikacji/`. SHA-256 czterech PNG zgodne z `SHA256SUMS.txt`. 1672×941, 16:9 bez pasów; eksport 1920×1080 otwarty.
- **Wzorce:** instrukcja V-01…V-65; karta P2 (sek. 1, 3, 4, A0.4); brief (bloki 24, 25, 28, 29, §3, §4.2, D2, D5); rejestr B-030, B-227…B-237; M10 w lustrze; `VERA_P2_35_glowny`, `_3_4_prawo`, `DABROWSKI_P2_41_glowny`. Brak B2 w repo, więc kotwice KA/KC sprawdzono wobec M10 i UJ8-22/23/24.

## Wynik

| Klatka | Werdykt |
|---|---|
| UJ8-25 START | **BLOCK** (HELD D2 + F1) |
| UJ8-26 START | **CLEAR** (klatka statyczna) |
| UJ8-29 START | **BLOCK** (HELD D2 + F1) |
| UJ8-30 START | **CLEAR** (klatka statyczna) |

## UJ8-25 (KC) — BLOCK
- **V-53 (C):** blok 24 ma status WSTRZYMANE (D2). ECHO-215 i ECHO-216 nie zdejmują tej blokady. Wygląd Agi jest tylko roboczy.
- **F1 V-18/V-51:** pole „Emocja” wymaga: „Aga: przejęcie, oczy szeroko”, a prompt: „eyes wide, eyebrows raised”. Na `25_aga_face` (x≈1120–1380, y≈320–560) Aga ma spokojny uśmiech, oczy w normalnym rozmiarze i brwi w spoczynku.
- TRUE: łyżka w prawej dłoni nad garnkiem (`25_v_hand`, 5 palców); Vera jak referencja (`25_v_face`); dłonie Agi (`25_aga_hands`); usta zamknięte; 2 osoby; drzwi korytarzyka zamknięte (`25_door`).
- **Poprawka (dopiero po decyzji D2 i z zatwierdzoną referencją Agi):** zmień tylko twarz Agi: oczy szeroko otwarte, brwi uniesione, lekki zadyszany wdech, usta zamknięte. Reszta bez zmian.

## UJ8-26 (KC) — CLEAR
Sprawdzono:
- V-09: 1 osoba;
- V-11…V-14 (`26_face` wobec `_glowny` i `_3_4_prawo`): jasnoniebieskoszare oczy, cienkie brwi, prosty nos, wiek ok. 35, jasne blond włosy luźno upięte z pasmami, granatowa bluzka z okrągłym dekoltem;
- V-16/V-22 (`26_hand`): prawa dłoń, 5 palców, łyżka uniesiona jak w końcówce UJ8-25;
- V-17: usta zamknięte, półuśmiech (okno 1,31–3,54 s zaczyna się po klatce START);
- V-20: wzrok w prawo i w dół;
- V-49/V-50: zbliżenie KC z rozmytą lodówką i półką; plan inny niż w UJ8-25;
- V-44/V-46: brak tekstu, brak ukłonu.

Ciągłość z UJ8-25: WAIT (poprzednik wstrzymany).

## UJ8-29 (KA) — BLOCK
- **V-53 (C):** blok 28 ma status WSTRZYMANE (D2).
- **F1 V-25 (C), B-030:** karta (sek. 3, kolumna UJ8-29–30) wymaga: „Kartki Marka: na stole”. Na `29_table` i `29_chairs` (stół x≈1015–1340, y≈550–630) leży tylko gruby wydruk. Brak 3 kartek. Zniknęły też talerz na podkładce i kubek ze sztućcami, które są w UJ8-23 KONIEC i UJ8-24 (x≈1100–1310, y≈530–615).
- TRUE: Aga na lewym przedramieniu Marka, prawa dłoń na plecach (`29_marek_aga`, 5 palców); łyżka w prawej dłoni Very (`29_vera`); śmiech Agi to wyjątek; 3 osoby; krzesełko puste; drzwi zamknięte.
- **Poprawka (po D2):** na stole dodaj dokładnie 3 luźne puste kartki, talerz na podkładce i kubek tak jak w UJ8-24. Wydruk zostaw na brzegu stołu od strony przejścia. Reszta bez zmian.
- Uwaga: przy przejściu brakuje włącznika światła, który jest w UJ8-24 (x≈755, y≈398) i w M10.

## UJ8-30 (KC) — CLEAR
Sprawdzono:
- V-09: 1 osoba;
- V-11…V-14 (`30_face`): twarz, włosy i strój zgodne z referencją;
- V-16/V-22 (`30_hand`): prawa dłoń, 5 palców, łyżka opuszczona przy biodrze;
- V-17: usta zamknięte;
- V-20: wzrok w prawo, gdzie stoją Marek i Aga z UJ8-29;
- V-23: 1 garnek, czajnik, pokrywka na blacie, puste krzesełko (`30_hchair`);
- V-35/V-41: kolejność lodówka–makatka–obraz–krzesełko jak w UJ8-25 i KA;
- V-49/V-50: plan średni, szerszy niż UJ8-26.

Ciągłość z UJ8-29: WAIT (poprzednik wstrzymany).

Uwagi niebokujące:
- Tabliczki lodówki (`30_labels`, x≈900–1130, y≈318): nieczytelne kreski, jak w UJ8-22; przy poprawkach wygładzić.
- Pokrywka przy lodówce (jak UJ8-22), w UJ8-25 przy pojemniku.

## Krok 8
Raporty nie wskazują F1 w UJ8-25 i UJ8-29; „zero poza maską” nie dowodzi treści (V-62). Licznik: przebieg 1 z 5 (ECHO-219).
