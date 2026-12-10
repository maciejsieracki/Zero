# Zlecenie: KLATKI-sc7-sc8-SEEDREAM-G

- **Wyzwalacz:** ECHO-258 (Q97 = A, właściciel, 2026-12-10). Odblokowanie: sekcja G (GRAF-API-016 CLEAR po r5, 8c1e0b8). Pilot poprzedniej metody dał FAIL 6/6 (FC 712f243).
- **GOAL:** generator Seedream buduje zlecenia z sekcji G. Dla 19 klatek „od nowa” tworzy żądanie bez wadliwego obrazu GPT (tylko opis klatki i przyjęte referencje). Na koniec wykonuje się płatny pilot 3 klatek w Seedream 5.5 z limitem 0,30 USD.
- **Allowlista:** `media/grafika_seedream/E01_sc7_sc8/` (skrypt, JSON, README, RAPORT_G_*.md, `wyniki/pilot_g/`, REJESTR_WYDATKOW_SEEDREAM.json). Nowe pliki obok starych, starych wyników nie nadpisywać.
- **Zakres techniczny (z G i wiadomości sesji graficznej):**
  - `--fix-z G`;
  - D6 tylko dla UJ9-10 (DU-2);
  - blokady w KODZIE: UJ8-03 (1ae0e85), 8 klatek DU-3 oraz UJ8-23 KONIEC zgodnie z G;
  - 4 klatki „nie” są odmawiane;
  - wejścia JSON z wierszy G;
  - tryb `od_nowa`: brak obrazu 1, prompt opisuje cały kadr (pomieszczenie, ustawienie postaci, kamera, rekwizyty, stan tablicy) na podstawie G, karty ujęcia i briefu, a referencje służą tylko do tożsamości i wyglądu;
  - buty Very: „black flat shoes”.
- **Pilot:** UJ8-02, UJ8-16 i jedna klatka sc. 8 z listy „od nowa”. Ta trzecia musi mieć komplet przyjętych referencji, być bez Marty i bez DU, a uzasadnienie wyboru trafia do raportu. Wszystko w modelu 5.5, `--limit-usd 0.30`, pliki `wyniki/pilot_g/<klatka>_5.5_v1.png`.
- **Reguła przeciw samooszukiwaniu:**
  - Zakaz przemycenia obrazu GPT tej samej klatki jako „referencji”. To było przyczyną kopiowania w 712f243.
  - Zakaz FIX spoza G.
  - Zakaz dopisywania wymogów, których źródło nie zawiera (wzór: U1 UJ8-03).
  - Zakaz wymiarów w pikselach jako polecenia dla modelu, opisujemy je słownie i proporcjami.
  - Zakaz ponawiania płatnych wywołań.
- **Kryterium binarne:** wszystkie warunki muszą być spełnione:
  - dry-run pod `unshare -rn` dla 27 klatek daje 0 błędów i 0 żądań sieciowych;
  - blokady w kodzie odmawiają z kodem 2 (test);
  - żadne żądanie `od_nowa` nie zawiera pliku obrazu GPT tej klatki (test);
  - macierz DIFF = 0, skan błąd = 0;
  - pilot daje 3 PNG z SHA w rejestrze i kosztem ≤ 0,30 USD.
- **Procedura naprawcza:** błąd API kończy się raportem INFRA bez ponawiania. FAIL u Evaluatora oznacza powrót z tym samym ID, a licznik rund rośnie.
- **Kolejność:**
  1. Operator przygotowuje skrypt (bez sieci).
  2. EVAL i FC.
  3. Operator generacji.
  4. Osobny Evaluator na każdy obraz.
  5. FC, potem właściciel.
