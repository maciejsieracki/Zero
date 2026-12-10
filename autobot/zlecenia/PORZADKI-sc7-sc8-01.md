# Zlecenie PORZADKI-sc7-sc8-01 — kolejka porządkowa po sc7–8

- Wyzwalacz: polecenie właściciela 2026-12-10 „Zrób w międzyczasie porządki z kolejki po sc7–8”; kolejka z noty FC INSTRUKCJA-sc8-SPOJNOSC r7 (35b1b1b) i FC paczki 01 (88bb288).
- GOAL: usunąć cztery znane drobne niespójności tekstowe w materiałach sc7–8, bez zmiany żadnej decyzji, statusu klatki ani treści promptów.
- Rundy: aż do FC PRZYJĘTA (ECHO-240); licznik jawny, nota przed rundą >3.

## Pozycje

1. `docs/produkcja/wideo/KARTY_UJEC_P2.md` — dwa miejsca z „glowny_lustro, poszerzony” / „…glowny_lustro” jako baza kuchni (opis kuchni M10 i UJ8-20): ujednolicić z jedyną bazą kuchni `M10_mirrored.png` (paczka poprawek 01 §0.6, ECHO-239). Opis wyglądu kuchni bez zmian.
2. `media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md`:
   a. zdanie „Scene-8 blocks 30–45 are made … table A” nie wyklucza bloków 31 i 44 (w tabeli B instrukcji) — dopisać wyłączenie zgodnie z tabelą A/B w INSTRUKCJA_DLA_CZATU.md;
   b. zdanie „Block 18 … belongs to INSTRUKCJA table A” — blok 18 jest w tabeli B (czeka na UJ8-01 v3); poprawić na tabelę B z tym warunkiem.
3. Odniesienia do klatek przyjętych UJ8-22/-26/-30 w polach „Dołącz” (instrukcja, brief, karty sc8, paczka 01): sprawdzić, czy jako wzorzec ciągłości kuchni wskazują przyjęte pliki (eksport `_1920x1080` albo przyjęty oryginał), a nie stare wersje lub nieistniejące ścieżki; poprawić tylko błędne.
4. `narzedzia/macierz_zaleznosci.py` — etykieta „WSTRZYMANY” nie może trafiać do statusów, które nie są wstrzymaniem (np. PRZYJĘTA/eksport, W PACZCE POPRAWEK 01, ZASTĄPIONY). Po zmianie odświeżyć macierz w 4 miejscach skryptem, `check` = DIFF 0.

## Allowlista

KARTY_UJEC_P2.md; POPRAWKI_PACZKA_01_sc7_sc8.md; INSTRUKCJA_DLA_CZATU.md; BRIEF_GRAFIKI_E01_sc7_sc8.md; KARTY_UJEC_scena6.md (tylko A0.5, przez skrypt); karty sc8 w docs/produkcja/wideo/ (tylko pola „Dołącz” poz. 3); narzedzia/macierz_zaleznosci.py; media/grafika_brief/INDEKS.txt i E01_sc7_sc8_referencje.zip (tylko przez zbuduj_paczke.py, jeśli zmieniony plik jest w ZIP); raport w docs/produkcja/grafika/.

Poza allowlistą: obrazy, prompty bloków, statusy klatek, DECYZJE.md, stary INSTRUKCJA_DLA_CZATU_sc7_sc8_poprawki.md.

## Reguła przeciw samooszukiwaniu

Nie uznawać pozycji za zrobioną na podstawie jednego grepa wąskim wzorcem (błąd z sc10 FC r3). Każdą pozycję potwierdzić pełnym skanem zestawu (`narzedzia/skan_zestawu.py`) i ręcznym przeczytaniem zmienionych zdań w kontekście. Nie zmieniać niczego „przy okazji”.

## Kryterium binarne

PRAWDA, gdy: 4 pozycje zrobione z dowodem (diff), `python3 -I narzedzia/macierz_zaleznosci.py check` = DIFF 0, `skan_zestawu.py` = 0 błędów, diff dotyka tylko allowlisty, ZIP (jeśli przebudowany) różni się tylko zmienionymi plikami. Scenariusze: S-ZESTAW (skan całego zestawu), S-MACIERZ (DIFF 0).

## Procedura naprawcza

FAIL Evaluatora → ta sama runda wraca do Operatora tylko z wadliwą pozycją. Powtórzony ten sam błąd → zmiana podejścia (nota w DECYZJE).

## Git (ECHO-241)

Operator commituje i wypycha swoje pliki przed raportem terminalnym, także wynik częściowy. Gałąź claude/friendly-franklin-mn4e88, `git pull --no-edit` przed push, przy „cannot lock ref” ponowić.
