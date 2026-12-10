# Zlecenie GRAF-API-001-mala-Aga-A (sesja graficzna)

- Wyzwalacz: ECHO-242/243/244 (sesja graficzna generuje wszystkie grafiki orkiestratora); obraz A małej Agi czeka od ECHO-237 i nie ma go w repo (sprawdzone 2026-12-10).
- Wykonawca: sesja graficzna (claude/grafika-api), kontrola AutoBot w całości u niej, limit: 1 generacja + 5 poprawek.
- GOAL: obraz wzorcowy A małej Agi `AGA_P2_mala_glowny.png` (3:4, 1728×2304 lub najbliższy obsługiwany format 3:4 z jawnym przeskalowaniem) według media/grafika_brief/REF_MALA_AGA_sc7.md (FC b778714): prompt §4.2 dosłownie, jedyny załącznik `media/referencje/postacie/AGA_dzis34_glowny.jpg`, checklista §5.
- Tylko obraz A. Obrazy B–D dopiero po akceptacji A przez właściciela (zapis ECHO).
- Kryterium: FC sesji graficznej PRZYJĘTA na podstawie checklisty §5 (EVAL i FC w plikach) ALBO raport niepowodzenia po 5 poprawkach.
- Reguła przeciw samooszukiwaniu: Evaluator ocenia obraz według checklisty §5 punkt po punkcie, patrząc na obraz, a nie na prompt; nie wolno „poprawiać” promptu poza tym, co wskazał FAIL; wiek nigdy liczbą.
- Wynik: media/grafika_api/2026-12-10_mala_Aga_A/ (obraz, prompt, parametry, SHA-256, EVAL, FC, RAPORT); commit+push na claude/grafika-api.
