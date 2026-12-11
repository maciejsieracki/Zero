# Raport montażu sceny 7 v4 (zastępcze UJ8-09)

Operator, 0 USD, bez API. Niezatwierdzone do czasu Evaluatora i FC (ECHO-314). V1-v3 nietknięte.

## Pliki
Film `montaz/E01_SCENA07_v4_zastepcze_UJ8-09.mp4` (16,5 MB); podgląd `media/E01_ADAM_do_testow/E01_SCENA07_ADAM_podglad_v4_zastepcze_UJ8-09.mp4` (ta sama treść). Oś: `montaz/os_montazu_sc7_v4.json`; skrypty `lokalne_poprawki_sc7_montaz_v4.py`, `zloz_sc7_v4.py`, `pomiar_montazu_sc7_v4.py`.

## Zmiany
- UJ8-02_r2, UJ8-29_r2: pliki generatora bez zmian.
- UJ8-03 (lokalny v1): r3 przycięte od klatki 36, bo usta Very ruszają od 3,0 s klipu (nie od 1,5 s), czyli od 9,5 s osi = start P2-001 (różnica 0). Ruch ust kończy się w klatce 206 (8,67 s); od 15,125 do 19,0 s cięcie na Marka słuchającego (UJ8-10, klatki 192-264, nieużyte w osi, x1,27), powrót do Very po końcu mowy (18,91 s). Głos ciągły.
- UJ8-18 (lokalny v2): twarde cięcie 88,667 s, hold 1,67 s (v1: 2,6 s). Uderzenie zamknięcia drzwi przesunięte o -0,91 s na cięcie, ogon otwarcia po cięciu wyciszony.
- UJ8-30 (lokalny v1): r2 klatki 0-22, potem zbliżenie Very z UJ8-26 (klatki 0-31, przenikanie 5 kl., 86-120 x1,3). R3 odrzucone.
- Śmiech Agi: fragment pliku 1,5-3,5 s od otwarcia ust (UJ8-28, klatka 133 = 138,333 s), drugi wybuch 0-1,0 s, +6 dB, wygasa naturalnie do 141,23 s (v3: 141,29 s, ciszony). Bez ciszy cyfrowej.
- Reszta jak v3.

## Offsety i pomiary
Offsety P2-002 +0,125, 007 +0,52, 008 +0,48, 009 -0,22, 015 -1,125 jak v3; P2-001 0. UJ8-02, 29, 30 bez kwestii.
- Obraz 147,792 s (3547 kl.) = audio. Kolejność P2-001..018 zachowana.
- Mowa −20,4 LUFS (cel −20,5 ±1), całość −21,7 LUFS, TP −1,3 dBFS, 0 próbek ≥0,999. Cisza poniżej −60 dB: 0,34 s na starcie.
- Szwy 28 jak v3 plus nowe cięcia: 15,125; 19,0; 88,667; 144,75 s i przenikanie 145,875 s.

## Kompromisy
1. UJ8-03: usta Very zasłonięte od 8,67 s; Marek ze wstawki siedzi w cieplejszym świetle z lampą (stoi w ujęciach przy tablicy); pisanie „o”, strzałki i ptaszka ukryte pod wstawką.
2. UJ8-30: uśmiech to wstawka zbliżenia, nie nowe ujęcie; zmiana kadru ze średniego na zbliżenie, łyżka uniesiona, usta lekko rozchylone; klatki 86-120 UJ8-26 powtórzone (pierwszy raz 127 s). Uśmiech r2 w planie średnim ledwo czytelny.
3. UJ8-18: twarde cięcie, Vera znika; dźwięk zamknięcia na cięciu, ale pierwsze kliknięcie klamki ok. 0,3 s przed ręką na klamce; hold 1,67 s.
4. Śmiech tymczasowy; wymaga odsłuchu właściciela.

## Testy
`zloz_sc7.sh --dry-run` (MAPOWANIE v4) kod 0; `macierz_zaleznosci.py check` DIFF RAZEM = 0; `skan_zestawu.py` kod 0.
