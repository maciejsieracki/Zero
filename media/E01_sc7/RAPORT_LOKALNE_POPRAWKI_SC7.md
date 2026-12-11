# Raport: lokalne poprawki klipów sceny 7 (0 USD)

Operator. Bez nowej generacji i bez płatnego API; ffmpeg lokalnie. Oryginały nietknięte. Status nowych klipów: niezatwierdzone (czekają na niezależny EVAL i FC, ECHO-314). Własnej pracy nie oceniam.

## Co zrobiono
Powstały cztery nowe pliki `media/E01_sc7/wideo/UJ8-XX_lokalny_v1.mp4` z `.meta.json` (SHA-256 źródła i wyniku, parametry cięcia). Skrypt: `media/E01_sc7/montaz/lokalne_poprawki_sc7.py`. Wszystkie: 854x480, 24 kl./s, bez audio.

| ID | wada | cięcie (detekcja scen + klatka po klatce) | wynik |
|---|---|---|---|
| UJ8-01 | kreska od ok. 1,5 s | karta: nieruchomy schemat; brak czystej wstawki | zamrożona klatka 0 (START), 97 kl. = długość oryginału |
| UJ8-19 | kreska od ok. 1,2 s | karta: nieruchomo | zamrożona klatka 0 (START), 97 kl. = długość oryginału |
| UJ8-04 | cięcie do innego pokoju | twarde cięcie na klatce 172 (7,1667 s), wynik detekcji; nie 6,5 s z EVAL | zamrożona klatka 171, 211 kl. = 8,7917 s |
| UJ8-25 | cięcie do innej kuchni | twarde cięcie na klatce 113 (4,7083 s) | zamrożona klatka 112, 124 kl. = 5,1667 s |

Wszystkie cztery to WYŁĄCZNIE zamrożenie klatki: cały klip jest nieruchomym obrazem, bez ruchu.

Klatki kontrolne (początek, środek, koniec) każdego klipu obejrzane: UJ8-01 i 19 bez kreski, tablica jak w stanie START; UJ8-04 ten sam kadr Marka; UJ8-25 ten sam kadr Very i dziecka.

## Odstępstwa i uwagi do Evaluatora
- UJ8-04 i UJ8-25 mają długość równą wyjściu osi montażu (8,7917 s i 5,1667 s), nie długości oryginału (10,04 s i 7,04 s), zgodnie z poleceniem.
- UJ8-04: zamrożenie obejmuje okno mowy do 8,43 s, a usta na klatce są zamknięte (uśmiech). UJ8-25: zamrożenie od 4,67 s, okno mowy do 5,15 s, usta zamknięte. Rozjazd obraz-mowa do oceny, nie zmieniałem audio ani osi.
- UJ8-01: kamera w oryginale lekko dryfowała w pierwszych klatkach; zamrożenie klatki 0 to usuwa.

## Montaż
Dopisano `media/E01_sc7/montaz/mapowanie_klipow_lokalnych.json` i obsługę w `zloz_sc7.sh` (opcjonalne mapowanie ID na plik lokalny; weryfikacja SHA wg meta; brak mapowania = oryginały). Istniejąca logika bez zmian.

## Kontrole
- `zloz_sc7.sh --dry-run`: OK (os, spec, audio zgodne; lista pokazuje pliki lokalne; brak klipu UJ8-09 jak przed zmianą).
- `macierz_zaleznosci.py check`: DIFF RAZEM = 0.
- `skan_zestawu.py`: exit 0.
- `test_bramka_klatek.py`: KONTROLE: BŁĄD (UJ8-02 start, niezgodność SHA pliku z rejestrem). Występuje też bez moich zmian (sprawdzone na czystym drzewie); nie obchodzę, zgłaszam. Osobnego testu sc7 w repo brak.
