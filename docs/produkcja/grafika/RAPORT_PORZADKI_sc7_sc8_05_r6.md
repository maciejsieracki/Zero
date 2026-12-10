# RAPORT — PORZADKI-sc7-sc8-05, runda 6 (Operator)

**GOAL:** każda sekcja §3 paczki 01 oraz tabele §0.1 i §1 podają przebieg i nazwę pliku wyniku zgodne ze STATUS_WERYFIKACJI_2026-12-10 i ze stanem plików w repo, a żadne pole (h) nie wskazuje istniejącego pliku jako nowego wyniku.

**Podstawa:**
- FC `FC_PORZADKI_sc7_sc8_05_r5.md` (58d25c0): ODRZUCONA wyłącznie z powodu UJ8-10.
- Nota orkiestratora r6 w `autobot/DECYZJE.md`.

**STATUS:** DONE.

## Zmiany (tylko 4 miejsca, `media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md`)
W każdym z nich wpisałem „delivered (16bddfd/c04f983), under verification; do not re-export or overwrite”. Każde ma ślad z pełnym poprzednim tekstem, a ślady przy tabelach stoją pod tabelą.
1. **§0, akapit o eksportach (w. 42):** UJ8-22, -26 i -30 są przyjęte, UJ8-10 jest dostarczony i w weryfikacji.
2. **§1, wiersz 3 (w. 183):** w kolumnie „Can be done now?” jest „no — delivered …”, a wyjście to „none”.
3. **Dispatch priority (1):** nie ma eksportu do wykonania, bo UJ8-10 jest dostarczony, a 22, 26 i 30 są przyjęte.
4. **§2, wiersz UJ8-10, kolumna „Task”:** wpis delivered z katalogiem `eksporty_hd_paczka_01/UJ8-10_START_v2/` zastępuje „STILL TO DO”.

Nigdzie nie wpisałem ACCEPTED. To zmieni się dopiero po odbiorze w STATUS, w osobnym temacie.

## Sprawdzenie wyjść bezpośrednio przed commitem
- **Metoda:** skrypt robi `git fetch origin` i bierze nazwy plików ze wszystkich gałęzi `origin` oraz z working tree. Sprawdzone gałęzie: `claude/friendly-franklin-mn4e88`, `claude/grafika-api`, `review/asystent-zero-weryfikacja-klatek-20261209`.
- **Zakres:** każda nazwa `.png` w kolumnie wyjścia whitelisty §0, w akapicie eksportów §0, w §1, w kolumnie „Task” §2, w Dispatch i we wszystkich polach (h). Ślady są pomijane.
- **Wynik:** 47 wystąpień. **0 istniejących plików wskazanych jako nowe wyjście.**
  - Wszystkie nazwy podane jako nowe wyjście są wolne: UJ8-01 v4, 04 v3, 11 v3, 12 v4, 23 START v3, 23 KONIEC v2, 24 START v2, UJ9-02 v3, UJ9-16 v2.
  - Istniejące pliki pojawiają się tylko jako „delivered”, „accepted”, „none (…)” albo w zakazie nadpisania. Dotyczy to UJ8-10/22/26/30 `_1920x1080`, UJ8-20 v2, UJ8-25 v2 i starszych wersji w (h).
- **Pełny wynik:** [RAPORT_PORZADKI_sc7_sc8_05_r6_sprawdzenie.txt](RAPORT_PORZADKI_sc7_sc8_05_r6_sprawdzenie.txt). Skrypt powtórzyłem po rebase, tuż przed pushem.

## Kontrole
- `macierz_zaleznosci.py check`: DIFF RAZEM = 0.
- `skan_zestawu.py`: polecenie (błąd) 0.
- Bloki kodu nietknięte.

## Uwaga
- **Push:** cudzy commit 0e189c4 (EVAL WIDEO) scaliła i wypchnęła jego sesja (e0560f4, 16fe19f). Mój commit 2ff2784 poszedł bez rebase.
- **UJ8-12** pozostaje wstrzymana według noty r6 (prostokąt blatu z FIX FC 008).

**Pliki:** paczka, raport i plik sprawdzenia. **PUSH:** wykonany: 2ff2784 (treść); poprawka tego wiersza w następnym commicie.
