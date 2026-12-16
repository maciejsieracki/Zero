# Brief grafiki E01 — scena 11 (dawna scena 7, T−7, sala wideokonferencji): klatki startowe do wklejenia w czat generujący obrazy

> **ZERO-DOC-12/R1** · S11 po akceptacji v8b. Kontroluj liczbę krzeseł, jednolity tył laptopa i dłoń na szybie. Lekarz mówi od szerokiego planu. Myśl Agi bez ruchu ust. W razie rozbieżności pierwszeństwo mają [decyzje montażowe](../../../docs/produkcja/ODCINKI_01_02_MONTAZ.md) i [testy Q01–Q15](../../../docs/produkcja/QA_ODCINKI_01_02.md). Starsze zatwierdzenia dotyczą ówczesnych wersji.


Plik dla zewnętrznego systemu generowania obrazów (czat GPT). Ten plik nic nie generuje i nic nie kosztuje. Czat pobiera wszystko sam z GitHuba według `media/grafika_brief/INSTRUKCJA_DLA_CZATU_sc11.md`; właściciel niczego nie przenosi. Od odblokowania połączenia z GPT klatki może generować także sesja Claude według tego samego briefu (ECHO-220).

- **Scena (numer w filmie):** scena 11 = dawna scena 7 (oznaczenia ujęć `UJ12-…`, karta `docs/produkcja/wideo/KARTY_UJEC_scena7.md`) — wg `docs/produkcja/NUMERACJA_SCEN_E01.md`. Scenę 12 i wstawkę T−5 opracowuje osobny brief.
- **Liczba ujęć w karcie: 12** (UJ12-01…13; UJ12-04/05 to jeden klip). **Liczba promptów klatek startowych w tym briefie: 12** (bloki 1–12, po jednym na ujęcie). Ujęcia w trybie klatek (start + koniec) według karty: tylko UJ12-10 — **1** prompt klatki końcowej (blok 9). Przed nimi **3** obrazy bazowe miejsc (BZ1–BZ3), których wymaga karta (sek. 5). Kadr kamerki lekarza (karta sek. 5 pkt 4) to blok 2; kadr bazowy zbliżenia Agi (sek. 5 pkt 6) to blok 3.
- **Stan źródeł:** karta z sekcją A0.3 (temat PRZYGOTOWANIE-sc11: geografia, ciągłość, liczby osób, rekwizyty, okna mowy zmierzone z plików, decyzje), analiza `docs/produkcja/wideo/ANALIZA_gotowosci_scena11.md`, scenariusz E01 SCENA 11, decyzje do ECHO-220. Każda klatka ma usta zamknięte (B-113, K-17), więc okna mowy nie zmieniają obrazów.
- **Zasada pierwszeństwa:** przy sprzeczności **brief wygrywa z kartą** (prompty briefu są uzgodnione z A0.3 karty, a A0.3 jest nadrzędna wobec reszty karty). Mapy z sek. 4 wygrywają z obrazami referencyjnymi.
- **Zasada dla decyzji (sek. 6):** każdy blok ma w nagłówku oznaczenie „ZALEŻNE OD …” z pełną listą decyzji, od których zależy treść jego promptu. Żadna decyzja tej sceny nie ma statusu BLOKADA ani „czekać”: bez decyzji czat generuje wariant domyślny opisany w bloku i oznacza plik `_DOMYSLNY` (np. `E01_SC11_UJ12-01_start_DOMYSLNY.png`); po decyzji zgodnej z domyślnym dopisek się usuwa, po innej blok generuje się ponownie.
- **Macierz blok × decyzja (policzona skryptem z treści promptów; ta sama w sek. 6, w karcie A0.3 pkt 9, w analizie sek. 7 i w instrukcji czatu krok 5):** BZ1: S11-D1, S11-D2 · BZ2: S11-D1 · BZ3: S11-D1 · 1: S11-D1, S11-D2 · 2: S11-D2 · 3: S11-D1 · 4: S11-D2 · 5: S11-D1, S11-D2 · 6: S11-D1 · 7: S11-D2, S11-D4 · 8: S11-D1 · 9 (start i koniec): S11-D1, S11-D3 · 10: S11-D1 · 11: S11-D1 · 12: S11-D1. S11-D5 i S11-D6 nie dotyczą żadnego obrazu. Żaden blok nie jest wolny od decyzji.
- **TERAZ można generować wszystkie bloki: BZ1–BZ3 i 1–12 (z końcem bloku 9) — każdy w wariancie domyślnym, plik z dopiskiem `_DOMYSLNY`.** Nie ma bloków z BLOKADĄ ani bloków „czekać”.

## 0. Instrukcja dla właściciela (jak tego użyć)

1. Najprościej: wklej czatowi GPT jedno zdanie „Pobierz i wykonaj instrukcję: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/INSTRUKCJA_DLA_CZATU_sc11.md”. Czat sam pobiera STYL, brief i referencje.
2. Kolejność generowania (zależności obrazów): **blok 2** (kamerka lekarza; potrzebny na ekranie w BZ1) → **BZ1** → **BZ2** → **BZ3** → **bloki 1, 3, 4, 5, 6, 7, 8, 9 (start, potem koniec), 10, 11, 12**. Jeden blok = jedna wiadomość = jeden obraz; po każdym obrazie „dalej”.
3. Po każdym obrazie czat sprawdza go wg `media/grafika_brief/INSTRUKCJA_WERYFIKACJI_ZDJEC.md` (procedura i lista A–J bez zmian; mapy, postacie i rekwizyty z sek. 3–4 tego briefu). Dobry — zapisz pod nazwą z bloku; zły — napisz, co poprawić (czat poprawia tylko to miejsce).
4. **Proporcje 16:9**, pełny kadr; obrazu z pasami, ramką albo w innych proporcjach nie przyjmuj (B-103, K-14).
5. Wyniki trafiają do `media/grafika_wyniki/E01_sc11/` (folder powstaje przy pierwszym wgraniu), uwagi Wideo do klatek — do `media/grafika_brief/REJESTR_UWAG_WIDEO_DO_KLATEK.md` (ECHO-216, ECHO-217).
6. **ECHO-219:** wynik czatu (także jego „PASS”) to tylko kontrola wstępna. Klatkę akceptuje albo odrzuca wewnętrzna weryfikacja Claude (Evaluator + Final Control). Limit 5 ocenionych przebiegów na klatkę (ECHO-215).

## 1. WKLEJ NAJPIERW (instrukcja bazowa dla czatu)

Dołącz (jako obrazy): `media/referencje/postacie/AGA_dzis34_glowny.jpg`, `media/referencje/postacie/LEKARZ_BERLIN_45_glowny.jpg`, `media/referencje/postacie/PAWEL_38_glowny.jpg`, `media/referencje/postacie/REZYDENTKA_28_glowny.jpg`, `media/referencje/miejsca/M13_SZPITAL_SALA_WIDEOKONFERENCJI_glowny.jpg`. **Nie dołączaj tu `widok_E`**: idzie tylko z blokiem BZ3, jako wzór materiałów i korytarza, nie geometrii (sek. 4.1, ocena r2 N3). Wcześniej, osobno: 12 klatek STYL (`media/grafika_brief/STYL/`) w dwóch wiadomościach po 6 z dopiskiem „style reference, wait”.

```text
First I attached the images from the STYL folder: they are frames from finished scenes of this series and they are the
style reference for every image you make, ONLY for the drawing style, light and colour (line art, shading, palette).
They are NOT a reference for faces, ages, places, open mouths or props: the people in them are other characters
(Vera at 24, Dabrowski at 30, Marta with a phone). Faces and ages come only from the character images I attach now.
You are helping me produce START FRAMES (single still images) for an animated mini-series. Each frame is the first
frame of a short video clip that a separate video generator will animate later, so every image must be a clean, calm,
consistent film frame.

PROJECT: anime mini-series, episode E01, scene 11: Warsaw, present day, evening, a hospital video-conference room.
Aga (34, a doctor) sits alone in the dark room during a video call: a doctor from Berlin (about 45) on the wall screen
and on her laptop, four other doctors as small tiles. Then she switches the call off, walks to the glass wall and looks
into the bright corridor, where her husband Pawel (38, surgeon, green scrubs) talks with a resident (28, mint scrubs).
The character images I attach now: Aga at 34, the Berlin doctor at about 45, Pawel at 38, the resident at 28.
The same folder holds Aga at 19 (AGA_P3_19_*) and archival doctor images without the white coat (*_v1_bez_fartucha):
never use those.

STYLE (always): modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime
background art like a feature-film anime, natural semi-realistic proportions, muted natural colours, hand-drawn look.
Keep exactly the faces, hair and clothes of the character images, and exactly the wall colour (dark navy blue) and the
dim light of the room images.

FORMAT (always): landscape 16:9 widescreen, target 1920x1080, full frame, no black bars, no borders, no speech bubbles.
If you cannot make 16:9, tell me instead of adding bars.

RULES (always):
1. No text anywhere: no letters, numbers, logos, flags, watermarks, captions, no video-call interface.
2. Exactly the number of people given for the whole frame, each person once; nobody close to the camera; no face or
   silhouette reflected in the glass; nobody on a screen tile looks like Aga or like Pawel.
3. Mouths closed (lips together) in every frame.
4. Five fingers on each hand, no extra hands or limbs; furniture, glass and doors are solid.
5. Nobody bows, not even a small head bow (the story takes place in Poland). Only the Berlin doctor looks into the lens.
6. Left and right are always FRAME-left / FRAME-right (the viewer's left and right).
7. Props: exactly the counts given (one laptop, two wall screens, one clock face with tick marks only).
8. Keep the framing given in the block: never crop tighter or wider than written; never copy the framing of another
   block unless the block says so (only block 7 does).
9. Draw each image fresh and clean: no leftovers of an earlier version, no grey strips or outlines, no invented wall
   fixtures, brackets or handles.
10. The room layout comes from the main room image (M13 glowny) and the block text. The east-view image
   (M13 widok_E) is not attached now: I attach it only with base block BZ3, only for materials and for the
   corridor behind the glass. Its table direction and its door are wrong for this room.

WORKFLOW: I send one numbered block at a time with the files to attach. Generate exactly ONE image per message. Under
the image write the file name from the block (all files of this scene end with _DOMYSLNY, for example
E01_SC11_UJ12-03_start_DOMYSLNY.png) and one line saying what, if anything, differs from the prompt. Then WAIT for my
word "dalej" (= next). If I ask for a fix, change only what I point out and keep everything else identical.
Reply now only with: "Ready. Waiting for block 2."
```

