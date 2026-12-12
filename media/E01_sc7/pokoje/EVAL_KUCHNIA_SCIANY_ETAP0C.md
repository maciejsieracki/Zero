# EVAL: ściany kuchni sc7, etap 0C (ECHO-380/383)

**Werdykt: FAIL** (zwrot do operatora, 0 USD). Niezgodność rzutu z listą i promptem to błąd, nie PWN.

## Zgodne
- Uwagi ECHO-380 są w rzucie v4, tabeli i promptach: W1 stół z krzesłami; W2 kawałek lodówki, krzesełko, kredens z drzwiczkami; W4 szafka prosta, lodówka w rogu.
- Lodówka spójna: róg W1/W4, drzwi ku W3; na W2 bok i pas frontu (kąty 3,6–7,1 st), na W4 bok i front.
- Poprawki 0B: kuchenka na skraju R1 opisana; stół poza R4 (sprawdziłem: 0/17 punktów stołu, 0/27 krzeseł).
- Prompty 460–643 słów (limit 650). Dry-run: 0 zadań sieciowych, brak pliku zgody, rejestr bez zmian (ta sama suma MD5). Macierz DIFF RAZEM = 0, skan: kod 0.

## Błędy
1. **Trzecie krzesło poza kadrem R1 i KA.** Krzesło (537–573, 457–493) ma w R1 1/9 punktów w wachlarzu, w KA 0/9. Mimo to prompt W1 („exactly three chairs… one at the right front”), tabela W1 („dokładnie 3 krzesła”) i KADR UJ8-24/28 („three chairs”) każą je pokazać. Kontrola łączy krzesła w grupę („any”), więc wynik „0 niezgodności” jest fałszywy.
2. **R4: szafka zasłania lodówkę.** Promień przez przedni róg szafki (254, 302) trafia front lodówki przy x=221. Pas 195–221 (ok. 35% szerokości frontu, dolna część) jest więc za szafką. Prompt W4 mówi „nothing… covers it”. To dokładnie zarzut właściciela z ECHO-380. Raport podaje to tylko jako „wąski pas”.

## Drobne
- Dywanik: „striped” w W1/W4, „patterned” w W2.

## Do zrobienia
Przesunąć krzesło lub kamerę (albo opisać dwa krzesła i ucięte trzecie). Przestawić R4 tak, aby szafka nie zachodziła na front lodówki, albo cofnąć szafkę. Kontrola krzeseł osobno dla każdego. Potem ponowny EVAL.

Raport operatora przeczytałem po ocenie. Nie zgłasza punktu 1.
