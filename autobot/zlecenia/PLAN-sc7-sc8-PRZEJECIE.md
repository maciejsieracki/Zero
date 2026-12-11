# PLAN-sc7-sc8-PRZEJECIE (ECHO-279, 2026-12-11, 0 USD)

Tabela klatek, referencji i kosztów: `docs/produkcja/grafika/PLAN_PRZEJECIA_sc7_sc8_tabela.md`.

## Stan z plików
45 klatek do naszej generacji: 28 odrzuconych, 14 bez obrazu, 3 wstrzymane zależne. Przyjęte (bramka, 8) nie wracają; UJ8-14 zostaje przy odbiorze. Brakujących referencji nie ma. Wszystko Seedream 5.5 (Flash tylko test ECHO-281). Powód pilotów 6/6 FAIL: wadliwy obraz jako baza kopiuje pozę i meble; stąd rysunek od nowa z wycinkiem kadru i „exactly ONE”.

## Paczki (klatki; USD za 1 / 1,5 / 3 próby)
- P0 bez kosztu, równolegle: wycinki, prompty, wybór dyżurnej, przekład UJ8-03, kod.
- A lab K1/K3: 9; 0,52 / 0,78 / 1,57.
- B lab K2/K4: 10; 0,62 / 0,93 / 1,87.
- C kuchnia: 9; 0,56 / 0,83 / 1,67.
- D sala, Marta: 10; 0,55 / 0,83 / 1,65.
- E sala, Tomek, dyżurna: 7; 0,42 / 0,63 / 1,26.

Kolejka płatna (jeden operator): C, A, B, D, E. Zależność tylko D.03 K przed E.08 S. Kuchnia pierwsza: najmocniejsze przyjęte kotwice.

## Kod (tylko opis)
W `zlecenia_seedream_G.py`: zdjąć PILOT (l. 47) i blokady UJ8-16, DU-3, UJ9-02/04/05 (odpowiedzi ECHO-264…270); dodać 14 klatek spoza G; skrócić prompty powyżej 650 słów; limit 7 USD wyłączyć wg ECHO-280, rejestr zostaje.

## Kwota
Rejestr 6,191 USD. Minimum 2,67 (ponad ECHO-254: 1,86); realistycznie 4,01 (3,20); maksimum 8,01 (7,20). ECHO-280 zniósł limit, więc nie zakładam zgody; koszt raportuję po generacji.

## Bloki zleceń
Wspólne dla A–E (każdy blok dziedziczy). Reguła: obrazy to „kandydat do EVAL”, nigdy „przyjęty”; bez wadliwego obrazu jako wejścia; nie nadpisuj plików. Kryterium: PRAWDA, gdy każda klatka paczki ma SHA, koszt w rejestrze, ocenę z obejrzenia i osobnego Evaluatora, a macierz zależności ma DIFF 0. Procedura: odrzucona klatka wraca z poprawką promptu, maks. 3 rundy; po trzeciej STOP i zgłoszenie.

**P0.** Wyzwalacz: ECHO-279. Zadanie: wycinki z K1, K2, K4, M10, SALA; prompty ≤650 słów; Evaluator wybiera wariant dyżurnej; poprawić przekład UJ8-03. Reguła: zero wywołań płatnych. Kryterium: dry-run bez błędów. Procedura: sprzeczność źródeł to DECISION_REQUIRED.

**A.** Wyzwalacz: ECHO-279. Zadanie: UJ8-01, -02, -03, -05/06, -09, -12, -17 S/K, -19; 19 po przyjętej 01. Kryterium: 9 kandydatów, koszt ≤ 1,57 USD. Reguła i procedura: wspólne.

**B.** Wyzwalacz: ECHO-279. Zadanie: UJ8-04, -07 S/K, -08, -11, -13, -15 S/K, -16, -18; pierwsza próba UJ8-16. Kryterium: 10 kandydatów, koszt ≤ 1,87 USD. Reguła i procedura: wspólne.

**C.** Wyzwalacz: ECHO-279. Zadanie: UJ8-21, -23 S/K, -24 S/K, -27 S/K, -28, -29; 29 po przyjętej 24 S. Kryterium: 9 kandydatów, koszt ≤ 1,67 USD. Reguła i procedura: wspólne.

**D.** Wyzwalacz: ECHO-279. Zadanie: UJ9-03 S/K, -04, -05, -06, -07, -10, -13, -14 S/K; UJ9-10 po potwierdzeniu DU-2. Kryterium: 10 kandydatów, koszt ≤ 1,65 USD. Reguła i procedura: wspólne.

**E.** Wyzwalacz: ECHO-279. Zadanie: UJ9-01, -02, -08 S/K, -09, -11/12, -16; 08 S po przyjętych 01 i D.03 K. Kryterium: 7 kandydatów, koszt ≤ 1,26 USD. Reguła i procedura: wspólne.
