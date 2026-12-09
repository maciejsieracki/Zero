# Brief grafiki E01 — sceny 7 i 8: klatki startowe do wklejenia w czat generujący obrazy

Plik dla zewnętrznego systemu generowania obrazów (czat, bez dostępu do repozytorium). Właściciel wkleja go po kawałku i ręcznie dołącza obrazy referencyjne. Ten plik nic nie generuje i nic nie kosztuje. Grafika w repozytorium jest wstrzymana (ECHO-201, ECHO-202): generacja odbywa się wyłącznie poza repozytorium, z decyzji właściciela.

- **Sceny (numery w filmie):** scena 7 = dawny blok P2 (oznaczenia ujęć `UJ8-…`, karta `KARTY_UJEC_P2.md`); scena 8 = dawna scena 6 (oznaczenia `UJ9-…`, karta `KARTY_UJEC_scena6.md`) — wg `docs/produkcja/NUMERACJA_SCEN_E01.md`.
- **Liczba ujęć w kartach:** scena 7 — 29 (UJ8-01…30, z czego UJ8-05/06 to jeden klip), scena 8 — 16 (UJ9-01…17, z czego UJ9-11/12 to jeden klip); razem **45**. Każde ujęcie ma tu jeden prompt klatki startowej (45 promptów). Ujęcia w trybie klatek (start + koniec) mają dodatkowo prompt klatki końcowej (9). Przed nimi [było: 4 obrazy bazowe miejsc (B1–B4) → jest (ECHO-224): 2 obrazy bazowe (B1, B2); B3 i B4 usunięte; ECHO-239: było B2 → jest: baza kuchni `M10_mirrored.png` wg paczki poprawek 01 §0.6, B2 zastąpiony] obrazy bazowe miejsc, których wymagają karty ujęć.
- **Stan źródeł:** karty ujęć sc. 7 i 8 (sek. A0 nadrzędna), analizy gotowości obu scen, scenariusz E01 po ECHO-209, decyzje do ECHO-214. Okna ust podane przy ujęciach pochodzą z tabel A0.3 kart (pomiar 2026-12-07); dokładne okna z finalnego audio dojdą do kart wg ECHO-213 — klatek startowych to nie zmienia, bo każda klatka startowa ma usta zamknięte (rejestr B-113, checklista K-17). **Aktualizacja ECHO-213, 2026-12-09:** dokładne okna z finalnego audio (sc. 7 v6, sc. 8 v3, pomiar sygnału) są w kartach (A0.4) i w `docs/produkcja/audio/OKNA_UST_sc7_sc8.md`; przy ujęciach poniżej dopisane jako „→ jest”.

## 0. Instrukcja dla właściciela (jak tego użyć)

1. Otwórz nowy czat. Wklej **cały blok z sekcji 1 („WKLEJ NAJPIERW”)** i dołącz do tej samej wiadomości obrazy postaci i miejsc wymienione pod blokiem. Czat ma tylko potwierdzić, że zrozumiał, i czekać.
2. Potem wklejaj bloki z sekcji 5. **Kolejność i listę bloków do zrobienia podaje wyłącznie `media/grafika_brief/INSTRUKCJA_DLA_CZATU.md`, krok 4** (tam: baza B1, `M10_mirrored.png` wg paczki poprawek 01 §0.6, eksporty, paczka poprawek 01, tabela A). **Bloków z tabeli B instrukcji** (wstrzymanych, PRZYJĘTYCH, „W PACZCE POPRAWEK 01”, ZASTĄPIONYCH) **nie wklejaj z tego briefu.** Przy każdym bloku dołącz pliki z listy „Dołącz”. Do jednej wiadomości wklej jeden blok (prompt + negative prompt). [INSTRUKCJA-sc8-SPOJNOSC r5 (c): było „bloki z sekcji 5 po kolei (B1, potem ujęcia od 1 do 45 …)” → jest: kolejność tylko z instrukcji, krok 4.]
3. Po każdym obrazie oceń go (lista kontrolna w sekcji 2.4). Jeśli jest dobry — zapisz pod nazwą podaną w bloku i napisz „dalej”. Jeśli nie — napisz, co poprawić (czat ma poprawić tylko to miejsce).
4. **Proporcje kadru trzeba podać czatowi wprost:** każdy prompt zawiera „landscape 16:9 widescreen (target 1920x1080)”. Jeśli czat odda obraz w innych proporcjach (np. kwadrat albo 3:2), poproś o 16:9 jeszcze raz; nie przyjmuj obrazu z czarnymi pasami ani ramką (B-103, K-14).
5. Ujęcia oznaczone **WSTRZYMANE** (tabela B instrukcji) nie są do wklejania z briefu; nagłówek każdego z nich mówi, na co czeka albo skąd powstaje (np. mała Aga — ECHO-223, D2 rozstrzygnięte, sekcja 6) [r5 (c): było „generuj dopiero po akceptacji obrazu wzorcowego małej Agi (ECHO-223; D2 rozstrzygnięte; sekcja 6)”; D6B r2, uzupełnienie: było „Ujęcia oznaczone **WSTRZYMANE (mała Aga)** generuj dopiero po decyzji D2 (sekcja 6).”].
6. Na koniec odeślij pliki zgodnie z sekcją 7 i wklej odpowiedź czatu (lista plików) do rozmowy z orkiestratorem.

## 1. WKLEJ NAJPIERW (instrukcja dla czatu)

**Paczka plików:** `media/grafika_brief/E01_sc7_sc8_referencje.zip` — folder `STYL/` (klatki z gotowych scen 5 i 6), wszystkie referencje postaci i miejsc pod tymi samymi ścieżkami co w briefie oraz `INDEKS.txt` (który plik do którego bloku).

**Wariant bez ręcznego dołączania (czat sam pobiera z GitHuba):** instrukcja krok po kroku z pełnymi adresami plików — `media/grafika_brief/INSTRUKCJA_DLA_CZATU.md`.

Najpierw załącz 12 obrazów z folderu `STYL/` z paczki jako wzorzec stylu, w dwóch wiadomościach po 6 obrazów (pierwsza: 6 plików `STYL_sc05_*`, druga: 6 plików `STYL_sc06_*`), każda z dopiskiem „style reference, wait”. Klatki STYL są wzorem wyłącznie stylu rysunku, światła i koloru, NIE twarzy ani wieku (Vera ma na nich 24 lata, Dąbrowski 30); twarze i wiek bierze się tylko z referencji postaci. Otwarte usta i rekwizyty widoczne na klatkach STYL (np. smartfon przy uchu Marty) nie są wzorem. Potem wklej blok poniżej.

Dołącz do tej wiadomości (jako obrazy): `media/referencje/postacie/VERA_P2_35_glowny.jpg`, `media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg`, `media/referencje/postacie/MARTA_38_glowny.jpg`, `media/referencje/postacie/TOMEK_35_glowny.jpg`, `media/referencje/postacie/DYZURNA_30_glowny.jpg`, `media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg`, `M10_mirrored.png` (przygotowany wg `INSTRUKCJA_DLA_CZATU.md`, krok 4 pkt 3 = paczka poprawek 01 §0.6; nie dołączaj oryginału M10) [r6: było `media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_glowny.jpg`], `media/referencje/miejsca/M02_PSE_SALA_PL_popoludnie_v6.jpg`, `media/referencje/miejsca/REF_sala_pelna_FINAL_do_akceptacji.jpg` (plansza pełnej sali, przyjęta jako baza sc. 8 — ECHO-225), `media/scena5/klatki/UJ7-01_start_v5.jpg` (puste stanowisko obok Marty z telefonem biurkowym — ECHO-224). Jeśli czat przyjmuje mniej obrazów w jednej wiadomości, dołącz je w kilku wiadomościach z dopiskiem „reference, wait”.

```text
First I attach the images from the STYL folder: they are frames from finished scenes of this series and they are the
style reference for every image you make, ONLY for the drawing style, light and colour (line art, shading, palette).
They are NOT a reference for faces or age: in them Vera is 24 and Dabrowski is 30. Faces and ages come only from the
character reference images. Open mouths and props seen in the STYL frames (for example a smartphone at the ear) are not
a pattern to copy.
You are helping me produce START FRAMES (single still images) for an animated mini-series. Each frame is the first
frame of a short video clip that will be animated later by a separate video generator, so every image must be a clean,
calm, consistent film frame.

PROJECT: an anime mini-series, episode E01. You will make the frames for two scenes:
- Scene 7: Warsaw, about 29 years ago. Late evening in a university laboratory (Vera, about 35, and Marek, about 41,
  work at a green blackboard), then a family kitchen on a different day (Vera, Marek and their small daughter Aga).
- Scene 8: present day, Warsaw, late afternoon, a power-grid dispatch control room (Marta, 38; Tomek, 35; a duty
  officer, about 30; many seated operators in the background).

STYLE (always): modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime
background art like a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look.
Keep exactly the drawing style, faces, hair and clothes of the reference images I attach.

FORMAT (always): landscape 16:9 widescreen, target 1920x1080, full frame. No black bars, no borders, no panel frames,
no speech bubbles. If you cannot make 16:9, tell me instead of adding bars.

RULES (always, in every image):
1. No text anywhere: no letters, numbers, logos, watermarks, captions. Blackboards show only abstract boxes and arrows;
   papers, screens, keyboards and phone buttons are unreadable.
2. Exactly the number of people I give, each person appears only once; nobody close to the camera; no shoulder or head
   in the foreground; background people never look like the main characters.
3. Mouths closed (lips together) unless the prompt says otherwise.
4. Five fingers on each hand, no extra hands or limbs; furniture is solid.
5. Nobody bows (the story takes place in Poland and Norway, not in Asia).
6. Left and right are always FRAME-left / FRAME-right (the viewer's left and right).
7. Props: exactly the counts I give; same props, same hands, same places as I describe.
8. Static camera; no motion blur.

WORKFLOW: I will send one numbered block at a time with the files to attach. Generate exactly ONE image per message.
Under the image write the file name given in the block (for example E01_SC07_UJ8-03_start.png) and one line saying
what, if anything, differs from the prompt. Then WAIT for my word "dalej" (= next) before doing anything else.
If I ask for a fix, change only what I point out and keep everything else identical.
Reply now only with: "Ready. Waiting for block B1." 
```

## 2. Styl, format, paleta, światło i zakazy (dla właściciela)

### 2.1 Styl
- **Anime / manga japońska**, styl zaakceptowany przez właściciela na próbce (ECHO-074, ECHO-075); cała produkcja w tym stylu (ECHO-081: „Robimy wszystko w stylu anime japońskiego”; ECHO-073: anime pierwsze). Wariant realistyczny odłożony (ECHO-059 — dwa style rozpisane, wybór później; produkowany jest anime).
- Blok stylu z referencji postaci: „modern Japanese anime and manga style, clean line art, soft cel shading … natural semi-realistic proportions and muted natural colors” (`docs/produkcja/referencje/R01_postacie_E01_anime_spec.md` sek. 2); tła: „detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9” (`R02_miejsca_E01_sc1-10_anime_spec.md`). Wzorzec wyglądu: gotowe sceny 0–6 w `media/E01_ADAM_sceny_finalne/` (np. `E01_SCENA05_ADAM_UW_Vera_i_Dabrowski_v7.mp4`, `E01_SCENA06_ADAM_PSE_Marta_i_Karolina_v5.mp4`) i zaakceptowane klatki sceny 6 w `media/scena5/klatki/`.

### 2.2 Format
- **Proporcje 16:9, pełny kadr, bez czarnych pasów i ramek** (A02 sek. 1: klatki przygotowuje się w 16:9; rejestr B-103; checklista K-14). Rozdzielczość docelowa: 1920×1080 (A02 sek. 1 — założenie robocze); zaakceptowane klatki sceny 6 mają 1708×960. Każdy prompt mówi to wprost.
- Jeden obraz = jedna klatka startowa (albo końcowa) jednego klipu; kamera w klatce statyczna (karty ujęć).

### 2.3 Paleta i światło
| Miejsce | Pora | Światło i paleta | Źródło |
|---|---|---|---|
| Laboratorium UW (sc. 7) | późny wieczór, noc za oknami | tylko ciepłe lampki biurkowe, bez górnych świetlówek; ciemne okna ze światłami miasta | karta P2 sek. 1; scenariusz L1256 |
| Kuchnia (sc. 7) | „inny dzień”, w oknie dzień | ciepłe światło domowe (lampa sufitowa) + dzień w oknie (pora nie podana w scenariuszu — światło z referencji, LK-07) | karta P2 sek. 1 |
| Barwa całej sc. 7 | ok. 29 lat temu | pośrednia: cieplejsza niż Oslo, chłodniejsza niż dzisiejsza Warszawa; wyblakła ciepło-neutralna paleta (beż, spłowiałe złoto, oliwka, matowy brąz); w promptach tylko „about 29 years ago” | karta P2 sek. 1 i A0.1; R02 (M09); ECHO-150, B-180 |
| Sala PSE (sc. 8) | teraźniejszość, popołudnie T−9 | chłodne robocze światło sali + ciepłe smugi popołudniowego słońca z okien (jak w sc. 6) | karta sc. 6 sek. 1; analiza sc. 8 sek. 4 |

### 2.4 Zakazy i wymagania (z rejestru błędów i checklist — w każdym prompcie)
- Brak jakiegokolwiek czytelnego tekstu, cyfr, logo, napisów na tablicy, kartkach, ekranach, klawiaturach i telefonie; napisy (np. „WARSAW. 29 YEARS AGO”, „T−9”) dodaje montaż (B-060, B-187, K-13, K-29, K-35; ECHO-152).
- Dokładna liczba osób („EXACTLY N people”), każda raz; nikt przy obiektywie; bez ramienia/głowy na pierwszym planie — generator robi z nich drugą postać (B-006, B-007, B-008, K-03).
- Statyści nie przypominają bohaterów; w sali PSE przy każdym biurku w kadrze siedzi pracujący operator, nikt w tle nie stoi; wolne tylko miejsca z karty (B-009, B-052, B-182; ECHO-160, ECHO-167, ECHO-170; K-23, K-24).
- Usta zamknięte na klatce startowej (B-113, K-17); mówiący ma usta widoczne, niezasłonięte dłonią ani słuchawką (B-112).
- Pięć palców, bez dodatkowych dłoni i kończyn (B-017, K-05).
- Nikt się nie kłania (ECHO-190, B-193, KK-01).
- Strony podawane w układzie kadru (frame-left / frame-right) (DECYZJE_ORKIESTRATORA_klatki_S6_runda1 pkt 3; K-27).
- Liczba i stan rekwizytów identyczne we wszystkich klatkach (ECHO-182; B-019…B-030, B-183, B-184; K-07, K-25, K-26).
- Strój z obrazu referencyjnego, nie ze scenariusza (B-004, K-01).
- Stała oś akcji i geografia: kto z lewej, kto z prawej; drzwi, okna, meble tam samo w każdym ujęciu (B-034…B-057, G-01…G-16).
- Sala PSE: jeden telebim z ZIELONĄ mapą Polski (nigdy dwa, nigdy mapa Japonii, nigdy czerwona/pomarańczowa), sala nie w lustrze, jeden telefon stacjonarny na biurku Marty przy prawym monitorze, szklane drzwi zamknięte (B-058, B-059, B-186; karta sc. 6 A0.1).
- Bez łez i melodramatu tam, gdzie karta tego zabrania (B-074).

**Szybka kontrola każdego obrazu przez właściciela:** proporcje 16:9 bez pasów; liczba osób; twarz i strój jak na referencji; usta zamknięte (wyjątek tylko UJ8-29: śmiech Agi); rekwizyty — liczba, ręka, miejsce; strony lewo/prawo; brak tekstu; brak ukłonu; tło zgodne z miejscem.

## 3. Karty postaci (stan w TYCH scenach)

| Postać | Wiek | Twarz | Włosy | Strój w scenie | Rekwizyty | Stałe cechy ciągłości | Referencje (dołączać) | Źródło |
|---|---|---|---|---|---|---|---|---|
| **Vera** (sc. 7) | ok. 35 | wysoka, mocna budowa, kanciasta twarz, wysokie kości policzkowe, prosty nos, jasne szaroniebieskie oczy, cienkie proste brwi, wąskie usta, jasna cera, bez makijażu | jasny blond do ramion, luźno upięty z tyłu, kilka pasm przy twarzy | granatowa, prawie czarna bluzka z długim rękawem, okrągły dekolt, rękawy lekko podciągnięte; ciemnografitowe proste spodnie; czarne płaskie buty; bez fartucha, bez biżuterii | lab: żółta kreda (PRAWA ręka); kuchnia: drewniana łyżka (PRAWA ręka) | ta sama twarz co Vera 24 w sc. 5, starsza o 11 lat; Vera zawsze po LEWEJ kadru | `VERA_P2_35_glowny`, `_3_4_prawo`, `_profil_prawo`, `_tyl` (folder `media/referencje/postacie/`) | karta P2 sek. 2 i A0.2; R01 6.5.3 (rysy) |
| **Marek Dąbrowski** (sc. 7) | ok. 41 | kanciasta twarz, mocna linia brwi, ciemnobrązowe oczy, proste ciemne brwi, wyraziste usta; gładko ogolony | krótkie ciemnobrązowe, lekko potargane | szarooliwkowa koszula z kołnierzykiem i kieszenią na piersi, rękawy podwinięte do łokci; czarne spodnie; ciemnoszare buty | lab: biała kreda (PRAWA ręka), potem stos kartek (w UJ8-18 w LEWEJ ręce); kuchnia: 3 luźne kartki (LEWA ręka), potem gruby wydruk (PRAWA ręka) | ta sama twarz co Dąbrowski 30 w sc. 5; Marek zawsze po PRAWEJ kadru | `DABROWSKI_P2_41_glowny`, `_3_4_lewo`, `_profil_lewo`, `_tyl` | karta P2 sek. 2; R01 6.6.2 |
| **Mała Aga** (sc. 7, kuchnia) | **DO DECYZJI WŁAŚCICIELA (D2)**: scenariusz i R01 — „może 4–5 lat”; głos zatwierdzony jako głos dziecka ok. 5–7 lat (ECHO-207) | z R01 (propozycja, niezatwierdzona): duże ciemnobrązowe oczy, proste ciemne brwi, mały prosty nos, jasna cera, dziecięce proporcje (miękko zaokrąglona wersja twarzy dorosłej Agi) | krótkie ciemnobrązowe (propozycja R01) | prosty pastelowy sweterek i proste spodnie bez napisów (propozycja R01 i karty) | brak; nie dotyka kuchenki, krzesełka | **brak referencji** — zadania `AGA_P2_mala_*` zablokowane (zgoda na wizerunek dziecka); w promptach domyślnie opis z R01 | brak (opcjonalnie tożsamość z `AGA_dzis34_glowny.jpg` — łańcuch R01) | karta P2 sek. 2, 5 pkt 5; R01 6.7.3; ECHO-207 |
| **Marta** (sc. 8) | 38 | skupiona, inteligentna twarz, czujne brązowe oczy | ciemnobrązowe, NISKI luźny kok, kilka pasm przy twarzy | ciemnografitowa luźna kurtka na zamek ze stójką, ciemna koszulka; ciemne proste spodnie, ciemne buty | czarny długopis (PRAWA ręka, od UJ9-03 leży na blacie z prawej od klawiatury); słuchawka telefonu biurkowego z pustego stanowiska obok (PRAWA ręka, PRAWE ucho, UJ9-04…07) [ECHO-224; było: „telefonu ściennego”]; prywatny telefon w beżowym etui w prawej kieszeni (niewidoczny) | identyczna jak w zaakceptowanej sc. 6 (to samo popołudnie); zawsze w PRAWEJ połowie kadru, patrzy w LEWO | `MARTA_38_glowny`, `_3_4_lewo`, `_3_4_prawo`, `_profil_prawo`, `_tyl` | karta sc. 6 sek. 2 i A0.2; analiza sc. 8 sek. 4 |
| **Tomek** (sc. 8) | 35 | lekko zmęczona, codzienna twarz, miękka szczęka, ciepłe piwne oczy | krótkie, lekko potargane brązowe | jasnoniebieska koszula z kołnierzykiem, rękawy podwinięte do łokci, rozpięty górny guzik; granatowe spodnie; brązowe buty | puste ręce | zawsze z LEWEJ, twarzą w PRAWO; przychodzi od telebimu (przejściem środkowym, ECHO-224) | `TOMEK_35_glowny`, `_3_4_prawo`, `_sylwetka` | karta sc. 6 sek. 2; R01 6.4.1 (rysy) |
| **Dyżurna** (sc. 8) | ok. 30 | miła, uważna twarz, mały nos, ciemne oczy, miękkie brwi | długie ciemnobrązowe, WYSOKI kucyk, kilka pasm przy twarzy | kremowobiała koszula z kołnierzykiem; ciemne spodnie z wysokim stanem; czarne płaskie buty | brak (bez słuchawki) | ma ciemne włosy jak Marta — zawsze „high ponytail, cream-white blouse” | `DYZURNA_30_glowny`, `_3_4_lewo`, `_sylwetka` | karta sc. 6 sek. 2; R01 6.17 |
| **Operatorzy w tle** (sc. 8) | — | — | — | — | — | siedzą i pracują, nieostrzy; nikt nie stoi; nikt nie wygląda jak Marta, Tomek ani dyżurna | pełna sala `M02_PSE_SALA_PL_popoludnie_v6.jpg` | ECHO-160, ECHO-167, ECHO-170 |

**Mała Aga — obraz wzorcowy (ECHO-223, D2 rozstrzygnięte):** zlecenie `media/grafika_brief/REF_MALA_AGA_sc7.md` (4 obrazy `AGA_P2_mala_*` do akceptacji właściciela); do akceptacji UJ8-24 (koniec), -25, -27, -28, -29 pozostają ON HOLD bez promptów.
## 4. Karty lokacji

### 4.1 Laboratorium UW, wieczór (sc. 7, UJ8-01…19)
- **Referencja:** `media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg` (= `widok_N`). Pozostałe widoki M09 są niespójne (tablica na dwóch ścianach) — nie używać; widoki K1/K2/K4 powstają z obrazu głównego (karta sek. 1, 5).
- **Układ (kierunki umowne):** tablica zielona na ścianie „północnej”; ściana „wschodnia” — dwa duże okna, noc, światła miasta, parapet, przed oknami stolik z lampką i kartkami; ściana „zachodnia” — ciągły blat laboratoryjny z szufladami, lampka, luźne kartki; ściana „południowa” — drzwi drewniane, gładkie, klamka (dźwignia) po PRAWEJ stronie skrzydła od środka, zawiasy po lewej, otwierają się DO ŚRODKA.
- **Meble i rekwizyty (liczby stałe):** 1 tablica; 1 biała kreda (Marek), 1 żółta kreda (Vera) — przypisanie kolorów to PROPOZYCJA (D4); 2 drewniane krzesła ok. 1,5 m przed tablicą, siedziskami do tablicy (na referencji stoją inaczej — obraz B1); 1 stos kartek na blacie zachodnim; drzwi zamknięte poza UJ8-18.
- **Światło:** noc, ciepłe lampki biurkowe, bez górnych świetlówek.
- **Kamery:** K1 (róg przy oknach, tablica przy prawej krawędzi, Vera bliżej i z lewej), K2 (róg przy blatach, tablica przy lewej krawędzi, Marek bliżej i z prawej), K3 (na wprost tablicy, tylko inserty), K4 (plecami do tablicy, na krzesła i drzwi). Żadne ujęcie z postaciami nie jest od strony sali.
- **Ciągłość:** tablica stan A tylko w UJ8-01; od UJ8-02 stan B (dodatkowa biała strzałka i żółty znak); kreda w prawych rękach do UJ8-05/06, od UJ8-07 na półce; od UJ8-07 oboje siedzą (Vera krzesło od okien, Marek od blatów); UJ8-15 Marek wstaje, jego krzesło zostaje; UJ8-17 Vera wstaje, jej krzesło zostaje; UJ8-18 drzwi otwierają się i zamykają w klipie.

### 4.2 Kuchnia Very i Marka, inny dzień (sc. 7, UJ8-20…30)
- **Referencja:** `media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_glowny.jpg` **odbita w lustrze** (kuchenka z lewej, stół z prawej) — `M10_mirrored.png` wg paczki poprawek 01 §0.6: M10 odbity raz w poziomie, bez kadrowania, zmiany rozmiaru i kolorów (karta sek. 1, 5 pkt 3; decyzja D5) [ECHO-239: było „i poszerzona — obraz B2” → jest: `M10_mirrored.png`]. Pozostałe widoki M10 niespójne — nie używać.
- **Układ (po odbiciu):** z lewej kuchenka elektryczna (garnek, czajnik), obok blat z szufladami; w głębi z lewej lodówka; tylna ściana od lewej: puste drewniane krzesełko dziecięce z zielonym siedziskiem, przejście do korytarzyka BEZ drzwi (drzwi w głębi korytarzyka zamknięte przez całą scenę), kredens; prawa ściana: okno z firanką i zlew; na środku dywanik; z prawej okrągły stół z 3 krzesłami.
- **Rekwizyty (liczby stałe):** 1 drewniana łyżka (Vera, prawa ręka); 1 garnek, pokrywka leży na blacie; 1 krzesełko dziecięce, puste; 3 krzesła przy stole; kartki Marka — liczba DO DECYZJI (D3, domyślnie 3); 1 gruby wydruk tylko od UJ8-27.
- **Światło:** ciepłe światło domowe, dzień w oknie (pora nie podana w scenariuszu — LK-07).
- **Kamery:** KA (ogólny jak `M10_mirrored.png`, ok. 1,5 m dalej wg karty P2 [ECHO-239: było „ogólny jak B2”]), KB (od okna/zlewu ok. 45° w prawo, na stół i przejście), KC (od stołu na kuchenkę).
- **Ciągłość:** od UJ8-23 krzesło Marka odsunięte, kartki na stole; Aga wbiega z przejścia (UJ8-24); wydruk na brzegu stołu od UJ8-27; Aga nie dotyka krzesełka ani kuchenki.

### 4.3 Sala dyspozytorska PSE, popołudnie T−9 (sc. 8, UJ9-01…17)
- **Referencje:** pełna sala `media/referencje/miejsca/M02_PSE_SALA_PL_popoludnie_v6.jpg` (plansza `media/referencje/miejsca/REF_sala_pelna_FINAL_do_akceptacji.jpg` — **przyjęta jako baza sc. 8, ECHO-225 = Q40 A**; było: „czeka na akceptację — D7”); puste stanowisko obok Marty z telefonem biurkowym `media/scena5/klatki/UJ7-01_start_v5.jpg` (ECHO-224); tylko warianty `_PL_` (bez „PL” jest mapa Japonii); stanowisko Marty `media/scena5/klatki/S6-stanowisko_ref_v6.jpg`; kanon tła `media/scena5/klatki/UJ7-11_start_v5.jpg`; tylna ściana `M02_PSE_SALA_PL_widok_S_v5.jpg` (na nim szklane drzwi stoją po innej stronie — w UJ9-02 kadr bez drzwi).
- **Układ:** ściana czołowa — jeden telebim z zieloną mapą Polski; z lewej od telebimu szara metalowa szafa dwudrzwiowa z dwoma pionowymi uchwytami (ta sama co w sc. 3, S2-H) i roślina; z prawej czarny panel głośnika [było: „potem telefon ścienny (do dodania — D6)” → jest (ECHO-224): ściana czołowa bez zmian, jak w sc. 3 i 6]; przejście środkowe z kanałami kablowymi od drzwi do telebimu (`UJ7-01_start_v5`); prawa ściana — rząd dużych okien; rzędy biurek przodem do telebimu (2 monitory, klawiatura, czarny telefon); wolny pas podłogi przed ścianą czołową; wolne przejście przy oknach; szklane drzwi zamknięte.
- **Stanowisko Marty:** 4. rząd od telebimu (przed konsolą 3 rzędy zajętych biurek, za nią 5. rząd — wg `UJ7-01_start_v5`), prawa połowa sali [D6B r2, uzupełnienie: było „drugi rząd”]; 2 monitory, klawiatura, mysz z prawej, JEDEN czarny telefon stacjonarny przy PRAWYM monitorze, słuchawki nauszne z mikrofonem i czarny smartfon służbowy na blacie; czarne krzesło obrotowe; biurko obok puste (nieobecna koleżanka) — **bezpośrednio po LEWEJ Marty, w tej samej konsoli** (`UJ7-01_start_v5`), puste krzesło odsunięte ok. 0,5 m od blatu, przodem do biurka [D6B r2, uzupełnienie: było „krzesło wsunięte”]; na jego LEWYM końcu przy lewym monitorze czarny telefon biurkowy (ten sam model co na każdym biurku: niska skośna obudowa, słuchawka na widełkach wzdłuż lewego boku, czarny spiralny przewód, klawiatura i mały szary wyświetlacz bez czytelnych znaków, zielona lampka linii) — ten telefon Marta odbiera (ECHO-224 = Q39 B; karta A0.5).
- **Ciągłość:** długopis w prawej ręce Marty w UJ9-01, od UJ9-03 na blacie z prawej od klawiatury; krzesło Marty odsunięte od UJ9-03 do UJ9-14; słuchawka telefonu biurkowego pustego stanowiska przy PRAWYM uchu w UJ9-04…07, potem na widełkach (odłożona 4,80 s UJ9-07); Marta: UJ9-03 dwa kroki w lewo, UJ9-14 dwa kroki w prawo; Tomek schodzi przejściem środkowym (UJ9-08) i zostaje tam po UJ9-13 [ECHO-224; było: „słuchawka telefonu ściennego”, „Tomek zostaje przy telefonie”]; szafa zawsze zamknięta, teczki nie widać.