## 2. Styl, format, światło i zakazy (dla właściciela)

### 2.1 Styl
- **Anime / manga japońska**, jak cała produkcja (ECHO-073…075, ECHO-081); blok stylu z `docs/produkcja/referencje/R01_postacie_E01_anime_spec.md` sek. 2.
- **STYL = tylko styl:** 12 klatek `media/grafika_brief/STYL/` (sceny 5 i 6) to wzór kreski, światła i koloru — NIE twarzy, wieku, ust ani rekwizytów (ocena briefu sc. 7–8 r2 N1, N2).

### 2.2 Format
- **16:9, pełny kadr**, docelowo 1920×1080 (A02 sek. 1; B-103; K-14). Kamera w każdej klatce statyczna (karta sek. 4).

### 2.3 Światło i paleta (S11-D1, wariant domyślny A: chłodna)
| Ujęcia | Stan | Światło | Źródło |
|---|---|---|---|
| UJ12-01…09 (start UJ12-09) | rozmowa trwa | sala ciemnawa, ściany ciemnogranatowe; główne źródło: zimny niebieskawy blask ekranów i laptopa na twarzy Agi (od lewej kadru w ujęciach przez stół); za szybą jasny, chłodnobiały korytarz | karta sek. 1 „Barwa”; [BEAT] L17; A05 KL-04c; M13 |
| UJ12-10…13 | po rozłączeniu | ekrany i laptop ciemne, sala ciemniejsza, światło głównie z korytarza (z prawej kadru w UJ12-13) | karta sek. 1, sek. 3 |
| UJ12-02, -04/05, -08 | kamerka lekarza (Berlin) | światło monitora na twarzy, ciepła lampka w tle (S11-D2) | karta sek. 1 „Lekarz z Berlina” |

### 2.4 Zakazy i wymagania (w każdym prompcie)
- **Przeczenia tylko w negative prompt.** Część pozytywna opisuje wyłącznie to, co ma być widać (generatory słabo rozumieją negację — ocena sc10 r2 U1). Wspólny negative: tekst, litery, cyfry, logo, flaga, interfejs, pasy, ramki, fotorealizm, dodatkowe palce/dłonie/osoby, sobowtór, ukłon („bowing, head bow”), otwarte usta, resztki maski i szare paski, wymyślone uchwyty; w sali dodatkowo: patrzenie w kamerę, otwarte drzwi, ciepłe złote światło, szare albo białe ściany, twarz w odbiciu szyby.
- Liczba osób na **całym kadrze** („EXACTLY N people physically in the whole frame”), każda raz; ekrany liczone osobno (karta A0.3 pkt 3) (B-006…B-008, K-03; ocena sc7–8 r1 U3).
- Usta zamknięte na każdej klatce (B-113, K-17). Nikt się nie kłania (ECHO-190, B-193, KK-01). Strony w układzie kadru (K-27).
- Strój z obrazu referencyjnego (B-004, K-01). Rekwizyty liczone wprost (ECHO-182; K-25).
- Drzwi sali (jedyne, ściana W): ZAMKNIĘTE, klamka-dźwignia, wąskie pionowe okienko (karta sek. 1, A0.3 pkt 1; zasada jawnego stanu drzwi i klamki-dźwigni z ECHO-138/142).

### 2.5 Błędy z oceny klatek sc. 7–8 — nie powtarzać (`docs/produkcja/grafika/OCENA_KLATEK_sc7_sc8_r1.md`)
| Błąd w sc. 7–8 | Jak ten brief mu zapobiega |
|---|---|
| kolor i światło ściany niezgodne z referencją (UJ8-01 F1) | każdy prompt sali: „dark navy-blue walls keep exactly the colour and darkness of the attached room image”; negative: „grey walls, white walls, warm golden light” |
| resztki poprzedniej wersji (UJ8-01 F3) | instrukcja bazowa pkt 9; negative: „leftover outline, mask edge, grey strip” |
| wymyślone uchwyty (UJ8-01 F2) | „the room holds only the furniture listed here”; negative: „extra wall fixtures, extra brackets” |
| kadr ciaśniejszy niż w karcie (UJ9-02 F1, UJ9-03 F1) | pole „Plan / kamera” w każdym bloku i plan w prompcie; instrukcja bazowa pkt 8 |
| puste krzesła w tle (UJ9-02 F2) | tu puste krzesła SĄ zgodne z kartą (w sali jest tylko Aga); prompt mówi wprost „every chair is empty and pushed in” — weryfikator nie zgłasza ich jako błędu |
| sobowtór postaci (UJ9-03 F2) | kafelki: jasne lub siwe włosy, jasnoniebieskie/szare stroje; negative: „look-alike person, second Aga on a screen tile”; korytarz pusty poza blokami 9 i 10 |
| kadr skopiowany z innego ujęcia (UJ9-03 V-04) | bloki 3 / 6 / 8 i 1 / 5 różnią się planem i kątem zapisanym w prompcie; jedyna zamierzona kopia: blok 7 = blok 2 (karta UJ12-08) |

## 3. Karty postaci (stan w TEJ scenie)

| Postać | Wiek | Wygląd i strój (z referencji) | Rekwizyty | Stałe cechy kadru | Referencje (dołączać) | Ostrzeżenie — referencje innego wieku / wersji |
|---|---|---|---|---|---|---|
| **Aga** | 34 | ciemnobrązowy prosty bob do brody, grzywka na bok, brązowe oczy; długi biały fartuch rozpięty, koszulka przygaszony róż, granatowe spodnie, czarne płaskie buty; stetoskop z granatowymi przewodami; pusty identyfikator na smyczy | brak w rękach | przy stole patrzy w LEWO kadru (ekrany); przy szybie w PRAWO | `media/referencje/postacie/AGA_dzis34_glowny.jpg` (główne), `_3_4_lewo`, `_profil_lewo`, `_profil_prawo`, `_tyl`, `_sylwetka` | **NIE** `AGA_P3_19_*` (Aga 19 l., scena 10); nie klatki STYL |
| **Lekarz z Berlina** | ok. 45 | krótkie potargane brązowe włosy z siwizną na skroniach, prostokątne okulary w ciemnych oprawkach, zmęczona twarz; czarna koszula z kołnierzykiem, rozpięty biały fartuch | okulary | tylko obraz kamerki, en face, patrzy w obiektyw | `media/referencje/postacie/LEKARZ_BERLIN_45_glowny.jpg` (główne), `_3_4_lewo` | **NIE** `LEKARZ_BERLIN_45_*_v1_bez_fartucha` (archiwalne, bez fartucha) |
| **Paweł** | 38 | krótkie potargane ciemnobrązowe włosy, kilkudniowy zarost; szałwiowozielony strój chirurgiczny (V, krótki rękaw), spodnie ze sznurkiem, czarne buty — jak w scenie 4 | brak | za szybą z LEWEJ, patrzy w prawo | `media/referencje/postacie/PAWEL_38_glowny.jpg` (główne), `_3_4_prawo` | jedyna referencja w tym wieku; nie mylić z klatkami sceny 4 (dzień, inny kadr) |
| **Rezydentka** | 28 | ciemne włosy w niskim koku, kilka luźnych kosmyków; jasnomiętowy strój (jaśniejszy niż u Pawła) z kieszonką, białe buty | brak | za szybą z PRAWEJ, patrzy w lewo | `media/referencje/postacie/REZYDENTKA_28_glowny.jpg` (główne), `_3_4_lewo` | pierwsze pojawienie; to NIE pielęgniarka ze sceny 4 (jasnoniebieski strój) |
| **Lekarze na kafelkach (4)** | — | jasne lub siwe włosy, jasnoniebieskie lub szare stroje, nieostrzy, milczą (PROPOZYCJA z zakazu karty sek. 2: nikt nie wygląda jak Aga) | — | tylko na prawym ekranie ściennym | brak | nikt z ciemnym bobem w białym fartuchu ani w zielonym stroju |

## 4. Karty lokacji

### 4.1 Sala wideokonferencji M13 (wszystkie ujęcia poza kamerką lekarza)
- **Referencje:** `media/referencje/miejsca/M13_SZPITAL_SALA_WIDEOKONFERENCJI_glowny.jpg` (master geometrii: róg SW, na N), `M13_SZPITAL_SALA_WIDEOKONFERENCJI_widok_E.jpg` (**tylko materiały, szyba i światło korytarza** — dołączany wyłącznie w BZ3; pozostałe bloki biorą korytarz z wyniku BZ3). **Nie używać** `widok_N`, `widok_S`, `widok_W` — pokazują ten sam układ z innych miejsc, nie przeciwne strony (karta sek. 1).
- **Mapa (stała):** ściany ciemnogranatowe; N — 2 ekrany ścienne + zegar (tylko tarcza z kreskami) na prawo od nich; E — długa szyba na jasny korytarz, pod nią w narożniku NE niska szafka z doniczką i kartkami; W — JEDYNE drzwi (wąskie pionowe okienko, klamka-dźwignia), ZAMKNIĘTE; NW — szafka z drukarką; stół z segmentów wzdłuż N–S; obrotowe krzesła po obu bokach, puste i dosunięte (poza krzesłem Agi). Aga: 3. krzesło po stronie E licząc od ekranów, plecami do szyby ok. 1 m.
- **Uwagi do referencji:** na `glowny` drzwi są uchylone, a ekrany pokazują „niebo” — w BZ1 drzwi zamknięte, na ekranach rozmowa. **Geometria `widok_E` jest sprzeczna z `glowny` i z mapą** (ocena r1 U2): stół biegnie w nim w głąb kadru (W–E), a nie N–S; drzwi stoją na ścianie, na której wg `glowny` wiszą ekrany, na lewo od szyby (**S11-D3**, domyślnie: jedne drzwi w ścianie W, w widokach na wschód poza kadrem, na lewo od szyby gładka granatowa ściana). Dlatego geometrię widoków na wschód (bloki 3, 6, 8, 9, 10, 11, BZ3) opisuje mapa i prompt, nie `widok_E`; prompty nie każą „trzymać się” `widok_E`, a negative bloków BZ3, 3, 6, 8, 9, 10, 11 zawiera „door on the east wall, door next to the glass”. Bloki 3, 6, 8, 10, 11 pokazują tylko odcinek szyby za Agą albo samą taflę — drzwi z wariantu B S11-D3 (północny koniec ściany E) nie wchodzą w ich kadr, więc zależy od S11-D3 tylko blok 9.

