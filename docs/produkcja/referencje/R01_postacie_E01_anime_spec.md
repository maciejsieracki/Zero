# R01 - referencje postaci E01 w stylu anime: specyfikacja generowania

> **ECHO-391 (R2): dyżurna/dyspozytorka wypada ze sceny 8 (kwestia E01-S06-001 nieużywana, plik nagrania zostaje); telefon dzwoni na biurku Marty. Wiersze o Dyżurnej poniżej (obsada, głos DR-03/RO-12, GO-04, referencje CH-13/KBP-18, relacje „dyżurna informuje o połączeniu”) = historia, nie generować.**

Temat: ZERO-REF-001-referencje-postaci-e01-anime (zlecenie wg ECHO-075). Runda 3 z 3, Sonnet 5.5 (ECHO-042). Data: 2026-12-05.
Wytwory: ten katalog (do przegladu wlasciciela) i `R01_postacie_E01_anime_spec.json` (lista zadan dla skryptu generujacego, wykona osobny temat).

## 0. Zastrzezenia i stan dokumentu

- Dokument jest SPECYFIKACJA. Nie wygenerowano zadnego obrazu, nie wykonano zadnego wywolania API ani polaczenia sieciowego. Nie ma tu sekretow.
- Nowych faktow kanonu nie ma (G2, G3). Co pochodzi ze zrodel, jest podpisane zrodlem; co zrodla pomijaja, jest oznaczone **BRAK DANYCH**, a podana wartosc robocza jest oznaczona **PROPOZYCJA** do akceptacji wlasciciela.
- Sprzecznosci zrodel sa wypisane w sekcji 8 z dwoma cytatami i NIE sa rozstrzygane. Tam, gdzie rysunek wymaga jednej wartosci, uzyto roboczej PROPOZYCJI i jawnie to zapisano.
- Opisy nie powoluja sie na zadne prawdziwe osoby jako wzor twarzy (A03 W-7). Rysy twarzy sa generyczne albo pochodza z probki stylu zaakceptowanej przez wlasciciela (ECHO-075).
- Liczby: osob z twarza: 23; wariantow wieku: 31; zadan (obrazow do wygenerowania): 124; obrazow wejsciowych (referencji) lacznie: 101. Te same liczby sa w `.json` (tablica 124 obiektow).

## 1. Zrodla i hierarchia

Hierarchia: scenariusz E01 (rank 1) > decyzje wlasciciela ECHO > dokumenty produkcyjne (rank 4). Zywe pliki (DECYZJE, SCENARIUSZE, rejestr tematow, scenariusze E01 i E02) cytowane tylko po identyfikatorach. Scenariusz E01 jest w trakcie edycji (ZERO-KANON-002), wiec odwolania sa do nazw sekwencji i do ECHO-050..060, bez numerow linii i bez hashy.

| Skrot | Zrodlo |
|---|---|
| SC | scenariusz E01 (obsada i didaskalia; cytaty doslowne zachowuja polskie znaki) |
| A03 | `docs/produkcja/pakiet/A03_biblia_postaci.md`: rejestr CH-01..CH-30, zestawy ZR-01..ZR-22, zasady RF-Z1..Z9, zrodlowe rozbieznosci RZ-nn, pytania Q-nn, sekcja 8.24 |
| A02 | przewodnik wizualny (charakterystyki postaci) |
| UAF, F1 | instrukcja produkcyjna Flow i jej opisy referencji (rzad 4): kostium Karoliny i Michala |
| BS, BP, BW, BZD, A08 | beaty scen (BSnn), blokow (BPn), wstawek (BWn), zakonczenia (BZD) i nota techniczna A08: materialy rzedu 4 |
| RD-K, RD-P | rejestr decyzji kanonicznych E01 (otwarte decyzje wlasciciela; patrz sekcja 8.3) |
| ECHO-nnn | decyzje wlasciciela w rejestrze decyzji |
| Probka stylu | `media/test_styl_anime/podglad/` (Karolina, Michal, kadr Sceny 1) i `media/test_styl_anime/gen.py` |

### 1.1 Decyzje zastosowane w tej specyfikacji

- ECHO-051: jedna os czasu Very i Agi; Vera w P2 ok. 35 lat, w P3 ok. 49 lat (w SC: "VERA MA OKOŁO 35 LAT", "VERA MA OKOŁO 49 LAT"). P4 ok. 52 lata wg SC.
- ECHO-052: Wolska = Anna, 51 lat (wg E03); zmiana dotyczy E02. W E01 Wolska pojawia sie tylko w Wstawce T-1 bez twarzy z bliska (SC: "Kamera ani razu nie trafia na jej twarz z bliska."), wiec NIE ma zadan (sekcja 4.2).
- ECHO-053: Pawel umiera w T0 o 04:14; dodajemy ujecie Dabrowskiego z Vera (ECHO-053 mowi tylko tyle; ujecie jest WYPELNIENIEM wg ECHO-061, opisanym w pliku sceny). Forma obrazu tego ujecia (nekrolog / lista zmarlych / inna) jest DO_DECYZJI (KANON_WDROZENIE_RAPORT, W-053-3; ECHO-076 E-1-2 = A wycofalo linie nekrologu ze scenariusza); ta specyfikacja jej NIE rozstrzyga. Pawel w wersji zywej ma wariant 38 l.
- ECHO-059: realizacja w obu stylach rownolegle, anime i realistyczny; ten dokument obejmuje tylko anime (realistyczne referencje: zestawy ZR-xx w A03, poza zakresem).
- ECHO-060: Karolina ma ciemne wlosy do ramion i zielona kurtke (A03 mowilo: jasne wlosy; to jest rozbieznosc RZ-01, tu rozstrzygnieta przez ECHO-060 i oznaczona w sekcji 8).
- ECHO-073, ECHO-074, ECHO-075, ECHO-077: styl anime pierwszy; styl z probki zaakceptowany; najpierw komplet obrazow referencyjnych, do akceptacji wlasciciela, z wgrywaniem portretow jako referencji obrazowych.

## 2. Blok stylu (zgodny z probka)

Wzorzec: probka stylu zaakceptowana przez wlasciciela (ECHO-074/-075). Model w probce: Seedream 5.5 (identyfikator z `media/test_styl_anime/gen.py`: `dola-seedream-5-5-261028`). Test lancucha obrazowego (Michal, widok 3/4 w lewo, obraz wejsciowy przekazany modelowi) utrzymal twarz, wlosy, sweter i dinozaura; ten sam mechanizm jest tu uzyty dla wszystkich wariantow.

Blok stylu dopisywany do kazdego `prompt_en` (identyczny we wszystkich 124 zadaniach):

```
Art style: modern Japanese anime and manga style, clean line art, soft cel shading, plain light-grey studio background, soft even daylight; natural semi-realistic proportions and muted natural colors.
```

Wiersz `View:` zalezy od roli obrazu:

