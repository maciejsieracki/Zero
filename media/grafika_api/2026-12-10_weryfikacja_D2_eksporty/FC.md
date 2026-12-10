# FC — GRAF-API-006 (UJ8-25 v2, UJ8-27 R4, eksporty HD UJ8-22/26/30)

FC, runda 1, niezależny od Evaluatorów. Źródła @ 8a9fcf2 i nota 48eb079 (K-17/K-51 mierzy szerokość ust). Klatki otwarte przez Read. Wycinki (PIL 13.0.0): `/tmp/claude-0/s/401935945138/scratchpad/fc_d2/`.

## Tabela werdyktów

| Obraz | EVAL | **FC** | Powód FC |
|---|---|---|---|
| UJ8-25 START v2 (blok 24) | WAIT | **CLEAR** | START jest bez okna mowy, usta obu postaci zamknięte; 48eb079: szerokość ≈85 px; Aga zgodna z A–D; paczka kompletna |
| UJ8-27 START R4 (blok 26) | BLOCK | **BLOCK** + WAIT procesowy | F1 i F3 potwierdzone na obrazie; F2 przeklasyfikowany; paczka K-52 niekompletna |
| UJ8-22 eksport HD | WAIT proc. | **WAIT proc.** | obraz: CLEAR; w paczce brak zapisanej wartości skali (695da97) |
| UJ8-26 eksport HD | WAIT proc. | **WAIT proc.** | jw. |
| UJ8-30 eksport HD | WAIT proc. | **WAIT proc.** | jw. |

**Werdykt całości: PRZYJĘTA.** Każdy z 5 obrazów ma werdykt oparty na obrazie i potwierdzony przez FC (GOAL). Werdykt UJ8-25 zmieniam (pkt 3). Nowej rundy Evaluatora to nie wymaga.

## 1. Zlecenie przed ocenami

ZLECENIE d0ebe68 14:11:44 UTC (w treści 15:11 CET) → EVAL_b ced5f3b 14:14:54 → EVAL_a 566bfe0 14:20:06 → nota 48eb079 14:20:58. ID i GOAL spójne z węzłami a/b.

## 2. UJ8-27 START R4

- **F1 (plan i pozycja Very, B-227): POTWIERDZONY.**
  - Vera stoi najbliżej kamery i jest ucięta na udach (x≈290–710). Nie stoi „w tle”.
  - Aga jest ucięta na kolanach.
  - Kuchenkę przecina lewa krawędź kadru (x=0), więc nie jest spełnione „stove fully in frame”, którego EVAL nie wymienił.
  - Wbrew blokowi 26 („wide view… nobody close to the camera”) to plan średni, a nie widok KA.
  - Przyczyna: prompt R3 wykonawcy („NOT an establishing master shot… frame Vera and Aga at knees”).
- **F2 (talerz): FAKT POTWIERDZONY, PODSTAWA OBALONA.**
  - Na stole są 3 kartki i kubek z ołówkami. Talerza i podkładki nie ma (`u27_stol.png`).
  - Start bloku 26 wymaga tylko „the three sheets on the table” i odsuniętego krzesła. Talerza nie wymaga.
  - Talerz z widelcem jest w M10 (wzorzec kuchni), a blok 28 (UJ8-29) go wymaga. To uwaga ciągłości B-030. Wchodzi do FIX, ale nie jest samodzielnym powodem BLOCK.
  - Bez przyjętego poprzednika ciągłość pozostaje WAIT (B-230).
- **F3 (spojrzenia, B-068/B-070): POTWIERDZONY.** Obie postacie patrzą wprost w obiektyw. Vera ma frontalną twarz bez wyrazu, Aga uśmiecha się do widza (`u27_vera_twarz_x3.png`, `u27_aga_twarz_x3.png`).
- **Paczka: POTWIERDZONE.**
  - Brak bazy R3 (fad228ff…) i donora (03937d11…), są tylko ich SHA; prompt R3 bez negatywu. K-44/K-52: WAIT procesowy. W masce (natywnie x 110–246, y 540–589) szwu nie widać.
