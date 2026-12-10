# RAPORT WIDEO-sc7-sc8-PRZYG-01 r2

STATUS: DONE (do oceny Evaluatora)
DOMAIN: produkcja E01, wideo (spec generatora i montaż sc. 7–8)
TEMAT: WIDEO-sc7-sc8-PRZYG-01 (runda 2; zakres: nota orkiestratora w `autobot/DECYZJE.md` po EVAL r1 FAIL)

GOAL (dosłownie): Dla sc7 (UJ8) i sc8 (UJ9) mają istnieć:
- skrypty `zbuduj_spec`,
- wygenerowane przez te skrypty spec JSON, które pokrywają każdy klip z kart,
- skrypty montażu, które składają klipy z osią audio v6/v3,
- wszystko bez żadnego płatnego wywołania API.

## ZMIANY (tylko pliki z allowlisty; zakres r2)
1. `media/E01_sc7/zbuduj_spec_sc7.py`: usunięty wpis ('UJ8-10', 'start') z `PRZYJETE` (eksport v2 bez odbioru w STATUS, SHA pliku ≠ manifest — EVAL r1 F1); komentarz z przyczyną; przykład w docstringu `--generuj UJ8-22`.
2. `media/E01_sc7/spec_sc7_flash480.json`: przebudowany skryptem; UJ8-10 START = OCZEKUJE z placeholderem, `gotowy_do_generacji` false.
3. `media/E01_sc7/README.md`: przykład `--generuj UJ8-22` (było UJ8-25; UJ8-25…27 tylko po decyzji właściciela, karta P2 w. 41); lista przyjętych bez UJ8-10, z przyczyną.
4. `RAPORT_WIDEO_sc7_sc8_PRZYG_01_r1_tabela.md`: wiersz UJ8-10 → OCZEKUJE (ślad r2 na górze).
5. Ten raport. Sc8, napis „T−9” (decyzja orkiestratora) i reszta bez zmian.

## TESTY (PRAWDA/FAŁSZ)
1. PRZYJĘTA (START) wyłącznie: UJ8-22, UJ8-25 v2, UJ8-26, UJ8-30 (sc7; skrypt: „gotowe do generacji: 4”), UJ9-15 v2 (sc8: 1); UJ8-10 = OCZEKUJE: PRAWDA.
2. Klipy spec = ujęcia w kartach: sc7 29, sc8 16; sumy montażu = oś (147,7917 s; 88,8334 s), różnica < 1 klatki: PRAWDA.
3. `zloz_sc7.sh --dry-run` → 0, `zloz_sc8.sh --dry-run` → 0: PRAWDA.
4. Przykład `--generuj` w README sc7 wskazuje ujęcie bez blokady z klatką PRZYJĘTA (UJ8-22): PRAWDA.
5. Macierz DIFF RAZEM = 0; skan „polecenie (błąd)” 0: PRAWDA.
6. Zero płatnych wywołań, flagi `--generuj` nie użyto: PRAWDA.

Koszt bez zmian: 172 s + 98 s = 18,23 USD (0,0675 USD/s).

## BLOKADY
- 40 z 45 klipów bez przyjętej klatki START (9 ujęć trybu klatek bez KONIEC) — OCZEKUJE na FC grafiki.
- UJ8-10: przyjęcie dopiero po odbiorze eksportu w STATUS i zgodnym SHA.
- Sprawdzanie SHA klatki z manifestem przy `--generuj`: osobny temat WIDEO-SHA-KLATEK (kolejka orkiestratora).

## NASTĘPNY KROK
Ocena Evaluatora i FC (BG-08).

DEPLOY: nie dotyczy
PUSH: NIE WYKONANO
