# Brief grafiki E01 — scena 10 (dawny blok P3, „Zdrada”): klatki startowe do wklejenia w czat generujący obrazy

Plik dla zewnętrznego systemu generowania obrazów (czat). Ten plik nic nie generuje i nic nie kosztuje. Grafika w repozytorium jest wstrzymana (ECHO-201, ECHO-202): generacja odbywa się wyłącznie poza repozytorium, z decyzji właściciela. Wariant, w którym czat sam pobiera pliki z GitHuba: `media/grafika_brief/INSTRUKCJA_DLA_CZATU_sc10.md`.

- **Scena (numer w filmie):** scena 10 = dawny blok P3 (oznaczenia ujęć `UJ11-…`, karta `docs/produkcja/wideo/KARTY_UJEC_P3.md`) — wg `docs/produkcja/NUMERACJA_SCEN_E01.md`. Scenę 9 i wstawkę T−7 opracowuje osobny brief.
- **Liczba ujęć w karcie: 45** (UJ11-01…44, z czego UJ11-08 to dwa klipy: 08a i 08b). **Liczba promptów klatek startowych w tym briefie: 45** (bloki 1–45, po jednym na ujęcie). Ujęcia w trybie klatek (start + koniec) według karty: UJ11-08b i UJ11-35 — **2** prompty klatek końcowych. Przed nimi **3** obrazy bazowe kuchni (K1–K3) i **4** obrazy bazowe gabinetu Very (BV1–BV4, BLOKADA), których wymaga karta (sek. 5).
- **Stan źródeł:** karta P3 z sekcją A0 (w tym A0.3 okna mowy z plików i A0.4 uzupełnienia przed klatkami, temat PRZYGOTOWANIE-sc10-P3), analiza `docs/produkcja/wideo/ANALIZA_gotowosci_scena10_P3.md`, scenariusz E01 SCENA 10 po ECHO-209/210, decyzje do ECHO-217. Każda klatka startowa ma usta zamknięte (B-113, K-17), więc okna mowy nie zmieniają obrazów.
- **Zasada dla decyzji (sek. 6):** każdy blok ma w nagłówku pełną listę decyzji, od których zależy jego treść. **P3-D1** (gabinet Very, BV1–BV4 i bloki 27–45) = **BLOKADA**, nie generować. **P3-D2** (kuchnia, K1–K3 i bloki 5–26) = **czekać** na słowo właściciela. Dla pozostałych decyzji (P3-D3…D6, P3-D11…D14) bez decyzji generuj wariant domyślny opisany w bloku i oznacz plik `_DOMYSLNY` (np. `E01_SC10_UJ11-01_start_DOMYSLNY.png`); po decyzji zgodnej z domyślnym usuwa się dopisek, po innej — blok generuje się ponownie. Dziś w wariancie domyślnym można więc zrobić tylko bloki 1–4.
- **Macierz blok × decyzja (z treści promptów; ta sama w sek. 6, w karcie A0.4 pkt 10, w analizie sek. 8 i w instrukcji czatu):** K1–K3: P3-D2, P3-D11 · BV1–BV4: P3-D1, P3-D12 · bloki 1, 3, 4: P3-D3, P3-D5 · blok 2: P3-D4, P3-D6 · bloki 5–26: P3-D2, P3-D11, do tego P3-D5 (5, 6, 7, 9, 11, 13, 15, 16, 17, 18, 20, 23, 24), P3-D6 (17, 19, 21, 22, 25), P3-D13 (9, 12, 16) · bloki 27–45: P3-D1, P3-D12, do tego P3-D5 (27, 28, 31, 33, 35, 36, 38, 40, 41, 43, 44, 45), P3-D14 (28). Żaden blok nie jest wolny od decyzji.

## 0. Instrukcja dla właściciela (jak tego użyć)

1. Otwórz nowy czat. Najpierw załącz 12 klatek STYL (`media/grafika_brief/STYL/`) w dwóch wiadomościach po 6 (najpierw `STYL_sc05_*`, potem `STYL_sc06_*`) z dopiskiem „style reference, wait”.
2. Wklej **cały blok z sekcji 1 („WKLEJ NAJPIERW”)** i dołącz do tej samej wiadomości obrazy wymienione nad blokiem. Czat ma tylko potwierdzić i czekać.
3. Wklejaj **bloki z sekcji 5 po kolei**: bloki 1–4 (wariant domyślny, pliki `_DOMYSLNY`); po decyzji P3-D2 — K1, K2, K3, potem bloki 5–26 (pozostałe decyzje w wariancie domyślnym, `_DOMYSLNY`); po decyzji P3-D1 — BV1…BV4, potem bloki 27–45. Do jednej wiadomości jeden blok (prompt + negative prompt), z plikami z pola „Dołącz”.
4. Po każdym obrazie sprawdź go (lista w sekcji 2.4; pełna kontrola: `media/grafika_brief/INSTRUKCJA_WERYFIKACJI_ZDJEC.md` z mapami z sekcji 3–4 tego briefu). Dobry — zapisz pod nazwą z bloku i napisz „dalej”. Zły — napisz, co poprawić (czat poprawia tylko to miejsce).
5. **Proporcje 16:9** podane w każdym prompcie; obrazu z czarnymi pasami, ramką albo w innych proporcjach nie przyjmuj (B-103, K-14).
6. Gotowe pliki trafiają do `media/grafika_wyniki/E01_sc10/`, uwagi Wideo do klatek — do `media/grafika_brief/REJESTR_UWAG_WIDEO_DO_KLATEK.md` (ECHO-216, ECHO-217).

## 1. WKLEJ NAJPIERW (instrukcja dla czatu)

Dołącz do tej wiadomości (jako obrazy): `media/referencje/postacie/VERA_P3_49_glowny.jpg`, `media/referencje/postacie/AGA_P3_19_glowny.jpg`, `media/referencje/postacie/DABROWSKI_P3_55_glowny.jpg`, `media/referencje/postacie/DOKTORANTKA_P3_27_glowny.jpg`, `media/referencje/miejsca/M03_UW_KORYTARZ_WYDZIALU_glowny.jpg`, `media/referencje/miejsca/M04_UW_GABINET_DABROWSKIEGO_glowny.jpg`, `media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_widok_E.jpg`, `media/blokP1/klatki/UJ3-01_start_v3.jpg`. Jeśli czat przyjmuje mniej obrazów w jednej wiadomości, dołącz je w kilku wiadomościach z dopiskiem „reference, wait”.

```text
First I attached the images from the STYL folder: they are frames from finished scenes of this series and they are the
style reference for every image you make, ONLY for the drawing style, light and colour (line art, shading, palette).
They are NOT a reference for faces or age: in them Vera is 24 and Dabrowski is 30, and they show other places. Faces and
ages come only from the character reference images I attach now. Open mouths and props seen in the STYL frames (for
example a smartphone at the ear, a backpack, a map) are not a pattern to copy.
You are helping me produce START FRAMES (single still images) for an animated mini-series. Each frame is the first
frame of a short video clip that will be animated later by a separate video generator, so every image must be a clean,
calm, consistent film frame.

PROJECT: an anime mini-series, episode E01, scene 10: Warsaw, about 15 years ago (a flashback). Three places:
- a university faculty corridor and, seen through a door gap, Marek's office (daytime): Vera, about 49, walks past and
  sees her husband Marek, about 55, too close to a doctoral student, about 27;
- the family kitchen in the evening (Vera and her daughter Aga, 19) and late the same night (Vera and Marek);
- Vera's university office a few weeks later, while she packs (Vera and Aga).
The character images I attach now: Vera at 49, Aga at 19, Marek at 55, the doctoral student at 27. The series also has
these people at other ages (Vera 24, 35, 52 and 64; Aga as a small child and at 34; Marek at 30 and 41): never use those.

STYLE (always): modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime
background art like a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look.
Keep exactly the drawing style, faces, hair and clothes of the character reference images I attach.

FORMAT (always): landscape 16:9 widescreen, target 1920x1080, full frame. No black bars, no borders, no panel frames,
no speech bubbles. If you cannot make 16:9, tell me instead of adding bars.

RULES (always, in every image):
1. No text anywhere: no letters, numbers, logos, watermarks, captions. Papers, book spines and signs are unreadable.
2. Exactly the number of people I give for the whole frame, each person appears only once; nobody close to the camera;
   no shoulder or head in the foreground. Vera and the doctoral student (both blond) are never in the same frame.
3. Mouths closed (lips together) in every frame.
4. Five fingers on each hand, no extra hands or limbs; furniture and doors are solid.
5. Nobody bows, not even a small head bow (the story takes place in Poland, not in Asia). Nobody looks at the camera.
6. Left and right are always FRAME-left / FRAME-right (the viewer's left and right).
7. Props: exactly the counts I give; same props, same hands, same places as I describe.
8. Static camera; no motion blur.

WORKFLOW: I will send one numbered block at a time with the files to attach. Generate exactly ONE image per message.
Under the image write the file name given in the block (for example E01_SC10_UJ11-03_start.png) and one line saying
what, if anything, differs from the prompt. Then WAIT for my word "dalej" (= next) before doing anything else.
If I ask for a fix, change only what I point out and keep everything else identical.
Never make a block marked BLOKADA (P3-D1), and never make a block marked CZEKA NA P3-D2 until I write that P3-D2 is decided.
Any other open decision listed in a block header: draw the default variant written in the block and add
_DOMYSLNY to the file name (for example E01_SC10_UJ11-01_start_DOMYSLNY.png).
Reply now only with: "Ready. Waiting for block 1."
```

## 2. Styl, format, paleta, światło i zakazy (dla właściciela)

### 2.1 Styl
- **Anime / manga japońska**, jak cała produkcja (ECHO-073, ECHO-074, ECHO-075, ECHO-081). Blok stylu z `docs/produkcja/referencje/R01_postacie_E01_anime_spec.md` sek. 2 i `docs/produkcja/referencje/R02_miejsca_E01_sc1-10_anime_spec.md`.
- **STYL = tylko styl:** 12 klatek `media/grafika_brief/STYL/` (sceny 5 i 6) to wzór kreski, światła i koloru — NIE twarzy, wieku, ust ani rekwizytów (ocena briefu sc. 7–8 r2 N1, N2). Twarze i wiek wyłącznie z referencji P3 (sek. 3).
- Wzorzec ciągłości korytarza i drzwi: zaakceptowane klatki sceny 5 `media/blokP1/klatki/UJ3-01_start_v3.jpg` (korytarz, drzwi z szybką), `media/blokP1/klatki/UJ3-10_start.jpg` (wnętrze gabinetu Marka) [ECHO-142, ECHO-144].

### 2.2 Format
- **16:9, pełny kadr, bez pasów i ramek**, docelowo 1920×1080 (A02 sek. 1; B-103; K-14). Każdy prompt mówi to wprost.
- Jeden obraz = jedna klatka startowa (albo końcowa) jednego klipu; kamera w klatce statyczna (karta sek. 4).

### 2.3 Paleta i światło
| Miejsce | Pora | Światło i paleta | Źródło |
|---|---|---|---|
| Korytarz wydziału (UJ11-01, -03, -04) | dzień | światło dzienne z okien + świetlówki | karta sek. 1 „Barwa” |
| Gabinet Marka przez szparę (UJ11-02) | dzień | jak scena 5: okno na wprost, ciepła lampka na biurku | karta sek. 1; `UJ3-10_start.jpg` |
| Kuchnia wieczorem (UJ11-05…15) | wieczór | ciepłe światło lampy sufitowej, okno granatowe | karta sek. 1 |
| Kuchnia nocą (UJ11-16…25) | noc | przygaszona lampa, czarne okno ze światłami miasta | karta sek. 1 |
| Gabinet Very (UJ11-26…44) | „kilka tygodni później”, dzień | zimne, puste światło | karta sek. 1 (BEAT L17) |
| Całość | ok. 15 lat temu | lekko wyblakłe jak inne bloki przeszłości; w promptach wyłącznie „about 15 years ago” | karta sek. 1, A0.1; ECHO-150, B-180 |

### 2.4 Zakazy i wymagania (z rejestru błędów, checklist i ocen briefu sc. 7–8 — w każdym prompcie)
- Brak czytelnego tekstu, cyfr, logo (kartki, grzbiety książek, szyldy za oknem); napis „WARSAW. 15 YEARS AGO” dodaje montaż (B-045, B-152, K-13; ECHO-152).
- Liczba osób na **całym kadrze** klatki startowej („EXACTLY N people in the whole frame”), każda raz; nikt przy obiektywie, bez ramienia ani głowy na pierwszym planie (B-006…B-008, K-03; ocena sc. 7–8 r1 U3). Liczby dla każdej klatki: pole „Liczba osób na klatce startowej” w bloku (karta A0.4 pkt 2).
- Usta zamknięte na każdej klatce (B-113, K-17).
- Pięć palców, bez dodatkowych dłoni (B-017, K-05).
- Nikt się nie kłania; przy wejściu, wyjściu i pożegnaniu negative zawiera „head bow” (UJ11-05, -23, -28, -35, -42) (ECHO-190, B-193, KK-01; ocena sc. 7–8 r1 U2). Kiwnięcie Very w UJ11-22 jest w scenariuszu — dozwolone w klipie.
- Strony w układzie kadru (frame-left / frame-right) (K-27). Oś: Vera zawsze z LEWEJ, Marek, doktorantka i Aga z PRAWEJ (karta sek. 1, G-13).
- Rekwizyty liczone wprost (ECHO-182; K-25, K-26) — tabela w sek. 4.
- Strój z obrazu referencyjnego (B-004, K-01). Twarze tylko z referencji P3 (karta A0.4 pkt 7).
- Drzwi korytarza: zawiasy po lewej, klamka-dźwignia po prawej, szybka matowa, bez tablic korkowych (ECHO-138, ECHO-142; G-03, G-04).
- Bez łez (UJ11-03, -17, -39, -42 i inne — scenariusz: „bez dramatyzmu”).

**Szybka kontrola każdego obrazu przez właściciela:** 16:9 bez pasów; liczba osób; twarz, wiek i strój jak na referencji P3; usta zamknięte; rekwizyty — liczba, ręka, miejsce; strony lewo/prawo; drzwi (zawiasy/klamka/stan); brak krzesełka dziecięcego w kuchni; brak tekstu; brak ukłonu.

## 3. Karty postaci (stan w TEJ scenie)

| Postać | Wiek | Twarz | Włosy | Strój w scenie | Rekwizyty | Stałe cechy ciągłości | Referencje (dołączać) | Źródło |
|---|---|---|---|---|---|---|---|---|
| **Vera** | ok. 49 | wysoka, mocna budowa, kanciasta twarz, wysokie kości policzkowe, prosty nos, jasne szaroniebieskie oczy, cienkie proste brwi, wąskie usta, jasna cera, zmarszczki przy oczach, bez makijażu | jasny blond z siwymi pasmami, upięte w niski kok (kolor włosów P3: **P3-D5**, domyślnie jak referencja) | czarny żakiet, kremowa bluzka z okrągłym dekoltem, czarne spodnie, czarne płaskie buty; bez biżuterii i okularów — ten sam strój w korytarzu, kuchni i gabinecie (karta sek. 2 uw. 1) | korytarz: 1 ciemna skórzana teczka (LEWA ręka); kuchnia wieczorem: 1 biały kubek (obie dłonie, nigdy nie pije); gabinet: 1 książka (PRAWA ręka) w UJ11-30, -32 | zawsze po LEWEJ kadru, patrzy w PRAWO; nigdy w jednym kadrze z doktorantką | `media/referencje/postacie/VERA_P3_49_glowny.jpg` (główne), `_3_4_prawo`, `_3_4_lewo`, `_tyl` | karta sek. 2, A0.4; R01 6.5.4 |
| **Aga** | 19 | miękka linia żuchwy, duże ciemnobrązowe oczy, proste ciemne brwi, mały prosty nos, spokojne usta, jasna cera | ciemnobrązowy bob do brody z przedziałkiem z boku | luźny szarobrązowy sweter z okrągłym dekoltem, niebieskie dżinsy, białe tenisówki | UJ11-05/06: 1 ciemny plecak (na PRAWYM ramieniu tylko w klipie UJ11-05, potem na podłodze przy przejściu); 1 łyżka (PRAWA ręka) od UJ11-11 | zawsze po PRAWEJ kadru, patrzy w LEWO | `media/referencje/postacie/AGA_P3_19_glowny.jpg` (główne), `_3_4_lewo`, `_3_4_prawo`, `_tyl`, `_sylwetka` | karta sek. 2; R01 6.7.2 |
| **Marek Dąbrowski** | ok. 55 | kanciasta twarz, mocna linia brwi, ciemnobrązowe oczy, proste ciemne brwi, wyraziste usta; gładko ogolony | krótkie, siwe, porządnie ułożone | granatowy sweter w serek na kremowej koszuli z kołnierzykiem, szarobrązowe spodnie, ciemnobrązowe buty (strój P3: **P3-D6**, domyślnie jak referencja) | puste ręce; dłonie na krawędzi zlewu nocą | zawsze po PRAWEJ kadru; nocą plecami do Very przy zlewie | `media/referencje/postacie/DABROWSKI_P3_55_glowny.jpg` (główne), `_3_4_lewo`, `_tyl` | karta sek. 2; R01 (wariant ok. 55 l., `DABROWSKI_P3_55_glowny`) |
| **Doktorantka** | ok. 27 | jasna twarz, wąski podbródek, jasne oczy | proste popielatoblond do ramion | kremowa lniana bluzka ze stójką, podwinięte rękawy, czarne spodnie | brak | tylko UJ11-02, w szparze drzwi; Very nie ma wtedy w kadrze | `media/referencje/postacie/DOKTORANTKA_P3_27_glowny.jpg` (główne), `_3_4_prawo` | karta sek. 2; R01 6.21.1 |

**Ostrzeżenie — referencje innego wieku (nie dołączać):** `VERA_P1_24_*`, `VERA_P2_35_*`, `VERA_P4_52_*`, `VERA_dzis64_*`, `AGA_dzis34_*`, `DABROWSKI_P1_30_*`, `DABROWSKI_P2_41_*`, klatki STYL i klatki sceny 5 (Vera 24, Dąbrowski 30) — te ostatnie wyłącznie jako wzór korytarza i drzwi. Referencje P3 powstały z tych samych twarzy (pole `reference_ids` w `.meta.json`), więc tożsamość jest ciągła. Mała Aga (decyzja D2 briefu sc. 7–8) w tej scenie nie występuje; `AGA_P3_19_*` to referencja dokładnie do tej sceny (R01 6.7.2: „19 l. (Blok P3)”).

## 4. Karty lokacji

### 4.1 Korytarz wydziału (UJ11-01, -03, -04)
- **Referencje:** `media/referencje/miejsca/M03_UW_KORYTARZ_WYDZIALU_glowny.jpg` (patrząc wzdłuż korytarza), `M03_UW_KORYTARZ_WYDZIALU_widok_W.jpg` (okna — tło UJ11-03); drzwi wg `media/blokP1/klatki/UJ3-01_start_v3.jpg`. Uwaga: na M03 `glowny` najbliższe drzwi mają tablicę korkową — w tej scenie jej NIE ma (ECHO-142).
- **Układ:** okna na całej LEWEJ ścianie, pod nimi kaloryfery; drzwi gabinetów na PRAWEJ ścianie, jednakowe (ciemne drewno, matowa szybka u góry, zawiasy po lewej, klamka-dźwignia po prawej, otwierane do środka); drzwi w ścianie szczytowej; podłoga z płytek, bez mebli.
- **Drzwi Marka:** drugie po prawej licząc od kamery (P3-D3), uchylone do środka ok. 25 cm; szpara po stronie klamki, bliżej kamery; ciepłe światło w szparze; wszystkie inne drzwi zamknięte.

