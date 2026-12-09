# Brief grafiki E01 — sceny 7 i 8: klatki startowe do wklejenia w czat generujący obrazy

Plik dla zewnętrznego systemu generowania obrazów (czat, bez dostępu do repozytorium). Właściciel wkleja go po kawałku i ręcznie dołącza obrazy referencyjne. Ten plik nic nie generuje i nic nie kosztuje. Grafika w repozytorium jest wstrzymana (ECHO-201, ECHO-202): generacja odbywa się wyłącznie poza repozytorium, z decyzji właściciela.

- **Sceny (numery w filmie):** scena 7 = dawny blok P2 (oznaczenia ujęć `UJ8-…`, karta `KARTY_UJEC_P2.md`); scena 8 = dawna scena 6 (oznaczenia `UJ9-…`, karta `KARTY_UJEC_scena6.md`) — wg `docs/produkcja/NUMERACJA_SCEN_E01.md`.
- **Liczba ujęć w kartach:** scena 7 — 29 (UJ8-01…30, z czego UJ8-05/06 to jeden klip), scena 8 — 16 (UJ9-01…17, z czego UJ9-11/12 to jeden klip); razem **45**. Każde ujęcie ma tu jeden prompt klatki startowej (45 promptów). Ujęcia w trybie klatek (start + koniec) mają dodatkowo prompt klatki końcowej (9). Przed nimi 4 obrazy bazowe miejsc (B1–B4), których wymagają karty ujęć.
- **Stan źródeł:** karty ujęć sc. 7 i 8 (sek. A0 nadrzędna), analizy gotowości obu scen, scenariusz E01 po ECHO-209, decyzje do ECHO-214. Okna ust podane przy ujęciach pochodzą z tabel A0.3 kart (pomiar 2026-12-07); dokładne okna z finalnego audio dojdą do kart wg ECHO-213 — klatek startowych to nie zmienia, bo każda klatka startowa ma usta zamknięte (rejestr B-113, checklista K-17). **Aktualizacja ECHO-213, 2026-12-09:** dokładne okna z finalnego audio (sc. 7 v6, sc. 8 v3, pomiar sygnału) są w kartach (A0.4) i w `docs/produkcja/audio/OKNA_UST_sc7_sc8.md`; przy ujęciach poniżej dopisane jako „→ jest”.

## 0. Instrukcja dla właściciela (jak tego użyć)

1. Otwórz nowy czat. Wklej **cały blok z sekcji 1 („WKLEJ NAJPIERW”)** i dołącz do tej samej wiadomości obrazy postaci i miejsc wymienione pod blokiem. Czat ma tylko potwierdzić, że zrozumiał, i czekać.
2. Potem wklejaj **bloki z sekcji 5 po kolei** (B1, B2, B3, B4, potem ujęcia od 1 do 45). Przy każdym bloku dołącz pliki z listy „Dołącz”. Do jednej wiadomości wklej jeden blok (prompt + negative prompt).
3. Po każdym obrazie oceń go (lista kontrolna w sekcji 2.4). Jeśli jest dobry — zapisz pod nazwą podaną w bloku i napisz „dalej”. Jeśli nie — napisz, co poprawić (czat ma poprawić tylko to miejsce).
4. **Proporcje kadru trzeba podać czatowi wprost:** każdy prompt zawiera „landscape 16:9 widescreen (target 1920x1080)”. Jeśli czat odda obraz w innych proporcjach (np. kwadrat albo 3:2), poproś o 16:9 jeszcze raz; nie przyjmuj obrazu z czarnymi pasami ani ramką (B-103, K-14).
5. Ujęcia oznaczone **WSTRZYMANE (mała Aga)** generuj dopiero po decyzji D2 (sekcja 6).
6. Na koniec odeślij pliki zgodnie z sekcją 7 i wklej odpowiedź czatu (lista plików) do rozmowy z orkiestratorem.

## 1. WKLEJ NAJPIERW (instrukcja dla czatu)

**Paczka plików:** `media/grafika_brief/E01_sc7_sc8_referencje.zip` — folder `STYL/` (klatki z gotowych scen 5 i 6), wszystkie referencje postaci i miejsc pod tymi samymi ścieżkami co w briefie oraz `INDEKS.txt` (który plik do którego bloku).

**Wariant bez ręcznego dołączania (czat sam pobiera z GitHuba):** instrukcja krok po kroku z pełnymi adresami plików — `media/grafika_brief/INSTRUKCJA_DLA_CZATU.md`.

Najpierw załącz 12 obrazów z folderu `STYL/` z paczki jako wzorzec stylu, w dwóch wiadomościach po 6 obrazów (pierwsza: 6 plików `STYL_sc05_*`, druga: 6 plików `STYL_sc06_*`), każda z dopiskiem „style reference, wait”. Klatki STYL są wzorem wyłącznie stylu rysunku, światła i koloru, NIE twarzy ani wieku (Vera ma na nich 24 lata, Dąbrowski 30); twarze i wiek bierze się tylko z referencji postaci. Otwarte usta i rekwizyty widoczne na klatkach STYL (np. smartfon przy uchu Marty) nie są wzorem. Potem wklej blok poniżej.

Dołącz do tej wiadomości (jako obrazy): `media/referencje/postacie/VERA_P2_35_glowny.jpg`, `media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg`, `media/referencje/postacie/MARTA_38_glowny.jpg`, `media/referencje/postacie/TOMEK_35_glowny.jpg`, `media/referencje/postacie/DYZURNA_30_glowny.jpg`, `media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg`, `media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_glowny.jpg`, `media/referencje/miejsca/M02_PSE_SALA_PL_popoludnie_v6.jpg`. Jeśli czat przyjmuje mniej obrazów w jednej wiadomości, dołącz je w kilku wiadomościach z dopiskiem „reference, wait”.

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
| **Marta** (sc. 8) | 38 | skupiona, inteligentna twarz, czujne brązowe oczy | ciemnobrązowe, NISKI luźny kok, kilka pasm przy twarzy | ciemnografitowa luźna kurtka na zamek ze stójką, ciemna koszulka; ciemne proste spodnie, ciemne buty | czarny długopis (PRAWA ręka, od UJ9-03 leży na blacie z prawej od klawiatury); słuchawka telefonu ściennego (PRAWA ręka, PRAWE ucho, UJ9-04…07); prywatny telefon w beżowym etui w prawej kieszeni (niewidoczny) | identyczna jak w zaakceptowanej sc. 6 (to samo popołudnie); zawsze w PRAWEJ połowie kadru, patrzy w LEWO | `MARTA_38_glowny`, `_3_4_lewo`, `_3_4_prawo`, `_profil_prawo`, `_tyl` | karta sc. 6 sek. 2 i A0.2; analiza sc. 8 sek. 4 |
| **Tomek** (sc. 8) | 35 | lekko zmęczona, codzienna twarz, miękka szczęka, ciepłe piwne oczy | krótkie, lekko potargane brązowe | jasnoniebieska koszula z kołnierzykiem, rękawy podwinięte do łokci, rozpięty górny guzik; granatowe spodnie; brązowe buty | puste ręce | zawsze z LEWEJ, twarzą w PRAWO; przychodzi od telebimu | `TOMEK_35_glowny`, `_3_4_prawo`, `_sylwetka` | karta sc. 6 sek. 2; R01 6.4.1 (rysy) |
| **Dyżurna** (sc. 8) | ok. 30 | miła, uważna twarz, mały nos, ciemne oczy, miękkie brwi | długie ciemnobrązowe, WYSOKI kucyk, kilka pasm przy twarzy | kremowobiała koszula z kołnierzykiem; ciemne spodnie z wysokim stanem; czarne płaskie buty | brak (bez słuchawki) | ma ciemne włosy jak Marta — zawsze „high ponytail, cream-white blouse” | `DYZURNA_30_glowny`, `_3_4_lewo`, `_sylwetka` | karta sc. 6 sek. 2; R01 6.17 |
| **Operatorzy w tle** (sc. 8) | — | — | — | — | — | siedzą i pracują, nieostrzy; nikt nie stoi; nikt nie wygląda jak Marta, Tomek ani dyżurna | pełna sala `M02_PSE_SALA_PL_popoludnie_v6.jpg` | ECHO-160, ECHO-167, ECHO-170 |

## 4. Karty lokacji

### 4.1 Laboratorium UW, wieczór (sc. 7, UJ8-01…19)
- **Referencja:** `media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg` (= `widok_N`). Pozostałe widoki M09 są niespójne (tablica na dwóch ścianach) — nie używać; widoki K1/K2/K4 powstają z obrazu głównego (karta sek. 1, 5).
- **Układ (kierunki umowne):** tablica zielona na ścianie „północnej”; ściana „wschodnia” — dwa duże okna, noc, światła miasta, parapet, przed oknami stolik z lampką i kartkami; ściana „zachodnia” — ciągły blat laboratoryjny z szufladami, lampka, luźne kartki; ściana „południowa” — drzwi drewniane, gładkie, klamka (dźwignia) po PRAWEJ stronie skrzydła od środka, zawiasy po lewej, otwierają się DO ŚRODKA.
- **Meble i rekwizyty (liczby stałe):** 1 tablica; 1 biała kreda (Marek), 1 żółta kreda (Vera) — przypisanie kolorów to PROPOZYCJA (D4); 2 drewniane krzesła ok. 1,5 m przed tablicą, siedziskami do tablicy (na referencji stoją inaczej — obraz B1); 1 stos kartek na blacie zachodnim; drzwi zamknięte poza UJ8-18.
- **Światło:** noc, ciepłe lampki biurkowe, bez górnych świetlówek.
- **Kamery:** K1 (róg przy oknach, tablica przy prawej krawędzi, Vera bliżej i z lewej), K2 (róg przy blatach, tablica przy lewej krawędzi, Marek bliżej i z prawej), K3 (na wprost tablicy, tylko inserty), K4 (plecami do tablicy, na krzesła i drzwi). Żadne ujęcie z postaciami nie jest od strony sali.
- **Ciągłość:** tablica stan A tylko w UJ8-01; od UJ8-02 stan B (dodatkowa biała strzałka i żółty znak); kreda w prawych rękach do UJ8-05/06, od UJ8-07 na półce; od UJ8-07 oboje siedzą (Vera krzesło od okien, Marek od blatów); UJ8-15 Marek wstaje, jego krzesło zostaje; UJ8-17 Vera wstaje, jej krzesło zostaje; UJ8-18 drzwi otwierają się i zamykają w klipie.

### 4.2 Kuchnia Very i Marka, inny dzień (sc. 7, UJ8-20…30)
- **Referencja:** `media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_glowny.jpg` **odbita w lustrze** (kuchenka z lewej, stół z prawej) i poszerzona — obraz B2 (karta sek. 1, 5 pkt 3; decyzja D5). Pozostałe widoki M10 niespójne — nie używać.
- **Układ (po odbiciu):** z lewej kuchenka elektryczna (garnek, czajnik), obok blat z szufladami; w głębi z lewej lodówka; tylna ściana od lewej: puste drewniane krzesełko dziecięce z zielonym siedziskiem, przejście do korytarzyka BEZ drzwi (drzwi w głębi korytarzyka zamknięte przez całą scenę), kredens; prawa ściana: okno z firanką i zlew; na środku dywanik; z prawej okrągły stół z 3 krzesłami.
- **Rekwizyty (liczby stałe):** 1 drewniana łyżka (Vera, prawa ręka); 1 garnek, pokrywka leży na blacie; 1 krzesełko dziecięce, puste; 3 krzesła przy stole; kartki Marka — liczba DO DECYZJI (D3, domyślnie 3); 1 gruby wydruk tylko od UJ8-27.
- **Światło:** ciepłe światło domowe, dzień w oknie (pora nie podana w scenariuszu — LK-07).
- **Kamery:** KA (ogólny jak B2), KB (od okna/zlewu ok. 45° w prawo, na stół i przejście), KC (od stołu na kuchenkę).
- **Ciągłość:** od UJ8-23 krzesło Marka odsunięte, kartki na stole; Aga wbiega z przejścia (UJ8-24); wydruk na brzegu stołu od UJ8-27; Aga nie dotyka krzesełka ani kuchenki.

### 4.3 Sala dyspozytorska PSE, popołudnie T−9 (sc. 8, UJ9-01…17)
- **Referencje:** pełna sala `media/referencje/miejsca/M02_PSE_SALA_PL_popoludnie_v6.jpg` (plansza `REF_sala_pelna_FINAL_do_akceptacji.jpg` czeka na akceptację — D7); tylko warianty `_PL_` (bez „PL” jest mapa Japonii); stanowisko Marty `media/scena5/klatki/S6-stanowisko_ref_v6.jpg`; kanon tła `media/scena5/klatki/UJ7-11_start_v5.jpg`; tylna ściana `M02_PSE_SALA_PL_widok_S_v5.jpg` (na nim szklane drzwi stoją po innej stronie — w UJ9-02 kadr bez drzwi).
- **Układ:** ściana czołowa — jeden telebim z zieloną mapą Polski; z lewej od telebimu szara metalowa szafa dwudrzwiowa z dwoma pionowymi uchwytami (ta sama co w sc. 3, S2-H) i roślina; z prawej czarny panel głośnika, potem **telefon ścienny (do dodania — D6; zależne ujęcia: UJ9-01, 04…13 — lista w sek. 6)**; prawa ściana — rząd dużych okien; rzędy biurek przodem do telebimu (2 monitory, klawiatura, czarny telefon); wolny pas podłogi przed ścianą czołową; wolne przejście przy oknach; szklane drzwi zamknięte.
- **Stanowisko Marty:** drugi rząd, prawa połowa sali; 2 monitory, klawiatura, mysz z prawej, JEDEN czarny telefon stacjonarny przy PRAWYM monitorze, słuchawki nauszne z mikrofonem i czarny smartfon służbowy na blacie; czarne krzesło obrotowe; biurko obok puste (nieobecna koleżanka).
- **Ciągłość:** długopis w prawej ręce Marty w UJ9-01, od UJ9-03 na blacie z prawej od klawiatury; krzesło Marty odsunięte od UJ9-03 do UJ9-14; słuchawka telefonu ściennego przy PRAWYM uchu w UJ9-04…07, potem na widełkach; Tomek zostaje przy telefonie po UJ9-13; szafa zawsze zamknięta, teczki nie widać.

## 5. Bloki do wklejania po kolei

Każdy blok jest samodzielny: zawiera styl, format, światło, miejsce, pełny opis postaci i zasady. Nazwa pliku wyniku jest podana w nagłówku bloku.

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

