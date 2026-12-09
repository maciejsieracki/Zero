# Brief grafiki E01 — scena 12 (salon Marty, T−6) i wstawka T−5 (studio + telefon Karoliny): klatki startowe do wklejenia w czat generujący obrazy

Plik dla zewnętrznego systemu generowania obrazów (czat). Ten plik nic nie generuje i nic nie kosztuje. Grafika powstaje poza repozytorium (ECHO-201, ECHO-202); od ECHO-220 klatki generuje i sprawdza Claude przez połączenie z GPT, a wynik czatu jest tylko kontrolą wstępną — akceptuje wyłącznie wewnętrzna weryfikacja (ECHO-219). Wariant, w którym czat sam pobiera pliki z GitHuba: `media/grafika_brief/INSTRUKCJA_DLA_CZATU_sc12_T5.md`.

- **Sekwencje (numer w filmie):** scena 12 = dawna scena 9 (ujęcia `UJ16-…`, karta `docs/produkcja/wideo/KARTY_UJEC_scena9.md`); wstawka T−5 = ujęcia `UJ14-…` (karta `docs/produkcja/wideo/KARTY_UJEC_wstawka_T5.md`), w filmie po scenie 12 i przed sceną 13 — wg `docs/produkcja/NUMERACJA_SCEN_E01.md`.
- **Liczba ujęć w kartach: 20** (scena 12: 14 — UJ16-01…14; T−5: 6 — UJ14-01, -02, -03, -04, -05 i jeden klip UJ14-06/07, decyzja T5-D2). **Liczba promptów klatek startowych: 20** (bloki 1–14 i 15–20, po jednym na ujęcie). **Klatek końcowych: 0** (żadna karta nie przewiduje trybu klatek; klatka końcowa UJ14-06/07 w karcie T−5 sek. 5 pkt 4 jest opcjonalna i dziś jej nie robimy). **Obrazy bazowe: 3** — B1 (salon, karta sc. 12 sek. 5 pkt 1), BT1 i BT2 (studio z krzesłem, karta T−5 sek. 5 krok 1). Razem 23 obrazy.
- **Stan źródeł:** obie karty z sekcją A0.3 (temat PRZYGOTOWANIE-sc12-T5, 2026-12-09: geografia, ciągłość, liczba osób, rekwizyty, okna mowy z plików, decyzje), analiza `docs/produkcja/wideo/ANALIZA_gotowosci_scena12_i_T5.md`, scenariusz E01 SCENA 12 i WSTAWKA T−5, decyzje do ECHO-220. Każda klatka startowa ma usta zamknięte (B-113, K-17), więc okna mowy (w tym przeliczone z nowego nagrania `E01-W05-001_v2.mp3`, karta T−5 A0.3 pkt 8) nie zmieniają obrazów.
- **Zasada dla decyzji (sek. 6):** każdy blok ma w nagłówku oznaczenie policzone z treści jego promptu: „NIEZALEŻNE” albo „ZALEŻNE OD <lista decyzji>”. **BLOKADA: żaden blok. Czekać: żaden blok.** Każda otwarta decyzja z listy → wariant domyślny opisany w bloku i plik z dopiskiem `_DOMYSLNY` (np. `E01_SC12_UJ16-01_start_DOMYSLNY.png`); po decyzji zgodnej z domyślnym dopisek się usuwa, po innej — tylko bloki tej decyzji generuje się ponownie. **TERAZ można generować wszystkie 23 obrazy:** 5 bez dopisku (BT1, BT2, bloki 15, 16, 18) i 18 z dopiskiem `_DOMYSLNY` (B1, bloki 1–14, 17, 19, 20). Blok, który dołącza wynik innego bloku (np. B1 jako tło), dziedziczy jego decyzje — dlatego wszystkie bloki sceny 12 zależą od S12-D1 i S12-D2 (ocena r1 N4).
- **Macierz blok × decyzja (z treści promptów i dołączonych wyników bloków; ta sama w nagłówkach bloków, w sek. 6, w kartach A0.3 pkt 10, w analizie sek. 6 i w kroku 5 instrukcji czatu):** B1: S12-D1, S12-D2 · bloki 1, 2, 3, 8, 14: S12-D1, S12-D2, D-T7-7 · bloki 4, 5, 6, 7, 9, 10, 11, 12, 13: S12-D1, S12-D2 · BT1, BT2: NIEZALEŻNE · bloki 15, 16, 18: NIEZALEŻNE · blok 17: T5-D3 · blok 19: T5-D4, T5-D5, D-T7-7 · blok 20: T5-D4, D-T7-7.
- **Gdy brief i karta się różnią, obowiązuje brief** (brief jest nowszy i zawiera poprawki A0.3 kart).

## 0. Instrukcja dla właściciela (jak tego użyć)

1. Otwórz nowy czat. Najpierw załącz 12 klatek STYL (`media/grafika_brief/STYL/`) w dwóch wiadomościach po 6 (najpierw `STYL_sc05_*`, potem `STYL_sc06_*`) z dopiskiem „style reference, wait”.
2. Wklej **cały blok z sekcji 1 („WKLEJ NAJPIERW”)** i dołącz do tej samej wiadomości obrazy wymienione nad blokiem. Czat ma tylko potwierdzić i czekać.
3. Wklejaj **bloki z sekcji 5 po kolei**: B1 → bloki 1–14 → BT1, BT2 → bloki 15–20. Do jednej wiadomości jeden blok (prompt + negative prompt), z plikami z pola „Dołącz”. Wyniki B1, BT1, BT2 to obrazy z tego czatu — późniejsze bloki dołączają je jako „wynik bloku …”.
4. Po każdym obrazie sprawdź go (lista w sekcji 2.4; pełna kontrola: `media/grafika_brief/INSTRUKCJA_WERYFIKACJI_ZDJEC.md` z mapami z sekcji 3–4 tego briefu). Dobry — zapisz pod nazwą z bloku i napisz „dalej”. Zły — napisz, co poprawić (czat poprawia tylko to miejsce).
5. **Proporcje 16:9** podane w każdym prompcie; obrazu z czarnymi pasami, ramką albo w innych proporcjach nie przyjmuj (B-103, K-14).
6. Gotowe pliki trafiają do `media/grafika_wyniki/E01_sc12_T5/` (folder powstaje przy pierwszym wgraniu), uwagi Wideo do klatek — do `media/grafika_brief/REJESTR_UWAG_WIDEO_DO_KLATEK.md` (ECHO-216, ECHO-217). Wynik czatu = kontrola wstępna; akceptuje Claude (ECHO-219).

## 1. WKLEJ NAJPIERW (instrukcja dla czatu)

Dołącz do tej wiadomości (jako obrazy): `media/referencje/postacie/MARTA_38_glowny.jpg`, `media/referencje/postacie/KAROLINA_19_glowny.jpg`, `media/referencje/postacie/EPIDEMIOLOG_50_glowny.jpg`, `media/referencje/miejsca/M15_SALON_MARTY_widok_E.jpg`, `media/referencje/miejsca/M08_STUDIO_TV_INFORMACYJNE_glowny.jpg`, `media/referencje/miejsca/M16_POKOJ_KAROLINY_glowny.jpg`. Jeśli czat przyjmuje mniej obrazów w jednej wiadomości, dołącz je w kilku wiadomościach z dopiskiem „reference, wait”.

```text
First I attached the images from the STYL folder: they are frames from finished scenes of this series and they are the
style reference for every image you make, ONLY for the drawing style, light and colour (line art, shading, palette).
Faces and ages come only from the character reference images I attach now. Open mouths and props seen in the STYL
frames (for example a smartphone at the ear, a backpack, a map) are a style sample only; copy only what the blocks ask for.
You are helping me produce START FRAMES (single still images) for an animated mini-series. Each frame is the first
frame of a short video clip that will be animated later by a separate video generator, so every image must be a clean,
calm, consistent film frame.

PROJECT: an anime mini-series, episode E01, present day, Warsaw. Two sequences:
- scene 12: Marta's living room in the evening; Marta, 38, sits on the sofa and listens to the TV news; her daughter
  Karolina, 19, sits in the armchair with her phone; a plate of dinner stands untouched on the coffee table;
- insert T-5: a TV news studio (an epidemiologist, a woman of about 50, alone at the news desk, speaking to camera 1),
  then Karolina's student room in daylight: her phone in her hand, she calls and waits.
The character images I attach now: Marta at 38, Karolina at 19, the epidemiologist at about 50. The repository also
holds many other people (for example Aga at 19 and at 34, a TV presenter of 35-40, a WHO spokeswoman of about 50,
a resident doctor of 28): use only the files each block names.

STYLE (always): modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime
background art like a feature-film anime, natural semi-realistic proportions, muted natural colours, painted look.
Keep exactly the drawing style, faces, hair and clothes of the character reference images I attach.

FORMAT (always): landscape 16:9 widescreen, target 1920x1080, full frame edge to edge. If you cannot make 16:9, tell me
before drawing.

RULES (always, in every image):
1. Every screen, paper, cover and wall picture is blank or blurred and unreadable; titles and captions are added later
   in editing.
2. Exactly the number of people I give for the whole frame, each person appears only once; the foreground is clear.
3. Mouths closed (lips together) in every frame.
4. Five fingers on each hand; furniture and doors are solid; doors stay closed.
5. People in this film greet only with words; heads stay upright (the story takes place in Poland). Gazes go where the
   block says, away from the lens unless the block says "into the lens".
6. Left and right are always FRAME-left / FRAME-right (the viewer's left and right).
7. Props: exactly the counts I give; same props, same hands, same places as I describe.
8. Static camera; sharp image.
9. Colour and light exactly as in the attached location image; one clean version of the picture with every edge painted
   through; only the people and objects the block describes; the framing exactly as the block describes it, each shot
   with a framing of its own unless the block says it repeats one.

WORKFLOW: I will send one numbered block at a time with the files to attach. Generate exactly ONE image per message.
Under the image write the file name given in the block (for example E01_SC12_UJ16-04_start.png) and one line saying
what, if anything, differs from the prompt. Then WAIT for my word "dalej" (= next) before doing anything else.
If I ask for a fix, change only what I point out and keep everything else identical.
A block header that says ZALEZNE OD (= depends on) lists open decisions: draw the default variant written in the
block and add _DOMYSLNY to the file name (the block shows the exact name). A header that says NIEZALEZNE needs no suffix.
Reply now only with: "Ready. Waiting for block B1."
```

## 2. Styl, format, paleta, światło i zakazy (dla właściciela)

### 2.1 Styl
- **Anime / manga japońska**, jak cała produkcja (ECHO-073, ECHO-074, ECHO-075, ECHO-081). Blok stylu z `docs/produkcja/referencje/R01_postacie_E01_anime_spec.md` sek. 2 i `docs/produkcja/referencje/R02_miejsca_E01_sc1-10_anime_spec.md`.
- **STYL = tylko styl:** 12 klatek `media/grafika_brief/STYL/` (sceny 5 i 6) to wzór kreski, światła i koloru — NIE twarzy, wieku, ust ani rekwizytów (`docs/produkcja/grafika/OCENA_BRIEF_GRAFIKI_sc7_sc8_r2.md` N1, N2). Klatki `STYL_sc06_*` pokazują Martę w tym samym wieku (38) i stroju co w scenie 12 — twarz i tak bierze się z referencji `MARTA_38_*`.
- **Ciągłość z gotowym filmem (ECHO-111 „film = prawda”):** wygląd Marty jak w filmie sceny 6 (`media/E01_ADAM_sceny_finalne/E01_SCENA06_ADAM_PSE_Marta_i_Karolina_v5.mp4`), Karoliny i jej telefonu jak w filmie sceny 2 (`media/E01_ADAM_sceny_finalne/E01_SCENA02_ADAM_Nowy_Swiat_Michal_i_Karolina_v2.mp4`, rama telefonu ok. 40 s, tył ok. 47 s), studio jak w filmie T−10 (`media/E01_ADAM_sceny_finalne/E01_WSTAWKA_T10_ADAM_serwis_TV_v8.mp4`) — prezenterka i pasek T−10 NIE są wzorem dla T−5.

### 2.2 Format
- **16:9, pełny kadr, bez pasów i ramek**, docelowo 1920×1080 (A02 sek. 1; B-103; K-14). Każdy prompt mówi to wprost.
- Jeden obraz = jedna klatka startowa jednego klipu; kamera w klatce statyczna (karty sek. 4).

### 2.3 Paleta i światło
| Miejsce | Pora | Światło i paleta | Źródło |
|---|---|---|---|
| Salon Marty (B1, bloki 1–14) | wieczór, za oknem noc | ciepłe, złote światło lampy z kremowym abażurem przy oknie (lewa ściana) = główne; zimne, migoczące niebieskawe światło TV z głębi na ścianach i twarzach | karta sc. 12 sek. 1; M15 `widok_E` |
| Studio TV M08 (BT1, BT2, bloki 15–18) | — | zimne, twarde światło z trzech paneli, granat i błękit jak na referencji; reszta studia ciemna | karta T−5 sek. 1 (BEAT L17) |
| Pokój Karoliny M16 (bloki 19–20) | dzień (wiadomość 09:47) | ciepłe, miękkie światło dzienne z boku, z okna, jak na referencjach M16 | karta T−5 sek. 1; A0.3 pkt 3 |
| Cięcie UJ14-04 → UJ14-05 | — | kontrast zimne → ciepłe; każdy prompt ma swoją barwę | karta T−5 sek. 1 |

Każdy prompt wymaga wprost: barwa i światło jak na dołączonym obrazie miejsca, jedna czysta wersja obrazu bez resztek wcześniejszych wersji (szare obrysy, resztki maski — w negative), nic spoza opisu, kadr dokładnie wg pola „Plan” i „SHOT”, kadr inny niż w pozostałych ujęciach sekwencji, chyba że blok mówi, że powtarza kadr (`docs/produkcja/grafika/OCENA_KLATEK_sc7_sc8_r1.md`).

