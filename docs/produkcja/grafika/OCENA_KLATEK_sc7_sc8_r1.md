# Ocena klatek sc. 7–8 — runda 1 (niezależny Evaluator Claude)

- **Temat:** WERYFIKACJA-KLATEK-sc7-8 (ECHO-215, ECHO-216, ECHO-217). Etap: INDEPENDENT (Claude). To nie jest Final Control.
- **Materiał:** commit właściciela `b902682`, katalog `media/grafika_wyniki/E01_sc7_sc8/`. Raporty `.md` autora przeczytane dopiero po werdykcie (krok 8).
- **Procedura:** `media/grafika_brief/INSTRUKCJA_WERYFIKACJI_ZDJEC.md` (V-01…V-54, kroki 1–9). Wzorce: brief `docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc7_sc8.md` (§3, §4, §6, bloki 1, 31, 32), karty `docs/produkcja/wideo/KARTY_UJEC_P2.md` (UJ8-01) i `docs/produkcja/wideo/KARTY_UJEC_scena6.md` (UJ9-02, UJ9-03; mimo nazwy pliku zawierają ujęcia UJ9 sceny 8), referencje M09 główny, M02 `widok_S_v5`, `DYZURNA_30_glowny` / `_3_4_lewo`, `MARTA_38_glowny` / `_3_4_prawo`, `S6-stanowisko_ref_v6`, `UJ7-02_start_v6`, ramki STYL sc05/sc06.
- **Dowody techniczne (własny kod, PIL + sha256):**

| Plik | Rozmiar | Tryb | Alfa | SHA-256 (= .md autora) |
|---|---|---|---|---|
| E01_SC07_UJ8-01_start.png | 1920×1080 | RGBA | cała 255 (brak przezroczystości) | `25cb2ef5…a200f4` — zgodne |
| E01_SC08_UJ9-02_start.png | 1920×1080 | RGB | — | `5a61d3e6…e635e8` — zgodne |
| E01_SC08_UJ9-03_start.png | 1920×1080 | RGB | — | `8b9ce657…a176569` — zgodne |

Wycinki 2–3× (twarze, usta, dłonie, rekwizyty, krawędzie, tablica, ekrany) i różnica pikseli UJ9-03 względem `UJ7-02_start_v6` (po skalowaniu 1708×960 → 1920×1080) wykonano poza repo, w scratchpadzie.

## Wynik zbiorczy

| Klatka | Blok | Werdykt r1 | Punkty FALSE |
|---|---|---|---|
| E01_SC07_UJ8-01_start.png | 1 | **BLOCK (FAIL)** | V-07, V-41, V-03/V-04 |
| E01_SC08_UJ9-02_start.png | 31 | **BLOCK (FAIL)** | V-51, V-42 (+ uwaga V-07) |
| E01_SC08_UJ9-03_start.png | 32 | **BLOCK (FAIL) + DECISION_REQUIRED** | V-49/V-51, V-15, V-52 (D6) |

CLEAR: 0. Żadna klatka nie przechodzi do Final Control ani do wideo.

---

## 1. E01_SC07_UJ8-01_start.png — blok 1, K3, insert tablicy, START

**TRUE:** V-01, V-02, V-05, V-08 (brak urządzeń), V-09 (0 osób, 0 dłoni, 0 cieni), V-23 (1 tablica, 1 biała i 1 żółta kreda na półce), V-25 (stan A: między dwoma środkowymi prostokątami brak białej strzałki i żółtego znaku), V-44 (wycinki 3×: tylko prostokąty, strzałki, okrąg i kreski zakończeń, bez liter i cyfr), V-46/V-47 N/A, V-53.
**N/A:** V-11…V-22 (brak postaci), V-29…V-34 i V-35 (drzwi i okna poza kadrem insertu).

