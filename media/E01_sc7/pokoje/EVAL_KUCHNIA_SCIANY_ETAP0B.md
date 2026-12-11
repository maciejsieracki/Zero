# EVAL: ściany kuchni sc7, etap 0B (ECHO-380/383)

**Werdykt: FAIL** (zwrot do operatora, 0 USD). Niezgodność rzutu z listą to błąd, nie PWN (skill weryfikacji, ECHO-366).

## Zgodne
- Każda uwaga ECHO-380 i rozstrzygnięcie ECHO-383 jest w tabeli v3, na rzucie i w promptach: W1 stół i 3 krzesła; W2 kawałek lodówki, krzesełko, kredens z drzwiczkami; W4 szafka prosta, lodówka w rogu, nic przed nią.
- Lodówka spójna: róg W1/W4 w rzucie, na skraju W2 (front z uchwytem) i na W4.
- Referencje tylko M10 (kształt, styl); odstęp 0,6 m jednolity.
- Prompty 539-624 słów (limit 650). Dry-run: 0 zadań sieciowych, brak pliku zgody, płatna ścieżka zablokowana.
- Macierz DIFF RAZEM = 0, skan zestawu: kod 0.

## Błędy
1. **R1 a kuchenka.** Lewa krawędź R1 biegnie z (420, 655) do (190, 360): front kuchenki (palnik 243/405) jest w wachlarzu. Prompt W1 mówi „the stove is outside the frame”, lista W1 „bez kuchenki”. Dodatkowo klatki UJ8-24/28 z prawie tej samej pozycji (KA 420/650) mają kuchenkę na lewym brzegu: W1 przeczy klatkom startowym.
2. **R4 a stół.** Stół (490, 410) i krzesła leżą w wachlarzu R4, a linia wzroku na lodówkę mija środek stołu o ok. 0,37 m (promień 0,55 m): stół zasłania dół lodówki. Prompt W4 zakazuje stołu i krzeseł, lista W4 ich nie ma w kadrze. To ten sam błąd „na ścianie / w kadrze”, który wywołał ECHO-380.

## Do zrobienia
Przestawić lub zawęzić R1 i R4 albo opisać kuchenkę i stół w listach i promptach; potem ponowny EVAL.

Raport operatora czytany po ocenie; nie zgłasza punktów 1-2.
