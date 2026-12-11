# Raport: scena 13 „To było moje.” (ECHO-359, P10=B)

Koszt: 0 USD. Nowego nagrania nie generowano (osobny płatny operator, po tej edycji).

## Diff scenariusza (`scenariusze/ZERO_mini_serial_E01_ADAM_rev.md`)
- l. 1778: `  Moje.` → `  To było moje.`
- l. 1780: `Jedno słowo.` → `Jedno zdanie.`
- Przypis (l. 1766) i teksty sceny 9 bez zmian. Kopia oryginału: `scenariusze/_kopie_przed_ECHO-359/`. `MANIFEST.sha256` zaktualizowany (`sha256sum -c` OK).

## Zmienione pliki
- `docs/produkcja/wideo/KARTY_UJEC_P4.md` (UJ15-12: okno ust 1,00–2,20 s, wydech 2,2–3,5 s, cisza 3,5–5,0 s; wdech ok. 0,6 s leży przed oknem, więc bez zmiany; klip 5 s i montaż 4 s bez zmian)
- `docs/produkcja/audio/E01_elevenlabs_kwestie.txt` (blok E01-P4-001: tekst, cel 1200 ms, okno)
- `docs/produkcja/audio/E01_elevenlabs_instrukcja.md`
- `docs/produkcja/wideo/E01_ujecia_dopasowane_do_audio.md` i `.json` (okno 1,0–2,2)
- `docs/produkcja/wideo/AUDYT_czasow_dialogow_E01.md` (l. 218: stary pomiar oznaczony nieaktualny)
- `media/elevenlabs_nowe/spec_tts_E01_brakujace.json` (tekst, cel; JSON poprawny)
- `scenariusze/MANIFEST.sha256`, ta kopia i raport

## Uwagi
- Długość 1,2 s to SZACUNEK; zmierzyć po nowym nagraniu.
- Audiobook nieaktualny, nieaktualizowany (ECHO-321).
- Poza zakresem, nadal ze starym tekstem: `E01_inwentarz_audio.*`, `E01_czasy_realne.*` (opisują stary plik „Moje.”).

## Testy
- `python3 -I narzedzia/macierz_zaleznosci.py check`: DIFF RAZEM = 0.
- `python3 -I narzedzia/skan_zestawu.py`: exit 0.
- `media/E01_wspolne/test_bramka_klatek.py`: BŁĄD dla UJ8-02 (SHA klatki sceny 7), niezwiązany ze zmianą; nie ruszano.
