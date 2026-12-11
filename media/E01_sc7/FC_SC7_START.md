# FC SC7 START (ECHO-318): ZAAKCEPTOWANA Z ZASTRZEZENIEM

Final Control, niezalezny od operatora i Evaluatora. Oceniony wytwor, 0 USD, bez --generuj.

1. Zlecenie: ECHO-318 w autobot/DECYZJE.md (cytat wlasciciela, wariant A), GOAL bez dryfu.
2. Klatki: 35 (29 START, 6 KONIEC), pliki istnieja, SHA-256 zgodne z ODBIORY i SC7_ZAMKNIECIE; 27 testow bramki OK.
3. Spec: 29 klipow, 172 s, 11,61 USD (kosztorys 11,57/11,6, zgodny, Flash 480p, generate_audio=false); UJ8-09 zablokowane (karta i kod, Q25), 28 gotowych.
4. Jezyk: brak norweskiego i napisow Very/Agi w specu, kartach i generatorze (grep); zostaje tylko szept sc. 1 i napis "WARSAW. 29 YEARS AGO".
5. Dzwiek: 18 mp3 z osi v6 istnieja; okna ust zgodne z osia (roznica do 0,05 s).
6. Koszt: koszt liczony z sekund x 0,0675; --generuj wymaga jawnych ID i --limit-usd; powyzej limitu odmowa. Limit dotyczy jednego wywolania, nie sumy.
7. Uwaga Evaluatora R2 (bramka() nie porownuje sciezki klatki z ODBIORY): NIE blokuje. Spec budowany w tym samym procesie, a PRZYJETE wynika z ODBIORY. Dopisac jako uwage.

Zastrzezenie (nie blokuje generacji): `zloz_sc7.sh --dry-run` konczy sie kodem 1 (stary FAIL ze STATUS dla UJ8-03, 08, 09, 13, 15-18). Poprawic przed montazem tak jak w 5c52872.

Komenda pierwszego ujecia (generator nie ma --tylko; wybor ID; 5 s = 0,34 USD):
`python3 -I media/E01_sc7/zbuduj_spec_sc7.py --generuj UJ8-07 --limit-usd 0.40`
Dry-run: ta sama komenda bez --generuj (kontrole, spec, bez sieci, kod 0).

Licznik rund: bramka r1 PWN, r2 PASS; jezyk r1 PWN, poprawki; FC runda 1. Macierz DIFF RAZEM = 0, skan_zestawu kod 0.
