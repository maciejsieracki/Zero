# Ocena KARTY-sc8-D6B, runda 1

Evaluator, 2026-12-09. Wytwór: `8c3754e` (tylko 5 plików). **Werdykt: FAIL (pkt 6).**

| Pkt | Wynik | Dowód |
|---|---|---|
| 1 | TAK | Obejrzałem `UJ7-01_start_v5` z wycinkiem. Puste stanowisko jest po lewej Marty w tej samej konsoli. Telefon stoi na lewym końcu, przy lewym monitorze. Model zgadza się z `S6-stanowisko_ref_v6`. Plansza `popoludnie_v6` pokazuje ten sam front konsoli. Kamera w UJ9-03…14 zostaje po jednej stronie linii Marta–Tomek: Marta po prawej, patrzy w lewo. Nikt nie przeskakuje strony. |
| 2 | TAK | Własny pomiar stemu v3: długopis 3,00; krzesło 3,80; słuchawka 0,09 i 0,43; odłożenie 4,80; siadanie 3,00. Różnica wobec karty ≤ 0,05 s. |
| 3 | TAK | Tabela A0.4 bez zmian. |
| 4 | TAK | Trafienia tylko w śladach „było”, skreśleniach i negative promptach. |
| 5 | TAK | 19 promptów pozytywnych, 0 negacji. |
| 6 | **NIE** | Trzy tabele są identyczne (diff = 0), ale nie zgadzają się z blokami. (a) Bloki 1 i 18 dołączają wynik B1 („jeśli powstał”), a macierz tego nie pokazuje. (b) Klatki końcowe 37 i 42 dołączają „te same pliki”, czyli też wynik 32 koniec (i 30). Macierz tego nie podaje. (c) Macierz nie ma kolumny statusu, której wymaga BG-05. Bloki 23–28 nadal są „WSTRZYMANE” w instrukcji (BG-04). |
| 7 | uwaga | Wezwanie, akcja i odebranie telefonu to nie jest para pytanie→odpowiedź, więc ECHO-172/176 nie mają tu zastosowania wprost. UJ9-03 wypełnia 7 s bez martwego kadru, ale Marta reaguje dopiero ok. 4 s po kwestii. Decyzja należy do orkiestratora. |
| 8 | TAK | Ślad „było → jest” jest przy każdym ujęciu i bloku. Pełny stary tekst: `9e6e671`. Brak sekretów. |

## Poprawka

Uzgodnić macierz z polami „Dołącz” we wszystkich czterech miejscach. Do bloków 1 i 18 dodać B1. Do klatek końcowych 37 i 42 dodać 32 koniec i 30. Dodać kolumnę „status” z dziedziczeniem i wyjąć bloki wstrzymane z instrukcji.

## Uwagi

- Według karty Marta siedzi w „drugim rzędzie”, a kamera stoi „między 2. a 3. rzędem”. Na `UJ7-01` przed Martą są co najmniej 3 rzędy. W UJ9-08 Tomek przechodzi ok. 6–8 m w 2,8 s. Trzeba poprawić opis rzędu albo tempo.
- Na `UJ7-01` krzesło pustego stanowiska jest odsunięte, a karta mówi „wsunięte”.
- `ANALIZA_gotowosci` nadal podaje, że UJ9-10 czeka na nagranie.
