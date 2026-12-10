# SEEDREAM-sc9-sc10-FALA2-KLATKI-A (runda 1)
- **Wyzwalacz:** ECHO-271 (generować zdjęcia sc. 9–10 po sc. 7–8), ECHO-272/273 (referencje i warianty domyślne przyjęte), odblokowanie: K1 v2, K3 v2, UJ11-25 v1, BT1–BT3 przyjęte (FC 5f8b114, FALA1 r1 EVAL PASS).
- **GOAL:** wygenerować klatki sc. 9/10, które NIE zależą od B1, B2, K2, BV1–BV4 ani FA, każda jednym wywołaniem z referencji z inwentarza, jako kandydaci do osobnych Evaluatorów.
- **Zakres:** z docs/produkcja/grafika/INWENTARZ_sc9_sc10.md wybierz klatki o stanie „GOTOWA” lub „CZEKA NA K1” (K1 już kandydat) oraz klatki oparte na K3/UJ11-25/BT1–BT3; pomiń zależne od B1/B2/K2/BV/FA i klatki z kolejki grafika. Pierwsza partia ≤ 20 klatek, w kolejności inwentarza.
- **Zgoda na koszt (ECHO-254/271):** limit rundy 1,20 USD (wydane 1,754 USD z 7). Seedream 5.5 dla klatek z referencją według ECHO-257 (Flash tylko tam, gdzie inwentarz tak mówi). Dry-run, ≤ 650 słów liczone PRZED wywołaniem, negatyw nie skracany, jedna próba na klatkę, rekwizyty K1 w UJ11-08b i UJ11-09 (ściereczka, chochla, pokrywka) w prompcie, bez numerycznego wieku dziecka (ECHO-223).
- **Reguła przeciw samooszukiwaniu:** nie oceniaj własnych obrazów jako „przyjęte”; tylko „kandydat do EVAL”. Nie nadpisuj plików. Każde wywołanie do REJESTR_WYDATKOW_SEEDREAM.json i log_wywolan.jsonl.
- **Kryterium (binarne):** lista klatek wygenerowanych z kosztem, SHA-256, ścieżką, ocena wstępna po obejrzeniu każdego obrazu (Read); INWENTARZ zaktualizowany; koszt ≤ 1,20 USD; macierz_zaleznosci check DIFF RAZEM = 0; skan_zestawu błąd 0.
- **Procedura naprawcza:** klatka z oczywistym błędem → zaznacz „odrzucona” i nie powtarzaj w tej rundzie; następne rundy tylko po EVAL.
- **Dalej:** po raporcie osobny Evaluator na każdy obraz (≤ 250 słów), potem Final Control na partię.

## Runda 2 z 3 (orkiestrator, po 14 EVAL: 9 PASS-WITH-NOTES, 5 FAIL; plus 6 odrzuconych wstępnie przez Operatora)
- **Licznik:** runda 2 z 3 dla klatek, które nie przeszły; rundy 3 nie wolno bez noty do właściciela (ECHO-240). Klatki z PASS-WITH-NOTES nie wracają; idą do Final Control.
- **Do poprawy (11):** UJ13-02 (EVAL r1), UJ10-04, UJ11-05, UJ11-06, UJ11-09 oraz odrzucone przez Operatora: UJ10-05, UJ10-06, UJ11-03, UJ11-04, UJ11-07, UJ11-10. Poprawki promptów według sekcji „Poprawka promptu” w EVAL_FALA2A_<ID>_r1.md dla pięciu, a dla sześciu według OCENA_FALA2_KLATKI_A_r1.md. Potem UJ10-07 START, jeśli UJ10-06 przejdzie.
- **Zgoda na koszt (ECHO-254/271):** limit rundy 0,90 USD (wydane 2,853 USD z 7). Jedna próba na klatkę, kolejność jak wyżej; po wyczerpaniu limitu STOP.
- **Reguły:** jak w rundzie 1 (dry-run, ≤ 650 słów liczone PRZED wywołaniem, negatyw nie skracany, obejrzeć obraz, ocena „kandydat/odrzucony” z uzasadnieniem, nie nadpisywać plików v1, wpis do rejestru wydatków i logu). Nie commituj cudzych plików.

## Wynik FC r1 (9d7098e) i dopisek do rundy 2 (orkiestrator)
- **ZAAKCEPTOWANE (2):** UJ10-01, UJ10-02. **Z ZASTRZEŻENIEM (5):** UJ13-04, UJ13-12, UJ10-03, UJ11-01, UJ11-08b. **ZWROT (2):** UJ13-11 (kadr tylko prawa szyba i parapet, bez biurka i lampy), UJ11-02 (jedna kartka, Marek za biurkiem w 3/4, tylko lewa dłoń doktorantki). Najsłabszy punkt FC: UJ11-02 i UJ11-08b opierają się na referencjach, które przyjął właściciel zbiorczo (ECHO-273 = A).
- **Reguła techniczna ciągłości (orkiestrator, ECHO-245):** ekran laptopa w sc. 9 ma chłodną, przygaszoną poświatę (jak w UJ13-02/-04 i M17); UJ13-12 i UJ13-11 do zgodności w montażu lub przy ponowieniu.
- **Dopisek do rundy 2:** UJ13-11 i UJ11-02 dołączają do rundy 2 po zakończeniu bieżącego Operatora (osobne zlecenie, limit 0,15 USD); nie uruchamiać równolegle z bieżącym przebiegiem, żeby nie ścigać się o rejestr wydatków.

## Wynik FC r2 (5283f2e) i runda 3 z 3 dla trzech klatek (orkiestrator)
- **FC r2:** UJ11-03 ZAAKCEPTOWANA; z zastrzeżeniem: UJ13-02, UJ11-05, UJ11-09, UJ10-05, UJ10-06, UJ11-04, UJ11-07, UJ11-10. Najsłabszy punkt FC: EVAL zatwierdził ciągłość z K1 (UJ11-10, UJ11-09), której obrazy nie mają; UJ10-06 pokazuje, że zakazy w prompcie nie są wymuszane. Zastrzeżenia do montażu: kropki okna w UJ13-02 (przyciąć), ikony statusu w UJ10-06 (przykryć nakładką), układ okno/kredens w UJ11-10 (odbicie lustrzane), profil głowy w UJ11-04.
- **Runda 3 z 3 (ostatnia):** UJ10-04, UJ11-06, UJ11-02 (każda ma 2 z 3 rund). Zgoda na koszt (ECHO-254/271): limit rundy 0,30 USD (wydane 3,605 USD z 7 + UJ10-07 ≤ 0,08). Zmiana metody: UJ11-02 z nową referencją kadru (Marek za biurkiem, 3/4; jedna kartka); UJ11-06 kadr bliżej głowy Agi, lodówka zawiasy z lewej i otwarta w lewo; UJ10-04 z jawnym przypisaniem kolorów i telefonów według EVAL r1/r2. Po wyczerpaniu: STOP i nota do właściciela (ECHO-240).
