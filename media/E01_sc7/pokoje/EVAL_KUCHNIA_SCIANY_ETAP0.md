# EVAL: ściany kuchni sc7, etap 0 USD (ECHO-380/381)

**Werdykt: FAIL** (zwrot do operatora, 0 USD).

## Zgodne
- Każda uwaga ECHO-380 jest w tabeli v2 i promptach: W1 stół + 3 krzesła; W2 kredens z drzwiczkami, krzesełko, kawałek lodówki; W4 szafka prosta, lodówka wolna.
- Lodówka wszędzie w rogu W1/W4 (rzut, listy, prompty W2 i W4).
- Prompty 433-512 słów (limit 650). Dry-run: 0 zadań sieciowych, rejestr nietknięty, brak pliku zgody, płatna ścieżka zablokowana.
- Macierz DIFF RAZEM = 0, skan zestawu: kod 0.

## Błędy (do poprawy przed płatną rundą)
1. **Referencje przeczą uwagom.** W4v2 i W1v2 dostają M10 i W4 v1 (narożny blat L przy lodówce), W2v2 dostaje W2 v1 (pusty lewy tynk), a prompt każe „use as the exact room, same furniture”. Model powieli odrzucone przez właściciela błędy. Usunąć te referencje lub zmienić zdanie na „tylko styl i kolory, układ z tekstu”.
2. **Geometria R2 przeczy liście W2.** R2 stoi przy W4 (x≈225), lodówka ma x 195-270: przy kadrze w stronę W2 jest obok kamery, nie da się jej zobaczyć. Wachlarz R2 w SVG kończy się w rogu W1/W2, więc nie obejmuje W1 wcale. Trzeba przestawić R2 (np. bliżej W3, skierować skośnie na róg W1/W2) i opisać to w prompcie.
3. **Wachlarze R1 i R4 nie obejmują pasów brzegowych**, które wymagają prompty (W4 w W1, W1 w W4).
4. **W1: pas W4 bez szafki.** Kuchenka jest dalej od W1 niż szafka, więc jej skraj w kadrze oznacza też widoczną szafkę; prompt jej nie opisuje, a M10 podsuwa L.
5. Drobne: 0,6 m w rzucie, „half a metre” w promptach.

Raport operatora przeczytany po ocenie; nie zgłasza punktów 1-4.
