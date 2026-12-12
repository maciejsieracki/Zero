# EVAL: ściany kuchni sc7, etap 0C (ECHO-380/383)

**Werdykt: FAIL** (zwrot do operatora, 0 USD). Niezgodność rzutu z promptem to błąd, nie PWN.

## Zgodne
- Uwagi ECHO-380 są w rzucie v4, tabeli i promptach: W1 stół z krzesłami; W2 kawałek lodówki, krzesełko, kredens z drzwiczkami; W4 szafka prosta, lodówka w rogu.
- Lodówka spójna: róg W1/W4, drzwi ku W3; na W2 bok i pas frontu, na W4 bok i front.
- Poprawki 0B: kuchenka na skraju R1 opisana; stół i krzesła poza R4 (0 punktów).
- Prompty 460–643 słów (limit 650). Dry-run: 0 zadań sieciowych, brak pliku zgody, rejestr bez zmian (MD5). DIFF RAZEM = 0, skan: kod 0.

## Błędy
1. **Trzecie krzesło poza kadrem R1 i KA.** Krzesło (537–573, 457–493): w R1 1/9 punktów w wachlarzu, w KA 0/9. Prompt W1 („exactly three chairs… one at the right front”), tabela W1 i KADR UJ8-24/28 („three chairs”) każą je pokazać. Kontrola łączy krzesła w grupę, więc „0 niezgodności” jest fałszywe.
2. **R4: szafka zasłania lodówkę.** Promień przez róg szafki (254, 302) trafia front lodówki przy x=221: pas 195–221 (ok. 35% frontu, dół) jest za szafką. Prompt W4: „nothing… covers it”. To zarzut właściciela z ECHO-380; raport nazywa to „wąskim pasem”.

## Drobne
Dywanik: „striped” w W1/W4, „patterned” w W2.

## Do zrobienia
Przesunąć krzesło lub kamerę (albo opisać ucięte trzecie krzesło). Przestawić R4 lub cofnąć szafkę. Kontrola każdego krzesła osobno. Potem ponowny EVAL.

Raport operatora czytany po ocenie; nie zgłasza punktu 1.
