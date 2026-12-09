# FC: INSTRUKCJA-sc8-SPOJNOSC (d1c5887, a95f529, 1b8c5f3)

**Werdykt: ODRZUCONA.**

| Pkt | Wynik | Dowód |
|---|---|---|
| 1 | TAK | Temat otwiera nota ea7a8ba. Nota d7e2f35 wpisała allowlistę r1 po d1c5887, co sama przyznaje. Rozszerzenie zapisano przed a95f529. b156d65 przyjmuje odstępstwa r2 po fakcie. ID i GOAL bez zmian. Licznik = 2. |
| 2 | **NIE** | Kolejność pracy agenta: STYL, brief, B1, B2, 10 klatek z 3.1–3.10 (pkt 4a), tabela A po kolei. Etykieta „WSTRZYMANY” agenta nie myli: pkt 4a działa wcześniej, a pkt 5(1) i pkt 6 ją objaśniają. **Błąd:** w tabeli A bloki 9, 21, 25 i 29 (UJ8-10, -22, -26, -30) mają status „gotowy”. Paczka 01, §2, uznaje je za PRZYJĘTE: „do not … regenerate”, tylko eksport. Agent wygeneruje je od nowa z briefu pod tą samą nazwą (`E01_SC07_UJ8-10_start.png`). Powstanie dubel wzorca ciągłości dla UJ8-04, -25 i -29. |
| 3 | TAK | v3/v2 w blokach 1, 18, 22 i 23 zgadzają się z (h) w 3.1, 3.6 i 3.8. Brak `koniec_v2` w bloku 22 to nie luka: 22k powstaje z 3.7, jedyny odbiorca (3.8) wymienia `UJ8-23_koniec_v2.png`, a tabela A nie dołącza 22k. |
| 4 | TAK | `check`: DIFF RAZEM = 0. Tabela B ma 17 wierszy (10 z paczki, blok 18, 6 D2), czyli tyle, ile daje moje domknięcie. Tabela B nie ma promptów. |
| 5 | TAK | Pkt 6 kieruje bloki 31 i 44 tylko do 3.9 i 3.10. Blok 18 jest w tabeli B do przyjęcia v3. Instrukcja wiąże agenta, więc nieścisłości l. 42 i l. 135 paczki niczego nie zmieniają. |
| 6 | TAK | Zmienione są tylko 3 pliki: INSTRUKCJA, brief i karta scena6. Brak sekretów, identyfikatorów modeli i wieku Agi liczbą. grafika_wyniki i referencje nietknięte. Odstępstwa są w notach. |

## Najsłabszy element

Bloki 9, 21, 25 i 29 mają w tabeli A status „gotowy”, choć paczka 01 uznała te klatki za przyjęte. Oceny r1 i r2 tego nie sprawdziły.

## Poprawka (r3, w limicie)

Te 4 wiersze trzeba przenieść do statusu „PRZYJĘTA — tylko eksport `_1920x1080` wg paczki 01 §2”. Status ma być taki sam w briefie i w A0.5 (DIFF 0). W pkt 4a trzeba dopisać 4 eksporty.

## Uwagi niewiążące

- Przedrostek „WSTRZYMANY — czeka na:” przy wierszach paczki 01: lepiej dać osobny status w skrypcie.
- Brief §0 pkt 2 (dla właściciela) nadal mówi „ujęcia od 1 do 45” po kolei.