#### Blok B2 — kuchnia odbita w lustrze i poszerzona (karta sc. 7, sek. 1 i 5 pkt 3)

- **Plik wyniku:** `E01_SC07_BAZA_kuchnia.png`
- **Dołącz:** `media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_glowny.jpg`

```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, a different day: warm homely light from the ceiling lamp, daylight in the window; colour grade slightly warm-desaturated, a faded warm-neutral palette (warm yellow-beige, wooden furniture, slightly faded). No modern devices. TASK: take the attached kitchen image, MIRROR it horizontally (left and right swapped) and show it from about 1.5 m farther back, so that after mirroring the stove is fully in frame at the LEFT and nobody and nothing is close to the camera. Keep the same kitchen: same furniture, materials, colours, light and drawing style; do not redesign it. THE KITCHEN (small, lived-in apartment kitchen; layout fixed for the whole scene): at the LEFT an electric stove with exactly ONE pot (its lid lies on the counter next to the stove) and a kettle, next to it a counter with drawers; further back on the left a refrigerator; on the back wall, from left to right: exactly ONE empty wooden child's high chair with a green seat standing against the wall, then an open doorway WITHOUT a door leading into a small hallway (the door at the far end of the hallway is CLOSED), then a dresser to the right of the doorway; on the right wall a window with a net curtain and a sink; a rug in the middle of the floor; at the RIGHT a round table with exactly THREE chairs (one on the doorway side, one at the back in front of the dresser, one at the front right). NO people, no child, no toys, no spoon, no printouts. No text, letters, numbers, logos or readable labels.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, people, child, toys, text, door in the doorway
```

#### Blok B3 — pełna sala z dodanym telefonem ściennym (karta sc. 8, sek. 1 i 5 pkt 1) — DECYZJA D6

- **Plik wyniku:** `E01_SC08_BAZA_telefon_scienny.png`
- **Dołącz:** `media/referencje/miejsca/M02_PSE_SALA_PL_popoludnie_v6.jpg`

```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. TASK: edit the attached dispatch-room image and keep EVERYTHING exactly as it is (framing, room, people at the desks, the single wall screen with the calm green map of Poland, the cabinet, the windows, colours, light, drawing style). Add only ONE object: a light-grey wall telephone on the front wall between the black speaker panel to the right of the wall screen and the first window, about 1.4 m above the floor, with its handset on a coiled cord hanging on the hook on the RIGHT side of the phone and a row of line buttons with no readable digits. The free strip of floor between the front wall and the first row of desks must stay visible and empty from the screen to the phone. Do not move or redraw anything else. No text, letters, numbers or logos.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, second wall screen, mirrored room, red or orange map, readable digits, extra people standing
```

#### Blok B4 — widok wzdłuż ściany czołowej z telefonem, tło dla UJ9-04…07, -10, -13 (karta sc. 8, sek. 5 pkt 2) — DECYZJA D6

- **Plik wyniku:** `E01_SC08_BAZA_sciana_z_telefonem.png`
- **Dołącz:** wynik B3 `E01_SC08_BAZA_telefon_scienny.png`

```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. TASK: using the attached dispatch-room image as the master image of this exact place (same wall telephone, same materials, colours, light and drawing style; do not redesign anything), show a new view: the camera stands at the front wall a little to the LEFT of the light-grey wall telephone and looks along the wall toward the windows: the wall telephone is near the LEFT edge of the frame (handset on the hook on the RIGHT side of the phone), the large windows with afternoon sun fill the background on the right; a free strip of floor in front of the phone. NO people. No text, letters, numbers or logos.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, people, readable digits, second telephone
```

### Scena 7 — laboratorium (UJ8-01…19) i kuchnia (UJ8-20…30)

#### Blok 1 — Scena 7, UJ8-01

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
| Plik wyniku | `E01_SC07_UJ8-01_start.png` |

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

#### Blok 4 — Scena 7, UJ8-04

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

#### Blok 9 — Scena 7, UJ8-10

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
| Plik wyniku | `E01_SC07_UJ8-10_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, late evening: the room is lit only by warm desk lamps (no overhead fluorescent lights), the windows are dark with night city lights; colour grade slightly warm-desaturated, a faded warm-neutral palette (beige, faded gold, olive, matte brown), between cold and warm. No modern computers, no smartphones. PROPS IN THE LAB (exact counts): exactly ONE green blackboard with an abstract schematic of rectangles and arrows drawn in two chalk colours, white and yellow, with NO letters and NO numbers; exactly ONE white chalk stick and exactly ONE yellow chalk stick; exactly TWO plain wooden chairs standing about 1.5 m in front of the blackboard with their seats facing the board, about 0.5 m apart; exactly ONE loose pile of paper sheets on the long laboratory bench with drawers along the side wall; desk lamps; ONE plain smooth wooden door in the wall opposite the blackboard, lever handle on the RIGHT side of the door leaf as seen from inside the room, hinges on the left, the door opens into the room. CAMERA K2: in the corner by the laboratory benches next to the LEFT end of the blackboard, looking diagonally back into the room; the blackboard runs along the LEFT edge of the frame; in the background two tall dark windows with night city lights and the wall with the closed wooden door. CHARACTERS: Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short dark-brown slightly tousled hair; a grey-olive collared shirt with a chest pocket, sleeves rolled to the elbows; black trousers; dark-grey shoes; no tie, no glasses, no jewellery. SHOT: tighter close-up of Marek alone from a slightly lower angle, seated, looking frame-LEFT and up at the blackboard, not at Vera (she is off-frame). Quiet, sincere face with a hint of warmth, mouth closed. Dark windows softly out of focus behind him. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, second person
```

#### Blok 10 — Scena 7, UJ8-11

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

#### Blok 11 — Scena 7, UJ8-12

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

#### Blok 18 — Scena 7, UJ8-19

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | insert (jak UJ8-01) |
| Kamera / kąt | K3, statyczna |
| Kto w kadrze i co robi | nikt; tablica w stanie B |
| Emocja | — |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | stan B tablicy (= koniec UJ8-02); kreda na półce |
| Dołącz (obrazy z repo) | `media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg` (albo wynik bloku B1, jeśli powstał); wynik bloku UJ8-01 `E01_SC07_UJ8-01_start.png` (ten sam kadr) |
| Plik wyniku | `E01_SC07_UJ8-19_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, late evening: the room is lit only by warm desk lamps (no overhead fluorescent lights), the windows are dark with night city lights; colour grade slightly warm-desaturated, a faded warm-neutral palette (beige, faded gold, olive, matte brown), between cold and warm. No modern computers, no smartphones. PROPS IN THE LAB (exact counts): exactly ONE green blackboard with an abstract schematic of rectangles and arrows drawn in two chalk colours, white and yellow, with NO letters and NO numbers; exactly ONE white chalk stick and exactly ONE yellow chalk stick; exactly TWO plain wooden chairs standing about 1.5 m in front of the blackboard with their seats facing the board, about 0.5 m apart; exactly ONE loose pile of paper sheets on the long laboratory bench with drawers along the side wall; desk lamps; ONE plain smooth wooden door in the wall opposite the blackboard, lever handle on the RIGHT side of the door leaf as seen from inside the room, hinges on the left, the door opens into the room. CAMERA K3: in the middle of the room, straight on to the blackboard. SHOT: exactly the same close shot of the green blackboard as the attached UJ8-01 image (same framing, same schematic), but in board state B: the schematic now HAS one short extra white chalk arrow between the two central rectangles and one small yellow correction mark next to it. On the chalk ledge lie exactly ONE white chalk stick and exactly ONE yellow chalk stick. Warm desk-lamp light from the left. RULES: NO people, no hands, no shadows of people. No text, letters, numbers, logos, stickers, watermarks or captions anywhere.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, people, hands, shadows of people, letters on the board
```

#### Blok 19 — Scena 7, UJ8-20

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | ogólny |
| Kamera / kąt | KA, statyczna |
| Kto w kadrze i co robi | Vera (lewa) miesza w garnku; Marek (prawa) czyta kartki przy stole |
| Emocja | zwykła codzienność, spokój |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | krzesełko dziecięce PUSTE; brak dziecka; drzwi w głębi korytarzyka zamknięte |
| Dołącz (obrazy z repo) | wynik bloku B2 `E01_SC07_BAZA_kuchnia.png` (kuchnia w lustrze; bez niego układ będzie odwrócony); `media/referencje/postacie/VERA_P2_35_glowny.jpg`; `media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg` |
| Plik wyniku | `E01_SC07_UJ8-20_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, a different day: warm homely light from the ceiling lamp, daylight in the window; colour grade slightly warm-desaturated, a faded warm-neutral palette (warm yellow-beige, wooden furniture, slightly faded). No modern devices. THE KITCHEN (small, lived-in apartment kitchen; layout fixed for the whole scene): at the LEFT an electric stove with exactly ONE pot (its lid lies on the counter next to the stove) and a kettle, next to it a counter with drawers; further back on the left a refrigerator; on the back wall, from left to right: exactly ONE empty wooden child's high chair with a green seat standing against the wall, then an open doorway WITHOUT a door leading into a small hallway (the door at the far end of the hallway is CLOSED), then a dresser to the right of the doorway; on the right wall a window with a net curtain and a sink; a rug in the middle of the floor; at the RIGHT a round table with exactly THREE chairs (one on the doorway side, one at the back in front of the dresser, one at the front right). CAMERA KA: wide view of the whole kitchen as described, the stove fully in frame at the left, nobody close to the camera. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short dark-brown slightly tousled hair; a grey-olive collared shirt with a chest pocket, sleeves rolled to the elbows; black trousers; dark-grey shoes; no tie, no glasses, no jewellery. SHOT: wide shot of the kitchen. Vera stands frame-LEFT at the stove, side-on, stirring the pot with exactly ONE wooden spoon in her RIGHT hand. Marek sits frame-RIGHT on the back chair of the round table (in front of the dresser), facing the camera, reading exactly THREE loose sheets of paper held in his LEFT hand, his right hand on the table. The child's high chair against the back wall is EMPTY; no child anywhere. RULES: EXACTLY TWO people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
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
| Dołącz (obrazy z repo) | wynik bloku B2 `E01_SC07_BAZA_kuchnia.png` (kuchnia w lustrze; bez niego układ będzie odwrócony); `media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg`; `media/referencje/postacie/DABROWSKI_P2_41_3_4_lewo.jpg` (kierunek sprawdzić jak wyżej) |
| Plik wyniku | `E01_SC07_UJ8-21_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, a different day: warm homely light from the ceiling lamp, daylight in the window; colour grade slightly warm-desaturated, a faded warm-neutral palette (warm yellow-beige, wooden furniture, slightly faded). No modern devices. THE KITCHEN (small, lived-in apartment kitchen; layout fixed for the whole scene): at the LEFT an electric stove with exactly ONE pot (its lid lies on the counter next to the stove) and a kettle, next to it a counter with drawers; further back on the left a refrigerator; on the back wall, from left to right: exactly ONE empty wooden child's high chair with a green seat standing against the wall, then an open doorway WITHOUT a door leading into a small hallway (the door at the far end of the hallway is CLOSED), then a dresser to the right of the doorway; on the right wall a window with a net curtain and a sink; a rug in the middle of the floor; at the RIGHT a round table with exactly THREE chairs (one on the doorway side, one at the back in front of the dresser, one at the front right). CAMERA KB: from the window and sink side, turned about 45 degrees to the right of the main view, looking at the table and the doorway; the dresser and the doorway are in the background. CHARACTERS: Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short dark-brown slightly tousled hair; a grey-olive collared shirt with a chest pocket, sleeves rolled to the elbows; black trousers; dark-grey shoes; no tie, no glasses, no jewellery. SHOT: medium shot of Marek alone, seated at the round table, three-quarter view, eyes down at the THREE loose sheets of paper held in his LEFT hand; behind him the dresser and the open doorway without a door. Absent-minded, relaxed face, mouth closed. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, second person
```

#### Blok 21 — Scena 7, UJ8-22

| Pole | Wartość |
|---|---|
| Czas klipu | 6 s |
| Plan | średni |
| Kamera / kąt | KC, statyczna |
| Kto w kadrze i co robi | Vera przy kuchence; Marek poza kadrem |
| Emocja | spokojnie, z pamięci, cień ciepła w kąciku ust |
| Czy mówi w tym ujęciu | TAK — Vera, okno 1,50–4,19 s; klatka startowa: usta zamknięte; **aktualizacja ECHO-213, 2026-12-09: okno ust było jak wyżej → jest 1,50–4,28 s** (pomiar sygnału finalnego audio, karta A0.4; wcześniejsze okno zostaje jako ślad) |
| Ciągłość | łyżka w PRAWEJ ręce, miesza |
| Dołącz (obrazy z repo) | wynik bloku B2 `E01_SC07_BAZA_kuchnia.png` (kuchnia w lustrze; bez niego układ będzie odwrócony); `media/referencje/postacie/VERA_P2_35_glowny.jpg`; `media/referencje/postacie/VERA_P2_35_3_4_prawo.jpg` (uwaga: karta sc. 7 każe sprawdzić kierunek twarzy na tym obrazie — kierunek w kadrze określa prompt) |
| Plik wyniku | `E01_SC07_UJ8-22_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, a different day: warm homely light from the ceiling lamp, daylight in the window; colour grade slightly warm-desaturated, a faded warm-neutral palette (warm yellow-beige, wooden furniture, slightly faded). No modern devices. THE KITCHEN (small, lived-in apartment kitchen; layout fixed for the whole scene): at the LEFT an electric stove with exactly ONE pot (its lid lies on the counter next to the stove) and a kettle, next to it a counter with drawers; further back on the left a refrigerator; on the back wall, from left to right: exactly ONE empty wooden child's high chair with a green seat standing against the wall, then an open doorway WITHOUT a door leading into a small hallway (the door at the far end of the hallway is CLOSED), then a dresser to the right of the doorway; on the right wall a window with a net curtain and a sink; a rug in the middle of the floor; at the RIGHT a round table with exactly THREE chairs (one on the doorway side, one at the back in front of the dresser, one at the front right). CAMERA KC: from the table side looking toward the stove; in the background the refrigerator, a shelf and the kitchen wall. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. SHOT: medium shot of Vera alone at the stove, three-quarter view, eyes down at the pot, stirring with exactly ONE wooden spoon in her RIGHT hand; the pot lid lies on the counter beside the stove; in the background the refrigerator, a shelf and the kitchen wall. Calm face with a hint of warmth at the corner of the mouth, mouth closed. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, second person
```

#### Blok 22 — Scena 7, UJ8-23 — TRYB KLATEK (start + koniec)

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s |
| Plan | średni-ogólny (ciaśniej niż UJ8-20) |
| Kamera / kąt | KA, STATYCZNA — TRYB KLATEK |
| Kto w kadrze i co robi | Marek siedzi z kartkami; Vera w tle miesza; potem Marek wychodzi przejściem |
| Emocja | codziennie, bez pośpiechu |
| Czy mówi w tym ujęciu | TAK — Marek, okna 1,50–2,71 s i 2,98–3,57 s; klatka startowa: usta zamknięte; **aktualizacja ECHO-213, 2026-12-09: okno ust było jak wyżej → jest 1,51–3,59 s** (pomiar sygnału finalnego audio, karta A0.4; wcześniejsze okno zostaje jako ślad) |
| Ciągłość | koniec: kartki na stole, krzesło odsunięte ku kredensowi, przejście puste |
| Dołącz (obrazy z repo) | wynik bloku B2 `E01_SC07_BAZA_kuchnia.png` (kuchnia w lustrze; bez niego układ będzie odwrócony); `media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg`; `media/referencje/postacie/VERA_P2_35_glowny.jpg` |
| Plik wyniku | `E01_SC07_UJ8-23_start.png` oraz `E01_SC07_UJ8-23_koniec.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, a different day: warm homely light from the ceiling lamp, daylight in the window; colour grade slightly warm-desaturated, a faded warm-neutral palette (warm yellow-beige, wooden furniture, slightly faded). No modern devices. THE KITCHEN (small, lived-in apartment kitchen; layout fixed for the whole scene): at the LEFT an electric stove with exactly ONE pot (its lid lies on the counter next to the stove) and a kettle, next to it a counter with drawers; further back on the left a refrigerator; on the back wall, from left to right: exactly ONE empty wooden child's high chair with a green seat standing against the wall, then an open doorway WITHOUT a door leading into a small hallway (the door at the far end of the hallway is CLOSED), then a dresser to the right of the doorway; on the right wall a window with a net curtain and a sink; a rug in the middle of the floor; at the RIGHT a round table with exactly THREE chairs (one on the doorway side, one at the back in front of the dresser, one at the front right). CAMERA KA: wide view of the whole kitchen as described, the stove fully in frame at the left, nobody close to the camera. CHARACTERS: Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short dark-brown slightly tousled hair; a grey-olive collared shirt with a chest pocket, sleeves rolled to the elbows; black trousers; dark-grey shoes; no tie, no glasses, no jewellery. Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. SHOT (START FRAME): medium-wide shot of the table, the back chair and the doorway: Marek sits on the back chair reading the THREE loose sheets held in his LEFT hand; Vera stands in the background frame-LEFT at the stove, stirring with the wooden spoon in her RIGHT hand. Doorway empty, the door at the end of the hallway closed. Mouths closed. RULES: EXACTLY TWO people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, person passing through the table, open hallway door
```

Prompt — klatka końcowa (wklej jako osobną wiadomość po akceptacji startu; dołącz wynik `E01_SC07_UJ8-23_start.png` oraz te same pliki):
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, a different day: warm homely light from the ceiling lamp, daylight in the window; colour grade slightly warm-desaturated, a faded warm-neutral palette (warm yellow-beige, wooden furniture, slightly faded). No modern devices. THE KITCHEN (small, lived-in apartment kitchen; layout fixed for the whole scene): at the LEFT an electric stove with exactly ONE pot (its lid lies on the counter next to the stove) and a kettle, next to it a counter with drawers; further back on the left a refrigerator; on the back wall, from left to right: exactly ONE empty wooden child's high chair with a green seat standing against the wall, then an open doorway WITHOUT a door leading into a small hallway (the door at the far end of the hallway is CLOSED), then a dresser to the right of the doorway; on the right wall a window with a net curtain and a sink; a rug in the middle of the floor; at the RIGHT a round table with exactly THREE chairs (one on the doorway side, one at the back in front of the dresser, one at the front right). CAMERA KA: wide view of the whole kitchen as described, the stove fully in frame at the left, nobody close to the camera. CHARACTERS: Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short dark-brown slightly tousled hair; a grey-olive collared shirt with a chest pocket, sleeves rolled to the elbows; black trousers; dark-grey shoes; no tie, no glasses, no jewellery. Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. SHOT (END FRAME, same camera, framing and light): Marek is gone; the doorway is EMPTY; his back chair is pushed back toward the dresser and stays there; the THREE sheets lie on the table; Vera still stands frame-LEFT at the stove stirring with the spoon in her RIGHT hand. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, person passing through the table, open hallway door
```

