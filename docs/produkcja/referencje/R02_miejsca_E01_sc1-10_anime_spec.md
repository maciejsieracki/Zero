# R02 — Miejsca E01, sekwencje 1-10: specyfikacja generowania obrazow referencyjnych (styl anime)

| Pole | Wartosc |
|---|---|
| Temat | ZERO-REF-002-referencje-miejsc-e01-anime (wyzwalacz: ECHO-075, potwierdzenie odczytu: ECHO-077) |
| Data, rola, runda | 2026-12-05; Operator (Sonnet 5.5, ECHO-042); runda 2 z 3 (poprawki E-1-1, E-1-2, E-1-3) |
| Wytwory | ten plik (katalog do przegladu wlasciciela) i `R02_miejsca_E01_sc1-10_anime_spec.json` (lista zadan dla skryptu); oba w `docs/produkcja/referencje/` |
| Status | SPECYFIKACJA. Niczego nie wygenerowano: zadnych obrazow, zadnych wywolan API ani sieci, zadnych kluczy. Obrazy powstana w osobnym temacie (INTEG-002 po PASS INTEG-001), a obrazy zaakceptuje wlasciciel w czacie. |
| Hierarchia zrodel | scenariusz E01 (rzad 1) > decyzje wlasciciela ECHO > dokumenty produkcyjne (rzad 4: A05, A02, A06). Scenariusz jest w trakcie edycji (ZERO-KANON-002), wiec sekwencje i cytaty podaje wylacznie po NAZWACH sekwencji, bez numerow linii i bez hashy. |
| Probka stylu | `media/test_styl_anime/podglad/scena1_kadr_anime_01.jpg` (kadr otwarcia Sceny 1, zaakceptowany styl: ECHO-074/-075) |

> **Zasada pliku.** Plik nie dopisuje faktow kanonu (G2, G3). Wszystko, czego scenariusz i A05/A06 nie mowia (uklad stron, zaplecze, wyglad elementow miejsc bez opisu), ma etykiete **PROPOZYCJA** albo **BRAK DANYCH** i jest do akceptacji wlasciciela. Sprzecznosci zrodel sa wypisane z dwoma cytatami w sekcji 9, bez rozstrzygania.

## 1. Podsumowanie liczbowe

Liczby pochodza z tego samego kodu, ktory zapisal oba pliki (zgodnosc .md i .json jest wymuszona konstrukcyjnie).

| Wielkosc | Liczba |
|---|---|
| Miejsca razem | 12 (podstawowe 10, opcjonalne 2: M11, M12) |
| Obrazy glowne (establishing) | 12 |
| Widoki z czterech stron (N, E, S, W) | 48 (12 miejsc x 4) |
| Warianty swiatla lub stanu | 2 (M02 popoludnie, M05 stan po) |
| Zadania w .json (= obrazy do wygenerowania) | 62 (bez opcjonalnych: 52) |
| Obrazy wejsciowe (referencje) | 50 (bez opcjonalnych: 42) |
| Koszt (zalozenie NIEPOTWIERDZONE, sekcja 7) | 1,64-2,57 USD wszystko; 1,38-2,16 USD bez opcjonalnych |

## 2. Konwencje

- **Obraz glowny** (`glowny`): szeroki establishing miejsca, ukosny kadr z narozki lub konca miejsca, wyprowadzony wylacznie z opisu (tekst do obrazu), 16:9, 2560x1440.
- **Cztery widoki z czterech stron** (`widok_N`, `widok_E`, `widok_S`, `widok_W`): kamera stoi w srodku miejsca (lub na srodku osi) i obraca sie o 90 stopni; kazdy widok pokazuje jedna strone miejsca. N/E/S/W to **robocze nazwy bokow planu** zdefiniowane osobno dla kazdego miejsca (sekcja 5), a NIE kierunki geograficzne (BRAK DANYCH). Kazdy widok jest generowany z obrazem glownym jako obrazem wejsciowym (ta sama architektura, materialy i swiatlo). **Zaden widok nie pokrywa sie z kadrem glownym** (glowny jest ukosny, widoki sa frontalne), wiec nie ma duplikatow do pominiecia.
- **Wariant swiatla lub stanu** (`wariant_swiatla`): dokladnie jeden na miejsce, tylko tam, gdzie scenariusz w tych 10 sekwencjach wymaga innej pory dnia lub innego stanu miejsca (M02: Scena 2 rano vs Sceny 5 i 6 popoludnie; M05: Scena 3 przed i po gescie Very). Wyprowadzony z obrazu glownego. W pozostalych miejscach jawny powod braku wariantu jest w karcie.
- **Trwala nazwa miejsca** = pole `miejsce` (np. `M01_NOWY_SWIAT_MUREK`) plus ID z A05 tam, gdzie istnieje (`KL-01`...). Nazwa i pliki w `media/referencje/miejsca/` sa przeznaczone do ponownego uzycia w pozniejszych scenach; kazda karta podaje pozniejsze sekwencje, w ktorych miejsce wraca (poza zakresem 10 sekwencji).
- **Blok stylu EN** w kazdym prompcie (zgodny z probka): `modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition`. Ziarno filmowe i artefakty z A02 (wariant realistyczny) sa pominiete zgodnie z ECHO-075 pkt 1 (probka = wzorzec stylu anime); swiatlo i barwy trzymaja palete sceny wg A02 (slowami, nie kodami hex: sprzecznosc hex w sekcji 9).
- **Czego NIE ma**: kazdy prompt konczy sie wspolnym blokiem (brak ludzi, zwierzat, tekstu, napisow, logo, znaku wodnego, dodatkowych rekwizytow) i blokiem specyficznym dla miejsca (karta).
- **ID zadan**: `<miejsce>_glowny`, `<miejsce>_widok_<N|E|S|W>`, `<miejsce>_wariant_swiatla`; `out_path` = `media/referencje/miejsca/<id>.jpg`; `size` = `2560x1440`; `reference_ids` = `[]` dla obrazu glownego, `[<id glownego>]` dla widokow i wariantu.
- **Kolejnosc generowania**: wedlug kolejnosci listy zadan (obraz glowny zawsze przed pochodnymi). Po akceptacji obrazu glownego przez wlasciciela mozna generowac widoki; odrzucenie glownego uniewaznia jego pochodne.
- **Uwaga o negacjach w tekscie**: skutecznosc zakazow wpisanych w prompt (np. brak ludzi, brak tekstu) w modelu obrazowym jest BRAK DANYCH (do sprawdzenia przy pierwszym generowaniu, INTEG-002). Wspolny blok zakazow mozna wtedy skrocic bez zmiany .json (jedno pole `prompt_en` na zadanie).

## 3. Mapa 10 sekwencji do miejsc (kolejnosc pliku E01)

Kazda z 10 sekwencji ma wskazane miejsce albo jawne odeslanie.

| Nr | Sekwencja (nazwa z pliku) | Miejsca (trwale nazwy) | Stan / uwaga |
|---|---|---|---|
| 1 | Scena 1 | `M01_NOWY_SWIAT_MUREK` | stan: ranek; brak wariantu |
| 2 | Scena 2 | `M02_PSE_SALA` | stan: ranek ('TO SAMO RANO'), obraz glowny i widoki |
| 3 | Blok P1 | `M03_UW_KORYTARZ_WYDZIALU`, `M04_UW_GABINET_DABROWSKIEGO` | epoka P1 |
| 4 | Scena 3 | `M05_OSLO_LAB_BSL4` | obraz glowny = przed gestem; wariant_swiatla (stan_po) = po gescie |
| 5 | Scena 4 | `M06_SZPITAL_KORYTARZ_ODDZIALU`, `M07_SZPITAL_SALA_PACJENTA` | ranek |
| 6 | Wstawka T-10 | `M08_STUDIO_TV_INFORMACYJNE` | studio czyste; wstawka ma wlasne miejsce |
| 7 | Scena 5 | `M02_PSE_SALA` | wariant_swiatla popoludnie |
| 8 | Blok P2 | `M09_UW_LABORATORIUM_TABLICA`, `M10_KUCHNIA_VERA_MAREK` | laboratorium (pozny wieczor) i kuchnia ('Inny dzien') |
| 9 | Scena 6 | `M02_PSE_SALA` | wariant_swiatla popoludnie |
| 10 | Wstawka T-7 | `M11_SZPITAL_WEJSCIE_KOLEJKA`, `M12_APTEKA_KOLEJKA` | odeslanie: 'kilka ekranow naraz' i paski stacji = nosnik graficzny bez wlasnego miejsca (A06 RW-08; montaz); kolejki = miejsca opcjonalne M11 i M12; telefon Karoliny = rekwizyt, nie miejsce |

**Wstawki medialne.** Wstawka T-10 ma wlasne miejsce (studio informacyjne `M08`). Wstawka T-7 pokazuje: (a) «Kilka ekranów naraz» z paskami stacji (nosnik graficzny: A06 RW-08, realizacja w montazu; **bez wlasnego miejsca**; jesli w kadrach ekranow ma byc studio, zrodlem moze byc `M08`, a inne studia to BRAK DANYCH); (b) kolejki przed szpitalem i przed apteka (miejsca opcjonalne `M11`, `M12`); (c) telefon Karoliny (rekwizyt, nie miejsce). Czolowka (62 s) nie jest sekwencja w pliku E01, a jej polozenie jest otwarta decyzja o kolejnosci poczatku: nie wchodzi do tej specyfikacji.

## 4. Katalog miejsc

| Nr | Trwala nazwa | ID A05 | Nazwa (PL) | Sekwencje | Wariant | Zadania |
|---|---|---|---|---|---|---|
| 01 | `M01_NOWY_SWIAT_MUREK` | KL-01 | Nowy Swiat: murek przed budynkiem uczelni | Scena 1 | brak (powod w karcie) | 5 |
| 02 | `M02_PSE_SALA` | KL-02 | Sala Centrum Dyspozytorskiego PSE (telebim z mapa sieci) | Scena 2, Scena 5, Scena 6 | popoludnie | 6 |
| 03 | `M03_UW_KORYTARZ_WYDZIALU` | KL-05 (korytarz) | Uniwersytet Warszawski: korytarz wydzialu biologii (epoka P1) | Blok P1 | brak (powod w karcie) | 5 |
| 04 | `M04_UW_GABINET_DABROWSKIEGO` | KL-05 (gabinet) | Uniwersytet Warszawski: gabinet Dabrowskiego (epoka P1) | Blok P1 | brak (powod w karcie) | 5 |
| 05 | `M05_OSLO_LAB_BSL4` | KL-03 | Oslo: laboratorium BSL-4 (boks laminarny, sciana z krzywa, kamera przemyslowa) | Scena 3 | stan_po | 6 |
| 06 | `M06_SZPITAL_KORYTARZ_ODDZIALU` | KL-04a | Szpital Bielanski: korytarz oddzialu chorob zakaznych | Scena 4 | brak (powod w karcie) | 5 |
| 07 | `M07_SZPITAL_SALA_PACJENTA` | KL-04b | Szpital Bielanski: sala pacjenta (oddzial chorob zakaznych) | Scena 4 | brak (powod w karcie) | 5 |
| 08 | `M08_STUDIO_TV_INFORMACYJNE` | KL-09 | Studio informacyjne TV (stan czysty; wstawka T-10) | Wstawka T-10 | brak (powod w karcie) | 5 |
| 09 | `M09_UW_LABORATORIUM_TABLICA` | KL-05 (laboratorium P2) | Uniwersytet Warszawski: laboratorium z tablica (epoka P2, pozny wieczor) | Blok P2 | brak (powod w karcie) | 5 |
| 10 | `M10_KUCHNIA_VERA_MAREK` | KL-06 | Mieszkanie Very i Marka: kuchnia (epoka P2) | Blok P2 | brak (powod w karcie) | 5 |
| 11 | `M11_SZPITAL_WEJSCIE_KOLEJKA` | KL-11 O3 (kolejka przed szpitalem) | Wejscie do szpitala w Warszawie (miejsce kolejki, wstawka medialna T-7) (OPCJONALNE) | Wstawka T-7 | brak (powod w karcie) | 5 |
| 12 | `M12_APTEKA_KOLEJKA` | KL-11 O3 (kolejka przed apteka) | Apteka w Warszawie (miejsce kolejki, wstawka medialna T-7) (OPCJONALNE) | Wstawka T-7 | brak (powod w karcie) | 5 |

Podzial karty A05 KL-05 (korytarz, gabinet, laboratorium w jednej karcie) na trzy miejsca `M03`, `M04`, `M09` oraz karty KL-04 na `M06` (04a) i `M07` (04b) jest porzadkiem tej specyfikacji: to osobne pomieszczenia, ktore wracaja w roznych scenach. Podkarty KL-04c (sala wideokonferencji, Scena 7) i KL-04d (OIT, Scena 12) leza poza zakresem 10 sekwencji.

## 5. Karty miejsc

### 01. `M01_NOWY_SWIAT_MUREK` — KL-01 — Nowy Swiat: murek przed budynkiem uczelni

- **Sekwencje w zakresie:** Scena 1. **Pozniejsze uzycia (poza zakresem, do ponownego uzycia):** Scena 14 (stan Zero Day: ulica pusta; czy to ta sama ulica - RL-10, pytanie A05).
- **Opis miejsca:** Jeden staly fragment Nowego Swiatu w Warszawie: niski szary murek z kamiennych blokow na chodniku przed frontem budynku uczelni, szeroki chodnik z kostki, ulica z jedna linia tramwajowa, siec trakcyjna na drewnianych slupach, po drugiej stronie kremowo-bezowe kamienice 3-4 pietra z pilastrami i witrynami parteru, kilka pustych stolikow kawiarnianych.
- **Zrodla:** A05 KL-01 (opis [SC]: Scena 1, 'Tramwaj na Nowym Swiecie', 'murek przed budynkiem uczelni'; fasady, torowisko, murek [R4/NIEPOTWIERDZONE]); A02 W1 (swiatlo i paleta); A06 12.02 (tlo: kawy, rowery, psy, tramwaj).
- **Cytaty scenariusza (rzad 1, po nazwie sekwencji):**
  - (Scena 1) «Warszawa z zewnątrz. Tramwaj na Nowym Świecie. Ludzie z kawami na wynos, rowery, psy na smyczach, mężczyźni i kobiety razem, śmiech przy stolikach. Zwykły ranek.»
  - (Scena 1) «KAROLINA i MICHAŁ siedzą na murku przed budynkiem uczelni.»
  - (Scena 1) «Kamera zostaje na pustym murku przez chwilę.»
- **Plan stron:** Konwencja stron (robocza, NIE geograficzna - BRAK DANYCH): N = strona uczelni (za murkiem), S = strona ulicy (torowisko, kamienice po drugiej stronie), E i W = konce ulicy: patrzac na N, E jest po prawej, W po lewej. Punkt stania widokow N/E/S/W: chodnik na wprost srodka murku.

| ID zadania | Rola | Kadr / strona | `reference_ids` | Status zrodla |
|---|---|---|---|---|
| `M01_NOWY_SWIAT_MUREK_glowny` | glowny | chodnik przy wschodnim koncu murku, wysokosc oczu, ukosnie (ok. 45 st.) wzdluz ulicy na zachod (to widok W1 z A05) | — | A05 KL-01 [SC]+[R4]; kadr W1 = A05 5.1.2 (PROPOZYCJA) |
| `M01_NOWY_SWIAT_MUREK_widok_N` | widok_N | srodek murku, kamera ku uczelni | M01_NOWY_SWIAT_MUREK_glowny | A05 REF-NS-03 (PROPOZYCJA) |
| `M01_NOWY_SWIAT_MUREK_widok_E` | widok_E | ulica na wschod | M01_NOWY_SWIAT_MUREK_glowny | A05 (elementy) + uklad stron PROPOZYCJA |
| `M01_NOWY_SWIAT_MUREK_widok_S` | widok_S | przez ulice ku kamienicom | M01_NOWY_SWIAT_MUREK_glowny | A05 (elementy) + uklad stron PROPOZYCJA |
| `M01_NOWY_SWIAT_MUREK_widok_W` | widok_W | ulica na zachod pod slonce | M01_NOWY_SWIAT_MUREK_glowny | A05 (elementy) + uklad stron PROPOZYCJA |

