# Raport montażu sceny 7 v6 (zastępcze UJ8-09)

Operator, 0 USD, bez API, bez nowych generacji. Niezatwierdzone do czasu Evaluatora i FC (ECHO-314). V1-v5 nietknięte.

## Pliki
Film `montaz/E01_SCENA07_v6_zastepcze_UJ8-09.mp4` (16,7 MB, 147,792 s); kopia `media/E01_ADAM_do_testow/E01_SCENA07_ADAM_podglad_v6_zastepcze_UJ8-09.mp4` (ten sam SHA-256). Oś `os_montazu_sc7_v6.json`; skrypty `lokalne_poprawki_sc7_montaz_v6.py`, `zloz_sc7_v6.py`, `pomiar_ust_p2_002_v6.py`, `pomiar_montazu_sc7_v6.py` (+ JSON); klip `wideo/UJ8-04_r2_lokalny_v1.mp4`.

## Poprawka (tylko P2-002)
Usta Marka zamknięte przy mowie: pomiar crop ust potwierdził 24,2-25,9 s i 26,8-27,75 s. Zasłonięto je wstawkami Very (słucha, usta zamknięte, profil zwrócony ku Markowi, światło jak w UJ8-03) z nieużywanych podejść UJ8-03_r2 i UJ8-03:
- A: 24,167-25,917 s (1,75 s), cięcie w pauzie fraz;
- B: 26,75-27,792 s (1,04 s), powrót do Marka na otwarciu ust.
Marek widoczny między wstawkami 0,83 s i potem. Tablica widoczna w tle, jak w UJ8-03.

## Pomiary (v5 → v6)
Mowa przy zamkniętych ustach (±0,2 s, tylko klatki z Markiem): 2,83 s → 0,21 s (przejścia ruchu ust); usta otwarte bez mowy 0 s. Obraz różni się od v5 tylko w 67 klatkach wstawek (PSNR reszty ≥ 40 dB). Audio identyczne z v5 (różnica 0): mowa −20,29 LUFS, całość −21,7 LUFS, TP −1,3 dBFS; obraz = audio, 3547 kl.; kolejność P2-001..018; napis, drzwi, śmiech bez zmian.

## Ryzyka
Wstawka A zbliżona pozą do Very w 8,0 s; Vera w profilu patrzy ku tablicy; brak zbliżeń Very w innych ujęciach.

Testy: `zloz_sc7.sh --dry-run` (mapowanie v6) kod 0; macierz DIFF RAZEM = 0; skan kod 0.