#### Blok 23 — Scena 7, UJ8-24 — TRYB KLATEK (start + koniec) — **klatka końcowa WSTRZYMANA (mała Aga, decyzja D2)**; start bez Agi można robić

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | ogólny |
| Kamera / kąt | KA, STATYCZNA — TRYB KLATEK |
| Kto w kadrze i co robi | start: tylko Vera przy kuchence; koniec: mała Aga obok Very |
| Emocja | Vera: łagodny uśmiech |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | kartki na stole, krzesło Marka odsunięte; krzesełko puste, Aga go nie dotyka |
| Dołącz (obrazy z repo) | wynik bloku B2 `E01_SC07_BAZA_kuchnia.png` (kuchnia w lustrze; bez niego układ będzie odwrócony); `media/referencje/postacie/VERA_P2_35_glowny.jpg`; **brak referencji małej Agi** (patrz decyzja D2); dołączyć zaakceptowany obraz Agi, jeśli powstanie |
| Plik wyniku | `E01_SC07_UJ8-24_start.png` oraz `E01_SC07_UJ8-24_koniec.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, a different day: warm homely light from the ceiling lamp, daylight in the window; colour grade slightly warm-desaturated, a faded warm-neutral palette (warm yellow-beige, wooden furniture, slightly faded). No modern devices. THE KITCHEN (small, lived-in apartment kitchen; layout fixed for the whole scene): at the LEFT an electric stove with exactly ONE pot (its lid lies on the counter next to the stove) and a kettle, next to it a counter with drawers; further back on the left a refrigerator; on the back wall, from left to right: exactly ONE empty wooden child's high chair with a green seat standing against the wall, then an open doorway WITHOUT a door leading into a small hallway (the door at the far end of the hallway is CLOSED), then a dresser to the right of the doorway; on the right wall a window with a net curtain and a sink; a rug in the middle of the floor; at the RIGHT a round table with exactly THREE chairs (one on the doorway side, one at the back in front of the dresser, one at the front right). CAMERA KA: wide view of the whole kitchen as described, the stove fully in frame at the left, nobody close to the camera. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. SHOT (START FRAME): wide shot of the kitchen: Vera stands frame-LEFT at the stove stirring with exactly ONE wooden spoon in her RIGHT hand; the doorway in the back wall is EMPTY; Marek's back chair is pushed back toward the dresser and EMPTY; the THREE loose sheets lie on the table; the child's high chair against the back wall is EMPTY. Nobody else in the room. Mouth closed. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, child touching the stove, child climbing the high chair
```

Prompt — klatka końcowa (wklej jako osobną wiadomość po akceptacji startu; dołącz wynik `E01_SC07_UJ8-24_start.png` oraz te same pliki):
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, a different day: warm homely light from the ceiling lamp, daylight in the window; colour grade slightly warm-desaturated, a faded warm-neutral palette (warm yellow-beige, wooden furniture, slightly faded). No modern devices. THE KITCHEN (small, lived-in apartment kitchen; layout fixed for the whole scene): at the LEFT an electric stove with exactly ONE pot (its lid lies on the counter next to the stove) and a kettle, next to it a counter with drawers; further back on the left a refrigerator; on the back wall, from left to right: exactly ONE empty wooden child's high chair with a green seat standing against the wall, then an open doorway WITHOUT a door leading into a small hallway (the door at the far end of the hallway is CLOSED), then a dresser to the right of the doorway; on the right wall a window with a net curtain and a sink; a rug in the middle of the floor; at the RIGHT a round table with exactly THREE chairs (one on the doorway side, one at the back in front of the dresser, one at the front right). CAMERA KA: wide view of the whole kitchen as described, the stove fully in frame at the left, nobody close to the camera. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. SHOT (END FRAME, same camera, framing and light): the small girl Aga (described at the end of this prompt) now stands on Vera's frame-RIGHT side, half a step from the stove, looking up at her; Vera holds the wooden spoon in her RIGHT hand above the pot and looks down at Aga with a gentle smile. The child's high chair is still EMPTY and untouched; Marek's chair pushed back and empty; the sheets on the table. Mouths closed. Aga, a small girl of about 4 to 5 years old (a child's proportions): short dark-brown hair, large dark-brown eyes, straight dark eyebrows, a small straight nose, fair skin; a plain pastel sweater and simple trousers without any text or logos; no toys, no jewellery. RULES: EXACTLY TWO people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, child touching the stove, child climbing the high chair
```

#### Blok 24 — Scena 7, UJ8-25 — **WSTRZYMANE (mała Aga, decyzja D2)**

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s |
| Plan | zbliżona dwójka (KC szerzej) |
| Kamera / kąt | KC, statyczna |
| Kto w kadrze i co robi | Vera (lewa) z łyżką; Aga (prawa) patrzy w górę na mamę |
| Emocja | Aga: przejęcie, oczy szeroko; Vera: półuśmiech |
| Czy mówi w tym ujęciu | TAK — Aga, okno 1,50–4,76 s; klatka startowa: usta obu zamknięte; **aktualizacja ECHO-213, 2026-12-09: okno ust było jak wyżej → jest 1,51–5,15 s** (pomiar sygnału finalnego audio, karta A0.4; wcześniejsze okno zostaje jako ślad) |
| Ciągłość | łyżka w PRAWEJ ręce, uniesiona nad garnkiem |
| Dołącz (obrazy z repo) | wynik bloku B2 `E01_SC07_BAZA_kuchnia.png` (kuchnia w lustrze; bez niego układ będzie odwrócony); `media/referencje/postacie/VERA_P2_35_glowny.jpg`; **brak referencji małej Agi** (patrz decyzja D2); dołączyć zaakceptowany obraz Agi, jeśli powstanie |
| Plik wyniku | `E01_SC07_UJ8-25_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, a different day: warm homely light from the ceiling lamp, daylight in the window; colour grade slightly warm-desaturated, a faded warm-neutral palette (warm yellow-beige, wooden furniture, slightly faded). No modern devices. THE KITCHEN (small, lived-in apartment kitchen; layout fixed for the whole scene): at the LEFT an electric stove with exactly ONE pot (its lid lies on the counter next to the stove) and a kettle, next to it a counter with drawers; further back on the left a refrigerator; on the back wall, from left to right: exactly ONE empty wooden child's high chair with a green seat standing against the wall, then an open doorway WITHOUT a door leading into a small hallway (the door at the far end of the hallway is CLOSED), then a dresser to the right of the doorway; on the right wall a window with a net curtain and a sink; a rug in the middle of the floor; at the RIGHT a round table with exactly THREE chairs (one on the doorway side, one at the back in front of the dresser, one at the front right). CAMERA KC: from the table side looking toward the stove; in the background the refrigerator, a shelf and the kitchen wall. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. Aga, a small girl of about 4 to 5 years old (a child's proportions): short dark-brown hair, large dark-brown eyes, straight dark eyebrows, a small straight nose, fair skin; a plain pastel sweater and simple trousers without any text or logos; no toys, no jewellery. SHOT: close two-shot: Vera frame-LEFT at the stove, holding exactly ONE wooden spoon raised above the pot in her RIGHT hand, looking down at Aga with a half-smile; Aga frame-RIGHT, much shorter, standing next to her and looking up at her, catching her breath, eyes wide and eyebrows raised. Aga does not touch the stove or the pot; she does not hold her mother's clothes. Both mouths closed. RULES: EXACTLY TWO people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, apron, child touching the stove, no bow, no head bow, no nodding greeting
```

#### Blok 25 — Scena 7, UJ8-26

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | zbliżenie |
| Kamera / kąt | KC, statyczna |
| Kto w kadrze i co robi | Vera sama; Aga poza kadrem w dole z prawej |
| Emocja | ciepło, automatycznie, bez zastanowienia |
| Czy mówi w tym ujęciu | TAK — Vera, okno 1,30–3,56 s; klatka startowa: usta zamknięte; **aktualizacja ECHO-213, 2026-12-09: okno ust było jak wyżej → jest 1,31–3,54 s** (pomiar sygnału finalnego audio, karta A0.4; wcześniejsze okno zostaje jako ślad) |
| Ciągłość | łyżka w prawej ręce |
| Dołącz (obrazy z repo) | wynik bloku B2 `E01_SC07_BAZA_kuchnia.png` (kuchnia w lustrze; bez niego układ będzie odwrócony); `media/referencje/postacie/VERA_P2_35_glowny.jpg`; `media/referencje/postacie/VERA_P2_35_3_4_prawo.jpg` (uwaga: karta sc. 7 każe sprawdzić kierunek twarzy na tym obrazie — kierunek w kadrze określa prompt) |
| Plik wyniku | `E01_SC07_UJ8-26_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, a different day: warm homely light from the ceiling lamp, daylight in the window; colour grade slightly warm-desaturated, a faded warm-neutral palette (warm yellow-beige, wooden furniture, slightly faded). No modern devices. THE KITCHEN (small, lived-in apartment kitchen; layout fixed for the whole scene): at the LEFT an electric stove with exactly ONE pot (its lid lies on the counter next to the stove) and a kettle, next to it a counter with drawers; further back on the left a refrigerator; on the back wall, from left to right: exactly ONE empty wooden child's high chair with a green seat standing against the wall, then an open doorway WITHOUT a door leading into a small hallway (the door at the far end of the hallway is CLOSED), then a dresser to the right of the doorway; on the right wall a window with a net curtain and a sink; a rug in the middle of the floor; at the RIGHT a round table with exactly THREE chairs (one on the doorway side, one at the back in front of the dresser, one at the front right). CAMERA KC: from the table side looking toward the stove; in the background the refrigerator, a shelf and the kitchen wall. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. SHOT: close-up of Vera alone, looking frame-RIGHT and down (at Aga, who is off-frame below the right edge). Warm, amused face, mouth closed; refrigerator and wall softly out of focus behind her. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, second person
```

#### Blok 26 — Scena 7, UJ8-27 — TRYB KLATEK (start + koniec) — **WSTRZYMANE (mała Aga, decyzja D2)**

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | średni-ogólny |
| Kamera / kąt | KA, STATYCZNA — TRYB KLATEK |
| Kto w kadrze i co robi | start: Aga przy Verze, przejście puste; koniec: Marek w przejściu pochylony ku Adze |
| Emocja | radość dziecka; Marek uśmiechnięty |
| Czy mówi w tym ujęciu | TAK — Aga, okno 1,50–3,95 s; klatka startowa: usta zamknięte; **aktualizacja ECHO-213, 2026-12-09: okno ust było jak wyżej → jest 1,51–4,17 s** (pomiar sygnału finalnego audio, karta A0.4; wcześniejsze okno zostaje jako ślad) |
| Ciągłość | wydruk serii 3 dopiero od tego ujęcia; koniec: wydruk na brzegu stołu |
| Dołącz (obrazy z repo) | wynik bloku B2 `E01_SC07_BAZA_kuchnia.png` (kuchnia w lustrze; bez niego układ będzie odwrócony); `media/referencje/postacie/VERA_P2_35_glowny.jpg`; `media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg`; **brak referencji małej Agi** (patrz decyzja D2); dołączyć zaakceptowany obraz Agi, jeśli powstanie |
| Plik wyniku | `E01_SC07_UJ8-27_start.png` oraz `E01_SC07_UJ8-27_koniec.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, a different day: warm homely light from the ceiling lamp, daylight in the window; colour grade slightly warm-desaturated, a faded warm-neutral palette (warm yellow-beige, wooden furniture, slightly faded). No modern devices. THE KITCHEN (small, lived-in apartment kitchen; layout fixed for the whole scene): at the LEFT an electric stove with exactly ONE pot (its lid lies on the counter next to the stove) and a kettle, next to it a counter with drawers; further back on the left a refrigerator; on the back wall, from left to right: exactly ONE empty wooden child's high chair with a green seat standing against the wall, then an open doorway WITHOUT a door leading into a small hallway (the door at the far end of the hallway is CLOSED), then a dresser to the right of the doorway; on the right wall a window with a net curtain and a sink; a rug in the middle of the floor; at the RIGHT a round table with exactly THREE chairs (one on the doorway side, one at the back in front of the dresser, one at the front right). CAMERA KA: wide view of the whole kitchen as described, the stove fully in frame at the left, nobody close to the camera. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. Aga, a small girl of about 4 to 5 years old (a child's proportions): short dark-brown hair, large dark-brown eyes, straight dark eyebrows, a small straight nose, fair skin; a plain pastel sweater and simple trousers without any text or logos; no toys, no jewellery. SHOT (START FRAME): medium-wide shot of the middle of the kitchen and the doorway: Vera frame-LEFT at the stove with the wooden spoon in her RIGHT hand; Aga stands next to her on her frame-RIGHT side; the doorway is EMPTY; Marek's chair pushed back and empty, the three sheets on the table. Mouths closed. RULES: EXACTLY TWO people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, person passing through the table, readable printout, no bow, no head bow, no nodding greeting
```

Prompt — klatka końcowa (wklej jako osobną wiadomość po akceptacji startu; dołącz wynik `E01_SC07_UJ8-27_start.png` oraz te same pliki):
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, a different day: warm homely light from the ceiling lamp, daylight in the window; colour grade slightly warm-desaturated, a faded warm-neutral palette (warm yellow-beige, wooden furniture, slightly faded). No modern devices. THE KITCHEN (small, lived-in apartment kitchen; layout fixed for the whole scene): at the LEFT an electric stove with exactly ONE pot (its lid lies on the counter next to the stove) and a kettle, next to it a counter with drawers; further back on the left a refrigerator; on the back wall, from left to right: exactly ONE empty wooden child's high chair with a green seat standing against the wall, then an open doorway WITHOUT a door leading into a small hallway (the door at the far end of the hallway is CLOSED), then a dresser to the right of the doorway; on the right wall a window with a net curtain and a sink; a rug in the middle of the floor; at the RIGHT a round table with exactly THREE chairs (one on the doorway side, one at the back in front of the dresser, one at the front right). CAMERA KA: wide view of the whole kitchen as described, the stove fully in frame at the left, nobody close to the camera. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. Aga, a small girl of about 4 to 5 years old (a child's proportions): short dark-brown hair, large dark-brown eyes, straight dark eyebrows, a small straight nose, fair skin; a plain pastel sweater and simple trousers without any text or logos; no toys, no jewellery. SHOT (END FRAME, same camera, framing and light): Marek stands one step inside the doorway, bending toward Aga, smiling; Aga stands in front of him, her face in profile turned up to him; exactly ONE thick printout lies on the edge of the table near the doorway; Vera in the background frame-LEFT at the stove with the spoon, watching. EXACTLY THREE people. Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short dark-brown slightly tousled hair; a grey-olive collared shirt with a chest pocket, sleeves rolled to the elbows; black trousers; dark-grey shoes; no tie, no glasses, no jewellery. RULES: EXACTLY THREE people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, person passing through the table, readable printout, no bow, no head bow, no nodding greeting
```

