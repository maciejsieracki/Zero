# Zlecenie PORZADKI-sc7-sc8-03 — stan stołu w bloku 26 (UJ8-27)

- Wyzwalacz: pytanie Q1 sesji graficznej z FC GRAF-API-006. UJ8-27 ma DECISION_REQUIRED, bo nie wiadomo, czy na stole jest talerz. Decyzja techniczna orkiestratora (ciągłość rekwizytów, nie wygląd ani scenariusz): TAK. Stół w bloku 26 ma ten sam stan co w UJ8-24 START v2 i bloku 28.
- GOAL: prompt bloku 26 briefu sc7–8 (UJ8-27 START i KONIEC) opisuje stan stołu zgodny z ciągłością M10, bloku 24/UJ8-24 START v2 i bloku 28, w tym talerz na podkładce ze sztućcami, chyba że karta P2 lub kadr wprost wyklucza stół z kadru.
- Zakres:
  1. Ustal kanoniczny stan stołu w sc7 (karta P2, brief bloki 23–28, REJESTR_UWAG K-010 i K-012, M10_mirrored.png obejrzany narzędziem Read). Jeśli źródła są ze sobą sprzeczne, STOP z DECISION_REQUIRED.
  2. Dopisz do promptu bloku 26 (START i KONIEC) brakujące elementy stanu stołu widoczne w kadrze. Do negatywu dopisz ich brak (np. „empty table, missing plate”).
  3. Ślad „było → jest” poza blokiem kodu, z PEŁNYM poprzednim tekstem (lekcja z FC GRAF-sc7-D2-BRIEF).
- Allowlista: docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc7_sc8.md (tylko blok 26); raport w docs/produkcja/grafika/.
- Poza allowlistą: obrazy, inne bloki, DECYZJE.md, statusy.
- Reguła przeciw samooszukiwaniu: nie opisywać stołu z pamięci ani z bloku 28 bez sprawdzenia, czy stół jest w kadrze UJ8-27 (karta P2: kamera i plan). Nie dopisywać rekwizytów, których nie ma w źródłach.
- Kryterium: prompt i negatyw bloku 26 spójne ze źródłami; macierz check DIFF 0; skan_zestawu 0 błędów. Scenariusze: S-ZESTAW, S-MACIERZ.
- Procedura naprawcza: FAIL → ta sama pozycja wraca, rundy do skutku (ECHO-240).
- Git: commit i push przed raportem; bez merge w toku.
