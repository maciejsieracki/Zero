# Brief grafiki E01 — scena 10 (dawny blok P3, „Zdrada”): klatki startowe do wklejenia w czat generujący obrazy

> **ZERO-DOC-12/R1** · S10. Zachowaj pierwotne 22, jedną lampę wiszącą i widoczną tylko prawą dłoń przy zlewie w zbliżeniu. Wejście Agi od tyłu ramki, biurko nieruchome. W razie rozbieżności pierwszeństwo mają [decyzje montażowe](../../../docs/produkcja/ODCINKI_01_02_MONTAZ.md) i [testy Q01–Q15](../../../docs/produkcja/QA_ODCINKI_01_02.md). Starsze zatwierdzenia dotyczą ówczesnych wersji.


Plik dla zewnętrznego czatu generującego obrazy (albo dla własnego generowania wg ECHO-220). Ten plik nic nie generuje i nic nie kosztuje. Wariant, w którym czat sam pobiera pliki z GitHuba: `media/grafika_brief/INSTRUKCJA_DLA_CZATU_sc10.md`.

- **Wersja:** GRAF-sc10-KUCHNIA-ECHO229, runda 1 (2026-12-09). Wyzwalacz: ECHO-228 (Q43 B) i ECHO-229 (Q44 B). Zastępuje poprzednią wersję briefu w całości.
- **Scena:** scena 10 = dawny blok P3 (ujęcia `UJ11-…`, karta `docs/produkcja/wideo/KARTY_UJEC_P3.md`, nadrzędna sekcja A0.6) — wg `docs/produkcja/NUMERACJA_SCEN_E01.md`.
- **Kuchnia = kuchnia ze sceny 7** (ECHO-229): obraz M10 odbity lewo-prawo, 3 krzesła, ten sam układ; wzorzec ciągłości = przyjęte klatki sc. 7 UJ8-22, UJ8-26, UJ8-30 (sek. 1.3). Jedyna reguła odbicia: sek. 1.2.
- **Gabinet Very** (ECHO-228): najpierw 4 obrazy wzorcowe BV1–BV4 do akceptacji właściciela (sek. 8); bloki gabinetu 27–45 są **ON HOLD** bez promptów (sek. 9).
- **Liczby:** karta ma 45 ujęć (UJ11-01…44, UJ11-08 = 08a + 08b). Prompty w tym briefie: 3 obrazy bazowe kuchni (K1–K3), 4 obrazy wzorcowe gabinetu (BV1–BV4), 26 klatek startowych (bloki 1–26) i 1 klatka końcowa (blok 9, UJ11-08b). Bloki 27–45 (19 ujęć gabinetu) — ON HOLD, bez promptów.
- **Okna mowy** nie zmieniają obrazów (każda klatka startowa ma usta zamknięte, B-113, K-17). Czasy akcji i dźwięków w karcie bez zmian (zgodne z ścieżką `E01_SCENA10_dialog_v3.flac`).
- **Macierz zależności bloków** (sek. 6) jest identyczna w nagłówkach bloków, w tabeli sek. 6, w karcie A0.6 i w instrukcji czatu (krok 5). Blok dziedziczy status bloku, którego wynik dołącza.

## 0. Lekcje z paczki 01 sc. 7–8 → co zmieniono tutaj (ECHO-227, BG-07)

| # | Błąd z paczki 01 (źródło) | Co zmieniono w tym briefie (gdzie) |
|---|---|---|
| 1 | Podwójne odbicie M10: §0.6 kazał odbić „before use”, a prompty mówiły „mirrored left-to-right”; do tego „własny B2” spoza repo (`OCENA_POPRAWKI_PACZKA_01_r1.md` pkt 5) | Jedna reguła: wykonawca sam odbija M10 raz i dołącza jako `M10_mirrored.png`; każdy prompt kuchni mówi „already mirrored — use as is”; obrazy bazowe K1–K3 tylko z tego czatu (sek. 1.2, bloki K1–K3, 5–26) |
| 2 | Prompty wymagały „attached STYL frames” bez wskazania plików (`OCENA_POPRAWKI_PACZKA_01_r1.md` poz. 1) | 12 URL STYL wpisane jawnie (sek. 1.1, instrukcja krok 1); pole „Dołącz” każdego bloku wymienia STYL S01–S12 |
| 3 | Blok wstrzymany dołączał odrzuconą klatkę i nie dziedziczył jej statusu; macierz niespójna między plikami (`OCENA_POPRAWKI_PACZKA_01_r1.md` poz. 2; B-238; BG-05) | Macierz „blok → dołącza → decyzje → status” (sek. 6), ta sama w 4 miejscach, sprawdzona skryptem (diff = 0, sek. 13); blok dziedziczy status bloku, którego wynik dołącza |
| 4 | Prompty dla ujęć czekających na decyzję lub referencję trafiły do generowania (ECHO-227 pkt 3; B-238; `OCENA_POPRAWKI_PACZKA_01_r1.md` poz. 7) | Bloki gabinetu 27–45 = ON HOLD bez promptów (sek. 9); obrazy wzorcowe BV1–BV4 jako osobna sekcja do akceptacji (sek. 8) |
| 5 | Zła skala lub oś: frontalne KA zamiast bocznego KC, zbyt szeroki plan (B-227; FC P01-b UJ8-23) | Każdy blok kuchni nazywa kamerę (KA, KA bliżej, KC) i opisuje, co jest przy lewej i prawej krawędzi kadru (sek. 5.3, bloki 5–26) |
| 6 | Meble i ściany zmieniają miejsce między klatkami (B-228; kolejność kotwic V-35/V-41 w FC P01-b, P01-c) | Stała mapa kuchni z kolejnością kotwic tylnej ściany: lodówka → makatka → obrazek → włącznik → przejście → kredens, ta sama w każdym prompcie (sek. 5.3) |
| 7 | Złe liczenie rekwizytów i strona ręki (B-229) | Każdy rekwizyt z liczbą i ręką w prompcie (kubek, talerz, łyżka, garnek, chochla, ścierka, plecak); strony w układzie kadru |
| 8 | Krzesło bez siedziska i nóg, krzesło dosunięte zamiast odsuniętego (FC P01-b UJ8-23 KONIEC, UJ8-24; B-230, B-234) | W mapie kuchni: „Every chair is complete: seat, backrest and four legs”; stan krzesła wpisany w polu „Ciągłość” (bloki 9, 24) |
| 9 | Rzeczy ze stołu znikają między START i KONIEC (B-230; FC P01-c UJ8-29) | Blok 9: klatka końcowa dołącza klatkę startową i powtarza pełną listę stołu; stan stołu wieczór/noc jako stałe zdania (TABLE_EVE / TABLE_NIGHT) |
| 10 | Łyżka i pokrywka zmieniają stan lub miejsce między ujęciami (FC P01-c: łyżka UJ8-29/30, pokrywka „ujednolicić”) | Pokrywka garnka zawsze na blacie obok kuchenki (wieczór), na garnku (noc); chochla zawsze w garnku do UJ11-11 |
| 11 | Usta mówiącego za małe w kadrze dwuosobowym (FC P01-b UJ8-23, K-17; ECHO-226) | Jedyna dwójka z kwestią (blok 6, UJ11-06) ma kadr „KA bliżej” jak skorygowany UJ8-23 i Agę bokiem do kamery (usta z profilu widoczne); próg K-17 ok. 29 px wg ECHO-226; pozostałe kwestie w zbliżeniach jednoosobowych (ok. 40 px) |
| 12 | Poprawki maską zostawiały ślady i zmieniały cały kadr (B-234, B-235, B-236) | Sc. 10 nie poprawia plików paczki 01: każda klatka generowana w całości z obrazów bazowych K1–K3 |
| 13 | Status klatki mylony z podglądem; brak zapisu pliku (B-237) | Każdy blok ma jedną nazwę pliku wyniku; raport weryfikacji obok PNG (sek. 11; instrukcja krok 7–8) |
| 14 | Wiek dziecka liczbą w opisach do obrazu (ECHO-223) | Aga bez liczby lat w promptach („a young woman, a first-year university student”) |
| 15 | Negacje w promptach pozytywnych (`OCENA_POPRAWKI_PACZKA_01_r1.md` pkt 3) | Prompty pozytywne bez negacji; wszystkie zakazy wyłącznie w negative promptach (sprawdzone skryptem, sek. 13) |
| 16 | Nazwy eksportów niezgodne z §0.2 (`OCENA_POPRAWKI_PACZKA_01_r1.md` poz. 6) | Generowanie od razu 1920x1080; nazwy tylko `_start` / `_koniec` (sek. 11) |
| 17 | Krzesełko dziecięce i ukłon/„head bow” (ocena briefu sc. 7–8 r1 U2; B-193) | Krzesełko usunięte (miejsce przy tylnej ścianie: czysta podłoga); „head bow” w każdym negative |

### 0.1 Decyzje właściciela dla sceny 10 → ECHO (BG-01)

| Decyzja | Treść | Stan | ECHO |
|---|---|---|---|
| P3-D1 (Q43) | gabinet Very | obrazy wzorcowe BV1–BV4 według karty, do akceptacji właściciela; bloki 27–45 czekają | ECHO-228 |
| P3-D2 (Q44) | kuchnia sc. 10 = kuchnia sc. 7 (M10 odbity, 3 krzesła, ten sam układ) | rozstrzygnięte | ECHO-229 |
| P3-D11 (Q48) | kuchenka | elektryczna — wynika z ECHO-229 (kuchnia sc. 7 ma kuchenkę elektryczną, klatki UJ8-22/-30) | ECHO-229 |
| P3-D7 (Q46) | język rozmowy w gabinecie | po polsku; P3-015 i P3-022 dogrywane, ścieżka v4 (audio, bez wpływu na obraz) | ECHO-231 |
| P3-D3 (Q62), P3-D4 (Q68), P3-D5 (Q47), P3-D6 (Q58), P3-D12 (Q50), P3-D13 (Q64), P3-D14 (Q69), P3-STR (Q49), UJ11-36 (Q83) | decyzje nieblokujące (sek. 10) | bez odpowiedzi; arkusz `DECYZJE_DO_WLASCICIELA_sc9-12.md`: brak odpowiedzi = wariant A | **brak ECHO** — do zapisu przez orkiestratora (sek. 13, BG-01) |

## 1. Instrukcja dla właściciela (jak tego użyć)

1. **Najpierw bramka:** nic nie generujemy, dopóki tabela BG-01…BG-07 (sek. 13) nie ma TAK w każdym punkcie (ECHO-227, B-238).
2. Otwórz nowy czat. Załącz 12 klatek STYL (sek. 1.1) w dwóch wiadomościach po 6 z dopiskiem „style reference, wait”.
3. Wklej **cały blok z sekcji 2 („WKLEJ NAJPIERW”)** z obrazami postaci i miejsc wymienionymi nad nim. Czat tylko potwierdza i czeka.
4. Kolejność: bloki 1–4 (korytarz, szpara) → K1, K2, K3 → bloki 5–26 (kuchnia) → BV1–BV4 (do Twojej akceptacji). Bloki 27–45 nie są w tym briefie do wklejenia (ON HOLD) — dostaną prompty dopiero po akceptacji BV1–BV4.
5. Jedna wiadomość = jeden blok (prompt + negative prompt) z plikami z pola „Dołącz”. Po każdym obrazie kontrola (sek. 3.4; pełna: `media/grafika_brief/INSTRUKCJA_WERYFIKACJI_ZDJEC.md`). Dobry — zapisz pod nazwą z bloku i napisz „dalej”. Zły — napisz, co poprawić.
6. Gotowe pliki → `media/grafika_wyniki/E01_sc10/`; uwagi Wideo → `media/grafika_brief/REJESTR_UWAG_WIDEO_DO_KLATEK.md` (ECHO-216, ECHO-217).

### 1.1 Klatki STYL — 12 adresów (wyłącznie styl: kreska, światło, kolor)

- S01: <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/STYL/STYL_sc05_t010.5s.png>
- S02: <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/STYL/STYL_sc05_t040.0s.png>
- S03: <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/STYL/STYL_sc05_t050.0s.png>
- S04: <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/STYL/STYL_sc05_t076.0s.png>
- S05: <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/STYL/STYL_sc05_t084.0s.png>
- S06: <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/STYL/STYL_sc05_t100.0s.png>
- S07: <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/STYL/STYL_sc06_t001.5s.png>
- S08: <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/STYL/STYL_sc06_t006.0s.png>
- S09: <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/STYL/STYL_sc06_t012.0s.png>
- S10: <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/STYL/STYL_sc06_t040.0s.png>
- S11: <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/STYL/STYL_sc06_t057.0s.png>
- S12: <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/STYL/STYL_sc06_t069.0s.png>

### 1.2 Kuchnia — jedna reguła odbicia M10

Wykonawca (czat albo własne generowanie) **sam** pobiera <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_glowny.jpg>, odbija go poziomo (lewo-prawo) **jeden raz** i dołącza wynik jako `M10_mirrored.png`. Każdy prompt kuchni mówi: „the attached kitchen image M10_mirrored.png, already mirrored — use as is”. Pliku `M10_mirrored.png` nie odbija się drugi raz; innych widoków M10 i żadnego obrazu bazowego spoza tego czatu nie używa się. Kontrola po odbiciu: kuchenka z czajnikiem przy LEWEJ krawędzi, okno ze zlewem przy PRAWEJ, uchwyt lodówki przy prawej krawędzi drzwi lodówki.

### 1.3 Wzorzec ciągłości kuchni — przyjęte klatki sceny 7

Tylko jako wzór pokoju (ściana z kuchenką, półka, lodówka, makatka, obrazek, kolor i światło). Vera ma na nich ok. 35 lat i inny strój — twarzy, wieku, stroju i łyżki nie kopiujemy.

| Klatka | Status | Kamera | URL |
|---|---|---|---|
| UJ8-22 | FC P01-b: PRZYJĘTA (`docs/produkcja/grafika/FC_KLATEK_sc7_sc8_P01_b.md`) | KC (plan średni, Vera przy kuchence) | <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-22_start.png> |
| UJ8-26 | FC P01-c: PRZYJĘTA (`docs/produkcja/grafika/FC_KLATEK_sc7_sc8_P01_c.md`) | KC bliżej (zbliżenie Very, tło półka i lodówka) | <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-26_start.png> |
| UJ8-30 | FC P01-c: PRZYJĘTA (`docs/produkcja/grafika/FC_KLATEK_sc7_sc8_P01_c.md`) | KC (plan średni, szerszy niż UJ8-26) | <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-30_start.png> |

## 2. WKLEJ NAJPIERW (instrukcja dla czatu)

Dołącz do tej wiadomości: obrazy główne postaci <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_glowny.jpg>, <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_P3_19_glowny.jpg>, <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DABROWSKI_P3_55_glowny.jpg>, <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DOKTORANTKA_P3_27_glowny.jpg> oraz miejsca <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M03_UW_KORYTARZ_WYDZIALU_glowny.jpg>, <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M04_UW_GABINET_DABROWSKIEGO_glowny.jpg>, <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/blokP1/klatki/UJ3-01_start_v3.jpg> i zrobiony przez siebie `M10_mirrored.png` (sek. 1.2). Jeśli czat przyjmuje mniej obrazów w jednej wiadomości, dołącz je w kilku wiadomościach z dopiskiem „reference, wait”.

```text
First I attached the 12 STYL frames: they are frames from finished scenes of this series and they are the style
reference for every image you make, ONLY for the drawing style, light and colour (line art, shading, palette). Faces,
ages, places, mouths and props come only from the character and place images I attach with each block.
You are helping me produce START FRAMES (single still images) for an animated mini-series. Each frame is the first
frame of a short video clip that a separate video generator will animate later, so every image must be a clean, calm,
consistent film frame.

PROJECT: an anime mini-series, episode E01, scene 10: Warsaw, about 15 years ago (a flashback). Three places:
- a university faculty corridor and, seen through a door gap, Marek's office (daytime): Vera, a middle-aged woman, walks past and
  sees her husband Marek, a grey-haired middle-aged man, too close to a young doctoral student;
- the family kitchen in the evening (Vera and her grown-up daughter Aga, a first-year student) and late the same night
  (Vera and Marek). It is the SAME kitchen as in scene 7: the M10 kitchen image mirrored left-to-right, three chairs.
  I attach it as M10_mirrored.png: it is already mirrored, use it as is;
- Vera's university office a few weeks later (only the four base images BV1-BV4 for now).
The character images I attach: Vera in middle age, Aga as a young adult in this scene, Marek, grey-haired, and a young
doctoral student. The series also has younger and older versions of Vera and Marek from other scenes, and Aga as a
small child and as an adult in the present day: use only the scene-10 images I attach.

STYLE (always): modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime
background art like a feature-film anime, natural semi-realistic proportions, muted natural colours, painted look.
Keep exactly the drawing style, faces, hair and clothes of the character reference images I attach.
FORMAT (always): landscape 16:9 widescreen, 1920x1080, the picture fills the whole frame. If 16:9 is impossible, tell me.

RULES (always): plain unmarked surfaces where text could appear; exactly the number of people I give for the whole
frame, each once, the space near the camera clear; mouths closed; five fingers per hand; upright posture (the story is
set in Poland); everyone looks at what the block names; left and right are FRAME-left / FRAME-right; exactly the prop
counts I give; static camera, crisp focus.

WORKFLOW: I send one numbered block at a time with the files to attach. Generate exactly ONE image per message. Under
the image write the file name given in the block and one line on anything that differs from the prompt. Then WAIT for
my word "dalej" (= next). If I ask for a fix, change only what I point out and keep everything else identical.
Make only blocks whose status is GOTOWY or WZORZEC DO AKCEPTACJI. Blocks 27-45 are ON HOLD and have no prompt yet.
While a decision listed in a block is still open, add _DOMYSLNY to the file name before .png.
Reply now only with: "Ready. Waiting for block 1."
```

## 3. Styl, format, paleta, światło i zakazy (dla właściciela)

### 3.1 Styl
- **Anime / manga japońska**, jak cała produkcja (ECHO-073, -074, -075, -081); blok stylu z `docs/produkcja/referencje/R01_postacie_E01_anime_spec.md` sek. 2 i `docs/produkcja/referencje/R02_miejsca_E01_sc1-10_anime_spec.md`.
- **STYL = tylko styl** (sek. 1.1): wzór kreski, światła i koloru — nie twarzy, wieku, ust ani rekwizytów.
- Ciągłość korytarza i drzwi: zaakceptowane klatki sceny 5 `media/blokP1/klatki/UJ3-01_start_v3.jpg`, `media/blokP1/klatki/UJ3-10_start.jpg` (ECHO-142, ECHO-144). Ciągłość kuchni: sek. 1.3.

### 3.2 Format
- **16:9, 1920×1080, pełny kadr, bez pasów i ramek** (A02 sek. 1; B-103; K-14). Jeden obraz = jedna klatka startowa (albo końcowa) jednego klipu; kamera statyczna.

### 3.3 Paleta i światło
| Miejsce | Pora | Światło i paleta | Źródło |
|---|---|---|---|
| Korytarz (UJ11-01, -03, -04) | dzień | światło dzienne z okien + świetlówki | karta sek. 1 |
| Gabinet Marka przez szparę (UJ11-02) | dzień | okno na wprost, ciepła lampka | karta sek. 1; `UJ3-10_start.jpg` |
| Kuchnia wieczorem (UJ11-05…15) | wieczór | ciepłe światło lampy sufitowej, granatowe okno nad zlewem | karta sek. 1, A0.6 |
| Kuchnia nocą (UJ11-16…25) | noc | przygaszona lampa, czarne okno ze światłami miasta | karta sek. 1, A0.6 |
| Gabinet Very (BV1–BV4; UJ11-26…44) | „kilka tygodni później”, dzień | zimne, puste światło | karta sek. 1 (BEAT L17) |
| Całość | ok. 15 lat temu | lekko wyblakłe; w promptach wyłącznie „about 15 years ago” | ECHO-150, B-180 |

### 3.4 Zakazy i wymagania (w promptach pozytywnie, zakazy w negative)
- Brak tekstu, cyfr, logo (B-045, B-152, K-13); napis „WARSAW. 15 YEARS AGO” dodaje montaż (ECHO-152).
- Liczba osób na całym kadrze klatki startowej, każda raz; nikt przy obiektywie (B-006…B-008, K-03).
- Usta zamknięte na każdej klatce (B-113, K-17). Pięć palców (B-017, K-05). Bez ukłonów, „head bow” w każdym negative (ECHO-190, B-193).
- Strony w układzie kadru (K-27). Oś: korytarz i gabinet — Vera z LEWEJ; **kuchnia — strona kuchenki = LEWA, strona okna i zlewu = PRAWA, jak w sc. 7** (wieczór: Aga LEWA, Vera PRAWA; noc: Vera LEWA, Marek PRAWY) — karta A0.6.
- Rekwizyty liczone wprost (ECHO-182; K-25, K-26). Strój z referencji P3 (B-004, K-01). Wiek Agi bez liczby (ECHO-223).
- Drzwi korytarza: zawiasy po lewej, klamka-dźwignia po prawej, szybka matowa, bez tablic (ECHO-138, ECHO-142).
- Bez łez (UJ11-03, -17, -39, -42 — „bez dramatyzmu”).

