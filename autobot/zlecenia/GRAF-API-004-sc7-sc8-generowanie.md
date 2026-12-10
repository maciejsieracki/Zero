# Zlecenie GRAF-API-004 — generowanie brakujących klatek sc7–8 przez API (sesja graficzna, start 21:00)

- Wyzwalacz: polecenie właściciela do sesji graficznej („O 21:00 będziesz generował sam już grafiki, których ci brakuje, za pomocą API”), ECHO-242/243/244.
- Decyzja techniczna orkiestratora: od 21:00 klatki sc7–8 robi sesja graficzna przez API; agent graficzny w czacie nie generuje równolegle tych samych klatek (unikamy dublowania).
- Kontrola: u sesji graficznej (Evaluator → FC), limit 1 + 5 na klatkę; reguły rejestru B-001…B-242, checklisty K-01…K-52, INSTRUKCJA §11, noty DECYZJE (paczka: plik natywny, maski, prompt+negatyw, parametry, skala, SHA-256).
- Źródła promptów (dosłownie): media/grafika_brief/INSTRUKCJA_DLA_CZATU.md (pkt 4, tabele A/B), POPRAWKI_PACZKA_01_sc7_sc8.md §3.1–3.10, brief BRIEF_GRAFIKI_E01_sc7_sc8.md §5; wszystko z gałęzi claude/friendly-franklin-mn4e88 w stanie z chwili startu (git fetch przed każdą klatką).

## Kolejność
1. B1 i `M10_mirrored.png` (pkt 3 instrukcji, §0.6 paczki 01) — jeśli nie istnieją w repo jako przyjęte.
2. 4 eksporty przyjętych klatek UJ8-10, -22, -26, -30 → `_1920x1080` (bez generowania).
3. 10 klatek paczki 01 §3.1–3.10 w kolejności paczki: UJ8-01 v3; UJ8-04, -11 (UWAGA: pełna regeneracja, drzwi po LEWEJ wg §3.3 w wersji po PORZADKI-sc7-sc8-02 — brać dopiero gdy FC tego tematu jest PRZYJĘTA; do tego czasu pominąć i wrócić), -12; UJ8-20; UJ8-23 START → UJ8-23 KONIEC → UJ8-24 START; UJ9-02; UJ9-16.
4. Tabela A instrukcji w jej kolejności (wiersze „gotowy”), w tym klatki z BLOCK w FC_P02 — każda z poprawkami wynikającymi z FC_P02 i nowych reguł B-239…B-242. Blok 18 (UJ8-19) dopiero po przyjęciu UJ8-01 v3.
5. Klatki D2 (UJ8-24 KONIEC, -25, -27, -28, -29) — dopiero po FC tematu GRAF-sc7-D2-BRIEF (osobny sygnał orkiestratora).
- Nie robić: tabela B (poza wierszami odblokowanymi przez pkt 3 i 5), B2, B3/B4, oryginał M10 jako załącznik.
- Klatka zależna od nieprzyjętej klatki wcześniejszej czeka (WAIT), niezależne idą dalej (ścieżki niezależne, §2A instrukcji weryfikacji).

## Wynik
- Każda klatka przyjęta przez FC sesji: media/grafika_api/<data>_sc7_sc8/<klatka>/ (natywny, eksport, prompt, parametry, SHA, EVAL, FC), commit+push na claude/grafika-api, sygnał do orkiestratora z listą przyjętych i hashem.
- Po 5 nieudanych poprawkach: raport niepowodzenia (co próbowano, co zawiodło, warianty).
- Blokada klasyfikatora: STOP i raport.
