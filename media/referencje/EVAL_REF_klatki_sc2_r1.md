# EVAL REF-sc7-sc8-GENERACJA r1: klatki z wideo sc. 2

Evaluator niezależny, 2026-12-10. Ocena commita 24cad66, bez skryptu Operatora.

## 1. Odtworzenie
- SHA wideo `3edadcd4…` jest zgodne z meta. Wideo: 854×480, 24 fps, 62,23 s.
- Wycinałem ffmpeg-iem z seekiem przed `-i` i po `-i`. Wszystkie 10 klatek ma SHA równe plikom i meta. Różnica pikseli wynosi 0.
- Numery klatek (120/288/696/888/1032) są poprawne.
- Wideo v1 ma w tych czasach te same piksele co v2. Korekta ECHO-199 zmieniła tylko dźwięk.

## 2. Zgodność z §4b
Czasy, ujęcia i nazwy zgadzają się 1:1.

## 3. Ocena wzrokowa
- Cięcia (scene > 0,15): 10,06 / 15,15 / 20,15 / 25,15 / 28,15 / 31,36 / 36,36 / 41,36 / 46,73 s.
- Najbliższe cięcie jest 0,64 s przed H.
- Żadna klatka nie trafia na przejście ani rozmycie. Wariancja laplasjanu: 216–368.

| Klatka | Ocena | Uzasadnienie |
|---|---|---|
| A 5 s | PASS-WITH-NOTES | Tomek ostry: niebieska koszula, granatowe spodnie. Kadr ucięty pod kolanami, a nie „pełna postać”, więc bez butów. Twarz ~40 px. |
| B 12 s | PASS-WITH-NOTES | Najlepsza twarz i fryzura Tomka. Usta otwarte (mowa). |
| F 29 s | PASS-WITH-NOTES | Tomek od ud, ostry. Usta otwarte. |
| H 37 s | PASS-WITH-NOTES | Marta z profilu, od tyłu: niski kok, grafitowa kurtka ze stójką. Zamek niewidoczny z tego kąta, ale S2 nie jest podważone. |
| I 43 s | PASS | Marta od przodu: grafitowa kurtka z widocznym zamkiem, stójka, kok. Potwierdza S2. Drobiazg: pasek skóry nad spodniami, nie przenosić do promptu. |

Uwagi wspólne:
- 480p.
- Butów Tomka nie widać nigdzie.
- Twarz Marty en face jest tylko na I.
- Lepszy czas niepotrzebny.

## 4. Odbiór wideo
- DEC w. 129 (ECHO-121) akceptuje scenę 2, zapisaną wtedy jako `E01_SCENA02_…_Normalna_sroda.mp4`.
- Obecna nazwa pochodzi z przenumerowania (ECHO-123), a v2 z korekty miksu (ECHO-199).
- DEC w. 129 nie wymienia v2, ale łańcuch jest spójny, a obraz identyczny.
- Warto dopisać w meta ECHO-123/199.

## 5. Allowlista
- 10 nowych plików w `postacie/`, wszystkie ze statusem A. Nic nie nadpisano.
- Rejestr wydatków i `zero_gen.log.jsonl` mają tylko dopisane wiersze, bez usunięć.

## Werdykt zbiorczy: **PASS-WITH-NOTES**
Klatki są wiernymi wycinkami przyjętego obrazu. Nadają się na tymczasowe referencje wyglądu (ECHO-261). Uwagi nie blokują.