Co pokazuje kazdy widok:

- **N**: murek na pierwszym planie, za nim front uczelni z wejsciem (to widok W2 z A05, REF-NS-03).
- **E**: ulica w kierunku wschodnim, torowisko i siec w perspektywie; uczelnia po lewej, kamienice po prawej.
- **S**: chodnik, torowisko, kamienice po drugiej stronie z witrynami i pustymi stolikami.
- **W**: ulica w kierunku zachodnim pod niskie slonce (kontrowo); kamienice po lewej, uczelnia po prawej.

- **Brak wariantu:** brak: Scena 1 trwa w jednym stanie (ranek, ten sam murek; 'Kamera zostaje na pustym murku' = ten sam obraz bez postaci). Stan Zero Day (Scena 14) jest poza zakresem 10 sekwencji.
- **Czego NIE ma (specyficznie):** No tram, cyclists, dog, pigeons, cafe guests, cars or crowd in the frame (moving elements are added later in video); no trees, flowers, snow or other seasonal details (the season is not specified); no shop sign text; nothing on top of the wall.
- **BRAK DANYCH:** Konkretna ulica i numeracja budynkow; wyglad budynku uczelni i wejscia (A05: wyglad PROPOZYCJA); pora roku (A05 BD-01); kolor i wyglad tramwaju (poza kadrem place-plate).
- **PROPOZYCJA (do akceptacji):** Uklad stron N/E/S/W i punkt stania (A05 mowi tylko o widokach W1/W2/W3). Widok z gory (A05 REF-NS-04) NIE jest generowany w tej specyfikacji: nie jest 'strona' miejsca; mozliwy dodatek po akceptacji.

Opisy EN do generowania (identyczne z polem `prompt_en` w .json):

