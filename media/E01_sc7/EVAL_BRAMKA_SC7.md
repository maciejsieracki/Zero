# EVAL bramki klatek sc. 7 (eb01ebd): PWN

Evaluator niezależny. Kod i testy czytane przed opisem. Testy negatywne na kopii w katalogu tymczasowym; repo bez zmian, 0 USD, sieć zablokowana w teście.

## Zgodne
1. Bramka zna 35 klatek: wszystkie 35 wierszy SC7_ZAMKNIECIE ma wpis w ODBIORY (brak braków; dwa dodatkowe wpisy to UJ9-15 i UJ9-17, sceny 8). SHA-256 policzyłem sam: 37/37 zgodne z przypiętym.
2. Dopisek do pliku, złe SHA, brak wiersza, werdykt FAIL, klatka spoza listy: odmowa, kod 2 (CLI, przed `urllib`).
3. UJ8-09: blokada twarda w kodzie działa także bez karty.
4. ECHO-263 i koszty: commit nie dotyka zlecenia_seedream_G.py ani zbuduj_spec_sc7.py; limit USD, jawne ID i `--audio-echo218` nadal pod bramką. Nic nie osłabione.
5. `--generuj` bez ID: brak zadań. Bez `--limit-usd`: odmowa (kod 1).
6. Testy: 22 OK. macierz DIFF RAZEM = 0. skan_zestawu kod 0.

## Usterka (powód PWN)
Regresja: `python3 -I media/E01_sc7/zbuduj_spec_sc7.py --generuj ...` kończy się kodem 1 z "KONTROLE: BLAD". Powód: `kontrole()` odrzuca klatki, których ID ma wiersz FAIL w sek. D STATUS (UJ8-03, 08, 09, 13, 15–18 i inne, stare wersje zastąpione nowszymi). Z 6 klatek sprzed commitu generator działał (potwierdzone na wersji eb01ebd~1). Fail-closed, więc bezpieczne, ale generacja i odświeżenie spec są nieużywalne. Testy tego nie łapią (nie wołają `main`).

## Zalecenie
Poprawić `status_fail()` (rozróżniać wersję z FAIL od obowiązującej, np. po nazwie pliku) i dodać test CLI. Dopiero potem płatne wywołania.
