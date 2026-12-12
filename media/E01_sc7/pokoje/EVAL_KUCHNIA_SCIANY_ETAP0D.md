# EVAL: ściany kuchni sc7, etap 0D (rzut v5)

**Werdykt: FAIL.** 0 USD.

## OK
- Uwagi ECHO-380 są w tabeli i promptach: W1 stół z 3 krzesłami; W2 drzwiczki kredensu, krzesełko, skraj lodówki; W4 wolna lodówka, prosta szafka.
- Lodówka spójna na W1, W2, W4: róg W1/W4, drzwi ku W3.
- Prompty 465-641 słów (limit 650). Dry-run: 0 zadań sieciowych. Brak pliku zgody i wpisów v2 w logu. GEOMETRIA odtworzona identycznie. Macierz 0, skan 0.

## Błędy
1. **Kredens zasłonięty na W2.** Rzut: „nie zasłaniają kredensu”; prompt W2: „doors clearly visible”. Z SVG (oko 1,5 m, krzesło 0,9 m): w R2 tylne krzesło zasłania 15 z 17 punktów frontu do ok. 0,75 m, czyli dolne drzwiczki. Stół zasłania 13 z 17 punktów do 0,42 m. W R1 i KA zasłonięte jest 7 z 17 punktów. Kontrola v5 sprawdza zasłanianie tylko dla lodówki.
2. **W1 sprzeczny:** kredens „in the corner”, a obok „no corner cabinet” (także w neg).
3. `KARTY_UJEC_P2.md` w linii 216 nadal podaje 0,6 m i rzut v2.

## Uwagi
- Stół: prompt W1 podaje 2,5 m, rzut 2,4 m.
- Kadr KA: z kuchenki widać ok. 4%, garnek jest poza kadrem (35,8 st > 34,0 st), a w UJ8-24 i UJ8-28 Vera w nim miesza.
- Szafka 45 cm i przerwa 1,0 m: decyzja operatora, właściciel jej nie potwierdził.

## Poprawka (0 USD)
- Przestawić tylne krzesło.
- Dodać do kontroli zasłanianie kredensu, krzesełka i futryny.
- Usunąć „corner cabinet” z W1.
- Poprawić linię 216 w `KARTY_UJEC_P2.md`.
