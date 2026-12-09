# Ocena: POPRAWKI_PACZKA_01_sc7_sc8 (commit c743d91), runda 1

**Werdykt: FAIL**

## Najważniejsza pozycja: odbicie M10 i baza B2 (pkt 5)

- §0.6 każe odbić M10 „before use”, a (f) dopisuje „mirror left-to-right”. Prompty kuchni (UJ8-20, -23 START/KONIEC, -24, -25, -29) mówią „the attached M10 image mirrored left-to-right”. Agent nie wie, czy dołączyć plik już odbity. Jeśli dołączy odbity plik, a prompt każe go odbić, kuchnia może się odwrócić drugi raz.
- Alternatywa „your own B2 if you still have it” wskazuje plik spoza repo, którego nie oceniono (ECHO-219, §0.6). Wtedy klatki tej samej kuchni mogą powstać na dwóch różnych bazach.

**Poprawka:** jedna reguła. Pobrać M10, odbić poziomo, zapisać jako `M10_mirrored.png` i dołączyć ten plik. W promptach pisać: „the attached kitchen image (already mirrored, use as is)”. Usunąć wariant z własnym B2.

## Pozostałe

1. Prompty odwołują się do „attached STYL frames”, ale żadna lista (f) ich nie zawiera. Trzeba wskazać 12 URL z INSTRUKCJA_DLA_CZATU, krok 1.
2. UJ8-29 (HOLD) dołącza odrzucony UJ8-24 z paczki 01 jako wzór rekwizytów i kotwic. Ma dołączać UJ8-24 START v2 po przyjęciu i dziedziczyć jego status. Według karty §3 krzesło w UJ8-29 jest „odsunięte”, a nikt tego nie sprawdza.
3. Rejestr ma wpis K2-001 „UJ8-04 START — blokuje wykonanie”, a POPRAWKI go nie omawia. Trzeba napisać, czy K2-001 wstrzymuje poprawkę filara.
4. W UJ8-04 FC pisze „okna bez zmian”, a maska obejmuje wewnętrzne połowy okien. Poszerzenie okien jest konieczne, ale należy to napisać wprost.
5. W UJ9-16 checklista każe porównać z UJ9-15, ale nie podaje pliku. Trzeba napisać „wg karty UJ9-15: wzrok w lewo-w górę”.
6. Eksport UJ9-10 ma nazwę `_v2`, a §0.2 rezerwuje dla eksportów sufiks `_1920x1080`. Trzeba ujednolicić.
7. Uwaga dla orkiestratora: ECHO-227 (commit 2df3eb3, po wytworze), pkt 3, zabrania wysyłania ujęć czekających. Gotowe prompty w §4.1 i §4.2 mogą wymagać usunięcia.

## Punkty 1–9

| Pkt | Wynik |
|---|---|
| 1 | OK. Porównałem 8 klatek: UJ8-01, -04, -11, -12, -23 START, -23 KONIEC, UJ9-02, -16. Liczby i obszary zgodne z FC; FC wygrywa (UJ8-04, -23 START, UJ9-16). Drobna różnica opisana w poz. 4. |
| 2 | OK. Przyjęte: UJ8-10, -22, -26, -30. D2: UJ8-25, -29 i koniec UJ8-24. D6: UJ9-04…07, -10 oraz UJ9-03. UJ9-02 i UJ9-16 bez D6, zgodnie z kartą (dyżurna przy swoim biurku; „od strony biurka Marty”). |
| 3 | OK. Prompty pozytywne bez negacji. Brak liczby lat Agi. Telefon ścienny tylko w negative promptach i w prozie, która go odwołuje. |
| 4 | Błąd w poz. 2. Łańcuch UJ8-23 START → KONIEC → UJ8-24 wymuszony kolejnością. |
| 5 | 60 URL ma status 200. Jedyny 404 to sam prefiks z reguły budowania adresów. Plansza sali poprawna. Instrukcja odbicia niejednoznaczna. |
| 6 | OK. Folder paczka_02 bez kolizji nazw. UJ8-01 i UJ9-02 mają `_v3` i przebieg 3. Uwaga w poz. 6. |
| 7 | OK. Nowa geometria maski i regeneracja przy śladzie zgodne z V-62 i V-63. |
| 8 | OK. Próg 29 px tylko dla UJ8-23 („usta małe” jest wyłącznie w tym wierszu karty). UJ8-25 ma 40 px. |
| 9 | OK. K-004…K-018 odpowiadają klatkom. Diff zawiera wyłącznie dopisy. |
