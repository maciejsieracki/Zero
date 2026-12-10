# EVAL REF-sc7-sc8-GENERACJA r1: klatki z wideo sc. 2

Evaluator niezależny, 2026-12-10. Ocena commita 24cad66. Skryptu Operatora nie uruchamiałem.

## 1. Odtworzenie
- SHA wideo `3edadcd4…` zgadza się z meta. Wideo ma 854×480, 24 fps, 62,23 s.
- Wyciąłem klatki ffmpeg-iem na dwa sposoby: z seekiem przed `-i` i po `-i`. Wszystkie 10 plików ma SHA równe meta i plikom. Różnica pikseli wynosi 0, a bbox różnicy jest pusty.
- Numery klatek przy 24 fps (120/288/696/888/1032) są poprawne.
- Wideo v1 (bez korekty miksu) ma w tych 5 czasach te same piksele co v2 (średnia |Δ| = 0). Korekta ECHO-199 zmieniła tylko dźwięk.

## 2. Zgodność z §4b
Czasy, ujęcia S2-A/B/F/H/I i nazwy plików zgadzają się 1:1.

## 3. Ocena wzrokowa
Cięcia wykryte filtrem scene > 0,15: 10,06 / 15,15 / 20,15 / 25,15 / 28,15 / 31,36 / 36,36 / 41,36 / 46,73 s.
- Najbliższe cięcie jest 0,64 s przed klatką H.
- Żadna klatka nie leży na przejściu ani na rozmyciu ruchu.
- Wariancja laplasjanu wynosi 216–368.

| Klatka | Ocena | Uzasadnienie |
|---|---|---|
| A 5 s | PASS-WITH-NOTES | Tomek ostry: niebieska koszula z podwiniętymi rękawami, granatowe spodnie. Kadr kończy się pod kolanami, a nie jak w §4b „pełna postać”, więc butów nie widać. Twarz jest mała (~40 px). Wartość głównie dla ubioru. |
| B 12 s | PASS-WITH-NOTES | Najlepsza referencja twarzy i fryzury Tomka. Kierunek ¾ zgodny z §4b. Usta otwarte (mowa). |
| F 29 s | PASS-WITH-NOTES | Tomek od ud, ostry. Usta otwarte. |
| H 37 s | PASS-WITH-NOTES | Marta z profilu, od tyłu ¾: niski kok, grafitowa kurtka ze stójką. Zamka z tego kąta nie widać, ale nic nie podważa S2. Twarz tylko z profilu. |
| I 43 s | PASS | Marta od przodu: grafitowa kurtka **z widocznym zamkiem** i stójką, ciemna koszulka, kok. Potwierdza S2. Tomek obok, spójny z A/B/F. Drobiazg: pasek skóry nad paskiem spodni Marty, czyli artefakt kroju. Nie przenosić go do promptu. |

Uwagi wspólne:
- 480p.
- Butów Tomka nie widać na żadnej klatce.
- Do twarzy Marty en face nadaje się tylko I.
- Lepszy czas niepotrzebny. Opcjonalnie A: szukać pełnej postaci w 0–10 s.

## 4. Odbiór wideo
DEC w. 129 (ECHO-121) to akceptacja sceny 2 (cytat „a”). Plik zapisano wtedy pod dawną nazwą `E01_SCENA02_…_Normalna_sroda.mp4`. Obecna nazwa `SCENA03_…` wynika z przenumerowania (ECHO-123), a v2 z korekty miksu (ECHO-199, JSON: baza = plik bez muzyki). DEC w. 129 nie wymienia v2 ani nowej nazwy. Łańcuch jest jednak spójny, a obraz identyczny (pkt 1). Uwaga: w meta warto dopisać ECHO-123/199.

## 5. Allowlista
- 10 nowych plików w `postacie/`, wszystkie ze statusem A. Nic nie nadpisano: każdy plik `*sc2*` ma tylko commit 24cad66.
- Zmodyfikowane (M) są `REJESTR_WYDATKOW_SEEDREAM.json` i `zero_gen.log.jsonl`. Oba tylko z dopisanymi wierszami (0 usunięć w commicie). Rejestr jest na allowliście. Log `zero_gen` traktuję jako część rejestru narzędzia, poza zakresem tej oceny.

## Werdykt zbiorczy: **PASS-WITH-NOTES**
Klatki są wiernymi wycinkami przyjętego obrazu. Nadają się na referencję wyglądu (TYMCZASOWE, ECHO-261). Uwagi nie blokują.