**FALSE:**
- **F1 V-07 (C):** brief wymaga laboratorium wieczorem, oświetlonego tylko ciepłymi lampkami, w spłowiałej ciepło-neutralnej palecie. W kadrze cała ściana jest chłodnoszara i równo oświetlona. Średni kolor RGB ściany: dół (100–600, 1000–1075) = 142/129/124, prawa krawędź = 124/123/129, góra = 121/118/123. Ciepła poświata jest tylko w wąskim pasie przy lewej krawędzi (x < 120). W M09 głównym ta sama ściana ma średnio 140/109/69 i 101/78/49. Insert zostanie wmontowany między ciepłe ujęcia K1/K2 (UJ8-02…), więc będzie widoczny skok światła. UJ8-19 ma ten sam kadr, więc błąd przejdzie też do niego.
- **F2 V-41 (C):** tło nie przypomina M09. Zamiast beżowo-oliwkowej, malowanej faktury ściany jest gładki, chłodny gradient. Nad ramą tablicy widać dwa metalowe uchwyty (x≈355 i x≈1565, y≈65), których M09 nie ma.
- **F3 V-03 / V-04 (C):** zostały ślady po masce poprzedniej wersji z szarą ramą (autor deklaruje maskę ramy i półki z wyłączeniem obszaru kred). Pod obiema kredami na brązowej drewnianej półce leżą szare prostokątne paski: x≈867–948 i x≈978–1048, y≈955–962, wycinek 3× `a_ledge`. Dookoła drewnianej ramy biegnie cienka szara obwódka, widoczna na lewej i górnej krawędzi (x≈75–80, y≈80–85, wycinek 2× `a_tl`).
- **Uwaga ciągłości (nie bloker):** schemat różni się od schematu na tablicy w M09, a B1 nie ma w repo, więc nie da się sprawdzić deklaracji autora „baza B1”. Klatki K1/K2/K4 muszą potem powtórzyć ten sam schemat (FC-05).

**FIX (dla generatora):** zmień TYLKO tło, światło i półkę, a tablicę, schemat, kredy i kadr zostaw identyczne. 1) Ściana ma mieć ciepły beżowo-oliwkowy, malowany kolor jak w M09 głównym. Światło ma pochodzić tylko od ciepłej lampki z lewej strony kadru, z wyraźnym spadkiem jasności ku prawej. Bez równego, chłodnego oświetlenia. 2) Usuń dwa metalowe uchwyty nad ramą. 3) Półka ma być w całości drewniana, bez szarych pasków pod kredami i bez szarej obwódki wokół ramy. Wejście: ta wersja + M09 główny.

## 2. E01_SC08_UJ9-02_start.png — blok 31, plan średni dyżurnej, START

**TRUE:** V-01, V-09 (1 osoba na pierwszym planie i 7 siedzących w tle, nikt nie stoi), V-11 (twarz zgodna z `DYZURNA_30_glowny`), V-12 (ok. 30 lat), V-13 (ciemnobrązowy wysoki kucyk), V-14 (biała koszula z kołnierzykiem, ciemne spodnie z wysokim stanem; biel chłodniejsza niż „cream”, ale tak samo jak na referencji), V-17 (wycinek 3×: wargi złączone), V-20 (patrzy w lewo kadru), V-35 (wewnętrzne okno: 2 szyby, 1 szpros, zgodnie z `widok_S_v5`), V-29/V-32 (brak szklanych drzwi), V-43 N/A (brak telebimu), V-44 (ekrany nieczytelne), V-46 (brak ukłonu), V-53 (blok nie zależy od D6).
**FALSE:**
- **F1 V-51 (C):** blok i karta wymagają „stoi obok pustego krzesła, przy swoim biurku”. W kadrze nie ma ani krzesła dyżurnej, ani jej biurka; po prawej (x 1540–1900) widać tylko postać na tle sali. Autor sam zmienił kadr („wybrany ciaśniejszy kadr”). To decyzja inscenizacyjna, której nie podjął właściciel (AutoBot: Operator nie wybiera wariantu).
- **F2 V-42 (C):** w pasie y≈740–800, między siedzącymi, stoją co najmniej 2 oparcia krzeseł bez siedzącego operatora: x≈290–440 (na lewo od łysego operatora) i x≈730–915 (na lewo od operatora w białej koszuli). Wycinek 1,5× `b_chairs`. Karta pozwala na wolne krzesło tylko u samej dyżurnej (oraz biurko obok Marty).
- **Uwaga V-07/V-06 (nie bloker osobno):** postać jest wyraźnie wklejona. Ma ostrą kreskę i płaskie, przednie światło, a na tle słońce pada z lewej i obraz ma artefakty skalowania. Przy poprawce warto ujednolicić światło.
- **N/A:** V-16 i V-22: dłonie są poza kadrem, co przy planie od pasa i rękach wzdłuż ciała jest spójne. Karta przewiduje od 1,0 s uniesienie PRAWEJ dłoni na wysokość ramienia; nad prawą ręką kadr ma miejsce.