#### Blok 27 — Scena 7, UJ8-28 — **WSTRZYMANE (mała Aga, decyzja D2)**

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s |
| Plan | zbliżona dwójka Marek–Aga |
| Kamera / kąt | KB (od okna), statyczna |
| Kto w kadrze i co robi | Marek i Aga; Vera poza kadrem |
| Emocja | Marek ciepło; Aga szczęśliwa |
| Czy mówi w tym ujęciu | TAK — Marek, okno 2,30–4,13 s (podnosi Agę wcześniej, 0,3–1,8 s); klatka startowa: usta zamknięte; **aktualizacja ECHO-213, 2026-12-09: okno ust było jak wyżej → jest 2,31–4,15 s** (pomiar sygnału finalnego audio, karta A0.4; wcześniejsze okno zostaje jako ślad) |
| Ciągłość | = koniec UJ8-27 (Marek pochylony, Aga przed nim); wydruk na stole |
| Dołącz (obrazy z repo) | wynik bloku B2 `E01_SC07_BAZA_kuchnia.png` (kuchnia w lustrze; bez niego układ będzie odwrócony); `media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg`; **brak referencji małej Agi** (patrz decyzja D2); dołączyć zaakceptowany obraz Agi, jeśli powstanie |
| Plik wyniku | `E01_SC07_UJ8-28_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, a different day: warm homely light from the ceiling lamp, daylight in the window; colour grade slightly warm-desaturated, a faded warm-neutral palette (warm yellow-beige, wooden furniture, slightly faded). No modern devices. THE KITCHEN (small, lived-in apartment kitchen; layout fixed for the whole scene): at the LEFT an electric stove with exactly ONE pot (its lid lies on the counter next to the stove) and a kettle, next to it a counter with drawers; further back on the left a refrigerator; on the back wall, from left to right: exactly ONE empty wooden child's high chair with a green seat standing against the wall, then an open doorway WITHOUT a door leading into a small hallway (the door at the far end of the hallway is CLOSED), then a dresser to the right of the doorway; on the right wall a window with a net curtain and a sink; a rug in the middle of the floor; at the RIGHT a round table with exactly THREE chairs (one on the doorway side, one at the back in front of the dresser, one at the front right). CAMERA KB: from the window and sink side, turned about 45 degrees to the right of the main view, looking at the table and the doorway; the dresser and the doorway are in the background. CHARACTERS: Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short dark-brown slightly tousled hair; a grey-olive collared shirt with a chest pocket, sleeves rolled to the elbows; black trousers; dark-grey shoes; no tie, no glasses, no jewellery. Aga, a small girl of about 4 to 5 years old (a child's proportions): short dark-brown hair, large dark-brown eyes, straight dark eyebrows, a small straight nose, fair skin; a plain pastel sweater and simple trousers without any text or logos; no toys, no jewellery. SHOT: close two-shot from the window side: Marek bending toward Aga, who stands in front of him looking up at him; his hands about to take her under the arms; behind them the open doorway without a door and the refrigerator. Warm faces, mouths closed. RULES: EXACTLY TWO people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, child floating in the air
```

#### Blok 28 — Scena 7, UJ8-29 — **WSTRZYMANE (mała Aga, decyzja D2)**

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | ogólny (kluczowy kadr sceny) |
| Kamera / kąt | KA, statyczna |
| Kto w kadrze i co robi | Vera (lewa) z łyżką; Marek z Agą na rękach w głębi |
| Emocja | Aga śmieje się; Marek uśmiechnięty; Vera spokojny półuśmiech |
| Czy mówi w tym ujęciu | nie (śmiech Agi to osobny dźwięk) |
| Ciągłość | Aga na LEWYM przedramieniu Marka; wydruk na stole; krzesełko puste |
| Dołącz (obrazy z repo) | wynik bloku B2 `E01_SC07_BAZA_kuchnia.png` (kuchnia w lustrze; bez niego układ będzie odwrócony); `media/referencje/postacie/VERA_P2_35_glowny.jpg`; `media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg`; **brak referencji małej Agi** (patrz decyzja D2); dołączyć zaakceptowany obraz Agi, jeśli powstanie |
| Plik wyniku | `E01_SC07_UJ8-29_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, a different day: warm homely light from the ceiling lamp, daylight in the window; colour grade slightly warm-desaturated, a faded warm-neutral palette (warm yellow-beige, wooden furniture, slightly faded). No modern devices. THE KITCHEN (small, lived-in apartment kitchen; layout fixed for the whole scene): at the LEFT an electric stove with exactly ONE pot (its lid lies on the counter next to the stove) and a kettle, next to it a counter with drawers; further back on the left a refrigerator; on the back wall, from left to right: exactly ONE empty wooden child's high chair with a green seat standing against the wall, then an open doorway WITHOUT a door leading into a small hallway (the door at the far end of the hallway is CLOSED), then a dresser to the right of the doorway; on the right wall a window with a net curtain and a sink; a rug in the middle of the floor; at the RIGHT a round table with exactly THREE chairs (one on the doorway side, one at the back in front of the dresser, one at the front right). CAMERA KA: wide view of the whole kitchen as described, the stove fully in frame at the left, nobody close to the camera. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short dark-brown slightly tousled hair; a grey-olive collared shirt with a chest pocket, sleeves rolled to the elbows; black trousers; dark-grey shoes; no tie, no glasses, no jewellery. Aga, a small girl of about 4 to 5 years old (a child's proportions): short dark-brown hair, large dark-brown eyes, straight dark eyebrows, a small straight nose, fair skin; a plain pastel sweater and simple trousers without any text or logos; no toys, no jewellery. SHOT: wide shot of the kitchen: Vera frame-LEFT at the stove holding exactly ONE wooden spoon in her RIGHT hand, looking at them with a calm half-smile; in the back, between the table and the EMPTY child's high chair, in front of the doorway, Marek holds Aga in his arms: she sits on his LEFT forearm, his right hand on her back, her arms around his neck. Aga laughs happily with squinted eyes (her laughing mouth is the only open mouth allowed); Marek smiles with his mouth closed; Vera's mouth closed. One thick printout lies on the table. RULES: EXACTLY THREE people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, duplicated child, child floating
```

#### Blok 29 — Scena 7, UJ8-30

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | średni (szerszy niż UJ8-26) |
| Kamera / kąt | KC, statyczna |
| Kto w kadrze i co robi | Vera sama; Marek i Aga poza kadrem z prawej |
| Emocja | miękkie oczy, półuśmiech gasnący do spokoju |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | łyżka w prawej ręce opuszczona przy biodrze; ostatni kadr sceny 7 |
| Dołącz (obrazy z repo) | wynik bloku B2 `E01_SC07_BAZA_kuchnia.png` (kuchnia w lustrze; bez niego układ będzie odwrócony); `media/referencje/postacie/VERA_P2_35_glowny.jpg`; `media/referencje/postacie/VERA_P2_35_3_4_prawo.jpg` (uwaga: karta sc. 7 każe sprawdzić kierunek twarzy na tym obrazie — kierunek w kadrze określa prompt) |
| Plik wyniku | `E01_SC07_UJ8-30_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: Warsaw, about 29 years ago, a different day: warm homely light from the ceiling lamp, daylight in the window; colour grade slightly warm-desaturated, a faded warm-neutral palette (warm yellow-beige, wooden furniture, slightly faded). No modern devices. THE KITCHEN (small, lived-in apartment kitchen; layout fixed for the whole scene): at the LEFT an electric stove with exactly ONE pot (its lid lies on the counter next to the stove) and a kettle, next to it a counter with drawers; further back on the left a refrigerator; on the back wall, from left to right: exactly ONE empty wooden child's high chair with a green seat standing against the wall, then an open doorway WITHOUT a door leading into a small hallway (the door at the far end of the hallway is CLOSED), then a dresser to the right of the doorway; on the right wall a window with a net curtain and a sink; a rug in the middle of the floor; at the RIGHT a round table with exactly THREE chairs (one on the doorway side, one at the back in front of the dresser, one at the front right). CAMERA KC: from the table side looking toward the stove; in the background the refrigerator, a shelf and the kitchen wall. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, no make-up; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, no jewellery. SHOT: medium shot of Vera alone at the stove, the wooden spoon in her RIGHT hand lowered at her hip, looking frame-RIGHT (at Marek and Aga off-frame); soft eyes, a quiet half-smile, mouth closed. RULES: EXACTLY ONE person in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, second person
```

### Scena 8 — sala PSE (UJ9-01…17)

