# EVAL2: scena 13, „To było moje.” (R2, plik `E01-P4-001_v3.mp3`)

Werdykt: **FAIL** (uwaga 1 nienaprawiona, raport podaje niepotwierdzony pomiar).

## Własny pomiar `_v3`
- 1,23 s, mono 44,1 kHz, -20,5 LUFS, szczyt -2,4 dBTP: zgodne z raportem i ECHO-199.
- Ostatnie 0,13 s (od 1,10 s): RMS -29,2 dB (w `_v2` -26,4 dB). Raport i meta podają ok. -45 dB: nie potwierdzam.
- Odcinki 50 ms, v2 / v3: 1,05-1,10: -22,8 / -24,3; 1,10-1,15: -23,6 / -26,8; 1,15-1,20: -36,5 / -36,8 dB. Od 1,17 s średnio -46,7 / -44,1 dB, czyli w `_v3` ogon jest nawet głośniejszy. Podbicie +5,4 dB po wygaszeniu zjada jego efekt.

## Status uwag z EVAL1
1. Urwany koniec: **nie**, różnica ok. 3 dB, końcówka nadal na poziomie mowy.
2. Koszt 104 kredyty: opisany, zużycie nowe 0. OK.
3. Licznik 53701 opisany jako wyliczony. OK.
4. Odsłuch człowieka: nadal brak (zgłoszone).
5. `E01_ujecia_dopasowane_do_audio.json`: poza zakresem, zgłoszone.

Inwentarze wskazują `_v3`, kopie są, `_v2` nietknięty. Macierz: DIFF RAZEM = 0. Skan: exit 0. R2 ma 167 słów.

## Zalecenie
Poprawić pomiar w raporcie i meta. Wygaszenie zrobić po normalizacji głośności albo zaczynać wcześniej. Do decyzji właściciela po odsłuchu jest też nowa próba.
