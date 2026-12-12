# RAPORT POPRAWA SC8 (ECHO-393)

Operator. Oceny własne nie są werdyktem: wszystko poniżej czeka na niezależnego Evaluatora i Final Control. Właścicielowi nic jeszcze nie pokazywać.

Koszt: 0,209 USD (G5k r4 0,059; G6 r4 i r5 po 0,075; razem z wcześniejszymi 1,158 z 1,50 USD, rejestr dopisany). Rundy płatne tylko G5k i G6, dry-run przed każdą, jedno wywołanie naraz, 0 klipów, bramki kompletności i kontynuacji nietknięte (nakładka `zlecenia_obrazy_C.py` podnosi tylko limit rund dla tych dwóch obrazów, wg ECHO-393).

## Retusz lokalny (0 USD, skrypt `retusz/retusz_poprawa_sc8.py`, 0 pikseli poza maską, SHA w `.meta.json`)
| Obraz | Plik | Poprawione | Zostaje |
|---|---|---|---|
| G2 r3 | `obrazy_A/G2_START_r3_lokalny_v1.png` | monitor tyłem usunięty (tło z odbicia sąsiedztwa, blat dopełniony), budynki w oknach zastąpione zielenią | ślad dopełnionego blatu przy powiększeniu |
| G3 r1 | `obrazy_A/G3_START_r1_lokalny_v1.png` | budynki w oknach na zieleń | nic znanego |
| G4 r1 | `obrazy_A/G4_START_r1_lokalny_v1.png` | monitor tyłem, budynki | słuchawka nad klawiaturą: to poza z ręką, retusz postaci zakazany, runda płatna dla G4 niedozwolona; wada otwarta |
| R-ST r3 | `obrazy_B/RST_START_r3_lokalny_v1.png` | monitor tyłem, budynki; blat ciągły | ślad blatu jak w G2 |

## Rundy płatne
- G5k r4: `obrazy_C/G5k_KONIEC_r4.png`. Krzesło Marty jest, Tomek ok. 1 m od niej, jeden aparat Marty, plansza pusta przy telebimie.
- G6 r5: `obrazy_C/G6_START_r5.png` ma operatora przy S3, ale monitor tyłem przy prawej krawędzi. Wersja `G6_START_r5_lokalny_v1.png` to kadr średni z r5 (skrypt `retusz/kadr_G6_r5.py`, powiększenie 1,56x, bez maski): Marta 3/4 w lewo, twarz widoczna, jeden aparat, brak monitora tyłem, zieleń w oknach. Rundy G6: 5 z 5, G5k: 4 z 5. G6 r4 (`obrazy_C/G6_START_r4.png`) odrzucone: puste krzesło, monitor tyłem.

## Do oceny
G2 v1, G3 v1, R-ST v1, G5k r4, G6 r5 v1. G4 v1 oczekuje decyzji (wada słuchawki).
