# EVAL_a — GRAF-API-006, węzeł a (UJ8-25 START v2, UJ8-27 START R4)

Evaluator, runda 1. Źródła: kopia @ 8a9fcf2 (wszystkie z ORKIESTRACJA §2). Werdykt z obrazu zapisany przed lekturą raportów .md (etap 1 tego pliku); paczka sprawdzona potem. Wycinki: scratchpad `eval_d2a/` (poza repo). Współrzędne = eksport 1920×1080.

## Tabela

| Klatka | SHA-256 (eksport / natywny) | Skala | Werdykt | Główne powody |
|---|---|---|---|---|
| UJ8-25 START v2 (blok 24, KC) | 18ef01cd… / 9a7b5c1c… (zgodne z manifestem) | 1920/1672 = ×1,148, pełny kadr; eksport = Lanczos(natywny), 0 różnic; wskaźnik detalu 1,12 | **WAIT** | obraz bez błędu krytycznego; K-51 (miara ust) do rozstrzygnięcia; licznik przebiegów niejasny |
| UJ8-27 START R4 (blok 26, KA) | 487e631a… / e61125dc…; maska 47621286… | ×1,148, pełny kadr; eksport = Lanczos(natywny), 0 różnic; wskaźnik 1,56 | **BLOCK** | F1 kamera/plan (B-227), F2 brak talerza (B-030), F3 pozowanie do obiektywu (B-070), F4–F5 paczka niekompletna |

## UJ8-25 START v2 — checklista §3

- **A** V-01 TRUE (1920×1080, bez pasów); V-02 TRUE; V-03/V-04 n/d (nowa generacja, bez łaty); V-05 TRUE.
- **B** V-06 TRUE; V-07 TRUE (ciepłe światło, okno poza kadrem); V-08 TRUE (lodówka retro; tabliczka lodówki x≈965–1000, y≈283–300 pusta po autokontraście).
- **C** V-09 TRUE: 2 osoby. V-10 TRUE: bliska dwójka z bloku. V-11/V-12/V-13/V-14 TRUE. Aga wobec A–D: okrągła twarz, duże ciemnobrązowe oczy, bob do brody, przedziałek z boku, pasma na czole, nic we włosach, gładki sweter w kolorze przybrudzonego różu ze ściągaczem przy dekolcie. Spodnie i trampki poza kadrem (n/d). Proporcje „young child”. Vera wobec `_glowny`: kanciasta twarz, szaroniebieskie oczy, blond upięty luźno, granatowa bluzka, bez fartucha. Zgodna z przyjętą UJ8-26 (kok, pasma). V-15 n/d. V-16 TRUE: prawa dłoń Very, 4 palce i kciuk; dłonie Agi poza kadrem. V-17 TRUE: oboje mają usta zamknięte. Szerokość ust Agi ≈84 px, wysokość warg ≈22 px (zob. K-51). V-18 TRUE wobec wzorca D: oczy szeroko, wzrok w górę, łuk brwi uniesiony. V-19 TRUE. V-20 TRUE: Aga patrzy w górę na mamę, Vera w dół. V-21 TRUE: Vera po lewej, Aga po prawej. V-22 TRUE: łyżka w prawej ręce Very (lewa strona kadru).
- **D** V-23 TRUE: 1 łyżka, 1 garnek, pokrywka na blacie. V-24 TRUE. V-25 TRUE: łyżka uniesiona do wysokości barku, trzonek nad garnkiem (x 190–460 wobec garnka x 100–450). Czerpak (x 470–560) wychodzi poza obrys garnka; to nie jest błąd. V-26/V-27 TRUE.
- **E** V-28 TRUE: mapa M10_mirrored, kamera KC. V-29…V-34 n/d (przejścia nie ma w kadrze). V-35/V-36/V-41 TRUE: półka, lodówka, makatka i obraz w kolejności M10. V-37/V-38 n/d. V-39/V-40 TRUE. V-42 n/d (kuchnia).
- **F** V-44/V-45 TRUE.
- **G** V-46/V-47 TRUE; V-48 brak fałszywych zgłoszeń.
- **H** V-49 TRUE: KC szerzej. V-50 TRUE: dwójka, inny plan niż zbliżenie UJ8-26.
- **I** V-51 TRUE. „Łapie oddech” przy zamkniętych ustach jest niewidoczne statycznie. V-52 zob. pytanie Q1.
- **J** V-53 TRUE (ECHO-246, blok 24 gotowy). V-54 n/d.
- **K** V-55 TRUE: kotwice (wspornik półki, uchwyt lodówki, kosz na lodówce) zgodne z UJ8-26. V-56 TRUE. V-57…V-64 n/d. V-65: pełny PNG, SHA się zgadza.
- K-47 n/d; K-48 TRUE; K-49 TRUE: skala ×1,148, zapisana w raporcie, plik natywny jest. K-50 n/d. **K-51: zob. Q1.** K-52: zob. paczka.
- Ciągłość: następna klatka UJ8-26 (PRZYJĘTA, eksport) jest zgodna. Poprzednia UJ8-24 KONIEC nie istnieje (HELD). Zgodność z nią sprawdzi dopiero UJ8-24 KONIEC.