### 4.2 Korytarz za szybą
- Ten z okna M13 (`widok_E`): kontuar pielęgniarski z monitorami (ekrany bez treści do odczytu), drzwi sal, jarzeniówki, chłodne białe światło. `M06_SZPITAL_KORYTARZ_ODDZIALU` NIE pasuje (dzień, okna z miastem) — nie używać. Pusty we wszystkich blokach poza 9 (2 małe postacie) i 10 (Paweł i rezydentka).

### 4.3 Gabinet lekarza (Berlin) — tylko tło kamerki
- **Brak referencji miejsca** (**S11-D2**). Wariant domyślny (karta sek. 1): ciemne, nieostre wnętrze wieczorem, gładka ściana, ciepła lampka biurkowa przy prawej krawędzi; bez flag, logo i napisów.

## 5. Bloki do wklejania

Każdy blok jest samodzielny: styl, format, światło, miejsce, pełny opis postaci i zasady. Kolejność generowania: sek. 0 pkt 2 (blok 2 jako pierwszy, bo BZ1 pokazuje go na ekranie). „wynik bloku …” = obraz zrobiony wcześniej przez czat, nie plik z repozytorium.

### Krok 0 — obrazy bazowe miejsc (karta sek. 5)

#### Blok BZ1 — sala, widok główny, rozmowa na ekranach (karta sek. 5 pkt 1; tło UJ12-01, -06) — **ZALEŻNE OD S11-D1, S11-D2 — wariant domyślny, plik `_DOMYSLNY`**

| Pole | Wartość |
|---|---|
| Czas klipu | — (obraz bazowy) |
| Plan / kamera | ogólny sali z rogu SW, wysokość oczu, na N (kamera statyczna) |
| Liczba osób na klatce startowej | 0 w sali (twarze tylko na ekranach) |
| Ciągłość | drzwi ZAMKNIĘTE; lewy ekran = lekarz (jak wynik bloku 2), prawy = 4 kafelki; laptop otwarty, świeci, przed 3. krzesłem wschodnim |
| Dołącz | `media/referencje/miejsca/M13_SZPITAL_SALA_WIDEOKONFERENCJI_glowny.jpg`; wynik bloku 2 (`E01_SC11_UJ12-02_start_DOMYSLNY.png`, Twój obraz); `media/referencje/postacie/LEKARZ_BERLIN_45_glowny.jpg` |
| Plik wyniku | `E01_SC11_BAZA_sala_rozmowa_DOMYSLNY.png` |
| Zależność | ZALEŻNE OD S11-D1, S11-D2 — wariant domyślny, plik `_DOMYSLNY` |

Prompt — obraz bazowy:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, a hand-drawn anime look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080); the picture fills the whole frame edge to edge. TIME AND LIGHT: Warsaw, present day, evening; COOL colour grade: a dim room whose main light is the cold bluish glow of the wall screens and the laptop, plus bright cool-white fluorescent light from the corridor behind the glass wall; the dark navy-blue walls keep exactly the colour and darkness of the attached room image. LOCATION: the hospital video-conference room exactly as in the attached room image: dark navy-blue walls; a ceiling of square panels with small round downlights; NORTH wall: two large wall screens side by side and, to their right, a plain round wall clock whose face shows only simple tick marks; EAST wall: one long interior glass wall onto a bright hospital corridor with a nurses' counter and doors of patient rooms; under the glass in the north-east corner a low cabinet with one potted plant and a few blank sheets of paper; WEST wall: the only door of the room, a plain door with a narrow vertical glass strip and a lever handle, CLOSED; in the north-west corner a low cabinet with a printer; a long light-grey table made of segments runs through the middle of the room from north to south; grey swivel office chairs on castors stand along both long sides; the room holds only the furniture listed here. TASK: redraw the attached room image (main view from the south-west corner at eye level, looking north) as the evening version and keep the same room, furniture, chairs, materials, wall colour, camera position and framing. Change only this: the door on the frame-left (west) wall is CLOSED, flush with its frame; the LEFT wall screen shows the doctor from Berlin large, from the chest up, looking out of the screen, exactly as in the attached webcam image (same face, glasses, shirt, coat and background); the RIGHT wall screen shows a grid of exactly FOUR small video tiles, each with one quiet doctor, softly out of focus, mouths closed; each of the four has light-blond or grey hair and wears a light-blue or grey top. Exactly ONE dark-grey laptop stands open on the table in front of the third chair on the EAST (frame-right) side counting from the screens, its glowing screen turned toward that chair. Every chair is empty and pushed in. The corridor behind the glass is bright and empty. RULES: ZERO people physically in the whole frame; the foreground stays clear and every person stays at the place given in the SHOT. Sides are FRAME-left / FRAME-right (the viewer's left and right). Furniture, glass and the door are solid. Static camera, sharp image. The only faces in the image are the doctor on the left screen and the four tiles.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, subtitles, user interface, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, look-alike person, bowing, head bow, open mouth, leftover outline, mask edge, grey strip, extra wall fixtures, extra brackets, flag, looking at camera, open door, warm golden light, grey walls, white walls, reflection of a face in the glass, person in the room, people in the corridor, sky on the screens, readable clock numerals
```

#### Blok BZ2 — sala, ekrany wygaszone (karta sek. 5 pkt 2; tło UJ12-13, światło UJ12-10) — **ZALEŻNE OD S11-D1 — wariant domyślny, plik `_DOMYSLNY`**

| Pole | Wartość |
|---|---|
| Czas klipu | — (obraz bazowy) |
| Plan / kamera | jak BZ1 (kamera statyczna) |
| Liczba osób na klatce startowej | 0 |
| Ciągłość | ekrany i laptop wyłączone; laptop otwarty; krzesło Agi (3. wschodnie) odsunięte ok. 0,5 m ku szybie (stan od UJ12-10) |
| Dołącz | wynik bloku BZ1 (`E01_SC11_BAZA_sala_rozmowa_DOMYSLNY.png`, Twój obraz); `media/referencje/miejsca/M13_SZPITAL_SALA_WIDEOKONFERENCJI_glowny.jpg` |
| Plik wyniku | `E01_SC11_BAZA_sala_ciemna_DOMYSLNY.png` |
| Zależność | ZALEŻNE OD S11-D1 — wariant domyślny, plik `_DOMYSLNY` |

Prompt — obraz bazowy:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, a hand-drawn anime look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080); the picture fills the whole frame edge to edge. TIME AND LIGHT: Warsaw, present day, evening; COOL colour grade: the wall screens and the laptop are switched off, the room is darker than before, its main light is the bright cool-white fluorescent light of the corridor coming through the glass wall; the dark navy-blue walls keep exactly the colour and darkness of the attached room image. LOCATION: the hospital video-conference room exactly as in the attached room image: dark navy-blue walls; a ceiling of square panels with small round downlights; NORTH wall: two large wall screens side by side and, to their right, a plain round wall clock whose face shows only simple tick marks; EAST wall: one long interior glass wall onto a bright hospital corridor with a nurses' counter and doors of patient rooms; under the glass in the north-east corner a low cabinet with one potted plant and a few blank sheets of paper; WEST wall: the only door of the room, a plain door with a narrow vertical glass strip and a lever handle, CLOSED; in the north-west corner a low cabinet with a printer; a long light-grey table made of segments runs through the middle of the room from north to south; grey swivel office chairs on castors stand along both long sides; the room holds only the furniture listed here. TASK: edit the attached BZ1 image and keep everything identical (camera, framing, room, furniture, closed door, laptop position). Change only this: both wall screens are switched off, dark grey-black glass with faint reflections of the downlights; the laptop stays open with its screen switched off and dark; the room is darker, lit mainly by the cool-white corridor light through the glass wall; the third chair on the EAST (frame-right) side counting from the screens is rolled back about half a metre toward the glass, leaving a free strip of floor between it and the glass. The room and the corridor are empty. RULES: ZERO people physically in the whole frame; the foreground stays clear and every person stays at the place given in the SHOT. Sides are FRAME-left / FRAME-right (the viewer's left and right). Furniture, glass and the door are solid. Static camera, sharp image.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, subtitles, user interface, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, look-alike person, bowing, head bow, open mouth, leftover outline, mask edge, grey strip, extra wall fixtures, extra brackets, flag, looking at camera, open door, warm golden light, grey walls, white walls, reflection of a face in the glass, person in the room, people in the corridor, glowing screen, image on the screens
```

#### Blok BZ3 — korytarz przez szybę, bez ludzi (karta sek. 5 pkt 5; tło UJ12-11, -12) — **ZALEŻNE OD S11-D1 — wariant domyślny, plik `_DOMYSLNY`**

| Pole | Wartość |
|---|---|
| Czas klipu | — (obraz bazowy) |
| Plan / kamera | POV stojącej Agi, ok. 0,3 m od szyby, na E (kamera statyczna) |
| Liczba osób na klatce startowej | 0 |
| Ciągłość | szyba prawie niewidoczna, tylko odbicia lampek sufitowych sali; korytarz pusty |
| Dołącz | `media/referencje/miejsca/M13_SZPITAL_SALA_WIDEOKONFERENCJI_widok_E.jpg` |
| Plik wyniku | `E01_SC11_BAZA_korytarz_POV_DOMYSLNY.png` |
| Zależność | ZALEŻNE OD S11-D1 — wariant domyślny, plik `_DOMYSLNY` |

