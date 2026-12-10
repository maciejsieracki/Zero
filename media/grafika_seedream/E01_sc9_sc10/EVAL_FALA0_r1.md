# EVAL_FALA0_r1 (Evaluator, runda 1)

Temat SEEDREAM-sc9-sc10-FALA0, commit 5338aae. Każdy obraz obejrzany osobno (Read) i porównany z M10_mirrored, blokami K1–K3 briefu i kartą UJ11-25; oceniam zgodność z kartą, nie gust (ECHO-245).

STATUS: FAIL (obrazy K1, K2, K3; księgowość, skrypt i allowlista PASS)

| Obraz | Werdykt | Obserwacje | Poprawka |
|---|---|---|---|
| K1 | FAIL | Krzesełko dziecięce w pasie lodówka–drzwi. Reszta zgodna: kubek, talerz z łyżką, podstawka, ścierka, garnek z chochlą, 3 krzesła. Krzesełko jest w M10_mirrored; negatyw niedopisany. | Dopisać negatyw z briefu (child high chair, fourth chair), skrócić opis załączników; „bare floor between refrigerator and doorway”. |
| K2 | FAIL | Kamera KA jak K1, nie KC. Krzesełko obecne. Wejściem była wadliwa K1 v1. | Bez K1 v1 jako referencji; kamera KC (UJ8-30) na początku promptu; negatyw jak K1; po przyjęciu K1 v2. |
| K3 | FAIL | Lampa nieprzygaszona: jasność 92,6 wobec 93,4 w K1, wygląda jak wieczór. Półki kredensu puste (w K1 i M10 tkaniny). Brak krzesełka, pusty stół, garnek z pokrywką: zgodne. | „lamp a small dim glow, room much darker”; negatyw „bright lamp”; tkaniny na półkach; wejście K1 v2. |
| UJ11-25 | PASS | Statyczne okno, firanka i zasłona, rozproszone światła, szyldy bez napisów, brak ludzi, 16:9 bez pasów. Odbicie to tylko klosz lampy, nie kuchnia (kosmetyka). | Po nowej K3 sprawdzić geometrię okna. |

Sprawdzenia:
1. Rejestr: 4 nowe wpisy, 0,051+0,059+0,059+0,018 = 0,187; suma 1,199 = 1,012 + 0,187; sha256 i log zgodne; brak innych wpisów. PASS.
2. Inwentarz: 44 GOTOWA, 1 KANDYDAT, 22 WSTRZYMANA = 67; bazy 7+1+5 = 13. Odblokowania wynikają z ECHO-273 i 274; BV1–BV4 i FA słusznie wstrzymane (ECHO-274 je wyłącza). Uwaga: 22 klatki „GOTOWA (zależy od K1: v1 odrzucona)” faktycznie czekają na K1. PASS-WITH-NOTES.
3. fala0.py: tylko `Bearer proxy-injected`, brak kluczy, prompty 642/597/643/298 słów. PASS.
4. Allowlista zachowana; macierz DIFF = 0; skan błąd = 0. PASS.

BLOKADY: K1, K2, K3 v2 (ok. 0,17 USD) wymagają zgody; zlecenie dopuszczało jeden wariant. Limit 7 USD bezpieczny.

NASTĘPNY KROK: zgoda na rundę 2: K1 v2, potem K2 v2 i K3 v2, następnie UJ11-25; stany klatek zależnych od K1 zmienić na „czeka na K1”.

DEPLOY/PUSH: NIE WYKONANO