## 5. Bloki do wklejania (kolejność: `INSTRUKCJA_DLA_CZATU.md`, krok 4) [r5 (c): było „Bloki do wklejania po kolei”]

Każdy blok jest samodzielny: zawiera styl, format, światło, miejsce, pełny opis postaci i zasady. Nazwa pliku wyniku jest podana w nagłówku bloku.

### 5.0 Macierz zależności bloków (ECHO-224)

Ta sama tabela jest w karcie sc. 8 (`KARTY_UJEC_scena6.md`, A0.5) i w `media/grafika_brief/INSTRUKCJA_DLA_CZATU.md` (krok 4); pole „Dołącz” i wiersz „Zależność” każdego bloku są z nią zgodne. Blok, który dołącza wynik innego bloku, dziedziczy jego decyzje (telefon, stanowisko, strony, rekwizyty). Klatka końcowa trybu klatek zawsze dołącza klatkę startową tego samego bloku.

**Aktualizacja KARTY-sc8-D6B r2 (2026-12-09) — ślad „było → jest”:** było — tabela 4-kolumnowa przepisywana ręcznie, z zakresami (2–17, 19–29), bez statusu; bloki 1 i 18 bez B1, klatki końcowe 37 i 42 bez „te same pliki” (32 koniec, 30), B3/B4 jako wiersz skreślony → jest — tabela **wygenerowana skryptem z pól „Dołącz”** wszystkich bloków (wynik bloku = nazwa pliku z „Plik wyniku” albo „wynik bloku N”; „B1, jeśli powstał” liczone jako zależność od B1) i z nagłówka „Prompt — klatka końcowa (… oraz te same pliki)”, jeden wiersz na klatkę, z kolumną **Status** (BG-05). „Dziedziczy decyzje z” = wszystkie bloki osiągalne przez „Dołącza” (domknięcie). Status: „WSTRZYMANY — czeka na: …” z nagłówka bloku; blok, który załącza wynik bloku wstrzymanego (wprost lub pośrednio), dostaje „WSTRZYMANY — dziedziczy z: …”. Ta sama tabela (bez zmian ani jednego wiersza) jest w karcie sc. 8 (A0.5) i — rozdzielona na „gotowe” i „wstrzymane” — w `INSTRUKCJA_DLA_CZATU.md` (krok 4); wiersz „Zależność” bloków 30–45 jest wypisany z tej samej tabeli. B3 i B4 usunięte (ECHO-224) — nie ma ich w macierzy. Wiersze „Zależność” bloków 30–45 — było: 30 „brak — blok bazowy sc. 8”; 31 „brak”; 32 „start: brak; koniec ← 32 start”; 33 „← 32 koniec (dziedziczy telefon, stanowisko, strony)”; 34–36 i 39 „← 33 (→ 32)”; 37 „start ← 32 koniec, 30; koniec ← 37 start”; 38 i 40 „← 37 koniec (→ 32, 30)”; 41 „← 39 (→ 33 → 32)”; 42 „start ← 32 koniec, 32 start; koniec ← 42 start, 32 start”; 43 i 44 „brak”; 45 „← 43” → jest: „dołącza / dziedziczy / status” z tej tabeli (zmiana merytoryczna: klatki końcowe 37 i 42 dołączają też pliki startu — 32 koniec i 30, odpowiednio 32 koniec).

| Blok | Ujęcie | Dołącza wynik bloku | Dziedziczy decyzje z | Status |
|---|---|---|---|---|
| B1 | baza laboratorium (sc. 7) | — | — | gotowy |
| B2 | baza kuchnia (sc. 7) | — | — | WSTRZYMANY — czeka na: ZASTĄPIONY przez M10_mirrored — `M10_mirrored.png` wg paczki poprawek 01 §0.6; nie generować |
| 1 | UJ8-01 | B1 | B1 | WSTRZYMANY — czeka na: W PACZCE POPRAWEK 01 — sekcja 3.1, prompt tylko tam |
| 2 | UJ8-02 | B1 | B1 | gotowy |
| 3 | UJ8-03 | B1 | B1 | gotowy |
| 4 | UJ8-04 | B1 | B1 | WSTRZYMANY — czeka na: W PACZCE POPRAWEK 01 — sekcja 3.2, prompt tylko tam |
| 5 | UJ8-05/06 | B1 | B1 | gotowy |
| 6 start | UJ8-07 | B1 | B1 | gotowy |
| 6 koniec | UJ8-07 | B1, 6 start | B1, 6 start | gotowy |
| 7 | UJ8-08 | B1 | B1 | gotowy |
| 8 | UJ8-09 | B1 | B1 | gotowy |
| 9 | UJ8-10 | B1 | B1 | WSTRZYMANY — czeka na: PRZYJĘTY — nie generować; tylko eksport wg paczki poprawek 01 §2 → `E01_SC07_UJ8-10_start_1920x1080.png` |
| 10 | UJ8-11 | B1 | B1 | WSTRZYMANY — czeka na: W PACZCE POPRAWEK 01 — sekcja 3.3, prompt tylko tam |
| 11 | UJ8-12 | B1 | B1 | WSTRZYMANY — czeka na: W PACZCE POPRAWEK 01 — sekcja 3.4, prompt tylko tam |
| 12 | UJ8-13 | B1 | B1 | gotowy |
| 13 | UJ8-14 | B1 | B1 | gotowy |
| 14 start | UJ8-15 | B1 | B1 | gotowy |
| 14 koniec | UJ8-15 | B1, 14 start | B1, 14 start | gotowy |
| 15 | UJ8-16 | B1 | B1 | gotowy |
| 16 start | UJ8-17 | B1 | B1 | gotowy |
| 16 koniec | UJ8-17 | B1, 16 start | B1, 16 start | gotowy |
| 17 | UJ8-18 | B1 | B1 | gotowy |
| 18 | UJ8-19 | B1, 1 | B1, 1 | WSTRZYMANY — czeka na: przyjęcie `E01_SC07_UJ8-01_start_v3.png` z paczki poprawek 01, sekcja 3.1 |
| 19 | UJ8-20 | — | — | WSTRZYMANY — czeka na: W PACZCE POPRAWEK 01 — sekcja 3.5, prompt tylko tam |
| 20 | UJ8-21 | — | — | gotowy |
| 21 | UJ8-22 | — | — | WSTRZYMANY — czeka na: PRZYJĘTY — nie generować; tylko eksport wg paczki poprawek 01 §2 → `E01_SC07_UJ8-22_start_1920x1080.png` |
| 22 start | UJ8-23 | — | — | WSTRZYMANY — czeka na: W PACZCE POPRAWEK 01 — sekcja 3.6 start, 3.7 koniec, prompt tylko tam |
| 22 koniec | UJ8-23 | 22 start | 22 start | WSTRZYMANY — czeka na: W PACZCE POPRAWEK 01 — sekcja 3.6 start, 3.7 koniec, prompt tylko tam |
| 23 start | UJ8-24 | — | — | WSTRZYMANY — czeka na: start — W PACZCE POPRAWEK 01 — sekcja 3.8, prompt tylko tam; koniec — czeka na zaakceptowany obraz wzorcowy małej Agi — ECHO-223; D2 rozstrzygnięte |
| 23 koniec | UJ8-24 | 23 start | 23 start | WSTRZYMANY — czeka na: start — W PACZCE POPRAWEK 01 — sekcja 3.8, prompt tylko tam; koniec — czeka na zaakceptowany obraz wzorcowy małej Agi — ECHO-223; D2 rozstrzygnięte |
| 24 | UJ8-25 | — | — | WSTRZYMANY — czeka na: zaakceptowany obraz wzorcowy małej Agi — ECHO-223; D2 rozstrzygnięte |
| 25 | UJ8-26 | — | — | WSTRZYMANY — czeka na: PRZYJĘTY — nie generować; tylko eksport wg paczki poprawek 01 §2 → `E01_SC07_UJ8-26_start_1920x1080.png` |
| 26 start | UJ8-27 | — | — | WSTRZYMANY — czeka na: zaakceptowany obraz wzorcowy małej Agi — ECHO-223; D2 rozstrzygnięte |
| 26 koniec | UJ8-27 | 26 start | 26 start | WSTRZYMANY — czeka na: zaakceptowany obraz wzorcowy małej Agi — ECHO-223; D2 rozstrzygnięte |
| 27 | UJ8-28 | — | — | WSTRZYMANY — czeka na: zaakceptowany obraz wzorcowy małej Agi — ECHO-223; D2 rozstrzygnięte |
| 28 | UJ8-29 | — | — | WSTRZYMANY — czeka na: zaakceptowany obraz wzorcowy małej Agi — ECHO-223; D2 rozstrzygnięte |
| 29 | UJ8-30 | — | — | WSTRZYMANY — czeka na: PRZYJĘTY — nie generować; tylko eksport wg paczki poprawek 01 §2 → `E01_SC07_UJ8-30_start_1920x1080.png` |
| 30 | UJ9-01 | — | — | gotowy |
| 31 | UJ9-02 | — | — | WSTRZYMANY — czeka na: W PACZCE POPRAWEK 01 — sekcja 3.9, prompt tylko tam |
| 32 start | UJ9-03 | — | — | gotowy |
| 32 koniec | UJ9-03 | 32 start | 32 start | gotowy |
| 33 | UJ9-04 | 32 koniec | 32 start, 32 koniec | gotowy |
| 34 | UJ9-05 | 33 | 32 start, 32 koniec, 33 | gotowy |
| 35 | UJ9-06 | 33 | 32 start, 32 koniec, 33 | gotowy |
| 36 | UJ9-07 | 33 | 32 start, 32 koniec, 33 | gotowy |
| 37 start | UJ9-08 | 30, 32 koniec | 30, 32 start, 32 koniec | gotowy |
| 37 koniec | UJ9-08 | 30, 32 koniec, 37 start | 30, 32 start, 32 koniec, 37 start | gotowy |
| 38 | UJ9-09 | 37 koniec | 30, 32 start, 32 koniec, 37 start, 37 koniec | gotowy |
| 39 | UJ9-10 | 33 | 32 start, 32 koniec, 33 | gotowy |
| 40 | UJ9-11/12 | 37 koniec | 30, 32 start, 32 koniec, 37 start, 37 koniec | gotowy |
| 41 | UJ9-13 | 39 | 32 start, 32 koniec, 33, 39 | gotowy |
| 42 start | UJ9-14 | 32 start, 32 koniec | 32 start, 32 koniec | gotowy |
| 42 koniec | UJ9-14 | 32 start, 32 koniec, 42 start | 32 start, 32 koniec, 42 start | gotowy |
| 43 | UJ9-15 | — | — | gotowy |
| 44 | UJ9-16 | — | — | WSTRZYMANY — czeka na: W PACZCE POPRAWEK 01 — sekcja 3.10, prompt tylko tam |
| 45 | UJ9-17 | 43 | 43 | gotowy |

### Krok 0 — obrazy bazowe miejsc (wymagane przez karty ujęć przed klatkami)

#### Blok B1 — laboratorium z krzesłami przestawionymi przed tablicę (karta sc. 7, sek. 5 pkt 1)

- **Plik wyniku:** `E01_SC07_BAZA_laboratorium.png`
- **Dołącz:** `media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg`

```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, late evening: the room is lit only by warm desk lamps (no overhead fluorescent lights), the windows are dark with night city lights; colour grade slightly warm-desaturated, a faded warm-neutral palette (beige, faded gold, olive, matte brown), between cold and warm. No modern computers, no smartphones. TASK: edit the attached laboratory image and keep everything else exactly as it is (architecture, blackboard and schematic, windows, lamps, colours, light, drawing style, camera). Change only this: move the two wooden chairs so that they stand about 1.5 m in front of the blackboard with their seats facing the board, about 0.5 m apart; keep a free strip of floor between the chairs and the long laboratory bench along the side wall and a free path from the chair nearer the windows to the door; exactly ONE loose pile of paper sheets lies on the laboratory bench. NO people. No text, letters, numbers or logos; the schematic on the board is abstract boxes and arrows in white and yellow chalk.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, people, letters on the board, extra chairs, moved blackboard
```

#### Blok B2 — kuchnia odbita w lustrze i poszerzona (karta sc. 7, sek. 1 i 5 pkt 3) — **WSTRZYMANE (ZASTĄPIONY przez M10_mirrored — `M10_mirrored.png` wg paczki poprawek 01 §0.6; nie generować)**

- **Plik wyniku:** `E01_SC07_BAZA_kuchnia.png` — ZASTĄPIONY przez `M10_mirrored.png`, nie powstaje (ECHO-239)
- **Dołącz:** `media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_glowny.jpg` — blok ZASTĄPIONY: nie generować, nie dołączać

```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, a different day: warm homely light from the ceiling lamp, daylight in the window; colour grade slightly warm-desaturated, a faded warm-neutral palette (warm yellow-beige, wooden furniture, slightly faded). No modern devices. TASK: take the attached kitchen image, MIRROR it horizontally (left and right swapped) and show it from about 1.5 m farther back, so that after mirroring the stove is fully in frame at the LEFT and nobody and nothing is close to the camera. Keep the same kitchen: same furniture, materials, colours, light and drawing style; do not redesign it. THE KITCHEN (small, lived-in apartment kitchen; layout fixed for the whole scene): at the LEFT an electric stove with exactly ONE pot (its lid lies on the counter next to the stove) and a kettle, next to it a counter with drawers; further back on the left a refrigerator; on the back wall, from left to right: exactly ONE empty wooden child's high chair with a green seat standing against the wall, then an open doorway WITHOUT a door leading into a small hallway (the door at the far end of the hallway is CLOSED), then a dresser to the right of the doorway; on the right wall a window with a net curtain and a sink; a rug in the middle of the floor; at the RIGHT a round table with exactly THREE chairs (one on the doorway side, one at the back in front of the dresser, one at the front right). NO people, no child, no toys, no spoon, no printouts. No text, letters, numbers, logos or readable labels.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, people, child, toys, text, door in the doorway
```

#### ~~Blok B3~~ — USUNIĘTY (ECHO-224 = Q39 B)

- **Było:** pełna sala z dodanym aparatem na ścianie czołowej (karta sc. 8, sek. 1 i 5 pkt 1), plik `E01_SC08_BAZA_telefon_scienny.png`; prompt i negative prompt w poprzedniej wersji briefu (commit `9e6e671`).
- **Jest:** nie generować. Sala zostaje dokładnie jak w scenach 3 i 6. Baza sali sc. 8: plansza `media/referencje/miejsca/REF_sala_pelna_FINAL_do_akceptacji.jpg` (ECHO-225) i `media/referencje/miejsca/M02_PSE_SALA_PL_popoludnie_v6.jpg`; puste stanowisko z telefonem biurkowym jest już na `media/scena5/klatki/UJ7-01_start_v5.jpg`.

#### ~~Blok B4~~ — USUNIĘTY (ECHO-224 = Q39 B)

- **Było:** widok wzdłuż ściany czołowej z aparatem, tło dla UJ9-04…07, -10, -13 (karta sc. 8, sek. 5 pkt 2), plik `E01_SC08_BAZA_sciana_z_telefonem.png`, dołączał wynik B3 (commit `9e6e671`).
- **Jest:** nie generować. Tło ujęć przy telefonie = konsola i okna; ciągłość zapewnia łańcuch klatek z macierzy 5.0 (UJ9-04 ← UJ9-03 koniec).

### Scena 7 — laboratorium (UJ8-01…19) i kuchnia (UJ8-20…30)

#### Blok 1 — Scena 7, UJ8-01 — **WSTRZYMANE (W PACZCE POPRAWEK 01 — sekcja 3.1, prompt tylko tam)**

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | insert (plan bliski tablicy) |
| Kamera / kąt | K3, na wprost tablicy, statyczna |
| Kto w kadrze i co robi | nikt; tablica, schemat w stanie A |
| Emocja | — |
| Czy mówi w tym ujęciu | nie (bez mowy) |
| Ciągłość | stan A tablicy (bez strzałki i znaku z UJ8-02); obie kredy na półce |
| Dołącz (obrazy z repo) | `media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg` (albo wynik bloku B1, jeśli powstał) |
| Plik wyniku | `E01_SC07_UJ8-01_start.png`; poprawiona wersja z paczki poprawek 01, sekcja 3.1: `E01_SC07_UJ8-01_start_v3.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, late evening: the room is lit only by warm desk lamps (no overhead fluorescent lights), the windows are dark with night city lights; colour grade slightly warm-desaturated, a faded warm-neutral palette (beige, faded gold, olive, matte brown), between cold and warm. No modern computers, no smartphones. PROPS IN THE LAB (exact counts): exactly ONE green blackboard with an abstract schematic of rectangles and arrows drawn in two chalk colours, white and yellow, with NO letters and NO numbers; exactly ONE white chalk stick and exactly ONE yellow chalk stick; exactly TWO plain wooden chairs standing about 1.5 m in front of the blackboard with their seats facing the board, about 0.5 m apart; exactly ONE loose pile of paper sheets on the long laboratory bench with drawers along the side wall; desk lamps; ONE plain smooth wooden door in the wall opposite the blackboard, lever handle on the RIGHT side of the door leaf as seen from inside the room, hinges on the left, the door opens into the room. CAMERA K3: in the middle of the room, straight on to the blackboard. SHOT: close shot of the green blackboard straight on, the board filling most of the frame: an abstract shared schematic of rectangles connected by arrows, white chalk lines and yellow chalk lines side by side. Board state A: there is NO short white arrow between the two central rectangles and NO small yellow correction mark next to it. On the chalk ledge at the bottom lie exactly ONE white chalk stick and exactly ONE yellow chalk stick. Warm desk-lamp light from the left. Nothing moves; the windows are out of frame. RULES: NO people, no hands, no shadows of people. No text, letters, numbers, logos, stickers, watermarks or captions anywhere.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, people, hands, shadows of people, readable equations, letters on the board
```

#### Blok 2 — Scena 7, UJ8-02

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | ogólny |
| Kamera / kąt | K1, wysokość oczu, statyczna |
| Kto w kadrze i co robi | Vera (bliżej, lewa) i Marek (dalej, prawa) stoją przy tablicy, twarzą do niej |
| Emocja | skupienie, zgrana praca |
| Czy mówi w tym ujęciu | nie (usta zamknięte cały klip) |
| Ciągłość | kreda w PRAWYCH rękach; krzesła puste za nimi; tablica w stanie A na starcie |
| Dołącz (obrazy z repo) | wynik bloku B1 `E01_SC07_BAZA_laboratorium.png` (jeśli powstał; inaczej `media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg`); `media/referencje/postacie/VERA_P2_35_glowny.jpg`; `media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg` |
| Plik wyniku | `E01_SC07_UJ8-02_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, late evening: the room is lit only by warm desk lamps (no overhead fluorescent lights), the windows are dark with night city lights; colour grade slightly warm-desaturated, a faded warm-neutral palette (beige, faded gold, olive, matte brown), between cold and warm. No modern computers, no smartphones. PROPS IN THE LAB (exact counts): exactly ONE green blackboard with an abstract schematic of rectangles and arrows drawn in two chalk colours, white and yellow, with NO letters and NO numbers; exactly ONE white chalk stick and exactly ONE yellow chalk stick; exactly TWO plain wooden chairs standing about 1.5 m in front of the blackboard with their seats facing the board, about 0.5 m apart; exactly ONE loose pile of paper sheets on the long laboratory bench with drawers along the side wall; desk lamps; ONE plain smooth wooden door in the wall opposite the blackboard, lever handle on the RIGHT side of the door leaf as seen from inside the room, hinges on the left, the door opens into the room. CAMERA K1: in the corner by the windows next to the RIGHT end of the blackboard, looking diagonally back into the room; the blackboard runs along the RIGHT edge of the frame; in the background the long laboratory bench with drawers along the side wall and the wall with the closed wooden door. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short dark-brown slightly tousled hair; a grey-olive collared shirt with a chest pocket, sleeves rolled to the elbows; black trousers; dark-grey shoes; no tie, no glasses, no jewellery. SHOT: wide shot at standing eye height. Vera stands frame-LEFT, nearer to the camera (about 3 m away); Marek stands frame-RIGHT, farther away; both stand about 0.5 m in front of the blackboard, facing it, so their faces are seen in three-quarter view toward the camera. Marek holds the white chalk in his RIGHT hand raised at the board, about to draw; Vera holds the yellow chalk in her RIGHT hand, lowered. Behind them the two wooden chairs stand EMPTY. Board state A (no short white arrow between the two central rectangles yet). Calm concentration. RULES: EXACTLY TWO people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, sitting, person with back fully to camera, letters on the board
```

#### Blok 3 — Scena 7, UJ8-03

| Pole | Wartość |
|---|---|
| Czas klipu | 14 s |
| Plan | średni (od pasa) |
| Kamera / kąt | K1, statyczna |
| Kto w kadrze i co robi | Vera sama; Marek poza kadrem z prawej |
| Emocja | spokojna, precyzyjna, skupiona |
| Czy mówi w tym ujęciu | TAK — Vera, okno 1,50–11,37 s; klatka startowa: usta zamknięte; **aktualizacja ECHO-213, 2026-12-09: okno ust było jak wyżej → jest 1,50–10,93 s** (pomiar sygnału finalnego audio, karta A0.4; wcześniejsze okno zostaje jako ślad) |
| Ciągłość | = koniec UJ8-02: żółta kreda w prawej ręce, opuszczona; tablica w stanie B |
| Dołącz (obrazy z repo) | wynik bloku B1 `E01_SC07_BAZA_laboratorium.png` (jeśli powstał; inaczej `media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg`); `media/referencje/postacie/VERA_P2_35_glowny.jpg`; `media/referencje/postacie/VERA_P2_35_3_4_prawo.jpg` (uwaga: karta sc. 7 każe sprawdzić kierunek twarzy na tym obrazie — kierunek w kadrze określa prompt) |
| Plik wyniku | `E01_SC07_UJ8-03_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, late evening: the room is lit only by warm desk lamps (no overhead fluorescent lights), the windows are dark with night city lights; colour grade slightly warm-desaturated, a faded warm-neutral palette (beige, faded gold, olive, matte brown), between cold and warm. No modern computers, no smartphones. PROPS IN THE LAB (exact counts): exactly ONE green blackboard with an abstract schematic of rectangles and arrows drawn in two chalk colours, white and yellow, with NO letters and NO numbers; exactly ONE white chalk stick and exactly ONE yellow chalk stick; exactly TWO plain wooden chairs standing about 1.5 m in front of the blackboard with their seats facing the board, about 0.5 m apart; exactly ONE loose pile of paper sheets on the long laboratory bench with drawers along the side wall; desk lamps; ONE plain smooth wooden door in the wall opposite the blackboard, lever handle on the RIGHT side of the door leaf as seen from inside the room, hinges on the left, the door opens into the room. CAMERA K1: in the corner by the windows next to the RIGHT end of the blackboard, looking diagonally back into the room; the blackboard runs along the RIGHT edge of the frame; in the background the long laboratory bench with drawers along the side wall and the wall with the closed wooden door. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. SHOT: medium shot of Vera alone from the waist up, three-quarter view, looking frame-RIGHT toward the blackboard (Marek is off-frame on the right). The blackboard runs along the RIGHT edge of the frame, schematic in state B (with a short white arrow between two central rectangles and a small yellow correction mark next to it). She holds the yellow chalk in her RIGHT hand, lowered. Calm, precise, focused face, mouth closed. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, second person, writing on the board
```

#### Blok 4 — Scena 7, UJ8-04 — **WSTRZYMANE (W PACZCE POPRAWEK 01 — sekcja 3.2, prompt tylko tam)**

| Pole | Wartość |
|---|---|
| Czas klipu | 10 s |
| Plan | zbliżenie (od piersi) |
| Kamera / kąt | K2, statyczna |
| Kto w kadrze i co robi | Marek sam; Vera poza kadrem z lewej |
| Emocja | namysł, lekko ściągnięte brwi (milczy przed kwestią) |
| Czy mówi w tym ujęciu | TAK — Marek, okno 2,00–8,41 s; klatka startowa: usta zamknięte; **aktualizacja ECHO-213, 2026-12-09: okno ust było jak wyżej → jest 2,00–8,43 s** (pomiar sygnału finalnego audio, karta A0.4; wcześniejsze okno zostaje jako ślad) |
| Ciągłość | biała kreda w prawej ręce, opuszczona poza dolną krawędź kadru |
| Dołącz (obrazy z repo) | wynik bloku B1 `E01_SC07_BAZA_laboratorium.png` (jeśli powstał; inaczej `media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg`); `media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg`; `media/referencje/postacie/DABROWSKI_P2_41_3_4_lewo.jpg` (kierunek sprawdzić jak wyżej) |
| Plik wyniku | `E01_SC07_UJ8-04_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, late evening: the room is lit only by warm desk lamps (no overhead fluorescent lights), the windows are dark with night city lights; colour grade slightly warm-desaturated, a faded warm-neutral palette (beige, faded gold, olive, matte brown), between cold and warm. No modern computers, no smartphones. PROPS IN THE LAB (exact counts): exactly ONE green blackboard with an abstract schematic of rectangles and arrows drawn in two chalk colours, white and yellow, with NO letters and NO numbers; exactly ONE white chalk stick and exactly ONE yellow chalk stick; exactly TWO plain wooden chairs standing about 1.5 m in front of the blackboard with their seats facing the board, about 0.5 m apart; exactly ONE loose pile of paper sheets on the long laboratory bench with drawers along the side wall; desk lamps; ONE plain smooth wooden door in the wall opposite the blackboard, lever handle on the RIGHT side of the door leaf as seen from inside the room, hinges on the left, the door opens into the room. CAMERA K2: in the corner by the laboratory benches next to the LEFT end of the blackboard, looking diagonally back into the room; the blackboard runs along the LEFT edge of the frame; in the background two tall dark windows with night city lights and the wall with the closed wooden door. CHARACTERS: Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short dark-brown slightly tousled hair; a grey-olive collared shirt with a chest pocket, sleeves rolled to the elbows; black trousers; dark-grey shoes; no tie, no glasses, no jewellery. SHOT: close-up of Marek alone from the chest up, three-quarter view, looking frame-LEFT and slightly up at the blackboard (Vera is off-frame on the left). Behind him the dark windows with night city lights, softly out of focus. His right hand with the white chalk is lowered below the bottom edge of the frame. Eyes moving over the schematic, eyebrows slightly drawn together, mouth closed. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, second person, shoulder in foreground
```

#### Blok 5 — Scena 7, UJ8-05/06

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s (jeden klip zamiast dwóch) |
| Plan | zbliżona dwójka, kamera nisko (wysokość piersi) |
| Kamera / kąt | K1, statyczna |
| Kto w kadrze i co robi | Vera (lewa, bliżej) i Marek (prawa, dalej), ramię w ramię przed tablicą |
| Emocja | żywo, kończą sobie zdania; nie patrzą na siebie |
| Czy mówi w tym ujęciu | TAK — Vera 1,50–3,21 s, Marek 3,30–5,14 s; klatka startowa: usta obojga zamknięte; **aktualizacja ECHO-213, 2026-12-09: okno ust było jak wyżej → jest Vera 1,50–3,21; Marek 3,30–5,25 s** (pomiar sygnału finalnego audio, karta A0.4; wcześniejsze okno zostaje jako ślad) |
| Ciągłość | jak UJ8-02: kreda w prawych rękach; tablica stan B |
| Dołącz (obrazy z repo) | wynik bloku B1 `E01_SC07_BAZA_laboratorium.png` (jeśli powstał; inaczej `media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg`); `media/referencje/postacie/VERA_P2_35_glowny.jpg`; `media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg` |
| Plik wyniku | `E01_SC07_UJ8-05-06_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, late evening: the room is lit only by warm desk lamps (no overhead fluorescent lights), the windows are dark with night city lights; colour grade slightly warm-desaturated, a faded warm-neutral palette (beige, faded gold, olive, matte brown), between cold and warm. No modern computers, no smartphones. PROPS IN THE LAB (exact counts): exactly ONE green blackboard with an abstract schematic of rectangles and arrows drawn in two chalk colours, white and yellow, with NO letters and NO numbers; exactly ONE white chalk stick and exactly ONE yellow chalk stick; exactly TWO plain wooden chairs standing about 1.5 m in front of the blackboard with their seats facing the board, about 0.5 m apart; exactly ONE loose pile of paper sheets on the long laboratory bench with drawers along the side wall; desk lamps; ONE plain smooth wooden door in the wall opposite the blackboard, lever handle on the RIGHT side of the door leaf as seen from inside the room, hinges on the left, the door opens into the room. CAMERA K1: in the corner by the windows next to the RIGHT end of the blackboard, looking diagonally back into the room; the blackboard runs along the RIGHT edge of the frame; in the background the long laboratory bench with drawers along the side wall and the wall with the closed wooden door. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short dark-brown slightly tousled hair; a grey-olive collared shirt with a chest pocket, sleeves rolled to the elbows; black trousers; dark-grey shoes; no tie, no glasses, no jewellery. SHOT: close two-shot from a lower camera at chest height. Vera frame-LEFT, nearer; Marek frame-RIGHT, slightly farther; they stand shoulder to shoulder in front of the blackboard, facing it (three-quarter view toward the camera), both looking at the schematic (state B), not at each other. Vera holds the yellow chalk in her RIGHT hand, Marek the white chalk in his RIGHT hand. Lively, focused faces, both mouths closed. RULES: EXACTLY TWO people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at each other, shoulder in foreground
```

