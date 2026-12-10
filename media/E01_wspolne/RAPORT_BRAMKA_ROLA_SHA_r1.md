# RAPORT BRAMKA-ROLA-SHA r1 (Operator, ECHO-262)

**Status: GOTOWE do EVAL.** Zlecenie: `autobot/zlecenia/BRAMKA-ROLA-SHA.md`.

## Zmiany (`media/E01_wspolne/bramka_klatek.py`)
- (a) `odbior()`: ODMOWA, gdy `sha256` wpisu występuje w ODBIORY także dla innej roli tego ID albo gdy SHA-256 pliku jest równy SHA pliku innej roli tego ID (liczonemu z dysku).
- (b) `role_jawne_status()`: dodano granicę z lewej `(?<![\w-])`, więc „XUJ8-25 KONIEC” nie jest rolą UJ8-25.
- (c) `rola_z_nazwy()`: nazwa zawierająca „start” i „koniec” w dowolnym zapisie daje brak roli, czyli ODMOWĘ.
- Usunięto `status_sek_a()`. Grep całego repo (poza .git) przed zmianą: jedyne wystąpienie w `.py` to definicja (w. 96). Pozostałe trafienia są w plikach .md (EVAL r2, FC, zlecenie, rejestr). Po zmianie w `.py` nie ma żadnego wystąpienia.
- Nowy komentarz dodano po w. 50. Wiersze 1–44 (ODBIORY) mają ten sam sha256 przed i po. Wiersze 22/25/28/31/34 nadal wskazują UJ8-22/-25/-26/-30/UJ9-15. `zlecenia_seedream_G.py`, `zlecenia_seedream_sc7_sc8.py` i STATUS są bez zmian (sha256 przed = po).

## Testy
Test `test_bramka_rola_sha.py` jest w scratchpadzie. Działa na kopii części repo, a scenariusze wzięto ze zlecenia, FC i EVAL 5d69120. Wynik: 164/164 zgodnie z oczekiwaniem. Przed zmianą ten sam test dawał 22 niezgodności.
- Przyjęcia: 6/6 PASS.
- Przypadek FC: kopia START przemianowana na `_koniec` z ręcznym wpisem KONIEC, dla 6 ID oraz raz przez edycję pliku kopii. Wynik: ODMOWA. START z tym samym sha256 dla KONIEC także daje ODMOWĘ.
- Druga część (a): plik równy plikowi START przy innym sha256 we wpisie daje ODMOWĘ.
- Kontrola dodatnia: KONIEC z innym plikiem daje PASS, a START obok niego nadal PASS.
- (b): 7/7 przypadków, w tym `XUJ8-25`, `-UJ8-25`, `_UJ8-25` → ∅.
- (c): 9 zapisów, każdy jako START i jako KONIEC, daje ODMOWĘ.
- Dotychczasowe ODMOWY z EVAL (wstrzyknięcia, nazwy bez roli, podciągi ID, 96 klatek bez odbioru) nadal dają ODMOWĘ. Kontrole `_START.png` i `t_koniec/…_start` dają PASS.
- Spec sc7 (kopia, bez `--generuj`): 3/29 gotowych, plik spec identyczny z repo.
- Macierz: DIFF RAZEM = 0. Skan: polecenie (błąd) 0.

## Blokady
Brak. Reguła (a) nie odrzuca żadnego z 6 przyjęć, więc DECISION_REQUIRED nie było potrzebne.

## Następny krok
EVAL r1.
