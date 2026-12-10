# EVAL P02 — węzeł b (GRAF-API-002-weryfikacja-P02), runda 1

Rola: Evaluator niezależny (adwokat diabła), nie Final Control. Baza: kopia de4b822. Werdykt wydany wyłącznie na obrazie i własnych wycinkach ×2–×3 (scratchpad `eval_b/`), przed lekturą raportów `.md` wykonawcy. SHA-256 = MANIFEST.json i SHA256SUMS (zgodne). Wzorce: `VERA_P2_35_glowny`, `DABROWSKI_P2_41_glowny`, miejsce `M09_UW_LABORATORIUM_TABLICA_glowny` (B1 `E01_SC07_BAZA_laboratorium.png` nie istnieje). Sąsiedzi z paczki 01 (UJ8-10/11/12) nie są przyjęci (OCENA P01-a: 11 i 12 BLOCK) — ciągłość z nimi tylko pomocniczo.

| Klatka | px | SHA (8) | Werdykt | Powód główny |
|---|---|---|---|---|
| UJ8-09 (B8, K1) | 1920×1080 RGB | ad2130ef | **BLOCK** | puste krzesło Marka w kadrze (Marek ma siedzieć) |
| UJ8-13 (B12, K2) | 1920×1080 RGB | 6d7737e8 | **BLOCK** | puste krzesło Very w kadrze (Vera ma siedzieć) |
| UJ8-14 (B13, K4) | 1920×1080 RGB | 515c31f2 | **WAIT** | rozstaw krzeseł ≈0 m vs 0,5 m (brief) i vs UJ8-15; kanon do rozstrzygnięcia |
| UJ8-15 (B14, K4, START) | 1920×1080 RGB | 8eb927c0 | **BLOCK** | brak stolika z lampką przed oknami (jest w M09 i w UJ8-14) |

Pokrycie każdej klatki: (a) §1 K-01…K-22, (b) GEOGRAFIA G-01…G-16, (c) §5a K-23…K-35 + ECHO-215 + K-36…K-46, (d) 10 najczęstszych błędów, (e) blok briefu + §2.4, (f) karta w KARTY_UJEC_P2 — **pokryte (a)–(f)**. Punkty wspólne dla wszystkich czterech (TRUE, chyba że niżej inaczej): K-13/K-29/K-35 brak czytelnego tekstu i logo (tablica: prostokąty, strzałki, jeden znak „✓” — nie litera; gniazdka, kartki nieczytelne); K-14 pełne 16:9 bez pasów; K-04/K-24/K-16(scena) n/d — brak statystów; K-12/K-28/K-41/K-42 n/d — brak ekranów i telefonu; K-10/G-05/G-06/G-07/G-12 n/d — drzwi zamknięte, nikt nie wchodzi; K-38 n/d — dotyczy kuchni D3; K-23 analogicznie stosowane do krzeseł laboratorium; K-31/K-32/K-43/K-44/K-46 i ECHO-215 pkt 1–2: brak mastera natywnego, poprzedniego wariantu i masek w paczce → **nie da się sprawdzić lokalności** (n/d dla werdyktu statycznego, wymagane przed FC, jeśli klatka była retuszowana); w obejrzanych wycinkach brak widocznych szwów, duchów i smug; K-18/K-33/K-34/K-19 — prompt i pochodzenie ocenia FC z raportu, nie obraz (n/d tutaj); §2.4 „ukłon” — nikt się nie kłania (TRUE); paleta noc + ciepłe lampki, bez świetlówek (TRUE); zasady treści sesji (dzieci/kokardy) n/d. Lista 10 błędów: pkt 1 (geografia) i 3 (liczba ludzi/mebli) — patrz klatki; pkt 2, 7, 8, 10-wymowa n/d dla statycznej klatki.

