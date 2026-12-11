# RAPORT SC9 RUNDA P1 (ECHO-297/298/302/303), Operator płatny

Cztery klatki sc. 9, po jednej płatnej rundzie (Seedream 5.5). Nowe pliki `_v3`/`_v2`, stare nietknięte. Obrazów nie oceniam: dalej niezależny Evaluator i FC.

| Klatka | Zastrzeżenie (FC_SC9_r1) | Zmiana w prompcie | Plik | USD | Licznik |
|---|---|---|---|---|---|
| B2 v2 | brak stosu książek, biurko dłuższe niż w bazie v5 | dodany stos książek na podłodze, biurko krótsze | `E01_SC09_BAZA_widok_z_naroznika_v3.png` | 0,051 | 2→3/3 |
| UJ13-01 | plan szeroki, dłonie zamienione | kamera bliżej (plan średni), bliższa dłoń płasko, dalsza na touchpadzie | `E01_SC09_UJ13-01_start_v2.png` | 0,059 | 1→2/3 |
| UJ13-06 | wzrok poziomo, telefon przy bliższej dłoni | wzrok na laptop, telefon przy prawej (dalszej) dłoni | `E01_SC09_UJ13-06_start_v2.png` | 0,059 | 1→2/3 |
| UJ13-10 START | Vera ok. połowy wysokości kadru | kamera dalej, postać ok. 1/3 wysokości | `E01_SC09_UJ13-10_start_v2.png` | 0,059 | 1→2/3 |

Koszt serii: 0,228 USD (4 wywołania). Rejestr łącznie 13,453 USD. Każdy plik ma `.meta.json` (wejścia z SHA, SHA promptu, koszt); SHA plików = rejestr.

## Metoda
- Skrypt: `zlecenia_sc9_runda_p1.py` (korzysta z definicji i bramek `fala_q106_b1b2_sc9.py` bez zmian: limit 650 słów, limit 3 rund, brak nadpisywania). Prompty: 435, 523, 389, 528 słów.
- Pierwsze wejście każdego promptu: obraz obowiązującej wersji, rola „zachowaj pokój, postać i rekwizyty, zmień tylko wymienione”. B2: drugie wejście baza v5 (stos, długość biurka); UJ13: referencje twarzy Very bez zmian.
- Wg WYBORY_TRWALE (ECHO-290/291) kadr, wzrok, gest i skala są pomijalne; runda wykonana na wyraźne polecenie (ECHO-297).

## Uwagi
- B2 v3 to nowa baza: klatki z B2 (UJ13-01, -03, -06, -08) wymagałyby ponownej oceny spójności, jeśli v3 zastąpi v2.
- UJ13-10 START zależy od KONIEC (czeka formalnie); zmiana skali START przenosi się na KONIEC.
- Wyczerpany licznik: B2 (3/3). `test_zlecenia_G.sh` nie uruchamiany.
- Blokady: brak. Nic nie publikowano.
