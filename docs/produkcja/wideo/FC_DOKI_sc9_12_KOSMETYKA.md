# FC DOKI-sc9-12-KOSMETYKA (runda 1)

Wytwór 5839c88, EVAL b85a467 (PwN). Sprawdzone na `git show 5839c88` i `autobot/DECYZJE.md`.

## WERDYKT: ODRZUCONA (runda 2, ta sama allowlista)

## Punkty FC
1. Zlecenie i GOAL są bez zmian od 4a83d78. OK.
2. ID i runda (r1) są spójne w zleceniu, commicie, EVAL i rejestrze. OK.
3. Diff obejmuje tylko 5 wskazanych miejsc i każde ma ślad. Macierz daje DIFF RAZEM = 0, skan daje błąd 0. OK.
4. EVAL nie w pełni opiera się na artefaktach. Pkt 2 uznaje „po ECHO-230” za zgodne z faktem tylko na podstawie historii pliku, bez sprawdzenia treści. U1 wskazuje tylko Q46.

## Co ukrywa PwN
- Nowa l. 3 („Stan na 2026-12-10, po ECHO-230”) wprowadza w błąd. Sugeruje, że arkusz uwzględnia ECHO do 230. Tymczasem Q38 (ECHO-223), Q39 (224), Q40 (225), Q43 (228) i Q44 (229) wciąż mają status BLOKADA lub „czeka”. Q46 (ECHO-231) też. Zsynchronizowano tylko Q45. Problem blokuje ten temat.
- Nowy przykład w l. 5 („Q43 B, Q44 A”) nadal używa pytań rozstrzygniętych (ECHO-228, 229). To ta sama wada, którą zgłaszała uwaga N2. Spełnia GOAL tylko literalnie.

## Runda 2 (tylko l. 3 i l. 5)
- l. 3: zapisać prawdziwy stan, np. „Stan na 2026-12-09, po ECHO-221; dopisano tylko Q45 (ECHO-230). Q38–Q40, Q43, Q44 i Q46 rozstrzygnięte w ECHO-223…231, jeszcze nie naniesione”.
- l. 5: w przykładzie użyć tylko otwartych pytań (np. Q47–Q51).

## Osobny temat
Pełne naniesienie ECHO-223…231 (Q38–Q40, Q43, Q44, Q46) na arkusz to zmiana merytoryczna. Nie blokuje rundy 2.
