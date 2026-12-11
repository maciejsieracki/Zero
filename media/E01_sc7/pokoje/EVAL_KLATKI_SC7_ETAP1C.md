# EVAL: klatki sc. 7, etap 1C (niezależny)

**Werdykt zbiorczy: PWN.** W4 lokalny_v3 PASS, W1 r2 lokalny_v1 PASS, UJ8-24 START lokalny_v1 PWN. Przyjęte z FC (nie oceniane ponownie): UJ8-12 PASS, UJ8-28 lokalny_v2 PASS, UJ8-16 PWN.

Kolejność: karta, obraz, hash, raport.

## Weryfikacja
- SHA-256 wejść i wyników zgadzają się z `.meta.json`. Koszt 0 USD. Wywołań płatnych i wideo nie było.
- Własny skrypt: W4 i W1 mają 0 zmienionych pikseli poza zapisaną maską. W UJ8-24 jest 8 pikseli (x 146-153, y 869-876) zmienionych o 1 poziom, choć w zapisanym PNG maska ma tam 0. To zaokrąglenie słabej alfy przy zapisie maski. Zmiana jest niewidoczna.

## Obraz (1x i jasność x3)
- **W4 v3:** front drzwi piekarnika jest jednolicie ciemnoszary. Szwu przy y≈940 i niebieskawego pasa już nie ma.
- **W1 v1:** biała rama zniknęła, płytek nie ma. Szary pas między deską a lodówką to cień z klatki wyjściowej, a nie ślad retuszu.
- **UJ8-24 v1:** front ciemny, płytek nie widać. Między garnkiem a pokrywką zostały blade niebieskawe smugi. Przy 1x nie czytają się jako płytki, więc to uwaga kosmetyczna. Vera i lodówka bez zmian.
- **Spójność frontu kuchenki (W1, W4, UJ8-24, UJ8-28):** we wszystkich czterech klatkach front jest ciemnoszary, ma złotą rączkę, szybę piekarnika, czajnik i garnek. Białego frontu nie ma nigdzie.
- Szwów, mglistych prostokątów i zmian w postaciach nie ma.

## Zalecenie
Przekazać do FC. Uwagę o 8 pikselach dopisać do meta UJ8-24. Smugi w UJ8-24 nie uzasadniają kolejnego retuszu. Dalej pokazanie właścicielowi (ECHO-362).
