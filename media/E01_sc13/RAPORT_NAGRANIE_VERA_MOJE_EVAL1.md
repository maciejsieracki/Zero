# EVAL1: scena 13, nagranie „To było moje.” (Vera, UJ15-12)

Werdykt: **PWN** (do przyjęcia warunkowo, po odsłuchu właściciela).

## Sprawdzone własnym pomiarem
- `E01-P4-001_v2.mp3`: 1,23 s, mono 44,1 kHz; -20,5 LUFS, szczyt -2,0 dBTP (ECHO-199 spełnione). Cisza do 0,20 s, mowa ok. 0,20-1,23 s (≈1,0 s), mieści się w oknie 1,00-2,20 s.
- Głos, ustawienia i kontekst zgodne ze spec `spec_tts_E01_brakujace.json` (ten sam głos co pozostałe kwestie Very P2/P3). Nowy plik `_v2`, stary nienadpisany; `.meta.json` obecny.
- Inwentarze `E01_inwentarz_audio.*` i `E01_czasy_realne.*`: „Moje.” → „To było moje.”, cel 1200 ms; kopie w `_kopie_przed_ECHO359_sc13/`. Montażu brak.
- Macierz: DIFF RAZEM = 0; skan_zestawu exit 0. Raport 206 słów.

## Uwagi
1. Koniec mowy: ostatnie 0,13 s pliku ma jeszcze poziom mowy (RMS ok. -26 dB); surowa próba 3 była ucięta, ratunek to 80 ms wygaszenia. Ryzyko słyszalnie urwanego „moje” (operator to ujawnił).
2. Zużycie 104 kredyty (nagłówki 23+43+38) przekracza „kilkadziesiąt” z decyzji P10, choć nieznacznie.
3. Raport podaje licznik konta 53597 → 53701 jak pomiar, a log kosztów pokazuje licznik „po” = 53597 we wszystkich próbach; 53701 jest wyliczone z nagłówków. Należy to tak opisać.
4. Brak odsłuchu szeptu i dykcji przez człowieka.
5. `E01_ujecia_dopasowane_do_audio.json` nadal wskazuje stary plik `E01-P4-001.mp3` (operator to zgłosił; poza zakresem).

## Rekomendacja
Pokazać właścicielowi `E01-P4-001_v2.mp3` do odsłuchu końcówki. Przy urwanym brzmieniu: jedna dodatkowa próba za zgodą właściciela.
