# EVAL KARTY-sc9-A03 r1

Evaluator (niezależny), 2026-12-10. Oceniany commit: 6ba2481. Wszystko sprawdziłem od zera: grep, diff i oba narzędzia.

GOAL (dosłownie): Karta sc9 nie wstrzymuje już UJ13-07 i UJ13-09 z powodu D-S9-1. Zamiast tego podaje jedyny pozostały warunek: wygląd zdjęcia w telefonie (FA) zaakceptowany przez właściciela przed wideo (ECHO-230). Treść jest spójna we wszystkich miejscach karty.

## Werdykt: **PASS-WITH-NOTES**

## Kryteria
1. **PRAWDA.** Grep „D-S9-1|UJ13-07|UJ13-09|WSTRZYM|wstrzym|ON HOLD” znalazł „WSTRZYMANE” tylko w śladzie „było” w A0.3 pkt 8. Aktywnych wstrzymań z powodu D-S9-1 jest 0. Inne trafienia to rekwizyty, kadr, koszt i kontrola, bez statusu.
2. **PRAWDA, warunek wiąże całą kartę.** Warunek FA stoi w A0.2 (l. 40), w A0.3 pkt 8 (l. 94–96, z nazwą UJ13-07 i UJ13-09), w bloku UJ13-07 („Do akceptacji właściciela przed wideo”) i w sek. 5 pkt 4. **Uwaga Operatora o bloku UJ13-09:** brak dopisku w tym bloku nie pozwala wygenerować UJ13-09 bez akceptacji, z trzech powodów:
   - A0.3 jest „nadrzędna wobec A0.1–A0.2 i sek. 0–7” (l. 48). Blok UJ13-09 leży w sek. 4, a pkt 8 wprost wymienia „przed wideo UJ13-07 i UJ13-09”.
   - Start UJ13-09 to „ten sam kontakt”, czyli obraz FA.
   - Brief, blok 9, ma „ON HOLD do akceptacji zdjęcia FA (dziedziczy status bloku 7)”.

   Kryterium 2 czytam w granicach allowlisty, czyli tylko wpisy o D-S9-1 i o statusie ujęć. FAIL nie jest uzasadniony.
3. **PRAWDA.** Diff ma 5 linii: 2 usunięte i 3 dodane w A0.3 pkt 8. Ślad zawiera pełny dawny tekst.
4. **PRAWDA.** DIFF RAZEM = 0. Polecenie (błąd) 0.

Pozostałe sprawdzenia:
- Blokady z innych powodów (D-S9-2…6, Q-01…Q-07) zostały bez zmian.
- Wiek jest bez liczby („małe”, l. 96 i 163).
- `--stat`: 2 pliki, oba z allowlisty.
- Raport ma 340 słów, GOAL podany dosłownie.

## Uwagi
- **N1.** Pkt 8 mówi, że lista jest „ta sama” w nagłówkach briefu, w briefie sek. 6 i w analizie sek. 6. Tymczasem `ANALIZA_gotowosci_scena9_Oslo_i_T7.md` l. 88 i l. 118 nadal ma „WSTRZYMANE do D-S9-1: UJ13-07, UJ13-09”. Plik leży poza allowlistą i poza kartą, więc nie łamie GOAL. Na osobny temat albo notę orkiestratora: ślad ECHO-230 w analizie.
- **N2.** Dla czytelności przy najbliższej edycji można dodać w bloku UJ13-09 odsyłacz „warunek FA: A0.3 pkt 8”. Nie jest wymagany, bo warunek już wiąże ten blok przez sekcję nadrzędną.
- **N3.** `DECYZJE_DO_WLASCICIELA_sc9-12.md` l. 35 nadal ma Q45 jako „BLOKADA”. To rejestr spoza tematu.

## Zakres poprawki
Nie jest wymagana. N1 i N3 trafiają do kolejki orkiestratora.
