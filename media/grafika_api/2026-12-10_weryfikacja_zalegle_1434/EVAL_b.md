# EVAL_b — GRAF-API-012, węzeł b (UJ8-21 START v2, UJ8-23 START v2)

Rola: Evaluator (niezależny). Runda 1. Werdykt wydany na obrazie przed lekturą raportów wykonawcy (.md). Źródła: kopia gałęzi produkcyjnej w scratchpadzie (`src7`), §2 ORKIESTRACJI. Dowody (wycinki, skrypty) zapisano w `/tmp/claude-0/s/401935945138/scratchpad/eval_012b/`, poza repozytorium.

## Werdykty

| Klatka | SHA-256 (eksport) | Werdykt |
|---|---|---|
| `poprawki_paczka_02/E01_SC07_UJ8-21_start_v2.png` 1920×1080 RGB | `8a9169734df96ce0baca501868d67271df5268606b5baa22d81b1beb2d5fd88d` (zgodny z manifestem) | **BLOCK** |
| `poprawki_paczka_01/E01_SC07_UJ8-23_start_v2.png` 1920×1080 RGB | `d91d95f0057928b9f015a5d7e457713216311e63f92b06b95fc29fe41f757e3b` (zgodny z manifestem) | **BLOCK** (WAIT procesowy K-52 zdjęty po lekturze rekordu, zob. koniec pliku) |

## Skala eksportu (K-49, 581464d) i paczka (K-52, 695da97)

- Oba eksporty to pełny plik natywny 1672×941 (`_native`, SHA zgodne z manifestem), przeskalowany raz filtrem Lanczos do 1920×1080. Odtworzyłem to w PIL i wyszła różnica 0 (max 0) w obu plikach. Skala **×1,148** mieści się w limicie ×1,5. Nie ma wycinka.
- Test „zmniejsz ×1,5 i wróć” na eksporcie daje 1,49 dla UJ8-21 i 1,45 dla UJ8-23, a na plikach natywnych 2,27 i 2,16. Oba wyniki są powyżej progu 0,5, więc nie ma śladu cyfrowego zbliżenia.
- Manifesty `MANIFEST_UJ8-21.json` i `MANIFEST_UJ8-23.json` mają tylko plik obrazu, plik natywny i SHA. Brakuje w nich zapisu skali i filtra, promptu z negatywem, parametrów oraz informacji o maskach. W ocenie obrazu: K-52 = FALSE, czyli **WAIT procesowy** do uzupełnienia. Zobacz też sekcję „Po lekturze raportów”.

## Checklista §3 A–K

Oznaczenia: T = prawda, F = fałsz, n/d = nie dotyczy (z powodem).