Prompt — obraz bazowy:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, a hand-drawn anime look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080); the picture fills the whole frame edge to edge. TIME AND LIGHT: Warsaw, present day, evening; COOL colour grade: the hospital corridor is lit by bright cool-white fluorescent ceiling lights; the room on this side of the glass is dark. CORRIDOR behind the glass (the same corridor as in the attached corridor image): a nurses' counter with monitors whose screens show only soft colour shapes, pale walls, doors of patient rooms, fluorescent ceiling lights. TASK: the attached east-view image is a reference ONLY for the look of the corridor behind the glass (counter, doors of patient rooms, light) and for the materials; its room furniture and its door are left out of this image. SHOT: point of view of a standing woman about 0.3 m in front of the glass, eye level, looking east straight through the glass into the corridor; the glass fills the whole frame and is almost invisible, marked only by a few small reflections of the room's round ceiling downlights near the top; the nurses' counter stands about 4–5 m behind the glass, across the middle of the frame, with free floor in front of it; the corridor is empty. RULES: ZERO people physically in the whole frame; the foreground stays clear and every person stays at the place given in the SHOT. Sides are FRAME-left / FRAME-right (the viewer's left and right). The glass is solid. Static camera, sharp image.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, subtitles, user interface, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, look-alike person, bowing, head bow, open mouth, leftover outline, mask edge, grey strip, extra wall fixtures, extra brackets, flag, person, people, silhouette, reflection of a face in the glass, window frame in the foreground, readable signs on doors, door on the east wall, door next to the glass
```

### Bloki ujęć (1–12)

#### Blok 1 — Scena 11, UJ12-01 — sala, Aga czeka na rozmowie (bez mowy) — **ZALEŻNE OD S11-D1, S11-D2 — wariant domyślny, plik `_DOMYSLNY`**

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan / kamera | ogólny sali z rogu SW, wysokość oczu, na N (kamera statyczna) |
| Liczba osób na klatce startowej | 1 (Aga) + twarze na ekranach |
| Czy mówi w tym ujęciu | nie |
| Okno ust w klipie | —; na klatce usta zamknięte |
| Ciągłość | Aga na 3. krześle wschodnim, dłonie złożone na stole; drzwi zamknięte; ekrany: lekarz + 4 kafelki; korytarz pusty |
| Dołącz | wynik bloku BZ1 (Twój obraz); `media/referencje/miejsca/M13_SZPITAL_SALA_WIDEOKONFERENCJI_glowny.jpg`; `media/referencje/postacie/AGA_dzis34_glowny.jpg`; `media/referencje/postacie/AGA_dzis34_profil_lewo.jpg`; `media/referencje/postacie/AGA_dzis34_tyl.jpg` |
| Plik wyniku | `E01_SC11_UJ12-01_start_DOMYSLNY.png` |
| Zależność | ZALEŻNE OD S11-D1, S11-D2 — wariant domyślny, plik `_DOMYSLNY` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, a hand-drawn anime look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080); the picture fills the whole frame edge to edge. TIME AND LIGHT: Warsaw, present day, evening; COOL colour grade: a dim room whose main light is the cold bluish glow of the wall screens and the laptop, plus bright cool-white fluorescent light from the corridor behind the glass wall; the dark navy-blue walls keep exactly the colour and darkness of the attached room image. LOCATION: the hospital video-conference room exactly as in the attached room image: dark navy-blue walls; a ceiling of square panels with small round downlights; NORTH wall: two large wall screens side by side and, to their right, a plain round wall clock whose face shows only simple tick marks; EAST wall: one long interior glass wall onto a bright hospital corridor with a nurses' counter and doors of patient rooms; under the glass in the north-east corner a low cabinet with one potted plant and a few blank sheets of paper; WEST wall: the only door of the room, a plain door with a narrow vertical glass strip and a lever handle, CLOSED; in the north-west corner a low cabinet with a printer; a long light-grey table made of segments runs through the middle of the room from north to south; grey swivel office chairs on castors stand along both long sides; the room holds only the furniture listed here. CHARACTER: Aga, a woman of 34 (the same woman as in the attached Aga images, same face): dark-brown straight chin-length bob with a side-swept fringe, brown eyes; a long white doctor's coat worn open, a muted dusty-rose T-shirt under it, navy trousers, black flat shoes; a stethoscope with dark navy tubes around her neck; a blank ID badge on a lanyard clipped to the coat pocket. SHOT (START FRAME): keep the attached BZ1 image unchanged (camera, framing, screens with the doctor and the four tiles, laptop, closed door, light) and add Aga: she sits on the third chair on the EAST (frame-right) side counting from the screens, in the frame-right half of the image, her hands folded on the table, the laptop in front of her slightly toward the screens with its glowing screen facing her; she faces the table and turns her head toward the wall screens, so the camera sees her left profile, partly from behind; the cold glow of the screens falls on her face. The corridor behind the glass is empty. RULES: EXACTLY ONE person physically in the whole frame, each appears ONCE; the foreground stays clear and every person stays at the place given in the SHOT. All mouths CLOSED, lips together. Five fingers on each visible hand. Sides are FRAME-left / FRAME-right (the viewer's left and right). Furniture, glass and the door are solid. Static camera, sharp image. Her gaze goes to the wall screens.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, subtitles, user interface, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, look-alike person, bowing, head bow, open mouth, leftover outline, mask edge, grey strip, extra wall fixtures, extra brackets, flag, looking at camera, open door, warm golden light, grey walls, white walls, reflection of a face in the glass, second Aga on a screen tile, people in the corridor, readable clock numerals
```

#### Blok 2 — Scena 11, UJ12-02 — „Śmiertelność wynosi już…” — kamerka lekarza (karta sek. 5 pkt 4: ta sama klatka dla UJ12-02, -04/05, -08) — **ZALEŻNE OD S11-D2 — wariant domyślny, plik `_DOMYSLNY`**