### 2.4 Zakazy i wymagania (z rejestru błędów, checklist i ocen — w każdym prompcie)
- Brak czytelnego tekstu, cyfr, logo: ekran TV w salonie rozmyty, ekran telefonu z pustymi szarymi kształtami czatu, ściana wideo studia z samymi trójkątami; pasek TE01, napisy „T−6”, „T−5”, „Michał”, 09:47, treść wiadomości — tylko montaż (B-060, B-062, K-13, K-35; AN3 R-45; ECHO-194).
- Liczba osób na **całym kadrze** klatki startowej („EXACTLY N people in the whole frame”), każda raz; pierwszy plan wolny (B-006…B-008, K-03; `OCENA_BRIEF_GRAFIKI_sc7_sc8_r1.md` U3). Liczby: pole „Liczba osób na klatce startowej” w bloku (karty A0.3 pkt 4).
- **Bez pustych siedzisk sugerujących brakującą osobę i bez drugiej kopii postaci** (`OCENA_KLATEK_sc7_sc8_r1.md` F2 V-42, F2 V-15): w salonie jedyne siedziska to kanapa i jeden fotel; w studiu jedno krzesło (zajęte w blokach 15–18, wolne tylko na planszach BT1, BT2).
- Usta zamknięte na każdej klatce (B-113, K-17).
- Pięć palców, bez dodatkowych dłoni (B-017, K-05).
- Nikt się nie kłania (ECHO-190, B-193, KK-01): „bowing, head bow” w negative KAŻDEGO bloku; w części pozytywnej słowa zakazane nie występują nawet jako przeczenie (`docs/produkcja/grafika/OCENA_PRZYGOTOWANIE_sc10_P3_r2.md` U1 — sprawdzone skryptem: 23 bloki, 0 kolizji).
- Strony w układzie kadru (frame-left / frame-right) (K-27). Oś salonu: Marta z LEWEJ, Karolina z PRAWEJ (karta sc. 12 A0.3 pkt 2, G-13).
- Rekwizyty liczone wprost (ECHO-182; K-25, K-26) — sek. 4.
- Strój z obrazu referencyjnego (B-004, K-01); rękawy Karoliny do połowy przedramienia w obu sekwencjach.
- Drzwi: salon — za kamerą, zamknięte; studio — brak drzwi; pokój Karoliny — za kamerą, zamknięte, bez framugi na pierwszym planie (ECHO-138, ECHO-142; G-05).

**Szybka kontrola każdego obrazu przez właściciela:** 16:9 bez pasów; liczba osób; twarz, wiek i strój jak na referencji; usta zamknięte; rekwizyty — liczba, ręka, miejsce; telefon (jasnoniebieski tył, różowo-miedziana rama); strony lewo/prawo; brak tekstu; brak ukłonu; brak wolnego krzesła; kadr inny niż poprzedni.

## 3. Karty postaci (stan w TYCH sekwencjach)

| Postać | Wiek | Twarz | Włosy | Strój | Rekwizyty | Stałe cechy ciągłości | Referencje (dołączać) | Źródło |
|---|---|---|---|---|---|---|---|---|
| **Marta** | 38 | twarz z referencji `MARTA_38_*` (ta sama co w filmie sceny 6) | ciemnobrązowe, niski luźny kok, kilka pasm przy twarzy | ciemnografitowa, prawie czarna luźna bluza na zamek ze stójką, zamek do połowy, granatowy T-shirt pod spodem; ciemne proste spodnie; bez biżuterii | brak (dłonie na kolanach) | sc. 12: zawsze na końcu kanapy, LEWA połowa kadru, patrzy w TV (w prawo kadru); zbliżenia 3/4 w prawo kadru | `media/referencje/postacie/MARTA_38_glowny.jpg` (główne), `_profil_prawo`, `_3_4_prawo` | karta sc. 12 sek. 2, A0.3 pkt 3; film sceny 6 |
| **Karolina** | 19 | twarz z referencji `KAROLINA_19_*` (ta sama co w filmie sceny 2) | długie ciemnobrązowe, rozpuszczone za ramiona, grzywka na bok | oliwkowozielona rozpięta koszula-kurtka z dwiema kieszeniami, rękawy podwinięte do połowy przedramienia; kremowa koszulka w serek; jasnokremowe spodnie; jasnoszare tenisówki | 1 telefon (D-T7-7): sc. 12 w OBU dłoniach do UJ16-10, w LEWEJ od UJ16-13 (PRAWA trzyma widelec); T−5 w LEWEJ dłoni (UJ14-05 i UJ14-06/07, przy lewym uchu — karta T−5 A0.3 pkt 2, F1 r2) | sc. 12: fotel, PRAWA część kadru, 3/4 w lewo kadru; T−5: brzeg łóżka, profil w lewo kadru | `media/referencje/postacie/KAROLINA_19_glowny.jpg` (główne), `_3_4_lewo`, `_profil_lewo` | karty sek. 2, A0.3 pkt 3; film sceny 2 |
| **Epidemiolog** | ok. 50 | zmęczona twarz z drobnymi zmarszczkami, bez makijażu, brązowe oczy | ciemnobrązowe do linii szczęki, cieniowane, lekko potargane, siwe pasmo przy skroni | granatowo-grafitowa rozpięta marynarka, szary T-shirt z okrągłym dekoltem, ciemnoszare spodnie, czarne płaskie buty (pod biurkiem); bez mikrofonu, słuchawki i biżuterii | brak (blat pusty) | siedzi za środkiem biurka na jedynym krześle; UJ14-01/-04 w 3/4 patrzy w prawo kadru; UJ14-02/-03 en face, w obiektyw | `media/referencje/postacie/EPIDEMIOLOG_50_glowny.jpg` (główne), `_3_4_prawo` | karta T−5 sek. 2 |
| Prezenter w TV salonu | — | tylko mały, rozmyty obraz na ekranie TV (S12-D1) | — | — | — | nie jest osobą w kadrze; nie liczy się do liczby osób | brak (bez referencji — celowo nieczytelny) | karta sc. 12 sek. 1, 5 pkt 1 |
| Michał | — | NIE pojawia się w kadrze (tylko nadawca wiadomości w montażu) | — | — | — | — | — | karta T−5 sek. 2 |

**Ostrzeżenie — referencje innych osób i innego wieku (nie dołączać):** `AGA_P3_19_*` (inna dziewczyna w wieku 19 lat z ciemnymi włosami — to NIE jest Karolina), `AGA_dzis34_*`, `REZYDENTKA_28_*`, `PREZENTERKA_35_40_*` (prezenterka z T−10 — nie występuje w T−5 i nie jest prezenterem z ekranu salonu), `RZECZNICZKA_WHO_50_*` (kobieta w tym samym wieku co Epidemiolog — to NIE jest Epidemiolog), `VERA_*` (wszystkie wieki), klatki STYL (tylko styl). Marta, Karolina i Epidemiolog mają w repozytorium tylko jeden wiek (`MARTA_38`, `KAROLINA_19`, `EPIDEMIOLOG_50`). Klatka T−10 `media/wstawkaT10/klatki/T10-04_start_v4.jpg` jest dołączana WYŁĄCZNIE jako wzór krzesła (BT1, BT2) — prezenterka i 2 kartki z tej klatki nie przechodzą do T−5.

## 4. Karty lokacji

### 4.1 Salon Marty (M15) — scena 12
- **Referencje:** `media/referencje/miejsca/M15_SALON_MARTY_widok_E.jpg` = jedyny master (karta sc. 12 sek. 1, A0.3 pkt 2); pozostałe widoki M15 mają inny układ mebli — nie dołączać. Obraz bazowy B1 z tego czatu (talerz, widelec, książka, obraz TV) jest tłem wszystkich bloków 1–14.
- **Mapa (stała):** lewa ściana — okno (noc), beżowe zasłony, biały kaloryfer; przed oknem okrągły stolik z lampą (kremowy abażur, włączona); za nią regał z książkami i rośliną; lewy pierwszy plan — bordowa welurowa kanapa z oliwkową poduszką; środek — niski drewniany stolik na czerwonym wzorzystym dywanie; w głębi pośrodku niska drewniana szafka RTV z włączonym TV; prawa część w głębi — oliwkowy welurowy fotel ukośnie do kanapy; prawa krawędź — ciemne, puste przejście bez drzwi. Drzwi salonu za kamerą, zamknięte, nigdy w kadrze.
- **Rekwizyty (liczby stałe):** 1 talerz pełny, nietknięty, wystygły (potrawa: S12-D2); 1 widelec (obok talerza z prawej; od UJ16-13 w PRAWEJ dłoni Karoliny); 1 ciemna zamknięta książka; 1 telefon Karoliny; 1 TV (włączony, obraz S12-D1); 1 lampa (włączona). Nic więcej na stoliku.
- **Kamery:** zawsze po stronie kamery `widok_E` względem linii Marta–Karolina; ujęcia ogólne = kadr B1; zbliżenia Marty — tło lampa, zasłona, okno; zbliżenia Karoliny — tło jasna ściana z listwami i puste przejście.

### 4.2 Studio TV (M08) — wstawka T−5, UJ14-01…04
- **Referencje:** `media/referencje/miejsca/M08_STUDIO_TV_INFORMACYJNE_glowny.jpg` (UJ14-01, -04), `M08_STUDIO_TV_INFORMACYJNE_widok_N.jpg` (oś kamery 1: UJ14-02, -03); wzór krzesła `media/wstawkaT10/klatki/T10-04_start_v4.jpg`. Obrazy bazowe BT1 i BT2 z tego czatu dodają krzesło.
- **Mapa (stała, jak T−10):** czarne ściany, kratownica, trzy panele zimnego białego światła; na północy ściana wideo — niebieskie trójkąty z cienkimi białymi liniami, bez tekstu, logo i map; przed nią długie biurko (biały blat, granatowy front w srebrnej ramie); za środkiem biurka 1 ciemne krzesło biurowe z oparciem; ciemnoszara błyszcząca podłoga z kilkoma kablami; z przodu z lewej biurka kamera studyjna na statywie, bez operatora; brak drzwi.
- **Rekwizyty:** biurko 1, krzesło 1, kamera na statywie 1 (tylko w kadrach `glowny`); blat pusty.

### 4.3 Pokój Karoliny (M16) — wstawka T−5, UJ14-05, UJ14-06/07 (T5-D4)
- **Referencje:** `media/referencje/miejsca/M16_POKOJ_KAROLINY_glowny.jpg`, `M16_POKOJ_KAROLINY_widok_E.jpg` (ściana, w którą patrzy Karolina). Uwaga: wszystkie widoki M16 mają na pierwszym planie otwarte drzwi lub framugę — kamera stoi W POKOJU, pierwszy plan wolny, drzwi zamknięte za kamerą. `M16_POKOJ_KAROLINY_zero_day.jpg` to inna pora i inny stan — nie dołączać.
- **Układ:** okno z szerokim parapetem i kaloryferem, girlanda lampek nad oknem, regał przy oknie, zielony fotel w kwiatowy wzór z lampą stojącą, biurko z laptopem i czarnym krzesłem obrotowym, łóżko z białą pościelą, jasny dywan na drewnianej podłodze, małe obrazki z pejzażami.
- **Rekwizyty:** 1 telefon (LEWA dłoń Karoliny); zielony fotel i czarne krzesło obrotowe — wolne, wyposażenie jej pokoju, nieostre w tle; to nie jest V-42 (Karolina jest w pokoju sama wg scenariusza; karta T−5 A0.3 pkt 2, N2 r2).
- **Geometria UJ14-06/07 (F1 r2):** profil w LEWO kadru jak `KAROLINA_19_profil_lewo.jpg`, kamera z jej LEWEJ strony, telefon w LEWEJ dłoni przy LEWYM uchu (bliższym kamery); ściana, w którą patrzy — poza kadrem z lewej; za nią (prawa część kadru) nieostry pokój.

## 5. Bloki do wklejania po kolei

Każdy blok jest samodzielny: zawiera styl, format, światło, miejsce, pełny opis postaci i zasady. Nazwa pliku wyniku jest podana w bloku: nazwa docelowa i — w nawiasie — nazwa, pod którą zapisuje się plik dziś (z `_DOMYSLNY`, gdy blok jest ZALEŻNY). Pole „Dołącz” zawiera tylko ścieżki istniejące w repozytorium albo wynik wcześniejszego bloku z tego czatu.

### Krok 0 — obraz bazowy sceny 12 (karta sc. 12 sek. 5 pkt 1)

#### Blok B1 — sc. 12: salon Marty, widok E — talerz pełny, widelec obok, ekran TV (karta sc. 12 sek. 5 pkt 1, A0.3 pkt 9) — **ZALEŻNE OD S12-D1, S12-D2**

- **Plik wyniku:** `E01_SC12_BAZA_salon_widok_E.png` (teraz: `E01_SC12_BAZA_salon_widok_E_DOMYSLNY.png`)
- **Dołącz:** `media/referencje/miejsca/M15_SALON_MARTY_widok_E.jpg`

```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame edge to edge. TIME AND LIGHT: present day, Warsaw, evening, dark night outside the window. Warm, golden, saturated light from the table lamp with a cream shade by the window at frame-left is the main light; it is crossed by a cold, flickering bluish light from the TV in the depth, which falls on the walls and on the faces. TASK: edit the attached image M15 widok_E (Marta's living room) and keep everything else exactly as it is (architecture, window, curtains, lamp, bookshelf, sofa, armchair, coffee table, rug, TV cabinet, colours, light, drawing style, camera position and framing). Change ONLY these things: (1) the coffee table holds exactly what is listed below (the plate is now full and the fork lies beside it); (2) the TV screen shows what is described below; (3) the passage at the right edge is dark and empty. ON THE COFFEE TABLE (exact counts): exactly ONE plate full of untouched home-cooked dinner, gone cold, standing at the table edge nearer the armchair; exactly ONE fork lying on the bare table beside the plate, on its frame-RIGHT side; exactly ONE dark closed book lying flat on the table; these are the only objects on the table. ON THE TV SCREEN: a small, soft, blurred picture of a TV news presenter at a desk and a plain dark band along the lower edge of the picture; the picture is too blurred to read anything; the presenter exists only as this picture on the screen. The room is unoccupied: the sofa and the armchair are free. Every screen, page and cover is blank or blurred and unreadable. Static camera, sharp image. FIDELITY: colours and light exactly as in the attached location image (same warmth, same contrast, same direction of light); one clean version of the picture, every edge painted through; only what is described here; the camera position and framing exactly as in the first attached image.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, subtitles, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, twin, bowing, head bow, reflection of a person, motion blur, mask leftovers, grey outline, people, person, empty plate, half-eaten food, leftovers, fork on the plate, steam, readable TV picture, extra plate, teacup, mug, drinking glass
```

