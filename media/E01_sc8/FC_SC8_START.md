# FC SC8 START: ZAAKCEPTOWANA Z ZASTRZEZENIEM

Final Control, niezalezny od operatora i Evaluatora. Wytwor, 0 USD, bez --generuj.

1. Zlecenie: ECHO-297/298 (sceny po kolei), ECHO-303 (sc. 8 zamknieta), ECHO-314; GOAL bez dryfu.
2. Klatki: 19 plikow, SHA-256 policzone, zgodne z odbiorami; SC8_ZAMKNIECIE.md istnieje. Testy 25 i 30 OK.
3. Spec: 16 klipow, 98 s, zgodne z kartami; Flash 480p, generate_audio=false (dzwiek w montazu).
4. Kosztorys: 98 x 0,0675 = 6,615 (A); C: 30 s = 2,025. Zgodne.
5. Dzwiek: 20 plikow osi v3 istnieje. Okna ust w UJ9-07/09/13 szersze o 0,07-0,10 s (ok. 2 klatki): akceptuje sie.
6. Limity: --generuj wymaga ID i --limit-usd, bramka przed siecia; limit na jedno wywolanie.
7. Brak norweskiego i napisow; "very" tylko jako przyslowek w promptach.
8. Uwaga Evaluatora (brak pliku = wyjatek): plik jest w repo, wiec nie blokuje; dopisac czytelna odmowe.

Zastrzezenia: prompt UJ9-03 ma 649/650 slow; zapas zerowy. Pytania zrozumiale; wlasciciel decyduje o wariancie.

Pierwsze ujecie (UJ9-08, 5 s = 0,34 USD):
`python3 -I media/E01_sc8/zbuduj_spec_sc8.py --generuj UJ9-08 --limit-usd 0.40`
Dry-run: bez --generuj (kod 0).

Pytanie do wlasciciela: "Scena 8 ma gotowe zdjecia i nagrania. Wideo: A) cala scena, tania jakosc, 6,62 USD (do ok. 8,60 z powtorkami), jak scena 7; B) cala w pelnej jakosci, 22,65 USD; C) tylko 5 trudnych ujec, reszta nieruchome kadry z dzwiekiem, 2,03 USD. Polecam A, zaczynajac od 5 trudnych (ok. 2 USD). Drugie: krotkie 'Co?' Tomka jest tymczasowo ze sceny 3. A) zostawic, B) nagrac nowe przed generowaniem (grosze), C) nagrac pozniej (mozliwy nowy klip, ok. 0,27 USD). Polecam B."

Macierz DIFF RAZEM = 0, skan kod 0. Runda FC 1.