**Szybka kontrola każdego obrazu:** 16:9 bez pasów; liczba osób; twarz, wiek i strój jak na referencji P3; usta zamknięte; rekwizyty — liczba, ręka, miejsce; strony; kuchnia jak w sc. 7 (kuchenka z lewej, okno ze zlewem z prawej, stół z 3 krzesłami z prawej, kolejność kotwic tylnej ściany); brak krzesełka dziecięcego; brak tekstu; brak ukłonu.

## 4. Karty postaci (stan w TEJ scenie)

| Postać | Wygląd (do promptu) | Rekwizyty | Miejsce w kadrze | Referencje |
|---|---|---|---|---|
| **Vera** (ok. 49) | jasny blond z siwymi pasmami, niski kok; czarny żakiet, kremowa bluzka, czarne spodnie, czarne płaskie buty (P3-D5: kolor włosów jak referencja) | korytarz: 1 teczka (LEWA ręka); kuchnia wieczorem: 1 biały kubek (obie dłonie, nigdy nie pije) | korytarz LEWA; kuchnia wieczorem PRAWA (tylne krzesło przed kredensem), nocą LEWA (to samo krzesło, Marek przy zlewie dalej w prawo) | <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_glowny.jpg>, <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_3_4_lewo.jpg>, <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg>, <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_tyl.jpg> |
| **Aga** (dorosła córka; wieku nie podajemy liczbą w promptach) | ciemnobrązowy bob do brody; szarobrązowy sweter, dżinsy, białe tenisówki | UJ11-05: 1 plecak (PRAWE ramię, potem na podłodze przy przejściu); od UJ11-11: 1 łyżka (PRAWA ręka) | kuchnia LEWA (lodówka, kuchenka, lewe krzesło od strony przejścia) | <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_P3_19_glowny.jpg>, <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_P3_19_3_4_prawo.jpg>, <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg>, <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_P3_19_tyl.jpg> |
| **Marek Dąbrowski** (ok. 55) | krótkie siwe włosy; granatowy sweter w serek na kremowej koszuli, szarobrązowe spodnie (P3-D6) | puste ręce; nocą dłonie na krawędzi zlewu | PRAWA (szpara; zlew pod oknem) | <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DABROWSKI_P3_55_glowny.jpg>, <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DABROWSKI_P3_55_3_4_lewo.jpg>, <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DABROWSKI_P3_55_tyl.jpg> |
| **Doktorantka** (ok. 27) | proste popielatoblond włosy do ramion; kremowa lniana bluzka ze stójką | brak | tylko UJ11-02, w szparze; Very nie ma w kadrze | <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DOKTORANTKA_P3_27_glowny.jpg>, <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DOKTORANTKA_P3_27_3_4_prawo.jpg> |

**Referencje innego wieku — nie dołączać:** `VERA_P1_24_*`, `VERA_P2_35_*`, `VERA_P4_52_*`, `VERA_dzis64_*`, `AGA_dzis34_*`, `DABROWSKI_P1_30_*`, `DABROWSKI_P2_41_*`. Klatki STYL, sceny 5 i sceny 7 (sek. 1.3) — tylko styl i miejsce.

## 5. Karty lokacji

### 5.1 Korytarz wydziału (bloki 1, 3, 4)
- Referencje: <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M03_UW_KORYTARZ_WYDZIALU_glowny.jpg>, <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M03_UW_KORYTARZ_WYDZIALU_widok_W.jpg> (okna — tło bloku 3); drzwi wg <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/blokP1/klatki/UJ3-01_start_v3.jpg>. Na M03 `glowny` najbliższe drzwi mają tablicę korkową — w tej scenie jej nie ma (ECHO-142).
- Okna na LEWEJ ścianie, drzwi gabinetów na PRAWEJ (ciemne drewno, matowa szybka, zawiasy po lewej, klamka-dźwignia po prawej, otwierane do środka). Drzwi Marka: drugie po prawej (P3-D3), uchylone ok. 25 cm, szpara po stronie klamki.

### 5.2 Gabinet Marka przez szparę (blok 2)
- Referencje: <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M04_UW_GABINET_DABROWSKIEGO_glowny.jpg>, <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M04_UW_GABINET_DABROWSKIEGO_widok_N.jpg>, <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/blokP1/klatki/UJ3-10_start.jpg>. Okno na wprost, biurko w poprzek, zielony fotel, tablica na lewej ścianie, regały na prawej; bez zmian po 25 latach (P3-D4). Skrzydło drzwi LEWE ok. 55 % kadru.

### 5.3 Kuchnia (bloki K1–K3, 5–26) — układ ze sceny 7 (ECHO-229)
- **Obraz bazowy:** `M10_mirrored.png` (sek. 1.2); wzorzec ciągłości: UJ8-22, UJ8-26, UJ8-30 (sek. 1.3). Mapa = karta P2 (sc. 7) sek. 1 „Kuchnia (M10)” i karta P3 A0.6.
- **Mapa (w kadrze KA, po odbiciu):** z lewej kuchenka **elektryczna** (płyty, pokrętła na tylnym panelu; 1 garnek, czajnik; pokrywka garnka na blacie), nad nią półka z deską i miską, obok blat z szufladami; w głębi z lewej kremowa lodówka (uchwyt przy PRAWEJ krawędzi drzwi, zawiasy po lewej → drzwi otwierają się w LEWO, w stronę blatu); tylna ściana od lewej: makatka, obrazek, włącznik, **otwarte przejście bez skrzydła** do korytarzyka (drzwi w głębi korytarzyka ZAMKNIĘTE), kredens; prawa ściana: okno z firanką, zlew w szafce, kosz; na środku dywanik; z prawej okrągły stół z **3 krzesłami** (lewe — od strony przejścia, tylne — przed kredensem, przednie prawe — przy zlewie).
- **Krzesełko dziecięce:** w sc. 10 go nie ma (Aga jest dorosła); w jego miejscu przy tylnej ścianie czysta podłoga.
- **Miejsca:** Vera — tylne krzesło (wieczorem i nocą); Aga — lewe krzesło; przednie prawe krzesło puste. Wieczorem na stole: kubek Very przy tylnym miejscu, pusty talerz i łyżka Agi przy lewym, podstawka na środku; ścierka na blacie przy kuchence (do UJ11-08b), potem na stole obok garnka (P3-D13). Nocą stół pusty, garnek z pokrywką na kuchence, kran zakręcony.
- **Kamery:** **KA** — plan ogólny jak `M10_mirrored.png` (bloki K1, K3, 5, 9, 17); **KA bliżej** (bloki 6, 24; jak skorygowany kadr UJ8-23 sc. 7); **KA nisko** (blok 16); **KC** — od stołu na kuchenkę, jak UJ8-22/UJ8-30 (bloki K2, 8); zbliżenia od strony KA z tłem: Vera — kredens i okno; Aga — tylna ściana z przejściem; Marek — czarne okno.
- **Oś (jak sc. 7):** strona kuchenki = LEWA, strona okna i zlewu = PRAWA. Wieczór: Aga LEWA, Vera PRAWA; Vera patrzy w LEWO, Aga w PRAWO. Noc: Vera LEWA, Marek PRAWY (zlew); Vera patrzy w PRAWO, Marek po odwróceniu w LEWO.
- **Wolna podłoga (sc. 7):** od przejścia wzdłuż tylnej ściany do lodówki; od kuchenki przez dywanik do stołu (ok. 3 kroki); od tylnego krzesła w lewo, za lewym krzesłem, do przejścia (ok. 2 m).

### 5.4 Gabinet Very (BV1–BV4; bloki 27–45 ON HOLD)
- Referencji w repo brak — powstają jako obrazy wzorcowe BV1–BV4 według karty (ECHO-228), sek. 8. Układ: lewa ściana — ramki ze zdjęciami i półka z książkami; biurko w poprzek; jedno drewniane krzesło przy prawym końcu biurka; prawa ściana — drzwi otwarte do środka, skrzydło przy ścianie; pudło A (otwarte) na lewym końcu biurka, pudło B (zaklejone) i 1 walizka pod lewą ścianą; **tylna ściana gładka, bez okna** (ECHO-228).
- Ramki (P3-D12, wariant A): BV1 „przed” — 3 ramki; BV2 „w trakcie” — 1 ramka + 2 jaśniejsze prostokąty.

## 6. Macierz zależności bloków

Kolumny: blok · ujęcie · dołącza (wyniki innych bloków z tego czatu) · decyzje otwarte · status. Statusy: **GOTOWY** — do generowania po przejściu bramki (sek. 13); **WZORZEC DO AKCEPTACJI** — do generowania, wynik musi zaakceptować właściciel, zanim cokolwiek go dołączy; **ON HOLD** — bez promptu, nie generować. Blok dziedziczy status bloku, którego wynik dołącza. Ta sama tabela jest w nagłówkach bloków (sek. 7–9), w karcie `KARTY_UJEC_P3.md` A0.6 i w instrukcji czatu (krok 5).

| Blok | Ujęcie | Dołącza (wyniki bloków) | Decyzje otwarte | Status |
|---|---|---|---|---|
| K1 | — | — | — | GOTOWY |
| K2 | — | K1 | — | GOTOWY |
| K3 | — | K1 | — | GOTOWY |
| BV1 | — | — | P3-D12 | WZORZEC DO AKCEPTACJI |
| BV2 | — | BV1 | P3-D12 | WZORZEC DO AKCEPTACJI |
| BV3 | — | BV1, BV2 | P3-D12 | WZORZEC DO AKCEPTACJI |
| BV4 | — | BV1, BV2 | P3-D12 | WZORZEC DO AKCEPTACJI |
| 1 | UJ11-01 | — | P3-D3, P3-D5 | GOTOWY |
| 2 | UJ11-02 | — | P3-D4, P3-D6 | GOTOWY |
| 3 | UJ11-03 | — | P3-D3, P3-D5 | GOTOWY |
| 4 | UJ11-04 | — | P3-D3, P3-D5 | GOTOWY |
| 5 | UJ11-05 | K1 | P3-D5, P3-STR | GOTOWY |
| 6 | UJ11-06 | K1 | P3-D5, P3-STR | GOTOWY |
| 7 | UJ11-07 | K1 | P3-D5, P3-STR | GOTOWY |
| 8 | UJ11-08a | K2 | P3-STR | GOTOWY |
| 9 | UJ11-08b | K1 | P3-D5, P3-D13, P3-STR | GOTOWY |
| 10 | UJ11-09 | K1 | P3-STR | GOTOWY |
| 11 | UJ11-10 | K1 | P3-D5, P3-STR | GOTOWY |
| 12 | UJ11-11 | K1 | P3-D13, P3-STR | GOTOWY |
| 13 | UJ11-12 | K1 | P3-D5, P3-STR | GOTOWY |
| 14 | UJ11-13 | K1 | P3-STR | GOTOWY |
| 15 | UJ11-14 | K1 | P3-D5, P3-STR | GOTOWY |
| 16 | UJ11-15 | K1 | P3-D5, P3-D13, P3-STR | GOTOWY |
| 17 | UJ11-16 | K3 | P3-D5, P3-D6, P3-STR | GOTOWY |
| 18 | UJ11-17 | K3 | P3-D5, P3-STR | GOTOWY |
| 19 | UJ11-18 | K3 | P3-D6 | GOTOWY |
| 20 | UJ11-19 | K3 | P3-D5, P3-STR | GOTOWY |
| 21 | UJ11-20 | K3 | P3-D6 | GOTOWY |
| 22 | UJ11-21 | K3 | P3-D6 | GOTOWY |
| 23 | UJ11-22 | K3 | P3-D5, P3-STR | GOTOWY |
| 24 | UJ11-23 | K3 | P3-D5, P3-STR | GOTOWY |
| 25 | UJ11-24 | K3 | P3-D6 | GOTOWY |
| 26 | UJ11-25 | K3 | — | GOTOWY |
| 27 | UJ11-26 | BV1 | P3-D5, P3-D12, P3-STR | ON HOLD |
| 28 | UJ11-27 | BV1 | P3-D5, P3-D12, P3-D14, P3-STR | ON HOLD |
| 29 | UJ11-28 | BV3 | P3-D12, P3-STR | ON HOLD |
| 30 | UJ11-29 | BV3 | P3-D12, P3-STR | ON HOLD |
| 31 | UJ11-30 | BV2 | P3-D5, P3-D12, P3-STR | ON HOLD |
| 32 | UJ11-31 | BV3 | P3-D12, P3-STR | ON HOLD |
| 33 | UJ11-32 | BV2 | P3-D5, P3-D12, P3-STR | ON HOLD |
| 34 | UJ11-33 | BV3 | P3-D12, P3-STR | ON HOLD |
| 35 | UJ11-34 | BV2 | P3-D5, P3-D12, P3-STR | ON HOLD |
| 36 | UJ11-35 | BV4 | P3-D5, P3-D12, P3-STR | ON HOLD |
| 37 | UJ11-36 | BV4 | P3-D12, P3-STR, Q83 | ON HOLD |
| 38 | UJ11-37 | BV2 | P3-D5, P3-D12, P3-STR | ON HOLD |
| 39 | UJ11-38 | BV3 | P3-D12, P3-STR | ON HOLD |
| 40 | UJ11-39 | BV2 | P3-D5, P3-D12, P3-STR | ON HOLD |
| 41 | UJ11-40 | BV4 | P3-D5, P3-D12, P3-STR | ON HOLD |
| 42 | UJ11-41 | BV3 | P3-D12, P3-STR | ON HOLD |
| 43 | UJ11-42 | BV2 | P3-D5, P3-D12, P3-STR | ON HOLD |
| 44 | UJ11-43 | BV4 | P3-D5, P3-D12, P3-STR | ON HOLD |
| 45 | UJ11-44 | BV2, BV4 | P3-D5, P3-D12, P3-STR | ON HOLD |

## 7. Bloki gotowe do wklejania (status GOTOWY)

Każdy blok jest samodzielny (styl, format, światło, miejsce, postacie, zasady). Kolejność: 1–4, K1–K3, 5–26.

### 7.1 Korytarz i szpara (bloki 1–4)

#### Blok 1 — UJ11-01 — korytarz, Vera idzie z teczką

**Zależności:** blok: 1 · ujęcie: UJ11-01 · dołącza: — · decyzje: P3-D3, P3-D5 · status: GOTOWY

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | ogólny od tyłu |
| Kamera / kąt | wysokość oczu; w klipie powolna jazda za Verą |
| Kto w kadrze i co robi | Vera tyłem, idzie środkiem korytarza |
| Czy mówi | nie |
| Ciągłość | teczka w LEWEJ ręce; drzwi Marka uchylone, reszta zamknięta |
| Liczba osób na klatce startowej | 1 |
| Dołącz | 12 klatek STYL S01–S12 (URL w sek. 1.1); <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M03_UW_KORYTARZ_WYDZIALU_glowny.jpg>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/blokP1/klatki/UJ3-01_start_v3.jpg>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_tyl.jpg>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_glowny.jpg> |
| Plik wyniku | `E01_SC10_UJ11-01_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 15 years ago, daytime: daylight through the corridor windows plus fluorescent ceiling lights; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: the long university faculty corridor (the same corridor as in the attached corridor images): tall windows along the whole frame-LEFT wall with radiators under them; a row of identical dark-wood office doors along the frame-RIGHT wall, each with a small frosted glass pane in its upper part, hinges on the LEFT side and a lever handle on the RIGHT side of each door as seen from the corridor, the doors open into the offices; each door leaf is plain dark wood with a clean surface; a door in the far end wall; pale tiled floor, an open, clear corridor; fluorescent ceiling lights. Counting from the camera, the SECOND door on the frame-right wall (Marek's office) stands AJAR, opened INTO the office by roughly 25 cm; the gap is on its handle side (the door edge nearer to the camera), warm lamp light falls out through the gap; every other door is CLOSED. CHARACTERS: Vera, a middle-aged woman (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, a bare natural face; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; bare ears, neck and hands. SHOT (START FRAME): wide shot from behind at eye level, looking down the corridor: Vera seen from behind in the middle of the corridor, slightly left of centre, walking away from the camera at a calm, even pace, exactly ONE dark leather briefcase in her LEFT hand, arm lowered; the first door on the frame-right wall (nearest) is closed, the second one ahead is ajar as described; the rest of the corridor is empty. RULES: EXACTLY ONE person in the whole frame, appearing ONCE; the space near the camera is clear; mouths closed, lips together; five fingers on each visible hand; upright posture; every person looks at the people and things named in the SHOT; sides given as frame-left / frame-right (the viewer's left and right); solid furniture and doors; papers, book spines, signs and labels show plain unmarked texture; static camera, crisp focus.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, head bow, open mouth, looking at camera, motion blur, notice board on a door, papers on doors, round door knob, other open door, people in the corridor, running
```

#### Blok 2 — UJ11-02 — przez szparę: Marek i doktorantka

**Zależności:** blok: 2 · ujęcie: UJ11-02 · dołącza: — · decyzje: P3-D4, P3-D6 · status: GOTOWY

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | zbliżony (POV Very) |
| Kamera / kąt | statyczna, przez szparę drzwi |
| Kto w kadrze i co robi | Marek siedzi za biurkiem, doktorantka pochylona obok |
| Czy mówi | nie (szept bez słów od 1,0 s) |
| Ciągłość | 1 kartka na biurku; dłoń Marka na blacie (na ramieniu dopiero od 3,0 s w klipie); Very nie ma |
| Liczba osób na klatce startowej | 2 |
| Dołącz | 12 klatek STYL S01–S12 (URL w sek. 1.1); <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M04_UW_GABINET_DABROWSKIEGO_glowny.jpg>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M04_UW_GABINET_DABROWSKIEGO_widok_N.jpg>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/blokP1/klatki/UJ3-10_start.jpg>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DABROWSKI_P3_55_glowny.jpg>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DOKTORANTKA_P3_27_glowny.jpg>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DOKTORANTKA_P3_27_3_4_prawo.jpg> |
| Plik wyniku | `E01_SC10_UJ11-02_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 15 years ago, daytime: daylight from the office window and a warm desk lamp; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: Marek's university office (the same office as in the attached office images: window straight ahead, a wooden desk across the room in front of the window with a desk lamp, binders and papers, a green office chair behind the desk with its back to the window, a blackboard on the left wall, bookshelves on the right wall). CHARACTERS: Marek, a grey-haired middle-aged man (the same man as in the attached Marek P3 images, same face): angular face with a strong brow line, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short neat grey hair; a navy V-neck sweater over a cream collared shirt, grey-brown trousers, dark-brown shoes; bare hands. And the doctoral student, a young woman (the same woman as in the attached doctoral-student images, same face): bright face, narrow chin, light eyes; straight ash-blond shoulder-length hair; a cream linen blouse with a band collar, sleeves rolled up; black trousers. SHOT (START FRAME, point of view through a door gap): the LEFT 55 percent of the frame is the inner face of the dark wooden door leaf standing ajar at an angle, softly out of focus (a plain wooden surface); at the RIGHT edge a thin door jamb; through the gap in between we see the office: Marek sits behind the desk on the green chair, facing the camera in a 3/4 view, in the right part of the gap; the doctoral student stands at his RIGHT side (the left part of the gap), leaning over the desk, her LEFT palm on the desktop, too close to him; both look down at exactly ONE sheet of paper on the desk; both of Marek's hands rest on the desk; both keep their eyes on the paper. RULES: EXACTLY TWO people in the whole frame, each appearing ONCE; the space near the camera is clear; mouths closed, lips together; five fingers on each visible hand; upright posture; every person looks at the people and things named in the SHOT; sides given as frame-left / frame-right (the viewer's left and right); solid furniture and doors; papers, book spines, signs and labels show plain unmarked texture; static camera, crisp focus.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, head bow, open mouth, looking at camera, motion blur, kiss, hand on her shoulder, door leaf on the right side, blond woman in the foreground, readable paper, Vera
```

#### Blok 3 — UJ11-03 — twarz Very