**`M01_NOWY_SWIAT_MUREK_glowny`** (glowny, wejscie: brak)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Wide establishing view of one fixed stretch of Nowy Swiat street in Warsaw on an ordinary warm morning, with a low knee-height grey stone wall on the pavement in front of a university building. Camera: standing on the pavement near the east end of the wall at eye height, looking diagonally west along the street at about 45 degrees to the wall. Contents (only these): the low knee-height grey dressed-stone wall (flat chipped top, completely empty) runs diagonally across the lower part of the frame; behind it on the right the plain pale front of a historic university building with a modest entrance (a few steps and a double door); on the left a wide cobblestone pavement and a street with a single tram line (rails only, no tram) and overhead wires on wooden poles; across the street pale cream-and-beige 3-4 storey tenement facades with neoclassical pilasters and ground-floor shopfronts with large display windows (a bookshop, a cafe, a pharmacy) with blank unreadable signs; a few empty cafe tables with chairs on the far pavement; pale blue sky. Light and colour: ordinary warm morning, low golden sun at the far left end of the street, long soft shadows falling to the right and toward the viewer, warm saturated colours: cream, beige, gold, pale grey stone. No tram, cyclists, dog, pigeons, cafe guests, cars or crowd in the frame (moving elements are added later in video); no trees, flowers, snow or other seasonal details (the season is not specified); no shop sign text; nothing on top of the wall. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M01_NOWY_SWIAT_MUREK_widok_N`** (widok_N, wejscie: M01_NOWY_SWIAT_MUREK_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its north side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing on the pavement in front of the middle of the wall, facing north toward the wall and the university. Contents (only these): the low grey stone wall runs across the lower third of the frame, empty, with a flat chipped top; behind it the plain pale front of the university building with a modest entrance (a few steps and a double door) and tall windows; wide cobblestone pavement in the foreground; no tram line in view. Light and colour: golden morning sun raking from the left across the facade, long soft shadows falling to the right. No tram, cyclists, dog, pigeons, cafe guests, cars or crowd in the frame (moving elements are added later in video); no trees, flowers, snow or other seasonal details (the season is not specified); no shop sign text; nothing on top of the wall. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M01_NOWY_SWIAT_MUREK_widok_E`** (widok_E, wejscie: M01_NOWY_SWIAT_MUREK_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its east side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing on the pavement in front of the middle of the wall, facing east along the street. Contents (only these): the street receding east: a single tram line set in cobblestones (rails only) with overhead wires on wooden poles converging toward the horizon; on the left the end of the stone wall and the university building; on the right pale cream-and-beige tenement facades; cobblestone pavement; pale blue sky. Light and colour: the low golden sun is behind the viewer: warm front light, long soft shadows pointing away along the street. No tram, cyclists, dog, pigeons, cafe guests, cars or crowd in the frame (moving elements are added later in video); no trees, flowers, snow or other seasonal details (the season is not specified); no shop sign text; nothing on top of the wall. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M01_NOWY_SWIAT_MUREK_widok_S`** (widok_S, wejscie: M01_NOWY_SWIAT_MUREK_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its south side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing on the pavement in front of the middle of the wall, facing south across the street. Contents (only these): wide cobblestone pavement in the foreground, the single tram line (rails only) with overhead wires and wooden poles in the middle distance, and on the far side pale cream-and-beige 3-4 storey tenement facades with neoclassical pilasters and ground-floor shopfronts (a bookshop, a cafe, a pharmacy) with blank unreadable signs, a few empty cafe tables and chairs on the far pavement; pale blue sky. Light and colour: low golden sun from the right side, warm light on the facades, long soft shadows falling to the left. No tram, cyclists, dog, pigeons, cafe guests, cars or crowd in the frame (moving elements are added later in video); no trees, flowers, snow or other seasonal details (the season is not specified); no shop sign text; nothing on top of the wall. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M01_NOWY_SWIAT_MUREK_widok_W`** (widok_W, wejscie: M01_NOWY_SWIAT_MUREK_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its west side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing on the pavement in front of the middle of the wall, facing west along the street. Contents (only these): the street receding west toward the low sun: a single tram line (rails only), overhead wires and wooden poles converging, tenement facades on the left, the end of the stone wall and the university building on the right, cobblestone pavement. Light and colour: backlit by the low golden sun at the end of the street, warm glowing haze, long soft shadows reaching toward the viewer. No tram, cyclists, dog, pigeons, cafe guests, cars or crowd in the frame (moving elements are added later in video); no trees, flowers, snow or other seasonal details (the season is not specified); no shop sign text; nothing on top of the wall. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

### 02. `M02_PSE_SALA` — KL-02 — Sala Centrum Dyspozytorskiego PSE (telebim z mapa sieci)

- **Sekwencje w zakresie:** Scena 2, Scena 5, Scena 6. **Pozniejsze uzycia (poza zakresem, do ponownego uzycia):** Scena 11 (ranek, stan 3 mapy); Scena 14 (montaz).
- **Opis miejsca:** Duza sala dyspozytorska: jeden ogromny centralny telebim z zielona, spokojna mapa sieci, rzedy konsol zwroconych ku telebimowi, kratki klimatyzacji w suficie, szklane drzwi wejsciowe, zamknieta metalowa szafa w tle, biurko Marty z raportami i kubkiem, konsola Tomka obok. W Scenie 2 pelna obsada, w Scenach 5 i 6 normalna obsada (ludzi nie rysujemy w referencji).
- **Zrodla:** A05 KL-02 (opis [SC]: 'Ogromna sala operacyjna. Na telebimie mapa sieci energetycznej Polski ... Zielona, spokojna.'; konsole, szafa, szklane drzwi [R4]); A02 W1 (blok 'look' wnetrza); A06 12.01 (biurko Marty), RW-01 (szafa), RW-06 (mapa).
- **Cytaty scenariusza (rzad 1, po nazwie sekwencji):**
  - (Scena 2) «Ogromna sala operacyjna. Na telebimie mapa sieci energetycznej Polski w czasie rzeczywistym. Zielona, spokojna.»
  - (Scena 2) «Marta odkłada teczkę do szafy. Zamyka.»
  - (Scena 5) «Marta przy konsolach. Telebimy spokojne.»
  - (Scena 6) «Normalna popołudniowa zmiana.»
- **Plan stron:** N = sciana z telebimem (konsole zwrocone ku N); S = krotsza sciana ze szklanymi drzwiami wejsciowymi (naprzeciw telebimu); E = sciana z oknami (swiatlo boczne - A05: kierunek swiatla BRAK DANYCH, PROPOZYCJA); W = strona z biurkiem Marty, konsola Tomka i metalowa szafa w tle.

| ID zadania | Rola | Kadr / strona | `reference_ids` | Status zrodla |
|---|---|---|---|---|
| `M02_PSE_SALA_glowny` | glowny | narozne SE przy szklanych drzwiach, lekko powyzej wysokosci oczu, ukosnie ku NW przez cala sale | — | A05 KL-02 [SC]+[R4]; uklad sali PROPOZYCJA (A05 5.2) |
| `M02_PSE_SALA_widok_N` | widok_N | srodek sali, kamera ku telebimowi | M02_PSE_SALA_glowny | A05 KL-02 [SC]+[R4] |
| `M02_PSE_SALA_widok_E` | widok_E | srodek sali, kamera ku oknom | M02_PSE_SALA_glowny | okna po stronie E: PROPOZYCJA (A05: kierunek swiatla BRAK DANYCH) |
| `M02_PSE_SALA_widok_S` | widok_S | srodek sali, kamera ku wejsciu | M02_PSE_SALA_glowny | A05 (szklane drzwi [R4]); strona S: PROPOZYCJA |
| `M02_PSE_SALA_widok_W` | widok_W | srodek sali, kamera ku biurku Marty i szafie | M02_PSE_SALA_glowny | A05 KL-02 [SC]+[R4]; strona W: PROPOZYCJA |
| `M02_PSE_SALA_wariant_swiatla` | wariant_swiatla | ten sam kadr co obraz glowny | M02_PSE_SALA_glowny | naglowki Scena 2 / Scena 5 / Scena 6 [SC]; wyglad swiatla PROPOZYCJA |

Co pokazuje kazdy widok:

- **N**: telebim na calej scianie, konsole i puste krzesla zwrocone ku niemu.
- **E**: sciana z oknami, konsole z boku; zlociste akcenty swiatla dziennego.
- **S**: szklane drzwi wejsciowe, ostatnie rzedy konsol od tylu.
- **W**: biurko Marty (papiery, kubek), konsola obok, zamknieta metalowa szafa przy scianie.

- **Wariant swiatla/stanu `popoludnie`:** Scena 2 dzieje sie 'TO SAMO RANO', a Sceny 5 i 6 maja naglowek 'POPOLUDNIE' (scenariusz E01); to ta sama sala w innej porze dnia. Roznica wygladu swiatla jest PROPOZYCJA (A05: kierunek swiatla z okien BRAK DANYCH).
- **Czego NIE ma (specyficznie):** No orange or red points on the map, no text or numbers on the video wall or the screens; no logos; the video wall stays calm and green.
- **BRAK DANYCH:** Uklad sali, polozenie i kierunek okien, liczba konsol (A05: BRAK DANYCH/PROPOZYCJA); czytelnosc tekstu na mapie (poza zakresem obrazow).
- **PROPOZYCJA (do akceptacji):** Okna po stronie E i szafa po stronie W (A05: szafa 'w tle po stronie biurka Marty', okna 'z jednej strony'). Stany mapy 2-4 (pomaranczowa/czerwona) NIE wchodza do referencji miejsca: w Scenach 2, 5, 6 mapa jest zielona/spokojna (Sceny 11 i 14 poza zakresem).

Opisy EN do generowania (identyczne z polem `prompt_en` w .json):

**`M02_PSE_SALA_glowny`** (glowny, wejscie: brak)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Wide establishing view of a large national power-grid dispatch control room: one very large central video wall showing an abstract calm green network map of a country, with rows of dark graphite consoles and office chairs facing it. Camera: standing in the south-east corner by the glass entrance door, slightly above eye height, looking diagonally north-west across the whole room. Contents (only these): one very large central video wall on the far wall showing an abstract calm green network map of a country (no labels, no text); rows of dark graphite consoles with empty office chairs facing the wall; ceiling with visible air-conditioning grilles; on the left side a desk with papers and one mug, a neighbouring console, and a closed grey metal cabinet standing against the wall; tall windows along the right wall. Light and colour: a calm morning in the room: cool even working light from the ceiling plus warm golden daylight accents from the windows; clean modern look with graphite, white, cool grey and the green of the map. No orange or red points on the map, no text or numbers on the video wall or the screens; no logos; the video wall stays calm and green. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M02_PSE_SALA_widok_N`** (widok_N, wejscie: M02_PSE_SALA_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its north side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing in the centre of the room facing north toward the video wall. Contents (only these): the huge central video wall across the whole far wall with an abstract calm green network map (no labels), the first rows of consoles and empty chairs in the foreground facing it, ceiling air-conditioning grilles at the top of the frame. Light and colour: cool even ceiling light with a soft green glow from the video wall on the consoles. No orange or red points on the map, no text or numbers on the video wall or the screens; no logos; the video wall stays calm and green. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M02_PSE_SALA_widok_E`** (widok_E, wejscie: M02_PSE_SALA_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its east side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing in the centre of the room facing east toward the windows. Contents (only these): a row of tall windows along the wall with a pale morning sky and soft blurred distant rooftops outside; consoles and empty chairs in rows in front of them seen from the side; ceiling grilles. Light and colour: warm golden morning daylight entering through the windows, soft patches of light on the floor mixed with cool ceiling light. No orange or red points on the map, no text or numbers on the video wall or the screens; no logos; the video wall stays calm and green. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M02_PSE_SALA_widok_S`** (widok_S, wejscie: M02_PSE_SALA_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its south side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing in the centre of the room facing south toward the entrance wall. Contents (only these): the short wall with a closed glass entrance door in a metal frame set in a plain light-grey wall; the last rows of consoles with empty chairs seen from behind in the foreground; ceiling grilles. Light and colour: cool even ceiling light; the faint green glow of the video wall on the backs of the consoles. No orange or red points on the map, no text or numbers on the video wall or the screens; no logos; the video wall stays calm and green. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M02_PSE_SALA_widok_W`** (widok_W, wejscie: M02_PSE_SALA_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its west side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing in the centre of the room facing west toward the desk side. Contents (only these): the side of the room with a desk with a few papers and one mug, a neighbouring console, and a closed grey metal cabinet standing against the back wall; the ends of the console rows; ceiling grilles. Light and colour: cool even ceiling light, soft and neutral, a hint of golden daylight from behind the viewer. No orange or red points on the map, no text or numbers on the video wall or the screens; no logos; the video wall stays calm and green. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M02_PSE_SALA_wariant_swiatla`** (wariant_swiatla, wejscie: M02_PSE_SALA_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place. Show the same view as the master image; change ONLY the daylight: it is afternoon, the golden morning accents are gone and the daylight from the windows is softer, higher and more neutral, so the cool ceiling light dominates; the video wall still shows the same calm green map; every other element stays identical. Contents (only these): exactly the contents of the master image, unchanged, with only the daylight differing. Keep the same camera position and framing, drawing style, architecture and furniture. No orange or red points on the map, no text or numbers on the video wall or the screens; no logos; the video wall stays calm and green. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props that are not already in the master image.
```

### 03. `M03_UW_KORYTARZ_WYDZIALU` — KL-05 (korytarz) — Uniwersytet Warszawski: korytarz wydzialu biologii (epoka P1)

- **Sekwencje w zakresie:** Blok P1. **Pozniejsze uzycia (poza zakresem, do ponownego uzycia):** Blok P3 (ta sama linia drzwi, inna epoka: cieplejsza->chlodniejsza, wariant poza zakresem 10 sekwencji).
- **Opis miejsca:** Dlugi korytarz wydzialu biologii na drugim pietrze: drzwi pokoi po jednej stronie, rozlegle okna po drugiej, papierowa tablica ogloszen, ostatnie drzwi na koncu (gabinet Dabrowskiego), chlodne swiatlo sufitowe i dzienne. Epoka P1 ('40 lat wczesniej'): lekko wyblakla, cieplejsza niz Oslo.
- **Zrodla:** A05 KL-05 (korytarz: 'zimne swiatlo sufitowe, rozlegle okna, tablice ogloszen' [R4]; 'Drugie pietro, w lewo, ostatnie drzwi' [SC]); A02 W5 (paleta przeszlosci).
- **Cytaty scenariusza (rzad 1, po nazwie sekwencji):**
  - (Blok P1) «Drugie piętro, w lewo, ostatnie drzwi.»
  - (Blok P1) «Barwa cieplejsza niż Oslo Very, chłodniejsza niż dzisiejsza Warszawa.»
- **Plan stron:** Os korytarza N-S: N = dalszy koniec z ostatnimi drzwiami (gabinet Dabrowskiego); S = koniec od klatki schodowej; E = sciana z drzwiami pokoi i tablica ogloszen; W = sciana z rozleglymi oknami.

| ID zadania | Rola | Kadr / strona | `reference_ids` | Status zrodla |
|---|---|---|---|---|
| `M03_UW_KORYTARZ_WYDZIALU_glowny` | glowny | poludniowy koniec korytarza przy scianie z oknami, wysokosc oczu, ukosnie ku N | — | A05 KL-05 [SC]+[R4]; epoka: A02 W5; uklad PROPOZYCJA |
| `M03_UW_KORYTARZ_WYDZIALU_widok_N` | widok_N | srodek korytarza, kamera ku ostatnim drzwiom | M03_UW_KORYTARZ_WYDZIALU_glowny | A05 KL-05 [SC] ('ostatnie drzwi') |
| `M03_UW_KORYTARZ_WYDZIALU_widok_E` | widok_E | srodek korytarza, kamera ku drzwiom i tablicy | M03_UW_KORYTARZ_WYDZIALU_glowny | A05 KL-05 [R4]; strona E: PROPOZYCJA |
| `M03_UW_KORYTARZ_WYDZIALU_widok_S` | widok_S | srodek korytarza, kamera ku klatce schodowej | M03_UW_KORYTARZ_WYDZIALU_glowny | klatka schodowa: BRAK DANYCH w A05 (poza kadrem) -> PROPOZYCJA |
| `M03_UW_KORYTARZ_WYDZIALU_widok_W` | widok_W | srodek korytarza, kamera ku oknom | M03_UW_KORYTARZ_WYDZIALU_glowny | A05 KL-05 [R4] ('rozlegle okna'); strona W: PROPOZYCJA |

Co pokazuje kazdy widok:

- **N**: korytarz w glab, ostatnie drzwi na koncu.
- **E**: sciana drzwi pokoi z papierowa tablica ogloszen.
- **S**: koniec od klatki schodowej: podest i poczatek schodow w dol.
- **W**: sciana rozleglych okien, jasne swiatlo dzienne.

- **Brak wariantu:** brak: w 10 sekwencjach korytarz wystepuje tylko w Bloku P1. Wariant epoki P3 ('25 lat po przyjezdzie': chlodniej, porzadniej, jedne drzwi uchylone) to pozniejsza sekwencja poza zakresem.
- **Czego NIE ma (specyficznie):** No students, no backpack, no campus map, no door numbers or name plates, no readable notices; no modern signs; no film grain.
- **BRAK DANYCH:** Rok i dokladna epoka (rok terazniejszosci otwarty); wyglad klatki schodowej; pora dnia w P1 (A05: BRAK DANYCH).
- **PROPOZYCJA (do akceptacji):** Wyglad epoki 'starszej dekady' bez konkretnych rekwizytow epoki (neutralne wnetrze instytucjonalne). Strona S jako klatka schodowa.

Opisy EN do generowania (identyczne z polem `prompt_en` w .json):

**`M03_UW_KORYTARZ_WYDZIALU_glowny`** (glowny, wejscie: brak)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Wide establishing view of a long second-floor corridor of a university biology faculty building in an older decade, with a worn floor, cool ceiling lights, tall windows along one side and office doors along the other. Camera: standing at the south end of the corridor close to the window wall at eye height, looking north-north-east down the corridor. Contents (only these): a long corridor with a slightly worn floor and ceiling lights; closed wooden office doors along the right wall with one paper notice board with pinned sheets (no readable writing); tall windows along the left wall; at the far end of the corridor the last door. Light and colour: daytime: cool ceiling light mixed with soft daylight from the tall windows; slightly faded, muted warm-neutral palette (beige, faded gold, olive, matte brown); calm and still. No students, no backpack, no campus map, no door numbers or name plates, no readable notices; no modern signs; no film grain. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M03_UW_KORYTARZ_WYDZIALU_widok_N`** (widok_N, wejscie: M03_UW_KORYTARZ_WYDZIALU_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its north side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing in the middle of the corridor facing north. Contents (only these): the corridor receding to the end wall with the last door, closed wooden office doors on the right, tall windows on the left, ceiling lights. Light and colour: cool ceiling light with daylight from the left windows, soft and even. No students, no backpack, no campus map, no door numbers or name plates, no readable notices; no modern signs; no film grain. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M03_UW_KORYTARZ_WYDZIALU_widok_E`** (widok_E, wejscie: M03_UW_KORYTARZ_WYDZIALU_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its east side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing in the middle of the corridor facing east toward the wall of doors. Contents (only these): the wall with several closed wooden office doors and one paper notice board with pinned sheets without readable writing; floor and ceiling lights. Light and colour: cool even ceiling light, soft daylight spilling from behind the viewer. No students, no backpack, no campus map, no door numbers or name plates, no readable notices; no modern signs; no film grain. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M03_UW_KORYTARZ_WYDZIALU_widok_S`** (widok_S, wejscie: M03_UW_KORYTARZ_WYDZIALU_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its south side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing in the middle of the corridor facing south toward the stairwell end. Contents (only these): the near end of the corridor: a landing with the top of a staircase going down (steps and a plain railing) and a plain wall; ceiling lights. Light and colour: cool ceiling light, slightly dimmer than the window side. No students, no backpack, no campus map, no door numbers or name plates, no readable notices; no modern signs; no film grain. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M03_UW_KORYTARZ_WYDZIALU_widok_W`** (widok_W, wejscie: M03_UW_KORYTARZ_WYDZIALU_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its west side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing in the middle of the corridor facing west toward the tall windows. Contents (only these): a wall of tall windows with deep sills and pale daylight sky outside; floor and ceiling lights. Light and colour: soft pale daylight streaming from the windows toward the viewer, cool and gentle. No students, no backpack, no campus map, no door numbers or name plates, no readable notices; no modern signs; no film grain. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

### 04. `M04_UW_GABINET_DABROWSKIEGO` — KL-05 (gabinet) — Uniwersytet Warszawski: gabinet Dabrowskiego (epoka P1)

- **Sekwencje w zakresie:** Blok P1. **Pozniejsze uzycia (poza zakresem, do ponownego uzycia):** Blok P3 (gabinet Very przy pakowaniu / gabinet Marka, inna epoka, poza zakresem 10 sekwencji).
- **Opis miejsca:** Zawalony ksiazkami, chaotyczny ale zywy gabinet mlodego wykladowcy: regaly, wydruki, tablice z rownaniami (nieczytelne), biurko z kawa, segregatorami i stosem trzech niedokonczonych artykulow, krzeslo gospodarza i krzeslo dla goscia naprzeciw biurka, ciepla lampa.
- **Zrodla:** A05 KL-05 (gabinet: 'ksiazki wszedzie, wydruki, tablice z rownaniami'; biurko, kawa, segregatory, trzy niedokonczone artykuly [SC]); A02 W5.
- **Cytaty scenariusza (rzad 1, po nazwie sekwencji):**
  - (Blok P1) «Gabinet: książki wszędzie, wydruki, tablice z równaniami. Na biurku kawa, segregatory i coś, co wygląda jak trzy niedokończone artykuły jednocześnie.»
  - (Blok P1) «Siada przy biurku. Vera siada naprzeciwko.»
- **Plan stron:** S = sciana z drzwiami od korytarza; N = sciana z oknem, przed ktorym stoi biurko (w P1 gospodarz za biurkiem, krzeslo goscia naprzeciw); E = regaly z ksiazkami od podlogi do sufitu; W = tablice z rownaniami.

| ID zadania | Rola | Kadr / strona | `reference_ids` | Status zrodla |
|---|---|---|---|---|
| `M04_UW_GABINET_DABROWSKIEGO_glowny` | glowny | narozne SE przy drzwiach, ukosnie ku NW | — | A05 KL-05 [SC]+[R4]; uklad PROPOZYCJA |
| `M04_UW_GABINET_DABROWSKIEGO_widok_N` | widok_N | srodek pokoju, kamera ku oknu i biurku | M04_UW_GABINET_DABROWSKIEGO_glowny | A05 KL-05 [SC] (biurko, kawa, segregatory, trzy artykuly) |
| `M04_UW_GABINET_DABROWSKIEGO_widok_E` | widok_E | srodek pokoju, kamera ku regalom | M04_UW_GABINET_DABROWSKIEGO_glowny | A05 KL-05 [SC] ('ksiazki wszedzie, wydruki') |
| `M04_UW_GABINET_DABROWSKIEGO_widok_S` | widok_S | srodek pokoju, kamera ku drzwiom | M04_UW_GABINET_DABROWSKIEGO_glowny | strona S i drzwi: PROPOZYCJA (A05: uklad sciany drzwi BRAK DANYCH) |
| `M04_UW_GABINET_DABROWSKIEGO_widok_W` | widok_W | srodek pokoju, kamera ku tablicom | M04_UW_GABINET_DABROWSKIEGO_glowny | A05 KL-05 [SC] ('tablice z rownaniami'); polozenie PROPOZYCJA |

Co pokazuje kazdy widok:

- **N**: biurko przed oknem z kawa, segregatorami, stosem artykulow; dwa krzesla.
- **E**: regaly od podlogi do sufitu, stosy ksiazek i wydrukow.
- **S**: sciana z drzwiami wejsciowymi, stosy ksiazek przy drzwiach.
- **W**: dwie tablice z nieczytelnymi rownaniami.

- **Brak wariantu:** brak w tych 10 sekwencjach (gabinet tylko w Bloku P1). Epoka P3 (gabinet przy pakowaniu: puste polki, jasniejsze prostokaty po obrazach) to pozniejsza sekwencja.
- **Czego NIE ma (specyficznie):** No notebook, no backpack, no people; no legible equations or names; no modern devices (no laptop, no smartphone).
- **BRAK DANYCH:** Polozenie okna i biurka wzgledem drzwi (A05: SL-UW-02 mowi tylko 'ta sama pozycja'); rozmiar pokoju.
- **PROPOZYCJA (do akceptacji):** Wyposazenie pozostaje w granicach SC/A05; 'brak urzadzen nowoczesnych' jako ostrozne ograniczenie epoki (nie dodaje faktu).

Opisy EN do generowania (identyczne z polem `prompt_en` w .json):

**`M04_UW_GABINET_DABROWSKIEGO_glowny`** (glowny, wejscie: brak)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Wide establishing view of the cluttered office of a young university lecturer in a faculty building in an older decade: books everywhere, printouts, blackboards with equations, coffee and binders on a desk. Camera: standing in the south-east corner by the door at eye height, looking diagonally north-west across the room. Contents (only these): two blackboards on the left wall covered with illegible equations and diagrams (abstract chalk marks, no letters or digits); a desk standing in front of a window with a mug of coffee, binders, a pile of three unfinished-looking paper manuscripts, scattered printouts and a desk lamp; a desk chair behind the desk and one visitor chair opposite it; floor-to-ceiling shelves overflowing with books on the right; piles of books and printouts on the floor. Light and colour: daytime window light with a warm desk-lamp glow; warmer and cosier than the corridor; slightly faded warm palette (faded gold, beige, olive, matte brown) with soft lifted shadows. No notebook, no backpack, no people; no legible equations or names; no modern devices (no laptop, no smartphone). Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M04_UW_GABINET_DABROWSKIEGO_widok_N`** (widok_N, wejscie: M04_UW_GABINET_DABROWSKIEGO_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its north side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing in the middle of the room facing north toward the window and the desk. Contents (only these): the desk in front of the window with a mug of coffee, binders, a pile of three unfinished-looking paper manuscripts, printouts and a desk lamp; the desk chair behind it and the visitor chair in front of it; bookshelf edges on the right. Light and colour: daylight from the window behind the desk with the warm glow of the desk lamp. No notebook, no backpack, no people; no legible equations or names; no modern devices (no laptop, no smartphone). Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M04_UW_GABINET_DABROWSKIEGO_widok_E`** (widok_E, wejscie: M04_UW_GABINET_DABROWSKIEGO_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its east side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing in the middle of the room facing east toward the shelves. Contents (only these): floor-to-ceiling shelves overflowing with books and rolled and stacked printouts, extra piles of books on the floor in front of them. Light and colour: soft warm interior light with a little daylight from the left. No notebook, no backpack, no people; no legible equations or names; no modern devices (no laptop, no smartphone). Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M04_UW_GABINET_DABROWSKIEGO_widok_S`** (widok_S, wejscie: M04_UW_GABINET_DABROWSKIEGO_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its south side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing in the middle of the room facing south toward the door. Contents (only these): the wall with the closed wooden entrance door, stacks of books and printouts piled on the floor beside the door, the back of the visitor chair at the edge of the frame. Light and colour: soft warm interior light, a little dimmer than the window side. No notebook, no backpack, no people; no legible equations or names; no modern devices (no laptop, no smartphone). Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M04_UW_GABINET_DABROWSKIEGO_widok_W`** (widok_W, wejscie: M04_UW_GABINET_DABROWSKIEGO_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its west side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing in the middle of the room facing west toward the blackboards. Contents (only these): two blackboards covered with illegible equations and diagrams (abstract chalk marks, no letters or digits), a chalk tray, books piled on the floor beneath. Light and colour: warm lamp glow from the right, soft daylight from the window on the side. No notebook, no backpack, no people; no legible equations or names; no modern devices (no laptop, no smartphone). Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

### 05. `M05_OSLO_LAB_BSL4` — KL-03 — Oslo: laboratorium BSL-4 (boks laminarny, sciana z krzywa, kamera przemyslowa)

- **Sekwencje w zakresie:** Scena 3. **Pozniejsze uzycia (poza zakresem, do ponownego uzycia):** brak w E01 (laboratorium nocne w P4 to inne miejsce: A05 KL-11 O2).
- **Opis miejsca:** Jedna duza sterylna sala: szklany boks laminarny z filtrami na srodku, na blacie mala fiolka z bezbarwnym plynem, sciana z wydrukami naukowymi i jedna odreczna krzywa wzrostu, kamera przemyslowa w gornym rogu z czerwona dioda widoczna w planie ogolnym, biale kafle, stal, zimne rowne swiatlo fluorescencyjne, czern w glebi, brak okien.
- **Zrodla:** A05 KL-03 (opis [SC]: 'Pierwsze zimne ujecie', 'fluorescencja, czern, biel', boks laminarny, fiolka, krzywa 'Adam', kamera przemyslowa w rogu [SC]; HEPA, kafle, stal [R4]); A02 W4; A06 RW-03, RW-04, 12.03.
- **Cytaty scenariusza (rzad 1, po nazwie sekwencji):**
  - (Scena 3) «Pierwsze zimne ujęcie w całym odcinku. Barwa spada natychmiast: fluorescencja, czerń, biel.»
  - (Scena 3) «Na ścianie: jedyny odręcznie napisany element pośród wydruków naukowych -- krzywa wzrostu.»
  - (Scena 3) «Vera odwraca się do kamery przemysłowej w rogu. Wyjmuje z kieszeni żółtą karteczkę samoprzylepną. Zasłania obiektyw.»
  - (Scena 3) «Wychodzi. Kamera zostaje przy pustym boksie. Fiolka jest pusta.»
- **Plan stron:** Srodek: boks laminarny z blatem. N = sciana z wydrukami i odreczna krzywa wzrostu; S = sciana przeciwna z kamera przemyslowa w gornym rogu; W = sciana ze sluza (zamkniete drzwi hermetyczne); E = gladka sciana z blatem ze stali. Brak okien.

| ID zadania | Rola | Kadr / strona | `reference_ids` | Status zrodla |
|---|---|---|---|---|
| `M05_OSLO_LAB_BSL4_glowny` | glowny | zachodni koniec sali przy sluzie, lekko powyzej wysokosci oczu, wzdluz sali ku E | — | A05 KL-03 [SC]+[R4]; uklad PROPOZYCJA |
| `M05_OSLO_LAB_BSL4_widok_N` | widok_N | przy boksie, kamera ku scianie z wydrukami | M05_OSLO_LAB_BSL4_glowny | A05 KL-03 [SC] (krzywa, wydruki) |
| `M05_OSLO_LAB_BSL4_widok_E` | widok_E | przy boksie, kamera ku scianie wschodniej | M05_OSLO_LAB_BSL4_glowny | strona E: PROPOZYCJA ('stal nierdzewna i biel' [R4]) |
| `M05_OSLO_LAB_BSL4_widok_S` | widok_S | przy boksie, kamera ku scianie z kamera przemyslowa | M05_OSLO_LAB_BSL4_glowny | A05 KL-03 [SC] (kamera w rogu) [R4] (czerwona dioda) |
| `M05_OSLO_LAB_BSL4_widok_W` | widok_W | przy boksie, kamera ku sluzie | M05_OSLO_LAB_BSL4_glowny | sluza: A05 ('wyjscie z sali (sluza) poza kadrem') -> wyglad PROPOZYCJA |
| `M05_OSLO_LAB_BSL4_wariant_swiatla` | wariant_swiatla | ten sam kadr co obraz glowny | M05_OSLO_LAB_BSL4_glowny | Scena 3 [SC]; A06 RW-03/RW-04 |

Co pokazuje kazdy widok:

- **N**: sciana z wydrukami naukowymi i jedna odreczna krzywa wzrostu (napis nieczytelny).
- **E**: gladka sciana z blatem ze stali, czern w glebi.
- **S**: sciana z kamera przemyslowa w gornym rogu (czerwona dioda widoczna).
- **W**: sciana ze sluza (zamkniete drzwi hermetyczne).

- **Wariant swiatla/stanu `stan_po`:** Scena 3: Vera zaslania obiektyw kamery zolta karteczka ('Zaslania obiektyw. Dokladnie.'), otwiera fiolke, a na koncu 'Fiolka jest pusta' i 'Kamera zostaje przy pustym boksie'. Stan miejsca zmienia sie w obrebie sekwencji (A05: stany 'przed gestem' i 'po').
- **Czego NIE ma (specyficznie):** No protective suit, no gloves, no readable text including any caption such as a name on the curve, no warm yellow light, no windows.
- **BRAK DANYCH:** Pora dnia (SC milczy; sala bez okien: PROPOZYCJA); dokladny uklad sali i sluzy; czytelnosc napisu 'Adam' (poza obrazem: montaz).
- **PROPOZYCJA (do akceptacji):** Sciany E i W (sluza) jako PROPOZYCJA; brak okien (A05 SL-BSL-06).

Opisy EN do generowania (identyczne z polem `prompt_en` w .json):

**`M05_OSLO_LAB_BSL4_glowny`** (glowny, wejscie: brak)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Wide establishing view of a sterile BSL-4 high-containment laboratory in Oslo: white tiled wall panels, stainless steel, cold even fluorescent light and deep black darkness at the far edges. Camera: standing near the west end of the room by the airlock door, slightly raised, looking east along the room. Contents (only these): a glass laminar-flow safety cabinet with filters in the centre; on its bench one small vial with a colourless transparent liquid; the left wall covered with scientific printouts among which one single hand-drawn growth curve on paper with an illegible handwritten caption; in the upper far corner of the right wall a security camera with its lens uncovered and a small red light, clearly visible; white tiled wall panels and stainless steel surfaces; deep black darkness beyond the lit area at the far end. Light and colour: cold even fluorescent light, white, stainless steel and black, high clarity, a cold palette with no warm light and no yellow; the only warm-looking accent is the small red light on the camera. No protective suit, no gloves, no readable text including any caption such as a name on the curve, no warm yellow light, no windows. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M05_OSLO_LAB_BSL4_widok_N`** (widok_N, wejscie: M05_OSLO_LAB_BSL4_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its north side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing beside the glass cabinet in the middle of the room facing north toward the printout wall. Contents (only these): the wall covered with many scientific printouts and, among them, one single hand-drawn growth curve on paper with an illegible handwritten caption; white tiled panels around; the edge of the glass cabinet in the foreground. Light and colour: cold even fluorescent light, flat and clinical. No protective suit, no gloves, no readable text including any caption such as a name on the curve, no warm yellow light, no windows. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M05_OSLO_LAB_BSL4_widok_E`** (widok_E, wejscie: M05_OSLO_LAB_BSL4_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its east side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing beside the glass cabinet in the middle of the room facing east. Contents (only these): a plain white tiled wall with a stainless steel counter along it and a deep black darkness at the edge of the frame; the edge of the glass cabinet in the foreground. Light and colour: cold even fluorescent light with deep shadow falling away into black. No protective suit, no gloves, no readable text including any caption such as a name on the curve, no warm yellow light, no windows. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M05_OSLO_LAB_BSL4_widok_S`** (widok_S, wejscie: M05_OSLO_LAB_BSL4_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its south side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing beside the glass cabinet in the middle of the room facing south toward the wall with the security camera. Contents (only these): a plain white tiled wall with a security camera mounted high in the upper corner with a small red light clearly visible; the edge of the glass cabinet in the foreground. Light and colour: cold even fluorescent light; the red light of the camera is the only warm accent. No protective suit, no gloves, no readable text including any caption such as a name on the curve, no warm yellow light, no windows. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M05_OSLO_LAB_BSL4_widok_W`** (widok_W, wejscie: M05_OSLO_LAB_BSL4_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its west side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing beside the glass cabinet in the middle of the room facing west toward the airlock. Contents (only these): a plain white tiled wall with a sealed metal-and-glass airlock pressure door with a handle, no readable markings; the edge of the glass cabinet in the foreground. Light and colour: cold even fluorescent light, clean and sterile. No protective suit, no gloves, no readable text including any caption such as a name on the curve, no warm yellow light, no windows. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M05_OSLO_LAB_BSL4_wariant_swiatla`** (wariant_swiatla, wejscie: M05_OSLO_LAB_BSL4_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place. Show the same view as the master image; change ONLY two things: the small vial on the bench of the glass cabinet is now empty (clear glass, no liquid), and the lens of the security camera in the upper corner is covered by one small yellow sticky note so that its red light is hidden; the lighting, walls, cabinet and everything else stay identical. Contents (only these): exactly the contents of the master image, unchanged, except the two changes described above. Keep the same camera position and framing, drawing style, architecture and furniture. No protective suit, no gloves, no people, no readable text including any caption on the curve, no warm yellow light other than the single small sticky note, no windows. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props that are not already in the master image, except the single small yellow sticky note described above.
```

### 06. `M06_SZPITAL_KORYTARZ_ODDZIALU` — KL-04a — Szpital Bielanski: korytarz oddzialu chorob zakaznych

- **Sekwencje w zakresie:** Scena 4. **Pozniejsze uzycia (poza zakresem, do ponownego uzycia):** Scena 13 (swit), Scena 14 (Aga biegnie) - poza zakresem 10 sekwencji.
- **Opis miejsca:** Dlugi korytarz oddzialu zakaznego: biale i jasnoszare powierzchnie z chlodnymi niebieskimi akcentami, drzwi sal po jednej stronie, okna po drugiej, krzesla przy scianie, kilka pustych wozkow, chlodne swiatlo fluorescencyjne i dzienne; oznaczen bez czytelnego tekstu. Szpital 'dziala' (ludzi nie rysujemy w referencji).
- **Zrodla:** A05 KL-04 pole 04a ('Szpital dziala pelna para. Halas, ruch.' [SC]; wozki, personel [R4]; chlodna fluorescencja); A02 W2; A05 SL-SZP-01 (drzwi sal, krzesla przy scianie).
- **Cytaty scenariusza (rzad 1, po nazwie sekwencji):**
  - (Scena 4) «Szpital działa pełną parą. Hałas, ruch.»
  - (Scena 4) «AGA BRYK idzie korytarzem z wynikami, czyta w ruchu.»
- **Plan stron:** Os korytarza N-S: N = dalszy koniec z zamknietymi drzwiami dwuskrzydlowymi (kierunek marszu Agi - A05 SL-SZP-01: ten sam kierunek w Scenie 4 i 14); S = koniec od klatki schodowej (drzwi przeciwpozarowe); E = sciana drzwi sal z krzeslami; W = sciana z oknami.

| ID zadania | Rola | Kadr / strona | `reference_ids` | Status zrodla |
|---|---|---|---|---|
| `M06_SZPITAL_KORYTARZ_ODDZIALU_glowny` | glowny | poludniowy koniec korytarza przy oknach, wysokosc oczu, ukosnie ku N | — | A05 KL-04a [SC]+[R4]; uklad PROPOZYCJA |
| `M06_SZPITAL_KORYTARZ_ODDZIALU_widok_N` | widok_N | srodek korytarza, kamera ku dalszemu koncowi | M06_SZPITAL_KORYTARZ_ODDZIALU_glowny | A05 KL-04a (korytarz); drzwi na koncu PROPOZYCJA |
| `M06_SZPITAL_KORYTARZ_ODDZIALU_widok_E` | widok_E | srodek korytarza, kamera ku drzwiom sal | M06_SZPITAL_KORYTARZ_ODDZIALU_glowny | A05 KL-04a [SC]+[R4] (krzesla przy scianie, wozki) |
| `M06_SZPITAL_KORYTARZ_ODDZIALU_widok_S` | widok_S | srodek korytarza, kamera ku klatce schodowej | M06_SZPITAL_KORYTARZ_ODDZIALU_glowny | klatka schodowa 'poza kadrem' (A05) -> wyglad PROPOZYCJA |
| `M06_SZPITAL_KORYTARZ_ODDZIALU_widok_W` | widok_W | srodek korytarza, kamera ku oknom | M06_SZPITAL_KORYTARZ_ODDZIALU_glowny | A05 KL-04a ('swit przez okna korytarza' PROPOZYCJA); strona W: PROPOZYCJA |

Co pokazuje kazdy widok:

- **N**: korytarz w glab ku zamknietym drzwiom dwuskrzydlowym.
- **E**: sciana drzwi sal, krzesla przy scianie, puste wozki.
- **S**: koniec z drzwiami przeciwpozarowymi do klatki schodowej.
- **W**: sciana okien, chlodne swiatlo poranne.

- **Brak wariantu:** brak w tych 10 sekwencjach (korytarz tylko w Scenie 4, ranek). Swit w Scenie 13 i Zero Day w Scenie 14 to pozniejsze sekwencje.
- **Czego NIE ma (specyficznie):** No staff, patients or visitors; no thermos; no room numbers, wall posters, hospital name or logo; no film grain; no warm golden light.
- **BRAK DANYCH:** Rzeczywisty wyglad Szpitala Bielanskiego (A05 ZL-08: bez realnych logotypow; decyzja o nazwach nalezy do wlasciciela); liczba sal; filtry tresci.
- **PROPOZYCJA (do akceptacji):** Drzwi dwuskrzydlowe na koncu N i drzwi przeciwpozarowe na koncu S. Kierunek marszu Agi = ku N (A05 SL-SZP-01: 'w ta sama strone kadru' w S4 i S14).

Opisy EN do generowania (identyczne z polem `prompt_en` w .json):

**`M06_SZPITAL_KORYTARZ_ODDZIALU_glowny`** (glowny, wejscie: brak)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Wide establishing view of a long hospital ward corridor of an infectious diseases department in daylight, clean and busy-looking but empty in this reference, with white and light grey surfaces and cool blue accents. Camera: standing at the south end of the corridor close to the window wall at eye height, looking north-north-east along the ward corridor. Contents (only these): a long corridor with a polished pale floor, closed doors of patient rooms along the right wall with a row of plain chairs against the wall and two empty medical trolleys parked beside them, tall windows with daylight along the left wall, fluorescent ceiling lights, and a closed double door at the far end; no readable signs. Light and colour: morning: cold even fluorescent light with cool daylight from the windows; clean, sharp, muted cool palette of white, grey and light blue, no warm gold. No staff, patients or visitors; no thermos; no room numbers, wall posters, hospital name or logo; no film grain; no warm golden light. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M06_SZPITAL_KORYTARZ_ODDZIALU_widok_N`** (widok_N, wejscie: M06_SZPITAL_KORYTARZ_ODDZIALU_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its north side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing in the middle of the corridor facing north. Contents (only these): the corridor receding to a closed double door at the far end, doors and chairs on the right, windows on the left, ceiling lights. Light and colour: cold even fluorescent light with cool daylight from the left. No staff, patients or visitors; no thermos; no room numbers, wall posters, hospital name or logo; no film grain; no warm golden light. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M06_SZPITAL_KORYTARZ_ODDZIALU_widok_E`** (widok_E, wejscie: M06_SZPITAL_KORYTARZ_ODDZIALU_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its east side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing in the middle of the corridor facing east toward the wall of doors. Contents (only these): the wall with several closed patient-room doors that all look exactly alike, a row of plain chairs against the wall and two empty medical trolleys. Light and colour: cold even fluorescent light, clean and flat. No staff, patients or visitors; no thermos; no room numbers, wall posters, hospital name or logo; no film grain; no warm golden light. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M06_SZPITAL_KORYTARZ_ODDZIALU_widok_S`** (widok_S, wejscie: M06_SZPITAL_KORYTARZ_ODDZIALU_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its south side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing in the middle of the corridor facing south toward the staircase end. Contents (only these): the near end of the corridor: a plain wall with a closed fire door leading to the staircase, ceiling lights. Light and colour: cold even fluorescent light, slightly dimmer. No staff, patients or visitors; no thermos; no room numbers, wall posters, hospital name or logo; no film grain; no warm golden light. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M06_SZPITAL_KORYTARZ_ODDZIALU_widok_W`** (widok_W, wejscie: M06_SZPITAL_KORYTARZ_ODDZIALU_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its west side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing in the middle of the corridor facing west toward the windows. Contents (only these): a wall of tall windows with cool morning daylight and a pale sky outside, deep sills, the floor reflecting the light. Light and colour: cool bright daylight streaming from the windows toward the viewer. No staff, patients or visitors; no thermos; no room numbers, wall posters, hospital name or logo; no film grain; no warm golden light. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

### 07. `M07_SZPITAL_SALA_PACJENTA` — KL-04b — Szpital Bielanski: sala pacjenta (oddzial chorob zakaznych)

- **Sekwencje w zakresie:** Scena 4. **Pozniejsze uzycia (poza zakresem, do ponownego uzycia):** brak w E01 (A05: sala 04b wystepuje tylko w Scenie 4).
- **Opis miejsca:** Jednoosobowa sala pacjenta: lozko szpitalne z podniesionym zaglowkiem i barierkami (zaglowek przy scianie), puste krzeslo przy lozku, miejsce do obejscia lozka z dwoch stron, zamkniete drzwi, matowe okno, chlodne swiatlo fluorescencyjne. Pacjent i personel dochodza w klipie (referencja bez ludzi).
- **Zrodla:** A05 KL-04 pole 04b ('Przy lozku - mezczyzna, okolo 45 lat', 'Goraczka'; lozko, rekawiczki [SC]; lozko przy scianie, miejsce do obejscia z dwoch stron [PROPOZYCJA]); A02 W2.
- **Cytaty scenariusza (rzad 1, po nazwie sekwencji):**
  - (Scena 4) «Aga wchodzi do sali. Przy łóżku -- mężczyzna, około 45 lat.»
- **Plan stron:** N = sciana, przy ktorej stoi zaglowek lozka; S = sciana z zamknietymi drzwiami do korytarza; E = gladka sciana (wolne miejsce do obejscia lozka); W = matowe okno (A05: 'brak okna lub okno matowe').

| ID zadania | Rola | Kadr / strona | `reference_ids` | Status zrodla |
|---|---|---|---|---|
| `M07_SZPITAL_SALA_PACJENTA_glowny` | glowny | narozne SE przy drzwiach, wysokosc oczu, ukosnie ku NW | — | A05 KL-04b [SC]+PROPOZYCJA (uklad) |
| `M07_SZPITAL_SALA_PACJENTA_widok_N` | widok_N | przy lozku, kamera ku zaglowkowi | M07_SZPITAL_SALA_PACJENTA_glowny | A05 KL-04b [SC]+[R4] |
| `M07_SZPITAL_SALA_PACJENTA_widok_E` | widok_E | srodek sali, kamera ku scianie E | M07_SZPITAL_SALA_PACJENTA_glowny | strona E: PROPOZYCJA (A05: tylko 'miejsce do obejscia z dwoch stron') |
| `M07_SZPITAL_SALA_PACJENTA_widok_S` | widok_S | srodek sali, kamera ku drzwiom | M07_SZPITAL_SALA_PACJENTA_glowny | drzwi: PROPOZYCJA |
| `M07_SZPITAL_SALA_PACJENTA_widok_W` | widok_W | srodek sali, kamera ku oknu | M07_SZPITAL_SALA_PACJENTA_glowny | A05 ('brak okna lub okno matowe') -> wybor matowego okna PROPOZYCJA |

Co pokazuje kazdy widok:

- **N**: lozko z podniesionym zaglowkiem i barierkami, puste krzeslo.
- **E**: gladka sciana, wolne miejsce przy lozku.
- **S**: zamkniete drzwi do korytarza.
- **W**: matowe okno z miekkim swiatlem dziennym.

- **Brak wariantu:** brak: sala wystepuje tylko w Scenie 4 (A05: 'nie ma stanow na osi'); wysypka i stan pacjenta to wygled postaci, nie miejsca.
- **Czego NIE ma (specyficznie):** No patient, no rash, no gloves, no IV stand, no monitors or devices, no medical staff, no readable labels; no film grain; no warm golden light.
- **BRAK DANYCH:** Rozmiar i uklad sali (A05: PROPOZYCJA); filtry tresci dla pacjenta z wysypka (poza obrazem miejsca).
- **PROPOZYCJA (do akceptacji):** Matowe okno po stronie W i drzwi po stronie S.

Opisy EN do generowania (identyczne z polem `prompt_en` w .json):

**`M07_SZPITAL_SALA_PACJENTA_glowny`** (glowny, wejscie: brak)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Wide establishing view of a small single hospital patient room of an infectious diseases ward in daylight: one bed with a raised head section and side rails, an empty bedside chair, plain easy-to-clean walls and cold fluorescent light. Camera: standing in the south-east corner by the door at eye height, looking diagonally north-west toward the bed. Contents (only these): one hospital bed with a raised head section and side rails, its head against the north wall, neatly made and empty; one plain empty chair beside the bed; free walking space on both sides of the bed; plain pale easy-to-clean walls; a frosted window in the left wall. Light and colour: cold even fluorescent light, white, grey and light blue, clean and sharp, muted colours, no warm accents. No patient, no rash, no gloves, no IV stand, no monitors or devices, no medical staff, no readable labels; no film grain; no warm golden light. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M07_SZPITAL_SALA_PACJENTA_widok_N`** (widok_N, wejscie: M07_SZPITAL_SALA_PACJENTA_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its north side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing at the foot of the bed facing north toward the head of the bed and the wall. Contents (only these): the empty bed with a raised head section and side rails, its head against the plain wall, an empty chair beside it. Light and colour: cold even fluorescent light from above. No patient, no rash, no gloves, no IV stand, no monitors or devices, no medical staff, no readable labels; no film grain; no warm golden light. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M07_SZPITAL_SALA_PACJENTA_widok_E`** (widok_E, wejscie: M07_SZPITAL_SALA_PACJENTA_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its east side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing next to the bed facing east. Contents (only these): a plain pale wall with free floor space beside the bed and the side rail of the bed at the edge of the frame. Light and colour: cold even fluorescent light, flat. No patient, no rash, no gloves, no IV stand, no monitors or devices, no medical staff, no readable labels; no film grain; no warm golden light. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M07_SZPITAL_SALA_PACJENTA_widok_S`** (widok_S, wejscie: M07_SZPITAL_SALA_PACJENTA_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its south side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing next to the bed facing south toward the door. Contents (only these): a closed plain door to the corridor in a pale wall, the empty chair at the edge of the frame. Light and colour: cold even fluorescent light, slightly dimmer. No patient, no rash, no gloves, no IV stand, no monitors or devices, no medical staff, no readable labels; no film grain; no warm golden light. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M07_SZPITAL_SALA_PACJENTA_widok_W`** (widok_W, wejscie: M07_SZPITAL_SALA_PACJENTA_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its west side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing next to the bed facing west toward the window. Contents (only these): a frosted window with soft diffuse daylight in a plain pale wall, a window sill, nothing on it. Light and colour: soft diffuse daylight from the frosted window mixed with cold fluorescent light. No patient, no rash, no gloves, no IV stand, no monitors or devices, no medical staff, no readable labels; no film grain; no warm golden light. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

### 08. `M08_STUDIO_TV_INFORMACYJNE` — KL-09 — Studio informacyjne TV (stan czysty; wstawka T-10)

- **Sekwencje w zakresie:** Wstawka T-10. **Pozniejsze uzycia (poza zakresem, do ponownego uzycia):** Wstawka T-1 (to samo studio w gorszym stanie, ta sama prezenterka) - poza zakresem 10 sekwencji; Wstawka T-5 (studio rozmowy) i Wstawka T-7 (kilka studiow) - patrz mapa sekwencji.
- **Opis miejsca:** Czyste studio informacyjne: biurko prezenterki przed niebieskim tlem, jasne rowne chlodne swiatlo studyjne, granat i biel. Referencja pokazuje samo studio (bez prezenterki, bez paska i logotypow: grafike dodaje montaz).
- **Zrodla:** A05 KL-09 (opis [SC]: 'Studio informacyjne. Prezenterka przy biurku.'; 'Studio czyste.' [R4]; granat i biel, tlo rozmyte); A02 W3.
- **Cytaty scenariusza (rzad 1, po nazwie sekwencji):**
  - (Wstawka T-10) «Kadr telewizyjny. Ton: profesjonalny. Zarządzany niepokój.»
  - (Wstawka T-10) «Studio informacyjne. Prezenterka przy biurku.»
- **Plan stron:** N = tlo i biurko od strony kamery (klasyczny kadr antenowy); S = widok odwrotny: podloga studia z jedna kamera na kolumnie (jak w obrazie glownym) i swiatlami; E i W = boki zestawu (bok biurka i krawedz tla). Studio traktujemy jako jeden zestaw; strony poza kadrem antenowym to PROPOZYCJA.

| ID zadania | Rola | Kadr / strona | `reference_ids` | Status zrodla |
|---|---|---|---|---|
| `M08_STUDIO_TV_INFORMACYJNE_glowny` | glowny | podloga studia z lewej-z przodu zestawu, wysokosc oczu, ukosnie ku biurku i tlu | — | A05 KL-09 [SC]+[R4]; kamera na kolumnie i uklad studia PROPOZYCJA |
| `M08_STUDIO_TV_INFORMACYJNE_widok_N` | widok_N | kadr antenowy: biurko i tlo od frontu | M08_STUDIO_TV_INFORMACYJNE_glowny | A05 REF-TV-01 (PROPOZYCJA) |
| `M08_STUDIO_TV_INFORMACYJNE_widok_E` | widok_E | z prawej strony zestawu (bok biurka i tla) | M08_STUDIO_TV_INFORMACYJNE_glowny | strona E: PROPOZYCJA (A05: uklad studia BRAK DANYCH) |
| `M08_STUDIO_TV_INFORMACYJNE_widok_S` | widok_S | widok odwrotny: od biurka ku podlodze studia | M08_STUDIO_TV_INFORMACYJNE_glowny | strona S: PROPOZYCJA (A05 nie opisuje zaplecza studia) |
| `M08_STUDIO_TV_INFORMACYJNE_widok_W` | widok_W | z lewej strony zestawu (bok biurka i tla) | M08_STUDIO_TV_INFORMACYJNE_glowny | strona W: PROPOZYCJA |

Co pokazuje kazdy widok:

- **N**: biurko prezenterki wsrodku, niebieskie tlo (klasyczny kadr antenowy).
- **E**: bok biurka i krawedz panelu tla.
- **S**: podloga studia z jedna kamera na kolumnie (jak w obrazie glownym), swiatla pod sufitem.
- **W**: drugi bok biurka i krawedz panelu tla.

- **Brak wariantu:** brak w 10 sekwencjach: stan 'brudny' studia to Wstawka T-1 (poza zakresem). Wstawka T-10 pokazuje studio czyste.
- **Czego NIE ma (specyficznie):** No presenter, no on-screen graphics, no lower-third bar, no channel logos, no text, no tickers, no screens with content; no broadcast compression artifacts.
- **BRAK DANYCH:** Wyglad studia (A05: BRAK DANYCH poza 'niebieskie tlo, biurko'); zaplecze studia; format i artefakty kadru TV (realizuje montaz).
- **PROPOZYCJA (do akceptacji):** Jedna kamera na kolumnie jako neutralne wyposazenie studia (obraz glowny i widok S, ta sama liczba) oraz wzor tla (bez tekstu).

Opisy EN do generowania (identyczne z polem `prompt_en` w .json):

**`M08_STUDIO_TV_INFORMACYJNE_glowny`** (glowny, wejscie: brak)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Wide establishing view of a clean television news studio: a plain presenter's desk in front of a blue backdrop under bright even cool studio light, with a dark studio space around the set. Camera: standing on the studio floor to the left-front of the set at eye height, looking diagonally toward the desk and the backdrop. Contents (only these): a plain presenter's desk with a blank surface in front of a large blue backdrop with a soft abstract geometric pattern (no text), bright even cool studio lights hanging above, dark studio space and floor around the set, one television camera on a pedestal at the edge of the frame. Light and colour: bright even cool studio light, a palette of navy, blue and white, clean and sharp. No presenter, no on-screen graphics, no lower-third bar, no channel logos, no text, no tickers, no screens with content; no broadcast compression artifacts. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M08_STUDIO_TV_INFORMACYJNE_widok_N`** (widok_N, wejscie: M08_STUDIO_TV_INFORMACYJNE_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its north side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing in the camera position facing north toward the desk and the backdrop. Contents (only these): the plain presenter's desk centred in front of the large blue backdrop with a soft abstract geometric pattern (no text), the dark studio floor in front. Light and colour: bright even cool studio light, symmetrical and flat. No presenter, no on-screen graphics, no lower-third bar, no channel logos, no text, no tickers, no screens with content; no broadcast compression artifacts. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M08_STUDIO_TV_INFORMACYJNE_widok_E`** (widok_E, wejscie: M08_STUDIO_TV_INFORMACYJNE_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its east side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing at the right side of the set facing east toward the side of the desk and the edge of the backdrop. Contents (only these): the side of the plain desk and the edge of the blue backdrop panel with the dark studio space behind it, studio lights above. Light and colour: bright cool light from the studio lights above, a deep darker space at the right of the frame. No presenter, no on-screen graphics, no lower-third bar, no channel logos, no text, no tickers, no screens with content; no broadcast compression artifacts. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M08_STUDIO_TV_INFORMACYJNE_widok_S`** (widok_S, wejscie: M08_STUDIO_TV_INFORMACYJNE_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its south side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing behind the desk facing south toward the studio floor and the camera side. Contents (only these): the dark studio floor with one television camera on a pedestal pointing toward the desk, a row of studio lights hanging above, dark studio walls. Light and colour: mostly dark studio space lit from above by cool studio lights, a few cool highlights on the camera. No presenter, no on-screen graphics, no lower-third bar, no channel logos, no text, no tickers, no screens with content; no broadcast compression artifacts. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M08_STUDIO_TV_INFORMACYJNE_widok_W`** (widok_W, wejscie: M08_STUDIO_TV_INFORMACYJNE_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its west side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing at the left side of the set facing west toward the side of the desk and the edge of the backdrop. Contents (only these): the other side of the plain desk and the edge of the blue backdrop panel with the dark studio space behind it, studio lights above. Light and colour: bright even cool studio light, a darker space at the left of the frame. No presenter, no on-screen graphics, no lower-third bar, no channel logos, no text, no tickers, no screens with content; no broadcast compression artifacts. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

### 09. `M09_UW_LABORATORIUM_TABLICA` — KL-05 (laboratorium P2) — Uniwersytet Warszawski: laboratorium z tablica (epoka P2, pozny wieczor)

- **Sekwencje w zakresie:** Blok P2. **Pozniejsze uzycia (poza zakresem, do ponownego uzycia):** brak w E01 (laboratorium UW wystepuje tylko w P2).
- **Opis miejsca:** Pracownia naukowa w poznym wieczorze: jedna duza ciemnozielona tablica z wspolnym schematem w dwoch kolorach kredy (nieczytelnym), lampy biurowe, ciemne okna, biurka i krzesla przy tablicy. Tablica z dwoma kolorami pisma jest motywem kluczowym (A06).
- **Zrodla:** A05 KL-05 (laboratorium P2: 'Laboratorium, pozny wieczor. Vera i Marek przy tej samej tablicy.', 'Dwa kolory pisma - jej i jego' [SC]; lampy biurowe [R4]); A02 W5; A06 12.08.
- **Cytaty scenariusza (rzad 1, po nazwie sekwencji):**
  - (Blok P2) «Laboratorium, późny wieczór. Vera i Marek przy tej samej tablicy.»
  - (Blok P2) «Na tablicy: wspólny schemat. Dwa kolory pisma -- jej i jego.»
- **Plan stron:** N = sciana z duza tablica; S = sciana z drzwiami; E = sciana z ciemnymi oknami (noc); W = sciana z lawami laboratoryjnymi.

| ID zadania | Rola | Kadr / strona | `reference_ids` | Status zrodla |
|---|---|---|---|---|
| `M09_UW_LABORATORIUM_TABLICA_glowny` | glowny | narozne SE przy drzwiach, wysokosc oczu, ukosnie ku NW | — | A05 KL-05 [SC]+[R4]; uklad PROPOZYCJA; kolory kredy: ZALOZENIE A05 |
| `M09_UW_LABORATORIUM_TABLICA_widok_N` | widok_N | sprzed tablicy, kamera ku tablicy | M09_UW_LABORATORIUM_TABLICA_glowny | A05 KL-05 [SC] (tablica, dwa kolory pisma) |
| `M09_UW_LABORATORIUM_TABLICA_widok_E` | widok_E | srodek pracowni, kamera ku oknom | M09_UW_LABORATORIUM_TABLICA_glowny | A05 ('pozny wieczor' [SC]); okna po stronie E: PROPOZYCJA |
| `M09_UW_LABORATORIUM_TABLICA_widok_S` | widok_S | srodek pracowni, kamera ku drzwiom | M09_UW_LABORATORIUM_TABLICA_glowny | strona S: PROPOZYCJA |
| `M09_UW_LABORATORIUM_TABLICA_widok_W` | widok_W | srodek pracowni, kamera ku lawom | M09_UW_LABORATORIUM_TABLICA_glowny | strona W: PROPOZYCJA ('laboratorium' [SC]) |

Co pokazuje kazdy widok:

- **N**: duza tablica z diagramem w dwoch kolorach kredy (nieczytelnym); dwa krzesla.
- **E**: ciemne okna (noc), biurko z rozlozonymi papierami.
- **S**: sciana z drzwiami (gladka, bez wyposazenia).
- **W**: lawy laboratoryjne z polka i lampa biurowa.

- **Brak wariantu:** brak: P2 pokazuje laboratorium jednym stanem (pozny wieczor); mieszkanie w P2 to osobne miejsce (M10).
- **Czego NIE ma (specyficznie):** No people, no legible chalk writing, no equipment brands, no modern computers or smartphones; nothing on the blackboard that reads as letters or digits.
- **BRAK DANYCH:** Polozenie tablicy, okien i drzwi (A05: 'Strony ustala REF-UW-01'); wyglad aparatury; pora roku.
- **PROPOZYCJA (do akceptacji):** Kolory kredy: biala i zolta (ZALOZENIE z A05, SC mowi tylko 'dwa kolory'). Lawy laboratoryjne po stronie W.

Opisy EN do generowania (identyczne z polem `prompt_en` w .json):

**`M09_UW_LABORATORIUM_TABLICA_glowny`** (glowny, wejscie: brak)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Wide establishing view of an academic research laboratory late in the evening with one large dark-green blackboard, lit by warm office lamps, with dark windows. Camera: standing in the south-east corner by the door at eye height, looking diagonally north-west toward the blackboard. Contents (only these): one large dark-green blackboard on the far wall covered with a shared diagram drawn in two different colours of chalk, white and yellow, made of abstract lines, boxes and arrows with no letters or digits; two chairs standing close together near the board; a plain desk with a few scattered papers; laboratory benches along the left wall; dark windows showing the night on the right; a few lit office lamps. Light and colour: late evening: warm office lamps lighting the room, darkness in the windows, soft lifted shadows; a faded warm-neutral palette (beige, faded gold, olive, matte brown). No people, no legible chalk writing, no equipment brands, no modern computers or smartphones; nothing on the blackboard that reads as letters or digits. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M09_UW_LABORATORIUM_TABLICA_widok_N`** (widok_N, wejscie: M09_UW_LABORATORIUM_TABLICA_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its north side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing in the middle of the room facing north toward the blackboard. Contents (only these): the large dark-green blackboard filling the wall with a shared diagram in two colours of chalk, white and yellow, abstract lines, boxes and arrows with no letters or digits; a chalk tray; two chairs near the board in the foreground. Light and colour: warm office lamp light from above and from the sides, evening, soft shadows. No people, no legible chalk writing, no equipment brands, no modern computers or smartphones; nothing on the blackboard that reads as letters or digits. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M09_UW_LABORATORIUM_TABLICA_widok_E`** (widok_E, wejscie: M09_UW_LABORATORIUM_TABLICA_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its east side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing in the middle of the room facing east toward the windows. Contents (only these): tall dark windows showing the night outside with the room's lamps reflected faintly in the glass, window sills, a desk with a few scattered papers near the glass. Light and colour: warm lamp light inside against the dark night in the windows. No people, no legible chalk writing, no equipment brands, no modern computers or smartphones; nothing on the blackboard that reads as letters or digits. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M09_UW_LABORATORIUM_TABLICA_widok_S`** (widok_S, wejscie: M09_UW_LABORATORIUM_TABLICA_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its south side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing in the middle of the room facing south toward the door. Contents (only these): a closed plain door in a bare pale wall; the backs of two chairs at the edge of the frame. Light and colour: warm office lamp light, slightly dimmer near the door. No people, no legible chalk writing, no equipment brands, no modern computers or smartphones; nothing on the blackboard that reads as letters or digits. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M09_UW_LABORATORIUM_TABLICA_widok_W`** (widok_W, wejscie: M09_UW_LABORATORIUM_TABLICA_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its west side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing in the middle of the room facing west toward the laboratory benches. Contents (only these): plain laboratory benches along the wall with a shelf above and an office lamp on one bench. Light and colour: warm office lamp light on the benches, soft shadows. No people, no legible chalk writing, no equipment brands, no modern computers or smartphones; nothing on the blackboard that reads as letters or digits. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

### 10. `M10_KUCHNIA_VERA_MAREK` — KL-06 — Mieszkanie Very i Marka: kuchnia (epoka P2)

- **Sekwencje w zakresie:** Blok P2. **Pozniejsze uzycia (poza zakresem, do ponownego uzycia):** Blok P3 (kuchnia ok. 14 lat pozniej, noc; czy to ta sama kuchnia - pytanie A05 Q13, otwarte; wariant poza zakresem 10 sekwencji).
- **Opis miejsca:** Mala, cieplo oswietlona, codzienna kuchnia rodzinna: kuchenka z garnkiem, stol z krzeslami, lodowka, zlew pod oknem na miasto, krzeselko dzieciece przy scianie (puste), drzwi do pokoju dziecka (dziecko jest gdzies w pokoju).
- **Zrodla:** A05 KL-06 (opis [SC]: 'Mala kuchnia. Vera przy kuchence, Marek czyta przy stole.', 'krzeselko dzieciece ... Puste'; cieple swiatlo kuchni [R4]); A02 W5; A06 12.08.
- **Cytaty scenariusza (rzad 1, po nazwie sekwencji):**
  - (Blok P2) «Cięcie. Mieszkanie. Inny dzień.»
  - (Blok P2) «Mała kuchnia. Vera przy kuchence, Marek czyta przy stole. Przy ścianie -- krzesełko dziecięce. Puste -- dziecko gdzieś w pokoju, słychać zabawę.»
- **Plan stron:** N = sciana ze zlewem pod oknem na miasto; E = sciana z kuchenka (garnek) i lodowka; S = sciana z drzwiami wejsciowymi i przejsciem do pokoju dziecka; W = strona ze stolem, krzeslami i krzeselkiem dzieciecym przy scianie.

| ID zadania | Rola | Kadr / strona | `reference_ids` | Status zrodla |
|---|---|---|---|---|
| `M10_KUCHNIA_VERA_MAREK_glowny` | glowny | narozne SW, wysokosc oczu, ukosnie ku NE | — | A05 KL-06 [SC]+[R4]; uklad PROPOZYCJA |
| `M10_KUCHNIA_VERA_MAREK_widok_N` | widok_N | przy stole, kamera ku zlewowi i oknu | M10_KUCHNIA_VERA_MAREK_glowny | A05 KL-06 (zlew pod oknem na miasto: PROPOZYCJA ukladu) |
| `M10_KUCHNIA_VERA_MAREK_widok_E` | widok_E | przy stole, kamera ku kuchence i lodowce | M10_KUCHNIA_VERA_MAREK_glowny | A05 KL-06 [SC] (kuchenka, garnek, lodowka) |
| `M10_KUCHNIA_VERA_MAREK_widok_S` | widok_S | przy stole, kamera ku drzwiom | M10_KUCHNIA_VERA_MAREK_glowny | drzwi i przejscie: A05 ('drzwiami do pokoju dzieciecego') + PROPOZYCJA |
| `M10_KUCHNIA_VERA_MAREK_widok_W` | widok_W | przy zlewie, kamera ku stolowi i krzeselku | M10_KUCHNIA_VERA_MAREK_glowny | A05 KL-06 [SC] (krzeselko dzieciece przy scianie, stol) |

Co pokazuje kazdy widok:

- **N**: zlew pod oknem z widokiem na miasto.
- **E**: kuchenka z garnkiem, lodowka.
- **S**: sciana z drzwiami wejsciowymi i przejsciem do pokoju dziecka.
- **W**: stol z krzeslami, puste krzeselko dzieciece przy scianie.

- **Brak wariantu:** brak w 10 sekwencjach: kuchnia pojawia sie w P2 ('Inny dzien'), wariant nocny P3 jest poza zakresem i zalezy od otwartej decyzji o identycznosci kuchni (A05 Q13).
- **Czego NIE ma (specyficznie):** No people, no child, no toys, no spoon in hand, no soup, no printouts or binders, no radio or television, no readable labels or calendar.
- **BRAK DANYCH:** Pora dnia w P2 ('Inny dzien' - SC; swiatlo: A05 BRAK DANYCH, PROPOZYCJA lampa + miekkie swiatlo okna); uklad kuchni; czy kuchnia jest ta sama w P3 (otwarte).
- **PROPOZYCJA (do akceptacji):** Zlew pod oknem (A05 SL-MVM-03 umieszcza go tak dla P3), drzwi do pokoju dziecka po stronie S.

Opisy EN do generowania (identyczne z polem `prompt_en` w .json):

**`M10_KUCHNIA_VERA_MAREK_glowny`** (glowny, wejscie: brak)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Wide establishing view of a small warm family kitchen in an apartment in Warsaw, everyday and lived-in, in an older decade. Camera: standing in the south-west corner at eye height, looking diagonally north-east across the kitchen. Contents (only these): a sink under a window looking out over the city on the far left wall; a stove with a pot on it and a refrigerator on the right wall; a small dining table with a few chairs in the foreground left; an empty child's high chair standing against the wall; a doorway to another room. Light and colour: warm interior lamp light with soft muted daylight from the window; warm yellow-beige palette with wooden furniture, slightly faded; cosy and ordinary. No people, no child, no toys, no spoon in hand, no soup, no printouts or binders, no radio or television, no readable labels or calendar. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M10_KUCHNIA_VERA_MAREK_widok_N`** (widok_N, wejscie: M10_KUCHNIA_VERA_MAREK_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its north side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing in the middle of the kitchen facing north toward the window and the sink. Contents (only these): a window above a kitchen sink looking out over the city rooftops under a soft muted sky, a counter with cabinets. Light and colour: soft muted daylight from the window, warm lamp glow from behind the viewer. No people, no child, no toys, no spoon in hand, no soup, no printouts or binders, no radio or television, no readable labels or calendar. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M10_KUCHNIA_VERA_MAREK_widok_E`** (widok_E, wejscie: M10_KUCHNIA_VERA_MAREK_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its east side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing in the middle of the kitchen facing east toward the stove and the refrigerator. Contents (only these): a stove with a pot standing on it and a wooden counter, a refrigerator at the end of the wall, cabinets above. Light and colour: warm lamp light from above, soft shadows. No people, no child, no toys, no spoon in hand, no soup, no printouts or binders, no radio or television, no readable labels or calendar. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M10_KUCHNIA_VERA_MAREK_widok_S`** (widok_S, wejscie: M10_KUCHNIA_VERA_MAREK_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its south side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing in the middle of the kitchen facing south toward the entrance side. Contents (only these): the wall with the closed entrance door and an open doorway leading to the child's room, the end of the wooden table at the edge of the frame. Light and colour: warm lamp light, a little dimmer. No people, no child, no toys, no spoon in hand, no soup, no printouts or binders, no radio or television, no readable labels or calendar. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M10_KUCHNIA_VERA_MAREK_widok_W`** (widok_W, wejscie: M10_KUCHNIA_VERA_MAREK_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its west side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing near the sink facing west toward the table. Contents (only these): a small wooden dining table with a few chairs and an empty child's high chair standing against the wall, a lamp hanging over the table. Light and colour: warm lamp light over the table, cosy shadows. No people, no child, no toys, no spoon in hand, no soup, no printouts or binders, no radio or television, no readable labels or calendar. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

### 11. `M11_SZPITAL_WEJSCIE_KOLEJKA` — KL-11 O3 (kolejka przed szpitalem) — Wejscie do szpitala w Warszawie (miejsce kolejki, wstawka medialna T-7)

- **Sekwencje w zakresie:** Wstawka T-7. **Pozniejsze uzycia (poza zakresem, do ponownego uzycia):** brak w E01 (A05: wiersz O3 tylko Wstawka T-7).
- **Status: OPCJONALNE** (miejsce wstawki medialnej bez opisu wygladu w zrodlach; patrz pytanie ABC Q1). Mozna pominac bez wplywu na pozostale miejsca.
- **Opis miejsca:** Zewnetrzne wejscie do zwyklego miejskiego szpitala, szeroki chodnik przed nim (miejsce, gdzie ustawia sie kolejka). Wyglad budynku: BRAK DANYCH; caly opis to PROPOZYCJA. Kolejka (ludzie) dochodzi w klipie telewizyjnym, nie w referencji.
- **Zrodla:** Scenariusz Wstawka T-7: 'Kolejka przed szpitalem w Warszawie -- dluga, spokojna.'; A05 KL-11 wiersz O3 (bez czytelnych szyldow; dwie osobne kolejki). Czy to Szpital Bielanski (KL-04): BRAK DANYCH (scenariusz mowi 'szpitalem w Warszawie').
- **Cytaty scenariusza (rzad 1, po nazwie sekwencji):**
  - (Wstawka T-7) «Kolejka przed szpitalem w Warszawie -- długa, spokojna.»
- **Plan stron:** N = front budynku z wejsciem; S = widok od wejscia ku ulicy (chodnik, jezdnia); E i W = fasada wzdluz chodnika ogladana z dwoch przeciwnych stron wejscia (E: kamera na zachod od wejscia, wejscie w oddali po lewej; W: kamera na wschod od wejscia, wejscie w oddali po prawej). Rozroznienie E/W to PROPOZYCJA (plan stron: BRAK DANYCH).

| ID zadania | Rola | Kadr / strona | `reference_ids` | Status zrodla |
|---|---|---|---|---|
| `M11_SZPITAL_WEJSCIE_KOLEJKA_glowny` | glowny | naroznik SW na chodniku, wysokosc oczu, ukosnie ku NE na wejscie | — | BRAK DANYCH wygladu; caly opis PROPOZYCJA |
| `M11_SZPITAL_WEJSCIE_KOLEJKA_widok_N` | widok_N | na wprost wejscia | M11_SZPITAL_WEJSCIE_KOLEJKA_glowny | PROPOZYCJA |
| `M11_SZPITAL_WEJSCIE_KOLEJKA_widok_E` | widok_E | kilka metrow na zachod od wejscia, wzdluz fasady na wschod; wejscie w oddali po lewej | M11_SZPITAL_WEJSCIE_KOLEJKA_glowny | PROPOZYCJA; Rozroznienie E/W = tylko wzgledne polozenie wejscia/witryny z obrazu glownego w kadrze; plan stron: BRAK DANYCH. |
| `M11_SZPITAL_WEJSCIE_KOLEJKA_widok_S` | widok_S | od wejscia ku ulicy | M11_SZPITAL_WEJSCIE_KOLEJKA_glowny | PROPOZYCJA |
| `M11_SZPITAL_WEJSCIE_KOLEJKA_widok_W` | widok_W | kilka metrow na wschod od wejscia, wzdluz fasady na zachod; wejscie w oddali po prawej | M11_SZPITAL_WEJSCIE_KOLEJKA_glowny | PROPOZYCJA; Rozroznienie E/W = tylko wzgledne polozenie wejscia/witryny z obrazu glownego w kadrze; plan stron: BRAK DANYCH. |

Co pokazuje kazdy widok:

- **N**: wejscie dwuskrzydlowe pod daszkiem.
- **E**: fasada po lewej z wejsciem w oddali, pusty chodnik po prawej (kamera na zachod od wejscia).
- **S**: chodnik, krawezniki, ulica.
- **W**: fasada po prawej z wejsciem w oddali, pusty chodnik po lewej (kamera na wschod od wejscia).

- **Brak wariantu:** brak: Wstawka T-7 pokazuje jeden stan.
- **Czego NIE ma (specyficznie):** No queue, no people, no ambulance, no cars, no hospital name, no cross or other sign symbols, no text, no masks or props.
- **BRAK DANYCH:** Wyglad budynku i wejscia; tozsamosc ze szpitalem z Sceny 4 (KL-04); ujecie jest kadrem telewizyjnym (format: montaz).
- **PROPOZYCJA (do akceptacji):** Cale miejsce jako PROPOZYCJA opcjonalna; wlasciciel moze je pominac (pytanie ABC Q1).

Opisy EN do generowania (identyczne z polem `prompt_en` w .json):

**`M11_SZPITAL_WEJSCIE_KOLEJKA_glowny`** (glowny, wejscie: brak)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Wide establishing view of the exterior entrance of a plain modern city hospital building in Warsaw on an ordinary day, with a wide empty pavement in front of it. Camera: standing on the pavement at the south-west of the entrance at eye height, looking diagonally north-east toward the entrance. Contents (only these): a plain pale hospital facade with a glass double-door entrance under a small canopy, a few rows of windows, a wide paved pavement in front and a low curb, empty; no signs with text. Light and colour: ordinary daytime, even cool-neutral light, a pale grey-blue sky, muted colours. No queue, no people, no ambulance, no cars, no hospital name, no cross or other sign symbols, no text, no masks or props. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M11_SZPITAL_WEJSCIE_KOLEJKA_widok_N`** (widok_N, wejscie: M11_SZPITAL_WEJSCIE_KOLEJKA_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its north side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing on the pavement facing north toward the entrance. Contents (only these): the glass double-door entrance under a small canopy in a plain pale facade, the wide empty pavement in front of it. Light and colour: even cool-neutral daylight. No queue, no people, no ambulance, no cars, no hospital name, no cross or other sign symbols, no text, no masks or props. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M11_SZPITAL_WEJSCIE_KOLEJKA_widok_E`** (widok_E, wejscie: M11_SZPITAL_WEJSCIE_KOLEJKA_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its east side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing on the pavement a few metres west of the entrance, facing east along the facade. Contents (only these): the plain pale facade with rows of windows running along the left side of the frame, the glass double-door entrance under its small canopy visible in the middle distance on the left, a wide empty pavement and a low curb on the right, a street edge beyond. Light and colour: even cool-neutral daylight. No queue, no people, no ambulance, no cars, no hospital name, no cross or other sign symbols, no text, no masks or props. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M11_SZPITAL_WEJSCIE_KOLEJKA_widok_S`** (widok_S, wejscie: M11_SZPITAL_WEJSCIE_KOLEJKA_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its south side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing in front of the entrance facing south toward the street. Contents (only these): the wide empty pavement and curb in the foreground, an empty street and plain buildings across the street, a pale sky. Light and colour: even cool-neutral daylight. No queue, no people, no ambulance, no cars, no hospital name, no cross or other sign symbols, no text, no masks or props. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M11_SZPITAL_WEJSCIE_KOLEJKA_widok_W`** (widok_W, wejscie: M11_SZPITAL_WEJSCIE_KOLEJKA_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its west side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing on the pavement a few metres east of the entrance, facing west along the facade. Contents (only these): the plain pale facade with rows of windows running along the right side of the frame, the glass double-door entrance under its small canopy visible in the middle distance on the right, a wide empty pavement and a low curb on the left, a street edge beyond. Light and colour: even cool-neutral daylight. No queue, no people, no ambulance, no cars, no hospital name, no cross or other sign symbols, no text, no masks or props. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

### 12. `M12_APTEKA_KOLEJKA` — KL-11 O3 (kolejka przed apteka) — Apteka w Warszawie (miejsce kolejki, wstawka medialna T-7)

- **Sekwencje w zakresie:** Wstawka T-7. **Pozniejsze uzycia (poza zakresem, do ponownego uzycia):** brak w E01 (A05: wiersz O3 tylko Wstawka T-7).
- **Status: OPCJONALNE** (miejsce wstawki medialnej bez opisu wygladu w zrodlach; patrz pytanie ABC Q1). Mozna pominac bez wplywu na pozostale miejsca.
- **Opis miejsca:** Zewnetrzna witryna malej osiedlowej apteki: szklane drzwi i duza witryna, chodnik przed nia (miejsce kolejki). Wyglad: BRAK DANYCH; caly opis to PROPOZYCJA. Maseczki i kolejka dochodza w klipie, nie w referencji.
- **Zrodla:** Scenariusz Wstawka T-7: 'Kolejka przed apteka -- wykupione maseczki.'; A05 KL-11 wiersz O3 (bez czytelnych szyldow). Wyglad apteki: BRAK DANYCH.
- **Cytaty scenariusza (rzad 1, po nazwie sekwencji):**
  - (Wstawka T-7) «Kolejka przed apteką -- wykupione maseczki.»
- **Plan stron:** N = witryna apteki z drzwiami; S = widok od apteki ku ulicy; E i W = fasady kamienic wzdluz chodnika ogladane z dwoch przeciwnych stron apteki (E: kamera na zachod od apteki, witryna w oddali po lewej; W: kamera na wschod od apteki, witryna w oddali po prawej). Rozroznienie E/W to PROPOZYCJA (plan stron: BRAK DANYCH).

| ID zadania | Rola | Kadr / strona | `reference_ids` | Status zrodla |
|---|---|---|---|---|
| `M12_APTEKA_KOLEJKA_glowny` | glowny | chodnik na SW od wejscia, wysokosc oczu, ukosnie ku NE | — | BRAK DANYCH wygladu; caly opis PROPOZYCJA |
| `M12_APTEKA_KOLEJKA_widok_N` | widok_N | na wprost witryny | M12_APTEKA_KOLEJKA_glowny | PROPOZYCJA |
| `M12_APTEKA_KOLEJKA_widok_E` | widok_E | kilka metrow na zachod od apteki, wzdluz ulicy na wschod; witryna apteki w oddali po lewej | M12_APTEKA_KOLEJKA_glowny | PROPOZYCJA; Rozroznienie E/W = tylko wzgledne polozenie wejscia/witryny z obrazu glownego w kadrze; plan stron: BRAK DANYCH. |
| `M12_APTEKA_KOLEJKA_widok_S` | widok_S | od apteki ku ulicy | M12_APTEKA_KOLEJKA_glowny | PROPOZYCJA |
| `M12_APTEKA_KOLEJKA_widok_W` | widok_W | kilka metrow na wschod od apteki, wzdluz ulicy na zachod; witryna apteki w oddali po prawej | M12_APTEKA_KOLEJKA_glowny | PROPOZYCJA; Rozroznienie E/W = tylko wzgledne polozenie wejscia/witryny z obrazu glownego w kadrze; plan stron: BRAK DANYCH. |

Co pokazuje kazdy widok:

- **N**: drzwi i witryna apteki.
- **E**: witryna apteki w oddali po lewej, fasady kamienic po lewej, pusty chodnik po prawej (kamera na zachod od apteki).
- **S**: ulica i fasady po drugiej stronie.
- **W**: witryna apteki w oddali po prawej, fasady kamienic po prawej, pusty chodnik po lewej (kamera na wschod od apteki).

- **Brak wariantu:** brak: Wstawka T-7 pokazuje jeden stan.
- **Czego NIE ma (specyficznie):** No queue, no people, no cross or other sign symbols, no text on awnings or windows, no products or masks in the window, no cars.
- **BRAK DANYCH:** Wyglad apteki i jej polozenie; ujecie jest kadrem telewizyjnym (format: montaz).
- **PROPOZYCJA (do akceptacji):** Cale miejsce jako PROPOZYCJA opcjonalna; wlasciciel moze je pominac (pytanie ABC Q1).

Opisy EN do generowania (identyczne z polem `prompt_en` w .json):

**`M12_APTEKA_KOLEJKA_glowny`** (glowny, wejscie: brak)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Wide establishing view of the exterior of a small neighbourhood pharmacy shopfront on an ordinary Warsaw street in daytime, with a glass door, a large display window and a pavement in front. Camera: standing on the pavement to the south-west of the shop at eye height, looking diagonally north-east toward the shopfront. Contents (only these): a shopfront on the ground floor of a pale city tenement building: a glass door and a large display window with a plain blank awning, no readable sign; neighbouring facades along a paved pavement with a low curb; empty. Light and colour: ordinary daytime, even cool-neutral light, pale sky, muted colours. No queue, no people, no cross or other sign symbols, no text on awnings or windows, no products or masks in the window, no cars. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M12_APTEKA_KOLEJKA_widok_N`** (widok_N, wejscie: M12_APTEKA_KOLEJKA_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its north side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing on the pavement facing north toward the shopfront. Contents (only these): the glass door and the large display window with a plain blank awning above, pale tenement wall around, the empty pavement in front. Light and colour: even cool-neutral daylight. No queue, no people, no cross or other sign symbols, no text on awnings or windows, no products or masks in the window, no cars. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M12_APTEKA_KOLEJKA_widok_E`** (widok_E, wejscie: M12_APTEKA_KOLEJKA_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its east side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing on the pavement a few metres west of the shop, facing east along the street. Contents (only these): the pharmacy shopfront (glass door, large display window, plain blank awning) in the middle distance on the left, pale tenement facades with ground-floor shopfronts continuing along the left side of the frame, the empty pavement and a low curb on the right. Light and colour: even cool-neutral daylight. No queue, no people, no cross or other sign symbols, no text on awnings or windows, no products or masks in the window, no cars. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M12_APTEKA_KOLEJKA_widok_S`** (widok_S, wejscie: M12_APTEKA_KOLEJKA_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its south side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing in front of the shop facing south toward the street. Contents (only these): the empty pavement and curb, an empty street and pale tenement facades across the street, a pale sky. Light and colour: even cool-neutral daylight. No queue, no people, no cross or other sign symbols, no text on awnings or windows, no products or masks in the window, no cars. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

**`M12_APTEKA_KOLEJKA_widok_W`** (widok_W, wejscie: M12_APTEKA_KOLEJKA_glowny)

```text
Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic look, 16:9 widescreen composition. Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its west side (the words north, east, south and west are only working labels of the place plan, not compass directions). Camera: standing on the pavement a few metres east of the shop, facing west along the street. Contents (only these): the pharmacy shopfront (glass door, large display window, plain blank awning) in the middle distance on the right, pale tenement facades with ground-floor shopfronts continuing along the right side of the frame, the empty pavement and a low curb on the left. Light and colour: even cool-neutral daylight. No queue, no people, no cross or other sign symbols, no text on awnings or windows, no products or masks in the window, no cars. Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames; any objects, furniture or props other than those listed above.
```

## 6. Lancuch referencji i kolejnosc generowania

Graf jest plaski (glebokosc 1) i bez cykli: obraz glowny nie ma wejsc; kazdy widok i wariant tego samego miejsca ma jedno wejscie = obraz glowny tego miejsca. Miejsca sa niezalezne od siebie.

```text
M01_NOWY_SWIAT_MUREK_glowny
  +-- M01_NOWY_SWIAT_MUREK_widok_N
  +-- M01_NOWY_SWIAT_MUREK_widok_E
  +-- M01_NOWY_SWIAT_MUREK_widok_S
  +-- M01_NOWY_SWIAT_MUREK_widok_W
M02_PSE_SALA_glowny
  +-- M02_PSE_SALA_widok_N
  +-- M02_PSE_SALA_widok_E
  +-- M02_PSE_SALA_widok_S
  +-- M02_PSE_SALA_widok_W
  +-- M02_PSE_SALA_wariant_swiatla
M03_UW_KORYTARZ_WYDZIALU_glowny
  +-- M03_UW_KORYTARZ_WYDZIALU_widok_N
  +-- M03_UW_KORYTARZ_WYDZIALU_widok_E
  +-- M03_UW_KORYTARZ_WYDZIALU_widok_S
  +-- M03_UW_KORYTARZ_WYDZIALU_widok_W
M04_UW_GABINET_DABROWSKIEGO_glowny
  +-- M04_UW_GABINET_DABROWSKIEGO_widok_N
  +-- M04_UW_GABINET_DABROWSKIEGO_widok_E
  +-- M04_UW_GABINET_DABROWSKIEGO_widok_S
  +-- M04_UW_GABINET_DABROWSKIEGO_widok_W
M05_OSLO_LAB_BSL4_glowny
  +-- M05_OSLO_LAB_BSL4_widok_N
  +-- M05_OSLO_LAB_BSL4_widok_E
  +-- M05_OSLO_LAB_BSL4_widok_S
  +-- M05_OSLO_LAB_BSL4_widok_W
  +-- M05_OSLO_LAB_BSL4_wariant_swiatla
M06_SZPITAL_KORYTARZ_ODDZIALU_glowny
  +-- M06_SZPITAL_KORYTARZ_ODDZIALU_widok_N
  +-- M06_SZPITAL_KORYTARZ_ODDZIALU_widok_E
  +-- M06_SZPITAL_KORYTARZ_ODDZIALU_widok_S
  +-- M06_SZPITAL_KORYTARZ_ODDZIALU_widok_W
M07_SZPITAL_SALA_PACJENTA_glowny
  +-- M07_SZPITAL_SALA_PACJENTA_widok_N
  +-- M07_SZPITAL_SALA_PACJENTA_widok_E
  +-- M07_SZPITAL_SALA_PACJENTA_widok_S
  +-- M07_SZPITAL_SALA_PACJENTA_widok_W
M08_STUDIO_TV_INFORMACYJNE_glowny
  +-- M08_STUDIO_TV_INFORMACYJNE_widok_N
  +-- M08_STUDIO_TV_INFORMACYJNE_widok_E
  +-- M08_STUDIO_TV_INFORMACYJNE_widok_S
  +-- M08_STUDIO_TV_INFORMACYJNE_widok_W
M09_UW_LABORATORIUM_TABLICA_glowny
  +-- M09_UW_LABORATORIUM_TABLICA_widok_N
  +-- M09_UW_LABORATORIUM_TABLICA_widok_E
  +-- M09_UW_LABORATORIUM_TABLICA_widok_S
  +-- M09_UW_LABORATORIUM_TABLICA_widok_W
M10_KUCHNIA_VERA_MAREK_glowny
  +-- M10_KUCHNIA_VERA_MAREK_widok_N
  +-- M10_KUCHNIA_VERA_MAREK_widok_E
  +-- M10_KUCHNIA_VERA_MAREK_widok_S
  +-- M10_KUCHNIA_VERA_MAREK_widok_W
M11_SZPITAL_WEJSCIE_KOLEJKA_glowny
  +-- M11_SZPITAL_WEJSCIE_KOLEJKA_widok_N
  +-- M11_SZPITAL_WEJSCIE_KOLEJKA_widok_E
  +-- M11_SZPITAL_WEJSCIE_KOLEJKA_widok_S
  +-- M11_SZPITAL_WEJSCIE_KOLEJKA_widok_W
M12_APTEKA_KOLEJKA_glowny
  +-- M12_APTEKA_KOLEJKA_widok_N
  +-- M12_APTEKA_KOLEJKA_widok_E
  +-- M12_APTEKA_KOLEJKA_widok_S
  +-- M12_APTEKA_KOLEJKA_widok_W
```

Rekomendowana kolejnosc wykonania skryptu (PROPOZYCJA, bez wyboru narzedzia): miejsca wedlug numeru 01-10, potem opcjonalne 11-12; po kazdym obrazie glownym pauza na akceptacje wlasciciela przed generowaniem jego widokow.

## 7. Szacunek liczby obrazow i kosztu

**Zalozenie NIEPOTWIERDZONE (zrodla zewnetrzne, wartosc ze zlecenia):** 0,02-0,035 USD za obraz wyjsciowy plus 0,008 USD za kazdy obraz wejsciowy. Nie zweryfikowano cennika (zakaz sieci).

| Zakres | Obrazy wyjsciowe | Obrazy wejsciowe | Koszt min (USD) | Koszt max (USD) |
|---|---|---|---|---|
| Wszystko (12 miejsc) | 62 | 50 | 1,64 | 2,57 |
| Bez opcjonalnych (10 miejsc) | 52 | 42 | 1,38 | 2,16 |
| Tylko opcjonalne (M11, M12) | 10 | 8 | 0,26 | 0,41 |
| Wszystko z jedna powtorka na obraz (ZALOZENIE) | 124 | 100 | 3,28 | 5,14 |
| Wszystko z dwiema powtorkami na obraz (ZALOZENIE) | 186 | 150 | 4,92 | 7,71 |

Wzor: koszt = (obrazy wyjsciowe x 0,02 lub 0,035) + (obrazy wejsciowe x 0,008). Powtorki sa ZALOZENIEM na odrzucone obrazy (liczba odrzuconych nieznana). Limit budzetu calej serii referencji 15 USD (ECHO-075 pkt 5) jest wlasna propozycja orkiestratora, jeszcze nie decyzja wlasciciela; obie specyfikacje (REF-001 i REF-002) dziela ten limit.

## 8. BRAK DANYCH i PROPOZYCJE (zbiorczo)

**BRAK DANYCH** (zrodla milcza; opis jest wypelniony PROPOZYCJA do akceptacji):

- `M01_NOWY_SWIAT_MUREK`: Konkretna ulica i numeracja budynkow; wyglad budynku uczelni i wejscia (A05: wyglad PROPOZYCJA); pora roku (A05 BD-01); kolor i wyglad tramwaju (poza kadrem place-plate).
- `M02_PSE_SALA`: Uklad sali, polozenie i kierunek okien, liczba konsol (A05: BRAK DANYCH/PROPOZYCJA); czytelnosc tekstu na mapie (poza zakresem obrazow).
- `M03_UW_KORYTARZ_WYDZIALU`: Rok i dokladna epoka (rok terazniejszosci otwarty); wyglad klatki schodowej; pora dnia w P1 (A05: BRAK DANYCH).
- `M04_UW_GABINET_DABROWSKIEGO`: Polozenie okna i biurka wzgledem drzwi (A05: SL-UW-02 mowi tylko 'ta sama pozycja'); rozmiar pokoju.
- `M05_OSLO_LAB_BSL4`: Pora dnia (SC milczy; sala bez okien: PROPOZYCJA); dokladny uklad sali i sluzy; czytelnosc napisu 'Adam' (poza obrazem: montaz).
- `M06_SZPITAL_KORYTARZ_ODDZIALU`: Rzeczywisty wyglad Szpitala Bielanskiego (A05 ZL-08: bez realnych logotypow; decyzja o nazwach nalezy do wlasciciela); liczba sal; filtry tresci.
- `M07_SZPITAL_SALA_PACJENTA`: Rozmiar i uklad sali (A05: PROPOZYCJA); filtry tresci dla pacjenta z wysypka (poza obrazem miejsca).
- `M08_STUDIO_TV_INFORMACYJNE`: Wyglad studia (A05: BRAK DANYCH poza 'niebieskie tlo, biurko'); zaplecze studia; format i artefakty kadru TV (realizuje montaz).
- `M09_UW_LABORATORIUM_TABLICA`: Polozenie tablicy, okien i drzwi (A05: 'Strony ustala REF-UW-01'); wyglad aparatury; pora roku.
- `M10_KUCHNIA_VERA_MAREK`: Pora dnia w P2 ('Inny dzien' - SC; swiatlo: A05 BRAK DANYCH, PROPOZYCJA lampa + miekkie swiatlo okna); uklad kuchni; czy kuchnia jest ta sama w P3 (otwarte).
- `M11_SZPITAL_WEJSCIE_KOLEJKA`: Wyglad budynku i wejscia; tozsamosc ze szpitalem z Sceny 4 (KL-04); ujecie jest kadrem telewizyjnym (format: montaz).
- `M12_APTEKA_KOLEJKA`: Wyglad apteki i jej polozenie; ujecie jest kadrem telewizyjnym (format: montaz).
- Wspolnie: pora roku (A05 BD-01), kierunki geograficzne i polozenie planow miejsc, skutecznosc negacji tekstowych w modelu obrazowym, czytelnosc tekstu w obrazie (poza zakresem: obrazy referencyjne nie maja tekstu), skladnia przekazania obrazu wejsciowego do modelu (ZALOZENIE do potwierdzenia w INTEG-002).

**PROPOZYCJE** (nie kanon; G2, G3):

- `M01_NOWY_SWIAT_MUREK`: Uklad stron N/E/S/W i punkt stania (A05 mowi tylko o widokach W1/W2/W3). Widok z gory (A05 REF-NS-04) NIE jest generowany w tej specyfikacji: nie jest 'strona' miejsca; mozliwy dodatek po akceptacji.
- `M02_PSE_SALA`: Okna po stronie E i szafa po stronie W (A05: szafa 'w tle po stronie biurka Marty', okna 'z jednej strony'). Stany mapy 2-4 (pomaranczowa/czerwona) NIE wchodza do referencji miejsca: w Scenach 2, 5, 6 mapa jest zielona/spokojna (Sceny 11 i 14 poza zakresem).
- `M03_UW_KORYTARZ_WYDZIALU`: Wyglad epoki 'starszej dekady' bez konkretnych rekwizytow epoki (neutralne wnetrze instytucjonalne). Strona S jako klatka schodowa.
- `M04_UW_GABINET_DABROWSKIEGO`: Wyposazenie pozostaje w granicach SC/A05; 'brak urzadzen nowoczesnych' jako ostrozne ograniczenie epoki (nie dodaje faktu).
- `M05_OSLO_LAB_BSL4`: Sciany E i W (sluza) jako PROPOZYCJA; brak okien (A05 SL-BSL-06).
- `M06_SZPITAL_KORYTARZ_ODDZIALU`: Drzwi dwuskrzydlowe na koncu N i drzwi przeciwpozarowe na koncu S. Kierunek marszu Agi = ku N (A05 SL-SZP-01: 'w ta sama strone kadru' w S4 i S14).
- `M07_SZPITAL_SALA_PACJENTA`: Matowe okno po stronie W i drzwi po stronie S.
- `M08_STUDIO_TV_INFORMACYJNE`: Jedna kamera na kolumnie jako neutralne wyposazenie studia (widok S, jak w obrazie glownym) oraz wzor tla (bez tekstu).
- `M09_UW_LABORATORIUM_TABLICA`: Kolory kredy: biala i zolta (ZALOZENIE z A05, SC mowi tylko 'dwa kolory'). Lawy laboratoryjne po stronie W.
- `M10_KUCHNIA_VERA_MAREK`: Zlew pod oknem (A05 SL-MVM-03 umieszcza go tak dla P3), drzwi do pokoju dziecka po stronie S.
- `M11_SZPITAL_WEJSCIE_KOLEJKA`: Cale miejsce jako PROPOZYCJA opcjonalna; wlasciciel moze je pominac (pytanie ABC Q1).
- `M12_APTEKA_KOLEJKA`: Cale miejsce jako PROPOZYCJA opcjonalna; wlasciciel moze je pominac (pytanie ABC Q1).
- Wspolnie: konwencja stron N/E/S/W i punkty stania kamery; wyglad zaplecza miejsc w stronach, o ktorych zrodla milcza; wybor `no film grain` dla wszystkich obrazow (zgodnie z probka).

## 9. Sprzecznosci zrodel (bez rozstrzygania)

| ID | Zrodlo 1 (cytat) | Zrodlo 2 (cytat) | Jak potraktowano w specyfikacji |
|---|---|---|---|
| RZ-1 | A05 KL-01 (scenografia): «Tramwaj zolty (jeden w kadrze naraz)» | Probka stylu (`scena1_kadr_anime_01.jpg`, obserwacja z obrazu): tramwaj czerwono-kremowy; scenariusz (Scena 1): «Tramwaj na Nowym Świecie.» bez koloru | Obrazy miejsc nie zawieraja tramwaju (tylko torowisko); kolor tramwaju zostaje do decyzji wlasciciela (pytanie Q3). |
| RZ-2 | A05 KL-01 (budynek uczelni): wyglad «BRAK DANYCH», PROPOZYCJA: prosty front z wejsciem, schodkami i drzwiami | Probka stylu: duzy neoklasyczny gmach, przed nim ogrodzenie z kutego zelaza i kamienne slupy z rzezbami | Specyfikacja trzyma sie A05 (prosty front); roznice wypisano w pytaniu Q2 (nie wprowadzam nowego elementu miejsca bez zrodla). |
| RZ-3 | A02 W5 (faktura przeszlosci): «wyrazne ziarno filmowe» | ECHO-075 pkt 1: «styl z probki = wzorzec stylu ANIME dla calosci (kreska, cieniowanie, kolor, swiatlo)» | Prompty maja `no film grain`; kolor i swiatlo wg palety A02 slowami. Wariant anime A02 to osobny temat (PAKIET-025). |
| RZ-4 | A05 KL-06 (kuchnia): «SC nie stwierdza identycznosci kuchni» (P2 i P3) | A06 12.08: «jedna kuchnia w P2 i P3 (A05)» (odsylacz kolowy) | Specyfikacja obejmuje tylko P2 (jedyna kuchnia w 10 sekwencjach); identycznosc kuchni z P3 to otwarta decyzja (Q4). |
| RZ-5 | Scenariusz (Scena 5): «Marta przy konsolach. Telebimy spokojne.» | A05 RL-07: material rzedu 4 (insert) mowi o «więcej pomarańczowego» na mapie | Referencja sali pokazuje mape zielona i spokojna (rzad 1); stany pomaranczowe i czerwone poza zakresem 10 sekwencji. |
| RZ-6 | A05 KL-01 (kolor): murek szary «#8F8F8A» | A02 W1: szary kamien murku «#A9A59C» (A05 RL-18) | Prompty opisuja kolory slowami (szary kamien), bez kodow hex. |

## 10. Pytania ABC do wlasciciela (nie blokuja wykonania specyfikacji; odpowiedz = wpis ECHO)

W specyfikacji obowiazuja opcje oznaczone jako przyjete; zadna nie jest decyzja wlasciciela dopoki nie powstanie wpis ECHO.

- **Q1 (miejsca opcjonalne M11 i M12: kolejki wstawki T-7).** A) generowac wszystkie 12 miejsc (62 obrazy, ok. 0,26-0,41 USD wiecej); B) pominac M11 i M12 (52 obrazy); C) inaczej. Przyjete w specyfikacji: oba miejsca opisane jako OPCJONALNE (flaga `opcjonalne` w .json), kazdy ich wyglad jest PROPOZYCJA.
- **Q2 (budynek uczelni w M01).** A) wedlug A05: prosty front z wejsciem, schodkami i drzwiami [przyjete]; B) dopasowac do probki stylu (neoklasyczny gmach, ogrodzenie z kutego zelaza, kamienne slupy z rzezbami); C) inaczej.
- **Q3 (tramwaj).** A) referencja tramwaju w osobnym kroku, kolor i wyglad do decyzji wlasciciela (A05 REF-NS-05) [przyjete: tramwaju nie ma w obrazach miejsc]; B) tramwaj tylko w klipach, bez referencji; C) inaczej.
- **Q4 (kuchnia P2 i P3, A05 Q13).** A) ta sama kuchnia: wariant nocny P3 powstanie pozniej z obrazu glownego M10; B) rozne kuchnie: P3 dostanie osobne miejsce; C) odlozyc [przyjete: specyfikacja obejmuje tylko P2].

## 11. Zgodnosc z decyzjami i zakres

- **Decyzje ECHO uwzglednione:** ECHO-073 (styl anime pierwszy), ECHO-074 pkt 3 (miejsca tylko pierwszych 10 sekwencji w kolejnosci pliku), ECHO-075 (cztery ujecia z czterech stron, trwala nazwa miejsca do ponownego uzycia, styl z probki, limit 15 USD jako propozycja), ECHO-077 (lancuch referencji: obraz glowny -> widoki). Decyzje ECHO-050..060 nie dotycza miejsc w tych sekwencjach (zmiany kanoniczne dotycza E02, wieku Very, Karoliny i scen 12-13); stad brak sprzecznosci.
- **Otwarte decyzje kanoniczne dotykajace miejsc:** rok terazniejszosci (epoka P1/P2: opis 'starsza dekada' bez roku), identycznosc kuchni P2/P3 (Q4), instytucje i nazwy realne (A05 ZL-08: bez logotypow i napisow w obrazach; nazwy instytucji nie wystepuja w promptach).
- **Ludzie i postacie:** obrazy miejsc nie zawieraja ludzi ani sylwetek. Postacie, ich wiek i stroje sa w specyfikacji REF-001. Zadne opisy nie odwoluja sie do prawdziwych osob (A03 W-7).
- **Zakres:** zmieniono wylacznie dwa pliki z allowlisty tego tematu. Brak generowania obrazow, wywolan API i sieci, brak sekretow. `scenariusze/` i `autobot/` bez zmian. Zywe pliki cytowane po identyfikatorach, bez hashy i numerow linii.

## 12. Format .json (dla skryptu)

Plik `R02_miejsca_E01_sc1-10_anime_spec.json` jest obiektem z polami: `spec_id`, `wersja`, `data`, `opis`, `styl`, `konwencje`, `mapa_sekwencji`, `miejsca` (metadane miejsc: ID A05, plan stron, opisy widokow, wariant lub powod braku wariantu), `szacunek`, `podsumowanie` i `zadania`.

Kazde zadanie w `zadania` ma pola: `id`, `miejsce`, `rola` (`glowny` / `widok_N` / `widok_E` / `widok_S` / `widok_W` / `wariant_swiatla`), `prompt_en`, `size` (`2560x1440`), `reference_ids`, `out_path` (`media/referencje/miejsca/<id>.jpg`), `sekwencje`, `status_zrodla`, a ponadto pomocnicze: `kamera_pl`, `opcjonalne`, `liczba_obrazow_wejsciowych`, `tryb` (`text-to-image` lub `image-to-image`) i dla wariantow `wariant`.

Liczba zadan w .json wynosi 62; to samo liczy sekcja 1 oraz liczba blokow `prompt` w sekcji 5 (62).

