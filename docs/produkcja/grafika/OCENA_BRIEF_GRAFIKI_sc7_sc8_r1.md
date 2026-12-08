# Ocena: BRIEF-GRAFIKI-sc7-sc8, runda 1 (commit 675827c)

Evaluator niezależny. Przedmiot: `docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc7_sc8.md`. Briefu nie zmieniano.

## Werdykt: PASS-WITH-NOTES

## Sprawdzenia
1. **Liczba i ID ujęć — OK.** NUMERACJA_SCEN_E01: sc. 7 = blok P2 (`UJ8-`), sc. 8 = dawna sc. 6 (`UJ9-`). Karty mają 29 ujęć (UJ8-01…30, 05/06 łączone) i 16 (UJ9-01…17, 11/12 łączone), razem 45. Brief ma 45 bloków o tych samych ID. Tryb klatek: 6 + 3 = 9 klatek końcowych, zgodnie z kartami.
2. **Prompty wyrywkowo — OK.** Sprawdzone: UJ8-04 (Dąbrowski), UJ8-17 (Vera, start i koniec), UJ8-25 i UJ8-28 (mała Aga), UJ8-30, UJ9-03 (start i koniec). Kadr, strony, ręka z rekwizytem, stan drzwi i krzesła zgadzają się z kartami. Okna ust biorą wartości z A0.3, która jest nadrzędna. Szafa dwudrzwiowa idzie za kartą, nie za scenariuszem (L435), co jest poprawne. Nie znalazłem wymyślonych szczegółów. Zakazy z rejestru są obecne: brak tekstu, ukłony (ECHO-190), 16:9, liczba osób.
3. **Referencje — OK.** Wszystkie ścieżki `media/…` i dokumentów istnieją, podobnie jak nazwy plików postaci. Nie ma ich tylko dla nazw wyników do wygenerowania, co jest oczekiwane.
4. **Użyteczność — OK.** Plik ma 260 KB, więc nie da się go wkleić w całości, ale sekcja 0 każe wklejać go blokami. Jeden blok to około 5 KB i jest samodzielny. Blok „WKLEJ NAJPIERW” zaczyna się w L18 i jest krótki.
5. **Decyzje — częściowo.** D2 jest jawna, a każde ujęcie z Agą ma oznaczenie WSTRZYMANE. D6 i D7 też są jawne, ale bloki zależne od D6 nie mają oznaczenia (patrz U1).
6. **Higiena — OK.** Brak sekretów, ścieżek bezwzględnych i ID modeli. Commit zmienia tylko ten plik.

## Uwagi do poprawy
- **U1:** w tabeli sek. 6 D6 obejmuje „UJ9-01, 04…09, 11/12”. Tymczasem B4 i sek. 4.3 podają tło z telefonem dla UJ9-04…07, -10 i -13, a blok UJ9-10 dołącza B4. Trzeba ujednolicić listę i dodać w nagłówkach bloków zależnych dopisek „zależne od D6”, tak jak przy D2.
- **U2:** B-193 wymaga zwrotu „no bow, no head bow, no nodding greeting” przy powitaniu i pożegnaniu. W negative UJ9-04 („Kowalska, słucham.”) i UJ8-17 („Dobranoc.”) warto dodać „head bow”. Kiwnięcie z karty (UJ8-02, UJ9-03) zostaje dozwolone.
- **U3:** reguła „EXACTLY TWO people in the foreground” w UJ8-17 i UJ8-18 kłóci się z tym, że Marek albo Vera stoi daleko w tle. Lepiej: „EXACTLY TWO people in the whole frame”.
- **U4 (drobna):** w nagłówku stanu źródeł warto dopisać, że ECHO-210 dotyczy E03 i nie wpływa na obraz.
