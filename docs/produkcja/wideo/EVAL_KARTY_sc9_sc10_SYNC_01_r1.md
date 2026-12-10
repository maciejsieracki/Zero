# EVAL KARTY-sc9-sc10-SYNC-01 r1

Evaluator (niezależny), 2026-12-10. Ocena commitu 4371750. Sprawdzałem własnym skryptem (`python3 -I`), bez skryptów Operatora.

GOAL (dosłownie): Karty `KARTY_UJEC_P3.md` (sc10) i `KARTY_UJEC_scena8.md` (sc9) wskazują nazwę i sha256 przyjętego audio. Wszystkie okna ust i czasy w karcie sc10 zgadzają się z `OKNA_UST_sc10_v4.md` i osią `E01_SCENA10_dialog_os_v4.json`. Żadne okno nie ma ON HOLD z powodu audio.

## Werdykt: **PASS-WITH-NOTES**

## Kryteria
1. **PRAWDA.** Sprawdziłem 75 okien (150 krańców) z A0.5, z linii „aktualizacja” i z „Sekunda po sekundzie”. Wynik: 0 różnic powyżej 1 klatki. OKNA_UST zgadza się z osią (`start_s`, `in_s`, `out_s`) w 25/25. In–out zgadza się z osią w 45/45. Suma wynosi 201,167 s, tyle co ffprobe. UJ11-30 ma 0,708–1,875, UJ11-38 ma 0,708–1,792. Przerwy w parach są zgodne z v4.
2. **PRAWDA.** ON HOLD z powodu audio: przed zmianą 7, teraz 0. Pozostałe ON HOLD dotyczą tylko gabinetu BV. Słowo „wstrzymane” stoi wyłącznie w śladach „było”, więc nie ukrywa żadnej blokady.
3. **PRAWDA.** sha256 czterech plików (sc10 v4 flac i mp3, sc9 v1 flac i mp3) jest równe `sha256sum`. Przyjęcie: `FC_AUDIO_sc10_v4.md` PRZYJĘTA (f32533f1). Dla sc9: `FC_AUDIO_sc9_T7_sc10.md` r3 PASS. Ten FC nie zapisał sha, ale plik jest niezmieniony od 0731b46.
4. **PRAWDA.** Zmienione są 2 karty i 2 raporty, wszystkie z allowlisty. Każda usunięta wartość ma ślad (92 linie, 0 braków).
5. **PRAWDA.** DIFF RAZEM = 0. Polecenie (błąd) 0. Raport ma 388 słów, GOAL jest dosłowny.

## Uwagi
- **N1, UJ11-21.** Okno ust zaczyna się w 2,367, a akcja „0–2,5 długa chwila… przełyka” trwa do 2,5. Karta jest więc sprzeczna o 3 klatki. ECHO-213 r2 uznał odcinek 2,37–2,50 za wdech. Kryterium 1 wymaga wartości z OKNA_UST, więc tematu to nie oblewa. Decyzja dla FC: albo akcja 0–2,35, albo dopisek o wdechu. Podobnie UJ11-13: okno od 0,928 przy akcji 0–1,0.
- **N2.** Pole `okno_ust_w_klipie_s` w osi różni się od OKNA_UST w 11 ujęciach, najwięcej o 0,199 s. Karta słusznie stosuje OKNA_UST.
- **N3.** Punkt A0.2 karty sc10 „BRAK AUDIO… nie generować” i „brak audio” w A0.3 nie mają znacznika „nieaktualne”. Następny punkt je zastępuje. Warto dodać ślad.
- **N4.** sc9 A0.3 pkt 8 jest nadrzędny i nadal ma „UJ13-07, -09 WSTRZYMANE”, więc unieważnia wiersz 39. Leży poza allowlistą, a GOAL dla sc9 dotyczy tylko audio. To osobny temat.

## Zakres poprawki
Nie jest wymagana. N1 trafia do FC, N4 do kolejki.
