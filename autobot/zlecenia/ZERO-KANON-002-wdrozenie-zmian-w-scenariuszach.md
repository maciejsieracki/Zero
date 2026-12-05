# ZERO-KANON-002-wdrozenie-zmian-w-scenariuszach

WYZWALACZ:  ECHO-070 (2026-12-05): zgoda na wdrozenie zmian z pytan 1-9 i 11 w scenariuszach E01 i E02, zeby nic sie nie rozjechalo przed instrukcja audio.
GOAL:       Zmiany z decyzji ECHO-050..058 i ECHO-060 sa wdrozone w `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md` i `..._E02_EWA_rev.md` (z kopia przed zmiana, nowym MANIFEST i raportem do przegladu wlasciciela), bez zmian ubocznych i bez ruszania E03.
KONIEC:     PRAWDA gdy scenariusze S-W1..S-W6 z `autobot/SCENARIUSZE.md` (sekcja "Temat ZERO-KANON-002-wdrozenie-zmian-w-scenariuszach") przechodza.

WEJSCIA: `docs/produkcja/kanon/KANON_ZMIANY_E01_E02.md` (zatwierdzona tabela z ZERO-KANON-001; temat startuje dopiero po jej zamknieciu), `autobot/DECYZJE.md` (ECHO-050..058, -060, -070), scenariusze E01/E02/E03 i `MANIFEST.sha256`.

ZADANIE: (1) skopiuj oryginaly do `scenariusze/_kopie_przed_ECHO-070/`; (2) wdroz kazda pozycje tabeli KANON-001 w E01 i E02 w minimalnym brzmieniu PROPOZYCJI ZMIANY; (3) zaktualizuj MANIFEST (tylko wpisy E01 i E02); (4) utworz raport `docs/produkcja/kanon/KANON_WDROZENIE_RAPORT.md` (S-W5), w tym mape przesuniec linii i liste nowych/zmienionych napisow i kwestii DO PRZEGLADU WLASCICIELA; (5) nie zmieniaj niczego, czego nie ma w tabeli; pozycje DO_DECYZJI w tabeli pomin i wypisz w raporcie.

REGULA PRZECIW SAMOOSZUKIWANIU:
 - Zakaz twierdzen z pamieci o API: tylko zatwierdzone badania (docs/research) i oficjalna dokumentacja z URL i data albo NIEPOTWIERDZONE; zakaz nowych faktow kanonu (G2, G3); zakaz sekretow; zakaz kont, kluczy i realnych wywolan API; zakaz edycji poza allowlista; zywe pliki (DECYZJE.md, SCENARIUSZE.md, REJESTR_TEMATOW.md) cytuj po identyfikatorach, bez hashy.

PROCEDURA NAPRAWCZA PRZY FAIL: Evaluator numeruje zarzuty; Operator odpowiada PRZYJMUJE/ODRZUCAM z dowodem; po werdykcie NAPRAW poprawia tylko wskazane miejsca.

ALLOWLISTA:
  - `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md`
  - `scenariusze/ZERO_mini_serial_E02_EWA_rev.md`
  - `scenariusze/MANIFEST.sha256`
  - `scenariusze/_kopie_przed_ECHO-070/ZERO_mini_serial_E01_ADAM_rev.md`
  - `scenariusze/_kopie_przed_ECHO-070/ZERO_mini_serial_E02_EWA_rev.md`
  - `docs/produkcja/kanon/KANON_WDROZENIE_RAPORT.md`
ZAKAZANE BEZWZGLEDNIE: `scenariusze/ZERO_mini_serial_E03_ARES_rev.md`, `autobot/`, `docs/analiza/`, `docs/research/`, pozostale pliki `docs/produkcja/`, pliki wejsciowe, polecenia git zmieniajace stan (poza Integration), sekrety, siec.

MIEJSCE PRACY: `scenariusze/`, `docs/produkcja/kanon/`
BAZA:          HEAD galezi roboczej
OBIEG:         Operator -> Evaluator (10 punktow) -> Obrona -> Final Control (per zarzut) -> Integration
RUNDA: rundy 1-3 z 3, Sonnet 5.5 (ECHO-042); start po zamknieciu ZERO-KANON-001.