### 4.2 Gabinet Marka przez szparę (UJ11-02)
- **Referencje:** `media/referencje/miejsca/M04_UW_GABINET_DABROWSKIEGO_glowny.jpg`, `M04_UW_GABINET_DABROWSKIEGO_widok_N.jpg`, `media/blokP1/klatki/UJ3-10_start.jpg`.
- **Układ (od drzwi):** okno na wprost, biurko w poprzek przed oknem, zielony fotel za biurkiem plecami do okna, tablica na lewej ścianie, regały na prawej (A05 SL-UW-02; karta P1 sek. 1). Po 25 latach bez zmian — P3-D4.
- **Kadr:** skrzydło drzwi LEWE ~55 % kadru (nieostre), widok przez szparę po prawej (karta A0.4 pkt 1).

### 4.3 Kuchnia (M10) wieczorem i nocą (UJ11-05…25)
- **Referencje:** `media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_widok_E.jpg` (wieczór, ogólne), `_widok_N.jpg` (tło zbliżeń Very wieczorem), `_widok_S.jpg` (tło zbliżeń Agi i Very nocą), `_widok_W.jpg` (noc, ogólny), `_glowny.jpg` (okno nocą); obrazy bazowe K1–K3 z tego czatu.
- **Mapa (stała):** ściana E — blat, kuchenka **elektryczna** z płytami (P3-D11; jak w briefie sc. 7–8 i na M10 `glowny`; na `widok_E` narysowane palniki gazowe — w K1 zamieniane na płyty), szafki, lodówka w narożniku E/S (klamka przy LEWEJ krawędzi drzwi lodówki, otwiera się w prawo); ściana N — okno z zasłonami, zlew pod oknem, kredens; ściana S — drewniane drzwi kuchni (ZAMKNIĘTE przez całą scenę) bliżej ściany E i otwarte przejście BEZ skrzydła bliżej ściany W (jedyna droga wejścia i wyjścia); środek — okrągły stół, **4 krzesła** (P3-D2). **Brak krzesełka dziecięcego.** Widoki M10 są niespójne (lodówka na `widok_W` stoi na ścianie W) — w ujęciach nocnych od wschodu lodówki nie ma w kadrze.
- **Rekwizyty (liczby stałe):** 1 biały kubek (Vera); 1 garnek z zupą (na kuchence do UJ11-08b, potem na podstawce na stole), 1 chochla (w garnku), 1 drewniana podstawka (środek stołu), 1 głęboki talerz i 1 łyżka (miejsce Agi; talerz pusty do UJ11-11, potem pełny), 1 ścierka (na blacie do UJ11-08b, potem na stole obok garnka — P3-D13), 1 plecak (od UJ11-05 na podłodze przy przejściu); nocą stół pusty, kran zakręcony.
- **Kamery:** wieczorem ogólne na ścianę E (Vera z lewej, Aga z prawej, przejście przy prawej krawędzi); nocą ogólne od wschodu na ścianę W (stół lewa-środek, zlew pod oknem z prawej, przejście z lewej).

### 4.4 Gabinet Very (UJ11-26…44) — **BLOKADA (P3-D1)**
- **Referencji brak.** Układ wyłącznie z karty (sek. 1, 3, 5 pkt 3): lewa ściana — ramki ze zdjęciami i półka z książkami; biurko w poprzek; jedno drewniane krzesło przy prawym końcu biurka; prawa ściana — drzwi otwarte do środka, skrzydło przy ścianie; pudło A (otwarte) na lewym końcu biurka, pudło B (zaklejone) i 1 walizka (zamknięta, stojąca) pod lewą ścianą. Tylna ściana i źródło światła — karta nie opisuje (część P3-D1).
- **Ramki:** P3-D12 — domyślnie UJ11-26 (BV1, „przed”): dokładnie 3 ramki, bez pustych miejsc; UJ11-27: dłonie zdejmują jedną; od UJ11-28 (BV2, „w trakcie”): 1 ramka + 2 jaśniejsze prostokąty („prawie pusta”). Źródła: karta sek. 3 (tabela ciągłości: „kilka ramek” → „prawie pusta, jaśniejsze prostokąty po ramkach”), plan `docs/produkcja/ujecia/UJ11_blok_p3.md` PK8 („photographs still on the wall” przed pakowaniem), A05 SL-UW-04 („puste miejsca po zdjęciach”). Briefy sc. 7–8 nie opisują tego pokoju.

## 5. Bloki do wklejania po kolei

Każdy blok jest samodzielny: zawiera styl, format, światło, miejsce, pełny opis postaci i zasady. Nazwa pliku wyniku jest podana w bloku.

### Krok 0 — obrazy bazowe miejsc (wymagane przez kartę, sek. 5)

#### Blok K1 — kuchnia wieczorem, widok na ścianę E (karta sek. 5 pkt 1a) — **Decyzje: P3-D2, P3-D11 — CZEKA NA P3-D2; potem pozostałe w wariancie domyślnym (_DOMYSLNY)**

- **Plik wyniku:** `E01_SC10_BAZA_kuchnia_wieczor_E.png`
- **Dołącz:** `media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_widok_E.jpg`; `media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_glowny.jpg`

```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, evening: warm light from the kitchen ceiling lamp; any visible window shows a dark-blue evening sky; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: a Warsaw family kitchen (the same kitchen as in the attached kitchen images). FIXED MAP of the kitchen: EAST wall - a counter with an ELECTRIC stove with round electric coil hotplates (as in the attached main kitchen image) and wall cabinets above, and a cream refrigerator in the corner of the east and south walls (its handle on the LEFT edge of its door, the door opens toward the south wall); NORTH wall - a window with curtains and the sink under it, a wooden dresser; SOUTH wall - a plain wooden kitchen door nearer the east wall, CLOSED, and an open doorway WITHOUT a door nearer the west wall, leading to the hall; in the middle a round wooden table with exactly FOUR wooden chairs. Exactly ONE pot with soup and exactly ONE ladle in this kitchen (where they are is given in the SHOT). NO child's high chair anywhere. TASK: redraw the attached kitchen view (M10 east view) as the evening version and keep the same kitchen, furniture, materials, camera and drawing style. Change only this: evening light; REMOVE the child's high chair completely; on the table put exactly ONE white mug at the frame-LEFT place, exactly ONE empty deep plate with exactly ONE spoon next to it at the frame-RIGHT place, and exactly ONE round wooden trivet in the centre; exactly ONE dish towel lies folded on the counter next to the stove; the stove is ELECTRIC: draw round electric coil hotplates on the stove top, as in the attached main kitchen image; the pot stays on the stove, the stove is switched OFF; the refrigerator door is CLOSED. NO people. RULES: No text, letters, numbers, logos, watermarks or captions anywhere. Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, people, child high chair, open refrigerator, flame, gas burner, second mug, second plate
```

#### Blok K2 — kuchnia wieczorem, widok na ścianę N — tło zbliżeń Very (karta sek. 5 pkt 1b) — **Decyzje: P3-D2, P3-D11 — CZEKA NA P3-D2; potem pozostałe w wariancie domyślnym (_DOMYSLNY)**

- **Plik wyniku:** `E01_SC10_BAZA_kuchnia_wieczor_N.png`
- **Dołącz:** `media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_widok_N.jpg`

```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, evening: warm light from the kitchen ceiling lamp; any visible window shows a dark-blue evening sky; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: a Warsaw family kitchen (the same kitchen as in the attached kitchen images). FIXED MAP of the kitchen: EAST wall - a counter with an ELECTRIC stove with round electric coil hotplates (as in the attached main kitchen image) and wall cabinets above, and a cream refrigerator in the corner of the east and south walls (its handle on the LEFT edge of its door, the door opens toward the south wall); NORTH wall - a window with curtains and the sink under it, a wooden dresser; SOUTH wall - a plain wooden kitchen door nearer the east wall, CLOSED, and an open doorway WITHOUT a door nearer the west wall, leading to the hall; in the middle a round wooden table with exactly FOUR wooden chairs. Exactly ONE pot with soup and exactly ONE ladle in this kitchen (where they are is given in the SHOT). NO child's high chair anywhere. TASK: redraw the attached kitchen view (M10 north view: the window with curtains, the sink cabinet under it, the dresser on the right) as the evening version; keep the same kitchen, camera and drawing style. Change only this: evening light, the window shows a dark-blue evening sky; REMOVE the child's high chair completely; the table top holds exactly ONE white mug (frame-left side) and nothing else visible from this angle except the trivet. NO people. RULES: No text, letters, numbers, logos, watermarks or captions anywhere. Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, people, child high chair, daylight in the window, gas burner, flame
```

#### Blok K3 — kuchnia nocą, widok na ścianę W (karta sek. 5 pkt 1c) — **Decyzje: P3-D2, P3-D11 — CZEKA NA P3-D2; potem pozostałe w wariancie domyślnym (_DOMYSLNY)**

- **Plik wyniku:** `E01_SC10_BAZA_kuchnia_noc_W.png`
- **Dołącz:** `media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_widok_W.jpg`

```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, late the same night: the kitchen ceiling lamp dimmed; the window is black with scattered city lights; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: the same family kitchen late at night (the same kitchen as in the attached kitchen images). FIXED MAP: EAST wall - counter, ELECTRIC stove with hotplates, cream refrigerator in the east-south corner; NORTH wall - the window with curtains, black with city lights, and the sink under it, the tap CLOSED, no running water; SOUTH wall - a closed wooden door and an open doorway WITHOUT a door; in the middle the round wooden table with exactly FOUR wooden chairs, its top completely EMPTY (no mug, no plates, no pot). NO child's high chair. TASK: redraw the attached kitchen view (M10 west view) as the night version; keep the same kitchen, camera and drawing style. Change only this: night, the ceiling lamp dimmed, the window black with scattered city lights; REMOVE the child's high chair; REMOVE the refrigerator from the back wall (in this kitchen it stands on the opposite wall, behind the camera) and continue the plain wall/counter there; the table top completely EMPTY; the tap closed. NO people. RULES: No text, letters, numbers, logos, watermarks or captions anywhere. Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, people, child high chair, refrigerator, objects on the table, running water, daylight, gas burner, flame
```

#### Blok BV1 — gabinet Very „przed” — widok główny (karta sek. 5 pkt 3a) — **Decyzje: P3-D1, P3-D12 — BLOKADA (P3-D1); nie generować**

- **Plik wyniku:** `E01_SC10_BAZA_gabinet_Very_przed.png`
- **Dołącz:** brak referencji w repozytorium — **BLOKADA** (P3-D1); bez zgody właściciela nie generować

```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, a few weeks later, daytime: cold, empty, even light in the room; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: Vera's university office (the same room as in the attached base images of this office; fixed layout): on the LEFT wall framed photographs (their number: base image BV1 = THREE, from shot UJ11-28 on = ONE plus TWO lighter rectangles) and a bookshelf with books; a wooden desk across the middle of the room; exactly ONE plain wooden chair at the right end of the desk (on the room side), empty unless the prompt says otherwise; in the RIGHT wall the door stands fully OPEN, inward, its leaf resting flat against the wall (nobody touches it); free floor from the door to the chair and between the left wall and the desk; exactly ONE open cardboard box (box A) on the left end of the desk, partly filled with books; exactly ONE taped-shut cardboard box (box B) and exactly ONE closed suitcase standing upright on the floor under the left wall. Photographs on the wall show only soft, unrecognisable shapes, no readable faces; book spines unreadable. TASK: design this new room as a location reference. Camera at eye level looking at the back wall, the desk across the middle of the frame; the left wall with exactly THREE framed photographs (no empty spots yet) and a full bookshelf; the open door in the right wall; the back wall plain and pale (no window in view — the card does not describe it). Box A on the left end of the desk about half full of books. NO people. RULES: No text, letters, numbers, logos, watermarks or captions anywhere. Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, people, window, readable book titles, faces in photos, more boxes
```

#### Blok BV2 — gabinet Very „w trakcie” (karta sek. 5 pkt 3b) — **Decyzje: P3-D1, P3-D12 — BLOKADA (P3-D1); nie generować**

- **Plik wyniku:** `E01_SC10_BAZA_gabinet_Very_w_trakcie.png`
- **Dołącz:** wynik bloku BV1 (obrazy z tego czatu)

```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, a few weeks later, daytime: cold, empty, even light in the room; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: Vera's university office (the same room as in the attached base images of this office; fixed layout): on the LEFT wall framed photographs (their number: base image BV1 = THREE, from shot UJ11-28 on = ONE plus TWO lighter rectangles) and a bookshelf with books; a wooden desk across the middle of the room; exactly ONE plain wooden chair at the right end of the desk (on the room side), empty unless the prompt says otherwise; in the RIGHT wall the door stands fully OPEN, inward, its leaf resting flat against the wall (nobody touches it); free floor from the door to the chair and between the left wall and the desk; exactly ONE open cardboard box (box A) on the left end of the desk, partly filled with books; exactly ONE taped-shut cardboard box (box B) and exactly ONE closed suitcase standing upright on the floor under the left wall. Photographs on the wall show only soft, unrecognisable shapes, no readable faces; book spines unreadable. TASK: the same room and the same camera as base image BV1 (attach it). Change only this: the left wall now has exactly ONE framed photograph and TWO lighter rectangles where frames hung; the bookshelf is half empty; box A on the desk is fuller. NO people. RULES: No text, letters, numbers, logos, watermarks or captions anywhere. Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, people, window, readable book titles, faces in photos, more boxes
```

#### Blok BV3 — gabinet Very — widok na drzwi w prawej ścianie (karta sek. 5 pkt 3c) — **Decyzje: P3-D1, P3-D12 — BLOKADA (P3-D1); nie generować**

- **Plik wyniku:** `E01_SC10_BAZA_gabinet_Very_drzwi.png`
- **Dołącz:** wynik bloku BV1 i BV2 (obrazy z tego czatu)

```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, a few weeks later, daytime: cold, empty, even light in the room; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: Vera's university office (the same room as in the attached base images of this office; fixed layout): on the LEFT wall framed photographs (their number: base image BV1 = THREE, from shot UJ11-28 on = ONE plus TWO lighter rectangles) and a bookshelf with books; a wooden desk across the middle of the room; exactly ONE plain wooden chair at the right end of the desk (on the room side), empty unless the prompt says otherwise; in the RIGHT wall the door stands fully OPEN, inward, its leaf resting flat against the wall (nobody touches it); free floor from the door to the chair and between the left wall and the desk; exactly ONE open cardboard box (box A) on the left end of the desk, partly filled with books; exactly ONE taped-shut cardboard box (box B) and exactly ONE closed suitcase standing upright on the floor under the left wall. Photographs on the wall show only soft, unrecognisable shapes, no readable faces; book spines unreadable. TASK: the same room as BV1/BV2 (attach both), camera inside the room near the left end of the desk, looking at the door in the right wall: the door stands fully open inward, its leaf flat against the wall; through the doorway a bright, empty university corridor out of focus; the doorway is about 0.9 m wide; NO people. RULES: No text, letters, numbers, logos, watermarks or captions anywhere. Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, people, closed door, door leaf in the doorway
```

#### Blok BV4 — gabinet Very — z boku na biurko z krzesłem (karta sek. 5 pkt 3d) — **Decyzje: P3-D1, P3-D12 — BLOKADA (P3-D1); nie generować**

- **Plik wyniku:** `E01_SC10_BAZA_gabinet_Very_z_boku.png`
- **Dołącz:** wynik bloku BV1 i BV2 (obrazy z tego czatu)

```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, a few weeks later, daytime: cold, empty, even light in the room; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: Vera's university office (the same room as in the attached base images of this office; fixed layout): on the LEFT wall framed photographs (their number: base image BV1 = THREE, from shot UJ11-28 on = ONE plus TWO lighter rectangles) and a bookshelf with books; a wooden desk across the middle of the room; exactly ONE plain wooden chair at the right end of the desk (on the room side), empty unless the prompt says otherwise; in the RIGHT wall the door stands fully OPEN, inward, its leaf resting flat against the wall (nobody touches it); free floor from the door to the chair and between the left wall and the desk; exactly ONE open cardboard box (box A) on the left end of the desk, partly filled with books; exactly ONE taped-shut cardboard box (box B) and exactly ONE closed suitcase standing upright on the floor under the left wall. Photographs on the wall show only soft, unrecognisable shapes, no readable faces; book spines unreadable. TASK: the same room as BV1/BV2 (attach both), camera from the side of the desk so that the left wall with the shelf and box A are at frame-LEFT, the chair at the right end of the desk is in the middle-right and the open door is at the frame-RIGHT edge; free floor from the door to the chair; box B and the suitcase under the left wall are visible. NO people. RULES: No text, letters, numbers, logos, watermarks or captions anywhere. Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, people, extra chairs, closed door
```

### Bloki ujęć (1–45)

#### Blok 1 — Scena 10, UJ11-01 — korytarz, Vera idzie z teczką — **Decyzje: P3-D3, P3-D5 — wariant domyślny dozwolony, plik z dopiskiem _DOMYSLNY**

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | ogólny od tyłu |
| Kamera / kąt | wysokość oczu; w klipie powolna jazda za Verą |
| Kto w kadrze i co robi | Vera tyłem, idzie środkiem korytarza |
| Liczba osób na klatce startowej | 1 |
| Emocja | spokój, pewny krok |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | teczka w LEWEJ ręce; drzwi Marka uchylone, reszta zamknięta |
| Dołącz (obrazy z repo) | `media/referencje/miejsca/M03_UW_KORYTARZ_WYDZIALU_glowny.jpg`; `media/blokP1/klatki/UJ3-01_start_v3.jpg`; `media/referencje/postacie/VERA_P3_49_tyl.jpg`; `media/referencje/postacie/VERA_P3_49_glowny.jpg` |
| Plik wyniku | `E01_SC10_UJ11-01_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, daytime: daylight through the corridor windows plus fluorescent ceiling lights; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: the long university faculty corridor (the same corridor as in the attached corridor images): tall windows along the whole frame-LEFT wall with radiators under them; a row of identical dark-wood office doors along the frame-RIGHT wall, each with a small frosted glass pane in its upper part, hinges on the LEFT side and a lever handle on the RIGHT side of each door as seen from the corridor (never a round knob), the doors open into the offices; NO notice boards, NO papers and NO stickers on the doors; a door in the far end wall; pale tiled floor, no furniture; fluorescent ceiling lights. Counting from the camera, the SECOND door on the frame-right wall (Marek's office) stands AJAR, opened INTO the office by about 25 cm; the gap is on its handle side (the door edge nearer to the camera), warm lamp light falls out through the gap; every other door is CLOSED. CHARACTERS: Vera, a woman of about 49 (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, no make-up; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; no jewellery, no glasses. SHOT (START FRAME): wide shot from behind at eye level, looking down the corridor: Vera seen from behind in the middle of the corridor, slightly left of centre, walking away from the camera, exactly ONE dark leather briefcase in her LEFT hand, arm lowered; the first door on the frame-right wall (nearest) is closed, the second one ahead is ajar as described; the rest of the corridor is empty. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, notice board on a door, papers on doors, round door knob, other open door, people in the corridor, running
```

