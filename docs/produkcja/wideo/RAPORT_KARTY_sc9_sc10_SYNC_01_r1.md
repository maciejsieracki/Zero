# RAPORT KARTY-sc9-sc10-SYNC-01 r1

STATUS: DONE (do oceny Evaluatora)
DOMAIN: produkcja E01, wideo (karty ujęć sc. 9 i sc. 10)
TEMAT: KARTY-sc9-sc10-SYNC-01, runda 1 (zlecenie `autobot/zlecenia/KARTY-sc9-sc10-SYNC-01.md`, BG-02)

GOAL (dosłownie): Karty `KARTY_UJEC_P3.md` (sc10) i `KARTY_UJEC_scena8.md` (sc9) wskazują nazwę i sha256 przyjętego audio. Wszystkie okna ust i czasy w karcie sc10 zgadzają się z `OKNA_UST_sc10_v4.md` i osią `E01_SCENA10_dialog_os_v4.json`. Żadne okno nie ma ON HOLD z powodu audio.

## ZMIANY (tylko allowlista)
1. `KARTY_UJEC_P3.md`:
   - A0.6: nagłówek audio v3 → `E01_SCENA10_dialog_v4.flac` z sha256 (i MP3).
   - Nowy pkt 9a: UJ11-30 i -38 bez wstrzymania z powodu audio.
   - A0.2, A0.3: wstrzymanie z powodu audio usunięte (ślad).
   - A0.4: dopisane przerwy w parach z osi v4.
   - A0.5: 25 okien = OKNA_UST v4 (3 miejsca po przecinku); in–out UJ11-30 1,875 i UJ11-38 1,792; montaż 201,167 s.
   - Sek. 4: zakresy „mówi”, linia „aktualizacja” na ujęcie, statusy 30/38 tylko BV. Sek. 6: długość.
   - UJ11-08a/08b: odsyłacz P3-D11 (U1 z `FC_PRZYGOTOWANIE_sc10_P3.md`).
   - Każda zmiana ma ślad „było …”; czasy akcji bez zmian.
2. `KARTY_UJEC_scena8.md`:
   - Nagłówek audio: `E01_SCENA09_dialog_v1.flac` + sha256 (57,000 s, cisza; FC_AUDIO_sc9_T7_sc10 r3 PASS; klucz `sc9` osi v4).
   - Wiersz 39 według ECHO-230.
3. Ten raport i `_r1_tabela.md`.

## TESTY (PRAWDA/FAŁSZ)
1. Skrypt sprawdził 75 wartości okien (A0.5, sek. 4 „aktualizacja”, sek. 4 „Sekunda”) wobec OKNA_UST v4. Wynik: 0 różnic > 1 klatki. OKNA_UST zgadza się z osią v4 (25/25). Przed zmianą różnica > 1 klatki była w 5 ujęciach: 13, 21, 30, 34, 38. PRAWDA.
2. Wiersze z „ON HOLD” i powodem audio: 0. ON HOLD z powodu BV zostaje. PRAWDA.
3. sha256 w kartach jest równe `sha256sum`: v4.flac `f32533f1…3ffa`, sc9 v1.flac `5f29bf7f…ff9f`. PRAWDA.
4. Diff obejmuje tylko 2 karty i raporty. Każda zmiana ma ślad. Ślady oddają dawne „ON HOLD” słowem „wstrzymane”. PRAWDA.
5. Macierz DIFF RAZEM = 0, skan polecenie (błąd) 0. PRAWDA.

## Najsłabsze ogniwo
UJ11-21: start 2,50 → 2,367 (sygnał −40 dB). Ocena ECHO-213 r2 uznała 2,37–2,50 za wdech. Okno nachodzi o 3 klatki na „0–2,5 długa chwila”. Czasy akcji nie są zmienione. Przy montażu trzeba sprawdzić ruch ust.

## BLOKADY / poza zakresem
- `KARTY_UJEC_scena8.md` A0.3 pkt 8 (nadrzędny wobec A0.2) nadal ma „D-S9-1 … UJ13-07, UJ13-09 WSTRZYMANE”. To przeczy ECHO-230. Poza allowlistą, potrzebny osobny temat.
- Gabinet (BV1–BV4) i Q47–Q85 bez zmian.

## NASTĘPNY KROK
Ocena Evaluatora, potem FC (z oceną A0.6).

DEPLOY: nie dotyczy
PUSH: zob. commit
