# RAPORT FALA mieszana r2 (Operator platny)

Seedream 5.5, selekcja `--tylko` po ID, `--fix-z G`. Kandydaci do EVAL, nie przyjete. Klucz tylko Bearer proxy-injected. Bledow wywolan 0, bez obejsc. Licznik nie resetowany.

| Klatka | Plik (wyniki/przejecie/) | Runda | USD | SHA-256 |
|---|---|---|---|---|
| UJ9-03 KONIEC | UJ9-03_KONIEC_5.5_r1.png | 1/3 | 0,059 | 3a86df0e37e8bb891b3ed671e5a09c506fa344b912735fe82a54db7e3a1191ad |
| UJ8-07 KONIEC | UJ8-07_KONIEC_5.5_r2.png | 2/3 | 0,059 | de04a822e40129c68e61e6261e3826687cdc7ff60a0732c1d3c258903fa49bb6 |
| UJ9-02 START | UJ9-02_START_5.5_r2.png | 2/3 | 0,051 | e7203ccbeb145b7fe029a89cbf810fd779fb069eb52a07d8ad8e9309a3354362 |
| UJ9-16 START | UJ9-16_START_5.5_r2.png | 2/3 | 0,059 | c28690cc3abd57f3be2c8e80f2a5434cf26dccd87abc9d888b2d4e5ea11c2748 |

Suma: 0,228 USD. Rejestr 10,276 -> 10,504 USD (bez limitu).

Uwagi: UJ9-03 KONIEC uzyl `--przyjeta UJ9-03_START=wyniki/przejecie/UJ9-03_START_5.5_r1.png`; UJ8-07 KONIEC uzyl `--przyjeta UJ8-07_START=wyniki/przejecie/UJ8-07_START_5.5_r2_lokalny.png`. Prompt UJ9-03 KONIEC nie zawiera zadnej wzmianki o kartce (brak slow paper/note/sheet), czyli nie wie o uwadze EVAL (biala kartka na styku konsol; karta: bez kartki). Wygenerowano mimo to, do oceny Evaluatora.

Nie generowano: UJ8-09, UJ8-17, UJ9-04/05/06/07/14 ani innych klatek.

## Kontrole
- SHA-256 4 plikow = rejestr (4/4 zgodne).
- `macierz_zaleznosci.py check`: DIFF RAZEM = 0.
- `skan_zestawu.py`: blad 0.
- Obrazow nie oceniano; nic nie opublikowano.
