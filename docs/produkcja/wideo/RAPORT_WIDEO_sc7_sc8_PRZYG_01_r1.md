# RAPORT WIDEO-sc7-sc8-PRZYG-01 r1

STATUS: DONE (do oceny Evaluatora)
DOMAIN: produkcja E01, wideo (spec generatora i montaż sc. 7–8)
TEMAT: WIDEO-sc7-sc8-PRZYG-01

GOAL (dosłownie): Dla sc7 (UJ8) i sc8 (UJ9) mają istnieć:
- skrypty `zbuduj_spec`,
- wygenerowane przez te skrypty spec JSON, które pokrywają każdy klip z kart,
- skrypty montażu, które składają klipy z osią audio v6/v3,
- wszystko bez żadnego płatnego wywołania API.

## ZMIANY (tylko nowe pliki z allowlisty)
- `media/E01_sc7/`: `zbuduj_spec_sc7.py`, `spec_sc7_flash480.json` (29 klipów), `montaz/zloz_sc7.sh`, `README.md`.
- `media/E01_sc8/`: `zbuduj_spec_sc8.py`, `spec_sc8_flash480.json` (16 klipów), `montaz/zloz_sc8.sh`, `README.md`.
- ten raport i `RAPORT_WIDEO_sc7_sc8_PRZYG_01_r1_tabela.md` (tabela per klip).

## TESTY (PRAWDA/FAŁSZ)
1. Klipy spec = ujęcia w kartach: sc7 29 = 29 (A0.4 i nagłówki sek. 4), sc8 16 = 16: PRAWDA.
2. Suma montażu: sc7 karta 147,793 / oś 147,7917 / ffprobe 147,7917 s; sc8 88,834 / 88,8334 / 88,8334 s; różnica < 1 klatki; liczone z karty i osi, nie z JSON: PRAWDA.
3. Żadna klatka z FAIL (STATUS sek. D) nie jest wejściem; PRZYJĘTA tylko: UJ8-10, -22, -25 v2, -26, -30, UJ9-15 v2: PRAWDA.
4. `bash media/E01_sc7/montaz/zloz_sc7.sh --dry-run` → 0; `zloz_sc8.sh --dry-run` → 0. Tryb pełny sc8 sprawdzony na klipach syntetycznych (usunięte): obraz = audio, napis „T−9”: PRAWDA.
5. Mowa −20,29 LUFS (cel −20,5 ±0,5), TP miksu −1,3 / −2,5 dBTP: PRAWDA.
6. Klucz tylko `Bearer proxy-injected`, bez sekretów: PRAWDA.
7. Bez `--generuj` brak importu sieci i żądań; z flagą odmowa bez PRZYJĘTA i ponad `--limit-usd`; flagi nie użyto: PRAWDA.
8. Bez liczbowego wieku dziecka („young child”; kontrola regex w skrypcie): PRAWDA.
9. Macierz DIFF RAZEM = 0; skan „polecenie (błąd)” 0: PRAWDA.

Koszt generacji: sc7 172 s = 11,61 USD, sc8 98 s = 6,62 USD, razem 18,23 USD (0,0675 USD/s, karty sek. 6); z zapasem 20–30 % 21,87–23,69 USD.

## BLOKADY
- Wideo: 39 z 45 klipów bez przyjętej klatki START (i 9 ujęć trybu klatek bez KONIEC) — OCZEKUJE na FC grafiki.
- Uwaga: UJ8-22/26/30 oznaczone PRZYJĘTA wg STATUS sek. A i FC (CLEAR), choć nie było ich na liście orkiestratora.
- Uwaga: napis „T−9” — karta nie podaje położenia i czasu; użyto `napis_czasu.sh` (0,5–4,5 s, lewy dolny róg).
- Audio TYMCZASOWE wg osi (decyzje 4, 7, 8: głos Marka, język Agi, plik 031) — poza tym tematem.

## NASTĘPNY KROK
Ocena Evaluatora i FC (BG-08). Po każdym przyjęciu klatki: wpis w `PRZYJETE` i ponowne zbudowanie spec. Generacja tylko na polecenie właściciela z kwotą.

DEPLOY: nie dotyczy
PUSH: NIE WYKONANO