#### Blok 30 — Scena 8, UJ9-01 — **ZALEŻNE OD D6 (telefon ścienny)**

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | ogólny sali |
| Kamera / kąt | od szklanych drzwi na ścianę czołową, wysokość stojącego człowieka; statyczna (w wideo dozwolony minimalny najazd) |
| Kto w kadrze i co robi | Marta przy biurku (prawa, z tyłu w 3/4); Tomek na wolnym pasie przed telebimem (lewa); pełna sala |
| Emocja | zwykłe popołudnie |
| Czy mówi w tym ujęciu | nie (rozmowa tylko gestem, usta zamknięte) |
| Ciągłość | długopis w PRAWEJ ręce Marty; telebim zielony; szafa zamknięta; szklane drzwi zamknięte |
| Dołącz (obrazy z repo) | wynik bloku B3 `E01_SC08_BAZA_telefon_scienny.png` albo `media/referencje/miejsca/M02_PSE_SALA_PL_popoludnie_v6.jpg` (pełna sala; plansza czeka na akceptację — decyzja D7); `media/referencje/postacie/MARTA_38_tyl.jpg`; `media/referencje/postacie/TOMEK_35_sylwetka.jpg`; `media/referencje/postacie/TOMEK_35_glowny.jpg` |
| Plik wyniku | `E01_SC08_UJ9-01_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. THE ROOM (power-grid dispatch control room, fixed geography): on the FRONT WALL exactly ONE large wall screen showing a calm GREEN map of Poland with thin white grid lines (no red, no orange); to the left of the screen, at the same wall, a grey metal TWO-DOOR cabinet with two vertical handles in the middle (closed) and a potted plant; to the right of the screen a black speaker panel, then exactly ONE light-grey wall telephone about 1.4 m above the floor with its handset on a coiled cord hanging on the hook on the RIGHT side of the phone, a row of line buttons with no readable digits; the right side wall is a row of large windows with afternoon sun. Rows of desks face the screen, each with two monitors, a keyboard and a black desk phone; black swivel chairs. A free strip of floor runs between the front wall and the first row of desks, and a free aisle runs along the windows at the ends of the rows. The glass doors of the room are CLOSED. Every desk visible in the frame is occupied by a seated, working operator (no one standing in the background); the ONLY empty places are the desk right next to Marta's desk. None of the background people looks like Marta (low bun, graphite zip jacket), Tomek (light-blue shirt) or the duty officer (high ponytail, cream blouse); background people are slightly out of focus. CHARACTERS: Marta, a woman of 38 (the same woman as in the attached Marta images, same face): focused intelligent face, alert brown eyes; dark-brown hair pinned up in a LOW loose bun with a few loose strands framing the face; a dark-graphite loose zip-up jacket with a stand-up collar over a dark T-shirt; dark straight trousers; dark shoes. Her private phone is hidden in her jacket pocket (not visible). Tomek, a man of 35 (the same man as in the attached Tomek images, same face): slightly tired everyday face, soft jaw, warm hazel eyes; short, slightly tousled brown hair; a light-blue collared shirt with the sleeves rolled to the elbows and the top button open; navy trousers; brown shoes; empty hands. SHOT: wide shot of the whole dispatch room from the closed glass doors toward the front wall, at standing eye height. Marta sits at her desk in the second row in the RIGHT half of the frame, seen from behind in three-quarter view, facing her monitors, a black pen in her RIGHT hand above the desk. Tomek stands on the free strip of floor in front of the wall screen in the LEFT half of the frame, side-on to the screen, facing frame-RIGHT toward Marta, hands at his sides. The cabinet left of the screen is closed. The glass doors (right foreground) are closed. RULES: EXACTLY TWO people in the foreground, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, two wall screens, mirrored room, map of Japan, red or orange map, standing extras, open glass door
```

#### Blok 31 — Scena 8, UJ9-02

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
| Plik wyniku | `E01_SC08_UJ9-02_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. THE ROOM (power-grid dispatch control room, fixed geography): on the FRONT WALL exactly ONE large wall screen showing a calm GREEN map of Poland with thin white grid lines (no red, no orange); to the left of the screen, at the same wall, a grey metal TWO-DOOR cabinet with two vertical handles in the middle (closed) and a potted plant; to the right of the screen a black speaker panel, then exactly ONE light-grey wall telephone about 1.4 m above the floor with its handset on a coiled cord hanging on the hook on the RIGHT side of the phone, a row of line buttons with no readable digits; the right side wall is a row of large windows with afternoon sun. Rows of desks face the screen, each with two monitors, a keyboard and a black desk phone; black swivel chairs. A free strip of floor runs between the front wall and the first row of desks, and a free aisle runs along the windows at the ends of the rows. The glass doors of the room are CLOSED. CHARACTERS: The duty officer, a woman of about 30 (the same woman as in the attached duty-officer images, same face): pleasant, attentive face, small nose, dark eyes, soft eyebrows; long dark-brown hair in a HIGH ponytail with a few strands at the face; a cream-white collared blouse; dark high-waisted trousers; black flats; no handset, no phone. SHOT: medium shot from the waist up of the duty officer alone, standing next to her empty swivel chair at her desk in the last row of the dispatch room (present day, late afternoon), three-quarter view, looking frame-LEFT toward the front of the room; hands at her sides. Behind her the back wall of the room with a long interior window, softly out of focus, with seated working operators blurred in the background; NO glass doors in the frame. Monitors show only soft abstract shapes. Mouth closed. RULES: EXACTLY ONE person in the foreground, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, glass door, handset, second woman with a bun, phone in hand
```

#### Blok 32 — Scena 8, UJ9-03 — TRYB KLATEK (start + koniec)

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s |
| Plan | średni szeroki z przodu-lewej |
| Kamera / kąt | statyczna — TRYB KLATEK |
| Kto w kadrze i co robi | Marta przy biurku; za chwilę odwraca głowę, odkłada długopis, wstaje i idzie w prawo |
| Emocja | zawodowy spokój |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | start: krzesło wsunięte, długopis w prawej ręce; koniec: krzesło odsunięte 0,5 m, długopis na blacie z prawej od klawiatury |
| Dołącz (obrazy z repo) | `media/scena5/klatki/S6-stanowisko_ref_v6.jpg` (stanowisko Marty, kanon sceny 6); `media/scena5/klatki/UJ7-02_start_v6.jpg` (ujęcie ze sceny 6, z którego karta wyprowadza ten kadr); `media/referencje/postacie/MARTA_38_glowny.jpg`; `media/referencje/postacie/MARTA_38_3_4_prawo.jpg` |
| Plik wyniku | `E01_SC08_UJ9-03_start.png` oraz `E01_SC08_UJ9-03_koniec.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. THE ROOM (power-grid dispatch control room, fixed geography): on the FRONT WALL exactly ONE large wall screen showing a calm GREEN map of Poland with thin white grid lines (no red, no orange); to the left of the screen, at the same wall, a grey metal TWO-DOOR cabinet with two vertical handles in the middle (closed) and a potted plant; to the right of the screen a black speaker panel, then exactly ONE light-grey wall telephone about 1.4 m above the floor with its handset on a coiled cord hanging on the hook on the RIGHT side of the phone, a row of line buttons with no readable digits; the right side wall is a row of large windows with afternoon sun. Rows of desks face the screen, each with two monitors, a keyboard and a black desk phone; black swivel chairs. A free strip of floor runs between the front wall and the first row of desks, and a free aisle runs along the windows at the ends of the rows. The glass doors of the room are CLOSED. Every desk visible in the frame is occupied by a seated, working operator (no one standing in the background); the ONLY empty places are the desk right next to Marta's desk, and Marta's own chair when she is not sitting on it. None of the background people looks like Marta (low bun, graphite zip jacket), Tomek (light-blue shirt) or the duty officer (high ponytail, cream blouse); background people are slightly out of focus. MARTA'S DESK (second row, right half of the room, facing the screen): exactly two monitors showing only soft abstract blurred shapes, one keyboard with blank keys, one mouse on the right, exactly ONE black desk telephone next to the RIGHT monitor, one black over-ear headset with a microphone lying on the desk, one black work smartphone lying on the desk; her black swivel chair. CHARACTERS: Marta, a woman of 38 (the same woman as in the attached Marta images, same face): focused intelligent face, alert brown eyes; dark-brown hair pinned up in a LOW loose bun with a few loose strands framing the face; a dark-graphite loose zip-up jacket with a stand-up collar over a dark T-shirt; dark straight trousers; dark shoes. Her private phone is hidden in her jacket pocket (not visible). SHOT (START FRAME): medium-wide shot from the front-left of Marta's desk: Marta in the RIGHT half of the frame, seated on her swivel chair pulled in to the desk, facing her monitors (three-quarter view toward the camera), the black pen in her RIGHT hand; at the right of the frame a piece of the free aisle along the windows. Focused, neutral face, mouth closed. RULES: EXACTLY ONE person in the foreground, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, two desk phones, chair fallen over, person passing through a chair
```

