# OCENA — GRAF-sc7-REF-MALA-AGA-ECHO223, runda 1 (Evaluator)

Przedmiot: commit 591d31d, `media/grafika_brief/REF_MALA_AGA_sc7.md` + 1 linia w `BRIEF_GRAFIKI_E01_sc7_sc8.md` §3.

**WERDYKT: FAIL** (poprawki P1–P4).

## Sprawdzone, zgodne
- Cytaty cech: R01 §6.7, §6.7.3, §6.5.3; A03 §4.7 („corka Very i Marka”, „mala: BRAK DANYCH”), §8.13 („a cheerful lively child”); karta P2 §2 — znalezione w plikach. Drobne: cytat Marka łączy rdzeń §6.6 i §6.7.3 pod jednym „§6.6.2”.
- Liczby lat małej Agi brak; prompty pozytywne bez negacji (tylko „only”); 15 URL załączników = 200 (prefiks bez ścieżki = 404, to nie załącznik).
- D2 bez promptów; B–D dziedziczą status A; macierz §6 zgodna z §4.4–4.5.
- Klatki UJ8-22, -26, -30 (obejrzane): Agi i jej rzeczy brak, więc „BRAK DANYCH” sweter/obuwie nie koliduje.
- Commit: 2 pliki, w briefie +1 linia; cudzych zmian brak (cudze niezacommitowane zmiany w drzewie pozostają poza commitem).
- Opisy dziecka neutralne; sekretów i identyfikatorów modeli brak.

## Poprawki
**P1 (blokująca) — załączniki obrazu A.** Vera to matka Agi (A03 RZ-11); R01 §6.7: „celowego podobienstwa do Very NIE wprowadzono”, A02: „Nie podkreślamy podobieństwa fizycznego”. Obejrzane: `VERA_P2_35_glowny` = blond, szaroniebieskie oczy, kanciasta twarz; `DABROWSKI_P2_41_glowny` = dorosły mężczyzna. Dopisek „only skin tone” nie powstrzyma przenikania rysów. 12 klatek STYL (np. `STYL_sc05_t040.0s`) pokazuje młodą blond Verę i Marka w tłach scen, czyli kolejne dorosłe twarze. Łańcuch R01 §6.7.3: `reference_ids` = tylko `AGA_dzis34_glowny`. Poprawka: A = `AGA_dzis34_glowny` + najwyżej 1 klatka STYL; kolory włosów, oczu i skóry tylko tekstem. B–D = wynik A (+ ta sama 1 STYL). W prompcie zamienić „AGA_dzis34_glowny image” na „the attached adult Aga image” (bez liczby 34). Zaktualizować L6, §4.0, §4.1 i BG-03.

**P2 — BG-01 pomija blokadę dziecka.** R01 §6.7.3 „BLOKADA: Q-10 … nie generowac przed zgoda wlasciciela”, A03 RF-Z6 „ZR-13 dopiero po Q-10”. Dopisać do BG-01, czym jest zamknięta (np. ECHO-223 „Następny krok: obraz wzorcowy małej Agi”), albo zadać pytanie.

**P3 — BG-02 bez dowodu.** Checklista §0 wymaga „nazwy i sha256 audio”; w karcie P2 sha256 nie ma. Dopisać sha256 albo oznaczyć „nie dotyczy (obraz nie zależy od audio)” z uzasadnieniem.

**P4 — D „optional” a §6 wymaga D** dla UJ8-25 i -27. Usunąć „optional” albo zdjąć D z zależności.

## Bramka
BG-01 i BG-02: „TAK” bez pełnego dowodu (P2, P3). BG-03: po P1 będzie dotyczyć innej liczby URL. BG-04, -05, -07: prawda. BG-06: oczekuje.