#### Blok 2 — Scena 10, UJ11-02 — przez szparę: Marek i doktorantka — **Decyzje: P3-D4, P3-D6 — wariant domyślny dozwolony, plik z dopiskiem _DOMYSLNY**

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | zbliżony (POV Very) |
| Kamera / kąt | statyczna, przez szparę drzwi |
| Kto w kadrze i co robi | Marek siedzi za biurkiem, doktorantka pochylona obok |
| Liczba osób na klatce startowej | 2 |
| Emocja | bliskość, cicho |
| Czy mówi w tym ujęciu | nie (szept bez słów od 1,0 s) |
| Ciągłość | 1 kartka na biurku; dłoń Marka jeszcze NIE na ramieniu (od 3,0 s w klipie); Very nie ma |
| Dołącz (obrazy z repo) | `media/referencje/miejsca/M04_UW_GABINET_DABROWSKIEGO_glowny.jpg`; `media/referencje/miejsca/M04_UW_GABINET_DABROWSKIEGO_widok_N.jpg`; `media/blokP1/klatki/UJ3-10_start.jpg`; `media/referencje/postacie/DABROWSKI_P3_55_glowny.jpg`; `media/referencje/postacie/DOKTORANTKA_P3_27_glowny.jpg`; `media/referencje/postacie/DOKTORANTKA_P3_27_3_4_prawo.jpg` |
| Plik wyniku | `E01_SC10_UJ11-02_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, daytime: daylight from the office window and a warm desk lamp; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: Marek's university office (the same office as in the attached office images: window straight ahead, a wooden desk across the room in front of the window with a desk lamp, binders and papers, a green office chair behind the desk with its back to the window, a blackboard on the left wall, bookshelves on the right wall). CHARACTERS: Marek, a man of about 55 (the same man as in the attached Marek P3 images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short neat grey hair; a navy V-neck sweater over a cream collared shirt, grey-brown trousers, dark-brown shoes; no tie, no glasses, no jewellery. And the doctoral student, a young woman of about 27 (the same woman as in the attached doctoral-student images, same face): bright face, narrow chin, light eyes; straight ash-blond shoulder-length hair; a cream linen blouse with a band collar, sleeves rolled up; black trousers; no jewellery. SHOT (START FRAME, point of view through a door gap): the LEFT ~55% of the frame is the inner face of the dark wooden door leaf standing ajar at an angle, out of focus (an object, not a person; no hand, no shoulder); at the RIGHT edge a thin door jamb; through the gap in between we see the office: Marek sits behind the desk on the green chair, facing the camera in a 3/4 view, in the right part of the gap; the doctoral student stands at his RIGHT side (the left part of the gap), leaning over the desk, her LEFT palm on the desktop, too close to him; both look down at exactly ONE sheet of paper on the desk; Marek's hands rest on the desk (his hand is NOT on her shoulder yet); nobody looks toward the door. Vera is NOT in the frame. RULES: EXACTLY TWO people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, kiss, hand on her shoulder, door leaf on the right side, blond woman in the foreground, readable paper
```

#### Blok 3 — Scena 10, UJ11-03 — twarz Very — **Decyzje: P3-D3, P3-D5 — wariant domyślny dozwolony, plik z dopiskiem _DOMYSLNY**

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | zbliżenie (od piersi) |
| Kamera / kąt | statyczna |
| Kto w kadrze i co robi | Vera patrzy w prawo na szparę (poza kadrem) |
| Liczba osób na klatce startowej | 1 |
| Emocja | twarz kamienna |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | sama w kadrze; bez skrawka drzwi |
| Dołącz (obrazy z repo) | `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg`; `media/referencje/miejsca/M03_UW_KORYTARZ_WYDZIALU_widok_W.jpg` |
| Plik wyniku | `E01_SC10_UJ11-03_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, daytime: daylight through the corridor windows plus fluorescent ceiling lights; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: the long university faculty corridor (the same corridor as in the attached corridor images): tall windows along the whole frame-LEFT wall with radiators under them; a row of identical dark-wood office doors along the frame-RIGHT wall, each with a small frosted glass pane in its upper part, hinges on the LEFT side and a lever handle on the RIGHT side of each door as seen from the corridor (never a round knob), the doors open into the offices; NO notice boards, NO papers and NO stickers on the doors; a door in the far end wall; pale tiled floor, no furniture; fluorescent ceiling lights. Counting from the camera, the SECOND door on the frame-right wall (Marek's office) stands AJAR, opened INTO the office by about 25 cm; the gap is on its handle side (the door edge nearer to the camera), warm lamp light falls out through the gap; every other door is CLOSED. CHARACTERS: Vera, a woman of about 49 (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, no make-up; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; no jewellery, no glasses. SHOT (START FRAME): close-up of Vera from the chest up, 3/4 view, looking frame-RIGHT (toward the door gap, off-frame), stone-faced, still; behind her the corridor windows, out of focus; no piece of a door in the foreground. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, tears, grimace, door in the foreground
```

#### Blok 4 — Scena 10, UJ11-04 — Vera idzie dalej — **Decyzje: P3-D3, P3-D5 — wariant domyślny dozwolony, plik z dopiskiem _DOMYSLNY**

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | średni od tyłu |
| Kamera / kąt | statyczna, ok. 3 m za Verą, wysokość oczu |
| Kto w kadrze i co robi | Vera stoi tyłem przy szparze, zaraz rusza |
| Liczba osób na klatce startowej | 1 |
| Emocja | spokój |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | teczka w LEWEJ ręce; drzwi uchylone, nikt w szparze |
| Dołącz (obrazy z repo) | `media/referencje/miejsca/M03_UW_KORYTARZ_WYDZIALU_glowny.jpg`; `media/blokP1/klatki/UJ3-01_start_v3.jpg`; `media/referencje/postacie/VERA_P3_49_tyl.jpg` |
| Plik wyniku | `E01_SC10_UJ11-04_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, daytime: daylight through the corridor windows plus fluorescent ceiling lights; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: the long university faculty corridor (the same corridor as in the attached corridor images): tall windows along the whole frame-LEFT wall with radiators under them; a row of identical dark-wood office doors along the frame-RIGHT wall, each with a small frosted glass pane in its upper part, hinges on the LEFT side and a lever handle on the RIGHT side of each door as seen from the corridor (never a round knob), the doors open into the offices; NO notice boards, NO papers and NO stickers on the doors; a door in the far end wall; pale tiled floor, no furniture; fluorescent ceiling lights. Counting from the camera, the SECOND door on the frame-right wall (Marek's office) stands AJAR, opened INTO the office by about 25 cm; the gap is on its handle side (the door edge nearer to the camera), warm lamp light falls out through the gap; every other door is CLOSED. CHARACTERS: Vera, a woman of about 49 (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, no make-up; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; no jewellery, no glasses. SHOT (START FRAME): medium shot from behind, static camera in the corridor about 3 m behind Vera at eye level: Vera stands with her back to the camera (seen from the knees up) next to the ajar door, the gap at her right; exactly ONE dark leather briefcase in her LEFT hand; nobody in the gap; the corridor ahead is empty. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, notice board on a door, round door knob, person in the door gap, closed door
```

#### Blok 5 — Scena 10, UJ11-05 — mieszkanie wieczorem: Aga wraca — **Decyzje: P3-D2, P3-D5, P3-D11 — CZEKA NA P3-D2; potem pozostałe w wariancie domyślnym (_DOMYSLNY)**

| Pole | Wartość |
|---|---|
| Czas klipu | 6 s |
| Plan | ogólny kuchni |
| Kamera / kąt | statyczna, widok na ścianę E |
| Kto w kadrze i co robi | na starcie tylko Vera przy stole; Aga wejdzie z prawej w 0–1,5 s |
| Liczba osób na klatce startowej | 1 |
| Emocja | cisza domu |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | kubek nietknięty; talerz pusty; lodówka zamknięta; drzwi kuchni zamknięte |
| Dołącz (obrazy z repo) | wynik bloku K1 `E01_SC10_BAZA_kuchnia_wieczor_E.png`; `media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_widok_E.jpg`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` |
| Plik wyniku | `E01_SC10_UJ11-05_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, evening: warm light from the kitchen ceiling lamp; any visible window shows a dark-blue evening sky; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: a Warsaw family kitchen (the same kitchen as in the attached kitchen images). FIXED MAP of the kitchen: EAST wall - a counter with an ELECTRIC stove with round electric coil hotplates (as in the attached main kitchen image) and wall cabinets above, and a cream refrigerator in the corner of the east and south walls (its handle on the LEFT edge of its door, the door opens toward the south wall); NORTH wall - a window with curtains and the sink under it, a wooden dresser; SOUTH wall - a plain wooden kitchen door nearer the east wall, CLOSED, and an open doorway WITHOUT a door nearer the west wall, leading to the hall; in the middle a round wooden table with exactly FOUR wooden chairs. Exactly ONE pot with soup and exactly ONE ladle in this kitchen (where they are is given in the SHOT). NO child's high chair anywhere. CAMERA: looking at the east wall: the stove on the back wall, the refrigerator in the back-right corner, the round table middle-left, the open doorway at the frame-RIGHT edge nearest to the camera, the closed wooden door on the same right wall farther back. CHARACTERS: Vera, a woman of about 49 (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, no make-up; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; no jewellery, no glasses. SHOT (START FRAME): wide shot of the kitchen: Vera sits at the frame-LEFT side of the round table, facing frame-right, both hands around exactly ONE white mug of tea, looking into the mug; at the frame-RIGHT place exactly ONE empty deep plate with exactly ONE spoon; exactly ONE wooden trivet in the centre of the table; the pot on the stove, the stove switched OFF; exactly ONE dish towel folded on the counter next to the stove; the refrigerator CLOSED; the doorway at the frame-right edge is EMPTY (Aga is not in the frame yet). RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, child high chair, person in the doorway, drinking, mug at the lips, open refrigerator, flame, head bow, gas burner
```

#### Blok 6 — Scena 10, UJ11-06 — „Mamo, jest coś do jedzenia?…” — **Decyzje: P3-D2, P3-D5, P3-D11 — CZEKA NA P3-D2; potem pozostałe w wariancie domyślnym (_DOMYSLNY)**

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s |
| Plan | średni dwójki z boku |
| Kamera / kąt | statyczna, niżej i bliżej niż UJ11-05 |
| Kto w kadrze i co robi | Vera przy stole, Aga przy otwartej lodówce |
| Liczba osób na klatce startowej | 2 |
| Emocja | zmęczona codzienność |
| Czy mówi w tym ujęciu | tak — Aga 1,00–4,71 (aktualizacja ECHO-213, data 2026-12-09; było 1,00–4,74) (start: usta zamknięte) |
| Ciągłość | plecak na podłodze przy przejściu; lodówka otwarta |
| Dołącz (obrazy z repo) | wynik bloku K1 `E01_SC10_BAZA_kuchnia_wieczor_E.png`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_prawo.jpg` |
| Plik wyniku | `E01_SC10_UJ11-06_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, evening: warm light from the kitchen ceiling lamp; any visible window shows a dark-blue evening sky; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: a Warsaw family kitchen (the same kitchen as in the attached kitchen images). FIXED MAP of the kitchen: EAST wall - a counter with an ELECTRIC stove with round electric coil hotplates (as in the attached main kitchen image) and wall cabinets above, and a cream refrigerator in the corner of the east and south walls (its handle on the LEFT edge of its door, the door opens toward the south wall); NORTH wall - a window with curtains and the sink under it, a wooden dresser; SOUTH wall - a plain wooden kitchen door nearer the east wall, CLOSED, and an open doorway WITHOUT a door nearer the west wall, leading to the hall; in the middle a round wooden table with exactly FOUR wooden chairs. Exactly ONE pot with soup and exactly ONE ladle in this kitchen (where they are is given in the SHOT). NO child's high chair anywhere. CAMERA: looking at the east wall: the stove on the back wall, the refrigerator in the back-right corner, the round table middle-left, the open doorway at the frame-RIGHT edge nearest to the camera, the closed wooden door on the same right wall farther back. CHARACTERS: Vera, a woman of about 49 (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, no make-up; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; no jewellery, no glasses. And Aga, a 19-year-old young woman (the same young woman as in the attached Aga P3 images, same face): soft jaw, large dark-brown eyes under straight dark eyebrows, small straight nose, calm lips, fair skin; dark-brown chin-length bob with a side parting; a loose taupe (grey-brown) crew-neck sweater, blue jeans, white sneakers; no jewellery. SHOT (START FRAME): medium two-shot from the side, camera lower and closer than the wide shot: Vera frame-LEFT, seated at the table, both hands around exactly ONE white mug, looking into the mug; Aga frame-RIGHT, standing at the OPEN refrigerator, her LEFT hand holding the edge of the open refrigerator door, looking into the refrigerator; exactly ONE pot on the stove, the stove switched OFF; exactly ONE dark backpack lies on the floor by the doorway at the frame-right edge (may be partly cut by the frame edge). RULES: EXACTLY TWO people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, food in her hands, closed refrigerator, child high chair, backpack on her shoulder, gas burner, flame
```

#### Blok 7 — Scena 10, UJ11-07 — „Zupa w garnku. Podgrzej.” — **Decyzje: P3-D2, P3-D5, P3-D11 — CZEKA NA P3-D2; potem pozostałe w wariancie domyślnym (_DOMYSLNY)**

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s |
| Plan | zbliżenie (od piersi) |
| Kamera / kąt | statyczna |
| Kto w kadrze i co robi | Vera, wzrok w kubek |
| Liczba osób na klatce startowej | 1 |
| Emocja | spokój, bez emocji |
| Czy mówi w tym ujęciu | tak — Vera 1,00–2,97 (start: usta zamknięte) |
| Ciągłość | obie dłonie na kubku |
| Dołącz (obrazy z repo) | wynik bloku K2 `E01_SC10_BAZA_kuchnia_wieczor_N.png`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` |
| Plik wyniku | `E01_SC10_UJ11-07_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, evening: warm light from the kitchen ceiling lamp; any visible window shows a dark-blue evening sky; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: a Warsaw family kitchen (the same kitchen as in the attached kitchen images). FIXED MAP of the kitchen: EAST wall - a counter with an ELECTRIC stove with round electric coil hotplates (as in the attached main kitchen image) and wall cabinets above, and a cream refrigerator in the corner of the east and south walls (its handle on the LEFT edge of its door, the door opens toward the south wall); NORTH wall - a window with curtains and the sink under it, a wooden dresser; SOUTH wall - a plain wooden kitchen door nearer the east wall, CLOSED, and an open doorway WITHOUT a door nearer the west wall, leading to the hall; in the middle a round wooden table with exactly FOUR wooden chairs. Exactly ONE pot with soup and exactly ONE ladle in this kitchen (where they are is given in the SHOT). NO child's high chair anywhere. CHARACTERS: Vera, a woman of about 49 (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, no make-up; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; no jewellery, no glasses. SHOT (START FRAME): close-up of Vera from the chest up, seated, 3/4 view toward frame-right, eyes DOWN at the white mug on the table (her hands around it at the bottom of the frame); behind her the window with curtains (dark-blue evening sky), out of focus. Alone in the frame. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, drinking, mug at the lips, child high chair, gas burner, flame
```

#### Blok 8 — Scena 10, UJ11-08a — Aga podgrzewa zupę — **Decyzje: P3-D2, P3-D11 — CZEKA NA P3-D2; potem pozostałe w wariancie domyślnym (_DOMYSLNY)**

| Pole | Wartość |
|---|---|
| Czas klipu | 6 s |
| Plan | średni Agi z boku |
| Kamera / kąt | statyczna, kadr na blat, kuchenkę i lodówkę |
| Kto w kadrze i co robi | Aga przy otwartej lodówce, zaraz ją zamknie |
| Liczba osób na klatce startowej | 1 |
| Emocja | rutyna |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | kuchenka wyłączona; chochla w garnku; ścierka na blacie |
| Dołącz (obrazy z repo) | wynik bloku K1 `E01_SC10_BAZA_kuchnia_wieczor_E.png`; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_prawo.jpg` |
| Plik wyniku | `E01_SC10_UJ11-08a_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, evening: warm light from the kitchen ceiling lamp; any visible window shows a dark-blue evening sky; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: a Warsaw family kitchen (the same kitchen as in the attached kitchen images). FIXED MAP of the kitchen: EAST wall - a counter with an ELECTRIC stove with round electric coil hotplates (as in the attached main kitchen image) and wall cabinets above, and a cream refrigerator in the corner of the east and south walls (its handle on the LEFT edge of its door, the door opens toward the south wall); NORTH wall - a window with curtains and the sink under it, a wooden dresser; SOUTH wall - a plain wooden kitchen door nearer the east wall, CLOSED, and an open doorway WITHOUT a door nearer the west wall, leading to the hall; in the middle a round wooden table with exactly FOUR wooden chairs. Exactly ONE pot with soup and exactly ONE ladle in this kitchen (where they are is given in the SHOT). NO child's high chair anywhere. CAMERA: looking at the east wall: the stove on the back wall, the refrigerator in the back-right corner, the round table middle-left, the open doorway at the frame-RIGHT edge nearest to the camera, the closed wooden door on the same right wall farther back. CHARACTERS: Aga, a 19-year-old young woman (the same young woman as in the attached Aga P3 images, same face): soft jaw, large dark-brown eyes under straight dark eyebrows, small straight nose, calm lips, fair skin; dark-brown chin-length bob with a side parting; a loose taupe (grey-brown) crew-neck sweater, blue jeans, white sneakers; no jewellery. SHOT (START FRAME): medium shot from the side, framing the counter, the stove and the refrigerator: Aga stands at the OPEN refrigerator, her LEFT hand on the edge of its door; the stove with exactly ONE pot, exactly ONE ladle in the pot, the stove switched OFF; exactly ONE dish towel folded on the counter. Vera is NOT in the frame. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, flame, gas burner, Vera, second person, food in her hands, child high chair
```