**Powód WAIT:** Q1. Według praktyki (P02, POPRAWKI §0.7, K-011: szerokość) usta mają ≈84 px, więc OK, i klatka kwalifikuje się do CLEAR. Według dosłownego K-51 (wysokość) jest ≈22 px < 40, czyli BLOCK (B-112). Dodatkowo: raport `_produkcja` mówi „R3”, a plik to v2 (przebieg 2/5). Nie wiadomo, czy R1–R2 były ocenione.

## UJ8-27 START R4 — checklista §3

- **A** V-01 TRUE. V-02 TRUE. **V-03 WAIT**: przy obrzeżu garnka (maska x≈126–281, y≈620–675) nie ma widocznego szwu ×4–5, ale brakuje bazy R3 do porównania. **V-04 WAIT**: eksport ≡ Lanczos(natywny), więc nie ma zmian poza maską względem natywnego, a zmiany w masce są już w „natywnym” (to kompozyt R4). Deklaracji „4192 px, 0 poza maską” nie da się sprawdzić bez bazy R3 (fad228ff…) i donora (03937d11…). V-05 WAIT: stopy obu postaci poza kadrem, skali Aga–Vera nie da się zmierzyć.
- **B** V-06/V-07/V-08 TRUE.
- **C** V-09 TRUE: 2 osoby, przejście i okno puste. **V-10 FALSE (C)**: Vera stoi najbliżej kamery i jest ucięta w połowie uda (x≈290–710, y≈65–1080), Aga ucięta na kolanach (x≈750–1090, y≈275–1080). Prompt: „nobody close to the camera”. V-11/V-13/V-14 TRUE: Aga zgodna z A i B, w tym ściągacze i spodnie łupkowoniebieskie. Trampki poza kadrem (n/d). Vera zgodna z `_glowny`, ale prawie kopia frontalna. V-12 TRUE: dół swetra 2,65 wysokości głowy od czubka, we wzorcu B 2,63. V-15 n/d. V-16 TRUE: dłoń Very 4+1, lewa dłoń Agi 4+1, prawa zaciśnięta (wiarygodna); lewa dłoń Very ucięta krawędzią. V-17 TRUE: usta zamknięte. Szerokość ust Agi ≈42 px, wysokość ≈11 px. **V-18 FALSE / V-20 FALSE (C)**: obie postacie patrzą prosto w obiektyw (Vera frontalnie, bez wyrazu; Aga uśmiechnięta do widza). To poza portretowa. Karta: Vera „patrzy”, radość dziecka zwrócona ku akcji. V-19 TRUE. V-21/V-22 TRUE.
- **D** V-23 TRUE: 1 łyżka, 1 garnek z pokrywką na blacie, czajnik, 3 kartki (policzone ×2), kubek, 3 krzesła, krzesełko puste. **V-25 FALSE (C)**: na stole (x≈1255–1815, y≈610–790) brakuje talerza na podkładce z widelcem. Talerz jest w M10_mirrored i w UJ8-23 v2, a K-012 wymaga go w UJ8-29. Stan „krzesło Marka odsunięte”: WAIT, bo przyjętego poprzednika (UJ8-24 v2) nie ma. V-24/V-26/V-27 TRUE.
- **E** V-28 TRUE. V-29/V-32 TRUE: przejście bez drzwi, drzwi w głębi zamknięte. V-30/V-31/V-33/V-34 n/d. V-35/V-36/V-41 TRUE: lodówka, makatka, obraz, włącznik, krzesełko, przejście, kredens, okno ze zlewem; kolejność jak M10_mirrored. V-37 TRUE. V-38 WAIT (patrz V-05). V-39/V-40 TRUE. V-42 n/d.
- **F** V-44/V-45 TRUE: kartki puste.
- **G** V-46 TRUE. **V-47 FALSE**: poza „do zdjęcia” (KK-01, B-068). V-48 OK.
- **H** **V-49 FALSE (C)**, B-227/K-15: karta wymaga „KA, plan średni-ogólny na środek kuchni i przejście; Vera z lewej w tle przy kuchence”. Na obrazie jest plan średni z postaciami na pierwszym planie; Vera nie jest w tle. V-50 TRUE.
- **I** V-51 FALSE (zdania „Vera w tle”, „nobody close to the camera”). V-52: zob. Q2.
- **J** V-53 TRUE. V-54 n/d (START).
- **K** V-55 TRUE: trzy kotwice (ościeżnica przejścia, obraz, narożnik kredensu) zgodne z M10_mirrored, kamera bliżej. V-56 TRUE. **V-62/V-63 WAIT** (brak bazy i donora). Pozostałe n/d.
- K-48 TRUE; K-49 TRUE (×1,148, zapisane). **K-51**: szerokość 42, wysokość 11. Według dosłownego K-51 to BLOCK.