#### Blok 6 — Scena 7, UJ8-07 — TRYB KLATEK (start + koniec)

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | ogólny (lustrzany do UJ8-02) |
| Kamera / kąt | K2, STATYCZNA — TRYB KLATEK (start + koniec) |
| Kto w kadrze i co robi | Marek (prawa, bliżej) i Vera (lewa, dalej) stoją przy tablicy |
| Emocja | swobodnie, rutynowo |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | start: oboje stoją z kredą; krzesła puste i nieprzesunięte |
| Dołącz (obrazy z repo) | wynik bloku B1 `E01_SC07_BAZA_laboratorium.png` (jeśli powstał; inaczej `media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg`); `media/referencje/postacie/VERA_P2_35_glowny.jpg`; `media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg` |
| Plik wyniku | `E01_SC07_UJ8-07_start.png` oraz `E01_SC07_UJ8-07_koniec.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, late evening: the room is lit only by warm desk lamps (no overhead fluorescent lights), the windows are dark with night city lights; colour grade slightly warm-desaturated, a faded warm-neutral palette (beige, faded gold, olive, matte brown), between cold and warm. No modern computers, no smartphones. PROPS IN THE LAB (exact counts): exactly ONE green blackboard with an abstract schematic of rectangles and arrows drawn in two chalk colours, white and yellow, with NO letters and NO numbers; exactly ONE white chalk stick and exactly ONE yellow chalk stick; exactly TWO plain wooden chairs standing about 1.5 m in front of the blackboard with their seats facing the board, about 0.5 m apart; exactly ONE loose pile of paper sheets on the long laboratory bench with drawers along the side wall; desk lamps; ONE plain smooth wooden door in the wall opposite the blackboard, lever handle on the RIGHT side of the door leaf as seen from inside the room, hinges on the left, the door opens into the room. CAMERA K2: in the corner by the laboratory benches next to the LEFT end of the blackboard, looking diagonally back into the room; the blackboard runs along the LEFT edge of the frame; in the background two tall dark windows with night city lights and the wall with the closed wooden door. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short dark-brown slightly tousled hair; a grey-olive collared shirt with a chest pocket, sleeves rolled to the elbows; black trousers; dark-grey shoes; no tie, no glasses, no jewellery. SHOT (START FRAME): wide shot. Marek frame-RIGHT, nearer to the camera; Vera frame-LEFT, farther; both stand at the blackboard (which runs along the LEFT edge of the frame), facing it, Marek with the white chalk in his RIGHT hand, Vera with the yellow chalk in her RIGHT hand. Both wooden chairs and the free floor in front of the board are fully visible; the chairs are EMPTY, about 1.5 m from the board, seats facing the board. Relaxed, routine. RULES: EXACTLY TWO people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, chair moved, person sitting beside a chair
```

Prompt — klatka końcowa (wklej jako osobną wiadomość po akceptacji startu; dołącz wynik `E01_SC07_UJ8-07_start.png` oraz te same pliki):
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, late evening: the room is lit only by warm desk lamps (no overhead fluorescent lights), the windows are dark with night city lights; colour grade slightly warm-desaturated, a faded warm-neutral palette (beige, faded gold, olive, matte brown), between cold and warm. No modern computers, no smartphones. PROPS IN THE LAB (exact counts): exactly ONE green blackboard with an abstract schematic of rectangles and arrows drawn in two chalk colours, white and yellow, with NO letters and NO numbers; exactly ONE white chalk stick and exactly ONE yellow chalk stick; exactly TWO plain wooden chairs standing about 1.5 m in front of the blackboard with their seats facing the board, about 0.5 m apart; exactly ONE loose pile of paper sheets on the long laboratory bench with drawers along the side wall; desk lamps; ONE plain smooth wooden door in the wall opposite the blackboard, lever handle on the RIGHT side of the door leaf as seen from inside the room, hinges on the left, the door opens into the room. CAMERA K2: in the corner by the laboratory benches next to the LEFT end of the blackboard, looking diagonally back into the room; the blackboard runs along the LEFT edge of the frame; in the background two tall dark windows with night city lights and the wall with the closed wooden door. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short dark-brown slightly tousled hair; a grey-olive collared shirt with a chest pocket, sleeves rolled to the elbows; black trousers; dark-grey shoes; no tie, no glasses, no jewellery. SHOT (END FRAME, same camera, same framing, same light): both now sit side by side on the two wooden chairs facing the blackboard, shoulders almost touching: Vera on the chair farther from the camera (frame-LEFT), Marek on the chair nearer the camera (frame-RIGHT). The chairs have NOT moved. Both chalk sticks (one white, one yellow) lie on the chalk ledge of the board. Neutral, relaxed faces, mouths closed, looking at the board. RULES: EXACTLY TWO people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, chair moved, person sitting beside a chair
```

#### Blok 7 — Scena 7, UJ8-08

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | średni |
| Kamera / kąt | K2, statyczna |
| Kto w kadrze i co robi | Marek siedzi (pierwszy plan); Vera dalej przy lewej krawędzi, nieostra |
| Emocja | namysł, brwi lekko uniesione |
| Czy mówi w tym ujęciu | TAK — Marek, okno 1,50–3,30 s; klatka startowa: usta zamknięte; **aktualizacja ECHO-213, 2026-12-09: okno ust było jak wyżej → jest 1,49–3,37 s** (pomiar sygnału finalnego audio, karta A0.4; wcześniejsze okno zostaje jako ślad) |
| Ciągłość | oboje siedzą; kreda na półce |
| Dołącz (obrazy z repo) | wynik bloku B1 `E01_SC07_BAZA_laboratorium.png` (jeśli powstał; inaczej `media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg`); `media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg`; `media/referencje/postacie/DABROWSKI_P2_41_3_4_lewo.jpg` (kierunek sprawdzić jak wyżej); `media/referencje/postacie/VERA_P2_35_glowny.jpg` |
| Plik wyniku | `E01_SC07_UJ8-08_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, late evening: the room is lit only by warm desk lamps (no overhead fluorescent lights), the windows are dark with night city lights; colour grade slightly warm-desaturated, a faded warm-neutral palette (beige, faded gold, olive, matte brown), between cold and warm. No modern computers, no smartphones. PROPS IN THE LAB (exact counts): exactly ONE green blackboard with an abstract schematic of rectangles and arrows drawn in two chalk colours, white and yellow, with NO letters and NO numbers; exactly ONE white chalk stick and exactly ONE yellow chalk stick; exactly TWO plain wooden chairs standing about 1.5 m in front of the blackboard with their seats facing the board, about 0.5 m apart; exactly ONE loose pile of paper sheets on the long laboratory bench with drawers along the side wall; desk lamps; ONE plain smooth wooden door in the wall opposite the blackboard, lever handle on the RIGHT side of the door leaf as seen from inside the room, hinges on the left, the door opens into the room. CAMERA K2: in the corner by the laboratory benches next to the LEFT end of the blackboard, looking diagonally back into the room; the blackboard runs along the LEFT edge of the frame; in the background two tall dark windows with night city lights and the wall with the closed wooden door. CHARACTERS: Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short dark-brown slightly tousled hair; a grey-olive collared shirt with a chest pocket, sleeves rolled to the elbows; black trousers; dark-grey shoes; no tie, no glasses, no jewellery. Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. SHOT: medium shot of Marek seated on his wooden chair, three-quarter view, looking frame-LEFT and up at the schematic on the blackboard (NOT at Vera). Vera sits farther from the camera at the LEFT edge of the frame, softly out of focus, looking at him. Marek thoughtful, eyebrows slightly raised, mouth closed. RULES: EXACTLY TWO people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, Vera in the foreground
```

#### Blok 8 — Scena 7, UJ8-09

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | zbliżenie (od piersi) |
| Kamera / kąt | K1, statyczna |
| Kto w kadrze i co robi | Vera siedzi, sama; Marek poza kadrem z prawej |
| Emocja | zaciekawienie, spokój |
| Czy mówi w tym ujęciu | TAK — Vera, „Co?” (okno do przeliczenia po nagraniu); klatka startowa: usta zamknięte; **aktualizacja ECHO-213, 2026-12-09: okno ust było jak wyżej → jest 1,28–1,83 s** (pomiar sygnału finalnego audio, karta A0.4; wcześniejsze okno zostaje jako ślad) |
| Ciągłość | siedzi; kreda na półce |
| Dołącz (obrazy z repo) | wynik bloku B1 `E01_SC07_BAZA_laboratorium.png` (jeśli powstał; inaczej `media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg`); `media/referencje/postacie/VERA_P2_35_glowny.jpg`; `media/referencje/postacie/VERA_P2_35_3_4_prawo.jpg` (uwaga: karta sc. 7 każe sprawdzić kierunek twarzy na tym obrazie — kierunek w kadrze określa prompt) |
| Plik wyniku | `E01_SC07_UJ8-09_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, late evening: the room is lit only by warm desk lamps (no overhead fluorescent lights), the windows are dark with night city lights; colour grade slightly warm-desaturated, a faded warm-neutral palette (beige, faded gold, olive, matte brown), between cold and warm. No modern computers, no smartphones. PROPS IN THE LAB (exact counts): exactly ONE green blackboard with an abstract schematic of rectangles and arrows drawn in two chalk colours, white and yellow, with NO letters and NO numbers; exactly ONE white chalk stick and exactly ONE yellow chalk stick; exactly TWO plain wooden chairs standing about 1.5 m in front of the blackboard with their seats facing the board, about 0.5 m apart; exactly ONE loose pile of paper sheets on the long laboratory bench with drawers along the side wall; desk lamps; ONE plain smooth wooden door in the wall opposite the blackboard, lever handle on the RIGHT side of the door leaf as seen from inside the room, hinges on the left, the door opens into the room. CAMERA K1: in the corner by the windows next to the RIGHT end of the blackboard, looking diagonally back into the room; the blackboard runs along the RIGHT edge of the frame; in the background the long laboratory bench with drawers along the side wall and the wall with the closed wooden door. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. SHOT: close-up of Vera alone from the chest up, seated on her wooden chair, three-quarter view, looking frame-RIGHT (toward Marek, who is off-frame on the right). Calm, curious face, mouth closed. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, second person
```

#### Blok 9 — Scena 7, UJ8-10 — **WSTRZYMANE (PRZYJĘTY — nie generować; tylko eksport wg paczki poprawek 01 §2 → `E01_SC07_UJ8-10_start_1920x1080.png`)**

| Pole | Wartość |
|---|---|
| Czas klipu | 11 s |
| Plan | zbliżenie ciaśniejsze, kamera niżej (inny kadr niż UJ8-08) |
| Kamera / kąt | K2, statyczna |
| Kto w kadrze i co robi | Marek sam; Vera poza kadrem |
| Emocja | cicho, szczerze, cień ciepła |
| Czy mówi w tym ujęciu | TAK — Marek, okno 1,50–6,73 s; klatka startowa: usta zamknięte; **aktualizacja ECHO-213, 2026-12-09: okno ust było jak wyżej → jest 1,50–6,74 s** (pomiar sygnału finalnego audio, karta A0.4; wcześniejsze okno zostaje jako ślad) |
| Ciągłość | siedzi |
| Dołącz (obrazy z repo) | wynik bloku B1 `E01_SC07_BAZA_laboratorium.png` (jeśli powstał; inaczej `media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg`); `media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg`; `media/referencje/postacie/DABROWSKI_P2_41_3_4_lewo.jpg` (kierunek sprawdzić jak wyżej) |
| Plik wyniku | `E01_SC07_UJ8-10_start.png` — PRZYJĘTY w paczce 01 (§2, `media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/`); jedyne zadanie: eksport `E01_SC07_UJ8-10_start_1920x1080.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, late evening: the room is lit only by warm desk lamps (no overhead fluorescent lights), the windows are dark with night city lights; colour grade slightly warm-desaturated, a faded warm-neutral palette (beige, faded gold, olive, matte brown), between cold and warm. No modern computers, no smartphones. PROPS IN THE LAB (exact counts): exactly ONE green blackboard with an abstract schematic of rectangles and arrows drawn in two chalk colours, white and yellow, with NO letters and NO numbers; exactly ONE white chalk stick and exactly ONE yellow chalk stick; exactly TWO plain wooden chairs standing about 1.5 m in front of the blackboard with their seats facing the board, about 0.5 m apart; exactly ONE loose pile of paper sheets on the long laboratory bench with drawers along the side wall; desk lamps; ONE plain smooth wooden door in the wall opposite the blackboard, lever handle on the RIGHT side of the door leaf as seen from inside the room, hinges on the left, the door opens into the room. CAMERA K2: in the corner by the laboratory benches next to the LEFT end of the blackboard, looking diagonally back into the room; the blackboard runs along the LEFT edge of the frame; in the background two tall dark windows with night city lights and the wall with the closed wooden door. CHARACTERS: Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short dark-brown slightly tousled hair; a grey-olive collared shirt with a chest pocket, sleeves rolled to the elbows; black trousers; dark-grey shoes; no tie, no glasses, no jewellery. SHOT: tighter close-up of Marek alone from a slightly lower angle, seated, looking frame-LEFT and up at the blackboard, not at Vera (she is off-frame). Quiet, sincere face with a hint of warmth, mouth closed. Dark windows softly out of focus behind him. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, second person
```

#### Blok 10 — Scena 7, UJ8-11 — **WSTRZYMANE (W PACZCE POPRAWEK 01 — sekcja 3.3, prompt tylko tam)**

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | zbliżona dwójka siedząca, na wprost |
| Kamera / kąt | K4, statyczna |
| Kto w kadrze i co robi | Vera (lewa) patrzy na Marka; Marek (prawa) patrzy na tablicę |
| Emocja | Vera: miękkie oczy; Marek: neutralnie |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | drzwi w tle ZAMKNIĘTE; oboje siedzą |
| Dołącz (obrazy z repo) | wynik bloku B1 `E01_SC07_BAZA_laboratorium.png` (jeśli powstał; inaczej `media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg`); `media/referencje/postacie/VERA_P2_35_glowny.jpg`; `media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg` |
| Plik wyniku | `E01_SC07_UJ8-11_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, late evening: the room is lit only by warm desk lamps (no overhead fluorescent lights), the windows are dark with night city lights; colour grade slightly warm-desaturated, a faded warm-neutral palette (beige, faded gold, olive, matte brown), between cold and warm. No modern computers, no smartphones. PROPS IN THE LAB (exact counts): exactly ONE green blackboard with an abstract schematic of rectangles and arrows drawn in two chalk colours, white and yellow, with NO letters and NO numbers; exactly ONE white chalk stick and exactly ONE yellow chalk stick; exactly TWO plain wooden chairs standing about 1.5 m in front of the blackboard with their seats facing the board, about 0.5 m apart; exactly ONE loose pile of paper sheets on the long laboratory bench with drawers along the side wall; desk lamps; ONE plain smooth wooden door in the wall opposite the blackboard, lever handle on the RIGHT side of the door leaf as seen from inside the room, hinges on the left, the door opens into the room. CAMERA K4: standing at the blackboard with its back to the board, looking into the room toward the wall with the closed wooden door; the windows are at the LEFT side of the frame, the end of the long laboratory bench at the RIGHT side. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short dark-brown slightly tousled hair; a grey-olive collared shirt with a chest pocket, sleeves rolled to the elbows; black trousers; dark-grey shoes; no tie, no glasses, no jewellery. SHOT: close two-shot, straight on, of the two seated on the wooden chairs facing the camera: Vera frame-LEFT looking frame-RIGHT at Marek with soft eyes; Marek frame-RIGHT looking at the blackboard just above the lens, neutral face. Behind them the wall with the plain wooden door, CLOSED. Mouths closed, nobody moves. RULES: EXACTLY TWO people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, open door, smiling
```

#### Blok 11 — Scena 7, UJ8-12 — **WSTRZYMANE (W PACZCE POPRAWEK 01 — sekcja 3.4, prompt tylko tam)**

| Pole | Wartość |
|---|---|
| Czas klipu | 6 s |
| Plan | zbliżenie bliższe niż UJ8-09 |
| Kamera / kąt | K1, statyczna |
| Kto w kadrze i co robi | Vera sama |
| Emocja | cicho, poważnie, zmęczona duma |
| Czy mówi w tym ujęciu | TAK — Vera, okno 1,50–3,49 s; klatka startowa: usta zamknięte; **aktualizacja ECHO-213, 2026-12-09: okno ust było jak wyżej → jest 1,51–4,02 s** (pomiar sygnału finalnego audio, karta A0.4; wcześniejsze okno zostaje jako ślad) |
| Ciągłość | siedzi |
| Dołącz (obrazy z repo) | wynik bloku B1 `E01_SC07_BAZA_laboratorium.png` (jeśli powstał; inaczej `media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg`); `media/referencje/postacie/VERA_P2_35_glowny.jpg`; `media/referencje/postacie/VERA_P2_35_3_4_prawo.jpg` (uwaga: karta sc. 7 każe sprawdzić kierunek twarzy na tym obrazie — kierunek w kadrze określa prompt) |
| Plik wyniku | `E01_SC07_UJ8-12_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, late evening: the room is lit only by warm desk lamps (no overhead fluorescent lights), the windows are dark with night city lights; colour grade slightly warm-desaturated, a faded warm-neutral palette (beige, faded gold, olive, matte brown), between cold and warm. No modern computers, no smartphones. PROPS IN THE LAB (exact counts): exactly ONE green blackboard with an abstract schematic of rectangles and arrows drawn in two chalk colours, white and yellow, with NO letters and NO numbers; exactly ONE white chalk stick and exactly ONE yellow chalk stick; exactly TWO plain wooden chairs standing about 1.5 m in front of the blackboard with their seats facing the board, about 0.5 m apart; exactly ONE loose pile of paper sheets on the long laboratory bench with drawers along the side wall; desk lamps; ONE plain smooth wooden door in the wall opposite the blackboard, lever handle on the RIGHT side of the door leaf as seen from inside the room, hinges on the left, the door opens into the room. CAMERA K1: in the corner by the windows next to the RIGHT end of the blackboard, looking diagonally back into the room; the blackboard runs along the RIGHT edge of the frame; in the background the long laboratory bench with drawers along the side wall and the wall with the closed wooden door. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. SHOT: close-up of Vera alone, tighter than a chest-up shot (head and shoulders), seated, three-quarter view, looking frame-RIGHT at Marek (off-frame). Quiet, serious face, mouth closed. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, second person
```

#### Blok 12 — Scena 7, UJ8-13

| Pole | Wartość |
|---|---|
| Czas klipu | 6 s |
| Plan | zbliżenie |
| Kamera / kąt | K2, statyczna |
| Kto w kadrze i co robi | Marek sam; po kwestii odwraca twarz ku Verze |
| Emocja | cicho, ciepło |
| Czy mówi w tym ujęciu | TAK — Marek, okno 1,50–3,33 s; klatka startowa: usta zamknięte; **aktualizacja ECHO-213, 2026-12-09: okno ust było jak wyżej → jest 1,50–2,39 s** (pomiar sygnału finalnego audio, karta A0.4; wcześniejsze okno zostaje jako ślad) |
| Ciągłość | siedzi; na starcie patrzy na tablicę |
| Dołącz (obrazy z repo) | wynik bloku B1 `E01_SC07_BAZA_laboratorium.png` (jeśli powstał; inaczej `media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg`); `media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg`; `media/referencje/postacie/DABROWSKI_P2_41_3_4_lewo.jpg` (kierunek sprawdzić jak wyżej) |
| Plik wyniku | `E01_SC07_UJ8-13_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, late evening: the room is lit only by warm desk lamps (no overhead fluorescent lights), the windows are dark with night city lights; colour grade slightly warm-desaturated, a faded warm-neutral palette (beige, faded gold, olive, matte brown), between cold and warm. No modern computers, no smartphones. PROPS IN THE LAB (exact counts): exactly ONE green blackboard with an abstract schematic of rectangles and arrows drawn in two chalk colours, white and yellow, with NO letters and NO numbers; exactly ONE white chalk stick and exactly ONE yellow chalk stick; exactly TWO plain wooden chairs standing about 1.5 m in front of the blackboard with their seats facing the board, about 0.5 m apart; exactly ONE loose pile of paper sheets on the long laboratory bench with drawers along the side wall; desk lamps; ONE plain smooth wooden door in the wall opposite the blackboard, lever handle on the RIGHT side of the door leaf as seen from inside the room, hinges on the left, the door opens into the room. CAMERA K2: in the corner by the laboratory benches next to the LEFT end of the blackboard, looking diagonally back into the room; the blackboard runs along the LEFT edge of the frame; in the background two tall dark windows with night city lights and the wall with the closed wooden door. CHARACTERS: Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short dark-brown slightly tousled hair; a grey-olive collared shirt with a chest pocket, sleeves rolled to the elbows; black trousers; dark-grey shoes; no tie, no glasses, no jewellery. SHOT: close-up of Marek alone, seated, three-quarter view, looking frame-LEFT and up at the blackboard (Vera is off-frame on the left). Quiet, warm face, mouth closed. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, second person
```

#### Blok 13 — Scena 7, UJ8-14

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | ciasna dwójka (ciaśniej niż UJ8-11) |
| Kamera / kąt | K4, statyczna |
| Kto w kadrze i co robi | Vera (lewa) i Marek (prawa), twarze blisko, patrzą sobie w oczy |
| Emocja | cisza, napięcie bez dramatu; bez uśmiechu |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | oboje siedzą |
| Dołącz (obrazy z repo) | wynik bloku B1 `E01_SC07_BAZA_laboratorium.png` (jeśli powstał; inaczej `media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg`); `media/referencje/postacie/VERA_P2_35_glowny.jpg`; `media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg` |
| Plik wyniku | `E01_SC07_UJ8-14_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, late evening: the room is lit only by warm desk lamps (no overhead fluorescent lights), the windows are dark with night city lights; colour grade slightly warm-desaturated, a faded warm-neutral palette (beige, faded gold, olive, matte brown), between cold and warm. No modern computers, no smartphones. PROPS IN THE LAB (exact counts): exactly ONE green blackboard with an abstract schematic of rectangles and arrows drawn in two chalk colours, white and yellow, with NO letters and NO numbers; exactly ONE white chalk stick and exactly ONE yellow chalk stick; exactly TWO plain wooden chairs standing about 1.5 m in front of the blackboard with their seats facing the board, about 0.5 m apart; exactly ONE loose pile of paper sheets on the long laboratory bench with drawers along the side wall; desk lamps; ONE plain smooth wooden door in the wall opposite the blackboard, lever handle on the RIGHT side of the door leaf as seen from inside the room, hinges on the left, the door opens into the room. CAMERA K4: standing at the blackboard with its back to the board, looking into the room toward the wall with the closed wooden door; the windows are at the LEFT side of the frame, the end of the long laboratory bench at the RIGHT side. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short dark-brown slightly tousled hair; a grey-olive collared shirt with a chest pocket, sleeves rolled to the elbows; black trousers; dark-grey shoes; no tie, no glasses, no jewellery. SHOT: tight frontal two-shot, faces close together: Vera frame-LEFT looking frame-RIGHT, Marek frame-RIGHT looking frame-LEFT; they look into each other's eyes. No smile, no touching, no kiss; quiet, understated tension. Mouths closed. RULES: EXACTLY TWO people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, kiss, touching, dramatic expression
```

#### Blok 14 — Scena 7, UJ8-15 — TRYB KLATEK (start + koniec)

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | średni (szerszy niż UJ8-14) |
| Kamera / kąt | K4, STATYCZNA — TRYB KLATEK |
| Kto w kadrze i co robi | oboje siedzą na krzesłach; Marek za chwilę wstaje i idzie do blatu |
| Emocja | Marek odrywa wzrok; Vera patrzy w dół |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | 1 stos kartek na blacie; krzesło Marka zostaje w miejscu |
| Dołącz (obrazy z repo) | wynik bloku B1 `E01_SC07_BAZA_laboratorium.png` (jeśli powstał; inaczej `media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg`); `media/referencje/postacie/VERA_P2_35_glowny.jpg`; `media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg` |
| Plik wyniku | `E01_SC07_UJ8-15_start.png` oraz `E01_SC07_UJ8-15_koniec.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, late evening: the room is lit only by warm desk lamps (no overhead fluorescent lights), the windows are dark with night city lights; colour grade slightly warm-desaturated, a faded warm-neutral palette (beige, faded gold, olive, matte brown), between cold and warm. No modern computers, no smartphones. PROPS IN THE LAB (exact counts): exactly ONE green blackboard with an abstract schematic of rectangles and arrows drawn in two chalk colours, white and yellow, with NO letters and NO numbers; exactly ONE white chalk stick and exactly ONE yellow chalk stick; exactly TWO plain wooden chairs standing about 1.5 m in front of the blackboard with their seats facing the board, about 0.5 m apart; exactly ONE loose pile of paper sheets on the long laboratory bench with drawers along the side wall; desk lamps; ONE plain smooth wooden door in the wall opposite the blackboard, lever handle on the RIGHT side of the door leaf as seen from inside the room, hinges on the left, the door opens into the room. CAMERA K4: standing at the blackboard with its back to the board, looking into the room toward the wall with the closed wooden door; the windows are at the LEFT side of the frame, the end of the long laboratory bench at the RIGHT side. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short dark-brown slightly tousled hair; a grey-olive collared shirt with a chest pocket, sleeves rolled to the elbows; black trousers; dark-grey shoes; no tie, no glasses, no jewellery. SHOT (START FRAME): medium shot, wider than a two-shot: both seated on the two wooden chairs facing the camera, Vera frame-LEFT, Marek frame-RIGHT, still looking at each other; both chairs fully visible; at the RIGHT edge of the frame the end of the laboratory bench with exactly ONE loose pile of paper sheets on it. The door behind them is closed. RULES: EXACTLY TWO people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, chair moved, Vera standing
```

Prompt — klatka końcowa (wklej jako osobną wiadomość po akceptacji startu; dołącz wynik `E01_SC07_UJ8-15_start.png` oraz te same pliki):
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, late evening: the room is lit only by warm desk lamps (no overhead fluorescent lights), the windows are dark with night city lights; colour grade slightly warm-desaturated, a faded warm-neutral palette (beige, faded gold, olive, matte brown), between cold and warm. No modern computers, no smartphones. PROPS IN THE LAB (exact counts): exactly ONE green blackboard with an abstract schematic of rectangles and arrows drawn in two chalk colours, white and yellow, with NO letters and NO numbers; exactly ONE white chalk stick and exactly ONE yellow chalk stick; exactly TWO plain wooden chairs standing about 1.5 m in front of the blackboard with their seats facing the board, about 0.5 m apart; exactly ONE loose pile of paper sheets on the long laboratory bench with drawers along the side wall; desk lamps; ONE plain smooth wooden door in the wall opposite the blackboard, lever handle on the RIGHT side of the door leaf as seen from inside the room, hinges on the left, the door opens into the room. CAMERA K4: standing at the blackboard with its back to the board, looking into the room toward the wall with the closed wooden door; the windows are at the LEFT side of the frame, the end of the long laboratory bench at the RIGHT side. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short dark-brown slightly tousled hair; a grey-olive collared shirt with a chest pocket, sleeves rolled to the elbows; black trousers; dark-grey shoes; no tie, no glasses, no jewellery. SHOT (END FRAME, same camera, framing and light): Marek now stands at the laboratory bench at the RIGHT edge of the frame, side-on to the camera, both hands on the pile of papers; Vera still sits on her chair frame-LEFT, looking down; Marek's chair stands EMPTY in the same place. The door is closed. Mouths closed. RULES: EXACTLY TWO people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, chair moved, Vera standing
```