### Scena 12 — salon Marty, T−6 (UJ16-01…14)

#### Blok 1 — Scena 12, UJ16-01 — salon, TV, Marta i Karolina (bez mowy) — **ZALEŻNE OD S12-D1, S12-D2, D-T7-7**

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | plan szeroki salonu (widok E, klamra z UJ16-14) |
| Kamera / kąt | statyczna, wysokość oczu siedzącego, kadr B1 |
| Kto w kadrze i co robi | Marta na prawym końcu kanapy (lewa połowa kadru), profil w prawo, patrzy w TV; Karolina w fotelu (prawa część), 3/4 w lewo, pochylona nad telefonem w obu dłoniach |
| Liczba osób na klatce startowej | 2 (+ rozmyty obraz prezentera na ekranie TV) |
| Emocja | „to nie jest już zwykły wieczór”: bezruch |
| Czy mówi w tym ujęciu | nie (usta zamknięte cały klip) |
| Ciągłość | talerz pełny, widelec obok z prawej, książka; TV włączony; telefon w obu dłoniach Karoliny; przejście puste; drzwi za kamerą zamknięte |
| Dołącz (obrazy z repo) | wynik bloku B1 `E01_SC12_BAZA_salon_widok_E*.png`; `media/referencje/postacie/MARTA_38_profil_prawo.jpg`; `media/referencje/postacie/MARTA_38_glowny.jpg`; `media/referencje/postacie/KAROLINA_19_3_4_lewo.jpg`; `media/referencje/postacie/KAROLINA_19_glowny.jpg` |
| Plik wyniku | `E01_SC12_UJ16-01_start.png` (teraz: `E01_SC12_UJ16-01_start_DOMYSLNY.png`) |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame edge to edge. TIME AND LIGHT: present day, Warsaw, evening, dark night outside the window. Warm, golden, saturated light from the table lamp with a cream shade by the window at frame-left is the main light; it is crossed by a cold, flickering bluish light from the TV in the depth, which falls on the walls and on the faces. THE ROOM (Marta's living room; the layout is fixed for the whole scene, exactly as in the attached room image): at the LEFT wall a window with a dark night pane, beige curtains drawn to the sides, a white radiator under it; in front of the window a small round table with a lamp with a cream shade, switched on; behind the lamp a bookshelf with books and a potted plant; in the LEFT foreground a burgundy velour sofa with an olive cushion, its backrest diagonal to the camera; in the middle a low wooden coffee table on a red patterned rug; in the depth in the middle a low wooden TV cabinet with a TV set, switched on; in the RIGHT part, in the depth, an olive velour armchair turned diagonally toward the sofa; at the RIGHT edge a dark, empty passage to the rest of the flat (a doorless passage). The room door is behind the camera and closed. ON THE COFFEE TABLE (exact counts): exactly ONE plate full of untouched home-cooked dinner, gone cold, standing at the table edge nearer the armchair; exactly ONE fork lying on the bare table beside the plate, on its frame-RIGHT side; exactly ONE dark closed book lying flat on the table; these are the only objects on the table. ON THE TV SCREEN: a small, soft, blurred picture of a TV news presenter at a desk and a plain dark band along the lower edge of the picture; the picture is too blurred to read anything; the presenter exists only as this picture on the screen. MARTA, a woman of 38 (the same woman as in the attached Marta images, same face): dark-brown hair tied low in a loose bun with a few strands by the face; a dark-graphite, almost black, loose zip-up sweatshirt jacket with a stand-up collar, zipper half open, a dark-navy T-shirt under it; dark straight trousers; bare hands and neck, plain. KAROLINA, a young woman of 19 (the same young woman as in the attached Karolina images, same face): long dark-brown hair worn loose behind her shoulders with side-swept bangs; an olive-green open shirt-jacket with two chest pockets, sleeves rolled up to mid-forearm; a cream V-neck T-shirt; light-cream trousers; light-grey sneakers. Her olive jacket is clearly separated from the olive armchair by her cream top and her dark hair. KAROLINA'S PHONE (the same phone in every image of the series): a plain slim smartphone with a smooth unmarked light-blue back, a rose-copper (pinkish-copper) metal frame around the edges and a dark screen with a thin bezel. CAMERA: the view of the attached room image (B1), static, at seated eye height. SHOT (START FRAME): wide shot of the living room exactly as in the attached room image. Marta sits on the end of the sofa nearer the middle of the frame, in the LEFT half of the frame, about one third of the frame height, her whole head and shoulders above the backrest; her back and shoulder are partly toward the camera, her head in profile turned to frame-RIGHT, she looks at the TV in the depth; her hands rest on her knees. Karolina sits in the armchair in the RIGHT part of the frame, three-quarter view turned to frame-LEFT, bent over her phone held in BOTH hands at chest height, eyes on the phone; the phone screen glows toward her. RULES: EXACTLY TWO people in the whole frame, Marta and Karolina, each appears exactly once (the TV presenter is only a tiny blurred picture on the screen). Both sit upright and still, mouths closed, lips together. The only seats are the sofa and the one armchair described. The foreground is clear. Five fingers on each visible hand. The window glass shows only the dark night. Sides are FRAME-left / FRAME-right (the viewer's left and right). Bodies rest solidly on the furniture. The passage at the right edge is dark and empty. Every screen, page and cover is blank or blurred and unreadable. Static camera, sharp image. FIDELITY: colours and light exactly as in the attached location image (same warmth, same contrast, same direction of light); one clean version of the picture, every edge painted through; only what is described here; the framing exactly as described in SHOT, a framing of its own, different from the other images of this sequence unless SHOT says that it repeats one.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, subtitles, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, twin, bowing, head bow, reflection of a person, motion blur, mask leftovers, grey outline, extra person, third person in the room, person in the doorway, open door, extra chair, open mouth, standing person, empty plate, half-eaten food, fork on the plate, steam, readable TV picture, eating, crying, phone at the ear
```

#### Blok 2 — Scena 12, UJ16-02 — „Michał mówi, że jego tata jest w szpitalu od wczoraj.” (okno Karoliny) — **ZALEŻNE OD S12-D1, S12-D2, D-T7-7**

| Pole | Wartość |
|---|---|
| Czas klipu | 8 s |
| Plan | plan średni zbliżony Karoliny (od pasa, z telefonem w kadrze) |
| Kamera / kąt | statyczna; tło: prawa część B1 (jasna ściana z listwami, ciemne puste przejście), nieostre |
| Kto w kadrze i co robi | Karolina sama, pochylona, wzrok w telefonie w obu dłoniach |
| Liczba osób na klatce startowej | 1 |
| Emocja | napięcie pod spokojem |
| Czy mówi w tym ujęciu | tak, od 1,50 s klipu — na klatce startowej usta zamknięte |
| Ciągłość | telefon w obu dłoniach; zimne światło TV na twarzy od lewej kadru |
| Dołącz (obrazy z repo) | `media/referencje/postacie/KAROLINA_19_3_4_lewo.jpg`; `media/referencje/postacie/KAROLINA_19_glowny.jpg`; wynik bloku B1 `E01_SC12_BAZA_salon_widok_E*.png` (tło) |
| Plik wyniku | `E01_SC12_UJ16-02_start.png` (teraz: `E01_SC12_UJ16-02_start_DOMYSLNY.png`) |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame edge to edge. TIME AND LIGHT: present day, Warsaw, evening, dark night outside the window. Warm, golden, saturated light from the table lamp with a cream shade by the window at frame-left is the main light; it is crossed by a cold, flickering bluish light from the TV in the depth, which falls on the walls and on the faces. KAROLINA, a young woman of 19 (the same young woman as in the attached Karolina images, same face): long dark-brown hair worn loose behind her shoulders with side-swept bangs; an olive-green open shirt-jacket with two chest pockets, sleeves rolled up to mid-forearm; a cream V-neck T-shirt; light-cream trousers; light-grey sneakers. Her olive jacket is clearly separated from the olive armchair by her cream top and her dark hair. KAROLINA'S PHONE (the same phone in every image of the series): a plain slim smartphone with a smooth unmarked light-blue back, a rose-copper (pinkish-copper) metal frame around the edges and a dark screen with a thin bezel. SHOT (START FRAME): medium close shot of Karolina, from the waist up, with her phone in the frame, three-quarter view, her face turned to frame-LEFT. Background: the right part of the attached room image (a light wall with moulding panels and the dark, empty passage), out of focus. She is bent forward, eyes on the glowing phone screen in BOTH hands; the screen is turned toward her and unreadable. Cold TV light on her face from frame-left, warm lamp light in the background. RULES: EXACTLY ONE person in the whole frame, Karolina, she appears exactly once; she is alone in the frame. She sits upright and still, mouth closed, lips together. The foreground is clear. Five fingers on each visible hand. The window glass shows only the dark night. Sides are FRAME-left / FRAME-right (the viewer's left and right). Bodies rest solidly on the furniture. The passage at the right edge is dark and empty. Every screen, page and cover is blank or blurred and unreadable. Static camera, sharp image. FIDELITY: colours and light exactly as in the attached location image (same warmth, same contrast, same direction of light); one clean version of the picture, every edge painted through; only what is described here; the framing exactly as described in SHOT, a framing of its own, different from the other images of this sequence unless SHOT says that it repeats one.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, subtitles, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, twin, bowing, head bow, reflection of a person, motion blur, mask leftovers, grey outline, extra person, third person in the room, person in the doorway, open door, extra chair, open mouth, standing person, second woman, shoulder in the foreground, readable phone screen, tears, looking at the camera
```

#### Blok 3 — Scena 12, UJ16-03 — „Marta nic nie mówi.” (bez mowy) — **ZALEŻNE OD S12-D1, S12-D2, D-T7-7**

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | plan średni dwójki, ciaśniej i niżej niż UJ16-01 |
| Kamera / kąt | statyczna, ten sam bok osi |
| Kto w kadrze i co robi | Marta w profilu w prawo patrzy w TV; Karolina z głową pochyloną nad telefonem |
| Liczba osób na klatce startowej | 2 (+ rozmyty obraz prezentera na ekranie TV) |
| Emocja | milczenie |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | jak UJ16-01; stolik z talerzem w dolnej części kadru; TV w głębi częściowo w kadrze |
| Dołącz (obrazy z repo) | wynik bloku B1 `E01_SC12_BAZA_salon_widok_E*.png`; wynik bloku 1 `E01_SC12_UJ16-01_start*.png`; `media/referencje/postacie/MARTA_38_profil_prawo.jpg`; `media/referencje/postacie/KAROLINA_19_3_4_lewo.jpg` |
| Plik wyniku | `E01_SC12_UJ16-03_start.png` (teraz: `E01_SC12_UJ16-03_start_DOMYSLNY.png`) |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame edge to edge. TIME AND LIGHT: present day, Warsaw, evening, dark night outside the window. Warm, golden, saturated light from the table lamp with a cream shade by the window at frame-left is the main light; it is crossed by a cold, flickering bluish light from the TV in the depth, which falls on the walls and on the faces. THE ROOM (Marta's living room; the layout is fixed for the whole scene, exactly as in the attached room image): at the LEFT wall a window with a dark night pane, beige curtains drawn to the sides, a white radiator under it; in front of the window a small round table with a lamp with a cream shade, switched on; behind the lamp a bookshelf with books and a potted plant; in the LEFT foreground a burgundy velour sofa with an olive cushion, its backrest diagonal to the camera; in the middle a low wooden coffee table on a red patterned rug; in the depth in the middle a low wooden TV cabinet with a TV set, switched on; in the RIGHT part, in the depth, an olive velour armchair turned diagonally toward the sofa; at the RIGHT edge a dark, empty passage to the rest of the flat (a doorless passage). The room door is behind the camera and closed. ON THE COFFEE TABLE (exact counts): exactly ONE plate full of untouched home-cooked dinner, gone cold, standing at the table edge nearer the armchair; exactly ONE fork lying on the bare table beside the plate, on its frame-RIGHT side; exactly ONE dark closed book lying flat on the table; these are the only objects on the table. ON THE TV SCREEN: a small, soft, blurred picture of a TV news presenter at a desk and a plain dark band along the lower edge of the picture; the picture is too blurred to read anything; the presenter exists only as this picture on the screen. MARTA, a woman of 38 (the same woman as in the attached Marta images, same face): dark-brown hair tied low in a loose bun with a few strands by the face; a dark-graphite, almost black, loose zip-up sweatshirt jacket with a stand-up collar, zipper half open, a dark-navy T-shirt under it; dark straight trousers; bare hands and neck, plain. KAROLINA, a young woman of 19 (the same young woman as in the attached Karolina images, same face): long dark-brown hair worn loose behind her shoulders with side-swept bangs; an olive-green open shirt-jacket with two chest pockets, sleeves rolled up to mid-forearm; a cream V-neck T-shirt; light-cream trousers; light-grey sneakers. Her olive jacket is clearly separated from the olive armchair by her cream top and her dark hair. KAROLINA'S PHONE (the same phone in every image of the series): a plain slim smartphone with a smooth unmarked light-blue back, a rose-copper (pinkish-copper) metal frame around the edges and a dark screen with a thin bezel. CAMERA: the same side of the room as the attached room image, but closer and lower, static. SHOT (START FRAME): medium shot of the two of them, tighter and lower than the wide shot of the attached images: the sofa with Marta in the LEFT half of the frame, the armchair with Karolina in the RIGHT half, the coffee table with the plate in the lower part of the frame, the TV in the depth partly in the frame. Marta in profile turned to frame-RIGHT, looking at the TV, face blank and expressionless; Karolina with her head lowered over the phone in BOTH hands. RULES: EXACTLY TWO people in the whole frame, Marta and Karolina, each appears exactly once (the TV presenter is only a tiny blurred picture on the screen). Both sit upright and still, mouths closed, lips together. The only seats are the sofa and the one armchair described. The foreground is clear. Five fingers on each visible hand. The window glass shows only the dark night. Sides are FRAME-left / FRAME-right (the viewer's left and right). Bodies rest solidly on the furniture. The passage at the right edge is dark and empty. Every screen, page and cover is blank or blurred and unreadable. Static camera, sharp image. FIDELITY: colours and light exactly as in the attached location image (same warmth, same contrast, same direction of light); one clean version of the picture, every edge painted through; only what is described here; the framing exactly as described in SHOT, a framing of its own, different from the other images of this sequence unless SHOT says that it repeats one.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, subtitles, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, twin, bowing, head bow, reflection of a person, motion blur, mask leftovers, grey outline, extra person, third person in the room, person in the doorway, open door, extra chair, open mouth, standing person, empty plate, half-eaten food, fork on the plate, steam, readable TV picture, eating, crying, phone at the ear
```

#### Blok 4 — Scena 12, UJ16-04 — „Mamo.” (okno Karoliny) — **ZALEŻNE OD S12-D1, S12-D2**

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | zbliżenie Karoliny (od piersi), bliżej niż UJ16-02 |
| Kamera / kąt | statyczna; tło jak UJ16-02 |
| Kto w kadrze i co robi | Karolina, głowa pochylona, wzrok w dół (telefon pod dolną krawędzią kadru) |
| Liczba osób na klatce startowej | 1 |
| Emocja | — |
| Czy mówi w tym ujęciu | tak, od 1,50 s — na klatce startowej usta zamknięte |
| Ciągłość | telefon poza kadrem (w obu dłoniach) |
| Dołącz (obrazy z repo) | `media/referencje/postacie/KAROLINA_19_3_4_lewo.jpg`; `media/referencje/postacie/KAROLINA_19_glowny.jpg`; wynik bloku B1 `E01_SC12_BAZA_salon_widok_E*.png` (tło) |
| Plik wyniku | `E01_SC12_UJ16-04_start.png` (teraz: `E01_SC12_UJ16-04_start_DOMYSLNY.png`) |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame edge to edge. TIME AND LIGHT: present day, Warsaw, evening, dark night outside the window. Warm, golden, saturated light from the table lamp with a cream shade by the window at frame-left is the main light; it is crossed by a cold, flickering bluish light from the TV in the depth, which falls on the walls and on the faces. KAROLINA, a young woman of 19 (the same young woman as in the attached Karolina images, same face): long dark-brown hair worn loose behind her shoulders with side-swept bangs; an olive-green open shirt-jacket with two chest pockets, sleeves rolled up to mid-forearm; a cream V-neck T-shirt; light-cream trousers; light-grey sneakers. Her olive jacket is clearly separated from the olive armchair by her cream top and her dark hair. SHOT (START FRAME): close-up of Karolina from the chest up, closer than a medium shot, three-quarter view, her face turned to frame-LEFT. Her head is lowered, her eyes lowered toward the phone in her hands below the bottom edge of the frame. Background: the right part of the attached room image (light wall with moulding panels, dark empty passage), out of focus. Cold TV light on her face from frame-left. RULES: EXACTLY ONE person in the whole frame, Karolina, she appears exactly once; she is alone in the frame. She sits upright and still, mouth closed, lips together. The foreground is clear. Five fingers on each visible hand. The window glass shows only the dark night. Sides are FRAME-left / FRAME-right (the viewer's left and right). Bodies rest solidly on the furniture. The passage at the right edge is dark and empty. Every screen, page and cover is blank or blurred and unreadable. Static camera, sharp image. FIDELITY: colours and light exactly as in the attached location image (same warmth, same contrast, same direction of light); one clean version of the picture, every edge painted through; only what is described here; the framing exactly as described in SHOT, a framing of its own, different from the other images of this sequence unless SHOT says that it repeats one.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, subtitles, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, twin, bowing, head bow, reflection of a person, motion blur, mask leftovers, grey outline, extra person, third person in the room, person in the doorway, open door, extra chair, open mouth, standing person, second woman, shoulder in the foreground, tears, looking at the camera
```

#### Blok 5 — Scena 12, UJ16-05 — „Słyszę.” (okno Marty) — **ZALEŻNE OD S12-D1, S12-D2**

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | zbliżenie Marty (od piersi), 3/4 w prawo |
| Kamera / kąt | statyczna; tło: lewa część B1 (lampa, zasłona, ciemne okno), nieostre |
| Kto w kadrze i co robi | Marta patrzy przed siebie, na TV poza kadrem |
| Liczba osób na klatce startowej | 1 |
| Emocja | spokój |
| Czy mówi w tym ujęciu | tak, od 1,50 s — na klatce startowej usta zamknięte |
| Ciągłość | zimne światło TV na twarzy, ciepłe od lampy z tyłu |
| Dołącz (obrazy z repo) | `media/referencje/postacie/MARTA_38_3_4_prawo.jpg`; `media/referencje/postacie/MARTA_38_glowny.jpg`; wynik bloku B1 `E01_SC12_BAZA_salon_widok_E*.png` (tło) |
| Plik wyniku | `E01_SC12_UJ16-05_start.png` (teraz: `E01_SC12_UJ16-05_start_DOMYSLNY.png`) |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame edge to edge. TIME AND LIGHT: present day, Warsaw, evening, dark night outside the window. Warm, golden, saturated light from the table lamp with a cream shade by the window at frame-left is the main light; it is crossed by a cold, flickering bluish light from the TV in the depth, which falls on the walls and on the faces. MARTA, a woman of 38 (the same woman as in the attached Marta images, same face): dark-brown hair tied low in a loose bun with a few strands by the face; a dark-graphite, almost black, loose zip-up sweatshirt jacket with a stand-up collar, zipper half open, a dark-navy T-shirt under it; dark straight trousers; bare hands and neck, plain. SHOT (START FRAME): close-up of Marta from the chest up, three-quarter view, her face turned to frame-RIGHT. She looks ahead and slightly to frame-right, at the TV outside the frame. Background: the left part of the attached room image (the lamp with the cream shade, the curtain, the dark window), out of focus. Cold flickering TV light on her face from frame-right, warm lamp light from behind. RULES: EXACTLY ONE person in the whole frame, Marta, she appears exactly once; she is alone in the frame. She sits upright and still, mouth closed, lips together. The foreground is clear. Five fingers on each visible hand. The window glass shows only the dark night. Sides are FRAME-left / FRAME-right (the viewer's left and right). Bodies rest solidly on the furniture. The passage at the right edge is dark and empty. Every screen, page and cover is blank or blurred and unreadable. Static camera, sharp image. FIDELITY: colours and light exactly as in the attached location image (same warmth, same contrast, same direction of light); one clean version of the picture, every edge painted through; only what is described here; the framing exactly as described in SHOT, a framing of its own, different from the other images of this sequence unless SHOT says that it repeats one.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, subtitles, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, twin, bowing, head bow, reflection of a person, motion blur, mask leftovers, grey outline, extra person, third person in the room, person in the doorway, open door, extra chair, open mouth, standing person, second woman, shoulder in the foreground, smile, tears, looking at the camera
```

#### Blok 6 — Scena 12, UJ16-06 — „Czy to jest…” (okno Karoliny) — **ZALEŻNE OD S12-D1, S12-D2**

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | zbliżenie Karoliny bliższe niż UJ16-04 (twarz i szyja), kamera lekko niżej |
| Kamera / kąt | statyczna; tło jak UJ16-02, mocniej nieostre |
| Kto w kadrze i co robi | Karolina patrzy w lewo kadru, na matkę poza kadrem |
| Liczba osób na klatce startowej | 1 |
| Emocja | niepokój, brwi lekko ściągnięte |
| Czy mówi w tym ujęciu | tak, od 1,50 s — na klatce startowej usta zamknięte |
| Ciągłość | — |
| Dołącz (obrazy z repo) | `media/referencje/postacie/KAROLINA_19_3_4_lewo.jpg`; `media/referencje/postacie/KAROLINA_19_glowny.jpg`; wynik bloku B1 `E01_SC12_BAZA_salon_widok_E*.png` (tło) |
| Plik wyniku | `E01_SC12_UJ16-06_start.png` (teraz: `E01_SC12_UJ16-06_start_DOMYSLNY.png`) |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame edge to edge. TIME AND LIGHT: present day, Warsaw, evening, dark night outside the window. Warm, golden, saturated light from the table lamp with a cream shade by the window at frame-left is the main light; it is crossed by a cold, flickering bluish light from the TV in the depth, which falls on the walls and on the faces. KAROLINA, a young woman of 19 (the same young woman as in the attached Karolina images, same face): long dark-brown hair worn loose behind her shoulders with side-swept bangs; an olive-green open shirt-jacket with two chest pockets, sleeves rolled up to mid-forearm; a cream V-neck T-shirt; light-cream trousers; light-grey sneakers. Her olive jacket is clearly separated from the olive armchair by her cream top and her dark hair. SHOT (START FRAME): tight close-up of Karolina, face and neck only, closer than her other close-ups, camera slightly lower than her eyes; three-quarter view, her face turned to frame-LEFT; she looks to frame-left at her mother outside the frame. Background: the right part of the attached room image, strongly out of focus. Cold TV light on her face from frame-left. RULES: EXACTLY ONE person in the whole frame, Karolina, she appears exactly once; she is alone in the frame. She sits upright and still, mouth closed, lips together. The foreground is clear. Five fingers on each visible hand. The window glass shows only the dark night. Sides are FRAME-left / FRAME-right (the viewer's left and right). Bodies rest solidly on the furniture. The passage at the right edge is dark and empty. Every screen, page and cover is blank or blurred and unreadable. Static camera, sharp image. FIDELITY: colours and light exactly as in the attached location image (same warmth, same contrast, same direction of light); one clean version of the picture, every edge painted through; only what is described here; the framing exactly as described in SHOT, a framing of its own, different from the other images of this sequence unless SHOT says that it repeats one.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, subtitles, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, twin, bowing, head bow, reflection of a person, motion blur, mask leftovers, grey outline, extra person, third person in the room, person in the doorway, open door, extra chair, open mouth, standing person, second woman, shoulder in the foreground, tears, looking at the camera
```

#### Blok 7 — Scena 12, UJ16-07 — „Nie wiem jeszcze.” (okno Marty) — **ZALEŻNE OD S12-D1, S12-D2**

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | zbliżenie Marty bliższe niż UJ16-05, kamera nieco niżej |
| Kamera / kąt | statyczna; tło jak UJ16-05 |
| Kto w kadrze i co robi | Marta patrzy w prawo kadru, na córkę poza kadrem |
| Liczba osób na klatce startowej | 1 |
| Emocja | ostrożność, twarz neutralna |
| Czy mówi w tym ujęciu | tak, od 1,50 s — na klatce startowej usta zamknięte |
| Ciągłość | — |
| Dołącz (obrazy z repo) | `media/referencje/postacie/MARTA_38_3_4_prawo.jpg`; `media/referencje/postacie/MARTA_38_glowny.jpg`; wynik bloku B1 `E01_SC12_BAZA_salon_widok_E*.png` (tło) |
| Plik wyniku | `E01_SC12_UJ16-07_start.png` (teraz: `E01_SC12_UJ16-07_start_DOMYSLNY.png`) |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame edge to edge. TIME AND LIGHT: present day, Warsaw, evening, dark night outside the window. Warm, golden, saturated light from the table lamp with a cream shade by the window at frame-left is the main light; it is crossed by a cold, flickering bluish light from the TV in the depth, which falls on the walls and on the faces. MARTA, a woman of 38 (the same woman as in the attached Marta images, same face): dark-brown hair tied low in a loose bun with a few strands by the face; a dark-graphite, almost black, loose zip-up sweatshirt jacket with a stand-up collar, zipper half open, a dark-navy T-shirt under it; dark straight trousers; bare hands and neck, plain. SHOT (START FRAME): tight close-up of Marta, closer than a chest-up close-up, camera slightly lower than her eyes; three-quarter view, her face turned to frame-RIGHT; she looks to frame-right at her daughter outside the frame, face neutral. Background: the left part of the attached room image (lamp, curtain, dark window), out of focus. Cold TV light from frame-right, warm lamp light from behind. RULES: EXACTLY ONE person in the whole frame, Marta, she appears exactly once; she is alone in the frame. She sits upright and still, mouth closed, lips together. The foreground is clear. Five fingers on each visible hand. The window glass shows only the dark night. Sides are FRAME-left / FRAME-right (the viewer's left and right). Bodies rest solidly on the furniture. The passage at the right edge is dark and empty. Every screen, page and cover is blank or blurred and unreadable. Static camera, sharp image. FIDELITY: colours and light exactly as in the attached location image (same warmth, same contrast, same direction of light); one clean version of the picture, every edge painted through; only what is described here; the framing exactly as described in SHOT, a framing of its own, different from the other images of this sequence unless SHOT says that it repeats one.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, subtitles, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, twin, bowing, head bow, reflection of a person, motion blur, mask leftovers, grey outline, extra person, third person in the room, person in the doorway, open door, extra chair, open mouth, standing person, second woman, shoulder in the foreground, smile, nodding, tears, looking at the camera
```

#### Blok 8 — Scena 12, UJ16-08 — Michał przestał pisać; „On jest zdrowy…” (okno Karoliny) — **ZALEŻNE OD S12-D1, S12-D2, D-T7-7**

| Pole | Wartość |
|---|---|
| Czas klipu | 11 s |
| Plan | plan średni Karoliny jak UJ16-02, ale z wyżej (widać dłonie i świecący ekran) |
| Kamera / kąt | statyczna, lekko z góry; tło jak UJ16-02 |
| Kto w kadrze i co robi | Karolina patrzy w ekran telefonu w obu dłoniach na wysokości piersi |
| Liczba osób na klatce startowej | 1 |
| Emocja | niepokój tłumiony |
| Czy mówi w tym ujęciu | tak, od 4,50 s — na klatce startowej usta zamknięte |
| Ciągłość | ekran świeci, skosem od kamery, nieczytelny |
| Dołącz (obrazy z repo) | `media/referencje/postacie/KAROLINA_19_3_4_lewo.jpg`; `media/referencje/postacie/KAROLINA_19_glowny.jpg`; wynik bloku 2 `E01_SC12_UJ16-02_start*.png` (ta sama postać, telefon i tło) |
| Plik wyniku | `E01_SC12_UJ16-08_start.png` (teraz: `E01_SC12_UJ16-08_start_DOMYSLNY.png`) |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame edge to edge. TIME AND LIGHT: present day, Warsaw, evening, dark night outside the window. Warm, golden, saturated light from the table lamp with a cream shade by the window at frame-left is the main light; it is crossed by a cold, flickering bluish light from the TV in the depth, which falls on the walls and on the faces. KAROLINA, a young woman of 19 (the same young woman as in the attached Karolina images, same face): long dark-brown hair worn loose behind her shoulders with side-swept bangs; an olive-green open shirt-jacket with two chest pockets, sleeves rolled up to mid-forearm; a cream V-neck T-shirt; light-cream trousers; light-grey sneakers. Her olive jacket is clearly separated from the olive armchair by her cream top and her dark hair. KAROLINA'S PHONE (the same phone in every image of the series): a plain slim smartphone with a smooth unmarked light-blue back, a rose-copper (pinkish-copper) metal frame around the edges and a dark screen with a thin bezel. SHOT (START FRAME): medium shot of Karolina like a waist-up shot but from slightly higher, so that both her hands and the glowing phone are clearly visible; three-quarter view, her face turned to frame-LEFT. She looks at the phone screen held in BOTH hands at chest height, her right thumb resting just above the screen. The screen glows and is turned at an angle away from the camera, unreadable. Background: the right part of the attached room image, out of focus. RULES: EXACTLY ONE person in the whole frame, Karolina, she appears exactly once; she is alone in the frame. She sits upright and still, mouth closed, lips together. The foreground is clear. Five fingers on each visible hand. The window glass shows only the dark night. Sides are FRAME-left / FRAME-right (the viewer's left and right). Bodies rest solidly on the furniture. The passage at the right edge is dark and empty. Every screen, page and cover is blank or blurred and unreadable. Static camera, sharp image. FIDELITY: colours and light exactly as in the attached location image (same warmth, same contrast, same direction of light); one clean version of the picture, every edge painted through; only what is described here; the framing exactly as described in SHOT, a framing of its own, different from the other images of this sequence unless SHOT says that it repeats one.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, subtitles, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, twin, bowing, head bow, reflection of a person, motion blur, mask leftovers, grey outline, extra person, third person in the room, person in the doorway, open door, extra chair, open mouth, standing person, second woman, shoulder in the foreground, readable phone screen, faces on the screen, tears, looking at the camera, pointing
```

#### Blok 9 — Scena 12, UJ16-09 — „Karolina.” (okno Marty) — **ZALEŻNE OD S12-D1, S12-D2**

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | plan średni zbliżony Marty (od pasa, oparcie kanapy, dłonie na kolanach) |
| Kamera / kąt | statyczna; tło lampa i zasłona, nieostre |
| Kto w kadrze i co robi | Marta patrzy w prawo kadru na córkę, dłonie na kolanach |
| Liczba osób na klatce startowej | 1 |
| Emocja | spokój, stanowczość |
| Czy mówi w tym ujęciu | tak, od 1,50 s — na klatce startowej usta zamknięte |
| Ciągłość | — |
| Dołącz (obrazy z repo) | `media/referencje/postacie/MARTA_38_3_4_prawo.jpg`; `media/referencje/postacie/MARTA_38_glowny.jpg`; wynik bloku B1 `E01_SC12_BAZA_salon_widok_E*.png` (tło) |
| Plik wyniku | `E01_SC12_UJ16-09_start.png` (teraz: `E01_SC12_UJ16-09_start_DOMYSLNY.png`) |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame edge to edge. TIME AND LIGHT: present day, Warsaw, evening, dark night outside the window. Warm, golden, saturated light from the table lamp with a cream shade by the window at frame-left is the main light; it is crossed by a cold, flickering bluish light from the TV in the depth, which falls on the walls and on the faces. MARTA, a woman of 38 (the same woman as in the attached Marta images, same face): dark-brown hair tied low in a loose bun with a few strands by the face; a dark-graphite, almost black, loose zip-up sweatshirt jacket with a stand-up collar, zipper half open, a dark-navy T-shirt under it; dark straight trousers; bare hands and neck, plain. SHOT (START FRAME): medium close shot of Marta from the waist up, wider than her close-ups: the burgundy sofa backrest and her hands resting on her knees are visible; three-quarter view, her face turned to frame-RIGHT; she looks to frame-right at her daughter outside the frame, calm and certain. Background: the lamp with the cream shade and the curtain from the left part of the attached room image, out of focus. RULES: EXACTLY ONE person in the whole frame, Marta, she appears exactly once; she is alone in the frame. She sits upright and still, mouth closed, lips together. The foreground is clear. Five fingers on each visible hand. The window glass shows only the dark night. Sides are FRAME-left / FRAME-right (the viewer's left and right). Bodies rest solidly on the furniture. The passage at the right edge is dark and empty. Every screen, page and cover is blank or blurred and unreadable. Static camera, sharp image. FIDELITY: colours and light exactly as in the attached location image (same warmth, same contrast, same direction of light); one clean version of the picture, every edge painted through; only what is described here; the framing exactly as described in SHOT, a framing of its own, different from the other images of this sequence unless SHOT says that it repeats one.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, subtitles, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, twin, bowing, head bow, reflection of a person, motion blur, mask leftovers, grey outline, extra person, third person in the room, person in the doorway, open door, extra chair, open mouth, standing person, second woman, shoulder in the foreground, reaching hand, smile, looking at the camera
```

#### Blok 10 — Scena 12, UJ16-10 — „Co?” (okno Karoliny) — **ZALEŻNE OD S12-D1, S12-D2**

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | zbliżenie Karoliny jak UJ16-04 (powtórzenie kadru dozwolone kartą) |
| Kamera / kąt | statyczna; tło jak UJ16-02 |
| Kto w kadrze i co robi | Karolina, wzrok w dół na telefon pod dolną krawędzią |
| Liczba osób na klatce startowej | 1 |
| Emocja | — |
| Czy mówi w tym ujęciu | tak, od 1,50 s — na klatce startowej usta zamknięte |
| Ciągłość | telefon poza kadrem |
| Dołącz (obrazy z repo) | wynik bloku 4 `E01_SC12_UJ16-04_start*.png` (ten sam kadr); `media/referencje/postacie/KAROLINA_19_3_4_lewo.jpg`; `media/referencje/postacie/KAROLINA_19_glowny.jpg` |
| Plik wyniku | `E01_SC12_UJ16-10_start.png` (teraz: `E01_SC12_UJ16-10_start_DOMYSLNY.png`) |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame edge to edge. TIME AND LIGHT: present day, Warsaw, evening, dark night outside the window. Warm, golden, saturated light from the table lamp with a cream shade by the window at frame-left is the main light; it is crossed by a cold, flickering bluish light from the TV in the depth, which falls on the walls and on the faces. KAROLINA, a young woman of 19 (the same young woman as in the attached Karolina images, same face): long dark-brown hair worn loose behind her shoulders with side-swept bangs; an olive-green open shirt-jacket with two chest pockets, sleeves rolled up to mid-forearm; a cream V-neck T-shirt; light-cream trousers; light-grey sneakers. Her olive jacket is clearly separated from the olive armchair by her cream top and her dark hair. SHOT (START FRAME): close-up of Karolina from the chest up; this shot repeats exactly the framing of the attached close-up of Karolina (allowed by the shot card). Three-quarter view, her face turned to frame-LEFT; her eyes lowered toward the phone in her hands below the bottom edge of the frame. Background: light wall and dark empty passage, out of focus. RULES: EXACTLY ONE person in the whole frame, Karolina, she appears exactly once; she is alone in the frame. She sits upright and still, mouth closed, lips together. The foreground is clear. Five fingers on each visible hand. The window glass shows only the dark night. Sides are FRAME-left / FRAME-right (the viewer's left and right). Bodies rest solidly on the furniture. The passage at the right edge is dark and empty. Every screen, page and cover is blank or blurred and unreadable. Static camera, sharp image. FIDELITY: colours and light exactly as in the attached location image (same warmth, same contrast, same direction of light); one clean version of the picture, every edge painted through; only what is described here; the framing exactly as described in SHOT, a framing of its own, different from the other images of this sequence unless SHOT says that it repeats one.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, subtitles, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, twin, bowing, head bow, reflection of a person, motion blur, mask leftovers, grey outline, extra person, third person in the room, person in the doorway, open door, extra chair, open mouth, standing person, second woman, shoulder in the foreground, tears, looking at the camera
```

#### Blok 11 — Scena 12, UJ16-11 — „Jedz.” (okno Marty) — **ZALEŻNE OD S12-D1, S12-D2**

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | zbliżenie Marty jak UJ16-05 (powtórzenie kadru dozwolone kartą) |
| Kamera / kąt | statyczna; tło lampa i zasłona |
| Kto w kadrze i co robi | Marta patrzy w prawo kadru na córkę |
| Liczba osób na klatce startowej | 1 |
| Emocja | krótko, stanowczo |
| Czy mówi w tym ujęciu | tak, od 1,50 s — na klatce startowej usta zamknięte |
| Ciągłość | — |
| Dołącz (obrazy z repo) | wynik bloku 5 `E01_SC12_UJ16-05_start*.png` (ten sam kadr); `media/referencje/postacie/MARTA_38_3_4_prawo.jpg`; `media/referencje/postacie/MARTA_38_glowny.jpg` |
| Plik wyniku | `E01_SC12_UJ16-11_start.png` (teraz: `E01_SC12_UJ16-11_start_DOMYSLNY.png`) |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame edge to edge. TIME AND LIGHT: present day, Warsaw, evening, dark night outside the window. Warm, golden, saturated light from the table lamp with a cream shade by the window at frame-left is the main light; it is crossed by a cold, flickering bluish light from the TV in the depth, which falls on the walls and on the faces. MARTA, a woman of 38 (the same woman as in the attached Marta images, same face): dark-brown hair tied low in a loose bun with a few strands by the face; a dark-graphite, almost black, loose zip-up sweatshirt jacket with a stand-up collar, zipper half open, a dark-navy T-shirt under it; dark straight trousers; bare hands and neck, plain. SHOT (START FRAME): close-up of Marta from the chest up; this shot repeats exactly the framing of the attached close-up of Marta (allowed by the shot card). Three-quarter view, her face turned to frame-RIGHT; she looks to frame-right at her daughter outside the frame. Background: lamp, curtain and dark window, out of focus. RULES: EXACTLY ONE person in the whole frame, Marta, she appears exactly once; she is alone in the frame. She sits upright and still, mouth closed, lips together. The foreground is clear. Five fingers on each visible hand. The window glass shows only the dark night. Sides are FRAME-left / FRAME-right (the viewer's left and right). Bodies rest solidly on the furniture. The passage at the right edge is dark and empty. Every screen, page and cover is blank or blurred and unreadable. Static camera, sharp image. FIDELITY: colours and light exactly as in the attached location image (same warmth, same contrast, same direction of light); one clean version of the picture, every edge painted through; only what is described here; the framing exactly as described in SHOT, a framing of its own, different from the other images of this sequence unless SHOT says that it repeats one.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, subtitles, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, twin, bowing, head bow, reflection of a person, motion blur, mask leftovers, grey outline, extra person, third person in the room, person in the doorway, open door, extra chair, open mouth, standing person, second woman, shoulder in the foreground, pointing finger, smile, looking at the camera
```

#### Blok 12 — Scena 12, UJ16-12 — talerz nietknięty od pół godziny (insert) — **ZALEŻNE OD S12-D1, S12-D2**

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | zbliżenie talerza na stoliku, kamera tuż nad blatem |
| Kamera / kąt | statyczna, nisko, z przodu stolika (od strony kamery planu szerokiego) |
| Kto w kadrze i co robi | nikt |
| Liczba osób na klatce startowej | 0 |
| Emocja | — |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | talerz pełny, widelec obok z prawej; tylko migotanie światła TV na blacie |
| Dołącz (obrazy z repo) | wynik bloku B1 `E01_SC12_BAZA_salon_widok_E*.png` |
| Plik wyniku | `E01_SC12_UJ16-12_start.png` (teraz: `E01_SC12_UJ16-12_start_DOMYSLNY.png`) |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame edge to edge. TIME AND LIGHT: present day, Warsaw, evening, dark night outside the window. Warm, golden, saturated light from the table lamp with a cream shade by the window at frame-left is the main light; it is crossed by a cold, flickering bluish light from the TV in the depth, which falls on the walls and on the furniture. ON THE COFFEE TABLE (exact counts): exactly ONE plate full of untouched home-cooked dinner, gone cold, standing at the table edge nearer the armchair; exactly ONE fork lying on the bare table beside the plate, on its frame-RIGHT side; exactly ONE dark closed book lying flat on the table; these are the only objects on the table. SHOT (START FRAME): close shot of the plate on the coffee table of the attached room image, the camera low, just above the table top, at the front of the table (the side of the wide-shot camera); the plate in the centre of the frame, the fork lying beside it on its frame-RIGHT side; background: the out-of-focus olive edge of the armchair and the red rug. The food is cold and untouched. Flickering cold TV light on the table top. RULES: the frame shows only the objects described; it is unoccupied. The foreground is clear. The window glass shows only the dark night. Sides are FRAME-left / FRAME-right (the viewer's left and right). Bodies rest solidly on the furniture. The passage at the right edge is dark and empty. Every screen, page and cover is blank or blurred and unreadable. Static camera, sharp image. FIDELITY: colours and light exactly as in the attached location image (same warmth, same contrast, same direction of light); one clean version of the picture, every edge painted through; only what is described here; the framing exactly as described in SHOT, a framing of its own, different from the other images of this sequence unless SHOT says that it repeats one.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, subtitles, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, twin, bowing, head bow, reflection of a person, motion blur, mask leftovers, grey outline, people, person, hands, fingers, empty plate, half-eaten food, leftovers, fork on the plate, steam
```

#### Blok 13 — Scena 12, UJ16-13 — Karolina bierze widelec (insert) — **ZALEŻNE OD S12-D1, S12-D2**

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | ten sam talerz z bliska, kamera wyżej i bardziej od strony fotela niż UJ16-12 |
| Kamera / kąt | statyczna, inny kąt niż UJ16-12, ten sam bok osi |
| Kto w kadrze i co robi | na klatce startowej nikt (prawa dłoń wchodzi w klipie od prawej górnej krawędzi) |
| Liczba osób na klatce startowej | 0 (dłoń dopiero w klipie) |
| Emocja | — |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | start = koniec UJ16-12: talerz pełny, widelec obok z prawej |
| Dołącz (obrazy z repo) | wynik bloku 12 `E01_SC12_UJ16-12_start*.png`; wynik bloku B1 `E01_SC12_BAZA_salon_widok_E*.png` |
| Plik wyniku | `E01_SC12_UJ16-13_start.png` (teraz: `E01_SC12_UJ16-13_start_DOMYSLNY.png`) |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame edge to edge. TIME AND LIGHT: present day, Warsaw, evening, dark night outside the window. Warm, golden, saturated light from the table lamp with a cream shade by the window at frame-left is the main light; it is crossed by a cold, flickering bluish light from the TV in the depth, which falls on the walls and on the furniture. ON THE COFFEE TABLE (exact counts): exactly ONE plate full of untouched home-cooked dinner, gone cold, standing at the table edge nearer the armchair; exactly ONE fork lying on the bare table beside the plate, on its frame-RIGHT side; exactly ONE dark closed book lying flat on the table; these are the only objects on the table. SHOT (START FRAME): close shot of the same plate and fork as in the attached insert, but the camera is a bit higher and more from the side of the armchair (a different angle, the same side of the room). The fork lies on the table beside the plate on its frame-RIGHT side. The upper-right edge of the frame, toward the armchair, stays clear for later action. Flickering cold TV light on the table top. RULES: the frame shows only the objects described; it is unoccupied. The foreground is clear. The window glass shows only the dark night. Sides are FRAME-left / FRAME-right (the viewer's left and right). Bodies rest solidly on the furniture. The passage at the right edge is dark and empty. Every screen, page and cover is blank or blurred and unreadable. Static camera, sharp image. FIDELITY: colours and light exactly as in the attached location image (same warmth, same contrast, same direction of light); one clean version of the picture, every edge painted through; only what is described here; the framing exactly as described in SHOT, a framing of its own, different from the other images of this sequence unless SHOT says that it repeats one.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, subtitles, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, twin, bowing, head bow, reflection of a person, motion blur, mask leftovers, grey outline, people, person, hands, fingers, forearm, sleeve, face, phone, empty plate, half-eaten food, fork on the plate, steam, two forks
```

#### Blok 14 — Scena 12, UJ16-14 — „Telewizor gada. Marta słucha.” (koniec sceny) — **ZALEŻNE OD S12-D1, S12-D2, D-T7-7**

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | plan szeroki jak UJ16-01 (klamra, kadr powtórzony wg karty) |
| Kamera / kąt | statyczna, kadr B1 / UJ16-01 |
| Kto w kadrze i co robi | Marta w profilu w prawo słucha TV; Karolina z widelcem uniesionym nad talerzem (PRAWA dłoń), telefon w LEWEJ dłoni na kolanach |
| Liczba osób na klatce startowej | 2 (+ rozmyty obraz prezentera na ekranie TV) |
| Emocja | bezruch |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | widelec w prawej dłoni bez jedzenia; talerz pełny; telefon w lewej dłoni na kolanach |
| Dołącz (obrazy z repo) | wynik bloku 1 `E01_SC12_UJ16-01_start*.png` (ten sam kadr); wynik bloku B1 `E01_SC12_BAZA_salon_widok_E*.png`; `media/referencje/postacie/KAROLINA_19_3_4_lewo.jpg`; `media/referencje/postacie/MARTA_38_profil_prawo.jpg` |
| Plik wyniku | `E01_SC12_UJ16-14_start.png` (teraz: `E01_SC12_UJ16-14_start_DOMYSLNY.png`) |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame edge to edge. TIME AND LIGHT: present day, Warsaw, evening, dark night outside the window. Warm, golden, saturated light from the table lamp with a cream shade by the window at frame-left is the main light; it is crossed by a cold, flickering bluish light from the TV in the depth, which falls on the walls and on the faces. THE ROOM (Marta's living room; the layout is fixed for the whole scene, exactly as in the attached room image): at the LEFT wall a window with a dark night pane, beige curtains drawn to the sides, a white radiator under it; in front of the window a small round table with a lamp with a cream shade, switched on; behind the lamp a bookshelf with books and a potted plant; in the LEFT foreground a burgundy velour sofa with an olive cushion, its backrest diagonal to the camera; in the middle a low wooden coffee table on a red patterned rug; in the depth in the middle a low wooden TV cabinet with a TV set, switched on; in the RIGHT part, in the depth, an olive velour armchair turned diagonally toward the sofa; at the RIGHT edge a dark, empty passage to the rest of the flat (a doorless passage). The room door is behind the camera and closed. ON THE COFFEE TABLE (exact counts): exactly ONE plate full of untouched home-cooked dinner, gone cold, standing at the table edge nearer the armchair; exactly ONE fork lying on the bare table beside the plate, on its frame-RIGHT side; exactly ONE dark closed book lying flat on the table; these are the only objects on the table. ON THE TV SCREEN: a small, soft, blurred picture of a TV news presenter at a desk and a plain dark band along the lower edge of the picture; the picture is too blurred to read anything; the presenter exists only as this picture on the screen. MARTA, a woman of 38 (the same woman as in the attached Marta images, same face): dark-brown hair tied low in a loose bun with a few strands by the face; a dark-graphite, almost black, loose zip-up sweatshirt jacket with a stand-up collar, zipper half open, a dark-navy T-shirt under it; dark straight trousers; bare hands and neck, plain. KAROLINA, a young woman of 19 (the same young woman as in the attached Karolina images, same face): long dark-brown hair worn loose behind her shoulders with side-swept bangs; an olive-green open shirt-jacket with two chest pockets, sleeves rolled up to mid-forearm; a cream V-neck T-shirt; light-cream trousers; light-grey sneakers. Her olive jacket is clearly separated from the olive armchair by her cream top and her dark hair. KAROLINA'S PHONE (the same phone in every image of the series): a plain slim smartphone with a smooth unmarked light-blue back, a rose-copper (pinkish-copper) metal frame around the edges and a dark screen with a thin bezel. CAMERA: exactly the view of the attached wide shot, static. SHOT (START FRAME): the same wide shot as the attached wide shot (a repeat allowed by the shot card). Marta on the sofa in the LEFT half, head in profile turned to frame-RIGHT, she looks at the TV and listens; her hands on her knees. Karolina in the armchair in the RIGHT part leans slightly toward the coffee table; her RIGHT hand holds the fork raised a few centimetres above the plate, the fork clean; her eyes on the plate; her LEFT hand holds the phone resting on her knees, its screen dark. The plate is full and untouched. RULES: EXACTLY TWO people in the whole frame, Marta and Karolina, each appears exactly once (the TV presenter is only a tiny blurred picture on the screen). Both sit upright and still, mouths closed, lips together. The only seats are the sofa and the one armchair described. The foreground is clear. Five fingers on each visible hand. The window glass shows only the dark night. Sides are FRAME-left / FRAME-right (the viewer's left and right). Bodies rest solidly on the furniture. The passage at the right edge is dark and empty. Every screen, page and cover is blank or blurred and unreadable. Static camera, sharp image. FIDELITY: colours and light exactly as in the attached location image (same warmth, same contrast, same direction of light); one clean version of the picture, every edge painted through; only what is described here; the framing exactly as described in SHOT, a framing of its own, different from the other images of this sequence unless SHOT says that it repeats one.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, subtitles, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, twin, bowing, head bow, reflection of a person, motion blur, mask leftovers, grey outline, extra person, third person in the room, person in the doorway, open door, extra chair, open mouth, standing person, empty plate, half-eaten food, food on the fork, eating, steam, readable TV picture, phone at the ear, two forks, crying
```

### Krok 0 T−5 — obrazy bazowe studia (karta T−5 sek. 5 krok 1)

#### Blok BT1 — T−5: studio M08 widok główny z krzesłem za biurkiem (karta T−5 sek. 5 krok 1, A0.3 pkt 2) — **NIEZALEŻNE**

- **Plik wyniku:** `E01_T05_BAZA_studio_glowny_krzeslo.png` (teraz: `E01_T05_BAZA_studio_glowny_krzeslo.png`)
- **Dołącz:** `media/referencje/miejsca/M08_STUDIO_TV_INFORMACYJNE_glowny.jpg`; `media/wstawkaT10/klatki/T10-04_start_v4.jpg` (TYLKO wygląd krzesła)

```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame edge to edge. TIME AND LIGHT: present day, a TV news studio: cold, hard, professional light from three rectangular white light panels above, navy and blue tones exactly as in the attached studio image; the rest of the studio dark. TASK: edit the first attached image (studio M08, main view) and keep everything else exactly as it is (camera position and framing, tripod camera at the lower left, desk shape and position, video wall, truss, light panels, floor, colours, light, drawing style). Add ONLY one object: exactly ONE dark office chair with a backrest standing behind the middle of the desk, its backrest visible above the desk top, the same chair as in the second attached image (use the second image only for the look of the chair). The desk top is bare. The studio is unoccupied; the tripod camera is unattended. The video wall shows only the blue triangles and lines. Static camera, sharp image. FIDELITY: colours and light exactly as in the attached location image (same warmth, same contrast, same direction of light); one clean version of the picture, every edge painted through; only what is described here; the camera position and framing exactly as in the first attached image.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, subtitles, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, twin, bowing, head bow, reflection of a person, motion blur, mask leftovers, grey outline, people, person, presenter, camera operator, papers on the desk, second chair, lower-third bar, ticker, channel logo, map, flag
```

#### Blok BT2 — T−5: studio M08 widok N (oś kamery 1) z krzesłem za biurkiem (karta T−5 sek. 5 krok 1, A0.3 pkt 2) — **NIEZALEŻNE**

- **Plik wyniku:** `E01_T05_BAZA_studio_widok_N_krzeslo.png` (teraz: `E01_T05_BAZA_studio_widok_N_krzeslo.png`)
- **Dołącz:** `media/referencje/miejsca/M08_STUDIO_TV_INFORMACYJNE_widok_N.jpg`; `media/wstawkaT10/klatki/T10-04_start_v4.jpg` (TYLKO wygląd krzesła)

```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame edge to edge. TIME AND LIGHT: present day, a TV news studio: cold, hard, professional light from three rectangular white light panels above, navy and blue tones exactly as in the attached studio image; the rest of the studio dark. TASK: edit the first attached image (studio M08, straight-on view of the desk) and keep everything else exactly as it is (camera position and framing, desk, video wall, truss, light panels, floor, colours, light, drawing style). Add ONLY one object: exactly ONE dark office chair with a backrest standing behind the middle of the desk, its backrest visible above the desk top, the same chair as in the second attached image (use the second image only for the look of the chair). The desk top is bare. The studio is unoccupied. The video wall shows only the blue triangles and lines. Static camera, sharp image. FIDELITY: colours and light exactly as in the attached location image (same warmth, same contrast, same direction of light); one clean version of the picture, every edge painted through; only what is described here; the camera position and framing exactly as in the first attached image.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, subtitles, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, twin, bowing, head bow, reflection of a person, motion blur, mask leftovers, grey outline, people, person, presenter, camera operator, papers on the desk, second chair, lower-third bar, ticker, channel logo, map, flag
```

### Wstawka T−5 — studio i telefon Karoliny (UJ14-01…06/07)

#### Blok 15 — Wstawka T−5, UJ14-01 — studio, Epidemiolog przy biurku, przed wypowiedzią (bez mowy) — **NIEZALEŻNE**

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Plan | plan ogólny studia (widok główny, kadr BT1) |
| Kamera / kąt | statyczna, wysokość oczu; statyw w lewym dolnym rogu |
| Kto w kadrze i co robi | Epidemiolog siedzi za środkiem biurka, 3/4 w prawo kadru, dłonie płasko na blacie, wzrok w blat |
| Liczba osób na klatce startowej | 1 (nikt przy kamerze na statywie) |
| Emocja | zmęczenie |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | blat pusty; krzesło za nią; ściana wideo bez treści |
| Dołącz (obrazy z repo) | wynik bloku BT1 `E01_T05_BAZA_studio_glowny_krzeslo.png`; `media/referencje/postacie/EPIDEMIOLOG_50_3_4_prawo.jpg`; `media/referencje/postacie/EPIDEMIOLOG_50_glowny.jpg` |
| Plik wyniku | `E01_T05_UJ14-01_start.png` (teraz: `E01_T05_UJ14-01_start.png`) |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame edge to edge. TIME AND LIGHT: present day, a TV news studio: cold, hard, professional light from three rectangular white light panels above, navy and blue tones exactly as in the attached studio image; the rest of the studio dark. THE STUDIO (the same studio as in the attached images; keep its design): a dark studio with black walls and a lighting truss; at the top three rectangular panels of cold white light; at the back a large video wall with blue abstract triangles and thin white lines only; in front of it, across the studio, a long news desk with a white top and a navy front in a silver frame; behind the middle of the desk exactly ONE dark office chair with a backrest; a glossy dark-grey floor with a few cables; at the front-left of the desk a studio camera on a tripod, unattended. The desk top is bare. THE EPIDEMIOLOGIST, a woman of about 50 (the same woman as in the attached epidemiologist images, same face): a tired face with fine wrinkles, bare skin; dark-brown jaw-length layered hair, slightly tousled, with a distinct grey streak at the temple; brown eyes; a navy-graphite blazer worn open over a grey crew-neck T-shirt; dark-grey trousers; black flat shoes hidden under the desk; her collar and ears are bare and plain. CAMERA: the view of the attached studio image (BT1), static, at eye height. SHOT (START FRAME): wide shot of the studio exactly as in the attached studio image: the tripod camera in the lower-left corner, the desk in the middle-right part, the video wall behind it, three light panels at the top. The epidemiologist already sits on the chair behind the middle of the desk, about one fifth of the frame height (from the waist up above the desk top), her back to the video wall, in three-quarter view turned to frame-RIGHT; both hands lie flat on the desk; her eyes are lowered to the desk top, heavy eyelids. RULES: EXACTLY ONE person in the whole studio, the epidemiologist, she appears exactly once; the tripod camera is unattended; the foreground is clear. She sits upright and still on the chair, mouth closed, lips together. Five fingers on each visible hand. The video wall shows only the blue triangles and lines. Sides are FRAME-left / FRAME-right (the viewer's left and right). Static camera, sharp image. FIDELITY: colours and light exactly as in the attached location image (same warmth, same contrast, same direction of light); one clean version of the picture, every edge painted through; only what is described here; the framing exactly as described in SHOT, a framing of its own, different from the other images of this sequence unless SHOT says that it repeats one.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, subtitles, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, twin, bowing, head bow, reflection of a person, motion blur, mask leftovers, grey outline, camera operator, second woman, presenter, microphone, earpiece, jewellery, lower-third bar, ticker, channel logo, map, flag, papers on the desk, glasses, open mouth, standing, extra person
```

#### Blok 16 — Wstawka T−5, UJ14-02 — „Śmiertelność u mężczyzn…” (okno Epidemiolog) — **NIEZALEŻNE**

| Pole | Wartość |
|---|---|
| Czas klipu | 8 s |
| Plan | plan średni na wprost (od pasa), kadr BT2 |
| Kamera / kąt | statyczna, na wprost biurka, bez najazdu |
| Kto w kadrze i co robi | Epidemiolog centralnie, patrzy prosto w obiektyw, dłonie na blacie u dolnej krawędzi |
| Liczba osób na klatce startowej | 1 |
| Emocja | sucho, zmęczenie |
| Czy mówi w tym ujęciu | tak, od 1,50 s — na klatce startowej usta zamknięte |
| Ciągłość | jak koniec UJ14-01, ale wzrok już w obiektywie |
| Dołącz (obrazy z repo) | wynik bloku BT2 `E01_T05_BAZA_studio_widok_N_krzeslo.png`; `media/referencje/postacie/EPIDEMIOLOG_50_glowny.jpg` |
| Plik wyniku | `E01_T05_UJ14-02_start.png` (teraz: `E01_T05_UJ14-02_start.png`) |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame edge to edge. TIME AND LIGHT: present day, a TV news studio: cold, hard, professional light from three rectangular white light panels above, navy and blue tones exactly as in the attached studio image; the rest of the studio dark. THE STUDIO (the same studio as in the attached images; keep its design): a dark studio with black walls and a lighting truss; at the top three rectangular panels of cold white light; at the back a large video wall with blue abstract triangles and thin white lines only; in front of it, across the studio, a long news desk with a white top and a navy front in a silver frame; behind the middle of the desk exactly ONE dark office chair with a backrest; a glossy dark-grey floor with a few cables; at the front-left of the desk a studio camera on a tripod, unattended. The desk top is bare. THE EPIDEMIOLOGIST, a woman of about 50 (the same woman as in the attached epidemiologist images, same face): a tired face with fine wrinkles, bare skin; dark-brown jaw-length layered hair, slightly tousled, with a distinct grey streak at the temple; brown eyes; a navy-graphite blazer worn open over a grey crew-neck T-shirt; dark-grey trousers; black flat shoes hidden under the desk; her collar and ears are bare and plain. CAMERA: the straight-on view of the attached studio image (BT2), static. SHOT (START FRAME): medium shot, straight on: the epidemiologist in the centre of the frame from the waist up (head, shoulders, upper torso), the front edge of the desk and her hands resting on it at the bottom edge of the frame; the video wall behind her slightly out of focus. She looks straight into the lens, head level, mouth closed. A different framing from the wide shot of this studio. RULES: EXACTLY ONE person in the whole studio, the epidemiologist, she appears exactly once; the tripod camera is unattended; the foreground is clear. She sits upright and still on the chair, mouth closed, lips together. Five fingers on each visible hand. The video wall shows only the blue triangles and lines. Sides are FRAME-left / FRAME-right (the viewer's left and right). Static camera, sharp image. FIDELITY: colours and light exactly as in the attached location image (same warmth, same contrast, same direction of light); one clean version of the picture, every edge painted through; only what is described here; the framing exactly as described in SHOT, a framing of its own, different from the other images of this sequence unless SHOT says that it repeats one.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, subtitles, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, twin, bowing, head bow, reflection of a person, motion blur, mask leftovers, grey outline, camera operator, second woman, presenter, microphone, earpiece, jewellery, lower-third bar, ticker, channel logo, map, flag, papers on the desk, glasses, open mouth, standing, extra person, hand gestures
```

#### Blok 17 — Wstawka T−5, UJ14-03 — „Wirus rozpoznaje sekwencję chromosomu Y…” (okno Epidemiolog) — **ZALEŻNE OD T5-D3**

| Pole | Wartość |
|---|---|
| Czas klipu | 8 s |
| Plan | zbliżenie (głowa i barki), na wprost |
| Kamera / kąt | statyczna, oś kamery 1 (T5-D3), bez najazdu |
| Kto w kadrze i co robi | Epidemiolog patrzy w obiektyw |
| Liczba osób na klatce startowej | 1 |
| Emocja | spokój, sucho |
| Czy mówi w tym ujęciu | tak, od 1,00 s — na klatce startowej usta zamknięte |
| Ciągłość | ten sam wyraz twarzy co na końcu UJ14-02; dłonie i blat poza kadrem |
| Dołącz (obrazy z repo) | wynik bloku 16 `E01_T05_UJ14-02_start*.png`; `media/referencje/postacie/EPIDEMIOLOG_50_glowny.jpg` |
| Plik wyniku | `E01_T05_UJ14-03_start.png` (teraz: `E01_T05_UJ14-03_start_DOMYSLNY.png`) |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame edge to edge. TIME AND LIGHT: present day, a TV news studio: cold, hard, professional light from three rectangular white light panels above, navy and blue tones exactly as in the attached studio image; the rest of the studio dark. THE EPIDEMIOLOGIST, a woman of about 50 (the same woman as in the attached epidemiologist images, same face): a tired face with fine wrinkles, bare skin; dark-brown jaw-length layered hair, slightly tousled, with a distinct grey streak at the temple; brown eyes; a navy-graphite blazer worn open over a grey crew-neck T-shirt; dark-grey trousers; black flat shoes hidden under the desk; her collar and ears are bare and plain. CAMERA: on the axis of studio camera 1, the same direction as the attached medium shot, static. SHOT (START FRAME): close-up, straight on: head and shoulders, her face about half of the frame height; background: the blue video wall of the studio, out of focus; her hands and the desk are below the frame. She looks straight into the lens with the same expression as in the attached medium shot, mouth closed, face still. Clearly closer than the attached medium shot. RULES: EXACTLY ONE person in the whole studio, the epidemiologist, she appears exactly once; the tripod camera is unattended; the foreground is clear. She sits upright and still on the chair, mouth closed, lips together. Five fingers on each visible hand. The video wall shows only the blue triangles and lines. Sides are FRAME-left / FRAME-right (the viewer's left and right). Static camera, sharp image. FIDELITY: colours and light exactly as in the attached location image (same warmth, same contrast, same direction of light); one clean version of the picture, every edge painted through; only what is described here; the framing exactly as described in SHOT, a framing of its own, different from the other images of this sequence unless SHOT says that it repeats one.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, subtitles, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, twin, bowing, head bow, reflection of a person, motion blur, mask leftovers, grey outline, camera operator, second woman, presenter, microphone, earpiece, jewellery, lower-third bar, ticker, channel logo, map, flag, papers on the desk, glasses, open mouth, standing, extra person, smile, tears, nodding
```

#### Blok 18 — Wstawka T−5, UJ14-04 — cisza w studiu (bez mowy) — **NIEZALEŻNE**

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Plan | plan ogólny jak UJ14-01 (ten sam kadr — wymaga tego karta) |
| Kamera / kąt | statyczna, kadr BT1 / UJ14-01 |
| Kto w kadrze i co robi | Epidemiolog siedzi za środkiem biurka, 3/4 w prawo, wzrok w prawo kadru (kamera 1 poza kadrem) |
| Liczba osób na klatce startowej | 1 |
| Emocja | cisza |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | jak UJ14-01, tylko wzrok skierowany na kamerę 1 |
| Dołącz (obrazy z repo) | wynik bloku 15 `E01_T05_UJ14-01_start.png` (ten sam kadr); wynik bloku BT1 `E01_T05_BAZA_studio_glowny_krzeslo.png`; `media/referencje/postacie/EPIDEMIOLOG_50_3_4_prawo.jpg`; `media/referencje/postacie/EPIDEMIOLOG_50_glowny.jpg` |
| Plik wyniku | `E01_T05_UJ14-04_start.png` (teraz: `E01_T05_UJ14-04_start.png`) |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame edge to edge. TIME AND LIGHT: present day, a TV news studio: cold, hard, professional light from three rectangular white light panels above, navy and blue tones exactly as in the attached studio image; the rest of the studio dark. THE STUDIO (the same studio as in the attached images; keep its design): a dark studio with black walls and a lighting truss; at the top three rectangular panels of cold white light; at the back a large video wall with blue abstract triangles and thin white lines only; in front of it, across the studio, a long news desk with a white top and a navy front in a silver frame; behind the middle of the desk exactly ONE dark office chair with a backrest; a glossy dark-grey floor with a few cables; at the front-left of the desk a studio camera on a tripod, unattended. The desk top is bare. THE EPIDEMIOLOGIST, a woman of about 50 (the same woman as in the attached epidemiologist images, same face): a tired face with fine wrinkles, bare skin; dark-brown jaw-length layered hair, slightly tousled, with a distinct grey streak at the temple; brown eyes; a navy-graphite blazer worn open over a grey crew-neck T-shirt; dark-grey trousers; black flat shoes hidden under the desk; her collar and ears are bare and plain. CAMERA: exactly the view of the attached wide shot of the studio, static. SHOT (START FRAME): the same wide shot as the attached wide shot (a repeat required by the shot card); change only her gaze. The epidemiologist sits on the chair behind the middle of the desk in three-quarter view turned to frame-RIGHT, both hands flat on the desk, her eyes directed to frame-right, at studio camera 1 outside the frame, mouth closed. RULES: EXACTLY ONE person in the whole studio, the epidemiologist, she appears exactly once; the tripod camera is unattended; the foreground is clear. She sits upright and still on the chair, mouth closed, lips together. Five fingers on each visible hand. The video wall shows only the blue triangles and lines. Sides are FRAME-left / FRAME-right (the viewer's left and right). Static camera, sharp image. FIDELITY: colours and light exactly as in the attached location image (same warmth, same contrast, same direction of light); one clean version of the picture, every edge painted through; only what is described here; the framing exactly as described in SHOT, a framing of its own, different from the other images of this sequence unless SHOT says that it repeats one.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, subtitles, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, twin, bowing, head bow, reflection of a person, motion blur, mask leftovers, grey outline, camera operator, second woman, presenter, microphone, earpiece, jewellery, lower-third bar, ticker, channel logo, map, flag, papers on the desk, glasses, open mouth, standing, extra person, cough
```

#### Blok 19 — Wstawka T−5, UJ14-05 — telefon Karoliny: wiadomość od Michała, wybiera numer (insert) — **ZALEŻNE OD T5-D4, T5-D5, D-T7-7**

| Pole | Wartość |
|---|---|
| Czas klipu | 8 s |
| Plan | insert: ekran telefonu wypełnia większość kadru |
| Kamera / kąt | statyczna, przed ekranem; pierwszy plan wolny |
| Kto w kadrze i co robi | tylko LEWA dłoń Karoliny (od nadgarstka) z telefonem (karta T−5 A0.3 pkt 2, F1 r1) |
| Liczba osób na klatce startowej | 1 (tylko lewa dłoń) |
| Emocja | — |
| Czy mówi w tym ujęciu | nie |
| Ciągłość | telefon w LEWEJ dłoni (jak od UJ16-13 w sc. 12), nieruchomy; ekran jasny z pustym układem czatu (tekst T01, „Michał”, 09:47 — montaż) |
| Dołącz (obrazy z repo) | `media/referencje/postacie/KAROLINA_19_glowny.jpg`; `media/referencje/postacie/KAROLINA_19_3_4_lewo.jpg`; `media/referencje/miejsca/M16_POKOJ_KAROLINY_glowny.jpg` |
| Plik wyniku | `E01_T05_UJ14-05_start.png` (teraz: `E01_T05_UJ14-05_start_DOMYSLNY.png`) |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame edge to edge. TIME AND LIGHT: present day, Warsaw, daytime: warm, soft daylight from the side through the window, exactly as in the attached room images. KAROLINA'S ROOM (a small student room in Warsaw, as in the attached room images): a window with a wide sill and a radiator below it, a string of small fairy lights above the window, a bookshelf by the window, a green armchair with a floral pattern in the corner with a floor lamp, a desk with a laptop and a black swivel chair, a bed with white bedding along a wall, a light rug on a wooden floor, small landscape pictures on the walls. The green armchair and the black swivel chair are furniture of her own room and stand free, exactly as in the attached room images. Karolina sits on the edge of the bed. The camera stands inside the room with a clear foreground; the room door is closed and behind the camera. KAROLINA'S PHONE (the same phone in every image of the series): a plain slim smartphone with a smooth unmarked light-blue back, a rose-copper (pinkish-copper) metal frame around the edges and a dark screen with a thin bezel. KAROLINA'S HAND (skin and sleeve as in the attached Karolina images): fair skin, slim fingers, short natural nails, bare fingers and wrist; the rolled-up sleeve of her olive-green shirt-jacket at mid-forearm. SHOT (START FRAME): insert: the phone screen fills most of the frame, static camera in front of the screen, the foreground clear. The phone is held upright and still in Karolina's LEFT hand, seen from the wrist: four fingers behind and along the side of the phone, the thumb along the side of the screen; the rose-copper frame visible at the edges. The screen is bright and shows a chat layout: at the top a name bar, below it ONE received message bubble, at the bottom an input bar; every bar and bubble is a plain blank grey or light shape. Around the phone, out of focus, the light rug and the wooden floor of her room in warm daylight. RULES: EXACTLY ONE person, and only her LEFT hand is in the frame (five fingers); the foreground is clear. Sides are FRAME-left / FRAME-right (the viewer's left and right). Static camera, sharp image. FIDELITY: colours and light exactly as in the attached location image (same warmth, same contrast, same direction of light); one clean version of the picture, every edge painted through; only what is described here; the framing exactly as described in SHOT, a framing of its own, different from the other images of this sequence unless SHOT says that it repeats one.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, subtitles, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, twin, bowing, head bow, reflection of a person, motion blur, mask leftovers, grey outline, face, second hand, right hand, readable message, emoji, icons, clock, keyboard, brand, patterned case, shoulder in the foreground, head in the foreground, rings, nail polish, extra person
```

#### Blok 20 — Wstawka T−5, UJ14-06/07 — sygnał, sygnał, poczta głosowa; odkłada telefon, patrzy w ścianę (jeden klip, T5-D2) — **ZALEŻNE OD T5-D4, D-T7-7**

| Pole | Wartość |
|---|---|
| Czas klipu | 11 s |
| Plan | zbliżenie Karoliny w profilu (od piersi), zapas u dołu na dłoń |
| Kamera / kąt | statyczna, wysokość oczu, z jej LEWEJ strony, prostopadle do spojrzenia (jak `KAROLINA_19_profil_lewo`) |
| Kto w kadrze i co robi | Karolina siedzi na brzegu łóżka, profil w lewo kadru, LEWA dłoń trzyma telefon przy LEWYM uchu (bliższym kamery) |
| Liczba osób na klatce startowej | 1 |
| Emocja | oczekiwanie, napięcie |
| Czy mówi w tym ujęciu | nie (usta zamknięte cały klip) |
| Ciągłość | telefon w LEWEJ dłoni przy lewym uchu (jak w UJ14-05), ekran do policzka, ciemny; fotel i krzesło obrotowe pokoju wolne (wyposażenie, nie V-42); drzwi pokoju zamknięte za kamerą |
| Dołącz (obrazy z repo) | `media/referencje/postacie/KAROLINA_19_profil_lewo.jpg`; `media/referencje/postacie/KAROLINA_19_glowny.jpg`; `media/referencje/miejsca/M16_POKOJ_KAROLINY_glowny.jpg`; `media/referencje/miejsca/M16_POKOJ_KAROLINY_widok_E.jpg` |
| Plik wyniku | `E01_T05_UJ14-06-07_start.png` (teraz: `E01_T05_UJ14-06-07_start_DOMYSLNY.png`) |

Prompt — klatka startowa:
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame edge to edge. TIME AND LIGHT: present day, Warsaw, daytime: warm, soft daylight from the side through the window, exactly as in the attached room images. KAROLINA'S ROOM (a small student room in Warsaw, as in the attached room images): a window with a wide sill and a radiator below it, a string of small fairy lights above the window, a bookshelf by the window, a green armchair with a floral pattern in the corner with a floor lamp, a desk with a laptop and a black swivel chair, a bed with white bedding along a wall, a light rug on a wooden floor, small landscape pictures on the walls. The green armchair and the black swivel chair are furniture of her own room and stand free, exactly as in the attached room images. Karolina sits on the edge of the bed. The camera stands inside the room with a clear foreground; the room door is closed and behind the camera. KAROLINA, a young woman of 19 (the same young woman as in the attached Karolina images, same face): long dark-brown hair worn loose behind her shoulders with side-swept bangs; an olive-green open shirt-jacket with two chest pockets, sleeves rolled up to mid-forearm; a cream V-neck T-shirt; light-cream trousers; light-grey sneakers. KAROLINA'S PHONE (the same phone in every image of the series): a plain slim smartphone with a smooth unmarked light-blue back, a rose-copper (pinkish-copper) metal frame around the edges and a dark screen with a thin bezel. CAMERA: static, at her eye height, on her LEFT side, perpendicular to the direction of her gaze, as in the attached Karolina profile image. SHOT (START FRAME): close shot of Karolina in profile, her face turned to frame-LEFT, from the chest up, with some space at the bottom of the frame. She sits on the edge of the bed, her back straight and tense. Her LEFT hand holds the phone at her LEFT ear (the ear nearer the camera), the screen against her cheek and dark, so the light-blue back and the rose-copper frame are visible; her hand stays clear of her eyes. Her eyes look ahead to frame-left, brows slightly raised in waiting, mouth closed. Behind her, at frame-right, an out-of-focus part of her room in warm daylight from the window; at the left edge, out of focus, a plain light wall. RULES: EXACTLY ONE person in the whole frame, Karolina, she appears exactly once; the foreground is clear. She sits upright and still, mouth closed, lips together. Five fingers on each visible hand. Sides are FRAME-left / FRAME-right (the viewer's left and right). Static camera, sharp image. FIDELITY: colours and light exactly as in the attached location image (same warmth, same contrast, same direction of light); one clean version of the picture, every edge painted through; only what is described here; the framing exactly as described in SHOT, a framing of its own, different from the other images of this sequence unless SHOT says that it repeats one.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, subtitles, speech bubble, panel border, black bars, letterbox, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, twin, bowing, head bow, reflection of a person, motion blur, mask leftovers, grey outline, extra person, second person, tears, crying, standing, looking at the camera, glowing phone screen, door frame in the foreground, open door, phone in the right hand, open mouth
```

## 6. Otwarte decyzje wpływające na obraz (z wariantem domyślnym użytym w promptach)

Numeracja S12-D… dotyczy sceny 12, T5-D… wstawki T−5 (T5-D1…D5 = D1…D5 z sek. 6 karty T−5); D-T7-7 to decyzja wspólna z briefem sc. 9 / T−7. Kolumna „Bloki” to macierz policzona skryptem z treści promptów (frazy: `ON THE TV SCREEN:` → S12-D1, `untouched home-cooked dinner` → S12-D2, `KAROLINA'S PHONE` → D-T7-7, `on the axis of studio camera 1` → T5-D3, `KAROLINA'S ROOM` → T5-D4, `chat layout` → T5-D5) plus decyzje dziedziczone z wyników bloków dołączanych w polu „Dołącz” (np. B1 jako tło — ocena r1 N4). Ta sama macierz jest w nagłówkach bloków (sek. 5), w kartach (A0.3 pkt 10), w analizie (sek. 6) i w instrukcji czatu (krok 5).

**Co robić bez decyzji:** BLOKADA — żaden blok; czekać — żaden blok; każda decyzja z tabeli — generuj wariant domyślny z kolumny „Wariant domyślny” i oznacz plik `_DOMYSLNY`.

| Nr | Decyzja | Co mówią źródła | Wariant domyślny w promptach | Warianty inne | Bloki / ujęcia |
|---|---|---|---|---|---|
| S12-D1 | Obraz na ekranie TV w salonie | karta sc. 12 sek. 1 i 5 pkt 1: „mały rozmyty obraz prezentera przy biurku + pasek”; scenariusz: pasek TE01 (tekst w montażu) | mały, miękki, rozmyty obraz prezentera przy biurku i gładki ciemny pas u dołu obrazu; nic czytelnego | B: rozmyte studio M08 jak w T−10/T−5 (ta sama stacja); C: sama zimna poświata, ekran pod kątem | B1; bloki 1–14 (z treści promptu: B1, 1, 3, 14; reszta przez dołączony wynik B1) |
| S12-D2 | Co leży na talerzu | scenariusz i karta: „pełny, nietknięty, wystygły”; rodzaj potrawy — BRAK DANYCH | „untouched home-cooked dinner, gone cold” bez nazwy potrawy; wygląd z B1 obowiązuje w blokach 1, 3, 12, 13, 14 (ciągłość) | B: potrawa wskazana przez właściciela | B1; bloki 1–14 (z treści promptu: B1, 1, 3, 12, 13, 14; reszta przez dołączony wynik B1) |
| D-T7-7 | Wygląd telefonu Karoliny (wspólny z T−7) | karty: „ciemne etui” (T−5) / „czarny” (T−7); film sceny 2 (ECHO-111): jasnoniebieski tył, różowo-miedziana rama | jak w filmie sceny 2: gładki jasnoniebieski tył bez oznaczeń, różowo-miedziana rama, ciemny ekran | inny wygląd wskazany przez właściciela (wtedy także T−7 i sc. 14) | bloki 1, 2, 3, 8, 14 (UJ16-01, -02, -03, -08, -14); 19, 20 (UJ14-05, -06/07) |
| T5-D3 (karta D3) | UJ14-02 → UJ14-03 z tej samej osi kamery 1 | karta T−5 sek. 0 i 4: zostaje oś kamery 1, wyraźna zmiana planu; precedens T−10 (D3) | ta sama oś kamery 1, en face, głowa i barki (UJ14-02: od pasa) | B: inny kąt (np. 3/4 z kamery 2) | blok 17 (UJ14-03) |
| T5-D4 (karta D4) | Miejsce Karoliny w T−5 | karta T−5 sek. 1: PROPOZYCJA M16, brzeg łóżka, dzień (LK-02) | jej pokój M16, brzeg łóżka, ciepłe światło dzienne | B: neutralne, nieostre tło bez wskazania miejsca (jak D-T7-5 w T−7) | bloki 19, 20 (UJ14-05, -06/07) |
| T5-D5 (karta D5) | Insert telefonu | karta T−5 sek. 0: A generowany (ekran bez liter + nakładka), B grafika montażowa (0 USD) | A: generowany, czat z pustych szarych kształtów | B: grafika montażowa — wtedy blok 19 zbędny | blok 19 (UJ14-05) |

**Decyzje, które nie zmieniają klatek (nie ma ich w macierzy):** S12-D3 — pasek TE01 i napis „T−6” tylko w montażu (praktyka T−10 i T−7, ECHO-194, B-060). T5-D1 — podział kwestii E01-W05-001 między UJ14-02 i UJ14-03 (A/B; zalecany B, cięcie w pauzie po zdaniu 1) — dotyczy okien mowy, nie klatek startowych. T5-D2 — jeden klip UJ14-06/07 (11 s, zalecany) zamiast dwóch; przy dwóch klipach potrzebna dodatkowa klatka UJ14-07 — dziś nie generować. T5-D6 — pasek lub logo stacji w T−5 tylko w montażu; scenariusz nie podaje tekstu, więc go nie wymyślamy. Napis „T−5” — montaż.

## 7. Nazwy plików i co odesłać

- **Wzór nazwy:** `E01_SC12_<ujęcie>_start.png` (np. `E01_SC12_UJ16-04_start.png`), `E01_T05_<ujęcie>_start.png` (np. `E01_T05_UJ14-01_start.png`; klip łączony: `E01_T05_UJ14-06-07_start.png`). Obrazy bazowe: `E01_SC12_BAZA_salon_widok_E.png`, `E01_T05_BAZA_studio_glowny_krzeslo.png`, `E01_T05_BAZA_studio_widok_N_krzeslo.png`.
- **Dopisek `_DOMYSLNY`** przed `.png` w każdym bloku z nagłówkiem „ZALEŻNE OD …” (nazwa „dziś” podana w bloku); po decyzji zgodnej z wariantem domyślnym dopisek się usuwa.
- Numer sceny w nazwie = numer w filmie (12; T05 dla wstawki); oznaczenie ujęcia = dawne (`UJ16-…`, `UJ14-…`), bo tak działają karty i montaż (`docs/produkcja/NUMERACJA_SCEN_E01.md`).
- **Format:** PNG, 16:9, bez pasów i ramek.
- **Gdzie:** `media/grafika_wyniki/E01_sc12_T5/` (folder powstaje przy pierwszym wgraniu) — obraz i obok raport weryfikacji tej samej nazwy `.md` (wzór: `media/grafika_wyniki/E01_sc7_sc8/`).
- **Komplet:** 3 bazowe + 20 startowych + 0 końcowych = 23 obrazy; wszystkie można zrobić teraz (5 bez dopisku, 18 z `_DOMYSLNY`). Pliki przechodzą wewnętrzną kontrolę (Evaluator wg `docs/produkcja/CHECKLISTY_KONTROLI_E01.md`, potem Final Control) przed jakimkolwiek wideo (ECHO-155, ECHO-215, ECHO-216, ECHO-219); uwagi wracają przez `media/grafika_brief/REJESTR_UWAG_WIDEO_DO_KLATEK.md` (ECHO-217).
- **Nie generować:** klatek końcowych, klatki UJ14-07 (T5-D2), żadnych napisów, pasków ani ekranów z tekstem, wideo ani audio.

## 8. Źródła tego briefu

- `docs/produkcja/wideo/KARTY_UJEC_scena9.md` (scena 12; A0 z A0.3, sek. 1–5) i `docs/produkcja/wideo/KARTY_UJEC_wstawka_T5.md` (A0 z A0.3, sek. 1–6); analiza `docs/produkcja/wideo/ANALIZA_gotowosci_scena12_i_T5.md`.
- `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md` — SCENA 12 (L1663–L1709) i WSTAWKA MEDIALNA T−5 (L1712–L1733), po ECHO-111.
- `docs/produkcja/NUMERACJA_SCEN_E01.md`; `docs/produkcja/wideo/KARTY_UJEC_wstawka_T7.md` A0.3 pkt 2 (D-T7-7).
- `autobot/DECYZJE.md` — ECHO-073…075, -081 (styl), -111 (film = prawda, tekst T−5), -138, -142 (drzwi), -182 (rekwizyty), -190 (bez ukłonów), -194, -195 (pasek TV), -201, -202 (grafika poza repo), -209, -210, -215…-220 (weryfikacja klatek, rejestr uwag, generowanie przez Claude).
- `docs/produkcja/referencje/R01_postacie_E01_anime_spec.md`, `docs/produkcja/referencje/R02_miejsca_E01_sc1-10_anime_spec.md`, `docs/produkcja/pakiet/A02_przewodnik_wizualny.md` (format), `docs/produkcja/pakiet/A06_biblia_rekwizytow_i_ciaglosci.md` (telefon Karoliny).
- `docs/produkcja/REJESTR_BLEDOW_E01.md`, `docs/produkcja/CHECKLISTY_KONTROLI_E01.md`; oceny `docs/produkcja/grafika/OCENA_BRIEF_GRAFIKI_sc7_sc8_r1.md`, `_r2.md`, `docs/produkcja/grafika/OCENA_KLATEK_sc7_sc8_r1.md`, `docs/produkcja/grafika/OCENA_PRZYGOTOWANIE_sc9_T7_r1.md`, `_r2.md`, `docs/produkcja/grafika/OCENA_PRZYGOTOWANIE_sc10_P3_r1.md`…`_r3.md`.
- Wzory struktury: `docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc9_T7.md`, `docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc10_P3.md`.
