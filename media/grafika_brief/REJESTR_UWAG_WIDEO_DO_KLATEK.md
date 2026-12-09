# ZERO E01 — uwagi Wideo do klatek scen 7 i 8

To wspólny rejestr zespołów Wideo i Grafiki. Nie zastępuje briefu, kanonu ani kontroli AutoBot. Dopisuj nowe uwagi osobnym commitem w tym pliku. Zawsze najpierw pobierz najnowszą wersję; nie nadpisuj dopisków drugiej strony.

## Jak przekazać uwagę

1. **Wideo** dodaje jedną pozycję na jeden problem. Podaje ID ujęcia i START/END, dokładną wersję klatki (ścieżka i commit Git, opcjonalnie SHA-256), wersję klipu i czas problemu. Opisuje, co widać, co klatka powinna pokazywać, i jak sprawdzić poprawkę. Jeśli dotyczy ciągłości, dodaje sąsiednie ujęcie oraz zgodny materiał referencyjny. Gdy nie wiadomo, czy przyczyną jest obraz, animacja lub prompt, oznacza „do diagnozy”.
2. **Grafika** potwierdza odbiór w tej samej pozycji: wykonawca, następny krok i stan. Zmienia tylko to, co jest konieczne. Nie podmienia uzgodnionego pliku bez śladu; podaje ścieżkę nowej wersji, commit i wynik oceny.
3. **Ewaluator / Final Control** sprawdzają dokładnie te same bajty zgodnie z checklistą AutoBot. Wideo potwierdza poprawkę po ponownym użyciu klatki w klipie. Jeśli błąd wróci, dopisz dowód do tego samego ID. Wpis nie jest zgodą na publikację ani zmianę kanonu lub zdjęcie blokady.

**Stany:** NOWA → PRZYJĘTA → W POPRAWIE → DO TESTU WIDEO → ZAMKNIĘTA. Przy braku materiału: BLOKADA, z przyczyną i następnym krokiem.

## Zgłoszenia

### WIDEO-E01-K2-001 — UJ8-04 START — DO DIAGNOZY