#### Blok 9 — Scena 10, UJ11-08b — przenosi garnek, siada naprzeciw matki — TRYB KLATEK (start + koniec) — **Decyzje: P3-D2, P3-D5, P3-D11, P3-D13 — CZEKA NA P3-D2; potem pozostałe w wariancie domyślnym (_DOMYSLNY)**

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s |
| Plan | średni szeroki z boku |
| Kamera / kąt | STATYCZNA — TRYB KLATEK (start + koniec) |
| Kto w kadrze i co robi | Aga przy kuchence, Vera przy stole |
| Liczba osób na klatce startowej | 2 |
| Emocja | rutyna, cisza |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | start: kuchenka włączona; koniec: garnek na podstawce, Aga siedzi, krzesło przysunięte |
| Dołącz (obrazy z repo) | wynik bloku K1 `E01_SC10_BAZA_kuchnia_wieczor_E.png`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_tyl.jpg` |
| Plik wyniku | `E01_SC10_UJ11-08b_start.png` oraz `E01_SC10_UJ11-08b_koniec.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, evening: warm light from the kitchen ceiling lamp; any visible window shows a dark-blue evening sky; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: a Warsaw family kitchen (the same kitchen as in the attached kitchen images). FIXED MAP of the kitchen: EAST wall - a counter with an ELECTRIC stove with round electric coil hotplates (as in the attached main kitchen image) and wall cabinets above, and a cream refrigerator in the corner of the east and south walls (its handle on the LEFT edge of its door, the door opens toward the south wall); NORTH wall - a window with curtains and the sink under it, a wooden dresser; SOUTH wall - a plain wooden kitchen door nearer the east wall, CLOSED, and an open doorway WITHOUT a door nearer the west wall, leading to the hall; in the middle a round wooden table with exactly FOUR wooden chairs. Exactly ONE pot with soup and exactly ONE ladle in this kitchen (where they are is given in the SHOT). NO child's high chair anywhere. CAMERA: looking at the east wall: the stove on the back wall, the refrigerator in the back-right corner, the round table middle-left, the open doorway at the frame-RIGHT edge nearest to the camera, the closed wooden door on the same right wall farther back. CHARACTERS: Vera, a woman of about 49 (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, no make-up; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; no jewellery, no glasses. And Aga, a 19-year-old young woman (the same young woman as in the attached Aga P3 images, same face): soft jaw, large dark-brown eyes under straight dark eyebrows, small straight nose, calm lips, fair skin; dark-brown chin-length bob with a side parting; a loose taupe (grey-brown) crew-neck sweater, blue jeans, white sneakers; no jewellery. SHOT (START FRAME): medium-wide shot from the side: the table in the middle, Vera frame-LEFT seated with both hands around exactly ONE white mug; behind, Aga stands at the stove: the electric hotplate under exactly ONE pot is switched ON (its knob turned, NO flame), exactly ONE ladle in the pot; exactly ONE dish towel on the counter next to the stove; on the table exactly ONE wooden trivet in the centre and Aga's empty deep plate with exactly ONE spoon at the frame-right place; Aga's chair pushed in under the table. RULES: EXACTLY TWO people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, person passing through the table, chair moved by itself, two pots, child high chair, flame, gas burner
```

Prompt — klatka końcowa (wklej jako osobną wiadomość po akceptacji startu; dołącz wynik `E01_SC10_UJ11-08b_start.png` oraz te same pliki):
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, evening: warm light from the kitchen ceiling lamp; any visible window shows a dark-blue evening sky; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: a Warsaw family kitchen (the same kitchen as in the attached kitchen images). FIXED MAP of the kitchen: EAST wall - a counter with an ELECTRIC stove with round electric coil hotplates (as in the attached main kitchen image) and wall cabinets above, and a cream refrigerator in the corner of the east and south walls (its handle on the LEFT edge of its door, the door opens toward the south wall); NORTH wall - a window with curtains and the sink under it, a wooden dresser; SOUTH wall - a plain wooden kitchen door nearer the east wall, CLOSED, and an open doorway WITHOUT a door nearer the west wall, leading to the hall; in the middle a round wooden table with exactly FOUR wooden chairs. Exactly ONE pot with soup and exactly ONE ladle in this kitchen (where they are is given in the SHOT). NO child's high chair anywhere. CHARACTERS: Vera, a woman of about 49 (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, no make-up; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; no jewellery, no glasses. And Aga, a 19-year-old young woman (the same young woman as in the attached Aga P3 images, same face): soft jaw, large dark-brown eyes under straight dark eyebrows, small straight nose, calm lips, fair skin; dark-brown chin-length bob with a side parting; a loose taupe (grey-brown) crew-neck sweater, blue jeans, white sneakers; no jewellery. SHOT (END FRAME, same camera, same framing, same light): exactly ONE pot now stands on the wooden trivet in the centre of the table, the ladle in it; the stove switched OFF; exactly ONE dish towel lies folded on the table next to the pot; Aga sits on her chair at the frame-RIGHT side of the table facing Vera, the chair pulled in; her plate is still EMPTY with the spoon next to it; Vera unchanged, both hands around the mug, looking into it. RULES: EXACTLY TWO people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, person passing through the table, chair moved by itself, two pots, child high chair, flame, gas burner
```

#### Blok 10 — Scena 10, UJ11-09 — „Wszystko dobrze?” — **Decyzje: P3-D2, P3-D11 — CZEKA NA P3-D2; potem pozostałe w wariancie domyślnym (_DOMYSLNY)**

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | zbliżenie (od piersi) |
| Kamera / kąt | statyczna |
| Kto w kadrze i co robi | Aga patrzy w lewo na matkę |
| Liczba osób na klatce startowej | 1 |
| Emocja | uważna troska |
| Czy mówi w tym ujęciu | tak — Aga 1,00–1,93 (aktualizacja ECHO-213, data 2026-12-09; było 1,00–1,99) (start: usta zamknięte) |
| Ciągłość | siedzi przy stole |
| Dołącz (obrazy z repo) | `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg`; `media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_widok_S.jpg`; wynik bloku K1 `E01_SC10_BAZA_kuchnia_wieczor_E.png` |
| Plik wyniku | `E01_SC10_UJ11-09_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, evening: warm light from the kitchen ceiling lamp; any visible window shows a dark-blue evening sky; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: a Warsaw family kitchen (the same kitchen as in the attached kitchen images). FIXED MAP of the kitchen: EAST wall - a counter with an ELECTRIC stove with round electric coil hotplates (as in the attached main kitchen image) and wall cabinets above, and a cream refrigerator in the corner of the east and south walls (its handle on the LEFT edge of its door, the door opens toward the south wall); NORTH wall - a window with curtains and the sink under it, a wooden dresser; SOUTH wall - a plain wooden kitchen door nearer the east wall, CLOSED, and an open doorway WITHOUT a door nearer the west wall, leading to the hall; in the middle a round wooden table with exactly FOUR wooden chairs. Exactly ONE pot with soup and exactly ONE ladle in this kitchen (where they are is given in the SHOT). NO child's high chair anywhere. CHARACTERS: Aga, a 19-year-old young woman (the same young woman as in the attached Aga P3 images, same face): soft jaw, large dark-brown eyes under straight dark eyebrows, small straight nose, calm lips, fair skin; dark-brown chin-length bob with a side parting; a loose taupe (grey-brown) crew-neck sweater, blue jeans, white sneakers; no jewellery. SHOT (START FRAME): close-up of Aga from the chest up, seated at the table, 3/4 view, looking frame-LEFT (at her mother, off-frame), attentive; behind her the wall with the open doorway, out of focus, warm evening light. Alone in the frame. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, child high chair, eating, gas burner, flame
```

#### Blok 11 — Scena 10, UJ11-10 — „Tak.” — **Decyzje: P3-D2, P3-D5, P3-D11 — CZEKA NA P3-D2; potem pozostałe w wariancie domyślnym (_DOMYSLNY)**

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | zbliżenie |
| Kamera / kąt | statyczna, nieco wyżej niż UJ11-07 |
| Kto w kadrze i co robi | Vera, na starcie wzrok w kubku |
| Liczba osób na klatce startowej | 1 |
| Emocja | zamknięta |
| Czy mówi w tym ujęciu | tak — Vera 1,00–1,58 (aktualizacja ECHO-213 r2, data 2026-12-09: było 1,00–1,45 wg JSON; wcześniej 1,00–1,49) (start: usta zamknięte) |
| Ciągłość | obie dłonie na kubku |
| Dołącz (obrazy z repo) | wynik bloku K2 `E01_SC10_BAZA_kuchnia_wieczor_N.png`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` |
| Plik wyniku | `E01_SC10_UJ11-10_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, evening: warm light from the kitchen ceiling lamp; any visible window shows a dark-blue evening sky; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: a Warsaw family kitchen (the same kitchen as in the attached kitchen images). FIXED MAP of the kitchen: EAST wall - a counter with an ELECTRIC stove with round electric coil hotplates (as in the attached main kitchen image) and wall cabinets above, and a cream refrigerator in the corner of the east and south walls (its handle on the LEFT edge of its door, the door opens toward the south wall); NORTH wall - a window with curtains and the sink under it, a wooden dresser; SOUTH wall - a plain wooden kitchen door nearer the east wall, CLOSED, and an open doorway WITHOUT a door nearer the west wall, leading to the hall; in the middle a round wooden table with exactly FOUR wooden chairs. Exactly ONE pot with soup and exactly ONE ladle in this kitchen (where they are is given in the SHOT). NO child's high chair anywhere. CHARACTERS: Vera, a woman of about 49 (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, no make-up; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; no jewellery, no glasses. SHOT (START FRAME): close-up of Vera seated, 3/4 view toward frame-right, camera slightly higher than in the previous close-up, eyes DOWN at the white mug (she will raise them later); behind her the window with curtains, out of focus. Alone in the frame. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, drinking, mug at the lips, gas burner, flame
```

#### Blok 12 — Scena 10, UJ11-11 — „Tata dzwonił…” — **Decyzje: P3-D2, P3-D11, P3-D13 — CZEKA NA P3-D2; potem pozostałe w wariancie domyślnym (_DOMYSLNY)**

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s |
| Plan | średni (od pasa) |
| Kamera / kąt | statyczna, z boku |
| Kto w kadrze i co robi | Aga sama przy stole, zaraz nalewa zupę |
| Liczba osób na klatce startowej | 1 |
| Emocja | mimochodem |
| Czy mówi w tym ujęciu | tak — Aga 2,00–5,13 (start: usta zamknięte) |
| Ciągłość | garnek na podstawce; talerz PUSTY; prawa dłoń na chochli |
| Dołącz (obrazy z repo) | wynik bloku K1 `E01_SC10_BAZA_kuchnia_wieczor_E.png`; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg`; `media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_widok_S.jpg` |
| Plik wyniku | `E01_SC10_UJ11-11_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, evening: warm light from the kitchen ceiling lamp; any visible window shows a dark-blue evening sky; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: a Warsaw family kitchen (the same kitchen as in the attached kitchen images). FIXED MAP of the kitchen: EAST wall - a counter with an ELECTRIC stove with round electric coil hotplates (as in the attached main kitchen image) and wall cabinets above, and a cream refrigerator in the corner of the east and south walls (its handle on the LEFT edge of its door, the door opens toward the south wall); NORTH wall - a window with curtains and the sink under it, a wooden dresser; SOUTH wall - a plain wooden kitchen door nearer the east wall, CLOSED, and an open doorway WITHOUT a door nearer the west wall, leading to the hall; in the middle a round wooden table with exactly FOUR wooden chairs. Exactly ONE pot with soup and exactly ONE ladle in this kitchen (where they are is given in the SHOT). NO child's high chair anywhere. CHARACTERS: Aga, a 19-year-old young woman (the same young woman as in the attached Aga P3 images, same face): soft jaw, large dark-brown eyes under straight dark eyebrows, small straight nose, calm lips, fair skin; dark-brown chin-length bob with a side parting; a loose taupe (grey-brown) crew-neck sweater, blue jeans, white sneakers; no jewellery. SHOT (START FRAME): medium shot of Aga alone at the table from the waist up, from the side, looking down and slightly frame-LEFT: exactly ONE pot on the wooden trivet with exactly ONE ladle in it; exactly ONE dish towel lies folded on the table next to the pot; her RIGHT hand on the ladle handle (the ladle still in the pot); her deep plate still EMPTY, exactly ONE spoon on the table next to it; behind her the wall with the doorway, out of focus. Vera is NOT in the frame. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, soup already in the plate, Vera, eating, gas burner, flame
```

#### Blok 13 — Scena 10, UJ11-12 — „Idź, jeśli chcesz.” — **Decyzje: P3-D2, P3-D5, P3-D11 — CZEKA NA P3-D2; potem pozostałe w wariancie domyślnym (_DOMYSLNY)**

| Pole | Wartość |
|---|---|
| Czas klipu | 6 s |
| Plan | zbliżenie z góry |
| Kamera / kąt | statyczna, lekko z góry |
| Kto w kadrze i co robi | Vera, wzrok w stół |
| Liczba osób na klatce startowej | 1 |
| Emocja | zmęczona, wstrzymana |
| Czy mówi w tym ujęciu | tak — Vera 1,50–3,06 (aktualizacja ECHO-213 r2, data 2026-12-09; było 1,50–2,97) (start: usta zamknięte) |
| Ciągłość | kubek w dłoniach |
| Dołącz (obrazy z repo) | wynik bloku K2 `E01_SC10_BAZA_kuchnia_wieczor_N.png`; `media/referencje/postacie/VERA_P3_49_glowny.jpg` |
| Plik wyniku | `E01_SC10_UJ11-12_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, evening: warm light from the kitchen ceiling lamp; any visible window shows a dark-blue evening sky; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: a Warsaw family kitchen (the same kitchen as in the attached kitchen images). FIXED MAP of the kitchen: EAST wall - a counter with an ELECTRIC stove with round electric coil hotplates (as in the attached main kitchen image) and wall cabinets above, and a cream refrigerator in the corner of the east and south walls (its handle on the LEFT edge of its door, the door opens toward the south wall); NORTH wall - a window with curtains and the sink under it, a wooden dresser; SOUTH wall - a plain wooden kitchen door nearer the east wall, CLOSED, and an open doorway WITHOUT a door nearer the west wall, leading to the hall; in the middle a round wooden table with exactly FOUR wooden chairs. Exactly ONE pot with soup and exactly ONE ladle in this kitchen (where they are is given in the SHOT). NO child's high chair anywhere. CHARACTERS: Vera, a woman of about 49 (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, no make-up; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; no jewellery, no glasses. SHOT (START FRAME): close-up of Vera from a slightly higher angle (camera a little above her eye line), eyes down at the table and the white mug in her hands; the table top and the mug at the bottom of the frame. Alone in the frame. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, drinking, gas burner, flame
```

#### Blok 14 — Scena 10, UJ11-13 — „Mamo.” — **Decyzje: P3-D2, P3-D11 — CZEKA NA P3-D2; potem pozostałe w wariancie domyślnym (_DOMYSLNY)**

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | zbliżony (od pasa) |
| Kamera / kąt | statyczna, niższy kąt |
| Kto w kadrze i co robi | Aga, łyżka w dłoni, patrzy w lewo |
| Liczba osób na klatce startowej | 1 |
| Emocja | troska |
| Czy mówi w tym ujęciu | tak — Aga 1,00–1,48 (aktualizacja ECHO-213, data 2026-12-09; było 1,00–1,51) (start: usta zamknięte) |
| Ciągłość | talerz pełny; łyżka w PRAWEJ ręce, nieruchoma |
| Dołącz (obrazy z repo) | `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg`; `media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_widok_S.jpg`; wynik bloku K1 `E01_SC10_BAZA_kuchnia_wieczor_E.png` |
| Plik wyniku | `E01_SC10_UJ11-13_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, evening: warm light from the kitchen ceiling lamp; any visible window shows a dark-blue evening sky; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: a Warsaw family kitchen (the same kitchen as in the attached kitchen images). FIXED MAP of the kitchen: EAST wall - a counter with an ELECTRIC stove with round electric coil hotplates (as in the attached main kitchen image) and wall cabinets above, and a cream refrigerator in the corner of the east and south walls (its handle on the LEFT edge of its door, the door opens toward the south wall); NORTH wall - a window with curtains and the sink under it, a wooden dresser; SOUTH wall - a plain wooden kitchen door nearer the east wall, CLOSED, and an open doorway WITHOUT a door nearer the west wall, leading to the hall; in the middle a round wooden table with exactly FOUR wooden chairs. Exactly ONE pot with soup and exactly ONE ladle in this kitchen (where they are is given in the SHOT). NO child's high chair anywhere. CHARACTERS: Aga, a 19-year-old young woman (the same young woman as in the attached Aga P3 images, same face): soft jaw, large dark-brown eyes under straight dark eyebrows, small straight nose, calm lips, fair skin; dark-brown chin-length bob with a side parting; a loose taupe (grey-brown) crew-neck sweater, blue jeans, white sneakers; no jewellery. SHOT (START FRAME): medium close shot of Aga from the waist up, seated, camera slightly lower than her eyes, 3/4 view looking frame-LEFT (at her mother, off-frame); exactly ONE spoon held still in her RIGHT hand above a deep plate full of soup; behind her the wall with the doorway, out of focus. Alone in the frame. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, eating, spoon at the mouth, gas burner, flame
```

#### Blok 15 — Scena 10, UJ11-14 — „Aga. Zjedz zupę.” — **Decyzje: P3-D2, P3-D5, P3-D11 — CZEKA NA P3-D2; potem pozostałe w wariancie domyślnym (_DOMYSLNY)**

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | duże zbliżenie twarzy |
| Kamera / kąt | statyczna |
| Kto w kadrze i co robi | Vera, wzrok w dół, nie podnosi głowy |
| Liczba osób na klatce startowej | 1 |
| Emocja | spokojnie, definitywnie |
| Czy mówi w tym ujęciu | tak — Vera 1,00–2,72 (aktualizacja ECHO-213, data 2026-12-09; było 1,00–2,74) (start: usta zamknięte) |
| Ciągłość | — |
| Dołącz (obrazy z repo) | `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg`; wynik bloku K2 `E01_SC10_BAZA_kuchnia_wieczor_N.png` |
| Plik wyniku | `E01_SC10_UJ11-14_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, evening: warm light from the kitchen ceiling lamp; any visible window shows a dark-blue evening sky; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: a Warsaw family kitchen (the same kitchen as in the attached kitchen images). FIXED MAP of the kitchen: EAST wall - a counter with an ELECTRIC stove with round electric coil hotplates (as in the attached main kitchen image) and wall cabinets above, and a cream refrigerator in the corner of the east and south walls (its handle on the LEFT edge of its door, the door opens toward the south wall); NORTH wall - a window with curtains and the sink under it, a wooden dresser; SOUTH wall - a plain wooden kitchen door nearer the east wall, CLOSED, and an open doorway WITHOUT a door nearer the west wall, leading to the hall; in the middle a round wooden table with exactly FOUR wooden chairs. Exactly ONE pot with soup and exactly ONE ladle in this kitchen (where they are is given in the SHOT). NO child's high chair anywhere. CHARACTERS: Vera, a woman of about 49 (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, no make-up; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; no jewellery, no glasses. SHOT (START FRAME): extreme close-up of Vera's face (forehead to chin), 3/4 view toward frame-right, eyes DOWN, head not raised; warm evening light; background soft and dark. Alone in the frame. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, tears, gas burner, flame
```

#### Blok 16 — Scena 10, UJ11-15 — Aga zaczyna jeść, Vera nie pije — **Decyzje: P3-D2, P3-D5, P3-D11, P3-D13 — CZEKA NA P3-D2; potem pozostałe w wariancie domyślnym (_DOMYSLNY)**

