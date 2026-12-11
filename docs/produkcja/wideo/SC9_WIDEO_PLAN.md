# SC9 plan wideo (scena 9 filmu, dawna 8, Oslo)
2026-12-11, 0 USD, nic nie wygenerowano. Zakres: UJ13-01…12 (`KARTY_UJEC_scena8.md`). Wstawka T−7 (UJ10): osobny wsad. Prompty: `media/E01_sc9/spec_sc9_flash480.json`. Flash 480p, 61 s generacji, 57 s na ekranie.

| UJ13 | Gen. s | Montaż s | Co się dzieje | Dźwięk (poza tłem) |
|---|---|---|---|---|
| 01 | 4 | 0–4 | Vera czyta | klik opcjonalny |
| 02 | 4 | 0–4 | ekran, napis TE01 | – |
| 03 | 6 | 0–6 | twarz, oddech | oddech 4,5 s |
| 04 | 6 | 0–6 | wydruk, TE02, TE03 | – |
| 05 | 5 | 0–4 | dłoń chowa wydruk | szelest 0,5; 2,7 s |
| 06 | 4 | 0–3 | bierze telefon | uniesienie 0,8 s |
| 07 | 4 | 0–4 | ekran, TE04 | – |
| 08 | 5 | 0–5 | patrzy na zdjęcie | – |
| 09 | 7 | 0–7 | kciuk nie dotyka, telefon w dół | stuk 4,5 s |
| 10 | 5 | 0–4 | wstaje do okna (START+KONIEC) | krzesło 0,3 s |
| 11 | 4 | 0–3 | miasto za szybą | – |
| 12 | 7 | 0–7 | profil przy oknie | – |

## Klatki i bramka
13 klatek (12 START, UJ13-10 KONIEC) ma odbiór: wiersz `SC9_STAN.md`, wpisy ECHO w `DECYZJE.md` (zamknięcie ECHO-312), pełny SHA-256 równy plikowi i zapisowi w meta lub logu. Moduł `bramka_sc9.py` jest osobny; wspólnej bramki nie zmieniałem. `--generuj` wymaga jawnych ID i `--limit-usd`, odmowa (kod 2) następuje przed siecią. 34 testy bez sieci.

## Dźwięk i usta
Dialog: `E01_SCENA09_dialog_v1` (flac i mp3 są), 57,000 s, cisza, 0 kwestii. Okien ust brak. Brak stemu tła, muzyki i foley. Pliki `E01-S09-*` to dawna scena 9.

## Blokady
1. Brak zgody właściciela na kwotę.
2. Muzyka: pytanie 1.
3. UJ13-05 (EVAL FAIL) i UJ13-10 KONIEC (FC ZWROT) przyjęte decyzją ECHO-296 i ECHO-290: ryzyko wideo.
4. Skrypt montażu sc. 9 nie istnieje (po klipach); napis „T−8”: karta tak, film T−10 nie ma go.

## Niezgodności (zgłoszone, nic nie zmieniono)
- `UJ13_scena8.md`: Q-02 C (Vera szepcze po angielsku z norweskim akcentem) i Q-04 B (teksty EN) kłócą się z ECHO-319: pytanie 2.
- `MUZYKA_E01_opis_scen.md` i A07: bez muzyki; ECHO-171 Q18 B: muzyka.
- U04 L80: deszcz i tramwaj; scenariusz bez deszczu .