Prompt — klatka końcowa (wklej jako osobną wiadomość po akceptacji startu; dołącz wynik `E01_SC08_UJ9-03_start.png` oraz te same pliki):
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. THE ROOM (power-grid dispatch control room, fixed geography): on the FRONT WALL exactly ONE large wall screen showing a calm GREEN map of Poland with thin white grid lines (no red, no orange); to the left of the screen, at the same wall, a grey metal TWO-DOOR cabinet with two vertical handles in the middle (closed) and a potted plant; to the right of the screen a black speaker panel, then exactly ONE light-grey wall telephone about 1.4 m above the floor with its handset on a coiled cord hanging on the hook on the RIGHT side of the phone, a row of line buttons with no readable digits; the right side wall is a row of large windows with afternoon sun. Rows of desks face the screen, each with two monitors, a keyboard and a black desk phone; black swivel chairs. A free strip of floor runs between the front wall and the first row of desks, and a free aisle runs along the windows at the ends of the rows. The glass doors of the room are CLOSED. Every desk visible in the frame is occupied by a seated, working operator (no one standing in the background); the ONLY empty places are the desk right next to Marta's desk, and Marta's own chair when she is not sitting on it. None of the background people looks like Marta (low bun, graphite zip jacket), Tomek (light-blue shirt) or the duty officer (high ponytail, cream blouse); background people are slightly out of focus. MARTA'S DESK (second row, right half of the room, facing the screen): exactly two monitors showing only soft abstract blurred shapes, one keyboard with blank keys, one mouse on the right, exactly ONE black desk telephone next to the RIGHT monitor, one black over-ear headset with a microphone lying on the desk, one black work smartphone lying on the desk; her black swivel chair. CHARACTERS: Marta, a woman of 38 (the same woman as in the attached Marta images, same face): focused intelligent face, alert brown eyes; dark-brown hair pinned up in a LOW loose bun with a few loose strands framing the face; a dark-graphite loose zip-up jacket with a stand-up collar over a dark T-shirt; dark straight trousers; dark shoes. Her private phone is hidden in her jacket pocket (not visible). SHOT (END FRAME, same camera, framing and light): Marta's swivel chair is pushed back about 0.5 m from the desk and EMPTY; the black pen lies on the desk to the right of the keyboard; Marta is at the RIGHT edge of the frame in the free aisle by the windows, walking away to the right, seen in three-quarter view from behind. Everything on the desk unchanged. RULES: EXACTLY ONE person in the foreground, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, two desk phones, chair fallen over, person passing through a chair
```

#### Blok 33 — Scena 8, UJ9-04 — **ZALEŻNE OD D6 (telefon ścienny)**

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | średni (od pasa) |
| Kamera / kąt | przy ścianie czołowej z lewej strony telefonu, wzdłuż ściany ku oknom; statyczna |
| Kto w kadrze i co robi | Marta sama przed telefonem ściennym |
| Emocja | zawodowo, równo |
| Czy mówi w tym ujęciu | TAK — Marta, okno 1,50–2,73 s; klatka startowa: usta zamknięte; **aktualizacja ECHO-213, 2026-12-09: okno ust było jak wyżej → jest 1,49–2,72 s** (pomiar sygnału finalnego audio, karta A0.4; wcześniejsze okno zostaje jako ślad) |
| Ciągłość | słuchawka NA WIDEŁKACH z prawej strony aparatu; ręce wzdłuż ciała |
| Dołącz (obrazy z repo) | wynik bloku B4 `E01_SC08_BAZA_sciana_z_telefonem.png`; `media/referencje/postacie/MARTA_38_glowny.jpg`; `media/referencje/postacie/MARTA_38_3_4_lewo.jpg` |
| Plik wyniku | `E01_SC08_UJ9-04_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. THE ROOM (power-grid dispatch control room, fixed geography): on the FRONT WALL exactly ONE large wall screen showing a calm GREEN map of Poland with thin white grid lines (no red, no orange); to the left of the screen, at the same wall, a grey metal TWO-DOOR cabinet with two vertical handles in the middle (closed) and a potted plant; to the right of the screen a black speaker panel, then exactly ONE light-grey wall telephone about 1.4 m above the floor with its handset on a coiled cord hanging on the hook on the RIGHT side of the phone, a row of line buttons with no readable digits; the right side wall is a row of large windows with afternoon sun. Rows of desks face the screen, each with two monitors, a keyboard and a black desk phone; black swivel chairs. A free strip of floor runs between the front wall and the first row of desks, and a free aisle runs along the windows at the ends of the rows. The glass doors of the room are CLOSED. CHARACTERS: Marta, a woman of 38 (the same woman as in the attached Marta images, same face): focused intelligent face, alert brown eyes; dark-brown hair pinned up in a LOW loose bun with a few loose strands framing the face; a dark-graphite loose zip-up jacket with a stand-up collar over a dark T-shirt; dark straight trousers; dark shoes. Her private phone is hidden in her jacket pocket (not visible). SHOT: medium shot from the waist up of Marta alone, standing about 0.5 m from the front wall, facing the light-grey wall telephone; the camera stands at the front wall to the LEFT of the phone and looks along the wall toward the windows: the wall with the phone is at the LEFT edge of the frame, Marta in the RIGHT half of the frame, her face in three-quarter view turned frame-LEFT toward the phone. The handset hangs on the hook on the RIGHT side of the phone. Her hands hang at her sides. Behind her on the right the large windows with afternoon sun, softly out of focus. Professional, even face, mouth closed. RULES: EXACTLY ONE person in the foreground, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, handset in hand, two telephones, readable buttons, no bow, no head bow, no nodding greeting
```

#### Blok 34 — Scena 8, UJ9-05 — **ZALEŻNE OD D6 (telefon ścienny)**

| Pole | Wartość |
|---|---|
| Czas klipu | 9 s |
| Plan | zbliżenie (od ramion) |
| Kamera / kąt | z tej samej strony co UJ9-04, bliżej i bardziej z przodu; zablokowana |
| Kto w kadrze i co robi | Marta sama, słucha |
| Emocja | twarz się nie zmienia, ale coś w niej zatrzymuje się na sekundę |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | słuchawka przy PRAWYM uchu w PRAWEJ ręce |
| Dołącz (obrazy z repo) | wynik bloku B4 `E01_SC08_BAZA_sciana_z_telefonem.png`; `media/referencje/postacie/MARTA_38_glowny.jpg`; `media/referencje/postacie/MARTA_38_3_4_lewo.jpg` |
| Plik wyniku | `E01_SC08_UJ9-05_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. THE ROOM (power-grid dispatch control room, fixed geography): on the FRONT WALL exactly ONE large wall screen showing a calm GREEN map of Poland with thin white grid lines (no red, no orange); to the left of the screen, at the same wall, a grey metal TWO-DOOR cabinet with two vertical handles in the middle (closed) and a potted plant; to the right of the screen a black speaker panel, then exactly ONE light-grey wall telephone about 1.4 m above the floor with its handset on a coiled cord hanging on the hook on the RIGHT side of the phone, a row of line buttons with no readable digits; the right side wall is a row of large windows with afternoon sun. Rows of desks face the screen, each with two monitors, a keyboard and a black desk phone; black swivel chairs. A free strip of floor runs between the front wall and the first row of desks, and a free aisle runs along the windows at the ends of the rows. The glass doors of the room are CLOSED. CHARACTERS: Marta, a woman of 38 (the same woman as in the attached Marta images, same face): focused intelligent face, alert brown eyes; dark-brown hair pinned up in a LOW loose bun with a few loose strands framing the face; a dark-graphite loose zip-up jacket with a stand-up collar over a dark T-shirt; dark straight trousers; dark shoes. Her private phone is hidden in her jacket pocket (not visible). SHOT: close-up from the shoulders up of Marta alone, three-quarter view turned frame-LEFT, level camera; the wall and the window behind her are completely out of focus. She holds the handset of the wall telephone in her RIGHT hand at her RIGHT ear (the ear farther from the camera): only her fingers and the edge of the handset are visible behind her cheek, the coiled cord hangs down; her mouth and the cheek nearer the camera are fully visible. She listens, still, professional face, mouth closed. No tears. RULES: EXACTLY ONE person in the foreground, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, handset at the left ear, hand covering the mouth, tears
```

#### Blok 35 — Scena 8, UJ9-06 — **ZALEŻNE OD D6 (telefon ścienny)**

| Pole | Wartość |
|---|---|
| Czas klipu | 11 s |
| Plan | duże zbliżenie, lekko z dołu, prawie en face |
| Kamera / kąt | statyczna |
| Kto w kadrze i co robi | Marta sama, słucha |
| Emocja | wstrzymany oddech, wzrok utkwiony |
| Czy mówi w tym ujęciu | TAK — Marta, „Kiedy?”, okno 1,50–1,89 s; klatka startowa: usta zamknięte; **aktualizacja ECHO-213, 2026-12-09: okno ust było jak wyżej → jest 1,51–1,94 s** (pomiar sygnału finalnego audio, karta A0.4; wcześniejsze okno zostaje jako ślad) |
| Ciągłość | słuchawka przy prawym uchu |
| Dołącz (obrazy z repo) | wynik bloku B4 `E01_SC08_BAZA_sciana_z_telefonem.png`; `media/referencje/postacie/MARTA_38_glowny.jpg` |
| Plik wyniku | `E01_SC08_UJ9-06_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. THE ROOM (power-grid dispatch control room, fixed geography): on the FRONT WALL exactly ONE large wall screen showing a calm GREEN map of Poland with thin white grid lines (no red, no orange); to the left of the screen, at the same wall, a grey metal TWO-DOOR cabinet with two vertical handles in the middle (closed) and a potted plant; to the right of the screen a black speaker panel, then exactly ONE light-grey wall telephone about 1.4 m above the floor with its handset on a coiled cord hanging on the hook on the RIGHT side of the phone, a row of line buttons with no readable digits; the right side wall is a row of large windows with afternoon sun. Rows of desks face the screen, each with two monitors, a keyboard and a black desk phone; black swivel chairs. A free strip of floor runs between the front wall and the first row of desks, and a free aisle runs along the windows at the ends of the rows. The glass doors of the room are CLOSED. CHARACTERS: Marta, a woman of 38 (the same woman as in the attached Marta images, same face): focused intelligent face, alert brown eyes; dark-brown hair pinned up in a LOW loose bun with a few loose strands framing the face; a dark-graphite loose zip-up jacket with a stand-up collar over a dark T-shirt; dark straight trousers; dark shoes. Her private phone is hidden in her jacket pocket (not visible). SHOT: big close-up of Marta's face (from the chin to the forehead with a little margin), from a slightly lower angle, almost frontal (slightly from the left), her face in the RIGHT half of the frame; background completely out of focus. The handset of the wall telephone is at her RIGHT ear, held in her RIGHT hand, only the edge visible behind her cheek; mouth fully visible and closed. Listening, eyes fixed, professional face. RULES: EXACTLY ONE person in the foreground, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, handset covering the mouth, tears
```

#### Blok 36 — Scena 8, UJ9-07 — **ZALEŻNE OD D6 (telefon ścienny)**

| Pole | Wartość |
|---|---|
| Czas klipu | 6 s |
| Plan | plan zbliżony (od piersi) z boku |
| Kamera / kąt | bliżej ściany, bardziej z profilu niż UJ9-04; statyczna |
| Kto w kadrze i co robi | Marta sama przy telefonie |
| Emocja | spokojnie, zawodowo |
| Czy mówi w tym ujęciu | TAK — Marta, okno 1,50–3,45 s; klatka startowa: usta zamknięte; **aktualizacja ECHO-213, 2026-12-09: okno ust było jak wyżej → jest 1,51–3,48 s** (pomiar sygnału finalnego audio, karta A0.4; wcześniejsze okno zostaje jako ślad) |
| Ciągłość | słuchawka przy prawym uchu, widełki aparatu PUSTE |
| Dołącz (obrazy z repo) | wynik bloku B4 `E01_SC08_BAZA_sciana_z_telefonem.png`; `media/referencje/postacie/MARTA_38_glowny.jpg`; `media/referencje/postacie/MARTA_38_3_4_lewo.jpg` |
| Plik wyniku | `E01_SC08_UJ9-07_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. THE ROOM (power-grid dispatch control room, fixed geography): on the FRONT WALL exactly ONE large wall screen showing a calm GREEN map of Poland with thin white grid lines (no red, no orange); to the left of the screen, at the same wall, a grey metal TWO-DOOR cabinet with two vertical handles in the middle (closed) and a potted plant; to the right of the screen a black speaker panel, then exactly ONE light-grey wall telephone about 1.4 m above the floor with its handset on a coiled cord hanging on the hook on the RIGHT side of the phone, a row of line buttons with no readable digits; the right side wall is a row of large windows with afternoon sun. Rows of desks face the screen, each with two monitors, a keyboard and a black desk phone; black swivel chairs. A free strip of floor runs between the front wall and the first row of desks, and a free aisle runs along the windows at the ends of the rows. The glass doors of the room are CLOSED. CHARACTERS: Marta, a woman of 38 (the same woman as in the attached Marta images, same face): focused intelligent face, alert brown eyes; dark-brown hair pinned up in a LOW loose bun with a few loose strands framing the face; a dark-graphite loose zip-up jacket with a stand-up collar over a dark T-shirt; dark straight trousers; dark shoes. Her private phone is hidden in her jacket pocket (not visible). SHOT: chest-up shot from the side, the camera close to the front wall: the light-grey wall telephone is at the LEFT edge of the frame with its hook EMPTY; Marta in the RIGHT half of the frame, three-quarter view turned frame-LEFT, holding the handset at her RIGHT ear with her RIGHT hand, the coiled cord hanging between the handset and the phone. Mouth visible and closed, calm professional face. RULES: EXACTLY ONE person in the foreground, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, handset on the hook, two handsets, no bow, no head bow
```

#### Blok 37 — Scena 8, UJ9-08 — TRYB KLATEK (start + koniec) — **ZALEŻNE OD D6 (telefon ścienny)**

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | średni szeroki, dwójka z boku |
| Kamera / kąt | w sali od strony pierwszego rzędu, na ścianę czołową; STATYCZNA — TRYB KLATEK |
| Kto w kadrze i co robi | Marta stoi przy telefonie (prawa); Tomek przy lewej krawędzi przed telebimem |
| Emocja | Marta: płytki oddech; Tomek: coś wyczuwa |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | słuchawka na widełkach; Tomek startuje tam, gdzie był w UJ9-01 |
| Dołącz (obrazy z repo) | wynik bloku B3 `E01_SC08_BAZA_telefon_scienny.png`; `media/referencje/postacie/MARTA_38_glowny.jpg`; `media/referencje/postacie/TOMEK_35_glowny.jpg`; `media/referencje/postacie/TOMEK_35_sylwetka.jpg` |
| Plik wyniku | `E01_SC08_UJ9-08_start.png` oraz `E01_SC08_UJ9-08_koniec.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. THE ROOM (power-grid dispatch control room, fixed geography): on the FRONT WALL exactly ONE large wall screen showing a calm GREEN map of Poland with thin white grid lines (no red, no orange); to the left of the screen, at the same wall, a grey metal TWO-DOOR cabinet with two vertical handles in the middle (closed) and a potted plant; to the right of the screen a black speaker panel, then exactly ONE light-grey wall telephone about 1.4 m above the floor with its handset on a coiled cord hanging on the hook on the RIGHT side of the phone, a row of line buttons with no readable digits; the right side wall is a row of large windows with afternoon sun. Rows of desks face the screen, each with two monitors, a keyboard and a black desk phone; black swivel chairs. A free strip of floor runs between the front wall and the first row of desks, and a free aisle runs along the windows at the ends of the rows. The glass doors of the room are CLOSED. Every desk visible in the frame is occupied by a seated, working operator (no one standing in the background); the ONLY empty places are the desk right next to Marta's desk. None of the background people looks like Marta (low bun, graphite zip jacket), Tomek (light-blue shirt) or the duty officer (high ponytail, cream blouse); background people are slightly out of focus. CHARACTERS: Marta, a woman of 38 (the same woman as in the attached Marta images, same face): focused intelligent face, alert brown eyes; dark-brown hair pinned up in a LOW loose bun with a few loose strands framing the face; a dark-graphite loose zip-up jacket with a stand-up collar over a dark T-shirt; dark straight trousers; dark shoes. Her private phone is hidden in her jacket pocket (not visible). Tomek, a man of 35 (the same man as in the attached Tomek images, same face): slightly tired everyday face, soft jaw, warm hazel eyes; short, slightly tousled brown hair; a light-blue collared shirt with the sleeves rolled to the elbows and the top button open; navy trousers; brown shoes; empty hands. SHOT (START FRAME): medium-wide shot from inside the room near the first row of desks, looking at the front wall: at the LEFT the edge of the wall screen (green map), in the middle-right the black speaker panel and the wall telephone with Marta standing at it in the RIGHT half of the frame, facing the phone, the handset back on its hook; the windows at the RIGHT edge. Tomek stands on the free strip of floor at the LEFT edge of the frame in front of the screen, looking at her, eyebrows slightly drawn. Mouths closed. RULES: EXACTLY TWO people in the foreground, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, person walking through desks, two wall screens
```

Prompt — klatka końcowa (wklej jako osobną wiadomość po akceptacji startu; dołącz wynik `E01_SC08_UJ9-08_start.png` oraz te same pliki):
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. THE ROOM (power-grid dispatch control room, fixed geography): on the FRONT WALL exactly ONE large wall screen showing a calm GREEN map of Poland with thin white grid lines (no red, no orange); to the left of the screen, at the same wall, a grey metal TWO-DOOR cabinet with two vertical handles in the middle (closed) and a potted plant; to the right of the screen a black speaker panel, then exactly ONE light-grey wall telephone about 1.4 m above the floor with its handset on a coiled cord hanging on the hook on the RIGHT side of the phone, a row of line buttons with no readable digits; the right side wall is a row of large windows with afternoon sun. Rows of desks face the screen, each with two monitors, a keyboard and a black desk phone; black swivel chairs. A free strip of floor runs between the front wall and the first row of desks, and a free aisle runs along the windows at the ends of the rows. The glass doors of the room are CLOSED. Every desk visible in the frame is occupied by a seated, working operator (no one standing in the background); the ONLY empty places are the desk right next to Marta's desk. None of the background people looks like Marta (low bun, graphite zip jacket), Tomek (light-blue shirt) or the duty officer (high ponytail, cream blouse); background people are slightly out of focus. CHARACTERS: Marta, a woman of 38 (the same woman as in the attached Marta images, same face): focused intelligent face, alert brown eyes; dark-brown hair pinned up in a LOW loose bun with a few loose strands framing the face; a dark-graphite loose zip-up jacket with a stand-up collar over a dark T-shirt; dark straight trousers; dark shoes. Her private phone is hidden in her jacket pocket (not visible). Tomek, a man of 35 (the same man as in the attached Tomek images, same face): slightly tired everyday face, soft jaw, warm hazel eyes; short, slightly tousled brown hair; a light-blue collared shirt with the sleeves rolled to the elbows and the top button open; navy trousers; brown shoes; empty hands. SHOT (END FRAME, same camera, framing and light): Tomek now stands about 1 m frame-LEFT of Marta on the free strip along the front wall; they face each other (Tomek facing frame-RIGHT, Marta turned frame-LEFT toward him). The handset is on its hook. Mouths closed. RULES: EXACTLY TWO people in the foreground, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, person walking through desks, two wall screens
```

#### Blok 38 — Scena 8, UJ9-09 — **ZALEŻNE OD D6 (telefon ścienny)**

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | zbliżenie dwójki (od piersi) z boku |
| Kamera / kąt | statyczna |
| Kto w kadrze i co robi | Tomek (lewa) i Marta (prawa) |
| Emocja | Tomek: niepokój, brwi w górę; Marta: neutralnie |
| Czy mówi w tym ujęciu | TAK — Tomek, „Co?”, okno 1,50–2,00 s; klatka startowa: usta zamknięte; **aktualizacja ECHO-213, 2026-12-09: okno ust było jak wyżej → jest 1,47–2,10 s** (pomiar sygnału finalnego audio, karta A0.4; wcześniejsze okno zostaje jako ślad) |
| Ciągłość | = koniec UJ9-08, bliżej |
| Dołącz (obrazy z repo) | wynik bloku B3 `E01_SC08_BAZA_telefon_scienny.png`; `media/referencje/postacie/MARTA_38_glowny.jpg`; `media/referencje/postacie/TOMEK_35_glowny.jpg`; `media/referencje/postacie/TOMEK_35_3_4_prawo.jpg` |
| Plik wyniku | `E01_SC08_UJ9-09_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. THE ROOM (power-grid dispatch control room, fixed geography): on the FRONT WALL exactly ONE large wall screen showing a calm GREEN map of Poland with thin white grid lines (no red, no orange); to the left of the screen, at the same wall, a grey metal TWO-DOOR cabinet with two vertical handles in the middle (closed) and a potted plant; to the right of the screen a black speaker panel, then exactly ONE light-grey wall telephone about 1.4 m above the floor with its handset on a coiled cord hanging on the hook on the RIGHT side of the phone, a row of line buttons with no readable digits; the right side wall is a row of large windows with afternoon sun. Rows of desks face the screen, each with two monitors, a keyboard and a black desk phone; black swivel chairs. A free strip of floor runs between the front wall and the first row of desks, and a free aisle runs along the windows at the ends of the rows. The glass doors of the room are CLOSED. CHARACTERS: Tomek, a man of 35 (the same man as in the attached Tomek images, same face): slightly tired everyday face, soft jaw, warm hazel eyes; short, slightly tousled brown hair; a light-blue collared shirt with the sleeves rolled to the elbows and the top button open; navy trousers; brown shoes; empty hands. Marta, a woman of 38 (the same woman as in the attached Marta images, same face): focused intelligent face, alert brown eyes; dark-brown hair pinned up in a LOW loose bun with a few loose strands framing the face; a dark-graphite loose zip-up jacket with a stand-up collar over a dark T-shirt; dark straight trousers; dark shoes. Her private phone is hidden in her jacket pocket (not visible). SHOT: tight chest-up two-shot from the side: Tomek in the LEFT half of the frame facing frame-RIGHT, leaning slightly toward Marta, eyebrows slightly raised; Marta in the RIGHT half facing frame-LEFT, looking at him with a neutral face. Behind them the front wall (speaker panel, the wall telephone behind Marta) softly out of focus. Mouths closed. RULES: EXACTLY TWO people in the foreground, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, third person, shoulder in foreground
```