**Zależności:** blok: 3 · ujęcie: UJ11-03 · dołącza: — · decyzje: P3-D3, P3-D5 · status: GOTOWY

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | zbliżenie (od piersi) |
| Kamera / kąt | statyczna |
| Kto w kadrze i co robi | Vera patrzy w prawo na szparę (poza kadrem) |
| Czy mówi | nie |
| Ciągłość | sama w kadrze; tło: okna korytarza |
| Liczba osób na klatce startowej | 1 |
| Dołącz | 12 klatek STYL S01–S12 (URL w sek. 1.1); <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_glowny.jpg>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M03_UW_KORYTARZ_WYDZIALU_widok_W.jpg> |
| Plik wyniku | `E01_SC10_UJ11-03_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 15 years ago, daytime: daylight through the corridor windows plus fluorescent ceiling lights; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: the long university faculty corridor (the same corridor as in the attached corridor images): tall windows along the whole frame-LEFT wall with radiators under them; a row of identical dark-wood office doors along the frame-RIGHT wall, each with a small frosted glass pane in its upper part, hinges on the LEFT side and a lever handle on the RIGHT side of each door as seen from the corridor, the doors open into the offices; each door leaf is plain dark wood with a clean surface; a door in the far end wall; pale tiled floor, an open, clear corridor; fluorescent ceiling lights. Counting from the camera, the SECOND door on the frame-right wall (Marek's office) stands AJAR, opened INTO the office by roughly 25 cm; the gap is on its handle side (the door edge nearer to the camera), warm lamp light falls out through the gap; every other door is CLOSED. CHARACTERS: Vera, a middle-aged woman (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, a bare natural face; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; bare ears, neck and hands. SHOT (START FRAME): close-up of Vera from the chest up, 3/4 view, looking frame-RIGHT (toward the door gap, off-frame), stone-faced, still, dry eyes; behind her the corridor windows, softly out of focus; the foreground is open air. RULES: EXACTLY ONE person in the whole frame, appearing ONCE; the space near the camera is clear; mouths closed, lips together; five fingers on each visible hand; upright posture; every person looks at the people and things named in the SHOT; sides given as frame-left / frame-right (the viewer's left and right); solid furniture and doors; papers, book spines, signs and labels show plain unmarked texture; static camera, crisp focus.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, head bow, open mouth, looking at camera, motion blur, tears, grimace, door in the foreground
```

#### Blok 4 — UJ11-04 — Vera idzie dalej

**Zależności:** blok: 4 · ujęcie: UJ11-04 · dołącza: — · decyzje: P3-D3, P3-D5 · status: GOTOWY

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | średni od tyłu |
| Kamera / kąt | statyczna, ok. 3 m za Verą, wysokość oczu |
| Kto w kadrze i co robi | Vera stoi tyłem przy szparze, zaraz rusza |
| Czy mówi | nie |
| Ciągłość | teczka w LEWEJ ręce; drzwi uchylone, szpara pusta |
| Liczba osób na klatce startowej | 1 |
| Dołącz | 12 klatek STYL S01–S12 (URL w sek. 1.1); <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M03_UW_KORYTARZ_WYDZIALU_glowny.jpg>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/blokP1/klatki/UJ3-01_start_v3.jpg>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_tyl.jpg> |
| Plik wyniku | `E01_SC10_UJ11-04_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 15 years ago, daytime: daylight through the corridor windows plus fluorescent ceiling lights; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: the long university faculty corridor (the same corridor as in the attached corridor images): tall windows along the whole frame-LEFT wall with radiators under them; a row of identical dark-wood office doors along the frame-RIGHT wall, each with a small frosted glass pane in its upper part, hinges on the LEFT side and a lever handle on the RIGHT side of each door as seen from the corridor, the doors open into the offices; each door leaf is plain dark wood with a clean surface; a door in the far end wall; pale tiled floor, an open, clear corridor; fluorescent ceiling lights. Counting from the camera, the SECOND door on the frame-right wall (Marek's office) stands AJAR, opened INTO the office by roughly 25 cm; the gap is on its handle side (the door edge nearer to the camera), warm lamp light falls out through the gap; every other door is CLOSED. CHARACTERS: Vera, a middle-aged woman (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, a bare natural face; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; bare ears, neck and hands. SHOT (START FRAME): medium shot from behind, static camera in the corridor about 3 m behind Vera at eye level: Vera stands with her back to the camera (seen from the knees up) next to the ajar door, the gap at her right; exactly ONE dark leather briefcase in her LEFT hand; the gap shows only warm light; the corridor ahead is empty. RULES: EXACTLY ONE person in the whole frame, appearing ONCE; the space near the camera is clear; mouths closed, lips together; five fingers on each visible hand; upright posture; every person looks at the people and things named in the SHOT; sides given as frame-left / frame-right (the viewer's left and right); solid furniture and doors; papers, book spines, signs and labels show plain unmarked texture; static camera, crisp focus.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, head bow, open mouth, looking at camera, motion blur, person in the door gap, other open door, people in the corridor
```

### 7.2 Obrazy bazowe kuchni (K1–K3)

#### Blok K1 — kuchnia wieczorem, kamera KA (obraz bazowy)

**Zależności:** blok: K1 · ujęcie: — · dołącza: — · decyzje: — · status: GOTOWY

| Pole | Wartość |
|---|---|
| Plan | ogólny kuchni, KA (jak `M10_mirrored.png`) |
| Pora | wieczór |
| Liczba osób | 0 |
| Ciągłość | kubek przy tylnym krześle; pusty talerz i łyżka przy lewym krześle; podstawka na środku; ścierka na blacie; garnek i chochla na kuchence, kuchenka wyłączona; lodówka zamknięta; 3 krzesła dosunięte |
| Dołącz | 12 klatek STYL S01–S12 (URL w sek. 1.1); M10_mirrored.png (zrób sam, sek. 1.2); <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-22_start.png>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-26_start.png>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-30_start.png> |
| Plik wyniku | `E01_SC10_BAZA_kuchnia_wieczor_KA.png` |

Prompt — obraz bazowy:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 15 years ago, evening: warm light from the kitchen ceiling lamp; the window shows a dark-blue evening sky; colour grade slightly faded and desaturated, like the other flashback scenes of this series. THE KITCHEN (the attached kitchen image M10_mirrored.png, already mirrored — use as is; the same kitchen as in the attached scene-7 frames UJ8-22, UJ8-26 and UJ8-30; layout fixed for the whole scene): at the LEFT an electric stove with round coil hotplates and control knobs on its back panel, with exactly ONE cream pot and a black kettle on it, the pot's lid lying on the counter next to the stove; above it a small wall shelf with a cutting board and a bowl; next to the stove a wooden counter with drawers; further back on the left a cream refrigerator with its handle on the RIGHT edge of its door and its hinges on the left edge; on the back wall, from left to right: a round red woven wall hanging, a small framed landscape picture, a light switch, an open doorway with a plain wooden frame and a short hallway behind it whose far door is CLOSED, then a tall wooden dresser; on the right wall a window with a net curtain and dark side curtains, a sink cabinet under it and a small metal bin; a striped rug in the middle of the floor; at the RIGHT a round wooden table with exactly THREE wooden chairs: the left chair on the doorway side, the back chair in front of the dresser, the front-right chair nearest the sink. Along the back wall, between the refrigerator and the doorway, the wooden floor is clear and open. Every chair is complete: seat, backrest and four legs standing on the floor. CAMERA KA: wide view of the whole kitchen from the front, the same direction and height as the attached kitchen image M10_mirrored.png: the stove fully in frame at the left, the back wall with the doorway in the middle, the round table at the right. TASK: redraw the attached kitchen image M10_mirrored.png (already mirrored — use as is) as the evening version of the same kitchen, the same camera, furniture, materials and drawing style; match the stove wall, shelf, refrigerator, wall hanging and picture to the attached scene-7 frames UJ8-22, UJ8-26 and UJ8-30 (use those frames only for the room). Evening light. The floor along the back wall between the refrigerator and the doorway is clear wooden floor. ON THE TABLE: exactly ONE white mug at the back place (in front of the back chair), exactly ONE empty deep plate with exactly ONE spoon beside it at the left place (in front of the left chair), exactly ONE round wooden trivet in the centre. Exactly ONE folded dish towel lies on the counter next to the stove. Exactly ONE ladle stands in the pot on the stove. The stove is switched off; the refrigerator door is closed; all three chairs pushed in. An empty kitchen, ready for the scene. RULES: an empty scene: the whole frame shows only the place and its objects; the space near the camera is clear; sides given as frame-left / frame-right (the viewer's left and right); solid furniture and doors; papers, book spines, signs and labels show plain unmarked texture; static camera, crisp focus.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, head bow, open mouth, looking at camera, motion blur, people, person, hands, reflection of a person, shadow of a person, child high chair, fourth chair, second pot, second mug, open hallway door, wooden door in the kitchen wall, open refrigerator, flame
```

#### Blok K2 — kuchnia wieczorem, kamera KC — od stołu na kuchenkę (obraz bazowy)

**Zależności:** blok: K2 · ujęcie: — · dołącza: K1 · decyzje: — · status: GOTOWY

| Pole | Wartość |
|---|---|
| Plan | średni, KC (jak przyjęte UJ8-22 i UJ8-30) |
| Pora | wieczór |
| Liczba osób | 0 |
| Ciągłość | jak K1: garnek, chochla, czajnik, pokrywka na blacie, ścierka na blacie, lodówka zamknięta |
| Dołącz | 12 klatek STYL S01–S12 (URL w sek. 1.1); M10_mirrored.png (zrób sam, sek. 1.2); wynik bloku K1; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-22_start.png>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-30_start.png> |
| Plik wyniku | `E01_SC10_BAZA_kuchnia_wieczor_KC.png` |

Prompt — obraz bazowy:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 15 years ago, evening: warm light from the kitchen ceiling lamp; the window shows a dark-blue evening sky; colour grade slightly faded and desaturated, like the other flashback scenes of this series. THE KITCHEN (the attached kitchen image M10_mirrored.png, already mirrored — use as is; the same kitchen as in the attached scene-7 frames UJ8-22 and UJ8-30, and as in the attached base image K1 from this chat; layout fixed for the whole scene): at the LEFT an electric stove with round coil hotplates and control knobs on its back panel, with exactly ONE cream pot and a black kettle on it, the pot's lid lying on the counter next to the stove; above it a small wall shelf with a cutting board and a bowl; next to the stove a wooden counter with drawers; further back on the left a cream refrigerator with its handle on the RIGHT edge of its door and its hinges on the left edge; on the back wall, from left to right: a round red woven wall hanging, a small framed landscape picture, a light switch, an open doorway with a plain wooden frame and a short hallway behind it whose far door is CLOSED, then a tall wooden dresser; on the right wall a window with a net curtain and dark side curtains, a sink cabinet under it and a small metal bin; a striped rug in the middle of the floor; at the RIGHT a round wooden table with exactly THREE wooden chairs: the left chair on the doorway side, the back chair in front of the dresser, the front-right chair nearest the sink. Along the back wall, between the refrigerator and the doorway, the wooden floor is clear and open. Every chair is complete: seat, backrest and four legs standing on the floor. CAMERA KC: from the table side looking toward the stove, the same framing family as the attached scene-7 frames UJ8-22 and UJ8-30: the stove with the pot and the kettle at the frame-left, the shelf with the cutting board and the bowl above it, the counter with drawers, the refrigerator in the middle, the red wall hanging and the small landscape picture at the frame-right. TASK: the same kitchen and the same evening light as the attached base image K1, seen from camera KC with the framing of the attached scene-7 frames UJ8-22 and UJ8-30 (use those frames only for the room). Exactly ONE ladle stands in the pot on the stove; the stove is switched off; exactly ONE folded dish towel lies on the counter next to the stove; the pot's lid lies on the counter; the refrigerator door is closed. An empty kitchen, ready for the scene. RULES: an empty scene: the whole frame shows only the place and its objects; the space near the camera is clear; sides given as frame-left / frame-right (the viewer's left and right); solid furniture and doors; papers, book spines, signs and labels show plain unmarked texture; static camera, crisp focus.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, head bow, open mouth, looking at camera, motion blur, people, person, hands, reflection of a person, shadow of a person, child high chair, fourth chair, second pot, second mug, open hallway door, wooden door in the kitchen wall, open refrigerator, flame
```

#### Blok K3 — kuchnia nocą, kamera KA (obraz bazowy)

**Zależności:** blok: K3 · ujęcie: — · dołącza: K1 · decyzje: — · status: GOTOWY

| Pole | Wartość |
|---|---|
| Plan | ogólny kuchni, KA |
| Pora | noc |
| Liczba osób | 0 |
| Ciągłość | stół pusty; garnek z pokrywką na kuchence; kran zakręcony; 3 krzesła dosunięte; lodówka zamknięta |
| Dołącz | 12 klatek STYL S01–S12 (URL w sek. 1.1); M10_mirrored.png (zrób sam, sek. 1.2); wynik bloku K1 |
| Plik wyniku | `E01_SC10_BAZA_kuchnia_noc_KA.png` |

