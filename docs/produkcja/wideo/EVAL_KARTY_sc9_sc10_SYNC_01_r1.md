# EVAL KARTY-sc9-sc10-SYNC-01 r1

Evaluator (niezależny), 2026-12-10. Ocena commitu 4371750. Skrypty Operatora nie były uruchamiane. Sprawdzałem własnym skryptem (`python3 -I`).

GOAL (dosłownie): Karty `KARTY_UJEC_P3.md` (sc10) i `KARTY_UJEC_scena8.md` (sc9) wskazują nazwę i sha256 przyjętego audio. Wszystkie okna ust i czasy w karcie sc10 zgadzają się z `OKNA_UST_sc10_v4.md` i osią `E01_SCENA10_dialog_os_v4.json`. Żadne okno nie ma ON HOLD z powodu audio.

## Werdykt: **PASS-WITH-NOTES**

## Kryteria
1. **PRAWDA.** Sprawdziłem 75 okien (150 krańców): A0.5 (25), linie „aktualizacja” w sek. 4 (25) i „Sekunda po sekundzie” (25). Porównanie z OKNA_UST v4 sek. 4 dało 0 różnic powyżej 1 klatki. Okno w scenie w linii „aktualizacja” jest równe tabeli 25/25. OKNA_UST zgadza się z osią (`start_s`, `in_s`, `out_s`) w 25/25. In–out jest równe osi w 45/45. Suma kolumny wynosi 201,167 s, tyle co `dlugosc_s` i ffprobe (201,1667). UJ11-30 ma in–out 0,708–1,875, a UJ11-38 0,708–1,792. Przerwy w parach są zgodne z `przerwy_w_parach` v4.
2. **PRAWDA.** Przed zmianą ON HOLD z powodu audio było w 7 miejscach. Po zmianie w 0. Pozostałe ON HOLD dotyczą tylko gabinetu BV (pkt 9, 19 wierszy briefu, statusy 30/38). Słowo „wstrzymane” stoi tylko w śladach „było”, więc nie ukrywa żadnej aktywnej blokady.
3. **PRAWDA.** sha256 w kartach jest równe `sha256sum`: v4.flac `f32533f1…3ffa`, v4.mp3 `cc8ff4e0…12ac`, sc9 v1.flac `5f29bf7f…ff9f`, sc9 v1.mp3 `4d57cfd4…dec4`. Zgodność wersji: `FC_AUDIO_sc10_v4.md` PRZYJĘTA (sha f32533f1). Wersję sc9 obejmuje `FC_AUDIO_sc9_T7_sc10.md` r3 PASS (57 s cyfrowej ciszy). Ten FC nie zapisał sha, ale według `git log` plik się nie zmienił od 0731b46.
4. **PRAWDA.** Zmienione pliki to 2 karty i 2 raporty, wszystkie z allowlisty. Każda wartość usunięta z diffu występuje w śladzie (92 linie, 0 braków). Nic nie zostało usunięte bez śladu.
5. **PRAWDA.** Macierz: DIFF RAZEM = 0. Skan: polecenie (błąd) 0. Raport ma 388 słów, a GOAL jest podany dosłownie.

## Uwagi (nie blokują)
- **N1 UJ11-21.** Okno zaczyna się w 2,367, a akcja „0–2,5 długa chwila… przełyka” trwa dalej, więc karta jest wewnętrznie sprzeczna o 3 klatki. Ocena ECHO-213 r2 uznała odcinek 2,37–2,50 za wdech. Kryterium 1 wymaga wartości z OKNA_UST, więc to nie jest błąd tematu. Decyzja należy do FC: skrócić akcję do 0–2,35 albo dopisać „wdech, usta mogą się rozchylić”. Podobnie UJ11-13: okno od 0,928 przy akcji 0–1,0 (2 klatki).
- **N2.** Pole `okno_ust_w_klipie_s` w osi v4 różni się od OKNA_UST w 11 ujęciach, maksymalnie o 0,199 s (UJ11-21). Karta słusznie stosuje OKNA_UST. Zdanie raportu „OKNA_UST = oś 25/25” jest prawdziwe tylko dla przeliczenia przez `start_s`/`in_s`.
- **N3.** W A0.2 karty sc10 punkt „BRAK AUDIO… UJ11-09, -10, -30, -38 nie generować przed nowym nagraniem” nie ma znacznika „nieaktualne”. To samo dotyczy „brak audio” w tabeli A0.3. Następny punkt A0.2 je zastępuje, ale przy najbliższej edycji warto dodać ślad.
- **N4 sc9 A0.3 pkt 8.** Ta sekcja jest nadrzędna i nadal ma „UJ13-07, -09 WSTRZYMANE”, przez co w praktyce unieważnia nowy wiersz 39. Leży poza allowlistą. GOAL wymaga dla sc9 tylko audio, więc GOAL nie jest złamany. To osobny temat dla orkiestratora, zgłoszony słusznie.

## Zakres poprawki
Nie jest wymagana. N1 przekazuję FC, a N4 do kolejki.