- **Czego EVAL_a nie zauważył albo co ocenił źle:**
  - K-51 zastosował do klatki START, a okno mowy zaczyna się w 1,51 s. Dopis do B-112 każe na takiej klatce sprawdzić tylko, czy usta są zamknięte. Są zamknięte, szerokość ≈43 px. Zdanie „według dosłownego K-51 to BLOCK” jest błędne.
  - Licznik przebiegów: R1–R4 to próby wewnętrzne wykonawcy. Według B-237 i paczki §0.1 liczy się przebieg oceniony, więc R4 jest przebiegiem 1 z 5, a następna dostawa będzie przebiegiem 2 z 5.
- Eksport = Lanczos(natywny), 0 różnych px. Wskaźnik K-49 wynosi 1,56.

## 3. UJ8-25 START v2

- **Aga wobec A–D** (`aga_A_D_vs_25_27.png`):
  - bob do brody, pasma na czole, nic we włosach, duże ciemnobrązowe oczy, gładki różowy sweter ze ściągaczem; wzrok w górę, brwi uniesione, zamknięty uśmiech jak w D. Zgodna, proporcje „young child”.
- **Dawne zarzuty usunięte:**
  - V-01: jest 1920×1080;
  - B-227: jest bliska dwójka KC;
  - ekspresja zgodna z D;
  - pokrywka leży na blacie;
  - łyżka w prawej dłoni Very, 5 palców, nad garnkiem (`u25_dlon_lyzka.png`);
  - Vera spójna z przyjętą UJ8-26 (kok, pasma, granatowa bluzka).
- **Okno mowy:**
  - karta P2: 0–1,3 s „Aga stoi, łapie oddech”, mowa dopiero w 1,51–5,15 s;
  - blok 24: „klatka startowa: usta obu zamknięte”;
  - START nie ma więc okna mowy. Wystarczy, że usta są zamknięte i nieruchome, i tak jest u obu postaci (`u25_aga_usta_x3.png`, `u25_vera_usta_x3.png`). Pytanie o miarę nie ma dla tej klatki znaczenia.
  - Według 48eb079 szerokość ust Agi wynosi ≈85 px ≥ 40, co też spełnia warunek.
- **„R3” to nie błąd licznika puli.**
  - `_produkcja` numeruje wywołania: R1 = P01, R2 = nieoddana próba wewnętrzna („ani R2 nie były załączone”), R3 = ten plik. Paczka 01 §0.1 liczy tylko przebiegi ocenione, więc v2 = przebieg 2 z 5 (B-237). Uwaga formalna: w nagłówku pisać „przebieg 2/5”.
- **Paczka K-52:** plik natywny, prompt i negatyw dosłownie, parametry (jedno wywołanie, rozmiar; seed i model nieudostępnione przez generator), skala ×1,148, SHA PNG i natywnego zgodne. Eksport = Lanczos(natywny), 0 różnych px; K-49 1,12.
- **Ciągłość z UJ8-24 KONIEC (HELD):** pary jeszcze nie ma. Sprawdzi się ją przy UJ8-24 KONIEC (FC-05). Tak samo przyjęto UJ8-26 przy odrzuconej UJ8-25.
- **Werdykt: CLEAR.**

## 4. Eksporty

- **Próba pikselowa (3 eksporty + UJ8-25, UJ8-27):** Lanczos 1672×941→1920×1080 z oryginału = **0 różnych px, max 0**; BICUBIC różni się na całym kadrze (max 14–20). SHA zgodne z manifestem. K-49: 0,79 / 0,56 / 0,90. Skala ×1,148 ≤ ×1,5 (581464d).
- **Zgodność WAIT z 695da97:**
  - 695da97 wymienia „skalę eksportu” jako osobny element paczki.
  - Manifest podaje tylko rozmiary („1672x941 to 1920x1080”), a raporty .md piszą „pełnokadrowe skalowanie” bez wartości. WAIT procesowy jest więc zgodny z 695da97.
  - Żądanie EVAL_b „wersji narzędzia” i SHA plików .md wykracza poza listę 695da97. Nie stosuję go, żeby nie wymagać od eksportów więcej niż od UJ8-25.

