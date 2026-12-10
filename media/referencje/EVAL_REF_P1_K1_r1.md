# EVAL REF-sc7-sc8-GENERACJA r1, P1 (M09, K1)

**Werdykt: FAIL.** Żaden wariant nie nadaje się na referencję TYMCZASOWĄ. Najbliżej jest v3.

**Proces:** SHA v1–v3 i wejść (glowny `ad7fd9…`, widok_S `d99f0b…`) zgadzają się z meta. Wejścia zgodne z §4, bez klatek GPT sc. 7–8. 24cad66 tylko dodaje pliki.

## Cechy (KP2 w. 158–171, ST w. 305/308, BR w. 120–125)

| Cecha | v1 | v2 | v3 |
|---|---|---|---|
| Tablica przy prawej krawędzi, ujęcie ukośne | TAK | TAK | TAK |
| Schemat kredą biało-żółtą jak w glowny | TAK | TAK | NIE, pusta |
| Długi blat na dalszej ścianie, dochodzi do narożnika z tablicą | NIE | NIE | NIE, są tam okna |
| Drzwi kadr-lewo, w ścianie równoległej do tablicy, blisko kamery | NIE, na dalszej | NIE, na dalszej | TAK |
| Klamka po prawej, zawiasy po lewej, drzwi zamknięte | TAK | TAK | TAK |
| Brak blatu naprzeciw tablicy | TAK | TAK | NIE |
| Okna za kamerą | NIE | NIE | NIE |
| 2 krzesła ok. 1,5 m, siedziskami do tablicy | CZĘŚCIOWO | NIE, są 3 | CZĘŚCIOWO, ok. 0,7 m, odwrócone |
| Noc, lampki, bez świetlówek; okna z filarem | TAK | TAK | TAK |
| Styl anime; brak ludzi i czytelnego tekstu | TAK | TAK | TAK |

## Diagnoza
- v1 i v2 kopiują kompozycję `widok_S`, czego ST w. 305 wprost zakazuje („kopia układu widok_S”).
- v3 to w praktyce lustrzane K2: okna w tle kłócą się z UJ8-10. Blat stoi na ścianie z drzwiami, a lampki są trzy.
- Prompt sam sobie przeczy: każe trzymać się glowny, a zakazuje „writing on boards”, co w v3 dało pustą tablicę.

## Poprawka na r2
1. Usunąć `widok_S` z wejść, bo przenosi swój układ. Drzwi opisać słowami. Zostaje samo glowny.
2. Opisać kadr pasami obrazu: lewa 1/3 to ściana z drzwiami blisko kamery; środek to długi blat wzdłuż całej dalszej ściany, aż do narożnika z tablicą; prawa krawędź to tablica w skrócie. Dopisać: „no windows visible, windows are behind the camera”.
3. Zakaz pisma zastąpić zdaniem: „blackboard keeps the master's white-and-yellow chalk diagram of rectangles and arrows, no letters”.
4. Krzesła: „two chairs side by side, about 1.5 m from the blackboard, seats facing it (backrests toward frame-left)”.

Plansza (lokalnie, poza repo): `/tmp/claude-0/-home-user-Zero/3337db06-529b-5b00-81d6-a0a7013a451d/scratchpad/plansza_P1_K1_r1.jpg`
