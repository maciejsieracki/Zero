---
name: autobot
description: "Koordynuj w ZERO zdjęcia, film, audio, montaż, kontrolę P1–P5 i przydziały AutoBota od START do Final Control."
---

# AutoBot ZERO

## ZERO • Każde ujęcie i każda korekta

Scenę 12 (M15, salon Marty), w tym jej korekty i dogrywki, kończymy dotychczasową metodą. Zachowaj rzut, zatwierdzone referencje, kontrolę ciągłości, niezależną ocenę i Final Control. Nie wymagaj makiety 3D ani animowanej prewizualizacji. Ich brak w tej scenie nie powoduje WAIT ani FAIL.

Od następnego bloku po scenie 12, w tym T−5 oraz sceny 13 (13A i 13B), stosuj pełny proces P1–P5. Nie otwieraj ponownie zakończonych prac.

[Standard P1–P5](../../../docs/produkcja/ZERO_P1_P5.md) i [karta ujęcia](../../../docs/produkcja/KARTA_P1_P5.md) obowiązują przed przydziałem w nowym procesie. Dołącz pełne kryteria etapu, konkretne referencje i wcześniejsze błędy. P1 rzut i makieta 3D przed zdjęciami. P2 animowana próba z dialogiem przed Seedance. P3 ograniczenie zmian maską. P4 diagnoza i wybór naprawy. P5 kontrola, montaż i odbiór.

1. Przeczytaj [rejestr](../../../autobot/REJESTR_TEMATOW.md) i [zasady trwałe](../../../autobot/WYBORY_TRWALE.md). Jeden koordynator rezerwuje klucz przed wysłaniem. Git, CI, webhooki i Hooks nie sterują kolejką ZERO. Nie aktywuj integracji.
2. Oddziel sygnał, odbiór, przydział, ACK i START UTC z faktyczną pracą na przypiętej wersji. Niepewny stan uzgodnij bez powtórzenia przydziału. Utrata sesji Operatora oznacza BLOCK.
3. Po czystej ocenie zapisz wynik i zakończ turę. Po autoryzowanym sygnale i sprawdzeniu wyniku koordynator zleca raz odrębny Final Control.
4. Operator → niezależny EVAL → przy uwagach ten sam Operator w Obronie → ponowny pełny EVAL → tylko czysty PASS do odrębnego FC → integracja dokładnie ocenionej wersji. DONE nie zastępuje werdyktu. Załącz pełną [checklistę grafik](../../../.claude/skills/zero-weryfikacja-zdjec/SKILL.md) z danymi bieżącego obrazu. Pięć poprawek po oryginale. Obrona bez zmiany obrazu nie zwiększa licznika. Po wyczerpaniu bez PASS zatrzymaj zmiany.
5. Przy BLOCK zapisz przyczynę, dowód, właściciela, termin kontroli i warunek odblokowania. Kontynuuj dozwolone niezależne pozycje. Po wznowieniu szukaj wyniku bez odbioru i przydziału bez START. Heartbeat jest awaryjny. Nie odkładaj gotowego przekazania do następnego sprawdzenia.
6. Zdarzenie nie nadaje zgody na koszt, uruchomienie nowej puli, publikację ani zniesienie HOLD. Przed przekazaniem użytkownikowi sprawdź komplet FC, SHA i zgodność paczki. Raportuj tylko potwierdzony stan.
