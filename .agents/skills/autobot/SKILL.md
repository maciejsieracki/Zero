---
name: autobot
description: "Koordynuj w ZERO kolejkę AutoBot, hooki GitHub Actions, przekazanie między rolami, odbiór START, Obronę i Final Control. Stosuj przy wznawianiu prac, kontroli przestojów i obsłudze wyników."
---

# AutoBot ZERO

## Hook po każdym wyniku

Przeczytaj [instrukcję Hooks](../../../autobot/HOOKS.md), [rejestr](../../../autobot/REJESTR_TEMATOW.md) i [zasady trwałe](../../../autobot/WYBORY_TRWALE.md). Sprawdź najnowsze decyzje właściciela, dostępne role i stan każdej próby. To projektowy profil ZERO. Nie przenoś filtrów scen ani kosztów na inne projekty.

1. Po wyniku sprawdź wersję i dowód. Zachowaj ID i licznik. Użyj [walidatora](../../../autobot/check_hook.py) przed dodaniem nowego pliku w autobot/zero-events. Zapisuj jeden commit na push. Nie modyfikuj poprzednich zdarzeń.
2. Odbierz przebieg dla konkretnego SHA, wiersz ROUTE i kartę dispatch. Hook tworzy kartę. Uruchomienie roli należy do aktywnego koordynatora. Bez dostępnego odbiorcy wpisz WAIT. Nie raportuj pracy w tle na podstawie samego sukcesu Actions.
3. Dla projektu, ID, roli i próby sprawdź wcześniejszy przydział. Przekaż raz i zweryfikuj START z pierwszą czynnością na właściwym SHA. Rejestruj oddzielnie przydział, START, wynik i blokadę. Nie licz jednego agenta dwukrotnie. Zakończoną rolę wznów przez followup_task, jeśli jest dostępna. Po 404 sprawdź odbiór przed alternatywnym przekazaniem.
4. Operator → niezależny EVAL → przy uwagach ten sam Operator w Obronie → ponowny pełny EVAL → tylko czysty PASS do odrębnego FC → integracja dokładnie ocenionej wersji. DONE nie zastępuje werdyktu. Załącz pełną [checklistę grafik](../../../.claude/skills/zero-weryfikacja-zdjec/SKILL.md) z danymi bieżącego obrazu. Pięć poprawek po oryginale. Obrona bez zmiany obrazu nie zwiększa licznika. Po wyczerpaniu bez PASS zatrzymaj zmiany.
5. Przy BLOCK zapisz przyczynę, dowód, właściciela, termin kontroli i warunek odblokowania. Kontynuuj dozwolone niezależne pozycje. Po wznowieniu szukaj wyniku bez odbioru i przydziału bez START. Heartbeat jest awaryjny. Nie odkładaj gotowego przekazania do następnego sprawdzenia.
6. Zdarzenie nie nadaje zgody na koszt, uruchomienie nowej puli, publikację ani zniesienie HOLD. Przed przekazaniem użytkownikowi sprawdź komplet FC, SHA i zgodność paczki. Raportuj tylko potwierdzony stan.
