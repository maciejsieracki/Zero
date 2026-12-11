# RAPORT MONTAZ SC9 V1 (Operator, 0 USD)

Film NIEZATWIERDZONY (ECHO-314): wymaga Evaluatora i FC. `montaz/E01_SCENA09_v1_z_dzwiekiem.mp4` (4,7 MB, 57,000 s, 1368 kl., 854x480, 24 kl./s), podgląd `media/E01_ADAM_do_testow/E01_SCENA09_ADAM_podglad_v1.mp4` (kopia, 4,7 MB). SHA-256 filmu zaczyna się od 82009b4902e0.

## Ważne: dźwięk NIE jest kompletny
Scena 9 nie ma mowy (0 kwestii, okien ust brak), więc „Vera mówi” i poziom mowy −20,5 LUFS nie dotyczą tej sceny. Jedyny istniejący plik to cisza cyfrowa (`E01_SCENA09_dialog_v1`, 57,000 s). Niczego nie generowałem (płatne). Brakuje nagrań (wg spec, „dzwiek_zdarzenia”):
- tło pokoju + odległe miasto: UJ13-01, 02, 03, 05, 06, 10; samo miasto, wyraźniej: UJ13-11; cisza pokoju: 04, 07, 08, 09, 12;
- klik touchpada UJ13-01 (1,5 s, tylko jeśli klik widoczny); oddech UJ13-03 (12,5 s); wdech UJ13-08 (31,3 s, opcjonalnie);
- szelest papieru UJ13-05 (20,5 i 22,7 s); podniesienie telefonu UJ13-06 (24,8 s); stuk telefonu UJ13-09 (obecnie 40,7 s po poprawce); przesunięcie krzesła UJ13-10 (43,3 s);
- muzyka: decyzja techniczna sprzeczna (ECHO-171 Q18 B: tak; opis muzyki: nie), brak pliku.
Do dodania w v2 przez skrypt miksu (nie powstał, bo nie ma wejść).

## Zastosowane
- UJ13-09: stopklatka startu 0,25 s i obcięcie ogona 0,25 s (długość 7,0 s bez zmian); lądowanie telefonu ok. 4,5 s zamiast 4,25 s. Mała korekta dłoni trwa do ok. 6,5 s.
- Nakładki w montażu: TE01 (UJ13-02, pas nagłówka), TE02 i TE03 (UJ13-04, 0-3 s i 3-6 s, obrócone wzdłuż linii), TE04 „Aga” (UJ13-07, pusty pasek pod zdjęciem, czytelna). Napis „T−8” 0,2-3,5 s (karta: tak). UJ13-05 i 10 bez zmian.
- **UJ13-06: oryginał (FAIL, zdublowany telefon, widoczny ekran) jako zastępczy.** Przebudowa po `UJ13-06_r2.mp4`: skopiować `montaz/mapowanie_klipow_sc9_v1.json` do `..._r2.json`, wpisać `"UJ13-06": "UJ13-06_r2.mp4"` i uruchomić `MAPOWANIE=media/E01_sc9/montaz/mapowanie_klipow_sc9_r2.json WYNIK=media/E01_sc9/montaz/E01_SCENA09_v2_z_dzwiekiem.mp4 bash media/E01_sc9/montaz/zloz_sc9.sh` (długość r2 4 s, wzięte 3 s; `--dry-run` sprawdza wejścia).

## Pomiary (`montaz/pomiar_sc9_v1.py/.json`)
- Obraz = audio = 57,000 s (różnica 0); kolejność UJ13-01..12 poprawna; cięcia na klatkach 96, 192, 336, 480, 576, 648, 744, 864, 1032, 1200 (twarde, zmiana planu; różnica klatek 28-69 wobec mediany 0,1-0,3).
- LUFS całości −70 (podłoga pomiaru), TP −inf, max −91 dB: cisza, wymóg „volumedetect > −60 dB” NIE spełniony do czasu dodania warstw.
- Mowa: n/d. Ust vs mowa ±0,2 s: n/d (usta zamknięte wg EVAL, brak kwestii).

## Testy
`macierz_zaleznosci.py check`: DIFF RAZEM = 0; `skan_zestawu.py`: kod 0 (potwierdzone po montażu). Pliki `*.task.json` nie commitowane.
