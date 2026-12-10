# RAPORT — PORZADKI-sc7-sc8-05, runda 4 (Operator)

**GOAL:** każda sekcja §3 paczki 01 oraz tabele §0.1 i §1 podają przebieg i nazwę pliku wyniku zgodne ze STATUS_WERYFIKACJI_2026-12-10 i ze stanem plików w repo, a żadne pole (h) nie wskazuje istniejącego pliku jako nowego wyniku.

**Podstawa:** nota orkiestratora „PORZADKI-sc7-sc8-05, runda 4, przed oceną rundy 3” w `autobot/DECYZJE.md`. Zgoda dotyczy przepisania całego zdania EDIT SCOPE w §3.4 (d).

**STATUS:** DONE.

## Zmiana (jedyna w tej rundzie)
`media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md`, §3.4 UJ8-12, prompt (d). Zdanie EDIT SCOPE jest przepisane w całości. Wymienia teraz trzy obszary z FIX FC GRAF-API-008 §6, prawie dosłownie:
1. worktop x 872-1705, y 610-700, razem z otoczeniem podstawy lampy, kabla i kartek oraz pasem pod listwą przyścienną: jeden ciągły jasny ciepłoszary blat jak w M09, z ciepłą plamą światła lampy;
2. styk listwy i blatu x 1565-1610, y 668-680: czysta prosta krawędź;
3. ściana x 1440-1560, y 485-510 i szew przy x≈1442: wygładzone do otaczającego gradientu.

Zakaz z FIX też jest w zdaniu: nie ruszać Very, lampy, kartek, drzwi, tablicy ani kadru. Baza to nadal `E01_SC07_UJ8-12_start_v3_native.png`.

Pod blokiem kodu dodałem ślad r4 z pełnym poprzednim zdaniem (wersja z r3: „repaint only the bench cabinets … where the instrument stood; keep Vera and every other pixel identical.”). Ślad r3 został na miejscu. Poza tym zdaniem prompt (d) i negatyw (e) są nietknięte.

Teraz (c), (d), (f) i (g) w §3.4 wskazują tę samą bazę i te same trzy obszary.

## Kontrole
- `python3 -I narzedzia/macierz_zaleznosci.py check`: DIFF RAZEM = 0.
- `python3 -I narzedzia/skan_zestawu.py`: polecenie (błąd) 0.
- Diff: 1 plik, w bloku kodu zmieniona jedna linia promptu §3.4 (d), poza nim dodany ślad. Innych zmian nie ma.

**Pliki:** paczka i ten raport. **Allowlista:** według noty r4.
**PUSH:** wykonany (hash w odpowiedzi Operatora).
