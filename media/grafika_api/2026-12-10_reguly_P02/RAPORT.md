# GRAF-API-003-reguly-P02: raport

STATUS: FC PRZYJĘTA (FC_r4.md), po 4 rundach z 6
DOMAIN: proces / reguły generowania i weryfikacji klatek
TEMAT: GRAF-API-003-reguly-P02
GOAL: 4 nowe błędy z weryfikacji paczki 02 (FC_P02 p. 7) są w rejestrze i mają regułę generowania (rób / nie rób) oraz regułę weryfikacji (sprawdź), w checklistach i w instrukcji.
ZMIANY (tylko dopisy, 0 usuniętych linii względem d366f65):
- docs/produkcja/REJESTR_BLEDOW_E01.md: B-239 (stan tablicy się cofa), B-240 (postać lub mebel poza przypisanym miejscem), B-241 (eksport z cyfrowego zbliżenia), B-242 (CLEAR mimo uwag z rejestru); dopis przy B-112 o progu ust; zawartość paczki; licznik 238 + 4 = 242.
- docs/produkcja/CHECKLISTY_KONTROLI_E01.md: §5a „Uzupełnienie 2026-12-10” z punktami K-47…K-52 oraz wiersze w tabeli pokrycia.
- docs/produkcja/wideo/INSTRUKCJA_generowania_i_weryfikacji_klatek.md: §11 z regułami rób / nie rób / sprawdź.
DECYZJE ŹRÓDŁOWE: f1a8ded (zawartość paczki, próg K-17, K4), 581464d (próg skali: > ×1,5 = BLOCK; od ×1 do ×1,5 z zapisaną skalą i plikiem natywnym), 17309b6 pkt 4 i KOREKTA 2 zlecenia (brak elementu paczki = WAIT procesowy).
RUNDY: r1 FAIL (format tabel, licznik), r2 FAIL (próg ×1,5 bez źródła), r3 EVAL PASS-WITH-NOTES / FC ODRZUCONA (BLOCK dowodu przypisany do złego źródła; błąd zlecającego), r4 PASS-WITH-NOTES / FC PRZYJĘTA.
NAJSŁABSZY ELEMENT (FC): skutek WAIT dla wszystkich elementów paczki opiera się częściowo na KOREKCIE 2. 17309b6 pkt 4 mówi tylko o pliku natywnym i maskach. Do noty orkiestratora w DECYZJE.
UWAGI KOSMETYCZNE (nie blokują): w wierszu B-241 źródła 581464d i 17309b6 są w kolumnie „Test / dowód”, a nie w kolumnie „Źródło”; drobne sformułowanie „jeśli ich brak”.
KOSZT: 0 USD.
DEPLOY/PUSH: NIE WYKONANO (scala orkiestrator).