**FIX:** zmień TYLKO dolny prawy fragment kadru i puste krzesła, a postać, twarz, kucyk, koszulę i ścianę z oknem zostaw identyczne. 1) Obok dyżurnej, w lewo od niej w kadrze, dodaj JEDNO jej czarne krzesło obrotowe (puste) i krawędź jej biurka w ostatnim rzędzie. Ręce mają nadal wisieć wzdłuż ciała. 2) Na krzesłach x≈290–440 i x≈730–915 posadź pracujących operatorów albo usuń te krzesła. Żaden z nich nie może przypominać Marty, Tomka ani dyżurnej. 3) Dodaj miękkie ciepłe światło od okien również na postaci. Wejście: ta wersja + `widok_S_v5` + `DYZURNA_30_3_4_lewo`.

## 3. E01_SC08_UJ9-03_start.png — blok 32, TRYB KLATEK, START

**TRUE:** V-01, V-09 (1 osoba na pierwszym planie), V-11/V-12/V-13/V-14 (twarz zgodna z `MARTA_38_glowny`; niski luźny kok, grafitowa kurtka ze stójką, ciemna koszulka), V-16 (2 dłonie, palce bez anomalii), V-17 (usta zamknięte), V-20/V-21 (prawa połowa kadru, patrzy w lewo), V-22 (długopis w dalszej ręce, czyli PRAWEJ, bo Marta jest zwrócona w lewo kadru), V-23 (2 monitory, 1 klawiatura bez znaków, 1 mysz, 1 czarny telefon biurkowy przy dalszym, czyli prawym monitorze, słuchawki z mikrofonem na blacie, 1 czarny smartfon; beżowego telefonu prywatnego brak), V-25 (krzesło wsunięte), V-43 (1 zielona mapa Polski; świecące węzły jak w kanonie S6), V-44, V-46.
**V-04:** różnica pikseli z `UJ7-02_start_v6` obejmuje tylko słuchawki zdjęte z głowy i odłożone na blat, długopis, usunięty beżowy telefon i włosy. Reszta to krawędzie po skalowaniu. Kadr = 1:1 UJ7-02.
**FALSE:**
- **F1 V-49 / V-51 (C):** karta wymaga kadru „jak UJ7-02, ale szerzej: widać biurko, krzesło i kawałek wolnego przejścia przy oknach z prawej”, a prompt mówi „at the right of the frame a piece of the free aisle along the windows”. Kadr jest identyczny z UJ7-02, nie szerszy. Przy prawej krawędzi (x 1450–1920) stoi kolejny rząd biurek z dwoma siedzącymi operatorami, a okna są w głębi, nie z prawej. Klatka END (Marta idzie wolnym przejściem i wychodzi prawą krawędzią) poprowadzi ją więc przez zajęte stanowiska (V-39, B-016). Ta klatka blokuje całą parę START/END.
- **F2 V-15 (C):** operator w tle (x≈870–1000, y≈380–640) ma jasnoniebieską koszulę z kołnierzykiem i krótkie brązowe włosy, czyli wygląda jak Tomek (wycinek 2× `c_mid`). Przeszło to z kanonu UJ7-02, ale w scenie 8 Tomek występuje, więc powstaje ryzyko „drugiego Tomka” (B-182, FC-04).
- **F3 V-52 → DECISION_REQUIRED (D6):** w tym kadrze ściana czołowa jest w lewym górnym rogu. Widać telebim, a po jego prawej panel głośnika (x≈195–255, y≈140–240), za którym jest pusta, nasłoneczniona ściana (x≈255–330) aż do okien. Według promptu bloku 32 i karty sc. 8 właśnie tam wisi telefon ścienny (D6), a w klatce go nie ma. Karta każe też Marcie iść „do telefonu w PRAWO kadru”, a w tej geometrii telefon jest po LEWEJ, w głębi. Do rozstrzygnięcia przez właściciela: A) nowy, szerszy kadr z przeciwnej strony, w którym droga do telefonu prowadzi w prawo; B) zostaje kadr UJ7-02, a w END i w karcie Marta wychodzi w lewo/w głąb (zmiana karty); C) czekać na D6.
- **Kolizja ze statusem właściciela (po pull):** commit `f43b131` (konto właściciela, 2026-12-09 19:03) dopisał w `.md` autora: „Maciej przyjął wersję v4 klatki START 8 grudnia 2026 r.” Ocena r1 powstała na tych samych bajtach PNG (SHA bez zmian). Evaluator nie unieważnia decyzji właściciela. Orkiestrator musi ustalić, czy przyjęcie obejmuje świadomie F1 (kadr bez przejścia) i F3 (brak telefonu / kierunek wyjścia). Jeśli tak, F1 i F3 stają się decyzją właściciela, a otwarty zostaje F2 (V-15). Uwaga z ECHO-217 (KOREKTA): relacje zewnętrznego czatu o akceptacji nie są decyzją, więc trzeba to potwierdzić bezpośrednio u właściciela.
- **Licznik:** autor deklaruje dla tej klatki przebieg 4 z 5. Jeśli wcześniejsze przebiegi zewnętrzne liczą się do limitu ECHO-215, zostaje jedna poprawka. Wymaga potwierdzenia Orkiestratora lub właściciela.