## 5. B-242 / K-50

CLEAR obrazowe w EVAL_b nie ma uwag B-/K-. Przy CLEAR UJ8-25 odwołania B-112, K-51, B-227 sprawdzone na wycinkach: usta zamknięte, kadr KC, śladu brak. Żadne CLEAR nie ukrywa uwagi z rejestru.

## 6. Nowe błędy

- **N1 → nie nowy numer, dopis do B-227.**
  - Objaw (zły plan i kamera mimo poprawnej pozy) jest ten sam co w B-227.
  - Nowa jest przyczyna: wykonawca zastąpił blok własnym promptem, żeby osiągnąć próg ust.
  - Dopis: rób — prompt bloku wklejaj dosłownie, a gdy próg jest nieosiągalny, zgłoś DECISION_REQUIRED. Nie rób — nie zmieniaj kamery ani planu. Sprawdź — wykonany prompt zdanie po zdaniu wobec bloku (V-51).
- **N2 → rozstrzygnięte notą 48eb079 (szerokość, ok. 40 px, a ok. 29 px przy „usta małe”, ECHO-226).**
  - To nie jest otwarty błąd. Do poprawy jest brzmienie dopisu do B-112 i K-51, ze śladem „było → jest”.
  - Poprawka trafia do osobnego tematu reguł GRAF-API-007 (`2026-12-10_reguly_K51/`).
- **Lekcja procesowa (bez nowego numeru, istniejący dopis do B-112):** K-51 nie dotyczy klatek START i END bez okna mowy.

## 7. Najsłabszy węzeł

Węzeł **a**: WAIT dla UJ8-25 i część zarzutów UJ8-27 oparł na K-51 zastosowanym do klatek START bez okna mowy oraz na talerzu, którego blok 26 nie wymaga.

## FIX — UJ8-27 START (przebieg 2 z 5)

Wklej blok 26 „Prompt — klatka startowa” i jego negatyw **dosłownie**, bez własnych zdań o kamerze i kadrze. Zmień tylko te punkty, reszta zostaje identyczna:

1. Kamera KA, widok szeroki. Kuchenka w całości w kadrze po lewej. Nikt nie stoi blisko kamery. Vera z lewej przy kuchence w głębi, z łyżką w prawej ręce. Aga obok niej, po jej prawej stronie z punktu widzenia widza. Przejście puste.
2. Nikt nie patrzy w obiektyw (B-068). Bez pozy do zdjęcia.
3. Na stole 3 luźne puste kartki, krzesło Marka odsunięte i puste. Talerz na podkładce z widelcem jak w M10 dodaj **tylko po nocie orkiestratora** dopisującej go do bloku 26 (pytanie poniżej).
4. Paczka K-52: plik natywny każdej użytej generacji; przy retuszu baza, donor, maska i ich SHA; prompt i negatyw każdego wywołania dosłownie; skala; SHA-256.

## FIX — eksporty UJ8-22/26/30 (tylko metadane, PNG bez zmian)

W każdej pozycji manifestu dopisz `scale: 1.1483 × 1.1477` (≤ ×1,5) i `export: 1920×1080`. Jeśli PNG się nie zmieni, nie trzeba ponownie oceniać obrazu.

## Pytania do orkiestratora

- Q1: czy dopisać do bloku 26 (start i koniec) talerz na podkładce z widelcem, żeby zachować ciągłość z M10 i z blokiem 28?
- Q2 (V-52, z EVAL_a): usta Agi z profilu w oknie mowy UJ8-27 w planie średnim-ogólnym. To sprawa klipu i END, nie tej klatki START.

DEPLOY/PUSH: NIE WYKONANO (bez commita, bez płatnego API).
