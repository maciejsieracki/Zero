# FC WIDEO-sc7-sc8-PRZYG-01 (rundy 1–2)

**WERDYKT: PRZYJĘTA.** Licznik rund: 2. Punkt odniesienia: wytwór `media/E01_sc7/`, `media/E01_sc8/`.

## AutoBot FC 1–7
1. **Zlecenie przed startem:** 4dc6d9d (15:36) jest przodkiem 56573df (15:47, r1). Plik zlecenia ma jeden commit, więc GOAL jest bez zmian. Raporty r1 i r2 cytują GOAL dosłownie.
2. **ID:** wszędzie `WIDEO-sc7-sc8-PRZYG-01`. Forma `_` występuje tylko w nazwach plików.
3. **Zakres r2 (nota a0ecf59):** diff spec w 386c1a6 zmienia tylko UJ8-10 (PRZYJĘTA → OCZEKUJE, `first_frame` null). Przykład `--generuj` to UJ8-22. Błąd śladu (`commit -a`) jest odnotowany w dfb15ef. Treść jest poprawna, nauka zapisana.
4. **EVAL na artefaktach:** r1 FAIL wskazał UJ8-10 z SHA. r2 przeliczył SHA plików i przebudował spec bez sieci.
5. **Moja kontrola niezależna** (`unshare -rn`, własny skrypt na kartach i osiach):
   - `zloz_sc7.sh --dry-run` i `zloz_sc8.sh --dry-run`: kod 0.
   - Nagłówki ujęć w kartach: 29 / 16 (UJ8-05/06 i UJ9-11/12 łączone). Spec: 29 / 16, ID w kolejności osi.
   - Suma segmentów osi: 3547 kl. = 147,7917 s (v6) i 2132 kl. = 88,8333 s (v3). Długość osi jest identyczna z dokładnością do 1 klatki. Różnica montażu względem spec dla żadnego klipu nie przekracza 1 klatki.
   - Generowanie: 172 / 98 s, zgodnie z kartą P2 A0.2 (172 s).
   - `first_frame` wskazuje 5 plików: UJ8-22, -25 v2, -26, -30 i UJ9-15 v2. Żaden nie ma wyniku FAIL.
6. **N3 (UJ8-25):** nie wymaga r3.
   - Kryteria 1–7 i wymaganie 3 zlecenia definiują gotowość tylko statusem klatki, a ten jest prawdziwy.
   - Płatne wywołanie wymaga jawnego `--generuj` i `--limit-usd` (zgoda właściciela). `generate_audio` jest domyślnie false.
   - Blokada w karcie P2 w. 41 dotyczy generowania „z tym dźwiękiem”.
   - GOAL i zakaz płatnych wywołań nie są naruszone.
   - PwN nie ukrywa uwagi, ale jest niepełna: **UJ8-26 też ma `gotowy_do_generacji = true` i też jest w bloku UJ8-25…27.** EVAL tego nie wskazał.
7. **Rejestr:** wiersz w `REJESTR_TEMATOW.md` nadal mówi „w toku, runda 2 (FAIL)”. Orkiestrator powinien wpisać ZAMKNIĘTY i dodać ten FC.

## Warunek przyjęcia (osobny temat, nie r3)
Temat WIDEO-SHA-KLATEK (rejestr, kolejka) trzeba rozszerzyć przed pierwszym `--generuj` w sc7. Bramka `--generuj` ma dodatkowo odmawiać:
- ujęć z blokadą karty: UJ8-25…27 (do decyzji właściciela) i UJ8-09 (do Q25);
- trybu `--audio-echo218` w tych ujęciach.

Pole `gotowy_do_generacji` ma uwzględniać te blokady. Do tego czasu README sc7 jest jedynym zabezpieczeniem.

## Najsłabszy element
`gotowy_do_generacji` w spec sc7 ignoruje blokady karty. UJ8-25 i UJ8-26 są oznaczone jako gotowe, choć karta P2 w. 41 wstrzymuje je do decyzji właściciela. Bramka płatnej generacji tego nie egzekwuje.