Prompt — obraz bazowy:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 15 years ago, late the same night: the kitchen ceiling lamp dimmed to a low warm glow; the window is black with scattered city lights; colour grade slightly faded and desaturated, like the other flashback scenes of this series. THE KITCHEN (the attached kitchen image M10_mirrored.png, already mirrored — use as is; the same kitchen as in the attached base image K1 from this chat; layout fixed for the whole scene): at the LEFT an electric stove with round coil hotplates and control knobs on its back panel, with exactly ONE cream pot, its lid on, and a black kettle on it; above it a small wall shelf with a cutting board and a bowl; next to the stove a wooden counter with drawers; further back on the left a cream refrigerator with its handle on the RIGHT edge of its door and its hinges on the left edge; on the back wall, from left to right: a round red woven wall hanging, a small framed landscape picture, a light switch, an open doorway with a plain wooden frame and a short hallway behind it whose far door is CLOSED, then a tall wooden dresser; on the right wall a window with a net curtain and dark side curtains, a sink cabinet under it and a small metal bin; a striped rug in the middle of the floor; at the RIGHT a round wooden table with exactly THREE wooden chairs: the left chair on the doorway side, the back chair in front of the dresser, the front-right chair nearest the sink. Along the back wall, between the refrigerator and the doorway, the wooden floor is clear and open. Every chair is complete: seat, backrest and four legs standing on the floor. CAMERA KA: wide view of the whole kitchen from the front, the same direction and height as the attached kitchen image M10_mirrored.png: the stove fully in frame at the left, the back wall with the doorway in the middle, the round table at the right. TASK: the same kitchen, the same camera and the same furniture as the attached base image K1, now late at night: the ceiling lamp dimmed, the window black with scattered city lights. ON THE TABLE: a bare, clean table top. The cream pot with its lid on stands on the stove next to the kettle; the tap is closed and the sink is dry. All three chairs pushed in; the refrigerator door closed. An empty kitchen, ready for the scene. RULES: an empty scene: the whole frame shows only the place and its objects; the space near the camera is clear; sides given as frame-left / frame-right (the viewer's left and right); solid furniture and doors; papers, book spines, signs and labels show plain unmarked texture; static camera, crisp focus.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, head bow, open mouth, looking at camera, motion blur, people, person, hands, reflection of a person, shadow of a person, child high chair, fourth chair, second pot, second mug, open hallway door, wooden door in the kitchen wall, daylight, running water, objects on the table
```

### 7.3 Kuchnia wieczorem i nocą (bloki 5–26)

#### Blok 5 — UJ11-05 — mieszkanie wieczorem: Aga wraca

**Zależności:** blok: 5 · ujęcie: UJ11-05 · dołącza: K1 · decyzje: P3-D5, P3-STR · status: GOTOWY

| Pole | Wartość |
|---|---|
| Czas klipu | 6 s |
| Plan | ogólny kuchni, KA |
| Kamera / kąt | statyczna |
| Kto w kadrze i co robi | na starcie tylko Vera na tylnym krześle stołu; Aga wejdzie przez przejście w 0–1,5 s |
| Czy mówi | nie |
| Ciągłość | kubek nietknięty; talerz pusty; lodówka zamknięta; drzwi w głębi korytarzyka zamknięte |
| Liczba osób na klatce startowej | 1 |
| Dołącz | 12 klatek STYL S01–S12 (URL w sek. 1.1); wynik bloku K1; M10_mirrored.png (zrób sam, sek. 1.2); <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_glowny.jpg>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_3_4_lewo.jpg> |
| Plik wyniku | `E01_SC10_UJ11-05_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 15 years ago, evening: warm light from the kitchen ceiling lamp; the window shows a dark-blue evening sky; colour grade slightly faded and desaturated, like the other flashback scenes of this series. THE KITCHEN (the same kitchen as in the attached base image K1 from this chat and in the attached kitchen image M10_mirrored.png, already mirrored — use as is; layout fixed for the whole scene): at the LEFT an electric stove with round coil hotplates and control knobs on its back panel, with exactly ONE cream pot and a black kettle on it, the pot's lid lying on the counter next to the stove; above it a small wall shelf with a cutting board and a bowl; next to the stove a wooden counter with drawers; further back on the left a cream refrigerator with its handle on the RIGHT edge of its door and its hinges on the left edge; on the back wall, from left to right: a round red woven wall hanging, a small framed landscape picture, a light switch, an open doorway with a plain wooden frame and a short hallway behind it whose far door is CLOSED, then a tall wooden dresser; on the right wall a window with a net curtain and dark side curtains, a sink cabinet under it and a small metal bin; a striped rug in the middle of the floor; at the RIGHT a round wooden table with exactly THREE wooden chairs: the left chair on the doorway side, the back chair in front of the dresser, the front-right chair nearest the sink. Along the back wall, between the refrigerator and the doorway, the wooden floor is clear and open. Every chair is complete: seat, backrest and four legs standing on the floor. CAMERA KA: wide view of the whole kitchen from the front, the same direction and height as the attached kitchen image M10_mirrored.png: the stove fully in frame at the left, the back wall with the doorway in the middle, the round table at the right. CHARACTERS: Vera, a middle-aged woman (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, a bare natural face; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; bare ears, neck and hands. SHOT (START FRAME): wide shot of the evening kitchen, exactly as the attached base image K1. Vera sits on the back chair of the round table, in front of the dresser, facing the camera, both hands around the white mug, her eyes on the mug. The doorway and the short hallway behind it are empty. ON THE TABLE: exactly ONE white mug at the back place (in front of the back chair), exactly ONE empty deep plate with exactly ONE spoon beside it at the left place (in front of the left chair), exactly ONE round wooden trivet in the centre. Exactly ONE folded dish towel lies on the counter next to the stove. Exactly ONE ladle stands in the pot on the stove. The refrigerator door is closed; the stove is switched off. RULES: EXACTLY ONE person in the whole frame, appearing ONCE; the space near the camera is clear; mouths closed, lips together; five fingers on each visible hand; upright posture; every person looks at the people and things named in the SHOT; sides given as frame-left / frame-right (the viewer's left and right); solid furniture and doors; papers, book spines, signs and labels show plain unmarked texture; static camera, crisp focus.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, head bow, open mouth, looking at camera, motion blur, child high chair, fourth chair, second pot, second mug, open hallway door, wooden door in the kitchen wall, person in the doorway, open refrigerator, drinking, flame
```

#### Blok 6 — UJ11-06 — „Mamo, jest coś do jedzenia?…”

**Zależności:** blok: 6 · ujęcie: UJ11-06 · dołącza: K1 · decyzje: P3-D5, P3-STR · status: GOTOWY

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s |
| Plan | średni dwójki, KA bliżej i niżej |
| Kamera / kąt | statyczna |
| Kto w kadrze i co robi | Aga (LEWA) przy otwartej lodówce, Vera (PRAWA) na tylnym krześle |
| Czy mówi | tak — Aga 1,00–4,71 (start: usta zamknięte) |
| Ciągłość | plecak na podłodze tuż przy przejściu, po jego lewej stronie; lodówka otwarta w lewo, Aga trzyma uchwyt PRAWĄ ręką |
| Liczba osób na klatce startowej | 2 |
| Dołącz | 12 klatek STYL S01–S12 (URL w sek. 1.1); wynik bloku K1; M10_mirrored.png (zrób sam, sek. 1.2); <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_glowny.jpg>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_P3_19_glowny.jpg>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_P3_19_3_4_prawo.jpg> |
| Plik wyniku | `E01_SC10_UJ11-06_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 15 years ago, evening: warm light from the kitchen ceiling lamp; the window shows a dark-blue evening sky; colour grade slightly faded and desaturated, like the other flashback scenes of this series. THE KITCHEN (the same kitchen as in the attached base image K1 from this chat and in the attached kitchen image M10_mirrored.png, already mirrored — use as is; layout fixed for the whole scene): at the LEFT an electric stove with round coil hotplates and control knobs on its back panel, with exactly ONE cream pot and a black kettle on it, the pot's lid lying on the counter next to the stove; above it a small wall shelf with a cutting board and a bowl; next to the stove a wooden counter with drawers; further back on the left a cream refrigerator with its handle on the RIGHT edge of its door and its hinges on the left edge; on the back wall, from left to right: a round red woven wall hanging, a small framed landscape picture, a light switch, an open doorway with a plain wooden frame and a short hallway behind it whose far door is CLOSED, then a tall wooden dresser; on the right wall a window with a net curtain and dark side curtains, a sink cabinet under it and a small metal bin; a striped rug in the middle of the floor; at the RIGHT a round wooden table with exactly THREE wooden chairs: the left chair on the doorway side, the back chair in front of the dresser, the front-right chair nearest the sink. Along the back wall, between the refrigerator and the doorway, the wooden floor is clear and open. Every chair is complete: seat, backrest and four legs standing on the floor. CAMERA KA, CLOSER AND LOWER: the same direction as the wide KA view, moved forward into the kitchen: the refrigerator and the counter at the left, the doorway in the middle, the round table with its back chair and the dresser at the right; people and furniture about one and a half times larger than in the wide view. CHARACTERS: Aga, Vera's grown-up daughter, a young woman, a first-year university student (the same young woman as in the attached Aga P3 images, same face): soft jaw, large dark-brown eyes under straight dark eyebrows, small straight nose, calm lips, fair skin; dark-brown chin-length bob with a side parting; a loose taupe (grey-brown) crew-neck sweater, blue jeans, white sneakers. And Vera, a middle-aged woman (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, a bare natural face; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; bare ears, neck and hands. SHOT (START FRAME): medium two-shot. Frame-LEFT: Aga stands side-on to the camera at the open refrigerator, its door swung open to the left on its left hinges, her RIGHT hand on the door handle, her eyes on the inside of the refrigerator, her face in clear profile with her whole mouth visible. Exactly ONE dark backpack lies on the floor right beside the doorway, on its left side under the light switch. Frame-RIGHT: Vera sits on the back chair in front of the dresser, both hands around the white mug, her eyes on the mug. ON THE TABLE: exactly ONE white mug at the back place (in front of the back chair), exactly ONE empty deep plate with exactly ONE spoon beside it at the left place (in front of the left chair), exactly ONE round wooden trivet in the centre. Exactly ONE folded dish towel lies on the counter next to the stove. Exactly ONE ladle stands in the pot on the stove. RULES: EXACTLY TWO people in the whole frame, each appearing ONCE; the space near the camera is clear; mouths closed, lips together; five fingers on each visible hand; upright posture; every person looks at the people and things named in the SHOT; sides given as frame-left / frame-right (the viewer's left and right); solid furniture and doors; papers, book spines, signs and labels show plain unmarked texture; static camera, crisp focus.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, head bow, open mouth, looking at camera, motion blur, child high chair, fourth chair, second pot, second mug, open hallway door, wooden door in the kitchen wall, food in her hands, drinking, flame
```

#### Blok 7 — UJ11-07 — „Zupa w garnku. Podgrzej.”

**Zależności:** blok: 7 · ujęcie: UJ11-07 · dołącza: K1 · decyzje: P3-D5, P3-STR · status: GOTOWY

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s |
| Plan | zbliżenie (od piersi) |
| Kamera / kąt | statyczna, od strony KA, lekko z lewej Very |
| Kto w kadrze i co robi | Vera, wzrok w kubek |
| Czy mówi | tak — Vera 1,00–2,97 (start: usta zamknięte) |
| Ciągłość | obie dłonie na kubku; tło: kredens i okno |
| Liczba osób na klatce startowej | 1 |
| Dołącz | 12 klatek STYL S01–S12 (URL w sek. 1.1); wynik bloku K1; M10_mirrored.png (zrób sam, sek. 1.2); <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_glowny.jpg>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_3_4_lewo.jpg> |
| Plik wyniku | `E01_SC10_UJ11-07_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 15 years ago, evening: warm light from the kitchen ceiling lamp; the window shows a dark-blue evening sky; colour grade slightly faded and desaturated, like the other flashback scenes of this series. THE KITCHEN (the same kitchen as in the attached base image K1 from this chat and in the attached kitchen image M10_mirrored.png, already mirrored — use as is; layout fixed for the whole scene): at the LEFT an electric stove with round coil hotplates and control knobs on its back panel, with exactly ONE cream pot and a black kettle on it, the pot's lid lying on the counter next to the stove; above it a small wall shelf with a cutting board and a bowl; next to the stove a wooden counter with drawers; further back on the left a cream refrigerator with its handle on the RIGHT edge of its door and its hinges on the left edge; on the back wall, from left to right: a round red woven wall hanging, a small framed landscape picture, a light switch, an open doorway with a plain wooden frame and a short hallway behind it whose far door is CLOSED, then a tall wooden dresser; on the right wall a window with a net curtain and dark side curtains, a sink cabinet under it and a small metal bin; a striped rug in the middle of the floor; at the RIGHT a round wooden table with exactly THREE wooden chairs: the left chair on the doorway side, the back chair in front of the dresser, the front-right chair nearest the sink. Along the back wall, between the refrigerator and the doorway, the wooden floor is clear and open. Every chair is complete: seat, backrest and four legs standing on the floor. CAMERA: from the KA side of the kitchen, slightly toward the stove side; behind Vera the dresser and part of the window with the net curtain, softly out of focus. CHARACTERS: Vera, a middle-aged woman (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, a bare natural face; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; bare ears, neck and hands. SHOT (START FRAME): close-up of Vera from the chest up, seated on the back chair, a 3/4 view, her eyes down on exactly ONE white mug held in both hands on the table; calm, emotionless face. RULES: EXACTLY ONE person in the whole frame, appearing ONCE; the space near the camera is clear; mouths closed, lips together; five fingers on each visible hand; upright posture; every person looks at the people and things named in the SHOT; sides given as frame-left / frame-right (the viewer's left and right); solid furniture and doors; papers, book spines, signs and labels show plain unmarked texture; static camera, crisp focus.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, head bow, open mouth, looking at camera, motion blur, drinking, tears, second person
```

#### Blok 8 — UJ11-08a — Aga podgrzewa zupę

**Zależności:** blok: 8 · ujęcie: UJ11-08a · dołącza: K2 · decyzje: P3-STR · status: GOTOWY

| Pole | Wartość |
|---|---|
| Czas klipu | 6 s |
| Plan | średni Agi, KC (jak UJ8-22 i UJ8-30) |
| Kamera / kąt | statyczna |
| Kto w kadrze i co robi | Aga przy otwartej lodówce, zaraz zamknie ją PRAWĄ ręką |
| Czy mówi | nie |
| Ciągłość | kuchenka wyłączona; chochla w garnku; ścierka i pokrywka na blacie |
| Liczba osób na klatce startowej | 1 |
| Dołącz | 12 klatek STYL S01–S12 (URL w sek. 1.1); wynik bloku K2; M10_mirrored.png (zrób sam, sek. 1.2); <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_P3_19_glowny.jpg>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_P3_19_3_4_prawo.jpg> |
| Plik wyniku | `E01_SC10_UJ11-08a_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 15 years ago, evening: warm light from the kitchen ceiling lamp; the window shows a dark-blue evening sky; colour grade slightly faded and desaturated, like the other flashback scenes of this series. THE KITCHEN (the same kitchen as in the attached base image K2 from this chat and in the attached kitchen image M10_mirrored.png, already mirrored — use as is; layout fixed for the whole scene): at the LEFT an electric stove with round coil hotplates and control knobs on its back panel, with exactly ONE cream pot and a black kettle on it, the pot's lid lying on the counter next to the stove; above it a small wall shelf with a cutting board and a bowl; next to the stove a wooden counter with drawers; further back on the left a cream refrigerator with its handle on the RIGHT edge of its door and its hinges on the left edge; on the back wall, from left to right: a round red woven wall hanging, a small framed landscape picture, a light switch, an open doorway with a plain wooden frame and a short hallway behind it whose far door is CLOSED, then a tall wooden dresser; on the right wall a window with a net curtain and dark side curtains, a sink cabinet under it and a small metal bin; a striped rug in the middle of the floor; at the RIGHT a round wooden table with exactly THREE wooden chairs: the left chair on the doorway side, the back chair in front of the dresser, the front-right chair nearest the sink. Along the back wall, between the refrigerator and the doorway, the wooden floor is clear and open. Every chair is complete: seat, backrest and four legs standing on the floor. CAMERA KC: from the table side looking toward the stove, exactly the framing of the attached base image K2: the stove with the pot and the kettle at the frame-left, the shelf with the cutting board and the bowl above it, the counter with drawers, the refrigerator in the middle, the red wall hanging and the small landscape picture at the frame-right. CHARACTERS: Aga, Vera's grown-up daughter, a young woman, a first-year university student (the same young woman as in the attached Aga P3 images, same face): soft jaw, large dark-brown eyes under straight dark eyebrows, small straight nose, calm lips, fair skin; dark-brown chin-length bob with a side parting; a loose taupe (grey-brown) crew-neck sweater, blue jeans, white sneakers. SHOT (START FRAME): medium shot, exactly the kitchen of the attached base image K2. Aga stands at the open refrigerator in the middle of the frame, its door swung open to the left, her RIGHT hand on the door handle, about to close it. Exactly ONE ladle stands in the pot on the stove; the stove is switched off; exactly ONE folded dish towel and the pot's lid lie on the counter next to the stove. RULES: EXACTLY ONE person in the whole frame, appearing ONCE; the space near the camera is clear; mouths closed, lips together; five fingers on each visible hand; upright posture; every person looks at the people and things named in the SHOT; sides given as frame-left / frame-right (the viewer's left and right); solid furniture and doors; papers, book spines, signs and labels show plain unmarked texture; static camera, crisp focus.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, head bow, open mouth, looking at camera, motion blur, child high chair, fourth chair, second pot, second mug, open hallway door, wooden door in the kitchen wall, flame, food in her hands
```

#### Blok 9 — UJ11-08b — przenosi garnek, siada przy stole

**Zależności:** blok: 9 · ujęcie: UJ11-08b · dołącza: K1 · decyzje: P3-D5, P3-D13, P3-STR · status: GOTOWY

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s |
| Plan | średni szeroki, KA |
| Kamera / kąt | STATYCZNA — TRYB KLATEK (start + koniec) |
| Kto w kadrze i co robi | Aga (LEWA) przy kuchence, Vera (PRAWA) na tylnym krześle |
| Czy mówi | nie |
| Ciągłość | start: kuchenka włączona, ścierka na blacie; koniec: garnek na podstawce, ścierka na stole obok garnka (P3-D13), Aga siedzi na lewym krześle, krzesło dosunięte |
| Liczba osób na klatce startowej | 2 |
| Dołącz | 12 klatek STYL S01–S12 (URL w sek. 1.1); wynik bloku K1; M10_mirrored.png (zrób sam, sek. 1.2); <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_glowny.jpg>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_P3_19_glowny.jpg>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_P3_19_3_4_prawo.jpg> |
| Plik wyniku | `E01_SC10_UJ11-08b_start.png` oraz `E01_SC10_UJ11-08b_koniec.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 15 years ago, evening: warm light from the kitchen ceiling lamp; the window shows a dark-blue evening sky; colour grade slightly faded and desaturated, like the other flashback scenes of this series. THE KITCHEN (the same kitchen as in the attached base image K1 from this chat and in the attached kitchen image M10_mirrored.png, already mirrored — use as is; layout fixed for the whole scene): at the LEFT an electric stove with round coil hotplates and control knobs on its back panel, with exactly ONE cream pot and a black kettle on it, the pot's lid lying on the counter next to the stove; above it a small wall shelf with a cutting board and a bowl; next to the stove a wooden counter with drawers; further back on the left a cream refrigerator with its handle on the RIGHT edge of its door and its hinges on the left edge; on the back wall, from left to right: a round red woven wall hanging, a small framed landscape picture, a light switch, an open doorway with a plain wooden frame and a short hallway behind it whose far door is CLOSED, then a tall wooden dresser; on the right wall a window with a net curtain and dark side curtains, a sink cabinet under it and a small metal bin; a striped rug in the middle of the floor; at the RIGHT a round wooden table with exactly THREE wooden chairs: the left chair on the doorway side, the back chair in front of the dresser, the front-right chair nearest the sink. Along the back wall, between the refrigerator and the doorway, the wooden floor is clear and open. Every chair is complete: seat, backrest and four legs standing on the floor. CAMERA KA: wide view of the whole kitchen from the front, the same direction and height as the attached kitchen image M10_mirrored.png: the stove fully in frame at the left, the back wall with the doorway in the middle, the round table at the right. CHARACTERS: Aga, Vera's grown-up daughter, a young woman, a first-year university student (the same young woman as in the attached Aga P3 images, same face): soft jaw, large dark-brown eyes under straight dark eyebrows, small straight nose, calm lips, fair skin; dark-brown chin-length bob with a side parting; a loose taupe (grey-brown) crew-neck sweater, blue jeans, white sneakers. And Vera, a middle-aged woman (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, a bare natural face; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; bare ears, neck and hands. SHOT (START FRAME): medium-wide shot. Frame-LEFT: Aga stands at the stove, side-on, the hotplate under the pot switched ON (its knob turned, the coil glowing softly), exactly ONE ladle in the pot. Frame-RIGHT: Vera sits on the back chair in front of the dresser, both hands around the white mug. ON THE TABLE: exactly ONE white mug at the back place (in front of the back chair), exactly ONE empty deep plate with exactly ONE spoon beside it at the left place (in front of the left chair), exactly ONE round wooden trivet in the centre. Exactly ONE folded dish towel lies on the counter next to the stove. Exactly ONE ladle stands in the pot on the stove. The left chair stands pushed in under the table. RULES: EXACTLY TWO people in the whole frame, each appearing ONCE; the space near the camera is clear; mouths closed, lips together; five fingers on each visible hand; upright posture; every person looks at the people and things named in the SHOT; sides given as frame-left / frame-right (the viewer's left and right); solid furniture and doors; papers, book spines, signs and labels show plain unmarked texture; static camera, crisp focus.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, head bow, open mouth, looking at camera, motion blur, child high chair, fourth chair, second pot, second mug, open hallway door, wooden door in the kitchen wall, person passing through the table, chair moved by itself, flame
```

Prompt — klatka końcowa (osobna wiadomość po akceptacji startu; dołącz `E01_SC10_UJ11-08b_start.png` oraz te same pliki):
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 15 years ago, evening: warm light from the kitchen ceiling lamp; the window shows a dark-blue evening sky; colour grade slightly faded and desaturated, like the other flashback scenes of this series. THE KITCHEN (the same kitchen as in the attached base image K1 from this chat and in the attached kitchen image M10_mirrored.png, already mirrored — use as is; layout fixed for the whole scene): at the LEFT an electric stove with round coil hotplates and control knobs on its back panel, with exactly ONE cream pot and a black kettle on it, the pot's lid lying on the counter next to the stove; above it a small wall shelf with a cutting board and a bowl; next to the stove a wooden counter with drawers; further back on the left a cream refrigerator with its handle on the RIGHT edge of its door and its hinges on the left edge; on the back wall, from left to right: a round red woven wall hanging, a small framed landscape picture, a light switch, an open doorway with a plain wooden frame and a short hallway behind it whose far door is CLOSED, then a tall wooden dresser; on the right wall a window with a net curtain and dark side curtains, a sink cabinet under it and a small metal bin; a striped rug in the middle of the floor; at the RIGHT a round wooden table with exactly THREE wooden chairs: the left chair on the doorway side, the back chair in front of the dresser, the front-right chair nearest the sink. Along the back wall, between the refrigerator and the doorway, the wooden floor is clear and open. Every chair is complete: seat, backrest and four legs standing on the floor. CAMERA KA: wide view of the whole kitchen from the front, the same direction and height as the attached kitchen image M10_mirrored.png: the stove fully in frame at the left, the back wall with the doorway in the middle, the round table at the right. CHARACTERS: Aga, Vera's grown-up daughter, a young woman, a first-year university student (the same young woman as in the attached Aga P3 images, same face): soft jaw, large dark-brown eyes under straight dark eyebrows, small straight nose, calm lips, fair skin; dark-brown chin-length bob with a side parting; a loose taupe (grey-brown) crew-neck sweater, blue jeans, white sneakers. And Vera, a middle-aged woman (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, a bare natural face; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; bare ears, neck and hands. SHOT (END FRAME, the same camera, framing and light as the attached start frame E01_SC10_UJ11-08b_start.png): ON THE TABLE: exactly ONE white mug at the back place, the cream pot with exactly ONE ladle in it on the wooden trivet in the centre, exactly ONE dish towel folded on the table next to the pot, Aga's deep plate with exactly ONE spoon at the left place. The stove top holds only the kettle. The stove is switched off. Aga sits on the left chair on the doorway side of the table, turned toward her mother, the chair pulled in; her plate is still empty. Vera unchanged on the back chair, both hands around the mug, her eyes on the mug. RULES: EXACTLY TWO people in the whole frame, each appearing ONCE; the space near the camera is clear; mouths closed, lips together; five fingers on each visible hand; upright posture; every person looks at the people and things named in the SHOT; sides given as frame-left / frame-right (the viewer's left and right); solid furniture and doors; papers, book spines, signs and labels show plain unmarked texture; static camera, crisp focus.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, head bow, open mouth, looking at camera, motion blur, child high chair, fourth chair, second pot, second mug, open hallway door, wooden door in the kitchen wall, person passing through the table, chair moved by itself, flame, food in the plate
```

#### Blok 10 — UJ11-09 — „Wszystko dobrze?”

**Zależności:** blok: 10 · ujęcie: UJ11-09 · dołącza: K1 · decyzje: P3-STR · status: GOTOWY

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | zbliżenie (od piersi) |
| Kamera / kąt | statyczna, od strony KA, lekko z prawej Agi |
| Kto w kadrze i co robi | Aga na lewym krześle patrzy w PRAWO na matkę |
| Czy mówi | tak — Aga 1,00–1,93 (start: usta zamknięte) |
| Ciągłość | siedzi przy stole; tło: tylna ściana z przejściem |
| Liczba osób na klatce startowej | 1 |
| Dołącz | 12 klatek STYL S01–S12 (URL w sek. 1.1); wynik bloku K1; M10_mirrored.png (zrób sam, sek. 1.2); <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_P3_19_glowny.jpg>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_P3_19_3_4_prawo.jpg> |
| Plik wyniku | `E01_SC10_UJ11-09_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 15 years ago, evening: warm light from the kitchen ceiling lamp; the window shows a dark-blue evening sky; colour grade slightly faded and desaturated, like the other flashback scenes of this series. THE KITCHEN (the same kitchen as in the attached base image K1 from this chat and in the attached kitchen image M10_mirrored.png, already mirrored — use as is; layout fixed for the whole scene): at the LEFT an electric stove with round coil hotplates and control knobs on its back panel, with exactly ONE cream pot and a black kettle on it, the pot's lid lying on the counter next to the stove; above it a small wall shelf with a cutting board and a bowl; next to the stove a wooden counter with drawers; further back on the left a cream refrigerator with its handle on the RIGHT edge of its door and its hinges on the left edge; on the back wall, from left to right: a round red woven wall hanging, a small framed landscape picture, a light switch, an open doorway with a plain wooden frame and a short hallway behind it whose far door is CLOSED, then a tall wooden dresser; on the right wall a window with a net curtain and dark side curtains, a sink cabinet under it and a small metal bin; a striped rug in the middle of the floor; at the RIGHT a round wooden table with exactly THREE wooden chairs: the left chair on the doorway side, the back chair in front of the dresser, the front-right chair nearest the sink. Along the back wall, between the refrigerator and the doorway, the wooden floor is clear and open. Every chair is complete: seat, backrest and four legs standing on the floor. CAMERA: from the KA side of the kitchen, slightly toward the window side; behind Aga the back wall with the doorway, the light switch and the small landscape picture, softly out of focus. CHARACTERS: Aga, Vera's grown-up daughter, a young woman, a first-year university student (the same young woman as in the attached Aga P3 images, same face): soft jaw, large dark-brown eyes under straight dark eyebrows, small straight nose, calm lips, fair skin; dark-brown chin-length bob with a side parting; a loose taupe (grey-brown) crew-neck sweater, blue jeans, white sneakers. SHOT (START FRAME): close-up of Aga from the chest up, seated on the left chair, a 3/4 view, looking frame-RIGHT at her mother (off-frame), attentive and caring. RULES: EXACTLY ONE person in the whole frame, appearing ONCE; the space near the camera is clear; mouths closed, lips together; five fingers on each visible hand; upright posture; every person looks at the people and things named in the SHOT; sides given as frame-left / frame-right (the viewer's left and right); solid furniture and doors; papers, book spines, signs and labels show plain unmarked texture; static camera, crisp focus.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, head bow, open mouth, looking at camera, motion blur, second person, shoulder in the foreground
```

#### Blok 11 — UJ11-10 — „Tak.”

**Zależności:** blok: 11 · ujęcie: UJ11-10 · dołącza: K1 · decyzje: P3-D5, P3-STR · status: GOTOWY

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | zbliżenie |
| Kamera / kąt | statyczna, nieco wyżej niż UJ11-07 |
| Kto w kadrze i co robi | Vera, na starcie wzrok w kubku |
| Czy mówi | tak — Vera 1,00–1,58 (start: usta zamknięte) |
| Ciągłość | obie dłonie na kubku; w klipie podnosi wzrok w LEWO na Agę |
| Liczba osób na klatce startowej | 1 |
| Dołącz | 12 klatek STYL S01–S12 (URL w sek. 1.1); wynik bloku K1; M10_mirrored.png (zrób sam, sek. 1.2); <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_glowny.jpg>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_3_4_lewo.jpg> |
| Plik wyniku | `E01_SC10_UJ11-10_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 15 years ago, evening: warm light from the kitchen ceiling lamp; the window shows a dark-blue evening sky; colour grade slightly faded and desaturated, like the other flashback scenes of this series. THE KITCHEN (the same kitchen as in the attached base image K1 from this chat and in the attached kitchen image M10_mirrored.png, already mirrored — use as is; layout fixed for the whole scene): at the LEFT an electric stove with round coil hotplates and control knobs on its back panel, with exactly ONE cream pot and a black kettle on it, the pot's lid lying on the counter next to the stove; above it a small wall shelf with a cutting board and a bowl; next to the stove a wooden counter with drawers; further back on the left a cream refrigerator with its handle on the RIGHT edge of its door and its hinges on the left edge; on the back wall, from left to right: a round red woven wall hanging, a small framed landscape picture, a light switch, an open doorway with a plain wooden frame and a short hallway behind it whose far door is CLOSED, then a tall wooden dresser; on the right wall a window with a net curtain and dark side curtains, a sink cabinet under it and a small metal bin; a striped rug in the middle of the floor; at the RIGHT a round wooden table with exactly THREE wooden chairs: the left chair on the doorway side, the back chair in front of the dresser, the front-right chair nearest the sink. Along the back wall, between the refrigerator and the doorway, the wooden floor is clear and open. Every chair is complete: seat, backrest and four legs standing on the floor. CAMERA: from the KA side of the kitchen, slightly toward the stove side; behind Vera the dresser and part of the window with the net curtain, softly out of focus. CHARACTERS: Vera, a middle-aged woman (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, a bare natural face; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; bare ears, neck and hands. SHOT (START FRAME): close-up of Vera, seated on the back chair, a 3/4 view from a slightly higher angle, her eyes down on exactly ONE white mug held in both hands; a closed, guarded face. RULES: EXACTLY ONE person in the whole frame, appearing ONCE; the space near the camera is clear; mouths closed, lips together; five fingers on each visible hand; upright posture; every person looks at the people and things named in the SHOT; sides given as frame-left / frame-right (the viewer's left and right); solid furniture and doors; papers, book spines, signs and labels show plain unmarked texture; static camera, crisp focus.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, head bow, open mouth, looking at camera, motion blur, drinking, tears, second person
```

#### Blok 12 — UJ11-11 — „Tata dzwonił…”

**Zależności:** blok: 12 · ujęcie: UJ11-11 · dołącza: K1 · decyzje: P3-D13, P3-STR · status: GOTOWY

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s |
| Plan | średni (od pasa) |
| Kamera / kąt | statyczna, od strony KA |
| Kto w kadrze i co robi | Aga sama przy stole, zaraz nalewa zupę |
| Czy mówi | tak — Aga 2,00–5,13 (start: usta zamknięte) |
| Ciągłość | garnek na podstawce; ścierka na stole obok garnka (P3-D13); talerz PUSTY; prawa dłoń na chochli |
| Liczba osób na klatce startowej | 1 |
| Dołącz | 12 klatek STYL S01–S12 (URL w sek. 1.1); wynik bloku K1; M10_mirrored.png (zrób sam, sek. 1.2); <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_P3_19_glowny.jpg>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_P3_19_3_4_prawo.jpg> |
| Plik wyniku | `E01_SC10_UJ11-11_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 15 years ago, evening: warm light from the kitchen ceiling lamp; the window shows a dark-blue evening sky; colour grade slightly faded and desaturated, like the other flashback scenes of this series. THE KITCHEN (the same kitchen as in the attached base image K1 from this chat and in the attached kitchen image M10_mirrored.png, already mirrored — use as is; layout fixed for the whole scene): at the LEFT an electric stove with round coil hotplates and control knobs on its back panel, with exactly ONE cream pot and a black kettle on it, the pot's lid lying on the counter next to the stove; above it a small wall shelf with a cutting board and a bowl; next to the stove a wooden counter with drawers; further back on the left a cream refrigerator with its handle on the RIGHT edge of its door and its hinges on the left edge; on the back wall, from left to right: a round red woven wall hanging, a small framed landscape picture, a light switch, an open doorway with a plain wooden frame and a short hallway behind it whose far door is CLOSED, then a tall wooden dresser; on the right wall a window with a net curtain and dark side curtains, a sink cabinet under it and a small metal bin; a striped rug in the middle of the floor; at the RIGHT a round wooden table with exactly THREE wooden chairs: the left chair on the doorway side, the back chair in front of the dresser, the front-right chair nearest the sink. Along the back wall, between the refrigerator and the doorway, the wooden floor is clear and open. Every chair is complete: seat, backrest and four legs standing on the floor. CAMERA: from the KA side of the kitchen, slightly toward the window side; behind Aga the back wall with the doorway, the light switch and the small landscape picture, softly out of focus. CHARACTERS: Aga, Vera's grown-up daughter, a young woman, a first-year university student (the same young woman as in the attached Aga P3 images, same face): soft jaw, large dark-brown eyes under straight dark eyebrows, small straight nose, calm lips, fair skin; dark-brown chin-length bob with a side parting; a loose taupe (grey-brown) crew-neck sweater, blue jeans, white sneakers. SHOT (START FRAME): medium shot of Aga alone at the table, from the waist up, seated on the left chair, looking down at the table. ON THE TABLE: exactly ONE white mug at the back place, the cream pot with exactly ONE ladle in it on the wooden trivet in the centre, exactly ONE dish towel folded on the table next to the pot, Aga's deep plate with exactly ONE spoon at the left place. The stove top holds only the kettle. Her RIGHT hand holds the ladle in the pot; her plate is still empty. RULES: EXACTLY ONE person in the whole frame, appearing ONCE; the space near the camera is clear; mouths closed, lips together; five fingers on each visible hand; upright posture; every person looks at the people and things named in the SHOT; sides given as frame-left / frame-right (the viewer's left and right); solid furniture and doors; papers, book spines, signs and labels show plain unmarked texture; static camera, crisp focus.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, head bow, open mouth, looking at camera, motion blur, second person, soup in the plate, two ladles
```

#### Blok 13 — UJ11-12 — „Idź, jeśli chcesz.”

**Zależności:** blok: 13 · ujęcie: UJ11-12 · dołącza: K1 · decyzje: P3-D5, P3-STR · status: GOTOWY

| Pole | Wartość |
|---|---|
| Czas klipu | 6 s |
| Plan | zbliżenie z góry |
| Kamera / kąt | statyczna, lekko z góry |
| Kto w kadrze i co robi | Vera, wzrok w stół |
| Czy mówi | tak — Vera 1,50–3,06 (start: usta zamknięte) |
| Ciągłość | obie dłonie na kubku |
| Liczba osób na klatce startowej | 1 |
| Dołącz | 12 klatek STYL S01–S12 (URL w sek. 1.1); wynik bloku K1; M10_mirrored.png (zrób sam, sek. 1.2); <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_glowny.jpg>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_3_4_lewo.jpg> |
| Plik wyniku | `E01_SC10_UJ11-12_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 15 years ago, evening: warm light from the kitchen ceiling lamp; the window shows a dark-blue evening sky; colour grade slightly faded and desaturated, like the other flashback scenes of this series. THE KITCHEN (the same kitchen as in the attached base image K1 from this chat and in the attached kitchen image M10_mirrored.png, already mirrored — use as is; layout fixed for the whole scene): at the LEFT an electric stove with round coil hotplates and control knobs on its back panel, with exactly ONE cream pot and a black kettle on it, the pot's lid lying on the counter next to the stove; above it a small wall shelf with a cutting board and a bowl; next to the stove a wooden counter with drawers; further back on the left a cream refrigerator with its handle on the RIGHT edge of its door and its hinges on the left edge; on the back wall, from left to right: a round red woven wall hanging, a small framed landscape picture, a light switch, an open doorway with a plain wooden frame and a short hallway behind it whose far door is CLOSED, then a tall wooden dresser; on the right wall a window with a net curtain and dark side curtains, a sink cabinet under it and a small metal bin; a striped rug in the middle of the floor; at the RIGHT a round wooden table with exactly THREE wooden chairs: the left chair on the doorway side, the back chair in front of the dresser, the front-right chair nearest the sink. Along the back wall, between the refrigerator and the doorway, the wooden floor is clear and open. Every chair is complete: seat, backrest and four legs standing on the floor. CAMERA: from the KA side of the kitchen, slightly toward the stove side; behind Vera the dresser and part of the window with the net curtain, softly out of focus. CHARACTERS: Vera, a middle-aged woman (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, a bare natural face; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; bare ears, neck and hands. SHOT (START FRAME): close-up of Vera from a slightly high angle, seated on the back chair, her eyes on the table top and on exactly ONE white mug held in both hands; the table top and the mug fill the lower part of the frame. RULES: EXACTLY ONE person in the whole frame, appearing ONCE; the space near the camera is clear; mouths closed, lips together; five fingers on each visible hand; upright posture; every person looks at the people and things named in the SHOT; sides given as frame-left / frame-right (the viewer's left and right); solid furniture and doors; papers, book spines, signs and labels show plain unmarked texture; static camera, crisp focus.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, head bow, open mouth, looking at camera, motion blur, drinking, tears, second person
```

#### Blok 14 — UJ11-13 — „Mamo.”

**Zależności:** blok: 14 · ujęcie: UJ11-13 · dołącza: K1 · decyzje: P3-STR · status: GOTOWY

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | zbliżony (od pasa) |
| Kamera / kąt | statyczna, z niższego kąta |
| Kto w kadrze i co robi | Aga z łyżką w dłoni, patrzy w PRAWO na matkę |
| Czy mówi | tak — Aga 1,00–1,48 (start: usta zamknięte) |
| Ciągłość | talerz pełny; łyżka w PRAWEJ ręce |
| Liczba osób na klatce startowej | 1 |
| Dołącz | 12 klatek STYL S01–S12 (URL w sek. 1.1); wynik bloku K1; M10_mirrored.png (zrób sam, sek. 1.2); <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_P3_19_glowny.jpg>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_P3_19_3_4_prawo.jpg> |
| Plik wyniku | `E01_SC10_UJ11-13_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 15 years ago, evening: warm light from the kitchen ceiling lamp; the window shows a dark-blue evening sky; colour grade slightly faded and desaturated, like the other flashback scenes of this series. THE KITCHEN (the same kitchen as in the attached base image K1 from this chat and in the attached kitchen image M10_mirrored.png, already mirrored — use as is; layout fixed for the whole scene): at the LEFT an electric stove with round coil hotplates and control knobs on its back panel, with exactly ONE cream pot and a black kettle on it, the pot's lid lying on the counter next to the stove; above it a small wall shelf with a cutting board and a bowl; next to the stove a wooden counter with drawers; further back on the left a cream refrigerator with its handle on the RIGHT edge of its door and its hinges on the left edge; on the back wall, from left to right: a round red woven wall hanging, a small framed landscape picture, a light switch, an open doorway with a plain wooden frame and a short hallway behind it whose far door is CLOSED, then a tall wooden dresser; on the right wall a window with a net curtain and dark side curtains, a sink cabinet under it and a small metal bin; a striped rug in the middle of the floor; at the RIGHT a round wooden table with exactly THREE wooden chairs: the left chair on the doorway side, the back chair in front of the dresser, the front-right chair nearest the sink. Along the back wall, between the refrigerator and the doorway, the wooden floor is clear and open. Every chair is complete: seat, backrest and four legs standing on the floor. CAMERA: from the KA side of the kitchen, slightly toward the window side; behind Aga the back wall with the doorway, the light switch and the small landscape picture, softly out of focus. CHARACTERS: Aga, Vera's grown-up daughter, a young woman, a first-year university student (the same young woman as in the attached Aga P3 images, same face): soft jaw, large dark-brown eyes under straight dark eyebrows, small straight nose, calm lips, fair skin; dark-brown chin-length bob with a side parting; a loose taupe (grey-brown) crew-neck sweater, blue jeans, white sneakers. SHOT (START FRAME): medium close shot of Aga from the waist up, from a slightly low angle, seated on the left chair, exactly ONE spoon held still in her RIGHT hand above her full plate of soup, looking frame-RIGHT at her mother (off-frame) with concern. RULES: EXACTLY ONE person in the whole frame, appearing ONCE; the space near the camera is clear; mouths closed, lips together; five fingers on each visible hand; upright posture; every person looks at the people and things named in the SHOT; sides given as frame-left / frame-right (the viewer's left and right); solid furniture and doors; papers, book spines, signs and labels show plain unmarked texture; static camera, crisp focus.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, head bow, open mouth, looking at camera, motion blur, second person, eating
```

#### Blok 15 — UJ11-14 — „Aga. Zjedz zupę.”

**Zależności:** blok: 15 · ujęcie: UJ11-14 · dołącza: K1 · decyzje: P3-D5, P3-STR · status: GOTOWY

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | duże zbliżenie twarzy |
| Kamera / kąt | statyczna |
| Kto w kadrze i co robi | Vera, wzrok w dół |
| Czy mówi | tak — Vera 1,00–2,72 (start: usta zamknięte) |
| Ciągłość | wzrok w dół na kubek |
| Liczba osób na klatce startowej | 1 |
| Dołącz | 12 klatek STYL S01–S12 (URL w sek. 1.1); wynik bloku K1; M10_mirrored.png (zrób sam, sek. 1.2); <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_glowny.jpg>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_3_4_lewo.jpg> |
| Plik wyniku | `E01_SC10_UJ11-14_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 15 years ago, evening: warm light from the kitchen ceiling lamp; the window shows a dark-blue evening sky; colour grade slightly faded and desaturated, like the other flashback scenes of this series. THE KITCHEN (the same kitchen as in the attached base image K1 from this chat and in the attached kitchen image M10_mirrored.png, already mirrored — use as is; layout fixed for the whole scene): at the LEFT an electric stove with round coil hotplates and control knobs on its back panel, with exactly ONE cream pot and a black kettle on it, the pot's lid lying on the counter next to the stove; above it a small wall shelf with a cutting board and a bowl; next to the stove a wooden counter with drawers; further back on the left a cream refrigerator with its handle on the RIGHT edge of its door and its hinges on the left edge; on the back wall, from left to right: a round red woven wall hanging, a small framed landscape picture, a light switch, an open doorway with a plain wooden frame and a short hallway behind it whose far door is CLOSED, then a tall wooden dresser; on the right wall a window with a net curtain and dark side curtains, a sink cabinet under it and a small metal bin; a striped rug in the middle of the floor; at the RIGHT a round wooden table with exactly THREE wooden chairs: the left chair on the doorway side, the back chair in front of the dresser, the front-right chair nearest the sink. Along the back wall, between the refrigerator and the doorway, the wooden floor is clear and open. Every chair is complete: seat, backrest and four legs standing on the floor. CAMERA: from the KA side of the kitchen, slightly toward the stove side; behind Vera the dresser and part of the window with the net curtain, softly out of focus. CHARACTERS: Vera, a middle-aged woman (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, a bare natural face; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; bare ears, neck and hands. SHOT (START FRAME): extreme close-up of Vera's face, her eyes lowered, her head slightly lowered toward the table, still and calm. RULES: EXACTLY ONE person in the whole frame, appearing ONCE; the space near the camera is clear; mouths closed, lips together; five fingers on each visible hand; upright posture; every person looks at the people and things named in the SHOT; sides given as frame-left / frame-right (the viewer's left and right); solid furniture and doors; papers, book spines, signs and labels show plain unmarked texture; static camera, crisp focus.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, head bow, open mouth, looking at camera, motion blur, tears, second person
```

#### Blok 16 — UJ11-15 — Aga zaczyna jeść, Vera nie pije

**Zależności:** blok: 16 · ujęcie: UJ11-15 · dołącza: K1 · decyzje: P3-D5, P3-D13, P3-STR · status: GOTOWY

| Pole | Wartość |
|---|---|
| Czas klipu | 6 s |
| Plan | średni dwójki przy stole |
| Kamera / kąt | statyczna, KA nisko, na wysokości blatu |
| Kto w kadrze i co robi | Aga (LEWA, lewe krzesło, profil), Vera (PRAWA, tylne krzesło, 3/4) |
| Czy mówi | nie |
| Ciągłość | garnek na środku; ścierka obok garnka (P3-D13); kubek nietknięty; łyżka w PRAWEJ ręce Agi |
| Liczba osób na klatce startowej | 2 |
| Dołącz | 12 klatek STYL S01–S12 (URL w sek. 1.1); wynik bloku K1; M10_mirrored.png (zrób sam, sek. 1.2); <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_glowny.jpg>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_P3_19_glowny.jpg>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_P3_19_3_4_prawo.jpg> |
| Plik wyniku | `E01_SC10_UJ11-15_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 15 years ago, evening: warm light from the kitchen ceiling lamp; the window shows a dark-blue evening sky; colour grade slightly faded and desaturated, like the other flashback scenes of this series. THE KITCHEN (the same kitchen as in the attached base image K1 from this chat and in the attached kitchen image M10_mirrored.png, already mirrored — use as is; layout fixed for the whole scene): at the LEFT an electric stove with round coil hotplates and control knobs on its back panel, with exactly ONE cream pot and a black kettle on it, the pot's lid lying on the counter next to the stove; above it a small wall shelf with a cutting board and a bowl; next to the stove a wooden counter with drawers; further back on the left a cream refrigerator with its handle on the RIGHT edge of its door and its hinges on the left edge; on the back wall, from left to right: a round red woven wall hanging, a small framed landscape picture, a light switch, an open doorway with a plain wooden frame and a short hallway behind it whose far door is CLOSED, then a tall wooden dresser; on the right wall a window with a net curtain and dark side curtains, a sink cabinet under it and a small metal bin; a striped rug in the middle of the floor; at the RIGHT a round wooden table with exactly THREE wooden chairs: the left chair on the doorway side, the back chair in front of the dresser, the front-right chair nearest the sink. Along the back wall, between the refrigerator and the doorway, the wooden floor is clear and open. Every chair is complete: seat, backrest and four legs standing on the floor. CAMERA KA, LOW: the same direction as the wide KA view, at table-top height, close to the table: the round table across the frame, the doorway and the dresser behind it. CHARACTERS: Aga, Vera's grown-up daughter, a young woman, a first-year university student (the same young woman as in the attached Aga P3 images, same face): soft jaw, large dark-brown eyes under straight dark eyebrows, small straight nose, calm lips, fair skin; dark-brown chin-length bob with a side parting; a loose taupe (grey-brown) crew-neck sweater, blue jeans, white sneakers. And Vera, a middle-aged woman (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, a bare natural face; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; bare ears, neck and hands. SHOT (START FRAME): medium two-shot at the table. Frame-LEFT: Aga on the left chair, in profile, looking frame-RIGHT at her mother, exactly ONE spoon in her RIGHT hand above her full plate of soup. Frame-RIGHT: Vera on the back chair in front of the dresser, a 3/4 view, both hands around the white mug, her eyes on the mug. The cream pot with exactly ONE ladle stands on the trivet in the centre, exactly ONE dish towel folded next to it. RULES: EXACTLY TWO people in the whole frame, each appearing ONCE; the space near the camera is clear; mouths closed, lips together; five fingers on each visible hand; upright posture; every person looks at the people and things named in the SHOT; sides given as frame-left / frame-right (the viewer's left and right); solid furniture and doors; papers, book spines, signs and labels show plain unmarked texture; static camera, crisp focus.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, head bow, open mouth, looking at camera, motion blur, child high chair, fourth chair, second pot, second mug, open hallway door, wooden door in the kitchen wall, drinking, mug at the lips
```

#### Blok 17 — UJ11-16 — kuchnia nocą: cisza

**Zależności:** blok: 17 · ujęcie: UJ11-16 · dołącza: K3 · decyzje: P3-D5, P3-D6, P3-STR · status: GOTOWY

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | ogólny kuchni nocą, KA |
| Kamera / kąt | statyczna |
| Kto w kadrze i co robi | Vera (LEWA) siedzi na tylnym krześle, Marek (PRAWY) przy zlewie plecami do niej |
| Czy mówi | nie |
| Ciągłość | stół pusty; kran zakręcony |
| Liczba osób na klatce startowej | 2 |
| Dołącz | 12 klatek STYL S01–S12 (URL w sek. 1.1); wynik bloku K3; M10_mirrored.png (zrób sam, sek. 1.2); <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_glowny.jpg>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DABROWSKI_P3_55_tyl.jpg>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DABROWSKI_P3_55_glowny.jpg> |
| Plik wyniku | `E01_SC10_UJ11-16_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 15 years ago, late the same night: the kitchen ceiling lamp dimmed to a low warm glow; the window is black with scattered city lights; colour grade slightly faded and desaturated, like the other flashback scenes of this series. THE KITCHEN (the same kitchen as in the attached base image K3 from this chat and in the attached kitchen image M10_mirrored.png, already mirrored — use as is; layout fixed for the whole scene): at the LEFT an electric stove with round coil hotplates and control knobs on its back panel, with exactly ONE cream pot, its lid on, and a black kettle on it; above it a small wall shelf with a cutting board and a bowl; next to the stove a wooden counter with drawers; further back on the left a cream refrigerator with its handle on the RIGHT edge of its door and its hinges on the left edge; on the back wall, from left to right: a round red woven wall hanging, a small framed landscape picture, a light switch, an open doorway with a plain wooden frame and a short hallway behind it whose far door is CLOSED, then a tall wooden dresser; on the right wall a window with a net curtain and dark side curtains, a sink cabinet under it and a small metal bin; a striped rug in the middle of the floor; at the RIGHT a round wooden table with exactly THREE wooden chairs: the left chair on the doorway side, the back chair in front of the dresser, the front-right chair nearest the sink. Along the back wall, between the refrigerator and the doorway, the wooden floor is clear and open. Every chair is complete: seat, backrest and four legs standing on the floor. CAMERA KA: wide view of the whole kitchen from the front, the same direction and height as the attached kitchen image M10_mirrored.png: the stove fully in frame at the left, the back wall with the doorway in the middle, the round table at the right. CHARACTERS: Vera, a middle-aged woman (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, a bare natural face; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; bare ears, neck and hands. And Marek, a grey-haired middle-aged man (the same man as in the attached Marek P3 images, same face): angular face with a strong brow line, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short neat grey hair; a navy V-neck sweater over a cream collared shirt, grey-brown trousers, dark-brown shoes; bare hands. SHOT (START FRAME): wide shot of the night kitchen, exactly as the attached base image K3. Vera sits on the back chair of the round table, in front of the dresser, her hands clasped on the bare table top, her head turned frame-RIGHT toward Marek. Marek stands at the sink under the black window on the right wall, his back to Vera, facing the window, both hands resting on the edge of the sink. ON THE TABLE: a bare, clean table top. The cream pot with its lid on stands on the stove next to the kettle; the tap is closed and the sink is dry. RULES: EXACTLY TWO people in the whole frame, each appearing ONCE; the space near the camera is clear; mouths closed, lips together; five fingers on each visible hand; upright posture; every person looks at the people and things named in the SHOT; sides given as frame-left / frame-right (the viewer's left and right); solid furniture and doors; papers, book spines, signs and labels show plain unmarked texture; static camera, crisp focus.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, head bow, open mouth, looking at camera, motion blur, child high chair, fourth chair, second pot, second mug, open hallway door, wooden door in the kitchen wall, running water, objects on the table, daylight, third person
```

#### Blok 18 — UJ11-17 — „Wiem o Kaśce.”

**Zależności:** blok: 18 · ujęcie: UJ11-17 · dołącza: K3 · decyzje: P3-D5, P3-STR · status: GOTOWY

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | zbliżenie |
| Kamera / kąt | statyczna, od strony KA |
| Kto w kadrze i co robi | Vera siedzi, patrzy w PRAWO na plecy Marka (poza kadrem) |
| Czy mówi | tak — Vera 1,00–1,96 (start: usta zamknięte) |
| Ciągłość | tło: kredens nocą |
| Liczba osób na klatce startowej | 1 |
| Dołącz | 12 klatek STYL S01–S12 (URL w sek. 1.1); wynik bloku K3; M10_mirrored.png (zrób sam, sek. 1.2); <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_glowny.jpg>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg> |
| Plik wyniku | `E01_SC10_UJ11-17_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 15 years ago, late the same night: the kitchen ceiling lamp dimmed to a low warm glow; the window is black with scattered city lights; colour grade slightly faded and desaturated, like the other flashback scenes of this series. THE KITCHEN (the same kitchen as in the attached base image K3 from this chat and in the attached kitchen image M10_mirrored.png, already mirrored — use as is; layout fixed for the whole scene): at the LEFT an electric stove with round coil hotplates and control knobs on its back panel, with exactly ONE cream pot, its lid on, and a black kettle on it; above it a small wall shelf with a cutting board and a bowl; next to the stove a wooden counter with drawers; further back on the left a cream refrigerator with its handle on the RIGHT edge of its door and its hinges on the left edge; on the back wall, from left to right: a round red woven wall hanging, a small framed landscape picture, a light switch, an open doorway with a plain wooden frame and a short hallway behind it whose far door is CLOSED, then a tall wooden dresser; on the right wall a window with a net curtain and dark side curtains, a sink cabinet under it and a small metal bin; a striped rug in the middle of the floor; at the RIGHT a round wooden table with exactly THREE wooden chairs: the left chair on the doorway side, the back chair in front of the dresser, the front-right chair nearest the sink. Along the back wall, between the refrigerator and the doorway, the wooden floor is clear and open. Every chair is complete: seat, backrest and four legs standing on the floor. CAMERA: from the KA side of the kitchen, slightly toward the window side; behind Vera the dresser in the dim night light, softly out of focus. CHARACTERS: Vera, a middle-aged woman (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, a bare natural face; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; bare ears, neck and hands. SHOT (START FRAME): close-up of Vera, seated on the back chair, a 3/4 view, looking frame-RIGHT (at Marek's back, off-frame), calm, dry eyes. RULES: EXACTLY ONE person in the whole frame, appearing ONCE; the space near the camera is clear; mouths closed, lips together; five fingers on each visible hand; upright posture; every person looks at the people and things named in the SHOT; sides given as frame-left / frame-right (the viewer's left and right); solid furniture and doors; papers, book spines, signs and labels show plain unmarked texture; static camera, crisp focus.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, head bow, open mouth, looking at camera, motion blur, tears, second person
```

#### Blok 19 — UJ11-18 — „Vera —” plecami

**Zależności:** blok: 19 · ujęcie: UJ11-18 · dołącza: K3 · decyzje: P3-D6 · status: GOTOWY

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s |
| Plan | średni |
| Kamera / kąt | statyczna, z tyłu w 3/4 |
| Kto w kadrze i co robi | Marek sam przy zlewie, plecami do Very |
| Czy mówi | tak — Marek 3,00–3,79 (start: usta zamknięte) |
| Ciągłość | dłonie na krawędzi zlewu; kran zakręcony |
| Liczba osób na klatce startowej | 1 |
| Dołącz | 12 klatek STYL S01–S12 (URL w sek. 1.1); wynik bloku K3; M10_mirrored.png (zrób sam, sek. 1.2); <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DABROWSKI_P3_55_tyl.jpg>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DABROWSKI_P3_55_3_4_lewo.jpg> |
| Plik wyniku | `E01_SC10_UJ11-18_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 15 years ago, late the same night: the kitchen ceiling lamp dimmed to a low warm glow; the window is black with scattered city lights; colour grade slightly faded and desaturated, like the other flashback scenes of this series. THE KITCHEN (the same kitchen as in the attached base image K3 from this chat and in the attached kitchen image M10_mirrored.png, already mirrored — use as is; layout fixed for the whole scene): at the LEFT an electric stove with round coil hotplates and control knobs on its back panel, with exactly ONE cream pot, its lid on, and a black kettle on it; above it a small wall shelf with a cutting board and a bowl; next to the stove a wooden counter with drawers; further back on the left a cream refrigerator with its handle on the RIGHT edge of its door and its hinges on the left edge; on the back wall, from left to right: a round red woven wall hanging, a small framed landscape picture, a light switch, an open doorway with a plain wooden frame and a short hallway behind it whose far door is CLOSED, then a tall wooden dresser; on the right wall a window with a net curtain and dark side curtains, a sink cabinet under it and a small metal bin; a striped rug in the middle of the floor; at the RIGHT a round wooden table with exactly THREE wooden chairs: the left chair on the doorway side, the back chair in front of the dresser, the front-right chair nearest the sink. Along the back wall, between the refrigerator and the doorway, the wooden floor is clear and open. Every chair is complete: seat, backrest and four legs standing on the floor. CAMERA: inside the kitchen behind Marek, slightly toward the KA side of the kitchen, a 3/4 rear view toward the right wall with the sink and the black window. CHARACTERS: Marek, a grey-haired middle-aged man (the same man as in the attached Marek P3 images, same face): angular face with a strong brow line, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short neat grey hair; a navy V-neck sweater over a cream collared shirt, grey-brown trousers, dark-brown shoes; bare hands. SHOT (START FRAME): medium shot of Marek alone at the sink, seen from behind in 3/4 (his cheek and jaw line in profile), the black window with city lights in front of him, both hands on the edge of the sink, head slightly lowered; the tap is closed. RULES: EXACTLY ONE person in the whole frame, appearing ONCE; the space near the camera is clear; mouths closed, lips together; five fingers on each visible hand; upright posture; every person looks at the people and things named in the SHOT; sides given as frame-left / frame-right (the viewer's left and right); solid furniture and doors; papers, book spines, signs and labels show plain unmarked texture; static camera, crisp focus.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, head bow, open mouth, looking at camera, motion blur, running water, second person, turned to the camera
```

#### Blok 20 — UJ11-19 — „Nie chcę wyjaśnień…”

**Zależności:** blok: 20 · ujęcie: UJ11-19 · dołącza: K3 · decyzje: P3-D5, P3-STR · status: GOTOWY

| Pole | Wartość |
|---|---|
| Czas klipu | 8 s |
| Plan | zbliżony (od pasa) |
| Kamera / kąt | statyczna, niżej niż UJ11-17 |
| Kto w kadrze i co robi | Vera siedzi, dłonie na blacie, patrzy w PRAWO |
| Czy mówi | tak — Vera 1,00–4,51 (start: usta zamknięte) |
| Ciągłość | stół pusty |
| Liczba osób na klatce startowej | 1 |
| Dołącz | 12 klatek STYL S01–S12 (URL w sek. 1.1); wynik bloku K3; M10_mirrored.png (zrób sam, sek. 1.2); <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_glowny.jpg>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg> |
| Plik wyniku | `E01_SC10_UJ11-19_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 15 years ago, late the same night: the kitchen ceiling lamp dimmed to a low warm glow; the window is black with scattered city lights; colour grade slightly faded and desaturated, like the other flashback scenes of this series. THE KITCHEN (the same kitchen as in the attached base image K3 from this chat and in the attached kitchen image M10_mirrored.png, already mirrored — use as is; layout fixed for the whole scene): at the LEFT an electric stove with round coil hotplates and control knobs on its back panel, with exactly ONE cream pot, its lid on, and a black kettle on it; above it a small wall shelf with a cutting board and a bowl; next to the stove a wooden counter with drawers; further back on the left a cream refrigerator with its handle on the RIGHT edge of its door and its hinges on the left edge; on the back wall, from left to right: a round red woven wall hanging, a small framed landscape picture, a light switch, an open doorway with a plain wooden frame and a short hallway behind it whose far door is CLOSED, then a tall wooden dresser; on the right wall a window with a net curtain and dark side curtains, a sink cabinet under it and a small metal bin; a striped rug in the middle of the floor; at the RIGHT a round wooden table with exactly THREE wooden chairs: the left chair on the doorway side, the back chair in front of the dresser, the front-right chair nearest the sink. Along the back wall, between the refrigerator and the doorway, the wooden floor is clear and open. Every chair is complete: seat, backrest and four legs standing on the floor. CAMERA: from the KA side of the kitchen, a little lower than eye level, slightly toward the window side; behind Vera the dresser, softly out of focus. CHARACTERS: Vera, a middle-aged woman (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, a bare natural face; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; bare ears, neck and hands. SHOT (START FRAME): medium close shot of Vera from the waist up, seated on the back chair, both hands resting on the bare table top, looking frame-RIGHT (at Marek, off-frame), calm and firm. RULES: EXACTLY ONE person in the whole frame, appearing ONCE; the space near the camera is clear; mouths closed, lips together; five fingers on each visible hand; upright posture; every person looks at the people and things named in the SHOT; sides given as frame-left / frame-right (the viewer's left and right); solid furniture and doors; papers, book spines, signs and labels show plain unmarked texture; static camera, crisp focus.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, head bow, open mouth, looking at camera, motion blur, tears, objects on the table, second person
```

#### Blok 21 — UJ11-20 — Marek odwraca się

**Zależności:** blok: 21 · ujęcie: UJ11-20 · dołącza: K3 · decyzje: P3-D6 · status: GOTOWY

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | średni |
| Kamera / kąt | statyczna, od przodu-boku |
| Kto w kadrze i co robi | Marek bokiem do kamery, twarzą do okna |
| Czy mówi | nie |
| Ciągłość | dłonie na krawędzi zlewu |
| Liczba osób na klatce startowej | 1 |
| Dołącz | 12 klatek STYL S01–S12 (URL w sek. 1.1); wynik bloku K3; M10_mirrored.png (zrób sam, sek. 1.2); <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DABROWSKI_P3_55_glowny.jpg>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DABROWSKI_P3_55_3_4_lewo.jpg> |
| Plik wyniku | `E01_SC10_UJ11-20_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 15 years ago, late the same night: the kitchen ceiling lamp dimmed to a low warm glow; the window is black with scattered city lights; colour grade slightly faded and desaturated, like the other flashback scenes of this series. THE KITCHEN (the same kitchen as in the attached base image K3 from this chat and in the attached kitchen image M10_mirrored.png, already mirrored — use as is; layout fixed for the whole scene): at the LEFT an electric stove with round coil hotplates and control knobs on its back panel, with exactly ONE cream pot, its lid on, and a black kettle on it; above it a small wall shelf with a cutting board and a bowl; next to the stove a wooden counter with drawers; further back on the left a cream refrigerator with its handle on the RIGHT edge of its door and its hinges on the left edge; on the back wall, from left to right: a round red woven wall hanging, a small framed landscape picture, a light switch, an open doorway with a plain wooden frame and a short hallway behind it whose far door is CLOSED, then a tall wooden dresser; on the right wall a window with a net curtain and dark side curtains, a sink cabinet under it and a small metal bin; a striped rug in the middle of the floor; at the RIGHT a round wooden table with exactly THREE wooden chairs: the left chair on the doorway side, the back chair in front of the dresser, the front-right chair nearest the sink. Along the back wall, between the refrigerator and the doorway, the wooden floor is clear and open. Every chair is complete: seat, backrest and four legs standing on the floor. CAMERA: from the KA side of the kitchen toward the sink corner: the sink and the black window at the right, part of the dresser at the left. CHARACTERS: Marek, a grey-haired middle-aged man (the same man as in the attached Marek P3 images, same face): angular face with a strong brow line, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short neat grey hair; a navy V-neck sweater over a cream collared shirt, grey-brown trousers, dark-brown shoes; bare hands. SHOT (START FRAME): medium shot of Marek alone at the sink, side-on to the camera, facing the black window, both hands on the edge of the sink. RULES: EXACTLY ONE person in the whole frame, appearing ONCE; the space near the camera is clear; mouths closed, lips together; five fingers on each visible hand; upright posture; every person looks at the people and things named in the SHOT; sides given as frame-left / frame-right (the viewer's left and right); solid furniture and doors; papers, book spines, signs and labels show plain unmarked texture; static camera, crisp focus.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, head bow, open mouth, looking at camera, motion blur, running water, second person
```

#### Blok 22 — UJ11-21 — „Nie wiem.”

**Zależności:** blok: 22 · ujęcie: UJ11-21 · dołącza: K3 · decyzje: P3-D6 · status: GOTOWY

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s |
| Plan | zbliżenie |
| Kamera / kąt | statyczna |
| Kto w kadrze i co robi | Marek oparty plecami o zlew, patrzy w LEWO |
| Czy mówi | tak — Marek 2,50–3,30 (start: usta zamknięte) |
| Ciągłość | tło: czarne okno ze światłami miasta |
| Liczba osób na klatce startowej | 1 |
| Dołącz | 12 klatek STYL S01–S12 (URL w sek. 1.1); wynik bloku K3; M10_mirrored.png (zrób sam, sek. 1.2); <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DABROWSKI_P3_55_glowny.jpg>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DABROWSKI_P3_55_3_4_lewo.jpg> |
| Plik wyniku | `E01_SC10_UJ11-21_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 15 years ago, late the same night: the kitchen ceiling lamp dimmed to a low warm glow; the window is black with scattered city lights; colour grade slightly faded and desaturated, like the other flashback scenes of this series. THE KITCHEN (the same kitchen as in the attached base image K3 from this chat and in the attached kitchen image M10_mirrored.png, already mirrored — use as is; layout fixed for the whole scene): at the LEFT an electric stove with round coil hotplates and control knobs on its back panel, with exactly ONE cream pot, its lid on, and a black kettle on it; above it a small wall shelf with a cutting board and a bowl; next to the stove a wooden counter with drawers; further back on the left a cream refrigerator with its handle on the RIGHT edge of its door and its hinges on the left edge; on the back wall, from left to right: a round red woven wall hanging, a small framed landscape picture, a light switch, an open doorway with a plain wooden frame and a short hallway behind it whose far door is CLOSED, then a tall wooden dresser; on the right wall a window with a net curtain and dark side curtains, a sink cabinet under it and a small metal bin; a striped rug in the middle of the floor; at the RIGHT a round wooden table with exactly THREE wooden chairs: the left chair on the doorway side, the back chair in front of the dresser, the front-right chair nearest the sink. Along the back wall, between the refrigerator and the doorway, the wooden floor is clear and open. Every chair is complete: seat, backrest and four legs standing on the floor. CAMERA: from the KA side of the kitchen, slightly toward the stove side; behind Marek the black window with city lights, softly out of focus. CHARACTERS: Marek, a grey-haired middle-aged man (the same man as in the attached Marek P3 images, same face): angular face with a strong brow line, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short neat grey hair; a navy V-neck sweater over a cream collared shirt, grey-brown trousers, dark-brown shoes; bare hands. SHOT (START FRAME): close-up of Marek, standing with his back against the sink, a 3/4 view, looking frame-LEFT (at Vera, off-frame), quiet and honest. RULES: EXACTLY ONE person in the whole frame, appearing ONCE; the space near the camera is clear; mouths closed, lips together; five fingers on each visible hand; upright posture; every person looks at the people and things named in the SHOT; sides given as frame-left / frame-right (the viewer's left and right); solid furniture and doors; papers, book spines, signs and labels show plain unmarked texture; static camera, crisp focus.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, head bow, open mouth, looking at camera, motion blur, tears, second person
```

#### Blok 23 — UJ11-22 — Vera kiwa głową

**Zależności:** blok: 23 · ujęcie: UJ11-22 · dołącza: K3 · decyzje: P3-D5, P3-STR · status: GOTOWY

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | zbliżenie |
| Kamera / kąt | statyczna, bliżej i wyżej niż UJ11-17 |
| Kto w kadrze i co robi | Vera prawie en face, patrzy lekko w PRAWO |
| Czy mówi | nie |
| Ciągłość | siedzi na tylnym krześle |
| Liczba osób na klatce startowej | 1 |
| Dołącz | 12 klatek STYL S01–S12 (URL w sek. 1.1); wynik bloku K3; M10_mirrored.png (zrób sam, sek. 1.2); <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_glowny.jpg>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg> |
| Plik wyniku | `E01_SC10_UJ11-22_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 15 years ago, late the same night: the kitchen ceiling lamp dimmed to a low warm glow; the window is black with scattered city lights; colour grade slightly faded and desaturated, like the other flashback scenes of this series. THE KITCHEN (the same kitchen as in the attached base image K3 from this chat and in the attached kitchen image M10_mirrored.png, already mirrored — use as is; layout fixed for the whole scene): at the LEFT an electric stove with round coil hotplates and control knobs on its back panel, with exactly ONE cream pot, its lid on, and a black kettle on it; above it a small wall shelf with a cutting board and a bowl; next to the stove a wooden counter with drawers; further back on the left a cream refrigerator with its handle on the RIGHT edge of its door and its hinges on the left edge; on the back wall, from left to right: a round red woven wall hanging, a small framed landscape picture, a light switch, an open doorway with a plain wooden frame and a short hallway behind it whose far door is CLOSED, then a tall wooden dresser; on the right wall a window with a net curtain and dark side curtains, a sink cabinet under it and a small metal bin; a striped rug in the middle of the floor; at the RIGHT a round wooden table with exactly THREE wooden chairs: the left chair on the doorway side, the back chair in front of the dresser, the front-right chair nearest the sink. Along the back wall, between the refrigerator and the doorway, the wooden floor is clear and open. Every chair is complete: seat, backrest and four legs standing on the floor. CAMERA: from the KA side of the kitchen, close and slightly high; behind Vera the dresser, softly out of focus. CHARACTERS: Vera, a middle-aged woman (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, a bare natural face; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; bare ears, neck and hands. SHOT (START FRAME): close-up of Vera, seated, almost frontal, looking slightly frame-RIGHT (at Marek, off-frame), her head upright, a still face. RULES: EXACTLY ONE person in the whole frame, appearing ONCE; the space near the camera is clear; mouths closed, lips together; five fingers on each visible hand; upright posture; every person looks at the people and things named in the SHOT; sides given as frame-left / frame-right (the viewer's left and right); solid furniture and doors; papers, book spines, signs and labels show plain unmarked texture; static camera, crisp focus.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, head bow, open mouth, looking at camera, motion blur, tears, second person
```

#### Blok 24 — UJ11-23 — „To ja wiem.”, wstaje i wychodzi

**Zależności:** blok: 24 · ujęcie: UJ11-23 · dołącza: K3 · decyzje: P3-D5, P3-STR · status: GOTOWY

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s |
| Plan | średni (od kolan) |
| Kamera / kąt | STATYCZNA, KA bliżej, jeden plan przez cały klip |
| Kto w kadrze i co robi | Vera siedzi na tylnym krześle, patrzy w PRAWO; przejście tuż za lewą krawędzią |
| Czy mówi | tak — Vera 1,00–1,82 (start: usta zamknięte) |
| Ciągłość | stół pusty; krzesło dosunięte (w klipie odsunięte ku kredensowi) |
| Liczba osób na klatce startowej | 1 |
| Dołącz | 12 klatek STYL S01–S12 (URL w sek. 1.1); wynik bloku K3; M10_mirrored.png (zrób sam, sek. 1.2); <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_glowny.jpg>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg> |
| Plik wyniku | `E01_SC10_UJ11-23_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 15 years ago, late the same night: the kitchen ceiling lamp dimmed to a low warm glow; the window is black with scattered city lights; colour grade slightly faded and desaturated, like the other flashback scenes of this series. THE KITCHEN (the same kitchen as in the attached base image K3 from this chat and in the attached kitchen image M10_mirrored.png, already mirrored — use as is; layout fixed for the whole scene): at the LEFT an electric stove with round coil hotplates and control knobs on its back panel, with exactly ONE cream pot, its lid on, and a black kettle on it; above it a small wall shelf with a cutting board and a bowl; next to the stove a wooden counter with drawers; further back on the left a cream refrigerator with its handle on the RIGHT edge of its door and its hinges on the left edge; on the back wall, from left to right: a round red woven wall hanging, a small framed landscape picture, a light switch, an open doorway with a plain wooden frame and a short hallway behind it whose far door is CLOSED, then a tall wooden dresser; on the right wall a window with a net curtain and dark side curtains, a sink cabinet under it and a small metal bin; a striped rug in the middle of the floor; at the RIGHT a round wooden table with exactly THREE wooden chairs: the left chair on the doorway side, the back chair in front of the dresser, the front-right chair nearest the sink. Along the back wall, between the refrigerator and the doorway, the wooden floor is clear and open. Every chair is complete: seat, backrest and four legs standing on the floor. CAMERA KA, CLOSER: the same direction as the wide KA view, moved forward: the back chair of the table and the dresser in the middle-right, the left chair and a strip of clear floor at the frame-left, the doorway just beyond the left edge. CHARACTERS: Vera, a middle-aged woman (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, a bare natural face; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; bare ears, neck and hands. SHOT (START FRAME): medium shot of Vera from the knees up, seated on the back chair in front of the dresser, both hands on the bare table top, looking frame-RIGHT (at Marek, off-frame). The back chair is complete, pushed in. The floor behind the left chair, toward the doorway, is clear. RULES: EXACTLY ONE person in the whole frame, appearing ONCE; the space near the camera is clear; mouths closed, lips together; five fingers on each visible hand; upright posture; every person looks at the people and things named in the SHOT; sides given as frame-left / frame-right (the viewer's left and right); solid furniture and doors; papers, book spines, signs and labels show plain unmarked texture; static camera, crisp focus.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, head bow, open mouth, looking at camera, motion blur, child high chair, fourth chair, second pot, second mug, open hallway door, wooden door in the kitchen wall, objects on the table, second person
```

#### Blok 25 — UJ11-24 — Marek zostaje przy zlewie

**Zależności:** blok: 25 · ujęcie: UJ11-24 · dołącza: K3 · decyzje: P3-D6 · status: GOTOWY

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | średni |
| Kamera / kąt | statyczna, od strony stołu na prawą ścianę, dalej niż UJ11-18 |
| Kto w kadrze i co robi | Marek oparty plecami o zlew, twarz w 3/4 w LEWO (tam, gdzie wyszła Vera); w klipie odwraca się do okna |
| Czy mówi | nie |
| Ciągłość | kran zakręcony; = koniec UJ11-21 |
| Liczba osób na klatce startowej | 1 |
| Dołącz | 12 klatek STYL S01–S12 (URL w sek. 1.1); wynik bloku K3; M10_mirrored.png (zrób sam, sek. 1.2); <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DABROWSKI_P3_55_glowny.jpg>; <https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DABROWSKI_P3_55_3_4_lewo.jpg> |
| Plik wyniku | `E01_SC10_UJ11-24_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 15 years ago, late the same night: the kitchen ceiling lamp dimmed to a low warm glow; the window is black with scattered city lights; colour grade slightly faded and desaturated, like the other flashback scenes of this series. THE KITCHEN (the same kitchen as in the attached base image K3 from this chat and in the attached kitchen image M10_mirrored.png, already mirrored — use as is; layout fixed for the whole scene): at the LEFT an electric stove with round coil hotplates and control knobs on its back panel, with exactly ONE cream pot, its lid on, and a black kettle on it; above it a small wall shelf with a cutting board and a bowl; next to the stove a wooden counter with drawers; further back on the left a cream refrigerator with its handle on the RIGHT edge of its door and its hinges on the left edge; on the back wall, from left to right: a round red woven wall hanging, a small framed landscape picture, a light switch, an open doorway with a plain wooden frame and a short hallway behind it whose far door is CLOSED, then a tall wooden dresser; on the right wall a window with a net curtain and dark side curtains, a sink cabinet under it and a small metal bin; a striped rug in the middle of the floor; at the RIGHT a round wooden table with exactly THREE wooden chairs: the left chair on the doorway side, the back chair in front of the dresser, the front-right chair nearest the sink. Along the back wall, between the refrigerator and the doorway, the wooden floor is clear and open. Every chair is complete: seat, backrest and four legs standing on the floor. CAMERA: from the table side, toward the right wall, farther back than for the earlier shots of Marek: the sink cabinet and the black window with city lights in the middle of the frame. CHARACTERS: Marek, a grey-haired middle-aged man (the same man as in the attached Marek P3 images, same face): angular face with a strong brow line, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short neat grey hair; a navy V-neck sweater over a cream collared shirt, grey-brown trousers, dark-brown shoes; bare hands. SHOT (START FRAME): medium shot of Marek standing with his back against the sink, facing into the room, his face in 3/4 toward frame-LEFT (where Vera left), both hands resting on the edge of the sink behind him; behind him the black window with city lights. RULES: EXACTLY ONE person in the whole frame, appearing ONCE; the space near the camera is clear; mouths closed, lips together; five fingers on each visible hand; upright posture; every person looks at the people and things named in the SHOT; sides given as frame-left / frame-right (the viewer's left and right); solid furniture and doors; papers, book spines, signs and labels show plain unmarked texture; static camera, crisp focus.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, head bow, open mouth, looking at camera, motion blur, running water, second person
```

#### Blok 26 — UJ11-25 — Warszawa nocą za oknem

**Zależności:** blok: 26 · ujęcie: UJ11-25 · dołącza: K3 · decyzje: — · status: GOTOWY

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | widok przez okno nad zlewem (POV Marka) |
| Kamera / kąt | statyczna |
| Kto w kadrze i co robi | nikt |
| Czy mówi | nie |
| Ciągłość | — |
| Liczba osób na klatce startowej | 0 |
| Dołącz | 12 klatek STYL S01–S12 (URL w sek. 1.1); wynik bloku K3; M10_mirrored.png (zrób sam, sek. 1.2) |
| Plik wyniku | `E01_SC10_UJ11-25_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 15 years ago, late the same night: the kitchen ceiling lamp dimmed to a low warm glow; the window is black with scattered city lights; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: the view through the kitchen window above the sink (the window on the right wall of the attached kitchen image M10_mirrored.png, already mirrored — use as is; the same tenement houses as seen there in daylight). SHOT (START FRAME): view through the kitchen window at night, static: scattered lit windows and street lamps, tenement houses in the distance, a faint reflection of the dim kitchen lamp in the glass; the edges of the net curtain at the sides of the frame; plain, unmarked shop fronts. RULES: an empty scene: the whole frame shows only the place and its objects; the space near the camera is clear; sides given as frame-left / frame-right (the viewer's left and right); solid furniture and doors; papers, book spines, signs and labels show plain unmarked texture; static camera, crisp focus.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, head bow, open mouth, looking at camera, motion blur, people, person, hands, reflection of a person, shadow of a person, readable sign, daylight
```

## 8. Obrazy wzorcowe gabinetu Very BV1–BV4 — do akceptacji właściciela (ECHO-228)

Cztery obrazy wzorcowe gabinetu według karty P3 (sek. 1 „Gabinet Very”, sek. 3, sek. 5 pkt 3): BV1 widok główny „przed”, BV2 „w trakcie”, BV3 na drzwi, BV4 z boku na biurko z krzesłem. **Tylna ściana gładka, bez okna.** Bez ludzi. Po wygenerowaniu: plansza 4 obrazów z dużymi podpisami → właściciel akceptuje albo wskazuje poprawki. Dopiero po akceptacji powstają prompty bloków 27–45 (sek. 9) i zmienia się ich status.

#### Blok BV1 — gabinet Very „przed” — widok główny

**Zależności:** blok: BV1 · ujęcie: — · dołącza: — · decyzje: P3-D12 · status: WZORZEC DO AKCEPTACJI

| Pole | Wartość |
|---|---|
| Co pokazuje | widok główny na tylną ścianę; lewa ściana z 3 ramkami i pełną półką; drzwi otwarte w prawej ścianie |
| Ramki (P3-D12) | dokładnie 3, bez pustych miejsc |
| Źródło | karta sek. 1, 3, 5 pkt 3a; ECHO-228 |
| Liczba osób na klatce startowej | 0 |
| Dołącz | 12 klatek STYL S01–S12 (URL w sek. 1.1) |
| Plik wyniku | `E01_SC10_BAZA_gabinet_Very_przed.png` |

Prompt — obraz wzorcowy:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 15 years ago, a few weeks later, daytime: cold, empty, even light in the room; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: Vera's university office (fixed layout for all four base images): on the LEFT wall framed photographs and a bookshelf with books; a wooden desk across the middle of the room; exactly ONE plain wooden chair at the right end of the desk (on the room side), empty; in the RIGHT wall the door stands fully OPEN, inward, its leaf resting flat against the wall; a clear strip of floor from the door to the chair and between the left wall and the desk; exactly ONE open cardboard box (box A) on the left end of the desk, partly filled with books; exactly ONE taped-shut cardboard box (box B) and exactly ONE closed suitcase standing upright on the floor under the left wall; the back wall is a plain, pale, smooth wall. The photographs show only soft, unrecognisable shapes and colours. TASK: design this room as a location reference. Camera at eye level looking at the back wall, the desk across the middle of the frame; the left wall with exactly THREE framed photographs, evenly spaced, and a full bookshelf; the open door in the right wall; the plain pale back wall. Box A on the left end of the desk about half full of books. An empty office, ready for the scene. RULES: an empty scene: the whole frame shows only the place and its objects; the space near the camera is clear; sides given as frame-left / frame-right (the viewer's left and right); solid furniture and doors; papers, book spines, signs and labels show plain unmarked texture; static camera, crisp focus.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, head bow, open mouth, looking at camera, motion blur, people, person, hands, reflection of a person, shadow of a person, window, readable book titles, faces in photos, third box, second suitcase, closed door
```

#### Blok BV2 — gabinet Very „w trakcie”

**Zależności:** blok: BV2 · ujęcie: — · dołącza: BV1 · decyzje: P3-D12 · status: WZORZEC DO AKCEPTACJI

| Pole | Wartość |
|---|---|
| Co pokazuje | ten sam pokój i kamera co BV1; ściana prawie pusta |
| Ramki (P3-D12) | 1 ramka + 2 jaśniejsze prostokąty |
| Źródło | karta sek. 3, 5 pkt 3b; ECHO-228 |
| Liczba osób na klatce startowej | 0 |
| Dołącz | 12 klatek STYL S01–S12 (URL w sek. 1.1); wynik bloku BV1 |
| Plik wyniku | `E01_SC10_BAZA_gabinet_Very_w_trakcie.png` |

Prompt — obraz wzorcowy:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 15 years ago, a few weeks later, daytime: cold, empty, even light in the room; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: Vera's university office (fixed layout for all four base images): on the LEFT wall framed photographs and a bookshelf with books; a wooden desk across the middle of the room; exactly ONE plain wooden chair at the right end of the desk (on the room side), empty; in the RIGHT wall the door stands fully OPEN, inward, its leaf resting flat against the wall; a clear strip of floor from the door to the chair and between the left wall and the desk; exactly ONE open cardboard box (box A) on the left end of the desk, partly filled with books; exactly ONE taped-shut cardboard box (box B) and exactly ONE closed suitcase standing upright on the floor under the left wall; the back wall is a plain, pale, smooth wall. The photographs show only soft, unrecognisable shapes and colours. TASK: the same room and the same camera as the attached base image BV1. Changes: the left wall now holds exactly ONE framed photograph and TWO lighter rectangles where frames hung; the bookshelf is half empty; box A on the desk is fuller. An empty office, ready for the scene. RULES: an empty scene: the whole frame shows only the place and its objects; the space near the camera is clear; sides given as frame-left / frame-right (the viewer's left and right); solid furniture and doors; papers, book spines, signs and labels show plain unmarked texture; static camera, crisp focus.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, head bow, open mouth, looking at camera, motion blur, people, person, hands, reflection of a person, shadow of a person, window, readable book titles, faces in photos, third box, second suitcase, closed door
```

#### Blok BV3 — gabinet Very — widok na drzwi w prawej ścianie

**Zależności:** blok: BV3 · ujęcie: — · dołącza: BV1, BV2 · decyzje: P3-D12 · status: WZORZEC DO AKCEPTACJI

| Pole | Wartość |
|---|---|
| Co pokazuje | kamera przy lewym końcu biurka, na otwarte drzwi i jasny korytarz |
| Ramki (P3-D12) | jak BV2 (jeśli widoczne) |
| Źródło | karta sek. 5 pkt 3c; ECHO-228 |
| Liczba osób na klatce startowej | 0 |
| Dołącz | 12 klatek STYL S01–S12 (URL w sek. 1.1); wynik bloku BV1; wynik bloku BV2 |
| Plik wyniku | `E01_SC10_BAZA_gabinet_Very_drzwi.png` |

Prompt — obraz wzorcowy:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 15 years ago, a few weeks later, daytime: cold, empty, even light in the room; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: Vera's university office (fixed layout for all four base images): on the LEFT wall framed photographs and a bookshelf with books; a wooden desk across the middle of the room; exactly ONE plain wooden chair at the right end of the desk (on the room side), empty; in the RIGHT wall the door stands fully OPEN, inward, its leaf resting flat against the wall; a clear strip of floor from the door to the chair and between the left wall and the desk; exactly ONE open cardboard box (box A) on the left end of the desk, partly filled with books; exactly ONE taped-shut cardboard box (box B) and exactly ONE closed suitcase standing upright on the floor under the left wall; the back wall is a plain, pale, smooth wall. The photographs show only soft, unrecognisable shapes and colours. TASK: the same room as the attached base images BV1 and BV2, camera inside the room near the left end of the desk, looking at the door in the right wall: the door stands fully open inward, its leaf flat against the wall; through the doorway, about 0.9 m wide, a bright, empty university corridor softly out of focus. An empty office, ready for the scene. RULES: an empty scene: the whole frame shows only the place and its objects; the space near the camera is clear; sides given as frame-left / frame-right (the viewer's left and right); solid furniture and doors; papers, book spines, signs and labels show plain unmarked texture; static camera, crisp focus.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, head bow, open mouth, looking at camera, motion blur, people, person, hands, reflection of a person, shadow of a person, closed door, door leaf in the doorway, window
```

#### Blok BV4 — gabinet Very — z boku na biurko z krzesłem

**Zależności:** blok: BV4 · ujęcie: — · dołącza: BV1, BV2 · decyzje: P3-D12 · status: WZORZEC DO AKCEPTACJI

| Pole | Wartość |
|---|---|
| Co pokazuje | z boku biurka: lewa ściana i pudło A z lewej, krzesło w środku-prawo, otwarte drzwi przy prawej krawędzi |
| Ramki (P3-D12) | jak BV2 |
| Źródło | karta sek. 5 pkt 3d; ECHO-228 |
| Liczba osób na klatce startowej | 0 |
| Dołącz | 12 klatek STYL S01–S12 (URL w sek. 1.1); wynik bloku BV1; wynik bloku BV2 |
| Plik wyniku | `E01_SC10_BAZA_gabinet_Very_z_boku.png` |

Prompt — obraz wzorcowy:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 15 years ago, a few weeks later, daytime: cold, empty, even light in the room; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: Vera's university office (fixed layout for all four base images): on the LEFT wall framed photographs and a bookshelf with books; a wooden desk across the middle of the room; exactly ONE plain wooden chair at the right end of the desk (on the room side), empty; in the RIGHT wall the door stands fully OPEN, inward, its leaf resting flat against the wall; a clear strip of floor from the door to the chair and between the left wall and the desk; exactly ONE open cardboard box (box A) on the left end of the desk, partly filled with books; exactly ONE taped-shut cardboard box (box B) and exactly ONE closed suitcase standing upright on the floor under the left wall; the back wall is a plain, pale, smooth wall. The photographs show only soft, unrecognisable shapes and colours. TASK: the same room as the attached base images BV1 and BV2, camera from the side of the desk so that the left wall with the shelf and box A are at frame-LEFT, the chair at the right end of the desk is in the middle-right and the open door is at the frame-RIGHT edge; the clear floor from the door to the chair; box B and the suitcase under the left wall in view. An empty office, ready for the scene. RULES: an empty scene: the whole frame shows only the place and its objects; the space near the camera is clear; sides given as frame-left / frame-right (the viewer's left and right); solid furniture and doors; papers, book spines, signs and labels show plain unmarked texture; static camera, crisp focus.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, head bow, open mouth, looking at camera, motion blur, people, person, hands, reflection of a person, shadow of a person, extra chairs, closed door, window
```

