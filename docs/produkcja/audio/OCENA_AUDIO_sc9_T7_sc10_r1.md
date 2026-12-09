# Ocena: AUDIO-sc9-T7-sc10, runda 1 (commit 0731b46)

Rola: niezależny Evaluator. Data: 2026-12-09. Zakres według ECHO-221: tylko dialogi. Pomiary wykonałem własnym kodem
(ffmpeg ebur128, numpy, próg −35 dBFS, ramki 10 ms) i jednym wywołaniem STT ElevenLabs.

**Werdykt: FAIL.** Jedna przyczyna, łatwa do poprawienia.

## Wyniki

1. **Inwentarz: OK.** Scenariusz L1414–1461 i obie karty potwierdzają, że sc. 9 i T−7 nie mają kwestii. KP1 (Q-02) i T04-V
   to tylko opcje. Prezenterki nie ma, a studio na ekranach jest puste. Pliki ciszy mają długości z kart (57,000 s i
   38,000 s) i są cyfrowym zerem. Sc. 10 ma 25 kwestii, a lista Operatora zgadza się ze scenariuszem 1:1.
2. **P3-012_v4: OK.** STT zwraca „Nie wiem.” (słowa 0,36–0,82 s). Mowa trwa ok. 0,60 s, a po wycięciu w 1,20 s ogon ma
   −59…−60 dBFS. Długość 0,60 s zamiast 0,8 s jest naturalna dla dwóch słów. Okno 2,50–3,10 trzeba wpisać do A0.3 karty P3.
   Plik `_v2` nie jest kopią oryginału (inne md5).
3. **Poziomy: OK.** Mowa wychodzi na −20,3 LUFS (FLAC) i −20,5 LUFS (MP3). TP wynosi −4,0 dBTP. Szczyty kwestii mieszczą
   się w przedziale −4,0…−11,9 dBTP, crest 8,8–19,6 dB i nie ma sztywnego sufitu, więc nie widać limitera. Poza mową poziom
   jest ≤ −53,6 dBFS. Kanały L i R są identyczne.
4. **Przycięcia: zgodne z kartą.** 18 przyciętych klipów to dokładnie 11 par z A0.3, a sek. 4 mówi: „zapas wycinany w
   montażu”. Klipy generujemy dalej w długościach z sek. 6, więc koszt się nie zmienia (255 s, ok. 17,21 USD).
   Montaż trwa 212,1 s, a ta długość nie jest jeszcze wpisana w karcie ani w analizie.
   Pauzy 09→10 (2,42 s) i 24→25 (2,32 s) są zachowane.
   **Błąd ECHO-172:** A0.3 pomija dwie pary bez akcji w scenariuszu:
   - P3-006→007 („Idź…” → „Mamo.”): 3,99 s;
   - P3-010→011 („Vera --” → „Nie chcę…”): 4,07 s. Karta mówi tu „przerywa mu”, a mimo to przerwa trwa 4 s.

   Poprawka:
   - UJ11-12: koniec 3,37;
   - UJ11-13: początek 0,708;
   - UJ11-18: koniec 4,10;
   - UJ11-19: początek 0,708.

   To samo trzeba dopisać do A0.3. Po poprawce montaż skróci się o ok. 6,6 s.
   Uwaga: P3-003 zaczyna się ok. 60 ms przed oknem karty (1,93 zamiast 1,99), więc okna trzeba zaktualizować zgodnie
   z ECHO-213.
   Opcja, którą rozstrzyga właściciel: krótsze generowanie przyciętych klipów oszczędziłoby ok. 17 s, czyli ok. 1,15 USD.
5. **Okna P3-015 i P3-022: OK.** Są puste, zgodnie z blokadą Q-05.
6. **Higiena: OK.** Klucz jest zapisany jako `proxy-injected`. Commit niczego nie nadpisuje (16 nowych plików), a każdy
   plik ma poniżej 6 MB.
