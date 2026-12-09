# Ocena: AUDIO-sc9-T7-sc10, runda 2 (commit fbe369d)

Rola: niezależny Evaluator. Pomiary własne: ffmpeg ebur128, numpy, próg −35 dBFS, ramki 10 ms.

**Werdykt: PASS-WITH-NOTES.**

1. **Przerwy: OK.** Wszystkie pary pytanie→odpowiedź mają 0,42–0,75 s. Pauzy ze scenariusza zostały zachowane: 09→10 trwa 2,44 s, a 24→25 2,44 s.
2. **010→011: OK.** „Vera —” opada do −45 dBFS w 87,00 s. Cięcie wypada w 87,167 s przy −51 dBFS, a „Nie” zaczyna się w 87,25 s. Nie ma nakładki, ucięcia ani trzasku na sklejce. Słyszalna przerwa wynosi 0,25 s przy −45 dBFS i 0,42 s przy −35 dBFS. Cięcie zgadza się z „przerywa mu” w UJ11-19 i w scenariuszu L1537–1541. Uwaga: raport podaje 0,14 s, a ja tej wartości nie odtworzyłem.
3. **004→005: uwaga.** Zmierzyłem 5,58 s, a raport podaje 5,42 s. To nie jest para pytanie→odpowiedź. Nalewanie w UJ11-11 (0,2–1,8 s) jest akcją z karty. Natomiast „milczy” w UJ11-10 (1,6–5,0 s) nie ma oparcia w scenariuszu, który zapisuje tylko „nie jest przekonana, ale nie drąży”. Dla porównania przerwa przed „(krótka cisza)” w 005→006 trwa 3,4 s. Proponuję, żeby właściciel zdecydował, czy skrócić UJ11-10 do ok. 2,5 s (ECHO-172/176).
4. **Poziomy: OK.** Mowa: FLAC −20,0 LUFS, MP3 −20,2 LUFS. TP: FLAC −4,0 dBTP, MP3 −4,3 dBTP. Sufitu nie ma, bo tylko 4 próbki przekraczają −4,1 dBFS, więc limitera brak.
5. **Mapa JSON: OK.** Plik ma 204,792 s. 45 ujęć styka się bez luk, a in/out mieszczą się w klipach. Każda kwestia leży w swoim klipie, okna się zgadzają, a poza oknami nie ma mowy.
6. **Higiena: OK.** Pliki v1 są nietknięte. W commicie jest 5 nowych plików i dopisek w raporcie. Klucz ma wartość `proxy-injected`.
