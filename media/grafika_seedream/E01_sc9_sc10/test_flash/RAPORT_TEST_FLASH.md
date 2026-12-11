# Raport testu modelu B (ECHO-281)

Test A/B: 6 przyjętych klatek wygenerowanych ponownie w modelu B (tańszy) tym samym promptem i tymi samymi referencjami co w modelu A. Skrypt: `fala_test_flash.py`. To NIE jest decyzja; porównanie A/B zrobi niezależny Evaluator.

**Metoda.** Prompt i referencje odtworzone kodem oryginalnych skryptów i zweryfikowane skrótami z `log_wywolan.jsonl` (6 z 6 identyczne; UJ10-04 z wersji briefu sprzed zmiany telefonów). Model B przyjmuje do 10 referencji, użyto 1–6, więc różnicy referencji nie ma. Generowanie od nowa z referencjami, nie edit-mode. Jedna próba na klatkę, 2560x1440, bez ponowień, nic nie nadpisano. Wywołania oznaczone TEST_FLASH, poza rundami. Koszt wg cennika (obraz + wejścia), nie wg rachunku dostawcy.

| Klatka | Koszt B vs A (USD) | Wstępna uwaga |
|---|---|---|
| UJ11-22 v2 (twarz Very) | 0,018 vs 0,059 | Twarz spójna. Kadr szerszy (głowa mniejsza, widoczne ramiona), tło wyraźne: tablica z kartkami i komoda zamiast okna z firanką; kartki to możliwy tekst. |
| UJ11-16 v1 (Vera i Marek) | 0,018 vs 0,083 | Dwie postaci, trzy krzesła, poprawnie. Pokój uproszczony: brak obrazka, makramy, półki, kosza; komoda bez szklanej witryny, lodówka większa. |
| UJ11-18 v1 (Marek, plan średni) | 0,018 vs 0,075 | Układ pokoju bliższy bazie niż w A; Marek bliżej okna, twarz poprawna. Brak koszyka na lodówce, lampa przycięta. |
| UJ11-24 v1 (plan szeroki) | 0,018 vs 0,067 | Pokój wierny. Poza Marka inna: stoi przy zlewie, patrzy w kamerę (A: opiera się, patrzy w bok). Brak koszyka i przyborów. |
| UJ13-04 v1 (blat, bez postaci) | 0,018 vs 0,043 | Bez postaci. Brak okna z miastem, lampa ucięta, laptop ledwo widoczny; więcej stosów kartek. Tekst jako rozmyte kreski, jedna gruba ciemna belka. |
| UJ10-04 v3 (kolejka) | 0,018 vs 0,043 | 14 osób, dwa telefony, bez maseczek. Budynek lekko zmieniony (dodatkowe okno, przesunięty daszek). Kilka osób bliżej frontu. |

**Koszt.** Model B: 0,108 USD (6 x 0,018). Model A za te same klatki: 0,370 USD. Różnica 0,262 USD. Rejestr wydatków po teście: 6,299 USD łącznie (limit z ECHO-254 nieobowiązujący wg ECHO-280).

**Wstępne uwagi.** Obraz poprawny technicznie (rozdzielczość pełna, bez wyraźnych błędów anatomii na oglądzie). Różnice dotyczą drobnych rekwizytów, pozy i kadru, nie twarzy. Wymaga zweryfikowania przez Evaluatora: spójność twarzy na pikselach, tekst na kartkach, układ pokoju względem bazy.