| Pole | Wartość |
|---|---|
| Czas klipu | 6 s |
| Plan | średni dwójki z boku |
| Kamera / kąt | statyczna, wysokość blatu |
| Kto w kadrze i co robi | Vera i Aga przy stole |
| Liczba osób na klatce startowej | 2 |
| Emocja | cisza |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | garnek na podstawce; kubek nietknięty; łyżka w PRAWEJ ręce Agi |
| Dołącz (obrazy z repo) | wynik bloku K1 `E01_SC10_BAZA_kuchnia_wieczor_E.png`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_glowny.jpg` |
| Plik wyniku | `E01_SC10_UJ11-15_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, evening: warm light from the kitchen ceiling lamp; any visible window shows a dark-blue evening sky; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: a Warsaw family kitchen (the same kitchen as in the attached kitchen images). FIXED MAP of the kitchen: EAST wall - a counter with an ELECTRIC stove with round electric coil hotplates (as in the attached main kitchen image) and wall cabinets above, and a cream refrigerator in the corner of the east and south walls (its handle on the LEFT edge of its door, the door opens toward the south wall); NORTH wall - a window with curtains and the sink under it, a wooden dresser; SOUTH wall - a plain wooden kitchen door nearer the east wall, CLOSED, and an open doorway WITHOUT a door nearer the west wall, leading to the hall; in the middle a round wooden table with exactly FOUR wooden chairs. Exactly ONE pot with soup and exactly ONE ladle in this kitchen (where they are is given in the SHOT). NO child's high chair anywhere. CAMERA: looking at the east wall: the stove on the back wall, the refrigerator in the back-right corner, the round table middle-left, the open doorway at the frame-RIGHT edge nearest to the camera, the closed wooden door on the same right wall farther back. CHARACTERS: Vera, a woman of about 49 (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, no make-up; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; no jewellery, no glasses. And Aga, a 19-year-old young woman (the same young woman as in the attached Aga P3 images, same face): soft jaw, large dark-brown eyes under straight dark eyebrows, small straight nose, calm lips, fair skin; dark-brown chin-length bob with a side parting; a loose taupe (grey-brown) crew-neck sweater, blue jeans, white sneakers; no jewellery. SHOT (START FRAME): medium two-shot from the side, camera at table-top height: Vera frame-LEFT, seated, both hands around exactly ONE white mug, looking into the mug; Aga frame-RIGHT, seated, looking at her mother, exactly ONE spoon in her RIGHT hand above her deep plate full of soup; exactly ONE pot on the wooden trivet in the centre of the table with the ladle in it; exactly ONE dish towel next to the pot. RULES: EXACTLY TWO people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, drinking, mug at the lips, child high chair, gas burner, flame
```

#### Blok 17 — Scena 10, UJ11-16 — kuchnia nocą: cisza — **Decyzje: P3-D2, P3-D5, P3-D6, P3-D11 — CZEKA NA P3-D2; potem pozostałe w wariancie domyślnym (_DOMYSLNY)**

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | ogólny kuchni od wschodu |
| Kamera / kąt | statyczna |
| Kto w kadrze i co robi | Vera siedzi przy stole, Marek przy zlewie plecami |
| Liczba osób na klatce startowej | 2 |
| Emocja | gęsta cisza |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | stół pusty; kran zakręcony |
| Dołącz (obrazy z repo) | wynik bloku K3 `E01_SC10_BAZA_kuchnia_noc_W.png`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/DABROWSKI_P3_55_tyl.jpg`; `media/referencje/postacie/DABROWSKI_P3_55_glowny.jpg` |
| Plik wyniku | `E01_SC10_UJ11-16_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, late the same night: the kitchen ceiling lamp dimmed; the window is black with scattered city lights; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: the same family kitchen late at night (the same kitchen as in the attached kitchen images). FIXED MAP: EAST wall - counter, ELECTRIC stove with hotplates, cream refrigerator in the east-south corner; NORTH wall - the window with curtains, black with city lights, and the sink under it, the tap CLOSED, no running water; SOUTH wall - a closed wooden door and an open doorway WITHOUT a door; in the middle the round wooden table with exactly FOUR wooden chairs, its top completely EMPTY (no mug, no plates, no pot). NO child's high chair. CAMERA: at the east side looking west: the table at frame-left-centre, the window wall with the sink on the frame-RIGHT, the south wall with the open doorway on the frame-LEFT; the refrigerator is behind the camera and NOT in the frame. CHARACTERS: Vera, a woman of about 49 (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, no make-up; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; no jewellery, no glasses. And Marek, a man of about 55 (the same man as in the attached Marek P3 images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short neat grey hair; a navy V-neck sweater over a cream collared shirt, grey-brown trousers, dark-brown shoes; no tie, no glasses, no jewellery. SHOT (START FRAME): wide shot: Vera SITS at the table at frame-LEFT, facing frame-right, her hands clasped on the empty table top, looking at Marek's back; Marek stands at the sink under the black window at frame-RIGHT, his back to Vera, facing the window, both hands resting on the edge of the sink. RULES: EXACTLY TWO people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, running water, third person, objects on the table, refrigerator, child high chair, gas burner, flame
```

#### Blok 18 — Scena 10, UJ11-17 — „Wiem o Kaśce.” — **Decyzje: P3-D2, P3-D5, P3-D11 — CZEKA NA P3-D2; potem pozostałe w wariancie domyślnym (_DOMYSLNY)**

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | zbliżenie |
| Kamera / kąt | statyczna |
| Kto w kadrze i co robi | Vera siedzi, patrzy w prawo na plecy Marka |
| Liczba osób na klatce startowej | 1 |
| Emocja | bez dramatyzmu, bez łez |
| Czy mówi w tym ujęciu | tak — Vera 1,00–1,96 (aktualizacja ECHO-213, data 2026-12-09; było 1,00–1,99) (start: usta zamknięte) |
| Ciągłość | — |
| Dołącz (obrazy z repo) | `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg`; `media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_widok_S.jpg`; wynik bloku K3 `E01_SC10_BAZA_kuchnia_noc_W.png` |
| Plik wyniku | `E01_SC10_UJ11-17_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, late the same night: the kitchen ceiling lamp dimmed; the window is black with scattered city lights; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: the same family kitchen late at night (the same kitchen as in the attached kitchen images). FIXED MAP: EAST wall - counter, ELECTRIC stove with hotplates, cream refrigerator in the east-south corner; NORTH wall - the window with curtains, black with city lights, and the sink under it, the tap CLOSED, no running water; SOUTH wall - a closed wooden door and an open doorway WITHOUT a door; in the middle the round wooden table with exactly FOUR wooden chairs, its top completely EMPTY (no mug, no plates, no pot). NO child's high chair. CHARACTERS: Vera, a woman of about 49 (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, no make-up; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; no jewellery, no glasses. SHOT (START FRAME): close-up of Vera seated, 3/4 view, looking frame-RIGHT (at Marek's back, off-frame); behind her the wall with the open doorway, out of focus, dim night light. Alone in the frame. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, tears, gas burner, flame
```

#### Blok 19 — Scena 10, UJ11-18 — „Vera —” plecami — **Decyzje: P3-D2, P3-D6, P3-D11 — CZEKA NA P3-D2; potem pozostałe w wariancie domyślnym (_DOMYSLNY)**

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s |
| Plan | średni |
| Kamera / kąt | statyczna, z tyłu w 3/4 |
| Kto w kadrze i co robi | Marek sam przy zlewie, plecami |
| Liczba osób na klatce startowej | 1 |
| Emocja | zaskoczony, zawieszony |
| Czy mówi w tym ujęciu | tak — Marek 3,00–3,79 (aktualizacja ECHO-213 r2, data 2026-12-09; było 3,00–3,70) (start: usta zamknięte) |
| Ciągłość | dłonie na krawędzi zlewu; kran zakręcony |
| Dołącz (obrazy z repo) | wynik bloku K3 `E01_SC10_BAZA_kuchnia_noc_W.png`; `media/referencje/postacie/DABROWSKI_P3_55_tyl.jpg`; `media/referencje/postacie/DABROWSKI_P3_55_glowny.jpg` |
| Plik wyniku | `E01_SC10_UJ11-18_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, late the same night: the kitchen ceiling lamp dimmed; the window is black with scattered city lights; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: the same family kitchen late at night (the same kitchen as in the attached kitchen images). FIXED MAP: EAST wall - counter, ELECTRIC stove with hotplates, cream refrigerator in the east-south corner; NORTH wall - the window with curtains, black with city lights, and the sink under it, the tap CLOSED, no running water; SOUTH wall - a closed wooden door and an open doorway WITHOUT a door; in the middle the round wooden table with exactly FOUR wooden chairs, its top completely EMPTY (no mug, no plates, no pot). NO child's high chair. CHARACTERS: Marek, a man of about 55 (the same man as in the attached Marek P3 images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short neat grey hair; a navy V-neck sweater over a cream collared shirt, grey-brown trousers, dark-brown shoes; no tie, no glasses, no jewellery. SHOT (START FRAME): medium shot of Marek alone at the sink, seen from behind in a 3/4 view (his cheek and jaw line visible in profile), facing the black window with city lights; both hands on the edge of the sink, head slightly lowered. Vera is NOT in the frame. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, turning around, running water, gas burner, flame
```

#### Blok 20 — Scena 10, UJ11-19 — „Nie chcę wyjaśnień…” — **Decyzje: P3-D2, P3-D5, P3-D11 — CZEKA NA P3-D2; potem pozostałe w wariancie domyślnym (_DOMYSLNY)**

| Pole | Wartość |
|---|---|
| Czas klipu | 8 s |
| Plan | zbliżony (od pasa) |
| Kamera / kąt | statyczna, niższy kąt niż UJ11-17 |
| Kto w kadrze i co robi | Vera siedzi, dłonie na blacie, patrzy w prawo |
| Liczba osób na klatce startowej | 1 |
| Emocja | spokojnie, stanowczo |
| Czy mówi w tym ujęciu | tak — Vera 1,00–4,51 (aktualizacja ECHO-213, data 2026-12-09; było 1,00–4,52) (start: usta zamknięte) |
| Ciągłość | dłonie nieruchome na pustym stole |
| Dołącz (obrazy z repo) | wynik bloku K3 `E01_SC10_BAZA_kuchnia_noc_W.png`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` |
| Plik wyniku | `E01_SC10_UJ11-19_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, late the same night: the kitchen ceiling lamp dimmed; the window is black with scattered city lights; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: the same family kitchen late at night (the same kitchen as in the attached kitchen images). FIXED MAP: EAST wall - counter, ELECTRIC stove with hotplates, cream refrigerator in the east-south corner; NORTH wall - the window with curtains, black with city lights, and the sink under it, the tap CLOSED, no running water; SOUTH wall - a closed wooden door and an open doorway WITHOUT a door; in the middle the round wooden table with exactly FOUR wooden chairs, its top completely EMPTY (no mug, no plates, no pot). NO child's high chair. CHARACTERS: Vera, a woman of about 49 (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, no make-up; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; no jewellery, no glasses. SHOT (START FRAME): medium close shot of Vera seated, from the waist up, camera lower than in the previous close-up, both hands resting on the empty table top, looking frame-RIGHT; the dim night kitchen behind her, out of focus. Alone in the frame. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, tears, objects on the table, gas burner, flame
```

#### Blok 21 — Scena 10, UJ11-20 — Marek odwraca się — **Decyzje: P3-D2, P3-D6, P3-D11 — CZEKA NA P3-D2; potem pozostałe w wariancie domyślnym (_DOMYSLNY)**

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | średni od przodu-boku |
| Kamera / kąt | statyczna |
| Kto w kadrze i co robi | Marek bokiem przy zlewie, twarzą do okna |
| Liczba osób na klatce startowej | 1 |
| Emocja | napięcie |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | dłonie na zlewie |
| Dołącz (obrazy z repo) | wynik bloku K3 `E01_SC10_BAZA_kuchnia_noc_W.png`; `media/referencje/postacie/DABROWSKI_P3_55_glowny.jpg`; `media/referencje/postacie/DABROWSKI_P3_55_3_4_lewo.jpg` |
| Plik wyniku | `E01_SC10_UJ11-20_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, late the same night: the kitchen ceiling lamp dimmed; the window is black with scattered city lights; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: the same family kitchen late at night (the same kitchen as in the attached kitchen images). FIXED MAP: EAST wall - counter, ELECTRIC stove with hotplates, cream refrigerator in the east-south corner; NORTH wall - the window with curtains, black with city lights, and the sink under it, the tap CLOSED, no running water; SOUTH wall - a closed wooden door and an open doorway WITHOUT a door; in the middle the round wooden table with exactly FOUR wooden chairs, its top completely EMPTY (no mug, no plates, no pot). NO child's high chair. CHARACTERS: Marek, a man of about 55 (the same man as in the attached Marek P3 images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short neat grey hair; a navy V-neck sweater over a cream collared shirt, grey-brown trousers, dark-brown shoes; no tie, no glasses, no jewellery. SHOT (START FRAME): medium shot of Marek at the sink from the front-side: he stands side-on to the camera, facing the black window (partly visible behind him), both hands on the edge of the sink. Alone in the frame. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, running water, gas burner, flame
```

#### Blok 22 — Scena 10, UJ11-21 — „Nie wiem.” — **Decyzje: P3-D2, P3-D6, P3-D11 — CZEKA NA P3-D2; potem pozostałe w wariancie domyślnym (_DOMYSLNY)**

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s |
| Plan | zbliżenie |
| Kamera / kąt | statyczna |
| Kto w kadrze i co robi | Marek oparty plecami o zlew, patrzy w lewo |
| Liczba osób na klatce startowej | 1 |
| Emocja | bezradny, uczciwy |
| Czy mówi w tym ujęciu | tak — Marek 2,50–3,30 (aktualizacja ECHO-213 r2, data 2026-12-09: było 2,50–3,10 wg JSON; wcześniej 2,50–4,49) (start: usta zamknięte) |
| Ciągłość | — |
| Dołącz (obrazy z repo) | `media/referencje/postacie/DABROWSKI_P3_55_glowny.jpg`; `media/referencje/postacie/DABROWSKI_P3_55_3_4_lewo.jpg`; wynik bloku K3 `E01_SC10_BAZA_kuchnia_noc_W.png` |
| Plik wyniku | `E01_SC10_UJ11-21_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, late the same night: the kitchen ceiling lamp dimmed; the window is black with scattered city lights; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: the same family kitchen late at night (the same kitchen as in the attached kitchen images). FIXED MAP: EAST wall - counter, ELECTRIC stove with hotplates, cream refrigerator in the east-south corner; NORTH wall - the window with curtains, black with city lights, and the sink under it, the tap CLOSED, no running water; SOUTH wall - a closed wooden door and an open doorway WITHOUT a door; in the middle the round wooden table with exactly FOUR wooden chairs, its top completely EMPTY (no mug, no plates, no pot). NO child's high chair. CHARACTERS: Marek, a man of about 55 (the same man as in the attached Marek P3 images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short neat grey hair; a navy V-neck sweater over a cream collared shirt, grey-brown trousers, dark-brown shoes; no tie, no glasses, no jewellery. SHOT (START FRAME): close-up of Marek, 3/4 view, looking frame-LEFT (at Vera, off-frame), leaning back against the sink; behind him the black window with city lights, out of focus. Alone in the frame. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, tears, gas burner, flame
```

#### Blok 23 — Scena 10, UJ11-22 — Vera kiwa głową — **Decyzje: P3-D2, P3-D5, P3-D11 — CZEKA NA P3-D2; potem pozostałe w wariancie domyślnym (_DOMYSLNY)**

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | zbliżenie |
| Kamera / kąt | statyczna, bliżej i wyżej niż UJ11-17 |
| Kto w kadrze i co robi | Vera siedzi, prawie en face, patrzy lekko w prawo |
| Liczba osób na klatce startowej | 1 |
| Emocja | to, czego się bała |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | — |
| Dołącz (obrazy z repo) | `media/referencje/postacie/VERA_P3_49_glowny.jpg`; wynik bloku K3 `E01_SC10_BAZA_kuchnia_noc_W.png` |
| Plik wyniku | `E01_SC10_UJ11-22_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, late the same night: the kitchen ceiling lamp dimmed; the window is black with scattered city lights; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: the same family kitchen late at night (the same kitchen as in the attached kitchen images). FIXED MAP: EAST wall - counter, ELECTRIC stove with hotplates, cream refrigerator in the east-south corner; NORTH wall - the window with curtains, black with city lights, and the sink under it, the tap CLOSED, no running water; SOUTH wall - a closed wooden door and an open doorway WITHOUT a door; in the middle the round wooden table with exactly FOUR wooden chairs, its top completely EMPTY (no mug, no plates, no pot). NO child's high chair. CHARACTERS: Vera, a woman of about 49 (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, no make-up; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; no jewellery, no glasses. SHOT (START FRAME): close-up of Vera seated, almost frontal, looking slightly frame-RIGHT; camera closer and a little higher than before; dim night light. Alone in the frame. (A single slow nod comes later in the clip; it is not a bow.) RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, tears, gas burner, flame
```

#### Blok 24 — Scena 10, UJ11-23 — „To ja wiem.”, wstaje i wychodzi — **Decyzje: P3-D2, P3-D5, P3-D11 — CZEKA NA P3-D2; potem pozostałe w wariancie domyślnym (_DOMYSLNY)**

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s |
| Plan | średni (od kolan) |
| Kamera / kąt | statyczna, z boku; po lewej wolna podłoga ku przejściu |
| Kto w kadrze i co robi | Vera siedzi, dłonie na blacie, patrzy w prawo |
| Liczba osób na klatce startowej | 1 |
| Emocja | cicha decyzja |
| Czy mówi w tym ujęciu | tak — Vera 1,00–1,82 (aktualizacja ECHO-213 r2, data 2026-12-09; było 1,00–1,64) (start: usta zamknięte) |
| Ciągłość | krzesło przysunięte; koniec klipu: krzesło odsunięte, Very nie ma |
| Dołącz (obrazy z repo) | wynik bloku K3 `E01_SC10_BAZA_kuchnia_noc_W.png`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg`; `media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_widok_S.jpg` |
| Plik wyniku | `E01_SC10_UJ11-23_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, late the same night: the kitchen ceiling lamp dimmed; the window is black with scattered city lights; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: the same family kitchen late at night (the same kitchen as in the attached kitchen images). FIXED MAP: EAST wall - counter, ELECTRIC stove with hotplates, cream refrigerator in the east-south corner; NORTH wall - the window with curtains, black with city lights, and the sink under it, the tap CLOSED, no running water; SOUTH wall - a closed wooden door and an open doorway WITHOUT a door; in the middle the round wooden table with exactly FOUR wooden chairs, its top completely EMPTY (no mug, no plates, no pot). NO child's high chair. CHARACTERS: Vera, a woman of about 49 (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, no make-up; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; no jewellery, no glasses. SHOT (START FRAME): medium shot of Vera at the table from the knees up, from the side: she sits, both hands on the empty table top, looking frame-RIGHT (at Marek, off-frame); at the frame-LEFT edge free floor toward the open doorway; her chair close to the table. Alone in the frame. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, head bow, standing, door opening, gas burner, flame
```