## 9. Bloki gabinetu Very 27–45 — ON HOLD (bez promptów)

**ON HOLD — czeka na akceptację BV1–BV4 przez właściciela** (ECHO-228; ECHO-227 pkt 3: do generowania idą wyłącznie ujęcia gotowe). Treść ujęć jest w karcie `KARTY_UJEC_P3.md` sek. 4 (UJ11-26…44); prompty powstaną po akceptacji obrazów wzorcowych i przejdą tę samą kontrolę.

#### Blok 27 — UJ11-26 — gabinet Very, pakowanie

**Zależności:** blok: 27 · ujęcie: UJ11-26 · dołącza: BV1 · decyzje: P3-D5, P3-D12, P3-STR · status: ON HOLD

- **ON HOLD:** czeka na akceptację BV1–BV4 przez właściciela (ECHO-228).
- Inscenizacja: karta sek. 4 UJ11-26; liczba osób na klatce startowej: 1.

#### Blok 28 — UJ11-27 — dłonie: zdjęcie ze ściany do pudła (insert)

**Zależności:** blok: 28 · ujęcie: UJ11-27 · dołącza: BV1 · decyzje: P3-D5, P3-D12, P3-D14, P3-STR · status: ON HOLD

- **ON HOLD:** czeka na akceptację BV1–BV4 przez właściciela (ECHO-228).
- Inscenizacja: karta sek. 4 UJ11-27; liczba osób na klatce startowej: 1.

