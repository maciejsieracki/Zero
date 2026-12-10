# FC ODBIOR-GRAFIK-5 r1 (Final Control, proces AutoBot)

**GOAL (zlecenie):** ustalić, które 5 klatek grafik przyjął, i dla każdej wydać niezależny werdykt PASS/FAIL na bajtach.
**STATUS:** DONE_WITH_NOTES.

## Werdykty

- **UJ8-20 START v3: PRZYJĘTA.** Oba pliki (1920×1080 i natywny 1672×941) obejrzałem sam. Marek patrzy w trzy kartki w lewej ręce, usta zamknięte, krzesełko puste, drzwi w głębi zamknięte, dwie osoby, kuchnia według bloku 19. Lanczos natywnego daje 0 różnic względem HD.
  SHA-256: 7d3b8421760fc8d9f55ac47fd94fe9f62cbc59d77ff794311f14add132904af8 (własne polecenie, zgodne z SHA256SUMS i MANIFEST).
- **UJ9-17 START R4: PRZYJĘTA.** Linia dolnej powieki prawego oka ciągła, bez jasnej plamki (własny zoom i wycinek e2). Wzrok w lewo w górę, usta zamknięte, telefon biurkowy, jedna osoba na pierwszym planie, rozmyte tło. Lanczos: 0 różnic.
  SHA-256: 7858145ebbfb00d3d255741698fcc186aff0c7a01c6a72b73475d4342ba4ada0 (zgodne z pakietem).

## Zgodność EVAL ze zleceniem

1. GOAL w EVAL jest szerszy niż w zleceniu: dodaje „spisać przyjęcia sc. 7–8” i mówi o „bajtach pięciu klatek”, zamiast o ustaleniu piątki. Lista TSV jest dodatkiem poza kryterium.
2. Werdykty opierają się na artefaktach; sumy i obrazy się zgadzają.
3. Nagłówek „3 PASS, 2 FAIL” nie pokazuje „PASS + uwaga” dla UJ8-20 (proces: v2 kontra v3). Rozstrzyga ją DT-UJ8-20-WERSJA.
4. Piątka jest niepewna, a procedura naprawcza kazała ocenić wszystkich kandydatów; alternatywnej piątki EVAL nie ocenił.
5. EVAL ma 485 słów przy limicie 400. To uwaga kosmetyczna, bez wpływu na werdykty.

## Bramka

Wpis jest merytorycznie dopuszczalny, ale bramka go dziś odmówi: STATUS sek. A nie ma wiersza z ID UJ8-20 ani UJ9-17, a (1a) tego wymaga. Potrzebna decyzja orkiestratora (dopisać wiersze albo zmienić regułę). STATUS i bramki nie edytowałem.

## Pola do ODBIORY (nie wpisane)

Role z nazwy pliku (`_start`), zgodnie z DT-BRAMKA-ROLA.
- ('UJ8-20', 'start'): plik=W + 'poprawki_paczka_02/UJ8-20_START_R3/E01_SC07_UJ8-20_start_v3.png', sha i sha256 jak wyżej, zrodlo=A + '2026-12-10_odbior_grafik_5/FC_ODBIOR_GRAFIK_5_r1.md'.
- ('UJ9-17', 'start'): plik=W + 'poprawki_paczka_02/UJ9-17_START_R4/E01_SC08_UJ9-17_start_v4.png', sha i sha256 jak wyżej, zrodlo jak wyżej.
STATUS: wiersz sek. A brak.
