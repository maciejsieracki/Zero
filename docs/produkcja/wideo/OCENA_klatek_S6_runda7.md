# Ocena klatek S6, runda 7 „pełna obsada” (Evaluator AutoBot)

Data: 2026-12-07. Temat: ZERO-E01-S6-KLATKI-006-pelna-obsada. Oceniłem tylko obrazy: pełne pliki 1708×960, powiększenia ×2–4, mapy różnic do baz. Zastosowałem decyzję orkiestratora dla 01: osoby siedzące na pierwszym planie są dopuszczalne.

## Różnice względem baz (poza łatkami)

ref_v6/v2, 01_v4/v2, 02_v6/v3, 07_v4/v3, 08_v6/v3, 09-10_v8/v4, 11_v5/v3: poza obszarami łatek różnica wynosi 0–5/255 i dotyczy 0–2 pikseli. Marta, telefony, monitory i telebim nie przesunęły się. Twarz Marty w 09-10 jest nietknięta: maksymalna różnica 5.

## Werdykty

| Klatka | Werdykt | Uwagi / poprawka |
|---|---|---|
| ref_v6 | OK | Siwy operator jest teraz rozmyty jak sąsiedzi. Wolne jest tylko krzesło Marty. |
| 01_v4 | **NIEUDANA (drobna)** | Trzy łatki są czyste: siwy mężczyzna z papierami, mężczyzna w białej koszuli i operator w 3. rzędzie. Żaden nie zasłania Marty i nie przypomina Tomka. **Za szklanymi drzwiami stoi duże puste krzesło przy biurku** (x 1625–1708, y 665–860; nad nim nic). To krzesło jest w kadrze od v2 i poprzednie rundy go pominęły. Na tej klatce są więc 2 wolne miejsca. **Poprawka:** łatka z maską x 1590–1708, y 600–880. Na krześle ma siedzieć operator, z przyciemnieniem jak za szybą. |
| 02_v6 | OK | – |
| 03_v3 | OK-Z-UWAGĄ | Krzesło przy blondynce (x 575–620, y 555–620) jest nierozstrzygalne. Prawdopodobnie należy do niej. |
| 04_v3, 14_v3 | OK | Detale blatu. |
| 05_v4, 06_v3, 12_v4, 13_v3 | OK | – |
| 07_v4 | OK | W miejscu kobiety z kokiem siedzi siwy w beżowej marynarce, w słuchawkach i z telefonem, na tym samym miejscu co w 05/06/12/13. Szwów brak. Jest nieco ostrzejszy od dalszego tła, co zgadza się z jego odległością. |
| 08_v6 | OK | Z prawej siedzi mężczyzna w okularach i beżowym swetrze. Skala pasuje do odległości, nie przypomina Tomka. |
| 09-10_v8 | OK | Z lewej siedzi nieostry operator, oparcie u dołu zniknęło, mapy brak. |
| 11_v5 | OK-Z-UWAGĄ | Z prawej siedzi kobieta o siwoblond włosach do ramion. Na tym samym krześle w 08 siedzi mężczyzna w okularach. Tła 08 i 11 różniły się już w zatwierdzonych bazach, więc to drobna niespójność. |
| 15_v3 | OK-Z-UWAGĄ | Uwaga z r4 bez zmian. |

Na żadnej klatce nikt nie stoi.

## Finalny zestaw

ref_v6, **01_v4 (do łatki)**, 02_v6, 03_v3, 04_v3, 05_v4, 06_v3, 07_v4, 08_v6, 09-10_v8, 11_v5, 12_v4, 13_v3, 14_v3, 15_v3.

## Do `odrzucone/`

ref_v2–v5, 01_v2, 01_v3, 02_v3–v5, 03_v4, 07_v3, 08_v3–v5, 09-10_v4–v7, 11_v3, 11_v4.

## Dopełnienie: 01_v5

Porównałem `UJ7-01_start_v5` z `odrzucone/UJ7-01_start_v4`. Jedyna zmiana to obszar x 1630–1707, y 619–821; poza nim różnica wynosi 0/255. Na krześle za szklanymi drzwiami siedzi teraz ciemnowłosy operator w szarym swetrze, widziany od tyłu. Jest przyciemniony i zmiękczony jak sąsiedni mężczyzna z telefonem za tą samą szybą. Nie widać szwu, skala zgadza się z odległością i nie przypomina on Tomka ani Marty. Na klatce wolne jest tylko ustalone biurko obok Marty. **Werdykt: 01_v5 OK.**

W `media/scena5/klatki/` (poza `odrzucone/`) leży dokładnie 15 plików jpg finalnego zestawu, z 01_v5 w miejsce 01_v4. Arkusz `S6_klatki_FINAL_v2_do_akceptacji.jpg` pokazuje te same wersje i na kafelku 2 widać operatora za szybą.

**Werdykt końcowy zestawu:** GOAL jest spełniony na 15 z 15 klatek: 11 OK i 3 OK-Z-UWAGĄ (03, 11, 15) bez wpływu na GOAL; 04 i 14 to detale blatu. Zestaw jest gotowy do akceptacji właściciela.
