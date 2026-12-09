# OCENA — INSTRUKCJA-sc8-SPOJNOSC r7 (Evaluator)

**Commit:** 5f21d6b (nota 08137af). **Werdykt: PASS.** Skan własny; `skan_zestawu.py` tylko do porównania list.

## 1. Lista zestawu
Mój BFS po odwołaniach z instrukcji i briefu plus rozpakowany ZIP: 40 plików tekstowych.
- Tylko u mnie: `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md` (brief l. 1515, źródło). Zero trafień, ale lista operatora go pomija.
- Tylko u operatora: `zbuduj_paczke.py` (start), pozycja ZIP oraz pliki 2. poziomu z paczki 01.

## 2. Mój skan (M10 oryginał / B2 / BAZA_kuchnia)
- 82 trafienia: 31 ZASTĄPIONY, 29 źródło §0.6, 5 śladów, 17 innych.
- „Inne” przejrzałem ręcznie: noty DECYZJE, FC, UKS B2, genealogia R02, nagłówek INDEKS l. 66 z „attach to: NEVER”.
- **Poleceń: 0.** INDEKS: M10_mirrored dla FIRST MESSAGE i bloków 19–29, B2 REPLACED.

## 3. ZIP
- SHA-256 f210ea23…2a05, 27 987 457 B (< 90 MB).
- 43 pliki = 42 z INDEKS + INDEKS. M10_mirrored jest jawnie „NOT in this package”.
- INDEKS w ZIP jest identyczny z repo.
- Względem 5f21d6b^ zmienił się tylko INDEKS.txt.
- Przebudowa `zbuduj_paczke.py` (uruchomiona przypadkowo, plik przywrócony `git checkout`) daje identyczną zawartość, więc ZIP pochodzi ze skryptu.

## 4. INSTRUKCJA_WERYFIKACJI
4 zmiany, wszystkie dotyczą B2 (krok 1, V-03, geometria kuchni, wiersz 2).

## 5. Regresja
- DIFF RAZEM = 0.
- Domknięcie: 21 HELD + B2 = 22 wiersze tabeli B.
- 4 PRZYJĘTE tylko eksport, 10 klatek z paczki 01.
- Instrukcja i POPRAWKI bez zmian, więc pkt 3 = §0.6 jak w r5.

## 6. Diff i sekrety
Diff mieści się w nocie. Sekretów brak; jedyne trafienie to stopka.

## Uwagi (bez wpływu)
- Dodać scenariusz do listy `skan_zestawu.py`.
- W INSTRUKCJA_WERYFIKACJI krok 1 nadal podaje `E01_SC08_BAZA_*` (ECHO-224).
- FIRST MESSAGE wymaga M10_mirrored przed krokiem 4 pkt 3 (uwaga z r6).
