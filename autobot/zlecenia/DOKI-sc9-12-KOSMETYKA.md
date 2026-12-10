# Zlecenie: DOKI-sc9-12-KOSMETYKA

- **Wyzwalacz:** ECHO-262. Kosmetyka z FC 3eaccdd oraz EVAL f9bb33b (temat DOKI-sc9-ECHO230).
- **GOAL:** w DECYZJE_DO_WLASCICIELA_sc9-12.md poprawić 3 miejsca:
  - l. 171: dopisać „(przed ECHO-230)”;
  - l. 5: przykład bez Q45;
  - l. 3: data stanu.
  W ANALIZA_gotowosci_scena9 nagłówek sekcji 6 ma nie obejmować rozstrzygniętej D-S9-1. W EVAL f9bb33b poprawić literówkę „karta sc8” przez dopisek erraty (bez zmiany historii oceny).
- **Allowlista:** te pliki, tylko wskazane miejsca.
- **Reguła przeciw samooszukiwaniu:** zakaz zmian merytorycznych i zakaz przepisywania treści decyzji. Każda zmiana ma ślad.
- **Kryterium binarne:** diff obejmuje tylko te 5 miejsc. Macierz DIFF = 0, skan błąd = 0.
- **Procedura naprawcza:** jeśli zmiana wymaga decyzji, oznaczyć DECISION_REQUIRED.

## Runda 2 (po FC e8147be ODRZUCONA)
- **Wyzwalacz:** powrót po FAIL, runda 2/3, ten sam ID.
- **Zakres:** wyłącznie l. 3 i l. 5 DECYZJE_DO_WLASCICIELA_sc9-12.md (pozostałe 3 miejsca z r1 zostają).
  - l. 3: prawdziwy stan, np. „Stan na 2026-12-09, po ECHO-221; dopisano tylko Q45 (ECHO-230)” + adnotacja, że Q38–Q40, Q43, Q44, Q46 są rozstrzygnięte (ECHO-223…231), ale nienaniesione (osobny temat DOKI-sc9-12-ECHO-SYNC).
  - l. 5: przykład wyłącznie z pytań otwartych (Q47–Q51) — sprawdzić każde w dzienniku decyzji.
- **Reguła przeciw samooszukiwaniu:** nie wolno uznać przykładu za poprawny po sprawdzeniu tylko jednego pytania; każde Q w przykładzie i w adnotacji weryfikowane w autobot/DECYZJE.md z numerem ECHO. Zakaz nanoszenia rozstrzygnięć na tabelę (to osobny temat).
- **Kryterium binarne:** diff r2 dotyka tylko l. 3 i l. 5; każde Q w l. 5 nie ma ECHO; macierz DIFF = 0, skan błąd = 0.