#### Blok 25 — Scena 10, UJ11-24 — Marek zostaje przy zlewie — **Decyzje: P3-D2, P3-D6, P3-D11 — CZEKA NA P3-D2; potem pozostałe w wariancie domyślnym (_DOMYSLNY)**

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | średni |
| Kamera / kąt | statyczna, prosto od strony pokoju, dalej niż UJ11-18 |
| Kto w kadrze i co robi | Marek oparty plecami o zlew, zaraz odwraca się do okna |
| Liczba osób na klatce startowej | 1 |
| Emocja | pustka |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | — |
| Dołącz (obrazy z repo) | wynik bloku K3 `E01_SC10_BAZA_kuchnia_noc_W.png`; `media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_widok_N.jpg`; `media/referencje/postacie/DABROWSKI_P3_55_glowny.jpg`; `media/referencje/postacie/DABROWSKI_P3_55_3_4_lewo.jpg` |
| Plik wyniku | `E01_SC10_UJ11-24_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, late the same night: the kitchen ceiling lamp dimmed; the window is black with scattered city lights; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: the same family kitchen late at night (the same kitchen as in the attached kitchen images). FIXED MAP: EAST wall - counter, ELECTRIC stove with hotplates, cream refrigerator in the east-south corner; NORTH wall - the window with curtains, black with city lights, and the sink under it, the tap CLOSED, no running water; SOUTH wall - a closed wooden door and an open doorway WITHOUT a door; in the middle the round wooden table with exactly FOUR wooden chairs, its top completely EMPTY (no mug, no plates, no pot). NO child's high chair. CHARACTERS: Marek, a man of about 55 (the same man as in the attached Marek P3 images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short neat grey hair; a navy V-neck sweater over a cream collared shirt, grey-brown trousers, dark-brown shoes; no tie, no glasses, no jewellery. SHOT (START FRAME): medium shot, camera in the room facing the window wall, farther than before: Marek stands with his back against the sink, facing into the room, his face in 3/4 toward frame-LEFT (where Vera left); behind him the black window with city lights. Alone in the frame. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, Vera, second person, running water, gas burner, flame
```

#### Blok 26 — Scena 10, UJ11-25 — Warszawa nocą za oknem — **Decyzje: P3-D2, P3-D11 — CZEKA NA P3-D2; potem pozostałe w wariancie domyślnym (_DOMYSLNY)**

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | widok przez okno (POV Marka) |
| Kamera / kąt | statyczna |
| Kto w kadrze i co robi | nikt |
| Liczba osób na klatce startowej | 0 |
| Emocja | cisza |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | — |
| Dołącz (obrazy z repo) | `media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_glowny.jpg`; wynik bloku K3 `E01_SC10_BAZA_kuchnia_noc_W.png` |
| Plik wyniku | `E01_SC10_UJ11-25_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, late the same night: the kitchen ceiling lamp dimmed; the window is black with scattered city lights; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: the same family kitchen late at night (the same kitchen as in the attached kitchen images). FIXED MAP: EAST wall - counter, ELECTRIC stove with hotplates, cream refrigerator in the east-south corner; NORTH wall - the window with curtains, black with city lights, and the sink under it, the tap CLOSED, no running water; SOUTH wall - a closed wooden door and an open doorway WITHOUT a door; in the middle the round wooden table with exactly FOUR wooden chairs, its top completely EMPTY (no mug, no plates, no pot). NO child's high chair. SHOT (START FRAME): view through the kitchen window at night, static: scattered lit windows and street lamps, tenement houses in the distance (as seen in daylight through the window of the attached kitchen image), a faint reflection of the dark kitchen in the glass; no people and no reflection of a person; no readable signs. RULES: NO people in the frame, no hands, no reflections or shadows of people. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, person, reflection of a person, readable sign, neon text, daylight, gas burner, flame
```

#### Blok 27 — Scena 10, UJ11-26 — gabinet Very, pakowanie — **Decyzje: P3-D1, P3-D5, P3-D12 — BLOKADA (P3-D1); nie generować**

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | średni |
| Kamera / kąt | statyczna (widok „przed”) |
| Kto w kadrze i co robi | Vera przy półce, zaraz zdejmuje książkę |
| Liczba osób na klatce startowej | 1 |
| Emocja | spokojnie, metodycznie |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | ramki wg P3-D12; pudło A do połowy |
| Dołącz (obrazy z repo) | wynik bloku BV1 `E01_SC10_BAZA_gabinet_Very_przed.png`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_lewo.jpg` |
| Plik wyniku | `E01_SC10_UJ11-26_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, a few weeks later, daytime: cold, empty, even light in the room; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: Vera's university office (the same room as in the attached base images of this office; fixed layout): on the LEFT wall framed photographs (their number: base image BV1 = THREE, from shot UJ11-28 on = ONE plus TWO lighter rectangles) and a bookshelf with books; a wooden desk across the middle of the room; exactly ONE plain wooden chair at the right end of the desk (on the room side), empty unless the prompt says otherwise; in the RIGHT wall the door stands fully OPEN, inward, its leaf resting flat against the wall (nobody touches it); free floor from the door to the chair and between the left wall and the desk; exactly ONE open cardboard box (box A) on the left end of the desk, partly filled with books; exactly ONE taped-shut cardboard box (box B) and exactly ONE closed suitcase standing upright on the floor under the left wall. Photographs on the wall show only soft, unrecognisable shapes, no readable faces; book spines unreadable. CHARACTERS: Vera, a woman of about 49 (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, no make-up; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; no jewellery, no glasses. SHOT (START FRAME): medium shot of Vera at the left end of the desk, by the bookshelf on the left wall: her RIGHT hand on a book on the shelf (about to take it); on the left wall exactly THREE framed photographs (no empty spots yet); box A on the desk half full; box B and the suitcase under the left wall. Alone in the frame. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, readable book titles, faces in photos, more boxes
```

#### Blok 28 — Scena 10, UJ11-27 — dłonie: zdjęcie ze ściany do pudła (insert) — **Decyzje: P3-D1, P3-D5, P3-D12, P3-D14 — BLOKADA (P3-D1); nie generować**

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | detal dłoni |
| Kamera / kąt | statyczna, ostro z boku wzdłuż ściany |
| Kto w kadrze i co robi | dłonie Very (bez twarzy) |
| Liczba osób na klatce startowej | 1 |
| Emocja | — |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | zdjęcie niewidoczne od frontu (LK-03) |
| Dołącz (obrazy z repo) | wynik bloku BV1 `E01_SC10_BAZA_gabinet_Very_przed.png`; `media/referencje/postacie/VERA_P3_49_glowny.jpg` |
| Plik wyniku | `E01_SC10_UJ11-27_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, a few weeks later, daytime: cold, empty, even light in the room; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: Vera's university office (the same room as in the attached base images of this office; fixed layout): on the LEFT wall framed photographs (their number: base image BV1 = THREE, from shot UJ11-28 on = ONE plus TWO lighter rectangles) and a bookshelf with books; a wooden desk across the middle of the room; exactly ONE plain wooden chair at the right end of the desk (on the room side), empty unless the prompt says otherwise; in the RIGHT wall the door stands fully OPEN, inward, its leaf resting flat against the wall (nobody touches it); free floor from the door to the chair and between the left wall and the desk; exactly ONE open cardboard box (box A) on the left end of the desk, partly filled with books; exactly ONE taped-shut cardboard box (box B) and exactly ONE closed suitcase standing upright on the floor under the left wall. Photographs on the wall show only soft, unrecognisable shapes, no readable faces; book spines unreadable. CHARACTERS: only the hands and blazer sleeves of Vera, a woman of about 49 (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, no make-up; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; no jewellery, no glasses. SHOT (START FRAME): detail shot, no face: both of Vera's hands hold a framed photograph still hanging on its nail on the left wall; the camera looks along the wall at a steep side angle so that the picture side of the frame is NOT visible (only its edge and back); the edge of box A at the bottom of the frame. Exactly ONE person (only her hands). RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, face, visible photo content, readable text
```

#### Blok 29 — Scena 10, UJ11-28 — Aga stoi w drzwiach — **Decyzje: P3-D1, P3-D12 — BLOKADA (P3-D1); nie generować**

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | pełny |
| Kamera / kąt | statyczna, z wnętrza od strony Very |
| Kto w kadrze i co robi | Aga w progu, nie dotyka drzwi |
| Liczba osób na klatce startowej | 1 |
| Emocja | patrzy |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | drzwi otwarte, skrzydło przy ścianie |
| Dołącz (obrazy z repo) | wynik bloku BV3 `E01_SC10_BAZA_gabinet_Very_drzwi.png`; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg`; `media/referencje/postacie/AGA_P3_19_sylwetka.jpg` |
| Plik wyniku | `E01_SC10_UJ11-28_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, a few weeks later, daytime: cold, empty, even light in the room; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: Vera's university office (the same room as in the attached base images of this office; fixed layout): on the LEFT wall framed photographs (their number: base image BV1 = THREE, from shot UJ11-28 on = ONE plus TWO lighter rectangles) and a bookshelf with books; a wooden desk across the middle of the room; exactly ONE plain wooden chair at the right end of the desk (on the room side), empty unless the prompt says otherwise; in the RIGHT wall the door stands fully OPEN, inward, its leaf resting flat against the wall (nobody touches it); free floor from the door to the chair and between the left wall and the desk; exactly ONE open cardboard box (box A) on the left end of the desk, partly filled with books; exactly ONE taped-shut cardboard box (box B) and exactly ONE closed suitcase standing upright on the floor under the left wall. Photographs on the wall show only soft, unrecognisable shapes, no readable faces; book spines unreadable. CHARACTERS: Aga, a 19-year-old young woman (the same young woman as in the attached Aga P3 images, same face): soft jaw, large dark-brown eyes under straight dark eyebrows, small straight nose, calm lips, fair skin; dark-brown chin-length bob with a side parting; a loose taupe (grey-brown) crew-neck sweater, blue jeans, white sneakers; no jewellery. SHOT (START FRAME): full shot of Aga standing in the open doorway in the right wall, seen from inside the office from Vera's side (Vera NOT in the frame, no shoulder in the foreground); arms along her body, she does not touch the door; looking frame-LEFT (at her mother, off-frame); the door leaf rests open against the wall; the bright corridor behind her, out of focus. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, head bow, touching the door, Vera, entering the room
```

#### Blok 30 — Scena 10, UJ11-29 — „Naprawdę wyjeżdżasz.” — **Decyzje: P3-D1, P3-D12 — BLOKADA (P3-D1); nie generować**

| Pole | Wartość |
|---|---|
| Czas klipu | 6 s |
| Plan | zbliżony (od pasa) |
| Kamera / kąt | statyczna |
| Kto w kadrze i co robi | Aga w progu, patrzy w lewo |
| Liczba osób na klatce startowej | 1 |
| Emocja | zraniona, stwierdzenie |
| Czy mówi w tym ujęciu | tak — Aga 1,00–2,44 (aktualizacja ECHO-213 r2, data 2026-12-09: było 1,00–2,34 wg JSON; wcześniej 1,00–2,33) (start: usta zamknięte) |
| Ciągłość | — |
| Dołącz (obrazy z repo) | wynik bloku BV3 `E01_SC10_BAZA_gabinet_Very_drzwi.png`; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` |
| Plik wyniku | `E01_SC10_UJ11-29_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, a few weeks later, daytime: cold, empty, even light in the room; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: Vera's university office (the same room as in the attached base images of this office; fixed layout): on the LEFT wall framed photographs (their number: base image BV1 = THREE, from shot UJ11-28 on = ONE plus TWO lighter rectangles) and a bookshelf with books; a wooden desk across the middle of the room; exactly ONE plain wooden chair at the right end of the desk (on the room side), empty unless the prompt says otherwise; in the RIGHT wall the door stands fully OPEN, inward, its leaf resting flat against the wall (nobody touches it); free floor from the door to the chair and between the left wall and the desk; exactly ONE open cardboard box (box A) on the left end of the desk, partly filled with books; exactly ONE taped-shut cardboard box (box B) and exactly ONE closed suitcase standing upright on the floor under the left wall. Photographs on the wall show only soft, unrecognisable shapes, no readable faces; book spines unreadable. CHARACTERS: Aga, a 19-year-old young woman (the same young woman as in the attached Aga P3 images, same face): soft jaw, large dark-brown eyes under straight dark eyebrows, small straight nose, calm lips, fair skin; dark-brown chin-length bob with a side parting; a loose taupe (grey-brown) crew-neck sweater, blue jeans, white sneakers; no jewellery. SHOT (START FRAME): medium close shot of Aga standing in the doorway, from the waist up, 3/4 view looking frame-LEFT; behind her the door frame and the bright corridor, out of focus. Alone in the frame. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, tears
```

#### Blok 31 — Scena 10, UJ11-30 — „Tak.” — **Decyzje: P3-D1, P3-D5, P3-D12 — BLOKADA (P3-D1); nie generować**

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | zbliżenie z boku |
| Kamera / kąt | statyczna |
| Kto w kadrze i co robi | Vera patrzy w dół do pudła, wkłada książkę |
| Liczba osób na klatce startowej | 1 |
| Emocja | nie przerywa pakowania |
| Czy mówi w tym ujęciu | tak — brak audio (Q-05); klatka może powstać |
| Ciągłość | 1 książka w PRAWEJ ręce |
| Dołącz (obrazy z repo) | wynik bloku BV2 `E01_SC10_BAZA_gabinet_Very_w_trakcie.png`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_lewo.jpg` |
| Plik wyniku | `E01_SC10_UJ11-30_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, a few weeks later, daytime: cold, empty, even light in the room; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: Vera's university office (the same room as in the attached base images of this office; fixed layout): on the LEFT wall framed photographs (their number: base image BV1 = THREE, from shot UJ11-28 on = ONE plus TWO lighter rectangles) and a bookshelf with books; a wooden desk across the middle of the room; exactly ONE plain wooden chair at the right end of the desk (on the room side), empty unless the prompt says otherwise; in the RIGHT wall the door stands fully OPEN, inward, its leaf resting flat against the wall (nobody touches it); free floor from the door to the chair and between the left wall and the desk; exactly ONE open cardboard box (box A) on the left end of the desk, partly filled with books; exactly ONE taped-shut cardboard box (box B) and exactly ONE closed suitcase standing upright on the floor under the left wall. Photographs on the wall show only soft, unrecognisable shapes, no readable faces; book spines unreadable. CHARACTERS: Vera, a woman of about 49 (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, no make-up; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; no jewellery, no glasses. SHOT (START FRAME): close-up of Vera from the side, looking DOWN into box A; at the bottom of the frame her hands: exactly ONE book in her RIGHT hand being placed into the box. Alone in the frame. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, readable book title, looking at the camera
```

#### Blok 32 — Scena 10, UJ11-31 — „Do Norwegii.” — **Decyzje: P3-D1, P3-D12 — BLOKADA (P3-D1); nie generować**

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | zbliżenie (od piersi) |
| Kamera / kąt | statyczna, bliżej niż UJ11-29 |
| Kto w kadrze i co robi | Aga stoi w progu, patrzy w lewo |
| Liczba osób na klatce startowej | 1 |
| Emocja | płasko |
| Czy mówi w tym ujęciu | tak — Aga 1,00–1,96 (aktualizacja ECHO-213 r2, data 2026-12-09; było 1,00–1,89) (start: usta zamknięte) |
| Ciągłość | stoi (siada dopiero w UJ11-35) |
| Dołącz (obrazy z repo) | wynik bloku BV3 `E01_SC10_BAZA_gabinet_Very_drzwi.png`; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` |
| Plik wyniku | `E01_SC10_UJ11-31_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, a few weeks later, daytime: cold, empty, even light in the room; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: Vera's university office (the same room as in the attached base images of this office; fixed layout): on the LEFT wall framed photographs (their number: base image BV1 = THREE, from shot UJ11-28 on = ONE plus TWO lighter rectangles) and a bookshelf with books; a wooden desk across the middle of the room; exactly ONE plain wooden chair at the right end of the desk (on the room side), empty unless the prompt says otherwise; in the RIGHT wall the door stands fully OPEN, inward, its leaf resting flat against the wall (nobody touches it); free floor from the door to the chair and between the left wall and the desk; exactly ONE open cardboard box (box A) on the left end of the desk, partly filled with books; exactly ONE taped-shut cardboard box (box B) and exactly ONE closed suitcase standing upright on the floor under the left wall. Photographs on the wall show only soft, unrecognisable shapes, no readable faces; book spines unreadable. CHARACTERS: Aga, a 19-year-old young woman (the same young woman as in the attached Aga P3 images, same face): soft jaw, large dark-brown eyes under straight dark eyebrows, small straight nose, calm lips, fair skin; dark-brown chin-length bob with a side parting; a loose taupe (grey-brown) crew-neck sweater, blue jeans, white sneakers; no jewellery. SHOT (START FRAME): close-up of Aga standing in the doorway, from the chest up, 3/4 view looking frame-LEFT; closer than before; the door frame behind her, out of focus. Alone in the frame. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, sitting, tears
```

#### Blok 33 — Scena 10, UJ11-32 — „Jest projekt w Oslo…” — **Decyzje: P3-D1, P3-D5, P3-D12 — BLOKADA (P3-D1); nie generować**

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s |
| Plan | średni z góry |
| Kamera / kąt | statyczna, wyższy kąt |
| Kto w kadrze i co robi | Vera przy biurku, książka w prawej nad pudłem |
| Liczba osób na klatce startowej | 1 |
| Emocja | rzeczowo |
| Czy mówi w tym ujęciu | tak — Vera 1,00–3,92 (start: usta zamknięte) |
| Ciągłość | 1 książka w PRAWEJ ręce nad pudłem A |
| Dołącz (obrazy z repo) | wynik bloku BV2 `E01_SC10_BAZA_gabinet_Very_w_trakcie.png`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_lewo.jpg` |
| Plik wyniku | `E01_SC10_UJ11-32_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, a few weeks later, daytime: cold, empty, even light in the room; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: Vera's university office (the same room as in the attached base images of this office; fixed layout): on the LEFT wall framed photographs (their number: base image BV1 = THREE, from shot UJ11-28 on = ONE plus TWO lighter rectangles) and a bookshelf with books; a wooden desk across the middle of the room; exactly ONE plain wooden chair at the right end of the desk (on the room side), empty unless the prompt says otherwise; in the RIGHT wall the door stands fully OPEN, inward, its leaf resting flat against the wall (nobody touches it); free floor from the door to the chair and between the left wall and the desk; exactly ONE open cardboard box (box A) on the left end of the desk, partly filled with books; exactly ONE taped-shut cardboard box (box B) and exactly ONE closed suitcase standing upright on the floor under the left wall. Photographs on the wall show only soft, unrecognisable shapes, no readable faces; book spines unreadable. CHARACTERS: Vera, a woman of about 49 (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, no make-up; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; no jewellery, no glasses. SHOT (START FRAME): medium shot of Vera at the desk from a higher angle, box A visible; she looks into the box, holding exactly ONE book in her RIGHT hand above it. Alone in the frame. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, readable book title
```

