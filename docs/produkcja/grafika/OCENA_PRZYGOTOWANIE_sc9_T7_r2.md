# Ocena PRZYGOTOWANIE-sc9-T7 — runda 2 (commit 99ae38a)

Evaluator niezależny (adwokat diabła), 2026-12-09. Sprawdzałem własnymi poleceniami, bez skryptów Operatora.

**Werdykt: PASS**

## Diff i allowlista
- `git show --stat 99ae38a`: zmienionych jest dokładnie 5 plików z allowlisty (brief, analiza, 2 karty, instrukcja).
- Zakres `1e03bfe..99ae38a` obejmuje dodatkowo commity `beb16a7` (ocena r1) i `08a19cb` (osobny temat sc10-P3). Żaden z nich nie należy do tego tematu.
- W kartach zmieniły się tylko: L8 i L11 (N4), pkt 2 karty T−7 (N3) oraz nowy pkt 8 w A0.3 (N1). Akcja i dialog są bez zmian.

## N1: własna macierz blok × decyzja (z treści promptów)
- **D-S9-2:** wieża w prompcie występuje tylko w B1, B2 i blokach 1, 6, 10, 11. Blok 12 to profil kamerą wzdłuż szyby, wieży w nim nie ma.
- **D-S9-3:** wydruki są w B1, B2 i blokach 1, 4, 5, 6, 10. Bloki 3 i 8 to twarz z rozmytym tłem, bez wydruków.
- **D-T7-3:** bloki BT1, BT2, 13–15.
- **D-T7-4** (negatywy *cross/sign*) i **D-T7-6** (*ordinary daytime*): bloki BT3, 16, 17.
- **D-T7-5** (daleka ciepła lampka) i **D-T7-7** (telefon): bloki 18, 19.
- **D-S9-4, D-S9-5, D-S9-6, D-T7-1:** bloki 2, 4, 7, 12, 13–15 i 18, oznaczone „(nie zmienia klatki)”.
- **D-S9-1:** bloki 7 i 9, WSTRZYMANE.

Macierz zgadza się z oznaczeniami 1:1 we wszystkich miejscach: nagłówki bloków, brief sek. 0 pkt 5 i sek. 6, A0.3 pkt 8 obu kart, analiza sek. 6. Nie znalazłem bloku zależnego bez oznaczenia ani oznaczenia bez podstawy. **N1 zamknięta.**

## Pozostałe uwagi
- **N2:** krok 5 instrukcji wymienia te same bloki (numeracja 1–19 zgodna) oraz bloki „(nie zmienia klatki)”. Zamknięta.
- **N3:** prompty UJ10-06/-07 mają „rose-copper … frame” i „light-blue back”. To samo jest w briefie sek. 4.5 i sek. 6, w karcie T−7 (A0.3 pkt 2), w analizie i w instrukcji. Zamknięta.
- **N4:** w 5 plikach `grep` nie znajduje `/tmp`, `/home/`, `/root/` ani ścieżek Windows. Zamknięta.
- **N5:** brief sek. 7 mówi, że folder powstanie przy pierwszym wgraniu, a link prowadzi do folderu nadrzędnego. Zamknięta.
- **URL:** sprawdziłem `curl -sI` na 8 losowych adresach raw z instrukcji (VERA, AGA, sc02 mp4, R02, INSTRUKCJA_WERYFIKACJI, 2× STYL, M08_W). Wszystkie zwracają 200.
- **Sekrety i identyfikatory modeli:** brak.

## Obserwacja (nie blokuje)
Sek. 2 karty T−7 nadal ma „czarny smartfon bez etui (PROPOZYCJA)”. A0.3 pkt 2 wprost go zastępuje do czasu decyzji D-T7-7, więc to jest poprawne. Po decyzji warto ujednolicić też sek. 2.
