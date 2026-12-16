# ZERO · Odcinek dystrybucyjny 3 · Scenopis montażowy

Od wieczoru w salonie Marty do samotnego gazowca na Bałtyku. Materiał źródłowy E01 „Adam”, [scenariusz](../../../scenariusze/ZERO_mini_serial_E01_ADAM_rev.md) od sceny 12 oraz [numeracja ECHO-123](../NUMERACJA_SCEN_E01.md). Stan źródeł `8f9f44ba554860cf0df5ec6bc41a3292cd50c909`. Oznaczenia UJ i nazwy plików audio pozostają historyczne. Kolejność odcinka wyznacza tabela.

**Robocza długość netto 10:10,533** przy 69 s w PSE. Zakres ok. 10:09,533–10:11,533 przy 68–70 s w PSE. Wliczono obie końcowe czernie, bez dodatkowych napisów i czołówki. Czasy pochodzą z planu cięć. Jedynie S12 i T−5 mają tu podstawę w zatwierdzonej osi audio ECHO-213. Zmiana długości przesuwa wszystkie kolejne kody odcinka.

| Część | Od–do odcinka | Sekundy | Karty | Źródło |
|---|---|---:|---:|---|
| [S12 · Salon Marty](#blok0) | 00:00,000–00:53,083 | 53,083 | 14 | [UJ16](../wideo/KARTY_UJEC_scena9.md) |
| [T−5 · Epidemiolog i telefon](#blok1) | 00:53,083–01:35,333 | 42,250 | 6 | [UJ14](../wideo/KARTY_UJEC_wstawka_T5.md) |
| [S13 · Oslo, kradzież badań](#blok2) | 01:35,333–02:53,333 | 78,000 | 18 | [UJ15](../wideo/KARTY_UJEC_P4.md) |
| [S14 · Pokój Karoliny](#blok3) | 02:53,333–03:43,333 | 50,000 | 12 | [UJ17](../wideo/KARTY_UJEC_scena10.md) |
| [S15 · Dyspozytornia PSE](#blok4) | 03:43,333–04:52,333 | 69,000 | 14 | [UJ18](../wideo/KARTY_UJEC_scena11.md) |
| [S16 · OIT nocą](#blok5) | 04:52,333–06:12,833 | 80,500 | 19 | [UJ19](../wideo/KARTY_UJEC_scena12.md) |
| [T−1 · Stan wyjątkowy](#blok6) | 06:12,833–06:31,833 | 19,000 | 3 | [UJ21](../wideo/KARTY_UJEC_wstawka_T1.md) |
| [S17 · Korytarz o świcie](#blok7) | 06:31,833–07:17,833 | 46,000 | 11 | [UJ20](../wideo/KARTY_UJEC_scena13.md) |
| [S18 · Zero Day](#blok8) | 07:17,833–08:55,533 | 97,700 | 17 | [UJ22](../wideo/KARTY_UJEC_scena14.md) |
| [S19 · Statek widmo](#blok9) | 08:55,533–10:10,533 | 75,000 | 8 | [UJ23](../wideo/KARTY_UJEC_scena15.md) |

## Jak czytać i zmontować odcinek

- Przy każdym UJ podano czas ekranowy od początku odcinka. IN–OUT i ruch ust licz od początku klipu, dźwięk mowy od początku danej sceny. Zakresy są lewostronnie domknięte. Lokalne sekundy w opisie ruchu obejmują zapas do cięcia. Zachowaj fazę gestu na cięciu. Gdy granica przecina gest, przesuń okno obrazu po obejrzeniu klipu i przelicz synchronizację.
- Dla S12 i T−5 obowiązuje A0.4. Pozostałe granice IN–OUT to propozycja do konformowania z obrazem i nagraniami. Okno mowy obejmuje pauzy wewnętrzne. Nie przyspieszaj głosu. W obu wersjach językowych osobno zmierz pierwszą i ostatnią głoskę, pauzy oraz widoczne zwarcia ust. Sprawdź również głos poza kadrem. Myśl i narracja wewnętrzna bez ruchu ust. Wskazówki psychologiczne służą grze aktorskiej, bez dopisywania narracji.
- Seedance dostarcza obraz i efekty otoczenia bez dialogu i muzyki. Oddziel FX, tło, muzykę i dialogi PL oraz EN. Dla każdej postaci zachowaj przypisany voice ID w obu wersjach. EN w wymowie brytyjskiej. Sprawdź obsadę w rejestrze głosów przed nagraniem. Ten dokument nie przypisuje nowych identyfikatorów. Napisy i tekst ekranowy dokładaj po montażu. Przy WHO zachowaj oznaczenie oryginału o angielskiej wypowiedzi i polskich napisach.
- Muzyka w każdej części od pierwszej do ostatniej słyszalnej kwestii, 50% amplitudy (około −6,02 dB względem poziomu wyjściowego), także w pauzach pomiędzy nimi. Poza zakresem zgodnie z dramaturgią do 100% amplitudy, bez restartu utworu. Uwagi o braku muzyki w opisach FX dotyczą warstwy efektów. S19 w całości bez muzyki. Sprawdź granice osobno w PL i EN.
- W każdym wnętrzu przed zmianą osi porównaj cztery ściany, drzwi, okna i światło z geografią poniżej. A to ściana na wprost głównej kamery, B prawa, C za kamerą, D lewa. Przy kontrplanie ściany pozostają na miejscu. Niewidoczna ściana lub dłoń ma stan niepotwierdzony. Nie projektuj tam nowego wejścia ani chwytu. Przy braku referencji pozostań na opisanej osi. Na zewnątrz kontroluj kierunek ruchu, horyzont i strony obiektu.
- START i END dotyczą widocznego stanu planu. Tam, gdzie opis łączy oba stany, zachowaj wszystkie elementy poza jawnie rozpisaną zmianą. Po cięciu porównaj twarz, kostium, stronę spojrzenia, ręce, przedmioty i położenie drzwi. Lewa i prawa ręka zawsze należą do aktora. Każdy odnośnik do karty prowadzi do pełnych ograniczeń źródłowych.

### Kontrola obrazu i dźwięku

Stosuj [wnioski z odcinków 1 i 2](../QA_ODCINKI_01_02.md) oraz [rejestr ujęć](KONTROLA_UJEC.tsv). Q01–Q05 obejmują geometrię, wyposażenie, postaci i bazę wersji. Q06–Q09 wymagają obejrzenia całego ruchu, chwytu i reakcji. Na S13 sprawdź stronę ekranu laptopa, na S14 chwyt telefonu i swetra, na S15 pełną drogę między konsolami i pracę drzwi, na S16 nieprzerwany kontakt dłoni. Q10–Q13 wykonaj osobno dla obu języków. Podane okna są celami do pomiaru, a nie wynikiem kontroli klipu. Q14–Q15 obejmują zgodność efektu z kontaktem, LUFS, dBTP, odsłuch złączy ±2 s, synchronizację PTS i zgodność manifestu. Brak pliku oznacza WAIT. Akceptacje i HOLD pozostają oddzielne.

### Rozbieżności metrażu

S12 ma 53,083 s z precyzyjnych wartości A0.4. T−5 zostawia cztery sekundy studia wg osi dźwięku, skrót do trzech wymaga przesunięcia osi. S15 obejmuje 82 s materiału przed cięciami. S16 ma 80,5 s z sumy 19 wierszy przy historycznym 80,6 s w podsumowaniu. T−1 zachowuje 5 s otwarcia w oczekiwaniu na decyzję o skrócie. S18 ma 95 s po usunięciu 2 s czerni UJ22-13 (ECHO-111 9A), a wydłużenie UJ22-09 z 14 do 16,7 s daje 97,7 s. Dawne 99,7 s zawierało usunięte dwie sekundy. UJ22-17 i UJ23-08 pozostają w filmie.

<a id="blok0"></a>

## S12 · Salon Marty · 00:00,000–00:53,083

**Muzyka w sekundach sceny** 6,500–38,213 · 50% amplitudy

### Akcja i dialog PL

```text
INT. SALON MARTY -- WIECZÓR
T−6

  Telewizor. Program informacyjny.

Na pasku: "WIRUS Y (HYV-1): WHO -- ŚMIERTELNOŚĆ U MĘŻCZYZN BARDZO WYSOKA."

Marta na kanapie. Karolina na fotelu z telefonem.
To nie jest już zwykły wieczór.

  KAROLINA (nie odrywając wzroku od telefonu)
  Michał mówi, że jego tata jest w szpitalu od wczoraj.

Marta nic nie mówi.

  KAROLINA
  Mamo.

  MARTA
  Słyszę.

  KAROLINA
  Czy to jest...

  MARTA
  Nie wiem jeszcze.

Karolina patrzy na ekran telefonu. Michał pisał.
Teraz nie pisze.

  KAROLINA (cicho)
  On jest zdrowy. Ma gorączkę, ale powiedzieli, że to nie...

  MARTA
  Karolina.

  KAROLINA
  Co?

  MARTA
  Jedz.

Karolina patrzy na talerz, który stoi przed nią
od pół godziny i jest nietknięty. Bierze widelec.

Telewizor gada. Marta słucha.
```

### Geografia i osie

**Salon Marty (M15), wieczór.** Widoki referencji M15 (`glowny`, `widok_N/E/S/W`) pokazują te same meble, ale w RÓŻNYM
układzie (np. na `glowny` fotel stoi z lewej na pierwszym planie, a TV obok kanapy, na `widok_E` fotel jest z prawej w
głębi). Dlatego cała scena opiera się na **jednym widoku: `M15_SALON_MARTY_widok_E`** i darmowych wycinkach z niego (sek. 5).
Z `widok_E`:
- **lewa ściana:** okno z ciemną szybą, beżowe zasłony rozsunięte na boki, pod oknem biały kaloryfer, przed oknem okrągły
  stolik z lampą z kremowym abażurem (ciepłe, główne światło sceny), za lampą regał z książkami i doniczką;
- **lewy pierwszy plan:** bordowa welurowa kanapa z oliwkową poduszką, oparciem skośnie do kamery, Marta siedzi na jej
  PRAWYM końcu (bliżej środka kadru);
- **środek:** niski drewniany stolik kawowy na czerwonym dywanie, na stoliku talerz (po poprawie: pełny, nietknięty) i
  ciemna książka (rekwizyt z referencji — zostaje, nikt jej nie rusza), talerz stoi na krawędzi stolika bliżej fotela;
- **głębia pośrodku:** niska drewniana szafka RTV, na niej telewizor (zimne, migoczące światło na ścianach i twarzach);
- **prawa strona w głębi:** oliwkowy welurowy fotel, ustawiony skośnie przodem do kanapy, siedzi w nim Karolina;
- **prawa krawędź:** framuga przejścia do dalszej części mieszkania — ciemna, pusta.
- **Drzwi:** na `widok_S` drewniane czteropłycinowe drzwi w ścianie naprzeciw okna, klamka mosiężna przy PRAWEJ krawędzi
  skrzydła, zawiasy po lewej, widoczne od strony salonu → otwierają się DO salonu. W tej scenie **zamknięte przez cały
  czas**, nikt ich nie dotyka, w żadnym kadrze `widok_E` nie są widoczne (są za kamerą). Przejście na prawej krawędzi
  `widok_E` — puste, nikt w nim nie stoi.
- **Wolna podłoga:** nikt w tej scenie nie chodzi (obie siedzą od pierwszej do ostatniej klatki), więc nie ma drogi do
  wyznaczania, kamera mimo to STATYCZNA we wszystkich ujęciach (wnętrze z meblami, ton sceny „bez ruchu”).

**Oś akcji sceny 9:** Marta zawsze po LEWEJ stronie kadru i patrzy w PRAWO (na TV przed sobą / na Karolinę po prawej);
Karolina zawsze po PRAWEJ i patrzy w LEWO (na Martę). Kamera zawsze po tej samej (przedniej, „od widza”) stronie linii
kanapa–fotel. W zbliżeniu Marty Karolina jest poza kadrem z PRAWEJ, w zbliżeniu Karoliny Marta poza kadrem z LEWEJ. Talerz
jest przed Karoliną, czyli z punktu widzenia Marty poza kadrem w prawo-w dół.

**Tła zbliżeń (z `widok_E`, ten sam bok osi):** za Martą — lampa, zasłona i ciemne okno (lewa część `widok_E`), nieostre;
za Karoliną — jasna ściana z listwami sztukaterii i ciemna framuga przejścia (prawa część `widok_E`), nieostre.

**Barwa:** Warszawa teraźniejszość — ciepła, złocista, nasycona (NOTA L24) od lampy, przecięta zimnym, migoczącym
niebieskawym światłem TV na twarzach, za oknem noc. Każdy prompt.

### Kolejność cięć

#### [UJ16-01](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena9.md#L217) · 00:00,000–00:05,000 · 5,000 s

salon, TV, Marta i Karolina (bez mowy)

**IN–OUT** 0,000–5,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan szeroki salonu, kamera statyczna na wysokości oczu siedzącego, dokładnie jak `M15…widok_E` (po poprawie talerza, sek. 5). Pierwsza klatka zalecana z Seedream (sek. 5, pkt 2), żeby generator nie przestawiał mebli.
- **Start:** Marta siedzi na prawym końcu kanapy (lewa połowa kadru, ok. 1/3 wysokości kadru, cała głowa i ramiona nad oparciem, nieucięta), plecami/ramieniem częściowo do kamery, głowa w profilu w prawo — patrzy na TV w głębi, dłonie na kolanach. Karolina siedzi w fotelu w prawej części kadru, przodem do kamery w 3/4 w lewo, pochylona nad telefonem trzymanym obiema dłońmi na wysokości piersi. TV w głębi świeci (nieostry prezenter, pasek bez liter).
- **Sekunda po sekundzie:** 0–5,0 bez ruchu poza oddechem, 1,5–2,0 Marta mruga raz, 2,5–3,0 kciuk prawej dłoni Karoliny przesuwa się raz po ekranie, światło TV migocze na ścianach i twarzach przez cały klip.
- **Dźwięk (montaż):** stłumiony, niezrozumiały głos prezentera + cichy ambient domowy, bez muzyki, tło bez buczenia (kontrola pasma < 200 Hz). TE01 jako grafika na pasek TV w montażu (decyzja właściciela, sek. 5 pkt 5).
- **Koniec:** jak start.

#### [UJ16-02](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena9.md#L234) · 00:05,000–00:13,000 · 8,000 s

„Michał mówi, że jego tata jest w szpitalu od wczoraj.” (okno Karoliny)

**IN–OUT** 0,000–8,000 · **Usta w klipie** 1,500–4,850 · **Mowa w scenie** 6,500–9,850 · E01-S09-001 (`E01-S09-001.mp3`)

- **Kadr:** plan średni zbliżony KAROLINY samej (od pasa w górę, z telefonem w kadrze), 3/4, twarz w LEWO (`KAROLINA_19_3_4_lewo`), tło: wycinek prawej części `widok_E` (jasna ściana z listwami, ciemna pusta framuga), nieostre. Kamera statyczna. Marty NIE ma w kadrze (bez ramienia na pierwszym planie).
- **Start:** pochylona, oczy na ekranie telefonu w obu dłoniach, zimne światło TV na jej twarzy z lewej strony kadru.
- **Gra** Karolina nie podnosi wzroku znad telefonu.
- **Koniec:** jak start, telefon w obu dłoniach.

#### [UJ16-03](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena9.md#L247) · 00:13,000–00:17,000 · 4,000 s

„Marta nic nie mówi.” (bez mowy)

**IN–OUT** 0,000–4,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan średni DWÓJKI z tego samego boku osi, ciaśniej i niżej niż UJ16-01 (kanapa z Martą lewa połowa, fotel z Karoliną prawa, stolik z talerzem w dolnej części kadru, TV w głębi częściowo w kadrze), referencja `widok_E` (wycinek środkowy, sek. 5). Kamera statyczna. „EXACTLY TWO people, each appears ONCE, nobody close to the camera”.
- **Start:** Marta w profilu w prawo, patrzy w TV, Karolina z głową pochyloną nad telefonem w obu dłoniach.
- **Sekunda po sekundzie:** 0–4,0 Marta patrzy w TV, twarz bez wyrazu, NIE odwraca głowy do córki, ok. 2,5 mały przełyk, Karolina nieruchoma, czeka, głowa pochylona, jedyny ruch — migotanie światła TV i oddech.
- **Koniec:** jak start.

#### [UJ16-04](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena9.md#L258) · 00:17,000–00:19,542 · 2,542 s

„Mamo.” (okno Karoliny)

**IN–OUT** 0,000–2,542 · **Usta w klipie** 1,500–2,210 · **Mowa w scenie** 18,500–19,210 · E01-S09-002 (`E01-S09-002.mp3`)

- **Kadr:** ZBLIŻENIE Karoliny (od piersi w górę, telefon poza dolną krawędzią) — bliżej niż UJ16-02, 3/4, twarz w LEWO, tło jak UJ16-02. Kamera statyczna. Marty nie ma w kadrze.
- **Start:** głowa pochylona, wzrok w dół (na telefon poza kadrem).
- **Gra** Woła matkę, czeka na odpowiedź.
- **Koniec:** głowa uniesiona, patrzy w lewo.

#### [UJ16-05](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena9.md#L270) · 00:19,542–00:21,042 · 1,500 s

„Słyszę.” (okno Marty)

**IN–OUT** 1,042–2,542 · **Usta w klipie** 1,500–2,230 · **Mowa w scenie** 20,000–20,730 · E01-S09-003 (`E01-S09-003.mp3`)

- **Kadr:** ZBLIŻENIE Marty (od piersi), 3/4, twarz w PRAWO (`MARTA_38_3_4_prawo`), tło: wycinek lewej części `widok_E` (lampa, zasłona, ciemne okno), nieostre. Kamera statyczna. Karoliny nie ma w kadrze.
- **Start:** Marta patrzy przed siebie (na TV poza kadrem), zimne światło TV na twarzy, ciepłe od lampy z tyłu.
- **Gra** Marta odpowiada krótko.
- **Koniec:** patrzy w prawo.

#### [UJ16-06](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena9.md#L282) · 00:21,042–00:23,000 · 1,958 s

„Czy to jest…” (okno Karoliny)

**IN–OUT** 1,042–3,000 · **Usta w klipie** 1,500–2,690 · **Mowa w scenie** 21,500–22,690 · E01-S09-004 (`E01-S09-004.mp3`)

- **Kadr:** zbliżenie Karoliny BLIŻSZE niż UJ16-04 (twarz i szyja), lekko niższa kamera, 3/4, twarz w LEWO, tło jak UJ16-02 (mocniej nieostre). Kamera statyczna.
- **Start:** patrzy w lewo na matkę.
- **Gra** Karolina urywa pytanie.
- **Koniec:** patrzy w lewo, usta zamknięte.

#### [UJ16-07](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena9.md#L294) · 00:23,000–00:25,958 · 2,958 s

„Nie wiem jeszcze.” (okno Marty)

**IN–OUT** 1,042–4,000 · **Usta w klipie** 1,500–2,610 · **Mowa w scenie** 23,458–24,568 · E01-S09-005 (`E01-S09-005_v2.mp3`)

- **Kadr:** zbliżenie Marty BLIŻSZE niż UJ16-05 i z kamery nieco niżej (inny kąt), 3/4 w PRAWO, tło jak UJ16-05. Kamera statyczna.
- **Start:** patrzy w prawo na córkę.
- **Gra** Marta zostawia odpowiedź otwartą.
- **Koniec:** patrzy w prawo.

#### [UJ16-08](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena9.md#L308) · 00:25,958–00:34,375 · 8,417 s

Michał przestał pisać; „On jest zdrowy. Ma gorączkę, ale powiedzieli, że to nie…” (okno Karoliny)

**IN–OUT** 0,000–8,417 · **Usta w klipie** 4,500–8,110 · **Mowa w scenie** 30,458–34,068 · E01-S09-006 (`E01-S09-006.mp3`)

- **Kadr:** plan średni Karoliny jak UJ16-02, ale z wyżej (lekko z góry), żeby widać było dłonie i świecący ekran telefonu (ekran bez czytelnego tekstu, odwrócony skosem od kamery), 3/4 w LEWO, tło jak UJ16-02. Kamera statyczna.
- **Start:** patrzy w ekran telefonu w obu dłoniach na wysokości piersi.
- **Gra** Kciuk Karoliny zastyga nad ekranem. Nie odrywa wzroku, mówi ciszej i urywa zdanie.
- **Koniec:** patrzy w telefon, kciuk nad ekranem.

#### [UJ16-09](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena9.md#L323) · 00:34,375–00:35,792 · 1,417 s

„Karolina.” (okno Marty)

**IN–OUT** 1,042–2,459 · **Usta w klipie** 1,500–2,150 · **Mowa w scenie** 34,833–35,483 · E01-S09-007 (`E01-S09-007.mp3`)

- **Kadr:** plan średni zbliżony Marty (od pasa, widać oparcie kanapy i jej dłonie na kolanach) — szerzej niż jej zbliżenia, 3/4 w PRAWO, tło: lampa i zasłona, nieostre. Kamera statyczna. Karoliny nie ma w kadrze.
- **Start:** patrzy w prawo na córkę, dłonie na kolanach.
- **Gra** Marta przywołuje córkę po imieniu.
- **Koniec:** patrzy w prawo, dłonie na kolanach.

#### [UJ16-10](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena9.md#L334) · 00:35,792–00:37,125 · 1,333 s

„Co?” (okno Karoliny)

**IN–OUT** 1,042–2,375 · **Usta w klipie** 1,500–2,040 · **Mowa w scenie** 36,250–36,790 · E01-S09-008 (`E01-S09-008_v2.mp3`)

- **Kadr:** zbliżenie Karoliny jak UJ16-04 (ta sama wielkość dozwolona — nie sąsiaduje z UJ16-04), 3/4 w LEWO, tło jak UJ16-02. Kamera statyczna.
- **Start:** wzrok w dół na telefon (poza dolną krawędzią).
- **Gra** Karolina odpowiada pytaniem.
- **Koniec:** patrzy w lewo.

#### [UJ16-11](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena9.md#L345) · 00:37,125–00:41,083 · 3,958 s

„Jedz.” (okno Marty)

**IN–OUT** 1,042–5,000 · **Usta w klipie** 1,500–2,130 · **Mowa w scenie** 37,583–38,213 · E01-S09-009 (`E01-S09-009_v2.mp3`)

- **Kadr:** zbliżenie Marty jak UJ16-05 (nie sąsiaduje z UJ16-05), 3/4 w PRAWO, tło lampa/zasłona. Kamera statyczna.
- **Start:** patrzy w prawo na córkę.
- **Gra** Marta jednym słowem kieruje uwagę na posiłek.
- **Koniec:** patrzy w prawo-w dół.

#### [UJ16-12](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena9.md#L356) · 00:41,083–00:45,083 · 4,000 s

talerz nietknięty od pół godziny (insert, bez mowy)

**IN–OUT** 0,000–4,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** zbliżenie talerza na stoliku, kamera nisko (tuż nad blatem) z przodu stolika, od strony kamery z planu szerokiego, talerz w środku kadru, widelec leży obok z PRAWEJ, tło: nieostry oliwkowy skraj fotela i dywan, BEZ ludzi. Kamera statyczna. Referencja: wycinek środka poprawionego `widok_E` (sek. 5).
- **Start / sekunda po sekundzie:** 0–4,0 nic się nie rusza, jedzenie wystygłe, bez pary, tylko migotanie światła TV na blacie.
- **Koniec:** talerz pełny, widelec obok z prawej.

#### [UJ16-13](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena9.md#L366) · 00:45,083–00:49,083 · 4,000 s

Karolina bierze widelec (insert, bez mowy)

**IN–OUT** 0,000–4,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** ten sam talerz z bliska, kamera trochę wyżej i bardziej z boku fotela niż UJ16-12 (inny kąt, ten sam bok osi), w kadrze tylko PRAWA dłoń i przedramię Karoliny z podwiniętym oliwkowym rękawem kurtki. Kamera statyczna.
- **Start:** talerz i widelec jak koniec UJ16-12, dłoni brak.
- **Sekunda po sekundzie:** 0–1,5 PRAWA dłoń wolno wchodzi w kadr z PRAWEJ górnej krawędzi (od strony fotela), palce niepewne, 1,5–2,5 palce zamykają się na widelcu leżącym obok talerza, 2,5–4,0 unosi widelec kilka centymetrów nad talerz i zatrzymuje — bez nabierania jedzenia, bez kęsa.
- **Dźwięk (montaż):** ledwo słyszalny stuk metalu przy podniesieniu widelca — na zmierzoną klatkę (ok. 2,5 s).
- **Koniec:** widelec w prawej dłoni nad talerzem.

#### [UJ16-14](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena9.md#L377) · 00:49,083–00:53,083 · 4,000 s

„Telewizor gada. Marta słucha.” (bez mowy, koniec sceny)

**IN–OUT** 0,000–4,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan szeroki jak UJ16-01 (klamra), ten sam `widok_E`, kamera statyczna. Pierwsza klatka zalecana: klatka startowa UJ16-01 przerobiona (Seedream) — Karolina z widelcem w prawej dłoni, telefon w lewej na kolanach (sek. 5, pkt 3).
- **Start:** Marta na kanapie w profilu w prawo, patrzy w TV, słucha, Karolina w fotelu z widelcem uniesionym nad talerzem (pochyla się lekko ku stolikowi), wzrok na talerzu, telefon w lewej dłoni na kolanach.
- **Sekunda po sekundzie:** 0–4,0 bez ruchu poza oddechem, ok. 2,0 Marta mruga raz, widelec nieruchomy, TV migocze.
- **Dźwięk (montaż):** TV na poziomie jak w UJ16-01, ambient, wyjście CUT TO do sceny 10 wg Q-03.
- **Koniec:** jak start (ostatnia klatka sceny).

<a id="blok1"></a>

## T−5 · Epidemiolog i telefon · 00:53,083–01:35,333

**Muzyka w sekundach sceny** 5,500–16,630 · 50% amplitudy

### Akcja i dialog PL

```text
To już nie jest zarządzany niepokój.

Studio. Epidemiolog -- zmęczona, bez owijania w bawełnę:

  EPIDEMIOLOG
  Śmiertelność u mężczyzn -- we wszystkich
  udokumentowanych przypadkach -- jest bardzo
  wysoka. Wirus rozpoznaje sekwencję
  chromosomu Y. Nie mamy leczenia przyczynowego.
  Pracujemy.

Cisza w studiu po tym zdaniu.

Kadr: telefon Karoliny.
Wiadomość od Michała, godzina 09:47:
"Jestem w szpitalu, to pewnie nic. Przyjdź dzisiaj?"
Karolina wybiera jego numer.
Sygnał. Sygnał. Poczta głosowa.
Karolina odkłada telefon. Patrzy w ścianę.
```

### Geografia i osie

**Studio informacyjne (M08)** — ta sama geografia co w `KARTY_UJEC_wstawka_T10.md`. Kierunki wg nazw widoków (widok_X =
kamera patrzy na X). Ciemne studio, czarne ściany i kratownica oświetleniowa, u góry trzy prostokątne panele zimnego białego
światła. Na PÓŁNOCY duża ściana wideo: niebieskie trójkąty z cienkimi białymi liniami, BEZ tekstu, logo i map (sprawdzone na
wszystkich pięciu widokach). Przed nią, w poprzek studia, długie biurko: biały blat, front granatowy w srebrnej ramie (front
na POŁUDNIE, do kamery 1), od strony ściany wnęki na nogi (`widok_S`). **Krzesła na referencjach nie ma** (sek. 5, krok 1).
Podłoga ciemnoszara, błyszcząca, kilka kabli. **Kamera studyjna na statywie** z przodu-z lewej biurka (na `glowny` w lewym
dolnym rogu) — przedmiot, nikt jej nie obsługuje. **Drzwi:** na żadnym widoku nie ma drzwi, nikt nie wchodzi ani nie wychodzi.
Blat pusty (w planie Epidemiolog nie ma kartek ani szklanki — nie dodajemy).

**Kamery (inscenizacja):** kamera 1 = na wprost biurka od południa (`widok_N`), Epidemiolog mówi do jej obiektywu (UJ14-02,
UJ14-03). Ujęcia ogólne UJ14-01 i UJ14-04 z kierunku `glowny` (z przodu-z lewej, zza statywu): Epidemiolog patrzy na
POŁUDNIE, więc z tego kierunku widać ją w 3/4 i patrzy w PRAWO kadru (na kamerę 1 poza kadrem).

**Pokój Karoliny (M16, PROPOZYCJA D4).** Mały pokój studencki w dziennym, ciepłym świetle: okno z szerokim parapetem i
grzejnikiem pod nim, girlanda lampek nad oknem, regał z książkami przy oknie, zielony fotel w kwiatowy wzór w rogu z lampą
stojącą, biurko z laptopem i czarnym krzesłem obrotowym, łóżko z białą pościelą przy ścianie z prawej (`glowny`), jasny
dywan, na ścianach małe obrazki z pejzażami (bez napisów — sprawdzone). Drzwi do pokoju: przy kamerze `glowny`/`widok_S`,
otwierają się DO ŚRODKA, klamka-dźwignia. Uwaga: widoki M16 są niespójne między sobą (okno widać na każdym z pięciu),
dlatego w sekwencji używamy JEDNEGO kadru pokoju (klatka startowa z sek. 5, na bazie `glowny` i `widok_E`) i nie
składamy geografii z kilku widoków. **Ściana, w którą patrzy Karolina** = jasna, gładka ściana przy fotelu (`widok_E`:
pusty pas ściany między lampą a regałem), poza kadrem z LEWEJ. Drzwi pokoju ZAMKNIĘTE i poza kadrem przez całą sekwencję.

**Oś akcji:** studio — jedna osoba, Epidemiolog zawsze na środku biurka (w UJ14-01/-04 biurko i ona w środkowej-prawej części
kadru, ściana wideo za nią, w UJ14-02/-03 centralnie, en face). Pokój — jedna osoba, Karolina w profilu zwrócona w LEWO kadru
(ściana po lewej) w UJ14-06/07, w UJ14-05 widać tylko jej lewą dłoń z telefonem [F1 r2: lewa ręka — A0.3 pkt 2].

**Barwa:** studio — zimne, twarde, profesjonalne światło, granat i błękit jak na referencji (BEAT L17), pokój — ciepłe
światło dzienne z boku, miękkie (BEAT L17). Kontrast zimne → ciepłe na cięciu UJ14-04 → UJ14-05 — w każdym prompcie
właściwa barwa. Format „kadru telewizyjnego” (pasek, kompresja) tylko w montażu (Q-07).

### Kolejność cięć

#### [UJ14-01](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_wstawka_T5.md#L215) · 00:53,083–00:57,083 · 4,000 s

studio, Epidemiolog przy biurku, przed wypowiedzią (bez mowy)

**IN–OUT** 0,000–4,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan ogólny studia (`M08…glowny` po dodaniu krzesła, sek. 5): statyw z kamerą w lewym dolnym rogu, biurko w środkowej-prawej części, ściana wideo za nim, trzy panele światła u góry. Kamera STATYCZNA, wysokość oczu. Epidemiolog ok. 1/5 wysokości kadru (od pasa w górę nad blatem). Klatka startowa z sek. 5 (krok 2).
- **Start:** Epidemiolog już siedzi za środkiem biurka (nie wchodzi w kadr), plecami do ściany wideo, przodem na południe, w 3/4 (`_3_4_prawo`), obie dłonie płasko na blacie, wzrok w blat, powieki ciężkie.
- **Sekunda po sekundzie:** 0–1,5 patrzy w blat, nieruchoma, lekki oddech, 1,5–3,0 powoli unosi wzrok w stronę kamery 1 (poza kadrem, w prawo kadru), głowa prawie nieruchoma, brwi proste, 3,0–4,0 jeden krótki wdech nosem (ramiona unoszą się minimalnie), szczęka lekko napięta, usta zamknięte.
- **Dźwięk:** tło studia: cisza pomieszczenia z odległym, rzadkim szmerem (BEZ wentylacji, szumu i buczenia — kontrola pasma < 200 Hz), cichy wdech ok. 3,5 s (z klatek). Brak muzyki i jingla (DZW L31). Cięcie z S12. Telewizor w salonie ustępuje tłu studia.
- **Koniec:** siedzi za środkiem biurka, dłonie na blacie, wzrok w prawo kadru (kamera 1), usta zamknięte.

#### [UJ14-02](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_wstawka_T5.md#L234) · 00:57,083–01:04,291 · 7,208 s

„Śmiertelność u mężczyzn… jest bliska stuprocentowej.” (okno Epidemiolog)

**IN–OUT** 0,000–7,208 · **Usta w klipie** 1,500–6,950 · **Mowa w scenie** 5,500–10,950 · E01-W05-001 (`E01-W05-001_v2.mp3`)

- **Kadr:** plan średni z kamery 1 (`M08…widok_N`), na wprost, Epidemiolog centralnie od pasa w górę (głowa, barki, górna część tułowia), krawędź blatu i dłonie u dolnej krawędzi kadru, ściana wideo za nią lekko nieostra. Kamera STATYCZNA, bez najazdu. Inny plan i kąt niż UJ14-01. Referencja postaci `_glowny`.
- **Start:** jak koniec UJ14-01, ale już patrzy prosto w obiektyw (kamera 1), dłonie na blacie, usta zamknięte.
- **Koniec:** siedzi centralnie, patrzy w obiektyw, dłonie na blacie (A: usta w ruchu, B: usta zamknięte).
- **Gra** Epidemiolog mówi do kamery. Zamknij usta na pauzie przed cięciem.

#### [UJ14-03](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_wstawka_T5.md#L255) · 01:04,291–01:11,333 · 7,042 s

„Wirus rozpoznaje sekwencję chromosomu Y. Nie mamy leczenia przyczynowego. Pracujemy.” (okno Epidemiolog)

**IN–OUT** 0,958–8,000 · **Usta w klipie** 1,000–6,380 · **Mowa w scenie** 11,250–16,630 · E01-W05-001 (`E01-W05-001_v2.mp3`)

- **Kadr:** zbliżenie z kamery 1 (głowa i barki, twarz ok. 1/2 wysokości kadru), na wprost, tło: nieostra niebieska ściana wideo. Kamera STATYCZNA, bez najazdu. Dłonie i blat poza kadrem. Zmiana planu wobec UJ14-02 wyraźna (D3). Referencja postaci `_glowny`.
- **Start:** patrzy w obiektyw, ten sam wyraz twarzy co na końcu UJ14-02, usta zamknięte.
- **Koniec:** zbliżenie, patrzy w obiektyw, usta zamknięte, twarz nieruchoma.
- **Gra** Kontynuacja tego samego pliku bez restartu. Po „Pracujemy” usta pozostają zamknięte.

#### [UJ14-04](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_wstawka_T5.md#L277) · 01:11,333–01:16,333 · 5,000 s

cisza w studiu (bez mowy)

**IN–OUT** 0,000–5,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan ogólny jak UJ14-01 (`M08…glowny`, ten sam kadr — plan chce, żeby cisza była widoczna jako brak ruchu, UJ14-01 i UJ14-04 nie sąsiadują, więc nie ma „urwanej klatki”). Kamera STATYCZNA, bez najazdu i bez ruchu. Może startować z tej samej klatki startowej co UJ14-01 (sek. 5, krok 2), z wzrokiem już w prawo kadru.
- **Start:** siedzi za środkiem biurka w 3/4 (`_3_4_prawo`), dłonie na blacie, wzrok w prawo kadru (kamera 1), usta zamknięte.
- **Sekunda po sekundzie:** 0–3,0 całkowicie nieruchoma, wzrok na kamerę 1, oddech ledwie widoczny, 3,0–5,0 wzrok powoli zsuwa się w bok i w dół (na blat po lewej stronie kadru), twarz i dłonie bez zmian, nikt nie wchodzi, nic się nie rusza.
- **Dźwięk:** to samo tło studia bez zmiany poziomu, bez westchnienia, kaszlu i muzyki (DZW L31, L68).
- **Koniec:** siedzi nieruchomo, wzrok w dół, ostatnia klatka studia. Wyjście: CUT do UJ14-05 (BEAT L49), tło studia kończy się na ostatniej klatce.

#### [UJ14-05](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_wstawka_T5.md#L291) · 01:16,333–01:24,333 · 8,000 s

telefon Karoliny: wiadomość od Michała, wybiera numer (insert, bez mowy)

**IN–OUT** 0,000–8,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** insert: ekran telefonu wypełnia większość kadru (zbliżenie), kamera STATYCZNA, ciepłe światło dzienne z boku, tło wokół telefonu nieostre (jasny dywan / podłoga pokoju M16, bez kształtów postaci). Kamera z przodu ekranu — BEZ ramienia i głowy Karoliny na pierwszym planie. Klatka startowa z sek. 5 (krok 3).
- **Start:** telefon w LEWEJ dłoni Karoliny [F1 r2: lewa ręka — A0.3 pkt 2] (widać dłoń od nadgarstka: cztery palce z tyłu i z boku obudowy, kciuk z boku ekranu), trzymany pionowo i nieruchomo, ekran jasny: układ czatu — jeden dymek odebranej wiadomości, pasek z nazwą u góry, ale BEZ liter, cyfr i ikon z tekstem (puste szare/jasne pola). Rękaw: oliwkowa kurtka podwinięta przy nadgarstku.
- **Sekunda po sekundzie:** 0–5,0 telefon nieruchomy, ekran bez zmian (w montażu: 0,5–4,2 s wiadomość T01, nazwa „Michał”, 09:47 — okno czytania z planu 0,5–4,17 s), 5,0–5,8 lewy kciuk spokojnie przesuwa się nad ekran i stuka w pole kontaktu u góry (bez pośpiechu, dłoń się nie trzęsie), 5,8–6,8 kciuk wraca na bok obudowy, 6,0 ekran zmienia się na stan łączenia (jednolity ciemniejszy ekran z okrągłym polem pośrodku, bez napisów), 6,8–8,0 telefon nieruchomy, stan łączenia.
- **Dźwięk:** cisza pokoju (bez szumu), krótkie stuknięcie w ekran na zmierzoną klatkę dotyku (ok. 5,8 s), krótki dźwięk wybierania ok. 6,0–6,8 (BEAT L56, czasy z klatek), muzyki brak. Na cięciu z UJ14-04 tło studia → cisza pokoju.
- **Koniec:** telefon w lewej dłoni, ekran w stanie łączenia, kciuk z boku obudowy.

#### [UJ14-06/07](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_wstawka_T5.md#L310) · 01:24,333–01:35,333 · 11,000 s

sygnał, sygnał, poczta głosowa; odkłada telefon, patrzy w ścianę (bez mowy)

**IN–OUT** 0,000–11,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** zbliżenie Karoliny w profilu (`KAROLINA_19_profil_lewo`, twarz zwrócona w LEWO kadru), od klatki piersiowej w górę, z zapasem miejsca u dołu na dłoń z telefonem na udzie, kamera STATYCZNA na wysokości oczu, z jej LEWEJ strony (jak `KAROLINA_19_profil_lewo`) [F1 r2: lewa ręka — A0.3 pkt 2], prostopadle do kierunku spojrzenia. Tło za nią (prawa część kadru): nieostry fragment pokoju M16 z ciepłym światłem dziennym z okna, przy lewej krawędzi kadru, nieostro, jasna gładka ściana, w którą patrzy. Bez ramienia ani głowy na pierwszym planie. Pierwsza klatka z sek. 5 (krok 4), opcjonalnie ostatnia klatka (tryb klatek).
- **Start:** siedzi na brzegu łóżka, plecy proste i spięte, LEWA ręka trzyma telefon przy LEWYM uchu (strona bliższa kamerze [F1 r2: lewa ręka — A0.3 pkt 2], dłoń nie zasłania oczu), ekran ciemny, wzrok przed siebie w lewo kadru, brwi lekko uniesione w oczekiwaniu, usta zamknięte.
- **Sekunda po sekundzie:** 0–0,5 nieruchoma, czeka, 0,5–1,5 pierwszy sygnał — bez ruchu, oddech wstrzymany (ramiona nieruchome), 1,5–3,0 czeka, nadal wstrzymany oddech, 3,0–4,0 drugi sygnał — brwi ściągają się ku środkowi, jedno przełknięcie (ruch szyi, usta zamknięte), 4,5–5,0 sygnał urwany, krótki ton poczty głosowej — brwi opadają, usta zaciskają się, szczęka napięta, 5,0–6,0 bez ruchu, płytki wydech nosem, 6,0–7,5 LEWĄ ręką powoli opuszcza telefon od ucha w dół i kładzie dłoń z telefonem na lewym udzie (telefon u dolnej krawędzi kadru, ekran ciemny), powieki opadają o ułamek, 7,5–9,0 patrzy w ścianę po lewej, brwi nieruchome, usta zamknięte, ok. 8,5 jedno powolne mrugnięcie, 9,0–10,0 minimalne zaciśnięcie ust i ruch żuchwy, 10,0–11,0 nieruchoma, płytki oddech (w montażu: DISSOLVE do P4 na tej sekundzie, PT-2).
- **Dźwięk (na zmierzone klatki / z planu):** sygnał 1 ok. 0,5–1,5, sygnał 2 ok. 3,0–4,0, urwanie i ton poczty głosowej ok. 4,5–5,0 (dźwięk z głośnika telefonu, przytłumiony), cisza pokoju do końca, ciche stuknięcie/szelest, gdy dłoń z telefonem dotyka uda — na zmierzoną klatkę (ok. 7,5 s), bez westchnienia na głos, bez muzyki (muzyka P4 dopiero po dissolve, DZW L32).
- **Koniec:** siedzi w profilu, patrzy w ścianę po lewej, telefon w lewej dłoni na lewym udzie [F1 r2: lewa ręka — A0.3 pkt 2], ekran ciemny, drzwi zamknięte.

<a id="blok2"></a>

## S13 · Oslo, kradzież badań · 01:35,333–02:53,333

**Muzyka w sekundach sceny** 48,500–49,700 · 50% amplitudy

### Akcja i dialog PL

```text
INT. GABINET W OSLO / MIESZKANIE W OSLO -- PRZESZŁOŚĆ
(VERA MA OKOŁO 52 LATA)

  Napis dyskretny w rogu (po angielsku, ECHO-152): "OSLO. 12 YEARS AGO"
  Vera w Norwegii -- wróciła do swojego języka, swojego miasta.
  Ale nie do siebie.

Gabinet na uniwersytecie w Oslo. Vera przy laptopie.
Ktoś przysłał jej link. Otwiera.

Strona czasopisma naukowego. Artykuł.
Tytuł: "Selektywna kaskada odpornościowa przy sekwencji
chromosomu Y -- nowy mechanizm i implikacje kliniczne."
Autor: prof. Marek Dąbrowski, Uniwersytet Warszawski.

Vera czyta. Zaczyna od tytułu. Czyta każde zdanie.
Jej twarz -- nic. Absolutnie nic.

Czyta dalej. Metodologia. Wyniki. Dyskusja.
To są jej wyniki. Jej metodologia. Jej pięć lat pracy
przed wyjazdem i trzynaście lat przed tym.

W przypisach, drobnym drukiem, na stronie czternastej:
"Dane wstępne: V. Strand (materiały niepublikowane)."

Vera zatrzymuje się na tym przypisie. Czyta go trzy razy.

Zamyka laptopa.

Siedzi w ciszy przez bardzo długą chwilę.

Potem wstaje. Podchodzi do okna.
Oslo w deszczu. Jej miasto. Jej okno.

  VERA (do siebie, bardzo cicho)
  To było moje.

Jedno zdanie.

Stoi przy oknie. Deszcz pada.

Cięcie. Laboratorium. Noc.

Vera przy stanowisku. Nie projekt, który finansuje uczelnia.
Coś osobnego, nocnego, skrywanego.

Na ekranie: sekwencja. Znana jej na pamięć.
Chromosom Y. Kaskada odpornościowa.

Vera zaczyna wpisywać zmiany. Nie terapeutyczne.
Coś innego. Coś czego nikt nie zlecił.

Na tablicy obok: napis. Właśnie go napisała.
Jedno słowo: "Adam."

Kamera zostaje na tym słowie.

Koniec bloku przeszłości.
```

### Geografia i osie

**Gabinet na uniwersytecie w Oslo (M18), dzień.** Patrząc z `glowny` (kamera przy drzwiach, na wprost ściany okiennej): w
ścianie na wprost DUŻE okno (cztery szyby, szare zasłony po bokach), za szybą deszcz, dachy miasta, wzgórza i ceglana wieża.
Pod oknem, w poprzek pokoju, drewniane biurko: na nim OTWARTY ciemnoszary laptop (ekranem do pokoju, tzn. do siedzącej),
termos, kubki z ołówkami, kilka książek, z lewej lampa z abażurem, pod lewym końcem szafka na kółkach, pod prawym szuflady.
Przed biurkiem (od strony pokoju) szare obrotowe krzesło biurowe na kółkach, z podłokietnikami, na szarym dywanie. Prawy koniec
biurka kończy się przed prawą częścią okna: tam przy ścianie żeliwny KALORYFER pod oknem i **wolna podłoga ok. 1 m** (tu Vera
staje przy oknie w UJ15-10…13). Dalej w prawo: niski regał z czajniczkiem i rośliną, wysoki regał z książkami, przed nimi
szary fotel z drewnianymi poręczami i okrągły stolik z filiżanką (prawy pierwszy plan `glowny`). Lewa (zachodnia) ściana:
wysokie regały z książkami. Drzwi: w lewym (południowo-zachodnim) rogu, od strony korytarza, wg `widok_S` drewniane, klamka
po PRAWEJ krawędzi skrzydła, zawiasy po lewej, obok wieszak stojący z płaszczem i tablica korkowa. Drzwi ZAMKNIĘTE przez całą
sekwencję (sek. 0). **Wolna droga do okna:** od krzesła przed środkiem biurka w prawo po dywanie, wzdłuż przodu biurka, między
biurkiem a fotelem (fotel ok. 1,2 m od biurka — do sprawdzenia na poprawionej referencji, sek. 5), do kaloryfera.

Ustawienia kamery w gabinecie (stałe oznaczenia w kartach):
- **A — z boku biurka:** kamera przy ścianie okiennej po wschodniej stronie, patrzy na zachód wzdłuż biurka. Okno przy PRAWEJ
  krawędzi kadru (widziane z boku: zasłona, krople na szybie), Vera przy biurku w profilu, patrzy w PRAWO na laptopa, w tle
  (lewa część kadru) regały zachodniej ściany i zamknięte drzwi w rogu, nieostre. Brak takiego widoku w referencjach →
  Seedream (sek. 5, pkt 2).
- **B — od strony okna, na wprost twarzy:** kamera przy oknie, na prawo od laptopa (patrząc od Very — po jej lewej stronie),
  patrzy na nią, Vera w LEWEJ połowie kadru, w 3/4, patrzy w PRAWO na ekran tuż za prawą krawędzią kadru, tło: ściana z
  drzwiami jak na `widok_S` (zamknięte drzwi, wieszak z płaszczem, tablica korkowa), nieostre.
- **C — ogólny od drzwi:** `glowny` po poprawie (drzwi zamknięte, bez skrzydła na pierwszym planie). Vera przy biurku plecami
  do kamery, okno w głębi, przejście do okna z LEWEJ w PRAWO.
- **D — wzdłuż ściany okiennej, przy oknie:** ten sam kierunek co A (na zachód), kamera bliżej, na wysokości twarzy stojącej;
  okno przy PRAWEJ krawędzi, Vera w profilu/3/4 patrzy w PRAWO przez szybę, w tle nieostre biurko i regały.

**Laboratorium nocne w Oslo (M19), noc.** Patrząc z `glowny`: na tylnej ścianie poziome okno z nocnym miastem (światła w
oknach budynków), pod nim duża BIAŁA TABLICA (pusta), obok niej plakat z nieczytelnym tekstem. Z lewej wyspa laboratoryjna z
mikroskopami, statywami i probówkami, za nią regał ze szkłem. Środek-prawo: stanowisko w kształcie L — mikroskop, lampa robocza
z ciepłym światłem (jedyne ciepłe światło), statyw z probówkami, urządzenia, MONITOR z klawiaturą i myszą, butelka z niebieską
zakrętką, nad stanowiskiem półki z butelkami. Prawa krawędź: filar z piktogramem kolb (bez tekstu) i ciemne przejście.
Pierwszy plan: zlew i butelki, nieostre. **Tablica stoi na LEWO od stanowiska** (ok. 2 m). Przy stanowisku brak krzesła —
taboret do dodania (sek. 5). Vera nie chodzi w laboratorium, siedzi przez UJ15-14…17.

**Oś akcji P4:** Vera zawsze po LEWEJ stronie kadru (lub w lewej połowie) i patrzy w PRAWO — na laptopa (gabinet), na okno
(UJ15-12), na monitor (laboratorium). Przejście do okna: z LEWEJ w PRAWO. W ujęciach od tyłu (C) Vera jest plecami do kamery.

**Barwa:** gabinet — dzień, chłodne, nordyckie, stalowo-szare światło z okna (BEAT L14), lekko wyblakłe jak inne bloki
przeszłości, laboratorium — noc, ciemność, granatowe cienie, jedna ciepła lampa robocza i zimna, niebieskawa poświata ekranu
(BEAT L14). Każdy prompt zawiera barwę swojego miejsca.

### Kolejność cięć

#### [UJ15-01](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_P4.md#L140) · 01:35,333–01:39,333 · 4,000 s

Vera otwiera link (bez mowy)

**IN–OUT** 0,000–4,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan średni (od pasa), ustawienie A (sek. 1): Vera siedzi przy biurku, profil w PRAWO (`VERA_P4_52_profil_prawo`), w lewej połowie kadru, laptop przed nią po prawej, okno przy prawej krawędzi z kroplami deszczu, w tle regały i zamknięte drzwi, nieostre. Kamera statyczna. Referencja miejsca: poprawiony widok A (sek. 5, pkt 2).
- **Start:** siedzi na krześle wsuniętym do biurka, laptop otwarty, ekran świeci (z boku widać tylko poświatę), PRAWA dłoń na touchpadzie, LEWA płasko na blacie obok laptopa.
- **Sekunda po sekundzie:** 0–2,0 patrzy w ekran, nieruchoma, oddycha spokojnie, 2,0–2,5 palec wskazujący PRAWEJ dłoni stuka raz w touchpad (otwiera link), 2,5–3,0 lekko unosi brodę, wzrok przesuwa się ku górze ekranu (strona się ładuje), 3,0–4,0 brwi zsuwają się o ułamek, zaczyna czytać.
- **Napis** „OSLO. 12 YEARS AGO” tylko w montażu, 0,5–4,5 s, lewy dolny róg, `narzedzia/napis_czasu.sh` (dawniej „OSLO. DWA LATA PO WYJEŹDZIE Z WARSZAWY.”, od 0 s, ok. 3 s) [ECHO-151, ECHO-152].
- **Dźwięk:** klik touchpada na zmierzoną klatkę stuknięcia (ok. 2,2 s), tło: cisza pokoju + bardzo cichy deszcz za szybą, bez buczenia (kontrola pasma < 200 Hz), muzyki brak.
- **Koniec:** siedzi, prawa dłoń na touchpadzie, patrzy w ekran.

#### [UJ15-02](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_P4.md#L156) · 01:39,333–01:43,333 · 4,000 s

ekran: tytuł i autor artykułu (bez postaci)

**IN–OUT** 0,000–4,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Obraz:** zbliżenie ekranu laptopa z punktu widzenia Very, lekko z góry, ramka ekranu i fragment klawiatury u dołu nieostre. Baza: statyczny obraz Seedream z PUSTYM jasnym ekranem (sek. 5, pkt 5).
- **Treść w montażu (kanon PL dosłownie):** u góry neutralny pasek strony czasopisma BEZ nazwy i logo (nazwy czasopisma scenariusz nie podaje), tytuł „Selektywna kaskada odpornościowa przy sekwencji chromosomu Y -- nowy mechanizm i implikacje kliniczne.”, pod nim „prof. Marek Dąbrowski, Uniwersytet Warszawski.”, niżej szare, nieczytelne linie tekstu.
- **Sekunda po sekundzie:** 0–4,0 kadr stoi, tytuł i autor widoczne cały czas (plan: 4–7 tytuł, 7–8 autor — oko widza czyta w tej kolejności), bez kursora.
- **Dźwięk:** cisza pokoju, cichy deszcz.

#### [UJ15-03](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_P4.md#L167) · 01:43,333–01:47,333 · 4,000 s

Vera czyta, twarz „nic” (bez mowy)

**IN–OUT** 0,000–4,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** zbliżenie (głowa i ramiona), ustawienie B: Vera w lewej połowie kadru, 3/4, patrzy w PRAWO na ekran tuż za prawą krawędzią kadru (`_3_4_prawo`), twarz w chłodnym świetle z okna i lekkiej poświacie ekranu, tło: ściana z zamkniętymi drzwiami, wieszak z płaszczem (`widok_S`), nieostre. Kamera statyczna. Laptopa nie widać.
- **Start:** = koniec UJ15-01 (siedzi, patrzy w ekran).
- **Sekunda po sekundzie:** 0–1,0 oczy przesuwają się po jednej linii od lewej do prawej i wracają na początek następnej, 1,0–4,0 kolejne linie w tym samym rytmie, jedno mrugnięcie ok. 2,5 s, brwi równe, usta zamknięte, szczęka rozluźniona, twarz bez wyrazu („Jej twarz -- nic. Absolutnie nic.”).
- **Dźwięk:** cisza, oddech ledwie słyszalny (opcjonalnie).
- **Koniec:** patrzy w prawo na ekran, twarz bez zmian.

#### [UJ15-04](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_P4.md#L179) · 01:47,333–01:50,333 · 3,000 s

ekran: Metodologia, Wyniki, Dyskusja (bez postaci)

**IN–OUT** 0,000–3,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Obraz:** ta sama baza co UJ15-02 (ten sam ekran).
- **Treść w montażu:** strona przewija się w górę płynnie przez cały czas: 0–1,0 nagłówek „Metodologia”, 1,0–2,0 „Wyniki”, 2,0–3,0 „Dyskusja”, akapity jako szare nieczytelne linie.
- **Dźwięk:** ciche przewijanie (opcjonalnie), cisza.

#### [UJ15-05](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_P4.md#L185) · 01:50,333–01:53,333 · 3,000 s

rozpoznanie własnych wyników (bez mowy)

**IN–OUT** 0,500–3,500 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** zbliżenie CIAŚNIEJSZE niż UJ15-03 (sama twarz, od podbródka do czoła), ten sam kierunek (B), patrzy w PRAWO. Kamera statyczna.
- **Start:** patrzy w ekran, oczy czytają.
- **Sekunda po sekundzie:** 0–1,5 oczy przesuwają się po linii, 1,5 oczy zatrzymują się w jednym punkcie (rozpoznanie), 1,5–3,0 wzrok nieruchomy, brwi bez zmian, ledwie widoczne zaciśnięcie kącika ust, ok. 2,5 przełknięcie śliny, 3,0–4,0 bez ruchu. Usta zamknięte cały klip.
- **Montaż:** 3 s (np. 0,5–3,5).
- **Dźwięk:** cisza, tu ewentualnie wchodzi muzyka montażowa (Q-09 planu, nie w klipie).

#### [UJ15-06](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_P4.md#L196) · 01:53,333–01:57,333 · 4,000 s

ekran: przypis na stronie czternastej (bez postaci)

**IN–OUT** 0,000–4,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Obraz:** ta sama baza ekranu (UJ15-02).
- **Treść w montażu:** dół strony, stopka z numerem strony „14”, nad nią drobnym drukiem przypis „Dane wstępne: V. Strand (materiały niepublikowane).” (SCEN L889, brzmienie do decyzji Q-03 planu).
- **Sekunda po sekundzie:** 0–4,0 powolne przybliżenie w montażu (ok. 100 % → 115 %) na wiersz przypisu, od 1,5 s przypis w środku kadru i czytelny do końca.
- **Dźwięk:** cisza.

#### [UJ15-07](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_P4.md#L204) · 01:57,333–02:03,333 · 6,000 s

trzy czytania przypisu (bez mowy)

**IN–OUT** 0,000–6,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** detal oczu (pas od brwi do nasady nosa, kadr szeroki poziomy), ustawienie B, patrzy w PRAWO. Kamera statyczna.
- **Start:** patrzy w ekran, wzrok nisko (dół strony).
- **Sekunda po sekundzie:** 0–2,0 pierwsze czytanie: oczy przesuwają się krótkim odcinkiem od lewej do prawej, skok z powrotem na początek, 2,0–4,0 drugie czytanie, ok. 3,0 jedno mrugnięcie, 4,0–6,0 trzecie czytanie, WOLNIEJ, na końcu oczy zatrzymują się i nie ruszają, brwi nieruchome cały klip.
- **Dźwięk:** cisza, wstrzymany oddech (opcjonalnie, 4,0–5,0).
- **Koniec:** oczy nieruchome na jednym punkcie.

#### [UJ15-08](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_P4.md#L214) · 02:03,333–02:06,333 · 3,000 s

Vera zamyka laptopa (bez mowy)

**IN–OUT** 0,500–3,500 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan średni, ustawienie A (jak UJ15-01), Vera w profilu w PRAWO, laptop przed nią. Kamera statyczna.
- **Start:** siedzi, laptop otwarty, PRAWA dłoń na touchpadzie, LEWA na blacie.
- **Sekunda po sekundzie:** 0–1,0 PRAWA dłoń przesuwa się z touchpada na górną krawędź pokrywy, 1,0–2,0 jednym spokojnym ruchem zamyka pokrywę ku sobie i w dół — pokrywa domknięta w 2,0, 2,0–4,0 dłoń zostaje płasko na zamkniętej pokrywie, wzrok na pokrywie, bez ruchu.
- **Dźwięk:** domknięcie pokrywy na zmierzoną klatkę domknięcia (ok. 2,0 s), muzyka montażowa (jeśli Q-09 A) wygasa na tym dźwięku.
- **Montaż:** 3 s (np. 0,5–3,5).
- **Koniec:** laptop zamknięty, prawa dłoń na pokrywie.

#### [UJ15-09](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_P4.md#L226) · 02:06,333–02:15,333 · 9,000 s

bardzo długa chwila ciszy (bez mowy)

**IN–OUT** 0,000–9,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan średni (od pasa), ustawienie B (od strony okna, na wprost twarzy, 3/4), Vera w lewej połowie kadru, zamknięty laptop przy dolnej krawędzi kadru, nieostry, tło: ściana z zamkniętymi drzwiami. Kamera statyczna, BEZ ruchu.
- **Start:** = koniec UJ15-08 (prawa dłoń na zamkniętej pokrywie).
- **Sekunda po sekundzie:** 0–1,5 PRAWA dłoń powoli zsuwa się z pokrywy i kładzie płasko na blacie obok, 1,5–9,0 siedzi nieruchomo, wzrok w pusty punkt na blacie, mrugnięcia ok. 3,5 i 7,0 s, oddech widoczny w ramionach (ok. co 4 s), nic innego się nie rusza.
- **Dźwięk:** cisza pokoju, deszcz bardzo cicho, muzyki brak.
- **Koniec:** obie dłonie na blacie, patrzy w dół.

#### [UJ15-10](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_P4.md#L237) · 02:15,333–02:20,333 · 5,000 s

wstaje i podchodzi do okna (bez mowy)

**IN–OUT** 0,500–5,500 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan ogólny, ustawienie C (`glowny` po poprawie: drzwi zamknięte, poza kadrem). Vera widoczna od tyłu / 3/4 z tyłu (`_tyl`, `_sylwetka`). Kamera STATYCZNA.
- **Sekunda po sekundzie:** 0–1,0 siedzi, oddech, 1,0–2,0 opiera obie dłonie o krawędź blatu i odpycha się — krzesło na kółkach odjeżdża ok. 0,5 m do tyłu po dywanie, 2,0–2,8 wstaje, 2,8–3,3 obraca się w prawo i PRAWĄ ręką odsuwa oparcie krzesła na bok (krzesło zostaje po jej lewej), 3,3–5,2 idzie spokojnie (nie biegnie) 3–4 krokami w PRAWO wzdłuż przodu biurka po wolnej podłodze między biurkiem a fotelem, fotela nie dotyka, 5,2–6,0 staje przed prawą częścią okna, twarzą do szyby, ręce opuszczone.
- **Montaż:** 5 s (np. 1,0–6,0 albo 0,5–5,5 — do wyboru po obejrzeniu).
- **Dźwięk:** kółka krzesła 1,0–2,0 (moment z klatek), kroków NIE dodajemy (spokojny chód, płaskie buty — decyzja właściciela z sc. 2), deszcz o szybę narasta od 3,3, bez buczenia.
- **Koniec:** = ostatnia klatka.

#### [UJ15-11](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_P4.md#L257) · 02:20,333–02:23,333 · 3,000 s

Oslo w deszczu za szybą (bez postaci)

**IN–OUT** 0,500–3,500 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** punkt widzenia Very przez szybę: na pierwszym planie ostre krople spływające po szkle, za nimi nieostre dachy, wzgórza i ceglana wieża jak w oknie `glowny`. Kamera statyczna. Referencja: wycinek okna z `M18…glowny` (sek. 5, pkt 6).
- **Sekunda po sekundzie:** 0–4,0 krople spływają, deszcz pada równo, nic więcej się nie dzieje.
- **Dźwięk:** deszcz o szybę, daleki szum miasta (bez buczenia).
- **Montaż:** 3 s.

#### [UJ15-12](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_P4.md#L265) · 02:23,333–02:27,333 · 4,000 s

„To było moje.” (okno Very)

**IN–OUT** 0,500–4,500 · **Usta w klipie** 1,000–2,200 · **Mowa w scenie** 48,500–49,700

- **Kadr:** plan zbliżony (głowa i ramiona), ustawienie D: Vera w lewej połowie kadru, profil / 3/4 w PRAWO (`_profil_prawo`, `_3_4_prawo`), patrzy przez szybę, prawą krawędź kadru zajmuje okno z kroplami deszczu, tło: nieostre biurko i regały. Kamera statyczna. Referencja miejsca: widok A/D (sek. 5, pkt 2).
- **Start:** = koniec UJ15-10 (stoi przed oknem, ręce opuszczone — poza kadrem).
- **Sekunda po sekundzie:** 0–1,0 patrzy w deszcz, nieruchoma, krótki wdech nosem ok. 0,6, 1,00–2,20 **szepcze jedno zdanie** do siebie, wargi ledwie się rozchylają, wzrok zostaje na mieście, 2,2–3,5 usta zamknięte, powolny wydech nosem, powieki opadają o ułamek, 3,5–5,0 bez ruchu, patrzy dalej. (ECHO-359: wydech i cisza przesunięte o ok. 0,5 s względem wersji „Moje.” — 1,7–3,0 / 3,0–5,0, wdech ok. 0,6 przed oknem bez zmiany.)
- **Napis** „To było moje.” — brak: Vera mówi po polsku (ECHO-319, było: napis w montażu, plan sek. 6.3).
- **Montaż:** plan 4 s — np. 0–4,0 (1,0 s przed zdaniem, 1,8 s ciszy po nim, plan zakładał 1,5 / 1,5 — przesunięcie granic bez kosztów).
- **Dźwięk:** deszcz o szybę, szept bez pogłosu.
- **Koniec:** stoi przy oknie, patrzy w prawo.

#### [UJ15-13](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_P4.md#L284) · 02:27,333–02:32,333 · 5,000 s

stoi przy oknie, deszcz pada (bez mowy)

**IN–OUT** 0,000–5,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan ogólny, ustawienie C (`glowny` po poprawie), Vera od tyłu przed prawą częścią okna, sylwetka na tle szarego światła, puste odsunięte krzesło przy biurku z lewej. Kamera statyczna. Pierwsza klatka = ostatnia klatka UJ15-10 (ta sama geografia, bez kosztu dodatkowego obrazu).
- **Start:** stoi przed oknem, ręce opuszczone, plecami do kamery.
- **Sekunda po sekundzie:** 0–5,0 stoi nieruchomo, ok. 1,5 i 4,0 ramiona unoszą się i opadają z oddechem, krople spływają po szybie, deszcz pada.
- **Dźwięk:** deszcz o szybę, urywa się twardo na cięciu do UJ15-14 („Cięcie. Laboratorium. Noc.”, SCEN L907).
- **Koniec:** jak start.

#### [UJ15-14](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_P4.md#L295) · 02:32,333–02:36,333 · 4,000 s

laboratorium nocą, Vera przy stanowisku (bez mowy)

**IN–OUT** 0,000–4,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan średni (od pasa), z boku: Vera siedzi na taborecie w lewej połowie kadru, profil w PRAWO (`_profil_prawo`), monitor po prawej, ekranem do niej (widzimy go z boku, tylko poświata), klawiatura przed nią, lampa robocza z ciepłym światłem, tło: półki z butelkami, nieostre, ciemność. Tablica POZA kadrem (z lewej, za kamerą). Bardzo wolny najazd (do ok. 10 %), plan średni do końca. Referencja: `M19…glowny` + pierwsza klatka z Seedream (sek. 5, pkt 4).
- **Start:** siedzi, obie dłonie na krawędzi blatu przed klawiaturą, patrzy w monitor.
- **Sekunda po sekundzie:** 0–2,0 bez ruchu, wzrok w ekranie, 2,0–4,0 pochyla się lekko ku ekranowi, brwi lekko zsunięte, dłonie zostają na krawędzi blatu.
- **Dźwięk:** cisza laboratorium, bez szumu wentylacji i bez buczenia, deszczu brak.
- **Koniec:** pochylona ku ekranowi, dłonie przy klawiaturze.

#### [UJ15-15](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_P4.md#L308) · 02:36,333–02:41,333 · 5,000 s

ekran stanowiska: sekwencja (bez postaci)

**IN–OUT** 0,000–5,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Obraz:** zbliżenie monitora stanowiska nocą (ramka monitora widoczna, ekran ok. 80 % kadru), w kącie ciepłe światło lampy. Baza: statyczny obraz Seedream z pustym, świecącym ekranem (sek. 5, pkt 5).
- **Treść w montażu:** kolorowe pasy sekwencji genetycznej BEZ liter i cyfr (Q-08 planu, stan „nieczytelny”), 0–3,0 obraz stoi, 3,0–5,0 sekwencja delikatnie przewija się w poziomie.
- **Dźwięk:** cisza, klawiatury jeszcze nie słychać.

#### [UJ15-16](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_P4.md#L315) · 02:41,333–02:45,333 · 4,000 s

dłonie wpisują zmiany (bez mowy)

**IN–OUT** 0,000–4,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** detal dłoni na klawiaturze, z boku i lekko od przodu, podwinięte szare rękawy, BEZ pierścionków i zegarka, ekran nieostry w tle (tylko poświata), ciepłe światło lampy z boku. Kamera statyczna. Twarz poza kadrem.
- **Start:** obie dłonie nad klawiaturą (ciągłość z UJ15-14: dłonie z krawędzi blatu przesunięte na klawisze).
- **Sekunda po sekundzie:** 0–0,5 palce nad klawiszami, 0,5–1,8 pierwsza seria pisania obiema dłońmi, pewnie, bez wahania, 1,8–2,4 pauza, palce nieruchomo nad klawiszami, 2,4–3,6 druga seria, ok. 3,6 jedno mocniejsze uderzenie palcem wskazującym PRAWEJ dłoni w klawisz po prawej stronie klawiatury, 3,6–4,0 palce nieruchomo.
- **Dźwięk:** klawiatura nakładana na zmierzone uderzenia (seria 1, seria 2, mocny klawisz) — jedyny dźwięk (DZW L32).
- **Koniec:** dłonie na klawiaturze, nieruchome.

#### [UJ15-17](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_P4.md#L326) · 02:45,333–02:48,333 · 3,000 s

twarz skupiona, zimna (bez mowy)

**IN–OUT** 0,500–3,500 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** zbliżenie twarzy, kamera obok monitora (od strony ekranu), Vera w lewej połowie kadru, 3/4, patrzy w PRAWO na monitor tuż za prawą krawędzią (`_3_4_prawo`), twarz w zimnej niebieskawej poświacie ekranu, ciepły refleks lampy z boku, tło ciemne, nieostre, BEZ tablicy. Kamera statyczna.
- **Start:** patrzy w ekran, ramiona lekko poruszają się (pisze poza kadrem).
- **Sekunda po sekundzie:** 0–2,5 wzrok utkwiony w ekranie, oczy krótko przesuwają się po wpisywanej linii, ramiona minimalnie pracują (pisanie poza kadrem), ok. 2,0 jedno mrugnięcie, 2,5–4,0 ramiona nieruchome, szczęka napięta, wzrok bez ruchu. Usta zamknięte cały klip.
- **Dźwięk:** klawiatura do momentu zatrzymania ramion (ok. 2,5, z klatek), potem cisza.
- **Montaż:** 3 s (np. 0,5–3,5).

#### [UJ15-18](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_P4.md#L338) · 02:48,333–02:53,333 · 5,000 s

tablica z jednym słowem (bez postaci)

**IN–OUT** 0,000–5,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Obraz:** zbliżenie fragmentu białej tablicy w ciemnym laboratorium, oświetlonej poświatą nocnego miasta z okna nad nią i słabym ciepłym światłem lampy z boku (z prawej). Baza: statyczny obraz Seedream pustej tablicy (sek. 5, pkt 5). Kamera stoi („Kamera zostaje na tym słowie.”).
- **Treść w montażu:** jedno słowo „Adam.” (z kropką, SCEN L919), odręczne, ciemnym markerem, na środku kadru, od 0 s (słowo „właśnie napisane”, nie pisane — Q-07 planu, stan A).
- **Sekunda po sekundzie:** 0–5,0 kadr stoi, nic się nie rusza.
- **Dźwięk:** cisza, brak muzyki. Wyjście: cięcie do S13 w Oslo.

<a id="blok3"></a>

## S14 · Pokój Karoliny · 02:53,333–03:43,333

**Muzyka w sekundach sceny** 13,500–15,930 · 50% amplitudy

### Akcja i dialog PL

```text
INT. POKÓJ KAROLINY -- POPOŁUDNIE
T−5

  Cisza. Bez muzyki.

Karolina siedzi na podłodze pod oknem.
Telefon na kolanie, ekran ku górze.

Ostatnia wiadomość od Michała: "Gorączka trochę spada.
Nie martw się." Godzina: wczoraj, wieczór.
Po wczoraj: nic.

Karolina wychodzi do galerii połączeń. Naciska jego numer.
Automat: "Numer jest chwilowo niedostępny."

Rozłącza. Siedzi.

Na krześle w kącie pokoju -- zostawiony sweter.
Jasnożółty. Z dinozaurem w okularach.

Karolina patrzy na niego przez długi czas.

Wstaje. Podchodzi. Bierze sweter w dwie ręce.
Nie zakłada. Tylko trzyma.

Siada z powrotem na podłodze.
Sweter w ramionach. Okno. Niebo. Cisza.
```

### Geografia i osie

**Pokój Karoliny (M16).** Z obrazów `M16_POKOJ_KAROLINY_glowny` i `_widok_N/S/W` (wszystkie zrobione od drzwi — różnią się
tylko lekko kątem): **ściana z oknem** na wprost drzwi. Okno szerokie, trzyskrzydłowe, z szerokim drewnianym parapetem
(na parapecie: roślina w doniczce po lewej, mała biała świeczka/słoik i niebieska butelka po prawej), za oknem drzewa i
dachy domów (czerwony dach), niebo z chmurami. **Pod oknem biały kaloryfer** na całej szerokości od regału prawie do
stolika. **Lewa ściana** (od drzwi): wysoki drewniany regał z książkami stoi tuż przy lewej krawędzi okna, przy jego
podstawie, pod lewym końcem okna, ciemna doniczka z rośliną na podłodze. **Prawy róg przy oknie:** zielony fotel w liście
(tapicerowany), siedziskiem do środka pokoju, tuż na lewo od fotela, przed prawym końcem kaloryfera, **okrągły drewniany
stolik** (książki, roślina, biały kubek), za fotelem stojąca lampa. **Prawa ściana:** biurko z lampką i laptopem
(ekran ciemny, bez tekstu), brązowe krzesło obrotowe, dalej łóżko z białą pościelą (przy drzwiach). Na ścianach obrazki
z pejzażami i girlanda małych lampek nad oknem. Podłoga: jasne deski, na środku **jasny, puszysty dywan** (wolna podłoga
między oknem, fotelem, biurkiem a regałem). Plamy słońca z okna na dywanie (popołudnie).

**Drzwi pokoju:** w ścianie naprzeciw okna, klamka po prawej stronie skrzydła (od środka pokoju), otwierają się do środka.
W tej sekwencji **zamknięte cały czas i poza kadrem** — nikt nie wchodzi ani nie wychodzi.

**Miejsce Karoliny (stałe):** siedzi na podłodze pod LEWĄ częścią okna, plecami o kaloryfer/ścianę, między doniczką przy
regale (z jej prawej, patrząc od pokoju — z lewej w kadrze) a okrągłym stolikiem, kolana podciągnięte, twarzą do
pokoju. **Fotel ze swetrem** ok. 2 m od niej, w prawym rogu.

**Wolna droga (UJ17-07):** z miejsca pod oknem jeden krok w przód (od ściany) na dywan → w prawo kadru (jej lewa strona) po dywanie, przed
stolikiem od strony pokoju (NIE między stolikiem a kaloryferem) → staje na skraju dywanu przodem do fotela, ok. 0,5 m przed
nim. Bez przeszkód, telefon zostaje przy ścianie z jej prawej strony (w kadrze z lewej, od strony doniczki), poza drogą.

**Oś akcji sceny 10:** Karolina zawsze po LEWEJ stronie kadru (pod oknem), fotel ze swetrem po PRAWEJ. W zbliżeniach
Karolina w 3/4 patrzy w PRAWO (na fotel poza kadrem), okno nad nią i za nią. Kamera zawsze po stronie pokoju (dywanu),
nigdy za oknem ani od strony okna w stronę drzwi (drzwi nie mogą wejść w kadr).

**Barwa:** ciepłe światło dzienne popołudnia, ale o kilka stopni chłodniejsze i bardziej przygaszone niż w referencji
(NOTA L12 „Ciepło barw opada o kilka stopni”), plamy słońca miękkie, girlanda lampek może świecić słabo. Każdy prompt.
Bez muzyki (SCEN L979).

### Kolejność cięć

#### [UJ17-01](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena10.md#L122) · 02:53,333–02:57,333 · 4,000 s

Karolina siedzi pod oknem, telefon na kolanie (bez mowy)

**IN–OUT** 0,000–4,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan pełny Karoliny siedzącej (cała sylwetka), kamera NISKO na dywanie, na wysokości jej oczu, ok. 2,5 m od niej, na wprost lewej części ściany z oknem (referencja: nowy widok z wnętrza bez futryny, sek. 5 krok 1, pomocniczo `M16…glowny`). W kadrze: z lewej skraj regału i doniczka, środek — ona pod oknem, z prawej skraj okrągłego stolika. **Fotel NIE w kadrze** (sweter nie może być widoczny przed UJ17-05). Kamera statyczna.
- **Start:** siedzi na podłodze plecami o kaloryfer, kolana podciągnięte, ciało lekko zwrócone w prawo kadru, głowa pochylona, telefon leży na prawym kolanie ekranem w górę, ekran świeci (bez liter), prawa dłoń przy telefonie, lewa oparta o podłogę.
- **Sekunda po sekundzie:** 0–2,0 patrzy w dół na ekran, brwi lekko ściągnięte, oddech płytki (ramiona ledwo się unoszą), ok. 2,0 jedno wolne mrugnięcie, 2,0–4,0 bez zmian, jeden cichy wdech i wydech. Nic więcej się nie dzieje.
- **Dźwięk:** cisza pokoju + bardzo odległy ambient dzielnicy (bez buczenia, kontrola pasma < 200 Hz), bez muzyki.
- **Koniec:** jak start (telefon na kolanie, wzrok na ekranie).

#### [UJ17-02](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena10.md#L137) · 02:57,333–03:02,333 · 5,000 s

ekran telefonu: ostatnia wiadomość, potem nic (bez mowy)

**IN–OUT** 0,000–5,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** zbliżenie telefonu z góry (z perspektywy Karoliny), leży nieruchomo na jej prawym kolanie, w kadrze tylko telefon, skraj kolana w jasnych spodniach i skraj oliwkowego rękawa, bez twarzy. Kamera statyczna.
- **Sekunda po sekundzie (montaż):** 0–3,2 widać dymek z wiadomością i znacznik pod nim (czas czytania 8 słów), 3,2–5,0 kadr trzyma pustkę czatu pod wiadomością — nic nowego się nie pojawia (Z07).
- **Dźwięk:** jak UJ17-01, wiadomość nie jest czytana na głos.
- **Koniec:** telefon na kolanie, ekran z wiadomością.

#### [UJ17-03](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena10.md#L152) · 03:02,333–03:05,333 · 3,000 s

kciuk wychodzi z czatu i naciska jego numer (bez mowy)

**IN–OUT** 0,500–3,500 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** zbliżenie prawej dłoni z telefonem, z góry pod kątem ok. 45°, kamera statyczna, ostrość na kciuku, ekran NIEOSTRY (tylko jasne pasy listy, bez liter). Bez twarzy.
- **Start:** Karolina trzyma telefon w PRAWEJ ręce (uniosła go z kolana — telefon nad kolanem), kciuk prawej nad ekranem.
- **Sekunda po sekundzie:** 0–0,5 kciuk spoczywa, 0,5–1,3 kciuk przesuwa po ekranie w górę/w bok (wyjście z czatu, obraz ekranu zmienia się na nieostrą listę jasnych pasów), 1,3–2,3 kciuk przesuwa się do górnej pozycji listy, ok. 2,3–2,5 kciuk zawisa na ułamek sekundy, 2,6 naciska (jedno stuknięcie), 2,7–4,0 kciuk zostaje na ekranie, palce mocno trzymają telefon.
- **Dźwięk:** cichy dotyk ekranu na zmierzone klatki przesunięcia i naciśnięcia (ok. 0,5 i 2,6 s).
- **Koniec:** telefon w prawej ręce, połączenie wybrane.

#### [UJ17-04](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena10.md#L164) · 03:05,333–03:11,333 · 6,000 s

„Numer jest chwilowo niedostępny.” (głos automatu; Karolina milczy)

**IN–OUT** 0,000–6,000 · **Usta w klipie** brak · **Mowa w scenie** 13,500–15,930

- **Kadr:** plan zbliżony Karoliny (głowa i ramiona), kamera na wysokości jej oczu, lekko z lewej, ona w 3/4 zwrócona w PRAWO kadru (ref. `KAROLINA_19_3_4_prawo`), tło: kaloryfer i dolna część okna za nią, nieostre. Kamera statyczna.
- **Start:** siedzi pod oknem, telefon w PRAWEJ ręce na wysokości piersi (koniec UJ17-03).
- **Sekunda po sekundzie:** 0–0,3 wdech, 0,3–1,3 unosi telefon PRAWĄ ręką do prawego ucha (przy zwrocie w prawo kadru to ucho od strony kamery — widać dłoń i telefon przy uchu, włosy odsunięte), brwi lekko uniesione, wzrok w dół w prawo, na punkt na podłodze, 1,3–1,5 nieruchomo, czeka, **1,50–3,93 z telefonu słychać automat** — ona słucha bez ruchu, na „niedostępny” (ok. 3,0–3,9) brwi opadają i ściągają się, usta zaciskają, jeden przełyk, 3,93–4,3 sekunda bezruchu, 4,3–5,0 opuszcza telefon przed siebie na wysokość piersi, kciuk prawej dłoni kończy połączenie (ekran gaśnie), 5,0–5,4 kładzie telefon na prawym kolanie, wolny wydech nosem, 5,4–7,0 siedzi, wzrok opada na podłogę, ramiona opadają o centymetr.
- **Dźwięk:** głos automatu z filtrem telefonicznym w miksie (pasmo ok. 300–3400 Hz, PROPOZYCJA planu 3E, bez nowego generowania), sygnału wywołania nie dodajemy (LK-11), cichy klik rozłączenia na zmierzoną klatkę (ok. 4,8 s).
- **Koniec:** siedzi, telefon na prawym kolanie, ekran czarny, wzrok na podłodze.

#### [UJ17-05](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena10.md#L183) · 03:11,333–03:15,333 · 4,000 s

fotel w rogu, na nim sweter (bez postaci)

**IN–OUT** 0,000–4,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan półśredni fotela z perspektywy siedzącej Karoliny: kamera NISKO (ok. 70 cm nad podłogą) pod lewą częścią okna, patrzy w prawo wzdłuż ściany z oknem na prawy róg, w kadrze: skraj kaloryfera i okrągły stolik na pierwszym planie z lewej (nieostre), fotel ze swetrem w środku-prawo, lampa stojąca za nim. Referencja: nowy widok POV (sek. 5, krok 2). Kamera statyczna.
- **Start = Koniec:** sweter przewieszony przez oparcie i siedzisko fotela, przód z dinozaurem na wierzchu, zwrócony w stronę kamery (jak na `M16…zero_day`, ale w świetle popołudnia).
- **Sekunda po sekundzie:** 0–4,0 nic się nie rusza, tylko światło z okna (lekkie drżenie cienia liści na fotelu, jeśli model je doda — dopuszczalne).
- **Dźwięk:** cisza + odległy ambient.

#### [UJ17-06](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena10.md#L196) · 03:15,333–03:21,333 · 6,000 s

Karolina patrzy na sweter „przez długi czas” (bez mowy)

**IN–OUT** 0,000–6,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** zbliżenie twarzy (INNY plan i kąt niż UJ17-04): kamera niżej i bardziej z boku, Karolina prawie w profilu, patrzy w PRAWO poza kadr (ref. `KAROLINA_19_profil_prawo` + `_3_4_prawo`), tło: parapet i szyba okna nad nią, nieostre, światło z okna na policzku. Kamera statyczna.
- **Start:** siedzi jak koniec UJ17-04, telefon na kolanie (poza kadrem), wzrok już przenosi się w prawo.
- **Sekunda po sekundzie:** 0–1,0 oczy zatrzymują się na punkcie poza kadrem z prawej (fotel), 1,0–6,0 wzrok nie schodzi: brwi minimalnie ściągnięte, usta lekko zaciśnięte, ok. 3,0 wolny przełyk, ok. 4,0 jedno wolne mrugnięcie, oddech wolny, bez westchnienia, głowa lekko przechylona w prawo.
- **Dźwięk:** cisza, oddech ledwo słyszalny (PROPOZYCJA planu, tylko jeśli nie brzmi sztucznie).
- **Koniec:** patrzy w prawo, nieruchoma.

#### [UJ17-07](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena10.md#L208) · 03:21,333–03:27,333 · 6,000 s

wstaje, odkłada telefon, podchodzi do fotela (bez mowy)

**IN–OUT** 0,000–6,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan pełny szeroki, kamera STATYCZNA na wysokości oczu stojącej osoby, od strony biurka/dywanu (nie od drzwi), na ścianę z oknem: z lewej regał, środek okno z kaloryferem i Karolina pod nim, z prawej stolik i fotel ze swetrem (referencja: nowy widok z wnętrza bez futryny, sek. 5 krok 1). Drzwi i łóżko poza kadrem.
- **Sekunda po sekundzie:** 0–0,5 siedzi, wdech, 0,5–1,5 PRAWĄ ręką bierze telefon z kolana i kładzie go na podłodze przy ścianie, z prawej strony, ekranem w dół lub w górę (czarny), 1,5–3,0 opiera LEWĄ dłoń o podłogę i powoli wstaje (najpierw na kolano, potem na nogi), bez pośpiechu, 3,0–3,6 robi jeden krok w przód, od ściany, na dywan, 3,6–5,2 skręca w prawo kadru (w swoją lewą) i idzie dwa–trzy spokojne kroki po dywanie, PRZED stolikiem (od strony pokoju), nie dotyka go, 5,2–6,0 staje ok. 0,5 m przed fotelem, przodem do niego, wstrzymuje oddech, ręce opuszczone.
- **Dźwięk:** stuk telefonu o podłogę (ok. 1,3 s, z klatek), szelest ubrania przy wstawaniu (1,5–3,0), kroków NIE dodajemy (dywan, spokojny chód), bez muzyki.
- **Koniec:** = ostatnia klatka.

#### [UJ17-08](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena10.md#L229) · 03:27,333–03:30,333 · 3,000 s

bierze sweter w dwie ręce, nie zakłada (bez mowy)

**IN–OUT** 0,300–3,300 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** zbliżenie dłoni i swetra na fotelu, kamera z boku na wysokości siedziska (od strony stolika), statyczna, w kadrze: siedzisko/oparcie fotela ze swetrem, od góry wchodzą dłonie i przedramiona w oliwkowych podwiniętych rękawach. Bez twarzy (najwyżej skraj tułowia w kremowym T-shircie).
- **Start:** sweter na fotelu jak w UJ17-05/07, dłonie jeszcze poza kadrem u góry.
- **Sekunda po sekundzie:** 0–0,5 nic, 0,5–1,3 OBIE dłonie wchodzą z góry i dotykają swetra, palce zamykają się na splocie (lewa przy lewym ramieniu swetra, prawa przy prawym), 1,3–2,5 ostrożnie unoszą sweter z fotela, jakby mógł się rozpaść — sweter rozwija się przodem do kamery, dinozaur widoczny, 2,5–4,0 trzymają go przed sobą nieruchomo na wysokości piersi, NIE zakłada.
- **Dźwięk:** szelest tkaniny 1,3–2,5 (z klatek).
- **Koniec:** sweter w obu dłoniach przed nią, fotel pusty w tle.

#### [UJ17-09](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena10.md#L242) · 03:30,333–03:33,333 · 3,000 s

nadruk: jeden dinozaur w okularach (bez mowy)

**IN–OUT** 0,500–3,500 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** zbliżenie przodu swetra trzymanego w dłoniach, kamera na wprost nadruku (od strony fotela, czyli od przodu swetra), statyczna. Dinozaur w środku kadru, palce na brzegach kadru, tło: nieostry pokój (dywan, ściana). Bez twarzy.
- **Start = koniec UJ17-08:** sweter rozwinięty w obu dłoniach.
- **Sekunda po sekundzie:** 0–2,0 kadr trzyma nadruk, ok. 2,0–2,5 palce lekko zaciskają się na tkaninie (splot się marszczy), 2,5–4,0 bez ruchu.
- **Dźwięk:** cisza.
- **Koniec:** sweter w dłoniach.

#### [UJ17-10](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena10.md#L253) · 03:33,333–03:36,333 · 3,000 s

siada z powrotem pod oknem, sweter w ramionach (bez mowy)

**IN–OUT** 0,500–3,500 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan zbliżony-średni (od pasa w górę), kamera na dywanie na wysokości jej oczu po usadzeniu, lekko z lewej, Karolina w 3/4 w prawo, tło: kaloryfer, parapet, dolna część okna. Kamera statyczna (jedyny ruch: ona w dół — kamera NIE podąża).
- **Start:** stoi plecami do kaloryfera w swoim miejscu pod lewą częścią okna (powrót od fotela pominięty cięciem), sweter w obu rękach przed sobą (jak UJ17-09), w kadrze od piersi w górę.
- **Sekunda po sekundzie:** 0–0,5 stoi, 0,5–2,5 ugina kolana i powoli osuwa się plecami po kaloryferze/ścianie na podłogę (sylwetka schodzi w kadrze w dół, kończy w planie od pasa), 2,5–3,2 obejmuje sweter obiema rękami i przyciska do piersi, broda lekko opiera się o jego brzeg, 3,2–4,0 wzrok unosi się w górę i w prawo, ku oknu, wdech.
- **Dźwięk:** szelest ubrania i swetra 0,5–2,5.
- **Koniec:** siedzi pod oknem, sweter przy piersi, wzrok w górę ku oknu, telefon przy prawym biodrze (dół kadru lub poza nim).

#### [UJ17-11](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena10.md#L267) · 03:36,333–03:39,333 · 3,000 s

okno i niebo (bez postaci)

**IN–OUT** 0,500–3,500 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** z podłogi pod oknem, kamera skierowana w górę na okno: szyba, skraj parapetu z rośliną i ramy, za szybą głównie niebo z chmurami i czubki drzew (dachy najwyżej na dole kadru). Referencja: sek. 5 krok 3 (na bazie `M16…glowny`). Kamera statyczna.
- **Sekunda po sekundzie:** 0–4,0 chmury przesuwają się bardzo wolno, liście drzew lekko się ruszają, nic więcej.
- **Dźwięk:** odległy ruch uliczny i jeden ptak ledwo słyszalne (DZW L64, RZ-08 — poziom bardzo niski, „Cisza” zostaje).

#### [UJ17-12](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena10.md#L275) · 03:39,333–03:43,333 · 4,000 s

Karolina ze swetrem pod oknem, fotel pusty (bez mowy)

**IN–OUT** 0,000–4,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan pełny szeroki z TEGO SAMEGO miejsca co UJ17-07 (statyczna, od strony biurka/dywanu), z lewej ona pod oknem, z prawej PUSTY fotel. Pierwsza klatka może być obrazem Seedream (D4, opcjonalnie).
- **Start:** siedzi pod lewą częścią okna, sweter w ramionach przy piersi, patrzy w okno, telefon na podłodze przy prawym biodrze, ekran czarny, fotel pusty.
- **Sekunda po sekundzie:** 0–1,5 bez ruchu, 1,5–2,5 głębszy wdech (ramiona się unoszą), 2,5–4,0 długi wydech, bez ruchu.
- **Dźwięk:** cisza i odległy ambient do końca, przejście wyjściowe cięcie do S15.
- **Koniec:** jak start — ostatnia klatka sekwencji.

<a id="blok4"></a>

## S15 · Dyspozytornia PSE · 03:43,333–04:52,333

**Muzyka w sekundach sceny** 4,500–49,930 · 50% amplitudy

### Akcja i dialog PL

```text
INT. CENTRUM PSE -- RANEK
T−4

  Sala normalnie wyglądająca -- ale dwa miejsca są puste.

  MARTA (do Beaty)
  Gdzie jest Tomek?

  BEATA
  Dzwoniła jego żona. Ma gorączkę od przedwczoraj.
  I Marek też nie będzie. I Kacper powiedział, że...

Beata urywa. Patrzą na siebie.

Nie trzeba kończyć zdania.

  MARTA
  Dobrze. Przejmujemy ich stanowiska.
  Ty dajesz radę przy R-szesnaście?

  BEATA
  Dawałam radę na szkoleniu trzy lata temu.

  MARTA
  To dajesz radę teraz.

Marta siada przy konsoli Tomka. Dwie inne kobiety
wchodzą do sali z laptopami. Marta kiwa głową
w stronę wolnych stanowisk.

  MARTA (nie odwracając się)
  Agnieszka -- bierz R-dziewiętnaście. Ela -- R-dwadzieścia dwa.
  Loginy na karteczkach przy klawiaturach.

Nie pyta, czy dadzą radę. Zakłada, że dadzą.

Mapa za nią -- więcej pomarańczowych punktów niż tydzień temu.

Marta sprawdza telefon przez sekundę -- instynkt.
Chowa go z powrotem. To nie jest moment na instynkty.
```

### Geografia i osie

**Sala dyspozytorska PSE (M02, wersja z mapą Polski `M02_PSE_SALA_PL_*`).** Patrząc na telebim (`glowny`, `widok_N`,
`mapa_pomaranczowa`): telebim (wielka ściana ekranów 4×3 z mapą Polski) na ścianie w głębi, pośrodku, po prawej wysokie okna;
po lewej szara szafa i roślina przy ścianie, sufit z kratownicą kablową i klimatyzatorami kasetonowymi. Rzędy ciemnoszarych
konsol z 2–3 monitorami, telefonami i czarnymi krzesłami biurowymi na kółkach — wszystkie twarzą do telebimu. Między rzędami
przejścia z płaskiej podłogi z płytek, **przeszkoda:** w lewym przejściu otwarte kanały kablowe w podłodze (kratki z kablami,
`glowny`/`mapa_pomaranczowa`) — nikt po nich nie chodzi, droga postaci zawsze po płaskich płytkach.

**Drzwi.** Jedne szklane drzwi sali w aluminiowej ramie (`widok_S` — na wprost, po prawej stronie kadru, w `glowny` widoczne
na prawej krawędzi kadru, blisko kamery). Skrzydło pojedyncze, przeszklone na całą wysokość, **klamka (dźwignia) przy LEWEJ
krawędzi** skrzydła (widok od środka sali), zawiasy po prawej, czytnik kart na ścianie z lewej od drzwi. Drzwi **otwierają
się DO ŚRODKA sali** (jak w scenie 2: Marta pchnęła je z korytarza). Przez szybę widać korytarz/sąsiednie pomieszczenie
z monitorami. W tej scenie drzwi są ZAMKNIĘTE we wszystkich ujęciach poza UJ18-09b.

**Rozstawienie (ZAŁOŻENIE planu 3.1, przeniesione na referencję):** stanowisko Tomka = konsola z czarnym kubkiem i kartkami
na blacie (`mapa_pomaranczowa`, lewa krawędź, pierwszy rząd od kamery), krzesło Tomka odsunięte od biurka i lekko obrócone.
Drugie puste miejsce = sąsiednia konsola w tym samym rzędzie (krzesło wsunięte, monitor ciemny). Stanowisko Beaty = w tym samym
rzędzie, konsola na LEWO od stanowiska Tomka (patrząc od tyłu rzędu). Wolne stanowiska dla Agnieszki i Eli (R-dziewiętnaście,
R-dwadzieścia dwa) = dwie sąsiednie konsole w drugim rzędzie, po prawej. Drzwi po prawej → kobiety wchodzą z prawej (zgodnie
z planem „wejście z P”). **Wolna droga Marty** (UJ18-09a): przejście ZA rzędem (za oparciami krzeseł), od krzesła Beaty 3 kroki
w prawo do odsuniętego krzesła Tomka — płaska podłoga, bez mebli po drodze.

**Oś akcji:** Beata zawsze po LEWEJ i patrzy w PRAWO, Marta zawsze po PRAWEJ i patrzy w LEWO (na Beatę albo na swój ekran).
Agnieszka i Ela pojawiają się z PRAWEJ (drzwi, wolne stanowiska). Kamera nie przekracza osi Beata–Marta.

**Barwa:** ranek, chłodne równe światło robocze, ekrany jako źródła światła, mniej ciepła niż w scenie 2 ([NOTA] L12: od scen
7–11 ciepło barw opada). Referencje są słoneczne i ciepłe — w prompcie „cool, even morning working light, no warm sun
patches”, a w przygotowaniu (sek. 5) chłodniejsze widoki — każdy prompt.

### Kolejność cięć

#### [UJ18-01](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena11.md#L132) · 03:43,333–03:47,333 · 4,000 s

sala, dwa puste miejsca (bez mowy)

**IN–OUT** 0,000–4,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan ogólny sali z tyłu, ku telebimowi (`M02_PSE_SALA_PL_mapa_pomaranczowa` po poprawie światła, sek. 5), powolna panorama z prawej do lewej (dozwolona: nikt nie chodzi).
- **Start:** kadr na środek sali: rzędy konsol z pracującymi monitorami, telebim z mapą Polski z pomarańczowymi punktami w głębi, przy KAŻDEJ konsoli w kadrze poza dwoma pustymi siedzi operator tyłem (nieruchomo, piszą) [ECHO-160, ECHO-167, było: 2–3 operatorów daleko w głębi].
- **Sekunda po sekundzie:** 0–2,5 kamera sunie powoli w lewo nad rzędami, 2,5–4,0 zatrzymuje się na pierwszym rzędzie z lewej: stanowisko Tomka — kubek i kartki na blacie, krzesło odsunięte i lekko obrócone, obok drugie puste stanowisko (krzesło wsunięte, ciemny monitor). Nikt nie wchodzi w kadr.
- **Koniec:** dwa puste stanowiska w lewej połowie kadru, telebim w głębi.
- **Dźwięk:** tło sali bez buczenia (klawiatury w oddali, kliknięcia, przerwy ciszy), bez muzyki, bez głosów.

#### [UJ18-02](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena11.md#L146) · 03:47,333–03:50,833 · 3,500 s

„Gdzie jest Tomek?” (okno Marty)

**IN–OUT** 1,000–4,500 · **Usta w klipie** 1,500–2,730 · **Mowa w scenie** 4,500–5,730

- **Kadr:** plan średni, dwójka z boku: kamera za rzędem konsol, w przejściu, ok. 3 m od obu kobiet, na wysokości oczu stojącej, Beata LEWA (siedzi przy swojej konsoli, plecami do kamery, potem profil w prawo), Marta PRAWA (stoi w przejściu za rzędem, ok. 1 m na prawo od krzesła Beaty, profil w lewo). W głębi monitory i telebim z mapą (`widok_N` z mapą pomarańczową, sek. 5), przy prawej krawędzi, nieostre: puste stanowisko Tomka (kubek, odsunięte krzesło). Kamera statyczna. „EXACTLY TWO people, each appears ONCE, nobody close to the camera”.
- **Start:** Beata siedzi, dłonie na klawiaturze, patrzy w swój ekran, Marta już stoi obok (dojście poza ekranem), ręce wzdłuż ciała, patrzy na puste stanowisko Tomka z prawej.
- **Sekunda po sekundzie:** 0–1,3 Marta przenosi wzrok z pustego stanowiska Tomka na Beatę, brwi lekko ściągnięte, 1,50–2,73 **Marta mówi** prosto, rzeczowo, ok. 1,6–3,0 Beata obraca GŁOWĘ i barki w prawo, ku Marcie (krzesło zostaje w miejscu, dłonie zostają na klawiaturze), usta zamknięte, 2,73–5,0 obie patrzą na siebie, usta zamknięte, Beata płytki wdech.
- **Koniec:** Beata z lewej obrócona ku Marcie, Marta z prawej stoi i patrzy na nią.

#### [UJ18-03](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena11.md#L163) · 03:50,833–03:54,833 · 4,000 s

„Dzwoniła jego żona. Ma gorączkę od przedwczoraj.” (okno Beaty)

**IN–OUT** 0,610–4,610 · **Usta w klipie** 1,500–4,490 · **Mowa w scenie** 8,390–11,380

- **Kadr:** plan średni zbliżony BEATY samej (od piersi), 3/4, patrzy w PRAWO (na Martę poza kadrem z prawej), chłodne światło ekranu na twarzy, tło: rzędy konsol i okna, nieostre (`widok_W` po poprawie). Kamera statyczna. Bez ramienia Marty.
- **Start:** jak koniec UJ18-02: Beata siedzi obrócona ku prawej, dłonie na klawiaturze (krawędź kadru).
- **Sekunda po sekundzie:** 0–1,3 patrzy na Martę, płytki wdech, 1,50–4,49 **mówi** równo, jak relacja, ale z napięciem w gardle, brwi lekko uniesione w środku, w pauzie 2,94–3,03 jedno mrugnięcie, wzrok nie ucieka od Marty, 4,5–6,0 milczy, usta zaciśnięte, oddech płytki.
- **Koniec:** Beata patrzy w prawo, usta zamknięte.

#### [UJ18-04/05](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena11.md#L176) · 03:54,833–04:01,333 · 6,500 s

„I Marek też nie będzie. I Kacper powiedział, że…”, urwanie i spojrzenie (okno Beaty)

**IN–OUT** 1,380–7,880 · **Usta w klipie** 1,500–4,530 · **Mowa w scenie** 11,620–14,650

- **Kadr:** plan średni zbliżony, dwójka z boku (od pasa w górę), kamera niżej niż w UJ18-02, na wysokości oczu siedzącej Beaty, z tej samej strony osi, ok. 30° bardziej z boku, telebim poza kadrem, w tle rzędy konsol i okna (`widok_E` po poprawie). Beata LEWA (siedzi, profil w prawo), Marta PRAWA (stoi, profil w lewo), obie ok. 2,5–3 m od kamery. Kamera statyczna. „EXACTLY TWO people, each appears ONCE, nobody close to the camera”.
- **Start:** jak koniec UJ18-03 / UJ18-02: Beata obrócona ku Marcie, Marta stoi, ręce wzdłuż ciała.
- **Sekunda po sekundzie:** 0–1,3 obie patrzą na siebie, 1,50–2,75 **Beata mówi** „I Marek też nie będzie.” szybciej, cieńszym głosem, wzrok na ułamek sekundy ucieka w prawo ku pustemu stanowisku i wraca, 2,75–2,87 pauza, 2,87–4,53 „I Kacper powiedział, że…” wolniej, ciszej, ostatnie słowo zawieszone, 4,53 **urywa** — usta zostają lekko otwarte, oddech wstrzymany, 4,53–5,0 usta zamykają się powoli, 5,0–8,0 obie patrzą na siebie w milczeniu: Beata cichy wydech nosem (ok. 5,8), brwi ściągnięte, Marta nieruchoma, szczęka lekko napięta, jeden przełyk (ok. 6,5). Żadna nie kończy zdania, żadna nie odwraca wzroku. Marta przez cały klip usta zamknięte.
- **Dźwięk:** po urwaniu tło sali bez buczenia, prawie cisza (to jest „cisza” sceny — nie dodawać humu).
- **Koniec:** obie patrzą na siebie, usta zamknięte, Marta stoi, Beata siedzi obrócona ku niej.

#### [UJ18-06](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena11.md#L194) · 04:01,333–04:06,833 · 5,500 s

„Dobrze. Przejmujemy ich stanowiska. Ty dajesz radę przy R-szesnaście?” (okno Marty)

**IN–OUT** 1,000–6,500 · **Usta w klipie** 1,500–5,550 · **Mowa w scenie** 18,500–22,550

- **Kadr:** plan średni zbliżony MARTY samej (od piersi), 3/4, patrzy w LEWO (na Beatę poza kadrem z lewej), tło: rzędy konsol i okna, nieostre (`widok_E` po poprawie). Kamera statyczna. Bez ramienia Beaty. Referencja `MARTA_38_3_4_lewo`.
- **Start:** stoi, ręce wzdłuż ciała (poza kadrem), patrzy w lewo.
- **Sekunda po sekundzie:** 0–1,3 patrzy na Beatę, wdech, 1,50–1,96 **„Dobrze.”** z jednym małym kiwnięciem głowy, pauza 1,96–2,24, 2,24–3,65 „Przejmujemy ich stanowiska.” równo, pauza 3,65–4,00, 4,00–5,55 „Ty dajesz radę przy R-szesnaście?”, brwi minimalnie w górę na „Ty”, wzrok mocno na Beacie, 5,6–7,0 czeka na odpowiedź, usta zamknięte, oddech równy.
- **Koniec:** Marta patrzy w lewo, usta zamknięte.

#### [UJ18-07](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena11.md#L206) · 04:06,833–04:11,333 · 4,500 s

„Dawałam radę na szkoleniu trzy lata temu.” (okno Beaty)

**IN–OUT** 1,000–5,500 · **Usta w klipie** 1,500–4,130 · **Mowa w scenie** 24,000–26,630

- **Kadr:** zbliżenie BEATY (twarz i ramiona) — bliżej niż UJ18-03 (inna wielkość planu), 3/4, patrzy w PRAWO, tło jak UJ18-03, bardziej rozmyte. Kamera statyczna. Referencja `BEATA_40_3_4_prawo`.
- **Sekunda po sekundzie:** 0–1,0 patrzy na Martę, brwi ściągnięte, 1,0–1,4 wahanie: wzrok na ułamek sekundy opada i wraca, krótki wdech, 1,50–4,13 **mówi** cicho, szczerze, wolniej na „Dawałam”, cichnie na „temu”, 4,2–6,0 patrzy na Martę, usta zamknięte, oddech zwalnia.
- **Koniec:** Beata patrzy w prawo, usta zamknięte.

#### [UJ18-08](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena11.md#L216) · 04:11,333–04:14,833 · 3,500 s

„To dajesz radę teraz.” (okno Marty)

**IN–OUT** 1,000–4,500 · **Usta w klipie** 1,500–2,990 · **Mowa w scenie** 28,500–29,990

- **Kadr:** zbliżenie MARTY (twarz) — bliżej niż UJ18-06, 3/4, patrzy w LEWO, tło nieostre jak UJ18-06. Kamera statyczna.
- **Sekunda po sekundzie:** 0–1,3 patrzy na Beatę, spokojnie, 1,50–2,99 **mówi** bez pytania w głosie, definitywnie, na „teraz” odrobina zmiękczenia wokół oczu, 3,0–3,4 patrzy dalej, 3,4–4,0 jedno małe kiwnięcie głową, 4,0–5,0 patrzy na Beatę, usta zamknięte.
- **Koniec:** Marta patrzy w lewo, usta zamknięte (start ruchu w UJ18-09a).

#### [UJ18-09a](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena11.md#L225) · 04:14,833–04:20,333 · 5,500 s

Marta przechodzi do stanowiska Tomka i siada (bez mowy)

**IN–OUT** 0,000–5,500 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan pełny z boku, z tej samej strony osi co UJ18-02, szerzej (widać od stóp do głów obie kobiety i dwa stanowiska), kamera STATYCZNA (zamiast „kamera śledząca” — rejestr S2-L). Beata LEWA przy swojej konsoli, stanowisko Tomka PRAWA połowa kadru. „EXACTLY TWO people, each appears ONCE”.
- **Sekunda po sekundzie:** 0–0,5 Marta odwraca się od Beaty w prawo, 0,5–2,5 idzie spokojnie (nie biegnie) 3 kroki w prawo po wolnej podłodze przejścia ZA oparciami krzeseł, obok sąsiedniego pustego stanowiska (nie dotyka go), jednocześnie 0,5–1,5 Beata obraca głowę i barki z powrotem do swojego ekranu i kładzie dłonie na klawiaturze, 2,5–3,2 Marta staje przy odsuniętym krześle Tomka, PRAWĄ ręką bierze oparcie i obraca krzesło siedziskiem do siebie, 3,2–4,2 siada, 4,2–5,0 obiema rękami na krawędzi blatu przysuwa się z krzesłem do biurka, 5,0–6,0 kładzie dłonie na klawiaturze, wzrok na monitorze Tomka, na ułamek sekundy na kubku. Kubka nikt nie dotyka.
- **Dźwięk:** krzesło przy siadaniu i podjeżdżaniu (moment z klatek, ok. 3,5 i 4,5 s), kroków nie dodajemy.
- **Koniec:** = ostatnia klatka: Marta siedzi przy konsoli Tomka, Beata pracuje przy swojej.

#### [UJ18-09b](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena11.md#L245) · 04:20,333–04:25,833 · 5,500 s

Agnieszka i Ela wchodzą przez szklane drzwi (bez mowy)

**IN–OUT** 0,000–5,500 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan pełny na drzwi od środka sali (`M02_PSE_SALA_PL_widok_S` po poprawie mapy i światła): drzwi w prawej połowie kadru, przed nimi wolna podłoga z płytek, kamera STATYCZNA, ok. 4–5 m od drzwi. Marty i Beaty NIE ma w kadrze. „EXACTLY TWO people, each appears ONCE, nobody close to the camera”.
- **Start:** drzwi ZAMKNIĘTE, za szybą, w korytarzu, dwie kobiety podchodzą do drzwi (Agnieszka pierwsza, Ela za nią), każda z zamkniętym laptopem pod LEWĄ pachą.
- **Sekunda po sekundzie:** 0–1,0 drzwi zamknięte, kobiety za szybą dochodzą, 1,0–1,2 Agnieszka PRAWĄ ręką naciska klamkę od strony korytarza, 1,2–2,2 pcha drzwi — skrzydło otwiera się DO ŚRODKA sali, obracając się na zawiasach po prawej (w stronę prawej krawędzi kadru), 2,0–3,0 Agnieszka wchodzi jednym-dwoma krokami, przytrzymuje skrzydło prawą ręką i robi krok w lewo, zwalniając przejście, 2,6–3,6 Ela wchodzi za nią, 3,6–4,6 Ela PRAWĄ ręką dopycha skrzydło do zamknięcia — drzwi całkowicie zamknięte w 4,6 s i zamknięte do końca, 4,6–6,0 obie skręcają w lewo, w głąb sali, i robią 1–2 spokojne kroki po wolnej podłodze, pozostają w kadrze, twarze skupione, wzrok przed siebie (na wolne stanowiska poza kadrem).
- **Dźwięk:** klamka (ok. 1,1 s), otwieranie (1,2–2,2 s), zatrzask zamknięcia (ok. 4,6 s) — nakładane na zmierzone klatki, efekty z filtrem 120 Hz, kroków nie dodajemy.
- **Koniec:** drzwi zamknięte, Agnieszka i Ela stoją/idą po wolnej podłodze przed drzwiami, laptopy pod lewą pachą.

#### [UJ18-10](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena11.md#L263) · 04:25,833–04:34,833 · 9,000 s

kiwnięcie i „Agnieszka — bierz R-dziewiętnaście…” (okno Marty)

**IN–OUT** 0,500–9,500 · **Usta w klipie** 1,500–7,930 · **Mowa w scenie** 43,500–49,930

- **Kadr:** plan średni zbliżony (od pasa, widać klawiaturę i krawędź monitora) MARTY samej, siedzi przy konsoli Tomka, PROFIL w LEWO (twarz ku monitorom), tło: rzędy konsol w głębi, nieostre, puste. Kamera statyczna. Referencja `MARTA_38_profil_lewo`. Agnieszki i Eli NIE ma w kadrze (są za nią, poza prawą krawędzią).
- **Start:** jak koniec UJ18-09a: siedzi, dłonie na klawiaturze, wzrok na ekranie, kubek przy lewej krawędzi kadru.
- **Sekunda po sekundzie:** 0–0,3 patrzy w ekran, 0,3–1,1 krótko kiwa głową w PRAWO, w stronę wolnych stanowisk (sam ruch głowy, oczy wracają od razu, tułów się nie obraca — „nie odwracając się”), 1,1–1,5 twarz znów ku ekranowi, 1,50–7,93 **mówi** jak listę poleceń, nieco głośniej (mówi ponad salą), NIE odwraca głowy, pauzy 2,12–2,28 („Agnieszka — | bierz”), 3,71–4,04, 4,42–4,64 („Ela — | R-dwadzieścia dwa”), 5,57–5,84, ostatnie zdanie ciszej i równiej, 8,0–10,0 cichy wydech, palce zaczynają pisać, usta zamknięte.
- **Dźwięk:** klawiatura od ok. 8,0 s (z klatek).
- **Koniec:** Marta pisze, wzrok na ekranie.

#### [UJ18-11](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena11.md#L279) · 04:34,833–04:40,333 · 5,500 s

Agnieszka i Ela siadają bez słowa (bez mowy)

**IN–OUT** 0,000–5,500 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan średni z boku-z tyłu, kamera statyczna: dwie sąsiednie wolne konsole drugiego rzędu (`widok_E` po poprawie), Agnieszka LEWA, Ela PRAWA, obie ok. 3 m od kamery. Marty NIE ma w kadrze (zmiana względem planu, sek. 0). „EXACTLY TWO people, each appears ONCE”.
- **Sekunda po sekundzie:** 0,3–1,0 Agnieszka PRAWĄ ręką kładzie laptop na blacie (z lewej od monitorów), 0,6–1,3 Ela to samo przy swojej konsoli, 1,0–2,0 Agnieszka PRAWĄ ręką odsuwa krzesło od biurka, 1,4–2,4 Ela odsuwa swoje, 2,0–3,0 Agnieszka siada, 2,4–3,4 Ela siada, 3,0–4,0 Agnieszka obiema rękami otwiera laptop, 3,5–4,5 Ela otwiera swój, 4,5–6,0 obie patrzą w ekrany, pierwsze klawisze, żadna nie patrzy na drugą, usta zamknięte, barki lekko napięte.
- **Dźwięk:** laptopy o blat (ok. 0,7 i 1,0 s), krzesła (ok. 1,5 / 1,9 i przy siadaniu), klapy laptopów, pierwsze klawisze — wszystko z klatek.
- **Koniec:** = ostatnia klatka: obie siedzą przy otwartych laptopach.

#### [UJ18-12](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena11.md#L295) · 04:40,333–04:44,333 · 4,000 s

Marta przy konsoli, za nią w głębi telebim (bez mowy)

**IN–OUT** 0,000–4,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan ogólny z tyłu-z boku (`M02_PSE_SALA_PL_mapa_pomaranczowa` / `glowny` po poprawie): Marta siedzi przy konsoli Tomka w LEWEJ części kadru, w średniej odległości (ok. 4 m), 3/4 od tyłu, twarz lekko w lewo ku monitorom, w głębi telebim z mapą Polski i pomarańczowymi punktami, w drugim rzędzie z prawej, małe i nieostre, Agnieszka i Ela tyłem przy laptopach. Beata poza lewą krawędzią kadru. Kamera statyczna. „EXACTLY THREE people (Marta, two women far right), each appears ONCE, nobody close to the camera”.
- **Sekunda po sekundzie:** 0–4,0 Marta pisze, jedno mrugnięcie (niewidoczne z tyłu — ruch głowy minimalny), nie odwraca się ku mapie, kobiety w głębi piszą, mapa NIERUCHOMA (punkty się nie mnożą w klipie).
- **Dźwięk:** tło sali bez buczenia, klawisze, ewentualnie bardzo odległe niezrozumiałe komunikaty radiowe (plan 3B) — decyzja przy miksie.
- **Koniec:** bez zmian.

#### [UJ18-13](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena11.md#L308) · 04:44,333–04:48,333 · 4,000 s

telebim: pomarańczowe punkty (bez postaci)

**IN–OUT** 0,000–4,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** zbliżenie telebimu (mapa Polski z pomarańczowymi punktami, jak wycinek `mapa_pomaranczowa`), kamera statyczna (dopuszczalny minimalny najazd, bez zmiany planu). Zero osób.
- **Sekunda po sekundzie:** 0–4,0 mapa nieruchoma, punkty i linie w tych samych miejscach co za Martą w UJ18-12, lekkie świecenie ekranów.

#### [UJ18-14](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena11.md#L317) · 04:48,333–04:52,333 · 4,000 s

telefon „przez sekundę” (bez mowy)

**IN–OUT** 0,500–4,500 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** zbliżenie MARTY (od piersi, widać dłonie), PROFIL w LEWO, ta sama strona co UJ18-10, bliżej, tło nieostre. Kamera statyczna. EXACTLY ONE person.
- **Start:** pisze, dłonie na klawiaturze (dolna krawędź kadru), wzrok na ekranie.
- **Sekunda po sekundzie:** 0–0,3 pisze, 0,3–1,0 PRAWĄ ręką wyjmuje telefon z prawej kieszeni kurtki i unosi go na wysokość piersi, 1,0–2,2 patrzy na telefon ok. sekundę (ekran niewidoczny, odwrócony od kamery), brwi ledwie w górę, oddech wstrzymany, 2,2–3,0 chowa telefon do tej samej kieszeni, szczęka się napina, krótki wydech nosem, 3,0–3,6 prawa dłoń wraca na klawiaturę, 3,6–5,0 wzrok na ekranie, twarz znów zawodowa, pisze.
- **Dźwięk:** ledwie słyszalny szelest kieszeni (ok. 0,5 i 2,6 s, z klatek), w ostatniej sekundzie ewentualny most dźwiękowy EKG (PT18-E/F — decyzja właściciela Q-03).
- **Koniec (ostatnia klatka sceny):** Marta przy konsoli, ręce na klawiaturze, telefon schowany.

<a id="blok5"></a>

## S16 · OIT nocą · 04:52,333–06:12,833

**Muzyka w sekundach sceny** 8,000–71,660 · 50% amplitudy

### Akcja i dialog PL

```text
INT. SZPITAL BIELAŃSKI, OIT -- NOC
T−1

  Paweł na łóżku. Monitor. Gorączka wysoka.

Aga przy nim. Siedzi. Trzyma go za rękę.
Lekarka i żona naraz. Obie wiedzą.

  PAWEŁ (głosem, który gorączka już trochę zmieniła)
  Przepraszam, że zawsze mówiłem, że nie umiesz się
  rozluźnić w weekendy.

  AGA
  Nie przepraszaj za to teraz.

  PAWEŁ
  Miałaś rację, że ta kuchnia jest za mała.

  AGA
  Paweł.

  PAWEŁ
  Co?

  AGA
  Nie rób podsumowania.

Cisza. Monitor bije.

  PAWEŁ
  Dziewczynki są u twojej mamy sąsiadki?

  AGA
  Tak. U Bożeny. Śpią już pewnie.

  PAWEŁ
  Dobrze.

Zamyka oczy. Monitor bije dalej.
Aga patrzy na jego twarz.

  PAWEŁ (po dłuższej chwili, nie otwierając oczu)
  Aga.

  AGA
  Jestem.

  PAWEŁ
  Zostań.

  AGA
  Jestem tu. Nigdzie nie idę.

Aga ściska jego rękę. Mocniej niż trzeba.
Monitor bije. Bije. Bije.
```

### Geografia i osie

**Sala OIT nocą (M14).** Z referencji: pojedyncze łóżko szpitalne na kółkach, jasna pościel, szare szczyty z uchwytami,
metalowe barierki boczne, za wezgłowiem ściana z panelem medycznym (gniazda, przyciski), nad nim stojak z dwoma–trzema
workami kroplówki, przy wezgłowiu (po stronie bliższej kamery w `widok_E`) szafka przyłóżkowa z pojemnikami i zapaloną
lampką o ciepłym świetle, monitor funkcji życiowych na wózku przy wezgłowiu, z koszykiem pod ekranem, na ekranie zielona
linia EKG, duże okno z widokiem na nocne miasto (ciemnogranatowe niebo, światła w oknach bloków), proste krzesło z
oparciem przy oknie, ściany zielonkawoszare, podłoga zielonkawa, światło przygaszone, chłodne, lampka jako jedyny ciepły
punkt. Drzwi sali (`widok_S`): w ścianie naprzeciw wezgłowia, uchylone na oświetlony korytarz — **w żadnym ujęciu tej sceny
drzwi nie są w kadrze**, nikt nie wchodzi i nie wychodzi.

Uwaga o referencjach: widoki M14 są ze sobą niespójne (okno raz po lewej, raz po prawej, `widok_S` ma okno po lewej, choć
patrzy w przeciwną stronę niż `widok_N`). Dlatego **widokiem nadrzędnym jest `M14…widok_E`**: wezgłowie po LEWEJ, nogi
łóżka po PRAWEJ, okno i krzesło po DALSZEJ stronie łóżka (w głębi, po prawej). Dla zbliżeń Pawła (tło: ściana z
panelem za wezgłowiem) używamy `M14…widok_N` w **odbiciu lustrzanym** (PIL, 0 USD: okno i krzesło po prawej, monitor po
lewej) — tak, żeby strona Agi była zawsze po prawej. Dla zbliżeń Agi tło = okno z nocnym miastem (prawa część `widok_E`).

**Ustawienie postaci (cała scena, bez zmian):** Paweł leży na plecach, wezgłowie uniesione (pół-siedzi), głowa na
poduszce, twarz obrócona ku DALSZEJ stronie łóżka (ku Adze). Aga siedzi na krześle po DALSZEJ stronie łóżka, na wysokości
jego piersi, przodem do wezgłowia (w kadrze ogólnym: profil 3/4 zwrócony w LEWO). Barierka po jej stronie (górna połowa)
opuszczona. Jej LEWA dłoń trzyma jego LEWĄ dłoń, złączone dłonie leżą na kołdrze przy brzegu łóżka między nimi. Prawa ręka
Agi leży na jej kolanie. Prawa ręka Pawła pod kołdrą. Cienki kabel monitora wychodzi spod koszuli na piersi Pawła i biegnie
do monitora.

**Pozycje kamery (żadna nie przechodzi przez łóżko i nie ma nikogo na pierwszym planie):**
- **K-A (ogólny / dwójka):** po bliższej stronie łóżka, na wysokości łóżka, jak `widok_E`, Paweł po LEWEJ, Aga po PRAWEJ.
- **K-P (Paweł sam):** u nóg łóżka, przesunięta w stronę Agi, ale za jej plecami w bok (Aga poza kadrem z prawej), Paweł
  w 3/4, patrzy w PRAWO kadru, tło: lustrzany `widok_N` (panel, kroplówki, monitor po lewej nieostro).
- **K-G (Aga sama):** po bliższej stronie łóżka, nad nogami Pawła (on poza kadrem z lewej), na wysokości twarzy Agi, Aga w
  3/4, patrzy w LEWO kadru, tło: okno z nocnym miastem, nieostre.

**Oś akcji S16:** Paweł zawsze po LEWEJ stronie kadru i patrzy w PRAWO, Aga zawsze po PRAWEJ i patrzy w LEWO — w
dwójkach i w zbliżeniach (rozmówca poza kadrem po stronie, w którą patrzy). Wpisać do KAŻDEGO promptu.

**Barwa:** chłodna, przytłumiona, zielonkawoszara, światło głównie z monitora, ciepła lampka na szafce zostaje jak na
referencji (RZ-08, Q-14: „ciepła mimo kontekstu” vs „chłodna”) — każdy prompt.

**Monitor (rytm):** jeden skok linii EKG na sekundę (ZAŁOŻENIE planu, LK-05), w promptach ujęć z widocznym ekranem: „the
green line spikes once every second, evenly”, na ekranie zero cyfr i napisów.

### Kolejność cięć

#### [UJ19-01](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena12.md#L142) · 04:52,333–04:55,333 · 3,000 s

ekran monitora EKG (bez postaci)

**IN–OUT** 0,500–3,500 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** detal ekranu monitora na wózku (`M14…glowny`, monitor po prawej stronie łóżka — wycinek), kamera statyczna, ekran prawie na wprost, lekko z boku, w półmroku. Zero cyfr, napisów i zegara na ekranie (LK-05) — sama zielona linia.
- **Start:** linia EKG przesuwa się równo z lewej do prawej, świecenie ekranu jedynym światłem w kadrze.
- **Sekunda po sekundzie:** skoki linii (zespół QRS) dokładnie w 0,5 / 1,5 / 2,5 / 3,5 s, między skokami linia płaska z małymi falkami, 0–4,0 nic innego się nie zmienia, żadnej ręki, żadnej osoby, żadnego odbicia postaci w ekranie.
- **Dźwięk:** bit monitora na każdy ZMIERZONY skok linii (odczyt z klatek, ok. 0,5 / 1,5 / 2,5 s w części użytej w montażu), most dźwiękowy z poprzedniej sceny (PT19-A/B, Q-02) — decyzja w montażu, tło: cisza sali bez buczenia.
- **Koniec:** ten sam ekran.

#### [UJ19-02](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena12.md#L154) · 04:55,333–04:59,333 · 4,000 s

sala OIT: Paweł w łóżku, Aga trzyma go za rękę (bez mowy)

**IN–OUT** 0,000–4,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan ogólny z boku, pozycja K-A (`M14…widok_E`), kamera statyczna na wysokości łóżka. Paweł po LEWEJ (głowa przy wezgłowiu, nogi łóżka w prawo), Aga po PRAWEJ na krześle po dalszej stronie łóżka, przed oknem. „EXACTLY TWO people, each appears ONCE, nobody close to the camera”.
- **Start:** = klatka-matka: Paweł pół-siedzi, oczy otwarte, twarz ku Adze, Aga siedzi, jej LEWA dłoń trzyma jego LEWĄ na kołdrze, prawa ręka na jej kolanie, monitor świeci w głębi przy wezgłowiu.
- **Sekunda po sekundzie:** 0–4,0 nikt się nie przemieszcza, Paweł oddycha płytko i wolno (klatka piersiowa ledwo się unosi), ciężkie powieki, Aga patrzy na jego twarz, siedzi prosto (lekarka), dłoń trzyma jak żona (BEAT L27), ok. 2,0–2,5 Aga raz przełyka ślinę, skoki EKG na ekranie (jeśli czytelne) co 1 s.
- **Dźwięk:** bit monitora (metronom 1/s, w miarę możliwości na skoki widoczne na ekranie), tło bez buczenia.
- **Koniec:** jak start (dłonie złączone, oczy Pawła otwarte).

#### [UJ19-03](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena12.md#L170) · 04:59,333–05:07,333 · 8,000 s

„Przepraszam, że zawsze mówiłem…” (okno Pawła)

**IN–OUT** 0,500–8,500 · **Usta w klipie** 1,500–5,630 · **Mowa w scenie** 8,000–12,130

- **Kadr:** plan zbliżony Pawła (od piersi w górę, głowa na poduszce przy uniesionym wezgłowiu), pozycja K-P, 3/4, patrzy w PRAWO (na Agę poza kadrem z prawej). Tło: lustrzany `M14…widok_N` (panel za wezgłowiem, kroplówki, monitor po lewej nieostro). Kamera statyczna. „EXACTLY ONE person”. Referencje: `PAWEL_38_3_4_prawo` + `PAWEL_38_pacjent_lozko`.
- **Start:** Paweł oczy otwarte, ciężkie powieki, zarumieniony, kabel monitora przy piersi, kołdra do piersi.
- **Sekunda po sekundzie:** 0–1,2 patrzy w prawo, nieruchomo, płytki oddech, 1,2–1,5 płytki wdech (bez ruchu ust), 1,50–5,63 **mówi** cicho, spokojnie, bez patosu, głosem zmienionym gorączką, brwi lekko uniesione pośrodku, na ostatnim słowie kącik ust ledwo się unosi, głowa nieruchoma, 5,7–9,0 usta zamknięte, patrzy dalej w prawo, oddech płytki.
- **Koniec:** jak start.

#### [UJ19-04](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena12.md#L182) · 05:07,333–05:11,333 · 4,000 s

„Nie przepraszaj za to teraz.” (okno Agi)

**IN–OUT** 0,500–4,500 · **Usta w klipie** 1,500–3,040 · **Mowa w scenie** 16,000–17,540

- **Kadr:** plan zbliżony Agi (od piersi), pozycja K-G, 3/4, patrzy w LEWO (na Pawła poza kadrem z lewej), tło: okno z nocnym miastem, nieostre. Kamera statyczna. Widać kołnierz fartucha, stetoskop, pusty identyfikator. „EXACTLY ONE person”. Referencje: `AGA_dzis34_3_4_lewo`, `_glowny`.
- **Start:** siedzi, patrzy w lewo, lewa ręka opuszczona w lewo poza dolną krawędź kadru (trzyma jego dłoń poza kadrem).
- **Sekunda po sekundzie:** 0–1,2 patrzy na niego, cichy wdech, 1,50–3,04 **mówi** spokojnie, stanowczo, bez podnoszenia głosu, brwi lekko ściągnięte, szczęka napina się na ostatnim słowie, 3,1–5,0 usta zamknięte, raz przełyka, wzrok stały.
- **Koniec:** jak start.

#### [UJ19-05](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena12.md#L193) · 05:11,333–05:18,333 · 7,000 s

„Miałaś rację, że ta kuchnia jest za mała.” (okno Pawła)

**IN–OUT** 0,500–7,500 · **Usta w klipie** 1,500–4,110 · **Mowa w scenie** 20,000–22,610

- **Kadr:** ZBLIŻENIE twarzy Pawła (ciaśniej niż UJ19-03: od podbródka do czoła), K-P, kamera nieco wyżej, 3/4, patrzy w PRAWO. Kamera statyczna. „EXACTLY ONE person”.
- **Start:** oczy otwarte na Agę, zarumieniony, pot na czole.
- **Sekunda po sekundzie:** 0–1,3 patrzy w prawo, 1,50–4,11 **mówi** z lekką przekorą, jakby zaczynał listę: brwi lekko w górę, ledwo widoczny uśmiech, 4,2–6,0 uśmiech gaśnie, 6,0–8,0 czeka na jej reakcję, usta zamknięte, płytki oddech.
- **Koniec:** jak start.

#### [UJ19-06](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena12.md#L203) · 05:18,333–05:21,333 · 3,000 s

„Paweł.” (okno Agi)

**IN–OUT** 0,500–3,500 · **Usta w klipie** 1,500–1,970 · **Mowa w scenie** 27,000–27,470

- **Kadr:** ZBLIŻENIE twarzy Agi (ciaśniej niż UJ19-04), K-G, 3/4, patrzy w LEWO. Kamera statyczna. „EXACTLY ONE person”.
- **Sekunda po sekundzie:** 0–1,3 patrzy na niego, brwi ściągają się, wstrzymuje oddech, 1,50–1,97 **mówi** jedno słowo, krótko i nisko (ostrzeżenie i prośba), 2,0–4,0 usta zamknięte, szczęka napięta, wydech nosem, patrzy dalej.
- **Koniec:** jak start.

#### [UJ19-07](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena12.md#L210) · 05:21,333–05:24,433 · 3,100 s

„Co?” (okno Pawła)

**IN–OUT** 0,950–4,050 · **Usta w klipie** 1,500–2,220 · **Mowa w scenie** 29,550–30,270

- **Kadr:** PLAN ŚREDNI Pawła (od pasa: kołdra, opuszczona barierka po prawej krawędzi kadru, uniesione wezgłowie), K-P, 3/4, patrzy w PRAWO. Inny plan niż UJ19-03 i -05 (§11). Kamera statyczna. Jego lewa ręka wychodzi z prawej dolnej krawędzi kadru (dłoń poza kadrem — trzymana przez Agę). „EXACTLY ONE person, no other hand in frame”.
- **Sekunda po sekundzie:** 0–1,3 patrzy na nią, 1,50–2,22 **mówi** „Co?” lekko wznosząco, niewinnie, trochę umyślnie, brwi w górę, kącik ust drga, 2,3–5,0 patrzy prosto na nią, uśmiech gaśnie ok. 3,5 s, płytki oddech.
- **Koniec:** jak start.

#### [UJ19-08](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena12.md#L220) · 05:24,433–05:27,533 · 3,100 s

„Nie rób podsumowania.” (okno Agi)

**IN–OUT** 0,950–4,050 · **Usta w klipie** 1,500–3,150 · **Mowa w scenie** 32,650–34,300

- **Kadr:** PLAN ŚREDNI Agi (od pasa, siedzi na krześle, lewa ręka wyciągnięta w lewo, dłoń poza lewą krawędzią kadru, prawa dłoń na kolanie), K-G, 3/4, patrzy w LEWO, tło: okno. Kamera statyczna. „EXACTLY ONE person, no other hand in frame”.
- **Sekunda po sekundzie:** 0–1,2 patrzy na niego, wdech, 1,50–3,15 **mówi** cicho, bez wahania, każde słowo osobno, brwi lekko uniesione pośrodku, głos nie drży, 3,2–5,0 usta zamknięte, przełyka, wzrok nie ucieka.
- **Koniec:** jak start.

#### [UJ19-09](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena12.md#L230) · 05:27,533–05:30,533 · 3,000 s

cisza, monitor bije (bez mowy)

**IN–OUT** 0,500–3,500 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan ogólny jak UJ19-02, ale z WYŻSZEGO punktu (kamera nad poziomem łóżka, lekko z góry) — inny kąt niż UJ19-02 (rejestr §3: ten sam punkt widzenia po cięciu wygląda jak urwana klatka). Pierwsza klatka: klatka-matka przerobiona na wyższy punkt (sek. 5 pkt 2b) albo klatka-matka bez zmian, jeśli właściciel woli. Kamera statyczna. „EXACTLY TWO people”.
- **Start:** jak koniec UJ19-02, oczy Pawła otwarte (SCEN L1087, RZ-05, Q-06).
- **Sekunda po sekundzie:** 0–1,5 oboje nieruchomi, Paweł patrzy na Agę, 1,5–2,5 Paweł powoli przenosi wzrok ku sufitowi (oczy zostają otwarte), 2,5–4,0 bez ruchu poza oddechem, Aga patrzy na niego cały czas, usta zamknięte.
- **Dźwięk:** bit monitora wyraźny (metronom 1/s), tło bez buczenia, cisza postaci.
- **Koniec:** Paweł patrzy w sufit, oczy otwarte, dłonie złączone.

#### [UJ19-10](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena12.md#L243) · 05:30,533–05:36,533 · 6,000 s

„Dziewczynki są u twojej mamy sąsiadki?” (okno Pawła)

**IN–OUT** 0,500–6,500 · **Usta w klipie** 1,500–4,190 · **Mowa w scenie** 39,200–41,890

- **Kadr:** plan zbliżony Pawła jak UJ19-03 (K-P, od piersi, 3/4 w PRAWO). Kamera statyczna. „EXACTLY ONE person”.
- **Start:** oczy otwarte, wzrok w górę (sufit) — jak koniec UJ19-09.
- **Sekunda po sekundzie:** 0–1,0 wzrok wraca od sufitu ku Adze (w prawo) — ruch skończony PRZED oknem, 1,0–1,5 nieruchomo, 1,50–4,19 **mówi** powoli, zwykłe pytanie, słabe wzniesienie na ostatnim słowie, brwi lekko uniesione, 4,2–7,0 czeka na odpowiedź, powieki ledwo opadają (nie zamyka), płytki oddech.
- **Koniec:** patrzy w prawo, oczy otwarte.

#### [UJ19-11](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena12.md#L252) · 05:36,533–05:42,633 · 6,100 s

„Tak. U Bożeny. Śpią już pewnie.” (okno Agi)

**IN–OUT** 0,950–7,050 · **Usta w klipie** 1,500–5,210 · **Mowa w scenie** 44,750–48,460

- **Kadr:** plan zbliżony Agi jak UJ19-04 (K-G, od piersi, 3/4 w LEWO). Kamera statyczna. „EXACTLY ONE person”.
- **Sekunda po sekundzie:** 0–1,3 patrzy na niego, 1,50–5,21 **mówi** spokojnie, rzeczowo, jak krótki raport: przy pierwszym słowie jedno małe kiwnięcie głową (ok. 1,5–1,8, mały ruch, bez zmiany pozycji), ostatnie zdanie ciszej i cieplej, kącik ust ledwo drga, 5,3–8,0 usta zamknięte, patrzy na niego, oddech wolniejszy.
- **Koniec:** jak start.

#### [UJ19-12](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena12.md#L260) · 05:42,633–05:46,333 · 3,700 s

„Dobrze.” i zamyka oczy (okno Pawła)

**IN–OUT** 0,650–4,350 · **Usta w klipie** 1,500–2,810 · **Mowa w scenie** 51,150–52,460

- **Kadr:** ZBLIŻENIE twarzy Pawła jak UJ19-05 (K-P, wyżej, 3/4 w PRAWO). Kamera statyczna. „EXACTLY ONE person”.
- **Start:** oczy otwarte, patrzy na Agę.
- **Sekunda po sekundzie:** 0–1,3 patrzy, 1,50–2,81 **mówi** krótko, z ulgą, z wydechem, 2,9–3,9 powieki powoli opadają do końca (zamknięcie oczu PO mowie, SCEN L1087), brwi opadają, twarz się rozluźnia, głowa minimalnie zapada się w poduszkę, 3,9–5,0 oczy zamknięte, oddech zwalnia.
- **Koniec:** oczy ZAMKNIĘTE — od tej chwili do końca sceny.

#### [UJ19-13](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena12.md#L271) · 05:46,333–05:51,333 · 5,000 s

Aga patrzy na jego twarz; monitor bije dalej (bez mowy)

**IN–OUT** 0,000–5,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan średni, dwójka z boku, pozycja K-A bliżej niż UJ19-02 (od wezgłowia do krzesła): Paweł po LEWEJ, oczy zamknięte, Aga po PRAWEJ, profil 3/4 w lewo, złączone dłonie na kołdrze w dole kadru, monitor w głębi przy wezgłowiu. Kamera statyczna. „EXACTLY TWO people, each appears ONCE, nobody close to the camera”. Obraz miejsca: klatka-matka.
- **Start:** Paweł oczy zamknięte, twarz rozluźniona, Aga patrzy na jego twarz.
- **Sekunda po sekundzie:** 0–5,0 nikt się nie rusza poza oddechem, Paweł oddycha płytko i równo, Aga: ok. 2,0 mały przełyk, ok. 3,5 jedno wolne mrugnięcie, brwi lekko ściągnięte, dłonie bez ruchu.
- **Dźwięk:** bit monitora wyraźny (na skoki ekranu, jeśli czytelne), tło bez buczenia.
- **Koniec:** jak start.

#### [UJ19-14](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena12.md#L284) · 05:51,333–05:54,433 · 3,100 s

„Aga.” (okno Pawła, oczy zamknięte)

**IN–OUT** 0,950–4,050 · **Usta w klipie** 1,500–2,220 · **Mowa w scenie** 59,550–60,270

- **Kadr:** zbliżenie twarzy Pawła z GÓRY (kamera K-P wyżej, ponad poziomem jego głowy, lekko z góry), 3/4, twarz zwrócona w PRAWO, oczy zamknięte. Inny kąt niż UJ19-12. Kamera statyczna. „EXACTLY ONE person”.
- **Sekunda po sekundzie:** 0–1,2 oczy zamknięte, płytki oddech (długa cisza poprzedza ujęcie), 1,2–1,5 słyszalny wdech bez ruchu ust, 1,50–2,22 **mówi** bardzo cicho, jakby z daleka, usta ledwo się poruszają, brwi unoszą się na ułamek sekundy, 2,3–5,0 usta zamknięte, oczy zamknięte.

#### [UJ19-15](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena12.md#L293) · 05:54,433–05:57,533 · 3,100 s

„Jestem.” (okno Agi)

**IN–OUT** 0,950–4,050 · **Usta w klipie** 1,500–2,120 · **Mowa w scenie** 62,650–63,270

- **Kadr:** zbliżenie twarzy Agi (K-G), 3/4, patrzy w LEWO. Kamera statyczna. „EXACTLY ONE person”.
- **Sekunda po sekundzie:** 0–0,6 patrzy na jego twarz, 0,6–1,3 brwi unoszą się natychmiast, głowa lekko pochyla się ku niemu (w lewo) — ruch skończony PRZED oknem, 1,50–2,12 **mówi** miękko, z wydechem, 2,2–5,0 patrzy na jego twarz, usta lekko zaciśnięte, głowa zostaje pochylona.

#### [UJ19-16](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena12.md#L301) · 05:57,533–06:00,833 · 3,300 s

„Zostań.” (okno Pawła, oczy zamknięte)

**IN–OUT** 0,850–4,150 · **Usta w klipie** 1,500–2,380 · **Mowa w scenie** 65,850–66,730

- **Kadr:** DETAL twarzy Pawła (od ust do brwi), K-P na wysokości twarzy, 3/4 w PRAWO, oczy zamknięte — ciaśniej niż UJ19-14. Kamera statyczna. „EXACTLY ONE person”.
- **Sekunda po sekundzie:** 0–1,3 oczy zamknięte, płytki oddech, 1,50–2,38 **mówi** bardzo cicho, prośba, nie rozkaz, brwi ściągają się na ułamek sekundy, 2,4–5,0 twarz spokojna, oddech zwalnia, usta zamknięte.

#### [UJ19-17](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena12.md#L309) · 06:00,833–06:05,833 · 5,000 s

„Jestem tu. Nigdzie nie idę.” (okno Agi)

**IN–OUT** 0,500–5,500 · **Usta w klipie** 1,500–3,660 · **Mowa w scenie** 69,500–71,660

- **Kadr:** plan zbliżony Agi (od piersi, jak UJ19-04), K-G, 3/4, patrzy w LEWO, tło: okno. Kamera statyczna. „EXACTLY ONE person”.
- **Sekunda po sekundzie:** 0–1,3 patrzy na jego twarz, brwi ściągnięte, 1,50–3,66 **mówi** nisko, miękko, blisko szeptu, kontrolowanie, krótka pauza z małym wdechem między zdaniami, na ostatnich słowach ledwo widoczne drżenie ust, 3,7–6,0 usta zamknięte, przełyka, wzrok na jego twarzy, ręce bez ruchu (uścisk dopiero w UJ19-18, SCEN L1102, RZ-06).

#### [UJ19-18](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena12.md#L318) · 06:05,833–06:09,833 · 4,000 s

insert: Aga ściska jego rękę mocniej niż trzeba (bez mowy)

**IN–OUT** 0,000–4,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** detal dwóch złączonych dłoni na jasnej kołdrze przy brzegu łóżka, z boku i lekko z góry (pozycja K-A nisko), kamera statyczna, ŻADNEJ twarzy w kadrze (INS L90). Z prawej wchodzi rękaw białego fartucha i jej LEWA dłoń, z lewej — jego LEWA dłoń i przedramię (rękaw koszuli pacjenta wg referencji z sek. 5 pkt 1). „EXACTLY TWO hands: one woman's hand and one man's hand, no other hands, no faces”.
- **Start:** jej dłoń obejmuje od góry jego dłoń, spokojny chwyt.
- **Sekunda po sekundzie:** 0–1,5 bez ruchu, 1,5–3,0 jej palce powoli zaciskają się, kostki bieleją — mocniej niż trzeba, 3,0–4,0 uścisk trwa, jego dłoń bierna, palce lekko rozluźnione (nie odwzajemnia, nie puszcza).
- **Dźwięk:** bit monitora (metronom), ledwo słyszalny szelest pościeli przy zaciśnięciu (moment z klatek, ok. 1,5–2,0 s).
- **Koniec:** mocny uścisk trwa.

#### [UJ19-19](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena12.md#L331) · 06:09,833–06:12,833 · 3,000 s

„Monitor bije. Bije. Bije.” (bez mowy)

**IN–OUT** 0,500–3,500 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan ogólny jak UJ19-02 (K-A, `M14…widok_E`, ta sama wysokość co UJ19-02 — między nimi minęło 16 ujęć, więc nie ma efektu urwanej klatki). Pierwsza klatka: klatka-matka przerobiona na stan końcowy (oczy Pawła zamknięte, mocny uścisk, sek. 5 pkt 2c). Kamera statyczna. „EXACTLY TWO people”.
- **Start:** Paweł oczy zamknięte, nieruchomy, Aga siedzi, trzyma jego dłoń, patrzy na jego twarz.
- **Sekunda po sekundzie:** skoki EKG na ekranie (w głębi) dokładnie w 0,5 / 1,5 / 2,5 / 3,5 s, 0–4,0 nikt się nie rusza poza bardzo słabym oddechem Pawła (klatka unosi się ledwo — NIE pokazujemy śmierci, TECH L75) i cichym oddechem Agi.
- **Dźwięk:** trzy wyraźne uderzenia monitora nałożone na zmierzone skoki linii w części użytej w montażu (3 s), cisza między uderzeniami niewyciszana, wyjście do T−1 (domyślnie PT19-D: twarde cięcie po trzecim uderzeniu).
- **Koniec:** jak start (ostatnia klatka sceny).

<a id="blok6"></a>

## T−1 · Stan wyjątkowy · 06:12,833–06:31,833

**Muzyka w sekundach sceny** 6,500–11,910 · 50% amplitudy

### Akcja i dialog PL

```text
Kilka kanałów wyłączyło się bez wyjaśnienia. Zostały trzy.

Prezenterka -- ta sama bluzka drugi dzień z rzędu.
Premier na żywo -- blady, tygodniowy brak snu:

  PREMIER
  Ogłaszam stan wyjątkowy na terenie całego kraju.
  Wzywam wszystkich obywateli do...

Za plecami premiera -- kobieta. Wicepremier Wolska.
Obserwuje go. Wie, co będzie. Czeka.
Kamera ani razu nie trafia na jej twarz z bliska.
Ale stoi tam. Patrzy.
```

### Geografia i osie

**Studio informacyjne (M08) — ta sama geografia co w T-10.** Kierunki wg nazw widoków (widok_X = kamera patrzy na X). Ciemne
studio, czarne ściany i kratownica, u góry trzy prostokątne panele zimnego białego światła. Na PÓŁNOCY duża ściana wideo:
niebieskie trójkąty z cienkimi białymi liniami, BEZ tekstu, logo i map (sprawdzone na wszystkich pięciu widokach). Przed nią,
w poprzek, długie biurko: biały blat, front granatowy w srebrnej ramie, zwrócony na POŁUDNIE (do kamery 1), od strony
prezenterki (`widok_S`) wnęki na nogi. Podłoga ciemnoszara, błyszcząca, kable i płyta podłogowa. Kamera na statywie z
przodu-z lewej biurka (`glowny`, lewy dolny róg). **Krzesła na referencjach nie ma** (dodawane w ramach T-10, sek. 5 tamtej
karty, T-1 korzysta z tej samej poprawionej referencji). **Drzwi:** na żadnym widoku nie ma drzwi, nikt nie wchodzi ani nie
wychodzi. Kamera 1 = na wprost biurka od południa (`widok_N`) — z niej UJ21-01.

**Sala konferencyjna rządowa (BRAK REFERENCJI — do przygotowania, sek. 5).** Na podstawie planu (BEAT L13, L16, L34):
podwyższenie (estrada) z gładką, ciemną, neutralną ścianą-tłem za mówcą, na środku estrady podium (mównica) z kilkoma
mikrofonami na krótkich statywach, zimne, oficjalne światło z przodu. Bez okien w kadrze, bez flag, godła, logo i napisów
(Q-05, Q-08: flagi i godło = nowy fakt, domyślnie brak). Publiczność i dziennikarze poza kadrem (nikt z nich nie jest
widoczny). **Drzwi:** żadnych drzwi w kadrze, nikt nie wchodzi ani nie wychodzi. **Wolna podłoga:** estrada pusta poza
podium, nikt w sekwencji nie chodzi (premier stoi przy podium, Wolska stoi w miejscu), więc brak dróg do wyznaczenia.
**Ustawienie (stałe w UJ21-02 i UJ21-03):** premier stoi za podium, przodem do sali (na POŁUDNIE, do kamery A), Wolska stoi
ok. 1 krok za nim i ok. 1,5 m w bok, po jego LEWEJ ręce (dla widza z kamery A — z prawej), przodem do sali, głowę ma zwróconą
w jego stronę. Kamera A = na wprost podium z sali, na wysokości oczu (UJ21-02, plan średni). Kamera B = z przodu-z prawej
sali, ok. 40° od osi A, nieco dalej (UJ21-03, plan ogólny).

**Oś akcji:** UJ21-01 i UJ21-02 — jedna osoba, centralnie, patrzy w obiektyw/kartkę. UJ21-03 — premier zawsze w LEWEJ
trzeciej kadru, Wolska zawsze w PRAWEJ trzeciej, dalej od kamery niż on, on patrzy w kartkę/w dół, ona patrzy na niego (w
lewo kadru).

**Barwa:** studio — chłodne, twarde światło studyjne, granat i błękit jak na referencjach M08, sala — zimne, oficjalne
światło, szarości i granat, obraz czysty 16:9 (efekt „kadru telewizyjnego”, kompresja i ewentualny pasek — w montażu) —
każdy prompt.

### Kolejność cięć

#### [UJ21-01](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_wstawka_T1.md#L125) · 06:12,833–06:17,833 · 5,000 s

studio, prezenterka milczy w tej samej bluzce (bez mowy)

**IN–OUT** 0,000–5,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan zbliżony (od połowy tułowia w górę) z kamery 1, na wprost (`M08…widok_N` w wariancie „T-1”, sek. 5), poziom oczu, prezenterka centralnie, u dołu kadru krawędź białego blatu z jej złożonymi dłońmi, z PRAWEJ na blacie papierowy kubek i kilka rozrzuconych kartek, za nią nieostra niebieska ściana wideo. Kamera STATYCZNA, bez najazdu. „EXACTLY ONE person in the whole studio”.
- **Start:** siedzi już za środkiem biurka (nie wchodzi w kadr), patrzy prosto w obiektyw, dłonie złożone na blacie, usta zamknięte.
- **Sekunda po sekundzie:** 0–1,5 patrzy w obiektyw, powieki ciężkie, brwi proste, kąciki ust lekko w dół, nieruchoma, 1,5–3,0 cichy wdech nosem, ramiona minimalnie unoszą się, prostuje plecy, żuchwa lekko napięta, 3,0–3,6 jedno wolne mrugnięcie, 3,6–5,0 patrzy w obiektyw, spokojna twarz „profesjonalizmu trzymanego siłą woli”, oddech cichy. Dłonie, kubek i kartki nieruchome cały klip.
- **Dźwięk:** cisza studia (bardzo cichy pogłos pomieszczenia), BEZ wentylacji, szumu i buczenia — kontrola pasma < 200 Hz, brak SFX, brak muzyki. Twarde cięcie z OIT po trzecim uderzeniu monitora.
- **Koniec:** siedzi centralnie, patrzy w obiektyw, dłonie złożone na blacie, usta zamknięte.

#### [UJ21-02](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_wstawka_T1.md#L144) · 06:17,833–06:25,833 · 8,000 s

„Ogłaszam stan wyjątkowy… Wzywam wszystkich obywateli do…” (okno premiera)

**IN–OUT** 1,000–9,000 · **Usta w klipie** 2,500–7,910 · **Mowa w scenie** 6,500–11,910

- **Kadr:** plan średni (od pasa w górę) z kamery A, na wprost podium, poziom oczu (referencja sali, widok na wprost, sek. 5), premier centralnie za podium, blat podium i mikrofony w dolnej części kadru, kartka nad blatem w obu dłoniach, za nim gładka, ciemna ściana-tło estrady, lekko nieostra. Kamera STATYCZNA. Wolskiej NIE ma w kadrze. „EXACTLY ONE person, he appears ONCE, nobody else on the stage or in the frame”.
- **Start:** stoi już za podium (nie wchodzi), ciężar ciała oparty o podium, ramiona opadnięte, kartka w obu dłoniach, wzrok na kartce, usta zamknięte.
- **Sekunda po sekundzie:** 0–1,0 nieruchomo, wzrok na kartce (zapas montażowy), 1,0–2,5 cichy wdech nosem, palce lekko drżą na kartce, usta zamknięte (krótki szelest kartki ok. 1,2 s), 2,50–5,36 **mówi** pierwsze zdanie, płasko, wolno, bez retoryki, głos słaby, wzrok na kartce, jedno krótkie spojrzenie w obiektyw ok. 4,0–4,4 i z powrotem na kartkę, 5,36–5,60 krótka pauza: usta na chwilę zamknięte, słaby wdech (bez ruchu kartki), 5,60–7,91 **mówi** drugie zdanie, wolniej i jeszcze ciszej, na ostatnim słowie „do…” (ok. 7,4–7,9) unosi wzrok z kartki w obiektyw, brwi unoszą się o ułamek, głos gaśnie, 7,91–8,9 usta lekko rozchylone i NIERUCHOME, patrzy w obiektyw, płytki oddech, 8,4–8,9 kartka opuszcza się o kilka centymetrów, 8,9–10,0 stoi nieruchomo, usta zamykają się, wzrok w obiektyw.
- **Dźwięk:** głos (Audio 1, plik wchodzi na oś klipu w 2,50 s), szelest kartki ok. 1,2 s (na zmierzoną klatkę ruchu palców, jeśli w klatkach nie ma ruchu kartki — bez szelestu), tło: daleki, cichy „oddech sali” (szmer dużego pomieszczenia), BEZ buczenia, brak muzyki. Od 7,91 s tylko tło (cisza po słowach).
- **Koniec:** stoi za podium, patrzy w obiektyw, kartka w obu dłoniach nieco niżej, usta zamknięte.

#### [UJ21-03](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_wstawka_T1.md#L170) · 06:25,833–06:31,833 · 6,000 s

Wolska za premierem; „Ale stoi tam. Patrzy.” (bez dźwięku mowy)

**IN–OUT** 0,000–6,000 · **Usta w klipie** 0–2 bezgłośnie · **Mowa w scenie** bez kwestii

- **Kadr:** plan ogólny z kamery B (z przodu-z prawej sali, ok. 40° od osi UJ21-02, poziom oczu), w kadrze estrada, podium, ściana-tło i dwie osoby, obie widoczne od stóp do głowy, premier za podium w LEWEJ trzeciej, w półprofilu (`PREMIER_55_3_4_lewo`/`_sylwetka`, twarzą w lewo kadru), Wolska w PRAWEJ trzeciej, krok za nim i ok. 1,5 m w bok, dalej od kamery niż on, jej postać ok. 1/3 wysokości kadru, twarz mała. Kamera STATYCZNA: bez najazdu, bez zmiany ostrości na jej twarz (Z07). „EXACTLY TWO people, each appears ONCE, nobody close to the camera, no shoulder or head in the foreground”.
- **Start:** = pierwsza klatka, ta sama chwila co koniec UJ21-02, widziana z boku.
- **Sekunda po sekundzie:** 0–0,5 premier opuszcza wzrok z sali na kartkę, 0,0–2,0 jego usta poruszają się BEZ dźwięku (dokańcza zdanie, niesłyszalne, Q-04 B planu), 2,0 usta zamykają się i od tej chwili są zamknięte do końca, 2,0–2,6 płytki wdech, 2,6–6,0 stoi nieruchomo, wzrok w dół i przed siebie, twarz bez wyrazu, kartka nisko w obu dłoniach. Wolska przez cały klip stoi w tym samym miejscu, wyprostowana, ciężar na obu stopach, dłonie złożone z przodu, głowa zwrócona w lewo kadru (na premiera): 0–4,0 bez ruchu głowy i bez mrugania, 4,0–4,6 jedno wolne mrugnięcie, 4,6–6,0 wzrok bez zmian, usta zamknięte. Nikt nie robi kroku.
- **Dźwięk:** ten sam daleki „oddech sali” co w UJ21-02, bez zmian poziomu do 5,0 s, 5,0–6,0 tło cichnie do ciszy (w montażu). Wyjście do S17 na pusty dźwięk korytarza.
- **Koniec:** premier nieruchomo za podium (lewa trzecia), usta zamknięte, Wolska stoi w prawej trzeciej i patrzy na niego.

<a id="blok7"></a>

## S17 · Korytarz o świcie · 06:31,833–07:17,833

**Muzyka w sekundach sceny** 9,000–34,050 · 50% amplitudy

### Akcja i dialog PL

```text
INT. SZPITAL BIELAŃSKI, KORYTARZ -- ŚWIT
T0

  Aga siedzi na krześle przy ścianie. Oczy suche.
  Za zmęczona na płacz.

Joanna podchodzi. Siada obok. Cisza.

  JOANNA (cicho)
  O której?

  AGA
  O czwartej czternaście.

  (Paweł umiera o 4:14 w dniu T0 -- Zero Day. ECHO-111.)

Joanna kiwa głową.

  AGA (po długiej chwili)
  Ilu mamy nowych od północy?

  JOANNA
  Nie liczyłam.

  AGA
  Policz. I przygotuj drugie piętro -- będziemy
  potrzebować miejsca.

Aga wstaje. Prostuje się.
I idzie dalej.

Widz widzi jej plecy, jak idzie korytarzem.
Nie odwraca się.
```

### Geografia i osie

**Korytarz oddziału (M06), świt.** Na `swit_pusty` / `glowny` (patrzymy na PÓŁNOC): po LEWEJ cała ściana wysokich okien
(zachód, za szybą bloki i drzewa, niebo blade, lekko różowe o świcie), po PRAWEJ ściana z drzwiami sal (wschód, szare drzwi
z wąską pionową szybką, klamka przy krawędzi północnej, nad drzwiami pusta biała tabliczka), wzdłuż prawej ściany biała
poręcz. Pod poręczą przy prawej ścianie stoją **3 osobne szare krzesła** (szare siedzisko i oparcie, chromowana rama na
płozach), ustawione rzędem wzdłuż ściany, zaraz na POŁUDNIE od krzeseł (bliżej kamery na `swit_pusty`) — drzwi sali,
ZAMKNIĘTE przez całą scenę. Na końcu północnym podwójne drzwi z niebieską tabliczką (bez napisu). `widok_E` = widok na
POŁUDNIE: drzwi po LEWEJ, okna po PRAWEJ, na końcu korytarza duże okno (jasne światło) — kierunek odejścia Agi. Na `widok_E`
stoją dwa wózki zabiegowe i drugi rząd krzeseł — do usunięcia (sek. 5, pkt 2). Uwaga: `widok_S` pokazuje koniec ze
schodami i okna po lewej, co nie zgadza się z `widok_E` (okno na końcu) — `widok_S` NIE jest używany.
**Wolna podłoga:** środek korytarza (ok. 3 m szerokości) między krzesłami a oknami jest pusty — droga Joanny (z północy, ok.
1 m przed krzesłami) i droga Agi (na południe, środkiem korytarza). Nikt nie przechodzi między krzesłami ani za nimi.

**Miejsca siedzące:** Aga — krzesło POŁUDNIOWE (najbliżej drzwi sali, na `swit_pusty` najbliższe kamery), Joanna — krzesło
ŚRODKOWE, krzesło północne puste przez całą scenę.

**Oś akcji S17:** w ujęciach frontalnych (kamera przy oknach, patrzy na ścianę z krzesłami) północ = LEWA strona
kadru, południe = PRAWA. Aga zawsze po PRAWEJ, Joanna po LEWEJ. Joanna nadchodzi z LEWEJ (z północy). Aga wstaje i obraca
się w PRAWO (na południe) i odchodzi na południe (w UJ20-11 od kamery w głąb, ku oknu na końcu). W zbliżeniach: Joanna
patrzy w PRAWO (na Agę), Aga patrzy przed siebie (ku oknom), w kadrze lekko w LEWO, a w K05 przenosi wzrok dalej w lewo na
Joannę. Nikt nie patrzy w kamerę.

**Barwa:** teraźniejszość, chłodna: blade, chłodne, niebieskawe światło świtu z okien, świetlówki przygaszone, lekko różowe
niebo za szybą, bez ciepłych tonów i bez wyblaknięcia P1. Kamera chłodna, stabilna, STATYCZNA we wszystkich ujęciach
([NOTA] L14) — każdy prompt.

### Kolejność cięć

#### [UJ20-01](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena13.md#L117) · 06:31,833–06:34,833 · 3,000 s

Aga sama na krześle (bez mowy)

**IN–OUT** 0,500–3,500 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan ogólny wzdłuż korytarza na północ (`M06…swit_pusty`), kamera statyczna na wysokości oczu stojącego, z południa. Aga ok. 1/3 wysokości kadru, w PRAWEJ połowie, na krześle najbliższym kamery, widać ją w 3/4 z profilu (twarz zwrócona w LEWO, ku oknom). Korytarz w głębi pusty. „EXACTLY ONE person”.
- **Start:** Aga już siedzi (nie siada), plecy lekko oparte o ścianę pod poręczą, dłonie na kolanach, wzrok przed siebie ku oknom, pozostałe dwa krzesła puste.
- **Sekunda po sekundzie:** 0–4,0 bez ruchu poza płytkim, wolnym oddechem, ok. 2,0 jedno wolne mrugnięcie, powieki ciężkie, oczy suche, kąciki ust lekko opuszczone, usta zamknięte cały klip.
- **Dźwięk:** cisza korytarza o świcie (z przerwami ciszy, bez buczenia), BEZ bitu monitora od pierwszej klatki (cięcie z T−1). Bez kroków, bez muzyki.
- **Koniec:** Aga siedzi jak na starcie.
- **Montaż:** wycinamy pierwszą 1,0 s (zapas), zostają 3 s.

#### [UJ20-02](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena13.md#L132) · 06:34,833–06:39,833 · 5,000 s

Joanna podchodzi i siada obok; cisza (bez mowy)

**IN–OUT** 0,000–5,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan średni szeroki, FRONTALNIE: kamera przy ścianie z oknami, patrzy na ścianę z krzesłami (referencja frontalna do przygotowania, sek. 5 pkt 1). W kadrze trzy krzesła pod poręczą, z PRAWEJ za krzesłem Agi zamknięte drzwi sali. Kamera STATYCZNA. „EXACTLY TWO people, each appears ONCE, nobody close to the camera”.
- **Start:** Aga siedzi po PRAWEJ, twarzą do kamery (wzrok przed siebie, ponad kamerą), dłonie na kolanach. Joanna poza kadrem przy LEWEJ krawędzi.
- **Sekunda po sekundzie:** 0–0,4 nic się nie dzieje, 0,4–2,2 Joanna wchodzi w kadr z LEWEJ krawędzi, w profilu (idzie w prawo), spokojnie i cicho (nie biegnie), po wolnej podłodze ok. 1 m przed krzesłami (NIE między krzesłami a ścianą), patrzy na Agę, brwi lekko ściągnięte, mija krzesło północne i zatrzymuje się przed krzesłem ŚRODKOWYM, 2,2–2,7 obraca się plecami do ściany (twarzą do kamery), 2,7–3,3 siada na środkowym krześle, nie dotykając Agi, dłonie kładzie na kolanach, krzesło nie przesuwa się, 3,3–5,0 obie siedzą i patrzą przed siebie, cisza, ok. 2,0 Aga ledwie widocznie oddycha głębiej, głowy NIE odwraca do Joanny. Usta obu zamknięte cały klip.
- **Dźwięk:** tło jak UJ20-01, cichy szelest tuniki Joanny przy siadaniu (moment z klatek, ok. 3,0 s). Kroków NIE dodajemy.
- **Koniec:** = ostatnia klatka: Joanna (L) i Aga (P) siedzą obok siebie.

#### [UJ20-03](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena13.md#L153) · 06:39,833–06:42,833 · 3,000 s

„O której?” (okno Joanny)

**IN–OUT** 0,500–3,500 · **Usta w klipie** 1,500–2,170 · **Mowa w scenie** 9,000–9,670

- **Kadr:** zbliżenie JOANNY samej (od piersi w górę), 3/4, patrzy w PRAWO (na Agę poza kadrem z prawej), kamera z przodu i z lewej strony Joanny (od okien, od północy), tło: jasna ściana z poręczą, nieostra. Bez ramienia Agi. Kamera statyczna. „EXACTLY ONE person”. Referencja: `JOANNA_40plus_3_4_prawo`, `_glowny`.
- **Start:** siedzi, dłonie na kolanach (poza dolną krawędzią kadru), patrzy na Agę.
- **Sekunda po sekundzie:** 0–1,3 patrzy w prawo, nieruchoma, ok. 1,2 cichy wdech, 1,50–2,17 **mówi cicho** (półgłosem, ostrożnie), brwi lekko uniesione w środku, 2,2–4,0 usta zamknięte, wzrok na Adze, czeka, ok. 3,0 jedno wolne mrugnięcie.
- **Koniec:** Joanna siedzi, patrzy w prawo, usta zamknięte.

#### [UJ20-04](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena13.md#L165) · 06:42,833–06:45,833 · 3,000 s

„O czwartej czternaście.” (okno Agi)

**IN–OUT** 0,500–3,500 · **Usta w klipie** 1,500–3,150 · **Mowa w scenie** 12,000–13,650

- **Kadr:** zbliżenie AGI samej (od piersi), 3/4 w LEWO: kamera z przodu i z prawej (od okien, od południa), Aga patrzy przed siebie (ku oknom), NIE na Joannę, tło: jasna ściana z poręczą, nieostra krawędź zamkniętych szarych drzwi przy prawej krawędzi kadru. Kamera statyczna. „EXACTLY ONE person”. Referencja: `AGA_dzis34_3_4_lewo` (siedząca), `_glowny`.
- **Start:** siedzi, stetoskop na szyi, identyfikator na kieszonce, oczy suche, wzrok przed siebie.
- **Sekunda po sekundzie:** 0–1,3 bez ruchu, ok. 1,2 krótki wydech, 1,50–3,15 **mówi** płasko, równo, jak odczyt faktu, usta poruszają się oszczędnie, brwi bez ruchu, głos nie drży, przy „czternaście” szczęka lekko się napina, 3,2–4,0 usta zamknięte, mały przełyk, wzrok przed siebie.
- **Koniec:** Aga siedzi, wzrok przed siebie.

#### [UJ20-05](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena13.md#L177) · 06:45,833–06:48,833 · 3,000 s

Joanna kiwa głową (bez mowy)

**IN–OUT** 0,500–3,500 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** Joanna sama, ten sam kąt co UJ20-03, ale plan nieco SZERSZY (od pasa, widać dłonie na kolanach) — różnica wielkości planu po cięciu przez UJ20-04. Kamera statyczna. „EXACTLY ONE person”.
- **Start:** jak koniec UJ20-03.
- **Sekunda po sekundzie:** 0–2,0 patrzy w prawo na Agę, usta zamknięte, 2,0–3,0 kiwa głową JEDEN raz, powoli, brwi lekko w górę i opadają, 3,0–4,0 wzrok opada na chwilę w dół, cichy wydech. Usta zamknięte cały klip.
- **Dźwięk:** tło jak UJ20-01, bez innych efektów.
- **Koniec:** Joanna siedzi, dłonie na kolanach, wzrok lekko w dół.

#### [UJ20-06](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena13.md#L187) · 06:48,833–06:52,833 · 4,000 s

„po długiej chwili” — cisza we dwie (bez mowy)

**IN–OUT** 0,000–4,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan średni, dwójka Z UKOSA: kamera przy oknach, ok. 30° na północ od osi krzeseł, na wysokości oczu siedzących, ok. 3 m od krzeseł, Joanna (L) bliżej kamery, Aga (P) dalej, obie widoczne w całości od kolan w górę, bez zasłaniania się. Kamera statyczna. „EXACTLY TWO people, each appears ONCE, nobody close to the camera”.
- **Start:** = koniec UJ20-05: obie siedzą, dłonie na kolanach.
- **Sekunda po sekundzie:** 0–4,0 nikt się nie rusza poza oddechem, ok. 2,0 Aga mały przełyk, ok. 3,0 Joanna zerka na Agę i wraca wzrokiem przed siebie. Usta obu zamknięte cały klip.
- **Dźwięk:** cisza korytarza wyraźna (z przerwami ciszy), nic jej nie przykrywa.
- **Koniec:** obie siedzą jak na starcie.

#### [UJ20-07](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena13.md#L198) · 06:52,833–06:57,833 · 5,000 s

„Ilu mamy nowych od północy?” (okno Agi)

**IN–OUT** 0,500–5,500 · **Usta w klipie** 1,500–3,380 · **Mowa w scenie** 22,000–23,880

- **Kadr:** zbliżenie Agi, ten sam kąt co UJ20-04, nieco BLIŻEJ (od ramion w górę) — inna wielkość planu. Kamera statyczna. „EXACTLY ONE person”.
- **Start:** siedzi, wzrok przed siebie, oczy suche.
- **Sekunda po sekundzie:** 0–1,3 bez ruchu, ok. 1,1–1,4 słyszalny wdech (klatka piersiowa unosi się), 1,50–3,38 **mówi** cicho, płasko, jakby w przestrzeń, nie do Joanny, brwi bez ruchu, 3,4–6,0 usta zamknięte, wzrok trwa przed siebie, wolny oddech.
- **Koniec:** Aga siedzi, wzrok przed siebie.

#### [UJ20-08](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena13.md#L210) · 06:57,833–07:00,833 · 3,000 s

„Nie liczyłam.” (okno Joanny)

**IN–OUT** 0,500–3,500 · **Usta w klipie** 1,500–2,500 · **Mowa w scenie** 27,000–28,000

- **Kadr:** zbliżenie Joanny jak UJ20-03 (od piersi), patrzy w PRAWO. Kamera statyczna. „EXACTLY ONE person”.
- **Start:** siedzi, patrzy na Agę.
- **Sekunda po sekundzie:** 0–1,3 patrzy na Agę, 1,50–2,50 **mówi** cicho, prosto, bez usprawiedliwiania się, brwi lekko ściągnięte (powaga, nie wina), 2,5–4,0 usta zamknięte, wzrok na Adze, cichy oddech.
- **Koniec:** Joanna siedzi, patrzy w prawo.

#### [UJ20-09](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena13.md#L219) · 07:00,833–07:06,833 · 6,000 s

„Policz. I przygotuj drugie piętro — będziemy potrzebować miejsca.” (okno Agi)

**IN–OUT** 0,500–6,500 · **Usta w klipie** 1,500–5,550 · **Mowa w scenie** 30,000–34,050

- **Kadr:** zbliżenie Agi, kąt jak UJ20-04 (od piersi, ten sam co -04, ale -07 był bliżej — nie trzy razy z rzędu ten sam). Kamera statyczna. „EXACTLY ONE person”.
- **Start:** siedzi, wzrok przed siebie, dłonie na kolanach (poza kadrem).
- **Sekunda po sekundzie:** 0–1,3 bez ruchu, ok. 1,2 głębszy wdech, 1,50–2,05 **„Policz.”** — przy tym słowie wzrok przesuwa się dalej w LEWO, na Joannę poza kadrem (pierwszy raz w scenie), głowa obraca się lekko w lewo, brwi opuszczone w skupieniu, 2,05–2,43 pauza, wzrok na Joannie, usta zamknięte, 2,43–3,72 **„I przygotuj drugie piętro”**, szczęka napięta, 3,72–3,86 krótka pauza (myślnik), 3,86–5,55 **„będziemy potrzebować miejsca.”** ciszej i niżej, wzrok odpływa z powrotem przed siebie, głowa wraca, 5,6–7,0 usta zamknięte, spokojny oddech.
- **Koniec:** Aga siedzi, wzrok przed siebie (NIE wstaje w tym klipie).

#### [UJ20-10](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena13.md#L234) · 07:06,833–07:10,833 · 4,000 s

Aga wstaje i prostuje się (bez mowy)

**IN–OUT** 0,000–4,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan pełny FRONTALNIE (jak UJ20-02, ale szerzej i niżej — kamera na wysokości bioder): obie postacie od stóp do głów, trzy krzesła, z PRAWEJ zamknięte drzwi sali. Kamera STATYCZNA. „EXACTLY TWO people, each appears ONCE, nobody close to the camera”.
- **Start:** obie siedzą, dłonie na kolanach.
- **Sekunda po sekundzie:** 0–1,0 Aga siedzi: oddech się zacina, brwi unoszą się w środku, oczy zamykają się na ułamek sekundy, usta się napinają — chce się zatrzymać i nie pozwala sobie ([POD] L131), 1,0–1,6 kładzie obie dłonie na kolanach i pochyla się lekko do przodu, 1,6–2,6 wstaje jednym ruchem prosto w górę, stopy w miejscu, krzesło się NIE przesuwa, 2,6–3,2 prostuje plecy, ręce opadają wzdłuż ciała, 3,2–4,0 obraca się w miejscu o ćwierć obrotu w PRAWO (profil w prawo), szczęka napięta, oczy suche, NIE robi kroku. Joanna cały klip siedzi, wzrok idzie za Agą w górę, usta zamknięte.
- **Dźwięk:** szelest fartucha przy wstawaniu (moment z klatek, ok. 2,0 s), bez odgłosu przesuwanego krzesła.
- **Koniec:** = ostatnia klatka.

#### [UJ20-11](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena13.md#L254) · 07:10,833–07:17,833 · 7,000 s

Aga odchodzi korytarzem, nie odwraca się (bez mowy)

**IN–OUT** 0,000–7,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan ogólny od tyłu wzdłuż korytarza na POŁUDNIE (referencja `M06…widok_E` po przygotowaniu: świt, bez wózków, bez krzeseł w kadrze — sek. 5 pkt 2): drzwi sal po LEWEJ, okna po PRAWEJ, duże okno na końcu. Kamera STATYCZNA (bez jazdy za Agą — [NOTA] L14), na wysokości oczu. Krzesła i Joanna są za kamerą, poza kadrem. „EXACTLY ONE person in the corridor”.
- **Start:** Aga stoi tyłem do kamery ok. 2,5 m od niej, w lewej połowie kadru (przy ścianie z drzwiami), widoczna od stóp do głów, ręce wzdłuż ciała, stetoskop widoczny na karku.
- **Sekunda po sekundzie:** 0–0,5 stoi, 0,5–7,0 idzie równym krokiem, nie przyspiesza i nie zwalnia, środkiem korytarza (po wolnej podłodze, ok. 1 m od ściany z drzwiami) w głąb, od kamery, ku oknu na końcu, mija po lewej 2–3 ZAMKNIĘTE drzwi sal, plecy proste, ramiona opuszczone, głowa nieruchoma, ok. 7,0 jest ok. 12–15 m od kamery (ok. 1/6 wysokości kadru) — nie dochodzi do okna, nie skręca, NIE odwraca się, widoczna do ostatniej klatki.
- **Dźwięk:** równe kroki Agi oddalające się (cichnące z odległością) — jedyny wyraźny dźwięk ([DZW] L37), nałożone na zmierzone klatki stawiania stóp, tło jak UJ20-01. Do potwierdzenia (D3).
- **Koniec:** Aga mała w głębi, tyłem, wciąż idzie, korytarz poza nią pusty. Cięcie do WSTAWKI T-1 (CUT TO, [PRZ] L152–L154).

<a id="blok8"></a>

## S18 · Zero Day · 07:17,833–08:55,533

**Muzyka w sekundach sceny** 48,000–87,710 · 50% amplitudy

### Akcja i dialog PL

```text
MONTAŻ -- T0

  Muzyka: narasta od zera. Smyczki, cisza, smyczki.

Mapa świata. Pomarańczowa -- od brzegów ku środkowi.
Pierwsze czerwone punkty. Przy każdym z nich -- sygnał syreny alarmowej.
Cichy. Odległy. Powtarzający się.

WHO. Kobieta na podium. Czyta coś z kartki.
Nie może skończyć. Ktoś jej podaje szklankę wody.

Ulice Warszawy. Puste. Jeden pies bez smyczy.

Centrum PSE. Marta i dwie kobiety przy konsolach.
Osiemdziesiąt procent stanowisk pustych.
Zostawione kubki. Krzesło przewrócone.

Szpital. Aga biegnie korytarzem.
Biegnie i nie zatrzymuje się.

Mieszkanie Karoliny. Karolina siedzi na podłodze pod oknem.
Telefon w ręce. Czarny ekran.
Sweter Michała leży na fotelu.
Żółty. Z dinozaurem.

Vera w anonimowym hotelu w Oslo. Telewizor. Mapa świata.
Na jej twarzy -- nie triumf. Absolutna, zimna pustka.
Jakby dopiero teraz rozumiała pełną wagę tego, co zrobiła.

Centrum dowodzenia ESA, Darmstadt. Kobieta przy konsoli.
Miga ekran: "ARES IV -- SIGNAL INTERRUPTED."
Kobieta wpatruje się w ekran.

Genewa. Konferencja prasowa WHO. Ta sama kobieta, co wcześniej
przy podium -- teraz skończyła czytać. Podnosi głowę.

  RZECZNIK WHO (po angielsku -- napisy polskie)
  Wirus Y. Klinicznie HYV-1. Śmiertelność u mężczyzn:
  sto procent. Nie odnotowano żadnego przypadku przeżycia.

Sala bez pytań. Cisza zamiast pytań.

Powrót do Marty. Siedzi sama przy głównej konsoli.
Mapa za nią prawie cała pomarańczowa.
Kilkanaście czerwonych punktów -- każdy z sygnałem alarmowym.
Od brzegów ku środkowi. Jeszcze nie wszystko. Ale już wiadomo.

Marta podnosi głowę. Patrzy na mapę.

Karolina. Siedzi na podłodze pod oknem.
Sweter Michała leży na fotelu.
Żółty. Z dinozaurem.

Cięcie.

Aga -- przy stole w laboratorium.
Na ekranie dwie sekwencje genetyczne, ułożone obok siebie.
Porównuje je. Ręce się nie trzęsą.
Patrzy na wynik.

  AGA (szeptem, do siebie)
  To niemożliwe.

Vera -- w hotelu. Telewizor wyłączony.
Patrzy na własne dłonie.

Czarny ekran.
```

### Geografia i osie

**Mapa świata (UJ22-01).** Brak referencji. Płaska, stylizowana mapa kontynentów bez granic państw, nazw, siatki i legendy;
tło ciemne (ocean), lądy szare, pomarańcz rozlewa się od wybrzeży do wnętrza lądów. Ten sam styl mapy ma być w telewizorze
Very (UJ22-07: na `M21…glowny/widok_N` w TV widać już mapę świata z pomarańczowymi plamami — zgodne).

**Sala konferencyjna WHO, Genewa (M20).** Widok `glowny`/`widok_N` (z sali na scenę): rzędy szarych foteli z przejściem
środkiem, z przodu niska scena, na scenie mównica z mikrofonem, za nią jasnoniebieska ściana z ekranem, LEWA ściana —
wysokie okna (miasto za szybą), kamery TV na statywach przy lewej ścianie przed sceną, głośniki po prawej stronie sceny.
Widok `widok_S` (zza mównicy na salę): mównica na pierwszym planie, za nią rzędy foteli i okna w ścianie tylnej. Drzwi: nie
widać ich na żadnym widoku — w kadrach nie ma drzwi. **Mównica na starcie UJ22-02: bez szklanki** (na `glowny` blat mównicy
pusty, tylko mikrofon). Strona szklanki (stała): z widoku sali — PRAWA strona blatu (= lewa ręka mówczyni), z widoku zza
mównicy (`widok_S`) — LEWA strona blatu.

**Centrum PSE (M02, wersja PL).** Widok `glowny`/`zero_day` (z narożnika przy szklanych drzwiach): na ścianie czołowej
telebim z mapą POLSKI, PRAWA ściana — okna, z PRAWEJ na pierwszym planie przeszklona ściana ze szklanymi drzwiami
(ZAMKNIĘTE przez całą sekwencję, nikt ich nie dotyka), przy LEWEJ ścianie szara szafa, kilka rzędów konsol z monitorami;
monitory odwrócone ekranami ku kamerze, krzesła operatorów po stronie kamery — **operatorzy siedzą tyłem/bokiem do kamery,
twarzą do telebimu**. Na `zero_day`: przewrócone krzesło na podłodze w przejściu na środku pierwszego planu, kubki na
blatach (dwa na biurku z lewej, jeden przy centralnej konsoli), kartki. Główna konsola Marty = środkowe biurko w drugim
rzędzie (dwa monitory, telefon, kubek). Widok `widok_W` (z boku): telebim po PRAWEJ w głębi, rzędy konsol w poprzek kadru.
Nikt w tej sekwencji nie chodzi po sali PSE.

**Ulica Warszawy (M01 `zero_day`, Nowy Świat).** Fasady kamienic równolegle do kadru, w głębi, z LEWEJ kawiarnia z pustymi
stolikami i krzesłami na chodniku i księgarnia, na środku drewniane drzwi z trzema schodkami, jezdnia z kostki z poziomymi
torami tramwajowymi na pierwszym planie, ciepłe, niskie słońce, cień na jezdni. **Pies (mały, rudy) stoi na chodniku na
prawo od schodków** — to jedyny pies w ujęciu.

**Korytarz szpitala (M06).** Długi korytarz: LEWA ściana (patrząc wzdłuż, `glowny`) — okna, PRAWA — drzwi sal, krzesła
przy ścianie i wózek zabiegowy. Widok `widok_W` = kamera po stronie drzwi, patrzy na ścianę z oknami: między kamerą a oknami
**wolna podłoga bez mebli** — po niej biegnie Aga, z lewej do prawej. Krzesła i wózek są za kamerą (nie w kadrze).

**Pokój Karoliny (M16 `zero_day`).** Widok od drzwi (otwarte skrzydło przy LEWEJ krawędzi kadru, nieruchome): na wprost okno,
pod nim kaloryfer, z LEWEJ regał z książkami, pod oknem z lewej mały okrągły stolik (do usunięcia, sek. 5), z PRAWEJ od okna
zielony fotel w kwiaty, na nim ŻÓŁTY sweter Michała z zielonym dinozaurem w okularach (dinozaur przodem do kamery), dalej
z prawej biurko z laptopem i lampką, łóżko na prawym pierwszym planie, dywan na środku. Na referencji telefon leży na
podłodze — w wideo telefon jest w dłoniach Karoliny (usunąć z podłogi, sek. 5). Pora: półmrok (do poprawy, sek. 5).

**Pokój hotelowy, Oslo (M21).** Noc. Drzwi wejściowe przy LEWEJ krawędzi (`glowny`), szafa i lustro przy drzwiach;
na wprost okno z zasłonami, za nim nocne miasto, podwójne łóżko na środku, lampki nocne, PRAWA ściana — komoda z dużym
telewizorem zwróconym ku łóżku, fotel w narożniku przy oknie. Drzwi pokoju ZAMKNIĘTE w obu ujęciach. Vera siedzi na brzegu
łóżka, na rogu od strony telewizora, twarzą ku telewizorowi (w prawo z `widok_N`).

**Centrum ESA, Darmstadt (M22).** Ciemna sala, rzędy konsol z jasnymi ekranami, nad nimi duże ekrany, na referencji wysokie
okna z gwiazdami i ekrany z orbitami — DO USUNIĘCIA (sek. 5): okna zastąpione ścianą/zasłoniętymi żaluzjami, duże ekrany
ciemne lub z prostymi wykresami bez kosmosu. Kobieta siedzi przy konsoli na pierwszym planie.

**Laboratorium Agi (M23).** Widok `glowny` (od drzwi): na pierwszym planie z LEWEJ otwarte skrzydło drzwi z klamką
(nieruchome przez oba ujęcia, nikt przez nie nie wchodzi), z PRAWEJ zasłona, na wprost biały blat pod oknem: mikroskop,
monitor z kolorowymi pasami (sekwencje — nieczytelne, dobre), statyw z probówkami, roślina, turkusowy taboret przed
blatem. Widok `widok_E`: blat po skosie, monitor zwrócony w lewo, Aga na taborecie przed monitorem.

**Oś akcji (stała):** rzeczniczka patrzy w salę lekko w LEWO od obiektywu (UJ22-02, UJ22-09), Marta i kobiety PSE patrzą
w PRAWO/w głąb ku telebimowi, Aga biegnie z LEWEJ do PRAWEJ, Karolina z LEWEJ, fotel z PRAWEJ, Vera zwrócona w PRAWO ku
telewizorowi, kobieta ESA — twarz z LEWEJ, ekran z PRAWEJ, Aga w laboratorium — twarz z LEWEJ, monitor z PRAWEJ.

**Barwa i kamera (każdy prompt):** chłodna, stonowana paleta, kamera stabilna i statyczna („as if it stopped breathing”),
bez muzyki w klipie, bez logo, bez czytelnego tekstu, „No cut inside the clip”. Światło każdego miejsca jak na jego
referencji (WHO dzienne, PSE chłodne robocze, ulica ciepłe niskie słońce, hotel nocne z lampką i poświatą TV, ESA ciemne,
laboratorium dzienne chłodne).

### Kolejność cięć

#### [UJ22-01](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena14.md#L183) · 07:17,833–07:22,833 · 5,000 s

mapa świata, pierwsze czerwone punkty (bez mowy)

**IN–OUT** 0,000–5,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** mapa na cały kadr, kamera statyczna (Q-02 A). Brak referencji miejsca → pierwsza klatka z Seedream (sek. 5 pkt 1).
- **Start:** = pierwsza klatka: ciemny ocean, szare lądy, pomarańczowe pasy tylko wzdłuż wybrzeży, zero punktów.
- **Sekunda po sekundzie:** 0–5,0 pomarańcz powoli i równomiernie wnika od wybrzeży w głąb lądów (nie skacze, nie pulsuje), 2,0 pierwszy mały czerwony punkt zapala się w głębi jednego kontynentu i zostaje, 3,0 drugi punkt na innym kontynencie, 4,0 trzeci, 4,0–5,0 kolor dalej się rozlewa, mapa NIE jest cała pomarańczowa.
- **Dźwięk:** przy każdym punkcie (ok. 2,0 / 3,0 / 4,0 s, wg klatek zapalenia) cichy, odległy sygnał syreny, powtarzający się, tło: cisza (bez szumu i buczenia — pomiar < 200 Hz). Muzyka (pierwszy smyczek) tylko w montażu.
- **Koniec:** mapa z pomarańczem w ok. 1/3 lądów i trzema czerwonymi punktami.

#### [UJ22-02](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena14.md#L194) · 07:22,833–07:28,833 · 6,000 s

rzeczniczka nie może skończyć; szklanka wody (bez mowy)

**IN–OUT** 0,500–6,500 · **Usta w klipie** 0–2 bezgłośnie · **Mowa w scenie** bez kwestii

- **Kadr:** plan średni (od pasa, mównica w dolnej części kadru), kamera statyczna na wysokości oczu z przejścia między fotelami, na wprost sceny (`M20…glowny`/`widok_N`), za nią niebieska ściana. Rzeczniczka centralnie, patrzy w dół na kartkę, ciało lekko w lewo (`RZECZNICZKA…_glowny`, `_3_4_lewo`). „EXACTLY ONE person, only a hand and forearm of a second person enter from the right edge at the height of the lectern, nobody close to the camera.”
- **Start:** stoi za mównicą, kartka A4 w obu dłoniach na wysokości piersi, blat mównicy bez szklanki.
- **Sekunda po sekundzie:** 0–2,0 czyta wzrokiem, usta poruszają się bezgłośnie przy czytaniu (słów nie słychać — audio klipu nie jest używane), 2,0 usta zatrzymują się w pół słowa, krótki wdech, brwi lekko w górę, 2,0–3,4 wzrok unosi się znad kartki w przestrzeń, przełyka ślinę, usta zaciśnięte, 3,4–4,2 z PRAWEJ krawędzi kadru, na wysokości blatu, wsuwa się dłoń w ciemnym rękawie ze szklanką wody i zatrzymuje przy jej lewym boku, 4,2–4,8 rzeczniczka puszcza kartkę LEWĄ ręką (kartka zostaje w prawej) i lewą ujmuje szklankę, dłoń podająca wycofuje się w prawo za krawędź kadru, 4,8–5,6 stawia szklankę na PRAWEJ (z widoku kamery) stronie blatu, nie pije, 5,6–7,0 stoi nieruchomo, wzrok na szklance, płytki oddech, usta zamknięte.
- **Dźwięk:** szelest kartki (ok. 0,5 s), stuk szklanki o blat (moment postawienia z klatek, ok. 5,3 s), tło: szmer dużej sali, cichy, bez buczenia.
- **Koniec:** stoi za mównicą, kartka w prawej dłoni, szklanka na prawej stronie blatu.

#### [UJ22-03](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena14.md#L215) · 07:28,833–07:33,833 · 5,000 s

puste ulice Warszawy, jeden pies (bez postaci)

**IN–OUT** 0,000–5,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan szeroki, kamera statyczna na wysokości oczu (`M01_NOWY_SWIAT_zero_day`, bez zmian kadru). Pusto: bez ludzi, samochodów, tramwaju.
- **Start:** = referencja: pies stoi na chodniku na prawo od schodków, bokiem do kamery.
- **Sekunda po sekundzie:** 0–1,0 pusto, pies stoi, unosi łeb, 1,0–3,0 pies schodzi z krawężnika i truchta (nie pędzi) ukośnie przez jezdnię w prawo i w stronę kamery, po kostce, przecina tory, ok. 3,0 wybiega za PRAWĄ krawędź kadru, 3,0–5,0 pusta ulica, nic się nie rusza poza cieniem.
- **Dźwięk:** stukot pazurów po kostce 1,0–3,0 (z klatek), wiatr, w tle odległa syrena alarmowa (Q-03 / BEAT L21).
- **Koniec:** pusta ulica, pies poza kadrem.

#### [UJ22-04](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena14.md#L228) · 07:33,833–07:39,833 · 6,000 s

centrum PSE: trzy kobiety, puste stanowiska (bez mowy)

**IN–OUT** 0,000–6,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan szeroki sali, kamera statyczna, wysokość oczu, z narożnika przy szklanych drzwiach (poprawiona `M02_PSE_SALA_PL_zero_day`, sek. 5 pkt 3): telebim z mapą Polski w głębi, NIEOSTRY (Q-09). „EXACTLY THREE people, each appears ONCE, all seated, nobody close to the camera.”
- **Start:** Marta siedzi przy głównej konsoli (środkowe biurko, drugi rząd), plecami w 3/4 do kamery, twarzą w profilu ku monitorom, kobieta A przy konsoli z LEWEJ kilka stanowisk dalej, kobieta B przy konsoli z PRAWEJ, kilka stanowisk dalej, pozostałe krzesła puste, przewrócone krzesło leży na podłodze w przejściu na pierwszym planie, kubki na blatach.
- **Sekunda po sekundzie:** 0–3,0 wszystkie trzy patrzą w ekrany, prawie bez ruchu, dłonie przy klawiaturach, ok. 3,0 każda jedno wolne mrugnięcie (widoczne w profilu), 3,0–4,0 kobieta B odwraca głowę w lewo, w stronę Marty, brwi lekko zmarszczone, 4,0–6,0 wraca wzrokiem do swojego ekranu, Marta i kobieta A bez zmian.
- **Dźwięk:** cichy szum klimatyzacji (bez buczenia, pomiar < 200 Hz), brak efektów.
- **Koniec:** trzy kobiety siedzą przy konsolach, krzesło na podłodze, kubki.

#### [UJ22-05](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena14.md#L243) · 07:39,833–07:43,833 · 4,000 s

Aga biegnie korytarzem szpitala (bez mowy)

**IN–OUT** 0,000–4,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan średni-pełny z boku, kamera z ręki (drgania lekkie), jedzie równolegle do biegu, po stronie drzwi, patrzy na ścianę z oknami (`M06…widok_W`). Aga widoczna od stóp do głowy lub od kolan, cały czas w środkowej części kadru. „EXACTLY ONE person, appears ONCE, no reflection of her in the windows.”
- **Start:** Aga już w biegu w lewej połowie kadru, profil w prawo (`AGA_dzis34_3_4_prawo`, `_sylwetka`).
- **Sekunda po sekundzie:** 0–4,0 biegnie równym krokiem z LEWEJ do PRAWEJ po wolnej podłodze między kamerą a oknami, ok. 1 m od ściany z oknami, ramiona pracują, fartuch rozwiany za nią, stetoskop podskakuje na szyi, wzrok przed siebie, nie ogląda się, ok. 2,0 jedno szybkie mrugnięcie, nie zwalnia ani razu, w 4,0 s nadal biegnie.
- **Dźwięk:** kroki biegu na posadzce (bieg — kroki dozwolone), urywany oddech, tło pustego korytarza, bez buczenia.
- **Koniec:** Aga w biegu w środku/prawej połowie kadru.

#### [UJ22-06](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena14.md#L256) · 07:43,833–07:49,833 · 6,000 s

Karolina pod oknem, telefon, sweter (bez mowy)

**IN–OUT** 0,000–6,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan średni, kamera statyczna, nisko (na wysokości oczu siedzącej), od strony drzwi (poprawiona `M16…zero_day`, sek. 5 pkt 5): Karolina z LEWEJ pod oknem, fotel ze swetrem z PRAWEJ, okno w kadrze, półmrok. „EXACTLY ONE person, appears ONCE.”
- **Start:** Karolina siedzi na podłodze przed kaloryferem pod oknem, plecami oparta o ścianę pod parapetem, kolana podciągnięte, smartfon z CZARNYM ekranem w obu dłoniach na kolanach, wzrok na ekranie (`KAROLINA_19_glowny`, `_3_4_lewo`). Na fotelu po prawej żółty sweter, dinozaur w okularach przodem do kamery, wyraźny.
- **Sekunda po sekundzie:** 0–3,0 nieruchomo, wzrok na czarnym ekranie, brwi lekko ściągnięte, ok. 3,5 jedno wolne mrugnięcie, ok. 4,5 głębszy wdech (ramiona lekko w górę i w dół), 4,5–6,0 bez ruchu, wzrok się nie unosi.
- **Dźwięk:** cichy szum mieszkania, odległe dźwięki zza okna (bez buczenia), wdech ok. 4,5 s tylko jeśli słychać w obrazie.
- **Koniec:** jak start.

#### [UJ22-07](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena14.md#L270) · 07:49,833–07:56,833 · 7,000 s

Vera przed telewizorem z mapą świata (bez mowy)

**IN–OUT** 0,000–7,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** zbliżenie (od piersi), kamera statyczna na wysokości oczu (`M21…widok_N`): Vera siedzi na brzegu łóżka, w 3/4 profilu zwrócona w PRAWO, róg włączonego TV przy prawej krawędzi kadru, nieostry, mapa świata (styl jak UJ22-01, bez napisów), poświata ekranu na jej twarzy, noc, lampka nocna ciepło w tle. „EXACTLY ONE person, appears ONCE.”
- **Start:** siedzi wyprostowana, dłonie na kolanach (poza kadrem), patrzy w ekran (`VERA_dzis64_3_4_prawo`).
- **Sekunda po sekundzie:** 0–3,0 twarz bez wyrazu, powieki równe, usta zamknięte, 3,0–5,0 brwi ledwie unoszą się (rozpoznanie), kąciki ust opadają, 5,0–7,0 wzrok zastyga, oddech płytszy (ledwie widoczny ruch ramion).
- **Dźwięk:** cichy szum pokoju, TV bez mowy i bez muzyki, cisza.
- **Koniec:** jak start, twarz zastygła.

#### [UJ22-08](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena14.md#L281) · 07:56,833–08:01,833 · 5,000 s

centrum ESA, „ARES IV — SIGNAL INTERRUPTED.” (bez mowy)

**IN–OUT** 0,000–5,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan zbliżony, kamera statyczna (poprawiona `M22…glowny`, sek. 5 pkt 6): twarz kobiety z LEWEJ w 3/4 w prawo (`KONSOLA_ESA_40_3_4_prawo`), z PRAWEJ ekran konsoli, płaski, prawie na wprost kamery (pod nakładkę tekstu w montażu). „EXACTLY ONE person, appears ONCE.”
- **Start:** siedzi, palce lekko na klawiaturze, wzrok na ekranie, ekran jednolity ciemnoszary.
- **Sekunda po sekundzie:** 0–3,0 ekran miga: jednolite czerwone pole zapala się i gaśnie trzy razy (ok. 0,3 / 1,3 / 2,3 s), BEZ liter, 0–1,5 palce lekko się poruszają, 1,5 ruch palców urywa się, dłonie zastygają na blacie, 1,5–3,0 oczy otwierają się szerzej, brwi w górę, usta lekko się rozchylają, 3,0–5,0 całkowity bezruch, wstrzymany oddech, ekran po 3,0 s świeci stałym czerwonym polem.
- **Dźwięk:** cichy sygnał przy każdym mignięciu (z klatek), cisza sali, bez buczenia.
- **Koniec:** kobieta zastygła, dłonie na blacie, ekran czerwony.

#### [UJ22-09](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena14.md#L296) · 08:01,833–08:18,533 · 16,700 s

rzeczniczka: „Wirus Y. Klinicznie HYV-1…” (okno rzeczniczki)

**IN–OUT** 0,000–16,700 · **Usta w klipie** 4,000–13,710 · **Mowa w scenie** 48,000–57,710

- **Kadr:** plan zbliżony (od piersi), INNY niż UJ22-02 (bliżej, kamera nieco niżej), ta sama oś: z przejścia sali na mównicę (`M20…glowny`), rzeczniczka patrzy w salę lekko w LEWO od obiektywu (`RZECZNICZKA…_3_4_lewo`), szklanka na prawej stronie blatu w dolnym rogu kadru. Kamera statyczna. „EXACTLY ONE person, appears ONCE. She (voice of Audio 1).”
- **Start:** stoi za mównicą, kartkę trzyma w obu dłoniach na wysokości blatu, wzrok na kartce, usta zamknięte.
- **Sekunda po sekundzie:** 0–1,0 patrzy jeszcze w kartkę (czytanie skończone, usta zamknięte), 1,0–2,0 obiema dłońmi kładzie kartkę płasko na blacie, dłonie zostają na kartce, 2,0–3,0 powoli podnosi głowę i wzrok na salę, 3,0–4,0 krótki wdech nosem, bez ruchu, **4,00–13,71 mówi** równo, sucho, bez emocji, dłonie nieruchomo na kartce, przy pauzie ok. 9,9–10,1 jedno krótkie zaciśnięcie szczęki przed „sto procent”, 13,71–18,0 stoi nieruchomo, usta zamknięte, patrzy w salę.
- **Dźwięk:** tło sali cichnie przed 4,0 s, brak efektów. Plik audio kładziony na zmierzony początek ust.
- **Koniec:** stoi, dłonie na kartce, szklanka nietknięta, usta zamknięte.

#### [UJ22-10](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena14.md#L315) · 08:18,533–08:22,533 · 4,000 s

sala bez pytań (bez mowy)

**IN–OUT** 0,000–4,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan ogólny zza mównicy w głąb sali (poprawiona `M20…widok_S`, sek. 5 pkt 2): na pierwszym planie blat mównicy z mikrofonem, kartką i szklanką (szklanka po LEWEJ stronie blatu z tego widoku), za nim siedzący dziennikarze, kamery TV na statywach. Rzeczniczki NIE ma w kadrze (kamera stoi na jej miejscu). Kamera statyczna.
- **Start:** 15–25 dziennikarzy siedzi nieruchomo, wzrok na mównicy.
- **Sekunda po sekundzie:** 0–2,0 nikt się nie rusza, rzadkie mrugnięcia, usta zamknięte, 2,0–3,0 dwie osoby w środkowych rzędach powoli opuszczają wzrok, 3,0–4,0 bezruch, nikt nie podnosi ręki, nikt nie mówi.
- **Dźwięk:** pełna cisza sali, ledwie słyszalny oddech, bez kaszlu i szmeru, bez buczenia.
- **Koniec:** jak start, dwie osoby z opuszczonym wzrokiem.

#### [UJ22-11](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena14.md#L327) · 08:22,533–08:32,533 · 10,000 s

Marta sama przy konsoli, mapa za nią (bez mowy)

**IN–OUT** 0,000–10,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan półśredni z boku, wysokość oczu (poprawiona `M02_PSE_SALA_PL_widok_W` w stanie zero day, sek. 5 pkt 4): Marta w lewej połowie kadru, w profilu 3/4 zwrócona w PRAWO (`MARTA_38_3_4_prawo`), przed nią monitory konsoli, telebim z mapą Polski w tle po PRAWEJ, nad konsolami. Bardzo wolny, ciągły najazd najwyżej ok. 10 % kadru — plan się NIE zmienia (nikt nie chodzi, ruch kamery dozwolony). „EXACTLY ONE person, appears ONCE.”
- **Start:** siedzi przy głównej konsoli, dłonie przy klawiaturze, wzrok w monitor, mapa prawie cała pomarańczowa, kilka czerwonych punktów.
- **Sekunda po sekundzie:** 0–6,0 Marta bez ruchu, wzrok na monitorze, na mapie za nią kolejno zapalają się czerwone punkty (co ok. 0,4–0,5 s, razem do kilkunastu), każdy zostaje, 3,0–6,0 wzrok powoli unosi się znad monitora, 6,0–7,0 podnosi głowę i patrzy na mapę (w prawo i w górę), 7,0–8,0 brwi lekko w górę, usta lekko rozchylone, 8,0–10,0 zastyga, wstrzymany oddech, potem powolny wydech.
- **Dźwięk:** przy każdym punkcie cichy sygnał alarmowy (z klatek zapalenia, ok. co 0,4 s), cichy szum klimatyzacji, bez buczenia. Muzyka wygasa w montażu.
- **Koniec:** Marta patrzy na mapę, kilkanaście punktów, mapa prawie cała pomarańczowa (jeszcze nie cała).

#### [UJ22-12](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena14.md#L344) · 08:32,533–08:36,533 · 4,000 s

Karolina, drugi pokaz (bez mowy)

**IN–OUT** 0,000–4,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** identyczny jak UJ22-06 (ta sama referencja, ta sama pozycja kamery). Kamera statyczna.
- **Sekunda po sekundzie:** 0–4,0 patrzy przed siebie, nie mruga, brwi i usta bez zmian, oddech niewidoczny.
- **Dźwięk:** cisza z cichym tłem mieszkania, brak muzyki.
- **Koniec:** jak start. Po klipie twarde cięcie na UJ22-14 (bez czerni) [ECHO-111 9A, było: cięcie w czerń].

#### [UJ22-13](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena14.md#L353) · 08:36,533–08:36,533 · 0,000 s

~~czarny ekran

**IN–OUT** cięcie · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- Cięcie bez dodatkowego obrazu i dźwięku.

#### [UJ22-14](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena14.md#L356) · 08:36,533–08:42,533 · 6,000 s

Aga porównuje dwie sekwencje (bez mowy)

**IN–OUT** 0,000–6,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan średni-zbliżony, kamera statyczna (`M23…widok_E`): Aga na turkusowym taborecie, twarz z LEWEJ w 3/4 w prawo (`AGA_dzis34_3_4_prawo`), monitor z PRAWEJ z dwiema kolumnami kolorowych pasów obok siebie (nieczytelne), fartuch i stetoskop jak w UJ22-05 (ZAŁOŻENIE planu). „EXACTLY ONE person, appears ONCE.”
- **Start:** siedzi wyprostowana, PRAWA dłoń na myszy, LEWA płasko na blacie, wzrok na lewej kolumnie.
- **Sekunda po sekundzie:** 0–4,0 wzrok przeskakuje między lewą a prawą kolumną (ok. 4 razy), brwi ściągnięte, oczy zwężone, dłonie zupełnie nieruchome, 4,0–6,0 wzrok zatrzymuje się na prawej kolumnie (wynik), powieki otwierają się szerzej, oddech staje.
- **Dźwięk:** cichy szum urządzeń laboratorium (bez buczenia — pomiar < 200 Hz), brak efektów.
- **Koniec:** wzrok na wyniku, dłonie na myszy i blacie.

#### [UJ22-15](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena14.md#L369) · 08:42,533–08:46,533 · 4,000 s

„To niemożliwe.” szeptem (okno Agi)

**IN–OUT** 0,500–4,500 · **Usta w klipie** 2,000–3,510 · **Mowa w scenie** 86,200–87,710

- **Kadr:** zbliżenie twarzy, INNY kąt niż UJ22-14 (bardziej od przodu, od strony monitora), kamera statyczna, monitor poza kadrem z prawej, jego zimne światło na twarzy, tło laboratorium nieostre. Dłonie poza kadrem. „EXACTLY ONE person, appears ONCE. Aga (voice of Audio 1).”
- **Start:** patrzy w prawo na ekran poza kadrem, oczy szeroko otwarte, usta zamknięte.
- **Sekunda po sekundzie:** 0–2,0 bez ruchu, wzrok na ekranie, **2,00–3,51 szepcze** do siebie, usta ledwie się poruszają, brwi lekko w górę, 3,51–5,0 usta zamknięte, wzrok bez zmian, oddech wstrzymany.
- **Dźwięk:** cisza z oddechem, plik szeptu na zmierzony początek ust.
- **Koniec:** twarz nieruchoma, usta zamknięte.

#### [UJ22-16](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena14.md#L381) · 08:46,533–08:52,533 · 6,000 s

Vera patrzy na własne dłonie, TV wyłączony (bez mowy)

**IN–OUT** 0,000–6,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** zbliżenie od góry klatki piersiowej (Q-17 A), INNY kąt niż UJ22-07 — bardziej od przodu (`M21…widok_E`): Vera siedzi na tym samym brzegu łóżka, w tle z PRAWEJ ciemny, WYŁĄCZONY telewizor, nieostry, dłonie w dolnej części kadru. Kamera statyczna. „EXACTLY ONE person, appears ONCE.”
- **Start:** dłonie otwarte, wnętrzem do góry, leżą na kolanach (już w pierwszej klatce — dłonie się nie ruszają), wzrok przed siebie (`VERA_dzis64_glowny`).
- **Sekunda po sekundzie:** 0–2,0 wzrok powoli opada z przestrzeni na dłonie, głowa lekko się pochyla, 2,0–6,0 patrzy na dłonie nieruchomo, mruga rzadziej niż zwykle, oddech coraz cichszy.
- **Dźwięk:** cisza, ledwie słyszalne tło pokoju, brak muzyki.
- **Koniec:** głowa pochylona, wzrok na dłoniach. Po klipie natychmiastowe cięcie w czerń (montaż).

#### [UJ22-17](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena14.md#L393) · 08:52,533–08:55,533 · 3,000 s

czarny ekran

**IN–OUT** 0,000–3,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- Cięcie bez dodatkowego obrazu i dźwięku.

<a id="blok9"></a>

## S19 · Statek widmo · 08:55,533–10:10,533

**Muzyka w sekundach sceny** wyłączona przez cały czas

### Akcja i dialog PL

```text
EXT. BAŁTYK / POKŁAD GAZOWCA LNG -- ŚWIT
T+8

  Reżysersko: bez muzyki. Tylko morze, wiatr i metal. Pokazujemy mało
  i powoli -- to nie scena akcji, to obraz, który ma ciążyć. Cała groza
  jest w tym, że nikt nie żyje, a maszyna płynie dalej.

UJĘCIE 1 -- bardzo szeroko, z góry.
Otwarte morze o świcie. Płaska, stalowa woda, mgła nad powierzchnią.
Na środku kadru ogromny gazowiec LNG -- ciemny kadłub, cztery białe
kopuły zbiorników jak katedry. Płynie. Powoli, równo, prosto. Za rufą
leniwy kilwater. Żadnej sylwetki na pokładzie. A jednak idzie kursem.

UJĘCIE 2 -- pokład, bliżej.
Wiatr szarpie postrzępioną flagą. Pusty, oszklony mostek -- nikogo.
Na pokładzie, pod nadbudówką, leżą postacie. Mężczyźni. Nieruchomi.
Robocze kombinezony, kaski potoczone obok głów. Jeden osunięty przy
relingu, jakby przysnął. Mewa siada mu na ramieniu, po chwili odlatuje.
Metal trzeszczy. Luźna lina uderza o maszt -- raz, drugi. Poza tym nic.

UJĘCIE 3 -- detal mostka.
Na pulpicie miga czerwona lampka -- w pustkę. Ekran nawigacji:
kurs ustawiony, prędkość stała, autopilot trzyma linię. Na monitorze
pełzną współrzędne i jedna nazwa portu docelowego: SWINOUJSCIE --
GAZOPORT. Nikt tego nie czyta. Statek sam pamięta, dokąd miał płynąć.

UJĘCIE 4 -- powrót na szeroko.
Gazowiec wychodzi z kadru, dziób wycelowany w cienką kreskę lądu na
horyzoncie. Tam, daleko, majaczą światła terminalu. Statek widmo idzie
do portu. Mewy. Woda. Trzeszczący metal.

  Cisza trzyma się dłużej, niż jest wygodnie.

Czarny ekran.


KONIEC ODCINKA 3
```

### Geografia i osie

**Statek (z `glowny`, `widok_S`, `widok_E`).** Ogromny gazowiec: CIEMNY (czarny) kadłub z czerwonawym pasem przy linii
wody, na pokładzie CZTERY białe kuliste kopuły zbiorników w jednym rzędzie, nad nimi wzdłuż statku stalowa estakada z rurami
i balustradami, pokład zielony (szarozielona farba), wzdłuż obu burt reling, na dziobie biały maszt dziobowy. Na RUFIE biała
nadbudówka (kilka pięter) z oszklonym mostkiem na górze, okna mostka patrzą do przodu, na kopuły, na dachu mostka maszt
sygnałowy z radarem (biała kopułka) i komin z trzema czarnymi wylotami, przy burcie nadbudówki pomarańczowa łódź ratunkowa.
Drzwi nadbudówki: na referencjach nieczytelne (BRAK DANYCH) — w każdym kadrze, gdzie wypadną, są ZAMKNIĘTE i nikt przez nie
nie wychodzi.

**Morze i światło (z `glowny`).** Płaska, ciemnoszara, stalowa woda z drobną falą, nisko nad wodą pasma mgły, świt: niskie
słońce przy lewym horyzoncie za warstwą chmur, różowo-złote pasmo nieba, reszta nieba szaroniebieska. Na lewym horyzoncie
`glowny` (a także `widok_N/E/S`) — skaliste wybrzeże i wysepka z latarnią: **do usunięcia** dla UJ23-01 (sek. 5 pkt 1).
`widok_W` — nie używać (podwójny kadłub).

**Pokład pod nadbudówką (UJ23-03) — brak referencji.** Do przygotowania (sek. 5 pkt 4): odcinek pokładu tuż przed frontem
nadbudówki, między nadbudówką a pierwszą kopułą, zielony pokład, z lewej biała stalowa ściana nadbudówki, z prawej reling
burty, za relingiem morze i mgła, pokład wolny od rur na odcinku ok. 6 m. **Mostek wewnątrz (UJ23-05, -06) — brak
referencji** (sek. 5 pkt 6–7). **Maszt sygnałowy z flagą (UJ23-02, -04) — na referencjach mały i bez flagi** (sek. 5 pkt 2–3).

**Oś akcji (kierunek płynięcia):** statek płynie zawsze od LEWEJ ku PRAWEJ stronie kadru (na `glowny` dziób w prawo i lekko
ku kamerze), rufa i nadbudówka po lewej, dziób po prawej. Kreska lądu i światła terminalu — tylko po PRAWEJ, przed dziobem
(UJ23-07). Na pokładzie (UJ23-03) ta sama oś: nadbudówka (rufa) po LEWEJ, w stronę dziobu = w prawo. Wiatr (pozorny, od
dziobu): flaga i luźne końce lin odchylają się w LEWO kadru (UJ23-02, -04).

**Barwa:** chłodna, stalowo-szara, przygaszona, jedyne ciepłe akcenty: blade różowe pasmo świtu przy horyzoncie, czerwona
lampka (UJ23-05) i dalekie żółtawe światła terminalu (UJ23-07) — każdy prompt. Bez słońca w kadrach na pokładzie (słońce
tylko w planach ogólnych, nisko, za chmurą).

### Kolejność cięć

#### [UJ23-01](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena15.md#L124) · 08:55,533–09:07,533 · 12,000 s

statek widmo z góry (bez mowy)

**IN–OUT** 0,000–12,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** bardzo szeroki plan lotniczy, wysoko, pod kątem ok. 35° w dół, jak `M24…glowny` PO poprawce (sek. 5 pkt 1: horyzont pusty). Statek na środku kadru, zajmuje ok. 1/2 szerokości. Kamera bardzo wolno płynie w prawo równolegle do statku, tak że statek pozostaje na środku (dozwolone: brak postaci i mebli, §11 — ruch kamery).
- **Start:** statek na środku, dziób w prawo i lekko ku kamerze, za rufą (lewa część kadru) kilwater, mgła nisko nad wodą, słońce nisko przy lewym horyzoncie za chmurą.
- **Sekunda po sekundzie:** 0–3,0 statek płynie powoli, równo i prosto w kierunku, w który wskazuje dziób, mgła przesuwa się wolno, 3,0–6,0 widać ciemny kadłub i cztery białe kopuły „jak katedry”, 6,0–9,0 za rufą rozchodzi się leniwy kilwater (V), fala przy dziobie niska, 9,0–12,0 na pokładzie, estakadzie, nadbudówce i skrzydłach mostka nie ma żadnej sylwetki, statek dalej płynie, nie skręca, nie zwalnia.
- **Koniec:** statek nadal na środku kadru, płynie w prawo, kilwater za rufą.
- **Dźwięk:** tło: otwarta woda, bardzo cichy wiatr (bez silnika, bez buczenia — kontrola pasma < 200 Hz), ok. 7–8 s ledwo słyszalny daleki trzask metalu (PROPOZYCJA planu), muzyki brak.

#### [UJ23-02](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena15.md#L143) · 09:07,533–09:13,533 · 6,000 s

pokład: postrzępiona flaga i pusty mostek (bez mowy)

**IN–OUT** 0,000–6,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan średni ogólny frontu nadbudówki z pokładu przed nią, kamera na wysokości ok. 1,5 m, lekko z dołu, STATYCZNA (referencja: nowy obraz „nadbudówka z bliska”, sek. 5 pkt 2, na bazie `M24…glowny`/`widok_S`). W kadrze: rząd okien mostka w środkowej-górnej części kadru, nad nim dach z masztem sygnałowym, flaga na rei masztu w PRAWEJ części kadru, niebo szare z mgłą. Kopuły za kamerą (poza kadrem).
- **Start:** flaga już łopocze (postrzępiona od pierwszej klatki), za szybami mostka ciemne, puste wnętrze, drzwi w ścianie nadbudówki (jeśli w kadrze) zamknięte, luźny fał zwisa z rei, nie dotyka masztu.
- **Sekunda po sekundzie:** 0–3,0 wiatr szarpie flagą w lewo kadru, szybkie, nierówne łopotanie, strzępy na końcu flagi furkoczą, mostek nieruchomy, 3,0–6,0 flaga dalej łopocze, szyby mostka odbijają szare niebo, za nimi nikogo — żadnego ruchu poza flagą, fałem i mgłą.
- **Koniec:** jak start (flaga w ruchu, mostek pusty).
- **Dźwięk:** wiatr, cicha woda, łopot flagi (dopasować do ruchu flagi z klatek), ciche skrzypnięcie metalu ok. 4 s (PROPOZYCJA), muzyki brak.

#### [UJ23-03](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena15.md#L161) · 09:13,533–09:28,533 · 15,000 s

martwa załoga pod nadbudówką; mewa (bez mowy)

**IN–OUT** 0,000–15,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan średni ogólny przez szerokość pokładu, kamera na wysokości ok. 1 m (wysokość oczu siedzącego), z boku, STATYCZNA. Z LEWEJ biała ściana nadbudówki (rufa), przy niej na pokładzie dwaj leżący, z PRAWEJ reling burty, przy nim siedzi osunięty marynarz 3 (ok. 2/5 wysokości kadru), za relingiem szare morze i mgła. „EXACTLY THREE men, each appears ONCE, all motionless, EXACTLY ONE seagull, nobody close to the camera.”
- **Start:** marynarz 1 leży na boku tyłem do kamery przy ścianie nadbudówki (lewa 1/3 kadru), kask przy głowie, marynarz 2 leży na brzuchu dalej, w cieniu, kask przewrócony przy głowie, marynarz 3 siedzi oparty o reling (prawa 1/3), głowa na piersi i lekko w lewo, ręce na udach, kask przy prawym biodrze. Mewy nie ma w kadrze.
- **Sekunda po sekundzie:** 0–3,0 bezruch: tylko mgła za relingiem i lekki ruch tkaniny kombinezonów na wietrze, 3,0–4,5 dalej bezruch, kamera stoi, 4,5–6,0 jedna mewa wlatuje z PRAWEJ znad relingu, nad morzem, szybuje nisko, hamuje skrzydłami i siada na LEWYM ramieniu marynarza 3 (bliższym kamery), marynarz nie drgnie, 6,0–11,5 mewa siedzi, składa skrzydła, obraca głowę dwa razy (w prawo, potem w lewo), przestępuje raz z łapy na łapę, marynarz bez reakcji (bez ruchu głowy i powiek), 11,5–13,0 mewa rozkłada skrzydła, odbija się od ramienia i odlatuje w PRAWO nad relingiem, w stronę morza, znika za prawą krawędzią kadru do 13,0 s, 13,0–15,0 bezruch jak na początku.
- **Koniec:** = start (te same trzy pozycje, trzy kaski w tych samych miejscach), mewy nie ma.
- **Dźwięk:** wiatr, cicha woda, skrzypienie metalu ok. 2 s, szum skrzydeł przy lądowaniu (ok. 5,5–6,0 s) i przy odlocie (ok. 11,5–12,3 s), jeden krótki krzyk mewy przy odlocie (ok. 11,8 s) — wszystko na zmierzone klatki, muzyki brak.

#### [UJ23-04](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena15.md#L188) · 09:28,533–09:37,533 · 9,000 s

maszt: trzeszczy metal, lina uderza dwa razy (bez mowy)

**IN–OUT** 0,000–9,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** plan średni z dachu mostka w górę wzdłuż masztu sygnałowego (żabia perspektywa, ok. 60° w górę), STATYCZNA, maszt pionowo w środku kadru, reja z flagą przy górnej krawędzi (flaga łopocze w lewo), luźna lina (fał) zwisa z rei po PRAWEJ stronie masztu, tło: szare, zamglone niebo. Ten sam maszt i ta sama flaga co w UJ23-02 (referencja: sek. 5 pkt 3).
- **Start:** lina kołysze się po prawej, ok. 0,5 m od masztu.
- **Sekunda po sekundzie:** 0–1,0 bezruch masztu, kołysanie liny, 1,0–2,0 metal trzeszczy (maszt i reja lekko drżą od wiatru, bez przesunięcia), 2,0–3,5 podmuch: lina odchyla się w lewo ku masztowi, 3,5 PIERWSZE uderzenie liny o maszt, lina odbija w prawo, 3,5–6,0 lina wraca po łuku, 6,0 DRUGIE uderzenie, od 6,0 lina przylega do masztu i już się nie odrywa, 6,0–9,0 „poza tym nic”: tylko flaga u góry i mgła.
- **Koniec:** lina przylega do masztu, flaga łopocze, kamera nieruchoma.
- **Dźwięk:** trzeszczenie metalu (ok. 1,0–2,0 s), dwa wyraźne puknięcia liny o metal — osobny efekt na KAŻDY zmierzony moment uderzenia (ok. 3,5 i 6,0 s), po drugim ok. 1 s ciszy samego wiatru (plan 3B), muzyki brak.

#### [UJ23-05](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena15.md#L204) · 09:37,533–09:43,533 · 6,000 s

detal mostka: czerwona lampka miga „w pustkę” (bez mowy)

**IN–OUT** 0,000–6,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** detal pulpitu mostka, kamera nisko tuż nad blatem, z boku pod kątem ok. 30°, STATYCZNA, czerwona lampka w PRAWEJ 1/3 kadru, ostra, za nią, nieostro: pusty mostek, okna, za oknami mgła i białe kopuły (referencja: „mostek wewnątrz”, sek. 5 pkt 6).
- **Start:** lampka świeci (faza „wł.”).
- **Sekunda po sekundzie:** 0–6,0 lampka miga równo, raz na sekundę (świeci 0,0–0,5, gaśnie 0,5–1,0 itd., 6 cykli), czerwony odblask na blacie przy każdym błysku, poza tym nic się nie rusza.
- **Koniec:** lampka w fazie „wył.” lub „wł.” — dowolnie (cięcie twarde).
- **Dźwięk:** wiatr za szybą, daleki metal, lampka BEZ sygnału dźwiękowego (plan 3B, A07 KD-18 bez „low hum”), muzyki brak.

#### [UJ23-06](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena15.md#L217) · 09:43,533–09:52,533 · 9,000 s

ekran nawigacji: kurs, autopilot, `SWINOUJSCIE -- GAZOPORT` (bez mowy)

**IN–OUT** 0,000–9,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** zbliżenie monitora nawigacji, od przodu pod kątem ok. 15°, STATYCZNE, ekran zajmuje ok. 2/3 kadru, wokół ciemna ramka i fragment pulpitu, przy lewej krawędzi, nieostro, czerwona lampka z UJ23-05 (ta sama). Inny kąt i wielkość niż UJ23-05 (§11).
- **Koniec:** napis portu czytelny na ekranie, nikogo przed ekranem.
- **Dźwięk:** wiatr, daleki metal, ekran bez dźwięku, muzyki brak.

#### [UJ23-07](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena15.md#L232) · 09:52,533–10:04,533 · 12,000 s

powrót na szeroko: statek wychodzi z kadru ku lądowi (bez mowy)

**IN–OUT** 0,000–12,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** bardzo szeroki plan, wysoko, z boku statku (niżej i bardziej z boku niż UJ23-01 — §3), kamera STATYCZNA. Po prawej przy horyzoncie cienka ciemna kreska lądu, na niej kilka dalekich, małych żółtawych świateł terminalu.
- **Sekunda po sekundzie:** 0–2,0 statek płynie w prawo, dziób dochodzi do prawej krawędzi, 2,0–8,0 statek płynie dalej równo i prosto, wyjeżdża PRAWĄ krawędzią kadru: najpierw dziób i kopuły, na końcu nadbudówka i rufa — rufa mija prawą krawędź w 8,0 s, 8,0–12,0 pusty kadr: płaska woda, rozchodzący się kilwater, mgła, kreska lądu i daleko światła terminalu, nic się nie dzieje.
- **Koniec:** = ostatnia klatka (puste morze, ląd i światła po prawej).
- **Dźwięk:** mewy (dalekie, 2–3 krzyki w 1–6 s), woda, trochę wiatru, trzeszczący metal (ok. 3 s), od 9,0 s dźwięki cichną do samej wody, w 12,0 s twarde cięcie (CS-18 z A07: ok. 5 s ciszy morza — tu 8,0–12,0 s, decyzja Q-04), muzyki brak.

#### [UJ23-08](https://github.com/maciejsieracki/Zero/blob/8f9f44ba554860cf0df5ec6bc41a3292cd50c909/docs/produkcja/wideo/KARTY_UJEC_scena15.md#L250) · 10:04,533–10:10,533 · 6,000 s

czarny ekran; cisza (bez mowy)

**IN–OUT** 0,000–6,000 · **Usta w klipie** brak · **Mowa w scenie** bez kwestii

- **Kadr:** czysta czerń, twarde cięcie z ostatniej klatki UJ23-07 (HARD CUT TO BLACK, PT23-D).
- **Sekunda po sekundzie:** 0–6,0 czerń, pełna cisza (cyfrowa cisza dozwolona tylko po cięciu w czerń — A07 PM-14).