- **Klatka / klip:** brak wersji do przekazania; jest to problem referencji przed generowaniem, nie zgłoszenie z gotowego klipu.
- **Zbadane źródła:** [karty ujęć sceny 7, topologia](../../docs/produkcja/wideo/KARTY_UJEC_P2.md#L95-L119), [kierunek K2](../../docs/produkcja/wideo/KARTY_UJEC_P2.md#L460-L467) i [M09 główny](../referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg). Karty opisują układ i kierunek NW→SE. M09 potwierdza tablicę, blat, wnęki okienne i parapet, ale nie pokazuje południowej ściany z drzwiami.
- **Czego brakuje:** pomiaru lub wiarygodnego rzutu/kadru kotwiczącego położenie drzwi względem obu okien i kamery K2. Nie używać odrzuconych alternatywnych zdjęć M09 jako wzorca geometrii.
- **Warunek zaliczenia:** szeroki pusty K2 zachowuje jedną tablicę po lewej, dwoje wschodnich okien i jedne zamknięte południowe drzwi, z uzgodnionym położeniem. Oznaczyć na rzucie, które relacje są kanonem, a które estymacją.
- **Priorytet / następny krok:** blokuje wykonanie; Wideo i Grafika ustalają brakującą geometrię na podstawie materiału lub uzgodnionego rzutu. Potem niezależna ocena szerokiej bazy. Nie ma nowego PNG ani kolejnej ocenionej próby.

- **Minimalny materiał do diagnozy (po niezależnej kontroli źródeł):** jeden uzgodniony szkic B1 z góry z osią kamery NW→SE i względnym położeniem ościeża względem narożnika południowo-wschodniego (wystarczy wielokrotność szerokości drzwi), albo autentyczna klatka tej samej sali pokazująca razem narożnik S/E, drzwi i znany wschodni filar okienny. M09 potwierdza w pikselach tablicę N, blat W i dwie wnęki E, lecz nie wygląd ściany S. Dokładne proporcje południa i wygląd ościeża pozostają niewiadomą. To podstawa ewentualnego późniejszego pustego K2, nie zatwierdzona geometria klatki.

### Szablon (skopiuj pod spodem)

- **ID:** WIDEO-E01-… | **Ujęcie:** … | **START/END:** …
- **Klatka:** ścieżka w Git i commit …
- **Klip i czas:** wersja/ścieżka …, od … do …
- **Co widać i jaki jest wpływ:** …
- **Oczekiwany efekt i warunek zaliczenia:** …
- **Sąsiednie ujęcie / dowód / referencja:** …
- **Priorytet:** blokuje montaż / ważne / kosmetyka
- **Stan, wykonawca, następny krok:** NOWA …
- **Wynik Grafiki / oceny / testu Wideo:** …

Nie wpisuj poufnych adresów ani tokenów, nie dołączaj niezatwierdzonych klipów ani klatek.

### WIDEO-E01-K-001 — UJ8-01 START — NOWA

- **ID:** WIDEO-E01-K-001 | **Ujęcie:** UJ8-01 (blok 1, K3 insert tablicy) | **START/END:** START
- **Klatka:** `media/grafika_wyniki/E01_sc7_sc8/E01_SC07_UJ8-01_start.png`, commit `b902682`, SHA-256 `25cb2ef54f00cb9ca14975fb80560256c95539ba7bc1fc34fff704256fa200f4`
- **Klip i czas:** brak klipu (ocena klatki przed wideo, Evaluator Claude r1)
- **Co widać i jaki jest wpływ:** (1) V-07/V-41: ściana chłodnoszara i równo oświetlona (średnie RGB ok. 121–142/118–129/123–129), a M09 ma ciepły beż (ok. 140/109/69). Ciepłe światło lampki jest tylko w wąskim pasie przy lewej krawędzi, więc w montażu z ciepłymi K1/K2 będzie skok światła; UJ8-19 ma ten sam kadr. (2) V-03/V-04: ślady maski poprzedniej szarej ramy, czyli szare prostokąty pod obiema kredami na drewnianej półce (x≈867–948 i 978–1048, y≈955–962) oraz cienka szara obwódka ramy (lewa i górna krawędź). (3) Dwa metalowe uchwyty nad ramą (x≈355 i 1565, y≈65), których nie ma w M09.
- **Oczekiwany efekt i warunek zaliczenia:** ciepła beżowo-oliwkowa ściana jak w M09, światło tylko od lampki z lewej, półka w całości drewniana, bez szarych resztek i uchwytów. Tablica, schemat (stan A) i kredy bez zmian. Ponowna pełna ocena V-01…V-54.
- **Sąsiednie ujęcie / dowód / referencja:** M09 główny; UJ8-02 (K1), UJ8-19 (ten sam kadr, stan B). Dowody w `docs/produkcja/grafika/OCENA_KLATEK_sc7_sc8_r1.md` §1.
- **Priorytet:** blokuje montaż
- **Stan, wykonawca, następny krok:** NOWA. Grafika (Operator/Obrona) poprawia tylko wskazane elementy, potem niezależna ocena r2.
- **Wynik Grafiki / oceny / testu Wideo:** ocena r1 = BLOCK (FAIL)

### WIDEO-E01-K-002 — UJ9-02 START — NOWA

- **ID:** WIDEO-E01-K-002 | **Ujęcie:** UJ9-02 (blok 31, plan średni dyżurnej) | **START/END:** START
- **Klatka:** `media/grafika_wyniki/E01_sc7_sc8/E01_SC08_UJ9-02_start.png`, commit `b902682`, SHA-256 `5a61d3e6842d832aef4d7532bd9eff33b779b1fe9c36cd7cbdcf623650e635e8`
- **Klip i czas:** brak klipu (ocena klatki przed wideo, Evaluator Claude r1)
- **Co widać i jaki jest wpływ:** (1) V-51: w kadrze nie ma pustego krzesła dyżurnej ani jej biurka, choć blok i karta wymagają „stoi obok pustego krzesła, przy swoim biurku”. Autor sam zmienił kadr, bez decyzji właściciela. (2) V-42: w tle co najmniej 2 puste oparcia krzeseł bez operatora (x≈290–440 i x≈730–915, y≈740–800); karta pozwala na wolne krzesło tylko u samej dyżurnej. Uwaga: postać wygląda na wklejoną, z płaskim przednim światłem, bez słońca padającego na tło.
- **Oczekiwany efekt i warunek zaliczenia:** obok dyżurnej, w lewo w kadrze, jej puste czarne krzesło obrotowe i krawędź jej biurka. Wszystkie inne krzesła w kadrze zajęte przez pracujących operatorów albo poza kadrem. Twarz, kucyk, koszula, zamknięte usta i ściana z oknem (2 szyby, 1 szpros, bez szklanych drzwi) bez zmian.
- **Sąsiednie ujęcie / dowód / referencja:** `M02_PSE_SALA_PL_widok_S_v5.jpg`, `DYZURNA_30_3_4_lewo.jpg`; UJ9-03. Dowody w `OCENA_KLATEK_sc7_sc8_r1.md` §2.
- **Priorytet:** blokuje montaż
- **Stan, wykonawca, następny krok:** NOWA. Grafika (Obrona): ACCEPT/REJECT per punkt; jeśli ciaśniejszy kadr ma zostać, potrzebna jawna zgoda właściciela. Potem niezależna ocena r2.
- **ROZSTRZYGNIĘCIE ORKIESTRATORA (2026-12-09, ECHO-219):** kadr wg karty i briefu (widoczne puste krzesło i biurko Dyżurnej); ciaśniejszy kadr odrzucony. Puste krzesła w tle usunąć.
- **Wynik Grafiki / oceny / testu Wideo:** ocena r1 = BLOCK (FAIL)

### WIDEO-E01-K-003 — UJ9-03 START — NOWA

- **ID:** WIDEO-E01-K-003 | **Ujęcie:** UJ9-03 (blok 32, TRYB KLATEK) | **START/END:** START (blokuje też END)
- **Klatka:** `media/grafika_wyniki/E01_sc7_sc8/E01_SC08_UJ9-03_start.png`, commit `b902682`, SHA-256 `8b9ce657f6193f30a99412d041994809d1883a279e216e90fc6489f83a176569`
- **Klip i czas:** brak klipu (ocena klatki przed wideo, Evaluator Claude r1)
- **Co widać i jaki jest wpływ:** (1) V-49/V-51: kadr jest 1:1 z `UJ7-02_start_v6`, a karta wymaga „szerzej, z kawałkiem wolnego przejścia przy oknach z prawej”. Przy prawej krawędzi (x 1450–1920) stoi rząd biurek z dwoma siedzącymi operatorami, a okna są w głębi. Klatka END i klip poprowadziłyby Martę przez zajęte stanowiska. (2) V-15: operator w tle (x≈870–1000, y≈380–640) w jasnoniebieskiej koszuli z kołnierzykiem, z krótkimi brązowymi włosami, wygląda jak Tomek. (3) V-52 / D6: w lewym górnym rogu widać ścianę czołową; za panelem głośnika (x≈195–255) jest pusta ściana (x≈255–330), czyli miejsce telefonu ściennego z promptu bloku 32, bez telefonu. Karta każe Marcie iść do telefonu „w PRAWO kadru”, a w tej geometrii telefon jest po lewej, w głębi.
- **Oczekiwany efekt i warunek zaliczenia:** po decyzji właściciela (A: nowy szerszy kadr, w którym droga do telefonu prowadzi w prawo; B: zostaje kadr UJ7-02, a karta i END zmieniają kierunek wyjścia; C: czekać na D6) kadr z wolnym pasem podłogi przy prawej krawędzi, bez operatora podobnego do Tomka, telefon ścienny zgodny z D6 albo ta część ściany poza kadrem. Marta, rekwizyty, długopis w PRAWEJ ręce i zamknięte usta bez zmian.
- **Sąsiednie ujęcie / dowód / referencja:** `UJ7-02_start_v6.jpg`, `S6-stanowisko_ref_v6.jpg`, karta UJ9-03 i ciągłość (`KARTY_UJEC_scena6.md`); UJ9-03 END, UJ9-14. Dowody w `OCENA_KLATEK_sc7_sc8_r1.md` §3.
- **Priorytet:** blokuje montaż
- **Stan, wykonawca, następny krok:** NOWA. Najpierw decyzja właściciela (D6 i kierunek wyjścia), potem Grafika. Autor deklaruje przebieg 4 z 5 (ECHO-215); do potwierdzenia, czy przebiegi zewnętrzne wliczają się do limitu.
- **Wynik Grafiki / oceny / testu Wideo:** ocena r1 = BLOCK (FAIL) + DECISION_REQUIRED
- **ROZSTRZYGNIĘCIE ORKIESTRATORA (2026-12-09, ECHO-219):** decyzja właściciela nie jest potrzebna — obowiązuje karta i brief bez zmian (wariant A): nowy, szerszy kadr z wolnym pasem podłogi przy oknach po PRAWEJ, bez zajętych biurek przy prawej krawędzi; telefon ścienny zgodnie z briefem (ściana czołowa, na prawo od panelu głośnika) albo ta część ściany poza kadrem; poprawić sobowtóra Tomka. Wpis w .md klatki o „przyjęciu v4” był wstępny i nie zastępuje tej kontroli. Licznik przebiegów: liczy się od tej oceny (ocena Claude r1 = przebieg 1 z 5 kontroli wewnętrznej); przebiegi czatu przed oceną to kontrola wstępna.