| Pole | Wartość |
|---|---|
| Czas klipu | 11 s |
| Plan / kamera | pełny kadr kamerki wideorozmowy, od piersi, en face (kamera statyczna) |
| Liczba osób na klatce startowej | 1 (lekarz) |
| Czy mówi w tym ujęciu | tak — lekarz |
| Okno ust w klipie | 1,50–8,45 (aktualizacja ECHO-213, data 2026-12-09: było 1,50–8,41 wg A0.3 pkt 7 → jest wg karty A0.4); na klatce usta zamknięte |
| Ciągłość | okulary na nosie; dłonie poza kadrem; patrzy w obiektyw (konwencja kamerki — jedyny wyjątek od zasady „nikt nie patrzy w kamerę”) |
| Dołącz | `media/referencje/postacie/LEKARZ_BERLIN_45_glowny.jpg`; `media/referencje/postacie/LEKARZ_BERLIN_45_3_4_lewo.jpg` |
| Plik wyniku | `E01_SC11_UJ12-02_start_DOMYSLNY.png` |
| Zależność | ZALEŻNE OD S11-D2 — wariant domyślny, plik `_DOMYSLNY` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, a hand-drawn anime look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080); the picture fills the whole frame edge to edge. TIME AND LIGHT: evening; soft light from his computer monitor on his face and the warm glow of a desk lamp in the background. CHARACTER: the doctor from Berlin, a man of about 45 (the same man as in the attached doctor images, same face): short tousled brown hair with grey at the temples, rectangular glasses with dark frames, a tired face; a black collared shirt under an open white doctor's coat. BACKGROUND of the webcam picture: a dark, softly out-of-focus office in the evening: a plain wall and a warm desk lamp near the frame-right edge. SHOT (START FRAME): the whole image is the doctor's own webcam picture during a video call: the doctor sits centred, seen en face from the chest up, and looks straight into the lens; heavy tired eyelids, calm face; his hands rest below the lower edge of the frame. RULES: EXACTLY ONE person physically in the whole frame, each appears ONCE; the foreground stays clear and every person stays at the place given in the SHOT. All mouths CLOSED, lips together. Five fingers on each visible hand. Sides are FRAME-left / FRAME-right (the viewer's left and right). The furniture is solid. Static camera, sharp image. He looks straight into the lens.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, subtitles, user interface, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, look-alike person, bowing, head bow, open mouth, leftover outline, mask edge, grey strip, extra wall fixtures, extra brackets, flag, call buttons, name label, screen bezel, monitor frame, picture-in-picture, hands in frame, shoulder in the foreground, second person, glasses removed
```

#### Blok 3 — Scena 11, UJ12-03 — „Mechanizm?” — Aga przy stole (baza dla UJ12-07 i -09, karta sek. 5 pkt 6) — **ZALEŻNE OD S11-D1 — wariant domyślny, plik `_DOMYSLNY`**

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan / kamera | zbliżenie od piersi, 3/4, przez stół z zachodu (kamera statyczna) |
| Liczba osób na klatce startowej | 1 (Aga); korytarz pusty |
| Czy mówi w tym ujęciu | tak — Aga |
| Okno ust w klipie | 1,50–2,64 (aktualizacja ECHO-213, data 2026-12-09: było 1,50–2,55 wg A0.3 pkt 7 → jest wg karty A0.4); na klatce usta zamknięte |
| Ciągłość | ekrany WŁĄCZONE (zimny blask od lewej kadru); dłonie złożone na stole poza kadrem; za nią szyba i rozmyty jasny korytarz |
| Dołącz | `media/referencje/postacie/AGA_dzis34_3_4_lewo.jpg`; `media/referencje/postacie/AGA_dzis34_glowny.jpg`; wynik bloku BZ3 (Twój obraz; wygląd korytarza); `media/referencje/miejsca/M13_SZPITAL_SALA_WIDEOKONFERENCJI_glowny.jpg` |
| Plik wyniku | `E01_SC11_UJ12-03_start_DOMYSLNY.png` |
| Zależność | ZALEŻNE OD S11-D1 — wariant domyślny, plik `_DOMYSLNY` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, a hand-drawn anime look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080); the picture fills the whole frame edge to edge. TIME AND LIGHT: Warsaw, present day, evening; COOL colour grade: a dim room whose main light is the cold bluish glow of the wall screens and the laptop, plus bright cool-white fluorescent light from the corridor behind the glass wall; the dark navy-blue walls keep exactly the colour and darkness of the attached room image. CHARACTER: Aga, a woman of 34 (the same woman as in the attached Aga images, same face): dark-brown straight chin-length bob with a side-swept fringe, brown eyes; a long white doctor's coat worn open, a muted dusty-rose T-shirt under it, navy trousers, black flat shoes; a stethoscope with dark navy tubes around her neck; a blank ID badge on a lanyard clipped to the coat pocket. CORRIDOR behind the glass (the same corridor as in the attached corridor image): a nurses' counter with monitors whose screens show only soft colour shapes, pale walls, doors of patient rooms, fluorescent ceiling lights. SHOT (START FRAME): close shot of Aga from the chest up, camera on the far (west) side of the table at her eye level, looking east; she sits upright in a 3/4 view and looks toward frame-LEFT (at the wall screens and her laptop, both outside the frame); the cold bluish glow of the screens lights her face from frame-left; behind her, about one metre away, the glass wall with the bright corridor, strongly blurred and empty; her folded hands are below the lower edge of the frame. RULES: EXACTLY ONE person physically in the whole frame, each appears ONCE; the foreground stays clear and every person stays at the place given in the SHOT. All mouths CLOSED, lips together. Five fingers on each visible hand. Sides are FRAME-left / FRAME-right (the viewer's left and right). Furniture and glass are solid. Static camera, sharp image. Her gaze goes to frame-left.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, subtitles, user interface, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, look-alike person, bowing, head bow, open mouth, leftover outline, mask edge, grey strip, extra wall fixtures, extra brackets, flag, looking at camera, open door, warm golden light, grey walls, white walls, reflection of a face in the glass, people in the corridor, wall screen in frame, laptop in frame, hand gesture, door on the east wall, door next to the glass
```

#### Blok 4 — Scena 11, UJ12-04/05 — „Chromosom Y… Nikt nie ewoluuje z taką precyzją.” — kamerka lekarza, CIAŚNIEJ — **ZALEŻNE OD S11-D2 — wariant domyślny, plik `_DOMYSLNY`**

| Pole | Wartość |
|---|---|
| Czas klipu | 15 s |
| Plan / kamera | zbliżenie od ramion (ciaśniej niż blok 2 — wymóg karty) (kamera statyczna) |
| Liczba osób na klatce startowej | 1 (lekarz) |
| Czy mówi w tym ujęciu | tak — lekarz |
| Okno ust w klipie | 1,50–13,92 (aktualizacja ECHO-213, data 2026-12-09: było 1,50–13,80 wg A0.3 pkt 7 → jest wg karty A0.4); na klatce usta zamknięte |
| Ciągłość | ta sama twarz, okulary, tło i światło co blok 2; tylko ciaśniejszy kadr |
| Dołącz | wynik bloku 2 (Twój obraz); `media/referencje/postacie/LEKARZ_BERLIN_45_glowny.jpg` |
| Plik wyniku | `E01_SC11_UJ12-04-05_start_DOMYSLNY.png` |
| Zależność | ZALEŻNE OD S11-D2 — wariant domyślny, plik `_DOMYSLNY` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, a hand-drawn anime look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080); the picture fills the whole frame edge to edge. TIME AND LIGHT: evening; soft light from his computer monitor on his face and the warm glow of a desk lamp in the background. CHARACTER: the doctor from Berlin, a man of about 45 (the same man as in the attached doctor images, same face): short tousled brown hair with grey at the temples, rectangular glasses with dark frames, a tired face; a black collared shirt under an open white doctor's coat. BACKGROUND of the webcam picture: a dark, softly out-of-focus office in the evening: a plain wall and a warm desk lamp near the frame-right edge. SHOT (START FRAME): the same webcam picture as the attached block-2 image (same face, glasses, shirt, coat, background and light), framed TIGHTER: a close-up from the shoulders up, his shoulders at the lower edge of the frame, his face centred; he looks straight into the lens. RULES: EXACTLY ONE person physically in the whole frame, each appears ONCE; the foreground stays clear and every person stays at the place given in the SHOT. All mouths CLOSED, lips together. Five fingers on each visible hand. Sides are FRAME-left / FRAME-right (the viewer's left and right). The furniture is solid. Static camera, sharp image. He looks straight into the lens.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, subtitles, user interface, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, look-alike person, bowing, head bow, open mouth, leftover outline, mask edge, grey strip, extra wall fixtures, extra brackets, flag, call buttons, name label, screen bezel, monitor frame, picture-in-picture, hands in frame, shoulder in the foreground, second person, glasses removed, wide shot, chest visible
```

#### Blok 5 — Scena 11, UJ12-06 — cisza na połączeniu, sala z góry — **ZALEŻNE OD S11-D1, S11-D2 — wariant domyślny, plik `_DOMYSLNY`**

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan / kamera | ogólny sali z rogu SW, z GÓRY (ok. 2,3 m) — inny kąt niż blok 1 (kamera statyczna) |
| Liczba osób na klatce startowej | 1 (Aga) + twarze na ekranach |
| Czy mówi w tym ujęciu | nie |
| Okno ust w klipie | —; na klatce usta zamknięte |
| Ciągłość | stan jak blok 1: Aga bez ruchu, dłonie złożone; ekrany: lekarz + 4 kafelki, wszyscy z zamkniętymi ustami; drzwi zamknięte |
| Dołącz | wynik bloku BZ1 (Twój obraz); wynik bloku 1 (Twój obraz); `media/referencje/miejsca/M13_SZPITAL_SALA_WIDEOKONFERENCJI_glowny.jpg`; `media/referencje/postacie/AGA_dzis34_glowny.jpg`; `media/referencje/postacie/AGA_dzis34_tyl.jpg` |
| Plik wyniku | `E01_SC11_UJ12-06_start_DOMYSLNY.png` |
| Zależność | ZALEŻNE OD S11-D1, S11-D2 — wariant domyślny, plik `_DOMYSLNY` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, a hand-drawn anime look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080); the picture fills the whole frame edge to edge. TIME AND LIGHT: Warsaw, present day, evening; COOL colour grade: a dim room whose main light is the cold bluish glow of the wall screens and the laptop, plus bright cool-white fluorescent light from the corridor behind the glass wall; the dark navy-blue walls keep exactly the colour and darkness of the attached room image. LOCATION: the hospital video-conference room exactly as in the attached room image: dark navy-blue walls; a ceiling of square panels with small round downlights; NORTH wall: two large wall screens side by side and, to their right, a plain round wall clock whose face shows only simple tick marks; EAST wall: one long interior glass wall onto a bright hospital corridor with a nurses' counter and doors of patient rooms; under the glass in the north-east corner a low cabinet with one potted plant and a few blank sheets of paper; WEST wall: the only door of the room, a plain door with a narrow vertical glass strip and a lever handle, CLOSED; in the north-west corner a low cabinet with a printer; a long light-grey table made of segments runs through the middle of the room from north to south; grey swivel office chairs on castors stand along both long sides; the room holds only the furniture listed here. CHARACTER: Aga, a woman of 34 (the same woman as in the attached Aga images, same face): dark-brown straight chin-length bob with a side-swept fringe, brown eyes; a long white doctor's coat worn open, a muted dusty-rose T-shirt under it, navy trousers, black flat shoes; a stethoscope with dark navy tubes around her neck; a blank ID badge on a lanyard clipped to the coat pocket. SHOT (START FRAME): the same room and the same moment as the attached block-1 image, seen from a HIGHER camera in the same south-west corner, about 2.3 m above the floor, looking north and down at the table, so the whole table top is visible; this camera angle clearly differs from block 1. Aga sits motionless on the third chair on the EAST (frame-right) side counting from the screens, her hands folded on the table, the open glowing laptop in front of her; the LEFT wall screen shows the doctor large; the RIGHT wall screen shows a grid of exactly FOUR small video tiles, each with one quiet doctor, softly out of focus, mouths closed; each of the four has light-blond or grey hair and wears a light-blue or grey top. The door on the frame-left wall is CLOSED. The corridor behind the glass is empty. RULES: EXACTLY ONE person physically in the whole frame, each appears ONCE; the foreground stays clear and every person stays at the place given in the SHOT. All mouths CLOSED, lips together. Five fingers on each visible hand. Sides are FRAME-left / FRAME-right (the viewer's left and right). Furniture, glass and the door are solid. Static camera, sharp image. Her gaze goes to the wall screens.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, subtitles, user interface, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, look-alike person, bowing, head bow, open mouth, leftover outline, mask edge, grey strip, extra wall fixtures, extra brackets, flag, looking at camera, open door, warm golden light, grey walls, white walls, reflection of a face in the glass, eye-level camera, people in the corridor, second Aga on a screen tile
```

