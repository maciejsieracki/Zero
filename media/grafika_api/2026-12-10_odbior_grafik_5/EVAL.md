# EVAL ODBIOR-GRAFIK-5 r1 (niezależny)

**STATUS:** DONE: 3 PASS, 2 FAIL.
**TEMAT:** ODBIOR-GRAFIK-5.
**GOAL:** dać niezależny werdykt na bajtach pięciu klatek, które grafik przyjął (EVAL+FC) i przekazał Wideo, oraz spisać jego przyjęcia sc. 7–8.
**ZMIANY:** tylko ten katalog: EVAL.md, LISTA_PRZYJEC_GRAFIKA.tsv i wycinki e1–e4.

**Piątka (niepewność):** grafik przyjmuje własnym EVAL+FC każdą klatkę. Wybrałem pięć ostatnich przekazań: 1fad01a, f3a3673, 7995666, 16bddfd, 8f7893f. Alternatywą jest piątka z PRZEKAZANIE w. 9 (UJ8-10, -22, -25, -26, -30), która jest już w ODBIORY.

| ID | plik | SHA zgodne? | werdykt | kluczowa obserwacja |
|---|---|---|---|---|
| UJ8-20 v3 | UJ8-20_START_R3/…_v3.png | TAK 7d3b8421 | PASS + uwaga | Wzrok na 3 kartki (e1). Zmiana tylko w głowie, x1215–1318 (POPR01 w. 607). Kartki w lewej ręce, usta zamknięte (w. 603). Krzesełko puste, drzwi zamknięte (BRIEF w. 724). Proces: w. 656 kazał uzupełnić v2, nie robić v3; wybiera orkiestrator. |
| UJ9-17 R4 | UJ9-17_START_R4/…_v4.png | TAK 7858145e | PASS | Linia powieki ciągła (y426: L124–132), bez plamki (e2). Poza maską 0 px. Telefon biurkowy (BRIEF w. 1517). Start „w lewo w górę”, usta zamknięte (KARTY_sc6 w. 560–561). Brak odblasku N-1 (opcjonalny). |
| UJ9-17 R3 | UJ9-17_START_R3/…_v3.png | TAK 60dfb966 | FAIL | Plamka 196/192 przy (1135, 425) i przerwa powieki (e2). Potwierdzam GRAF-API-015. |
| UJ8-10 HD v2 | UJ8-10_START_v2/…1920x1080.png | TAK eed8e95e | PASS | K2, Marek patrzy w lewo w górę (KARTY_P2 w. 337). Usta zamknięte, siedzi (BRIEF w. 463–464). Noc za oknem, lampka (e4). Natywny ma 1671 px szerokości: skala nierówna o 0,1 %. |
| UJ8-05-06 v2 | uj8_05_06_v2/…_v2.png | TAK 9fa4943c | FAIL | Drzwi i blat zamienione ścianami wobec K1 (KARTY_P2 w. 163–171, e3). Krzesła stoją dalej niż 1,5 m (w. 165). Kreda i usta poprawne (BRIEF w. 1515). Potwierdzam GRAF-API-011. |

**TESTY:** 12 sum SHA-256 zgodnych z SHA256SUMS/MANIFEST. Każde HD to Lanczos z natywnego, różnica 0. Diff względem bazy i maski sprawdzony w PIL.

## Przyjęcia grafika sc. 7–8: ID, commit, SHA najnowszej wersji

Pełne SHA wszystkich 64 plików są w LISTA_PRZYJEC_GRAFIKA.tsv.
**W ODBIORY (6):** UJ8-10 16bddfd eed8e95e; UJ8-22 8a9fcf2 a6eba878; UJ8-25 bad0bba 18ef01cd; UJ8-26 8a9fcf2 a4c39a0c; UJ8-30 8a9fcf2 4e9895fa; UJ9-15 39dd4dc 67fca974.

**Poza bramką (32):** UJ8-01 39dd4dc a6dc9087; UJ8-02 25a25c6 9c85ecf3; UJ8-03 de4b822 75f84bfe; UJ8-04 a2a15e7 6b3a259b; UJ8-05-06 8f7893f 9fa4943c; UJ8-08 de4b822 69163118; UJ8-09 de4b822 ad2130ef; UJ8-11 cd04f9a 55073494; UJ8-12 5a730ce 539b5e44; UJ8-13 de4b822 6d7737e8; UJ8-14 de4b822 515c31f2; UJ8-15 de4b822 8eb927c0; UJ8-16 de4b822 582565ae; UJ8-17 de4b822 0d044eb2; UJ8-18 de4b822 18ca1ddf; UJ8-20 1fad01a 7d3b8421; UJ8-21 fe58e79 8a916973; UJ8-23K 2c4c8d9 ad9dced1; UJ8-23 fe58e79 d91d95f0; UJ8-24 2c4c8d9 c1a80f4f; UJ8-27 a2a15e7 9a361ef2; UJ8-29 2c4c8d9 84599290; UJ9-01 4ec48ea a2d3169b; UJ9-02 2c4c8d9 ad6d1a16; UJ9-03 de4b822 20f5c217; UJ9-04 2c4c8d9 98a05252; UJ9-05 2c4c8d9 39933eb6; UJ9-06 2c4c8d9 5ccc2d90; UJ9-07 2c4c8d9 32eb9ab9; UJ9-10 2c4c8d9 60f473e5; UJ9-16 2c4c8d9 7fba9c5a; UJ9-17 f3a3673 7858145e.

**BLOKADY:** brak.
**NASTĘPNY KROK:** orkiestrator wybiera dla UJ8-20 v2 albo v3. Potem FC dla UJ8-20 i UJ9-17 R4, a na końcu wpis do ODBIORY.
**DEPLOY:** NIE WYKONANO.
**PUSH:** NIE WYKONANO.
