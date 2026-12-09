# OCENA KARTY ECHO-213 sc. 7–8, runda 1 (b512277)

Evaluator, 2026-12-09. Pomiar własny: `silencedetect` −35/−40 dB, d = 0,2 s na stemach mowy, do tego ramki 10 ms. Czas klipu liczony z `os_v6` / `os_v3`.

## Werdykt: **PASS**

| # | Kontrola | Wynik |
|---|---|---|
| 1 | Wersja | FC_AUDIO_sc7_sc8 daje PASS dla v6 i v3. Nowszych plików brak. Stem mowy v5 i v6 ma ten sam sha256 `65231478…3855`. |
| 2 | Okna (26) | Starty, końce i pauzy zgadzają się z kartą w granicach ±0,01 s. P2-003/004: silencedetect łączy kwestie (przerwa 0,09 s), ramki 10 ms dają 31,13 / 31,22, czyli 3,21 / 3,30 jak w karcie. Ciche spółgłoski (P2-002, -005, -013, S06-004) zaczynają się najwyżej 0,06 s wcześniej, w tolerancji. |
| 3 | Montaż | 147,792 i 88,833 s są równe ffprobe. In–out i oś zgadzają się z JSON, bez luk. |
| 4 | Kto mówi i kadr | UJ8-04, -09, -25, -27, UJ9-09, -11/12: zgodne z JSON, scenariuszem i sek. 4. |
| 5 | Diff | 6 plików z allowlisty. W kartach tylko dopisane linie, w kopiach zmienione same wiersze okien z „było → jest”. Prompty i akcja nietknięte, sekretów brak. |
| 6 | Kopie | Okna w BRIEF i obu ANALIZA zgadzają się z A0.4. |

## 8 losowych okien (mój pomiar: s sceny → s klipu, równe karcie)

- P2-002: 22,12–28,56 → 2,00–8,43
- P2-004: 31,22–33,17 → 3,30–5,25
- P2-008: 57,26–59,77 → 1,51–4,02
- P2-012: 101,19–104,48 → 1,27–4,56
- P2-017: 129,30–131,96 → 1,51–4,17
- S06-003: 34,51–34,94 → 1,51–1,94
- S06-006: 57,84–63,98 → 1,50–7,65
- S06-008: 69,30–71,33 → 1,47–3,50

## Punkt 7: odpowiedzi dłuższe niż 1 s (uwagi)

Każda luka ma w karcie zapisaną akcję:
- P2-017 → 018: Marek podnosi Agę;
- P2-001 → 002: „patrzy, milczy”;
- P2-010 → 011: stuka stosem, wyjątek zapisany w JSON;
- S06-006 → 007: spojrzenie Tomka.

Naruszenia ECHO-172 nie ma.

## Uwagi (nie wpływają na werdykt)

1. Opisy akcji w sek. 4 kolidują z nowymi oknami:
   - UJ8-12: „3,7 usta zamknięte”, a mowa trwa do 4,02;
   - UJ8-17: opis wciąż mówi o „Idę.”, a Vera wstaje od 3,3, gdy mowa trwa do 3,75;
   - UJ8-25: „4,8 czeka”, a mowa trwa do 5,15.

   Do zsynchronizowania w następnym temacie.
2. UJ8-27: „profil” w A0.4, a w sek. 4 plan średni-ogólny.
3. ECHO-213 podaje sc. 7 „v5”. Warto sprostować na v6, mowa jest identyczna.