#### Blok 6 — Scena 11, UJ12-07 — „Ktoś to zaprojektował.” — Aga, CIAŚNIEJ niż blok 3 — **ZALEŻNE OD S11-D1 — wariant domyślny, plik `_DOMYSLNY`**

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan / kamera | zbliżenie twarzy (od podbródka do czoła) (kamera statyczna) |
| Liczba osób na klatce startowej | 1 (Aga) |
| Czy mówi w tym ujęciu | tak — Aga (prawie szeptem) |
| Okno ust w klipie | 1,50–3,03 (aktualizacja ECHO-213, data 2026-12-09: było 1,50–2,89 wg A0.3 pkt 7 → jest wg karty A0.4); na klatce usta zamknięte |
| Ciągłość | kierunek i światło jak blok 3; ekrany włączone |
| Dołącz | wynik bloku 3 (Twój obraz); `media/referencje/postacie/AGA_dzis34_3_4_lewo.jpg` |
| Plik wyniku | `E01_SC11_UJ12-07_start_DOMYSLNY.png` |
| Zależność | ZALEŻNE OD S11-D1 — wariant domyślny, plik `_DOMYSLNY` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, a hand-drawn anime look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080); the picture fills the whole frame edge to edge. TIME AND LIGHT: Warsaw, present day, evening; COOL colour grade: a dim room whose main light is the cold bluish glow of the wall screens and the laptop, plus bright cool-white fluorescent light from the corridor behind the glass wall; the dark navy-blue walls keep exactly the colour and darkness of the attached room image. CHARACTER: Aga, a woman of 34 (the same woman as in the attached Aga images, same face): dark-brown straight chin-length bob with a side-swept fringe, brown eyes; a long white doctor's coat worn open, a muted dusty-rose T-shirt under it, navy trousers, black flat shoes; a stethoscope with dark navy tubes around her neck; a blank ID badge on a lanyard clipped to the coat pocket. SHOT (START FRAME): the same camera direction, light and background as the attached block-3 image, framed much TIGHTER: Aga's face fills the frame from the chin to the forehead, 3/4 view, looking toward frame-LEFT, past the screen; brows very slightly drawn together; behind her only the soft blurred light of the corridor; the cold glow of the screens lights her face from frame-left. RULES: EXACTLY ONE person physically in the whole frame, each appears ONCE; the foreground stays clear and every person stays at the place given in the SHOT. All mouths CLOSED, lips together. Five fingers on each visible hand. Sides are FRAME-left / FRAME-right (the viewer's left and right). Furniture and glass are solid. Static camera, sharp image. Her gaze goes to frame-left.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, subtitles, user interface, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, look-alike person, bowing, head bow, open mouth, leftover outline, mask edge, grey strip, extra wall fixtures, extra brackets, flag, looking at camera, open door, warm golden light, grey walls, white walls, reflection of a face in the glass, tears, trembling lips, hand near the face, chest visible, medium shot, door on the east wall, door next to the glass
```

#### Blok 7 — Scena 11, UJ12-08 — „Mechanizm wyklucza ewolucję naturalną…” — ta sama klatka co blok 2 — **ZALEŻNE OD S11-D2, S11-D4 — wariant domyślny, plik `_DOMYSLNY`**

| Pole | Wartość |
|---|---|
| Czas klipu | 10 s |
| Plan / kamera | jak blok 2 (od piersi; szerszy niż blok 4) (kamera statyczna) |
| Liczba osób na klatce startowej | 1 (lekarz) |
| Czy mówi w tym ujęciu | tak — lekarz |
| Okno ust w klipie | 1,50–6,92 (aktualizacja ECHO-213, data 2026-12-09: było 1,50–6,91 wg A0.3 pkt 7 → jest wg karty A0.4); na klatce usta zamknięte |
| Ciągłość | karta: „ta sama pierwsza klatka” co UJ12-02 — to JEDYNY blok, w którym kopia kadru innego ujęcia jest zamierzona |
| Dołącz | wynik bloku 2 (Twój obraz) |
| Plik wyniku | `E01_SC11_UJ12-08_start_DOMYSLNY.png` |
| Zależność | ZALEŻNE OD S11-D2, S11-D4 — wariant domyślny, plik `_DOMYSLNY` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, a hand-drawn anime look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080); the picture fills the whole frame edge to edge. TIME AND LIGHT: evening; soft light from his computer monitor on his face and the warm glow of a desk lamp in the background. CHARACTER: the doctor from Berlin, a man of about 45 (the same man as in the attached doctor images, same face): short tousled brown hair with grey at the temples, rectangular glasses with dark frames, a tired face; a black collared shirt under an open white doctor's coat. BACKGROUND of the webcam picture: a dark, softly out-of-focus office in the evening: a plain wall and a warm desk lamp near the frame-right edge. SHOT (START FRAME): return the attached block-2 image exactly as it is: the same framing from the chest up, the same face, glasses, clothes, background and light; he looks straight into the lens. RULES: EXACTLY ONE person physically in the whole frame, each appears ONCE; the foreground stays clear and every person stays at the place given in the SHOT. All mouths CLOSED, lips together. Five fingers on each visible hand. Sides are FRAME-left / FRAME-right (the viewer's left and right). The furniture is solid. Static camera, sharp image. He looks straight into the lens.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, subtitles, user interface, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, look-alike person, bowing, head bow, open mouth, leftover outline, mask edge, grey strip, extra wall fixtures, extra brackets, flag, call buttons, name label, screen bezel, monitor frame, picture-in-picture, hands in frame, shoulder in the foreground, second person, glasses removed, tighter crop, wider crop, changed background
```

Uwaga: Jeśli czat nie potrafi oddać identycznego obrazu, pisze to pod obrazem; przy weryfikacji Claude kopiuje plik bloku 2 pod tę nazwę (karta UJ12-08). Wariant B decyzji S11-D4 (twarz Agi zamiast lekarza) wymaga nowego promptu po decyzji.

#### Blok 8 — Scena 11, UJ12-09 — kiwa głową, rozłącza — Aga od pasa, tył pokrywy laptopa — **ZALEŻNE OD S11-D1 — wariant domyślny, plik `_DOMYSLNY`**

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan / kamera | średni zbliżony od pasa, przez stół z zachodu (szerzej niż blok 3) (kamera statyczna) |
| Liczba osób na klatce startowej | 1 (Aga) |
| Czy mówi w tym ujęciu | nie |
| Okno ust w klipie | —; na klatce usta zamknięte |
| Ciągłość | START = ekrany jeszcze WŁĄCZONE (gasną dopiero w 1,4 s klipu); dłonie złożone na stole; laptop otwarty |
| Dołącz | wynik bloku 3 (Twój obraz); `media/referencje/postacie/AGA_dzis34_3_4_lewo.jpg`; `media/referencje/postacie/AGA_dzis34_glowny.jpg`; wynik bloku BZ3 (Twój obraz; wygląd korytarza); `media/referencje/miejsca/M13_SZPITAL_SALA_WIDEOKONFERENCJI_glowny.jpg` |
| Plik wyniku | `E01_SC11_UJ12-09_start_DOMYSLNY.png` |
| Zależność | ZALEŻNE OD S11-D1 — wariant domyślny, plik `_DOMYSLNY` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, a hand-drawn anime look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080); the picture fills the whole frame edge to edge. TIME AND LIGHT: Warsaw, present day, evening; COOL colour grade: a dim room whose main light is the cold bluish glow of the wall screens and the laptop, plus bright cool-white fluorescent light from the corridor behind the glass wall; the dark navy-blue walls keep exactly the colour and darkness of the attached room image. CHARACTER: Aga, a woman of 34 (the same woman as in the attached Aga images, same face): dark-brown straight chin-length bob with a side-swept fringe, brown eyes; a long white doctor's coat worn open, a muted dusty-rose T-shirt under it, navy trousers, black flat shoes; a stethoscope with dark navy tubes around her neck; a blank ID badge on a lanyard clipped to the coat pocket. CORRIDOR behind the glass (the same corridor as in the attached corridor image): a nurses' counter with monitors whose screens show only soft colour shapes, pale walls, doors of patient rooms, fluorescent ceiling lights. SHOT (START FRAME): the same camera direction, light and background as the attached block-3 image, framed WIDER: a medium close shot of Aga from the waist up, sitting at the table, her hands folded on the table top; at the lower frame-LEFT edge the BACK of the open dark-grey laptop lid, exactly ONE laptop, its screen turned toward her; she is in a 3/4 view and looks toward frame-left at the laptop and the screens; the cold bluish glow of the screens lights her face from frame-left; behind her the glass wall with the bright, blurred, empty corridor. RULES: EXACTLY ONE person physically in the whole frame, each appears ONCE; the foreground stays clear and every person stays at the place given in the SHOT. All mouths CLOSED, lips together. Five fingers on each visible hand. Sides are FRAME-left / FRAME-right (the viewer's left and right). Furniture and glass are solid. Static camera, sharp image. Her gaze goes to frame-left.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, subtitles, user interface, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, look-alike person, bowing, head bow, open mouth, leftover outline, mask edge, grey strip, extra wall fixtures, extra brackets, flag, looking at camera, open door, warm golden light, grey walls, white walls, reflection of a face in the glass, closed laptop, laptop screen facing the camera, second laptop, people in the corridor, hand on the laptop, door on the east wall, door next to the glass
```

#### Blok 9 — Scena 11, UJ12-10 — wstaje i idzie do szyby — TRYB KLATEK (start + koniec) — **ZALEŻNE OD S11-D1, S11-D3 — wariant domyślny, plik `_DOMYSLNY`**

| Pole | Wartość |
|---|---|
| Czas klipu | 6 s |
| Plan / kamera | średni ogólny z zachodniej strony sali (zza stołu), na E, wysokość oczu (kamera statyczna) |
| Liczba osób na klatce startowej | 3 (Aga + Paweł i rezydentka mali za szybą) |
| Czy mówi w tym ujęciu | nie |
| Okno ust w klipie | —; na klatce usta zamknięte |
| Ciągłość | ekrany i laptop wyłączone (sala ciemniejsza, jak BZ2); krzesło Agi wsunięte (start), odsunięte ok. 0,5 m (koniec); przerwa ok. 1 m do sąsiedniego krzesła po prawej kadru; wolny pas podłogi ok. 1 m przy szybie |
| Dołącz | `media/referencje/miejsca/M13_SZPITAL_SALA_WIDEOKONFERENCJI_glowny.jpg`; wynik bloku BZ2 (Twój obraz); wynik bloku BZ3 (Twój obraz; wygląd korytarza); `media/referencje/postacie/AGA_dzis34_glowny.jpg`; `media/referencje/postacie/PAWEL_38_glowny.jpg`; `media/referencje/postacie/REZYDENTKA_28_glowny.jpg` |
| Plik wyniku | `E01_SC11_UJ12-10_start_DOMYSLNY.png` |
| Zależność | ZALEŻNE OD S11-D1, S11-D3 — wariant domyślny, plik `_DOMYSLNY` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, a hand-drawn anime look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080); the picture fills the whole frame edge to edge. TIME AND LIGHT: Warsaw, present day, evening; COOL colour grade: the wall screens and the laptop are switched off, the room is darker than before, its main light is the bright cool-white fluorescent light of the corridor coming through the glass wall; the dark navy-blue walls keep exactly the colour and darkness of the attached room image. CORRIDOR behind the glass (the same corridor as in the attached corridor image): a nurses' counter with monitors whose screens show only soft colour shapes, pale walls, doors of patient rooms, fluorescent ceiling lights. LOCATION: the same hospital video-conference room as in the attached main room image, now seen from its west side toward the EAST wall; the room layout follows this description: dark navy-blue walls with the colour and darkness of the attached room images; the long glass wall fills the back of the frame; under the glass at the frame-left (north) end a low cabinet with one potted plant; the wall to the frame-left of the glass is plain dark navy; the long light-grey table runs across the frame from frame-left (north) to frame-right (south), parallel to the glass wall, in front of the camera, with grey swivel chairs on castors on both long sides; the corridor behind the glass looks like the attached corridor image. CHARACTER: Aga, a woman of 34 (the same woman as in the attached Aga images, same face): dark-brown straight chin-length bob with a side-swept fringe, brown eyes; a long white doctor's coat worn open, a muted dusty-rose T-shirt under it, navy trousers, black flat shoes; a stethoscope with dark navy tubes around her neck; a blank ID badge on a lanyard clipped to the coat pocket. Paweł, a man of 38 (the same man as in the attached Paweł images, same face): short tousled dark-brown hair, a few days' stubble; sage-green surgical scrubs with a V-neck and short sleeves, matching drawstring trousers, black shoes. The resident, a young woman of 28 (the same woman as in the attached resident images, same face): dark hair pinned up in a low bun with a few loose strands; light mint-green scrubs with a chest pocket, lighter than Paweł's green, matching trousers, white shoes. SHOT (START FRAME): Aga sits at the far (east) side of the table facing the camera, her back to the glass about one metre behind her, her hands on the armrests; exactly ONE open laptop with a dark screen stands in front of her, the camera sees the back of its lid; her chair is pushed in; to the frame-RIGHT of her chair the next chair stands about one metre away, leaving a free gap; between the row of chairs and the glass a free strip of floor about one metre wide. Far behind the glass, at the nurses' counter, two SMALL full figures stand facing each other about one metre apart: Paweł on the frame-left, the resident on the frame-right. RULES: EXACTLY THREE people physically in the whole frame, each appears ONCE; the foreground stays clear and every person stays at the place given in the SHOT. All mouths CLOSED, lips together. Five fingers on each visible hand. Sides are FRAME-left / FRAME-right (the viewer's left and right). Furniture and glass are solid. Static camera, sharp image. Aga looks at the table in front of her; Paweł and the resident look at each other.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, subtitles, user interface, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, look-alike person, bowing, head bow, open mouth, leftover outline, mask edge, grey strip, extra wall fixtures, extra brackets, flag, looking at camera, open door, warm golden light, grey walls, white walls, reflection of a face in the glass, glowing screen, door on the east wall, door next to the glass, person walking through furniture, people near the glass
```

Klatka końcowa (karta: TRYB KLATEK) — osobna wiadomość. **Dołącz:** wynik startu bloku 9 (Twój obraz); `media/referencje/postacie/AGA_dzis34_tyl.jpg`; `media/referencje/postacie/AGA_dzis34_sylwetka.jpg`. **Plik wyniku:** `E01_SC11_UJ12-10_koniec_DOMYSLNY.png`.

Prompt — klatka końcowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, a hand-drawn anime look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080); the picture fills the whole frame edge to edge. TIME AND LIGHT: Warsaw, present day, evening; COOL colour grade: the wall screens and the laptop are switched off, the room is darker than before, its main light is the bright cool-white fluorescent light of the corridor coming through the glass wall; the dark navy-blue walls keep exactly the colour and darkness of the attached room image. CORRIDOR behind the glass (the same corridor as in the attached corridor image): a nurses' counter with monitors whose screens show only soft colour shapes, pale walls, doors of patient rooms, fluorescent ceiling lights. LOCATION: exactly the same room, camera, framing and table direction as the attached start-frame image (block 9 start). CHARACTER: Aga, a woman of 34 (the same woman as in the attached Aga images, same face): dark-brown straight chin-length bob with a side-swept fringe, brown eyes; a long white doctor's coat worn open, a muted dusty-rose T-shirt under it, navy trousers, black flat shoes; a stethoscope with dark navy tubes around her neck; a blank ID badge on a lanyard clipped to the coat pocket. Paweł, a man of 38 (the same man as in the attached Paweł images, same face): short tousled dark-brown hair, a few days' stubble; sage-green surgical scrubs with a V-neck and short sleeves, matching drawstring trousers, black shoes. The resident, a young woman of 28 (the same woman as in the attached resident images, same face): dark hair pinned up in a low bun with a few loose strands; light mint-green scrubs with a chest pocket, lighter than Paweł's green, matching trousers, white shoes. SHOT (END FRAME): Aga stands with her back to the camera about 0.3 m in front of the glass wall, to the frame-RIGHT of her own chair, her arms hanging along her body, looking into the corridor; her chair is rolled back about half a metre toward the glass and stands free of it; the laptop stays open and dark on the table; all other chairs stay exactly where they were. Far behind the glass, at the nurses' counter, Paweł (frame-left) and the resident (frame-right) stand at the same places as in the start frame. RULES: EXACTLY THREE people physically in the whole frame, each appears ONCE; the foreground stays clear and every person stays at the place given in the SHOT. All mouths CLOSED, lips together. Five fingers on each visible hand. Sides are FRAME-left / FRAME-right (the viewer's left and right). Furniture and glass are solid. Static camera, sharp image. Aga looks into the corridor; Paweł and the resident look at each other.
```

Negative prompt (koniec):
```text
text, letters, numbers, logo, watermark, caption, subtitles, user interface, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, look-alike person, bowing, head bow, open mouth, leftover outline, mask edge, grey strip, extra wall fixtures, extra brackets, flag, looking at camera, open door, warm golden light, grey walls, white walls, reflection of a face in the glass, glowing screen, door on the east wall, door next to the glass, Aga sitting, Aga facing the camera, chair touching the glass, people near the glass
```

#### Blok 10 — Scena 11, UJ12-11 — POV przez szybę: Paweł rozmawia z rezydentką — **ZALEŻNE OD S11-D1 — wariant domyślny, plik `_DOMYSLNY`**

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan / kamera | POV Agi przez szybę, na E (kamera statyczna) |
| Liczba osób na klatce startowej | 2 (Paweł, rezydentka) |
| Czy mówi w tym ujęciu | nie (Paweł mówi bezgłośnie dopiero w klipie) |
| Okno ust w klipie | — (usta zamknięte na klatce); na klatce usta zamknięte |
| Ciągłość | Paweł z LEWEJ (3/4, patrzy w prawo), rezydentka z PRAWEJ (3/4, patrzy w lewo); ok. 1 m od siebie przy kontuarze; ok. 4–5 m za szybą |
| Dołącz | wynik bloku BZ3 (Twój obraz); `media/referencje/postacie/PAWEL_38_glowny.jpg`; `media/referencje/postacie/PAWEL_38_3_4_prawo.jpg`; `media/referencje/postacie/REZYDENTKA_28_glowny.jpg`; `media/referencje/postacie/REZYDENTKA_28_3_4_lewo.jpg` |
| Plik wyniku | `E01_SC11_UJ12-11_start_DOMYSLNY.png` |
| Zależność | ZALEŻNE OD S11-D1 — wariant domyślny, plik `_DOMYSLNY` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, a hand-drawn anime look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080); the picture fills the whole frame edge to edge. TIME AND LIGHT: Warsaw, present day, evening; COOL colour grade: the hospital corridor is lit by bright cool-white fluorescent ceiling lights; the room on this side of the glass is dark. CORRIDOR behind the glass (the same corridor as in the attached corridor image): a nurses' counter with monitors whose screens show only soft colour shapes, pale walls, doors of patient rooms, fluorescent ceiling lights. CHARACTERS: Paweł, a man of 38 (the same man as in the attached Paweł images, same face): short tousled dark-brown hair, a few days' stubble; sage-green surgical scrubs with a V-neck and short sleeves, matching drawstring trousers, black shoes. And the resident, a young woman of 28 (the same woman as in the attached resident images, same face): dark hair pinned up in a low bun with a few loose strands; light mint-green scrubs with a chest pocket, lighter than Paweł's green, matching trousers, white shoes. SHOT (START FRAME): keep the attached BZ3 image (camera, glass, corridor, light) and add the two people: they stand at the nurses' counter about 4–5 m behind the glass, about one metre apart, seen from head to feet, each about half the frame height; Paweł in the frame-LEFT half, in a 3/4 view, looks toward frame-right at the resident, both his hands raised at chest height in the middle of an explaining gesture, eyebrows raised, engaged; the resident in the frame-RIGHT half, in a 3/4 view, looks toward frame-left at him and listens. The glass is marked only by small reflections of the room's ceiling downlights. RULES: EXACTLY TWO people physically in the whole frame, each appears ONCE; the foreground stays clear and every person stays at the place given in the SHOT. All mouths CLOSED, lips together. Five fingers on each visible hand. Sides are FRAME-left / FRAME-right (the viewer's left and right). The glass is solid. Static camera, sharp image. Paweł and the resident look at each other.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, subtitles, user interface, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, look-alike person, bowing, head bow, open mouth, leftover outline, mask edge, grey strip, extra wall fixtures, extra brackets, flag, looking at camera, reflection of a face in the glass, silhouette in the glass, third person, laughing, person walking toward the glass, readable signs on doors, door on the east wall, door next to the glass
```

