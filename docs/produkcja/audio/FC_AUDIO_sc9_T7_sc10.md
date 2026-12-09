# Final Control: AUDIO-sc9-T7-sc10 (po rundzie 2)

**STATUS:** FAIL. Do poprawy jedna pozycja: para P3-004→005.

**DOMAIN:** audio, dialogi E01.

**TEMAT:** AUDIO-sc9-T7-sc10. Runda 2 z 3, bez resetu (r1 FAIL, r2 PASS-WITH-NOTES).

**GOAL:** dialogi sc. 9, T−7 i 10 (ECHO-221). Odpowiedź ≤ 1 s (ECHO-172/176). Mowa −20,5 ±0,5 LUFS. TP ≤ −1 dBTP bez limitera. JSON zgodny z plikiem. Pliki v1 nietknięte. GOAL jest taki sam w raportach r1 i r2 oraz w ocenach.

**ZMIANY:** tylko ten plik.

**TESTY** (pomiar własny: ebur128, loudnorm, numpy, ramki 10 ms)

1. GOAL i licznik rund: OK.
2. **Ocena r2: FAIL.**
   - Para 004→005 („Tak.” → „Tata dzwonił…”) ma 5,58 s ciszy przy −35 dBFS i 5,44 s przy −45 dBFS.
   - Nie ma decyzji właściciela (DECYZJE.md), a scenariusz (L1507–1511) nie przewiduje akcji ani ciszy.
   - Około 3,5 s to „milczy” w UJ11-10, które jest tylko w karcie Operatora. Nalewanie (ok. 2 s) da się obronić.
   - Ta sama klasa błędu dała FAIL w r1 (006→007 i 010→011). Jest to naruszenie ECHO-172, a nie dramaturgia.
   - Rozbieżności liczb wynikają z progów pomiaru, nie z błędu:
     - 010→011: 0,30 s (JSON), 0,42 s (−35 dBFS), ok. 0,05 s (−45 dBFS);
     - 004→005: 5,55 s, 5,58 s i 5,44 s przy tych samych progach.
   - Pozostałe pary: 0,42–0,75 s. Pauzy ze scenariusza 09→10 i 24→25: po 2,44 s.
3. **Sklejka 010→011 (87,167 s): OK.**
   - Nie ma skoku próbki (≤ 0,0021) ani wzrostu energii powyżej 8 kHz.
   - Nic nie jest ucięte.
   - Stuk niskich częstotliwości w 87,17 s (−37 dBFS RMS) pochodzi z ogona pliku P3-010. Był też w v1.
4. **Poziomy: OK.**
   - Mowa: FLAC −20,03 LUFS, MP3 −20,30 LUFS.
   - TP: −4,0 / −4,3 dBTP. Szczyty kwestii −4,0…−11,9 dBFS, bez sufitu, czyli bez limitera.
   - Poza mową −53,3 dBFS. L=R.
   - Sc. 9 i T−7 to cyfrowe zero (57 s i 38 s).
5. **JSON: OK.** 45 ujęć bez luk, łącznie 204,7917 s. Kwestie leżą w swoich ujęciach, a okna 015 i 022 są puste.
6. **Higiena: OK.** Klucz zapisany jako `proxy-injected`. Nic nie zostało usunięte, a pliki v1 są nietknięte.

**BLOKADY:** Q-05, Q-02, Q-11 bez zmian.

**NASTĘPNY KROK:** runda 3 (ostatnia). Do wyboru:
- (A) właściciel decyduje, że 004→005 zostaje (wpis ECHO);
- (B) Operator skraca UJ11-10 do ok. 0,4 s po mowie. Przerwa wyniesie wtedy ok. 2,5 s z nalewaniem, koszt 0.

**DEPLOY:** nie dotyczy.

**PUSH:** NIE WYKONANO.
