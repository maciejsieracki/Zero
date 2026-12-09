# Final Control: AUDIO-sc9-T7-sc10 (po rundzie 2)

**STATUS:** FAIL. Jedna pozycja do poprawy: para P3-004→P3-005.

**DOMAIN:** audio, dialogi E01.

**TEMAT:** AUDIO-sc9-T7-sc10. Licznik rund: 2 z 3 (r1 FAIL, r2 PASS-WITH-NOTES), bez resetu.

**GOAL:** dialogi sc. 9, T−7 i 10 (ECHO-221). Odpowiedź w wymianie pada ≤ 1 s (ECHO-172/176). Mowa −20,5 ±0,5 LUFS stereo (ECHO-199). TP ≤ −1 dBTP bez limitera. Mapa JSON zgodna z plikiem. Pliki v1 bez zmian. GOAL jest taki sam w raporcie r1, w raporcie r2 i w obu ocenach.

**ZMIANY:** dodałem tylko ten plik.

**TESTY** (wszystko zmierzyłem sam: ebur128/loudnorm, numpy, ramki 10 ms):
1. GOAL i licznik rund: OK.
2. **Ocena r2: FAIL.**
   - Liczby w ocenie da się odtworzyć z pomiaru.
   - Para 004→005 („Tak.” → „Tata dzwonił…”) ma 5,58 s przerwy przy −35 dBFS i 5,44 s przy −45 dBFS.
   - W DECYZJE.md nie ma decyzji właściciela dla tej pary.
   - Scenariusz (L1507–1511) nie przewiduje tu akcji ani ciszy. „Nie jest przekonana” to tylko wskazówka gry.
   - Około 3,5 s tej przerwy to „milczy” w UJ11-10 (1,6–5,0). Ten zapis jest tylko w karcie, którą napisał Operator.
   - Nalewanie w UJ11-11 (ok. 2 s) to akcja z karty i daje się obronić.
   - Taka sama klasa przerwy (brak akcji w scenariuszu) dała FAIL w r1 dla par 006→007 i 010→011. W r2 Evaluator zapisał ją tylko jako uwagę. To narusza ECHO-172, a nie jest dramaturgią właściciela.
   - Rozbieżności między raportem a oceną wynikają z różnych progów pomiaru, nie z błędów:
     - 010→011: 0,30 s w JSON (nominalnie), 0,42 s przy −35 dBFS, ok. 0,05 s przy −45 dBFS (z ogonem pliku P3-010);
     - 004→005: 5,55 s w JSON, 5,44 s przy −45 dBFS, 5,58 s przy −35 dBFS.
   - Pozostałe pary mają 0,42–0,75 s.
   - Pauzy ze scenariusza: 09→10 trwa 2,44 s, 24→25 trwa 2,44 s.
3. **Sklejka 010→011: OK.**
   - Na cięciu (87,167 s) nie ma skoku próbki: różnica wynosi ≤ 0,0021 przy medianie 0,0007.
   - Energia powyżej 8 kHz jest płaska (−19…−22 dB), więc nie ma trzasku.
   - Mowa nie jest ucięta, bo kwestie są sumowane w całości.
   - Krótki stuk niskich częstotliwości w 87,166–87,176 s (−37 dBFS RMS na 20 ms) pochodzi z ogona pliku P3-010 (w v1 był w 90,50 s). Do odsłuchu, nie jest to błąd.
4. **Poziomy: OK.**
   - Mowa na odcinkach: FLAC −20,03 LUFS, MP3 −20,30 LUFS.
   - TP: FLAC −4,0 dBTP, MP3 −4,3 dBTP.
   - Szczyty kwestii: −4,0…−11,9 dBFS. Tylko jeden szczyt jest przy maksimum, więc nie ma sufitu ani limitera.
   - Poza mową: −53,3 dBFS. Kanały L i R są identyczne.
   - Sc. 9 (57 s) i T−7 (38 s) to cyfrowe zero.
5. **Mapa JSON: OK.** 45 ujęć styka się bez luk i daje 204,7917 s. Każda kwestia leży w swoim ujęciu, a okna P3-015 i P3-022 są puste.
6. **Higiena: OK.**
   - Klucz w kodzie jest zapisany jako `proxy-injected`.
   - W commitach tematu nie ma usuniętych plików ani skasowanych linii raportu.
   - Pliki v1 są nietknięte.

**BLOKADY:** Q-05 (P3-015, P3-022), Q-02, Q-11 bez zmian.

**NASTĘPNY KROK:** runda 3 (ostatnia). Są dwie drogi:
- (A) Właściciel decyduje, czy 004→005 zostaje jako dramaturgia (wpis ECHO).
- (B) Operator przycina UJ11-10 do ok. 0,4 s po mowie. Przerwa wyniesie wtedy ok. 2,4–2,5 s z nalewaniem, przy koszcie 0.

**DEPLOY:** nie dotyczy.

**PUSH:** NIE WYKONANO (tylko ten plik, commit na gałęzi tematu).
