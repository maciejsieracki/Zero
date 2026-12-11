# Raport: dogranie sc. 7 (ECHO-374, ECHO-375)

Po operatorze, niezatwierdzone. 0 USD, bez API. Spec (dry-run, limit 500 kredytów, max 3 próby): `media/elevenlabs_nowe/spec_tts_E01_sc7_dogranie.json`.

## A. „Już widzę” → „Już wiem”
Tylko te dwa słowa (P2-014, Marek, UJ8-23). Scenariusz l. 1334; kopia w `scenariusze/_kopie_przed_ECHO-374/`, MANIFEST zaktualizowany. Zmienione: karty UJ8-23 (kopia `_kopie_przed_ECHO374_KARTY/`), UJ08_blok_p2, plan audio (kwestie, instrukcja, inwentarz, czasy realne), spec TTS, AUDYT (stary pomiar nieaktualny). Cel pełnej kwestii ok. 1100 ms (7→6 sylab, SZACUNEK). Audiobook nieaktualny, bez zmian (ECHO-321). Bez zmian: historyczne raporty, osie audio v1-v6, spec wideo.

## B. Pomiary
„Ok. 1:16” = **P2-010** „Jest późno. Jutro o ósmej…”, UJ8-16 (74-81 s; v12 tak samo). Usta (klatki, ruch co 3 kl., ±0,06 s) otwarte tylko 1,58-2,70 s klipu, potem zamknięte do końca; mowa 75,30-78,52 s. Innych rozjazdów >0,2 s w sc. 7 nie znalazłem (reszta ≤0,16 s).

| Kwestia | Ujęcie | Rozjazd (start/koniec) | Okno ust v12 | Cel |
|---|---|---|---|---|
| P2-010 | UJ8-16 | −0,28 / +1,82 s | 75,58-76,70 | decyzja (wariant A/B/C w spec): 15 sylab nie mieści się w 1,1 s |
| „Już wiem.” | UJ8-23 | +0,02 / −0,28 s | 109,69-110,56 | 870 ms ±60 |
| P2-015 Aga | UJ8-25 | 0 / −0,27 s | 117,63-121,54 | 3900 ms ±150 (nowy głos) |
| P2-017 Aga | UJ8-27 | niemierzalny | 128,01-130,67 (z mowy) | 2600 ms ±200 (nowy głos) |

Głos Marka: ten sam, 0,5/0,75.

## C. Głos Agi (ECHO-375)
Kwestie Agi w sc. 7: P2-015, P2-017 (w „Jutro park. Obiecuję.” mówi Marek). Wariant A: ten sam głos, stabilność 0,65, podobieństwo 0,8, znacznik wyraźnej dykcji. Wariant B (po odsłuchu i zgodzie): nowy opis głosu, dziecko przedszkolne, czysta dykcja, bez seplenienia.

## D. Ujęcie „Jutro park, obiecuję”
v11b/v12: UJ8-27 (126,5-131,5 s v12) Vera przy garnkach w każdej klatce; **UJ8-28 (131,5-138,5 s; v11b 132,8-139,8 s) Vera nieobecna w całym klipie**; UJ8-29 (od 138,5 s) wraca. Odstęp to 7 s, nie sekunda. Aga mówi w UJ8-27 (plan ogólny, usta niemierzalne); w zbliżeniu UJ8-28 mówi Marek (usta 134,33-135,29 i 136,17-136,83 s). Naprawa = nowy klip UJ8-28 (ECHO-372 P25 = B); P2-017 nagrać po nim.

Testy: macierz DIFF RAZEM=0; skan zestawu exit 0.
