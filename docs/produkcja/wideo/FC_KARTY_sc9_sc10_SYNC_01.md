# FC KARTY-sc9-sc10-SYNC-01 (runda 1)

Final Control, 2026-12-10. Ocena wytworu: `KARTY_UJEC_P3.md` (sc10) i `KARTY_UJEC_scena8.md` (sc9) po 4371750 (bez zmian do HEAD). Raport i EVAL 4cd6bbd (PASS-WITH-NOTES) tylko jako źródła.

## Werdykt: **PRZYJĘTA**

## AutoBot FC 1–7
1. **Zlecenie przed startem:** a0ecf59 jest przodkiem 4371750; plik zlecenia ma jeden commit. PRAWDA.
2. **GOAL bez zmian:** w raporcie i EVAL dosłownie jak w zleceniu. PRAWDA.
3. **ID jednolite:** KARTY-sc9-sc10-SYNC-01 w zleceniu, kartach, raporcie, EVAL i rejestrze. PRAWDA.
4. **EVAL na artefaktach, moja próbka (`python3 -I`, własny skrypt):**
   - 25/25 okien sc10 (A0.5 i linie „aktualizacja” sek. 4) równe sek. 4 `OKNA_UST_sc10_v4.md`, różnica 0.
   - Montaż in–out 45/45 równy `ujecia` w `E01_SCENA10_dialog_os_v4.json`; suma 201,17 = `dlugosc_s` 201,1667.
   - sha256 w nagłówkach równe `sha256sum`: sc10 v4 flac `f32533f1…3ffa`, mp3 `cc8ff4e0…12ac`; sc9 v1 flac `5f29bf7f…ff9f`, mp3 `4d57cfd4…cec4`.
   - PRAWDA.
5. **PwN a GOAL, rozstrzygnięcie:**
   - **(a) UJ11-21 i UJ11-13: kosmetyka, nie łamie GOAL.** Sprawdziłem wszystkie linie „Sekunda po sekundzie”. Akcja nachodzi na okno tylko w dwóch ujęciach: UJ11-21 o 3,2 kl. (0–2,5 przy oknie 2,367) i UJ11-13 o 1,7 kl. (0–1,0 przy oknie 0,928). GOAL i kryterium 1 dotyczą okien ust i czasów z audio, a te są równe v4. Granica 2,5 to czas inscenizacji: okno przesunięto do akcji, nie odwrotnie. Odcinek 2,37–2,50 ECHO-213 r2 uznało za wdech. Która to wartość, rozstrzyga pomiar v4, nie synchronizacja karty. Warunek: przed złożeniem polecenia UJ11-21 (BG-08) dopisać „wdech od 2,37” albo zakończyć akcję na 2,35.
   - **(b) A0.2 „BRAK AUDIO… nie generować”: to nie jest aktywna blokada.** Warunek „przed nowym nagraniem” jest spełniony. W tej samej sekcji, kilka linii niżej, stoi (z śladem): nagrane v2/ECHO-231, okna w A0.5. Nadrzędna A0.6 pkt 9a mówi wprost: „z powodu audio żadne ujęcie nie jest wstrzymane”. Brak znacznika „nieaktualne” to wada czytelności, nie wstrzymanie.
   - **(c) sc9 A0.3 pkt 8 (UJ13-07/09 WSTRZYMANE) a w.39:** sprzeczność jest prawdziwa. Punkt leży poza allowlistą, a GOAL dla sc9 dotyczy tylko audio. Kolejka KARTY-sc9-A03 istnieje (`autobot/REJESTR_TEMATOW.md` w.167). Do tego czasu w.39 nie odblokowuje UJ13-07/09.
6. **Licznik rund:** 1, bez noty orkiestratora. PRAWDA.
7. **Bramki:** `macierz_zaleznosci.py check`: DIFF RAZEM = 0; `skan_zestawu.py`: polecenie (błąd) 0. Rejestr w.164: „→ EVAL”. Wpis o zamknięciu robi orkiestrator, a ten commit tego nie dotyka.

## Najsłabszy element
UJ11-21 w KARTY_UJEC_P3.md: „0–2,5 długa chwila… przełyka” przy oknie 2,367–3,299. To wewnętrzna sprzeczność o 3 klatki, a generator czyta ją jako „przełyka” w trakcie otwarcia ust. Nie blokuje przyjęcia. Musi jednak zostać zamknięta przed poleceniem wideo UJ11-21. Ten sam zabieg (dopisek o wdechu albo koniec akcji 0,9) dotyczy UJ11-13. Przy tej samej okazji A0.2 pkt „BRAK AUDIO” dostaje znacznik „nieaktualne (KARTY-sc9-sc10-SYNC-01)”.
