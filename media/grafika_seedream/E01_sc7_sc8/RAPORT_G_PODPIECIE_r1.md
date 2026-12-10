# RAPORT SEEDREAM-G-REF-PODPIECIE r1

**STATUS:** BLOCK (pilot UJ8-16); podpięcie referencji wykonane.

**TEMAT:** SEEDREAM-G-REF-PODPIECIE, runda 1.

**GOAL:** referencje ECHO-263 w UJ8-16; bramka ECHO-259 z pliku przyjęć i inwentarza; stała None.

## ZMIANY
- `media/referencje/PRZYJETE_REF_sc7_sc8.json`: 9 referencji (SHA-256, kotwice DEC/INW, uwagi FC).
- `zlecenia_seedream_G.py`: `bramka_ref` daje kod 2, gdy: SHA dowolnej przyjętej referencji się zmienia; pozycja inwentarza nie ma przyjęcia (WSTRZYMANE); przyjęta pozycja nie jest ani wejściem, ani wyłączona; brakuje fraz ECHO-263. `PILOT = (UJ8-16)`. Blokada UJ8-16: kolejka grafika (INSTRUKCJA_DLA_CZATU w. 109, paczka 02 de4b822).

## UJ8-16: co widać i które referencje
Widać (ST w. 318, BR w. 624, KP2 w. 172): tablicę z lewej, dwa okna, drzwi, blat W z prawej, Marka i Verę.

| Referencja | Wejście | Powód |
|---|---|---|
| M09 glowny | TAK | odbiór DEC w. 1643 |
| K2 v2 (P2) | TAK | kadr K2, INW w. 49; blat widoczny, więc w prompcie „stands ONLY along the west wall” (ECHO-263) |
| tablica_B v3 (P4) | TAK, tylko rysunek | INW w. 51, stan B (KP2 w. 220); kredy 1+1 słowami |
| K1 r2 v1 (P1) | NIE | inna kamera; INW w. 48 bez -16 |
| K4 v3 (P3) | NIE | kamera K4, krzesła przy ścianie S; INW w. 50 bez -16 |
| klatki sc. 2 | NIE | Marty i Tomka nie ma w kadrze |
| VERA, MAREK | TAK | FCD2 w. 39 |

Prompt: 644 słowa; krzesła, szerokość (KP2 w. 166, 222), kredy 1+1 słownie. Koszt: 0,035 + 5 × 0,008 = **0,075 USD**.

## TESTY
- `test_zlecenia_G.sh`: WSZYSTKIE OK. Kod 2 i 0 żądań daje każdy z przypadków:
  - 1 zmieniony bajt w każdej z 9 referencji;
  - K2 bez nadpisania;
  - P4 bez przyjęcia;
  - stała None.
- Macierz: DIFF RAZEM = 0. Skan: błąd 0.

## BLOKADY
1. UJ8-16 stoi w tabeli A grafika („gotowy”) i w paczce 02, więc pilot jest wstrzymany (Q104).
2. Kryterium mówi o „3 żądaniach”, a DT-PILOT-sc7 o jednym. Stosuję DT-PILOT-sc7.
3. Incydent: test w lustrze dowiązań dopisał wpisy atrapy (0 USD w API) do REJESTR_WYDATKOW. Przywróciłem plik z HEAD, a test kopiuje teraz przez `cp -rL`.
4. Bramka wykazuje braki referencji dla UJ8-02, -05-06, -08, -17 i -18. Poza zakresem.

## NASTĘPNY KROK
EVAL r1. Po potwierdzeniu grafika orkiestrator zdejmuje blokadę UJ8-16 i stałą.

**DEPLOY/PUSH: NIE WYKONANO**