**FIX (po decyzji F3):** zmień TYLKO kadr i tło: kamera cofnięta i szersza, tak żeby przy prawej krawędzi był wolny pas podłogi przy oknach bez biurek i ludzi. Marta, biurko i rekwizyty mają zostać identyczne. Operatora w jasnoniebieskiej koszuli przebierz w szary albo beżowy sweter. Telefon ścienny dodaj zgodnie z rozstrzygnięciem D6, a do tego czasu nie pokazuj ściany czołowej na prawo od panelu głośnika.

---

## Rejestr WIDEO-E01-K2-001 (geometria drzwi K2)
Zgłoszenie dotyczy UJ8-04 (K2, południowa ściana z drzwiami). **Nie dotyczy żadnej z trzech klatek.** UJ8-01 to insert K3 bez drzwi i okien, a UJ9-02 i UJ9-03 to sala PSE. Schemat z UJ8-01 trzeba jednak przenieść do przyszłych baz K1/K2/K4 (FC-05).

## Otwarte decyzje
D4: kolory kredy nie są przypisane osobom, więc klatka niczego nie przesądza (OK). D10: brak ziarna (OK). D7: UJ9-02 korzysta z `widok_S_v5`, a UJ9-03 z kanonu sc. 6, więc klatki nie przesądzają planszy pełnej sali. D6: UJ9-03 pokazuje miejsce telefonu bez telefonu (F3). Q38: w repo nie ma takiego pytania, więc nie oceniano. D2: nie dotyczy.

## Wpisy w rejestrze
WIDEO-E01-K-001 (UJ8-01), WIDEO-E01-K-002 (UJ9-02), WIDEO-E01-K-003 (UJ9-03) w `media/grafika_brief/REJESTR_UWAG_WIDEO_DO_KLATEK.md`, stan NOWA.

## Krok 8 — czego nie wskazał autor
UJ8-01: szare resztki pod kredami, chłodna ściana, uchwyty. UJ9-02: puste krzesła w tle; brak krzesła i biurka dyżurnej autor uznał za zgodny wybór. UJ9-03: kadr nie jest szerszy, nie ma przejścia przy prawej krawędzi, jest operator podobny do Tomka i nie ma telefonu ściennego. Wszystkie trzy „INITIAL_QA_PASS” traktujemy jako deklaracje, nie dowody.