#### Blok 29 — UJ11-28 — Aga stoi w drzwiach

**Zależności:** blok: 29 · ujęcie: UJ11-28 · dołącza: BV3 · decyzje: P3-D12, P3-STR · status: ON HOLD

- **ON HOLD:** czeka na akceptację BV1–BV4 przez właściciela (ECHO-228).
- Inscenizacja: karta sek. 4 UJ11-28; liczba osób na klatce startowej: 1.

#### Blok 30 — UJ11-29 — „Naprawdę wyjeżdżasz.”

**Zależności:** blok: 30 · ujęcie: UJ11-29 · dołącza: BV3 · decyzje: P3-D12, P3-STR · status: ON HOLD

- **ON HOLD:** czeka na akceptację BV1–BV4 przez właściciela (ECHO-228).
- Inscenizacja: karta sek. 4 UJ11-29; liczba osób na klatce startowej: 1.

#### Blok 31 — UJ11-30 — „Tak.”

**Zależności:** blok: 31 · ujęcie: UJ11-30 · dołącza: BV2 · decyzje: P3-D5, P3-D12, P3-STR · status: ON HOLD

- **ON HOLD:** czeka na akceptację BV1–BV4 przez właściciela (ECHO-228).
- **Audio:** okno do aktualizacji po audio v4 (P3-015/P3-022 dogrywane, ECHO-231); do tego czasu ON HOLD także z tego powodu.
- Inscenizacja: karta sek. 4 UJ11-30; liczba osób na klatce startowej: 1.

