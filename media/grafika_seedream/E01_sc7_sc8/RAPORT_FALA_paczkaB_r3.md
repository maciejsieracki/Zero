# RAPORT FALA paczka B, r3 (Operator platny)

Seedream 5.5, selekcja `--tylko` po ID (3 klatki), prompty z RAPORT_PROMPTY_B_r3 (c3f1e81). UJ8-15_KONIEC z `--przyjeta UJ8-15_START=wyniki/przejecie/UJ8-15_START_5.5_r1.png`. Kandydaci do EVAL, nie przyjete. Licznik nie resetowany. Bledow wywolan 0, bez obejsc. Klucz tylko Bearer proxy-injected.

| Klatka | Plik (wyniki/przejecie/) | Runda | USD | SHA-256 (pelny) |
|---|---|---|---|---|
| UJ8-04 START | UJ8-04_START_5.5_r3.png | 3/3 (ostatnia) | 0,059 | 2bbe7a4c0c570e8e0895ca6dfbf2093e95748916327ecc0d4aa36b46dad1f34b |
| UJ8-08 START | UJ8-08_START_5.5_r3.png | 3/3 (ostatnia) | 0,067 | 6b774eb84b7af1684e36bc308d99992c900c51fef46ac1dabab9aa5d3796f314 |
| UJ8-15 KONIEC | UJ8-15_KONIEC_5.5_r1.png | 1/3 | 0,059 | 2a42d1cff86c87a5c9694c569f59f5ded07a98fef53bf12038fa50fff818c6b6 |

**Suma kosztu: 0,185 USD** (rejestr 9,796 -> 9,981 USD, bez limitu).

UJ8-04 i UJ8-08: po tej fali kolejnych prob nie ma (licznik 3/3).

## Kontrole
- SHA-256 3 plikow = rejestr (3/3 zgodne); licznik zapisany.
- `macierz_zaleznosci.py check`: DIFF RAZEM = 0.
- `skan_zestawu.py`: blad 0.
- Nie generowano: UJ8-09, UJ8-17, UJ8-07 KONIEC ani innych klatek.
- Obrazow nie oceniano; nic nie opublikowano na zewnatrz.
