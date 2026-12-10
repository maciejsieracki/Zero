# EVAL P02 — węzeł c (UJ8-16, -17, -18, -21), runda 1

Rola: Evaluator niezależny (adwokat diabła). Baza: kopia de4b822. Werdykty wydane na obrazie i własnych wycinkach (×2–8, autokontrast, mapa różnic 16↔18) w scratchpadzie `eval_c/`; raporty `.md` wykonawcy czytane PO werdykcie. Wzorce: `DABROWSKI_P2_41_*`, `VERA_P2_35_*`, M09, M10 odbity lokalnie (PIL mirror). Sąsiedzi: UJ8-15 START, UJ8-08, UJ8-05/06 (K1, stan B), UJ8-20 (KA).

| Klatka | px | SHA-256 (8) | Werdykt | Powód główny |
|---|---|---|---|---|
| UJ8-16 (B15, K2) | 1920×1080 | 582565ae | **WAIT** | K-17: usta Marka ≈30 px (< ok. 40 px) przy mowie 1,30–4,53 s; plan średni narzucony kartą — decyzja |
| UJ8-17 START (B16, K1) | 1920×1080 | 0d044eb2 | **BLOCK** | B-228 wraca: 3 okna na ścianie wschodniej zamiast 2 |
| UJ8-18 (B17, K2) | 1920×1080 | 18ca1ddf | **BLOCK** | K-32/K-43: brązowa schodkowa obwódka łaty wokół kartek zjada biodro i nogę Very |
| UJ8-21 (B20, KB) | 1920×1080 | af61420d | **BLOCK** | K-09/G-09: Marek na krześle od strony przejścia, tylne krzesło (przed kredensem) puste |

Wspólne dla 4 klatek (zakres (a)–(f) pokryty: §1 K-01…K-22, GEOGRAFIA G-01…G-16, §5a K-23…K-46 z ECHO-215 i uzupełnieniem 2026-12-09, „10 błędów”, blok briefu + §2.4, karta P2):
- 16:9 pełny kadr, bez ramek (K-14 część formatu TRUE); jeden plik 1920×1080, osobny natywny kandydat nie dostarczony → ECHO-215 pkt 1–2 do FC (brak mastera/masek = K-31, K-44 nie do policzenia).
- n/d: K-12, K-23, K-24, K-28, K-40, K-41, K-42 (brak ekranów, sali PSE i telefonu); K-04 (brak statystów); K-10, G-05–G-07, G-12 (drzwi otwierają się dopiero w klipie UJ8-18 — tylko stan START oceniony); K-18, K-19, K-33, K-34, K-46, G-01, G-16 (proces/prompt/mapa — sprawdza FC; ta ocena = raport Evaluatora); K-35 (napisy czasu tylko w montażu, w obrazie brak).
- Treść (karta sesji): brak dzieci, kokard; brak czytelnego tekstu/logo (K-13/K-29 TRUE, uwagi niżej). Nikt się nie kłania (TRUE). Styl anime, ciepłe lampki / dzień w kuchni (TRUE).

## UJ8-16 — WAIT
- K-03 TRUE: 2 osoby, każda raz; nikt przy obiektywie; K-11 TRUE (Marek ≈21 % kadru).
- K-01/K-02/K-05 TRUE: Marek = wzorzec (twarz, koszula szarooliwkowa z kieszenią, podwinięte rękawy, czarne spodnie); Vera (nieostra) blond upięte, granat, grafitowe spodnie, czarne baleriny. Dłonie Marka (x1300–1610, y780–950): 5 palców, prawa i lewa na stosie, oba nadgarstki do właściwych ramion.
- K-17 zamknięte TRUE (Marek x1357–1387, y318; Vera zamknięte); **rozmiar FALSE: szer. ust ≈30 px < ok. 40 px** w oknie mowy. Plan średni K2 wymagają brief i karta → konflikt karta↔checklista, nie błąd wykonania. Decyzja: wyjątek dla planu średniego (→ CLEAR bez regeneracji) albo ciaśniejszy kadr.
- K-20/K-22 TRUE: rzeczowo, wzrok w dół na kartki; Vera patrzy w prawo na Marka.
- K-07/K-25 TRUE: 1 stos w obu rękach; kreda biała+żółta na półce (x40–100, y740–820); 2 krzesła siedziskami do tablicy, Vera na wschodnim. K-09: Vera z nogą na nodze, na UJ8-15 START nogi równo → END UJ8-15 musi to uzgodnić (ciągłość WAIT, END nie dostarczony; K-39 n/d dla tej klatki).
- K-13/K-29 TRUE z UWAGĄ: na wierzchu stosu szare linie pseudo-tekstu (x1450–1690, y850–890), bez liter.
- G-02–G-04, G-08, G-13, G-14, G-15, K-36/K-37 TRUE: tablica wzdłuż lewej krawędzi; 2 okna nocne na ścianie wschodniej; drzwi płaskie zamknięte, zawiasy lewo (x1545), klamka-dźwignia prawo (x1735–1785); blat zachodni z prawej; Marek prawa, Vera lewa.
- K-15 TRUE (K2), K-16 TRUE (inny kąt niż UJ8-15 i UJ8-17). K-45 UWAGA: Vera rozmyta, a okna za nią ostre (odwrócona głębia; tak samo w UJ8-08).
- K-30, K-31/K-32 (brak śladów łat w powiększeniach), K-38 n/d (lab), K-43/K-44 brak widocznej łaty.