#### Blok 32 — UJ11-31 — „Do Norwegii.”

**Zależności:** blok: 32 · ujęcie: UJ11-31 · dołącza: BV3 · decyzje: P3-D12, P3-STR · status: ON HOLD

- **ON HOLD:** czeka na akceptację BV1–BV4 przez właściciela (ECHO-228).
- Inscenizacja: karta sek. 4 UJ11-31; liczba osób na klatce startowej: 1.

#### Blok 33 — UJ11-32 — „Jest projekt w Oslo…”

**Zależności:** blok: 33 · ujęcie: UJ11-32 · dołącza: BV2 · decyzje: P3-D5, P3-D12, P3-STR · status: ON HOLD

- **ON HOLD:** czeka na akceptację BV1–BV4 przez właściciela (ECHO-228).
- Inscenizacja: karta sek. 4 UJ11-32; liczba osób na klatce startowej: 1.

#### Blok 34 — UJ11-33 — „To nie dlatego.”

**Zależności:** blok: 34 · ujęcie: UJ11-33 · dołącza: BV3 · decyzje: P3-D12, P3-STR · status: ON HOLD

- **ON HOLD:** czeka na akceptację BV1–BV4 przez właściciela (ECHO-228).
- Inscenizacja: karta sek. 4 UJ11-33; liczba osób na klatce startowej: 1.

