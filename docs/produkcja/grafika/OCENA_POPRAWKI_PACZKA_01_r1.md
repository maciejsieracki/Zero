# Ocena: POPRAWKI_PACZKA_01_sc7_sc8 (c743d91), r1

**Werdykt: FAIL**

## Najważniejsza pozycja: odbicie M10 i baza B2 (pkt 5)

- §0.6 każe odbić M10 „before use”, a prompty kuchni mówią „the attached M10 image mirrored left-to-right”. Plik już odbity może zostać odwrócony drugi raz.
- „Your own B2 if you still have it” to plik spoza repo, nieoceniony (ECHO-219, §0.6). Grozi to dwiema różnymi bazami kuchni.

**Poprawka:** jedna reguła. Pobrać M10, odbić go poziomo i dołączyć jako `M10_mirrored.png`. W promptach napisać: „the attached kitchen image (already mirrored, use as is)”. Usunąć wariant z własnym B2.

## Pozostałe

1. Prompty wymagają „attached STYL frames”, których nie ma w żadnym (f). Wskazać 12 URL z INSTRUKCJA_DLA_CZATU, krok 1.
2. UJ8-29 (HOLD) dołącza odrzucony UJ8-24 z paczki 01 jako wzór rekwizytów i kotwic. Powinien dołączać UJ8-24 START v2 po przyjęciu i dziedziczyć jego status. Nikt nie sprawdza, czy krzesło jest „odsunięte” (karta §3).
3. Rejestr K2-001: „UJ8-04 START — blokuje wykonanie”; POPRAWKI milczy. Rozstrzygnąć, czy wstrzymuje filar.
4. W UJ8-04 FC zapisało „okna bez zmian”, a maska obejmuje wewnętrzne połowy okien. Trzeba to napisać wprost.
5. Checklista UJ9-16 odwołuje się do UJ9-15, ale nie wskazuje pliku. Napisać: „wg karty: wzrok w lewo-w górę”.
6. Eksport UJ9-10 ma nazwę `_v2`, a §0.2 przewiduje dla eksportów `_1920x1080`.
7. ECHO-227 pkt 3 (późniejsze) zabrania wysyłania ujęć czekających. Prompty §4.1–4.2 mogą wymagać usunięcia.

## Punkty 1–9

| Pkt | Wynik |
|---|---|
| 1 | OK. Porównane: UJ8-01, -04, -11, -12, -23 START, -23 KONIEC, UJ9-02, -16. Liczby i obszary zgodne, wygrywa FC. Wyjątek: poz. 4. |
| 2 | OK. Przyjęte 4. D2: UJ8-25, -29, koniec UJ8-24. D6: UJ9-03…07, -10. UJ9-02 i -16 niezależne od D6 (karta). |
| 3 | OK. Prompty pozytywne nie mają negacji ani liczby lat Agi. Telefon ścienny jest tylko w negative promptach i w prozie, która go odwołuje. |
| 4 | Błąd w poz. 2. Łańcuch UJ8-23 START → KONIEC → UJ8-24 jest wymuszony kolejnością. |
| 5 | 60 URL zwraca 200 (404 tylko sam prefiks). Plansza sali poprawna. Odbicie niejednoznaczne. |
| 6 | OK. Nazwy nie kolidują. UJ8-01 i UJ9-02 mają `_v3` i przebieg 3. Wyjątek: poz. 6. |
| 7 | OK. Zgodne z V-62 i V-63. |
| 8 | OK. Próg 29 px dotyczy tylko UJ8-23, UJ8-25 ma 40 px. |
| 9 | OK. Wpisy K-004…018 odpowiadają klatkom, w rejestrze są wyłącznie dopisy. |