## UJ8-09 — BLOCK
- K-03 / B-010 / K-09 **FALSE (waga wysoka, powód główny)**: w kadrze stoi **puste drewniane krzesło** x≈1185–1490, y≈620–1040 (crop `09_krzeslo_puste`), przy blacie, między Verą a tablicą. Z K1 krzesło Marka jest „dalej i po PRAWEJ” (karta §1) — to jego miejsce; tabela ciągłości UJ8-08–14 „oboje siedzą”. Widz widzi, że Marek odszedł, a Vera mówi „Co?” do pustego krzesła (powrót B-010).
- G-09 (2 krzesła): liczba 2 (Very x≈180–300 dół + puste) TRUE, ale stan FALSE jak wyżej.
- K-01/K-02 TRUE: twarz, oczy szaroniebieskie, cienkie brwi, blond upięty z pasmami, granatowa bluzka z okrągłym dekoltem = wzorzec (`09_twarz`).
- K-05 n/d (dłonie poza kadrem). K-17 TRUE: usta zamknięte (crop `09_twarz`, usta ≈ 90 px szer. — widoczne w oknie 1,28–1,83 s). K-22/G-13 TRUE: Vera z LEWEJ, 3/4, wzrok w PRAWO. K-20 TRUE: spokój, zaciekawienie.
- G-03/G-04/G-08 TRUE: K1 → od lewej ściana pd. z drzwiami (zawiasy lewo x≈50, klamka-dźwignia prawo x≈320), narożnik, blat zach. z szufladami, tablica przy PRAWEJ krawędzi; drzwi przy narożniku pd.-zach. (zgodnie z „nieco na zachód”).
- K-25/K-07 TRUE: 1 biała + 1 żółta kreda na półce (x≈1630–1760, y≈605–640), 1 stos kartek na blacie (x≈880–1040, y≈590–630). Schemat stanu B — n/d (brak przyjętej klatki wzorcowej stanu B; zostaje do FC).
- K-36/K-37: kotwice drzwi–blat–tablica zgodne z mapą — TRUE (wizualnie).
- **Poprawka minimalna:** usunąć wyłącznie puste krzesło razem z cieniem (maska obejmująca krzesło + cień, K-43), domalować ścianę, listwę i podłogę; nic poza maską; ponowna pełna ocena.

## UJ8-13 — BLOCK
- K-03 / B-010 / K-09 **FALSE (waga wysoka, powód główny)**: **puste oparcie krzesła** x≈225–350, y≈930–1080 (crop `13_krzeslo`), tuż przy tablicy. Z K2 krzesło Very jest „dalej po LEWEJ” — siedząca Vera byłaby widoczna nad oparciem (obszar x≈100–300, y≈450–930 pusty: rama tablicy i ściana). Marek mówi do pustego krzesła.
- K-01 TRUE: Marek = wzorzec (brwi, oczy ciemnobrązowe, potargane włosy, ogolony, szarooliwkowa koszula, kieszeń widoczna x≈1320–1530, y≈1020+). K-17 TRUE: usta zamknięte, widoczne (≈130 px) w oknie 1,50–2,39 s. K-22 TRUE: patrzy w LEWO-w górę na tablicę (start karty). K-20 TRUE: ciepło, ledwie uśmiech.
- G-08 TRUE: tablica przy LEWEJ krawędzi, w tle dwa okna z nocą i światłami, drzwi z prawej (zawiasy lewo x≈1710, klamka prawo x≈1860). K-36/K-37 **UWAGA**: ściana okien i ściana drzwi wyglądają prawie frontalnie (słaba zbieżność przy kamerze „po skosie na pd.-wsch.”) — nie FAIL, bez rozstrzygającego dowodu; brak powrotu B-228 (tablica nie na ścianie pd., okna nie zmieniły ściany).
- K-05 n/d (dłonie poza kadrem). Kreda, kartki — poza kadrem, n/d.
- **Poprawka minimalna:** usunąć oparcie krzesła (z cieniem/odbiciem) i domalować ścianę pod tablicą do dolnej krawędzi; reszta bez zmian.

## UJ8-14 — WAIT
- Pozytywne (TRUE): K-03 dokładnie 2 osoby, każda raz; G-13 Vera LEWA patrzy w PRAWO, Marek PRAWY patrzy w LEWO, oczy w oczy (`14_twarze`); K-17 usta zamknięte obu; K-20/K-21 bez uśmiechu, bez dotyku, bez pocałunku; K-01 twarze i stroje = wzorce; G-08 K4: okna LEWO, blat z 1 stosem kartek PRAWO (x≈1660–1790, y≈510–555), drzwi zamknięte w tle, klamka po prawej skrzydła (x≈1040), stolik z lampką przed oknami (`14_stolik`) = M09; K-05: dłonie ucięte dolną krawędzią (palców nie widać) — brak błędu, n/d dla liczenia; K-11 TRUE.
- **Powód WAIT — G-09/K-09 (rozstaw krzeseł):** tylne słupki obu krzeseł stykają się w jeden x≈930–965, y≈780–1080 (`14_srodek`) → odstęp ≈0 m; brief/blok 13: „about 0.5 m apart”. Na UJ8-15 (START = koniec UJ8-14 w szerszym planie) odstęp ≈0,3–0,5 m (≈0,67 szer. barków). Na nieprzyjętej UJ8-11 też prawie styk. Które rozstawienie jest kanonem — decyzja orkiestratora; bez niej ciągłość 14→15 nie do zaliczenia (K-39: brak przyjętego poprzednika = WAIT).
- **UWAGA K-37:** drzwi w 14 i 15 nieco na WSCHÓD od środka ściany pd. (środek drzwi x≈955 vs środek ściany ≈1075), karta: „nieco na zachód”; w 09/13 zgodnie z kartą. Niepewne pomiarowo → zgłoszone, nie FAIL.
- Do CLEAR: decyzja o rozstawie; jeśli kanonem jest 0,5 m — rozsunąć postacie (to nie jest mała łatka, pełna regeneracja z tym samym tłem).

