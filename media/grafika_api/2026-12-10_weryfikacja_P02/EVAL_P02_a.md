# EVAL P02 — węzeł a (Evaluator, runda 1)

Temat GRAF-API-002-weryfikacja-P02-a. Baza de4b822 (kopia tylko do odczytu). Werdykt wydałem na podstawie obrazu i własnych kadrów (PIL, `scratchpad/eval_a/`), zanim przeczytałem raporty `.md` wykonawcy. Po lekturze żadnego werdyktu nie zmieniłem. Wzorce postaci: `VERA_P2_35_glowny`, `DABROWSKI_P2_41_glowny`. Wzorzec miejsca: `M09_..._glowny`. Strony podaję w układzie kadru.

| Klatka (blok) | px | SHA-256 (8) | Werdykt |
|---|---|---|---|
| UJ8-02 (B2, K1) | 1920×1080 | e7635573 | **BLOCK** |
| UJ8-03 (B3, K1) | 1920×1080 | 75f84bfe | **BLOCK** |
| UJ8-05-06 (B5, K1) | 1920×1080 | 4c3402e6 | **WAIT** |
| UJ8-08 (B7, K2) | 1920×1080 | 69163118 | **BLOCK** |

Każdą klatkę sprawdziłem względem zakresów (a) §1 K-01…K-22, (b) GEOGRAFIA G-01…G-16, (c) §5a K-23…K-46 razem z ECHO-215 i uzupełnieniem 2026-12-09, (d) „10 najczęstszych błędów”, (e) bloku briefu i §2.4, (f) karty ujęcia.

**Punkty n/d we wszystkich czterech klatkach (wspólny powód):**
- K-02: jeden widok postaci.
- K-10, G-07, G-12: nikt nie otwiera drzwi ani nie wchodzi.
- K-12, K-28, K-29: brak ekranów.
- K-23, K-24, K-40, K-41, K-42: dotyczą sali PSE.
- K-38: dotyczy kuchni D3.
- G-16: brak statystów.
- Audio i montaż z listy 10 błędów (pkt 7–8).
- K-16 i K-18: ocena na poziomie sekwencji i procesu. Rozstrzyga FC.
- K-19, K-33, K-34, K-46: dotyczą promptu i rejestru wywołań. Nie mam ich w artefakcie, więc mają status WAIT procesowy. Ten status nie wpływa na werdykt obrazu.
- ECHO-215 i K-31, K-44: w paczce są tylko eksporty, bez plików natywnych i masek. Lokalności nie odtwarzam (WAIT procesowy). Wizualnie (K-32, K-43) nie znalazłem szwów (kadry `02_table`, `02_ledge`, `05_floor` z autokontrastem).
- K-39: brak przyjętego poprzednika END, więc ciągłość ruchu ma status WAIT. Ciągłość stanu rekwizytów oceniam według tabeli ciągłości z karty.

**Wspólne TRUE we wszystkich czterech klatkach:**
- K-14: pełne 16:9, bez pasów.
- Styl anime, noc, ciepłe lampki, bez świetlówek.
- K-13 / §2.4: na tablicy brak liter i cyfr. Kartki i gniazdka nieczytelne. Na tablicy jest znak „✓”, czyli znak poprawki z karty, a nie litera.
- Nikt się nie kłania (KK-01).
- Drzwi zamknięte, klamka-dźwignia po prawej, zawiasy po lewej (G-02…G-06). Skrzydło ≈0,46 wysokości, czyli ≈0,95 m.
- Brak kokard. Brak dzieci.

---

## UJ8-02 — BLOCK

| Punkt | Wynik | Dowód |
|---|---|---|
| K-03: 2 osoby, każda raz | TRUE | pełna klatka |
| K-01 / wzorce | TRUE | `02_vface`, `02_mface`: Vera blond, szaroniebieskie oczy, granatowa bluzka; Marek: szarooliwkowa koszula z kieszenią, rękawy podwinięte |
| K-17: usta zamknięte | TRUE | `02_vface`, `02_mface` |
| K-05: dłonie | TRUE | `02_vhand`, `02_mhand`, `02_mbody` |
| K-27: kreda w PRAWYCH dłoniach | TRUE | Marek: ramię od bliższego barku przez pierś, lewa dłoń opuszczona (x≈1335, y≈575). Vera: dłoń z żółtą kredą po lewej stronie kadru (x≈580–625, y≈640) |
| Tablica w stanie A na starcie | TRUE | `02_board`: między środkowymi prostokątami tylko kreska, bez białej strzałki i bez ✓ |
| K-25: 1 biała i 1 żółta kreda, półka pusta | TRUE | `02_ledge` |
| 2 krzesła puste, 1 stos kartek | TRUE | — |
| **G-10 / K-21 / karta: „oboje ok. 0,5 m przed tablicą”** | **FALSE** | Vera stoi w x 540–700, stopy na y≈1000–1020. Krzesła (≈1,5 m od tablicy) stoją w x 750–1190 na tej samej głębokości, czyli **między Verą a tablicą**. Vera jest ≥2 m od tablicy. Karta: w 1,5–3,0 s Vera unosi prawą rękę i stawia żółty znak obok strzałki Marka, a z tego miejsca tego nie zrobi. „Krzesła za nimi” też nie jest spełnione |
| K-36 / K-37: geometria K1 | WAIT | Drzwi i blat leżą na jednej czołowej ścianie. W UJ8-03/05 blat ma kształt L i obejmuje narożnik. Zob. UJ8-05-06 |
| K-22: spojrzenia | TRUE | oboje patrzą w prawo, w stronę tablicy |

