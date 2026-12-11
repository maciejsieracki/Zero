# RAPORT SC9 FLASH UJ13-07 i UJ13-09

Operator, 2026-12-11. Wyniki nieocenione i nieprzyjęte.

## Stan
- UJ13-07 START i UJ13-09 START: pliki nie istnieją; bloki briefu mają status ON HOLD (brak promptu, czekają na wygląd FA). Zgodnie z decyzją orkiestratora (ECHO-230) NIE generowane: najpierw akceptacja FA przez właściciela, potem UJ13-07 z FA jako referencją (bez wklejania lokalnego), UJ13-09 po przyjętej UJ13-07. Referencja telefonu: UJ13-06 v2 (po ECHO-304).
- Sc. 8 zamknięta (ECHO-303), więc FA mogło ruszyć.

## FA (zdjęcie w telefonie): jedna próba Flash
- Plik: `E01_SC09_FOTO_Aga_z_dziewczynkami_flash_v1.png` + `.meta.json` (SHA-256 0671f632…, prompt, referencje). Nic nie nadpisano.
- Prompt: blok FA z briefu bez zmian treści (tylko numeracja obrazów w prefiksie); negatyw dopisany w całości; 1:1, 2048x2048.
- Referencje: Aga (twarz i włosy), pięć klatek STYL (kreska i cieniowanie); łącznie 6 wejść.
- Runda 1 (próba Flash dla nowego pliku). Koszt 0,018 USD wg cennika; wpis w rejestrze wydatków i w `log_wywolan.jsonl`.
- Do akceptacji właściciela. Zalecenie: bez ponowień na własną rękę. Do rozstrzygnięcia przez Evaluatora i właściciela, między innymi lista kontrolna z briefu 4A.3 (liczba postaci, ubranie, rozmiar dziewczynek, mieszczenie w kole).

## Pytania otwarte
1. Rozmiar wyjściowy: brief podaje cel 1024x1024; użyto 2048x2048 (do przycięcia do koła w obróbce). Czy docelowo zmniejszać?
2. Gdzie złożyć plik po akceptacji: brief wskazuje `media/grafika_wyniki/E01_sc9_T7/E01_SC09_FOTO_Aga_z_dziewczynkami.png`; kandydat leży w katalogu sc. 9–10.
3. UJ13-09: karta nie rozstrzyga, czy ekran w klatce START ma być widoczny z boku; do ustalenia po przyjęciu UJ13-07.

## Kontrole przed commitem
`macierz_zaleznosci.py check`: DIFF RAZEM = 0. `skan_zestawu.py`: kod 0.
