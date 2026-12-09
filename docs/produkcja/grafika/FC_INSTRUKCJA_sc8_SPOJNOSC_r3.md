# FC: INSTRUKCJA-sc8-SPOJNOSC r3 (f47e4db)

**Werdykt: ODRZUCONA.**

| Pkt | Wynik | Dowód |
|---|---|---|
| 1 | TAK | Zarzut z r2 usunięty. Bloki 9, 21, 25 i 29 są w tabeli B jako „PRZYJĘTY — tylko eksport”. Pkt 4a mówi „do NOT generate” i podaje 4 nazwy `_1920x1080` zgodne z paczką §2. Pkt 5(0) objaśnia przedrostek. Tabela A nie zawiera żadnej klatki przyjętej ani poprawianej. |
| 2 | **NIE** | Pkt 3 każe zrobić „B1, B2” i dodaje: „use your own earlier result”. W tabeli A B2 ma status „gotowy”, a blok 20 (UJ8-21, kuchnia) ma „Dołącz: wynik bloku B2 `E01_SC07_BAZA_kuchnia.png`”. Paczka 01 (§0.6, L2) mówi: „one rule (replaces the brief's B2) … your own earlier B2 result is not used”. Kuchnia ma powstać z `M10_mirrored.png`. B2 to obraz wygenerowany, odbity i poszerzony. Agent zrobi więc B2 i użyje go w UJ8-21, a UJ8-20, -23 i -24 zrobi z `M10_mirrored`. Powstaną dwie bazy kuchni w jednej sekwencji, czyli dokładnie błąd L2. To jest sprzeczne z GOAL. Przy B1 sprzeczności nie ma, bo paczka dopuszcza „M09 or the B1 result”. |
| 3 | Osobny temat | Brak wzorców UJ8-22, -26 i -30 w „Dołącz” tabeli A był już przed tematem. GOAL dotyczy reguły i statusu, a nie macierzy ciągłości. Zalecam osobny temat dla ciągłości UJ8-21 i UJ8-22 (otwarta w FC P01-b). |
| 4 | TAK | `check`: DIFF RAZEM = 0. Tabela B ma 21 wierszy (4 + 10 + blok 18 + 6 D2), tyle samo co domknięcie. Brak promptów. Tabela A nie zależy od tabeli B. f47e4db: statusy, „Plik wyniku” 9/21/25/29 (nota 0826e3e po fakcie), pkt 4 i 5. Brak sekretów, identyfikatorów modeli i wieku Agi liczbą. Przyjęte pliki nietknięte. |

## Najsłabszy element

B2 nadal jest krokiem pracy i bazą bloku 20, wbrew regule kuchni z paczki 01. To rdzeń GOAL, nie osobny temat.

## Minimalny zakres poprawki

Limit 3/3 wyczerpany: potrzebne ECHO.

1. INSTRUKCJA, pkt 3: zostaje tylko B1, a dalej „make `M10_mirrored.png` by fix package 01 §0.6”.
2. Wiersz B2 przenieść do tabeli B jako „ZASTĄPIONY — `M10_mirrored.png` wg paczki 01 §0.6”. To samo w nagłówku bloku B2 w briefie i w karcie A0.5 (DIFF 0).
3. Blok 20 w briefie: w „Dołącz” zamiast B2 wpisać `M10_mirrored.png`, a w prompcie dać „the attached M10_mirrored image (already mirrored — use as is)”.
4. Wiersze D2 kuchni zostają bez zmian. Dostaną nowe prompty przy zwolnieniu (paczka §4).