#### Blok 39 — Scena 8, UJ9-10 — **ZALEŻNE OD D6 (telefon ścienny)**

| Pole | Wartość |
|---|---|
| Czas klipu | 8 s (do przeliczenia po nowym nagraniu) |
| Plan | zbliżenie (od ramion) |
| Kamera / kąt | statyczna |
| Kto w kadrze i co robi | Marta sama; Tomek poza kadrem z lewej |
| Emocja | bardzo spokojnie, jak komunikat |
| Czy mówi w tym ujęciu | TAK — Marta, „Ares IV milczy… ESA nie ma kontaktu. Z Piotrem też.” (okno do przeliczenia po nagraniu); klatka startowa: usta zamknięte; **aktualizacja ECHO-213, 2026-12-09: okno ust było jak wyżej → jest 1,50–7,65 s** (pomiar sygnału finalnego audio, karta A0.4; wcześniejsze okno zostaje jako ślad) |
| Ciągłość | ręce wzdłuż ciała |
| Dołącz (obrazy z repo) | wynik bloku B4 `E01_SC08_BAZA_sciana_z_telefonem.png`; `media/referencje/postacie/MARTA_38_glowny.jpg`; `media/referencje/postacie/MARTA_38_3_4_lewo.jpg` |
| Plik wyniku | `E01_SC08_UJ9-10_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. THE ROOM (power-grid dispatch control room, fixed geography): on the FRONT WALL exactly ONE large wall screen showing a calm GREEN map of Poland with thin white grid lines (no red, no orange); to the left of the screen, at the same wall, a grey metal TWO-DOOR cabinet with two vertical handles in the middle (closed) and a potted plant; to the right of the screen a black speaker panel, then exactly ONE light-grey wall telephone about 1.4 m above the floor with its handset on a coiled cord hanging on the hook on the RIGHT side of the phone, a row of line buttons with no readable digits; the right side wall is a row of large windows with afternoon sun. Rows of desks face the screen, each with two monitors, a keyboard and a black desk phone; black swivel chairs. A free strip of floor runs between the front wall and the first row of desks, and a free aisle runs along the windows at the ends of the rows. The glass doors of the room are CLOSED. CHARACTERS: Marta, a woman of 38 (the same woman as in the attached Marta images, same face): focused intelligent face, alert brown eyes; dark-brown hair pinned up in a LOW loose bun with a few loose strands framing the face; a dark-graphite loose zip-up jacket with a stand-up collar over a dark T-shirt; dark straight trousers; dark shoes. Her private phone is hidden in her jacket pocket (not visible). SHOT: close-up from the shoulders up of Marta alone, three-quarter view turned frame-LEFT (toward Tomek, who is off-frame on the left), level camera; behind her the windows with warm afternoon light, out of focus. Her hands hang at her sides (out of frame). Very calm face, mouth closed. No tears, no hand near the face. RULES: EXACTLY ONE person in the foreground, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, Tomek's shoulder in the foreground, tears
```

#### Blok 40 — Scena 8, UJ9-11/12 — **ZALEŻNE OD D6 (telefon ścienny)**

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s (jeden klip zamiast dwóch) |
| Plan | zbliżenie (od ramion) |
| Kamera / kąt | statyczna |
| Kto w kadrze i co robi | Tomek sam; Marta poza kadrem z prawej |
| Emocja | patrzy, szuka jej reakcji; potem łagodnie pociesza |
| Czy mówi w tym ujęciu | TAK — Tomek, okno 3,00–5,21 s (wcześniej 2 s samego spojrzenia); klatka startowa: usta zamknięte; **aktualizacja ECHO-213, 2026-12-09: okno ust było jak wyżej → jest 3,00–5,26 s** (pomiar sygnału finalnego audio, karta A0.4; wcześniejsze okno zostaje jako ślad) |
| Ciągłość | ręce luźno |
| Dołącz (obrazy z repo) | wynik bloku B3 `E01_SC08_BAZA_telefon_scienny.png`; `media/referencje/postacie/TOMEK_35_glowny.jpg`; `media/referencje/postacie/TOMEK_35_3_4_prawo.jpg` |
| Plik wyniku | `E01_SC08_UJ9-11-12_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. THE ROOM (power-grid dispatch control room, fixed geography): on the FRONT WALL exactly ONE large wall screen showing a calm GREEN map of Poland with thin white grid lines (no red, no orange); to the left of the screen, at the same wall, a grey metal TWO-DOOR cabinet with two vertical handles in the middle (closed) and a potted plant; to the right of the screen a black speaker panel, then exactly ONE light-grey wall telephone about 1.4 m above the floor with its handset on a coiled cord hanging on the hook on the RIGHT side of the phone, a row of line buttons with no readable digits; the right side wall is a row of large windows with afternoon sun. Rows of desks face the screen, each with two monitors, a keyboard and a black desk phone; black swivel chairs. A free strip of floor runs between the front wall and the first row of desks, and a free aisle runs along the windows at the ends of the rows. The glass doors of the room are CLOSED. CHARACTERS: Tomek, a man of 35 (the same man as in the attached Tomek images, same face): slightly tired everyday face, soft jaw, warm hazel eyes; short, slightly tousled brown hair; a light-blue collared shirt with the sleeves rolled to the elbows and the top button open; navy trousers; brown shoes; empty hands. SHOT: close-up from the shoulders up of Tomek alone, three-quarter view turned frame-RIGHT (toward Marta, who is off-frame on the right); behind him the edge of the wall screen with the green map, softly out of focus. Eyebrows drawn together, eyes searching her face, mouth closed. RULES: EXACTLY ONE person in the foreground, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, Marta's shoulder in the foreground
```

#### Blok 41 — Scena 8, UJ9-13 — **ZALEŻNE OD D6 (telefon ścienny)**

| Pole | Wartość |
|---|---|
| Czas klipu | 6 s |
| Plan | plan zbliżony (od piersi), kamera lekko wyżej |
| Kamera / kąt | statyczna |
| Kto w kadrze i co robi | Marta sama |
| Emocja | „zbyt spokojnie”: napięte ramiona, zaciśnięte palce |
| Czy mówi w tym ujęciu | TAK — Marta, okno 1,50–3,41 s (odwraca się od 3,5 s); klatka startowa: usta zamknięte; **aktualizacja ECHO-213, 2026-12-09: okno ust było jak wyżej → jest 1,47–3,50 s** (pomiar sygnału finalnego audio, karta A0.4; wcześniejsze okno zostaje jako ślad) |
| Ciągłość | = koniec UJ9-10: patrzy w lewo na Tomka |
| Dołącz (obrazy z repo) | wynik bloku B4 `E01_SC08_BAZA_sciana_z_telefonem.png`; `media/referencje/postacie/MARTA_38_glowny.jpg`; `media/referencje/postacie/MARTA_38_3_4_lewo.jpg`; `media/referencje/postacie/MARTA_38_tyl.jpg` |
| Plik wyniku | `E01_SC08_UJ9-13_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. THE ROOM (power-grid dispatch control room, fixed geography): on the FRONT WALL exactly ONE large wall screen showing a calm GREEN map of Poland with thin white grid lines (no red, no orange); to the left of the screen, at the same wall, a grey metal TWO-DOOR cabinet with two vertical handles in the middle (closed) and a potted plant; to the right of the screen a black speaker panel, then exactly ONE light-grey wall telephone about 1.4 m above the floor with its handset on a coiled cord hanging on the hook on the RIGHT side of the phone, a row of line buttons with no readable digits; the right side wall is a row of large windows with afternoon sun. Rows of desks face the screen, each with two monitors, a keyboard and a black desk phone; black swivel chairs. A free strip of floor runs between the front wall and the first row of desks, and a free aisle runs along the windows at the ends of the rows. The glass doors of the room are CLOSED. CHARACTERS: Marta, a woman of 38 (the same woman as in the attached Marta images, same face): focused intelligent face, alert brown eyes; dark-brown hair pinned up in a LOW loose bun with a few loose strands framing the face; a dark-graphite loose zip-up jacket with a stand-up collar over a dark T-shirt; dark straight trousers; dark shoes. Her private phone is hidden in her jacket pocket (not visible). SHOT: chest-up shot of Marta alone from a slightly higher camera, in the RIGHT half of the frame, three-quarter view turned frame-LEFT (toward Tomek off-frame); shoulders slightly raised and tense, her hands visible with the fingers clenched; behind her the windows, out of focus. Too-calm, colourless face, mouth closed. No tears. RULES: EXACTLY ONE person in the foreground, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, tears, Tomek in frame
```

#### Blok 42 — Scena 8, UJ9-14 — TRYB KLATEK (start + koniec)

| Pole | Wartość |
|---|---|
| Czas klipu | 6 s |
| Plan | jak UJ9-03 (średni szeroki z przodu-lewej) |
| Kamera / kąt | STATYCZNA — TRYB KLATEK |
| Kto w kadrze i co robi | Marta wraca do biurka i siada; Tomka nie ma |
| Emocja | neutralnie, zawodowo; 3 s ciszy po siadaniu |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | start: krzesło odsunięte i puste, długopis na blacie; koniec: siedzi przysunięta, dłonie na klawiaturze |
| Dołącz (obrazy z repo) | wynik `E01_SC08_UJ9-03_koniec.png`; wynik `E01_SC08_UJ9-03_start.png`; `media/scena5/klatki/S6-stanowisko_ref_v6.jpg` (stanowisko Marty, kanon sceny 6); `media/referencje/postacie/MARTA_38_glowny.jpg`; `media/referencje/postacie/MARTA_38_tyl.jpg` |
| Plik wyniku | `E01_SC08_UJ9-14_start.png` oraz `E01_SC08_UJ9-14_koniec.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. THE ROOM (power-grid dispatch control room, fixed geography): on the FRONT WALL exactly ONE large wall screen showing a calm GREEN map of Poland with thin white grid lines (no red, no orange); to the left of the screen, at the same wall, a grey metal TWO-DOOR cabinet with two vertical handles in the middle (closed) and a potted plant; to the right of the screen a black speaker panel, then exactly ONE light-grey wall telephone about 1.4 m above the floor with its handset on a coiled cord hanging on the hook on the RIGHT side of the phone, a row of line buttons with no readable digits; the right side wall is a row of large windows with afternoon sun. Rows of desks face the screen, each with two monitors, a keyboard and a black desk phone; black swivel chairs. A free strip of floor runs between the front wall and the first row of desks, and a free aisle runs along the windows at the ends of the rows. The glass doors of the room are CLOSED. Every desk visible in the frame is occupied by a seated, working operator (no one standing in the background); the ONLY empty places are the desk right next to Marta's desk, and Marta's own chair while it is empty. None of the background people looks like Marta (low bun, graphite zip jacket), Tomek (light-blue shirt) or the duty officer (high ponytail, cream blouse); background people are slightly out of focus. MARTA'S DESK (second row, right half of the room, facing the screen): exactly two monitors showing only soft abstract blurred shapes, one keyboard with blank keys, one mouse on the right, exactly ONE black desk telephone next to the RIGHT monitor, one black over-ear headset with a microphone lying on the desk, one black work smartphone lying on the desk; her black swivel chair. CHARACTERS: Marta, a woman of 38 (the same woman as in the attached Marta images, same face): focused intelligent face, alert brown eyes; dark-brown hair pinned up in a LOW loose bun with a few loose strands framing the face; a dark-graphite loose zip-up jacket with a stand-up collar over a dark T-shirt; dark straight trousers; dark shoes. Her private phone is hidden in her jacket pocket (not visible). SHOT (START FRAME): the same camera, framing and light as the attached UJ9-03 images (medium-wide shot from the front-left of Marta's desk): Marta's swivel chair is pushed back about 0.5 m and EMPTY; the black pen lies on the desk to the right of the keyboard; Marta enters at the RIGHT edge of the frame from the free aisle by the windows, walking toward her desk (facing frame-LEFT). Tomek is NOT in the frame. Neutral, professional face, mouth closed. RULES: EXACTLY ONE person in the foreground, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, person passing through the chair, Tomek in frame
```