## UJ8-17 START — BLOCK
- **Powód główny (G-08/K-37, B-228, waga wysoka):** ściana okien x0–560, y0–620 ma 3 okna (x0–165, 240–380, 425–500, rozdzielone filarami), a w K2 (UJ8-16/-18) ta sama ściana ma 2. **Minimalna poprawka:** tylko pas x0–560, y0–620 — 2 okna z filarem jak w M09/K2; Vera, krzesła, Marek, drzwi bez zmian.
- Dalsze FALSE (do naprawy w tej samej rundzie, inaczej klatka wróci): K-07/K-08 — tablica (x1710–1920) nie jest w stanie B: brak pola z żółtym ✓ i białej strzałki z UJ8-05/06; w ich miejscu żółte pseudo-znaki „|:|” (x1885–1905, y270–310) i biały zygzak-pismo (x1860–1915, y15–55, nieczytelny = UWAGA K-29). G-09 UWAGA: krzesło Marka (x855–1095) ≈2 m od krzesła Very, na wysokości stolika; na UJ8-15 stoją obok siebie ≈1 m (K-36: geometria WAIT).
- TRUE: K-03 (2 osoby), K-01/K-02 (Vera = wzorzec, Marek z tyłu = `_tyl`), K-05 (dłonie Very x540–700, y850–910 bez anomalii), K-17 zamknięte (szer. ≈29 px — ta sama uwaga co UJ8-16), K-22 (patrzy w prawo na Marka), K-07 (stos kartek w rękach Marka w tle, kreda 2 szt. na półce x1790–1860), G-02–G-05 (1 drzwi zamknięte w głębi na środku, zawiasy lewo, dźwignia prawo), G-13 (Vera lewa, Marek prawa w tle), K-15 (tablica wzdłuż prawej krawędzi = K1). K-39: tylko START; END nieoceniany.

## UJ8-18 — BLOCK
- **Powód główny (K-32/K-43, B-190/B-234, waga wysoka — artefakt rzucający się w oczy):** wokół kartek i lewej dłoni Marka brązowa łata 10–25 px ze schodkową krawędzią, obszar ≈x1565–1675, y500–700; zasłania biodro i lewą nogę Very (wycinki `c18_seam_ac`, `c18_vera`). **Minimalna poprawka:** przemaluj tylko ten obrys: odsłoń nogę/biodro Very (granatowa bluzka, grafitowe spodnie) i tło drzwi, krawędź kartek ostra, bez obwódki.
- Dalsze FALSE: K-14/G-09 (B-044/B-057) — stolik z lampką przesunięty względem UJ8-16 z tej samej kamery K2 (x530–950 zamiast x735–1105), blat zachodni węższy (krawędź u dołu x≈1220 zamiast ≈870); tło ma odpowiadać UJ8-16. K-31/K-44: brak mastera i maski — nie da się wykazać zmian tylko w masce.
- UWAGA: Vera stoi niemal przy skrzydle (stopy ≈ linia progu, wzrost ≈540 px wobec drzwi ≈620 px), karta: ok. 1,5 m; Vera i drzwi przy prawej krawędzi, nie „na środku” (karta), ale zgodnie z geografią K2 z UJ8-16.
- TRUE: K-03 (2 osoby), K-38/K-07 (stos w LEWEJ dłoni — kieszeń na lewej piersi po prawej stronie kadru, dłoń x1520–1600, y620–690, 5 palców; prawa dłoń zwisa, 5 palców), K-22 (głowa przez lewe ramię ku drzwiom), K-17 (usta niewidoczne, nie mówi — n/d), G-02–G-04 (drzwi zamknięte, zawiasy lewo, dźwignia prawo; Vera prawą ręką sięgnie po klamkę po prawej), oba krzesła puste na miejscu (x145–320, 345–500), kreda 2 szt.