| Pkt | UJ8-21 v2 (blok 20, KB, plan średni, 1 osoba) | UJ8-23 v2 (§3.6, KA bliżej, 2 osoby) |
|---|---|---|
| V-01 16:9, bez pasów | T | T |
| V-02/V-03 jedna klatka, bez śladów edycji | T (brak szwów i duchów przy powiększeniu ×2–4) | T |
| V-04 poprawka bez regresji | **F**: dawny zarzut miejsca (B-240) nadal jest; reszta kadru jest prawie identyczna z P02 | **F**: regresja spojrzenia (V-20 niżej), a w P01 ten punkt był TRUE |
| V-05 bryły, skala | T | T: pod blatem między kolanami widać siedzisko z przednią listwą i nogi krzesła Marka; reszta nóg zakryta naturalnie |
| V-06–V-08 styl, światło, epoka | T | T (za oknem dzień, brak nowoczesnych urządzeń) |
| V-09 liczba osób | T (1) | T (2) |
| V-10 nic przy obiektywie | T (przednie prawe krzesło jest ucięte krawędzią, nie zasłania kadru) | T |
| V-11–V-14 twarz, wiek, włosy, strój | T (zgodny z `DABROWSKI_P2_41_glowny`) | T (Marek i Vera zgodni z `_glowny`) |
| V-16 anatomia | T (prawa dłoń na stole, kciuk pod spodem; lewa trzyma kartki, 5 palców) | T |
| V-17/K-17/K-51 usta (szerokość) | Zamknięte. **≈38 px** (x 528–566, y 406). Dalszy kącik leży na konturze policzka. Plan jednoosobowy, próg ok. 40 px: na granicy, ocena w kierunku F. Zobacz FIX | Zamknięte, **≈33 px** (x 1438–1471, y 405–409). Próg ok. 29 px (ECHO-226, karta „usta małe”): T |
| V-18 emocja | T (mimochodem) | T |
| V-19/K-48 pozycja i kotwica (B-240) | **F (C)**: Marek siedzi na krześle po LEWEJ stronie stołu, przy ścianie z krzesełkiem dziecięcym. Tylne krzesło przed kredensem (x≈1215–1530, y≈565–770) stoi PUSTE. Karta P2 §3: w UJ8-21 „krzesło Marka (tylne) — siedzi”. W UJ8-20 v2 i UJ8-23 v2 Marek siedzi przed kredensem | T: tylne krzesło przed kredensem |
| V-20 spojrzenie | T (wzrok w dół na kartki) | **F (C)**: tęczówki są wyśrodkowane, powieki opuszczone (wycinek ×10, x 1400–1500, y 345–385). Wzrok idzie w dół i na wprost, ku stołowi i kamerze, a nie na kartki z prawej strony kadru (x 1500–1700, y 460–640). Brief i §3.6 każą: „eyes on the sheets” |
| V-21 strony kadru | T (Vera poza kadrem z lewej) | T (Vera z lewej, Marek z prawej) |
| V-22 ręce | T (kartki w LEWEJ ręce: lewy bark i kieszeń na piersi po prawej stronie kadru) | T (kartki w LEWEJ, prawa dłoń płasko na stole; łyżka w PRAWEJ ręce Very) |
| V-23 liczby rekwizytów | T: 3 kartki, 3 krzesła, krzesełko dziecięce puste | T: 3 kartki, 1 garnek z pokrywką na blacie, 1 czajnik, 1 krzesełko puste, 3 krzesła |
| V-24/V-25 rekwizyty i ciągłość | T: talerz na podkładce, widelec, kubek z patyczkami jak w UJ8-23 v2 | T. Dywanu nie widać. Ocena: przy przesunięciu kamery KA jego tylna krawędź wypada pod dolną krawędzią kadru, a prompt wyłącza z kadru tylko przód dywanu. Uwaga bez numeru rejestru, nie wpływa na werdykt |
| V-26/V-27 | n/d (brak akcji z drzwiami) / T | n/d / T |
| V-28 mapa | T (M10 odbity: kuchenka L, krzesełko–przejście–kredens, okno i zlew P, stół P) | T |
| V-29–V-33 drzwi | T: przejście bez skrzydła, drzwi w głębi zamknięte | T |
| V-35/V-36/V-38/K-36 kotwice i skala pokoju | **F**: odległość lodówka–przejście ≈785 px przy przejściu ≈510 px (proporcja 1,54). W UJ8-23 v2 ≈310 do 385 (0,8), w UJ8-20 v2 podobnie. Krzesełko stoi na LEWO od makaty, a w UJ8-20 v2 i UJ8-23 v2 pod obrazkiem, na prawo od makaty. Ściana jest rozciągnięta, żeby zmieścić Marka (pokrewne B-047, B-240) | T: kotwice (ościeże, narożnik kredensu, krawędź stołu, włącznik) układają się jak w UJ8-20 v2 |
| V-40/V-41 | T | T |
| V-42 | n/d (kuchnia nie ma zasady „wszystkie krzesła zajęte”) | n/d |
| V-44/V-45 tekst i logo | T (obrazki i kartki bez znaków) | **F**: tabliczka na lodówce (x≈418–448, y≈263–270) ma przy ×5 pseudoznaki. Uwaga: przyjęta UJ8-22 też ma tabliczki, ale bez czytelnych kształtów liter (B-187) |
| V-46/V-47 ukłon, gesty | T | T |
| V-48 | T (D3 i D5 nie są zgłaszane jako błąd) | T |
| V-49 kamera | Uwaga do rozstrzygnięcia przez orkiestratora (V-52): ściana tylna jest widoczna prawie na wprost, a zlew i firanka są przy prawej krawędzi. KB z karty („od okna/zlewu, 45° w prawo od KA”) jest opisany niejednoznacznie. Nie wpływa na werdykt | T: KA bliżej. Przejście ≈1,75× większe niż w UJ8-20 v2 (wymóg ≥1,45×); lampa i przód dywanu poza kadrem; Vera przy lewej krawędzi |
| V-50 różnica od sąsiadów | T | T: wyraźnie ciaśniej niż UJ8-20 i UJ8-24 |
| V-51 akcja bloku | **F**: nie spełnia „Marek przy stole” na tylnym krześle | **F**: „eyes on the sheets” |
| V-53 blokada | T (blok 20 gotowy) | T (§3.6 na liście dozwolonych) |
| V-54 | n/d (START) | n/d (START; KONIEC czeka) |
| V-55–V-65 | V-55 F (jak V-38); V-57 T; V-62/V-63 n/d (pełna generacja, brak dowodu maski) | V-55 T; V-57 T; V-63 n/d |
| K-49 skala | T (×1,148) | T (×1,148) |
| K-52 paczka | **F**: brak promptu, parametrów, zapisu skali | **F** (to samo) |

