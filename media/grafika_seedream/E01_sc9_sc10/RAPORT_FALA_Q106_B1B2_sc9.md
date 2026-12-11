# Raport: fala Q106 / sc. 9 oraz UJ11-08a 3/3

Seedream 5.5, skrypt `fala_q106_b1b2_sc9.py` (+ `fala_q106_klatki_sc9.py`, `ref_pochodne/przygotuj_sc9_q106.py`). Ocena wstępna Operatora, nie przyjęcie; Evaluator osobno. Prompty 386-641 słów, negatyw w prompcie, SHA zgodne z logiem.

## UJ11-08a próba 3/3 (STOP po tej rundzie)
`E01_SC10_UJ11-08a_start_v3.png`, 0,067 USD, 3/3. Ref: KC v3 pierwsza, UJ8-30 do kadru, twarz Agi. Poprawione: lodówka jednodrzwiowa bez zamrażarki, gładka lewa ściana bez okna, jedna Aga, bez krzesełka. Wady: za Agą przejście do korytarza (z KC v3), drzwi lodówki odchylone niejednoznacznie (brak widocznego wnętrza, kierunek otwarcia niepewny). Wstępnie: nie kandydat. Limit rund wyczerpany, dalsze próby wymagają decyzji.

## B1 / B2
- B1: baza v5 (`..._widok_od_drzwi_v5_pas.png`) użyta bez nowego wywołania (EVAL: wystarcza); liczniki B1 bez zmian.
- B2: `E01_SC09_BAZA_widok_z_naroznika_v2.png`, runda 2/3 (v1 FAIL zachowane), 0,051 USD. Master v5 + kąt z B2 v1 z zamaskowanymi meblami. Pusta prawa strona, bez rośliny, lampy i fotela. Kandydat.

## Klatki sc. 9 (7 obrazów; UJ13-07 i -09 pominięte)
| Klatka | Plik | Runda | USD | Ocena wstępna |
|---|---|---|---|---|
| UJ13-01 | E01_SC09_UJ13-01_start_v1 | 1/3 | 0,059 | kandydat |
| UJ13-03 | ..._UJ13-03_start_v1 | 1/3 | 0,059 | kandydat; za rozmytym krzesłem niewyraźne kształty (sprawdzić) |
| UJ13-05 | ..._UJ13-05_start_v2 | 2/3 | 0,043 | z zastrzeżeniem: spinacz na luźnej kartce, nie zszyty wydruk na stosie A; v1 odrzucona (brak pliku B) |
| UJ13-06 | ..._UJ13-06_start_v1 | 1/3 | 0,059 | kandydat |
| UJ13-08 | ..._UJ13-08_start_v2 | 2/3 | 0,059 | kandydat; v1 odrzucona (druga postać w tle) |
| UJ13-10 start | ..._UJ13-10_start_v1 | 1/3 | 0,059 | kandydat |
| UJ13-10 koniec | ..._UJ13-10_koniec_v1 | 1/3 | 0,067 | kandydat; Vera stoi przy prawej kwaterze |

Pliki w tym katalogu; SHA w `log_wywolan.jsonl` (wpisy rundy Q106-B1B2-sc9) zgodne z PNG. Odrzucone v1: UJ13-05 (SHA 9de9dcc7...), UJ13-08 (2b42ea90...), zostają w repo.

## Koszt
Fala 0,625 USD (11 wywołań); rejestr 6,924 USD. Zapis techniczny, bez limitu (ECHO-280).

## Kontrole
Macierz: DIFF RAZEM = 0. Skan zestawu: błąd 0.

## Uwagi
INWENTARZ nie zaktualizowany (poza listą własnych plików). W drzewie są cudze zmiany (sc7_sc8, `zlecenia_seedream_G.py`), nie dodane do commita.
