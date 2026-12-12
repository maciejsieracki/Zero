# EVAL: ściany kuchni sc7, etap 0D (rzut v5, prompty v5)

**Werdykt: FAIL.** 0 USD. Sprawdziłem od zera, raport operatora czytałem dopiero potem.

## OK
- Wszystkie uwagi ECHO-380 są w tabeli i w promptach: W1 stół z 3 krzesłami; W2 kredens z drzwiczkami, krzesełko, kawałek lodówki; W4 lodówka wolna, szafka prosta.
- Lodówka spójna na W1, W2 i W4: róg W1/W4, drzwi ku W3.
- Prompty mają 465-641 słów (limit 650). Dry-run: 0 zadań sieciowych. Brak pliku zgody i wpisów v2 w logu. `GEOMETRIA` odtworzona identycznie. Macierz: DIFF RAZEM = 0. Skan: kod 0.

## Błędy
1. **Kredens zasłonięty (uwaga właściciela do W2).** Rzut twierdzi, że stół i krzesła „nie zasłaniają futryny ani kredensu”. Prompt W2 każe: „doors clearly visible”. Z SVG wynika co innego (oko 1,5 m, krzesło 0,9 m, stół 0,75 m): w R2 tylne krzesło (472-508, 307-343) zasłania 15 z 17 punktów frontu kredensu do wysokości ok. 0,75 m, czyli dolne drzwiczki. Stół zasłania 13 z 17 punktów do 0,42 m. W R1 i KA zasłonięte jest 7 z 17 punktów. `kontrola_wachlarzy_v5` sprawdza zasłanianie tylko dla lodówki.
2. **W1: sprzeczne polecenia.** Kredens ma stać „in the corner”, a jednocześnie są „no corner cabinet” i neg „corner cabinet”.
3. `KARTY_UJEC_P2.md` w linii 216 nadal podaje 0,6 m i rzut v2.

## Uwagi
- Odległość stołu: w prompcie W1 jest 2,5 m, w rzucie 2,4 m.
- Kadr KA: z kuchenki widać ok. 4%, a garnek (243, 405) jest poza kadrem (35,8 st > 34,0 st). Tymczasem w UJ8-24 i UJ8-28 Vera miesza w garnku.
- Szafka 45 cm i przerwa 1,0 m to decyzja operatora, której właściciel nie potwierdził.

## Do poprawy (0 USD)
- Przestawić tylne krzesło z linii widzenia na kredens.
- Dodać do kontroli zasłanianie kredensu, krzesełka i futryny.
- Usunąć „corner cabinet” z W1.
- Poprawić linię 216 w `KARTY_UJEC_P2.md`.