#### Blok 35 — UJ11-34 — „Nie tylko dlatego.”

**Zależności:** blok: 35 · ujęcie: UJ11-34 · dołącza: BV2 · decyzje: P3-D5, P3-D12, P3-STR · status: ON HOLD

- **ON HOLD:** czeka na akceptację BV1–BV4 przez właściciela (ECHO-228).
- Inscenizacja: karta sek. 4 UJ11-34; liczba osób na klatce startowej: 1.

#### Blok 36 — UJ11-35 — Aga podchodzi i siada przy biurku — TRYB KLATEK (start + koniec)

**Zależności:** blok: 36 · ujęcie: UJ11-35 · dołącza: BV4 · decyzje: P3-D5, P3-D12, P3-STR · status: ON HOLD

- **ON HOLD:** czeka na akceptację BV1–BV4 przez właściciela (ECHO-228).
- Inscenizacja: karta sek. 4 UJ11-35; liczba osób na klatce startowej: 2.

#### Blok 37 — UJ11-36 — „Nie musisz uciekać…”

**Zależności:** blok: 37 · ujęcie: UJ11-36 · dołącza: BV4 · decyzje: P3-D12, P3-STR, Q83 · status: ON HOLD

- **ON HOLD:** czeka na akceptację BV1–BV4 przez właściciela (ECHO-228).
- Inscenizacja: karta sek. 4 UJ11-36; liczba osób na klatce startowej: 1.

#### Blok 38 — UJ11-37 — „Aga.”

**Zależności:** blok: 38 · ujęcie: UJ11-37 · dołącza: BV2 · decyzje: P3-D5, P3-D12, P3-STR · status: ON HOLD

- **ON HOLD:** czeka na akceptację BV1–BV4 przez właściciela (ECHO-228).
- Inscenizacja: karta sek. 4 UJ11-37; liczba osób na klatce startowej: 1.

#### Blok 39 — UJ11-38 — „Co?”

**Zależności:** blok: 39 · ujęcie: UJ11-38 · dołącza: BV3 · decyzje: P3-D12, P3-STR · status: ON HOLD

- **ON HOLD:** czeka na akceptację BV1–BV4 przez właściciela (ECHO-228).
- **Audio:** okno do aktualizacji po audio v4 (P3-015/P3-022 dogrywane, ECHO-231); do tego czasu ON HOLD także z tego powodu.
- Inscenizacja: karta sek. 4 UJ11-38; liczba osób na klatce startowej: 1.

#### Blok 40 — UJ11-39 — „Muszę wyjechać…”

**Zależności:** blok: 40 · ujęcie: UJ11-39 · dołącza: BV2 · decyzje: P3-D5, P3-D12, P3-STR · status: ON HOLD

- **ON HOLD:** czeka na akceptację BV1–BV4 przez właściciela (ECHO-228).
- Inscenizacja: karta sek. 4 UJ11-39; liczba osób na klatce startowej: 1.

#### Blok 41 — UJ11-40 — Aga patrzy na matkę

**Zależności:** blok: 41 · ujęcie: UJ11-40 · dołącza: BV4 · decyzje: P3-D5, P3-D12, P3-STR · status: ON HOLD

- **ON HOLD:** czeka na akceptację BV1–BV4 przez właściciela (ECHO-228).
- Inscenizacja: karta sek. 4 UJ11-40; liczba osób na klatce startowej: 2.

#### Blok 42 — UJ11-41 — „Wrócisz?”

**Zależności:** blok: 42 · ujęcie: UJ11-41 · dołącza: BV3 · decyzje: P3-D12, P3-STR · status: ON HOLD

- **ON HOLD:** czeka na akceptację BV1–BV4 przez właściciela (ECHO-228).
- Inscenizacja: karta sek. 4 UJ11-41; liczba osób na klatce startowej: 1.

#### Blok 43 — UJ11-42 — „Zadzwonię, kiedy dojadę.”

**Zależności:** blok: 43 · ujęcie: UJ11-42 · dołącza: BV2 · decyzje: P3-D5, P3-D12, P3-STR · status: ON HOLD

- **ON HOLD:** czeka na akceptację BV1–BV4 przez właściciela (ECHO-228).
- Inscenizacja: karta sek. 4 UJ11-42; liczba osób na klatce startowej: 1.

#### Blok 44 — UJ11-43 — cisza: to nie jest odpowiedź

**Zależności:** blok: 44 · ujęcie: UJ11-43 · dołącza: BV4 · decyzje: P3-D5, P3-D12, P3-STR · status: ON HOLD

- **ON HOLD:** czeka na akceptację BV1–BV4 przez właściciela (ECHO-228).
- Inscenizacja: karta sek. 4 UJ11-43; liczba osób na klatce startowej: 2.

#### Blok 45 — UJ11-44 — Vera wraca do pakowania, Aga patrzy

**Zależności:** blok: 45 · ujęcie: UJ11-44 · dołącza: BV2, BV4 · decyzje: P3-D5, P3-D12, P3-STR · status: ON HOLD

- **ON HOLD:** czeka na akceptację BV1–BV4 przez właściciela (ECHO-228).
- Inscenizacja: karta sek. 4 UJ11-44; liczba osób na klatce startowej: 2.

## 10. Otwarte decyzje wpływające na obraz

Numeracja P3-D… dotyczy tylko sceny 10. P3-D8…P3-D10 nieużywane. Rozstrzygnięte: P3-D1 (ECHO-228), P3-D2 (ECHO-229), P3-D7 (ECHO-231), P3-D11 (ECHO-229: kuchenka elektryczna jak w sc. 7). Pozostałe (9 decyzji bez ECHO, w tym P3-STR/Q49 i UJ11-36/Q83) są nieblokujące; prompty zawierają wariant A z arkusza `docs/produkcja/DECYZJE_DO_WLASCICIELA_sc9-12.md`, a plik dostaje dopisek `_DOMYSLNY` przed `.png`, dopóki decyzja nie ma wpisu ECHO.

| Nr | Decyzja | Wariant w promptach | Bloki |
|---|---|---|---|
| P3-D3 (Q62) | które drzwi to gabinet Marka | drugie po prawej | 1, 3, 4 |
| P3-D4 (Q68) | gabinet Marka bez zmian po 25 latach | bez zmian | 2 |
| P3-D5 (Q47) | kolor włosów Very | jak referencja (jasne z siwizną) | 1, 3, 4, 5, 6, 7, 9, 11, 13, 15, 16, 17, 18, 20, 23, 24; ON HOLD: 27, 28, 31, 33, 35, 36, 38, 40, 41, 43, 44, 45 |
| P3-D6 (Q58) | strój Marka | granatowy sweter w serek | 2, 17, 19, 21, 22, 25 |
| P3-D12 (Q50) | ramki w gabinecie Very | BV1: 3; od BV2: 1 + 2 jaśniejsze prostokąty | BV1–BV4; ON HOLD: 27–45 |
| P3-D13 (Q64) | ścierka po przeniesieniu garnka | złożona na stole obok garnka | 9, 12, 16 |
| P3-D14 (Q69) | UJ11-27: zdjęcie „tyłem do kamery” | kamera z boku wzdłuż ściany | ON HOLD: 28 |
| P3-STR (Q49) | strój Very i Agi w kuchni i w gabinecie „kilka tygodni później” | ten sam strój we wszystkich częściach sceny 10 (Vera: czarny żakiet, kremowa bluzka; Aga: szarobrązowy sweter, dżinsy) | kuchnia (Vera lub Aga w kadrze): 5–18, 20, 23, 24; ON HOLD: 27–45 |
| Q83 (UJ11-36) | długość ujęcia „Nie musisz uciekać…”: 12 s czy 8 s | 12 s (wpływa na klip, nie na obraz) | ON HOLD: 37 |

W macierzy (sek. 6, nagłówki bloków, karta A0.6 pkt 10, instrukcja krok 5) Q49 ma kod `P3-STR`, a Q83 kod `Q83`, tak jak pozostałe decyzje domyślne: bloki z `P3-STR` (36 bloków: 5–18, 20, 23, 24, 27–45) i blok 37 z `Q83` dostają `_DOMYSLNY`, dopóki nie ma wpisu ECHO. Statusy bez zmian (bloki 5–24 GOTOWY, 27–45 ON HOLD). Żaden blok nie dołącza wyniku bloków 5–45, więc domknięcie przechodnie nie dodaje innych bloków (sprawdzone skryptem: 0 naruszeń).

## 11. Nazwy plików i co odesłać

- **Wzór:** `E01_SC10_<ujęcie>_<start|koniec>.png` (np. `E01_SC10_UJ11-08b_koniec.png`); obrazy bazowe i wzorcowe: `E01_SC10_BAZA_kuchnia_wieczor_KA.png`, `E01_SC10_BAZA_kuchnia_wieczor_KC.png`, `E01_SC10_BAZA_kuchnia_noc_KA.png`, `E01_SC10_BAZA_gabinet_Very_przed.png`, `E01_SC10_BAZA_gabinet_Very_w_trakcie.png`, `E01_SC10_BAZA_gabinet_Very_drzwi.png`, `E01_SC10_BAZA_gabinet_Very_z_boku.png`. Dopisek `_DOMYSLNY` przed `.png`, dopóki decyzja bloku jest otwarta (sek. 10).
- **Format:** PNG 1920×1080, 16:9, bez pasów. **Gdzie:** `media/grafika_wyniki/E01_sc10/` + raport weryfikacji `.md` tej samej nazwy (wzór `media/grafika_wyniki/E01_sc7_sc8/`).
- **Komplet tej wersji:** 3 bazowe (K1–K3) + 4 wzorcowe (BV1–BV4) + 26 startowych + 1 końcowa = 34 obrazy. Bloki 27–45 (19 startowych + 1 końcowa UJ11-35) — po akceptacji BV1–BV4.
- Każdy plik przechodzi wewnętrzną kontrolę (Evaluator wg `docs/produkcja/CHECKLISTY_KONTROLI_E01.md`, potem Final Control) przed wideo (ECHO-155, ECHO-215, ECHO-216, ECHO-219).

## 12. Źródła tego briefu

- `docs/produkcja/wideo/KARTY_UJEC_P3.md` (A0.6 nadrzędna; A0.4, A0.5, sek. 1–5); `docs/produkcja/wideo/KARTY_UJEC_P2.md` sek. 1 „Kuchnia (M10)” (układ sc. 7).
- `autobot/DECYZJE.md`: ECHO-213 (okna ust), ECHO-219 (akceptuje kontrola wewnętrzna), ECHO-223 (wiek bez liczby), ECHO-226, ECHO-227 z uzupełnieniem (bramka gotowości, lekcje), ECHO-228, ECHO-229, ECHO-230, ECHO-231; wcześniejsze: ECHO-073…075, -081, -138, -142, -150, -152, -182, -190.
- `docs/produkcja/grafika/OCENA_POPRAWKI_PACZKA_01_r1.md`, `docs/produkcja/grafika/FC_KLATEK_sc7_sc8_P01_a.md`…`_d.md`; `docs/produkcja/REJESTR_BLEDOW_E01.md` (B-227…B-238); `docs/produkcja/CHECKLISTY_KONTROLI_E01.md` sek. 0 (BG-01…BG-07).
- `docs/produkcja/DECYZJE_DO_WLASCICIELA_sc9-12.md` (Q43–Q69); `docs/produkcja/NUMERACJA_SCEN_E01.md`; R01, R02, A05 (SL-UW-01…05).

## 13. Bramka gotowości BG-01…BG-07 (stan tej wersji, 2026-12-09)

Wynik bramki: **NIE PRZESZŁA** — nie generować niczego (także bloków GOTOWY), dopóki BG-01…BG-07 nie mają TAK z dowodem oraz ocen Evaluatora i Final Control (B-238, ECHO-227). Sprawdzenia mechaniczne tej wersji: macierz wypisana skryptem z 4 miejsc (nagłówki bloków, sek. 6, karta A0.6, instrukcja krok 5) — po 52 wiersze, diff = 0; 45 unikalnych adresów https w briefie, karcie i instrukcji — `curl -sI` = 200 dla każdego; 34 prompty pozytywne bez zaprzeczeń i bez wieku liczbą żadnej postaci (Vera, Aga, Marek, doktorantka — słowami: „a middle-aged woman”, „a grey-haired middle-aged man”, „a young woman”; także blok WKLEJ NAJPIERW i tabela postaci w instrukcji; ECHO-223), sprawdzone szerokim skanem (runda 4, ECHO-238): każda samodzielna liczba 1–2-cyfrowa w briefie, karcie i instrukcji (wyrażenie `(?<![0-9A-Za-z_])[0-9]{1,2}(?![0-9A-Za-z_])`, bez adresów URL i nazw plików), każde trafienie sklasyfikowane (czas, zakres okna, numer bloku/ujęcia/sekcji, identyfikator ECHO/Q/B, liczba osób lub rekwizytów, cm/m/px/dB/%, koszt, data, wiek) i przejrzane ręcznie. Wynik: w blokach kodu (34 prompty + negative, WKLEJ NAJPIERW) i w całej instrukcji wiek liczbą = 0; jedyna liczba lat w promptach to epoka „about 15 years ago” (ECHO-150). Wiek liczbą zostaje tylko w polskim tekście roboczym (nie w promptach): brief sek. 4 (ok. 49, ok. 55, ok. 27) i sek. 1.3 (ok. 35), karta A0.6 pkt 7, „Epoka w poleceniach” i sek. 2 — odczyt ECHO-223 jak w ocenie r2; bloki ON HOLD (27–45) — 0 promptów.

| Punkt | Wymóg (CHECKLISTY sek. 0) | Dowód w tej wersji | Wynik |
|---|---|---|---|
| BG-01 | decyzje blokujące rozstrzygnięte z ECHO | P3-D1 → ECHO-228, P3-D2 → ECHO-229, P3-D11 → ECHO-229, P3-D7 → ECHO-231 (sek. 0.1; nagłówki `## ECHO-228`, `## ECHO-229`, `## ECHO-231` w `autobot/DECYZJE.md`). Prompty zawierają jednak wariant A 9 decyzji bez ECHO: P3-D3 (Q62), P3-D4 (Q68), P3-D5 (Q47), P3-D6 (Q58), P3-D12 (Q50), P3-D13 (Q64), P3-D14 (Q69), P3-STR (Q49, strój Very i Agi), UJ11-36 (Q83, 12 s czy 8 s) — „decyzja bez ECHO = NIE”. | ☐ TAK ☒ NIE |
| BG-02 | karty zgodne z zaakceptowanym audio i z decyzjami | karta A0.6: `media/audio_scen/E01/E01_SCENA10_dialog_v3.flac`, sha256 `f865200063d0a6c56f25f3c46b4fd2a95336fc41542997b900703d6124b4b8af`; okna ust i czasy ruchów/dźwięków bez zmian (liczby w sek. 3, 4, A0.5 sprawdzone skryptem); `docs/produkcja/wideo/FC_KARTY_ECHO213_sc10_sc12_T5.md` PASS dotyczy okien sprzed zmiany inscenizacji — nowa inscenizacja kuchni (A0.6) czeka na ocenę FC; UJ11-30 i UJ11-38 ON HOLD (okno do aktualizacji po audio v4, ECHO-231). | ☐ TAK ☒ NIE |
| BG-03 | referencje istnieją, raw URL = 200 | 45 adresów (12 STYL, 3 klatki wzorca UJ8-22/-26/-30, M10 `glowny`, postacie P3, M03, M04, UJ3-01, UJ3-10, pliki tekstowe) — wszystkie 200 (2026-12-09). | ☒ TAK ☐ NIE |
| BG-04 | brief i instrukcja tylko z ujęciami gotowymi | bloki 27–45 są w briefie i instrukcji jako ON HOLD bez promptów (polecenie zlecenia, ECHO-227 pkt 3); bloki 1–26, K1–K3, BV1–BV4 mają wariant domyślny `_DOMYSLNY` (BG-01) — ECHO-227 pkt 3: „nie wystarczy oznaczenie wstrzymane ani wariant domyślny”. | ☐ TAK ☒ NIE |
| BG-05 | macierz spójna, dziedziczenie statusów | sek. 6: żaden blok GOTOWY nie dołącza bloku WZORZEC DO AKCEPTACJI ani ON HOLD (kontrola skryptem: 0 naruszeń); BV2–BV4 dziedziczą WZORZEC DO AKCEPTACJI po BV1; 27–45 ON HOLD. | ☒ TAK ☐ NIE |
| BG-06 | niezależna ocena Evaluatora i Final Control | brak — ta wersja (runda 1) czeka na Evaluatora i FC. | ☐ TAK ☒ NIE |
| BG-07 | lekcje z poprzedniej paczki | sek. 0 — tabela „lekcje z paczki 01 sc. 7–8 → co zmieniono tutaj” (B-227…B-238, ECHO-226, ECHO-223, FC P01-a…d). | ☒ TAK ☐ NIE |
