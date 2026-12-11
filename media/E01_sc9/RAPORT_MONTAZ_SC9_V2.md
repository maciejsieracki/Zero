# RAPORT MONTAZ SC9 V2 (Operator, 0 USD)

Film NIEZATWIERDZONY (ECHO-314): wymaga Evaluatora i FC. v1 i v1b nietkniete.

## Pliki
- `montaz/E01_SCENA09_v2_z_dzwiekiem.mp4` (6,3 MB, 57,000 s, 1368 kl., 854x480, 24 kl./s); podglad `media/E01_ADAM_do_testow/E01_SCENA09_ADAM_podglad_v2.mp4` (kopia, 6,3 MB).
- Mapowanie `montaz/mapowanie_klipow_sc9_r2.json` (UJ13-06 -> `UJ13-06_r2.mp4`), obraz przez `zloz_sc9.sh` (MAPOWANIE=r2), miks `montaz/zloz_dzwiek_sc9_v2.py`, pomiary `montaz/pomiar_sc9_v2.json`, `montaz/E01_SCENA09_dzwiek_v2.json`.

## UJ13-06_r2 (klatki 0-3 s)
Jeden telefon, drugiego na biurku nie ma (OK). Uwaga dla Evaluatora: od ok. 2,5 s uniesiony telefon pokazuje kamerze podswietlony EKRAN (ok. 2,9 s wyrazny jasny prostokat), a karta mowi o tyle telefonu, ekran niewidoczny. Nie oceniam jako PASS: decyzja Evaluatora/FC. Reszta klatek v2 jak v1 (rozne tylko klatki 24-27 s oraz drobne roznice kodowania od ok. 22,75 s).

## Dzwiek
- Efekty (nowe): klik 1,5 s (szczyt -24 dBFS), oddech 12,5 s, telefon 24,8 s (-16), wdech 31,3 s (-26); poczatki dzwieku wyrownane do czasu zdarzenia (detekcja zbocza). Oddech: zrodlo -50 LUFS (szczyt -38,7) podniesiony do szczytu -23 dBFS, ok. -34 LUFS, ok. 6 dB pod tlem; RMS okna rosnie o 0,7 dB, czyli ledwo slyszalny, bez wyskoku. Wdech -26 dBFS (RMS +0,7 dB). Stuk telefonu 40,45 s: bez zmian (zamiennik z S5), lepszego w repo nie ma.
- Tlo: gain +26,5 dB (v1b +25,5), aby wejsc w zakres. Petla 23,6 s (12 s tam i z powrotem): na laczeniach skok probek 0,00056 przy mediane 0,00023 i maksimum calosci 0,0014 (brak klikniec), crossfade zbedny.
- Calosc -28,3 LUFS (cel -29...-26), TP -12,2 dBFS (limit -1), cisza < -60 dB: 0 odcinkow. Okna: tlo -28,4, cisza pokoju -30,4, miasto UJ13-11 ok. -24,4.
- Bez muzyki, bez mowy.

## Pomiary obrazu
Obraz = audio = 57,000 s; kolejnosc UJ13-01..12 poprawna; 11 ciec twardych (klatki 96...1200; roznica 26-69 wobec mediany 0,1-0,3). Nakladki TE01 (naglowek portalu), TE02 i TE03 (UJ13-04), TE04 "Aga" (UJ13-07) i "T-8" 0,2-3,5 s czytelne (kontrola 6 klatek). Nic nie odsluchano sluchem, tylko pomiary.

## Testy
`macierz_zaleznosci.py check` i `skan_zestawu.py`: DIFF RAZEM = 0, skan kod 0.
