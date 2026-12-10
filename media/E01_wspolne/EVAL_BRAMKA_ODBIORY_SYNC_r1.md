# EVAL BRAMKA-ODBIORY-SYNC — runda 1

**Commit oceniany:** fa57d8f. **Werdykt: PASS-WITH-NOTES.**

Wszystko sprawdziłem od zera własnym skryptem (import modułu z pliku, `python3 -I`). Testu Operatora nie uruchamiałem.

## Sprawdzenia

1. **SHA: TAK.** `sha256sum` 6 plików z dysku = pole `sha256` każdego wpisu (6/6). Fragment `sha` występuje w źródle: EVAL_d w. 16 (UJ8-22/-26/-30), EVAL_a w. 9 (UJ8-25), EVAL_c w. 11 (UJ9-15), FC_r3 w. 9 (UJ8-10, pełny).
2. **Odbiór w źródle: TAK.** CLEAR: FC D2_eksporty w. 9 i 62 (UJ8-25), FC zalegle_1434 w. 13 (UJ9-15) i w. 15/57 (eksporty HD), FC_r3 GRAF-API-014 w. 5 (UJ8-10). STATUS sek. A w. 24–26. Bilans zamknięcia STATUS w. 370: PRZYJĘTA 6, ta sama lista. Nie ma późniejszego unieważnienia. STATUS w. 139 („UJ8-10 … uszkodzony”) to stan sprzed FC r3, który wiersz 25 zastępuje.
3. **Odmowa nieprzyjętych: TAK.** `odbior()` daje False dla UJ8-14, -20, -19, -24, -29, a także UJ8-01, -04, -12, -21, -23, UJ9-17, w obu rolach.
4. **`status_wpis`: nie osłabia bramki.** Podstawiłem wpisy UJ8-14/-20/-19/-24/-29 oraz prefiksy UJ8-1 i UJ8-2 z prawdziwym plikiem UJ8-22 i tekstami `CLEAR`, `|`, `UJ8` oraz pełnym tekstem UJ8-10. Wynik: 28/28 odmów. Wiersz musi zawierać ID (z `(?![0-9])`), a w sek. A nie ma żadnego ID nieprzyjętej klatki. Odmowa jest też przy złym `status_wpis` i przy braku `sha256`.
5. **Diff: TAK.** Diff tylko dodaje: pole `sha256`, wpis UJ8-10 na końcu słownika, funkcję `status_sek_a_wiersze()` i gałąź dla `status_wpis`. Nic nie usunięto. W. 22/25/28/31/34 to nadal UJ8-22/-25/-26/-30/UJ9-15, więc cytaty w `zlecenia_seedream_G.py` w. 103–115 i `zlecenia_seedream_sc7_sc8.py` w. 79–83 trafiają.
6. **Allowlista:** zmiana dopuszczalna z uwagą (U1).
7. **Kontrole: TAK.** Macierz: `DIFF RAZEM = 0`. Skan: `polecenie (błąd) 0`.
8. **Sekrety i identyfikatory: brak.**
9. **GOAL: zgodny.** Raport dodaje tylko „bilans 78b97fe”, a to jest wyzwalacz zlecenia.

## Uwagi (nie blokują)

- **U1.** Operator sam rozszerzył allowlistę we własnym zleceniu. Treść jest nieszkodliwa (raport to wymagany produkt), ale allowlistę powinien zmieniać Orkiestrator. Na przyszłość: raport wpisywać do allowlisty przy dispatchu.
- **U2.** Docstring w. 5 nadal mówi „PIERWSZA komórka”. Wyjątek dla `status_wpis` opisuje tylko komentarz w. 46–47.
- **U3.** `INWENTARZ_KLATEK_sc7_sc8.md` w. 12 podaje „dokładnie 5 wpisów” (poza allowlistą). Trzeba to zsynchronizować w osobnym temacie, razem z `spec_sc7_flash480.json` i komentarzem w `zbuduj_spec_sc7.py` w. 35 (raport, NASTĘPNY KROK).
- **U4.** Sprawdzenie STATUS dotyczy ID, a nie roli. Wpis `('UJ8-22','koniec')` przeszedłby test STATUS. To słabość sprzed tematu, której bieżący słownik nie wykorzystuje.