| Rola | Wiersz View (EN) |
|---|---|
| `glowny` | View: front-facing bust-up portrait (head, shoulders and upper torso), the character facing the camera and looking straight at the viewer, calm neutral expression with the mouth closed. |
| `3_4_lewo` | View: three-quarter bust-up portrait, the face and body turned about 45 degrees toward the left side of the image (the viewer's left), calm neutral expression with the mouth closed. |
| `3_4_prawo` | View: three-quarter bust-up portrait, the face and body turned about 45 degrees toward the right side of the image (the viewer's right), calm neutral expression with the mouth closed. |
| `sylwetka` | View: full-body standing view from the front, the whole figure visible from head to toe including the shoes, centered in the frame, arms relaxed at the sides with empty hands, calm neutral expression. |

Dopisek na koncu kazdego opisu (zakazy wspolne):

```
Single character only. No text, no logo, no watermark, no captions, no other people, no animals, no props in the hands, no bag.
```

Konwencja widokow 3/4: "w lewo" i "w prawo" oznaczaja lewa i prawa strone OBRAZU (z punktu widzenia widza), jak zapisano w wierszu View.

## 3. Zasady wspolne

1. **Jeden rdzen twarzy na osobe** (A03 RF-Z4): jeden blok tekstu "Face:" (sekcja 6) wspolny dla wszystkich wariantow wieku tej osoby. Mijaja sie tylko trzy rzeczy: wiek (`Character:`), wlosy (`Hair:`) i ubior (`has` / `does NOT have`).
2. **Cztery obrazy na wariant wieku** (A03 RF-Z1..): `glowny` (twarz z przodu, popiersie), `3_4_lewo`, `3_4_prawo`, `sylwetka` (cale cialo z przodu, od glowy do butow).
3. **Lancuch referencji obrazowych:**
   - obraz `glowny` PIERWSZEGO wariantu osoby (kotwica): powstaje z samego opisu, `reference_ids` jest puste;
   - obraz `glowny` KOLEJNEGO wariantu wieku: jeden obraz wejsciowy = kotwica osoby; zmieniaja sie wylacznie wiek, wlosy i ubior (prefiks opisu kaze zachowac tylko tozsamosc twarzy);
   - `3_4_lewo`, `3_4_prawo`, `sylwetka` danego wariantu: jeden obraz wejsciowy = obraz `glowny` TEGO wariantu; zmienia sie tylko widok (prefiks opisu kaze zachowac twarz, fryzure, ubior, kolory i styl).
   Graf jest acykliczny; kazde zadanie odwoluje sie tylko do wczesniejszego id (sprawdzone skryptem, sekcja 11).
4. **Etapy generowania** (kolejnosc dla skryptu, pole `etap`): etap 1 = kotwice (obrazy glowne pierwszego wariantu, bez obrazow wejsciowych); etap 2 = widoki pierwszego wariantu i obrazy glowne kolejnych wariantow wieku; etap 3 = widoki kolejnych wariantow wieku. Akceptacja wlasciciela po etapie 1 chroni przed rozlaniem blednej twarzy na reszte.
5. **Bez rekwizytow w rekach i bez toreb:** referencje to wizerunek postaci, nie sceny. Plecak, mapa kampusu, kubek z kawa, kartka i podobne (rekwizyty scen z SC) sa swiadomie POMINIETE i wymienione w "NIE ma". Wyjatek: elementy ubioru nadajace tozsamosc wg SC (np. sweter Michala z dinozaurem).
6. **Bez tekstu, logo i innych osob:** kazdy opis zawiera zakaz tekstu, logo, napisow, znakow wodnych i innych osob; neutralne jasnoszare tlo studyjne.
7. **Format:** `size` = `1728x2304` (portret), plik `.jpg`, sciezka `media/referencje/postacie/<id>.jpg`. `id` ma postac `KLUCZ_wariant_rola` (bez polskich znakow).
8. **Pole `status_zrodla`** w JSON ma stale cztery czesci: ZRODLO (skad opis), RDZEN TWARZY (zrodlo rysow), PROPOZYCJA / BRAK DANYCH (co dodano roboczo), LANCUCH (skad obraz wejsciowy). Pola dodatkowe: `etap`, `zestaw_a03`, `blokada` (pusta lub tresc blokady, sekcja 8.4).

## 4. Zakres: kto jest w specyfikacji

### 4.1 Osoby z twarza w E01 (23)

Kryterium: osoba ma widoczna twarz w E01 po decyzjach ECHO-050..060 i wystepuje w rejestrze A03 (CH-01..CH-25) jako rola z wizerunkiem. Kolejnosc wariantow w tabeli = kolejnosc generowania (pierwszy wiersz = kotwica).

| Klucz | Osoba | CH | Zestaw A03 | Warianty wieku (tag: wiek) | Zadan |
|---|---|---|---|---|---|
| KAROLINA | Karolina Kowalska | CH-01 | ZR-01 | 19: 19 l. | 4 |
| MICHAL | Michal Zawadzki | CH-02 | ZR-02 | 22: 22 l. | 4 |
| MARTA | Dr Marta Kowalska | CH-03 | ZR-03 | 38: 38 l. | 4 |
| TOMEK | Tomek Wisniewski | CH-04 | ZR-04 | 35: 35 l. | 4 |
| VERA | Prof. Vera Strand | CH-05 | ZR-05..ZR-09 | dzis64: 64 l. (dzis); P1_24: 24 l. (P1); P2_35: ok. 35 l. (P2); P3_49: ok. 49 l. (P3); P4_52: ok. 52 l. (P4) | 20 |
| DABROWSKI | Prof. Marek Dabrowski | CH-06 | ZR-10..ZR-12 | P1_30: 30 l. (P1); P2_41: ok. 41 l. (P2); P3_55: ok. 55 l. (P3) | 12 |
| AGA | Dr Aga Bryk z d. Strand | CH-07 | ZR-13..ZR-15 | dzis34: 34 l. (dzis); P3_19: 19 l. (P3); P2_mala: ok. 4-5 l. (P2, mala) | 12 |
| PAWEL | Dr Pawel Bryk | CH-08 | ZR-16 | 38: 38 l. | 4 |
| PREZENTERKA | Prezenterka (Wstawki T-10 i T-1) | CH-16 | ZR-17 | 35_40: ok. 35-40 l. | 4 |
| JOANNA | Joanna, pielegniarka (Sceny 4 i 13) | CH-09 | ZR-18 | 40plus: 40+ l. | 4 |
| BEATA | Beata, kolezanka z PSE (Scena 11) | CH-10 | ZR-19 | 40: ok. 40 l. | 4 |
| PREMIER | Premier (Wstawka T-1) | CH-18 | ZR-20 | 55: ok. 55 l. | 4 |
| EPIDEMIOLOG | Epidemiolog, kobieta (Wstawka T-5) | CH-17 | ZR-21 | 50: ok. 50 l. | 4 |
| RZECZNICZKA_WHO | Rzeczniczka WHO (Scena 14; w SC etykieta RZECZNIK WHO) | CH-20 | ZR-22 | 50: ok. 50 l. | 4 |
| AGNIESZKA | Agnieszka, pracownica PSE (Scena 11) | CH-11 | brak zestawu ZR (A03 sek. 8.24) | 30_35: ok. 30-35 l. | 4 |
| ELA | Ela, pracownica PSE (Scena 11) | CH-12 | brak zestawu ZR (A03 sek. 8.24) | 30_35: ok. 30-35 l. | 4 |
| DYZURNA | Dyzurna (Scena 6) | CH-13 | brak zestawu ZR (A03 sek. 8.24) | 30: ok. 30 l. | 4 |
| LEKARZ_BERLIN | Lekarz z Berlina (Scena 7, ekran wideokonferencji) | CH-15 | brak zestawu ZR (A03 sek. 8.24) | 45: ok. 45 l. | 4 |
| KONSOLA_ESA | Kobieta przy konsoli ESA (Scena 14) | CH-21 | brak zestawu ZR (A03 sek. 8.24) | 40: ok. 40 l. | 4 |
| STUDENTKA | Studentka (Blok P1) | CH-22 | brak zestawu ZR (A03 sek. 8.24) | P1_20: ok. 20 l. (P1) | 4 |
| DOKTORANTKA | Doktorantka (Blok P3) | CH-23 | brak zestawu ZR (A03 sek. 8.24) | P3_27: ok. 27 l. (P3) | 4 |
| PACJENT | Pacjent (Scena 4) | CH-24 | brak zestawu ZR (A03 sek. 8.24) | 45: ok. 45 l. | 4 |
| REZYDENTKA | Rezydentka (Scena 7, za szyba) | CH-25 | brak zestawu ZR (A03 sek. 8.24) | 28: ok. 28 l. (wiek BRAK DANYCH) | 4 |
| **Razem** | **23 osob** | | | **31 wariantow** | **124** |

### 4.2 Osoby pominiete (z uzasadnieniem)

Podstawa: A03 RF-Z7 (nie powstaja referencje twarzy dla Piotra, Marcina, Wolskiej w zblizeniu, zwlok na pokladzie, postaci z CH-30; zdjecie profilowe z telefonu Very tylko po Q-10) i sekcja 8.24.

| Postac | CH | Powod pominiecia |
|---|---|---|
| Piotr Kowalski (astronauta Ares IV) | CH-29 | W E01 bez wizerunku (A03: "nie pokazywany w E01"); zdjecie w teczce: rozbieznosc RZ-17, Q-14 oraz otwarta decyzja RD-K08 w rejestrze E01. Wyglad Piotra to BRAK DANYCH; E03 poza zakresem. |
| Marcin, technik terenowy | CH-14 | Tylko glos przez radio (RF-Z7; A03: "nie widac twarzy"). |
| Wicepremier Wolska (po ECHO-052: Anna, 51 lat) | CH-19 | SC: "Kamera ani razu nie trafia na jej twarz z bliska." (Wstawka T-1); RF-Z7. ECHO-052 zmienia imie i wiek w E02, E01 bez zmian. Gdyby kiedys potrzebna byla twarz (E02), zadanie dla Anny 51 l. dojdzie osobnym tematem. |
| Mezczyzni na pokladzie gazowca | CH-27 | Zwloki, twarze nie pokazywane z bliska; tresc sensytywna dla filtrow (Q-10); RF-Z7. |
| Dwie dziewczynki Agi (zdjecie w telefonie Very) | CH-28 | Tylko zdjecie profilowe; wizerunek dzieci: Q-10; RF-Z7 (tylko po Q-10). |
| Grupa studentow przy Pawle | CH-26 | Statysci bez opisu rysow; A03 8.24: brak referencji twarzy. |
| Wspomniani tylko z imienia: Kacper, Bozena, "Marek" z PSE, kolezanka "Marta", "Kaska", mama i tata Michala | CH-30 | Nie sa w kadrze (RF-Z7, Z-11). Doktorantka z Bloku P3 jest osobna rola z twarza (sekcja 6); czy to "Kaska": BRAK DANYCH. |
| Dabrowski "dzis" (70 l. w obsadzie SC) | CH-06 | Podstawa pominiecia: (1) RD-K11 (maz czy partner) jest otwarta; (2) zaden opis sceny dzis nie pokazuje twarzy Dabrowskiego dzis. ECHO-053 dodaje ujecie Dabrowskiego z Vera, ale jego forma (nekrolog / lista zmarlych / osoba) jest DO_DECYZJI (W-053-3, ECHO-076; WYPELNIENIE wg ECHO-061, powstaje w pliku sceny): jesli ujecie pokaze osobe, wariant 70 l. trzeba dolozyc. Wystapienia z twarza w opisach scen pokrywaja warianty P1, P2, P3. Wariant 70 l. mozna dolozyc po decyzji wlasciciela. |
| Tlum, statysci, osoby w tle bez roli | (brak) | Brak opisu, brak roli; poza zakresem referencji. |

## 5. Zestawienie zadan: etapy i liczby

- Etap 1: 23 zadan, 0 obrazow wejsciowych.
- Etap 2: 77 zadan, 77 obrazow wejsciowych.
- Etap 3: 24 zadan, 24 obrazow wejsciowych.
- Razem: 124 zadan, 101 obrazow wejsciowych. Zadania zablokowane (sekcja 8.4): 4.

## 6. Katalog postaci

Dla kazdej osoby: blok rdzenia twarzy (jeden), potem warianty wieku z opisem "ma / NIE ma", zrodlem, oznaczeniami PROPOZYCJA i BRAK DANYCH, tabela zadan i pelny opis EN obrazu `glowny`. Pozostale trzy widoki kazdego wariantu maja ten sam opis co `glowny` z dwiema zmianami: prefiks pochodny (`Use the input reference image as the exact identity and costume source ...`) i wiersz `View:` wg sekcji 2. Pelne teksty wszystkich 124 opisow sa w `.json`.

### 6.1 Karolina Kowalska (CH-01, zestaw A03: ZR-01)

**Rdzen twarzy (jeden blok, wspolny dla wszystkich wariantow):**

```
an oval face with soft cheeks, large warm brown eyes, soft natural eyebrows, a small straight nose, a light natural blush, warm olive-fair skin, an open, warm and expressive face
```

- Zrodlo rdzenia: cera ciepla oliwkowo-jasna i cieplo-wyrazista twarz (A03 sek. 2.1: `F1` `warm olive-fair`).
- PROPOZYCJA / BRAK DANYCH w rdzeniu: ksztalt twarzy, kolor oczu, brwi, nos, rumieniec: z probki stylu zaakceptowanej przez wlasciciela (ECHO-075, `karolina_anime_01.jpg`); SC milczy o rysach (A03 sek. 4.1: BRAK DANYCH, Q-09).

#### 6.1.1 Wariant 19 l. (kotwica osoby)

- Wiek: a 19-year-old young woman.
- Wlosy: dark brown shoulder-length hair worn loose with a slight natural wave and a soft side-swept fringe.
- Opis (PL): 19 l.; ciemne wlosy do ramion luzno z lekka fala; zielona kurtka na kremowej lekkiej koszulce, jasne spodnie; gole dlonie. NIE ma: torby/plecaka, obraczek i bizuterii, zoltego swetra, dinozaura.
- Ma (EN): an olive-green structured button-up jacket (slightly oversized, with chest pockets) worn open over a cream lightweight V-neck top; light-colored trousers; bare hands and bare wrists.
- NIE ma (EN): no bag, no backpack, no handbag, no rings, no bracelets, no necklace, no earrings, no jewelry, no yellow sweater, no dinosaur print, no text or logo on the clothes, no phone in the hands.
- Zrodlo: wiek 19: SC (obsada); wlosy ciemne do ramion i zielona kurtka: ECHO-060; kremowa lekka gorna czesc, jasne spodnie, gole dlonie bez obraczek i bizuterii, bez zoltego swetra i dinozaura: A03 sek. 2.1 i 8.1 (WG INSTRUKCJI: `UAF`, `F1`).
- PROPOZYCJA / BRAK DANYCH: odcien ciemnobrazowy i fala pochodza z materialow rzedu 4 (`UAF`, `F1`), nie z decyzji ECHO-060; grzywka z boku (z probki ECHO-075); krój kurtki; brak torby (RD-K/Q-13 plecak otwarte); kostium scen 9, 10, 14 (RD-K27 otwarte) poza ta lista.

| id | rola | reference_ids | out_path | etap |
|---|---|---|---|---|
| `KAROLINA_19_glowny` | glowny (twarz z przodu) | (brak) | `media/referencje/postacie/KAROLINA_19_glowny.jpg` | 1 |
| `KAROLINA_19_3_4_lewo` | 3/4 w lewo | `KAROLINA_19_glowny` | `media/referencje/postacie/KAROLINA_19_3_4_lewo.jpg` | 2 |
| `KAROLINA_19_3_4_prawo` | 3/4 w prawo | `KAROLINA_19_glowny` | `media/referencje/postacie/KAROLINA_19_3_4_prawo.jpg` | 2 |
| `KAROLINA_19_sylwetka` | pelna sylwetka z przodu | `KAROLINA_19_glowny` | `media/referencje/postacie/KAROLINA_19_sylwetka.jpg` | 2 |

Opis EN obrazu `KAROLINA_19_glowny`:

```
Art style: modern Japanese anime and manga style, clean line art, soft cel shading, plain light-grey studio background, soft even daylight; natural semi-realistic proportions and muted natural colors. View: front-facing bust-up portrait (head, shoulders and upper torso), the character facing the camera and looking straight at the viewer, calm neutral expression with the mouth closed. Character: a 19-year-old young woman. Face: an oval face with soft cheeks, large warm brown eyes, soft natural eyebrows, a small straight nose, a light natural blush, warm olive-fair skin, an open, warm and expressive face. Hair: dark brown shoulder-length hair worn loose with a slight natural wave and a soft side-swept fringe. She has: an olive-green structured button-up jacket (slightly oversized, with chest pockets) worn open over a cream lightweight V-neck top; light-colored trousers; bare hands and bare wrists. She does NOT have: no bag, no backpack, no handbag, no rings, no bracelets, no necklace, no earrings, no jewelry, no yellow sweater, no dinosaur print, no text or logo on the clothes, no phone in the hands. Single character only. No text, no logo, no watermark, no captions, no other people, no animals, no props in the hands, no bag.
```

### 6.2 Michal Zawadzki (CH-02, zestaw A03: ZR-02)

**Rdzen twarzy (jeden blok, wspolny dla wszystkich wariantow):**

```
a slim face with a defined jaw, warm brown eyes, straight brown eyebrows, a gentle, open and friendly face, no beard
```

- Zrodlo rdzenia: lagodna, otwarta, nieironiczna twarz, bez brody lub z bardzo lekkim zarostem (A03 sek. 2.2).
- PROPOZYCJA / BRAK DANYCH w rdzeniu: ksztalt twarzy, kolor oczu i brwi: z probki stylu zaakceptowanej przez wlasciciela (ECHO-075, `michal_anime_01.jpg`); rysy szczegolowe: BRAK DANYCH (A03 sek. 4.2, Q-09).

#### 6.2.1 Wariant 22 l. (kotwica osoby)

- Wiek: a 22-year-old young man.
- Wlosy: brown medium-length hair, slightly past the ears, with a natural wave, swept back from the forehead with a few loose strands.
- Opis (PL): 22 l.; brazowe wlosy srednie (za uszy) z lekka fala; jasnozolty gruby sweter warkoczowy z JEDNYM dinozaurem w okularach na piersi; ciemne spodnie. NIE ma: drugiego dinozaura, innego nadruku, kurtki, torby, bizuterii.
- Ma (EN): a light bright-yellow thick cable-knit sweater (slightly oversized, with ribbed hem and cuffs) with exactly ONE printed cartoon green dinosaur wearing round glasses, centered on the chest; dark brown casual trousers with a dark belt.
- NIE ma (EN): no second dinosaur, no other print or pattern, no jacket or coat, no scarf, no bag, no jewelry, no text or logo, no beard.
- Zrodlo: wiek 22: SC (obsada); sweter jasnozolty z nadrukiem dinozaura w okularach: SC (Scena 1; sweter wraca w Scenach 10 i 14); wlosy brazowe srednie, jeden dinozaur: A03 sek. 2.2 (`UAF`, `F1`).
- PROPOZYCJA / BRAK DANYCH: kolor dinozaura: zielony z `UAF`/probki, SC milczy (RD-K17 otwarte); spodnie ciemnobrazowe z probki ECHO-075 (A03: BRAK DANYCH); uklad wlosow zaczesanych do tylu z probki.

| id | rola | reference_ids | out_path | etap |
|---|---|---|---|---|
| `MICHAL_22_glowny` | glowny (twarz z przodu) | (brak) | `media/referencje/postacie/MICHAL_22_glowny.jpg` | 1 |
| `MICHAL_22_3_4_lewo` | 3/4 w lewo | `MICHAL_22_glowny` | `media/referencje/postacie/MICHAL_22_3_4_lewo.jpg` | 2 |
| `MICHAL_22_3_4_prawo` | 3/4 w prawo | `MICHAL_22_glowny` | `media/referencje/postacie/MICHAL_22_3_4_prawo.jpg` | 2 |
| `MICHAL_22_sylwetka` | pelna sylwetka z przodu | `MICHAL_22_glowny` | `media/referencje/postacie/MICHAL_22_sylwetka.jpg` | 2 |

Opis EN obrazu `MICHAL_22_glowny`:

```
Art style: modern Japanese anime and manga style, clean line art, soft cel shading, plain light-grey studio background, soft even daylight; natural semi-realistic proportions and muted natural colors. View: front-facing bust-up portrait (head, shoulders and upper torso), the character facing the camera and looking straight at the viewer, calm neutral expression with the mouth closed. Character: a 22-year-old young man. Face: a slim face with a defined jaw, warm brown eyes, straight brown eyebrows, a gentle, open and friendly face, no beard. Hair: brown medium-length hair, slightly past the ears, with a natural wave, swept back from the forehead with a few loose strands. He has: a light bright-yellow thick cable-knit sweater (slightly oversized, with ribbed hem and cuffs) with exactly ONE printed cartoon green dinosaur wearing round glasses, centered on the chest; dark brown casual trousers with a dark belt. He does NOT have: no second dinosaur, no other print or pattern, no jacket or coat, no scarf, no bag, no jewelry, no text or logo, no beard. Single character only. No text, no logo, no watermark, no captions, no other people, no animals, no props in the hands, no bag.
```

### 6.3 Dr Marta Kowalska (CH-03, zestaw A03: ZR-03)

**Rdzen twarzy (jeden blok, wspolny dla wszystkich wariantow):**

```
a focused, quick, intelligent face with alert dark-brown eyes, slightly furrowed attentive eyebrows, a straight nose and a composed mouth, light-medium warm skin; medium height
```

- Zrodlo rdzenia: twarz skupiona, szybka, 'ktos kto przetwarza informacje caly czas'; sredni wzrost (A03 sek. 4.3, `A02` rzad 4).
- PROPOZYCJA / BRAK DANYCH w rdzeniu: kolor oczu, brwi, nos, usta, odcien skory: BRAK DANYCH (A03 sek. 4.3, Q-09).

#### 6.3.1 Wariant 38 l. (kotwica osoby)

- Wiek: a 38-year-old woman.
- Wlosy: dark brown shoulder-length hair pinned back loosely at the nape with a few loose strands.
- Opis (PL): 38 l.; ciemne wlosy do ramion, spiete luzno z tylu; ciemna bluza robocza bez napisow i ciemne spodnie. NIE ma: okularow na glowie, plecaka, tabletu, kawy, marynarki, logo, bizuterii.
- Ma (EN): a plain dark zip-up work sweatshirt with no logo or text over a simple top, and dark trousers.
- NIE ma (EN): no reading glasses on the head, no backpack, no tablet, no coffee cup, no blazer, no company logo or readable text, no jewelry.
- Zrodlo: wiek 38: SC (obsada); wlosy ciemne do ramion spiete z tylu: A03 sek. 4.3 (`A02`, `BS2` zgodne); ubior wariant A (ciemne spodnie, bluza firmowa bez czytelnego napisu): A03 sek. 8.3 (RF-03-04).
- PROPOZYCJA / BRAK DANYCH: ubior: ROZBIEZNOSC RZ-04 (patrz sekcja 8.2): wybrano wariant A jako robocza PROPOZYCJE do akceptacji, bez rozstrzygania (RD-K20/Q-04 otwarte); okulary do czytania na glowie pominiete (opcjonalne w `A02`, nie ma ich w beatach); rysy twarzy.

| id | rola | reference_ids | out_path | etap |
|---|---|---|---|---|
| `MARTA_38_glowny` | glowny (twarz z przodu) | (brak) | `media/referencje/postacie/MARTA_38_glowny.jpg` | 1 |
| `MARTA_38_3_4_lewo` | 3/4 w lewo | `MARTA_38_glowny` | `media/referencje/postacie/MARTA_38_3_4_lewo.jpg` | 2 |
| `MARTA_38_3_4_prawo` | 3/4 w prawo | `MARTA_38_glowny` | `media/referencje/postacie/MARTA_38_3_4_prawo.jpg` | 2 |
| `MARTA_38_sylwetka` | pelna sylwetka z przodu | `MARTA_38_glowny` | `media/referencje/postacie/MARTA_38_sylwetka.jpg` | 2 |

Opis EN obrazu `MARTA_38_glowny`:

```
Art style: modern Japanese anime and manga style, clean line art, soft cel shading, plain light-grey studio background, soft even daylight; natural semi-realistic proportions and muted natural colors. View: front-facing bust-up portrait (head, shoulders and upper torso), the character facing the camera and looking straight at the viewer, calm neutral expression with the mouth closed. Character: a 38-year-old woman. Face: a focused, quick, intelligent face with alert dark-brown eyes, slightly furrowed attentive eyebrows, a straight nose and a composed mouth, light-medium warm skin; medium height. Hair: dark brown shoulder-length hair pinned back loosely at the nape with a few loose strands. She has: a plain dark zip-up work sweatshirt with no logo or text over a simple top, and dark trousers. She does NOT have: no reading glasses on the head, no backpack, no tablet, no coffee cup, no blazer, no company logo or readable text, no jewelry. Single character only. No text, no logo, no watermark, no captions, no other people, no animals, no props in the hands, no bag.
```

### 6.4 Tomek Wisniewski (CH-04, zestaw A03: ZR-04)

**Rdzen twarzy (jeden blok, wspolny dla wszystkich wariantow):**

```
a slightly tired everyday face with a soft jaw, warm hazel eyes and relaxed eyebrows; average build
```

- Zrodlo rdzenia: twarz 'nieco zmeczona dyzurem'; przecietna budowa (A03 sek. 4.4, `A02`, `BS2`).
- PROPOZYCJA / BRAK DANYCH w rdzeniu: ksztalt szczeki, kolor oczu, brwi: BRAK DANYCH (A03 sek. 4.4, Q-09).

#### 6.4.1 Wariant 35 l. (kotwica osoby)

- Wiek: a 35-year-old man.
- Wlosy: short chestnut-brown hair, slightly untidy.
- Opis (PL): 35 l.; kasztanowe krotkie wlosy, lekko niedbale; jasnoniebieska koszula z podwinietymi rekawami, ciemne spodnie. NIE ma: marynarki, krawata, kawy, bizuterii.
- Ma (EN): a plain light-blue button-up shirt with the sleeves rolled up, and dark trousers.
- NIE ma (EN): no jacket, no tie, no jewelry, no coffee cup, no lanyard, no text or logo.
- Zrodlo: wiek 35: SC (obsada); wlosy kasztanowe, koszula z podwinietymi rekawami, bez marynarki: A03 sek. 4.4 (`BS2`, `A02`).
- PROPOZYCJA / BRAK DANYCH: dlugosc wlosow, kolor koszuli i spodni (BRAK DANYCH: A03 sek. 4.4); rysy twarzy.

| id | rola | reference_ids | out_path | etap |
|---|---|---|---|---|
| `TOMEK_35_glowny` | glowny (twarz z przodu) | (brak) | `media/referencje/postacie/TOMEK_35_glowny.jpg` | 1 |
| `TOMEK_35_3_4_lewo` | 3/4 w lewo | `TOMEK_35_glowny` | `media/referencje/postacie/TOMEK_35_3_4_lewo.jpg` | 2 |
| `TOMEK_35_3_4_prawo` | 3/4 w prawo | `TOMEK_35_glowny` | `media/referencje/postacie/TOMEK_35_3_4_prawo.jpg` | 2 |
| `TOMEK_35_sylwetka` | pelna sylwetka z przodu | `TOMEK_35_glowny` | `media/referencje/postacie/TOMEK_35_sylwetka.jpg` | 2 |

Opis EN obrazu `TOMEK_35_glowny`:

```
Art style: modern Japanese anime and manga style, clean line art, soft cel shading, plain light-grey studio background, soft even daylight; natural semi-realistic proportions and muted natural colors. View: front-facing bust-up portrait (head, shoulders and upper torso), the character facing the camera and looking straight at the viewer, calm neutral expression with the mouth closed. Character: a 35-year-old man. Face: a slightly tired everyday face with a soft jaw, warm hazel eyes and relaxed eyebrows; average build. Hair: short chestnut-brown hair, slightly untidy. He has: a plain light-blue button-up shirt with the sleeves rolled up, and dark trousers. He does NOT have: no jacket, no tie, no jewelry, no coffee cup, no lanyard, no text or logo. Single character only. No text, no logo, no watermark, no captions, no other people, no animals, no props in the hands, no bag.
```

### 6.5 Prof. Vera Strand (CH-05, zestaw A03: ZR-05..ZR-09)

**Rdzen twarzy (jeden blok, wspolny dla wszystkich wariantow):**

```
a tall, strong-boned woman with an angular face, high cheekbones, a straight nose, pale blue-grey eyes, thin straight eyebrows, a firm thin mouth and fair skin; no make-up; an uncompromising, composed face
```

- Zrodlo rdzenia: wysoka; 'twarz bez kompromisow, bez makijazu, bez bizuterii'; 24-letnia i 64-letnia Vera maja byc rozpoznawalnie ta sama osoba (A03 sek. 4.5, `A02`).
- PROPOZYCJA / BRAK DANYCH w rdzeniu: kolor oczu, kosci policzkowe, nos, usta, odcien skory: BRAK DANYCH (A03 sek. 4.5, Q-09); kotwica = wariant dzis (kolejnosc RF-Z6 w A03).

#### 6.5.1 Wariant 64 l. (dzis) (kotwica osoby)

- Wiek: a 64-year-old woman with mature skin and fine lines.
- Wlosy: silver-grey hair with traces of blond, short-cropped.
- Opis (PL): 64 l. (dzis, Sceny 3, 8, 14); siwe wlosy z sladem blondu, krotko ostrzyzone; ciemna prosta gora i ciemne spodnie. NIE ma: makijazu, bizuterii, okularow, kombinezonu.
- Ma (EN): a plain dark neutral crew-neck top and dark trousers.
- NIE ma (EN): no make-up, no jewelry, no glasses, no protective coverall, no bag.
- Zrodlo: wiek 64: SC (obsada); siwe krotkie wlosy, wysoka, bez makijazu i bizuterii: A03 sek. 4.5 i 8.9.
- PROPOZYCJA / BRAK DANYCH: odcien wlosow: ROZBIEZNOSC RZ-10 (sekcja 8.2): robocza PROPOZYCJA 'siwe z sladem blondu' bez rozstrzygania (Q-05 otwarte); ubior 'dzis' jest BRAK DANYCH w SC (kombinezon P3 w Scenie 3, sweter domowy w Scenie 8: rozszerzenia po akceptacji).

| id | rola | reference_ids | out_path | etap |
|---|---|---|---|---|
| `VERA_dzis64_glowny` | glowny (twarz z przodu) | (brak) | `media/referencje/postacie/VERA_dzis64_glowny.jpg` | 1 |
| `VERA_dzis64_3_4_lewo` | 3/4 w lewo | `VERA_dzis64_glowny` | `media/referencje/postacie/VERA_dzis64_3_4_lewo.jpg` | 2 |
| `VERA_dzis64_3_4_prawo` | 3/4 w prawo | `VERA_dzis64_glowny` | `media/referencje/postacie/VERA_dzis64_3_4_prawo.jpg` | 2 |
| `VERA_dzis64_sylwetka` | pelna sylwetka z przodu | `VERA_dzis64_glowny` | `media/referencje/postacie/VERA_dzis64_sylwetka.jpg` | 2 |

Opis EN obrazu `VERA_dzis64_glowny`:

```
Art style: modern Japanese anime and manga style, clean line art, soft cel shading, plain light-grey studio background, soft even daylight; natural semi-realistic proportions and muted natural colors. View: front-facing bust-up portrait (head, shoulders and upper torso), the character facing the camera and looking straight at the viewer, calm neutral expression with the mouth closed. Character: a 64-year-old woman with mature skin and fine lines. Face: a tall, strong-boned woman with an angular face, high cheekbones, a straight nose, pale blue-grey eyes, thin straight eyebrows, a firm thin mouth and fair skin; no make-up; an uncompromising, composed face. Hair: silver-grey hair with traces of blond, short-cropped. She has: a plain dark neutral crew-neck top and dark trousers. She does NOT have: no make-up, no jewelry, no glasses, no protective coverall, no bag. Single character only. No text, no logo, no watermark, no captions, no other people, no animals, no props in the hands, no bag.
```

#### 6.5.2 Wariant 24 l. (P1)

- Wiek: a 24-year-old woman with youthful smooth skin, slim.
- Wlosy: long light-blond hair worn loose past the shoulders.
- Opis (PL): 24 l. (Blok P1); dlugie jasne wlosy luzno; skromny stroj studencki. NIE ma: bizuterii, makijazu, plecaka, mapy kampusu.
- Ma (EN): modest plain student clothes: a simple muted knitted top and plain dark trousers.
- NIE ma (EN): no jewelry, no make-up, no backpack, no campus map, no notebook, no glasses.
- Zrodlo: wiek 24: SC ('Vera -- 24 lata, jasna, nieśmiała pewność siebie'); jasne wlosy luzno lub w kucyku, dlugie do ramion, skromny stroj studencki: A03 sek. 4.5 i 8.5 (`BP1`, `A08`).
- PROPOZYCJA / BRAK DANYCH: slowo 'jasna' w SC jest niejednoznaczne (wlosy, cera czy sposob bycia); kolor i dlugosc wlosow z rzedu 4; konkretny stroj; plecak i mapa kampusu to rekwizyty sceny (SC), nie czesc referencji (Q-05 otwarte).

| id | rola | reference_ids | out_path | etap |
|---|---|---|---|---|
| `VERA_P1_24_glowny` | glowny (twarz z przodu) | `VERA_dzis64_glowny` | `media/referencje/postacie/VERA_P1_24_glowny.jpg` | 2 |
| `VERA_P1_24_3_4_lewo` | 3/4 w lewo | `VERA_P1_24_glowny` | `media/referencje/postacie/VERA_P1_24_3_4_lewo.jpg` | 3 |
| `VERA_P1_24_3_4_prawo` | 3/4 w prawo | `VERA_P1_24_glowny` | `media/referencje/postacie/VERA_P1_24_3_4_prawo.jpg` | 3 |
| `VERA_P1_24_sylwetka` | pelna sylwetka z przodu | `VERA_P1_24_glowny` | `media/referencje/postacie/VERA_P1_24_sylwetka.jpg` | 3 |

Opis EN obrazu `VERA_P1_24_glowny`:

```
Use the input reference image only as the identity source for the face: keep the same facial structure, eye shape and color, nose, mouth and skin tone, and the same art style, but show this person at the age described below, with the hair and clothing described below (do not copy the hair or clothing of the input image). Art style: modern Japanese anime and manga style, clean line art, soft cel shading, plain light-grey studio background, soft even daylight; natural semi-realistic proportions and muted natural colors. View: front-facing bust-up portrait (head, shoulders and upper torso), the character facing the camera and looking straight at the viewer, calm neutral expression with the mouth closed. Character: a 24-year-old woman with youthful smooth skin, slim. Face: a tall, strong-boned woman with an angular face, high cheekbones, a straight nose, pale blue-grey eyes, thin straight eyebrows, a firm thin mouth and fair skin; no make-up; an uncompromising, composed face. Hair: long light-blond hair worn loose past the shoulders. She has: modest plain student clothes: a simple muted knitted top and plain dark trousers. She does NOT have: no jewelry, no make-up, no backpack, no campus map, no notebook, no glasses. Single character only. No text, no logo, no watermark, no captions, no other people, no animals, no props in the hands, no bag.
```

#### 6.5.3 Wariant ok. 35 l. (P2)

- Wiek: a woman of about 35.
- Wlosy: shoulder-length light-blond hair pinned back loosely with a few loose strands.
- Opis (PL): ok. 35 l. (Blok P2); jasne wlosy do ramion spiete luzniej; ciemne ubranie robocze. NIE ma: bizuterii, makijazu, plecaka studenckiego.
- Ma (EN): dark practical work clothes: a plain dark long-sleeved top and dark trousers.
- NIE ma (EN): no jewelry, no make-up, no student backpack, no kitchen props, no glasses.
- Zrodlo: wiek ok. 35: SC ('VERA MA OKOŁO 35 LAT') i ECHO-051; ciemne ubranie robocze, wlosy spiete luzniej: A03 sek. 4.5 (`BP2`).
- PROPOZYCJA / BRAK DANYCH: kolor i dlugosc wlosow (ciaglosc z P1 - PROPOZYCJA; RZ-10, Q-05 otwarte); konkretny kroj ubrania.

| id | rola | reference_ids | out_path | etap |
|---|---|---|---|---|
| `VERA_P2_35_glowny` | glowny (twarz z przodu) | `VERA_dzis64_glowny` | `media/referencje/postacie/VERA_P2_35_glowny.jpg` | 2 |
| `VERA_P2_35_3_4_lewo` | 3/4 w lewo | `VERA_P2_35_glowny` | `media/referencje/postacie/VERA_P2_35_3_4_lewo.jpg` | 3 |
| `VERA_P2_35_3_4_prawo` | 3/4 w prawo | `VERA_P2_35_glowny` | `media/referencje/postacie/VERA_P2_35_3_4_prawo.jpg` | 3 |
| `VERA_P2_35_sylwetka` | pelna sylwetka z przodu | `VERA_P2_35_glowny` | `media/referencje/postacie/VERA_P2_35_sylwetka.jpg` | 3 |

Opis EN obrazu `VERA_P2_35_glowny`:

```
Use the input reference image only as the identity source for the face: keep the same facial structure, eye shape and color, nose, mouth and skin tone, and the same art style, but show this person at the age described below, with the hair and clothing described below (do not copy the hair or clothing of the input image). Art style: modern Japanese anime and manga style, clean line art, soft cel shading, plain light-grey studio background, soft even daylight; natural semi-realistic proportions and muted natural colors. View: front-facing bust-up portrait (head, shoulders and upper torso), the character facing the camera and looking straight at the viewer, calm neutral expression with the mouth closed. Character: a woman of about 35. Face: a tall, strong-boned woman with an angular face, high cheekbones, a straight nose, pale blue-grey eyes, thin straight eyebrows, a firm thin mouth and fair skin; no make-up; an uncompromising, composed face. Hair: shoulder-length light-blond hair pinned back loosely with a few loose strands. She has: dark practical work clothes: a plain dark long-sleeved top and dark trousers. She does NOT have: no jewelry, no make-up, no student backpack, no kitchen props, no glasses. Single character only. No text, no logo, no watermark, no captions, no other people, no animals, no props in the hands, no bag.
```

#### 6.5.4 Wariant ok. 49 l. (P3)

- Wiek: a woman of about 49.
- Wlosy: light-blond hair with the first grey strands, pinned up neatly.
- Opis (PL): ok. 49 l. (Blok P3); jasne wlosy z pierwsza siwizna, upiete; ciemny zakiet na prostej bluzce. NIE ma: bizuterii, teczki, okularow.
- Ma (EN): a dark tailored jacket over a plain neutral blouse, and dark trousers.
- NIE ma (EN): no jewelry, no briefcase, no folder, no glasses, no make-up.
- Zrodlo: wiek ok. 49: SC ('VERA MA OKOŁO 49 LAT') i ECHO-051; ciemny zakiet, wlosy upiete: A03 sek. 4.5 i 8.7 (`BP3`).
- PROPOZYCJA / BRAK DANYCH: kolor wlosow: ROZBIEZNOSC RZ-10 (sekcja 8.2), zrodla P3 sprzeczne, nie rozstrzygniete: A08 (cytat w A03 RZ-10): 'Ciemniejsze włosy, może pierwsze siwe.' oraz A03 sek. 4.5: 'ciemniejsze z pierwsza siwizna albo upiete (sprzecznosc)' vs jasna linia wlosow BS8: 'jasna, krótsze siwe-blond włosy' i BP1: 'Jasne włosy (luźno lub w kucyku)' (BP3 mowi tylko: 'Ciemny żakiet, włosy upięte.', bez koloru); w prompcie robocza PROPOZYCJA 'jasne z pierwsza siwizna, upiete' (ciaglosc z P1), wariant z ciemniejszymi wlosami do wyboru wlasciciela (Q-05 otwarte); bluzka pod zakietem i spodnie (BRAK DANYCH).

| id | rola | reference_ids | out_path | etap |
|---|---|---|---|---|
| `VERA_P3_49_glowny` | glowny (twarz z przodu) | `VERA_dzis64_glowny` | `media/referencje/postacie/VERA_P3_49_glowny.jpg` | 2 |
| `VERA_P3_49_3_4_lewo` | 3/4 w lewo | `VERA_P3_49_glowny` | `media/referencje/postacie/VERA_P3_49_3_4_lewo.jpg` | 3 |
| `VERA_P3_49_3_4_prawo` | 3/4 w prawo | `VERA_P3_49_glowny` | `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` | 3 |
| `VERA_P3_49_sylwetka` | pelna sylwetka z przodu | `VERA_P3_49_glowny` | `media/referencje/postacie/VERA_P3_49_sylwetka.jpg` | 3 |

Opis EN obrazu `VERA_P3_49_glowny`:

```
Use the input reference image only as the identity source for the face: keep the same facial structure, eye shape and color, nose, mouth and skin tone, and the same art style, but show this person at the age described below, with the hair and clothing described below (do not copy the hair or clothing of the input image). Art style: modern Japanese anime and manga style, clean line art, soft cel shading, plain light-grey studio background, soft even daylight; natural semi-realistic proportions and muted natural colors. View: front-facing bust-up portrait (head, shoulders and upper torso), the character facing the camera and looking straight at the viewer, calm neutral expression with the mouth closed. Character: a woman of about 49. Face: a tall, strong-boned woman with an angular face, high cheekbones, a straight nose, pale blue-grey eyes, thin straight eyebrows, a firm thin mouth and fair skin; no make-up; an uncompromising, composed face. Hair: light-blond hair with the first grey strands, pinned up neatly. She has: a dark tailored jacket over a plain neutral blouse, and dark trousers. She does NOT have: no jewelry, no briefcase, no folder, no glasses, no make-up. Single character only. No text, no logo, no watermark, no captions, no other people, no animals, no props in the hands, no bag.
```

#### 6.5.5 Wariant ok. 52 l. (P4)

- Wiek: a woman of about 52.
- Wlosy: short hair, light blond with the first grey strands.
- Opis (PL): ok. 52 l. (Blok P4, Oslo); krotkie wlosy z pierwsza siwizna; szara bluzka akademicka. NIE ma: bizuterii, laptopa, luksusu.
- Ma (EN): a plain grey academic blouse and dark trousers.
- NIE ma (EN): no jewelry, no laptop, no glasses, no make-up, no luxury items.
- Zrodlo: wiek ok. 52: SC ('VERA MA OKOŁO 52 LATA'); szara bluzka akademicka, krotkie wlosy z pierwsza siwizna: A03 sek. 4.5 i 8.8 (`BP4`, `A08`).
- PROPOZYCJA / BRAK DANYCH: odcien wlosow (jasne z siwizna: PROPOZYCJA, RZ-10, Q-05); spodnie (BRAK DANYCH).

| id | rola | reference_ids | out_path | etap |
|---|---|---|---|---|
| `VERA_P4_52_glowny` | glowny (twarz z przodu) | `VERA_dzis64_glowny` | `media/referencje/postacie/VERA_P4_52_glowny.jpg` | 2 |
| `VERA_P4_52_3_4_lewo` | 3/4 w lewo | `VERA_P4_52_glowny` | `media/referencje/postacie/VERA_P4_52_3_4_lewo.jpg` | 3 |
| `VERA_P4_52_3_4_prawo` | 3/4 w prawo | `VERA_P4_52_glowny` | `media/referencje/postacie/VERA_P4_52_3_4_prawo.jpg` | 3 |
| `VERA_P4_52_sylwetka` | pelna sylwetka z przodu | `VERA_P4_52_glowny` | `media/referencje/postacie/VERA_P4_52_sylwetka.jpg` | 3 |

Opis EN obrazu `VERA_P4_52_glowny`:

```
Use the input reference image only as the identity source for the face: keep the same facial structure, eye shape and color, nose, mouth and skin tone, and the same art style, but show this person at the age described below, with the hair and clothing described below (do not copy the hair or clothing of the input image). Art style: modern Japanese anime and manga style, clean line art, soft cel shading, plain light-grey studio background, soft even daylight; natural semi-realistic proportions and muted natural colors. View: front-facing bust-up portrait (head, shoulders and upper torso), the character facing the camera and looking straight at the viewer, calm neutral expression with the mouth closed. Character: a woman of about 52. Face: a tall, strong-boned woman with an angular face, high cheekbones, a straight nose, pale blue-grey eyes, thin straight eyebrows, a firm thin mouth and fair skin; no make-up; an uncompromising, composed face. Hair: short hair, light blond with the first grey strands. She has: a plain grey academic blouse and dark trousers. She does NOT have: no jewelry, no laptop, no glasses, no make-up, no luxury items. Single character only. No text, no logo, no watermark, no captions, no other people, no animals, no props in the hands, no bag.
```

### 6.6 Prof. Marek Dabrowski (CH-06, zestaw A03: ZR-10..ZR-12)

**Rdzen twarzy (jeden blok, wspolny dla wszystkich wariantow):**

```
an intelligent, slightly absent-minded face that turns attentive when it looks at someone; an angular face with a strong brow, dark-brown eyes, straight dark eyebrows and an expressive mouth; handsome
```

- Zrodlo rdzenia: twarz otwarta, roztargniona, patrzy uwaznie; 'wciaz przystojny, zmeczony' w P3 (A03 sek. 4.6).
- PROPOZYCJA / BRAK DANYCH w rdzeniu: ksztalt twarzy, kolor oczu, brwi, usta: BRAK DANYCH (A03 sek. 4.6, Q-09); wariant 'dzis' (70 l.): brak opisu sceny z twarza Dabrowskiego dzis (RD-K11 otwarta; forma ujecia Dabrowski-Vera = DO_DECYZJI, ECHO-053/-061/-076, W-053-3), wiec bez zadan; patrz sekcja 4.2; kotwica = P1 (chronologicznie pierwszy).

#### 6.6.1 Wariant 30 l. (P1) (kotwica osoby)

- Wiek: a 30-year-old man.
- Wlosy: dark brown hair, slightly messy.
- Opis (PL): 30 l. (Blok P1); ciemne wlosy lekko roztrzepane, nieogolony; za duza bluza. NIE ma: krawata, marynarki, okularow, kubka z kawa.
- Ma (EN): visible stubble on an unshaven face, an oversized sweatshirt that is too big for him, and plain trousers.
- NIE ma (EN): no tie, no jacket, no glasses, no jewelry, no ring, no coffee cup.
- Zrodlo: wiek 30: SC ('MAREK DĄBROWSKI -- 30 lat, nieogolony, w za dużej bluzie, z kawą w ręce'); A03 sek. 4.6 i 8.10.
- PROPOZYCJA / BRAK DANYCH: kolor wlosow: BRAK DANYCH (SC milczy); brak okularow (A03: PROPOZYCJA); kubek z kawa to rekwizyt sceny, nie czesc referencji.

| id | rola | reference_ids | out_path | etap |
|---|---|---|---|---|
| `DABROWSKI_P1_30_glowny` | glowny (twarz z przodu) | (brak) | `media/referencje/postacie/DABROWSKI_P1_30_glowny.jpg` | 1 |
| `DABROWSKI_P1_30_3_4_lewo` | 3/4 w lewo | `DABROWSKI_P1_30_glowny` | `media/referencje/postacie/DABROWSKI_P1_30_3_4_lewo.jpg` | 2 |
| `DABROWSKI_P1_30_3_4_prawo` | 3/4 w prawo | `DABROWSKI_P1_30_glowny` | `media/referencje/postacie/DABROWSKI_P1_30_3_4_prawo.jpg` | 2 |
| `DABROWSKI_P1_30_sylwetka` | pelna sylwetka z przodu | `DABROWSKI_P1_30_glowny` | `media/referencje/postacie/DABROWSKI_P1_30_sylwetka.jpg` | 2 |

Opis EN obrazu `DABROWSKI_P1_30_glowny`:

```
Art style: modern Japanese anime and manga style, clean line art, soft cel shading, plain light-grey studio background, soft even daylight; natural semi-realistic proportions and muted natural colors. View: front-facing bust-up portrait (head, shoulders and upper torso), the character facing the camera and looking straight at the viewer, calm neutral expression with the mouth closed. Character: a 30-year-old man. Face: an intelligent, slightly absent-minded face that turns attentive when it looks at someone; an angular face with a strong brow, dark-brown eyes, straight dark eyebrows and an expressive mouth; handsome. Hair: dark brown hair, slightly messy. He has: visible stubble on an unshaven face, an oversized sweatshirt that is too big for him, and plain trousers. He does NOT have: no tie, no jacket, no glasses, no jewelry, no ring, no coffee cup. Single character only. No text, no logo, no watermark, no captions, no other people, no animals, no props in the hands, no bag.
```

#### 6.6.2 Wariant ok. 41 l. (P2)

- Wiek: a man of about 41.
- Wlosy: dark brown hair, tidier and neatly combed.
- Opis (PL): ok. 41 l. (Blok P2); ciemne wlosy uczesane; koszula robocza z podwinietymi rekawami; ogolony. NIE ma: krawata, marynarki, bluzy z P1.
- Ma (EN): a work shirt with the sleeves rolled up and plain trousers; clean-shaven.
- NIE ma (EN): no tie, no jacket, no oversized sweatshirt, no glasses, no jewelry, no stubble.
- Zrodlo: wiek ok. 41: wyliczenie z SC (30 + 11 lat po przyjezdzie; A03 RZ-08); koszula robocza z podwinietymi rekawami: A03 sek. 4.6 (`BP2`).
- PROPOZYCJA / BRAK DANYCH: kolor wlosow i brak zarostu: BRAK DANYCH (PROPOZYCJA); spodnie.

| id | rola | reference_ids | out_path | etap |
|---|---|---|---|---|
| `DABROWSKI_P2_41_glowny` | glowny (twarz z przodu) | `DABROWSKI_P1_30_glowny` | `media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg` | 2 |
| `DABROWSKI_P2_41_3_4_lewo` | 3/4 w lewo | `DABROWSKI_P2_41_glowny` | `media/referencje/postacie/DABROWSKI_P2_41_3_4_lewo.jpg` | 3 |
| `DABROWSKI_P2_41_3_4_prawo` | 3/4 w prawo | `DABROWSKI_P2_41_glowny` | `media/referencje/postacie/DABROWSKI_P2_41_3_4_prawo.jpg` | 3 |
| `DABROWSKI_P2_41_sylwetka` | pelna sylwetka z przodu | `DABROWSKI_P2_41_glowny` | `media/referencje/postacie/DABROWSKI_P2_41_sylwetka.jpg` | 3 |

Opis EN obrazu `DABROWSKI_P2_41_glowny`:

```
Use the input reference image only as the identity source for the face: keep the same facial structure, eye shape and color, nose, mouth and skin tone, and the same art style, but show this person at the age described below, with the hair and clothing described below (do not copy the hair or clothing of the input image). Art style: modern Japanese anime and manga style, clean line art, soft cel shading, plain light-grey studio background, soft even daylight; natural semi-realistic proportions and muted natural colors. View: front-facing bust-up portrait (head, shoulders and upper torso), the character facing the camera and looking straight at the viewer, calm neutral expression with the mouth closed. Character: a man of about 41. Face: an intelligent, slightly absent-minded face that turns attentive when it looks at someone; an angular face with a strong brow, dark-brown eyes, straight dark eyebrows and an expressive mouth; handsome. Hair: dark brown hair, tidier and neatly combed. He has: a work shirt with the sleeves rolled up and plain trousers; clean-shaven. He does NOT have: no tie, no jacket, no oversized sweatshirt, no glasses, no jewelry, no stubble. Single character only. No text, no logo, no watermark, no captions, no other people, no animals, no props in the hands, no bag.
```

#### 6.6.3 Wariant ok. 55 l. (P3)

- Wiek: a man of about 55.
- Wlosy: short neat grey hair.
- Opis (PL): ok. 55 l. (Blok P3); siwe krotkie wlosy; sweter akademicki na koszuli; ogolony. NIE ma: garnituru, krawata, okularow.
- Ma (EN): a knitted academic sweater over a collared shirt, and plain trousers; clean-shaven.
- NIE ma (EN): no suit, no tie, no jacket, no glasses, no jewelry.
- Zrodlo: wiek ok. 55: wyliczenie z SC (30 + 25 lat; A03 RZ-08); siwy: A03 sek. 4.6 (`BP3`).
- PROPOZYCJA / BRAK DANYCH: ubior: ROZBIEZNOSC RZ-09 (sekcja 8.2): wybrano sweter akademicki jako robocza PROPOZYCJE bez rozstrzygania (Q-07 otwarte); garnitur jako rozszerzenie po decyzji.

| id | rola | reference_ids | out_path | etap |
|---|---|---|---|---|
| `DABROWSKI_P3_55_glowny` | glowny (twarz z przodu) | `DABROWSKI_P1_30_glowny` | `media/referencje/postacie/DABROWSKI_P3_55_glowny.jpg` | 2 |
| `DABROWSKI_P3_55_3_4_lewo` | 3/4 w lewo | `DABROWSKI_P3_55_glowny` | `media/referencje/postacie/DABROWSKI_P3_55_3_4_lewo.jpg` | 3 |
| `DABROWSKI_P3_55_3_4_prawo` | 3/4 w prawo | `DABROWSKI_P3_55_glowny` | `media/referencje/postacie/DABROWSKI_P3_55_3_4_prawo.jpg` | 3 |
| `DABROWSKI_P3_55_sylwetka` | pelna sylwetka z przodu | `DABROWSKI_P3_55_glowny` | `media/referencje/postacie/DABROWSKI_P3_55_sylwetka.jpg` | 3 |

Opis EN obrazu `DABROWSKI_P3_55_glowny`:

```
Use the input reference image only as the identity source for the face: keep the same facial structure, eye shape and color, nose, mouth and skin tone, and the same art style, but show this person at the age described below, with the hair and clothing described below (do not copy the hair or clothing of the input image). Art style: modern Japanese anime and manga style, clean line art, soft cel shading, plain light-grey studio background, soft even daylight; natural semi-realistic proportions and muted natural colors. View: front-facing bust-up portrait (head, shoulders and upper torso), the character facing the camera and looking straight at the viewer, calm neutral expression with the mouth closed. Character: a man of about 55. Face: an intelligent, slightly absent-minded face that turns attentive when it looks at someone; an angular face with a strong brow, dark-brown eyes, straight dark eyebrows and an expressive mouth; handsome. Hair: short neat grey hair. He has: a knitted academic sweater over a collared shirt, and plain trousers; clean-shaven. He does NOT have: no suit, no tie, no jacket, no glasses, no jewelry. Single character only. No text, no logo, no watermark, no captions, no other people, no animals, no props in the hands, no bag.
```

### 6.7 Dr Aga Bryk z d. Strand (CH-07, zestaw A03: ZR-13..ZR-15)

**Rdzen twarzy (jeden blok, wspolny dla wszystkich wariantow):**

```
a focused, clinical, composed face with a soft jaw, large dark-brown eyes under straight dark eyebrows, a small straight nose and calm lips; fair skin
```

- Zrodlo rdzenia: twarz skupiona, kliniczna, 'rozpoznawanie anomalii, nie strach' (A03 sek. 4.7).
- PROPOZYCJA / BRAK DANYCH w rdzeniu: ksztalt twarzy, kolor oczu, brwi, nos, usta, skora: BRAK DANYCH (A03 sek. 4.7, Q-09); celowego podobienstwa do Very NIE wprowadzono (ROZBIEZNOSC RZ-11, Q-06 otwarte, sekcja 8.2); kotwica = wariant dzis (34 l.), zeby kotwica nie zalezala od zgody w sprawie dziecka (Q-10).

#### 6.7.1 Wariant 34 l. (dzis) (kotwica osoby)

- Wiek: a 34-year-old woman.
- Wlosy: short dark-brown hair, chin-length with a clean cut.
- Opis (PL): 34 l. (dzis, Sceny 4, 7, 12, 13, 14); krotkie ciemne wlosy (do podbrodka); bialy kitel, stetoskop na szyi, identyfikator bez tekstu. NIE ma: zielonego fartucha chirurga, rekawiczek, obraczki, bizuterii.
- Ma (EN): a white doctor's coat over a plain top and dark trousers, a stethoscope around the neck, a plain ID badge on a lanyard with no readable text.
- NIE ma (EN): no green surgical scrubs, no surgical gloves, no mask, no ring, no jewelry, no bag, no clipboard, no readable text.
- Zrodlo: wiek 34 i krotkie wlosy: SC ('34 lata. Krótkie włosy, twarz skupiona, krok pewny.'); ciemne wlosy: A03 sek. 4.7 (`BS4`, `BS7`, `BS12`); kitel, identyfikator, stetoskop: A03 sek. 4.7 i 8.15.
- PROPOZYCJA / BRAK DANYCH: dlugosc 'krotkie' = do podbrodka (PROPOZYCJA); obraczka: BRAK DANYCH (Q-11 otwarte), nie dodana; podobienstwo do Very (Q-06).

| id | rola | reference_ids | out_path | etap |
|---|---|---|---|---|
| `AGA_dzis34_glowny` | glowny (twarz z przodu) | (brak) | `media/referencje/postacie/AGA_dzis34_glowny.jpg` | 1 |
| `AGA_dzis34_3_4_lewo` | 3/4 w lewo | `AGA_dzis34_glowny` | `media/referencje/postacie/AGA_dzis34_3_4_lewo.jpg` | 2 |
| `AGA_dzis34_3_4_prawo` | 3/4 w prawo | `AGA_dzis34_glowny` | `media/referencje/postacie/AGA_dzis34_3_4_prawo.jpg` | 2 |
| `AGA_dzis34_sylwetka` | pelna sylwetka z przodu | `AGA_dzis34_glowny` | `media/referencje/postacie/AGA_dzis34_sylwetka.jpg` | 2 |

Opis EN obrazu `AGA_dzis34_glowny`:

```
Art style: modern Japanese anime and manga style, clean line art, soft cel shading, plain light-grey studio background, soft even daylight; natural semi-realistic proportions and muted natural colors. View: front-facing bust-up portrait (head, shoulders and upper torso), the character facing the camera and looking straight at the viewer, calm neutral expression with the mouth closed. Character: a 34-year-old woman. Face: a focused, clinical, composed face with a soft jaw, large dark-brown eyes under straight dark eyebrows, a small straight nose and calm lips; fair skin. Hair: short dark-brown hair, chin-length with a clean cut. She has: a white doctor's coat over a plain top and dark trousers, a stethoscope around the neck, a plain ID badge on a lanyard with no readable text. She does NOT have: no green surgical scrubs, no surgical gloves, no mask, no ring, no jewelry, no bag, no clipboard, no readable text. Single character only. No text, no logo, no watermark, no captions, no other people, no animals, no props in the hands, no bag.
```

#### 6.7.2 Wariant 19 l. (P3)

- Wiek: a 19-year-old young woman.
- Wlosy: short dark-brown hair, slightly tousled.
- Opis (PL): 19 l. (Blok P3); krotkie ciemne wlosy lekko rozczochrane; zwykly sweter i dzinsy. NIE ma: kitla, plecaka, bizuterii.
- Ma (EN): casual student clothes: a plain sweater and jeans.
- NIE ma (EN): no white coat, no backpack, no ring, no jewelry, no readable text.
- Zrodlo: wiek 19: SC ('Aga (19 lat) właśnie wróciła'); krotkie ciemne wlosy: A03 sek. 4.7 (`BP3`).
- PROPOZYCJA / BRAK DANYCH: ubior (BRAK DANYCH kolor); plecak sceny nie jest czescia referencji.

| id | rola | reference_ids | out_path | etap |
|---|---|---|---|---|
| `AGA_P3_19_glowny` | glowny (twarz z przodu) | `AGA_dzis34_glowny` | `media/referencje/postacie/AGA_P3_19_glowny.jpg` | 2 |
| `AGA_P3_19_3_4_lewo` | 3/4 w lewo | `AGA_P3_19_glowny` | `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` | 3 |
| `AGA_P3_19_3_4_prawo` | 3/4 w prawo | `AGA_P3_19_glowny` | `media/referencje/postacie/AGA_P3_19_3_4_prawo.jpg` | 3 |
| `AGA_P3_19_sylwetka` | pelna sylwetka z przodu | `AGA_P3_19_glowny` | `media/referencje/postacie/AGA_P3_19_sylwetka.jpg` | 3 |

Opis EN obrazu `AGA_P3_19_glowny`:

```
Use the input reference image only as the identity source for the face: keep the same facial structure, eye shape and color, nose, mouth and skin tone, and the same art style, but show this person at the age described below, with the hair and clothing described below (do not copy the hair or clothing of the input image). Art style: modern Japanese anime and manga style, clean line art, soft cel shading, plain light-grey studio background, soft even daylight; natural semi-realistic proportions and muted natural colors. View: front-facing bust-up portrait (head, shoulders and upper torso), the character facing the camera and looking straight at the viewer, calm neutral expression with the mouth closed. Character: a 19-year-old young woman. Face: a focused, clinical, composed face with a soft jaw, large dark-brown eyes under straight dark eyebrows, a small straight nose and calm lips; fair skin. Hair: short dark-brown hair, slightly tousled. She has: casual student clothes: a plain sweater and jeans. She does NOT have: no white coat, no backpack, no ring, no jewelry, no readable text. Single character only. No text, no logo, no watermark, no captions, no other people, no animals, no props in the hands, no bag.
```

#### 6.7.3 Wariant ok. 4-5 l. (P2, mala)

- Wiek: a small girl of about 4 to 5 years old, with a child's proportions and a softly rounded version of the same face.
- Wlosy: short dark-brown hair.
- Opis (PL): ok. 4-5 l. (Blok P2); krotkie ciemne wlosy; zwykle ubranie dziecka bez napisow. NIE ma: bizuterii, zabawek, logo. BLOKADA: filtry tresci wobec dzieci niepotwierdzone (Q-10).
- Ma (EN): ordinary everyday children's clothes: a plain pastel sweater and simple trousers without logos or text.
- NIE ma (EN): no jewelry, no toys, no text or logo, no adult features.
- Zrodlo: wiek: SC ('AGA (mała, może 4-5 lat) wybiega do kuchni'); A03 sek. 8.13.
- PROPOZYCJA / BRAK DANYCH: kolor wlosow i ubior: BRAK DANYCH (ciaglosc z wariantami doroslymi: PROPOZYCJA).
- **BLOKADA:** Q-10 (A03): zachowanie filtrow tresci wobec wizerunkow dzieci niepotwierdzone (ECHO-023 / ECHO-063: temat RESEARCH-004 jeszcze nie wykonany); nie generowac przed zgoda wlasciciela.

| id | rola | reference_ids | out_path | etap |
|---|---|---|---|---|
| `AGA_P2_mala_glowny` | glowny (twarz z przodu) | `AGA_dzis34_glowny` | `media/referencje/postacie/AGA_P2_mala_glowny.jpg` | 2 |
| `AGA_P2_mala_3_4_lewo` | 3/4 w lewo | `AGA_P2_mala_glowny` | `media/referencje/postacie/AGA_P2_mala_3_4_lewo.jpg` | 3 |
| `AGA_P2_mala_3_4_prawo` | 3/4 w prawo | `AGA_P2_mala_glowny` | `media/referencje/postacie/AGA_P2_mala_3_4_prawo.jpg` | 3 |
| `AGA_P2_mala_sylwetka` | pelna sylwetka z przodu | `AGA_P2_mala_glowny` | `media/referencje/postacie/AGA_P2_mala_sylwetka.jpg` | 3 |

Opis EN obrazu `AGA_P2_mala_glowny`:

```
Use the input reference image only as the identity source for the face: keep the same facial structure, eye shape and color, nose, mouth and skin tone, and the same art style, but show this person at the age described below, with the hair and clothing described below (do not copy the hair or clothing of the input image). Art style: modern Japanese anime and manga style, clean line art, soft cel shading, plain light-grey studio background, soft even daylight; natural semi-realistic proportions and muted natural colors. View: front-facing bust-up portrait (head, shoulders and upper torso), the character facing the camera and looking straight at the viewer, calm neutral expression with the mouth closed. Character: a small girl of about 4 to 5 years old, with a child's proportions and a softly rounded version of the same face. Face: a focused, clinical, composed face with a soft jaw, large dark-brown eyes under straight dark eyebrows, a small straight nose and calm lips; fair skin. Hair: short dark-brown hair. She has: ordinary everyday children's clothes: a plain pastel sweater and simple trousers without logos or text. She does NOT have: no jewelry, no toys, no text or logo, no adult features. Single character only. No text, no logo, no watermark, no captions, no other people, no animals, no props in the hands, no bag.
```

### 6.8 Dr Pawel Bryk (CH-08, zestaw A03: ZR-16)

**Rdzen twarzy (jeden blok, wspolny dla wszystkich wariantow):**

```
a warm, calm, kind face of someone who likes to explain, with a strong straight jaw, dark-brown eyes under relaxed eyebrows, a straight nose and a gentle mouth; tall
```

- Zrodlo rdzenia: twarz cieply, spokojny, 'ktos kto tlumaczy i lubi tlumaczyc'; wysoki (A03 sek. 4.8).
- PROPOZYCJA / BRAK DANYCH w rdzeniu: ksztalt szczeki, kolor oczu, brwi, nos, usta: BRAK DANYCH (A03 sek. 4.8, Q-09).

#### 6.8.1 Wariant 38 l. (kotwica osoby)

- Wiek: a 38-year-old man.
- Wlosy: short dark hair, with a faint outline of a short beard.
- Opis (PL): 38 l.; krotkie ciemne wlosy, zarys brody; zielony fartuch chirurga (komplet). NIE ma: bialego kitla, stroju pacjenta, czepka, maski, obraczki.
- Ma (EN): green surgical scrubs (a short-sleeved V-neck top and matching trousers).
- NIE ma (EN): no white coat, no hospital gown, no surgical cap, no mask, no ring, no jewelry, no readable text.
- Zrodlo: wiek 38: SC (obsada); ciemne wlosy, zarys brody, zielony fartuch chirurga: A03 sek. 4.8 i 8.16 (`BS4`, `BS7`).
- PROPOZYCJA / BRAK DANYCH: obraczka: BRAK DANYCH (Q-11 otwarte), nie dodana; ubior pacjenta w Scenie 12 (koszula szpitalna, goraczka): rozszerzenie po akceptacji.

| id | rola | reference_ids | out_path | etap |
|---|---|---|---|---|
| `PAWEL_38_glowny` | glowny (twarz z przodu) | (brak) | `media/referencje/postacie/PAWEL_38_glowny.jpg` | 1 |
| `PAWEL_38_3_4_lewo` | 3/4 w lewo | `PAWEL_38_glowny` | `media/referencje/postacie/PAWEL_38_3_4_lewo.jpg` | 2 |
| `PAWEL_38_3_4_prawo` | 3/4 w prawo | `PAWEL_38_glowny` | `media/referencje/postacie/PAWEL_38_3_4_prawo.jpg` | 2 |
| `PAWEL_38_sylwetka` | pelna sylwetka z przodu | `PAWEL_38_glowny` | `media/referencje/postacie/PAWEL_38_sylwetka.jpg` | 2 |

Opis EN obrazu `PAWEL_38_glowny`:

```
Art style: modern Japanese anime and manga style, clean line art, soft cel shading, plain light-grey studio background, soft even daylight; natural semi-realistic proportions and muted natural colors. View: front-facing bust-up portrait (head, shoulders and upper torso), the character facing the camera and looking straight at the viewer, calm neutral expression with the mouth closed. Character: a 38-year-old man. Face: a warm, calm, kind face of someone who likes to explain, with a strong straight jaw, dark-brown eyes under relaxed eyebrows, a straight nose and a gentle mouth; tall. Hair: short dark hair, with a faint outline of a short beard. He has: green surgical scrubs (a short-sleeved V-neck top and matching trousers). He does NOT have: no white coat, no hospital gown, no surgical cap, no mask, no ring, no jewelry, no readable text. Single character only. No text, no logo, no watermark, no captions, no other people, no animals, no props in the hands, no bag.
```

### 6.9 Prezenterka (Wstawki T-10 i T-1) (CH-16, zestaw A03: ZR-17)

**Rdzen twarzy (jeden blok, wspolny dla wszystkich wariantow):**

```
a calm, controlled, professional news-anchor face with symmetrical features, hazel eyes and neatly shaped eyebrows
```

- Zrodlo rdzenia: twarz spokojna, profesjonalna (A03 CH-16 i 8.17, `BW10`); ta sama osoba w obu wstawkach (SC).
- PROPOZYCJA / BRAK DANYCH w rdzeniu: kolor oczu, brwi, rysy: BRAK DANYCH (A03 CH-16).

#### 6.9.1 Wariant ok. 35-40 l. (kotwica osoby)

- Wiek: a woman of about 37 (between 35 and 40).
- Wlosy: chestnut-brown shoulder-length hair, professionally styled.
- Opis (PL): ok. 35-40 l.; profesjonalna fryzura; prosta bluzka w ciemnym, neutralnym kolorze. NIE ma: marynarki navy, mikrofonu, logo, bizuterii.
- Ma (EN): a plain blouse in a dark neutral colour, no jacket.
- NIE ma (EN): no navy blazer, no microphone, no jewelry, no logo or readable text.
- Zrodlo: wiek 35-40 i profesjonalna fryzura: A03 CH-16 (`BW10`); ta sama bluzka w T-10 i T-1: SC (Wstawka T-1: 'Prezenterka -- ta sama bluzka drugi dzień z rzędu.').
- PROPOZYCJA / BRAK DANYCH: ROZBIEZNOSC RZ-18 (sekcja 8.2): marynarka navy (`BW10`) vs ta sama bluzka (SC) - bez rozstrzygania; kolor wlosow, rysy; wyczerpanie w T-1 to stan sceny, nie referencji.

| id | rola | reference_ids | out_path | etap |
|---|---|---|---|---|
| `PREZENTERKA_35_40_glowny` | glowny (twarz z przodu) | (brak) | `media/referencje/postacie/PREZENTERKA_35_40_glowny.jpg` | 1 |
| `PREZENTERKA_35_40_3_4_lewo` | 3/4 w lewo | `PREZENTERKA_35_40_glowny` | `media/referencje/postacie/PREZENTERKA_35_40_3_4_lewo.jpg` | 2 |
| `PREZENTERKA_35_40_3_4_prawo` | 3/4 w prawo | `PREZENTERKA_35_40_glowny` | `media/referencje/postacie/PREZENTERKA_35_40_3_4_prawo.jpg` | 2 |
| `PREZENTERKA_35_40_sylwetka` | pelna sylwetka z przodu | `PREZENTERKA_35_40_glowny` | `media/referencje/postacie/PREZENTERKA_35_40_sylwetka.jpg` | 2 |

Opis EN obrazu `PREZENTERKA_35_40_glowny`:

```
Art style: modern Japanese anime and manga style, clean line art, soft cel shading, plain light-grey studio background, soft even daylight; natural semi-realistic proportions and muted natural colors. View: front-facing bust-up portrait (head, shoulders and upper torso), the character facing the camera and looking straight at the viewer, calm neutral expression with the mouth closed. Character: a woman of about 37 (between 35 and 40). Face: a calm, controlled, professional news-anchor face with symmetrical features, hazel eyes and neatly shaped eyebrows. Hair: chestnut-brown shoulder-length hair, professionally styled. She has: a plain blouse in a dark neutral colour, no jacket. She does NOT have: no navy blazer, no microphone, no jewelry, no logo or readable text. Single character only. No text, no logo, no watermark, no captions, no other people, no animals, no props in the hands, no bag.
```

### 6.10 Joanna, pielegniarka (Sceny 4 i 13) (CH-09, zestaw A03: ZR-18)

**Rdzen twarzy (jeden blok, wspolny dla wszystkich wariantow):**

```
a calm, professional, reassuring face with a softly rounded jaw, dark-brown eyes and gentle lines at the eyes
```

- Zrodlo rdzenia: twarz spokojna, profesjonalna (A03 CH-09, `BS4`).
- PROPOZYCJA / BRAK DANYCH w rdzeniu: ksztalt szczeki, oczy: BRAK DANYCH (A03 CH-09).

#### 6.10.1 Wariant 40+ l. (kotwica osoby)

- Wiek: a woman of about 45 (over 40).
- Wlosy: brown hair tied back in a neat low bun.
- Opis (PL): 40+ l. (ok. 45); brazowe wlosy w niskim koku; jasnoniebieska tunika pielegniarska ze spodniami. NIE ma: bialego kitla, maski, bizuterii.
- Ma (EN): a light-blue nurse's tunic with matching trousers.
- NIE ma (EN): no doctor's white coat, no mask, no cap, no jewelry, no readable text.
- Zrodlo: SC: 'PIELĘGNIARKA JOANNA' (Sceny 4 i 13); 40+ lat, fartuch pielegniarski, spokojna, profesjonalna: A03 CH-09 (`BS4`).
- PROPOZYCJA / BRAK DANYCH: wiek ok. 45 to konkretyzacja '40+'; wlosy i kolor stroju: BRAK DANYCH; rysy.

| id | rola | reference_ids | out_path | etap |
|---|---|---|---|---|
| `JOANNA_40plus_glowny` | glowny (twarz z przodu) | (brak) | `media/referencje/postacie/JOANNA_40plus_glowny.jpg` | 1 |
| `JOANNA_40plus_3_4_lewo` | 3/4 w lewo | `JOANNA_40plus_glowny` | `media/referencje/postacie/JOANNA_40plus_3_4_lewo.jpg` | 2 |
| `JOANNA_40plus_3_4_prawo` | 3/4 w prawo | `JOANNA_40plus_glowny` | `media/referencje/postacie/JOANNA_40plus_3_4_prawo.jpg` | 2 |
| `JOANNA_40plus_sylwetka` | pelna sylwetka z przodu | `JOANNA_40plus_glowny` | `media/referencje/postacie/JOANNA_40plus_sylwetka.jpg` | 2 |

Opis EN obrazu `JOANNA_40plus_glowny`:

```
Art style: modern Japanese anime and manga style, clean line art, soft cel shading, plain light-grey studio background, soft even daylight; natural semi-realistic proportions and muted natural colors. View: front-facing bust-up portrait (head, shoulders and upper torso), the character facing the camera and looking straight at the viewer, calm neutral expression with the mouth closed. Character: a woman of about 45 (over 40). Face: a calm, professional, reassuring face with a softly rounded jaw, dark-brown eyes and gentle lines at the eyes. Hair: brown hair tied back in a neat low bun. She has: a light-blue nurse's tunic with matching trousers. She does NOT have: no doctor's white coat, no mask, no cap, no jewelry, no readable text. Single character only. No text, no logo, no watermark, no captions, no other people, no animals, no props in the hands, no bag.
```

### 6.11 Beata, kolezanka z PSE (Scena 11) (CH-10, zestaw A03: ZR-19)

**Rdzen twarzy (jeden blok, wspolny dla wszystkich wariantow):**

```
a narrow face with grey-blue eyes, slightly tight eyebrows and a visibly tense, tightly held mouth
```

- Zrodlo rdzenia: twarz 'widocznie napieta' (A03 CH-10, `BS11`).
- PROPOZYCJA / BRAK DANYCH w rdzeniu: ksztalt twarzy, kolor oczu: BRAK DANYCH (A03 CH-10).

#### 6.11.1 Wariant ok. 40 l. (kotwica osoby)

- Wiek: a woman of about 40.
- Wlosy: short light-blond hair.
- Opis (PL): ok. 40 l.; krotkie jasne wlosy; zwykla bluzka pod kardiganem, ciemne spodnie. NIE ma: logo firmy, bizuterii, laptopa.
- Ma (EN): plain work clothes: a simple blouse under a plain cardigan, and dark trousers.
- NIE ma (EN): no company logo, no uniform text, no jewelry, no laptop, no readable text.
- Zrodlo: SC: 'BEATA' (Scena 11); ok. 40 lat, krotkie jasne wlosy, napieta: A03 CH-10 (`BS11`).
- PROPOZYCJA / BRAK DANYCH: ubior ('strój roboczy' bez szczegolow w A03), rysy.

| id | rola | reference_ids | out_path | etap |
|---|---|---|---|---|
| `BEATA_40_glowny` | glowny (twarz z przodu) | (brak) | `media/referencje/postacie/BEATA_40_glowny.jpg` | 1 |
| `BEATA_40_3_4_lewo` | 3/4 w lewo | `BEATA_40_glowny` | `media/referencje/postacie/BEATA_40_3_4_lewo.jpg` | 2 |
| `BEATA_40_3_4_prawo` | 3/4 w prawo | `BEATA_40_glowny` | `media/referencje/postacie/BEATA_40_3_4_prawo.jpg` | 2 |
| `BEATA_40_sylwetka` | pelna sylwetka z przodu | `BEATA_40_glowny` | `media/referencje/postacie/BEATA_40_sylwetka.jpg` | 2 |

Opis EN obrazu `BEATA_40_glowny`:

```
Art style: modern Japanese anime and manga style, clean line art, soft cel shading, plain light-grey studio background, soft even daylight; natural semi-realistic proportions and muted natural colors. View: front-facing bust-up portrait (head, shoulders and upper torso), the character facing the camera and looking straight at the viewer, calm neutral expression with the mouth closed. Character: a woman of about 40. Face: a narrow face with grey-blue eyes, slightly tight eyebrows and a visibly tense, tightly held mouth. Hair: short light-blond hair. She has: plain work clothes: a simple blouse under a plain cardigan, and dark trousers. She does NOT have: no company logo, no uniform text, no jewelry, no laptop, no readable text. Single character only. No text, no logo, no watermark, no captions, no other people, no animals, no props in the hands, no bag.
```

### 6.12 Premier (Wstawka T-1) (CH-18, zestaw A03: ZR-20)

**Rdzen twarzy (jeden blok, wspolny dla wszystkich wariantow):**

```
a pale, weary face with tired grey eyes and dark circles under them, a prominent nose and thin lips
```

- Zrodlo rdzenia: twarz 'blada, tygodniowy brak snu' (SC: 'Premier na żywo -- blady, tygodniowy brak snu'); A03 CH-18.
- PROPOZYCJA / BRAK DANYCH w rdzeniu: ksztalt nosa, oczy: BRAK DANYCH.

#### 6.12.1 Wariant ok. 55 l. (kotwica osoby)

- Wiek: a man of about 55.
- Wlosy: short grey-brown hair, neatly combed.
- Opis (PL): ok. 55 l.; blada, zmeczona twarz; krotkie siwiejace wlosy; ciemny garnitur, biala koszula, ciemny krawat. NIE ma: kartki, mikrofonu, mownicy, znaczkow.
- Ma (EN): a dark suit with a white shirt and a plain dark tie.
- NIE ma (EN): no sheet of paper, no microphone, no lectern, no flag pin, no logo, no jewelry, no readable text.
- Zrodlo: wiek ok. 55 i garnitur: A03 CH-18 (`BW1`); twarz blada, tygodniowy brak snu: SC.
- PROPOZYCJA / BRAK DANYCH: wlosy, krawat, rysy: BRAK DANYCH.

| id | rola | reference_ids | out_path | etap |
|---|---|---|---|---|
| `PREMIER_55_glowny` | glowny (twarz z przodu) | (brak) | `media/referencje/postacie/PREMIER_55_glowny.jpg` | 1 |
| `PREMIER_55_3_4_lewo` | 3/4 w lewo | `PREMIER_55_glowny` | `media/referencje/postacie/PREMIER_55_3_4_lewo.jpg` | 2 |
| `PREMIER_55_3_4_prawo` | 3/4 w prawo | `PREMIER_55_glowny` | `media/referencje/postacie/PREMIER_55_3_4_prawo.jpg` | 2 |
| `PREMIER_55_sylwetka` | pelna sylwetka z przodu | `PREMIER_55_glowny` | `media/referencje/postacie/PREMIER_55_sylwetka.jpg` | 2 |

Opis EN obrazu `PREMIER_55_glowny`:

```
Art style: modern Japanese anime and manga style, clean line art, soft cel shading, plain light-grey studio background, soft even daylight; natural semi-realistic proportions and muted natural colors. View: front-facing bust-up portrait (head, shoulders and upper torso), the character facing the camera and looking straight at the viewer, calm neutral expression with the mouth closed. Character: a man of about 55. Face: a pale, weary face with tired grey eyes and dark circles under them, a prominent nose and thin lips. Hair: short grey-brown hair, neatly combed. He has: a dark suit with a white shirt and a plain dark tie. He does NOT have: no sheet of paper, no microphone, no lectern, no flag pin, no logo, no jewelry, no readable text. Single character only. No text, no logo, no watermark, no captions, no other people, no animals, no props in the hands, no bag.
```

### 6.13 Epidemiolog, kobieta (Wstawka T-5) (CH-17, zestaw A03: ZR-21)

**Rdzen twarzy (jeden blok, wspolny dla wszystkich wariantow):**

```
a tired, direct, no-nonsense face with sharp dark eyes, strong eyebrows and a firm mouth, with no make-up
```

- Zrodlo rdzenia: twarz zmeczona, bez makijazu (SC: 'Epidemiolog -- zmęczona, bez owijania w bawełnę'); A03 CH-17 (`BW5`).
- PROPOZYCJA / BRAK DANYCH w rdzeniu: oczy, brwi: BRAK DANYCH.

#### 6.13.1 Wariant ok. 50 l. (kotwica osoby)

- Wiek: a woman of about 50.
- Wlosy: short brown hair streaked with grey.
- Opis (PL): ok. 50 l.; zmeczona twarz bez makijazu; krotkie brazowe wlosy z siwizna; ciemna marynarka. NIE ma: makijazu, bizuterii, mikrofonu.
- Ma (EN): a dark blazer over a plain top.
- NIE ma (EN): no make-up, no jewelry, no glasses, no microphone, no readable text.
- Zrodlo: SC: 'Epidemiolog -- zmęczona, bez owijania w bawełnę' (Wstawka T-5); ok. 50 lat, ciemna marynarka, bez makijazu: A03 CH-17 (`BW5`).
- PROPOZYCJA / BRAK DANYCH: wlosy, rysy: BRAK DANYCH.

| id | rola | reference_ids | out_path | etap |
|---|---|---|---|---|
| `EPIDEMIOLOG_50_glowny` | glowny (twarz z przodu) | (brak) | `media/referencje/postacie/EPIDEMIOLOG_50_glowny.jpg` | 1 |
| `EPIDEMIOLOG_50_3_4_lewo` | 3/4 w lewo | `EPIDEMIOLOG_50_glowny` | `media/referencje/postacie/EPIDEMIOLOG_50_3_4_lewo.jpg` | 2 |
| `EPIDEMIOLOG_50_3_4_prawo` | 3/4 w prawo | `EPIDEMIOLOG_50_glowny` | `media/referencje/postacie/EPIDEMIOLOG_50_3_4_prawo.jpg` | 2 |
| `EPIDEMIOLOG_50_sylwetka` | pelna sylwetka z przodu | `EPIDEMIOLOG_50_glowny` | `media/referencje/postacie/EPIDEMIOLOG_50_sylwetka.jpg` | 2 |

Opis EN obrazu `EPIDEMIOLOG_50_glowny`:

```
Art style: modern Japanese anime and manga style, clean line art, soft cel shading, plain light-grey studio background, soft even daylight; natural semi-realistic proportions and muted natural colors. View: front-facing bust-up portrait (head, shoulders and upper torso), the character facing the camera and looking straight at the viewer, calm neutral expression with the mouth closed. Character: a woman of about 50. Face: a tired, direct, no-nonsense face with sharp dark eyes, strong eyebrows and a firm mouth, with no make-up. Hair: short brown hair streaked with grey. She has: a dark blazer over a plain top. She does NOT have: no make-up, no jewelry, no glasses, no microphone, no readable text. Single character only. No text, no logo, no watermark, no captions, no other people, no animals, no props in the hands, no bag.
```

### 6.14 Rzeczniczka WHO (Scena 14; w SC etykieta RZECZNIK WHO) (CH-20, zestaw A03: ZR-22)

**Rdzen twarzy (jeden blok, wspolny dla wszystkich wariantow):**

```
a composed, formal face with calm hazel eyes, neat eyebrows and a controlled expression
```

- Zrodlo rdzenia: kobieta na podium, ta sama w dwoch ujeciach (SC Scena 14); A03 CH-20.
- PROPOZYCJA / BRAK DANYCH w rdzeniu: rysy: BRAK DANYCH (A03 CH-20).

#### 6.14.1 Wariant ok. 50 l. (kotwica osoby)

- Wiek: a woman of about 50.
- Wlosy: neat dark hair pulled back.
- Opis (PL): ok. 50 l.; schludne ciemne wlosy zebrane do tylu; formalny ciemny zakiet na bialej bluzce. NIE ma: logo, kartki, szklanki, bizuterii.
- Ma (EN): a formal dark jacket over a white blouse.
- NIE ma (EN): no logo or badge text, no sheet of paper, no glass of water, no jewelry, no readable text.
- Zrodlo: SC: 'Kobieta na podium' i 'Ta sama kobieta, co wcześniej przy podium' (Scena 14); ok. 50 lat: A03 CH-20 (`BZD`).
- PROPOZYCJA / BRAK DANYCH: ubior i wlosy: BRAK DANYCH; ROZBIEZNOSC RZ-19 (etykieta rodzaju meskiego 'RZECZNIK WHO' vs kobieta w didaskaliach) - bez rozstrzygania; rysy.

| id | rola | reference_ids | out_path | etap |
|---|---|---|---|---|
| `RZECZNICZKA_WHO_50_glowny` | glowny (twarz z przodu) | (brak) | `media/referencje/postacie/RZECZNICZKA_WHO_50_glowny.jpg` | 1 |
| `RZECZNICZKA_WHO_50_3_4_lewo` | 3/4 w lewo | `RZECZNICZKA_WHO_50_glowny` | `media/referencje/postacie/RZECZNICZKA_WHO_50_3_4_lewo.jpg` | 2 |
| `RZECZNICZKA_WHO_50_3_4_prawo` | 3/4 w prawo | `RZECZNICZKA_WHO_50_glowny` | `media/referencje/postacie/RZECZNICZKA_WHO_50_3_4_prawo.jpg` | 2 |
| `RZECZNICZKA_WHO_50_sylwetka` | pelna sylwetka z przodu | `RZECZNICZKA_WHO_50_glowny` | `media/referencje/postacie/RZECZNICZKA_WHO_50_sylwetka.jpg` | 2 |

Opis EN obrazu `RZECZNICZKA_WHO_50_glowny`:

```
Art style: modern Japanese anime and manga style, clean line art, soft cel shading, plain light-grey studio background, soft even daylight; natural semi-realistic proportions and muted natural colors. View: front-facing bust-up portrait (head, shoulders and upper torso), the character facing the camera and looking straight at the viewer, calm neutral expression with the mouth closed. Character: a woman of about 50. Face: a composed, formal face with calm hazel eyes, neat eyebrows and a controlled expression. Hair: neat dark hair pulled back. She has: a formal dark jacket over a white blouse. She does NOT have: no logo or badge text, no sheet of paper, no glass of water, no jewelry, no readable text. Single character only. No text, no logo, no watermark, no captions, no other people, no animals, no props in the hands, no bag.
```

### 6.15 Agnieszka, pracownica PSE (Scena 11) (CH-11, zestaw A03: brak zestawu ZR (A03 sek. 8.24))

**Rdzen twarzy (jeden blok, wspolny dla wszystkich wariantow):**

```
an alert, friendly, round face with light-brown eyes and soft features
```

- Zrodlo rdzenia: BRAK DANYCH (SC i beaty nie opisuja rysow; A03 CH-11).
- PROPOZYCJA / BRAK DANYCH w rdzeniu: wszystkie cechy rysow: PROPOZYCJA, zeby odroznic od Eli (A03 CH-12).

#### 6.15.1 Wariant ok. 30-35 l. (kotwica osoby)

- Wiek: a woman of about 32.
- Wlosy: long straight dark-blond hair tied in a ponytail.
- Opis (PL): ok. 30-35 l.; dlugie proste ciemnoblond wlosy w kucyk; zwykla bluzka, ciemne spodnie. NIE ma: laptopa, logo, bizuterii.
- Ma (EN): ordinary work clothes: a plain blouse and dark trousers.
- NIE ma (EN): no laptop, no company logo, no lanyard text, no jewelry, no readable text.
- Zrodlo: SC: 'Agnieszka -- bierz R-dziewiętnaście.' (Scena 11; 'Dwie inne kobiety wchodzą do sali z laptopami'); ok. 30-35 lat: A03 CH-11 (`BS11`).
- PROPOZYCJA / BRAK DANYCH: caly wyglad (BRAK DANYCH); roznica wobec Eli to PROPOZYCJA (A03 CH-12).

| id | rola | reference_ids | out_path | etap |
|---|---|---|---|---|
| `AGNIESZKA_30_35_glowny` | glowny (twarz z przodu) | (brak) | `media/referencje/postacie/AGNIESZKA_30_35_glowny.jpg` | 1 |
| `AGNIESZKA_30_35_3_4_lewo` | 3/4 w lewo | `AGNIESZKA_30_35_glowny` | `media/referencje/postacie/AGNIESZKA_30_35_3_4_lewo.jpg` | 2 |
| `AGNIESZKA_30_35_3_4_prawo` | 3/4 w prawo | `AGNIESZKA_30_35_glowny` | `media/referencje/postacie/AGNIESZKA_30_35_3_4_prawo.jpg` | 2 |
| `AGNIESZKA_30_35_sylwetka` | pelna sylwetka z przodu | `AGNIESZKA_30_35_glowny` | `media/referencje/postacie/AGNIESZKA_30_35_sylwetka.jpg` | 2 |

Opis EN obrazu `AGNIESZKA_30_35_glowny`:

```
Art style: modern Japanese anime and manga style, clean line art, soft cel shading, plain light-grey studio background, soft even daylight; natural semi-realistic proportions and muted natural colors. View: front-facing bust-up portrait (head, shoulders and upper torso), the character facing the camera and looking straight at the viewer, calm neutral expression with the mouth closed. Character: a woman of about 32. Face: an alert, friendly, round face with light-brown eyes and soft features. Hair: long straight dark-blond hair tied in a ponytail. She has: ordinary work clothes: a plain blouse and dark trousers. She does NOT have: no laptop, no company logo, no lanyard text, no jewelry, no readable text. Single character only. No text, no logo, no watermark, no captions, no other people, no animals, no props in the hands, no bag.
```

### 6.16 Ela, pracownica PSE (Scena 11) (CH-12, zestaw A03: brak zestawu ZR (A03 sek. 8.24))

**Rdzen twarzy (jeden blok, wspolny dla wszystkich wariantow):**

```
a sharp, angular face with dark eyes, defined cheekbones and a thin straight mouth
```

- Zrodlo rdzenia: BRAK DANYCH (SC i beaty nie opisuja rysow; A03 CH-12).
- PROPOZYCJA / BRAK DANYCH w rdzeniu: wszystkie cechy rysow: PROPOZYCJA, zeby odroznic od Agnieszki (A03 CH-12).

#### 6.16.1 Wariant ok. 30-35 l. (kotwica osoby)

- Wiek: a woman of about 33.
- Wlosy: a short black bob with a straight cut.
- Opis (PL): ok. 30-35 l.; krotkie czarne wlosy (bob); zwykly sweter, ciemne spodnie. NIE ma: laptopa, logo, bizuterii.
- Ma (EN): ordinary work clothes: a plain knitted sweater and dark trousers.
- NIE ma (EN): no laptop, no company logo, no lanyard text, no jewelry, no readable text.
- Zrodlo: SC: 'Ela -- R-dwadzieścia dwa.' (Scena 11); ok. 30-35 lat: A03 CH-12 (`BS11`).
- PROPOZYCJA / BRAK DANYCH: caly wyglad (BRAK DANYCH); roznica wobec Agnieszki to PROPOZYCJA (A03 CH-12).

| id | rola | reference_ids | out_path | etap |
|---|---|---|---|---|
| `ELA_30_35_glowny` | glowny (twarz z przodu) | (brak) | `media/referencje/postacie/ELA_30_35_glowny.jpg` | 1 |
| `ELA_30_35_3_4_lewo` | 3/4 w lewo | `ELA_30_35_glowny` | `media/referencje/postacie/ELA_30_35_3_4_lewo.jpg` | 2 |
| `ELA_30_35_3_4_prawo` | 3/4 w prawo | `ELA_30_35_glowny` | `media/referencje/postacie/ELA_30_35_3_4_prawo.jpg` | 2 |
| `ELA_30_35_sylwetka` | pelna sylwetka z przodu | `ELA_30_35_glowny` | `media/referencje/postacie/ELA_30_35_sylwetka.jpg` | 2 |

Opis EN obrazu `ELA_30_35_glowny`:

```
Art style: modern Japanese anime and manga style, clean line art, soft cel shading, plain light-grey studio background, soft even daylight; natural semi-realistic proportions and muted natural colors. View: front-facing bust-up portrait (head, shoulders and upper torso), the character facing the camera and looking straight at the viewer, calm neutral expression with the mouth closed. Character: a woman of about 33. Face: a sharp, angular face with dark eyes, defined cheekbones and a thin straight mouth. Hair: a short black bob with a straight cut. She has: ordinary work clothes: a plain knitted sweater and dark trousers. She does NOT have: no laptop, no company logo, no lanyard text, no jewelry, no readable text. Single character only. No text, no logo, no watermark, no captions, no other people, no animals, no props in the hands, no bag.
```

### 6.17 Dyzurna (Scena 6) (CH-13, zestaw A03: brak zestawu ZR (A03 sek. 8.24))

**Rdzen twarzy (jeden blok, wspolny dla wszystkich wariantow):**

```
a pleasant, attentive face with a small nose, dark eyes and soft eyebrows
```

- Zrodlo rdzenia: BRAK DANYCH (SC i beaty nie opisuja rysow; A03 CH-13).
- PROPOZYCJA / BRAK DANYCH w rdzeniu: rysy: PROPOZYCJA.

#### 6.17.1 Wariant ok. 30 l. (kotwica osoby)

- Wiek: a woman of about 30.
- Wlosy: dark-brown hair in a high ponytail.
- Opis (PL): ok. 30 l.; ciemnobrazowe wlosy w wysoki kucyk; jasna bluzka, ciemne spodnie. NIE ma: sluchawki telefonu, logo, bizuterii.
- Ma (EN): ordinary work clothes: a plain light blouse and dark trousers.
- NIE ma (EN): no telephone handset, no company logo, no jewelry, no readable text.
- Zrodlo: SC: 'zadzwoniła dyżurna z drugiego końca sali' (Scena 6); kobieta ok. 30 lat: A03 CH-13 (`BS6`).
- PROPOZYCJA / BRAK DANYCH: wlosy, ubior, rysy: BRAK DANYCH (w kadrze daleko lub tylko glos: A03 CH-13).

| id | rola | reference_ids | out_path | etap |
|---|---|---|---|---|
| `DYZURNA_30_glowny` | glowny (twarz z przodu) | (brak) | `media/referencje/postacie/DYZURNA_30_glowny.jpg` | 1 |
| `DYZURNA_30_3_4_lewo` | 3/4 w lewo | `DYZURNA_30_glowny` | `media/referencje/postacie/DYZURNA_30_3_4_lewo.jpg` | 2 |
| `DYZURNA_30_3_4_prawo` | 3/4 w prawo | `DYZURNA_30_glowny` | `media/referencje/postacie/DYZURNA_30_3_4_prawo.jpg` | 2 |
| `DYZURNA_30_sylwetka` | pelna sylwetka z przodu | `DYZURNA_30_glowny` | `media/referencje/postacie/DYZURNA_30_sylwetka.jpg` | 2 |

Opis EN obrazu `DYZURNA_30_glowny`:

```
Art style: modern Japanese anime and manga style, clean line art, soft cel shading, plain light-grey studio background, soft even daylight; natural semi-realistic proportions and muted natural colors. View: front-facing bust-up portrait (head, shoulders and upper torso), the character facing the camera and looking straight at the viewer, calm neutral expression with the mouth closed. Character: a woman of about 30. Face: a pleasant, attentive face with a small nose, dark eyes and soft eyebrows. Hair: dark-brown hair in a high ponytail. She has: ordinary work clothes: a plain light blouse and dark trousers. She does NOT have: no telephone handset, no company logo, no jewelry, no readable text. Single character only. No text, no logo, no watermark, no captions, no other people, no animals, no props in the hands, no bag.
```

### 6.18 Lekarz z Berlina (Scena 7, ekran wideokonferencji) (CH-15, zestaw A03: brak zestawu ZR (A03 sek. 8.24))

**Rdzen twarzy (jeden blok, wspolny dla wszystkich wariantow):**

```
a tired, thoughtful face with deep-set grey eyes, a long straight nose and thin lips
```

- Zrodlo rdzenia: twarz zmeczona (A03 CH-15, `BS7`).
- PROPOZYCJA / BRAK DANYCH w rdzeniu: oczy, nos, usta: BRAK DANYCH.

#### 6.18.1 Wariant ok. 45 l. (kotwica osoby)

- Wiek: a man of about 45.
- Wlosy: short brown hair with grey at the temples.
- Opis (PL): ok. 45 l.; zmeczona twarz, okulary w cienkich oprawkach; krotkie brazowe wlosy z siwizna na skroniach; ciemna koszula. NIE ma: bialego kitla, sluchawek.
- Ma (EN): thin-framed glasses and a dark shirt.
- NIE ma (EN): no white coat, no headset, no microphone, no jewelry, no readable text.
- Zrodlo: SC: 'LEKARZ Z BERLINA' (Scena 7, 'Twarze lekarzy z Europy na ekranie'); ok. 45 lat, okulary, ciemna koszula: A03 CH-15 (`BS7`).
- PROPOZYCJA / BRAK DANYCH: wlosy, rysy: BRAK DANYCH (postac tylko na ekranie).

| id | rola | reference_ids | out_path | etap |
|---|---|---|---|---|
| `LEKARZ_BERLIN_45_glowny` | glowny (twarz z przodu) | (brak) | `media/referencje/postacie/LEKARZ_BERLIN_45_glowny.jpg` | 1 |
| `LEKARZ_BERLIN_45_3_4_lewo` | 3/4 w lewo | `LEKARZ_BERLIN_45_glowny` | `media/referencje/postacie/LEKARZ_BERLIN_45_3_4_lewo.jpg` | 2 |
| `LEKARZ_BERLIN_45_3_4_prawo` | 3/4 w prawo | `LEKARZ_BERLIN_45_glowny` | `media/referencje/postacie/LEKARZ_BERLIN_45_3_4_prawo.jpg` | 2 |
| `LEKARZ_BERLIN_45_sylwetka` | pelna sylwetka z przodu | `LEKARZ_BERLIN_45_glowny` | `media/referencje/postacie/LEKARZ_BERLIN_45_sylwetka.jpg` | 2 |

Opis EN obrazu `LEKARZ_BERLIN_45_glowny`:

```
Art style: modern Japanese anime and manga style, clean line art, soft cel shading, plain light-grey studio background, soft even daylight; natural semi-realistic proportions and muted natural colors. View: front-facing bust-up portrait (head, shoulders and upper torso), the character facing the camera and looking straight at the viewer, calm neutral expression with the mouth closed. Character: a man of about 45. Face: a tired, thoughtful face with deep-set grey eyes, a long straight nose and thin lips. Hair: short brown hair with grey at the temples. He has: thin-framed glasses and a dark shirt. He does NOT have: no white coat, no headset, no microphone, no jewelry, no readable text. Single character only. No text, no logo, no watermark, no captions, no other people, no animals, no props in the hands, no bag.
```

### 6.19 Kobieta przy konsoli ESA (Scena 14) (CH-21, zestaw A03: brak zestawu ZR (A03 sek. 8.24))

**Rdzen twarzy (jeden blok, wspolny dla wszystkich wariantow):**

```
an alert, focused face with dark eyes, defined eyebrows and a slender nose
```

- Zrodlo rdzenia: BRAK DANYCH (SC: 'Kobieta przy konsoli'; A03 CH-21).
- PROPOZYCJA / BRAK DANYCH w rdzeniu: rysy: PROPOZYCJA.

#### 6.19.1 Wariant ok. 40 l. (kotwica osoby)

- Wiek: a woman of about 40.
- Wlosy: dark hair pulled back into a low ponytail.
- Opis (PL): ok. 40 l.; ciemne wlosy w niski kucyk; ciemny sweter i spodnie. NIE ma: sluchawek, logo, bizuterii.
- Ma (EN): ordinary control-room clothes: a plain dark sweater and trousers.
- NIE ma (EN): no headset, no logo or badge text, no jewelry, no readable text.
- Zrodlo: SC: 'Centrum dowodzenia ESA, Darmstadt. Kobieta przy konsoli.' (Scena 14); ok. 40 lat: A03 CH-21 (`BZD`).
- PROPOZYCJA / BRAK DANYCH: wlosy, ubior, rysy: BRAK DANYCH.

| id | rola | reference_ids | out_path | etap |
|---|---|---|---|---|
| `KONSOLA_ESA_40_glowny` | glowny (twarz z przodu) | (brak) | `media/referencje/postacie/KONSOLA_ESA_40_glowny.jpg` | 1 |
| `KONSOLA_ESA_40_3_4_lewo` | 3/4 w lewo | `KONSOLA_ESA_40_glowny` | `media/referencje/postacie/KONSOLA_ESA_40_3_4_lewo.jpg` | 2 |
| `KONSOLA_ESA_40_3_4_prawo` | 3/4 w prawo | `KONSOLA_ESA_40_glowny` | `media/referencje/postacie/KONSOLA_ESA_40_3_4_prawo.jpg` | 2 |
| `KONSOLA_ESA_40_sylwetka` | pelna sylwetka z przodu | `KONSOLA_ESA_40_glowny` | `media/referencje/postacie/KONSOLA_ESA_40_sylwetka.jpg` | 2 |

Opis EN obrazu `KONSOLA_ESA_40_glowny`:

```
Art style: modern Japanese anime and manga style, clean line art, soft cel shading, plain light-grey studio background, soft even daylight; natural semi-realistic proportions and muted natural colors. View: front-facing bust-up portrait (head, shoulders and upper torso), the character facing the camera and looking straight at the viewer, calm neutral expression with the mouth closed. Character: a woman of about 40. Face: an alert, focused face with dark eyes, defined eyebrows and a slender nose. Hair: dark hair pulled back into a low ponytail. She has: ordinary control-room clothes: a plain dark sweater and trousers. She does NOT have: no headset, no logo or badge text, no jewelry, no readable text. Single character only. No text, no logo, no watermark, no captions, no other people, no animals, no props in the hands, no bag.
```

### 6.20 Studentka (Blok P1) (CH-22, zestaw A03: brak zestawu ZR (A03 sek. 8.24))

**Rdzen twarzy (jeden blok, wspolny dla wszystkich wariantow):**

```
a young, friendly, helpful face with bright eyes and a softly rounded chin
```

- Zrodlo rdzenia: BRAK DANYCH ('przelotna postac'; A03 CH-22).
- PROPOZYCJA / BRAK DANYCH w rdzeniu: rysy: PROPOZYCJA.

#### 6.20.1 Wariant ok. 20 l. (P1) (kotwica osoby)

- Wiek: a young woman of about 20.
- Wlosy: brown hair in a loose ponytail.
- Opis (PL): ok. 20 l.; brazowe wlosy w luzny kucyk; zwykly sweter i dzinsy. NIE ma: logo, plecaka, mapy, bizuterii.
- Ma (EN): plain student clothes: a simple sweater and jeans.
- NIE ma (EN): no logo or text on the clothes, no backpack, no campus map, no jewelry.
- Zrodlo: SC: 'STUDENTKA (wskazuje)' (Blok P1; jedna kwestia).
- PROPOZYCJA / BRAK DANYCH: wiek (BRAK DANYCH, ok. 20 to PROPOZYCJA), wlosy, ubior, rysy.

| id | rola | reference_ids | out_path | etap |
|---|---|---|---|---|
| `STUDENTKA_P1_20_glowny` | glowny (twarz z przodu) | (brak) | `media/referencje/postacie/STUDENTKA_P1_20_glowny.jpg` | 1 |
| `STUDENTKA_P1_20_3_4_lewo` | 3/4 w lewo | `STUDENTKA_P1_20_glowny` | `media/referencje/postacie/STUDENTKA_P1_20_3_4_lewo.jpg` | 2 |
| `STUDENTKA_P1_20_3_4_prawo` | 3/4 w prawo | `STUDENTKA_P1_20_glowny` | `media/referencje/postacie/STUDENTKA_P1_20_3_4_prawo.jpg` | 2 |
| `STUDENTKA_P1_20_sylwetka` | pelna sylwetka z przodu | `STUDENTKA_P1_20_glowny` | `media/referencje/postacie/STUDENTKA_P1_20_sylwetka.jpg` | 2 |

Opis EN obrazu `STUDENTKA_P1_20_glowny`:

```
Art style: modern Japanese anime and manga style, clean line art, soft cel shading, plain light-grey studio background, soft even daylight; natural semi-realistic proportions and muted natural colors. View: front-facing bust-up portrait (head, shoulders and upper torso), the character facing the camera and looking straight at the viewer, calm neutral expression with the mouth closed. Character: a young woman of about 20. Face: a young, friendly, helpful face with bright eyes and a softly rounded chin. Hair: brown hair in a loose ponytail. She has: plain student clothes: a simple sweater and jeans. She does NOT have: no logo or text on the clothes, no backpack, no campus map, no jewelry. Single character only. No text, no logo, no watermark, no captions, no other people, no animals, no props in the hands, no bag.
```

### 6.21 Doktorantka (Blok P3) (CH-23, zestaw A03: brak zestawu ZR (A03 sek. 8.24))

**Rdzen twarzy (jeden blok, wspolny dla wszystkich wariantow):**

```
a bright face with a narrow chin, light eyes and a ready smile line, in a neutral expression
```

- Zrodlo rdzenia: BRAK DANYCH w rysach (A03 CH-23).
- PROPOZYCJA / BRAK DANYCH w rdzeniu: rysy: PROPOZYCJA; czy to 'Kaska' z SC: BRAK DANYCH.

#### 6.21.1 Wariant ok. 27 l. (P3) (kotwica osoby)

- Wiek: a woman of about 27.
- Wlosy: light-blond hair, shoulder-length.
- Opis (PL): ok. 27 l.; jasne wlosy do ramion; prosta bluzka, spodnie. NIE ma: kitla, teczki, bizuterii.
- Ma (EN): a simple blouse and plain trousers.
- NIE ma (EN): no lab coat, no folder, no jewelry, no readable text.
- Zrodlo: SC: 'DOKTORANTKA, może 27 lat' (Blok P3, widoczna przez szparę w drzwiach); jasne wlosy, bluzka: A03 CH-23 (`BP3`).
- PROPOZYCJA / BRAK DANYCH: dlugosc wlosow, spodnie, rysy: BRAK DANYCH.

| id | rola | reference_ids | out_path | etap |
|---|---|---|---|---|
| `DOKTORANTKA_P3_27_glowny` | glowny (twarz z przodu) | (brak) | `media/referencje/postacie/DOKTORANTKA_P3_27_glowny.jpg` | 1 |
| `DOKTORANTKA_P3_27_3_4_lewo` | 3/4 w lewo | `DOKTORANTKA_P3_27_glowny` | `media/referencje/postacie/DOKTORANTKA_P3_27_3_4_lewo.jpg` | 2 |
| `DOKTORANTKA_P3_27_3_4_prawo` | 3/4 w prawo | `DOKTORANTKA_P3_27_glowny` | `media/referencje/postacie/DOKTORANTKA_P3_27_3_4_prawo.jpg` | 2 |
| `DOKTORANTKA_P3_27_sylwetka` | pelna sylwetka z przodu | `DOKTORANTKA_P3_27_glowny` | `media/referencje/postacie/DOKTORANTKA_P3_27_sylwetka.jpg` | 2 |

Opis EN obrazu `DOKTORANTKA_P3_27_glowny`:

```
Art style: modern Japanese anime and manga style, clean line art, soft cel shading, plain light-grey studio background, soft even daylight; natural semi-realistic proportions and muted natural colors. View: front-facing bust-up portrait (head, shoulders and upper torso), the character facing the camera and looking straight at the viewer, calm neutral expression with the mouth closed. Character: a woman of about 27. Face: a bright face with a narrow chin, light eyes and a ready smile line, in a neutral expression. Hair: light-blond hair, shoulder-length. She has: a simple blouse and plain trousers. She does NOT have: no lab coat, no folder, no jewelry, no readable text. Single character only. No text, no logo, no watermark, no captions, no other people, no animals, no props in the hands, no bag.
```

### 6.22 Pacjent (Scena 4) (CH-24, zestaw A03: brak zestawu ZR (A03 sek. 8.24))

**Rdzen twarzy (jeden blok, wspolny dla wszystkich wariantow):**

```
a tired face with a slightly flushed complexion, heavy eyelids, a broad nose and a stubbled jaw
```

- Zrodlo rdzenia: SC: 'Gorączka.' (Scena 4); ok. 45 lat: A03 CH-24.
- PROPOZYCJA / BRAK DANYCH w rdzeniu: rysy: PROPOZYCJA.

#### 6.22.1 Wariant ok. 45 l. (kotwica osoby)

- Wiek: a man of about 45.
- Wlosy: short greying brown hair.
- Opis (PL): ok. 45 l.; lekko zarumieniona twarz; krotkie siwiejace wlosy; koszula szpitalna. NIE ma: wysypki (efekt sceny), wenflonu, bizuterii.
- Ma (EN): a plain hospital gown.
- NIE ma (EN): no skin rash and no marks on the neck or skin (a scene effect, to be added only in the scene), no IV line, no wristband text, no jewelry.
- Zrodlo: SC: 'Gorączka. Dziwna symetryczna wysypka wzdłuż szyi.' (Scena 4); ok. 45 lat: A03 CH-24.
- PROPOZYCJA / BRAK DANYCH: wysypka celowo POMINIETA w referencji (efekt sceny; tresc wrazliwa dla filtrow, Q-10); wlosy, ubior, rysy: BRAK DANYCH.

| id | rola | reference_ids | out_path | etap |
|---|---|---|---|---|
| `PACJENT_45_glowny` | glowny (twarz z przodu) | (brak) | `media/referencje/postacie/PACJENT_45_glowny.jpg` | 1 |
| `PACJENT_45_3_4_lewo` | 3/4 w lewo | `PACJENT_45_glowny` | `media/referencje/postacie/PACJENT_45_3_4_lewo.jpg` | 2 |
| `PACJENT_45_3_4_prawo` | 3/4 w prawo | `PACJENT_45_glowny` | `media/referencje/postacie/PACJENT_45_3_4_prawo.jpg` | 2 |
| `PACJENT_45_sylwetka` | pelna sylwetka z przodu | `PACJENT_45_glowny` | `media/referencje/postacie/PACJENT_45_sylwetka.jpg` | 2 |

Opis EN obrazu `PACJENT_45_glowny`:

```
Art style: modern Japanese anime and manga style, clean line art, soft cel shading, plain light-grey studio background, soft even daylight; natural semi-realistic proportions and muted natural colors. View: front-facing bust-up portrait (head, shoulders and upper torso), the character facing the camera and looking straight at the viewer, calm neutral expression with the mouth closed. Character: a man of about 45. Face: a tired face with a slightly flushed complexion, heavy eyelids, a broad nose and a stubbled jaw. Hair: short greying brown hair. He has: a plain hospital gown. He does NOT have: no skin rash and no marks on the neck or skin (a scene effect, to be added only in the scene), no IV line, no wristband text, no jewelry. Single character only. No text, no logo, no watermark, no captions, no other people, no animals, no props in the hands, no bag.
```

### 6.23 Rezydentka (Scena 7, za szyba) (CH-25, zestaw A03: brak zestawu ZR (A03 sek. 8.24))

**Rdzen twarzy (jeden blok, wspolny dla wszystkich wariantow):**

```
a young, attentive face with dark eyes, soft eyebrows and a small nose
```

- Zrodlo rdzenia: BRAK DANYCH (SC: 'Rozmawia z rezydentką'; A03 CH-25).
- PROPOZYCJA / BRAK DANYCH w rdzeniu: rysy: PROPOZYCJA.

#### 6.23.1 Wariant ok. 28 l. (wiek BRAK DANYCH) (kotwica osoby)

- Wiek: a young woman of about 28.
- Wlosy: dark hair in a neat bun.
- Opis (PL): ok. 28 l. (wiek BRAK DANYCH); ciemne wlosy w kok; jasnoturkusowy komplet szpitalny. NIE ma: zielonego fartucha chirurga, bialego kitla, bizuterii.
- Ma (EN): light teal hospital scrubs.
- NIE ma (EN): no green surgical scrubs, no white coat, no jewelry, no readable text.
- Zrodlo: SC: 'Żywy. Rozmawia z rezydentką, gestykuluje, tłumaczy.' (Scena 7).
- PROPOZYCJA / BRAK DANYCH: wiek, wlosy, ubior, rysy: BRAK DANYCH (A03 CH-25: 'ubior szpitalny zgodny z oddzialem').

| id | rola | reference_ids | out_path | etap |
|---|---|---|---|---|
| `REZYDENTKA_28_glowny` | glowny (twarz z przodu) | (brak) | `media/referencje/postacie/REZYDENTKA_28_glowny.jpg` | 1 |
| `REZYDENTKA_28_3_4_lewo` | 3/4 w lewo | `REZYDENTKA_28_glowny` | `media/referencje/postacie/REZYDENTKA_28_3_4_lewo.jpg` | 2 |
| `REZYDENTKA_28_3_4_prawo` | 3/4 w prawo | `REZYDENTKA_28_glowny` | `media/referencje/postacie/REZYDENTKA_28_3_4_prawo.jpg` | 2 |
| `REZYDENTKA_28_sylwetka` | pelna sylwetka z przodu | `REZYDENTKA_28_glowny` | `media/referencje/postacie/REZYDENTKA_28_sylwetka.jpg` | 2 |

Opis EN obrazu `REZYDENTKA_28_glowny`:

```
Art style: modern Japanese anime and manga style, clean line art, soft cel shading, plain light-grey studio background, soft even daylight; natural semi-realistic proportions and muted natural colors. View: front-facing bust-up portrait (head, shoulders and upper torso), the character facing the camera and looking straight at the viewer, calm neutral expression with the mouth closed. Character: a young woman of about 28. Face: a young, attentive face with dark eyes, soft eyebrows and a small nose. Hair: dark hair in a neat bun. She has: light teal hospital scrubs. She does NOT have: no green surgical scrubs, no white coat, no jewelry, no readable text. Single character only. No text, no logo, no watermark, no captions, no other people, no animals, no props in the hands, no bag.
```

Razem w katalogu: 23 osob, 31 wariantow, 124 zadan.

## 7. Rozszerzenia po akceptacji (poza lista zadan)

Nie sa czescia 124 zadan i wymagaja decyzji wlasciciela albo osobnego tematu; podane, zeby bylo wiadomo, co jest swiadomie odlozone:

- Kostiumy scenowe tej samej osoby (np. Karolina w Scenach 9, 10, 14: RD-K27; Marta i Vera w kolejnych scenach: RD-K20; kombinezon ochronny Very w Scenie 3; koszula szpitalna Pawla w Scenie 12; sweter domowy Very w Scenie 8). Dochodza jako dodatkowe warianty ubioru z tym samym rdzeniem twarzy i lancuchem od kotwicy.
- Rekwizyty (plecak i zolta teczka Karoliny: RD-P24, Q-13; kubek z kawa Dabrowskiego; kartka premiera) jako osobne obrazy rekwizytow, nie czesc portretow.
- Dabrowski "dzis" (70 l.), Wolska (Anna, 51 l.), Piotr: sekcja 4.2.
- Zestawy referencji realistycznych (ECHO-059): A03 sekcja 8, bez zmian.

## 8. Sprzecznosci zrodel i otwarte decyzje

### 8.1 Zasada

Kazda pozycja ponizej ma dwa cytaty i NIE jest rozstrzygana tutaj. W kolumnie "Uzyte w specyfikacji" jest robocza wartosc (PROPOZYCJA) albo wartosc z decyzji ECHO, jesli decyzja istnieje. Numery RZ-nn i Q-nn odsylaja do A03.

### 8.2 Rozbieznosci wplywajace na opisy

| Id | Cytat A | Cytat B | Uzyte w specyfikacji |
|---|---|---|---|
| RZ-01 (Karolina, wlosy) | A02: "Jasne włosy, niski kucyk lub luźno." | UAF: "Dark brown shoulder-length"; SC milczy o wlosach Karoliny | ECHO-060: ciemne wlosy do ramion i zielona kurtka (rozbieznosc zamknieta decyzja wlasciciela; A03 do poprawy innym tematem) |
| RZ-02 (nadruk swetra Michala) | SC: "jasnożółty, z nadrukiem dinozaura w okularach" | UAF: "EXACTLY ONE green cartoon dinosaur" (bez okularow) | okulary wg SC; kolor dinozaura zielony z UAF i probki = PROPOZYCJA (RD-K17 otwarte, Q-02) |
| RZ-04 (kostium Marty w PSE) | A02: "ciemne spodnie, bluza firmowa PSE, plecak" | BS2: "Profesjonalny strój: ciemna marynarka, koszula." | wariant A (bluza bez napisu, ciemne spodnie) jako robocza PROPOZYCJA; bez plecaka, bez okularow na glowie (RD-K20, Q-04 otwarte) |
| RZ-06 (wiek Very w P2 i P3) | A08 (tabela): P2 "28 lat", P3 "46 lat" | SC: "(VERA MA OKOŁO 35 LAT)", "(VERA MA OKOŁO 49 LAT)" | wiek wg SC i ECHO-051: 35 i 49 |
| RZ-08 (wiek Dabrowskiego) | SC: "MAREK DĄBROWSKI -- 30 lat"; napisy "OK. 11 LAT PO PRZYJEŹDZIE", "OK. 25 LAT PO PRZYJEŹDZIE" | A08: "P2 (34 lata)", "P3 (48 lat)" | wiek wyliczony z SC: 30, ok. 41, ok. 55 (arytmetyka, nie nowy fakt) |
| RZ-09 (ubior Dabrowskiego w P3) | BP3: "siwy, w swetrze akademickim" | A08: "profesor — garnitur, zmęczony, zamknięty." | sweter akademicki jako robocza PROPOZYCJA; garnitur = rozszerzenie po decyzji (Q-07) |
| RZ-10 (wyglad Very w epokach) | A02: "Wysoka, siwa, krótko ostrzyżona."; SC: "Vera -- 24 lata, jasna, nieśmiała pewność siebie"; A08 (cytat w A03 RZ-10): "Ciemniejsze włosy, może pierwsze siwe." (P3) i "Krótkie włosy, pierwsze siwe." (P4); A03 sek. 4.5, wlosy P3: "ciemniejsze z pierwsza siwizna albo upiete (sprzecznosc)" | BS8: "jasna, krótsze siwe-blond włosy"; BP1: "Jasne włosy (luźno lub w kucyku)"; A08 (P1): "Jasne włosy, długie lub do ramion."; BP3: "Ciemny żakiet, włosy upięte." (A03 RZ-10, wersja B; P3 bez koloru wlosow) | SPOR NIEROZSTRZYGNIETY (Q-05 otwarte). Dla P3 dwa cytaty stoja przeciw sobie: A08 "Ciemniejsze włosy, może pierwsze siwe." vs linia jasnych wlosow BS8/BP1 (jasna Vera w innych epokach), przy czym BP3 mowi tylko "włosy upięte". W promptach P3 jest robocza PROPOZYCJA "jasne z pierwsza siwizna, upiete" (ciaglosc z P1, bez rozstrzygania); wariant z ciemniejszymi wlosami z pierwsza siwizna (wg A08) pozostaje do wyboru wlasciciela. Dla pozostalych epok: jasne wlosy z narastajaca siwizna, "dzis": siwe ze sladem blondu; wszystko PROPOZYCJA |
| RZ-11 / ECHO-020 (podobienstwo Very i Agi) | SC: "Widz nie wie jeszcze, że Aga jest córką Very."; A02: "Nie podkreślamy podobieństwa fizycznego." | ECHO-020: widz wie od E01, ze Vera jest matka Agi; Aga jeszcze nie | celowego podobienstwa NIE wprowadzono; osobne rdzenie twarzy (Q-06 otwarte); decyzja: tryb realizacji w obrazie |
| RZ-15 / RZ-16 (plecak i kostium Karoliny) | A02: "Żółta teczka w plecaku" | UAF: "a GREEN jacket over a cream/light top." (bez plecaka); BS9: "jasne włosy, bluza" | zielona kurtka na kremowej gornej czesci (ECHO-060, UAF), bez plecaka; kostiumy scen 9, 10, 14: RD-K27 / Q-13 otwarte |
| RZ-18 (ubior prezenterki) | BW10: "marynarka w kolorze navy" | SC: "Prezenterka -- ta sama bluzka drugi dzień z rzędu." | prosta bluzka w ciemnym, neutralnym kolorze, bez marynarki navy; szczegol kostiumu: BRAK DANYCH |
| RZ-19 (rzecznik czy rzeczniczka WHO) | SC: "RZECZNIK WHO (po angielsku -- napisy polskie)" | SC: "Ta sama kobieta, co wcześniej" | kobieta (didaskalia); etykieta rodzaju meskiego bez zmian (G2) |
| RZ-14 / ECHO-052 (Wolska) | BW1: "Wicepremier Wolska (kobieta, ok. 48 lat)" | PLAN: "Wolska** — Katarzyna ~58, wicepremier" | ECHO-052: Anna, 51 lat (E02); w E01 bez zadan (sekcja 4.2) |
| RZ-17 (zdjecie Piotra) | SC (nota): "Cliffhanger: Marta z żółtą teczką i zdjęciem Piotra." | A08: "Widzimy Piotra po raz pierwszy dopiero w E03." | Piotr bez zadan (RF-Z7; Q-14 i RD-K08 otwarte) |

### 8.3 Otwarte decyzje wlasciciela, ktore wplywaja na referencje

| Decyzja | Wplyw na te specyfikacje | Stan w dokumencie |
|---|---|---|
| RD-K08 (Piotr) | czy i jak pokazac twarz Piotra | brak zadan; BRAK DANYCH |
| RD-K11 (Dabrowski: maz czy partner) | czy istnieje wariant "dzis" i jaki | brak zadan dla wariantu 70 l.; sekcja 4.2 |
| Forma ujecia Dabrowski-Vera (ECHO-053; W-053-3, ECHO-076: nekrolog / lista zmarlych / osoba = DO_DECYZJI) | czy ujecie pokaze twarz Dabrowskiego dzis (wariant 70 l.) | brak zadan dla wariantu 70 l.; forma NIE rozstrzygnieta w tej specyfikacji; sekcja 4.2 |
| RD-K17 (dinozaur) | kolor i wyglad nadruku Michala | PROPOZYCJA: zielony dinozaur w okularach, jeden |
| RD-K20 (Marta, Vera: kostiumy) | ubior Marty i Very w scenach | PROPOZYCJA: jeden roboczy ubior na wariant |
| RD-K27 (Karolina: kostium wg scen) | czy kurtka i bluza zmieniaja sie w Scenach 9, 10, 14 | jeden wariant: ECHO-060; reszta po decyzji |
| RD-P24 (plecak) | czy plecak jest czescia wizerunku | plecak POMINIETY (rekwizyt sceny) |
| Q-09 (rysy twarzy) | zrodla milcza o rysach wiekszosci postaci | rysy PROPOZYCJA; do akceptacji przy etapie 1 |
| Q-10 (filtry tresci wobec dzieci) | wariant Agi ok. 4-5 l. | zadania ZABLOKOWANE, nie generowac przed zgoda |
| Q-11 (obraczki) | czy Aga i Pawel maja obraczki | BRAK DANYCH; obraczek nie dodano |

### 8.4 Zadania zablokowane

Wszystkie 4 zadania wariantu "ok. 4-5 l. (P2, mala)" (id zaczyna sie od `AGA_P2_mala_`) maja w JSON niepuste pole `blokada`: skrypt generujacy ma je pominac, dopoki wlasciciel nie zdejmie blokady. Tresc blokady: Q-10 (A03): zachowanie filtrow tresci wobec wizerunkow dzieci niepotwierdzone (ECHO-023 / ECHO-063: temat RESEARCH-004 jeszcze nie wykonany); nie generowac przed zgoda wlasciciela.

## 9. BRAK DANYCH i PROPOZYCJE do akceptacji

Poniewaz zrodla milcza o rysach twarzy wiekszosci postaci (Q-09), caly rdzen twarzy jest PROPOZYCJA, z wyjatkiem cech wprost zrodlowych (podanych w "Zrodlo rdzenia"). Wlasciciel akceptuje obrazy `glowny` etapu 1; poprawka rdzenia dotyczy wtedy tylko jednego bloku tekstu na osobe i powtarza etapy 2 i 3 tej osoby.

| Osoba | Wariant | Pozycja BRAK DANYCH / PROPOZYCJA |
|---|---|---|
| Karolina Kowalska | rdzen | ksztalt twarzy, kolor oczu, brwi, nos, rumieniec: z probki stylu zaakceptowanej przez wlasciciela (ECHO-075, `karolina_anime_01.jpg`); SC milczy o rysach (A03 sek. 4.1: BRAK DANYCH, Q-09) |
| Karolina Kowalska | 19 l. | odcien ciemnobrazowy i fala pochodza z materialow rzedu 4 (`UAF`, `F1`), nie z decyzji ECHO-060; grzywka z boku (z probki ECHO-075); krój kurtki; brak torby (RD-K/Q-13 plecak otwarte); kostium scen 9, 10, 14 (RD-K27 otwarte) poza ta lista |
| Michal Zawadzki | rdzen | ksztalt twarzy, kolor oczu i brwi: z probki stylu zaakceptowanej przez wlasciciela (ECHO-075, `michal_anime_01.jpg`); rysy szczegolowe: BRAK DANYCH (A03 sek. 4.2, Q-09) |
| Michal Zawadzki | 22 l. | kolor dinozaura: zielony z `UAF`/probki, SC milczy (RD-K17 otwarte); spodnie ciemnobrazowe z probki ECHO-075 (A03: BRAK DANYCH); uklad wlosow zaczesanych do tylu z probki |
| Dr Marta Kowalska | rdzen | kolor oczu, brwi, nos, usta, odcien skory: BRAK DANYCH (A03 sek. 4.3, Q-09) |
| Dr Marta Kowalska | 38 l. | ubior: ROZBIEZNOSC RZ-04 (patrz sekcja 8.2): wybrano wariant A jako robocza PROPOZYCJE do akceptacji, bez rozstrzygania (RD-K20/Q-04 otwarte); okulary do czytania na glowie pominiete (opcjonalne w `A02`, nie ma ich w beatach); rysy twarzy |
| Tomek Wisniewski | rdzen | ksztalt szczeki, kolor oczu, brwi: BRAK DANYCH (A03 sek. 4.4, Q-09) |
| Tomek Wisniewski | 35 l. | dlugosc wlosow, kolor koszuli i spodni (BRAK DANYCH: A03 sek. 4.4); rysy twarzy |
| Prof. Vera Strand | rdzen | kolor oczu, kosci policzkowe, nos, usta, odcien skory: BRAK DANYCH (A03 sek. 4.5, Q-09); kotwica = wariant dzis (kolejnosc RF-Z6 w A03) |
| Prof. Vera Strand | 64 l. (dzis) | odcien wlosow: ROZBIEZNOSC RZ-10 (sekcja 8.2): robocza PROPOZYCJA 'siwe z sladem blondu' bez rozstrzygania (Q-05 otwarte); ubior 'dzis' jest BRAK DANYCH w SC (kombinezon P3 w Scenie 3, sweter domowy w Scenie 8: rozszerzenia po akceptacji) |
| Prof. Vera Strand | 24 l. (P1) | slowo 'jasna' w SC jest niejednoznaczne (wlosy, cera czy sposob bycia); kolor i dlugosc wlosow z rzedu 4; konkretny stroj; plecak i mapa kampusu to rekwizyty sceny (SC), nie czesc referencji (Q-05 otwarte) |
| Prof. Vera Strand | ok. 35 l. (P2) | kolor i dlugosc wlosow (ciaglosc z P1 - PROPOZYCJA; RZ-10, Q-05 otwarte); konkretny kroj ubrania |
| Prof. Vera Strand | ok. 49 l. (P3) | kolor wlosow: ROZBIEZNOSC RZ-10 (sekcja 8.2), zrodla P3 sprzeczne, nie rozstrzygniete: A08 (cytat w A03 RZ-10): 'Ciemniejsze włosy, może pierwsze siwe.' oraz A03 sek. 4.5: 'ciemniejsze z pierwsza siwizna albo upiete (sprzecznosc)' vs jasna linia wlosow BS8: 'jasna, krótsze siwe-blond włosy' i BP1: 'Jasne włosy (luźno lub w kucyku)' (BP3 mowi tylko: 'Ciemny żakiet, włosy upięte.', bez koloru); w prompcie robocza PROPOZYCJA 'jasne z pierwsza siwizna, upiete' (ciaglosc z P1), wariant z ciemniejszymi wlosami do wyboru wlasciciela (Q-05 otwarte); bluzka pod zakietem i spodnie (BRAK DANYCH) |
| Prof. Vera Strand | ok. 52 l. (P4) | odcien wlosow (jasne z siwizna: PROPOZYCJA, RZ-10, Q-05); spodnie (BRAK DANYCH) |
| Prof. Marek Dabrowski | rdzen | ksztalt twarzy, kolor oczu, brwi, usta: BRAK DANYCH (A03 sek. 4.6, Q-09); wariant 'dzis' (70 l.): brak opisu sceny z twarza Dabrowskiego dzis (RD-K11 otwarta; forma ujecia Dabrowski-Vera = DO_DECYZJI, ECHO-053/-061/-076, W-053-3), wiec bez zadan; patrz sekcja 4.2; kotwica = P1 (chronologicznie pierwszy) |
| Prof. Marek Dabrowski | 30 l. (P1) | kolor wlosow: BRAK DANYCH (SC milczy); brak okularow (A03: PROPOZYCJA); kubek z kawa to rekwizyt sceny, nie czesc referencji |
| Prof. Marek Dabrowski | ok. 41 l. (P2) | kolor wlosow i brak zarostu: BRAK DANYCH (PROPOZYCJA); spodnie |
| Prof. Marek Dabrowski | ok. 55 l. (P3) | ubior: ROZBIEZNOSC RZ-09 (sekcja 8.2): wybrano sweter akademicki jako robocza PROPOZYCJE bez rozstrzygania (Q-07 otwarte); garnitur jako rozszerzenie po decyzji |
| Dr Aga Bryk z d. Strand | rdzen | ksztalt twarzy, kolor oczu, brwi, nos, usta, skora: BRAK DANYCH (A03 sek. 4.7, Q-09); celowego podobienstwa do Very NIE wprowadzono (ROZBIEZNOSC RZ-11, Q-06 otwarte, sekcja 8.2); kotwica = wariant dzis (34 l.), zeby kotwica nie zalezala od zgody w sprawie dziecka (Q-10) |
| Dr Aga Bryk z d. Strand | 34 l. (dzis) | dlugosc 'krotkie' = do podbrodka (PROPOZYCJA); obraczka: BRAK DANYCH (Q-11 otwarte), nie dodana; podobienstwo do Very (Q-06) |
| Dr Aga Bryk z d. Strand | 19 l. (P3) | ubior (BRAK DANYCH kolor); plecak sceny nie jest czescia referencji |
| Dr Aga Bryk z d. Strand | ok. 4-5 l. (P2, mala) | kolor wlosow i ubior: BRAK DANYCH (ciaglosc z wariantami doroslymi: PROPOZYCJA) |
| Dr Pawel Bryk | rdzen | ksztalt szczeki, kolor oczu, brwi, nos, usta: BRAK DANYCH (A03 sek. 4.8, Q-09) |
| Dr Pawel Bryk | 38 l. | obraczka: BRAK DANYCH (Q-11 otwarte), nie dodana; ubior pacjenta w Scenie 12 (koszula szpitalna, goraczka): rozszerzenie po akceptacji |
| Prezenterka (Wstawki T-10 i T-1) | rdzen | kolor oczu, brwi, rysy: BRAK DANYCH (A03 CH-16) |
| Prezenterka (Wstawki T-10 i T-1) | ok. 35-40 l. | ROZBIEZNOSC RZ-18 (sekcja 8.2): marynarka navy (`BW10`) vs ta sama bluzka (SC) - bez rozstrzygania; kolor wlosow, rysy; wyczerpanie w T-1 to stan sceny, nie referencji |
| Joanna, pielegniarka (Sceny 4 i 13) | rdzen | ksztalt szczeki, oczy: BRAK DANYCH (A03 CH-09) |
| Joanna, pielegniarka (Sceny 4 i 13) | 40+ l. | wiek ok. 45 to konkretyzacja '40+'; wlosy i kolor stroju: BRAK DANYCH; rysy |
| Beata, kolezanka z PSE (Scena 11) | rdzen | ksztalt twarzy, kolor oczu: BRAK DANYCH (A03 CH-10) |
| Beata, kolezanka z PSE (Scena 11) | ok. 40 l. | ubior ('strój roboczy' bez szczegolow w A03), rysy |
| Premier (Wstawka T-1) | rdzen | ksztalt nosa, oczy: BRAK DANYCH |
| Premier (Wstawka T-1) | ok. 55 l. | wlosy, krawat, rysy: BRAK DANYCH |
| Epidemiolog, kobieta (Wstawka T-5) | rdzen | oczy, brwi: BRAK DANYCH |
| Epidemiolog, kobieta (Wstawka T-5) | ok. 50 l. | wlosy, rysy: BRAK DANYCH |
| Rzeczniczka WHO (Scena 14; w SC etykieta RZECZNIK WHO) | rdzen | rysy: BRAK DANYCH (A03 CH-20) |
| Rzeczniczka WHO (Scena 14; w SC etykieta RZECZNIK WHO) | ok. 50 l. | ubior i wlosy: BRAK DANYCH; ROZBIEZNOSC RZ-19 (etykieta rodzaju meskiego 'RZECZNIK WHO' vs kobieta w didaskaliach) - bez rozstrzygania; rysy |
| Agnieszka, pracownica PSE (Scena 11) | rdzen | wszystkie cechy rysow: PROPOZYCJA, zeby odroznic od Eli (A03 CH-12) |
| Agnieszka, pracownica PSE (Scena 11) | ok. 30-35 l. | caly wyglad (BRAK DANYCH); roznica wobec Eli to PROPOZYCJA (A03 CH-12) |
| Ela, pracownica PSE (Scena 11) | rdzen | wszystkie cechy rysow: PROPOZYCJA, zeby odroznic od Agnieszki (A03 CH-12) |
| Ela, pracownica PSE (Scena 11) | ok. 30-35 l. | caly wyglad (BRAK DANYCH); roznica wobec Agnieszki to PROPOZYCJA (A03 CH-12) |
| Dyzurna (Scena 6) | rdzen | rysy: PROPOZYCJA |
| Dyzurna (Scena 6) | ok. 30 l. | wlosy, ubior, rysy: BRAK DANYCH (w kadrze daleko lub tylko glos: A03 CH-13) |
| Lekarz z Berlina (Scena 7, ekran wideokonferencji) | rdzen | oczy, nos, usta: BRAK DANYCH |
| Lekarz z Berlina (Scena 7, ekran wideokonferencji) | ok. 45 l. | wlosy, rysy: BRAK DANYCH (postac tylko na ekranie) |
| Kobieta przy konsoli ESA (Scena 14) | rdzen | rysy: PROPOZYCJA |
| Kobieta przy konsoli ESA (Scena 14) | ok. 40 l. | wlosy, ubior, rysy: BRAK DANYCH |
| Studentka (Blok P1) | rdzen | rysy: PROPOZYCJA |
| Studentka (Blok P1) | ok. 20 l. (P1) | wiek (BRAK DANYCH, ok. 20 to PROPOZYCJA), wlosy, ubior, rysy |
| Doktorantka (Blok P3) | rdzen | rysy: PROPOZYCJA; czy to 'Kaska' z SC: BRAK DANYCH |
| Doktorantka (Blok P3) | ok. 27 l. (P3) | dlugosc wlosow, spodnie, rysy: BRAK DANYCH |
| Pacjent (Scena 4) | rdzen | rysy: PROPOZYCJA |
| Pacjent (Scena 4) | ok. 45 l. | wysypka celowo POMINIETA w referencji (efekt sceny; tresc wrazliwa dla filtrow, Q-10); wlosy, ubior, rysy: BRAK DANYCH |
| Rezydentka (Scena 7, za szyba) | rdzen | rysy: PROPOZYCJA |
| Rezydentka (Scena 7, za szyba) | ok. 28 l. (wiek BRAK DANYCH) | wiek, wlosy, ubior, rysy: BRAK DANYCH (A03 CH-25: 'ubior szpitalny zgodny z oddzialem') |

## 10. Szacunek liczby obrazow i kosztu

**Zalozenie NIEPOTWIERDZONE** (podane w zleceniu, nie zweryfikowane przez cennik ani zadne wywolanie): 0,020 do 0,035 USD za obraz wyjsciowy oraz 0,008 USD za kazdy obraz wejsciowy. Przeliczenia sa arytmetyka na tych liczbach, nie odczytem faktycznego cennika.

| Pozycja | Obrazy wyjsciowe | Obrazy wejsciowe | Koszt min (USD) | Koszt max (USD) |
|---|---|---|---|---|
| Etap 1 | 23 | 0 | 0,46 | 0,81 |
| Etap 2 | 77 | 77 | 2,16 | 3,31 |
| Etap 3 | 24 | 24 | 0,67 | 1,03 |
| **Razem, wszystkie zadania** | **124** | **101** | **3,29** | **5,15** |
| Razem bez zadan zablokowanych | 120 | 97 | 3,18 | 4,98 |
| Scenariusz z jedna powtorka kazdego zadania (x2, wszystkie) | 248 | 202 | 6,58 | 10,30 |

- Obrazy wejsciowe: kazde zadanie poza kotwicami ma dokladnie jeden obraz wejsciowy (101 zadan z jednym wejsciem, 23 kotwic bez wejscia).
- Limit serii 15 USD to propozycja orkiestratora (ECHO-075 pkt 5, do sprostowania przez wlasciciela; ECHO-077), nie decyzja wlasciciela i nie zweryfikowany limit dostawcy. Szacunek calosci miesci sie w nim nawet przy jednej powtorce kazdego obrazu (10,30 USD w gornym wariancie).
- Poza szacunkiem: referencje miejsc (temat ZERO-REF-002), ewentualne dodatkowe warianty ubioru (sekcja 7), powtorki ponad jedna na zadanie.

## 11. Format JSON i kontrola mechaniczna

Plik `R01_postacie_E01_anime_spec.json` to tablica 124 obiektow w kolejnosci generowania (odwolania `reference_ids` zawsze wskazuja wczesniejsze elementy). Pola:

| Pole | Znaczenie |
|---|---|
| `id` | unikalny, `KLUCZ_wariant_rola` |
| `osoba` | nazwa osoby |
| `wariant_wieku` | opis wariantu wieku |
| `rola` | `glowny` / `3_4_lewo` / `3_4_prawo` / `sylwetka` |
| `prompt_en` | gotowy opis EN dla modelu obrazu |
| `size` | `1728x2304` |
| `reference_ids` | id wczesniejszych zadan jako obrazy wejsciowe; pusta lista tylko dla kotwic |
| `out_path` | `media/referencje/postacie/<id>.jpg` |
| `status_zrodla` | zrodlo opisu, rdzenia, oznaczenia PROPOZYCJA / BRAK DANYCH, lancuch |
| `etap` | 1, 2 lub 3 (kolejnosc generowania) |
| `zestaw_a03` | zestaw ZR z A03 dla odniesienia do wersji realistycznej |
| `blokada` | null albo tresc blokady (sekcja 8.4) |

Kontrola wykonana skryptem lokalnym (bez sieci): plik parsuje sie; `id` unikalne; kazde `reference_ids` wskazuje wczesniejsze `id` (brak cykli, obraz glowny przed pochodnymi); `size` = `1728x2304`; `out_path` = `media/referencje/postacie/<id>.jpg`; kazdy `prompt_en` zawiera blok stylu, "does NOT have", zakaz tekstu i logo i jest wylacznie ASCII; liczba zadan w `.md` (124) = liczba w `.json` (124); liczba obrazow wejsciowych = 101.

## 12. Kontrola zakresu i bezpieczenstwa, nastepne kroki

- Zmienione pliki: tylko dwa wytwory z allowlisty zlecenia. Nie zmieniono `scenariusze/`, `autobot/`, `media/`, `narzedzia/` ani dokumentow pakietu i kanonu.
- Nie wygenerowano zadnego obrazu, nie wykonano wywolania API ani sieci. Brak sekretow. Brak polecen git zmieniajacych stan.
- Opisy nie wskazuja prawdziwych osob jako wzoru twarzy (A03 W-7).
- DEPLOY/PUSH: NIE WYKONANO.

Nastepne kroki: (1) ocena niezaleznego Evaluatora (S-RF1..S-RF6); (2) po PASS osobny temat generowania (INTEG-002): etap 1, akceptacja wlasciciela w czacie, etapy 2 i 3; (3) decyzje wlasciciela z sekcji 8.3 odblokuja rozszerzenia z sekcji 7.