#### Blok 34 — Scena 10, UJ11-33 — „To nie dlatego.” — **Decyzje: P3-D1, P3-D12 — BLOKADA (P3-D1); nie generować**

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | duże zbliżenie |
| Kamera / kąt | statyczna |
| Kto w kadrze i co robi | Aga, twarz, patrzy w lewo |
| Liczba osób na klatce startowej | 1 |
| Emocja | pewna, przenikliwa |
| Czy mówi w tym ujęciu | tak — Aga 1,50–2,41 (start: usta zamknięte) |
| Ciągłość | — |
| Dołącz (obrazy z repo) | `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` |
| Plik wyniku | `E01_SC10_UJ11-33_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, a few weeks later, daytime: cold, empty, even light in the room; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: Vera's university office (the same room as in the attached base images of this office; fixed layout): on the LEFT wall framed photographs (their number: base image BV1 = THREE, from shot UJ11-28 on = ONE plus TWO lighter rectangles) and a bookshelf with books; a wooden desk across the middle of the room; exactly ONE plain wooden chair at the right end of the desk (on the room side), empty unless the prompt says otherwise; in the RIGHT wall the door stands fully OPEN, inward, its leaf resting flat against the wall (nobody touches it); free floor from the door to the chair and between the left wall and the desk; exactly ONE open cardboard box (box A) on the left end of the desk, partly filled with books; exactly ONE taped-shut cardboard box (box B) and exactly ONE closed suitcase standing upright on the floor under the left wall. Photographs on the wall show only soft, unrecognisable shapes, no readable faces; book spines unreadable. CHARACTERS: Aga, a 19-year-old young woman (the same young woman as in the attached Aga P3 images, same face): soft jaw, large dark-brown eyes under straight dark eyebrows, small straight nose, calm lips, fair skin; dark-brown chin-length bob with a side parting; a loose taupe (grey-brown) crew-neck sweater, blue jeans, white sneakers; no jewellery. SHOT (START FRAME): extreme close-up of Aga's face, 3/4 view looking frame-LEFT, lips pressed together. Alone in the frame. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, tears
```

#### Blok 35 — Scena 10, UJ11-34 — „Nie tylko dlatego.” — **Decyzje: P3-D1, P3-D5, P3-D12 — BLOKADA (P3-D1); nie generować**

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | zbliżenie |
| Kamera / kąt | statyczna, bardziej en face niż UJ11-30 |
| Kto w kadrze i co robi | Vera zatrzymuje ręce, zaraz podnosi wzrok |
| Liczba osób na klatce startowej | 1 |
| Emocja | uczciwie, z bólem |
| Czy mówi w tym ujęciu | tak — Vera 1,80–3,01 (aktualizacja ECHO-213 r2, data 2026-12-09; było 1,80–2,93) (start: usta zamknięte) |
| Ciągłość | dłonie poza kadrem |
| Dołącz (obrazy z repo) | wynik bloku BV2 `E01_SC10_BAZA_gabinet_Very_w_trakcie.png`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` |
| Plik wyniku | `E01_SC10_UJ11-34_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, a few weeks later, daytime: cold, empty, even light in the room; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: Vera's university office (the same room as in the attached base images of this office; fixed layout): on the LEFT wall framed photographs (their number: base image BV1 = THREE, from shot UJ11-28 on = ONE plus TWO lighter rectangles) and a bookshelf with books; a wooden desk across the middle of the room; exactly ONE plain wooden chair at the right end of the desk (on the room side), empty unless the prompt says otherwise; in the RIGHT wall the door stands fully OPEN, inward, its leaf resting flat against the wall (nobody touches it); free floor from the door to the chair and between the left wall and the desk; exactly ONE open cardboard box (box A) on the left end of the desk, partly filled with books; exactly ONE taped-shut cardboard box (box B) and exactly ONE closed suitcase standing upright on the floor under the left wall. Photographs on the wall show only soft, unrecognisable shapes, no readable faces; book spines unreadable. CHARACTERS: Vera, a woman of about 49 (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, no make-up; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; no jewellery, no glasses. SHOT (START FRAME): close-up of Vera, closer to frontal than before, eyes lowered toward the box below the frame (she will raise them to frame-RIGHT later); hands out of frame. Alone in the frame. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, tears
```

#### Blok 36 — Scena 10, UJ11-35 — Aga podchodzi i siada przy biurku — TRYB KLATEK (start + koniec) — **Decyzje: P3-D1, P3-D5, P3-D12 — BLOKADA (P3-D1); nie generować**

| Pole | Wartość |
|---|---|
| Czas klipu | 6 s |
| Plan | ogólny gabinetu |
| Kamera / kąt | STATYCZNA — TRYB KLATEK (start + koniec) |
| Kto w kadrze i co robi | Aga w progu, Vera przy pudle |
| Liczba osób na klatce startowej | 2 |
| Emocja | napięcie |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | krzesło przy biurku wsunięte → Aga siedzi |
| Dołącz (obrazy z repo) | wynik bloku BV4 `E01_SC10_BAZA_gabinet_Very_z_boku.png`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_sylwetka.jpg` |
| Plik wyniku | `E01_SC10_UJ11-35_start.png` oraz `E01_SC10_UJ11-35_koniec.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, a few weeks later, daytime: cold, empty, even light in the room; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: Vera's university office (the same room as in the attached base images of this office; fixed layout): on the LEFT wall framed photographs (their number: base image BV1 = THREE, from shot UJ11-28 on = ONE plus TWO lighter rectangles) and a bookshelf with books; a wooden desk across the middle of the room; exactly ONE plain wooden chair at the right end of the desk (on the room side), empty unless the prompt says otherwise; in the RIGHT wall the door stands fully OPEN, inward, its leaf resting flat against the wall (nobody touches it); free floor from the door to the chair and between the left wall and the desk; exactly ONE open cardboard box (box A) on the left end of the desk, partly filled with books; exactly ONE taped-shut cardboard box (box B) and exactly ONE closed suitcase standing upright on the floor under the left wall. Photographs on the wall show only soft, unrecognisable shapes, no readable faces; book spines unreadable. CHARACTERS: Vera, a woman of about 49 (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, no make-up; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; no jewellery, no glasses. And Aga, a 19-year-old young woman (the same young woman as in the attached Aga P3 images, same face): soft jaw, large dark-brown eyes under straight dark eyebrows, small straight nose, calm lips, fair skin; dark-brown chin-length bob with a side parting; a loose taupe (grey-brown) crew-neck sweater, blue jeans, white sneakers; no jewellery. SHOT (START FRAME): wide shot of the office from the side of the desk: Vera frame-LEFT standing at box A, looking frame-RIGHT at Aga; Aga stands in the open doorway at the frame-RIGHT edge; the empty chair pushed in at the right end of the desk; free floor between the door and the chair. RULES: EXACTLY TWO people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, person passing through the desk, chair moved by itself, head bow
```

Prompt — klatka końcowa (wklej jako osobną wiadomość po akceptacji startu; dołącz wynik `E01_SC10_UJ11-35_start.png` oraz te same pliki):
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, a few weeks later, daytime: cold, empty, even light in the room; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: Vera's university office (the same room as in the attached base images of this office; fixed layout): on the LEFT wall framed photographs (their number: base image BV1 = THREE, from shot UJ11-28 on = ONE plus TWO lighter rectangles) and a bookshelf with books; a wooden desk across the middle of the room; exactly ONE plain wooden chair at the right end of the desk (on the room side), empty unless the prompt says otherwise; in the RIGHT wall the door stands fully OPEN, inward, its leaf resting flat against the wall (nobody touches it); free floor from the door to the chair and between the left wall and the desk; exactly ONE open cardboard box (box A) on the left end of the desk, partly filled with books; exactly ONE taped-shut cardboard box (box B) and exactly ONE closed suitcase standing upright on the floor under the left wall. Photographs on the wall show only soft, unrecognisable shapes, no readable faces; book spines unreadable. CHARACTERS: Vera, a woman of about 49 (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, no make-up; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; no jewellery, no glasses. And Aga, a 19-year-old young woman (the same young woman as in the attached Aga P3 images, same face): soft jaw, large dark-brown eyes under straight dark eyebrows, small straight nose, calm lips, fair skin; dark-brown chin-length bob with a side parting; a loose taupe (grey-brown) crew-neck sweater, blue jeans, white sneakers; no jewellery. SHOT (END FRAME, same camera, same framing, same light): Aga now sits on the chair at the right end of the desk, turned slightly toward frame-LEFT, looking at her mother; the chair pulled a little away from the desk; Vera stands at box A, looking at Aga. The door stays open against the wall. RULES: EXACTLY TWO people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, person passing through the desk, chair moved by itself, head bow
```

#### Blok 37 — Scena 10, UJ11-36 — „Nie musisz uciekać…” — **Decyzje: P3-D1, P3-D12 — BLOKADA (P3-D1); nie generować**

| Pole | Wartość |
|---|---|
| Czas klipu | 12 s |
| Plan | zbliżenie (od piersi) |
| Kamera / kąt | statyczna |
| Kto w kadrze i co robi | Aga siedzi, patrzy w lewo w górę |
| Liczba osób na klatce startowej | 1 |
| Emocja | podniesiony głos |
| Czy mówi w tym ujęciu | tak — Aga 1,00–5,22 (start: usta zamknięte) |
| Ciągłość | dłonie na kolanach |
| Dołącz (obrazy z repo) | wynik bloku BV4 `E01_SC10_BAZA_gabinet_Very_z_boku.png`; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` |
| Plik wyniku | `E01_SC10_UJ11-36_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, a few weeks later, daytime: cold, empty, even light in the room; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: Vera's university office (the same room as in the attached base images of this office; fixed layout): on the LEFT wall framed photographs (their number: base image BV1 = THREE, from shot UJ11-28 on = ONE plus TWO lighter rectangles) and a bookshelf with books; a wooden desk across the middle of the room; exactly ONE plain wooden chair at the right end of the desk (on the room side), empty unless the prompt says otherwise; in the RIGHT wall the door stands fully OPEN, inward, its leaf resting flat against the wall (nobody touches it); free floor from the door to the chair and between the left wall and the desk; exactly ONE open cardboard box (box A) on the left end of the desk, partly filled with books; exactly ONE taped-shut cardboard box (box B) and exactly ONE closed suitcase standing upright on the floor under the left wall. Photographs on the wall show only soft, unrecognisable shapes, no readable faces; book spines unreadable. CHARACTERS: Aga, a 19-year-old young woman (the same young woman as in the attached Aga P3 images, same face): soft jaw, large dark-brown eyes under straight dark eyebrows, small straight nose, calm lips, fair skin; dark-brown chin-length bob with a side parting; a loose taupe (grey-brown) crew-neck sweater, blue jeans, white sneakers; no jewellery. SHOT (START FRAME): close-up of Aga seated, from the chest up, 3/4 view looking frame-LEFT and UP (her mother stands), hands on her knees. Alone in the frame. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, tears, standing
```

#### Blok 38 — Scena 10, UJ11-37 — „Aga.” — **Decyzje: P3-D1, P3-D5, P3-D12 — BLOKADA (P3-D1); nie generować**

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | zbliżony (od pasa) |
| Kamera / kąt | statyczna, niższy kąt (z poziomu siedzącej Agi) |
| Kto w kadrze i co robi | Vera stoi, patrzy w prawo w dół |
| Liczba osób na klatce startowej | 1 |
| Emocja | łagodnie powstrzymuje |
| Czy mówi w tym ujęciu | tak — Vera 1,00–1,50 (aktualizacja ECHO-213, data 2026-12-09; było 1,00–1,51) (start: usta zamknięte) |
| Ciągłość | — |
| Dołącz (obrazy z repo) | wynik bloku BV2 `E01_SC10_BAZA_gabinet_Very_w_trakcie.png`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` |
| Plik wyniku | `E01_SC10_UJ11-37_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, a few weeks later, daytime: cold, empty, even light in the room; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: Vera's university office (the same room as in the attached base images of this office; fixed layout): on the LEFT wall framed photographs (their number: base image BV1 = THREE, from shot UJ11-28 on = ONE plus TWO lighter rectangles) and a bookshelf with books; a wooden desk across the middle of the room; exactly ONE plain wooden chair at the right end of the desk (on the room side), empty unless the prompt says otherwise; in the RIGHT wall the door stands fully OPEN, inward, its leaf resting flat against the wall (nobody touches it); free floor from the door to the chair and between the left wall and the desk; exactly ONE open cardboard box (box A) on the left end of the desk, partly filled with books; exactly ONE taped-shut cardboard box (box B) and exactly ONE closed suitcase standing upright on the floor under the left wall. Photographs on the wall show only soft, unrecognisable shapes, no readable faces; book spines unreadable. CHARACTERS: Vera, a woman of about 49 (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, no make-up; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; no jewellery, no glasses. SHOT (START FRAME): medium close shot of Vera standing, from the waist up, camera low (at the eye level of the seated Aga), looking frame-RIGHT and down. Alone in the frame. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, tears
```

#### Blok 39 — Scena 10, UJ11-38 — „Co?” — **Decyzje: P3-D1, P3-D12 — BLOKADA (P3-D1); nie generować**

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | duże zbliżenie |
| Kamera / kąt | statyczna |
| Kto w kadrze i co robi | Aga, patrzy w lewo w górę |
| Liczba osób na klatce startowej | 1 |
| Emocja | — |
| Czy mówi w tym ujęciu | tak — brak audio (Q-05); klatka może powstać |
| Ciągłość | — |
| Dołącz (obrazy z repo) | `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` |
| Plik wyniku | `E01_SC10_UJ11-38_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, a few weeks later, daytime: cold, empty, even light in the room; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: Vera's university office (the same room as in the attached base images of this office; fixed layout): on the LEFT wall framed photographs (their number: base image BV1 = THREE, from shot UJ11-28 on = ONE plus TWO lighter rectangles) and a bookshelf with books; a wooden desk across the middle of the room; exactly ONE plain wooden chair at the right end of the desk (on the room side), empty unless the prompt says otherwise; in the RIGHT wall the door stands fully OPEN, inward, its leaf resting flat against the wall (nobody touches it); free floor from the door to the chair and between the left wall and the desk; exactly ONE open cardboard box (box A) on the left end of the desk, partly filled with books; exactly ONE taped-shut cardboard box (box B) and exactly ONE closed suitcase standing upright on the floor under the left wall. Photographs on the wall show only soft, unrecognisable shapes, no readable faces; book spines unreadable. CHARACTERS: Aga, a 19-year-old young woman (the same young woman as in the attached Aga P3 images, same face): soft jaw, large dark-brown eyes under straight dark eyebrows, small straight nose, calm lips, fair skin; dark-brown chin-length bob with a side parting; a loose taupe (grey-brown) crew-neck sweater, blue jeans, white sneakers; no jewellery. SHOT (START FRAME): extreme close-up of Aga's face, 3/4 view looking frame-LEFT and UP. Alone in the frame. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, tears
```

#### Blok 40 — Scena 10, UJ11-39 — „Muszę wyjechać…” — **Decyzje: P3-D1, P3-D5, P3-D12 — BLOKADA (P3-D1); nie generować**

| Pole | Wartość |
|---|---|
| Czas klipu | 10 s |
| Plan | średni (od pasa) |
| Kamera / kąt | statyczna |
| Kto w kadrze i co robi | Vera przy biurku, dłonie na blacie obok pudła |
| Liczba osób na klatce startowej | 1 |
| Emocja | cicho, stanowczo, łamie się |
| Czy mówi w tym ujęciu | tak — Vera 1,00–8,47 (start: usta zamknięte) |
| Ciągłość | dłonie oparte o biurko |
| Dołącz (obrazy z repo) | wynik bloku BV2 `E01_SC10_BAZA_gabinet_Very_w_trakcie.png`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` |
| Plik wyniku | `E01_SC10_UJ11-39_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, a few weeks later, daytime: cold, empty, even light in the room; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: Vera's university office (the same room as in the attached base images of this office; fixed layout): on the LEFT wall framed photographs (their number: base image BV1 = THREE, from shot UJ11-28 on = ONE plus TWO lighter rectangles) and a bookshelf with books; a wooden desk across the middle of the room; exactly ONE plain wooden chair at the right end of the desk (on the room side), empty unless the prompt says otherwise; in the RIGHT wall the door stands fully OPEN, inward, its leaf resting flat against the wall (nobody touches it); free floor from the door to the chair and between the left wall and the desk; exactly ONE open cardboard box (box A) on the left end of the desk, partly filled with books; exactly ONE taped-shut cardboard box (box B) and exactly ONE closed suitcase standing upright on the floor under the left wall. Photographs on the wall show only soft, unrecognisable shapes, no readable faces; book spines unreadable. CHARACTERS: Vera, a woman of about 49 (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, no make-up; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; no jewellery, no glasses. SHOT (START FRAME): medium shot of Vera at the desk from the waist up, 3/4 view, both hands resting on the desk next to box A, looking frame-RIGHT (at her daughter, off-frame). Alone in the frame. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, tears
```