#### Blok 11 — Scena 11, UJ12-12 — dłoń na szybie (insert) — klatka startowa bez dłoni — **ZALEŻNE OD S11-D1 — wariant domyślny, plik `_DOMYSLNY`**

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan / kamera | detal: tafla szyby, kamera przy szybie od S, na wysokości ramienia (kamera statyczna) |
| Liczba osób na klatce startowej | 0 (dłoń wchodzi w klipie od 1,5 s) |
| Czy mówi w tym ujęciu | nie |
| Okno ust w klipie | —; na klatce usta zamknięte |
| Ciągłość | korytarz mocno rozmyty, bez ludzi; w kadrze tylko szkło i światła korytarza |
| Dołącz | wynik bloku BZ3 (Twój obraz) |
| Plik wyniku | `E01_SC11_UJ12-12_start_DOMYSLNY.png` |
| Zależność | ZALEŻNE OD S11-D1 — wariant domyślny, plik `_DOMYSLNY` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, a hand-drawn anime look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080); the picture fills the whole frame edge to edge. TIME AND LIGHT: Warsaw, present day, evening; COOL colour grade: the hospital corridor is lit by bright cool-white fluorescent ceiling lights; the room on this side of the glass is dark. SHOT (START FRAME): a detail shot inside the dark room, camera right at the glass wall at shoulder height, placed to the south and looking along the glass and slightly onto it; the glass pane fills the frame; behind it the bright corridor of the attached BZ3 image, strongly blurred into soft cool-white lights and pale shapes; a few small reflections of the room's ceiling downlights on the pane; the frame shows only the glass and the blurred corridor lights. RULES: ZERO people physically in the whole frame; the foreground stays clear and every person stays at the place given in the SHOT. Sides are FRAME-left / FRAME-right (the viewer's left and right). The glass is solid. Static camera, sharp image.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, subtitles, user interface, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, look-alike person, bowing, head bow, open mouth, leftover outline, mask edge, grey strip, extra wall fixtures, extra brackets, flag, hand, fingers, arm, person, people, silhouette, reflection of a face in the glass, ring, window frame in the foreground, door on the east wall, door next to the glass
```

#### Blok 12 — Scena 11, UJ12-13 — twarz Agi przy szybie, profil (koniec sceny) — **ZALEŻNE OD S11-D1 — wariant domyślny, plik `_DOMYSLNY`**

| Pole | Wartość |
|---|---|
| Czas klipu | 6 s |
| Plan / kamera | zbliżenie, profil, kamera od S w sali, wysokość oczu (kamera statyczna) |
| Liczba osób na klatce startowej | 1 (Aga) |
| Czy mówi w tym ujęciu | nie (usta zamknięte cały klip) |
| Okno ust w klipie | —; na klatce usta zamknięte |
| Ciągłość | prawa dłoń na szybie POZA kadrem (ramię wychodzi prawą dolną krawędzią); ekrany ciemne w tle; światło korytarza z prawej |
| Dołącz | `media/referencje/postacie/AGA_dzis34_profil_prawo.jpg`; `media/referencje/postacie/AGA_dzis34_glowny.jpg`; wynik bloku BZ2 (Twój obraz) |
| Plik wyniku | `E01_SC11_UJ12-13_start_DOMYSLNY.png` |
| Zależność | ZALEŻNE OD S11-D1 — wariant domyślny, plik `_DOMYSLNY` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, a hand-drawn anime look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080); the picture fills the whole frame edge to edge. TIME AND LIGHT: Warsaw, present day, evening; COOL colour grade: the wall screens and the laptop are switched off, the room is darker than before, its main light is the bright cool-white fluorescent light of the corridor coming through the glass wall; the dark navy-blue walls keep exactly the colour and darkness of the attached room image. CHARACTER: Aga, a woman of 34 (the same woman as in the attached Aga images, same face): dark-brown straight chin-length bob with a side-swept fringe, brown eyes; a long white doctor's coat worn open, a muted dusty-rose T-shirt under it, navy trousers, black flat shoes; a stethoscope with dark navy tubes around her neck; a blank ID badge on a lanyard clipped to the coat pocket. SHOT (START FRAME): close shot of Aga in PROFILE, facing frame-RIGHT toward the glass wall, camera inside the room to the south of her at eye level; the cool-white light of the corridor falls on her face from frame-right; behind her the dark room of the attached BZ2 image with the two switched-off wall screens, out of focus; her right arm is raised forward toward the glass and leaves the frame at the lower frame-right edge, her hand is outside the frame; her eyes are fixed on the corridor, brows slightly drawn together, a focused doctor's face. RULES: EXACTLY ONE person physically in the whole frame, each appears ONCE; the foreground stays clear and every person stays at the place given in the SHOT. All mouths CLOSED, lips together. Five fingers on each visible hand. Sides are FRAME-left / FRAME-right (the viewer's left and right). Furniture and glass are solid. Static camera, sharp image. Her gaze goes to frame-right, into the corridor.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, subtitles, user interface, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, look-alike person, bowing, head bow, open mouth, leftover outline, mask edge, grey strip, extra wall fixtures, extra brackets, flag, looking at camera, open door, warm golden light, grey walls, white walls, reflection of a face in the glass, tears, trembling lips, hand in frame, glowing screen, person in the background
```

