# SC8 plan wideo (scena 8 filmu = dawna scena 6, UJ9, Centrum PSE, T−9)
Stan 2026-12-11. Nic nie wygenerowano (0 USD). Karta `KARTY_UJEC_scena6.md` (nie `scena8`: to scena 9). Spec: `media/E01_sc8/spec_sc8_flash480.json`, prompty w polu `prompt_en`. Flash 480p, bez dźwięku z generatora.

| Ujęcie | s | Okno ust (s klipu) | Klatki |
|---|---|---|---|
| 01 | 4 | - | S |
| 02 | 8 | dyżurna 1,50-5,03 | S |
| 03* | 7 | - | S+K |
| 04 | 5 | Marta 1,49-2,72 | S |
| 05 | 9 | - | S |
| 06 | 11 | Marta 1,51-1,94 | S |
| 07* | 6 | Marta 1,51-3,48 | S |
| 08* | 5 | - | S+K |
| 09 | 4 | Tomek 1,47-2,10 | S |
| 10 | 8 | Marta 1,50-7,65 | S |
| 11/12 | 7 | Tomek 3,00-5,26 | S |
| 13* | 6 | Marta 1,47-3,50 | S |
| 14* | 6 | - | S+K |
| 15 | 4 | - | S |
| 16 | 4 | - | S |
| 17 | 4 | - | S |

Razem 98 s generowania, 88,83 s na ekranie. S = START, K = KONIEC, * = ujęcie ryzykowne (ruch lub dwie klatki).

## Bramka klatek
`bramka_klatek.py` zna teraz wszystkie 19 klatek sc. 8: 17 z `SC8_ZAMKNIECIE.md` (werdykt, nazwa pliku, rola, pełny SHA-256) i UJ9-15, UJ9-17 ze STATUS. Klatka spoza listy, zmieniony plik, FAIL albo zła suma daje odmowę (kod 2) przed siecią. Kontrole sc. 7 i ECHO-263 bez zmian. Spec: 16 z 16 gotowych. Testy bez sieci: `test_sc8.py` (25) i `test_bramka_klatek.py` (30) przechodzą.

## Dźwięk
Miks v3, mowa −20,29 LUFS, szczyt −2,5 dBTP. Wszystkie 8 nagrań i 6 efektów istnieje. Głosy polskie (Marta, Tomek, dyżurna); Very w tej scenie nie ma. Okna z karty; w UJ9-07, 09, 13 różnią się od osi o 0,07-0,10 s (w tolerancji pomiaru).

## Zmiany
Prompty UJ9-03 i 04 skrócono z 721 i 709 do 649 i 637 słów (limit 650).

## Ryzyka i blokady
- UJ9-09: „Co?” Tomka to nagranie tymczasowe z sc. 3 (pytanie 2).
- UJ9-14 KONIEC: EVAL dotyczy r1_lokalny, obowiązuje r2_lokalny.
- Napis „T−9”: karta bez położenia; przyjęto lewy dolny róg.
- Decyzja o wariancie kosztu (pytanie 1).