#### Blok 41 — Scena 10, UJ11-40 — Aga patrzy na matkę — **Decyzje: P3-D1, P3-D5, P3-D12 — BLOKADA (P3-D1); nie generować**

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | zbliżony dwójki z boku |
| Kamera / kąt | statyczna |
| Kto w kadrze i co robi | Vera stoi przy biurku, Aga siedzi |
| Liczba osób na klatce startowej | 2 |
| Emocja | długie spojrzenie |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | biurko między nimi |
| Dołącz (obrazy z repo) | wynik bloku BV4 `E01_SC10_BAZA_gabinet_Very_z_boku.png`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_glowny.jpg` |
| Plik wyniku | `E01_SC10_UJ11-40_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, a few weeks later, daytime: cold, empty, even light in the room; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: Vera's university office (the same room as in the attached base images of this office; fixed layout): on the LEFT wall framed photographs (their number: base image BV1 = THREE, from shot UJ11-28 on = ONE plus TWO lighter rectangles) and a bookshelf with books; a wooden desk across the middle of the room; exactly ONE plain wooden chair at the right end of the desk (on the room side), empty unless the prompt says otherwise; in the RIGHT wall the door stands fully OPEN, inward, its leaf resting flat against the wall (nobody touches it); free floor from the door to the chair and between the left wall and the desk; exactly ONE open cardboard box (box A) on the left end of the desk, partly filled with books; exactly ONE taped-shut cardboard box (box B) and exactly ONE closed suitcase standing upright on the floor under the left wall. Photographs on the wall show only soft, unrecognisable shapes, no readable faces; book spines unreadable. CHARACTERS: Vera, a woman of about 49 (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, no make-up; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; no jewellery, no glasses. And Aga, a 19-year-old young woman (the same young woman as in the attached Aga P3 images, same face): soft jaw, large dark-brown eyes under straight dark eyebrows, small straight nose, calm lips, fair skin; dark-brown chin-length bob with a side parting; a loose taupe (grey-brown) crew-neck sweater, blue jeans, white sneakers; no jewellery. SHOT (START FRAME): medium close two-shot from the side (waist up): Vera frame-LEFT standing at the desk, looking down at box A; Aga frame-RIGHT seated on the chair, looking at her mother for a long moment; the desk between them. RULES: EXACTLY TWO people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, tears
```

#### Blok 42 — Scena 10, UJ11-41 — „Wrócisz?” — **Decyzje: P3-D1, P3-D12 — BLOKADA (P3-D1); nie generować**

| Pole | Wartość |
|---|---|
| Czas klipu | 6 s |
| Plan | zbliżenie |
| Kamera / kąt | statyczna |
| Kto w kadrze i co robi | Aga siedzi, patrzy w lewo w górę |
| Liczba osób na klatce startowej | 1 |
| Emocja | bardzo cicho, bezbronnie |
| Czy mówi w tym ujęciu | tak — Aga 1,00–1,82 (aktualizacja ECHO-213 r2, data 2026-12-09; było 1,00–1,70) (start: usta zamknięte) |
| Ciągłość | — |
| Dołącz (obrazy z repo) | `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` |
| Plik wyniku | `E01_SC10_UJ11-41_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, a few weeks later, daytime: cold, empty, even light in the room; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: Vera's university office (the same room as in the attached base images of this office; fixed layout): on the LEFT wall framed photographs (their number: base image BV1 = THREE, from shot UJ11-28 on = ONE plus TWO lighter rectangles) and a bookshelf with books; a wooden desk across the middle of the room; exactly ONE plain wooden chair at the right end of the desk (on the room side), empty unless the prompt says otherwise; in the RIGHT wall the door stands fully OPEN, inward, its leaf resting flat against the wall (nobody touches it); free floor from the door to the chair and between the left wall and the desk; exactly ONE open cardboard box (box A) on the left end of the desk, partly filled with books; exactly ONE taped-shut cardboard box (box B) and exactly ONE closed suitcase standing upright on the floor under the left wall. Photographs on the wall show only soft, unrecognisable shapes, no readable faces; book spines unreadable. CHARACTERS: Aga, a 19-year-old young woman (the same young woman as in the attached Aga P3 images, same face): soft jaw, large dark-brown eyes under straight dark eyebrows, small straight nose, calm lips, fair skin; dark-brown chin-length bob with a side parting; a loose taupe (grey-brown) crew-neck sweater, blue jeans, white sneakers; no jewellery. SHOT (START FRAME): close-up of Aga seated, 3/4 view looking frame-LEFT and UP. Alone in the frame. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, tears
```

#### Blok 43 — Scena 10, UJ11-42 — „Zadzwonię, kiedy dojadę.” — **Decyzje: P3-D1, P3-D5, P3-D12 — BLOKADA (P3-D1); nie generować**

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s |
| Plan | zbliżenie |
| Kamera / kąt | statyczna |
| Kto w kadrze i co robi | Vera patrzy w prawo na córkę, potem odwraca się do pudła |
| Liczba osób na klatce startowej | 1 |
| Emocja | wymijająco |
| Czy mówi w tym ujęciu | tak — Vera 3,00–4,62 (aktualizacja ECHO-213, data 2026-12-09; było 3,00–4,65) (start: usta zamknięte) |
| Ciągłość | — |
| Dołącz (obrazy z repo) | `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` |
| Plik wyniku | `E01_SC10_UJ11-42_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, a few weeks later, daytime: cold, empty, even light in the room; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: Vera's university office (the same room as in the attached base images of this office; fixed layout): on the LEFT wall framed photographs (their number: base image BV1 = THREE, from shot UJ11-28 on = ONE plus TWO lighter rectangles) and a bookshelf with books; a wooden desk across the middle of the room; exactly ONE plain wooden chair at the right end of the desk (on the room side), empty unless the prompt says otherwise; in the RIGHT wall the door stands fully OPEN, inward, its leaf resting flat against the wall (nobody touches it); free floor from the door to the chair and between the left wall and the desk; exactly ONE open cardboard box (box A) on the left end of the desk, partly filled with books; exactly ONE taped-shut cardboard box (box B) and exactly ONE closed suitcase standing upright on the floor under the left wall. Photographs on the wall show only soft, unrecognisable shapes, no readable faces; book spines unreadable. CHARACTERS: Vera, a woman of about 49 (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, no make-up; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; no jewellery, no glasses. SHOT (START FRAME): close-up of Vera, 3/4 view, looking frame-RIGHT at her daughter (off-frame), silent. Alone in the frame. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, tears, head bow
```

#### Blok 44 — Scena 10, UJ11-43 — cisza: to nie jest odpowiedź — **Decyzje: P3-D1, P3-D5, P3-D12 — BLOKADA (P3-D1); nie generować**

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | zbliżony dwójki z boku |
| Kamera / kąt | statyczna, wyżej niż UJ11-40 |
| Kto w kadrze i co robi | Vera odwrócona do pudła, Aga siedzi i patrzy |
| Liczba osób na klatce startowej | 2 |
| Emocja | cisza |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | dłonie Very na brzegu pudła |
| Dołącz (obrazy z repo) | wynik bloku BV4 `E01_SC10_BAZA_gabinet_Very_z_boku.png`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_glowny.jpg` |
| Plik wyniku | `E01_SC10_UJ11-43_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, a few weeks later, daytime: cold, empty, even light in the room; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: Vera's university office (the same room as in the attached base images of this office; fixed layout): on the LEFT wall framed photographs (their number: base image BV1 = THREE, from shot UJ11-28 on = ONE plus TWO lighter rectangles) and a bookshelf with books; a wooden desk across the middle of the room; exactly ONE plain wooden chair at the right end of the desk (on the room side), empty unless the prompt says otherwise; in the RIGHT wall the door stands fully OPEN, inward, its leaf resting flat against the wall (nobody touches it); free floor from the door to the chair and between the left wall and the desk; exactly ONE open cardboard box (box A) on the left end of the desk, partly filled with books; exactly ONE taped-shut cardboard box (box B) and exactly ONE closed suitcase standing upright on the floor under the left wall. Photographs on the wall show only soft, unrecognisable shapes, no readable faces; book spines unreadable. CHARACTERS: Vera, a woman of about 49 (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, no make-up; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; no jewellery, no glasses. And Aga, a 19-year-old young woman (the same young woman as in the attached Aga P3 images, same face): soft jaw, large dark-brown eyes under straight dark eyebrows, small straight nose, calm lips, fair skin; dark-brown chin-length bob with a side parting; a loose taupe (grey-brown) crew-neck sweater, blue jeans, white sneakers; no jewellery. SHOT (START FRAME): medium close two-shot from the side, camera higher than in the previous two-shot: Vera frame-LEFT turned toward box A, both hands on the edge of the box; Aga frame-RIGHT seated, looking at her. RULES: EXACTLY TWO people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, tears
```

#### Blok 45 — Scena 10, UJ11-44 — Vera wraca do pakowania, Aga patrzy — **Decyzje: P3-D1, P3-D5, P3-D12 — BLOKADA (P3-D1); nie generować**

| Pole | Wartość |
|---|---|
| Czas klipu | 6 s |
| Plan | ogólny gabinetu |
| Kamera / kąt | statyczna (w klipie bardzo wolny odjazd) |
| Kto w kadrze i co robi | Vera przy półce, Aga na krześle |
| Liczba osób na klatce startowej | 2 |
| Emocja | koniec bloku |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | 2 pudła i 1 walizka w kadrze; pudło A prawie pełne |
| Dołącz (obrazy z repo) | wynik bloku BV2 `E01_SC10_BAZA_gabinet_Very_w_trakcie.png`; wynik bloku BV4 `E01_SC10_BAZA_gabinet_Very_z_boku.png`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_glowny.jpg` |
| Plik wyniku | `E01_SC10_UJ11-44_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 15 years ago, a few weeks later, daytime: cold, empty, even light in the room; colour grade slightly faded and desaturated, like the other flashback scenes of this series. LOCATION: Vera's university office (the same room as in the attached base images of this office; fixed layout): on the LEFT wall framed photographs (their number: base image BV1 = THREE, from shot UJ11-28 on = ONE plus TWO lighter rectangles) and a bookshelf with books; a wooden desk across the middle of the room; exactly ONE plain wooden chair at the right end of the desk (on the room side), empty unless the prompt says otherwise; in the RIGHT wall the door stands fully OPEN, inward, its leaf resting flat against the wall (nobody touches it); free floor from the door to the chair and between the left wall and the desk; exactly ONE open cardboard box (box A) on the left end of the desk, partly filled with books; exactly ONE taped-shut cardboard box (box B) and exactly ONE closed suitcase standing upright on the floor under the left wall. Photographs on the wall show only soft, unrecognisable shapes, no readable faces; book spines unreadable. CHARACTERS: Vera, a woman of about 49 (the same woman as in the attached Vera P3 images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, fine lines at the eyes, no make-up; light-blond hair with grey strands, pinned up in a neat low bun; a black tailored blazer over a cream blouse with a round neckline, black trousers, black flats; no jewellery, no glasses. And Aga, a 19-year-old young woman (the same young woman as in the attached Aga P3 images, same face): soft jaw, large dark-brown eyes under straight dark eyebrows, small straight nose, calm lips, fair skin; dark-brown chin-length bob with a side parting; a loose taupe (grey-brown) crew-neck sweater, blue jeans, white sneakers; no jewellery. SHOT (START FRAME): wide shot of the office (the 'in progress' state): Vera frame-LEFT at the bookshelf next to box A, her RIGHT hand on a book on the shelf; Aga frame-RIGHT seated on the chair at the right end of the desk, looking at her mother; box B and the suitcase under the left wall; the open door at the right; box A almost full. RULES: EXACTLY TWO people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together. Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Nobody looks at the camera. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture and doors are solid, nobody passes through them. No text, letters, numbers, logos, watermarks or captions anywhere (papers, book spines and signs unreadable). Static camera, no motion blur.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, third box, second suitcase, readable titles
```


## 6. Otwarte decyzje wpływające na obraz (z wariantem domyślnym użytym w promptach)

Numeracja P3-D… dotyczy tylko sceny 10 i jest niezależna od numerów D… briefu sc. 7–8 (np. P3-D2 to nie D2 sc. 7–8). **P3-D8, P3-D9, P3-D10 są nieużywane** (luka w numeracji; żadna decyzja nie ma tych numerów). Kolumna „Bloki” to macierz z treści promptów (nagłówki bloków w sek. 5); ta sama macierz jest w karcie (A0.4 pkt 10), w analizie (sek. 8) i w instrukcji czatu (krok 5).

**Co robić bez decyzji:** P3-D1 — BLOKADA, nie generować; P3-D2 — czekać na słowo właściciela; każda inna decyzja — generuj wariant domyślny z kolumny „Wariant domyślny” i oznacz plik `_DOMYSLNY`.

| Nr | Decyzja | Co mówią źródła | Wariant domyślny w promptach | Bloki / ujęcia |
|---|---|---|---|---|
| P3-D1 | **Gabinet Very: zgoda na nową referencję lokacji** | brak referencji w `media/referencje/miejsca/`; karta sek. 5 pkt 3 planuje 4 obrazy (nazwa robocza `M25_UW_GABINET_VERY`); R02 i A05 wymieniają gabinet Very tylko z nazwy (A05 SL-UW-04: „puste miejsca po zdjęciach i książkach, pudełka”); tylna ściana i źródło światła nieopisane | **BLOKADA** — czat nie generuje BV1–BV4 ani bloków 27–45; prompty są gotowe (tylna ściana: gładka, bez okna — PROPOZYCJA) | BV1–BV4; bloki 27–45 (UJ11-26…44, 19 ujęć) |
| P3-D2 | **Ciągłość kuchni sc. 7 → sc. 10** | ta sama kuchnia M10; brief sc. 7–8: obraz bazowy odbity w lustrze (D5), 3 krzesła, kuchenka elektryczna; karta P3: widoki M10 bez odbicia, 4 krzesła, mapa sek. 1 | geometria i liczby karty P3 (bez odbicia, 4 krzesła); **bloki czekają na słowo właściciela** | K1–K3; bloki 5–26 (UJ11-05…25, 22 ujęcia) |
| P3-D3 | Które drzwi to gabinet Marka | karta P3: „drugie drzwi po prawej”; karta P1: „ostatnie drzwi z prawej”; ECHO-142: „pierwsze z prawej” na fragmencie ściany z 4 drzwiami; A05 SL-UW-02: „ostatnie drzwi” | drugie drzwi po prawej licząc od kamery (jak karta P3) | bloki 1, 3, 4 (UJ11-01, -03, -04; drzwi Marka w opisie korytarza) |
| P3-D4 | Gabinet Marka po 25 latach bez zmian | karta sek. 1: „proponuję tak”; A05 SL-UW-02: ta sama pozycja biurka i okna | bez zmian (M04 + klatki sceny 5) | blok 2 (UJ11-02) |
| P3-D5 | Kolor włosów Very w P3 | R01 6.5.4: rozbieżność RZ-10 (Q-05 otwarte): „ciemniejsze z pierwszą siwizną” vs „jasne”; referencja `VERA_P3_49` = jasne z siwizną | jak referencja | bloki 1, 3, 4, 5, 6, 7, 9, 11, 13, 15, 16, 17, 18, 20, 23, 24, 27, 28, 31, 33, 35, 36, 38, 40, 41, 43, 44, 45 (28 bloków z opisem Very) |
| P3-D6 | Strój Dąbrowskiego w P3 | R01: rozbieżność RZ-09 (Q-07 otwarte): sweter akademicki vs garnitur | jak referencja (granatowy sweter w serek) | bloki 2, 17, 19, 21, 22, 25 (UJ11-02, -16, -18, -20, -21, -24) |
| P3-D7 | Język kwestii w gabinecie (K14–K25) | scenariusz: „po norwesku — napisy polskie”; nagrania po polsku; Q-05 / B-123 | nie dotyczy obrazu (usta zamknięte na klatkach) | — (wpływa na audio UJ11-29…42) |
| P3-D11 | Kuchenka gazowa czy elektryczna | karta P3 UJ11-08a: „mały niebieski płomień” (gaz), M10 `widok_E` — palniki gazowe; brief sc. 7–8 sek. 4.2 (z M10 `glowny`, płyty grzejne): „kuchenka elektryczna” | **elektryczna** (ciągłość ze sc. 7–8); w UJ11-08a/-08b zamiast płomienia: pokrętło przekręcone, płyta włączona, bez płomienia | K1–K3; bloki 5–26 (kuchenka jest w opisie miejsca każdego promptu kuchni) |
| P3-D12 | Liczba ramek na ścianie gabinetu Very | karta: „kilka ramek” (UJ11-26), po UJ11-27 „ściana prawie pusta”; ECHO-182 wymaga liczby | UJ11-26 (BV1): 3 ramki, bez pustych miejsc; UJ11-27 zdejmuje jedną; od UJ11-28 (BV2): 1 ramka + 2 jaśniejsze prostokąty (PROPOZYCJA; źródła: karta sek. 3, plan UJ11 PK8, A05 SL-UW-04) | BV1–BV4; bloki 27–45 (ramki są w opisie miejsca każdego promptu gabinetu; w ramach BLOKADY P3-D1) |
| P3-D13 | Ścierka po przeniesieniu garnka | karta UJ11-08b: Aga niesie garnek przez ścierkę; gdzie ścierka potem — karta milczy | leży złożona na stole obok garnka | blok 9 (koniec), bloki 12, 16 (UJ11-08b, -11, -15; garnek na podstawce w kadrze) |
| P3-D14 | UJ11-27: jak pokazać zdjęcie „tyłem do kamery” | karta: „zdjęcie odwrócone tyłem do kamery — treść nieznana (LK-03)”, ale na starcie wisi na ścianie | kamera ostro z boku wzdłuż ściany, widać brzeg i tył ramki (interpretacja) | blok 28 (w ramach BLOKADY P3-D1) |
| D2 (sc. 7–8) | Wiek małej Agi | nie dotyczy tej sceny (Aga ma 19 lat); jeśli D2 przyjmie 6–7 lat w scenie 7, Aga w scenie 10 miałaby ok. 20–21 lat zamiast 19 — wtedy do sprawdzenia napis i scenariusz, referencja P3 bez zmian | `AGA_P3_19_*` | — |

## 7. Nazwy plików i co odesłać

- **Wzór nazwy:** `E01_SC10_<oznaczenie ujęcia>_<start|koniec>.png`, np. `E01_SC10_UJ11-03_start.png`, `E01_SC10_UJ11-08a_start.png`, `E01_SC10_UJ11-08b_koniec.png`, `E01_SC10_UJ11-35_koniec.png`. Obrazy bazowe: `E01_SC10_BAZA_kuchnia_wieczor_E.png`, `E01_SC10_BAZA_kuchnia_wieczor_N.png`, `E01_SC10_BAZA_kuchnia_noc_W.png`, `E01_SC10_BAZA_gabinet_Very_przed.png`, `E01_SC10_BAZA_gabinet_Very_w_trakcie.png`, `E01_SC10_BAZA_gabinet_Very_drzwi.png`, `E01_SC10_BAZA_gabinet_Very_z_boku.png`.
- Numer sceny w nazwie = numer w filmie (10); oznaczenie ujęcia = dawne (`UJ11-…`), bo tak działają karty i montaż (`NUMERACJA_SCEN_E01.md`).
- **Format:** PNG, 16:9, bez pasów i ramek.
- **Gdzie:** `media/grafika_wyniki/E01_sc10/` — obraz i obok raport weryfikacji tej samej nazwy `.md` (wzór: `media/grafika_wyniki/E01_sc7_sc8/`).
- **Komplet:** 7 bazowych + 45 startowych + 2 końcowe = 54 obrazy; bez decyzji P3-D1 i P3-D2 — 4 startowe (bloki 1–4) w wariancie domyślnym, z dopiskiem `_DOMYSLNY` przed `.png` (np. `E01_SC10_UJ11-01_start_DOMYSLNY.png`); po decyzji zgodnej z wariantem domyślnym dopisek się usuwa. Pliki przechodzą wewnętrzną kontrolę (Evaluator wg `docs/produkcja/CHECKLISTY_KONTROLI_E01.md`, potem Final Control) przed jakimkolwiek wideo (ECHO-155, ECHO-215, ECHO-216); uwagi wracają przez `media/grafika_brief/REJESTR_UWAG_WIDEO_DO_KLATEK.md` (ECHO-217).

## 8. Źródła tego briefu

- `docs/produkcja/wideo/KARTY_UJEC_P3.md` (A0 z A0.3–A0.4, sek. 1–5) i `docs/produkcja/wideo/ANALIZA_gotowosci_scena10_P3.md`.
- `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md` — SCENA 10 (blok przeszłości 3), po ECHO-209/210.
- `docs/produkcja/NUMERACJA_SCEN_E01.md`.
- `autobot/DECYZJE.md` — ECHO-073…075, -081 (styl), -138, -142 (drzwi korytarza), -150, -152 (napis, epoka), -155, -182 (rekwizyty), -190 (bez ukłonów), -201, -202 (grafika poza repo), -209, -210, -215…-217 (weryfikacja klatek i rejestr uwag).
- `docs/produkcja/referencje/R01_postacie_E01_anime_spec.md` (6.5.4 Vera 49, wariant Dąbrowskiego ok. 55 l., 6.7.2 Aga 19, 6.21.1 doktorantka), `docs/produkcja/referencje/R02_miejsca_E01_sc1-10_anime_spec.md`, `docs/produkcja/pakiet/A05_biblia_lokacji.md` (SL-UW-01…05), `docs/produkcja/pakiet/A02_przewodnik_wizualny.md` (format).
- `docs/produkcja/REJESTR_BLEDOW_E01.md`, `docs/produkcja/CHECKLISTY_KONTROLI_E01.md`; oceny `docs/produkcja/grafika/OCENA_BRIEF_GRAFIKI_sc7_sc8_r1.md`, `_r2.md` (STYL tylko styl, „head bow”, „whole frame”, spójne listy decyzji, referencje luzem w repo).
- Wzór struktury: `docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc7_sc8.md`.