## Paczka (695da97 / K-52), etap 2

| Element | UJ8-25 | UJ8-27 |
|---|---|---|
| plik natywny | jest | jest, ale to kompozyt R4; brak oryginału R3 |
| maski i łaty | n/d | maska jest; **brak bazy R3 i donora** (tylko SHA w tekście) |
| prompt i negatyw dosłownie | jest; pełny blok 24 + dopiski zgodne z kartą | **prompt R3 to inny tekst niż blok 26, brak negatywu**; prompt R4 jest |
| parametry | „nieudostępnione” poza 1 wywołaniem | jak obok |
| skala eksportu | jest (×1,148) | jest |
| SHA-256 | PNG + natywny + wejścia | PNG, natywny, maska |

UJ8-27: F4 (V-63/K-44) i F5 (K-52) dają WAIT procesowy, podrzędny wobec BLOCK.

Po lekturze raportów: Ewaluator wykonawcy UJ8-25 podaje ≈70 px natywnie (szerokość), co zgadza się z moim pomiarem. Raport UJ8-27 („ZALICZONO”) nie wspomina o planie, talerzu ani spojrzeniu w obiektyw. Prompt R3 każe wprost „bring both actors to front side… prioritize face readability rather than full-length master”. To jest przyczyna F1.

## Status dawnych zarzutów UJ8-25 (P01-c, K-011)

| Zarzut | Status |
|---|---|
| H: V-53 D2 | USUNIĘTY (ECHO-246) |
| F1: V-18/V-51 spokojny uśmiech, zwykłe oczy i brwi | USUNIĘTY wobec wzorca D: oczy szeroko, wzrok w górę, brwi uniesione. Uśmiech jest zamknięty jak w D |
| V-01: 1672×941 | USUNIĘTY (1920×1080, ×1,148) |
| B-227 (R1: pełne sylwetki zamiast bliskiej dwójki) | USUNIĘTY (KC bliska dwójka) |
| K-011: usta widoczne ≈40 px | spełniony dla szerokości; wysokość według Q1 |
| FC uwaga: pokrywka | na blacie przy garnku, OK |

## Pytania techniczne do orkiestratora

- **Q1 (K-51):** czy próg ≈40 px przy zamkniętych ustach na START mierzymy jako szerokość (praktyka P02, POPRAWKI §0.7, K-011) czy jako wysokość warg (dosłowne K-51, f1a8ded)? Od tego zależy werdykt UJ8-25: CLEAR albo BLOCK.
- **Q2 (V-52):** UJ8-27 to plan średni-ogólny KA, a Aga mówi z profilu (okno 1,51–4,17 s). Usta ≥40 px w oknie mowy są tu geometrycznie niemal nieosiągalne bez zmiany kadru. Rozwiązania: wyjątek jak ECHO-226 albo zmiana karty.
- **Q3 (licznik):** UJ8-25 „R3” przy pliku v2 oraz UJ8-27 „Defense R3/R4”. Ile przebiegów ocenionych zużyto z puli 5?

## NOWE BŁĘDY (spoza rejestru)

**N1. Wykonawca zmienia kadr z karty, żeby osiągnąć próg liczbowy.**
- Opis: UJ8-27. Prompt R3 zastąpił blok 26 własnym tekstem: aktorzy przed kuchenką, kadr do kolan, „czytelność twarzy zamiast planu ogólnego”. Tego nie ma w karcie („Vera w tle”, „nobody close to the camera”).
- Przyczyna: konflikt K-51/K-17 z planem karty. Wykonawca rozwiązał go sam, zamiast zgłosić.
- Reguła generowania: rób — gdy próg jest nieosiągalny w planie z karty, zatrzymaj się i zgłoś DECISION_REQUIRED. Nie rób — nie zmieniaj kamery, planu ani rozmieszczenia postaci poza blokiem.
- Reguła weryfikacji: sprawdź wykonany prompt zdanie po zdaniu wobec bloku. Każde dodane zdanie o kamerze lub inscenizacji sprzeczne z kartą, bez noty orkiestratora, to FAIL V-51/K-19.

**N2. Niejednoznaczna miara ust w K-51.**
- Opis: K-51 i dopis B-112 mówią „wysokość”, a P02, POPRAWKI §0.7 i K-011 mierzyły szerokość. Przy zamkniętych ustach START wysokość warg w anime wynosi ≈11–25 px nawet w zbliżeniu.
- Przyczyna: sformułowanie f1a8ded.
- Reguła generowania: w raporcie podaj obie miary (szerokość kącik–kącik, wysokość warg).
- Reguła weryfikacji: mierz obie i przyjmuj miarę wskazaną w nocie orkiestratora. Do czasu rozstrzygnięcia klatka z mową, która spełnia tylko jedną miarę, dostaje WAIT.

DEPLOY/PUSH: NIE WYKONANO (bez commita, bez płatnego API).
