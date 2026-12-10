# EVAL REF-sc7-sc8-GENERACJA r1, P1 (lab M09, kadr K1)

**Werdykt: FAIL.** Żaden wariant nie nadaje się na referencję TYMCZASOWĄ. Najbliżej jest v3.

## Proces
- SHA v1–v3 oraz wejść (glowny `ad7fd9…`, widok_S `d99f0b…`) zgadzają się z meta. Wejścia są zgodne z inwentarzem §4. Klatek GPT sc. 7–8 nie użyto. 24cad66 tylko dodaje pliki, nic nie nadpisuje. Pole `reason: brak wyniku` to powód generacji, a nie błąd.

## Cechy wymagane przez źródła (KP2 w. 158–171, ST w. 305 i 308, BR w. 120–125, KP2 w. 222)

| Cecha | v1 | v2 | v3 |
|---|---|---|---|
| Tablica przy prawej krawędzi, perspektywa ukośna | TAK | TAK | TAK |
| Na tablicy schemat w dwóch kolorach kredy (stan A, jak w glowny) | TAK | TAK | NIE (tablica pusta) |
| Na dalszej ścianie długi blat, który styka się ze ścianą tablicy | NIE (drzwi i krótki blat) | NIE (drzwi i blat) | NIE (okna) |
| Drzwi kadr-LEWO, w ścianie równoległej do tablicy, bliżej kamery | NIE (dalsza ściana) | NIE (dalsza ściana) | TAK |
| Klamka po prawej, zawiasy po lewej, drzwi zamknięte | TAK | TAK | TAK |
| Brak blatu na ścianie naprzeciw tablicy | TAK | TAK | NIE (blat przed drzwiami) |
| Okna za kamerą (K1 stoi w rogu przy oknach) | NIE (lewa ściana) | NIE (lewa ściana) | NIE (dalsza ściana) |
| 2 puste krzesła ok. 1,5 m od tablicy, siedziskami do niej | CZĘŚCIOWO (stoją równolegle) | NIE (3 krzesła, złe ustawienie) | CZĘŚCIOWO (ok. 0,7 m, siedziska od tablicy) |
| Noc, ciepłe lampki, bez świetlówek | TAK | TAK | TAK |
| Dwa okna z filarem, parapet | TAK | TAK | TAK |
| Styl anime zgodny z glowny | TAK | TAK | TAK |
| Brak ludzi i czytelnego tekstu | TAK (na tablicy pseudopismo jak w glowny) | TAK (to samo) | TAK |

## Diagnoza
- v1 i v2 powtarzają kompozycję `widok_S`: okna po lewej, drzwi na dalszej ścianie, tablica po prawej. ST w. 305 wprost tego zabrania („kopia układu widok_S”, „drzwi na ścianie stykającej się z tablicą”). v2 ma dodatkowo trzecie krzesło.
- v3 jest bliżej układu K2 w lustrzanym odbiciu: okna w tle za postaciami. To kłóci się z UJ8-10 (K2, okna E). Blat stoi na ścianie z drzwiami, a tablica jest pusta. Do tego v3 ma trzy lampki.
- Prompt sam sobie przeczy. Każe trzymać się glowny, a jednocześnie zakazuje „writing on boards”, co w v3 dało pustą tablicę.

## Poprawka na r2
1. Usunąć `widok_S` z wejść. To on przenosi swój układ do wyniku. Wygląd drzwi opisać słowami albo podać wycinek samego skrzydła drzwi. Zostaje tylko glowny, koszt spada.
2. Opisać kadr pasami obrazu: lewa 1/3 to gładka ściana z drzwiami blisko kamery; środek to długi blat z szufladami wzdłuż całej dalszej ściany, dochodzący do narożnika z tablicą; prawa krawędź to tablica w skrócie perspektywicznym. Dopisać: „no windows visible, windows are behind the camera”.
3. Zakaz pisma zastąpić zdaniem: „blackboard keeps the same chalk diagram of rectangles and arrows (white and yellow) as in the master, no letters”.
4. Krzesła: „two chairs side by side, backrests toward frame-left, seats facing the blackboard on the right, about 1.5 m from it”.

Plansza: `/tmp/claude-0/-home-user-Zero/3337db06-529b-5b00-81d6-a0a7013a451d/scratchpad/plansza_P1_K1_r1.jpg` (lokalnie, poza repo).