## UJ8-15 (START) — BLOCK
- G-09 / K-25 / B-022 **FALSE (waga średnio-wysoka, powód główny)**: **brak stolika z lampką (i kartkami) przed oknami** — na M09 stoi przy oknach w części pd.-wsch. (z K4: lewa strona, przy ścianie z drzwiami), na UJ8-14 jest (x≈140–560); na 15 w obszarze x≈0–540, y≈480–900 tylko parapet, ściana i pusta podłoga (`15_okna`). Mebel znika między sąsiednimi ujęciami tej samej kamery.
- TRUE: K-03 2 osoby; oboje siedzą, krzesła całe widoczne, siedziskami do kamery/tablicy; G-13 Vera LEWA → w prawo, Marek PRAWY → w lewo, nadal na siebie; K-17 usta zamknięte (wycinek ×2; usta małe ≈20 px, ale mowy brak); K-05 dłonie na kolanach: 4 palce + kciuk zasłonięty po wewn. stronie uda (Vera obie, Marek lewa), prawa Marka 5 — bez dodatkowych palców (`15_hV_x3`, `15_hM_x3`); K-01 stroje: Vera czarne płaskie buty, Marek czarne spodnie, ciemne buty, koszula z kieszenią; prawa krawędź: koniec blatu z **1** stosem kartek (x≈1630–1790, y≈505–550) i lampką; drzwi zamknięte, zawiasy lewo (x≈765), klamka prawo (x≈1060); 1 lampka na blacie, światło nocne.
- K-36: zbieżności zgodne z K4 (okna lewo, blat prawo) TRUE; UWAGA drzwi jak w UJ8-14.
- Wtórne (nie powód główny): rozstaw krzeseł inny niż w UJ8-14 (patrz WAIT 14).
- **Poprawka minimalna:** dodać w lewej części kadru, przed oknami przy ścianie z drzwiami, drewniany stolik z lampką (jak na UJ8-14/M09), maską obejmującą tylko podłogę/ścianę pod oknami; postacie, krzesła, drzwi i blat bez zmian.

## NOWE BŁĘDY (spoza REJESTR_BLEDOW_E01)
1. **Puste krzesło partnera w zbliżeniu „solo”** (UJ8-09 x≈1185–1490; UJ8-13 x≈225–350). To powrót **B-010** (osoba obecna zgubiona, „mówi do pustego krzesła”) — nie nowy; nowy wariant: prompt „alone / EXACTLY ONE person” + „exactly TWO chairs” zmusza generator do narysowania drugiego krzesła bez osoby. Reguła generowania: w zbliżeniu solo nie wymieniać krzesła partnera w kadrze albo napisać „the other chair and its occupant are outside the frame on the RIGHT/LEFT”. Reguła weryfikacji: na każdej klatce solo policz krzesła w kadrze; widoczne krzesło partnera = FAIL K-03/B-010.
2. **Mebel tła znika między ujęciami tej samej kamery** (UJ8-15 vs UJ8-14, stolik przy oknach) — powrót **B-022/B-044**. Reguła: w promptach K4 wymieniać „wooden table with desk lamp in front of the windows, frame-left”; weryfikacja: zestaw sąsiednie klatki tej samej kamery i odhacz meble z M09.
3. **Rozstaw krzeseł pływa między planami** (UJ8-11/14 styk vs UJ8-15 ~0,5 m) — wariant **B-022**; reguła: „tight two-shot” uzyskiwać kadrem, nie przysuwaniem krzeseł („chairs stay 0.5 m apart”); weryfikacja: stosunek odstępu krzeseł do szerokości barków w każdym ujęciu K4.

## Po werdykcie (raporty `.md` wykonawcy przeczytane, werdykty bez zmian)
Raporty deklarują PASS dla wszystkich czterech. UJ8-09: wcześniejszy Evaluator wykonawcy zgłaszał „nadmiarowe krzesło”, a poprawka R2–R3 tylko je **przesunęła** — błąd z B-010 pozostał. Raporty podają SHA natywnych 1672×941 i masek, ale tych plików nie ma w paczce — K-31/ECHO-215 pozostaje do sprawdzenia przez FC na plikach źródłowych.

DEPLOY/PUSH: NIE WYKONANO
