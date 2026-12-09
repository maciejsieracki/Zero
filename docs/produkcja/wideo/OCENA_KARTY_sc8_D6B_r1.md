# Ocena KARTY-sc8-D6B (telefon biurkowy), runda 1

Evaluator, 2026-12-09. Wytwór: commit `8c3754e` (5 plików, inne pliki nietknięte). **Werdykt: FAIL (pkt 6).**

| Pkt | Wynik | Dowód |
|---|---|---|
| 1 | TAK | Obejrzałem `UJ7-01_start_v5` (wycinek x 500–1300, y 540–900). Wolne stanowisko jest po lewej Marty, w jej konsoli. Na lewym końcu stoi telefon przy lewym monitorze. Model zgadza się z `S6-stanowisko_ref_v6`: czarny, słuchawka z lewej, spiralny przewód, klawiatura z prawej. Na `popoludnie_v6` z planszy to ten sam front konsoli, telefon też na lewym końcu (lewe miejsce jest tam zajęte, prompt każe je opróżnić). Kierunki UJ9-03…14: kamera cały czas po południowej stronie linii Marta–Tomek. Marta jest po prawej i patrzy w lewo, Tomek po lewej. Nikt nie przeskakuje strony. |
| 2 | TAK | Mój pomiar stemu v3 (ramki 10 ms): długopis 15,00 → 3,00; krzesło 15,80–16,73 → 3,80; słuchawka 19,09 i 19,43 → 0,09 i 0,43; odłożenie 48,80 → 4,80; siadanie 76,83 → 3,00 (UJ9-14 zaczyna się w 73,833). Wszystko mieści się w ±0,05 s. |
| 3 | TAK | Tabela A0.4 bez zmian, zmieniona tylko notka 11,46 s (ze śladem). |
| 4 | TAK | Aktywnych trafień brak. Są tylko ślady „było”, skreślenia i negative prompty. |
| 5 | TAK | 19 promptów pozytywnych z bloków 30–45: 0 negacji. |
| 6 | **NIE** | Tabele w briefie 5.0, w A0.5 i w instrukcji czatu są identyczne (diff = 0). Nie zgadzają się jednak z blokami. (a) Bloki 1 i 18 dołączają „wynik bloku B1, jeśli powstał”, a w macierzy blok 1 ma „—”, a blok 18 ma tylko „1”. (b) Klatki końcowe 37 i 42 dołączają „te same pliki”, czyli także wynik 32 koniec (i 30). W macierzy 37 koniec ma tylko „37 start”, a 42 koniec ma „42 start; 32 start”. (c) Macierz nie ma kolumny statusu, której wymaga BG-05 (ECHO-227). Bloki 23–28 nadal mają w nagłówkach „WSTRZYMANE” (BG-04). |
| 7 | uwaga | Para S06-001 → S06-002 to wezwanie, potem akcja i odebranie telefonu. To nie jest para pytanie→odpowiedź, więc ECHO-172/176 nie obejmują jej wprost. UJ9-03 wypełnia 7 s bez martwego kadru. Marta reaguje jednak dopiero ok. 4 s po kwestii (3 s ogona UJ9-02 i 1 s zapasu). Decyzja o krótszej osi audio należy do orkiestratora. |
| 8 | TAK | Ślady „było → jest” są przy każdym ujęciu i bloku. Pełny stary tekst jest w `9e6e671`. Sekretów brak. |

## Poprawka (jedna)

Uzgodnić macierz z polami „Dołącz” w czterech miejscach naraz: brief 5.0, A0.5, krok 4 instrukcji i wiersze „Zależność”. Dodać B1 (opcjonalnie) do bloków 1 i 18, dodać 32 koniec i 30 do klatek końcowych 37 i 42. Dodać kolumnę „status” z dziedziczeniem. Bloków wstrzymanych nie umieszczać w instrukcji (BG-04/05).

## Uwagi (nie blokują)

- Rzędy: karta i prompty podają „drugi rząd” i kamerę „między 2. a 3. rzędem, 3. rząd za kamerą”. Na `UJ7-01_start_v5` przed konsolą Marty są co najmniej 3 rzędy, a jeden jest za nią. W UJ9-08 Tomek pokonuje ok. 6–8 m w 2,8 s, a karta nazywa to spokojnym chodem. Trzeba zmienić opis rzędu albo tempo.
- Na `UJ7-01` krzesło pustego stanowiska stoi odsunięte, a karta podaje „wsunięte”.
- `ANALIZA_gotowosci` nadal podaje, że UJ9-10 czeka na nagranie, choć A0.2 wskazuje `E01-S06-006_v4`.
