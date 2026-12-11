# RAPORT FALA paczka E r1a (Operator platny)

Seedream 5.5, selekcja `--tylko` po ID (UJ9-01_START, UJ9-02_START, UJ9-16_START), `--fix-z G`, bez `--przyjeta` (kod dopuscil, zadna bramka nie obejsta). Kandydaci do EVAL, nie przyjete. Klucz tylko Bearer proxy-injected. Bledow wywolan 0.

| Klatka | Plik (wyniki/przejecie/) | Runda | USD | SHA-256 |
|---|---|---|---|---|
| UJ9-01 START | UJ9-01_START_5.5_r2.png | 2/3 | 0,067 | 9678b8aa59d8bfef392595786ba0358af4d73bed3bd3dbee6700d608a226ca28 |
| UJ9-02 START | UJ9-02_START_5.5_r1.png | 1/3 | 0,051 | c0f1737cc38ae28d797a08867bae38eae6916cfbe26444608213ce372f6dcb4a |
| UJ9-16 START | UJ9-16_START_5.5_r1.png | 1/3 | 0,059 | 3d07a6de4a24d45c274c9faacf44b1c6738f9c5ca74218a63a04373b3a43cd65 |

Suma: 0,177 USD. Rejestr 10,099 -> 10,276 USD (bez limitu). Licznik zapisany, bez resetu.

Uwaga: UJ9-01 ma w liczniku wczesniejsza probe pilotowa (5.5, pilot v1, 0,067 USD), wiec kod nadal numeruje te generacje jako runda 2/3 (zostaje 1 runda). Nie zerowano.

Ryzyka z przegladu BDE (do oceny Evaluatora, nie oceniano): UJ9-01 prompt 649 slow (limit 650); UJ9-02 wycinek referencji maly, pokazuje kilku operatorow, a prompt mowi o dokladnie dwoch.

## NIE wygenerowano (poza zakresem lub zablokowane)
- UJ9-08_START: czeka na przyjecie UJ9-01_START i UJ9-03_KONIEC.
- UJ9-08_KONIEC, UJ9-09_START, UJ9-11-12_START: czekaja na UJ9-08_KONIEC / UJ9-08_START (lancuch zaleznosci).
- Paczki A-D, UJ8-09, UJ8-17: poza zleceniem.

## Kontrole
- SHA-256 3 plikow = rejestr (3/3 zgodne).
- `macierz_zaleznosci.py check`: DIFF RAZEM = 0.
- `skan_zestawu.py`: blad 0.
- Obrazow nie oceniano; nic nie opublikowano.
