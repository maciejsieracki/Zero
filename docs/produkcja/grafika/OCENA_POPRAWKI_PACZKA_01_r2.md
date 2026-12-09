# Ocena: POPRAWKI_PACZKA_01_sc7_sc8 (82108dd), r2

**Werdykt: FAIL (pkt 5).**

| Pkt | Wynik |
|---|---|
| 1 | TAK. Wszystkie 7 punktów r1 jest naprawionych w pliku. |
| 2 | TAK. Jedna reguła 0.6; prompty 3.5–3.8 identyczne. M10: kuchenka po prawej, po odbiciu po lewej, jak w UJ8-20, -22, -26, -30 (obejrzane). |
| 3 | TAK. Na UJ8-04 drzwi nie ma. Zwężenie filara zlecił FC P01-a; K2-001 zostaje otwarte. To interpretacja zakresu, nie decyzja produktowa. |
| 4 | TAK. Liczby wynikają z FC: środek filara (689+1130)/2 ≈ 910, 0,27 z UJ8-10, 0,36 ≈ 200/550. Podzakresy maski (650–1150) ≠ filar 689–1130 z E1. |
| 5 | **NIE**, opis niżej. |
| 6 | TAK. Prompty nie mają negacji, wieku dziecka ani telefonu ściennego. |
| 7 | TAK. 58 unikalnych URL zwraca 200. Sam prefiks zwraca 404. |
| 8 | TAK. Usunięto tylko prompty HOLD i B2. Brak sekretów i ID modeli. |
| 9 | TAK. UJ9-02: dyżurna w ostatnim rzędzie, jak w karcie; stanowisko Marty za kamerą. UJ9-16 bez rzędów i krzeseł. |

## Pkt 5: tabela ON HOLD jest niekompletna

Macierz zbudowana z INSTRUKCJA_DLA_CZATU, krok 4:

| Blok (ujęcie) | Dołącza | Wynik |
|---|---|---|
| 37 (UJ9-08) | 32 koniec | HOLD |
| 38 (UJ9-09) | 37 | HOLD |
| 40 (UJ9-11/12) | 37 | HOLD |
| 41 (UJ9-13) | 39 | HOLD |
| 42 (UJ9-14) | 32 | HOLD |
| 30 (UJ9-01) | — | HOLD, bo karta przepisuje je pod D6 |

Tabela je pomija, choć dla D2 podaje UJ8-27/-28 spoza paczki. Plik uznaje INSTRUKCJĘ za ważną „where this file says nothing”, a jej krok 6 każe robić bloki 30–45 po kolei. Brief ma dla nich prompty D6B, a karta D6B dostała FAIL. Agent może je wygenerować.

Żaden prompt w sekcji 3 nie dołącza wyniku wstrzymanego ujęcia.

## Poprawka

1. Do tabeli w sekcji 4 i do listy „Do not touch” w sekcji 1 dopisać, każde z blokiem, po którym dziedziczy HOLD:
   - UJ9-01;
   - UJ9-03 KONIEC;
   - UJ9-08 (start i koniec);
   - UJ9-09;
   - UJ9-11/12;
   - UJ9-13;
   - UJ9-14 (start i koniec).
2. W sekcji 0 dopisać zdanie: „Scene 8 from INSTRUKCJA_DLA_CZATU: only blocks 43 and 45 may be made now; 31 and 44 only via 3.9 and 3.10.”
3. Opcjonalnie:
   - wyrównać podzakresy maski w 3.2;
   - zmienić numer sekcji 6 na 5.
