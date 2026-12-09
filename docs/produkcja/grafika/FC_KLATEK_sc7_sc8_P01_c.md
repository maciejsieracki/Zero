# Final Control: klatki sc. 7, paczka 01, węzeł P01-c

- **Podstawa:** obrazy PNG z `paczka_01_21_do_weryfikacji/` obejrzane bezpośrednio i na własnych cropach (scratchpad, poza repo). Ocena Evaluatora: `OCENA_KLATEK_sc7_sc8_P01_c_r1.md`. Raporty .md i manifest nie są dowodem.
- **Techniczne:** SHA-256 czterech PNG = `SHA256SUMS.txt` (sprawdzone `sha256sum -c`). Wszystkie 1672×941 (16:9, bez pasów); eksport 1920×1080 nadal otwarty.
- **Wzorce:** karta P2 sek. 3 (tabela rekwizytów kuchni), sek. 4 (UJ8-25, -26, -29, -30); brief bloki 24 i 28 (WSTRZYMANE, D2); B-030, B-229, B-230; `VERA_P2_35_3_4_prawo`, `_sylwetka`; ciągłość z UJ8-23 KONIEC i UJ8-24 START.

## Wynik

| Klatka | Evaluator | FC |
|---|---|---|
| UJ8-25 START | BLOCK | **ODRZUCONA** (zgoda) |
| UJ8-26 START | CLEAR | **PRZYJĘTA** (zgoda) |
| UJ8-29 START | BLOCK | **ODRZUCONA** (zgoda + nowy błąd F1) |
| UJ8-30 START | CLEAR | **PRZYJĘTA** (zgoda) |

## UJ8-25: ODRZUCONA
- Blokada D2 potwierdzona w briefie (blok 24: „WSTRZYMANE (mała Aga, decyzja D2)”).
- Na pełnym obrazie Aga (x≈1110–1360) ma spokojny uśmiech z zamkniętymi ustami. Karta wymaga „z przejęciem, oczy szeroko, brwi w górę”. Błąd jest realny.
- Poprawka Evaluatora jednoznaczna: po D2 zmienić tylko twarz Agi.

## UJ8-26: PRZYJĘTA
- **Crop `26_hand`:** prawa dłoń (lewa strona obrazu), 4 palce + kciuk, łyżka uniesiona nad garnkiem (lewy dół). To zgodne z tabelą rekwizytów UJ8-25–26.
- **Crop `26_face` wobec `_3_4_prawo`:** szaroniebieskie oczy, kreska eyelinera, kok z luźnymi pasmami, granatowa bluzka z okrągłym dekoltem, wiek ok. 35. Usta zamknięte, półuśmiech. Okno 1,31–3,54 s zaczyna się po klatce START.
- **Wzrok:** w prawo i w dół (karta: „PRAWO-w dół”).
- **Pozostałe:** 1 osoba, brak tekstu.

## UJ8-29: ODRZUCONA
- Blokada D2 potwierdzona.
- **Brak kartek i nakrycia (B-030, B-230):** potwierdzam porównaniem UJ8-24 START z cropem `29_table`. W UJ8-24 na stole leżą kartki, talerz na podkładce i kubek ze sztućcami. W UJ8-29 jest tylko wydruk.
- **Nowy błąd F1, przeoczony przez Evaluatora:** na cropie `29_vera` Vera prawą ręką miesza łyżką w garnku.
  - Karta sek. 3 (UJ8-29–30): „w prawej, opuszczona przy biodrze”.
  - Karta sek. 4: „Vera nieruchomo”.
  - UJ8-30 ma łyżkę przy biodrze (`30_hand`), więc na cięciu 29→30 łyżka przeskoczy.
- **Dłonie Marka (`29_marek`):** Aga siedzi na lewym przedramieniu, a prawa dłoń leży na jej plecach. Liczba palców jest poprawna. Zgodne z UJ8-28.
- **Włącznik przy przejściu:** w UJ8-24 jest przy x≈755, y≈398. W UJ8-29 to miejsce jest prawdopodobnie zasłonięte nogami Agi i ręką Marka, więc to uwaga, nie błąd.
- **Poprawka (po D2), jedna edycja:**
  - opuścić prawą rękę Very z łyżką wzdłuż biodra, jak w UJ8-30;
  - na stole dodać 3 puste luźne kartki, talerz na podkładce i kubek ze sztućcami jak w UJ8-24;
  - wydruk zostawić na brzegu stołu od strony przejścia;
  - reszty nie zmieniać.

## UJ8-30: PRZYJĘTA
- **Crop `30_hand`:** prawa dłoń trzyma łyżkę przy biodrze, lewa dłoń wolna, palce poprawne.
- **Crop `30_face` wobec referencji:** zgodność twarzy, oczu i koka. Usta zamknięte, wzrok w prawo.
- **Strój (`_sylwetka`):** granatowa bluzka i ciemne spodnie z zakładkami.
- **Rekwizyty:**
  - 1 garnek i czajnik na kuchence;
  - pokrywka na blacie;
  - krzesełko puste.
- **Kolejność kotwic (lodówka, makatka, obraz, krzesełko):** zgodna z UJ8-24 i UJ8-29.
- **Plan:** średni, szerszy niż UJ8-26. UJ8-29 dostosować do tej klatki.

## Uwagi niebokujące
- **Pokrywka:** zmienia miejsce na blacie (UJ8-25 przy pojemniku, UJ8-29/30 przy garnku lub lodówce), ale zawsze leży na blacie. Ujednolicić przy poprawkach.
- Brak B2 w repo; kotwice wobec UJ8-24.

## Ocena pracy Evaluatora
- Werdykty opierają się na cropach i źródłach, nie na deklaracjach wykonawcy.
- Przeoczenie: stan łyżki w UJ8-29.

**Najsłabsza klatka węzła:** UJ8-29 (D2, brak rekwizytów stołu, łyżka w złym stanie).