## 6. Otwarte decyzje wpływające na obraz (z wariantem domyślnym użytym w promptach)

Numeracja S11-D… dotyczy tylko sceny 11 i jest niezależna od D… innych briefów. Kolumna „Bloki” to macierz z treści promptów, policzona skryptem i porównana z nagłówkami bloków; ta sama jest w karcie (A0.3 pkt 9), w analizie (sek. 7) i w instrukcji czatu (krok 5). **Co robić bez decyzji:** każda decyzja — generuj wariant domyślny i oznacz plik `_DOMYSLNY`. BLOKADY i „czekać” w tej scenie nie ma.

| Nr | Decyzja | Co mówią źródła | Wariant domyślny w promptach (A) | Inne warianty | Bloki |
|---|---|---|---|---|---|
| S11-D1 | Barwa sceny (RZ-05; karta sek. 5 pkt 8f) | [BEAT] L17 i A05 KL-04c: chłodna fluorescencja, ekrany głównym źródłem światła, granat tła; referencje M13 chłodne; [NOTA] L24: „Warszawa teraźniejszość … ciepła, złocista” | chłodna: ciemnogranatowa sala, zimny blask ekranów, chłodnobiały korytarz | B: ciepła, złocista — nowa wersja M13 i wszystkich klatek sali | BZ1, BZ2, BZ3, 1, 3, 5, 6, 8, 9 (start i koniec), 10, 11, 12 |
| S11-D2 | Tło gabinetu lekarza z Berlina (brak referencji miejsca; sek. 5 pkt 8g) | karta sek. 1: „neutralne, ciemne, nieostre wnętrze gabinetu wieczorem (ściana, lampa biurkowa), bez napisów, flag i logo” | ciemny, nieostry gabinet: gładka ściana, ciepła lampka przy prawej krawędzi | B: jasny szpitalny pokój lekarski; C: inne wskazane przez właściciela | BZ1, 1, 2, 4, 5, 7 (lekarz w kadrze albo na ekranie ściennym) |
| S11-D3 | Drzwi w widoku na wschód | karta sek. 1 i `glowny`: jedne drzwi w ścianie W; `widok_E`: drzwi na lewo od szyby; karta sek. 3 przy UJ12-10: „lewa krawędź, jeśli w kadrze” | jedne drzwi w ścianie W, w widoku na E poza kadrem; na lewo od szyby gładka granatowa ściana | B: drzwi jak na `widok_E` (ściana E przy szybie, zamknięte) — zmiana geografii karty sek. 1 | 9 (start i koniec) |
| S11-D4 | Q-08: kadr UJ12-08 | karta i [BEAT] 8: obraz lekarza; [ROZP] L850: kwestia lekarza na ujęciu Agi | obraz kamerki lekarza (= blok 2) | B: twarz Agi słuchającej, lekarz z offu — zmiana kadru i akcji UJ12-08, nowy prompt | 7 |
| S11-D5 | Q-09 i Q-06 | [BEAT] L93 „ze śmiechem” vs scenariusz bez śmiechu; Z08 bez mówcy | Paweł bez śmiechu; myśl „Chromosom Y…” niewypowiedziana | B: krótki śmiech / myśl szeptem z offu | — (nie zmienia klatki: usta zamknięte; tylko wideo i audio UJ12-11, -13) |
| S11-D6 | Odsłuch „wu-ha-o” (WY-03) w `E01-S07-005_v2.mp3` | `DOGRANIA_sc7_sc8_runda1.md`: „do odsłuchu WY-03”; ECHO-209 przyjął WY-03 tylko dla „XY/XX” | przyjąć nagranie `_v2` | B: nagrać ponownie (głos Liam), przeliczyć okno UJ12-08 | — (tylko audio) |

Przyjęte wcześniej (nie są otwarte): sek. 0 karty — „Akceptuję poprawki” 2026-12-05 (`docs/produkcja/wideo/DECYZJE_karty_ujec.md`): pełny kadr kamerki lekarza, rozmowa na ekranach ściennych i laptopie, drzwi zamknięte, rozłączenie kliknięciem z laptopem otwartym (Q-05 A), UJ12-04/05 jako jeden klip.

## 7. Nazwy plików i co odesłać

- **Wzór nazwy:** `E01_SC11_<oznaczenie ujęcia>_<start|koniec>_DOMYSLNY.png`, np. `E01_SC11_UJ12-01_start_DOMYSLNY.png`, `E01_SC11_UJ12-04-05_start_DOMYSLNY.png`, `E01_SC11_UJ12-10_koniec_DOMYSLNY.png`. Obrazy bazowe: `E01_SC11_BAZA_sala_rozmowa_DOMYSLNY.png`, `E01_SC11_BAZA_sala_ciemna_DOMYSLNY.png`, `E01_SC11_BAZA_korytarz_POV_DOMYSLNY.png`.
- Numer sceny w nazwie = numer w filmie (11); oznaczenie ujęcia = dawne (`UJ12-…`), bo tak działają karty i montaż (`NUMERACJA_SCEN_E01.md`). Dopisek `_DOMYSLNY` usuwa się po decyzjach zgodnych z wariantem domyślnym.
- **Format:** PNG, 16:9, pełny kadr.
- **Gdzie:** `media/grafika_wyniki/E01_sc11/` (folder powstaje przy pierwszym wgraniu) — obraz i obok raport weryfikacji tej samej nazwy `.md` (wzór: `media/grafika_wyniki/E01_sc7_sc8/`).
- **Komplet:** 3 bazowe + 12 startowych + 1 końcowa = 16 obrazów, wszystkie do zrobienia teraz w wariancie domyślnym. Przed wideo każdy przechodzi wewnętrzną kontrolę Claude (Evaluator wg `media/grafika_brief/INSTRUKCJA_WERYFIKACJI_ZDJEC.md` i `docs/produkcja/CHECKLISTY_KONTROLI_E01.md`, potem Final Control); wynik czatu to kontrola wstępna (ECHO-215, ECHO-216, ECHO-219). Uwagi wracają przez `media/grafika_brief/REJESTR_UWAG_WIDEO_DO_KLATEK.md` (ECHO-217).

## 8. Źródła tego briefu

- `docs/produkcja/wideo/KARTY_UJEC_scena7.md` (A0.1–A0.3, sek. 0–7) i `docs/produkcja/wideo/ANALIZA_gotowosci_scena11.md`.
- `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md` — SCENA 11 (dawniej 7); `docs/produkcja/ujecia/UJ12_scena7.md` (RZ-05, Q-05…Q-09).
- `docs/produkcja/NUMERACJA_SCEN_E01.md`; `autobot/DECYZJE.md` — ECHO-073…075, -081 (styl), -138, -142 (drzwi: stan jawny, klamka-dźwignia), -182 (rekwizyty), -189 (WHO), -190 (bez ukłonów), -201, -202, -215…-220.
- `docs/produkcja/pakiet/A05_biblia_lokacji.md` (KL-04c), `docs/produkcja/referencje/R01_postacie_E01_anime_spec.md`, `docs/produkcja/pakiet/A02_przewodnik_wizualny.md` (format).
- `docs/produkcja/REJESTR_BLEDOW_E01.md`, `docs/produkcja/CHECKLISTY_KONTROLI_E01.md`; oceny: `docs/produkcja/grafika/OCENA_BRIEF_GRAFIKI_sc7_sc8_r1.md`, `_r2.md`, `OCENA_PRZYGOTOWANIE_sc9_T7_r1.md`, `_r2.md`, `FC_PRZYGOTOWANIE_sc9_T7.md`, `OCENA_PRZYGOTOWANIE_sc10_P3_r1.md`…`_r3.md`, `FC_PRZYGOTOWANIE_sc10_P3.md`, `OCENA_KLATEK_sc7_sc8_r1.md`.
- Wzory struktury: `docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc9_T7.md`, `docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc10_P3.md`.