## UJ8-21 — BLOCK
- **Powód główny (K-09/G-09/G-13, waga wysoka — ciągłość UJ8-20→23):** Marek siedzi po lewej stronie stołu, przed ścianą między krzesełkiem a przejściem (x260–910), zwrócony w prawo kadru; za nim nie ma kredensu. Krzesło tylne — przed kredensem, na którym siedzi w UJ8-20 (KA) i które odsuwa w UJ8-23 — stoi puste (x1210–1530). Brief: „behind him the dresser and the open doorway”. **Minimalna poprawka:** Marek na tylnym krześle za stołem (kredens/przejście za nim), krzesło od strony przejścia puste; reszta bez zmian.
- TRUE: K-03 (1 osoba; Vera poza kadrem z lewej), K-01 (= wzorzec), K-38/K-25 (dokładnie 3 kartki, trzy krawędzie, w LEWEJ dłoni x750–840, y600–720; prawa na stole x640–790, y790–860; 5 palców), K-17 zamknięte (szer. ≈33 px — uwaga jak UJ8-16), K-20/K-22 (wzrok w dół), G-02/G-05 (przejście BEZ drzwi, drzwi w korytarzyku zamknięte), G-08/G-15 (lodówka, krzesełko z zielonym siedziskiem puste, przejście, kredens, okno z firanką i zlew przy prawej krawędzi — kolejność jak M10 odbity), K-25 (3 krzesła, talerz/kubek jak w M10/UJ8-20), K-13 (makatka x180–330 to ornament, bez liter). K-15 UWAGA: kamera prawie frontalna do tylnej ściany, nie wyraźnie „od zlewu”.

## Raporty wykonawcy (przeczytane PO werdykcie)
Werdykty nie zmienione; „PASS” wykonawcy nie jest dowodem. Rozbieżności: UJ8-18 — raport twierdzi „brak pozostałości”, na obrazie halo łaty (x1565–1675, y500–700); UJ8-17 — raport nie wspomina okien ani stanu tablicy; UJ8-21 — eksport to kadr 960×540 powiększony ×2 Lanczos (natywna szczegółowość połowiczna; do FC wg ECHO-215), a „za nim kredens” nie zgadza się z obrazem. UJ8-16 — wszystkie pliki to skalowanie 1672×941 → 1920×1080 (SHA natywne podane przez wykonawcę, niezweryfikowane tu).

## NOWE BŁĘDY (spoza REJESTR_BLEDOW_E01)
1. **Postać na innym krześle niż w sąsiednim ujęciu** — UJ8-21, Marek (x260–910). Przyczyna: generator ustawia postać tam, gdzie łatwiej dać 3/4 przy stole, ignorując przypisanie miejsca. Generowanie: w prompcie nazwać krzesło przez kotwice („the back chair between the table and the dresser, dresser directly behind him; the doorway-side chair stays empty”) i dołączyć UJ8-20 jako wejście. Weryfikacja: tabela „kto–które krzesło–co za plecami” dla każdego ujęcia miejsca; porównać z KA.
2. **Schemat tablicy odtworzony od nowa w innym ujęciu** — UJ8-17 (x1710–1920): brak żółtego ✓ stanu B, pseudo-znaki kredą. Przyczyna: tablica generowana z opisu, nie z kanonicznej klatki. Generowanie: tablicę wklejać z przyjętej klatki stanu B tej samej kamery. Weryfikacja: wycinek tablicy ×3 obok UJ8-05/06; liczba pól, ✓, strzałka.
3. Halo łaty (UJ8-18) = B-190/B-234 (wariant: obwódka koloru tła zasłaniająca drugą postać). Dodatkowe okno (UJ8-17) = B-228. Przesunięty stolik (UJ8-18 vs -16) = B-044/B-057.

DEPLOY/PUSH: NIE WYKONANO