## Status dawnych zarzutów

**UJ8-21 (FC_P02):**
1. Marek na krześle od strony przejścia, tylne krzesło puste (B-240): **NIEUSUNIĘTY.** Kompozycja jest prawie taka sama jak w P02. Sprawdziłem, czy P02 nie jest wycinkiem nowego pliku natywnego: najlepsze dopasowanie to pełny kadr przy średniej różnicy 6,4, więc to inny render tej samej kompozycji.
2. Eksport z wycinka 960×540 ×2 (B-241): **USUNIĘTY.** Eksport to pełny plik natywny ×1,148 i plik natywny jest w paczce.
3. Usta ≈31 px: **CZĘŚCIOWO.** Teraz ≈38 px, nadal poniżej ok. 40 px, a dalszy kącik leży na konturze.

**UJ8-23 (§3.6, K-008):**
- E1, kadr za szeroki (B-227): **USUNIĘTY** (≈1,75× UJ8-20 v2).
- E2, usta ≈18 px: **USUNIĘTY** (≈33 px ≥ 29).
- V-01, rozmiar: **USUNIĘTY.**
- Punkty TRUE do zachowania: kartki, ręce, łyżka, krzesło, przejście i krzesełko zostały zachowane. **Wyjątek:** „eyes on the sheets” to regresja (V-20).
- Nowy zarzut: pseudoznaki na tabliczce lodówki (V-44).

## Minimalny FIX

**UJ8-21:** potrzebna pełna regeneracja, bo zmiana krzesła zmienia geometrię ściany. Tekst do generatora:

```text
FIX for E01_SC07_UJ8-21_start_v2.png: change ONLY the following, keep face, clothes, light, props on the table and style identical:
1. Marek sits on the BACK chair of the round table, between the table and the dresser, the dresser directly behind him; the doorway-side chair on the LEFT of the table stays EMPTY.
2. Keep the back wall proportions of the attached UJ8-20/UJ8-23 frames: from left the refrigerator, the round wall hanging with the child's high chair below and to the RIGHT of it, the picture, the light switch, then the doorway; the wall between refrigerator and doorway narrower than the doorway opening plus its frame.
3. Three-quarter view with the whole mouth clearly visible and at least about 40 px wide at 1920x1080; mouth closed; eyes down on the THREE sheets in his LEFT hand.
Do NOT: seat Marek on the left chair, crop or upscale, add text.
Input images: M10_mirrored.png, DABROWSKI_P2_41_glowny/_3_4_lewo, E01_SC07_UJ8-20_start_v2.png (anchors), E01_SC07_UJ8-23_start_v2.png (chair and Marek position).
```

**UJ8-23:** lokalna edycja oczu Marka i tabliczki lodówki, bez zmiany pozostałych pikseli. Tekst do generatora:

```text
FIX for E01_SC07_UJ8-23_start_v2.png (native 1672x941): change ONLY
1. Marek's irises: they move toward frame-RIGHT and down so the gaze line ends on the three sheets in his LEFT hand; head, lids, mouth (closed, ~33 px) unchanged.
2. The small plate on the refrigerator door: plain blank metal plate with no marks.
Mask only the two eye areas and the plate; 0 changed pixels outside; then one Lanczos export to 1920x1080.
```

W obu przypadkach paczka ma zawierać prompt z negatywem, parametry, zapis skali i filtra oraz maski (K-52).

## Po lekturze raportów wykonawcy

Werdykty zapisałem przed lekturą raportów. Po lekturze werdykty się nie zmieniają.

- **UJ8-21**:
  - `_v2.md` podaje transformację: pełny kadr, Lanczos ×1,148. To zgadza się z moim odtworzeniem.
  - `_produkcja.md` każe trzymać się kompozycji „IMAGE 1”, czyli klatki P02. Wykonawca świadomie przeniósł więc złe miejsce Marka; to wyjaśnia, skąd B-240.
  - Brak parametrów generatora i SHA wejść, więc K-52 nadal = F i obowiązuje WAIT procesowy.
  - PASS wykonawcy pomija sprawdzenie kotwicy z karty P2 §3.
- **UJ8-23**:
  - Rekord `_produkcja.md` zawiera wejścia z SHA, ustawienia (ImageGen, bez seeda), prompt i negatyw. `_v2.md` zawiera skalę. To pełna regeneracja, więc maski nie dotyczą.
  - K-52 zmieniam więc na **T**. WAIT procesowy przestaje obowiązywać, a werdykt to **BLOCK** wyłącznie z powodów obrazowych.
  - Wykonawca podaje usta ≈32 px, co zgadza się z moim pomiarem ≈33 px.
  - Wykonawca nie sprawdził kierunku spojrzenia ani tabliczki lodówki.
