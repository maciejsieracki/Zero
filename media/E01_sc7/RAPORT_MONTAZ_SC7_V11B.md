# Raport montażu sceny 7 v11b

Operator, 0 USD. **Status: po operatorze, niezatwierdzone.** Film `montaz/E01_SCENA07_v11b_zastepcze_UJ8-09.mp4` (17,6 MB, 147,792 s, 3547 kl., SHA-256 eb42e815…). v11 i wcześniejsze nietknięte.

## Dźwięk
PCM identyczny z v9 (hash 20dcdf8f…), synchronizacja bez zmian. Całość −21,7 LUFS (cel −20,5; odchylenie 1,2 LU zgłoszone, jak w v11: +1,2 dB dałoby szczyt powyżej −1 dBTP). Szczyt −1,9 dBFS (próbkowy; wartość TP wg ebur128 w tym samym pomiarze: −1,9).

## Punkty z listy lokalnej EVAL
| Pkt | Status | Uzasadnienie |
|---|---|---|
| 1 S7-02 drzwi | zrobione, do oceny wzrokowej | UJ8-08_v11b: drzwi w całości z jednej parametryzacji (dolna część = przedłużenie prawdziwego płótna z wierszy pod klamką, skos krawedzi wg pomiaru); szew na wysokości klamki i przesunięty prostokąt zniknęły; pas ściany z mocniejszą fakturą, miękkie przejście 12 px. Zostaje lekko jaśniejszy pas przy drzwiach i słabe poziome smugi prawego pasa ściany |
| 2 W3 | zrobione częściowo | `LAB_W3_gen_r3_lokalny_v2.png`: gładki styk ściany z pilastrem zamiast ciemnej szczeliny, bez plamy na podłodze, listwa doprowadzona do pilastra. Nie wymaga oceny w filmie (klatka). Zostaje rozmyty pas cienia i uskok listwy (geometria pilastra) |
| 3 S7-03 UJ8-12 | niewykonalne | widoczny koniec tablicy jest innym fragmentem niż w UJ8-07: brak wspólnej płaszczyzny do homografii; dorysowanie = zmyślanie treści. Zostaje do płatnej rundy |
| 4 P23 w filmie | niewykonalne (zbędne) | pomiar Lab szafek W4 w UJ8-11, 15, 19: chroma a≈1-3, b≈3-5, czyli już szare; ciepło blatu (b≈25) to światło lampy, desaturacja spłaszczyłaby oświetlenie |

Punktów płatnych (S7-08, S7-05, dalsza runda S7-02) nie wykonano.

## Zmiana obrazu
Klatki ok. 899-1075 (UJ8-08, 09 zastępcze); reszta bez zmian względem v11.

## Pliki
Skrypty `montaz/retusz_S7-02_UJ8-08_v11b.py`, `retusz_S7-03_UJ8-08_09_v11b.py`, `zloz_sc7_v11b.py`, `mapowanie_klipow_lokalnych_v11b.json`; `pokoje/klatki_scian_LAB_W3_r3_lokalny_v2.py`; klipy `wideo/UJ8-08_v11b*`, `UJ8-09_zastepcze_v11b*`. Macierz: DIFF RAZEM=0; skan zestawu: kod 0.
