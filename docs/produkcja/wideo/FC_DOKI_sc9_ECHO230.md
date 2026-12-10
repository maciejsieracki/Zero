# FC DOKI-sc9-ECHO230 (po rundzie 1)

Wytwór: 32b4416. EVAL: f9bb33b (PASS-WITH-NOTES). Punkt odniesienia: `git show 32b4416` i bieżący stan obu plików.

## Werdykt: PRZYJĘTA

## Kontrola
1. Zlecenie cb85f81 (16:09:38) powstało przed wytworem 32b4416 (16:10:51). Po cb85f81 plik zlecenia się nie zmienił. GOAL w raporcie jest dosłownie taki sam jak w zleceniu.
2. ID DOKI-sc9-ECHO230 jest takie samo w zleceniu, raporcie, EVAL, śladach „było” i rejestrze.
3. EVAL odwołuje się do diffu 32b4416 i do własnego grepu, nie do raportu. Numery linii (74, 88, 118–119, 124–126; 35, 145, 162, 1038) zgadzają się z diffem. W pkt 7 jest „karta sc8” zamiast sc9 (plik `KARTY_UJEC_scena8.md`), to drobiazg.
4. Moje powtórzenia: grep „D-S9-1|Q45|WSTRZYM|BLOKADA” w analizie daje 4 wpisy, w decyzjach 5. Żaden nie wstrzymuje UJ13-07/09, poza śladami „było” i treścią pytania oznaczoną jako ślad. Wynik `macierz_zaleznosci.py check`: DIFF RAZEM = 0. Wynik `skan_zestawu.py`: polecenie (błąd) 0. Warunek FA jest w każdym zmienionym wpisie. Wieku nie podano liczbą. Q55, Q56, Q74, Q75 i wiersze D-S9-2…4 są bez zmian.
5. Licznik rund: 1. Wszystkie dokumenty mają r1, a rejestr podaje „runda 1”.
6. Rejestr (c0ff5d9): „w toku, runda 1 (Operator 32b4416, EVAL f9bb33b PwN) → FC”. To zgadza się ze stanem sprzed FC. Zamknięcie tematu należy do Orkiestratora.

## N1: rozstrzygnięcie
Decyzje l. 171, wiersz „Źródło” w bloku Q45: „Analiza dopisuje »alternatywa: stopklatka w montażu«”. Zdanie jest w czasie teraźniejszym, a analiza l. 88 ma tę alternatywę już tylko w śladzie „było”. Odsyłacz jest więc nieaktualny. Zdanie nie mówi jednak, że UJ13-07/09 są wstrzymane ani że decyzja jest otwarta. Samo zaznacza, że stopklatka dotyczy formy ujęcia (Q73) i obrazu dziewczynek nie omija. Stoi pod nagłówkiem „ROZSTRZYGNIĘTE ECHO-230” i akapitem „Rozstrzygnięcie”. Czytelnik nie wyczyta z niego stanu sprzecznego z GOAL. Kryteria 1–3 są spełnione. To kosmetyka, nie powód do odrzucenia.

N2–N4 też nie ukrywają uwag o GOAL, dowodzie, zakresie ani granicach. N2 i N3 leżą poza allowlistą. N4 to jawny ślad.

## Najsłabszy element
Decyzje l. 171 (N1): nieaktualny odsyłacz do analizy w czasie teraźniejszym, w obrębie allowlisty. Operator mógł go poprawić w tej rundzie, a nie poprawił.

## Uwagi do osobnego tematu
- Decyzje l. 171: dopisać „(przed ECHO-230)” przy cytacie o stopklatce.
- Decyzje l. 5: przykład „Q45 C” podać inną literą lub innym pytaniem. Decyzje l. 3: zaktualizować „Stan na … po ECHO-221”.
- Analiza: nagłówek sek. 6 „Otwarte decyzje” obejmuje rozstrzygnięte D-S9-1. Do rozważenia nagłówek „Decyzje” albo adnotacja przy wierszu.
