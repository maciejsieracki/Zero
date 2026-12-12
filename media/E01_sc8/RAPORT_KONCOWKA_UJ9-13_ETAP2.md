# Raport: końcówka UJ9-13, etap 2 (ECHO-384/385/386): klatka startowa i dry-run klipu

Status: **klatka gotowa do EVAL**. Klip NIE wygenerowany, żadnych wywołań płatnych. Koszt rzeczywisty: 0,00 USD z limitu 1,30 USD (rejestr wydatków: brak wpisów ECHO-384).

## 1. Klatka startowa (retusz lokalny, 0 USD)
Wejście: `klatki_koncowka/UJ9-13_v8_kl1438_pierwsza_Marta.png`, SHA c61c2af9…abc33c (zgodny).
Wynik: `klatki_koncowka/UJ9-13_START_kl1438_lokalny_v1.png`, SHA-256 fd8f1355cd51a6b071d83b8f12fb623dc0a3af50c5b1385e13dbae63589a27e0, 854x480 (jak v8).
Zrobiono: usunięty operator i krzesło przy lewym biurku; blat ciągły, telefon na lewym końcu (nietknięty), przedłużone ekrany i podłoga pod blatem. Marta i reszta klatki bez zmian.
Maska i `.meta.json` (SHA wejścia, wyniku, maski; **0 pikseli zmienionych poza maską**). Podgląd: `PODGLAD_UJ9-13_kl1438_przed_po_v1.png`. Skrypt: `retusz_UJ9-13_kl1438.py`.

Uwagi dla Evaluatora (wady znane): przedłużony blat jest gładszy niż reszta; tło za prawym monitorem to rozmyta mgiełka (inpaint), bez drobnych szczegółów. Jeśli EVAL = FAIL, następna ścieżka to edycja Seedream do 0,20 USD.

## 2. Dry-run klipu (bez sieci)
`dryrun_UJ9-13_koncowka.py` -> `klatki_koncowka/UJ9-13_klip_r4_DRYRUN_v1.json`.
- Seedance Flash 480p, 6 s, ratio adaptive, bez audio w modelu. Start = klatka powyżej, koniec = `UJ9-14_START_5.5_r1_lokalny.png` (SHA 8346eb20…, kopia pod nazwą z rolą: `UJ9-13_KONIEC_eq_UJ9-14START.png`).
- Ruch: Marta stoi, mówi w oknie 0,38-1,28 s (v8 „Pewnie zakłócenia.” 60,3-61,2 s; „Tak.” 59,3-59,8 s jest przed klipem), potem jeden ciągły marsz w lewo 1,9-5,6 s, stop 5,6-6,0 s.
- Koszt: 0,405 USD/rundę, max 3 rundy = 1,215 USD (limit 1,30).

## Ryzyka i warunki przed klipem
1. Bramka: wpis ODBIORY `UJ9-13 start` wskazuje starą klatkę r2 (z operatorem). Po EVAL trzeba dodać odbiór nowej klatki (rola `_START` w nazwie jest) i odbiór `koniec` (plik `_KONIEC_`). Generator `--generuj` czyta `first_frame` ze spec: wymaga zmiany spec na nowe pliki, inaczej wyśle starą klatkę.
2. Zmiana kadru: start to plan zbliżony (854x480), koniec to plan szerszy 16:9 z innej kamery; model musi zrobić płynne oddalenie. Główne ryzyko rundy 1.
