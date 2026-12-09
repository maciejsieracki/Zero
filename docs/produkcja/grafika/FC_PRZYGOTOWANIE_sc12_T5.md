# FC PRZYGOTOWANIE-sc12-T5 (Final Control, AutoBot)

Stan: ccf2c2c (wytwór a93da52 → 7aa4de2 → 5627bf1; oceny r1 FAIL, r2 PWN, r3 PWN). **Werdykt FC: PASS.**

## 1. GOAL i ID
Przez 3 rundy temat i GOAL są te same. Licznik idzie r1 → r2 → r3 („3/3”) i nie był resetowany. Diffy r2 i r3 obejmują tylko pliki z allowlisty. Fabuła i dialog są bez zmian.

## 2. Weryfikacja własna
- **Blok 20.** W `KAROLINA_19_profil_lewo.jpg` twarz jest zwrócona w lewo kadru, a widać lewe ucho. Kamera stoi z jej lewej, telefon jest w LEWEJ dłoni przy lewym uchu. Zgadza się. „right hand” występuje tylko w negatywie.
- **UJ14-02 1,50–6,95.** silencedetect −35 dB na W05-001_v2: pierwsza pauza 5,27–5,80. Przy −40 dB jest ogon 5,45–5,58. Karta przyjmuje 5,50, a z silencedetect wychodzi 7,03 zamiast 6,95. To ta sama rozbieżność metod (≤0,08 s), która jest w N8. Cięcie 5,50–5,80 jest poprawne.
- Plików wyniku jest 17 `_DOMYSLNY` + 3 bez dopisku + 3 bazowe, razem 23. 5 sprawdzonych raw URL zwraca 200.

## 3. N8 r3
PWN nie ukrywa uwag o GOAL. N8 dotyczy różnicy ≤0,08 s (2 klatki), a ponowny pomiar ze stemu przewiduje ECHO-213. **S09-009 („Jedz.”):** cisza 0,78–0,85, potem impuls 0,855–0,88 (RMS −36 dBFS) z dużym udziałem wysokich częstotliwości. Pasuje to do zwarcia i wybuchu afrykaty /t͡s/ na końcu słowa, a nie do trzasku. Okno 0,16–0,88 jest poprawne, a teza z r3 „okno za długie” jest błędna. To nie wada nagrania i nie trzeba go zwracać do audio. Wystarczy odsłuch przy montażu stemu.

## 4. Instrukcja z perspektywy czatu
Jest samowystarczalna: pobieranie przez raw, kolejność STYL → brief → B1 → 1–14 → BT1/BT2 → 15–20. Ma macierz „5 bez dopisku + 18 `_DOMYSLNY`”, nazwy plików, folder `E01_sc12_T5/`, odesłania do weryfikacji i REJESTR, ECHO-219 i opis tego, czego nie robić.

## 5. Decyzje
S12-D1/D2, D-T7-7 i T5-D3/D4/D5 mają warianty, wariant domyślny i bloki, które trzeba przerobić. Koszt wariantu B T5-D5 to −0,54 USD. Uwaga: identyfikator RZ-06 w kartach jest lokalny. Warianty A/B/C są w `docs/produkcja/ujecia/UJ14_wstawka_t5.md` jako Q-06, a domyślny jest A, czyli kanon SCEN. Orkiestrator powinien zadać pytanie jako Q-06 przy scenie 14. Sprawa nie blokuje klatek.
