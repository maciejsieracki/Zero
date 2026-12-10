# EVAL_r2: ZERO-RESEARCH-010-klatki-alternatywy

**Werdykt: PASS-WITH-NOTES** (Evaluator, 2026-12-10, commity 5e0803b i 63a275e)

## Zamknięcie uwag z r1
- **N1: zamknięta, potwierdzona [B].** Plik `src/flux3/pup_prompts_external_vlm.json` istnieje w repo GitHub BFL i ma klucze `t2i`, `i2i`, `t2i_bbox`, `i2i_bbox`. Instrukcja `i2i` zakłada, że model opisów widzi obrazy wzorcowe. README dopuszcza zewnętrzny VLM z `--no-pup` i osobne uruchomienie upsamplera. W rdzeniu ComfyUI (`nodes_flux.py`) nie znalazłem węzła upsamplera, co zgadza się z opisem Operatora.
- **N2–N4: zamknięte.** Próg licencji, rozróżnienie wyników i modelu oraz ranking są oznaczone jako niepotwierdzone. W planie testu jest krok 0 z odczytem LICENSE.md.
- **N5: zamknięta.** Rachunki się zgadzają:

  | Wariant | Czas | Prąd |
  |---|---|---|
  | Opis pisze Claude (162 × 30–90 s) | 1,35–4,05 h | 0,6–1,8 zł; w tekście „1–2 zł”, dolna granica lekko zawyżona |
  | Opisy na komputerze właściciela (162 × 90–270 s) | 4–12 h | do 5,4 zł; w tekście „do ok. 5 zł” |

- **N6: zamknięta jako niepotwierdzona.** Operator dał wyraźne ostrzeżenie przed publikacją. Strony warunków BytePlus są w JS, więc ich treść jest znana tylko ze streszczeń wyszukiwarki. Nie da się więcej z tej sieci.

## Sekcja 2.6 (W8)
Seedream 5.5 i Flash: limity i ceny potwierdzone [B] w r1.

Nano Banana 3, odczyt bezpośredni dokumentacji Gemini (`aistudio.google.com/docs/image-generation.md`):
- do 14 referencji naraz;
- w tym **do 4 postaci** dla spójności i do 10 obiektów;
- nagłówek `x-goog-api-key`;
- cena 0,0504 USD za 2K [B].

FLUX 3 Klein: limit 10 [B].

Ceny BFL i fal.ai, licencje BFL i Google oraz nagłówek fal stoją tylko na odczycie pośrednim, bo fal.ai i bfl.ai są zablokowane w mojej sieci. Oznaczenia są poprawne.

Rachunek FLUX.2 [max] (0,16 + 4 × 0,03 = 0,28 USD) jest spójny z założeniami. Koszt „3 klatki na model, razem poniżej 0,25 USD” też się zgadza: Nano Banana 3 ok. 0,15 USD, Klein ok. 0,04 USD, do tego niewielki koszt tokenów wejścia.

## Allowlista i raport
- Oba commity zmieniają tylko `zestawienie.md` i `RAPORT_r2.md`.
- 12 usuniętych linii to zastąpione wiersze. Nie usunięto żadnej treści, której GOAL nie kazał usuwać.
- `RAPORT_r1.md` bez zmian, brak identyfikatorów urządzenia.
- RAPORT_r2 ma 390 słów, czyli mieści się w limicie.

## Uwagi (nie blokują)
- **N11.** Nano Banana 3: limit 14 referencji i podział na 4 postacie i 10 obiektów można oznaczyć jako [B], źródło powyżej. Limit 4 postaci dopisać przy klatkach z większą liczbą osób.
- **N12.** Wiersze S38–S42 są oddzielone pustą linią od tabeli źródeł, więc nie wyświetlają się jako jej część. Usunąć pustą linię.
- **N13.** Prąd w wariancie z Claude: 0,6–1,8 zł zamiast „1–2 zł”. Drobiazg.
- **N14.** Rekomendację Nano Banana 3 z części 2.6 („najwyżej w rankingu”) opiera się na niepotwierdzonym rankingu. Operator to zaznaczył.
