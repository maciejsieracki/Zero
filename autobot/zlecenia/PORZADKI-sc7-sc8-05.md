# Zlecenie PORZADKI-sc7-sc8-05 — liczniki przebiegów i nazwy plików w paczce 01

- Wyzwalacz: Eval PORZADKI-sc7-sc8-04 (b11554a, 295fcd9) oraz FC 80a40e7 („najsłabszy element”). Pola (h) w §3.4–3.10 wskazują pliki, które już istnieją (UJ8-12 `_v2`, UJ8-20 `_v2`, UJ8-23 START `_v2`, UJ8-01 `_v3`). Tabela §0.1 podaje „other 12 … pass 2 of 5”. Grozi to nadpisaniem przyjętych plików (narusza §0.2).
- GOAL: każda sekcja §3 paczki 01 oraz tabele §0.1 i §1 podają przebieg i nazwę pliku wyniku zgodne ze STATUS_WERYFIKACJI_2026-12-10 i ze stanem plików w repo, a żadne pole (h) nie wskazuje istniejącego pliku jako nowego wyniku.
- Zakres:
  1. Dla każdej klatki w §3 i tabelach §0.1 i §1: aktualny przebieg (ostatni oceniony + 1) według STATUS_WERYFIKACJI oraz nazwa następnego wolnego `_vN` (sprawdzić `find media/grafika_wyniki`). Klatki PRZYJĘTE oznaczyć jako przyjęte i nie generować ich.
  2. N2: tabela §0.1 zgodna z §1 co do liczby klatek. Usunąć rozjazd o jedną klatkę, który istniał już przed tematem.
  3. N4: REJESTR_UWAG K-004, pole „Wynik”: wynik v2 = BLOCK (FC GRAF-API-010), ze śladem.
  4. Każda zmiana ze śladem „było → jest” z PEŁNYM poprzednim tekstem, poza blokami kodu i poza środkiem tabel (ślad pod tabelą).
- Allowlista: media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md (nagłówki §3.x, pola (h), tabele §0.1 i §1); media/grafika_brief/REJESTR_UWAG_WIDEO_DO_KLATEK.md (pola „Stan”/„Wynik” tylko dotyczące przebiegów); raport w docs/produkcja/grafika/.
- Poza allowlistą: prompty, negatywy, metody (c), wejścia (f), obrazy, brief, DECYZJE.md.
- Reguła przeciw samooszukiwaniu: nie liczyć przebiegów z nagłówków paczki (to one są nieaktualne). Źródłem jest STATUS_WERYFIKACJI i pliki FC. Nie uznawać nazwy za wolną bez `find`. Tabele sprawdzić w surowym tekście, czy są ciągłe.
- Kryterium: 0 pól (h) wskazujących istniejący plik; liczby przebiegów zgodne ze STATUS dla każdej klatki (tabela kontrolna w raporcie); §0.1 = §1; macierz check DIFF 0; skan_zestawu 0 błędów poleceń. Scenariusze: S-ZESTAW, S-MACIERZ.
- Procedura naprawcza: FAIL → ta sama pozycja wraca; rundy do skutku (ECHO-240).
- Git: commit i push przed raportem; bez merge w toku.
