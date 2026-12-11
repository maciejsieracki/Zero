# PORZĄDKI SC7/SC8 r1: rozbieżność licznik rund vs rejestr (opis, bez naprawy)

Stan z 2026-12-11. Liczby przeliczone skryptem z REJESTR_WYDATKOW_SEEDREAM.json (wpisy według pola id) i porównane z LICZNIK_RUND_P0.json. Pliki rejestru i licznika nie zostały zmienione.

## Wynik porównania
Dla 44 kluczy licznika różnice są tylko 3: UJ8-02_START, UJ8-16_START, UJ9-01_START. Pozostałe klucze mają licznik równy liczbie wpisów rejestru; klucze UJ8/UJ9 w rejestrze bez licznika: 0.

|Klucz|Licznik|Wpisy w rejestrze|Rozbicie wpisów rejestru (USD)|Suma rejestru|
|---|---|---|---|---|
|UJ8-02_START|3|4|pilot 5.5 0,075; pilot Flash 0,018; r2 0,067; r3 0,067|0,227|
|UJ8-16_START|2|3|pilot 5.5 0,075; pilot Flash 0,018; r2 0,059|0,152|
|UJ9-01_START|2|3|pilot 5.5 0,067; pilot Flash 0,018; r2 0,067|0,152|

W każdym z trzech przypadków różnica to dokładnie 1 wpis: pilot Flash (0,018 USD), wykonany w tej samej sesji pilota (2026-12-10 18:38) co pilot 5.5. Licznik traktuje pilot 5.5 jako rundę 1 (potem r2, r3), a pilot Flash nie liczy się jako runda; rejestr zapisuje oba wywołania. Rejestr nie ma wpisów z numerem rundy 1 dla tych kluczy (pilot nie ma pola runda).

## Skutek
- Kwoty nie są zaburzone: rejestr jest źródłem kosztów (sc. 7 = 3,779 USD, sc. 8 = 1,710 USD, rejestr 12,244 USD), a suma wpisów Flash (0,018 x 3 = 0,054 USD) jest w tych sumach.
- Licznik nie zaniża ryzyka przekroczenia limitu rund (ECHO-280, maks. 3 na zdjęcie): licznik mniejszy o 1 niż liczba wpisów rejestru w tych trzech kluczach, ale wpis Flash jest pilotem testowym, nie rundą kandydata.
- Rozbieżność jest już odnotowana w ECHO-287, ECHO-289, FC_UJ8-28_START_r1 i KOSZT_SC8.md; wcześniej nie miała wskazanej korekty.

## Propozycja korekty (dla właściciela lub orkiestratora; nic nie zmieniałem)
1. Zalecane: nic nie zmieniać w liczniku ani rejestrze. Zapisać regułę w DECYZJACH: licznik rund liczy pilot pełny (5.5) jako rundę 1, a wpisy pilota Flash (pole pilot, model flash) nie są rundami; różnica 1 w UJ8-02, UJ8-16, UJ9-01 jest oczekiwana. Zgłoszone przez Final Control w FC_UJ8-28_START_r1 jako poza zakresem.
2. Opcjonalnie: dodać w kontroli (narzędzia lub test) porównanie licznik vs liczba wpisów rejestru bez wpisów Flash pilota, aby 3 znane przypadki nie wracały jako fałszywy alarm; to zmiana kodu, wymaga osobnego zlecenia.
3. Nie podnosić licznika do 4/3/3 ani nie zerować: podniesienie UJ8-02 do 4 przekroczyłoby limit 3 (ECHO-280, brak ścieżki zerowania) bez realnej czwartej rundy kandydata.

## Inne porządki zgłoszone do orkiestratora (bez zmian z mojej strony)
- Karta UJ8-18 vs przyjęte UJ8-17 (K1b vs K2), propozycja w FC_SC7_r2.md.
- UJ8-14 START: formalny odbiór procesowy.
- Kredens znika i wraca w cięciu UJ8-27, 28, 29.
