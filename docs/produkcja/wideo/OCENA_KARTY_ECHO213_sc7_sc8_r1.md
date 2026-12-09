# OCENA KARTY ECHO-213 sc. 7–8, runda 1 (b512277)

Evaluator, 2026-12-09. Pomiar własny: `ffmpeg silencedetect` −35/−40 dB, d = 0,2 s na stemach mowy, do tego ramki szczytowe 10 ms (numpy). Czas klipu liczony z `os_v6.json` / `os_v3.json`.

## Werdykt: **PASS**

| # | Kontrola | Wynik |
|---|---|---|
| 1 | Wersja finalna | FC_AUDIO_sc7_sc8 daje PASS dla sc. 7 v6 i sc. 8 v3. Nowszych plików w `media/audio_scen/E01/` brak. Stem mowy v5 i v6 ma ten sam sha256 `65231478…3855`. ECHO-213 mówi „v5”, ale mowa jest identyczna. |
| 2 | Okna (26) | Wszystkie starty, końce i pauzy > 0,2 s zgadzają się z kartą w granicach ±0,01 s. P2-003/004: silencedetect łączy obie kwestie (przerwa 0,09 s). Ramki 10 ms dają koniec 31,13 i start 31,22, czyli 3,21 / 3,30, tak jak w karcie. Ciche spółgłoski poniżej −40 dB (P2-002 „M”, -005 „W”, -013 „N”, S06-004 „R”) zaczynają się najwyżej 0,06 s przed startem z karty, więc mieszczą się w tolerancji. |
| 3 | Montaż | Długości 147,792 s i 88,833 s są równe ffprobe (147,791688 / 88,833354). In–out i oś każdego wiersza zgadzają się z JSON. Ujęcia stykają się bez luk. |
| 4 | Kto mówi i kadr | Sprawdzone UJ8-04, -09, -25, -27, UJ9-09 i -11/12: mówiący zgadza się z `postac` w JSON i ze scenariuszem, a kadr z sek. 4. |
| 5 | Diff | 6 plików, wszystkie z allowlisty. W kartach są tylko dopisane linie. W BRIEF i ANALIZA zmieniono wyłącznie wiersze okien, z zapisem „było → jest”. Prompty i akcja nietknięte. Sekretów i ścieżek lokalnych brak. |
| 6 | Kopie | Wszystkie okna w BRIEF i obu ANALIZA zgadzają się z A0.4. |

## 8 losowych okien (mój pomiar: s sceny → s klipu; karta jest równa)

- P2-002: 22,12–28,56 → 2,00–8,43
- P2-004 (ramki 10 ms): 31,22–33,17 → 3,30–5,25
- P2-008: 57,26–59,77 → 1,51–4,02
- P2-012: 101,19–104,48 → 1,27–4,56
- P2-017: 129,30–131,96 → 1,51–4,17
- S06-003: 34,51–34,94 → 1,51–1,94
- S06-006: 57,84–63,98 → 1,50–7,65
- S06-008: 69,30–71,33 → 1,47–3,50

## Punkt 7: odpowiedzi dłuższe niż 1 s (uwagi, nie naruszenia)

Każda luka ma w karcie zapisaną akcję:
- P2-017 → 018: UJ8-28, Marek podnosi Agę (0,3–1,8 s);
- P2-001 → 002: UJ8-04, „patrzy, milczy” (0–1,9 s);
- P2-010 → 011: UJ8-16, stuka stosem (4,7–7,0 s); to wyjątek zapisany w JSON;
- S06-006 → 007: UJ9-11/12, 2 s spojrzenia.

Nie ma naruszenia ECHO-172.

## Uwagi (nie wpływają na werdykt)

1. Opisy „sekunda po sekundzie” w sek. 4 nie zostały przesunięte do nowych okien, bo zgodnie z zakresem tematu akcja zostaje bez zmian. W trzech ujęciach opis koliduje z nowym oknem:
   - UJ8-12: „3,7–6,0 usta zamknięte”, a mowa trwa do 4,02;
   - UJ8-17: tekst wciąż mówi o „Idę.”, a Vera wstaje od 3,3, gdy mowa trwa do 3,75 (zgodne z nakładką krzesła z ECHO-214);
   - UJ8-25: „4,8 czeka”, a mowa trwa do 5,15.

   Proponuję w następnym temacie zsynchronizować te opisy z A0.4.
2. UJ8-27: w A0.4 jest „profil”, a sek. 4 podaje plan średni-ogólny. To drobna niespójność opisu.
3. ECHO-213 podaje sc. 7 „v5”. Warto sprostować na v6 jednym zdaniem; stem mowy jest ten sam.