**Powód główny:** pozycja Very (G-10/K-21, karta UJ8-02). Waga: wysoka, bo akcji klipu nie da się wykonać.
**Minimalna poprawka:** przesunąć tylko Verę do ok. 0,5 m przed tablicą, na lewo od Marka, bliżej kamery, tak żeby krzesła zostały za nimi. Kreda w prawej dłoni, opuszczona. Reszta kadru bez zmian.

## UJ8-03 — BLOCK

| Punkt | Wynik | Dowód |
|---|---|---|
| K-03: 1 osoba | TRUE | — |
| K-01: tożsamość i strój | TRUE | `03_face` wobec `VERA_P2_35_glowny` |
| K-17: usta zamknięte, ≥40 px | TRUE | `03_face` |
| K-22: patrzy w prawo, w stronę tablicy i Marka | TRUE | — |
| K-27: żółta kreda w prawej dłoni, opuszczona | TRUE | `03_hand`: dłoń po lewej stronie kadru, postać zwrócona w prawo |
| K-05 | TRUE | `03_hand`, `03_rhand` (druga dłoń częściowo za nogawką, bez nadliczbowych palców) |
| Stan B tablicy | TRUE | `03_board`: biała strzałka x≈1535–1565, y≈367; żółty ✓ |
| G-08: tablica przy prawej krawędzi | TRUE | — |
| **K-25 / K-07 / §4.1: dokładnie 1 biała kreda, u Marka w prawej ręce do UJ8-05/06** | **FALSE** | `03_ledge`: biała kreda leży na półce, **x≈1518–1571, y≈782–816**. W UJ8-05-06 Marek trzyma białą kredę, więc to druga biała kreda albo błąd ciągłości |
| Plan „od pasa” | UWAGA | kadr sięga do połowy ud, plan nieco szerszy |
| K-36 / K-37 | WAIT | blat ma kształt L przy ścianie z drzwiami, jak w 05 |

**Powód główny:** nadliczbowa biała kreda (K-25, B-183). Waga: średnia.
**Minimalna poprawka:** usunąć tylko kredę z półki w obszarze x 1510–1580, y 775–820 i dokończyć tam drewno półki. Reszta bez zmian.

## UJ8-05-06 — WAIT

| Punkt | Wynik | Dowód |
|---|---|---|
| K-03: 2 osoby, każda raz, bez ramienia na pierwszym planie | TRUE | — |
| K-01: tożsamość | TRUE | `05_vface`, `05_mface` wobec wzorców |
| K-17: oboje usta zamknięte, ≈40 px | TRUE | — |
| K-27: kreda w prawych dłoniach | TRUE | `05_vhand` (żółta), `05_mhand` (biała, ramię od bliższego barku); lewa dłoń Marka opuszczona (`05_mlhand`) |
| K-22 / karta: patrzą na tablicę, nie na siebie | TRUE | — |
| Vera bliżej, Marek dalej, ramię w ramię | TRUE | — |
| Stan B tablicy, półka pusta | TRUE | `05_board`, `05_ledge` |
| 2 krzesła siedziskami do tablicy | TRUE | `05_floor`: brak duchów i szwu listwy (K-32) |
| 1 stos kartek | TRUE | `05_sock` |
| **K-36 / K-37 / G-08: rzut K1** | **WAIT** | Według karty K1 w tle jest blat ZACHODNI i ściana POŁUDNIOWA z drzwiami. Tu drzwi (x 30–310) i część blatu (x 985–1225, gniazdka) są w jednej czołowej płaszczyźnie. W K2 (UJ8-08) ściana z drzwiami jest prostopadła do ściany z blatem. W UJ8-02 blat jest prosty, bez narożnika L. Brak obrazu B1 i mapy z góry (G-01), więc z samego obrazu nie da się rozstrzygnąć, czy blat lub drzwi stoją na złej ścianie |

