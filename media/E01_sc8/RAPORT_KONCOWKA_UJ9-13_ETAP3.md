# Raport: końcówka UJ9-13, etap 3 (ECHO-384/386): retusz v2 klatki startowej kl1438

Status: **klatka v2 gotowa do EVAL**. Klip niewygenerowany, żadnych wywołań płatnych, koszt 0,00 USD z limitu 1,30 USD.

## Klatka v2 (lokalny, bez sieci, bez inpaintu; ostatni retusz lokalny wg BG-016)
- Wejście: `UJ9-13_v8_kl1438_pierwsza_Marta.png`, SHA c61c2af9…abc33c (zgodny).
- Wynik: `klatki_koncowka/UJ9-13_START_kl1438_lokalny_v2.png`, SHA-256 523f853936a36df4ab93bc6884c1032b142020f50589d865177e89648c6fb471; maska i `.meta.json` obok; podgląd `PODGLAD_UJ9-13_kl1438_przed_po_v2.png`; skrypt `retusz_UJ9-13_kl1438_v2.py`.
- **0 pikseli zmienionych poza maską** (maska 11238 px).

## Zmiany względem v1 (wady z EVAL/FC)
1. Usunięty tylko operator (głowa, tułów, ręka, nogi, buty). Krzesło zostaje puste, z podłokietnikiem, kolumną i kółkami; nie ma już łukowatego śladu.
2. Tło za prawym monitorem: monitor dokończony odbiciem sąsiednich wierszy (prawa ramka, ekran), tło obok z interpolacji wierszowej; bez mglistej łaty.
3. Krawędź blatu: jedna linia o zmierzonym nachyleniu, z antyaliasingiem; powierzchnia z delikatną zmiennością, smuga słońca zanika w prawo.
4. Klawiatura: przedłużona kopią klawiszy, skośny koniec z cienką krawędzią.

## Dry-run
`dryrun_UJ9-13_koncowka.py`: identyfikator modelu zastąpiony nazwą opisową (pole `model` bez zmian w strukturze). Uruchomiony dla v2: `UJ9-13_klip_r4_DRYRUN_v2.json`, 0 USD, plan 3 x 0,405 = 1,215 USD.

## Ocena własna i ryzyka
Przy normalnym podglądzie operator niewidoczny. Przy jasności x3 blat pozostaje dość gładki, koniec klawiatury i tło za monitorem są proste. Jeśli EVAL = FAIL: **propozycja** edycji Seedream do 0,20 USD (nie wywołana). Wpisów odbioru w `bramka_klatek.py` nie dodano; spec nadal wskazuje starą klatkę.

Kontrole: macierz DIFF RAZEM = 0, skan_zestawu exit 0.
