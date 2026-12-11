# RAPORT MONTAZ SC8 (Operator, 0 USD)

Film niezatwierdzony (ECHO-314). `montaz/E01_SCENA08_v1_z_dzwiekiem.mp4` (11,0 MB, 85,79 s, SHA-256 a27c91655b82b8…), podgląd `_podglad.mp4` (5,3 MB, kopia w `media/E01_ADAM_do_testow/`). Skrypty w `montaz/`; audio i oś v4 w `media/audio_scen/E01/`.

## Naprawy
- UJ9-05: sklejka klatek 0-110 i 182-216, 6,083 s, `UJ9-05_lokalny_v1.mp4` + `.meta.json`. Oś znosi skrócenie (w klipie brak kwestii i efektów), scena krótsza o 2,92 s. Szew to cięcie proste z widocznym ruchem głowy (najlepsza para).
- „Co?” Tomka = `E01-S06-005_v2.mp3`, w miksie +9,9 dB, −20,5 LUFS.

## Offsety (start kwestii = pierwsza klatka z ruchem ust)
| Kwestia | okno karty | ruch ust | zmiana s | uwaga |
|---|---|---|---|---|
| 001 UJ9-02 | 1,50 | 1,67-3,85 | +0,17 | „Numer trzy” bez ruchu ust |
| 002 UJ9-04 | 1,49 | 2,96-4,9 | +1,47 | |
| 003 UJ9-06 | 1,51 | 4,25-4,9 | +2,74 | w oknie karty usta zamknięte |
| 004 UJ9-07 | 1,51 | 1,17-2,4 | −0,34 | ostatnie 0,7 s mowy bez ruchu ust |
| 005 UJ9-09 | 1,47 | 2,25-2,72 | +0,78 | |
| 006 UJ9-10 | 1,50 | 1,21-7,7 | −0,29 | |
| 007 UJ9-11/12 | 3,00 | 2,04-4,45 | −0,96 | |
| 008 UJ9-13 | 1,47 | 2,54-3,35 | +1,07 | mowa do 4,45, twarz odwrócona |

Zmieniłem też cięcia: UJ9-09 do 2,917 s (usta wypadały za dawnym cięciem), UJ9-10 od 0,667, UJ9-11/12 od 0 do 4,75, UJ9-13 od 2,208; przerwy 005→006 i 007→008 mają 0,82 i 0,84 s (≤1 s). Efekty przesunięte do obrazu (słuchawka, krzesło).

## Pomiary
- Obraz = audio = 85,792 s (2059 kl., 854x480, 24 kl./s); opóźnienie film/miks 0 ms.
- Mowa na oknach −20,1 LUFS (kwestie −20,5; 003 i 008 celowo −22,0), całość −25,0 LUFS, TP −2,2 dBTP, przesterów 0, średnia −29,7 dB.
- Kolejność 001-008 zgodna, bez nakładania; przerwy 12,8; 11,2; 7,5; 10,2; 0,82; 2,6; 0,84 s.
- Luki poniżej −50 dBFS ≥0,3 s: początek i ostatnie 3,5 s (zanik muzyki).
- Ruch ust wykryty od nowa na klatkach filmu: różnica startu ≤0,02 s we wszystkich kwestiach.
- Napis „T−9” jak w planie; dialog polski, bez napisów.

## Testy
`test_sc8.py`, stary i nowy dry-run montażu: OK; `macierz_zaleznosci.py check`: DIFF RAZEM = 0; `skan_zestawu.py`: kod 0.

## Do decyzji
Rytm skróconej sceny i nowe cięcia; braki ruchu ust w 001 i 004 zostają.