#### Blok 15 — Scena 7, UJ8-16

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s |
| Plan | średni |
| Kamera / kąt | K2, statyczna |
| Kto w kadrze i co robi | Marek przy blacie (pierwszy plan); Vera dalej przy lewej krawędzi, siedzi, nieostra |
| Emocja | rzeczowo, nie patrzy na Verę |
| Czy mówi w tym ujęciu | TAK — Marek, okno 1,30–4,51 s; klatka startowa: usta zamknięte; **aktualizacja ECHO-213, 2026-12-09: okno ust było jak wyżej → jest 1,30–4,53 s** (pomiar sygnału finalnego audio, karta A0.4; wcześniejsze okno zostaje jako ślad) |
| Ciągłość | Marek składa kartki obiema rękami; Vera siedzi |
| Dołącz (obrazy z repo) | wynik bloku B1 `E01_SC07_BAZA_laboratorium.png` (jeśli powstał; inaczej `media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg`); `media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg`; `media/referencje/postacie/VERA_P2_35_glowny.jpg` |
| Plik wyniku | `E01_SC07_UJ8-16_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, late evening: the room is lit only by warm desk lamps (no overhead fluorescent lights), the windows are dark with night city lights; colour grade slightly warm-desaturated, a faded warm-neutral palette (beige, faded gold, olive, matte brown), between cold and warm. No modern computers, no smartphones. PROPS IN THE LAB (exact counts): exactly ONE green blackboard with an abstract schematic of rectangles and arrows drawn in two chalk colours, white and yellow, with NO letters and NO numbers; exactly ONE white chalk stick and exactly ONE yellow chalk stick; exactly TWO plain wooden chairs standing about 1.5 m in front of the blackboard with their seats facing the board, about 0.5 m apart; exactly ONE loose pile of paper sheets on the long laboratory bench with drawers along the side wall; desk lamps; ONE plain smooth wooden door in the wall opposite the blackboard, lever handle on the RIGHT side of the door leaf as seen from inside the room, hinges on the left, the door opens into the room. CAMERA K2: in the corner by the laboratory benches next to the LEFT end of the blackboard, looking diagonally back into the room; the blackboard runs along the LEFT edge of the frame; in the background two tall dark windows with night city lights and the wall with the closed wooden door. CHARACTERS: Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short dark-brown slightly tousled hair; a grey-olive collared shirt with a chest pocket, sleeves rolled to the elbows; black trousers; dark-grey shoes; no tie, no glasses, no jewellery. Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. SHOT: medium shot of Marek standing at the laboratory bench, turned toward it, his face in three-quarter view from the front-right, eyes down at the papers, squaring exactly ONE pile of paper sheets with both hands. Vera sits farther from the camera at the LEFT edge of the frame, softly out of focus, looking at him. Matter-of-fact face, mouth closed. RULES: EXACTLY TWO people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, Vera in the foreground
```

#### Blok 16 — Scena 7, UJ8-17 — TRYB KLATEK (start + koniec)

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s |
| Plan | średni Very |
| Kamera / kąt | K1, STATYCZNA — TRYB KLATEK |
| Kto w kadrze i co robi | Vera siedzi; w tle Marek przy blacie plecami; za chwilę Vera wstaje i idzie ku drzwiom |
| Emocja | spokojnie, pożegnanie bez ukłonu |
| Czy mówi w tym ujęciu | TAK — Vera, „Będę na ósmą. Dobranoc.” (okno 1,50–2,85 s ze starego nagrania, do ponownego pomiaru); klatka startowa: usta zamknięte; **aktualizacja ECHO-213, 2026-12-09: okno ust było jak wyżej → jest 1,51–3,75 s** (pomiar sygnału finalnego audio, karta A0.4; wcześniejsze okno zostaje jako ślad) |
| Ciągłość | drzwi ZAMKNIĘTE przez cały klip; krzesło zostaje w miejscu |
| Dołącz (obrazy z repo) | wynik bloku B1 `E01_SC07_BAZA_laboratorium.png` (jeśli powstał; inaczej `media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg`); `media/referencje/postacie/VERA_P2_35_glowny.jpg`; `media/referencje/postacie/VERA_P2_35_tyl.jpg`; `media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg`; `media/referencje/postacie/DABROWSKI_P2_41_tyl.jpg` |
| Plik wyniku | `E01_SC07_UJ8-17_start.png` oraz `E01_SC07_UJ8-17_koniec.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, late evening: the room is lit only by warm desk lamps (no overhead fluorescent lights), the windows are dark with night city lights; colour grade slightly warm-desaturated, a faded warm-neutral palette (beige, faded gold, olive, matte brown), between cold and warm. No modern computers, no smartphones. PROPS IN THE LAB (exact counts): exactly ONE green blackboard with an abstract schematic of rectangles and arrows drawn in two chalk colours, white and yellow, with NO letters and NO numbers; exactly ONE white chalk stick and exactly ONE yellow chalk stick; exactly TWO plain wooden chairs standing about 1.5 m in front of the blackboard with their seats facing the board, about 0.5 m apart; exactly ONE loose pile of paper sheets on the long laboratory bench with drawers along the side wall; desk lamps; ONE plain smooth wooden door in the wall opposite the blackboard, lever handle on the RIGHT side of the door leaf as seen from inside the room, hinges on the left, the door opens into the room. CAMERA K1: in the corner by the windows next to the RIGHT end of the blackboard, looking diagonally back into the room; the blackboard runs along the RIGHT edge of the frame; in the background the long laboratory bench with drawers along the side wall and the wall with the closed wooden door. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short dark-brown slightly tousled hair; a grey-olive collared shirt with a chest pocket, sleeves rolled to the elbows; black trousers; dark-grey shoes; no tie, no glasses, no jewellery. SHOT (START FRAME): medium shot of Vera seated on her wooden chair, looking frame-RIGHT toward Marek; in the background on the right Marek stands small and softly out of focus at the laboratory bench with his back to the camera, holding the pile of papers; in the background centre the wall with the plain wooden door, CLOSED. Calm face, mouth closed. RULES: EXACTLY TWO people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, open door, running, bowing, no bow, no head bow, no nodding greeting
```

Prompt — klatka końcowa (wklej jako osobną wiadomość po akceptacji startu; dołącz wynik `E01_SC07_UJ8-17_start.png` oraz te same pliki):
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, late evening: the room is lit only by warm desk lamps (no overhead fluorescent lights), the windows are dark with night city lights; colour grade slightly warm-desaturated, a faded warm-neutral palette (beige, faded gold, olive, matte brown), between cold and warm. No modern computers, no smartphones. PROPS IN THE LAB (exact counts): exactly ONE green blackboard with an abstract schematic of rectangles and arrows drawn in two chalk colours, white and yellow, with NO letters and NO numbers; exactly ONE white chalk stick and exactly ONE yellow chalk stick; exactly TWO plain wooden chairs standing about 1.5 m in front of the blackboard with their seats facing the board, about 0.5 m apart; exactly ONE loose pile of paper sheets on the long laboratory bench with drawers along the side wall; desk lamps; ONE plain smooth wooden door in the wall opposite the blackboard, lever handle on the RIGHT side of the door leaf as seen from inside the room, hinges on the left, the door opens into the room. CAMERA K1: in the corner by the windows next to the RIGHT end of the blackboard, looking diagonally back into the room; the blackboard runs along the RIGHT edge of the frame; in the background the long laboratory bench with drawers along the side wall and the wall with the closed wooden door. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short dark-brown slightly tousled hair; a grey-olive collared shirt with a chest pocket, sleeves rolled to the elbows; black trousers; dark-grey shoes; no tie, no glasses, no jewellery. SHOT (END FRAME, same camera, framing and light): Vera is seen from behind, standing about 1.5 m in front of the CLOSED wooden door, walking calmly toward it; her chair stands EMPTY in the same place; Marek still small and soft at the bench in the background on the right. RULES: EXACTLY TWO people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, open door, running, bowing, no bow, no head bow, no nodding greeting
```

#### Blok 17 — Scena 7, UJ8-18

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | średni |
| Kamera / kąt | K2, statyczna |
| Kto w kadrze i co robi | Marek przy blacie (prawa) patrzy za Verą; Vera mała w głębi przed drzwiami |
| Emocja | Marek: zamyślenie |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | = koniec UJ8-17; stos kartek w LEWEJ ręce Marka; drzwi zamknięte na starcie (otworzą się w klipie) |
| Dołącz (obrazy z repo) | wynik bloku B1 `E01_SC07_BAZA_laboratorium.png` (jeśli powstał; inaczej `media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg`); `media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg`; `media/referencje/postacie/VERA_P2_35_glowny.jpg`; `media/referencje/postacie/VERA_P2_35_tyl.jpg` |
| Plik wyniku | `E01_SC07_UJ8-18_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, late evening: the room is lit only by warm desk lamps (no overhead fluorescent lights), the windows are dark with night city lights; colour grade slightly warm-desaturated, a faded warm-neutral palette (beige, faded gold, olive, matte brown), between cold and warm. No modern computers, no smartphones. PROPS IN THE LAB (exact counts): exactly ONE green blackboard with an abstract schematic of rectangles and arrows drawn in two chalk colours, white and yellow, with NO letters and NO numbers; exactly ONE white chalk stick and exactly ONE yellow chalk stick; exactly TWO plain wooden chairs standing about 1.5 m in front of the blackboard with their seats facing the board, about 0.5 m apart; exactly ONE loose pile of paper sheets on the long laboratory bench with drawers along the side wall; desk lamps; ONE plain smooth wooden door in the wall opposite the blackboard, lever handle on the RIGHT side of the door leaf as seen from inside the room, hinges on the left, the door opens into the room. CAMERA K2: in the corner by the laboratory benches next to the LEFT end of the blackboard, looking diagonally back into the room; the blackboard runs along the LEFT edge of the frame; in the background two tall dark windows with night city lights and the wall with the closed wooden door. CHARACTERS: Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short dark-brown slightly tousled hair; a grey-olive collared shirt with a chest pocket, sleeves rolled to the elbows; black trousers; dark-grey shoes; no tie, no glasses, no jewellery. Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. SHOT: medium shot: Marek stands frame-RIGHT at the laboratory bench, holding the pile of papers in his LEFT hand, his head turned toward the door; in the depth of the frame, in the centre, Vera stands small, seen from behind, about 1.5 m in front of the CLOSED plain wooden door (lever handle on the right side of the leaf, hinges on the left). Mouths closed. RULES: EXACTLY TWO people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, open door, Vera close to camera, no bow, no head bow, no nodding greeting
```

#### Blok 18 — Scena 7, UJ8-19 — **WSTRZYMANE (czeka na: przyjęcie `E01_SC07_UJ8-01_start_v3.png` z paczki poprawek 01, sekcja 3.1)**

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | insert (jak UJ8-01) |
| Kamera / kąt | K3, statyczna |
| Kto w kadrze i co robi | nikt; tablica w stanie B |
| Emocja | — |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | stan B tablicy (= koniec UJ8-02); kreda na półce |
| Dołącz (obrazy z repo) | `media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg` (albo wynik bloku B1, jeśli powstał); wynik bloku UJ8-01 `E01_SC07_UJ8-01_start_v3.png` (ten sam kadr; przyjęta wersja z paczki poprawek 01, sekcja 3.1) |
| Plik wyniku | `E01_SC07_UJ8-19_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, late evening: the room is lit only by warm desk lamps (no overhead fluorescent lights), the windows are dark with night city lights; colour grade slightly warm-desaturated, a faded warm-neutral palette (beige, faded gold, olive, matte brown), between cold and warm. No modern computers, no smartphones. PROPS IN THE LAB (exact counts): exactly ONE green blackboard with an abstract schematic of rectangles and arrows drawn in two chalk colours, white and yellow, with NO letters and NO numbers; exactly ONE white chalk stick and exactly ONE yellow chalk stick; exactly TWO plain wooden chairs standing about 1.5 m in front of the blackboard with their seats facing the board, about 0.5 m apart; exactly ONE loose pile of paper sheets on the long laboratory bench with drawers along the side wall; desk lamps; ONE plain smooth wooden door in the wall opposite the blackboard, lever handle on the RIGHT side of the door leaf as seen from inside the room, hinges on the left, the door opens into the room. CAMERA K3: in the middle of the room, straight on to the blackboard. SHOT: exactly the same close shot of the green blackboard as the attached UJ8-01 image (same framing, same schematic), but in board state B: the schematic now HAS one short extra white chalk arrow between the two central rectangles and one small yellow correction mark next to it. On the chalk ledge lie exactly ONE white chalk stick and exactly ONE yellow chalk stick. Warm desk-lamp light from the left. RULES: NO people, no hands, no shadows of people. No text, letters, numbers, logos, stickers, watermarks or captions anywhere.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, people, hands, shadows of people, letters on the board
```

#### Blok 19 — Scena 7, UJ8-20 — **WSTRZYMANE (W PACZCE POPRAWEK 01 — sekcja 3.5, prompt tylko tam)**

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | ogólny |
| Kamera / kąt | KA, statyczna |
| Kto w kadrze i co robi | Vera (lewa) miesza w garnku; Marek (prawa) czyta kartki przy stole |
| Emocja | zwykła codzienność, spokój |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | krzesełko dziecięce PUSTE; brak dziecka; drzwi w głębi korytarzyka zamknięte |
| Dołącz (obrazy z repo) | `M10_mirrored.png` (prepared per `INSTRUKCJA_DLA_CZATU.md` step 4 item 3 = fix package 01 §0.6, from the source https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_glowny.jpg; attach the mirrored file, never the original; already mirrored — use as is) [ECHO-239: było — baza kuchni z bloku B2 → jest — M10_mirrored, B2 zastąpiony]; `media/referencje/postacie/VERA_P2_35_glowny.jpg`; `media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg` |
| Plik wyniku | `E01_SC07_UJ8-20_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, a different day: warm homely light from the ceiling lamp, daylight in the window; colour grade slightly warm-desaturated, a faded warm-neutral palette (warm yellow-beige, wooden furniture, slightly faded). No modern devices. THE KITCHEN (the kitchen of the attached M10_mirrored image (already mirrored — use as is); small, lived-in apartment kitchen; layout fixed for the whole scene): at the LEFT an electric stove with exactly ONE pot (its lid lies on the counter next to the stove) and a kettle, next to it a counter with drawers; further back on the left a refrigerator; on the back wall, from left to right: exactly ONE empty wooden child's high chair with a green seat standing against the wall, then an open doorway WITHOUT a door leading into a small hallway (the door at the far end of the hallway is CLOSED), then a dresser to the right of the doorway; on the right wall a window with a net curtain and a sink; a rug in the middle of the floor; at the RIGHT a round table with exactly THREE chairs (one on the doorway side, one at the back in front of the dresser, one at the front right). CAMERA KA: wide view of the whole kitchen as described, the stove fully in frame at the left, nobody close to the camera. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short dark-brown slightly tousled hair; a grey-olive collared shirt with a chest pocket, sleeves rolled to the elbows; black trousers; dark-grey shoes; no tie, no glasses, no jewellery. SHOT: wide shot of the kitchen. Vera stands frame-LEFT at the stove, side-on, stirring the pot with exactly ONE wooden spoon in her RIGHT hand. Marek sits frame-RIGHT on the back chair of the round table (in front of the dresser), facing the camera, reading exactly THREE loose sheets of paper held in his LEFT hand, his right hand on the table. The child's high chair against the back wall is EMPTY; no child anywhere. RULES: EXACTLY TWO people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, child, toys, readable text on papers
```

#### Blok 20 — Scena 7, UJ8-21

| Pole | Wartość |
|---|---|
| Czas klipu | 6 s |
| Plan | średni |
| Kamera / kąt | KB, statyczna |
| Kto w kadrze i co robi | Marek przy stole; Vera poza kadrem z lewej |
| Emocja | mimochodem, nie podnosi wzroku |
| Czy mówi w tym ujęciu | TAK — Marek, okno 1,30–4,15 s; klatka startowa: usta zamknięte; **aktualizacja ECHO-213, 2026-12-09: okno ust było jak wyżej → jest 1,27–4,56 s** (pomiar sygnału finalnego audio, karta A0.4; wcześniejsze okno zostaje jako ślad) |
| Ciągłość | kartki w LEWEJ ręce |
| Dołącz (obrazy z repo) | `M10_mirrored.png` (prepared per `INSTRUKCJA_DLA_CZATU.md` step 4 item 3 = fix package 01 §0.6, from the source https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_glowny.jpg; attach the mirrored file, never the original; already mirrored — use as is) [ECHO-239: było — baza kuchni z bloku B2 → jest — M10_mirrored, B2 zastąpiony]; `media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg`; `media/referencje/postacie/DABROWSKI_P2_41_3_4_lewo.jpg` (kierunek sprawdzić jak wyżej) |
| Plik wyniku | `E01_SC07_UJ8-21_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, a different day: warm homely light from the ceiling lamp, daylight in the window; colour grade slightly warm-desaturated, a faded warm-neutral palette (warm yellow-beige, wooden furniture, slightly faded). No modern devices. THE KITCHEN (the kitchen of the attached M10_mirrored image (already mirrored — use as is); small, lived-in apartment kitchen; layout fixed for the whole scene): at the LEFT an electric stove with exactly ONE pot (its lid lies on the counter next to the stove) and a kettle, next to it a counter with drawers; further back on the left a refrigerator; on the back wall, from left to right: exactly ONE empty wooden child's high chair with a green seat standing against the wall, then an open doorway WITHOUT a door leading into a small hallway (the door at the far end of the hallway is CLOSED), then a dresser to the right of the doorway; on the right wall a window with a net curtain and a sink; a rug in the middle of the floor; at the RIGHT a round table with exactly THREE chairs (one on the doorway side, one at the back in front of the dresser, one at the front right). CAMERA KB: from the window and sink side, turned about 45 degrees to the right of the main view, looking at the table and the doorway; the dresser and the doorway are in the background. CHARACTERS: Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short dark-brown slightly tousled hair; a grey-olive collared shirt with a chest pocket, sleeves rolled to the elbows; black trousers; dark-grey shoes; no tie, no glasses, no jewellery. SHOT: medium shot of Marek alone, seated at the round table, three-quarter view, eyes down at the THREE loose sheets of paper held in his LEFT hand; behind him the dresser and the open doorway without a door. Absent-minded, relaxed face, mouth closed. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, second person
```

#### Blok 21 — Scena 7, UJ8-22 — **WSTRZYMANE (PRZYJĘTY — nie generować; tylko eksport wg paczki poprawek 01 §2 → `E01_SC07_UJ8-22_start_1920x1080.png`)**

| Pole | Wartość |
|---|---|
| Czas klipu | 6 s |
| Plan | średni |
| Kamera / kąt | KC, statyczna |
| Kto w kadrze i co robi | Vera przy kuchence; Marek poza kadrem |
| Emocja | spokojnie, z pamięci, cień ciepła w kąciku ust |
| Czy mówi w tym ujęciu | TAK — Vera, okno 1,50–4,19 s; klatka startowa: usta zamknięte; **aktualizacja ECHO-213, 2026-12-09: okno ust było jak wyżej → jest 1,50–4,28 s** (pomiar sygnału finalnego audio, karta A0.4; wcześniejsze okno zostaje jako ślad) |
| Ciągłość | łyżka w PRAWEJ ręce, miesza |
| Dołącz (obrazy z repo) | `M10_mirrored.png` (prepared per `INSTRUKCJA_DLA_CZATU.md` step 4 item 3 = fix package 01 §0.6, from the source https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_glowny.jpg; attach the mirrored file, never the original; already mirrored — use as is) [ECHO-239: było — baza kuchni z bloku B2 → jest — M10_mirrored, B2 zastąpiony]; `media/referencje/postacie/VERA_P2_35_glowny.jpg`; `media/referencje/postacie/VERA_P2_35_3_4_prawo.jpg` (uwaga: karta sc. 7 każe sprawdzić kierunek twarzy na tym obrazie — kierunek w kadrze określa prompt) |
| Plik wyniku | `E01_SC07_UJ8-22_start.png` — PRZYJĘTY w paczce 01 (§2, `media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/`); jedyne zadanie: eksport `E01_SC07_UJ8-22_start_1920x1080.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, a different day: warm homely light from the ceiling lamp, daylight in the window; colour grade slightly warm-desaturated, a faded warm-neutral palette (warm yellow-beige, wooden furniture, slightly faded). No modern devices. THE KITCHEN (the kitchen of the attached M10_mirrored image (already mirrored — use as is); small, lived-in apartment kitchen; layout fixed for the whole scene): at the LEFT an electric stove with exactly ONE pot (its lid lies on the counter next to the stove) and a kettle, next to it a counter with drawers; further back on the left a refrigerator; on the back wall, from left to right: exactly ONE empty wooden child's high chair with a green seat standing against the wall, then an open doorway WITHOUT a door leading into a small hallway (the door at the far end of the hallway is CLOSED), then a dresser to the right of the doorway; on the right wall a window with a net curtain and a sink; a rug in the middle of the floor; at the RIGHT a round table with exactly THREE chairs (one on the doorway side, one at the back in front of the dresser, one at the front right). CAMERA KC: from the table side looking toward the stove; in the background the refrigerator, a shelf and the kitchen wall. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. SHOT: medium shot of Vera alone at the stove, three-quarter view, eyes down at the pot, stirring with exactly ONE wooden spoon in her RIGHT hand; the pot lid lies on the counter beside the stove; in the background the refrigerator, a shelf and the kitchen wall. Calm face with a hint of warmth at the corner of the mouth, mouth closed. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, second person
```

#### Blok 22 — Scena 7, UJ8-23 — TRYB KLATEK (start + koniec) — **WSTRZYMANE (W PACZCE POPRAWEK 01 — sekcja 3.6 start, 3.7 koniec, prompt tylko tam)**

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s |
| Plan | średni-ogólny (ciaśniej niż UJ8-20) |
| Kamera / kąt | KA, STATYCZNA — TRYB KLATEK |
| Kto w kadrze i co robi | Marek siedzi z kartkami; Vera w tle miesza; potem Marek wychodzi przejściem |
| Emocja | codziennie, bez pośpiechu |
| Czy mówi w tym ujęciu | TAK — Marek, okna 1,50–2,71 s i 2,98–3,57 s; klatka startowa: usta zamknięte; **aktualizacja ECHO-213, 2026-12-09: okno ust było jak wyżej → jest 1,51–3,59 s** (pomiar sygnału finalnego audio, karta A0.4; wcześniejsze okno zostaje jako ślad) |
| Ciągłość | koniec: kartki na stole, krzesło odsunięte ku kredensowi, przejście puste |
| Dołącz (obrazy z repo) | `M10_mirrored.png` (prepared per `INSTRUKCJA_DLA_CZATU.md` step 4 item 3 = fix package 01 §0.6, from the source https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_glowny.jpg; attach the mirrored file, never the original; already mirrored — use as is) [ECHO-239: było — baza kuchni z bloku B2 → jest — M10_mirrored, B2 zastąpiony]; `media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg`; `media/referencje/postacie/VERA_P2_35_glowny.jpg` |
| Plik wyniku | `E01_SC07_UJ8-23_start.png` oraz `E01_SC07_UJ8-23_koniec.png`; poprawiony start z paczki poprawek 01, sekcja 3.6: `E01_SC07_UJ8-23_start_v2.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, a different day: warm homely light from the ceiling lamp, daylight in the window; colour grade slightly warm-desaturated, a faded warm-neutral palette (warm yellow-beige, wooden furniture, slightly faded). No modern devices. THE KITCHEN (the kitchen of the attached M10_mirrored image (already mirrored — use as is); small, lived-in apartment kitchen; layout fixed for the whole scene): at the LEFT an electric stove with exactly ONE pot (its lid lies on the counter next to the stove) and a kettle, next to it a counter with drawers; further back on the left a refrigerator; on the back wall, from left to right: exactly ONE empty wooden child's high chair with a green seat standing against the wall, then an open doorway WITHOUT a door leading into a small hallway (the door at the far end of the hallway is CLOSED), then a dresser to the right of the doorway; on the right wall a window with a net curtain and a sink; a rug in the middle of the floor; at the RIGHT a round table with exactly THREE chairs (one on the doorway side, one at the back in front of the dresser, one at the front right). CAMERA KA: wide view of the whole kitchen as described, the stove fully in frame at the left, nobody close to the camera. CHARACTERS: Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short dark-brown slightly tousled hair; a grey-olive collared shirt with a chest pocket, sleeves rolled to the elbows; black trousers; dark-grey shoes; no tie, no glasses, no jewellery. Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. SHOT (START FRAME): medium-wide shot of the table, the back chair and the doorway: Marek sits on the back chair reading the THREE loose sheets held in his LEFT hand; Vera stands in the background frame-LEFT at the stove, stirring with the wooden spoon in her RIGHT hand. Doorway empty, the door at the end of the hallway closed. Mouths closed. RULES: EXACTLY TWO people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, person passing through the table, open hallway door
```

Prompt — klatka końcowa (wklej jako osobną wiadomość po akceptacji startu; dołącz wynik `E01_SC07_UJ8-23_start_v2.png` oraz te same pliki):
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, a different day: warm homely light from the ceiling lamp, daylight in the window; colour grade slightly warm-desaturated, a faded warm-neutral palette (warm yellow-beige, wooden furniture, slightly faded). No modern devices. THE KITCHEN (the kitchen of the attached M10_mirrored image (already mirrored — use as is); small, lived-in apartment kitchen; layout fixed for the whole scene): at the LEFT an electric stove with exactly ONE pot (its lid lies on the counter next to the stove) and a kettle, next to it a counter with drawers; further back on the left a refrigerator; on the back wall, from left to right: exactly ONE empty wooden child's high chair with a green seat standing against the wall, then an open doorway WITHOUT a door leading into a small hallway (the door at the far end of the hallway is CLOSED), then a dresser to the right of the doorway; on the right wall a window with a net curtain and a sink; a rug in the middle of the floor; at the RIGHT a round table with exactly THREE chairs (one on the doorway side, one at the back in front of the dresser, one at the front right). CAMERA KA: wide view of the whole kitchen as described, the stove fully in frame at the left, nobody close to the camera. CHARACTERS: Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short dark-brown slightly tousled hair; a grey-olive collared shirt with a chest pocket, sleeves rolled to the elbows; black trousers; dark-grey shoes; no tie, no glasses, no jewellery. Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. SHOT (END FRAME, same camera, framing and light): Marek is gone; the doorway is EMPTY; his back chair is pushed back toward the dresser and stays there; the THREE sheets lie on the table; Vera still stands frame-LEFT at the stove stirring with the spoon in her RIGHT hand. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, person passing through the table, open hallway door
```

#### Blok 23 — Scena 7, UJ8-24 — TRYB KLATEK (start + koniec) — **WSTRZYMANE (start — W PACZCE POPRAWEK 01 — sekcja 3.8, prompt tylko tam; koniec — czeka na zaakceptowany obraz wzorcowy małej Agi — ECHO-223; D2 rozstrzygnięte)**

> **Ślad (KARTY-sc8-D6B r2, uzupełnienie):** nagłówek — było „(mała Aga, decyzja D2)” → jest „(czeka na zaakceptowany obraz wzorcowy małej Agi — ECHO-223; D2 rozstrzygnięte)”.

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | ogólny |
| Kamera / kąt | KA, STATYCZNA — TRYB KLATEK |
| Kto w kadrze i co robi | start: tylko Vera przy kuchence; koniec: mała Aga obok Very |
| Emocja | Vera: łagodny uśmiech |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | kartki na stole, krzesło Marka odsunięte; krzesełko puste, Aga go nie dotyka |
| Dołącz (obrazy z repo) | `M10_mirrored.png` (prepared per `INSTRUKCJA_DLA_CZATU.md` step 4 item 3 = fix package 01 §0.6, from the source https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_glowny.jpg; attach the mirrored file, never the original; already mirrored — use as is) [ECHO-239: było — baza kuchni z bloku B2 → jest — M10_mirrored, B2 zastąpiony]; `media/referencje/postacie/VERA_P2_35_glowny.jpg`; **brak referencji małej Agi** (patrz decyzja D2); dołączyć zaakceptowany obraz Agi, jeśli powstanie |
| Plik wyniku | `E01_SC07_UJ8-24_start.png` oraz `E01_SC07_UJ8-24_koniec.png`; poprawiony start z paczki poprawek 01, sekcja 3.8: `E01_SC07_UJ8-24_start_v2.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, a different day: warm homely light from the ceiling lamp, daylight in the window; colour grade slightly warm-desaturated, a faded warm-neutral palette (warm yellow-beige, wooden furniture, slightly faded). No modern devices. THE KITCHEN (the kitchen of the attached M10_mirrored image (already mirrored — use as is); small, lived-in apartment kitchen; layout fixed for the whole scene): at the LEFT an electric stove with exactly ONE pot (its lid lies on the counter next to the stove) and a kettle, next to it a counter with drawers; further back on the left a refrigerator; on the back wall, from left to right: exactly ONE empty wooden child's high chair with a green seat standing against the wall, then an open doorway WITHOUT a door leading into a small hallway (the door at the far end of the hallway is CLOSED), then a dresser to the right of the doorway; on the right wall a window with a net curtain and a sink; a rug in the middle of the floor; at the RIGHT a round table with exactly THREE chairs (one on the doorway side, one at the back in front of the dresser, one at the front right). CAMERA KA: wide view of the whole kitchen as described, the stove fully in frame at the left, nobody close to the camera. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. SHOT (START FRAME): wide shot of the kitchen: Vera stands frame-LEFT at the stove stirring with exactly ONE wooden spoon in her RIGHT hand; the doorway in the back wall is EMPTY; Marek's back chair is pushed back toward the dresser and EMPTY; the THREE loose sheets lie on the table; the child's high chair against the back wall is EMPTY. Nobody else in the room. Mouth closed. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, child touching the stove, child climbing the high chair
```

