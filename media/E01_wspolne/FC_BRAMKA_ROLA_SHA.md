# FC BRAMKA-ROLA-SHA — runda 1 (Final Control)

**Werdykt: PRZYJĘTA Z ZASTRZEŻENIEM.** Wytwór 806f521, EVAL a8331b8 (PwN, 167/177).

## 1. Zlecenie
Zlecenie b8283c1 (20:57) powstało przed 806f521 (21:00) i nie było później zmieniane; GOAL bez zmian. ID i runda 1 są spójne w zleceniu, raporcie, EVAL i rejestrze. Commit dotyka tylko allowlisty; ODBIORY (w. 1–44) nietknięte.

## 2. Próby własne (kopia repo w scratchpadzie)
- 6/6 przyjęć → PASS.
- Kopia START UJ8-22 przemianowana na `_koniec`, z wpisem KONIEC i wierszem „UJ8-22 KONIEC” → ODMOWA („ten sam sha256 … takze dla roli start”). Gdy wpis ma inny sha256 → ODMOWA.
- `_start_koniec`, `_start-koniec`, `_Koniec_START`, `_startkoniec`, każda × START/KONIEC → ODMOWA (8/8).
- W `.py`/`.sh` nie ma żadnego wywołania `status_sek_a()`.

EVAL opiera się na artefaktach; wyniki zgodne.

## 3. Uwagi EVAL
- **Uwaga 1** jest **osobnym tematem**, nie wadą GOAL. Potwierdzam: po dopisaniu „UJ8-22 KONIEC” START UJ8-22 dostaje ODMOWĘ, a UJ8-26 nadal PASS. Mechanizm z DT-BRAMKA-ROLA, identyczny przed 806f521.
- **Uwaga 3** jest **osobnym tematem (drobnym)**. GOAL (b) dotyczył roli jawnej i ten punkt jest spełniony. Potwierdzam, że „XUJ8-12 KONIEC” liczy się jako wiersz UJ8-12. Bramki to nie otwiera: UJ8-12 nie ma wpisu w ODBIORY.
- **Uwaga 5** to **kosmetyka**. Regułę opisuje komentarz w w. 51–52.

PwN nie ukrywa żadnej wady GOAL.

## 4. Rejestr
Wiersz 174 zgadza się z GOAL. Jego status („w toku, runda 1: Operator”) nie uwzględnia jeszcze 806f521, a8331b8 ani tego FC. Orkiestrator powinien go zaktualizować przy zamknięciu.

## 5. Kontrole
- Macierz: DIFF RAZEM = 0.
- Skan: polecenie (błąd) 0.

## Zastrzeżenie
Przed pierwszym odbiorem KONIEC trzeba w STATUS sek. A dopisać jawnie „ID START” dla tego ID. Granicę z lewej w selektorze wiersza (w. 113/120) należy dodać w osobnym temacie.
