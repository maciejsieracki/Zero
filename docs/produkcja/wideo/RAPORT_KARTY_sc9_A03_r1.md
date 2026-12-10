# RAPORT KARTY-sc9-A03 r1 (Operator)

**GOAL (dosłownie):** Karta sc9 nie wstrzymuje już UJ13-07 i UJ13-09 z powodu D-S9-1. Zamiast tego podaje jedyny pozostały warunek: wygląd zdjęcia w telefonie (FA) zaakceptowany przez właściciela przed wideo (ECHO-230). Treść jest spójna we wszystkich miejscach karty.

**Status:** DONE (do oceny Evaluatora).

## Zmiany
Plik: `docs/produkcja/wideo/KARTY_UJEC_scena8.md` (dzisiejsza sc9), jedno miejsce:
- A0.3 pkt 8, wpis D-S9-1: „UJ13-07, UJ13-09 WSTRZYMANE” zastąpione stanem „rozstrzygnięte ECHO-230 (Q45 B)”, bez wstrzymania z powodu D-S9-1, z jedynym warunkiem: wygląd zdjęcia w telefonie (FA) zaakceptowany przez właściciela przed wideo UJ13-07 i UJ13-09. Wiek dziewczynek nie jest podany liczbą (ECHO-223). Ślad: `[KARTY-sc9-A03: było „…WSTRZYMANE (brak referencji, LK-05; …)”]`.

Bez zmian (już spójne z ECHO-230): A0.2 (l. 40: D-S9-1 rozstrzygnięte, akceptacja przed wideo), blok UJ13-07 („Do akceptacji właściciela przed wideo”), sek. 5 pkt 4 („wygląd do akceptacji na tym obrazie”). Inscenizacja, rekwizyty, koszty i inne decyzje (D-S9-2…6, Q-01…Q-07) nie zostały ruszone. Nie zdjęto żadnej blokady z innego powodu.

## Grep „D-S9-1|UJ13-07|UJ13-09”
**Przed:** l. 40 (A0.2, rozstrzygnięte), 69, 78, **94 „D-S9-1 … UJ13-07, UJ13-09 WSTRZYMANE”**, 108, 168, 267 (blok UJ13-07), 294 (blok UJ13-09), 368, 390, 392, 400, 405, 418.
**Po:** l. 40 (bez zmian), 69, 78, **94–97 „D-S9-1 … rozstrzygnięte ECHO-230 … warunek: wygląd zdjęcia (FA) zaakceptowany przez właściciela przed wideo UJ13-07 i UJ13-09” + ślad „było”**, 111, 171, 270, 297, 371, 393, 395, 403, 408, 421 (przesunięcie o +3 linie, treść bez zmian). Wpisów wstrzymujących UJ13-07/-09 z powodu D-S9-1: 0. Słowo „WSTRZYM” pojawia się tylko w śladzie „było”.

## Kryteria końca
1. PRAWDA: 0 wpisów wstrzymujących z powodu D-S9-1 bez ECHO-230.
2. PRAWDA dla wpisów o D-S9-1 i statusie (l. 40, 94–97) oraz bloku UJ13-07. Pozostałe trafienia (tabele rekwizytów, kosztów, kontroli, blok UJ13-09) to inscenizacja i kosztorys, nie status, i są poza allowlistą. Jeśli Evaluator czyta pkt 2 szerzej (np. dopisek warunku w bloku UJ13-09), to zmiana inscenizacji, którą może zatwierdzić tylko orkiestrator.
3. PRAWDA: ślad „było: …” w konwencji karty `[ID: było „…”]`.
4. PRAWDA: `macierz_zaleznosci.py check` → DIFF RAZEM = 0 (regeneracja niepotrzebna); `skan_zestawu.py` → polecenie (błąd) 0.

## Blokady / DECISION_REQUIRED
Brak. Warunek akceptacji FA zachowany.