**Powód WAIT:** geometria K1 (K-37). Wszystkie pozostałe punkty TRUE. Do decyzji FC lub właściciela: rzut z góry K1 (drzwi na S, blat tylko na W). Jeśli rzut potwierdzi obecny układ, klatka może być CLEAR. Jeśli nie, poprawka obejmuje tylko tło: blat wyłącznie na ścianie przy tablicy.

## UJ8-08 — BLOCK

| Punkt | Wynik | Dowód |
|---|---|---|
| K-03: 2 osoby | TRUE | — |
| K-01: Marek zgodny ze wzorcem | TRUE | `08_mface` |
| K-01: Vera | TRUE / UWAGA | Twarz nieostra. Buty wyglądają na czółenka z niskim obcasem zamiast płaskich (`08_vchair`) |
| K-17: usta Marka zamknięte, ≈45 px | TRUE | Vera: usta zamknięte |
| K-22 / karta: Marek patrzy w lewo i w górę, brwi uniesione, nie patrzy na Verę | TRUE | — |
| K-05 | TRUE | `08_mhands`: dwie dłonie na kolanach, 5 palców |
| Kreda na półce, 1 biała i 1 żółta | TRUE | `08_ledge` |
| G-08 / K-28: K2 | TRUE | Tablica przy lewej krawędzi, 2 okna z nocą, drzwi na ścianie S po prawej, blat W z 1 stosem kartek na pierwszym planie po prawej (`08_paper`: kartki nieczytelne) |
| **G-09 / K-09 / §4.1 / prompt B7: krzesła ok. 0,5 m od siebie (UJ8-07: „barki prawie się stykają”)** | **FALSE** | Vera siedzi przy ścianie okien i tablicy (x 420–690). Wysokość głowy: Vera ≈125 px (y 350–475), Marek ≈250 px (y 220–470). Vera jest więc ≈2× dalej od kamery niż Marek, około 2 m od niego. Jej krzesło stoi ≈0,5 m od tablicy zamiast 1,5 m |
| **K-07: stan B tablicy** | **FALSE** | `08_boardc`: między środkowymi prostokątami (x≈245–260, y≈340–355) jest tylko kreska, brak białej strzałki i żółtego ✓, a po lewej jest żółta strzałka dwustronna. To stan A, jak na starcie UJ8-02 |
| K-45 | FALSE (niska waga) | Vera bliżej kamery jest rozmyta, a dalsze szprosy okien są ostre |

**Powód główny:** położenie krzesła i Very (G-09, B-022/B-044). Waga: wysoka, bo łamie ciągłość z UJ8-07 i UJ8-09.
**Minimalna poprawka:** przenieść tylko Verę z krzesłem bezpośrednio na lewo od krzesła Marka (≈0,5 m), tak samo daleko od tablicy (1,5 m), nieostro, patrzy na Marka. Na tablicy dorysować stan B: białą strzałkę i żółty ✓ między środkowymi prostokątami. Marek, okna, drzwi i blat bez zmian.

---

## Błędy znane z rejestru, które wracają
- B-183 / K-25 (UJ8-03: kreda).
- B-022, B-044, B-078 (UJ8-08: krzesło Very daleko od Marka; UJ8-02: Vera daleko od partnera i tablicy).
- B-044 / B-228 (geometria K1: drzwi i blat na jednej ścianie).

## NOWE BŁĘDY (spoza REJESTR_BLEDOW_E01)

**N1. Pozycja postaci wyklucza akcję z karty.**
- Gdzie: UJ8-02, Vera w x 540–700, ≥2 m od tablicy, za krzesłami.
- Przyczyna: prompt łączy „nearer to the camera, about 3 m” z „frame-LEFT”. W K1 to wypycha postać od ściany z tablicą.
- Reguła generowania: pisać „both within arm's reach of the board surface, between the board and the chairs; chairs behind them”. Nie podawać samej odległości od kamery.
- Reguła weryfikacji: na tej samej wysokości stóp porównać położenie postaci z krzesłami (kotwica 1,5 m). Postać, która ma pisać, musi być bliżej tablicy niż krzesła.

**N2. Rysunek na tablicy cofa się do wcześniejszego stanu.**
- Gdzie: UJ8-08, tablica w stanie A po zmianie na B w UJ8-02.
- Przyczyna: generator rysuje schemat od nowa, a prompt podaje stan B tylko słownie albo wcale (blok 7 nie wymienia stanu B).
- Reguła generowania: do każdego ujęcia od UJ8-03 dołączać wycinek przyjętego stanu B. W prompcie zapisać „white short arrow + small yellow check between the two central rectangles”.
- Reguła weryfikacji: wycinek tablicy ×4 w każdej klatce, porównany ze wzorcem stanu (strzałka i znak). Brak = FAIL K-07.

DEPLOY/PUSH: NIE WYKONANO.
