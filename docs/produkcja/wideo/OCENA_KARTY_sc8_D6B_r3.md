# Ocena KARTY-sc8-D6B, runda 3

Evaluator, 2026-12-09. Wytwór: `f576db8` (brief 3+/3−, ANALIZA 4+/4−). **Werdykt: PASS.**

| Pkt | Wynik | Dowód |
|---|---|---|
| 1. Blok 32, klatka końcowa | TAK | Prompt pozytywny brzmi teraz: „to the LEFT of its pulled-back empty chair, with a small gap of air between her and the chair”. Zakaz przeniesiono do negative: „Marta touching the neighbour chair”. Zgodne z kartą (UJ9-03 i UJ9-14: Marta mija krzesło za oparciem, „nie dotyka go”), bez nowej treści. Ślad „było → jest” jest. |
| 2. Negacje (mój skaner) | TAK | Skaner szukał słów not, no, never, without, don't, doesn't, isn't, nothing, none, nobody oraz końcówki n't. Prompty pozytywne rozpoznawał po bloku `STYLE…` nienależącym do „Negative”. Brief, bloki 30–45: 19 promptów, 0 trafień. `_poprawki`, FRAME 2–3: 2 prompty, 0 trafień. |
| 3. ANALIZA | TAK | l. 89: puste krzesło odsunięte ok. 0,5 m, jak `UJ7-01_start_v5`. l. 94: „fourth row counted from the screen”; Tomek na pasie pod telebimem, zgodnie z UJ9-01. l. 101: Tomek przy lewym końcu 3. rzędu, ok. 3 m, 2,8 s; zszedł poza kadrem. l. 161 (R10): Marta robi dwa kroki wzdłuż konsoli, za oparciem krzesła sąsiadki; Tomek idzie przejściem środkowym od 3. rzędu do 4. Wszystko zgadza się z kartą i blokami 30–45. Każda zmiana ma ślad „D6B r3: było …”. |
| 4. Trafienia w briefie | TAK | Linie 1023, 1370, 1408 i 1463 zaczynają się od „> **Ślad (KARTY-sc8-D6B r2)**” i zawierają tylko cytaty „było → jest”. Grep po 5 plikach (bez śladów i cytatów): brak aktywnych „second row”, „pushed in” przy krześle sąsiadki, „in front of the screen” i telefonu ściennego. |
| 5. Macierz | TAK | Przeliczyłem ją własnym parserem pól „Dołącz”, „Plik wyniku” i nagłówków klatek końcowych, z domknięciem i dziedziczeniem statusu. Brief 5.0, karta A0.5 i instrukcja (tabele A+B): 56 wierszy, diff 0. |
| 6. Allowlista i usunięcia | TAK | Zmienione są tylko brief (linia śladu bloku 32, prompt końcowy, negative) i ANALIZA (l. 89, 94, 101, 161). Każde z 7 usunięć zastąpiono poprawioną linią ze śladem. Usunięć poza zakresem nie ma. Okna A0.4 są identyczne z wersją sprzed `8c3754e`. Stem v3 bez zmian. Brak sekretów i identyfikatorów modeli. |

## Uwagi (poza tematem, nie blokują)

- Brief nadal ma prompty wstrzymanych bloków 23–28 (sc. 7); instrukcja je wyklucza.
- Przerwa S06-001 → S06-002 = 11,46 s to nadal zgłoszenie do orkiestratora.