Prompt — klatka końcowa (wklej jako osobną wiadomość po akceptacji startu; dołącz wynik `E01_SC08_UJ9-14_start.png` oraz te same pliki):
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. THE ROOM (power-grid dispatch control room, fixed geography): on the FRONT WALL exactly ONE large wall screen showing a calm GREEN map of Poland with thin white grid lines (no red, no orange); to the left of the screen, at the same wall, a grey metal TWO-DOOR cabinet with two vertical handles in the middle (closed) and a potted plant; to the right of the screen a black speaker panel, then exactly ONE light-grey wall telephone about 1.4 m above the floor with its handset on a coiled cord hanging on the hook on the RIGHT side of the phone, a row of line buttons with no readable digits; the right side wall is a row of large windows with afternoon sun. Rows of desks face the screen, each with two monitors, a keyboard and a black desk phone; black swivel chairs. A free strip of floor runs between the front wall and the first row of desks, and a free aisle runs along the windows at the ends of the rows. The glass doors of the room are CLOSED. Every desk visible in the frame is occupied by a seated, working operator (no one standing in the background); the ONLY empty places are the desk right next to Marta's desk, and Marta's own chair while it is empty. None of the background people looks like Marta (low bun, graphite zip jacket), Tomek (light-blue shirt) or the duty officer (high ponytail, cream blouse); background people are slightly out of focus. MARTA'S DESK (second row, right half of the room, facing the screen): exactly two monitors showing only soft abstract blurred shapes, one keyboard with blank keys, one mouse on the right, exactly ONE black desk telephone next to the RIGHT monitor, one black over-ear headset with a microphone lying on the desk, one black work smartphone lying on the desk; her black swivel chair. CHARACTERS: Marta, a woman of 38 (the same woman as in the attached Marta images, same face): focused intelligent face, alert brown eyes; dark-brown hair pinned up in a LOW loose bun with a few loose strands framing the face; a dark-graphite loose zip-up jacket with a stand-up collar over a dark T-shirt; dark straight trousers; dark shoes. Her private phone is hidden in her jacket pocket (not visible). SHOT (END FRAME, same camera, framing and light): Marta sits on her swivel chair pulled in to the desk, facing her monitors, both hands on the keyboard; the black pen still lies on the desk to the right of the keyboard. Neutral, professional face, back straight, mouth closed. RULES: EXACTLY ONE person in the foreground, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, person passing through the chair, Tomek in frame
```

#### Blok 43 — Scena 8, UJ9-15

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
| Plik wyniku | `E01_SC08_UJ9-15_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. THE ROOM (power-grid dispatch control room, fixed geography): on the FRONT WALL exactly ONE large wall screen showing a calm GREEN map of Poland with thin white grid lines (no red, no orange); to the left of the screen, at the same wall, a grey metal TWO-DOOR cabinet with two vertical handles in the middle (closed) and a potted plant; to the right of the screen a black speaker panel, then exactly ONE light-grey wall telephone about 1.4 m above the floor with its handset on a coiled cord hanging on the hook on the RIGHT side of the phone, a row of line buttons with no readable digits; the right side wall is a row of large windows with afternoon sun. Rows of desks face the screen, each with two monitors, a keyboard and a black desk phone; black swivel chairs. A free strip of floor runs between the front wall and the first row of desks, and a free aisle runs along the windows at the ends of the rows. The glass doors of the room are CLOSED. CHARACTERS: Marta, a woman of 38 (the same woman as in the attached Marta images, same face): focused intelligent face, alert brown eyes; dark-brown hair pinned up in a LOW loose bun with a few loose strands framing the face; a dark-graphite loose zip-up jacket with a stand-up collar over a dark T-shirt; dark straight trousers; dark shoes. Her private phone is hidden in her jacket pocket (not visible). SHOT: close-up of Marta's face at her monitors, seen from the front-left (from the monitors' side), her face in the RIGHT half of the frame in three-quarter view turned frame-LEFT, lit slightly by the screen; the room behind her softly out of focus. Eyes on the screen, neutral face, mouth closed. No readable text on any screen. RULES: EXACTLY ONE person in the foreground, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, tears, readable screen
```

#### Blok 44 — Scena 8, UJ9-16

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
| Plik wyniku | `E01_SC08_UJ9-16_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. THE ROOM (power-grid dispatch control room, fixed geography): on the FRONT WALL exactly ONE large wall screen showing a calm GREEN map of Poland with thin white grid lines (no red, no orange); to the left of the screen, at the same wall, a grey metal TWO-DOOR cabinet with two vertical handles in the middle (closed) and a potted plant; to the right of the screen a black speaker panel, then exactly ONE light-grey wall telephone about 1.4 m above the floor with its handset on a coiled cord hanging on the hook on the RIGHT side of the phone, a row of line buttons with no readable digits; the right side wall is a row of large windows with afternoon sun. Rows of desks face the screen, each with two monitors, a keyboard and a black desk phone; black swivel chairs. A free strip of floor runs between the front wall and the first row of desks, and a free aisle runs along the windows at the ends of the rows. The glass doors of the room are CLOSED. SHOT: close shot of a grey metal TWO-DOOR cabinet with two vertical handles in the middle, both doors fully CLOSED, standing against the front wall of the dispatch room next to the large wall screen (the edge of the calm green map at the RIGHT edge of the frame, out of focus); slightly low angle from the direction of Marta's desk. No folder visible, no stickers, labels or numbers on the cabinet. RULES: NO people, no hands, no shadows of people. No text, letters, numbers, logos, stickers, watermarks or captions anywhere.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, open cabinet door, yellow folder, stickers, people
```

#### Blok 45 — Scena 8, UJ9-17

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | jak UJ9-15 |
| Kamera / kąt | zablokowana |
| Kto w kadrze i co robi | Marta sama |
| Emocja | „cień w oczach”, potem powrót do zawodowej ostrości |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | = koniec UJ9-15: wzrok jeszcze w lewo-w górę; ostatni kadr sceny 8 |
| Dołącz (obrazy z repo) | wynik `E01_SC08_UJ9-15_start.png` (ten sam kadr); `media/referencje/postacie/MARTA_38_glowny.jpg` |
| Plik wyniku | `E01_SC08_UJ9-17_start.png` |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no panel frames, no speech bubbles. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. THE ROOM (power-grid dispatch control room, fixed geography): on the FRONT WALL exactly ONE large wall screen showing a calm GREEN map of Poland with thin white grid lines (no red, no orange); to the left of the screen, at the same wall, a grey metal TWO-DOOR cabinet with two vertical handles in the middle (closed) and a potted plant; to the right of the screen a black speaker panel, then exactly ONE light-grey wall telephone about 1.4 m above the floor with its handset on a coiled cord hanging on the hook on the RIGHT side of the phone, a row of line buttons with no readable digits; the right side wall is a row of large windows with afternoon sun. Rows of desks face the screen, each with two monitors, a keyboard and a black desk phone; black swivel chairs. A free strip of floor runs between the front wall and the first row of desks, and a free aisle runs along the windows at the ends of the rows. The glass doors of the room are CLOSED. CHARACTERS: Marta, a woman of 38 (the same woman as in the attached Marta images, same face): focused intelligent face, alert brown eyes; dark-brown hair pinned up in a LOW loose bun with a few loose strands framing the face; a dark-graphite loose zip-up jacket with a stand-up collar over a dark T-shirt; dark straight trousers; dark shoes. Her private phone is hidden in her jacket pocket (not visible). SHOT: exactly the same framing as the attached UJ9-15 image (close-up of Marta's face at her monitors from the front-left, face in the RIGHT half, three-quarter view turned frame-LEFT), but her eyes are still looking up and to the frame-LEFT, beyond the monitors (toward the cabinet off-frame); head not turned; a faint shadow in her eyes; neutral face, mouth closed. RULES: EXACTLY ONE person in the foreground, each appears ONCE; nobody close to the camera, no shoulder or head in the foreground. All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). Static camera.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, head turned, tears
```

## 6. Otwarte decyzje wpływające na obraz (z wariantem domyślnym użytym w promptach)

| Nr | Decyzja | Co mówią źródła | Wariant domyślny w promptach | Ujęcia |
|---|---|---|---|---|
| D1 | Start klatek sc. 7 bez Agi | analiza sc. 7, decyzja 1: najpierw laboratorium (bez UJ8-09 — brak audio) i kuchnia bez Agi; grafika wstrzymana do wznowienia (ECHO-201, ECHO-202) | prompty są dla wszystkich ujęć; ujęcia z Agą oznaczone WSTRZYMANE | UJ8-24…29 |
| D2 | **Mała Aga: zgoda na wizerunek dziecka i wygląd** | brak referencji (`AGA_P2_mala_*` zablokowane: zgoda na wizerunek dziecka); wiek: scenariusz „może 4–5 lat”, R01 4–5 lat, głos zatwierdzony jako dziecko ok. 5–7 lat (ECHO-207) — **sprzeczność do rozstrzygnięcia**; włosy i ubiór tylko PROPOZYCJA R01 | opis z R01: ok. 4–5 lat, krótkie ciemnobrązowe włosy, ciemnobrązowe oczy, pastelowy sweterek; alternatywa z analizy: inscenizacja bez twarzy dziecka | UJ8-24 (koniec), 25, 27, 28, 29 |
| D3 | Liczba kartek Marka w kuchni | karta: „kilka”; ECHO-182 wymaga liczby; analiza sc. 7, decyzja 5: propozycja „dokładnie trzy” | exactly THREE sheets | UJ8-20…27 |
| D4 | Kolory kredy | scenariusz: „dwa kolory pisma — jej i jego”; biała = Marek, żółta = Vera to PROPOZYCJA (LK-10, analiza decyzja 4) | biała Marek, żółta Vera | UJ8-01…19 |
| D5 | Kuchnia w lustrze | referencja M10 ma kuchenkę po prawej; karta: odbicie w lustrze, żeby Vera była z lewej (decyzja inscenizacyjna do akceptacji, sek. 5 pkt 7) | obraz B2 = M10 odbity i poszerzony | UJ8-20…30 |
| D6 | **Telefon ścienny w sc. 8** | nie ma go na żadnej referencji sali; karta: dodać na ścianie czołowej między panelem głośnika a pierwszym oknem; alternatywa: Marta odbiera na telefonie biurkowym przy pustym stanowisku obok (wtedy „idzie do telefonu” traci sens) — decyzja właściciela | telefon ścienny dodany (B3, B4) | ujednolicone z kartą sc. 6: UJ9-01 (telefon widoczny na ścianie czołowej w planie ogólnym — z geografii sek. 1), UJ9-04…07 (aparat lub słuchawka w kadrze; tło B4 wg sek. 5 pkt 2), UJ9-08, -09 (telefon w kadrze; baza B3 wg sek. 5 pkt 1), UJ9-10, -13 (tło B4 wg sek. 5 pkt 2), UJ9-11/12 (ta sama inscenizacja przy ścianie, telefon poza kadrem); bloki tych ujęć mają w nagłówku „ZALEŻNE OD D6” |
| D7 | Plansza pełnej sali PSE | `REF_sala_pelna_FINAL_do_akceptacji.jpg` czeka na akceptację (ECHO-201; analiza sc. 8, decyzja 1) | pełna sala `_v6` jako baza | wszystkie ujęcia sc. 8 z biurkami |
| D8 | UJ8-18: drzwi w kadrze czy wariant zastępczy | karta: wariant zastępczy (ciasny kadr Marka bez drzwi, dźwięk drzwi spoza kadru) do decyzji właściciela | drzwi w kadrze (jak w karcie) | UJ8-18 |
| D9 | Spojrzenie na szafę w LEWO; dyżurna sama w kadrze; słuchawka w prawej ręce; UJ9-11/12 jeden klip | karta sc. 6, sek. 5 pkt 7 (b)–(e): decyzje właściciela (krótko) | jak w karcie | UJ9-02, 04…07, 11/12, 15…17 |
| D10 | Ziarno obrazu w przeszłości | A02 W5 proponuje drobne ziarno dla przeszłości (PROPOZYCJA REŻYSERSKA); specyfikacja teł anime R02 i referencje M09/M10 — „no film grain” | bez ziarna (jak referencje) | sc. 7 |
| D11 | UJ8-09 i UJ9-10: brak finalnego audio | „Co?” Very — brak nagrania (Q25); UJ9-10 — nowe nagranie z „Z Piotrem też.” | klatki startowe bez zmian (usta zamknięte); zmienia się tylko długość klipu | UJ8-09, UJ9-10 |

## 7. Nazwy plików i co odesłać

- **Wzór nazwy:** `E01_SC<nr sceny w filmie, 2 cyfry>_<oznaczenie ujęcia>_<start|koniec>.png`, np. `E01_SC07_UJ8-03_start.png`, `E01_SC07_UJ8-07_koniec.png`, `E01_SC08_UJ9-01_start.png`. Ukośnik w ujęciach łączonych zamieniamy na myślnik: `E01_SC07_UJ8-05-06_start.png`, `E01_SC08_UJ9-11-12_start.png`. Obrazy bazowe: `E01_SC07_BAZA_laboratorium.png`, `E01_SC07_BAZA_kuchnia.png`, `E01_SC08_BAZA_telefon_scienny.png`, `E01_SC08_BAZA_sciana_z_telefonem.png`.
- Numer sceny w nazwie = numer w filmie (7, 8); oznaczenie ujęcia = dawne (`UJ8-…`, `UJ9-…`), bo tak działają karty i montaż (NUMERACJA_SCEN_E01).
- **Format:** PNG, 16:9, bez pasów i ramek; jeśli czat oddał inny format — zapisz i zaznacz to w liście.
- **Odesłać:** wszystkie pliki (4 bazowe + 45 startowe + 9 końcowe = 58, minus wstrzymane z Agą, jeśli nie powstały) oraz listę: nazwa pliku → uwaga czatu o różnicach → Twoja uwaga (OK / do poprawki). Pliki trafią do niezależnej kontroli (Evaluator wg `CHECKLISTY_KONTROLI_E01.md`, sek. 1 i 5a) przed jakimkolwiek wideo (ECHO-155, ECHO-187).

## 8. Źródła tego briefu

- `docs/produkcja/wideo/KARTY_UJEC_P2.md` (sc. 7: A0, sek. 1–4) i `docs/produkcja/wideo/KARTY_UJEC_scena6.md` (sc. 8: A0, sek. 1–5).
- `docs/produkcja/wideo/ANALIZA_gotowosci_scena7_P2.md`, `docs/produkcja/wideo/ANALIZA_gotowosci_scena8_PSE_Ares.md` (sek. 3–4, 8).
- `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md` — SCENA 7 (L1250) i SCENA 8 (L1354), po ECHO-209.
- `docs/produkcja/NUMERACJA_SCEN_E01.md`.
- `autobot/DECYZJE.md` — ECHO-059, -073, -074, -075, -081 (styl anime), -150, -152, -155, -160, -167, -170, -182, -187, -190, -201, -202, -205…-214.
- `docs/produkcja/referencje/R01_postacie_E01_anime_spec.md` (blok stylu, rysy twarzy, mała Aga 6.7.3, dyżurna 6.17), `docs/produkcja/referencje/R02_miejsca_E01_sc1-10_anime_spec.md` (M09, M10).
- `docs/produkcja/pakiet/A02_przewodnik_wizualny.md` (sek. 1 format 16:9, sek. 3.5 W5).
- `docs/produkcja/REJESTR_BLEDOW_E01.md` i `docs/produkcja/CHECKLISTY_KONTROLI_E01.md` (zakazy w sek. 2.4).
- Zaakceptowane klatki sceny 6 (`media/scena5/klatki/`) — styl i kanon sali; referencje `media/referencje/postacie/` i `media/referencje/miejsca/`.