Prompt — klatka końcowa (wklej jako osobną wiadomość po akceptacji startu; dołącz wynik `E01_SC07_UJ8-24_start_v2.png` oraz te same pliki):
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, a different day: warm homely light from the ceiling lamp, daylight in the window; colour grade slightly warm-desaturated, a faded warm-neutral palette (warm yellow-beige, wooden furniture, slightly faded). No modern devices. THE KITCHEN (the kitchen of the attached M10_mirrored image (already mirrored — use as is); small, lived-in apartment kitchen; layout fixed for the whole scene): at the LEFT an electric stove with exactly ONE pot (its lid lies on the counter next to the stove) and a kettle, next to it a counter with drawers; further back on the left a refrigerator; on the back wall, from left to right: exactly ONE empty wooden child's high chair with a green seat standing against the wall, then an open doorway WITHOUT a door leading into a small hallway (the door at the far end of the hallway is CLOSED), then a dresser to the right of the doorway; on the right wall a window with a net curtain and a sink; a rug in the middle of the floor; at the RIGHT a round table with exactly THREE chairs (one on the doorway side, one at the back in front of the dresser, one at the front right). CAMERA KA: wide view of the whole kitchen as described, the stove fully in frame at the left, nobody close to the camera. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. SHOT (END FRAME, same camera, framing and light): the small girl Aga (described at the end of this prompt) now stands on Vera's frame-RIGHT side, half a step from the stove, looking up at her; Vera holds the wooden spoon in her RIGHT hand above the pot and looks down at Aga with a gentle smile. The child's high chair is still EMPTY and untouched; Marek's chair pushed back and empty; the sheets on the table. Mouths closed. Aga, a small girl of about 4 to 5 years old (a child's proportions): short dark-brown hair, large dark-brown eyes, straight dark eyebrows, a small straight nose, fair skin; a plain pastel sweater and simple trousers without any text or logos; no toys, no jewellery. RULES: EXACTLY TWO people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, child touching the stove, child climbing the high chair
```

#### Blok 24 — Scena 7, UJ8-25 — **WSTRZYMANE (czeka na zaakceptowany obraz wzorcowy małej Agi — ECHO-223; D2 rozstrzygnięte)**

> **Ślad (KARTY-sc8-D6B r2, uzupełnienie):** nagłówek — było „(mała Aga, decyzja D2)” → jest „(czeka na zaakceptowany obraz wzorcowy małej Agi — ECHO-223; D2 rozstrzygnięte)”.

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s |
| Plan | zbliżona dwójka (KC szerzej) |
| Kamera / kąt | KC, statyczna |
| Kto w kadrze i co robi | Vera (lewa) z łyżką; Aga (prawa) patrzy w górę na mamę |
| Emocja | Aga: przejęcie, oczy szeroko; Vera: półuśmiech |
| Czy mówi w tym ujęciu | TAK — Aga, okno 1,50–4,76 s; klatka startowa: usta obu zamknięte; **aktualizacja ECHO-213, 2026-12-09: okno ust było jak wyżej → jest 1,51–5,15 s** (pomiar sygnału finalnego audio, karta A0.4; wcześniejsze okno zostaje jako ślad) |
| Ciągłość | łyżka w PRAWEJ ręce, uniesiona nad garnkiem |
| Dołącz (obrazy z repo) | `M10_mirrored.png` (prepared per `INSTRUKCJA_DLA_CZATU.md` step 4 item 3 = fix package 01 §0.6, from the source https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_glowny.jpg; attach the mirrored file, never the original; already mirrored — use as is) [ECHO-239: było — baza kuchni z bloku B2 → jest — M10_mirrored, B2 zastąpiony]; `media/referencje/postacie/VERA_P2_35_glowny.jpg`; **brak referencji małej Agi** (patrz decyzja D2); dołączyć zaakceptowany obraz Agi, jeśli powstanie |
| Plik wyniku | `E01_SC07_UJ8-25_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, a different day: warm homely light from the ceiling lamp, daylight in the window; colour grade slightly warm-desaturated, a faded warm-neutral palette (warm yellow-beige, wooden furniture, slightly faded). No modern devices. THE KITCHEN (the kitchen of the attached M10_mirrored image (already mirrored — use as is); small, lived-in apartment kitchen; layout fixed for the whole scene): at the LEFT an electric stove with exactly ONE pot (its lid lies on the counter next to the stove) and a kettle, next to it a counter with drawers; further back on the left a refrigerator; on the back wall, from left to right: exactly ONE empty wooden child's high chair with a green seat standing against the wall, then an open doorway WITHOUT a door leading into a small hallway (the door at the far end of the hallway is CLOSED), then a dresser to the right of the doorway; on the right wall a window with a net curtain and a sink; a rug in the middle of the floor; at the RIGHT a round table with exactly THREE chairs (one on the doorway side, one at the back in front of the dresser, one at the front right). CAMERA KC: from the table side looking toward the stove; in the background the refrigerator, a shelf and the kitchen wall. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. Aga, a small girl of about 4 to 5 years old (a child's proportions): short dark-brown hair, large dark-brown eyes, straight dark eyebrows, a small straight nose, fair skin; a plain pastel sweater and simple trousers without any text or logos; no toys, no jewellery. SHOT: close two-shot: Vera frame-LEFT at the stove, holding exactly ONE wooden spoon raised above the pot in her RIGHT hand, looking down at Aga with a half-smile; Aga frame-RIGHT, much shorter, standing next to her and looking up at her, catching her breath, eyes wide and eyebrows raised. Aga does not touch the stove or the pot; she does not hold her mother's clothes. Both mouths closed. RULES: EXACTLY TWO people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, apron, child touching the stove, no bow, no head bow, no nodding greeting
```

#### Blok 25 — Scena 7, UJ8-26 — **WSTRZYMANE (PRZYJĘTY — nie generować; tylko eksport wg paczki poprawek 01 §2 → `E01_SC07_UJ8-26_start_1920x1080.png`)**

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | zbliżenie |
| Kamera / kąt | KC, statyczna |
| Kto w kadrze i co robi | Vera sama; Aga poza kadrem w dole z prawej |
| Emocja | ciepło, automatycznie, bez zastanowienia |
| Czy mówi w tym ujęciu | TAK — Vera, okno 1,30–3,56 s; klatka startowa: usta zamknięte; **aktualizacja ECHO-213, 2026-12-09: okno ust było jak wyżej → jest 1,31–3,54 s** (pomiar sygnału finalnego audio, karta A0.4; wcześniejsze okno zostaje jako ślad) |
| Ciągłość | łyżka w prawej ręce |
| Dołącz (obrazy z repo) | `M10_mirrored.png` (prepared per `INSTRUKCJA_DLA_CZATU.md` step 4 item 3 = fix package 01 §0.6, from the source https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_glowny.jpg; attach the mirrored file, never the original; already mirrored — use as is) [ECHO-239: było — baza kuchni z bloku B2 → jest — M10_mirrored, B2 zastąpiony]; `media/referencje/postacie/VERA_P2_35_glowny.jpg`; `media/referencje/postacie/VERA_P2_35_3_4_prawo.jpg` (uwaga: karta sc. 7 każe sprawdzić kierunek twarzy na tym obrazie — kierunek w kadrze określa prompt) |
| Plik wyniku | `E01_SC07_UJ8-26_start.png` — PRZYJĘTY w paczce 01 (§2, `media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/`); jedyne zadanie: eksport `E01_SC07_UJ8-26_start_1920x1080.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, a different day: warm homely light from the ceiling lamp, daylight in the window; colour grade slightly warm-desaturated, a faded warm-neutral palette (warm yellow-beige, wooden furniture, slightly faded). No modern devices. THE KITCHEN (the kitchen of the attached M10_mirrored image (already mirrored — use as is); small, lived-in apartment kitchen; layout fixed for the whole scene): at the LEFT an electric stove with exactly ONE pot (its lid lies on the counter next to the stove) and a kettle, next to it a counter with drawers; further back on the left a refrigerator; on the back wall, from left to right: exactly ONE empty wooden child's high chair with a green seat standing against the wall, then an open doorway WITHOUT a door leading into a small hallway (the door at the far end of the hallway is CLOSED), then a dresser to the right of the doorway; on the right wall a window with a net curtain and a sink; a rug in the middle of the floor; at the RIGHT a round table with exactly THREE chairs (one on the doorway side, one at the back in front of the dresser, one at the front right). CAMERA KC: from the table side looking toward the stove; in the background the refrigerator, a shelf and the kitchen wall. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. SHOT: close-up of Vera alone, looking frame-RIGHT and down (at Aga, who is off-frame below the right edge). Warm, amused face, mouth closed; refrigerator and wall softly out of focus behind her. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, second person
```

#### Blok 26 — Scena 7, UJ8-27 — TRYB KLATEK (start + koniec) — **WSTRZYMANE (czeka na zaakceptowany obraz wzorcowy małej Agi — ECHO-223; D2 rozstrzygnięte)**

> **Ślad (KARTY-sc8-D6B r2, uzupełnienie):** nagłówek — było „(mała Aga, decyzja D2)” → jest „(czeka na zaakceptowany obraz wzorcowy małej Agi — ECHO-223; D2 rozstrzygnięte)”.

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | średni-ogólny |
| Kamera / kąt | KA, STATYCZNA — TRYB KLATEK |
| Kto w kadrze i co robi | start: Aga przy Verze, przejście puste; koniec: Marek w przejściu pochylony ku Adze |
| Emocja | radość dziecka; Marek uśmiechnięty |
| Czy mówi w tym ujęciu | TAK — Aga, okno 1,50–3,95 s; klatka startowa: usta zamknięte; **aktualizacja ECHO-213, 2026-12-09: okno ust było jak wyżej → jest 1,51–4,17 s** (pomiar sygnału finalnego audio, karta A0.4; wcześniejsze okno zostaje jako ślad) |
| Ciągłość | wydruk serii 3 dopiero od tego ujęcia; koniec: wydruk na brzegu stołu |
| Dołącz (obrazy z repo) | `M10_mirrored.png` (prepared per `INSTRUKCJA_DLA_CZATU.md` step 4 item 3 = fix package 01 §0.6, from the source https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_glowny.jpg; attach the mirrored file, never the original; already mirrored — use as is) [ECHO-239: było — baza kuchni z bloku B2 → jest — M10_mirrored, B2 zastąpiony]; `media/referencje/postacie/VERA_P2_35_glowny.jpg`; `media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg`; **brak referencji małej Agi** (patrz decyzja D2); dołączyć zaakceptowany obraz Agi, jeśli powstanie |
| Plik wyniku | `E01_SC07_UJ8-27_start.png` oraz `E01_SC07_UJ8-27_koniec.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, a different day: warm homely light from the ceiling lamp, daylight in the window; colour grade slightly warm-desaturated, a faded warm-neutral palette (warm yellow-beige, wooden furniture, slightly faded). No modern devices. THE KITCHEN (the kitchen of the attached M10_mirrored image (already mirrored — use as is); small, lived-in apartment kitchen; layout fixed for the whole scene): at the LEFT an electric stove with exactly ONE pot (its lid lies on the counter next to the stove) and a kettle, next to it a counter with drawers; further back on the left a refrigerator; on the back wall, from left to right: exactly ONE empty wooden child's high chair with a green seat standing against the wall, then an open doorway WITHOUT a door leading into a small hallway (the door at the far end of the hallway is CLOSED), then a dresser to the right of the doorway; on the right wall a window with a net curtain and a sink; a rug in the middle of the floor; at the RIGHT a round table with exactly THREE chairs (one on the doorway side, one at the back in front of the dresser, one at the front right). CAMERA KA: wide view of the whole kitchen as described, the stove fully in frame at the left, nobody close to the camera. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. Aga, a small girl of about 4 to 5 years old (a child's proportions): short dark-brown hair, large dark-brown eyes, straight dark eyebrows, a small straight nose, fair skin; a plain pastel sweater and simple trousers without any text or logos; no toys, no jewellery. SHOT (START FRAME): medium-wide shot of the middle of the kitchen and the doorway: Vera frame-LEFT at the stove with the wooden spoon in her RIGHT hand; Aga stands next to her on her frame-RIGHT side; the doorway is EMPTY; Marek's chair pushed back and empty, the three sheets on the table. Mouths closed. RULES: EXACTLY TWO people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, person passing through the table, readable printout, no bow, no head bow, no nodding greeting
```

Prompt — klatka końcowa (wklej jako osobną wiadomość po akceptacji startu; dołącz wynik `E01_SC07_UJ8-27_start.png` oraz te same pliki):
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, a different day: warm homely light from the ceiling lamp, daylight in the window; colour grade slightly warm-desaturated, a faded warm-neutral palette (warm yellow-beige, wooden furniture, slightly faded). No modern devices. THE KITCHEN (the kitchen of the attached M10_mirrored image (already mirrored — use as is); small, lived-in apartment kitchen; layout fixed for the whole scene): at the LEFT an electric stove with exactly ONE pot (its lid lies on the counter next to the stove) and a kettle, next to it a counter with drawers; further back on the left a refrigerator; on the back wall, from left to right: exactly ONE empty wooden child's high chair with a green seat standing against the wall, then an open doorway WITHOUT a door leading into a small hallway (the door at the far end of the hallway is CLOSED), then a dresser to the right of the doorway; on the right wall a window with a net curtain and a sink; a rug in the middle of the floor; at the RIGHT a round table with exactly THREE chairs (one on the doorway side, one at the back in front of the dresser, one at the front right). CAMERA KA: wide view of the whole kitchen as described, the stove fully in frame at the left, nobody close to the camera. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. Aga, a small girl of about 4 to 5 years old (a child's proportions): short dark-brown hair, large dark-brown eyes, straight dark eyebrows, a small straight nose, fair skin; a plain pastel sweater and simple trousers without any text or logos; no toys, no jewellery. SHOT (END FRAME, same camera, framing and light): Marek stands one step inside the doorway, bending toward Aga, smiling; Aga stands in front of him, her face in profile turned up to him; exactly ONE thick printout lies on the edge of the table near the doorway; Vera in the background frame-LEFT at the stove with the spoon, watching. EXACTLY THREE people. Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short dark-brown slightly tousled hair; a grey-olive collared shirt with a chest pocket, sleeves rolled to the elbows; black trousers; dark-grey shoes; no tie, no glasses, no jewellery. RULES: EXACTLY THREE people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, person passing through the table, readable printout, no bow, no head bow, no nodding greeting
```

#### Blok 27 — Scena 7, UJ8-28 — **WSTRZYMANE (czeka na zaakceptowany obraz wzorcowy małej Agi — ECHO-223; D2 rozstrzygnięte)**

> **Ślad (KARTY-sc8-D6B r2, uzupełnienie):** nagłówek — było „(mała Aga, decyzja D2)” → jest „(czeka na zaakceptowany obraz wzorcowy małej Agi — ECHO-223; D2 rozstrzygnięte)”.

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s |
| Plan | zbliżona dwójka Marek–Aga |
| Kamera / kąt | KB (od okna), statyczna |
| Kto w kadrze i co robi | Marek i Aga; Vera poza kadrem |
| Emocja | Marek ciepło; Aga szczęśliwa |
| Czy mówi w tym ujęciu | TAK — Marek, okno 2,30–4,13 s (podnosi Agę wcześniej, 0,3–1,8 s); klatka startowa: usta zamknięte; **aktualizacja ECHO-213, 2026-12-09: okno ust było jak wyżej → jest 2,31–4,15 s** (pomiar sygnału finalnego audio, karta A0.4; wcześniejsze okno zostaje jako ślad) |
| Ciągłość | = koniec UJ8-27 (Marek pochylony, Aga przed nim); wydruk na stole |
| Dołącz (obrazy z repo) | `M10_mirrored.png` (prepared per `INSTRUKCJA_DLA_CZATU.md` step 4 item 3 = fix package 01 §0.6, from the source https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_glowny.jpg; attach the mirrored file, never the original; already mirrored — use as is) [ECHO-239: było — baza kuchni z bloku B2 → jest — M10_mirrored, B2 zastąpiony]; `media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg`; **brak referencji małej Agi** (patrz decyzja D2); dołączyć zaakceptowany obraz Agi, jeśli powstanie |
| Plik wyniku | `E01_SC07_UJ8-28_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, a different day: warm homely light from the ceiling lamp, daylight in the window; colour grade slightly warm-desaturated, a faded warm-neutral palette (warm yellow-beige, wooden furniture, slightly faded). No modern devices. THE KITCHEN (the kitchen of the attached M10_mirrored image (already mirrored — use as is); small, lived-in apartment kitchen; layout fixed for the whole scene): at the LEFT an electric stove with exactly ONE pot (its lid lies on the counter next to the stove) and a kettle, next to it a counter with drawers; further back on the left a refrigerator; on the back wall, from left to right: exactly ONE empty wooden child's high chair with a green seat standing against the wall, then an open doorway WITHOUT a door leading into a small hallway (the door at the far end of the hallway is CLOSED), then a dresser to the right of the doorway; on the right wall a window with a net curtain and a sink; a rug in the middle of the floor; at the RIGHT a round table with exactly THREE chairs (one on the doorway side, one at the back in front of the dresser, one at the front right). CAMERA KB: from the window and sink side, turned about 45 degrees to the right of the main view, looking at the table and the doorway; the dresser and the doorway are in the background. CHARACTERS: Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short dark-brown slightly tousled hair; a grey-olive collared shirt with a chest pocket, sleeves rolled to the elbows; black trousers; dark-grey shoes; no tie, no glasses, no jewellery. Aga, a small girl of about 4 to 5 years old (a child's proportions): short dark-brown hair, large dark-brown eyes, straight dark eyebrows, a small straight nose, fair skin; a plain pastel sweater and simple trousers without any text or logos; no toys, no jewellery. SHOT: close two-shot from the window side: Marek bending toward Aga, who stands in front of him looking up at him; his hands about to take her under the arms; behind them the open doorway without a door and the refrigerator. Warm faces, mouths closed. RULES: EXACTLY TWO people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, child floating in the air
```

#### Blok 28 — Scena 7, UJ8-29 — **WSTRZYMANE (czeka na zaakceptowany obraz wzorcowy małej Agi — ECHO-223; D2 rozstrzygnięte)**

> **Ślad (KARTY-sc8-D6B r2, uzupełnienie):** nagłówek — było „(mała Aga, decyzja D2)” → jest „(czeka na zaakceptowany obraz wzorcowy małej Agi — ECHO-223; D2 rozstrzygnięte)”.

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | ogólny (kluczowy kadr sceny) |
| Kamera / kąt | KA, statyczna |
| Kto w kadrze i co robi | Vera (lewa) z łyżką; Marek z Agą na rękach w głębi |
| Emocja | Aga śmieje się; Marek uśmiechnięty; Vera spokojny półuśmiech |
| Czy mówi w tym ujęciu | nie (śmiech Agi to osobny dźwięk) |
| Ciągłość | Aga na LEWYM przedramieniu Marka; wydruk na stole; krzesełko puste |
| Dołącz (obrazy z repo) | `M10_mirrored.png` (prepared per `INSTRUKCJA_DLA_CZATU.md` step 4 item 3 = fix package 01 §0.6, from the source https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_glowny.jpg; attach the mirrored file, never the original; already mirrored — use as is) [ECHO-239: było — baza kuchni z bloku B2 → jest — M10_mirrored, B2 zastąpiony]; `media/referencje/postacie/VERA_P2_35_glowny.jpg`; `media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg`; **brak referencji małej Agi** (patrz decyzja D2); dołączyć zaakceptowany obraz Agi, jeśli powstanie |
| Plik wyniku | `E01_SC07_UJ8-29_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, a different day: warm homely light from the ceiling lamp, daylight in the window; colour grade slightly warm-desaturated, a faded warm-neutral palette (warm yellow-beige, wooden furniture, slightly faded). No modern devices. THE KITCHEN (the kitchen of the attached M10_mirrored image (already mirrored — use as is); small, lived-in apartment kitchen; layout fixed for the whole scene): at the LEFT an electric stove with exactly ONE pot (its lid lies on the counter next to the stove) and a kettle, next to it a counter with drawers; further back on the left a refrigerator; on the back wall, from left to right: exactly ONE empty wooden child's high chair with a green seat standing against the wall, then an open doorway WITHOUT a door leading into a small hallway (the door at the far end of the hallway is CLOSED), then a dresser to the right of the doorway; on the right wall a window with a net curtain and a sink; a rug in the middle of the floor; at the RIGHT a round table with exactly THREE chairs (one on the doorway side, one at the back in front of the dresser, one at the front right). CAMERA KA: wide view of the whole kitchen as described, the stove fully in frame at the left, nobody close to the camera. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short dark-brown slightly tousled hair; a grey-olive collared shirt with a chest pocket, sleeves rolled to the elbows; black trousers; dark-grey shoes; no tie, no glasses, no jewellery. Aga, a small girl of about 4 to 5 years old (a child's proportions): short dark-brown hair, large dark-brown eyes, straight dark eyebrows, a small straight nose, fair skin; a plain pastel sweater and simple trousers without any text or logos; no toys, no jewellery. SHOT: wide shot of the kitchen: Vera frame-LEFT at the stove holding exactly ONE wooden spoon in her RIGHT hand, looking at them with a calm half-smile; in the back, between the table and the EMPTY child's high chair, in front of the doorway, Marek holds Aga in his arms: she sits on his LEFT forearm, his right hand on her back, her arms around his neck. Aga laughs happily with squinted eyes (her laughing mouth is the only open mouth allowed); Marek smiles with his mouth closed; Vera's mouth closed. One thick printout lies on the table. RULES: EXACTLY THREE people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, duplicated child, child floating
```

#### Blok 29 — Scena 7, UJ8-30 — **WSTRZYMANE (PRZYJĘTY — nie generować; tylko eksport wg paczki poprawek 01 §2 → `E01_SC07_UJ8-30_start_1920x1080.png`)**

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | średni (szerszy niż UJ8-26) |
| Kamera / kąt | KC, statyczna |
| Kto w kadrze i co robi | Vera sama; Marek i Aga poza kadrem z prawej |
| Emocja | miękkie oczy, półuśmiech gasnący do spokoju |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | łyżka w prawej ręce opuszczona przy biodrze; ostatni kadr sceny 7 |
| Dołącz (obrazy z repo) | `M10_mirrored.png` (prepared per `INSTRUKCJA_DLA_CZATU.md` step 4 item 3 = fix package 01 §0.6, from the source https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_glowny.jpg; attach the mirrored file, never the original; already mirrored — use as is) [ECHO-239: było — baza kuchni z bloku B2 → jest — M10_mirrored, B2 zastąpiony]; `media/referencje/postacie/VERA_P2_35_glowny.jpg`; `media/referencje/postacie/VERA_P2_35_3_4_prawo.jpg` (uwaga: karta sc. 7 każe sprawdzić kierunek twarzy na tym obrazie — kierunek w kadrze określa prompt) |
| Plik wyniku | `E01_SC07_UJ8-30_start.png` — PRZYJĘTY w paczce 01 (§2, `media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/`); jedyne zadanie: eksport `E01_SC07_UJ8-30_start_1920x1080.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, a different day: warm homely light from the ceiling lamp, daylight in the window; colour grade slightly warm-desaturated, a faded warm-neutral palette (warm yellow-beige, wooden furniture, slightly faded). No modern devices. THE KITCHEN (the kitchen of the attached M10_mirrored image (already mirrored — use as is); small, lived-in apartment kitchen; layout fixed for the whole scene): at the LEFT an electric stove with exactly ONE pot (its lid lies on the counter next to the stove) and a kettle, next to it a counter with drawers; further back on the left a refrigerator; on the back wall, from left to right: exactly ONE empty wooden child's high chair with a green seat standing against the wall, then an open doorway WITHOUT a door leading into a small hallway (the door at the far end of the hallway is CLOSED), then a dresser to the right of the doorway; on the right wall a window with a net curtain and a sink; a rug in the middle of the floor; at the RIGHT a round table with exactly THREE chairs (one on the doorway side, one at the back in front of the dresser, one at the front right). CAMERA KC: from the table side looking toward the stove; in the background the refrigerator, a shelf and the kitchen wall. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. SHOT: medium shot of Vera alone at the stove, the wooden spoon in her RIGHT hand lowered at her hip, looking frame-RIGHT (at Marek and Aga off-frame); soft eyes, a quiet half-smile, mouth closed. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, second person
```

### Scena 8 — sala PSE (UJ9-01…17)

#### Blok 30 — Scena 8, UJ9-01 — [ECHO-224: telefon biurkowy na pustym stanowisku obok]

> **Ślad (ECHO-224):** było — telefon ścienny widoczny na ścianie czołowej; dołączany wynik B3 → jest — inscenizacja z telefonem biurkowym na pustym stanowisku obok Marty (karta sc. 8, A0.5); prompt pozytywny bez negacji, „wall telephone, wall-mounted phone” tylko w negative prompt. Poprzednia wersja bloku: commit `9e6e671`.
> **Ślad (KARTY-sc8-D6B r2):** prompt: „Marta sits at her desk in the second row” → „in the fourth row counted from the wall screen (three rows of occupied desks in front of her console)”; „its chair pushed in” (2×) → „its empty chair (stands) pulled back about 0.5 m from the desk” — wg `UJ7-01_start_v5`.

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | ogólny sali |
| Kamera / kąt | od szklanych drzwi na ścianę czołową, wysokość stojącego człowieka; statyczna (w wideo dozwolony minimalny najazd) |
| Kto w kadrze i co robi | Marta przy biurku w 4. rzędzie od telebimu [D6B r2: prompt było „second row”] (prawa, z tyłu w 3/4); obok niej, po jej LEWEJ, puste stanowisko z telefonem biurkowym i pustym krzesłem odsuniętym ok. 0,5 m [D6B r2: było „chair pushed in”]; Tomek na wolnym pasie przed telebimem (lewa); pełna sala |
| Emocja | zwykłe popołudnie |
| Czy mówi w tym ujęciu | nie (rozmowa tylko gestem, usta zamknięte) |
| Ciągłość | długopis w PRAWEJ ręce Marty; słuchawka telefonu pustego stanowiska na widełkach; telebim zielony; szafa zamknięta; szklane drzwi zamknięte |
| Dołącz (obrazy z repo) | `media/referencje/miejsca/M02_PSE_SALA_PL_popoludnie_v6.jpg` (pełna sala; plansza `media/referencje/miejsca/REF_sala_pelna_FINAL_do_akceptacji.jpg` przyjęta jako baza sc. 8 — ECHO-225); `media/scena5/klatki/UJ7-01_start_v5.jpg` (kanon sc. 6: puste stanowisko bezpośrednio po LEWEJ Marty z telefonem biurkowym); `media/referencje/postacie/MARTA_38_tyl.jpg`; `media/referencje/postacie/TOMEK_35_sylwetka.jpg`; `media/referencje/postacie/TOMEK_35_glowny.jpg` |
| Zależność (macierz sek. 5.0) | dołącza: —; dziedziczy: —; status: gotowy |
| Plik wyniku | `E01_SC08_UJ9-01_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080); the picture fills the whole frame from edge to edge as one continuous film frame. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. THE ROOM (power-grid dispatch control room, the same room as in the attached room images, fixed geography): on the FRONT WALL exactly ONE large wall screen showing a calm GREEN map of Poland with thin white grid lines; to the left of the screen, at the same wall, a grey metal TWO-DOOR cabinet with two vertical handles in the middle (closed) and a potted plant; to the right of the screen a black speaker panel; the rest of the front wall is a plain wall surface. The right side wall is a row of large windows with afternoon sun. Rows of desks face the screen; every desk has two monitors, a keyboard and exactly ONE black desk telephone; black swivel chairs. A free strip of floor runs between the front wall and the first row of desks; a central aisle with cable trays in the floor runs from the glass doors to the screen; a free aisle runs along the windows at the ends of the rows. The glass doors of the room are CLOSED. Every desk visible in the frame is occupied by a seated, working operator; the ONLY empty places are the desk immediately to Marta's LEFT in her own console (an absent colleague; its empty chair stands pulled back about 0.5 m from that desk, facing the desk, in front of its monitors) and Marta's own chair while she is away from it. Background operators are adults of mixed ages in grey or beige sweaters, olive shirts and white shirts, with grey hair, dark short hair or loose shoulder-length hair, clearly different from Marta, Tomek and the duty officer; they sit and stay softly out of focus. THE DESK TELEPHONE MARTA ANSWERS: on the empty desk immediately to Marta's LEFT, at the LEFT end of that desk next to its left monitor, about 20 cm from the front edge: a black office desk telephone, the same model as on every desk of the room (as in the attached scene-6 frames): a low, angled black base, the handset lying lengthwise on the hook along the LEFT side of the base, a black coiled spiral cord from the handset to the base, a keypad and a small grey display on the right part with plain blank keys, one small green line light. Marta's own desk keeps its own single black desk telephone next to her RIGHT monitor, in its place. CHARACTERS: Marta, a woman of 38 (the same woman as in the attached Marta images, same face): her own feminine face, focused intelligent look, alert brown eyes; dark-brown hair pinned up in a LOW loose bun with a few loose strands framing the face; a dark-graphite loose zip-up jacket with a stand-up collar over a dark T-shirt; dark straight trousers; dark shoes. Her private phone stays inside her jacket pocket. Tomek, a man of 35 (the same man as in the attached Tomek images, same face): slightly tired everyday face, soft jaw, warm hazel eyes; short, slightly tousled brown hair; a light-blue collared shirt with the sleeves rolled to the elbows and the top button open; navy trousers; brown shoes; empty hands. SHOT: wide shot of the whole dispatch room from the closed glass doors toward the front wall, at standing eye height. Marta sits at her desk in the fourth row counted from the wall screen (three rows of occupied desks in front of her console) in the RIGHT half of the frame, seen from behind in three-quarter view, facing her monitors, a black pen in her RIGHT hand above the desk. Immediately to her LEFT in the same console stands the empty desk of the absent colleague with its empty chair pulled back about 0.5 m from the desk and its black desk telephone, handset on the hook, at the left end of that desk. Tomek stands on the free strip of floor in front of the wall screen in the LEFT half of the frame, side-on to the screen, facing frame-RIGHT toward Marta, hands at his sides. The cabinet left of the screen is closed. The glass doors (right foreground) are closed. RULES: EXACTLY TWO people in the foreground, each person appears ONCE; the area near the camera is clear of people and objects; all mouths CLOSED, lips together; five fingers on each visible hand, two arms and two hands per person; upright posture; sides are given as frame-left / frame-right (the viewer's left and right); furniture is solid and every person stays clear of it; every screen, paper, keyboard and phone button shows plain blank texture or soft blurred shapes; static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, wall telephone, wall-mounted phone, phone on the wall, telephone on the front wall, two wall screens, mirrored room, map of Japan, red or orange map, standing extras, open glass door
```

