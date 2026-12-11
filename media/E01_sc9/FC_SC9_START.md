# FC SC9 START: ZAAKCEPTOWANA Z ZASTRZEZENIEM

Final Control, niezalezny. Wytwor, 0 USD. Podstawa: bed05a3, EVAL 4389e1d PASS.

1. Zlecenie: ECHO-297/298, ECHO-312 (sc. 9 zamknieta), ECHO-314; GOAL bez dryfu.
2. Klatki: 13 plikow (12 START + UJ13-10 KONIEC), SHA-256 policzone, zgodne z odbiorami; 13/13 przechodzi bramke.
3. Spec: 12 klipow, 61 s, montaz 57 s, zgodne z kartami; Flash 480p, generate_audio=false, prompty 223-441 slow. Testy 34 OK.
4. Dzwiek: mp3/flac calej sceny (57,000 s, cisza, 0 kwestii); brak plikow na klip, tla i foley; okien ust brak. Nie blokuje wideo.
5. Kosztorys: A 4,1175; C 2,9025. Zgodne.
6. Limity: --generuj wymaga ID i --limit-usd; odmowa przed siecia (0,10 = odmowa).
7. Sprzecznosci: (a) muzyka: prawdziwa miedzy dokumentami rzedu 4 ("NIE") a ECHO-171 Q18 B, ktore wprost zastepuje "NIE" dla sc. 9; rozstrzyga ECHO-171/174, muzyka w montazu. Decyzja techniczna. (b) szept po angielsku (Q-02 C karty) lamie ECHO-319, ale scenariusz nie ma kwestii; napisy w obrazie zostaja PL. Pytania operatora 2 i 3 zbedne.
8. Ryzyka UJ13-05 i UJ13-10 KONIEC: probowac, max 1 powtorka, fallback: nieruchomy kadr z dzwiekiem.

Zastrzezenia: start po zakonczeniu platnej generacji sc. 7 i 8 (jeden operator platny, ECHO-322; w repo trwaja pliki UJ8-19..21) i po zgodzie wlasciciela na kwote (SC9_PYTANIA_FINAL.md); poprawic wiersz 9 w opisie muzyki.

Pierwsze ujecie (UJ13-05, 5 s = 0,34 USD):
`python3 -I media/E01_sc9/zbuduj_spec_sc9.py --generuj UJ13-05 --limit-usd 0.40`
Dry-run: ta sama komenda bez --generuj (kod 0).

Macierz DIFF RAZEM = 0, skan kod 0.
