# FC: ZERO-RESEARCH-010-klatki-alternatywy

**Werdykt: PRZYJĘTA** (Final Control, 2026-12-10, stan po de860de i cf07a3f)

## Sprawdzenia
1. **Kolejność i GOAL.** Zlecenie 1c14e7b (17:59) jest przed wytworem 20c200c (18:09). GOAL w RAPORT_r1 i RAPORT_r2 jest dosłownie taki sam jak w zleceniu.
   - W1–W7 są jawnie wypisane w nagłówku `zestawienie.md` i w rejestrze. Zawężają kryteria (sprzęt 12 GB, wiele referencji, sterowanie z Claude Code) albo dodają sekcje (GGUF, ranking). GOAL się nie zmienia. Progi VRAM dla innych kart zostały.
   - W8 (ECHO-254, pkt 5) dotyczy alternatyw API, które GOAL już obejmował. Sekcja 2.6 tylko go zawęża.
2. **ID i rundy.** ID jest zgodne w zleceniu, plikach, commitach i rejestrze. Są 2 rundy (r1, r2). Poprawki r2 dotyczą tylko N1–N6 i W8.
3. **Dowód w EVAL.** Oba EVAL-e opierają się na odczytach bezpośrednich [B]: README i LICENSE Qwen, README Klein, `pup_prompts_external_vlm.json` (klucze sprawdzone), cennik BytePlus, dokumentacja Gemini. Do tego przeliczenia rachunków i `--stat` commitów. Odczyty pośrednie są nazwane z powodem, czyli zablokowanym hostem.
4. **PwN r2.** Nie ukrywa uwagi blokującej.
   - N14 jest jawny w wytworze („najwyżej w rankingu (niepotw.)”) i w przypisie 5. Nano Banana 3 ma też niezależne uzasadnienie [B]: cenę 0,0504 USD i limit referencji (N11). Rekomendacja w 2.6 wskazuje tylko kandydata do opcjonalnej próby poniżej 0,25 USD, za zgodą właściciela. Nie jest to decyzja zakupowa. Rekomendacja główna (Klein lokalnie) nie opiera się na rankingu.
   - N1 (dowód) w r1 słusznie wymusił rundę 2.
   - N11–N13 to kosmetyka.
5. **Rejestr.** Wiersz kończy się na „→ EVAL r2” i nie ma wyniku de860de (PwN). Tę zaległość zamknie orkiestrator, wpisując FC. Nie jest to wada wytworu.
6. **Identyfikatory urządzenia.** Grep „TURBONASTER”, „31FA5DE6” i „00342-” w drzewie roboczym: 0 trafień.

## Najsłabszy element
Licencje stoją na odczycie pośrednim:
- próg 5 mln USD w licencji Kommunity (FLUX 3 Klein);
- warunki BytePlus dla Seedream;
- warunki BFL i fal.ai.

Rekomendacja główna („Za” 2) opiera się na niepotwierdzonej licencji. Seedream jest już używany do poprawek klatek publikowanego serialu (ECHO-256). Oznaczenia i krok 0 testu są poprawne, ale kryterium 1 jest spełnione tylko w formie „źródło + NIEPOTW.”, a nie potwierdzenia.

## Uwagi do osobnego tematu
- Odczyt bezpośredni LICENSE.md FLUX 3 Klein i Service Specific Terms BytePlus (Seedream) przed publikacją pierwszego odcinka z tymi klatkami. Ze środowiska z dostępem do huggingface.co albo u właściciela.
- W1–W7 nie mają wpisu ECHO w `autobot/DECYZJE.md`. Ich brzmienie jest tylko w wytworze i rejestrze. Dopisać źródło (data, słowa właściciela).
- N11–N13: drobne poprawki w `zestawienie.md` przy następnej edycji. Do tego nagłówek „runda 1” dla stanu po r2.
- Ranking Artificial Analysis odczytać bezpośrednio, zanim posłuży do wyboru płatnej usługi.
- Czas klatki na RTX 5070 zmierzyć w bezpłatnej próbie UJ8-01.
