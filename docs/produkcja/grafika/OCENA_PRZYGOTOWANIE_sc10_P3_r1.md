# OCENA PRZYGOTOWANIE-sc10-P3 — runda 1 (commit 08a19cb)

Evaluator (AutoBot, adwokat diabła), 2026-12-09. **Werdykt: FAIL** (punkt 4 — ten sam błąd co sc7-8 r1 i sc9 r1).

## Co jest dobre (sprawdzone)
1. Diff: 5 plików, wszystkie w allowliście; kopia `_kopie_przed_PRZYGOTOWANIE-sc10-P3/KARTY_UJEC_P3.md` == stan 08a19cb~1. W karcie zmienione tylko A0.3/A0.4, sek. 1 (drzwi), UJ11-02 (strona skrzydła), UJ11-05 (liczba osób) — akcja i dialog bez zmian.
2. Drzwi: nowa wersja zgodna z ECHO-138/142 i `KARTY_UJEC_P1.md` (wiersze 23–24, 68): zawiasy lewo, klamka prawo, do środka, bez tablicy. Geometria szpary w UJ11-02 (skrzydło lewe 55 %) poprawna. P3-D2/P3-D11 zgodne z briefem sc7-8 (odbicie, 3 krzesła, kuchenka elektryczna).
3. A0.3: ffprobe/silencedetect −35 dB — P3-003_v2 (koniec 1,08), P3-012 (pauza 0,81–1,55), P3-020, P3-023 zgodne z tabelą; P3-015/-022 faktycznie brak.
4. 45 ujęć = 45 bloków; ID zgodne; próbki (bloki 2, 3, 6, 9, 19, 24, 40) zgodne z kartą i scenariuszem SCENA 10. `AGA_P3_19` to referencja P3 (R01 6.7.2, meta `reference_ids: AGA_dzis34_glowny`).
5. Ścieżki „Dołącz” istnieją (brakujące to tylko wyniki czatu `E01_SC10_*`); 10/10 URL = 200; tabela postaci, WERYFIKACJA, folder wyników, REJESTR_UWAG są.
6. Koszt: suma klipów 255 s × 0,0675 = 17,2125 → 17,21 USD — poprawnie.

## Błędy (do poprawy)
- **F1 (kluczowe):** nagłówki bloków nie mają pełnych list z tabeli sek. 6 briefu: brak P3-D5 we wszystkich blokach z Verą (1, 3, 4, 5–24, 27–45), P3-D6 w blokach 2, 17, 19, 21, 22, 25, P3-D11 w 5, 6, 8, 9, 16, P3-D13 w 9, 16, P3-D12/-D14 w 27, 28. Każdy prompt kuchni ma „gas stove”, a P3-D11 obejmuje tylko 5 bloków + K1.
- **F2:** „bloki 1–4 od razu” (brief nagłówek, analiza sek. 2, instrukcja krok 4–5) sprzeczne z P3-D3/-D4/-D5/-D6; instrukcja czatu wymienia tylko P3-D1 i P3-D2.
- **F3:** P3-D12 — karta A0.4 pkt 5: „3 ramki, potem 2”; brief sek. 4.4/6 i analiza: „2 + 2 prostokąty, potem 1 + 3”.
- **F4:** instrukcja (wiersze 60, 119): „40 years younger/earlier” — scena 5 → scena 10 to 25 lat.
- **N1:** luka numeracji P3-D8…D10 i dopisek „D1–D11 to decyzje sc. 7–8” myli z P3-D11.
- **N2:** karta wiersz 10: stara ścieżka `/tmp/claude-0/plansze/...` (sprzed commita). Sekretów i identyfikatorów modeli asystenta brak.