#### Blok 31 — Scena 8, UJ9-02 — [ECHO-224: telefon biurkowy na pustym stanowisku obok] — **WSTRZYMANE (W PACZCE POPRAWEK 01 — sekcja 3.9, prompt tylko tam)**

> **Ślad (ECHO-224):** było — opis sali w prompcie z aparatem na ścianie czołowej; inscenizacja bez zmian → jest — inscenizacja z telefonem biurkowym na pustym stanowisku obok Marty (karta sc. 8, A0.5); prompt pozytywny bez negacji, „wall telephone, wall-mounted phone” tylko w negative prompt. Poprzednia wersja bloku: commit `9e6e671`.

| Pole | Wartość |
|---|---|
| Czas klipu | 8 s |
| Plan | średni (od pasa) |
| Kamera / kąt | przy ostatnim rzędzie, statyczna |
| Kto w kadrze i co robi | dyżurna sama przy swoim biurku, stoi obok pustego krzesła |
| Emocja | rzeczowo, woła przez salę (bez krzyku) |
| Czy mówi w tym ujęciu | TAK — dyżurna, okno 1,50–4,97 s; klatka startowa: usta zamknięte; **aktualizacja ECHO-213, 2026-12-09: okno ust było jak wyżej → jest 1,50–5,03 s** (pomiar sygnału finalnego audio, karta A0.4; wcześniejsze okno zostaje jako ślad) |
| Ciągłość | szklanych drzwi NIE ma w kadrze |
| Dołącz (obrazy z repo) | `media/referencje/miejsca/M02_PSE_SALA_PL_widok_S_v5.jpg` (tylna ściana; szklanych drzwi NIE pokazywać); `media/referencje/postacie/DYZURNA_30_glowny.jpg`; `media/referencje/postacie/DYZURNA_30_3_4_lewo.jpg` |
| Zależność (macierz sek. 5.0) | dołącza: —; dziedziczy: —; status: WSTRZYMANY — czeka na: W PACZCE POPRAWEK 01 — sekcja 3.9, prompt tylko tam |
| Plik wyniku | `E01_SC08_UJ9-02_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080); the picture fills the whole frame from edge to edge as one continuous film frame. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. THE ROOM (power-grid dispatch control room, the same room as in the attached room images, fixed geography): on the FRONT WALL exactly ONE large wall screen showing a calm GREEN map of Poland with thin white grid lines; to the left of the screen, at the same wall, a grey metal TWO-DOOR cabinet with two vertical handles in the middle (closed) and a potted plant; to the right of the screen a black speaker panel; the rest of the front wall is a plain wall surface. The right side wall is a row of large windows with afternoon sun. Rows of desks face the screen; every desk has two monitors, a keyboard and exactly ONE black desk telephone; black swivel chairs. A free strip of floor runs between the front wall and the first row of desks; a central aisle with cable trays in the floor runs from the glass doors to the screen; a free aisle runs along the windows at the ends of the rows. The glass doors of the room are CLOSED. CHARACTERS: The duty officer, a woman of about 30 (the same woman as in the attached duty-officer images, same face): pleasant, attentive face, small nose, dark eyes, soft eyebrows; long dark-brown hair in a HIGH ponytail with a few strands at the face; a cream-white collared blouse; dark high-waisted trousers; black flats; empty hands. SHOT: medium shot from the waist up of the duty officer alone, standing next to her empty swivel chair at her desk in the last row of the dispatch room, three-quarter view, looking frame-LEFT toward the front of the room; hands at her sides. Behind her the back wall of the room with a long interior window, softly out of focus, with seated working operators blurred in the background; the glass doors lie outside the frame. Monitors show only soft abstract shapes. Mouth closed. RULES: EXACTLY ONE person in the foreground, each person appears ONCE; the area near the camera is clear of people and objects; all mouths CLOSED, lips together; five fingers on each visible hand, two arms and two hands per person; upright posture; sides are given as frame-left / frame-right (the viewer's left and right); furniture is solid and every person stays clear of it; every screen, paper, keyboard and phone button shows plain blank texture or soft blurred shapes; static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, wall telephone, wall-mounted phone, phone on the wall, telephone on the front wall, two wall screens, mirrored room, map of Japan, red or orange map, standing extras, open glass door, glass door, handset, second woman with a bun, phone in hand
```

#### Blok 32 — Scena 8, UJ9-03 — TRYB KLATEK (start + koniec) — [ECHO-224: telefon biurkowy na pustym stanowisku obok]

> **Ślad (ECHO-224):** było — kadr z przodu-lewej, koniec: Marta odchodzi w prawo przejściem przy oknach (do telefonu ściennego) → jest — inscenizacja z telefonem biurkowym na pustym stanowisku obok Marty (karta sc. 8, A0.5); prompt pozytywny bez negacji, „wall telephone, wall-mounted phone” tylko w negative prompt. Poprzednia wersja bloku: commit `9e6e671`.
> **Ślad (KARTY-sc8-D6B r2):** prompt start i koniec: „MARTA'S DESK (second row, …)” → „(fourth row counted from the wall screen: three rows … in front, one more row behind …)”; „in the gap between the second and the third row … the third row stays behind the camera” → „between Marta's fourth row and the fifth row behind it … the fifth row stays behind the camera”; „its chair pushed in” → „its empty chair pulled back about 0.5 m …”; koniec: dodane „at the left end of that desk, to the LEFT of its pulled-back empty chair, with a small gap of air between her and the chair” [D6B r3: było „…, which she does not touch” — negacja w prompcie pozytywnym; zakaz przeniesiony do negative: „Marta touching the neighbour chair”] — wg `UJ7-01_start_v5`.

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s |
| Plan | średni szeroki z tyłu-z prawej |
| Kamera / kąt | w przejściu między 4. rzędem (Marty) a 5. rzędem [D6B r2: było „między 2. a 3. rzędem”], ok. 2,5 m za krzesłem Marty, wysokość oczu stojącego; statyczna — TRYB KLATEK |
| Kto w kadrze i co robi | Marta przy biurku; odwraca głowę, odkłada długopis (3,00), wstaje (krzesło 3,80–4,73), dwa kroki w LEWO do pustego stanowiska obok |
| Emocja | zawodowy spokój |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | start: krzesło Marty wsunięte, puste krzesło sąsiedniego stanowiska odsunięte ok. 0,5 m przez cały klip [D6B r2: było „chair pushed in”], długopis w prawej ręce, słuchawka sąsiedniego telefonu na widełkach; koniec: krzesło Marty odsunięte 0,5 m i puste, długopis na blacie z prawej od klawiatury, Marta stoi przed telefonem pustego stanowiska, prawa dłoń nad słuchawką |
| Dołącz (obrazy z repo) | `media/scena5/klatki/UJ7-01_start_v5.jpg` (kanon sc. 6: puste stanowisko bezpośrednio po LEWEJ Marty z telefonem biurkowym); `media/scena5/klatki/S6-stanowisko_ref_v6.jpg` (stanowisko Marty i model telefonu biurkowego, kanon sceny 6); `media/referencje/miejsca/M02_PSE_SALA_PL_popoludnie_v6.jpg` (pełna sala; plansza `media/referencje/miejsca/REF_sala_pelna_FINAL_do_akceptacji.jpg` przyjęta jako baza sc. 8 — ECHO-225); `media/referencje/postacie/MARTA_38_tyl.jpg`; `media/referencje/postacie/MARTA_38_3_4_prawo.jpg`; `media/referencje/postacie/MARTA_38_glowny.jpg` |
| Zależność (macierz sek. 5.0) | start — dołącza: —; dziedziczy: —; status: gotowy / koniec — dołącza: 32 start; dziedziczy: 32 start; status: gotowy |
| Plik wyniku | `E01_SC08_UJ9-03_start.png` oraz `E01_SC08_UJ9-03_koniec.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080); the picture fills the whole frame from edge to edge as one continuous film frame. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. THE ROOM (power-grid dispatch control room, the same room as in the attached room images, fixed geography): on the FRONT WALL exactly ONE large wall screen showing a calm GREEN map of Poland with thin white grid lines; to the left of the screen, at the same wall, a grey metal TWO-DOOR cabinet with two vertical handles in the middle (closed) and a potted plant; to the right of the screen a black speaker panel; the rest of the front wall is a plain wall surface. The right side wall is a row of large windows with afternoon sun. Rows of desks face the screen; every desk has two monitors, a keyboard and exactly ONE black desk telephone; black swivel chairs. A free strip of floor runs between the front wall and the first row of desks; a central aisle with cable trays in the floor runs from the glass doors to the screen; a free aisle runs along the windows at the ends of the rows. The glass doors of the room are CLOSED. Every desk visible in the frame is occupied by a seated, working operator; the ONLY empty places are the desk immediately to Marta's LEFT in her own console (an absent colleague; its empty chair stands pulled back about 0.5 m from that desk, facing the desk, in front of its monitors) and Marta's own chair while she is away from it. Background operators are adults of mixed ages in grey or beige sweaters, olive shirts and white shirts, with grey hair, dark short hair or loose shoulder-length hair, clearly different from Marta, Tomek and the duty officer; they sit and stay softly out of focus. MARTA'S DESK (fourth row counted from the wall screen: three rows of occupied desks stand between her console and the screen, and one more occupied row stands behind her console; right half of the room, facing the screen): exactly two monitors showing only soft abstract blurred shapes, one keyboard with plain blank keys, one mouse on the right, exactly ONE black desk telephone next to the RIGHT monitor, one black over-ear headset with a microphone lying on the desk, one black work smartphone lying on the desk; her black swivel chair. THE DESK TELEPHONE MARTA ANSWERS: on the empty desk immediately to Marta's LEFT, at the LEFT end of that desk next to its left monitor, about 20 cm from the front edge: a black office desk telephone, the same model as on every desk of the room (as in the attached scene-6 frames): a low, angled black base, the handset lying lengthwise on the hook along the LEFT side of the base, a black coiled spiral cord from the handset to the base, a keypad and a small grey display on the right part with plain blank keys, one small green line light. Marta's own desk keeps its own single black desk telephone next to her RIGHT monitor, in its place. CHARACTERS: Marta, a woman of 38 (the same woman as in the attached Marta images, same face): her own feminine face, focused intelligent look, alert brown eyes; dark-brown hair pinned up in a LOW loose bun with a few loose strands framing the face; a dark-graphite loose zip-up jacket with a stand-up collar over a dark T-shirt; dark straight trousers; dark shoes. Her private phone stays inside her jacket pocket. SHOT (START FRAME): medium-wide shot from behind and slightly to the right of Marta: the camera stands at standing eye height in the gap between Marta's fourth row and the fifth row behind it, about 2.5 m behind Marta's chair; the fifth row stays behind the camera. Marta sits at her desk in the RIGHT half of the frame, seen in three-quarter view from behind, on her swivel chair pulled in to the desk, facing her monitors, the black pen in her RIGHT hand above the desk. In the centre-left of the frame, in the same console immediately to her LEFT, the empty desk of the absent colleague with its empty chair pulled back about 0.5 m from the desk, in front of its monitors, and its black desk telephone at the left end (handset on the hook, small green line light glowing). Beyond the left end of the console the central aisle with cable trays; in the depth at the upper left the wall screen with the green map; the windows with afternoon sun at the right. Focused, neutral face, mouth closed. RULES: EXACTLY ONE person in the foreground, each person appears ONCE; the area near the camera is clear of people and objects; all mouths CLOSED, lips together; five fingers on each visible hand, two arms and two hands per person; upright posture; sides are given as frame-left / frame-right (the viewer's left and right); furniture is solid and every person stays clear of it; every screen, paper, keyboard and phone button shows plain blank texture or soft blurred shapes; static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, wall telephone, wall-mounted phone, phone on the wall, telephone on the front wall, two wall screens, mirrored room, map of Japan, red or orange map, standing extras, open glass door, two desk phones on one desk, chair fallen over, person passing through a chair, Marta sitting on the neighbour chair, handset at the ear
```

