# PRZEGLAD SC7 STAN (UJ8-*, odświeżony 2026-12-11)

Źródła: FC_SC7_r1, FC_SC7_r2, FC_UJ8-28_START_r1 (zbiorcza kompletność 35 klatek), DECYZJE ECHO-287 (zamknięcie sceny 7) i ECHO-289. Skróty: S=START, K=KONIEC, PWN=PASS-WITH-NOTES, A=ZAAKCEPTOWANA, Z=Z ZASTRZEŻENIEM.

## Stan sceny 7: 35 klatek ma przyjęty plik
- **13 zaakceptowanych (A):** 01S, 05-06S, 13S, 15K, 19S, 24S, 18S (z 28 klatek ZLECENIA_P0, razem 7) oraz 10, 20, 22, 25, 26, 30 START (ze starszego potoku, razem 6).
- **21 z zastrzeżeniem (Z), wszystkie z ZLECENIA_P0:** 02S, 03S, 04S, 07S, 07K, 08S, 09S, 11S, 12S, 15S, 16S, 17S, 17K, 21S, 23S, 23K, 24K, 27S, 27K, 29S, 28S.
- **UJ8-14 START:** dobry obraz, plik jest; czeka formalnie na odbiór procesowy (brak pliku natywnego i masek). To WAIT procesowy, nie wada obrazu.
- Brak pliku: 0. Klatek nierozpoczętych: 0. Suma: 13 + 21 + 1 = 35.

## Klatki, które w poprzedniej wersji przeglądu były otwarte
- 09S: r3 (ECHO-286, wyjątek bez krzeseł), FC_SC7_r2: Z.
- 12S: v4 lokalny (0 USD), FC_SC7_r2: Z (kabel przy lampie, falujący styk blatu).
- 18S: r3 lokalny v2, FC_SC7_r2: A.
- 28S: r6 lokalny v3 (licznik 6/6, wyjątek ECHO-285), FC_UJ8-28_START_r1: Z; bez dalszych rund.
- 17S, 17K, 19S: FC_SC7_r1 (17S Z po ECHO-284, 17K Z, 19S A).
- 23K, 27K: przyjęte na EVAL r2 po zwrocie FC r1, bez osobnego FC.

## Otwarte sprawy (nie blokują sceny)
1. UJ8-14 START: formalny odbiór procesowy.
2. Karta UJ8-18 rozbieżna z przyjętym UJ8-17 (K1b vs K2); propozycja korekty w FC_SC7_r2.md, karty nie edytowano.
3. Kredens w cięciu UJ8-27, 28, 29 znika i wraca (cecha kadru, uwaga montażowa).
4. Licznik rund a rejestr (UJ8-02, UJ8-16, UJ9-01): zob. PORZADKI_SC7_SC8_r1.md.
5. Koszt sceny 7: 3,779 USD, 63 wywołania płatne (zob. KOSZT_SC7.md).
