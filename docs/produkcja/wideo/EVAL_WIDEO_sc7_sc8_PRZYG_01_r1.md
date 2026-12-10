# EVAL WIDEO-sc7-sc8-PRZYG-01 r1 (Operator 56573df)

**WERDYKT: FAIL (runda 2, wąski zakres: UJ8-10).** Wszystko liczyłem od zera własnym skryptem (`python3 -I`).

## Kryteria
1. TAK. Liczba ujęć według nagłówków sek. 4:
   - P2: 29 (UJ8-05/06 to jeden klip, sek. 0 w. 137);
   - scena6: 16 (UJ9-11/12, w. 251);
   - spec i oś dają tyle samo.
2. TAK. Oś out−in: 147,7917 i 88,8334 s, zgodne z `dlugosc_s`. A0.4: 147,793 i 88,834. Spec różni się o 0 klatek. „Generować” 172/98 s zgadza się z A0.4, nagłówkami i osią.
3. TAK formalnie: żadna klatka FAIL/BLOCK nie jest wejściem. Wymaganie 3 jest jednak naruszone (F1).
4. TAK. Oba `--dry-run` uruchomione bez sieci (`unshare -n`) kończą się kodem 0.
5. TAK. Macierz DIFF 0, skan 0.
6. TAK. Klucz tylko jako `Bearer proxy-injected`.
7. TAK. `urllib` jest importowany tylko w `generuj()`. Bez flagi i bez sieci skrypt kończy się kodem 0, a spec zostaje bajtowo bez zmian.

Pozostałe sprawdzenia:
- Allowlista: 10 plików, największy ma 111 KB.
- Raport: 398 słów, GOAL dosłowny.
- Wiek dziecka podany liczbą: brak.
- Koszt: 270 s × 0,0675 = 18,23 USD. Stawka z karty sek. 6, arytmetyka poprawna.
- Prompty, losowanie z ziarnem 20261210: UJ8-28, -19, -11, -17, -27, -09 oraz UJ9-05, -07, -17, -15, -02, -06. Kamera, akcja i okna z pauzami są zgodne z kartą.

## F1 (FAIL): UJ8-10 START oznaczona jako PRZYJĘTA
- STATUS (w. 25 i 132) podaje „brak eksportu UJ8-10”. W `media/grafika_api` nie ma EVAL ani FC eksportu v2.
- „Evaluator PASS, FC PASS” stoi tylko w `.md` i MANIFEST paczki dostawcy (16bddfd). To deklaracja dostawcy, a nie odbiór.
- Kanał orkiestratora b717f8d: „Teraz sprawdza go sesja weryfikacyjna”.
- Bajty zmieniono po rzekomym PASS (c04f983):
  - obecny SHA: `03f55740…`;
  - `SHA256SUMS`, MANIFEST i f128603 podają `eed8e95e…`;
  - `sha256sum -c` daje wynik FAILED.
- Skutek: przy `gotowy_do_generacji = true` bramka `--generuj` przepuściłaby płatną generację z niezweryfikowanych bajtów.

**Zakres r2:**
- W `zbuduj_spec_sc7.py` usunąć wpis `('UJ8-10','start')` z `PRZYJETE`, tak aby klatka miała status OCZEKUJE z placeholderem.
- Przebudować spec.
- W README sc7, raporcie i tabeli poprawić UJ8-10 i liczbę przyjętych: 4 zamiast 5.
- Nic poza tym.

## Uwagi
- N1: przykład `--generuj UJ8-25` w README jest sprzeczny z kartą P2 w. 41: UJ8-25…27 nie generować bez decyzji właściciela. Lepiej podać UJ8-22.
- N2: przy `--generuj` warto sprawdzać SHA przyjętej klatki z manifestem.
- N3: napis „T−9” jest zgodny z kartą scena6 w. 35. Ustawienie 0,5–4,5 s w lewym dolnym rogu to domyślne `napis_czasu.sh`, tak jak w sc7. Położenie do potwierdzenia przez orkiestratora.
- N4: `ratio: adaptive` ma precedens w scena3 i S6 (tryb klatek, klatki 1920×1080). Akceptuję.
- N5: rozliczenie jest tokenowe (INSTRUKCJA w. 66), więc 0,0675 USD/s to przybliżenie.
