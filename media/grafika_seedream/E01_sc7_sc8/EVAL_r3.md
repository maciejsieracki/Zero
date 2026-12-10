# EVAL r3 — KLATKI-sc7-sc8-SEEDREAM-PRZYG (cce228a, 8fda494)

**STATUS: PASS-WITH-NOTES**

## Sprawdzone od zera (testy pod `unshare -rn`, 0 płatnych wywołań)
- **N4:** UJ8-21 (ST w. 109), UJ8-27 (w. 89), UJ9-04 (EVd w. 30), UJ9-07 (FCd w. 50) i UJ9-10 (EVd w. 50) mają przekład zgodny ze źródłem. UJ8-03: patrz U1.
- **N5:** blokady wskazują FCd w. 31/36/40/44/53, a w każdym z tych wierszy jest „HELD” właściwej klatki. Pilot dla UJ9-04 (5.5) i UJ9-10 (Flash) kończy się kodem 2.
- **N1:** `--fix-z F` z `--generuj` i bez niego daje „ODMOWA… brak sekcji F”, kod 2, bez tracebacku.
- **Flash:** ID `dola-seedream-5-0-flash-260915` jest zgodne z DECYZJE w. 1663. Przed wywołaniem pojawia się „UWAGA: endpoint … ZALOZENIE”. Atrapa HTTP 400 przerywa partię kodem 5 po 1 próbie, bez pliku i bez wpisu w rejestrze.
- **Pilot** (kopia w scratchpadzie, atrapa `urlopen`). Odmowa z kodem 2: 4 klatki, D6, brak limitu albo `--tylko`, klatka spoza zestawu, rejestr 6,99 + 0,018 USD. Kod 3 przy limicie 0,1 USD. Bez `--pilot` wymagana jest sekcja F. Atrapa istniejącego pliku `UJ8-16_START_5.5_v1.png`: kod 2, plik nietknięty, 0 prób sieci. UJ8-02, UJ8-16 i UJ9-01 przechodzą walidację w obu modelach: 6 plików `wyniki/pilot/<klatka>_<model>_v1.png`, SHA zgodne z `sha256sum`, rejestr 0,271 USD. Ponowne uruchomienie: odmowa.
- **Klucz:** stała `Bearer proxy-injected` trafia do każdego żądania. W skrypcie nie ma `environ`, `getenv` ani sekretów.
- **Dry-run 5.5 i Flash:** 28 zleceń, 0 błędów, 0 żądań, JSON aktualny.
- **Allowlista:** commity Operatora zmieniają tylko ten katalog, bez usunięć. DIFF RAZEM = 0, polecenie (błąd) 0. GOAL w RAPORT_r3 jest dosłowny, raport ma 399 słów.

## Uwagi
- **U1 (blokująca tylko dla UJ8-03 poza pilotem).** Przekład ST w. 139 dodaje wymóg „do not draw chalk in his hand in this frame”. Według KARTY_UJEC_P2 w. 91 Vera jest w UJ8-03 sama, a wzmianka o Marku może skłonić model do dorysowania go. Przed generacją UJ8-03 wystarczy samo „Remove the second white chalk from the shelf (…)”.
- **U2 (kosmetyczna, N6 niedomknięte).** Przypis „DECYZJE w. 1661” (skrypt i README) wskazuje pustą linię. Prawidłowe źródło to w. 1660 oraz `zestawienie.md` w. 127 („wejścia darmowe”). URL cennika jest spoza repo.
- **U3 (kosmetyczna).** Odpowiedź 200 bez `data[0].b64_json` kończy się tracebackiem z kodem 1, bez wpisu w rejestrze. Partia i tak się przerywa.
- **U4 (kosmetyczna).** Dry-run Flash nie wypisuje założenia o endpoincie. Jest ono w JSON, README i ścieżce `--generuj`.
- **U5 (kosmetyczna).** UJ8-16 (pilot): „zmierzyć usta (próg ok. 40 px)” przełożono jako cel „about 40 px wide”. Sens jest zgodny, przyjęte w r1 i r2.
- **U6 (kosmetyczna).** Pilot zapisuje tylko `_v1`, więc drugie podejście wymaga zmiany kodu.
- **N8 bez zmian:** UJ9-01 jest bez referencji Marty.

**Następny krok:** FC, potem zgoda Q96 na pilot (0,271 USD).
