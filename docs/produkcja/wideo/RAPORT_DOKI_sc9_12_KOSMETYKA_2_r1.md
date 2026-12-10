# RAPORT — DOKI-sc9-12-KOSMETYKA-2, runda 1 (Operator)

**STATUS:** wykonane, do oceny Evaluatora.
**Plik zmieniony:** `docs/produkcja/DECYZJE_DO_WLASCICIELA_sc9-12.md` (każda zmiana ze śladem „[popr. 2026-12-10, DOKI-sc9-12-KOSMETYKA-2: …]”).

## Zmiany wg punktów GOAL
1. **Q38, ODCZYT ORKIESTRATORA** — dopełniono zdanie „Do sprostowania jednym zdaniem, jeśli intencja była inna.” Tekst ODCZYTU = DEC l. 913–914 (po „ODCZYT ORKIESTRATORA: ”) znak w znak; sprawdzone skryptem (porównanie podciągu: True).
2. **Q38/Q39 — dopiski o stanie** (w sekcji i w wierszu tabeli), treść rozstrzygnięć bez zmian:
   - Q38: wzorce małej Agi A–D zatwierdzone (ECHO-246, DEC l. 1271), klatki D2 sc7 odblokowane do przygotowania (DEC l. 1275);
   - Q39: przeróbka sc. 8 (KARTY-sc8-D6B) przyjęta przez FC (DEC l. 999).
3. **Nagłówek sek. 2**: „Pytania — BLOKADY” → „Pytania rozstrzygnięte (dawniej blokujące)”.
4. **Odesłania do blokady Q43** (tabela Q50, Q69; koszty Q50, Q69 i UJ11-36): zastąpione „klatki gabinetu czekają na akceptację BV1–BV4 (ECHO-228, DEC l. 962–963)”. W pliku nie ma już „w BLOKADZIE Q43” (grep: 0). Dziennik nie zawiera zapisu o akceptacji BV1–BV4, więc zgodnie z procedurą naprawczą zapisano „czekają”, bez rozstrzygania.
5. **l. 3**: usunięto „, po ECHO-221” (obok ECHO-231 było niezręczne).

## Numery linii DEC (grep w tej rundzie)
l. 913–914 (ODCZYT ECHO-223), l. 962–963 (ECHO-228, BV1–BV4), l. 999 (KARTY-sc8-D6B przyjęte), l. 1271 (nagłówek ECHO-246), l. 1275 (klatki D2 odblokowane).

## Nie zmieniono
Liter, wariantów, kosztów liczbowych, pytań otwartych Q47+ ani l. 29 („najpierw blokady”, poza zakresem GOAL).

## Testy
- `macierz_zaleznosci.py check`: DIFF RAZEM = 0.
- `skan_zestawu.py`: polecenie (błąd) 0.

## Uwagi
- Ślady przy pkt 4 nie cytują dosłownie starego brzmienia, aby spełnić kryterium „nigdzie nie ma »w BLOKADZIE Q43«”.
- `media/` nietknięte; nieśledzony/zmieniony log w `media/` nie dodany.
