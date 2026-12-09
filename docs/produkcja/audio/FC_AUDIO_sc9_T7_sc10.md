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

## Runda 3 (v3, commit ff31ea8; ocena r3 9cd4ad3/d1087b9)

**STATUS:** PASS.

**DOMAIN:** audio, dialogi E01.

**TEMAT:** AUDIO-sc9-T7-sc10, runda 3 z 3 (r1 FAIL, r2 PASS-WITH-NOTES, FC FAIL, r3 PASS). Licznik nie był resetowany. Commit 1dae8c4 nie należy do tematu.

**GOAL:** ten sam co w rundach 1 i 2. W rundzie 3 raport dodaje tylko listę blokad.

**ZMIANY:** dopisałem tę sekcję. Runda 2 nie została skasowana.

**TESTY** (pomiar własny: ebur128, loudnorm, numpy, ramki 10 ms):

1. **004→005: OK.**
   - Przerwa wynosi 2,41 s przy −35 dBFS i 2,28 s przy −45 dBFS, czyli mieści się w 2,0–2,6 s.
   - UJ11-10 trwa teraz 0,7083–1,8333. Nalewanie w UJ11-11 zostało.
2. **Stuk P3-010: usunięty.**
   - W v2 fragment ok. 84,00 s osi v3 miał −40,1 dBFS (RMS w 10 ms). W v3 ma ok. −92 dBFS.
   - v3 zgadza się z v2 próbka w próbkę do 83,933 s. Mowa P3-010 kończy się w 83,783 s, więc nie jest ucięta.
3. **Różnice v3 względem v2: tylko te dwa miejsca.**
   - v3 jest krótsza o 152 000 próbek (3,1667 s). Usunięty fragment to cyfrowe zero.
   - Po przesunięciu osi różnice leżą tylko w 83,933–84,123 s (ogon P3-010).
   - W JSON zmieniło się tylko `out_s` UJ11-10.
4. **Pary ≤ 1 s: OK.**
   - Pozostałe pary mają 0,67–0,74 s przy −35 dBFS.
   - Przerwanie 010→011: 0,41 s przy −35 dBFS i 0,24 s przy −45 dBFS.
   - Pauzy ze scenariusza: 09→10 trwa 2,44 s, 24→25 trwa 2,43 s.
5. **Poziomy: OK.**
   - Mowa na odcinkach: FLAC −20,03 LUFS, MP3 −20,29 LUFS.
   - TP: −4,0 / −4,3 dBTP. Szczyty kwestii −4,0…−11,9 dBFS, więc nie ma limitera.
   - Poza mową −53,3 dBFS, L=R.
6. **JSON: OK.**
   - Plik trwa 201,625 s, a 45 ujęć styka się bez luk.
   - Kwestie leżą w swoich ujęciach. Okna P3-015 i P3-022 są cyfrowym zerem.
7. **Higiena: OK.**
   - Commity tematu nie kasują żadnej linii ani pliku.
   - Od rundy 2 nikt nie zmieniał v1 ani v2.
   - Klucz w kodzie: `proxy-injected`.

**Najsłabsze ogniwo:** poziom mowy FLAC (−20,03 LUFS) leży tylko 0,03 dB od górnej granicy tolerancji. Przy każdym ponownym renderze trzeba go mierzyć od nowa.

**BLOKADY:** Q-05 (P3-015, P3-022), Q-02, Q-11, bez zmian.

**NASTĘPNY KROK:**
- Aktualizacja karty P3 według ECHO-213 (UJ11-10 kończy się w 1,833 s, montaż 201,625 s).
- Q-05 do decyzji właściciela.

**DEPLOY:** nie dotyczy.

**PUSH:** NIE WYKONANO.