Prompt — klatka końcowa (wklej jako osobną wiadomość po akceptacji startu; dołącz wynik `E01_SC08_UJ9-03_start.png` oraz te same pliki):
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080); the picture fills the whole frame from edge to edge as one continuous film frame. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. THE ROOM (power-grid dispatch control room, the same room as in the attached room images, fixed geography): on the FRONT WALL exactly ONE large wall screen showing a calm GREEN map of Poland with thin white grid lines; to the left of the screen, at the same wall, a grey metal TWO-DOOR cabinet with two vertical handles in the middle (closed) and a potted plant; to the right of the screen a black speaker panel; the rest of the front wall is a plain wall surface. The right side wall is a row of large windows with afternoon sun. Rows of desks face the screen; every desk has two monitors, a keyboard and exactly ONE black desk telephone; black swivel chairs. A free strip of floor runs between the front wall and the first row of desks; a central aisle with cable trays in the floor runs from the glass doors to the screen; a free aisle runs along the windows at the ends of the rows. The glass doors of the room are CLOSED. Every desk visible in the frame is occupied by a seated, working operator; the ONLY empty places are the desk immediately to Marta's LEFT in her own console (an absent colleague; its empty chair stands pulled back about 0.5 m from that desk, facing the desk, in front of its monitors) and Marta's own chair while she is away from it. Background operators are adults of mixed ages in grey or beige sweaters, olive shirts and white shirts, with grey hair, dark short hair or loose shoulder-length hair, clearly different from Marta, Tomek and the duty officer; they sit and stay softly out of focus. MARTA'S DESK (fourth row counted from the wall screen: three rows of occupied desks stand between her console and the screen, and one more occupied row stands behind her console; right half of the room, facing the screen): exactly two monitors showing only soft abstract blurred shapes, one keyboard with plain blank keys, one mouse on the right, exactly ONE black desk telephone next to the RIGHT monitor, one black over-ear headset with a microphone lying on the desk, one black work smartphone lying on the desk; her black swivel chair. THE DESK TELEPHONE MARTA ANSWERS: on the empty desk immediately to Marta's LEFT, at the LEFT end of that desk next to its left monitor, about 20 cm from the front edge: a black office desk telephone, the same model as on every desk of the room (as in the attached scene-6 frames): a low, angled black base, the handset lying lengthwise on the hook along the LEFT side of the base, a black coiled spiral cord from the handset to the base, a keypad and a small grey display on the right part with plain blank keys, one small green line light. Marta's own desk keeps its own single black desk telephone next to her RIGHT monitor, in its place. CHARACTERS: Marta, a woman of 38 (the same woman as in the attached Marta images, same face): her own feminine face, focused intelligent look, alert brown eyes; dark-brown hair pinned up in a LOW loose bun with a few loose strands framing the face; a dark-graphite loose zip-up jacket with a stand-up collar over a dark T-shirt; dark straight trousers; dark shoes. Her private phone stays inside her jacket pocket. SHOT (END FRAME, same camera, framing and light as the attached start frame): Marta's swivel chair is pushed back about 0.5 m from her desk and EMPTY; the black pen lies on her desk to the right of the keyboard; Marta STANDS in front of the empty neighbouring desk, close to the centre of the frame, at the left end of that desk, to the LEFT of its pulled-back empty chair, with a small gap of air between her and the chair, facing its black desk telephone, seen in three-quarter view from behind, her RIGHT hand raised about 10 cm above the handset, which still lies on the hook; her left arm at her side. Everything on both desks stays as in the start frame. RULES: EXACTLY ONE person in the foreground, each person appears ONCE; the area near the camera is clear of people and objects; all mouths CLOSED, lips together; five fingers on each visible hand, two arms and two hands per person; upright posture; sides are given as frame-left / frame-right (the viewer's left and right); furniture is solid and every person stays clear of it; every screen, paper, keyboard and phone button shows plain blank texture or soft blurred shapes; static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, wall telephone, wall-mounted phone, phone on the wall, telephone on the front wall, two wall screens, mirrored room, map of Japan, red or orange map, standing extras, open glass door, two desk phones on one desk, chair fallen over, person passing through a chair, Marta sitting on the neighbour chair, handset at the ear, Marta touching the neighbour chair
```

#### Blok 33 — Scena 8, UJ9-04 — [ECHO-224: telefon biurkowy na pustym stanowisku obok]

> **Ślad (ECHO-224):** było — Marta przed telefonem ściennym, kamera wzdłuż ściany czołowej; dołączany wynik B4 → jest — inscenizacja z telefonem biurkowym na pustym stanowisku obok Marty (karta sc. 8, A0.5); prompt pozytywny bez negacji, „wall telephone, wall-mounted phone” tylko w negative prompt. Poprzednia wersja bloku: commit `9e6e671`.

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | średni (od pasa) |
| Kamera / kąt | w przejściu środkowym przy lewym końcu konsoli, wysokość oczu, wzdłuż konsoli ku oknom; statyczna |
| Kto w kadrze i co robi | Marta sama, stoi przy pustym stanowisku obok swojego, przodem do telefonu biurkowego |
| Emocja | zawodowo, równo |
| Czy mówi w tym ujęciu | TAK — Marta, okno 1,50–2,73 s; klatka startowa: usta zamknięte; **aktualizacja ECHO-213, 2026-12-09: okno ust było jak wyżej → jest 1,49–2,72 s** (pomiar sygnału finalnego audio, karta A0.4; wcześniejsze okno zostaje jako ślad) |
| Ciągłość | słuchawka NA WIDEŁKACH wzdłuż lewego boku aparatu, zielona lampka linii świeci; prawa dłoń tuż nad słuchawką, lewa wzdłuż ciała; w wideo: 0,09 dłoń na słuchawce, 0,43 zdjęcie z widełek (stem v3) |
| Dołącz (obrazy z repo) | wynik bloku 32 `E01_SC08_UJ9-03_koniec.png`; `media/scena5/klatki/S6-stanowisko_ref_v6.jpg` (stanowisko Marty i model telefonu biurkowego, kanon sceny 6); `media/scena5/klatki/UJ7-01_start_v5.jpg` (kanon sc. 6: puste stanowisko bezpośrednio po LEWEJ Marty z telefonem biurkowym); `media/referencje/postacie/MARTA_38_glowny.jpg`; `media/referencje/postacie/MARTA_38_3_4_lewo.jpg` |
| Zależność (macierz sek. 5.0) | dołącza: 32 koniec; dziedziczy: 32 start, 32 koniec; status: gotowy |
| Plik wyniku | `E01_SC08_UJ9-04_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080); the picture fills the whole frame from edge to edge as one continuous film frame. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. THE ROOM (power-grid dispatch control room, the same room as in the attached room images, fixed geography): on the FRONT WALL exactly ONE large wall screen showing a calm GREEN map of Poland with thin white grid lines; to the left of the screen, at the same wall, a grey metal TWO-DOOR cabinet with two vertical handles in the middle (closed) and a potted plant; to the right of the screen a black speaker panel; the rest of the front wall is a plain wall surface. The right side wall is a row of large windows with afternoon sun. Rows of desks face the screen; every desk has two monitors, a keyboard and exactly ONE black desk telephone; black swivel chairs. A free strip of floor runs between the front wall and the first row of desks; a central aisle with cable trays in the floor runs from the glass doors to the screen; a free aisle runs along the windows at the ends of the rows. The glass doors of the room are CLOSED. THE DESK TELEPHONE MARTA ANSWERS: on the empty desk immediately to Marta's LEFT, at the LEFT end of that desk next to its left monitor, about 20 cm from the front edge: a black office desk telephone, the same model as on every desk of the room (as in the attached scene-6 frames): a low, angled black base, the handset lying lengthwise on the hook along the LEFT side of the base, a black coiled spiral cord from the handset to the base, a keypad and a small grey display on the right part with plain blank keys, one small green line light. Marta's own desk keeps its own single black desk telephone next to her RIGHT monitor, in its place. CHARACTERS: Marta, a woman of 38 (the same woman as in the attached Marta images, same face): her own feminine face, focused intelligent look, alert brown eyes; dark-brown hair pinned up in a LOW loose bun with a few loose strands framing the face; a dark-graphite loose zip-up jacket with a stand-up collar over a dark T-shirt; dark straight trousers; dark shoes. Her private phone stays inside her jacket pocket. SHOT: medium shot from the waist up of Marta alone, standing at the empty desk immediately to the LEFT of her own desk, about 0.3 m from the desk edge, facing the desk. The camera stands in the central aisle at the left end of the console, at eye height, and looks along the console toward the windows: the desk top with the black desk telephone is in the lower LEFT part of the frame, Marta in the RIGHT half of the frame, her face in three-quarter view turned frame-LEFT toward the phone and the monitors. The handset lies on the hook along the LEFT side of the base, the coiled cord resting beside it, the small green line light glowing. Her RIGHT hand hovers just above the handset; her left arm hangs at her side. Behind her on the right, softly out of focus: her own empty swivel chair pushed back, the row of working operators and the large windows with afternoon sun. Professional, even face, mouth closed. RULES: EXACTLY ONE person in the foreground, each person appears ONCE; the area near the camera is clear of people and objects; all mouths CLOSED, lips together; five fingers on each visible hand, two arms and two hands per person; upright posture; sides are given as frame-left / frame-right (the viewer's left and right); furniture is solid and every person stays clear of it; every screen, paper, keyboard and phone button shows plain blank texture or soft blurred shapes; static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, wall telephone, wall-mounted phone, phone on the wall, telephone on the front wall, two wall screens, mirrored room, map of Japan, red or orange map, standing extras, open glass door, handset at the ear, two telephones on one desk, readable buttons, Marta sitting
```

#### Blok 34 — Scena 8, UJ9-05 — [ECHO-224: telefon biurkowy na pustym stanowisku obok]

> **Ślad (ECHO-224):** było — słuchawka telefonu ściennego, tło: ściana i okno; dołączany wynik B4 → jest — inscenizacja z telefonem biurkowym na pustym stanowisku obok Marty (karta sc. 8, A0.5); prompt pozytywny bez negacji, „wall telephone, wall-mounted phone” tylko w negative prompt. Poprzednia wersja bloku: commit `9e6e671`.

| Pole | Wartość |
|---|---|
| Czas klipu | 9 s |
| Plan | zbliżenie (od ramion) |
| Kamera / kąt | z tej samej strony co UJ9-04 (przejście środkowe), bliżej i bardziej z przodu; zablokowana |
| Kto w kadrze i co robi | Marta sama, słucha |
| Emocja | twarz się nie zmienia, ale coś w niej zatrzymuje się na sekundę |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | słuchawka telefonu biurkowego przy PRAWYM uchu w PRAWEJ ręce, spiralny przewód w dół do aparatu na blacie |
| Dołącz (obrazy z repo) | wynik bloku 33 `E01_SC08_UJ9-04_start.png`; `media/referencje/postacie/MARTA_38_glowny.jpg`; `media/referencje/postacie/MARTA_38_3_4_lewo.jpg` |
| Zależność (macierz sek. 5.0) | dołącza: 33; dziedziczy: 32 start, 32 koniec, 33; status: gotowy |
| Plik wyniku | `E01_SC08_UJ9-05_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080); the picture fills the whole frame from edge to edge as one continuous film frame. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. THE DESK TELEPHONE MARTA ANSWERS: on the empty desk immediately to Marta's LEFT, at the LEFT end of that desk next to its left monitor, about 20 cm from the front edge: a black office desk telephone, the same model as on every desk of the room (as in the attached scene-6 frames): a low, angled black base, the handset lying lengthwise on the hook along the LEFT side of the base, a black coiled spiral cord from the handset to the base, a keypad and a small grey display on the right part with plain blank keys, one small green line light. Marta's own desk keeps its own single black desk telephone next to her RIGHT monitor, in its place. CHARACTERS: Marta, a woman of 38 (the same woman as in the attached Marta images, same face): her own feminine face, focused intelligent look, alert brown eyes; dark-brown hair pinned up in a LOW loose bun with a few loose strands framing the face; a dark-graphite loose zip-up jacket with a stand-up collar over a dark T-shirt; dark straight trousers; dark shoes. Her private phone stays inside her jacket pocket. SHOT: close-up from the shoulders up of Marta alone, three-quarter view turned frame-LEFT, level camera, from the same side as the attached UJ9-04 image, closer and more frontal; the room behind her (desks, operators, windows) completely out of focus. She holds the handset of the black desk telephone in her RIGHT hand at her RIGHT ear (the ear farther from the camera): only her fingers and the edge of the handset are visible behind her cheek, the coiled black cord hangs down toward the desk; her mouth and the cheek nearer the camera are fully visible. She listens, still, professional face, dry eyes, mouth closed. RULES: EXACTLY ONE person in the foreground, each person appears ONCE; the area near the camera is clear of people and objects; all mouths CLOSED, lips together; five fingers on each visible hand, two arms and two hands per person; upright posture; sides are given as frame-left / frame-right (the viewer's left and right); furniture is solid and every person stays clear of it; every screen, paper, keyboard and phone button shows plain blank texture or soft blurred shapes; static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, wall telephone, wall-mounted phone, phone on the wall, telephone on the front wall, two wall screens, mirrored room, map of Japan, red or orange map, standing extras, open glass door, handset at the left ear, hand covering the mouth, tears
```

#### Blok 35 — Scena 8, UJ9-06 — [ECHO-224: telefon biurkowy na pustym stanowisku obok]

> **Ślad (ECHO-224):** było — słuchawka telefonu ściennego; dołączany wynik B4 → jest — inscenizacja z telefonem biurkowym na pustym stanowisku obok Marty (karta sc. 8, A0.5); prompt pozytywny bez negacji, „wall telephone, wall-mounted phone” tylko w negative prompt. Poprzednia wersja bloku: commit `9e6e671`.

| Pole | Wartość |
|---|---|
| Czas klipu | 11 s |
| Plan | duże zbliżenie, lekko z dołu, prawie en face |
| Kamera / kąt | statyczna |
| Kto w kadrze i co robi | Marta sama, słucha |
| Emocja | wstrzymany oddech, wzrok utkwiony |
| Czy mówi w tym ujęciu | TAK — Marta, „Kiedy?”, okno 1,50–1,89 s; klatka startowa: usta zamknięte; **aktualizacja ECHO-213, 2026-12-09: okno ust było jak wyżej → jest 1,51–1,94 s** (pomiar sygnału finalnego audio, karta A0.4; wcześniejsze okno zostaje jako ślad) |
| Ciągłość | słuchawka telefonu biurkowego przy prawym uchu |
| Dołącz (obrazy z repo) | wynik bloku 33 `E01_SC08_UJ9-04_start.png`; `media/referencje/postacie/MARTA_38_glowny.jpg` |
| Zależność (macierz sek. 5.0) | dołącza: 33; dziedziczy: 32 start, 32 koniec, 33; status: gotowy |
| Plik wyniku | `E01_SC08_UJ9-06_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080); the picture fills the whole frame from edge to edge as one continuous film frame. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. THE DESK TELEPHONE MARTA ANSWERS: on the empty desk immediately to Marta's LEFT, at the LEFT end of that desk next to its left monitor, about 20 cm from the front edge: a black office desk telephone, the same model as on every desk of the room (as in the attached scene-6 frames): a low, angled black base, the handset lying lengthwise on the hook along the LEFT side of the base, a black coiled spiral cord from the handset to the base, a keypad and a small grey display on the right part with plain blank keys, one small green line light. Marta's own desk keeps its own single black desk telephone next to her RIGHT monitor, in its place. CHARACTERS: Marta, a woman of 38 (the same woman as in the attached Marta images, same face): her own feminine face, focused intelligent look, alert brown eyes; dark-brown hair pinned up in a LOW loose bun with a few loose strands framing the face; a dark-graphite loose zip-up jacket with a stand-up collar over a dark T-shirt; dark straight trousers; dark shoes. Her private phone stays inside her jacket pocket. SHOT: big close-up of Marta's face (from the chin to the forehead with a little margin), from a slightly lower angle, almost frontal (slightly from the left), her face in the RIGHT half of the frame; background completely out of focus. The handset of the black desk telephone is at her RIGHT ear, held in her RIGHT hand, only its edge visible behind her cheek; mouth fully visible and closed. Listening, eyes fixed, professional face. RULES: EXACTLY ONE person in the foreground, each person appears ONCE; the area near the camera is clear of people and objects; all mouths CLOSED, lips together; five fingers on each visible hand, two arms and two hands per person; upright posture; sides are given as frame-left / frame-right (the viewer's left and right); furniture is solid and every person stays clear of it; every screen, paper, keyboard and phone button shows plain blank texture or soft blurred shapes; static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, wall telephone, wall-mounted phone, phone on the wall, telephone on the front wall, two wall screens, mirrored room, map of Japan, red or orange map, standing extras, open glass door, handset covering the mouth, tears
```

#### Blok 36 — Scena 8, UJ9-07 — [ECHO-224: telefon biurkowy na pustym stanowisku obok]

> **Ślad (ECHO-224):** było — aparat ścienny przy lewej krawędzi; dołączany wynik B4 → jest — inscenizacja z telefonem biurkowym na pustym stanowisku obok Marty (karta sc. 8, A0.5); prompt pozytywny bez negacji, „wall telephone, wall-mounted phone” tylko w negative prompt. Poprzednia wersja bloku: commit `9e6e671`.

| Pole | Wartość |
|---|---|
| Czas klipu | 6 s |
| Plan | plan zbliżony (od piersi) z boku |
| Kamera / kąt | z przejścia środkowego, niżej i bliżej blatu niż UJ9-04, bardziej z profilu; statyczna |
| Kto w kadrze i co robi | Marta sama przy telefonie biurkowym na pustym stanowisku |
| Emocja | spokojnie, zawodowo |
| Czy mówi w tym ujęciu | TAK — Marta, okno 1,50–3,45 s; klatka startowa: usta zamknięte; **aktualizacja ECHO-213, 2026-12-09: okno ust było jak wyżej → jest 1,51–3,48 s** (pomiar sygnału finalnego audio, karta A0.4; wcześniejsze okno zostaje jako ślad) |
| Ciągłość | słuchawka przy prawym uchu, widełki aparatu na blacie PUSTE; w wideo: 3,7–4,8 odkłada, 4,80 słuchawka na widełkach (stem v3) |
| Dołącz (obrazy z repo) | wynik bloku 33 `E01_SC08_UJ9-04_start.png`; `media/scena5/klatki/S6-stanowisko_ref_v6.jpg` (stanowisko Marty i model telefonu biurkowego, kanon sceny 6); `media/referencje/postacie/MARTA_38_glowny.jpg`; `media/referencje/postacie/MARTA_38_3_4_lewo.jpg` |
| Zależność (macierz sek. 5.0) | dołącza: 33; dziedziczy: 32 start, 32 koniec, 33; status: gotowy |
| Plik wyniku | `E01_SC08_UJ9-07_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080); the picture fills the whole frame from edge to edge as one continuous film frame. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. THE DESK TELEPHONE MARTA ANSWERS: on the empty desk immediately to Marta's LEFT, at the LEFT end of that desk next to its left monitor, about 20 cm from the front edge: a black office desk telephone, the same model as on every desk of the room (as in the attached scene-6 frames): a low, angled black base, the handset lying lengthwise on the hook along the LEFT side of the base, a black coiled spiral cord from the handset to the base, a keypad and a small grey display on the right part with plain blank keys, one small green line light. Marta's own desk keeps its own single black desk telephone next to her RIGHT monitor, in its place. CHARACTERS: Marta, a woman of 38 (the same woman as in the attached Marta images, same face): her own feminine face, focused intelligent look, alert brown eyes; dark-brown hair pinned up in a LOW loose bun with a few loose strands framing the face; a dark-graphite loose zip-up jacket with a stand-up collar over a dark T-shirt; dark straight trousers; dark shoes. Her private phone stays inside her jacket pocket. SHOT: chest-up shot from the side, the camera lower and closer to the desk than in the attached UJ9-04 image: the black desk telephone stands on the desk at the lower LEFT edge of the frame with its hook EMPTY; Marta in the RIGHT half of the frame, three-quarter view turned frame-LEFT, holding the handset at her RIGHT ear with her RIGHT hand, the coiled black cord running from the handset down to the phone base. Behind her the room softly out of focus. Mouth visible and closed, calm professional face. RULES: EXACTLY ONE person in the foreground, each person appears ONCE; the area near the camera is clear of people and objects; all mouths CLOSED, lips together; five fingers on each visible hand, two arms and two hands per person; upright posture; sides are given as frame-left / frame-right (the viewer's left and right); furniture is solid and every person stays clear of it; every screen, paper, keyboard and phone button shows plain blank texture or soft blurred shapes; static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, wall telephone, wall-mounted phone, phone on the wall, telephone on the front wall, two wall screens, mirrored room, map of Japan, red or orange map, standing extras, open glass door, handset on the hook, two handsets
```

#### Blok 37 — Scena 8, UJ9-08 — TRYB KLATEK (start + koniec) — [ECHO-224: telefon biurkowy na pustym stanowisku obok]

> **Ślad (ECHO-224):** było — kamera na ścianę czołową z aparatem ściennym, Tomek wolnym pasem wzdłuż ściany; dołączany wynik B3 → jest — inscenizacja z telefonem biurkowym na pustym stanowisku obok Marty (karta sc. 8, A0.5); prompt pozytywny bez negacji, „wall telephone, wall-mounted phone” tylko w negative prompt. Poprzednia wersja bloku: commit `9e6e671`.
> **Ślad (KARTY-sc8-D6B r2):** prompt start: „Tomek stands far back on the free strip of floor in front of the wall screen” → „Tomek stands further back in the central aisle at the left end of the third row …, about 3 m from her” (dojście 2,8 s = ok. 2,5–3 m zamiast 8–10 m; audio bez zmian); start i koniec: „its chair pushed in” → „its empty chair stands pulled back about 0.5 m …” — wg `UJ7-01_start_v5`.

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | średni szeroki, dwójka z boku |
| Kamera / kąt | w przejściu środkowym, ok. 4 m za konsolą Marty, na ścianę czołową; STATYCZNA — TRYB KLATEK |
| Kto w kadrze i co robi | Marta stoi przy pustym stanowisku (prawa); Tomek w głębi w przejściu środkowym przy lewym końcu 3. rzędu (ok. 3 m) idzie 4 zwykłe kroki i staje 1 m z lewej od niej [D6B r2: było „w głębi przed telebimem schodzi przejściem środkowym” — 8–10 m w 2,8 s] |
| Emocja | Marta: płytki oddech; Tomek: coś wyczuwa |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | słuchawka na widełkach aparatu na blacie; Tomek startuje przy lewym końcu 3. rzędu (od UJ9-01 zszedł tam poza kadrem) [D6B r2: było „startuje tam, gdzie był w UJ9-01”] |
| Dołącz (obrazy z repo) | wynik bloku 32 `E01_SC08_UJ9-03_koniec.png`; wynik bloku 30 `E01_SC08_UJ9-01_start.png`; `media/scena5/klatki/UJ7-01_start_v5.jpg` (kanon sc. 6: puste stanowisko bezpośrednio po LEWEJ Marty z telefonem biurkowym); `media/referencje/miejsca/M02_PSE_SALA_PL_popoludnie_v6.jpg` (pełna sala; plansza `media/referencje/miejsca/REF_sala_pelna_FINAL_do_akceptacji.jpg` przyjęta jako baza sc. 8 — ECHO-225); `media/referencje/postacie/MARTA_38_glowny.jpg`; `media/referencje/postacie/TOMEK_35_glowny.jpg`; `media/referencje/postacie/TOMEK_35_sylwetka.jpg` |
| Zależność (macierz sek. 5.0) | start — dołącza: 30, 32 koniec; dziedziczy: 30, 32 start, 32 koniec; status: gotowy / koniec — dołącza: 30, 32 koniec, 37 start; dziedziczy: 30, 32 start, 32 koniec, 37 start; status: gotowy |
| Plik wyniku | `E01_SC08_UJ9-08_start.png` oraz `E01_SC08_UJ9-08_koniec.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080); the picture fills the whole frame from edge to edge as one continuous film frame. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. THE ROOM (power-grid dispatch control room, the same room as in the attached room images, fixed geography): on the FRONT WALL exactly ONE large wall screen showing a calm GREEN map of Poland with thin white grid lines; to the left of the screen, at the same wall, a grey metal TWO-DOOR cabinet with two vertical handles in the middle (closed) and a potted plant; to the right of the screen a black speaker panel; the rest of the front wall is a plain wall surface. The right side wall is a row of large windows with afternoon sun. Rows of desks face the screen; every desk has two monitors, a keyboard and exactly ONE black desk telephone; black swivel chairs. A free strip of floor runs between the front wall and the first row of desks; a central aisle with cable trays in the floor runs from the glass doors to the screen; a free aisle runs along the windows at the ends of the rows. The glass doors of the room are CLOSED. Every desk visible in the frame is occupied by a seated, working operator; the ONLY empty places are the desk immediately to Marta's LEFT in her own console (an absent colleague; its empty chair stands pulled back about 0.5 m from that desk, facing the desk, in front of its monitors) and Marta's own chair while she is away from it. Background operators are adults of mixed ages in grey or beige sweaters, olive shirts and white shirts, with grey hair, dark short hair or loose shoulder-length hair, clearly different from Marta, Tomek and the duty officer; they sit and stay softly out of focus. THE DESK TELEPHONE MARTA ANSWERS: on the empty desk immediately to Marta's LEFT, at the LEFT end of that desk next to its left monitor, about 20 cm from the front edge: a black office desk telephone, the same model as on every desk of the room (as in the attached scene-6 frames): a low, angled black base, the handset lying lengthwise on the hook along the LEFT side of the base, a black coiled spiral cord from the handset to the base, a keypad and a small grey display on the right part with plain blank keys, one small green line light. Marta's own desk keeps its own single black desk telephone next to her RIGHT monitor, in its place. CHARACTERS: Marta, a woman of 38 (the same woman as in the attached Marta images, same face): her own feminine face, focused intelligent look, alert brown eyes; dark-brown hair pinned up in a LOW loose bun with a few loose strands framing the face; a dark-graphite loose zip-up jacket with a stand-up collar over a dark T-shirt; dark straight trousers; dark shoes. Her private phone stays inside her jacket pocket. Tomek, a man of 35 (the same man as in the attached Tomek images, same face): slightly tired everyday face, soft jaw, warm hazel eyes; short, slightly tousled brown hair; a light-blue collared shirt with the sleeves rolled to the elbows and the top button open; navy trousers; brown shoes; empty hands. SHOT (START FRAME): medium-wide two-shot from the central aisle with the cable trays, about 4 m behind Marta's console, at standing eye height, looking toward the front wall: in the depth the wall screen with the green map; Marta stands in the RIGHT half of the frame at the empty desk at the left end of her console (the left end of the console borders the central aisle), facing the desk and its black desk telephone, the handset back on the hook, seen from the side in three-quarter view from behind. Tomek stands further back in the central aisle at the left end of the third row (the row directly in front of Marta's console), about 3 m from her, centre-left of the frame, looking at her, eyebrows slightly drawn, hands at his sides. Mouths closed. RULES: EXACTLY TWO people in the foreground, each person appears ONCE; the area near the camera is clear of people and objects; all mouths CLOSED, lips together; five fingers on each visible hand, two arms and two hands per person; upright posture; sides are given as frame-left / frame-right (the viewer's left and right); furniture is solid and every person stays clear of it; every screen, paper, keyboard and phone button shows plain blank texture or soft blurred shapes; static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, wall telephone, wall-mounted phone, phone on the wall, telephone on the front wall, two wall screens, mirrored room, map of Japan, red or orange map, standing extras, open glass door, person walking through desks, person standing on a desk
```

Prompt — klatka końcowa (wklej jako osobną wiadomość po akceptacji startu; dołącz wynik `E01_SC08_UJ9-08_start.png` oraz te same pliki):
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080); the picture fills the whole frame from edge to edge as one continuous film frame. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. THE ROOM (power-grid dispatch control room, the same room as in the attached room images, fixed geography): on the FRONT WALL exactly ONE large wall screen showing a calm GREEN map of Poland with thin white grid lines; to the left of the screen, at the same wall, a grey metal TWO-DOOR cabinet with two vertical handles in the middle (closed) and a potted plant; to the right of the screen a black speaker panel; the rest of the front wall is a plain wall surface. The right side wall is a row of large windows with afternoon sun. Rows of desks face the screen; every desk has two monitors, a keyboard and exactly ONE black desk telephone; black swivel chairs. A free strip of floor runs between the front wall and the first row of desks; a central aisle with cable trays in the floor runs from the glass doors to the screen; a free aisle runs along the windows at the ends of the rows. The glass doors of the room are CLOSED. Every desk visible in the frame is occupied by a seated, working operator; the ONLY empty places are the desk immediately to Marta's LEFT in her own console (an absent colleague; its empty chair stands pulled back about 0.5 m from that desk, facing the desk, in front of its monitors) and Marta's own chair while she is away from it. Background operators are adults of mixed ages in grey or beige sweaters, olive shirts and white shirts, with grey hair, dark short hair or loose shoulder-length hair, clearly different from Marta, Tomek and the duty officer; they sit and stay softly out of focus. THE DESK TELEPHONE MARTA ANSWERS: on the empty desk immediately to Marta's LEFT, at the LEFT end of that desk next to its left monitor, about 20 cm from the front edge: a black office desk telephone, the same model as on every desk of the room (as in the attached scene-6 frames): a low, angled black base, the handset lying lengthwise on the hook along the LEFT side of the base, a black coiled spiral cord from the handset to the base, a keypad and a small grey display on the right part with plain blank keys, one small green line light. Marta's own desk keeps its own single black desk telephone next to her RIGHT monitor, in its place. CHARACTERS: Marta, a woman of 38 (the same woman as in the attached Marta images, same face): her own feminine face, focused intelligent look, alert brown eyes; dark-brown hair pinned up in a LOW loose bun with a few loose strands framing the face; a dark-graphite loose zip-up jacket with a stand-up collar over a dark T-shirt; dark straight trousers; dark shoes. Her private phone stays inside her jacket pocket. Tomek, a man of 35 (the same man as in the attached Tomek images, same face): slightly tired everyday face, soft jaw, warm hazel eyes; short, slightly tousled brown hair; a light-blue collared shirt with the sleeves rolled to the elbows and the top button open; navy trousers; brown shoes; empty hands. SHOT (END FRAME, same camera, framing and light as the attached start frame): Tomek now stands in the central aisle about 1 m frame-LEFT of Marta, next to the left end of her console; they face each other (Tomek facing frame-RIGHT, Marta turned frame-LEFT toward him). The handset lies on the hook of the desk telephone. Mouths closed. RULES: EXACTLY TWO people in the foreground, each person appears ONCE; the area near the camera is clear of people and objects; all mouths CLOSED, lips together; five fingers on each visible hand, two arms and two hands per person; upright posture; sides are given as frame-left / frame-right (the viewer's left and right); furniture is solid and every person stays clear of it; every screen, paper, keyboard and phone button shows plain blank texture or soft blurred shapes; static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, wall telephone, wall-mounted phone, phone on the wall, telephone on the front wall, two wall screens, mirrored room, map of Japan, red or orange map, standing extras, open glass door, person walking through desks, person standing on a desk
```

#### Blok 38 — Scena 8, UJ9-09 — [ECHO-224: telefon biurkowy na pustym stanowisku obok]

> **Ślad (ECHO-224):** było — tło: ściana czołowa, panel, aparat ścienny za Martą; dołączany wynik B3 → jest — inscenizacja z telefonem biurkowym na pustym stanowisku obok Marty (karta sc. 8, A0.5); prompt pozytywny bez negacji, „wall telephone, wall-mounted phone” tylko w negative prompt. Poprzednia wersja bloku: commit `9e6e671`.

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | zbliżenie dwójki (od piersi) z boku |
| Kamera / kąt | statyczna |
| Kto w kadrze i co robi | Tomek (lewa) i Marta (prawa) |
| Emocja | Tomek: niepokój, brwi w górę; Marta: neutralnie |
| Czy mówi w tym ujęciu | TAK — Tomek, „Co?”, okno 1,50–2,00 s; klatka startowa: usta zamknięte; **aktualizacja ECHO-213, 2026-12-09: okno ust było jak wyżej → jest 1,47–2,10 s** (pomiar sygnału finalnego audio, karta A0.4; wcześniejsze okno zostaje jako ślad) |
| Ciągłość | = koniec UJ9-08, bliżej; za Martą skraj pustego biurka z telefonem (słuchawka na widełkach) |
| Dołącz (obrazy z repo) | wynik bloku 37 `E01_SC08_UJ9-08_koniec.png`; `media/referencje/postacie/MARTA_38_glowny.jpg`; `media/referencje/postacie/TOMEK_35_glowny.jpg`; `media/referencje/postacie/TOMEK_35_3_4_prawo.jpg` |
| Zależność (macierz sek. 5.0) | dołącza: 37 koniec; dziedziczy: 30, 32 start, 32 koniec, 37 start, 37 koniec; status: gotowy |
| Plik wyniku | `E01_SC08_UJ9-09_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080); the picture fills the whole frame from edge to edge as one continuous film frame. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. THE DESK TELEPHONE MARTA ANSWERS: on the empty desk immediately to Marta's LEFT, at the LEFT end of that desk next to its left monitor, about 20 cm from the front edge: a black office desk telephone, the same model as on every desk of the room (as in the attached scene-6 frames): a low, angled black base, the handset lying lengthwise on the hook along the LEFT side of the base, a black coiled spiral cord from the handset to the base, a keypad and a small grey display on the right part with plain blank keys, one small green line light. Marta's own desk keeps its own single black desk telephone next to her RIGHT monitor, in its place. CHARACTERS: Marta, a woman of 38 (the same woman as in the attached Marta images, same face): her own feminine face, focused intelligent look, alert brown eyes; dark-brown hair pinned up in a LOW loose bun with a few loose strands framing the face; a dark-graphite loose zip-up jacket with a stand-up collar over a dark T-shirt; dark straight trousers; dark shoes. Her private phone stays inside her jacket pocket. Tomek, a man of 35 (the same man as in the attached Tomek images, same face): slightly tired everyday face, soft jaw, warm hazel eyes; short, slightly tousled brown hair; a light-blue collared shirt with the sleeves rolled to the elbows and the top button open; navy trousers; brown shoes; empty hands. SHOT: tight chest-up two-shot from the side: Tomek in the LEFT half of the frame facing frame-RIGHT, leaning slightly toward Marta, eyebrows slightly raised; Marta in the RIGHT half facing frame-LEFT, looking at him with a neutral face; behind Marta the edge of the empty desk with the black desk telephone, handset on the hook; further back the rows of desks and the wall screen, softly out of focus. Mouths closed. RULES: EXACTLY TWO people in the foreground, each person appears ONCE; the area near the camera is clear of people and objects; all mouths CLOSED, lips together; five fingers on each visible hand, two arms and two hands per person; upright posture; sides are given as frame-left / frame-right (the viewer's left and right); furniture is solid and every person stays clear of it; every screen, paper, keyboard and phone button shows plain blank texture or soft blurred shapes; static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, wall telephone, wall-mounted phone, phone on the wall, telephone on the front wall, two wall screens, mirrored room, map of Japan, red or orange map, standing extras, open glass door, third person, shoulder in foreground
```

#### Blok 39 — Scena 8, UJ9-10 — [ECHO-224: telefon biurkowy na pustym stanowisku obok]

> **Ślad (ECHO-224):** było — tło: okna przy ścianie z aparatem ściennym; dołączany wynik B4 → jest — inscenizacja z telefonem biurkowym na pustym stanowisku obok Marty (karta sc. 8, A0.5); prompt pozytywny bez negacji, „wall telephone, wall-mounted phone” tylko w negative prompt. Poprzednia wersja bloku: commit `9e6e671`.

| Pole | Wartość |
|---|---|
| Czas klipu | 8 s (do przeliczenia po nowym nagraniu) |
| Plan | zbliżenie (od ramion) |
| Kamera / kąt | z przejścia środkowego, z prawej strony Tomka (poza kadrem); statyczna |
| Kto w kadrze i co robi | Marta sama; Tomek poza kadrem z lewej |
| Emocja | bardzo spokojnie, jak komunikat |
| Czy mówi w tym ujęciu | TAK — Marta, „Ares IV milczy… ESA nie ma kontaktu. Z Piotrem też.” (okno do przeliczenia po nagraniu); klatka startowa: usta zamknięte; **aktualizacja ECHO-213, 2026-12-09: okno ust było jak wyżej → jest 1,50–7,65 s** (pomiar sygnału finalnego audio, karta A0.4; wcześniejsze okno zostaje jako ślad) |
| Ciągłość | ręce wzdłuż ciała |
| Dołącz (obrazy z repo) | wynik bloku 33 `E01_SC08_UJ9-04_start.png`; `media/referencje/postacie/MARTA_38_glowny.jpg`; `media/referencje/postacie/MARTA_38_3_4_lewo.jpg` |
| Zależność (macierz sek. 5.0) | dołącza: 33; dziedziczy: 32 start, 32 koniec, 33; status: gotowy |
| Plik wyniku | `E01_SC08_UJ9-10_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080); the picture fills the whole frame from edge to edge as one continuous film frame. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. CHARACTERS: Marta, a woman of 38 (the same woman as in the attached Marta images, same face): her own feminine face, focused intelligent look, alert brown eyes; dark-brown hair pinned up in a LOW loose bun with a few loose strands framing the face; a dark-graphite loose zip-up jacket with a stand-up collar over a dark T-shirt; dark straight trousers; dark shoes. Her private phone stays inside her jacket pocket. SHOT: close-up from the shoulders up of Marta alone, three-quarter view turned frame-LEFT (toward Tomek, who stands outside the frame on the left), level camera from the central aisle; behind her the console, the working operators and the windows with warm afternoon light, out of focus. Her arms hang at her sides, below the frame. Very calm face, dry eyes, mouth closed, both hands away from the face. RULES: EXACTLY ONE person in the foreground, each person appears ONCE; the area near the camera is clear of people and objects; all mouths CLOSED, lips together; five fingers on each visible hand, two arms and two hands per person; upright posture; sides are given as frame-left / frame-right (the viewer's left and right); furniture is solid and every person stays clear of it; every screen, paper, keyboard and phone button shows plain blank texture or soft blurred shapes; static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, wall telephone, wall-mounted phone, phone on the wall, telephone on the front wall, two wall screens, mirrored room, map of Japan, red or orange map, standing extras, open glass door, Tomek's shoulder in the foreground, tears
```

#### Blok 40 — Scena 8, UJ9-11/12 — [ECHO-224: telefon biurkowy na pustym stanowisku obok]

> **Ślad (ECHO-224):** było — ta sama inscenizacja przy ścianie z aparatem, dołączany wynik B3 → jest — inscenizacja z telefonem biurkowym na pustym stanowisku obok Marty (karta sc. 8, A0.5); prompt pozytywny bez negacji, „wall telephone, wall-mounted phone” tylko w negative prompt. Poprzednia wersja bloku: commit `9e6e671`.

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s (jeden klip zamiast dwóch) |
| Plan | zbliżenie (od ramion) |
| Kamera / kąt | statyczna |
| Kto w kadrze i co robi | Tomek sam; Marta poza kadrem z prawej |
| Emocja | patrzy, szuka jej reakcji; potem łagodnie pociesza |
| Czy mówi w tym ujęciu | TAK — Tomek, okno 3,00–5,21 s (wcześniej 2 s samego spojrzenia); klatka startowa: usta zamknięte; **aktualizacja ECHO-213, 2026-12-09: okno ust było jak wyżej → jest 3,00–5,26 s** (pomiar sygnału finalnego audio, karta A0.4; wcześniejsze okno zostaje jako ślad) |
| Ciągłość | ręce luźno |
| Dołącz (obrazy z repo) | wynik bloku 37 `E01_SC08_UJ9-08_koniec.png`; `media/referencje/postacie/TOMEK_35_glowny.jpg`; `media/referencje/postacie/TOMEK_35_3_4_prawo.jpg` |
| Zależność (macierz sek. 5.0) | dołącza: 37 koniec; dziedziczy: 30, 32 start, 32 koniec, 37 start, 37 koniec; status: gotowy |
| Plik wyniku | `E01_SC08_UJ9-11-12_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080); the picture fills the whole frame from edge to edge as one continuous film frame. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. CHARACTERS: Tomek, a man of 35 (the same man as in the attached Tomek images, same face): slightly tired everyday face, soft jaw, warm hazel eyes; short, slightly tousled brown hair; a light-blue collared shirt with the sleeves rolled to the elbows and the top button open; navy trousers; brown shoes; empty hands. SHOT: close-up from the shoulders up of Tomek alone, three-quarter view turned frame-RIGHT (toward Marta, who stands outside the frame on the right); behind him the central aisle and the edge of the wall screen with the green map, softly out of focus. Eyebrows drawn together, eyes searching her face, mouth closed. RULES: EXACTLY ONE person in the foreground, each person appears ONCE; the area near the camera is clear of people and objects; all mouths CLOSED, lips together; five fingers on each visible hand, two arms and two hands per person; upright posture; sides are given as frame-left / frame-right (the viewer's left and right); furniture is solid and every person stays clear of it; every screen, paper, keyboard and phone button shows plain blank texture or soft blurred shapes; static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, wall telephone, wall-mounted phone, phone on the wall, telephone on the front wall, two wall screens, mirrored room, map of Japan, red or orange map, standing extras, open glass door, Marta's shoulder in the foreground
```

#### Blok 41 — Scena 8, UJ9-13 — [ECHO-224: telefon biurkowy na pustym stanowisku obok]

> **Ślad (ECHO-224):** było — tło okna przy ścianie z aparatem; dołączany wynik B4 → jest — inscenizacja z telefonem biurkowym na pustym stanowisku obok Marty (karta sc. 8, A0.5); prompt pozytywny bez negacji, „wall telephone, wall-mounted phone” tylko w negative prompt. Poprzednia wersja bloku: commit `9e6e671`.

| Pole | Wartość |
|---|---|
| Czas klipu | 6 s |
| Plan | plan zbliżony (od piersi), kamera lekko wyżej |
| Kamera / kąt | statyczna |
| Kto w kadrze i co robi | Marta sama |
| Emocja | „zbyt spokojnie”: napięte ramiona, zaciśnięte palce |
| Czy mówi w tym ujęciu | TAK — Marta, okno 1,50–3,41 s (odwraca się od 3,5 s); klatka startowa: usta zamknięte; **aktualizacja ECHO-213, 2026-12-09: okno ust było jak wyżej → jest 1,47–3,50 s** (pomiar sygnału finalnego audio, karta A0.4; wcześniejsze okno zostaje jako ślad) |
| Ciągłość | = koniec UJ9-10: patrzy w lewo na Tomka |
| Dołącz (obrazy z repo) | wynik bloku 39 `E01_SC08_UJ9-10_start.png`; `media/referencje/postacie/MARTA_38_glowny.jpg`; `media/referencje/postacie/MARTA_38_3_4_lewo.jpg`; `media/referencje/postacie/MARTA_38_tyl.jpg` |
| Zależność (macierz sek. 5.0) | dołącza: 39; dziedziczy: 32 start, 32 koniec, 33, 39; status: gotowy |
| Plik wyniku | `E01_SC08_UJ9-13_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080); the picture fills the whole frame from edge to edge as one continuous film frame. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. CHARACTERS: Marta, a woman of 38 (the same woman as in the attached Marta images, same face): her own feminine face, focused intelligent look, alert brown eyes; dark-brown hair pinned up in a LOW loose bun with a few loose strands framing the face; a dark-graphite loose zip-up jacket with a stand-up collar over a dark T-shirt; dark straight trousers; dark shoes. Her private phone stays inside her jacket pocket. SHOT: chest-up shot of Marta alone from a slightly higher camera on the same side as the attached UJ9-10 image, in the RIGHT half of the frame, three-quarter view turned frame-LEFT (toward Tomek outside the frame); shoulders slightly raised and tense, her hands visible with the fingers clenched; behind her the console and the windows, out of focus. Too-calm, colourless face, dry eyes, mouth closed. RULES: EXACTLY ONE person in the foreground, each person appears ONCE; the area near the camera is clear of people and objects; all mouths CLOSED, lips together; five fingers on each visible hand, two arms and two hands per person; upright posture; sides are given as frame-left / frame-right (the viewer's left and right); furniture is solid and every person stays clear of it; every screen, paper, keyboard and phone button shows plain blank texture or soft blurred shapes; static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, wall telephone, wall-mounted phone, phone on the wall, telephone on the front wall, two wall screens, mirrored room, map of Japan, red or orange map, standing extras, open glass door, tears, Tomek in frame
```

#### Blok 42 — Scena 8, UJ9-14 — TRYB KLATEK (start + koniec) — [ECHO-224: telefon biurkowy na pustym stanowisku obok]

> **Ślad (ECHO-224):** było — Marta wchodzi z prawej krawędzi kadru z przejścia przy oknach → jest — inscenizacja z telefonem biurkowym na pustym stanowisku obok Marty (karta sc. 8, A0.5); prompt pozytywny bez negacji, „wall telephone, wall-mounted phone” tylko w negative prompt. Poprzednia wersja bloku: commit `9e6e671`.
> **Ślad (KARTY-sc8-D6B r2):** prompt start i koniec: „MARTA'S DESK (second row, …)” → „(fourth row counted from the wall screen …)”; „its chair pushed in” → „its empty chair … pulled back about 0.5 m …”; start: dodane „to the LEFT of its pulled-back empty chair”; koniec: „the neighbour's desk is empty with its chair pushed in” → „… its empty chair still pulled back about 0.5 m from the desk as in the start frame” — wg `UJ7-01_start_v5`.

| Pole | Wartość |
|---|---|
| Czas klipu | 6 s |
| Plan | jak UJ9-03 (średni szeroki z tyłu-z prawej) |
| Kamera / kąt | STATYCZNA — TRYB KLATEK |
| Kto w kadrze i co robi | Marta wraca dwa kroki od pustego stanowiska do swojego krzesła i siada (3,00–3,93); Tomka nie ma |
| Emocja | neutralnie, zawodowo; 3 s ciszy po siadaniu |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | start: krzesło Marty odsunięte i puste, długopis na blacie, Marta stoi przy pustym stanowisku zwrócona w prawo; koniec: siedzi przysunięta, dłonie na klawiaturze; puste krzesło sąsiedniego stanowiska odsunięte ok. 0,5 m przez cały klip [D6B r2: było „chair pushed in”] |
| Dołącz (obrazy z repo) | wynik bloku 32 `E01_SC08_UJ9-03_koniec.png`; wynik bloku 32 `E01_SC08_UJ9-03_start.png`; `media/scena5/klatki/S6-stanowisko_ref_v6.jpg` (stanowisko Marty i model telefonu biurkowego, kanon sceny 6); `media/referencje/postacie/MARTA_38_glowny.jpg`; `media/referencje/postacie/MARTA_38_tyl.jpg` |
| Zależność (macierz sek. 5.0) | start — dołącza: 32 start, 32 koniec; dziedziczy: 32 start, 32 koniec; status: gotowy / koniec — dołącza: 32 start, 32 koniec, 42 start; dziedziczy: 32 start, 32 koniec, 42 start; status: gotowy |
| Plik wyniku | `E01_SC08_UJ9-14_start.png` oraz `E01_SC08_UJ9-14_koniec.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080); the picture fills the whole frame from edge to edge as one continuous film frame. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. THE ROOM (power-grid dispatch control room, the same room as in the attached room images, fixed geography): on the FRONT WALL exactly ONE large wall screen showing a calm GREEN map of Poland with thin white grid lines; to the left of the screen, at the same wall, a grey metal TWO-DOOR cabinet with two vertical handles in the middle (closed) and a potted plant; to the right of the screen a black speaker panel; the rest of the front wall is a plain wall surface. The right side wall is a row of large windows with afternoon sun. Rows of desks face the screen; every desk has two monitors, a keyboard and exactly ONE black desk telephone; black swivel chairs. A free strip of floor runs between the front wall and the first row of desks; a central aisle with cable trays in the floor runs from the glass doors to the screen; a free aisle runs along the windows at the ends of the rows. The glass doors of the room are CLOSED. Every desk visible in the frame is occupied by a seated, working operator; the ONLY empty places are the desk immediately to Marta's LEFT in her own console (an absent colleague; its empty chair stands pulled back about 0.5 m from that desk, facing the desk, in front of its monitors) and Marta's own chair while she is away from it. Background operators are adults of mixed ages in grey or beige sweaters, olive shirts and white shirts, with grey hair, dark short hair or loose shoulder-length hair, clearly different from Marta, Tomek and the duty officer; they sit and stay softly out of focus. MARTA'S DESK (fourth row counted from the wall screen: three rows of occupied desks stand between her console and the screen, and one more occupied row stands behind her console; right half of the room, facing the screen): exactly two monitors showing only soft abstract blurred shapes, one keyboard with plain blank keys, one mouse on the right, exactly ONE black desk telephone next to the RIGHT monitor, one black over-ear headset with a microphone lying on the desk, one black work smartphone lying on the desk; her black swivel chair. THE DESK TELEPHONE MARTA ANSWERS: on the empty desk immediately to Marta's LEFT, at the LEFT end of that desk next to its left monitor, about 20 cm from the front edge: a black office desk telephone, the same model as on every desk of the room (as in the attached scene-6 frames): a low, angled black base, the handset lying lengthwise on the hook along the LEFT side of the base, a black coiled spiral cord from the handset to the base, a keypad and a small grey display on the right part with plain blank keys, one small green line light. Marta's own desk keeps its own single black desk telephone next to her RIGHT monitor, in its place. CHARACTERS: Marta, a woman of 38 (the same woman as in the attached Marta images, same face): her own feminine face, focused intelligent look, alert brown eyes; dark-brown hair pinned up in a LOW loose bun with a few loose strands framing the face; a dark-graphite loose zip-up jacket with a stand-up collar over a dark T-shirt; dark straight trousers; dark shoes. Her private phone stays inside her jacket pocket. SHOT (START FRAME): the same camera, framing and light as the attached UJ9-03 images (medium-wide shot from behind and slightly to the right of Marta's desk): Marta's swivel chair is pushed back about 0.5 m and EMPTY; the black pen lies on her desk to the right of the keyboard; Marta stands in front of the empty neighbouring desk near the centre of the frame, to the LEFT of its pulled-back empty chair, already turned frame-RIGHT toward her own chair, her arms at her sides; the handset lies on the hook of the neighbour's desk telephone. Tomek stays outside the frame. Neutral, professional face, mouth closed. RULES: EXACTLY ONE person in the foreground, each person appears ONCE; the area near the camera is clear of people and objects; all mouths CLOSED, lips together; five fingers on each visible hand, two arms and two hands per person; upright posture; sides are given as frame-left / frame-right (the viewer's left and right); furniture is solid and every person stays clear of it; every screen, paper, keyboard and phone button shows plain blank texture or soft blurred shapes; static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, wall telephone, wall-mounted phone, phone on the wall, telephone on the front wall, two wall screens, mirrored room, map of Japan, red or orange map, standing extras, open glass door, person passing through the chair, Tomek in frame, Marta sitting on the neighbour chair
```

Prompt — klatka końcowa (wklej jako osobną wiadomość po akceptacji startu; dołącz wynik `E01_SC08_UJ9-14_start.png` oraz te same pliki):
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080); the picture fills the whole frame from edge to edge as one continuous film frame. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. THE ROOM (power-grid dispatch control room, the same room as in the attached room images, fixed geography): on the FRONT WALL exactly ONE large wall screen showing a calm GREEN map of Poland with thin white grid lines; to the left of the screen, at the same wall, a grey metal TWO-DOOR cabinet with two vertical handles in the middle (closed) and a potted plant; to the right of the screen a black speaker panel; the rest of the front wall is a plain wall surface. The right side wall is a row of large windows with afternoon sun. Rows of desks face the screen; every desk has two monitors, a keyboard and exactly ONE black desk telephone; black swivel chairs. A free strip of floor runs between the front wall and the first row of desks; a central aisle with cable trays in the floor runs from the glass doors to the screen; a free aisle runs along the windows at the ends of the rows. The glass doors of the room are CLOSED. Every desk visible in the frame is occupied by a seated, working operator; the ONLY empty places are the desk immediately to Marta's LEFT in her own console (an absent colleague; its empty chair stands pulled back about 0.5 m from that desk, facing the desk, in front of its monitors) and Marta's own chair while she is away from it. Background operators are adults of mixed ages in grey or beige sweaters, olive shirts and white shirts, with grey hair, dark short hair or loose shoulder-length hair, clearly different from Marta, Tomek and the duty officer; they sit and stay softly out of focus. MARTA'S DESK (fourth row counted from the wall screen: three rows of occupied desks stand between her console and the screen, and one more occupied row stands behind her console; right half of the room, facing the screen): exactly two monitors showing only soft abstract blurred shapes, one keyboard with plain blank keys, one mouse on the right, exactly ONE black desk telephone next to the RIGHT monitor, one black over-ear headset with a microphone lying on the desk, one black work smartphone lying on the desk; her black swivel chair. THE DESK TELEPHONE MARTA ANSWERS: on the empty desk immediately to Marta's LEFT, at the LEFT end of that desk next to its left monitor, about 20 cm from the front edge: a black office desk telephone, the same model as on every desk of the room (as in the attached scene-6 frames): a low, angled black base, the handset lying lengthwise on the hook along the LEFT side of the base, a black coiled spiral cord from the handset to the base, a keypad and a small grey display on the right part with plain blank keys, one small green line light. Marta's own desk keeps its own single black desk telephone next to her RIGHT monitor, in its place. CHARACTERS: Marta, a woman of 38 (the same woman as in the attached Marta images, same face): her own feminine face, focused intelligent look, alert brown eyes; dark-brown hair pinned up in a LOW loose bun with a few loose strands framing the face; a dark-graphite loose zip-up jacket with a stand-up collar over a dark T-shirt; dark straight trousers; dark shoes. Her private phone stays inside her jacket pocket. SHOT (END FRAME, same camera, framing and light as the attached start frame): Marta sits on her swivel chair pulled in to the desk, facing her monitors, both hands resting on the keyboard; the black pen still lies on the desk to the right of the keyboard; the neighbour's desk is empty, its empty chair still pulled back about 0.5 m from the desk as in the start frame, its handset on the hook. Neutral, professional face, back straight, mouth closed. RULES: EXACTLY ONE person in the foreground, each person appears ONCE; the area near the camera is clear of people and objects; all mouths CLOSED, lips together; five fingers on each visible hand, two arms and two hands per person; upright posture; sides are given as frame-left / frame-right (the viewer's left and right); furniture is solid and every person stays clear of it; every screen, paper, keyboard and phone button shows plain blank texture or soft blurred shapes; static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, wall telephone, wall-mounted phone, phone on the wall, telephone on the front wall, two wall screens, mirrored room, map of Japan, red or orange map, standing extras, open glass door, person passing through the chair, Tomek in frame, Marta sitting on the neighbour chair
```

#### Blok 43 — Scena 8, UJ9-15 — [ECHO-224: telefon biurkowy na pustym stanowisku obok]

> **Ślad (ECHO-224):** było — opis sali w prompcie z aparatem na ścianie czołowej; inscenizacja bez zmian → jest — inscenizacja z telefonem biurkowym na pustym stanowisku obok Marty (karta sc. 8, A0.5); prompt pozytywny bez negacji, „wall telephone, wall-mounted phone” tylko w negative prompt. Poprzednia wersja bloku: commit `9e6e671`.
> **Ślad (KARTY-sc8-D6B r2):** prompt: „MARTA'S DESK (second row, …)” → „(fourth row counted from the wall screen …)” — wg `UJ7-01_start_v5`.

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | zbliżenie twarzy przy monitorze |
| Kamera / kąt | z przodu-lewej (od strony monitorów); zablokowana |
| Kto w kadrze i co robi | Marta sama, pracuje |
| Emocja | neutralnie; za chwilę same oczy idą w lewo-w górę ku szafie |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | siedzi; wzrok na monitorze |
| Dołącz (obrazy z repo) | `media/scena5/klatki/S6-stanowisko_ref_v6.jpg` (stanowisko Marty, kanon sceny 6); `media/referencje/postacie/MARTA_38_glowny.jpg`; `media/referencje/postacie/MARTA_38_3_4_lewo.jpg` |
| Zależność (macierz sek. 5.0) | dołącza: —; dziedziczy: —; status: gotowy |
| Plik wyniku | `E01_SC08_UJ9-15_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080); the picture fills the whole frame from edge to edge as one continuous film frame. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. MARTA'S DESK (fourth row counted from the wall screen: three rows of occupied desks stand between her console and the screen, and one more occupied row stands behind her console; right half of the room, facing the screen): exactly two monitors showing only soft abstract blurred shapes, one keyboard with plain blank keys, one mouse on the right, exactly ONE black desk telephone next to the RIGHT monitor, one black over-ear headset with a microphone lying on the desk, one black work smartphone lying on the desk; her black swivel chair. CHARACTERS: Marta, a woman of 38 (the same woman as in the attached Marta images, same face): her own feminine face, focused intelligent look, alert brown eyes; dark-brown hair pinned up in a LOW loose bun with a few loose strands framing the face; a dark-graphite loose zip-up jacket with a stand-up collar over a dark T-shirt; dark straight trousers; dark shoes. Her private phone stays inside her jacket pocket. SHOT: close-up of Marta's face at her monitors, seen from the front-left (from the monitors' side), her face in the RIGHT half of the frame in three-quarter view turned frame-LEFT, lit slightly by the screen; the room behind her softly out of focus. Eyes on the screen, neutral face, mouth closed. Every screen shows soft blurred shapes. RULES: EXACTLY ONE person in the foreground, each person appears ONCE; the area near the camera is clear of people and objects; all mouths CLOSED, lips together; five fingers on each visible hand, two arms and two hands per person; upright posture; sides are given as frame-left / frame-right (the viewer's left and right); furniture is solid and every person stays clear of it; every screen, paper, keyboard and phone button shows plain blank texture or soft blurred shapes; static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, wall telephone, wall-mounted phone, phone on the wall, telephone on the front wall, two wall screens, mirrored room, map of Japan, red or orange map, standing extras, open glass door, tears, readable screen
```

#### Blok 44 — Scena 8, UJ9-16 — [ECHO-224: telefon biurkowy na pustym stanowisku obok] — **WSTRZYMANE (W PACZCE POPRAWEK 01 — sekcja 3.10, prompt tylko tam)**

> **Ślad (ECHO-224):** było — opis sali w prompcie z aparatem na ścianie czołowej; inscenizacja bez zmian → jest — inscenizacja z telefonem biurkowym na pustym stanowisku obok Marty (karta sc. 8, A0.5); prompt pozytywny bez negacji, „wall telephone, wall-mounted phone” tylko w negative prompt. Poprzednia wersja bloku: commit `9e6e671`.

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s (w montażu 1 s) |
| Plan | insert (plan zbliżony szafy), lekko z dołu |
| Kamera / kąt | od strony biurka Marty; statyczna |
| Kto w kadrze i co robi | nikt; zamknięta szafa |
| Emocja | — |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | ta sama szafa co w scenie 3 (S2-H); oba skrzydła domknięte; teczki NIE widać |
| Dołącz (obrazy z repo) | `media/referencje/miejsca/M02_PSE_SALA_PL_glowny_v6.jpg` (szafa) + `media/scena2/wideo/S2-H_klatka_3.5s.png` (gotowa klatka z 3,5 s ujęcia S2-H z paczki: ta sama zamknięta szafa) |
| Zależność (macierz sek. 5.0) | dołącza: —; dziedziczy: —; status: WSTRZYMANY — czeka na: W PACZCE POPRAWEK 01 — sekcja 3.10, prompt tylko tam |
| Plik wyniku | `E01_SC08_UJ9-16_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080); the picture fills the whole frame from edge to edge as one continuous film frame. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. THE ROOM (power-grid dispatch control room, the same room as in the attached room images, fixed geography): on the FRONT WALL exactly ONE large wall screen showing a calm GREEN map of Poland with thin white grid lines; to the left of the screen, at the same wall, a grey metal TWO-DOOR cabinet with two vertical handles in the middle (closed) and a potted plant; to the right of the screen a black speaker panel; the rest of the front wall is a plain wall surface. The right side wall is a row of large windows with afternoon sun. Rows of desks face the screen; every desk has two monitors, a keyboard and exactly ONE black desk telephone; black swivel chairs. A free strip of floor runs between the front wall and the first row of desks; a central aisle with cable trays in the floor runs from the glass doors to the screen; a free aisle runs along the windows at the ends of the rows. The glass doors of the room are CLOSED. SHOT: close shot of a grey metal TWO-DOOR cabinet with two vertical handles in the middle, both doors fully CLOSED, standing against the front wall of the dispatch room next to the large wall screen (the edge of the calm green map at the RIGHT edge of the frame, out of focus); slightly low angle from the direction of Marta's desk. The cabinet surface is plain grey metal. RULES: the frame shows the cabinet, the wall and the edge of the screen only, empty of people; every surface shows plain blank texture; static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, wall telephone, wall-mounted phone, phone on the wall, telephone on the front wall, two wall screens, mirrored room, map of Japan, red or orange map, standing extras, open glass door, people, hands, shadows of people, open cabinet door, yellow folder, stickers, labels
```

#### Blok 45 — Scena 8, UJ9-17 — [ECHO-224: telefon biurkowy na pustym stanowisku obok]

> **Ślad (ECHO-224):** było — opis sali w prompcie z aparatem na ścianie czołowej; inscenizacja bez zmian → jest — inscenizacja z telefonem biurkowym na pustym stanowisku obok Marty (karta sc. 8, A0.5); prompt pozytywny bez negacji, „wall telephone, wall-mounted phone” tylko w negative prompt. Poprzednia wersja bloku: commit `9e6e671`.
> **Ślad (KARTY-sc8-D6B r2):** prompt: „MARTA'S DESK (second row, …)” → „(fourth row counted from the wall screen …)” — wg `UJ7-01_start_v5`.

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | jak UJ9-15 |
| Kamera / kąt | zablokowana |
| Kto w kadrze i co robi | Marta sama |
| Emocja | „cień w oczach”, potem powrót do zawodowej ostrości |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | = koniec UJ9-15: wzrok jeszcze w lewo-w górę; ostatni kadr sceny 8 |
| Dołącz (obrazy z repo) | wynik bloku 43 `E01_SC08_UJ9-15_start.png` (ten sam kadr); `media/referencje/postacie/MARTA_38_glowny.jpg` |
| Zależność (macierz sek. 5.0) | dołącza: 43; dziedziczy: 43; status: gotowy |
| Plik wyniku | `E01_SC08_UJ9-17_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080); the picture fills the whole frame from edge to edge as one continuous film frame. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. MARTA'S DESK (fourth row counted from the wall screen: three rows of occupied desks stand between her console and the screen, and one more occupied row stands behind her console; right half of the room, facing the screen): exactly two monitors showing only soft abstract blurred shapes, one keyboard with plain blank keys, one mouse on the right, exactly ONE black desk telephone next to the RIGHT monitor, one black over-ear headset with a microphone lying on the desk, one black work smartphone lying on the desk; her black swivel chair. CHARACTERS: Marta, a woman of 38 (the same woman as in the attached Marta images, same face): her own feminine face, focused intelligent look, alert brown eyes; dark-brown hair pinned up in a LOW loose bun with a few loose strands framing the face; a dark-graphite loose zip-up jacket with a stand-up collar over a dark T-shirt; dark straight trousers; dark shoes. Her private phone stays inside her jacket pocket. SHOT: exactly the same framing as the attached UJ9-15 image (close-up of Marta's face at her monitors from the front-left, face in the RIGHT half, three-quarter view turned frame-LEFT), with her eyes still looking up and to the frame-LEFT, beyond the monitors (toward the cabinet outside the frame); her head stays in the same position as in the attached image; a faint shadow in her eyes; neutral face, mouth closed. RULES: EXACTLY ONE person in the foreground, each person appears ONCE; the area near the camera is clear of people and objects; all mouths CLOSED, lips together; five fingers on each visible hand, two arms and two hands per person; upright posture; sides are given as frame-left / frame-right (the viewer's left and right); furniture is solid and every person stays clear of it; every screen, paper, keyboard and phone button shows plain blank texture or soft blurred shapes; static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, wall telephone, wall-mounted phone, phone on the wall, telephone on the front wall, two wall screens, mirrored room, map of Japan, red or orange map, standing extras, open glass door, head turned, tears
```

## 6. Otwarte decyzje wpływające na obraz (z wariantem domyślnym użytym w promptach)

| Nr | Decyzja | Co mówią źródła | Wariant domyślny w promptach | Ujęcia |
|---|---|---|---|---|
| D1 | Start klatek sc. 7 bez Agi | analiza sc. 7, decyzja 1: najpierw laboratorium (bez UJ8-09 — brak audio) i kuchnia bez Agi; grafika wstrzymana do wznowienia (ECHO-201, ECHO-202) | prompty są dla wszystkich ujęć; ujęcia z Agą oznaczone WSTRZYMANE | UJ8-24…29 |
| D2 | **Mała Aga: zgoda na wizerunek dziecka i wygląd — rozstrzygnięte ECHO-223** (Q38 B) [D6B r2, uzupełnienie: było — decyzja otwarta, ujęcia wstrzymane „do decyzji D2” → jest — ujęcia czekają na zaakceptowany obraz wzorcowy małej Agi (ECHO-223; D2 rozstrzygnięte)] | brak referencji (`AGA_P2_mala_*` zablokowane: zgoda na wizerunek dziecka); wiek: scenariusz „może 4–5 lat”, R01 4–5 lat, głos zatwierdzony jako dziecko ok. 5–7 lat (ECHO-207) — **sprzeczność do rozstrzygnięcia**; włosy i ubiór tylko PROPOZYCJA R01 | opis z R01: ok. 4–5 lat, krótkie ciemnobrązowe włosy, ciemnobrązowe oczy, pastelowy sweterek; alternatywa z analizy: inscenizacja bez twarzy dziecka | UJ8-24 (koniec), 25, 27, 28, 29 |
| D3 | Liczba kartek Marka w kuchni | karta: „kilka”; ECHO-182 wymaga liczby; analiza sc. 7, decyzja 5: propozycja „dokładnie trzy” | exactly THREE sheets | UJ8-20…27 |
| D4 | Kolory kredy | scenariusz: „dwa kolory pisma — jej i jego”; biała = Marek, żółta = Vera to PROPOZYCJA (LK-10, analiza decyzja 4) | biała Marek, żółta Vera | UJ8-01…19 |
| D5 | Kuchnia w lustrze | referencja M10 ma kuchenkę po prawej; karta: odbicie w lustrze, żeby Vera była z lewej (decyzja inscenizacyjna do akceptacji, sek. 5 pkt 7) | `M10_mirrored.png` = M10 odbity raz w poziomie wg paczki poprawek 01 §0.6 [ECHO-239: było „obraz B2 = M10 odbity i poszerzony”] | UJ8-20…30 |
| D6 | **Telefon w sc. 8 — rozstrzygnięte ECHO-224 = B** (Q39 B, 2026-12-09) | było: „nie ma go na żadnej referencji sali; karta: dodać na ścianie czołowej …; wariant domyślny: telefon ścienny dodany (B3, B4); bloki z nagłówkiem ZALEŻNE OD D6” → jest: Marta odbiera telefon BIURKOWY na pustym stanowisku bezpośrednio po jej LEWEJ (`UJ7-01_start_v5`); sala jak w sc. 3 i 6; B3/B4 usunięte | telefon biurkowy na pustym stanowisku obok (karta A0.5); w negative prompt „wall telephone, wall-mounted phone” | przepisane bloki 30–45 (UJ9-01…17), w tym trasa UJ9-03, -08, -14; zależności — macierz 5.0 |
| D7 | Plansza pełnej sali PSE — **rozstrzygnięte ECHO-225 = A** (Q40 A) | było: „`REF_sala_pelna_FINAL_do_akceptacji.jpg` czeka na akceptację (ECHO-201)” → jest: plansza przyjęta jako baza wszystkich ujęć sc. 8 z biurkami | pełna sala `_v6` (z planszy) jako baza; plansza dołączona w blokach 30, 32, 37 | wszystkie ujęcia sc. 8 z biurkami |
| D8 | UJ8-18: drzwi w kadrze czy wariant zastępczy | karta: wariant zastępczy (ciasny kadr Marka bez drzwi, dźwięk drzwi spoza kadru) do decyzji właściciela | drzwi w kadrze (jak w karcie) | UJ8-18 |
| D9 | Spojrzenie na szafę w LEWO; dyżurna sama w kadrze; słuchawka w prawej ręce; UJ9-11/12 jeden klip | karta sc. 6, sek. 5 pkt 7 (b)–(e) (pkt (a) rozstrzygnięty ECHO-224): decyzje właściciela (krótko) | jak w karcie | UJ9-02, 04…07, 11/12, 15…17 |
| D10 | Ziarno obrazu w przeszłości | A02 W5 proponuje drobne ziarno dla przeszłości (PROPOZYCJA REŻYSERSKA); specyfikacja teł anime R02 i referencje M09/M10 — „no film grain” | bez ziarna (jak referencje) | sc. 7 |
| D11 | UJ8-09 i UJ9-10: brak finalnego audio | „Co?” Very — brak nagrania (Q25); UJ9-10 — nowe nagranie z „Z Piotrem też.” | klatki startowe bez zmian (usta zamknięte); zmienia się tylko długość klipu | UJ8-09, UJ9-10 |

## 7. Nazwy plików i co odesłać

- **Wzór nazwy:** `E01_SC<nr sceny w filmie, 2 cyfry>_<oznaczenie ujęcia>_<start|koniec>.png`, np. `E01_SC07_UJ8-03_start.png`, `E01_SC07_UJ8-07_koniec.png`, `E01_SC08_UJ9-01_start.png`. Ukośnik w ujęciach łączonych zamieniamy na myślnik: `E01_SC07_UJ8-05-06_start.png`, `E01_SC08_UJ9-11-12_start.png`. Obrazy bazowe: `E01_SC07_BAZA_laboratorium.png`; `E01_SC07_BAZA_kuchnia.png` — ZASTĄPIONY przez `M10_mirrored.png`, nie powstaje (ECHO-239) [ECHO-224: było także `E01_SC08_BAZA_*` z bloków B3/B4 — usunięte].
- Numer sceny w nazwie = numer w filmie (7, 8); oznaczenie ujęcia = dawne (`UJ8-…`, `UJ9-…`), bo tak działają karty i montaż (NUMERACJA_SCEN_E01).
- **Format:** PNG, 16:9, bez pasów i ramek; jeśli czat oddał inny format — zapisz i zaznacz to w liście.
- **Odesłać:** wszystkie pliki ([ECHO-224: było 4 bazowe → jest] 2 bazowe + 45 startowe + 9 końcowe = 56, minus wstrzymane z Agą, jeśli nie powstały) oraz listę: nazwa pliku → uwaga czatu o różnicach → Twoja uwaga (OK / do poprawki). Pliki trafią do niezależnej kontroli (Evaluator wg `CHECKLISTY_KONTROLI_E01.md`, sek. 1 i 5a) przed jakimkolwiek wideo (ECHO-155, ECHO-187).

## 8. Źródła tego briefu

- `docs/produkcja/wideo/KARTY_UJEC_P2.md` (sc. 7: A0, sek. 1–4) i `docs/produkcja/wideo/KARTY_UJEC_scena6.md` (sc. 8: A0, sek. 1–5).
- `docs/produkcja/wideo/ANALIZA_gotowosci_scena7_P2.md`, `docs/produkcja/wideo/ANALIZA_gotowosci_scena8_PSE_Ares.md` (sek. 3–4, 8).
- `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md` — SCENA 7 (L1250) i SCENA 8 (L1354), po ECHO-209.
- `docs/produkcja/NUMERACJA_SCEN_E01.md`.
- `autobot/DECYZJE.md` — ECHO-059, -073, -074, -075, -081 (styl anime), -150, -152, -155, -160, -167, -170, -182, -187, -190, -201, -202, -205…-214, -223, -224 (Q39 B: telefon biurkowy), -225 (Q40 A: plansza pełnej sali).
- `docs/produkcja/referencje/R01_postacie_E01_anime_spec.md` (blok stylu, rysy twarzy, mała Aga 6.7.3, dyżurna 6.17), `docs/produkcja/referencje/R02_miejsca_E01_sc1-10_anime_spec.md` (M09, M10).
- `docs/produkcja/pakiet/A02_przewodnik_wizualny.md` (sek. 1 format 16:9, sek. 3.5 W5).
- `docs/produkcja/REJESTR_BLEDOW_E01.md` i `docs/produkcja/CHECKLISTY_KONTROLI_E01.md` (zakazy w sek. 2.4).
- Zaakceptowane klatki sceny 6 (`media/scena5/klatki/`) — styl i kanon sali; referencje `media/referencje/postacie/` i `media/referencje/miejsca/`.
