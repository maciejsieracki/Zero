# E01 — Scena 4 (Szpital Bielański, T minus 9 dni): karty ujęć z rozpisaniem sekunda po sekundzie

> **ZERO-DOC-12/R1** · S04. Bez zdublowanych Doctor i Yes. W razie rozbieżności pierwszeństwo mają [decyzje montażowe](../../../docs/produkcja/ODCINKI_01_02_MONTAZ.md) i [testy Q01–Q15](../../../docs/produkcja/QA_ODCINKI_01_02.md). Starsze zatwierdzenia dotyczą ówczesnych wersji.


Polecenie właściciela (2026-12-06): „tak dokładnie musisz opisywać wszystkie sceny na podstawie obecnych błędów […] sekundę po
sekundzie, co się ma dziać, co ktoś ma robić, jak ma otwierać, jak ma przechodzić, skąd ma wchodzić”.

Podstawa: plan `docs/produkcja/ujecia/UJ05_scena4.md` (kwestie K01–K11, kolejność, sek. 2, 3A–3E, 3.1, 5, 6), okna ust z
realnego audio `docs/produkcja/wideo/E01_ujecia_dopasowane_do_audio.md` (tylko sekcja „## UJ05_scena4”), mowa netto
`docs/produkcja/audio/E01_czasy_realne.json` (E01-S04-001…011), rejestr błędów `INSTRUKCJA_unikanie_bledow_generowania_wideo.md`
(§0, §3, §9, §11, §12, §14 i dodatki po scenie 02), wzór `KARTY_UJEC_P1.md`. Referencje obejrzane na planszach
`/tmp/claude-0/plansze/UJ05_scena4_M06.jpg`, `_M07.jpg`, `_M07_glowny_duzy.jpg`, `_M07_S_duzy.jpg`, `_AGA_PAWEL.jpg`,
`_JOANNA_PACJENT.jpg`. Ten plik niczego nie generuje i nic nie kosztuje.

## 0. Co zmieniam względem planu UJ05 (i dlaczego — z rejestru błędów)

| Plan UJ05 | Zmiana | Błąd z rejestru, który to wymusza |
|---|---|---|
| UJ5-05 „Over-the-shoulder Agi na Pawła” (ramię Agi na pierwszym planie) | Paweł sam (plan średni od przodu, idzie ku kamerze, studenci nieostro za nim); Agi nie ma w kadrze | S2-I: ramię na pierwszym planie = druga, zdublowana postać |
| UJ5-09 „Aga częściowo w kadrze (ramię, nieostro)”; UJ5-10 „Joanna w tle”; UJ5-11 „Aga w tle” | Joanna / Aga same w kadrze; rozmówczyni poza kadrem, kierunek spojrzenia (oś z sek. 1); relację stron pokazują dwójki przez łóżko (UJ5-08, UJ5-13) | S2-I |
| UJ5-15 „Plan średni Agi w drzwiach, ujęcie przez ramię” | Aga sama przy drzwiach, plecami do kamery, mówi przez WŁASNE prawe ramię; Joanna poza kadrem | S2-I |
| UJ5-12 „zbliżenie na wysypkę …, potem ruch kamery na twarz Agi” | dwa klipy: UJ5-12a detal (szyja + palec), UJ5-12b zbliżenie twarzy Agi; bez najazdu/przejazdu | S2-H: zmiana planu w jednym klipie = przenikanie / skok |
| UJ5-06 „Close-up Agi … kamera podąża za nią do wejścia do sali … drzwi za nią” | dwa klipy: UJ5-06 zbliżenie z boku w marszu + K04; UJ5-06b (nowy) plan średni drzwi sali, kamera statyczna, otwarcie → przejście → zamknięcie z sekundami | S2-H (dojście + detal drzwi w jednym klipie) i S2-A (drzwi bez jawnego otwarcia/zamknięcia) |
| UJ5-02 (mijanie, bez mowy) i UJ5-03 (K01 w mijaniu) to ten sam plan średni korytarza po sobie | jeden klip „UJ5-02/03” (9 s), kamera statyczna z boku; okno K01 przesunięte na 3,50–6,63 | rejestr scen 0–1: ten sam punkt widzenia po cięciu = urwana klatka; dwa klipy z jednym cięciem → jedno ujęcie (ECHO-097, 099) |
| UJ5-07 „kamera śledząca Agę do łóżka” | kamera STATYCZNA, droga po wolnej podłodze od drzwi do lewego boku łóżka; TRYB KLATEK | S2-L v1/v2: ruch postaci między meblami + ruchoma kamera = przechodzenie przez meble |
| Rękawiczki: „moment założenia BRAK DANYCH, widoczne od UJ5-12”; wyniki w ręku Agi bez stanu końcowego | UJ5-07 wydłużone do 7 s: wyniki składa i chowa do lewej kieszeni fartucha, rękawiczki wyjmuje z prawej kieszeni i zakłada; tabela ciągłości (sek. 3) | ECHO-103: rekwizyty znikają / pojawiają się |
| UJ5-15 „mówi przez ramię, wychodzi; drzwi zamykają się” (kolejność ruchu nieokreślona) | najpierw kwestia z ręką na klamce przy ZAMKNIĘTYCH drzwiach (okno bez zmian 1,50–4,18), potem otwarcie do środka, wyjście, zamknięcie od korytarza; 9 s | S2-C (akcja przed oknem mowy = spóźnione usta), S2-A |
| Sala w sek. 3.1 planu: „drzwi po L wnętrza, Aga po L łóżka, Joanna po P” — referencja `M07…glowny` ma drzwi na PRAWEJ ścianie | referencje sali M07 używane w LUSTRZANYM odbiciu (PIL, 0 USD): drzwi po lewej, okno po prawej; kierunek Agi z korytarza (L→P) zachowany | ECHO-103: strony bohaterów zmieniają się między ujęciami — oś akcji stała |
| Okna mowy z planu (2,5 sł./s, np. K04 1,2 s) | okna z mowy NETTO realnego audio, +1 s zapasu (1,50 s od startu klipu); ruch fizyczny kończy się PRZED oknem | S2-B, S2-C, S2-D |
| Statyści / studenci: „liczba i wygląd BRAK DANYCH” | 3 studentów z wyglądem odróżnialnym od Agi i Pawła (PROPOZYCJA do akceptacji), nikt w zielonym stroju chirurgicznym i nikt z krótkimi ciemnymi włosami w długim białym fartuchu | S2-I (zdublowane postacie), ECHO-103 |
| Dźwięk planu: „kroki” w każdym ujęciu korytarza | kroków Agi NIE dodajemy (spokojny, pewny chód — decyzja właściciela z sc. 2); kroki tylko jako część tła oddziału | §13 dodatki (S2-A: kroki tylko, gdy pasują do tempa) |
| Brak napisu ekranowego „T−9” w scenariuszu (RZ-13) | zero tekstu w kadrze; ewentualny napis tylko w montażu (decyzja Q-09 planu) | AN3 R-45; generator psuje napisy |

## 1. Geografia miejsc (stała dla wszystkich ujęć)

**Korytarz oddziału (M06).** Na `glowny` / `widok_N` (patrzymy na północ): po LEWEJ cała ściana wysokich okien (miasto i
zieleń za szybą, jasne poranne światło), po PRAWEJ ściana z drzwiami sal (szare drzwi z wąską pionową szybką, klamka
przy krawędzi PÓŁNOCNEJ — na obrazie lewa krawędź drzwi, zawiasy od strony południowej), poręcz wzdłuż ściany, przy prawej
ścianie rząd 3 krzeseł i (tylko na `glowny`) metalowy wózek; na końcu północnym podwójne drzwi z niebieską tabliczką.
`widok_E` = widok odwrotny (na południe: drzwi po lewej, okna po prawej, krzesła i wózek po lewej). `widok_S` = koniec
południowy ze schodami. `widok_W` = ściana z oknami na wprost (kamera przy ścianie z drzwiami). Środek korytarza (ok. 3 m
szerokości) jest WOLNY — ruch kamery za idącą postacią jest tu dozwolony (jak w P1). Drzwi sali pacjenta = pierwsze drzwi
prawej ściany na `widok_N` (bez wózka i krzeseł przed nimi); otwierają się DO ŚRODKA sali (PROPOZYCJA — z obrazu nie
wynika, przyjmuję jak w P1); od korytarza: klamka po LEWEJ, zawiasy po prawej. Szybka w drzwiach: matowa, nic za nią nie
widać.

**Sala pacjenta (M07, referencje w LUSTRZE).** Po odbiciu `glowny`: kamera przy ścianie południowej; LEWA ściana — drzwi
blisko kamery (od środka: zawiasy po lewej, klamka po PRAWEJ, przy niej tabliczka z piktogramem strzałki — bez liter);
PRAWA ściana — okno z matową szybą; ściana na wprost — wezgłowie łóżka, nad nim okienko obserwacyjne i pusta biała
tabliczka; łóżko szpitalne (metalowa rama, barierka, jasnoniebieska pościel, biała poduszka) wzdłuż sali, nogami do kamery,
lekko w prawo od środka; niebieskie krzesło po LEWEJ stronie wezgłowia, przy ścianie na wprost. **Wolna podłoga:** szeroki
pas między ścianą z drzwiami a lewym bokiem łóżka (droga Agi od drzwi do łóżka i z powrotem, 3 kroki), wąski pas (ok. 1 m)
między prawym bokiem łóżka a ścianą z oknem (miejsce Joanny — stoi, nie chodzi). Monitora nie ma na referencji — sygnał
monitora tylko w dźwięku, poza kadrem (nie dodawać monitora do obrazu).
Uwaga: `widok_S` (ściana z drzwiami na wprost) ma niebieskie krzesło po złej stronie i łóżko na pierwszym planie — do
poprawy przed użyciem (sek. 5, pkt 2). `widok_E` nieużywany (łóżko ucięte, drzwi w rogu).

**Oś akcji Sceny 4:** w korytarzu Aga idzie zawsze na PÓŁNOC (w ujęciach z boku: od LEWEJ do PRAWEJ), Paweł ze studentami
na POŁUDNIE (od PRAWEJ do LEWEJ). W sali Aga zawsze po LEWEJ stronie łóżka (strona drzwi) i patrzy w prawo; Joanna po
PRAWEJ (strona okna) i patrzy w lewo. Pacjent leży głową przy ścianie na wprost. Nikt nikomu nie patrzy w oczy w
korytarzu (SCEN L315).

**Barwa:** teraźniejszość, chłodne białe światło świetlówek + jasne poranne światło z okien (jak na referencjach M06/M07),
bez wyblaknięcia P1 — każdy prompt.

## 2. Postacie (opis stroju z obrazów referencyjnych, nie ze scenariusza)

| Postać | Referencje | Wygląd do promptu |
|---|---|---|
| Aga (34) | `AGA_dzis34_3_4_prawo` (patrzy w prawo), `_profil_prawo` (idzie w prawo), `_tyl`, `_3_4_lewo` (UJ5-04, idzie ku kamerze); `_glowny` pokazuje ją SIEDZĄCĄ — nie używać jako jedynej | ciemnobrązowe proste włosy do linii brody (bob), długi biały fartuch lekarski do kolan z bocznymi kieszeniami, pod nim gładka koszulka w kolorze przygaszonego różu, granatowe spodnie, czarne płaskie buty, stetoskop na szyi, identyfikator przypięty do kieszonki na piersi (bez czytelnego tekstu). Spoza referencji — opisywać w każdym prompcie, gdzie występują: kilka białych kartek wyników w LEWEJ ręce (bez czytelnego tekstu); jasnoniebieskie rękawiczki nitrylowe (PROPOZYCJA koloru) od UJ5-07 |
| Paweł (38) | `PAWEL_38_glowny`, `_profil_lewo` (idzie w lewo), `_3_4_prawo`, `_tyl` | potargane ciemnobrązowe włosy, kilkudniowy zarost, zielona bluza chirurgiczna z dekoltem w serek i krótkim rękawem, zielone spodnie chirurgiczne, czarne buty; nic w rękach |
| Joanna (40+) | `JOANNA_40plus_glowny`, `_3_4_lewo` (patrzy w lewo), `_profil_lewo` | ciemnobrązowe włosy w niskim koku, kilka luźnych kosmyków, jasnoniebieska tunika pielęgniarska z okrągłym kołnierzykiem, guzikami i kieszonką, krótki rękaw, jasnoniebieskie spodnie, niebieskie chodaki; ręce splecione przed sobą |
| Pacjent (ok. 45) | `PACJENT_45_glowny`, `_3_4_prawo` | szpakowate potargane włosy, siwy kilkudniowy zarost, zaczerwienione policzki (gorączka), zmęczone półprzymknięte oczy, kremowobiała koszula szpitalna wiązana przy szyi; leży na plecach, nie mówi, nie siada. Spoza referencji (w KAŻDYM prompcie z pacjentem): „symetryczna wysypka wzdłuż obu stron szyi” — wygląd z referencji wysypki (sek. 5, pkt 3) |
| Studenci (3) | brak referencji (sek. 5, pkt 4) | PROPOZYCJA: dwie kobiety z DŁUGIMI włosami związanymi w kucyk i jeden mężczyzna z jasnymi krótkimi włosami, wszyscy w krótkich białych fartuchach do bioder na jasnoszarych ubraniach, z zeszytami; idą 1–2 m za Pawłem, milczą |
| Statyści (UJ5-01) | bez referencji | 1–2 osoby daleko w głębi (ok. 15 m), nieostre, w jasnoszarych strojach; NIKT w zielonym stroju i nikt z krótkimi ciemnymi włosami w długim białym fartuchu |

Głosy: Paweł — E01-S04-001, -003; Aga — E01-S04-002, -004, -005, -007, -009, -011; Joanna — E01-S04-006, -008, -010
(pliki w `E01_czasy_realne.json`). W każdym prompcie „X (voice of Audio n)”, mówiący = Image 1.

## 3. Ciągłość rekwizytów i drzwi (stan na początku i końcu każdego ujęcia)

| Rekwizyt | 01 | 02/03 | 04 | 05 | 06 | 06b | 07 | 08–11 | 12a/12b | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Wyniki (kartki) Agi | w LEWEJ ręce na wysokości piersi, czyta | w lewej, czyta | w lewej, czyta | (Agi brak w kadrze) | w lewej; 4,0–6,0 opuszcza je do pasa | w lewej, opuszczone | 2,6–3,8 składa na pół i wsuwa do LEWEJ kieszeni fartucha | w kieszeni | w kieszeni | w kieszeni | w kieszeni | w kieszeni |
| Rękawiczki Agi | — | — | — | — | — | — | 3,8–6,0 wyjmuje z PRAWEJ kieszeni, zakłada (lewa, potem prawa) | na obu dłoniach | na dłoniach; palec wskazujący PRAWEJ dłoni przesuwa po szyi (12a) | na dłoniach, ręce opuszczone | zdejmuje POZA KADREM (decyzja D3) | brak, dłonie gołe |
| Stetoskop, identyfikator Agi | na szyi / na kieszonce | to samo | to samo | — | to samo | to samo | to samo | to samo | to samo | to samo | — | to samo |
| Drzwi sali (od korytarza) | — | — | — | — | zamknięte (poza kadrem) | zamknięte → 0,8–2,3 otwiera do środka PRAWĄ ręką → 4,0–5,0 zamyka od środka; zamknięte 5,0 | zamknięte | zamknięte | zamknięte | zamknięte | zamknięte | zamknięte → 4,3–6,0 otwiera do środka (ciągnie) → 7,0–8,0 zamyka od korytarza; zamknięte 8,0 |
| Pacjent | — | — | — | — | — | — | leży, wysypka na szyi | leży | leży (12a: tylko szyja i broda) | leży | (poza kadrem) | (poza kadrem) |
| Krzesło niebieskie | — | — | — | — | — | — | przy wezgłowiu z lewej, nikt go nie rusza | bez zmian | — | bez zmian | — | — |
| Wózek / krzesła w korytarzu | przy prawej ścianie, stoją | — | przy ścianie (lewa strona kadru) | przy prawej ścianie | — | krzesła za drzwiami, nikt ich nie mija | — | — | — | — | — | — |

## 4. Karty ujęć

Oznaczenia: **czas klipu** = sekundy od początku generowanego klipu (z zapasem 1 s przed mową; zapas wycinany w
montażu). „Okno ust” = jedyny czas, gdy dana osoba porusza ustami; poza nim usta zamknięte i nieruchome. Każdy prompt
zawiera: barwę z sek. 1, opis postaci z sek. 2, oś akcji, „EXACTLY N people … each appears ONCE, nobody close to the
camera”, „No cut inside the clip”, „no text, letters, numbers or logos anywhere in the frame”, „no music”.

### UJ5-01 — korytarz, Aga idzie z wynikami (bez mowy) — 4 s
- **Kadr:** plan ogólny korytarza od tyłu, kamera na wysokości oczu, z południa na północ (`M06…glowny`); powolna jazda za
  Agą w tym samym tempie (dozwolona: środek korytarza wolny). Jeden plan przez cały klip.
- **Start:** Aga ok. 3 m przed kamerą, plecami do niej, na środku korytarza (lekko w lewo od osi, z dala od wózka przy
  prawej ścianie); w głębi (ok. 15 m) 1–2 nieostrych statystów; wózek i krzesła stoją przy prawej ścianie.
- **Sekunda po sekundzie:** 0–1,5 Aga idzie pewnym, spokojnym krokiem (nie biegnie) środkiem korytarza, głowa lekko
  pochylona nad kartkami trzymanymi w LEWEJ ręce na wysokości piersi; 1,5–2,0 PRAWĄ ręką przekłada wierzchnią kartkę;
  2,0–4,0 idzie dalej, czyta; statysta w głębi przechodzi z prawej do lewej przez korytarz (daleko, nieostro).
- **Koniec:** Aga plecami do kamery, ok. 3 m przed nią, kartki w lewej ręce, idzie dalej.
- **Dźwięk:** tło oddziału (odległe rozmowy, daleki komunikat z głośnika bez słów, gwar) — bez buczenia (kontrola pasma
  < 200 Hz jak w sc. 2); kroków Agi NIE dodajemy.
- **NIGDY:** żaden statysta w zielonym stroju ani z krótkimi ciemnymi włosami w białym fartuchu; nikt nie przechodzi przez
  Agę ani przez wózek; kamera nie wyprzedza Agi; brak napisów na drzwiach i tabliczkach.
- **Kontrola:** jedna Aga; stopy na podłodze; statyści nie zlewają się z nią.

### UJ5-02/03 — Paweł ze studentami mija Agę; „Obiad odpada…” (okno Pawła) — 9 s (jeden klip zamiast dwóch)
- **Kadr:** plan średni-ogólny (postacie od stóp do głów), kamera STATYCZNA przy ścianie z drzwiami, patrzy na ścianę z
  oknami (`M06…widok_W`). Wszyscy idą w poprzek kadru: Aga od LEWEJ do PRAWEJ ok. 4,5 m od kamery (bliżej okien), Paweł i
  studenci od PRAWEJ do LEWEJ ok. 3 m od kamery. „EXACTLY FIVE people (Aga, Paweł, three students), each appears ONCE,
  nobody closer than 3 m to the camera, everyone fully visible head to feet”.
- **Start:** Aga wchodzi w kadr przy LEWEJ krawędzi (z kartkami w lewej ręce, czyta); Paweł wchodzi przy PRAWEJ krawędzi,
  studenci tuż za kadrem z prawej.
- **Sekunda po sekundzie:** 0–1,0 Aga i Paweł wchodzą w kadr z przeciwnych stron, idą spokojnie; 1,0–2,0 za Pawłem wchodzą
  trzej studenci w rzędzie, 1–2 m za nim; 2,0–3,0 Paweł i Aga zbliżają się do środka kadru, Aga nie podnosi wzroku znad
  kartek, Paweł patrzy przed siebie; ok. 3,0 mijają się na środku (Paweł na bliższym torze, na chwilę zasłania Agę — nikt
  się nie zatrzymuje, nikt nikogo nie dotyka); 3,0–3,5 Paweł lekko odwraca głowę w prawo, przez ramię, w stronę Agi, NIE
  patrzy jej w oczy; 3,50–6,63 **Paweł mówi** w marszu (rzeczowo, ciepło, codziennie), cały czas idzie w lewo; Aga idzie
  dalej w prawo, patrzy w kartki, usta zamknięte; 3,5–5,5 studenci mijają Agę, milczą; 6,6–9,0 Paweł dochodzi do lewej
  krawędzi kadru, Aga do prawej; nikt się nie odwraca.
- **Okno ust:** Paweł 3,50–6,63 (E01-S04-001, mowa netto 3,13 s; w tabeli audio 1,50–4,63 dla osobnego UJ5-03 — tu
  przesunięte o 2,0 s, bo na początku klipu jest mijanie z UJ5-02). Aga i studenci: usta zamknięte cały klip.
- **Koniec:** Paweł przy lewej krawędzi, studenci za nim, Aga przy prawej krawędzi; wszyscy dalej idą w swoje strony.
- **Dźwięk:** tło oddziału; kroki grupy studentów cicho w tle (nie Agi).
- **NIGDY:** nikt się nie zatrzymuje; Paweł i Aga nie patrzą na siebie; studenci nie mówią; nikt nie przenika przez
  drugą osobę; żadna postać nie zmienia kierunku; brak szóstej osoby.
- **Kontrola:** liczba osób co 0,25 s (szczególnie 2,5–5,5 s, gdy postacie się zasłaniają): pięć, bez sklejeń i podwojeń.

### UJ5-04 — „Wiem. Jest zupa w termosie.” (okno Agi) — 6 s
- **Kadr:** plan średni Agi od przodu (od pasa w górę), kamera przed nią cofa się w jej tempie (wolny środek korytarza),
  patrzymy na południe (`M06…widok_E`: drzwi i krzesła po lewej, okna po prawej). Aga lekko w prawo od środka; w głębi za
  nią (8–12 m), maleją: Paweł i trzej studenci, plecami do kamery. „EXACTLY FIVE people: Aga in the foreground at 2.5 m,
  Paweł and three students small in the far background with their backs to the camera, each appears ONCE”.
- **Start:** Aga idzie ku kamerze, czyta kartki w lewej ręce; Paweł z grupą w głębi oddala się.
- **Sekunda po sekundzie:** 0–1,3 Aga idzie, czyta, nie odwraca się; 1,50–3,58 **mówi** nie podnosząc wzroku znad kartek
  i nie oglądając się za siebie (spokojnie, z ciepłem); 3,6–6,0 idzie dalej, przekłada kartkę prawą ręką; Paweł w głębi
  coraz mniejszy, nie odwraca się.
- **Okno ust:** Aga 1,50–3,58 (E01-S04-002, mowa netto 2,08 s). Paweł: tyłem, nie mówi.
- **Koniec:** Aga ok. 2,5 m przed kamerą, kartki w lewej ręce; Paweł z grupą daleko w głębi.
- **NIGDY:** Aga się nie odwraca; nikt z grupy nie zawraca; termosu nie ma w kadrze (tylko w dialogu, LK-07); nikt nie
  wchodzi między Agę a kamerę.

### UJ5-05 — „Kochana jesteś.” (okno Pawła) — 5 s
- **Kadr:** plan średni PAWŁA od przodu (od pasa w górę), kamera przed nim cofa się w jego tempie; patrzymy na północ
  (`M06…widok_N`: okna po lewej, drzwi po prawej). Za nim, 1,5–2 m, trzej studenci — nieostrzy. Agi NIE ma w kadrze (jest
  daleko za grupą, zasłonięta). Bez ramienia Agi na pierwszym planie. „EXACTLY FOUR people: Paweł in focus, three
  students out of focus behind him, each appears ONCE, nobody close to the camera”.
- **Start:** Paweł idzie ku kamerze, ręce wzdłuż ciała.
- **Sekunda po sekundzie:** 0–1,2 idzie, patrzy przed siebie; 1,2–1,5 przekręca głowę lekko w prawo, przez ramię (tułów
  dalej przodem, nie zatrzymuje się, nie odwraca się); 1,50–2,91 **mówi** przez ramię, ciepło, w przelocie; 3,0–5,0 głowa
  wraca na wprost, idzie dalej, lekki uśmiech, usta zamknięte.
- **Okno ust:** Paweł 1,50–2,91 (E01-S04-003, mowa netto 1,41 s; „two short words, mouth moves only about 1.4 s”).
  Studenci: usta zamknięte.
- **Koniec:** Paweł idzie ku kamerze, studenci za nim.
- **NIGDY:** Paweł nie staje i nie odwraca się całym ciałem; brak Agi i brak drugiego mężczyzny w zielonym stroju.

### UJ5-06 — „Wiem o tym.” (okno Agi) — 6 s
- **Kadr:** zbliżenie Agi (od piersi w górę) z boku, w profilu 3/4 w PRAWO; kamera jedzie bokiem równo z nią (wolny środek
  korytarza); tło: ściana z oknami (`M06…widok_W`), nieostra, jasna. Aga przesuwa się w kadrze stale od lewej ku prawej
  (pozostaje w środku kadru). Pawła NIE ma w kadrze. „EXACTLY ONE person”.
- **Start:** Aga idzie, kartki w lewej ręce na wysokości piersi, czyta.
- **Sekunda po sekundzie:** 0–1,3 idzie, czyta; 1,50–4,01 **mówi** spokojnie, z ciepłem, nie podnosząc głowy i nie
  patrząc za siebie; 4,0–5,0 opuszcza kartki do pasa; 5,0–6,0 podnosi wzrok przed siebie i lekko w prawo (na drzwi sali
  przed nią).
- **Okno ust:** Aga 1,50–4,01 (E01-S04-004, mowa netto 2,51 s). UWAGA: trzy słowa trwają 2,51 s (start mowy w pliku
  0,18 s; plan zakładał 1,2 s) — **do odsłuchu przez właściciela przed generowaniem** (czy w pliku są pauzy/przeciągnięcia);
  jeśli plik zostanie skrócony, okno skrócić do realnej mowy.
- **Koniec:** Aga w marszu, kartki opuszczone w lewej ręce, patrzy przed siebie w prawo.
- **NIGDY:** nikt inny w kadrze; Aga nie odwraca się; brak cięcia i najazdu.

### UJ5-06b — Aga otwiera drzwi sali, wchodzi, drzwi zamykają się (bez mowy) — 6 s — NOWE UJĘCIE
- **Kadr:** plan średni-ogólny, kamera STATYCZNA w korytarzu, patrzy na północ (`M06…widok_N`); w kadrze pierwsze drzwi
  prawej ściany (ok. 1/3 szerokości kadru od prawej krawędzi). Drzwi ZAMKNIĘTE w pierwszej klatce. Korytarz poza Agą pusty.
  „EXACTLY ONE person”.
- **Start:** Aga ok. 1,5 m przed drzwiami (od strony kamery), idzie wzdłuż prawej ściany po wolnej podłodze, plecami/3/4
  do kamery, kartki opuszczone w LEWEJ ręce.
- **Sekunda po sekundzie:** 0–0,8 dochodzi do drzwi i obraca się twarzą do nich (w prawo); 0,8–1,2 PRAWĄ ręką naciska
  klamkę (klamka po LEWEJ krawędzi drzwi); 1,2–2,3 pcha drzwi — skrzydło otwiera się DO ŚRODKA sali, obraca się na
  zawiasach z prawej strony i odchodzi od kamery; 2,3–3,5 Aga przechodzi przez próg (dwa spokojne kroki) i znika w sali;
  3,5–4,0 drzwi stoją otwarte, za nimi jasna ściana sali (nikt nie jest widoczny); 4,0–5,0 drzwi wracają i ZAMYKAJĄ się
  (Aga domyka je od środka, jej dłoni nie widać); 5,0–6,0 drzwi zamknięte, korytarz pusty.
- **Dźwięk:** klamka (ok. 0,9 s), otwieranie (1,2–2,3), domknięcie (ok. 5,0) — trzy efekty nałożone na zmierzone klatki;
  tło oddziału.
- **Koniec:** drzwi zamknięte, nikogo w kadrze.
- **NIGDY:** drzwi nie otwierają się na korytarz; Aga nie przechodzi przez zamknięte drzwi; nie otwierają się inne drzwi;
  nikt nie wychodzi z sali; za szybką w drzwiach nic nie widać; brak numeru sali i napisów.

### UJ5-07 — sala: Aga podchodzi do łóżka, chowa wyniki, zakłada rękawiczki (bez mowy) — 7 s (zamiast 4) — TRYB KLATEK
- **Kadr:** plan ogólny sali, kamera STATYCZNA (`M07…glowny` w LUSTRZE): drzwi na lewej ścianie blisko kamery, łóżko
  nogami do kamery, okno po prawej. „EXACTLY THREE people: Aga, Joanna, the patient lying in bed, each appears ONCE”.
- **Metoda:** pierwsza klatka (Seedream): Aga stoi tuż za zamkniętymi drzwiami (lewa część kadru), kartki w lewej ręce;
  Joanna stoi w wąskim przejściu między PRAWYM bokiem łóżka a oknem, na wysokości piersi pacjenta, ręce splecione; pacjent
  leży. Ostatnia klatka (Seedream): Aga stoi przy LEWYM boku łóżka na wysokości szyi pacjenta, w rękawiczkach, ręce
  opuszczone, patrzy na szyję; Joanna bez zmian. Obie do akceptacji właściciela przed wideo.
- **Sekunda po sekundzie:** 0–1,0 Aga stoi przy drzwiach, patrzy na pacjenta; Joanna patrzy na nią; 1,0–2,6 Aga idzie
  trzy spokojne kroki po WOLNEJ podłodze między ścianą z drzwiami a lewym bokiem łóżka i staje przy łóżku na wysokości
  szyi pacjenta (nie dotyka łóżka, mija krzesło z daleka); 2,6–3,8 składa kartki na pół obiema rękami i wsuwa je do LEWEJ
  bocznej kieszeni fartucha; 3,8–6,0 z PRAWEJ kieszeni wyjmuje parę jasnoniebieskich rękawiczek i zakłada je: najpierw na
  lewą, potem na prawą dłoń; 6,0–7,0 pochyla się lekko i patrzy na szyję pacjenta — skupienie kliniczne, nie strach.
  Pacjent leży nieruchomo, oczy półprzymknięte, oddycha. Joanna stoi, nie chodzi.
- **Dźwięk:** tło sali: cichy rytmiczny sygnał monitora (poza kadrem), przytłumiony gwar oddziału zza drzwi; szelest
  rękawiczek ok. 4,0–6,0 (dopasować do klatek).
- **Koniec:** = ostatnia klatka.
- **NIGDY:** nikt nie przechodzi przez łóżko ani krzesło; Aga nie obchodzi łóżka; drzwi zostają zamknięte; nikt nie siada;
  pacjent nie siada i nie mówi; brak monitora i tekstu na ścianach.
- **Kontrola:** cały klip co 0,25 s w pełnej rozdzielczości + wycinek na stopy Agi (rejestr S2-L v2); rękawiczki pojawiają
  się dopiero z kieszeni.

### UJ5-08 — „Kiedy pojawiła się wysypka?” (okno Agi) — 4 s
- **Kadr:** plan średni, dwójka przez łóżko od strony nóg łóżka, na wprost (`M07…widok_N` w LUSTRZE); Aga LEWA strona
  kadru (stoi przy lewym boku łóżka, twarzą w prawo/w dół), Joanna PRAWA (przy prawym boku, twarzą w lewo); pacjent
  pośrodku, głowa i szyja z wysypką widoczne w dolnej połowie kadru. Kamera statyczna. „EXACTLY THREE people, each
  appears ONCE, nobody close to the camera”.
- **Start:** jak koniec UJ5-07 (inny kąt).
- **Sekunda po sekundzie:** 0–1,3 Aga patrzy na szyję pacjenta; 1,50–3,10 **pyta** spokojnie, nie odrywając wzroku od szyi;
  Joanna patrzy na Agę, gotowa odpowiedzieć, usta zamknięte; 3,1–4,0 cisza.
- **Okno ust:** Aga 1,50–3,10 (E01-S04-005, mowa netto 1,60 s). Joanna i pacjent: usta zamknięte.
- **Koniec:** bez zmian względem startu.
- **NIGDY:** Aga nie dotyka pacjenta (dotyk dopiero w 12a); nikt nie zmienia miejsca.

### UJ5-09 — „Wczoraj wieczór. Doktor Bryk…” (okno Joanny) — 10 s
- **Kadr:** plan średni zbliżony JOANNY samej (od piersi w górę), 3/4, patrzy w LEWO (na Agę poza kadrem); tło: ściana z
  oknem (`M07…widok_W` w LUSTRZE), nieostra. Łóżko i pacjent pod dolną krawędzią kadru — NIEWIDOCZNE. Bez ramienia Agi.
  Kamera statyczna. „EXACTLY ONE person”.
- **Start:** Joanna stoi, ręce splecione przed sobą (poza dolną krawędzią lub na samym dole kadru).
- **Sekunda po sekundzie:** 0–1,3 patrzy na Agę, poważna; 1,50–8,18 **mówi** rzeczowo, spokojnie (pauzy wewnątrz
  naturalne); przy „w sali ósmej” krótko spogląda w lewo, w stronę drzwi, i wraca wzrokiem do Agi; 8,2–10,0 patrzy na Agę,
  usta zamknięte.
- **Okno ust:** Joanna 1,50–8,18 (E01-S04-006, mowa netto 6,68 s).
- **Koniec:** Joanna stoi, patrzy w lewo.
- **NIGDY:** w kadrze nie ma drugiej osoby ani ramienia/głowy na pierwszym planie; Joanna nie chodzi.

### UJ5-10 — „Wszyscy mężczyźni?” (okno Agi) — 5 s
- **Kadr:** zbliżenie Agi (od piersi w górę), 3/4, patrzy w PRAWO i w dół (na szyję pacjenta poza kadrem); tło: ściana z
  drzwiami (`M07…widok_S` w LUSTRZE, po poprawce z sek. 5 pkt 2), nieostra. Joanny NIE ma w kadrze. Kamera statyczna.
  „EXACTLY ONE person”.
- **Sekunda po sekundzie:** 0–1,3 patrzy w dół na szyję pacjenta, spokojna; 1,50–2,82 **pyta** spokojnie, klinicznie,
  wzrok dalej na szyi; 2,9–5,0 patrzy, usta zamknięte.
- **Okno ust:** Aga 1,50–2,82 (E01-S04-007, mowa netto 1,32 s; „two words, mouth moves only about 1.3 s”).
- **Koniec:** Aga w rękawiczkach (dłonie poza kadrem lub na dole kadru), patrzy w dół w prawo.

### UJ5-11 — „Tak.” (okno Joanny) — 5 s
- **Kadr:** zbliżenie JOANNY (twarz i ramiona — ciaśniej niż UJ5-09), 3/4, patrzy w LEWO; tło: okno, nieostre. Agi NIE ma
  w kadrze. Kamera statyczna. „EXACTLY ONE person”.
- **Sekunda po sekundzie:** 0–1,3 patrzy na Agę; 1,50–2,10 **mówi** krótko; 2,1–5,0 patrzy, usta zamknięte, nieruchoma.
- **Okno ust:** Joanna 1,50–2,10 (E01-S04-008, mowa netto 0,60 s; „one short word, mouth moves only about 0.6 s”).

### UJ5-12a — palec w rękawiczce wzdłuż wysypki (bez mowy, detal) — 5 s
- **Kadr:** detal: szyja pacjenta (od ucha do obojczyka, broda na górnej krawędzi; twarz pacjenta poza kadrem), z boku od
  strony Agi; kamera statyczna, jeden plan (bez najazdu i bez przejścia na twarz). Referencja wysypki (sek. 5 pkt 3).
  „EXACTLY ONE hand (right hand in a light-blue nitrile glove), one neck; no other people or hands”.
- **Start:** szyja z symetryczną wysypką; dłoń w jasnoniebieskiej rękawiczce wchodzi w kadr od LEWEJ, palec wskazujący
  wyprostowany, ok. 2 cm nad skórą pod uchem.
- **Sekunda po sekundzie:** 0–0,5 palec dotyka skóry pod uchem; 0,5–4,0 przesuwa się powoli wzdłuż linii zmian skóry w dół
  ku obojczykowi (bez nacisku); 4,0–5,0 palec unosi się i dłoń wychodzi z kadru w lewo. Pacjent oddycha spokojnie (lekki
  ruch szyi), nie mówi.
- **Dźwięk:** sygnał monitora poza kadrem; szelestu rękawiczki nie dodajemy (plan: BRAK DANYCH).
- **Koniec:** sama szyja z wysypką.
- **NIGDY:** brak krwi i ran; wysypka ta sama co w UJ5-07/08/13; nie ma drugiej dłoni; nie widać twarzy Agi.

### UJ5-12b — twarz Agi: skupienie kliniczne (bez mowy) — 4 s
- **Kadr:** zbliżenie twarzy Agi z lekko dolnej pozycji (od strony wezgłowia), Aga pochylona nad pacjentem, patrzy w dół;
  tło: ściana z drzwiami i świetlówka, nieostre (`M07…widok_S` w LUSTRZE po poprawce). Inny kąt niż UJ5-10. Kamera
  statyczna. „EXACTLY ONE person”.
- **Sekunda po sekundzie:** 0–2,5 patrzy w dół, oczy powoli przesuwają się wzdłuż linii (jak za palcem z 12a) — skupienie,
  rozpoznawanie anomalii, NIE strach; 2,5–4,0 powoli się prostuje, wzrok jeszcze chwilę na szyi pacjenta. Usta zamknięte
  cały klip.
- **Koniec:** Aga wyprostowana (start UJ5-13).

### UJ5-13 — „Zgłoś do nadzoru epidemicznego…” (okno Agi) — 8 s
- **Kadr:** plan średni szeroki, dwójka przez łóżko od strony nóg łóżka (`M07…widok_N` w LUSTRZE, szerzej niż UJ5-08):
  Aga LEWA (wyprostowana, twarzą w prawo, do Joanny), Joanna PRAWA (twarzą w lewo), pacjent pośrodku. Kamera statyczna.
  „EXACTLY THREE people, each appears ONCE”.
- **Start:** Aga wyprostowana przy lewym boku łóżka, ręce w rękawiczkach opuszczone; Joanna przy prawym boku.
- **Sekunda po sekundzie:** 0–1,3 Aga podnosi wzrok na Joannę; 1,50–5,83 **mówi** spokojnie, stanowczo (polecenie), stoi
  prosto, bez gestów; Joanna słucha, usta zamknięte; 6,0–6,8 Joanna kiwa raz głową; 6,8–8,0 cisza, obie stoją.
- **Okno ust:** Aga 1,50–5,83 (E01-S04-009, mowa netto 4,33 s). Joanna i pacjent: usta zamknięte.
- **Koniec:** obie stoją po swoich stronach łóżka.
- **NIGDY:** nikt nie przechodzi na drugą stronę łóżka; Joanna nie kiwa głową przed końcem kwestii (przed 5,9 s).

### UJ5-14 — „Już zleciłam. Pani doktor — myśli pani…” (okno Joanny) — 7 s
- **Kadr:** plan średni zbliżony JOANNY samej, z niższej pozycji i bardziej z boku niż UJ5-09 (profil 3/4 w lewo); tło:
  ściana z oknem, nieostra; łóżko pod dolną krawędzią. Aga POZA kadrem (właśnie rusza do drzwi). Kamera statyczna.
  „EXACTLY ONE person”.
- **Sekunda po sekundzie:** 0–1,3 patrzy w lewo na Agę; 1,50–5,46 **mówi**: najpierw rzeczowo („Już zleciłam”), potem —
  gdy Aga odchodzi — wzrok przesuwa się płynnie dalej w lewo, w stronę drzwi (podąża za Agą), pytanie zadane już do
  odchodzącej, z niepokojem; 5,5–7,0 patrzy w stronę drzwi, usta zamknięte.
- **Okno ust:** Joanna 1,50–5,46 (E01-S04-010, mowa netto 3,96 s).
- **Koniec:** Joanna patrzy w lewo, w stronę drzwi.
- **NIGDY:** Joanna nie chodzi; brak drugiej osoby w kadrze.

### UJ5-15 — „Nie wiem jeszcze. Dlatego pytam.” i wyjście (okno Agi) — 9 s
- **Kadr:** plan średni, kamera STATYCZNA w sali, patrzy na ścianę z drzwiami na wprost (`M07…widok_S` w LUSTRZE po
  poprawce: bez łóżka na pierwszym planie); drzwi pośrodku kadru, od środka: zawiasy LEWA krawędź, klamka PRAWA. Joanny i
  pacjenta NIE ma w kadrze. „EXACTLY ONE person”.
- **Start:** drzwi ZAMKNIĘTE; Aga stoi przed nimi, plecami do kamery, nieco na prawo od środka drzwi (od strony klamki),
  PRAWA dłoń (bez rękawiczki) spoczywa na klamce.
- **Sekunda po sekundzie:** 0–1,3 stoi, odwraca głowę przez PRAWE ramię w stronę Joanny (twarz w 3/4 profilu, ku prawej
  stronie kamery), tułów dalej do drzwi; 1,50–4,18 **mówi** przez ramię, spokojnie, ręka na klamce, bez ruchu ciała;
  4,2–4,6 głowa wraca do drzwi; 4,6–5,0 naciska klamkę; 5,0–6,0 ciągnie drzwi do siebie — skrzydło otwiera się DO ŚRODKA
  sali, obraca się na lewych zawiasach w stronę kamery, Aga cofa się pół kroku w prawo, żeby je przepuścić; za drzwiami
  jasny, pusty korytarz; 6,0–7,0 przechodzi przez próg na korytarz; 7,0–8,0 z korytarza PRAWĄ ręką przyciąga drzwi —
  zamknięte w 8,0; 8,0–9,0 zamknięte drzwi, nikogo w kadrze.
- **Okno ust:** Aga 1,50–4,18 (E01-S04-011, mowa netto 2,68 s; w pliku mowa od 0,18 s).
- **Dźwięk:** klamka (ok. 4,7 s), otwarcie (5,0–6,0) z wejściem gwaru korytarza, domknięcie (ok. 8,0) i ucięcie gwaru —
  na zmierzone klatki; ostatni dźwięk przed cięciem do Wstawki T-10 (PRZ L46-L49).
- **Koniec:** drzwi zamknięte, pusta ściana (pierwsza klatka Wstawki T-10 po cięciu).
- **NIGDY:** drzwi nie otwierają się na korytarz; Aga nie otwiera drzwi przed końcem kwestii; nie przechodzi przez
  zamknięte drzwi; nikt nie wchodzi z korytarza; w korytarzu nikogo nie widać.

## 5. Przygotowanie przed generowaniem (tanie kroki, do zgody właściciela)

1. **Lustrzane referencje sali M07** (`glowny`, `widok_N`, `widok_W`, `widok_S`) — odbicie poziome PIL, 0 USD; zapis obok
   oryginałów z dopiskiem `_lustro`. Decyzja D1 (alternatywa: oryginały bez lustra, wtedy w sali Aga z PRAWEJ, Joanna z
   LEWEJ, a Aga wchodzi od prawej — odwrócony kierunek względem korytarza).
2. **`M07…widok_S` (lustro) poprawiony** (Seedream, ok. 0,04 USD): usunąć łóżko z pierwszego planu (kamera stoi między
   łóżkiem a ścianą z drzwiami) i przestawić / usunąć niebieskie krzesło tak, by zgadzało się z `glowny` (przy wezgłowiu,
   po stronie drzwi); tabliczka przy drzwiach bez liter. Używany w UJ5-10, -12b, -15.
3. **Referencja wysypki** (Seedream na bazie `PACJENT_45_3_4_prawo`, ok. 0,04 USD): ta sama twarz i koszula, symetryczna
   wysypka wzdłuż obu stron szyi (wygląd do akceptacji — scenariusz mówi tylko „dziwna symetryczna wysypka”). Używana w
   UJ5-07, -08, -12a, -13. Brak referencji wysypki = ryzyko innej wysypki w każdym ujęciu. Uwaga planu (LK-05): nie wiadomo,
   czy generator przyjmie kadr z wysypką — sprawdzić na tym obrazie, zanim powstanie wideo.
4. **Referencja studentów** (Seedream, 3 osoby w jednym obrazie, ok. 0,04 USD, opcjonalnie): wygląd z sek. 2 (PROPOZYCJA).
   Bez niej studenci idą jak statyści bez referencji (większe ryzyko podobieństwa do Pawła/Agi).
5. **Klatki do trybu klatek:** UJ5-07 (2 obrazy, ok. 0,08 USD); UJ5-15 pierwsza klatka opcjonalnie (ok. 0,04 USD) — każdy
   do akceptacji.
6. **Odsłuch właściciela przed generowaniem:** E01-S04-004 „Wiem o tym.” — 2,51 s mowy netto na 3 słowa (plan 1,2 s);
   E01-S04-003 „Kochana jesteś.” — 1,41 s na 2 słowa (plan 0,8 s); E01-S04-007 „Wszyscy mężczyźni?” — 1,32 s (plan 0,8 s).
   Pierwsze najbardziej podejrzane (czy są pauzy / przeciągnięcia / coś dodatkowego). Jeśli plik zostanie przycięty,
   okno ust skrócić do nowej mowy netto.

Koszt przygotowania: obowiązkowe pkt 2, 3, 5 (UJ5-07) = 4 obrazy, ok. 0,16 USD; z opcjonalnymi (pkt 4, klatka UJ5-15) =
6 obrazów, ok. 0,24 USD.

## 6. Długości i koszt (Seedance 2.5 Flash 480p, ok. 0,0675 USD/s)

| Ujęcie | Generować (s) | Koszt (USD) |
|---|---|---|
| UJ5-01 | 4 | 0,27 |
| UJ5-02/03 | 9 | 0,61 |
| UJ5-04 | 6 | 0,41 |
| UJ5-05 | 5 | 0,34 |
| UJ5-06 | 6 | 0,41 |
| UJ5-06b | 6 | 0,41 |
| UJ5-07 | 7 | 0,47 |
| UJ5-08 | 4 | 0,27 |
| UJ5-09 | 10 | 0,68 |
| UJ5-10 | 5 | 0,34 |
| UJ5-11 | 5 | 0,34 |
| UJ5-12a | 5 | 0,34 |
| UJ5-12b | 4 | 0,27 |
| UJ5-13 | 8 | 0,54 |
| UJ5-14 | 7 | 0,47 |
| UJ5-15 | 9 | 0,61 |
| **Razem wideo (16 klipów)** | **100 s** | **ok. 6,75 USD** (100 × 0,0675; suma zaokrąglonych pozycji 6,78) |
| Obrazy przygotowawcze (sek. 5) | 4–6 obrazów | ok. 0,16–0,24 USD |

Porównanie z tabelą audio (`E01_ujecia_dopasowane_do_audio.md`, UJ05_scena4: 15 ujęć, 89 s do generowania): +6 s
(nowe UJ5-06b), +3 s (UJ5-07 z rękawiczkami), +4 s (nowe UJ5-12b), +2 s (UJ5-15 z drzwiami), −2 s (połączenie
UJ5-02/03), −2 s (UJ5-06 bez wejścia do sali) = 100 s.

Generowanie: po jednym ujęciu, każde pokazane osobno (§11), tylko na wyraźne polecenie z kwotą.

**Decyzje dla właściciela (krótko):**
- D1: lustro referencji sali (domyślnie TAK; sek. 5 pkt 1).
- D2: wygląd studentów i rękawiczek (PROPOZYCJA, sek. 2) — scenariusz ich nie opisuje.
- D3: rękawiczki przy wyjściu — domyślnie Aga zdejmuje je poza kadrem w UJ5-14 i wychodzi z gołymi dłońmi; alternatywa:
  wychodzi w rękawiczkach (wtedy w UJ5-15 dłoń w rękawiczce na klamce).
- D4: UJ5-12 jako dwa klipy (12a detal + 12b twarz, +4 s, ok. 0,27 USD) czy sam detal 5 s (twarz Agi widoczna dopiero w
  UJ5-13).
- D5: odsłuchy z sek. 5 pkt 6.

## 7. Kontrola każdego wygenerowanego ujęcia (zanim pokażę właścicielowi)

1. Cały klip od 0 s w pełnej rozdzielczości, co 0,25 s; przy chodzeniu (UJ5-02/03, -06b, -07, -15) dodatkowo 10 kl./s na
   wycinku stóp.
2. Stopy zawsze na podłodze; sylwetka nie nachodzi na łóżko, krzesło, wózek, drzwi; w UJ5-02/03 postacie nie przenikają
   się przy mijaniu.
3. Liczba osób = tyle, ile w karcie; nikt nie jest zdublowany (szczególnie studenci vs Paweł, statyści vs Aga); strony
   kadru zgodne z osią (korytarz: Aga L→P; sala: Aga z lewej, Joanna z prawej).
4. Drzwi: otwarcie i zamknięcie widoczne tam, gdzie w karcie, skrzydło otwiera się do środka sali; dźwięki nałożone na
   zmierzone klatki.
5. Usta: pomiar na wycinku ust co 0,1 s; plik audio przesuwany do ruchu ust (bez ponownego generowania); słuchający ma
   usta zamknięte.
6. Rekwizyty zgodne z tabelą w sek. 3 na początku i na końcu klipu (kartki w lewej ręce → kieszeń; rękawiczki dopiero z
   kieszeni; wysypka identyczna w UJ5-07, -08, -12a, -13).
7. Brak tekstu, liter i cyfr w kadrze (tabliczki, identyfikator, kartki wyników).
8. Po miksie: strumień audio i poziom > -60 dB; tło bez buczenia (pasmo < 200 Hz), tło sali z przerwami ciszy między
   sygnałami monitora.

## Decyzje właściciela i przygotowanie (2026-12-06)

- **D1** lustro sali — TAK: `media/scena4/referencje/M07_SZPITAL_SALA_PACJENTA_{glowny,widok_N,widok_W,widok_S,widok_E}_lustro.jpg` (PIL, 0 USD).
- **D2** rękawiczki jasnoniebieskie; studenci wg propozycji z sek. 2. **D3** Aga zdejmuje rękawiczki (poza kadrem, UJ5-14).
  **D4** wysypka jako dwa klipy (UJ5-12a + UJ5-12b).
- **Tło oddziału:** `media/scena4/audio/S4_tlo_oddzial_bez_buczenia.wav` — z `S5_tlo_szpital_oddzial_zakazny` (szeroki szum
  poniżej ok. 600 Hz, jak „samochody”): 3× highpass 300 Hz, afftdn, lowpass 12 kHz; pasmo < 200 Hz z -41,8 do -66,3 dB.
  W podglądzie: korytarz ×0,8, w sali (drzwi zamknięte) ×0,25, w UJ5-15 przy otwartych drzwiach znów ×0,8.
- **Podgląd audio (90 s, zapas 1 s przed mową wycięty):** `S4_podglad_audio_cala_scena_z_tlem.mp3` i `…_bez_tla.mp3`,
  skrypt `media/scena4/audio/zloz_podglad_audio_scena4.py`. Starty kwestii zmierzone (silencedetect) = okna ust ±0,13 s.
  Drzwi: efekty ze sceny 2 (`S2_drzwi_otwarcie/zamkniecie`). Brak sygnału monitora (efekt do wygenerowania w ElevenLabs).
- **Odsłuch:** w E01-S04-004 „Wiem o tym.” jest wewnętrzna pauza ok. 0,4 s (podgląd 23,48–23,90 s).

## Audio i obrazy dopracowane (2026-12-06, polecenie właściciela „dopracuj dźwięki, dialogi i obrazy”)

**Dialogi — sprawdzone rozpoznawaniem mowy ElevenLabs (scribe_v1, słowa z czasami):** 10 z 11 plików = dokładnie tekst
scenariusza. **E01-S04-004 „Wiem o tym.” — kwestia powiedziana DWA razy** (0,30–1,00 i 1,70–2,40 s). Użyte jedno
powtorzenie: `media/scena4/audio/dialogi/E01-S04-004_Wiem_o_tym_jedno_powtorzenie.wav` (0–1,30 s, wyciszenie od 1,12 s);
mowa netto 0,82 s (od 0,18 s). Okno ust UJ5-06: **1,50–2,32** (zamiast 1,50–4,01). „Kochana jesteś.” (1,06 s mowy) i
„Wszyscy mężczyźni?” (1,12 s) — bez dodatkowych słów, długość naturalna; zostają.
Pauzy wewnątrz: S04-006 (0,48 s po „wieczór.” i po „ósmej”), S04-010 (0,5 s po „Doktor,” — myślnik w scenariuszu) — zostają.

**Efekty:**
- `S4_monitor_sygnal_72_min.wav` — sygnał monitora (1 kHz, 90 ms, 72/min), syntetyczny (ffmpeg, 0 USD, bez szumu),
  w sali od UJ5-07 do końca, cicho (max ok. -30 dB w miksie).
- `S4_rekawiczki_zakladanie.mp3` — ElevenLabs (sound-generation), UJ5-07 od 3,8 s; wariant 2 nieużyty (głośniejszy dół).
- Drzwi: `S2_drzwi_otwarcie/zamkniecie` (UJ5-06b, UJ5-15); kroki studentów `S2_kroki_sala` ×0,3 w UJ5-02/03 — po
  wygenerowaniu wideo dopasować do tempa kroków.
- Tło oddziału bez buczenia (jak wyżej).

**Obrazy (Seedream 5.5, 7 obrazów ≈ 0,25 USD, w tym 1 odrzucony):**
- `referencje/PACJENT_45_wysypka_3_4_prawo.jpg` — symetryczna wysypka (czerwone grudki pasami po obu stronach szyi), bez
  krwi i ran; generator przyjął kadr (LK-05 dla obrazu: OK).
- `referencje/M07_SZPITAL_SALA_PACJENTA_widok_S_lustro_poprawiony.jpg` — ściana z drzwiami bez łóżka i krzesła, klamka po
  PRAWEJ (UJ5-10, -12b, -15).
- `referencje/STUDENCI_3_glowny.jpg` — dwie kobiety z kucykami (ciemny blond, czarne), mężczyzna jasny blond; fartuchy do
  połowy uda (krótsze niż Agi), szare ubrania, zeszyty.
- `klatki/UJ5-07_start.jpg` — Aga przy zamkniętych drzwiach z kartkami, pacjent z wysypką, Joanna po prawej przy oknie.
- `klatki/UJ5-07_koniec.jpg` (z tej samej linii co start — ten sam kadr) — Aga po lewej stronie łóżka, w jasnoniebieskich
  rękawiczkach, ręce opuszczone, obie stopy na podłodze obok łóżka, kartek brak. Odrzucony v1
  (`klatki/odrzucone/UJ5-07_koniec_v1_dlon_na_barierce.jpg`): dłoń na barierce, buty pod łóżkiem (ryzyko przenikania).
  Uwaga: Aga stoi bliżej środka łóżka niż szyi — pochylenie w ostatniej sekundzie wystarczy.
- `klatki/UJ5-15_start.jpg` — Aga tyłem przy zamkniętych drzwiach, prawa goła dłoń na klamce (prawa krawędź drzwi).

**Poprawka właściciela (2026-12-06): za duża przerwa „Kochana jesteś.” → „Wiem o tym.”, bez powtórzenia.**
Było 2,96 s ciszy (19,66 → 22,62). Montaż: UJ5-05 kończy się na 3,0 s klipu (po kwestii, bez powrotu głowy na wprost),
UJ5-06 zaczyna się od 1,2 s klipu. Teraz przerwa 0,80 s (19,62 → 20,42, STT). „Wiem o tym.” jeden raz (STT). Scena
w podglądzie: 87,8 s.

**Poprawka właściciela (2026-12-06): „Wiem o tym.” — z uśmiechem, żona do męża.** Nowe nagranie ElevenLabs (głos Agi
`Kinga – Warm & Energetic Polish Voice`, eleven_v4, stability 0,5, tag „[warmly, smiling, affectionate, a wife to her
husband]”). 3 próby: v3 odrzucona (śmiech + powtórzenie „wiem o tym, wiem o tym”), v1 użyta, v2 zapasowa. Plik
`media/scena4/audio/dialogi/E01-S04-004_Wiem_o_tym_z_usmiechem.wav` (0–1,45 s); mowa 0,24–1,22 s.
**Okno ust UJ5-06: 1,50–2,48** (mowa netto 0,98 s). W podglądzie: „Kochana jesteś.” do 19,62, „Wiem o tym.” 20,32–21,28
(przerwa 0,70 s, STT). Poprzednie przycięcie przeniesione do `media/archiwum_robocze/scena4/`. Reszta audio przyjęta.

**Zmiana tekstu (właściciel 2026-12-06): E01-S04-004 „Wiem o tym.” → „Ty też.”** (odpowiedź Agi na „Kochana jesteś.”,
z uśmiechem, żona do męża; „Wiem o tym.” oklepane i powtarzało „Wiem.” z S04-002). Nagranie ElevenLabs (ten sam głos
Agi, eleven_v4, tag „[warmly, smiling, affectionate, a wife to her husband, softly]”), 3 próby: v1 i v2 odrzucone
(powtórzenie „Ty też. Ty też.”), v3 użyta, +6 dB do poziomu innych kwestii Agi. Plik
`media/scena4/audio/dialogi/E01-S04-004_Ty_tez.wav` (0–1,0 s), mowa 0,06–0,80 s (netto 0,74 s).
**Okno ust UJ5-06: 1,50–2,24.** Prompt UJ5-06: „says {Ty też.} — two very short words, mouth moves only about 0.7 s”.
W podglądzie: „Kochana jesteś.” do 19,62, „Ty też.” 20,30–21,06 (przerwa 0,68 s, STT). Nagrania „Wiem o tym” → archiwum.

**Poprawka właściciela (2026-12-06): krótsze przerwy między kwestiami.** Montaż (wejście–wyjście w czasie klipu; klipy
generowane w pełnej długości z sek. 6, cięcia tylko w montażu): 01 0–4 | 02/03 0–6,9 | 04 1,3–3,9 | 05 1,2–3,0 |
06 1,2–3,2 | 06b 0–5,4 | 07 0–7 | 08 1,2–3,3 | 09 1,3–8,5 | 10 1,3–3,0 | 11 1,2–2,6 | 12a 0–4 | 12b 0–3 | 13 1,2–6,2 |
14 1,4–5,8 | 15 1,3–9,0. Scena 66,2 s (było 87,8). Przerwy między kwestiami 0,60–0,82 s (STT całego podglądu).
Dłuższe ciche fragmenty zostają tylko tam, gdzie jest akcja bez słów: przejście Agi do sali + rękawiczki (13,7 s)
i badanie wysypki (8,2 s). Uwaga dla wideo: części ujęć po kwestii (np. UJ5-06 opuszczanie kartek, UJ5-05 powrót głowy)
nie wejdą do montażu — sprawdzić ciągłość kartek na cięciu UJ5-06 → UJ5-06b.

**Audio sceny 4 zaakceptowane przez właściciela (2026-12-06): „Teraz jest super, brzmi naturalnie.”**

**Decyzje ABC (2026-12-06):** tło A) ciche tło oddziału (wersja `S4_podglad_audio_cala_scena_z_tlem.mp3`); obrazy
przygotowawcze A) zaakceptowane; napis „T−9” A) w montażu na początku, na UJ5-01 (ok. 2 s, jak w scenie 3).
Kolejność odcinka: scena 2 → P1 → scena 3 (Q-08 A).

## Klipy próbne (2026-12-06, decyzja właściciela B: najpierw 1–2 klipy) — koszt 0,7454 USD

- **UJ5-07 (7 s, tryb klatek, 0,4736 USD) — OK.** Kontrola co 0,25 s + zbliżenia: Aga idzie 0,5–2,0 s po wolnej podłodze,
  stopy na podłodze, łóżka nie dotyka; składa i chowa kartki do kieszeni ok. 2,5–3,5 s; wyjmuje jasnoniebieskie
  rękawiczki ok. 4,7 s i zakłada je do ok. 6,7 s; Joanna stoi; pacjent leży; drzwi zamknięte; kamera statyczna.
  Odchylenie: na końcu Aga stoi wyprostowana (bez pochylenia) — jak ostatnia klatka. `media/scena4/wideo/UJ5-07.mp4`.
- **UJ5-08 (4 s, tryb referencji + głos, 0,2718 USD) — ODRZUCONY.** Generator ustawił kamerę od WEZGŁOWIA: głowa
  pacjenta do góry nogami na pierwszym planie przy kamerze, wysypka niewidoczna, twarz Agi pochylona — ust nie da się
  ocenić; łamie „nobody close to the camera” i oś sali. `media/scena4/wideo/odrzucone/UJ5-08_v1_kamera_od_glowy.mp4`.
  Wniosek: ujęcia w sali (08, 09, 10, 11, 13, 14) robić w TRYBIE KLATEK — pierwsza klatka z Seedream od strony nóg łóżka
  (na bazie `UJ5-07_koniec` / `widok_N_lustro`), żeby generator nie wymyślał kąta kamery.
- **Uzupełnienie (właściciel, 2026-12-06):** w odrzuconym UJ5-08 v1 pacjent ma DWIE głowy (na poduszce i do góry nogami
  przy kamerze). Przeoczone w mojej kontroli — zasada dopisana do `INSTRUKCJA_unikanie_bledow_generowania_wideo.md` §15
  (liczenie głów/rąk/nóg każdej osoby w pełnej klatce). UJ5-07 sprawdzony ponownie pod tym kątem: jedna głowa pacjenta.
- **UJ5-08_start v2 (decyzja B właściciela, 2026-12-06, ok. 0,035 USD):** v1 odrzucona — łóżko za krótkie przy ujęciu od nóg
  (barierka pod klatką piersiową, pacjent „bez nóg”); v1 w `klatki/odrzucone/`. Prompt v2: łóżko ok. 2 m, zarys obu nóg i stóp
  pod prześcieradłem przy barierce, Aga bliżej głowy pacjenta, „exactly ONE head and two hands”. Kontrola: 3 osoby, po 1 głowie,
  po 2 dłonie (pacjent obie na prześcieradle, Aga w niebieskich rękawiczkach, Joanna splecione), stopy na podłodze, wysypka widoczna.

### Partia 1 — wynik generowania (2026-12-06, decyzja B właściciela; faktycznie 2,64 USD)
| Klip | Tryb | Wynik kontroli (co 0,25 s, liczenie osób/głów/dłoni) | Uwagi do montażu |
|---|---|---|---|
| UJ5-08 | klatka v2 | OK: 3 osoby, po 1 głowie; łóżko pełnej długości; Aga w rękawiczkach | usta Agi ruszają się ok. 0,75–3,0 s (wcześniej niż okno 1,50) → w montażu kwestię 005 ustawić od ok. 0,8 s klipu (cięcie początku ok. 0,5 s) |
| UJ5-01 | referencje | OK: 1 osoba (statysty nie ma — dopuszczalne), wózek i krzesła przy prawej ścianie, kartki w rękach | — |
| UJ5-04 | referencje | OK: Aga + w głębi Paweł i 2 studentów (nie 3; daleko, nieostro); na początku patrzy w kamerę, potem w kartki | usta ok. 2,25–3,5 i krótko 4,75–5,25 → kwestię 002 ustawić od ok. 2,2 s klipu; końcówkę po 4,6 s wyciąć |
| UJ5-05 | referencje | OK: Paweł + 2 studentów za nim; głowa przez ramię 1,75–3,25 | usta ok. 2,25–3,25 → kwestię 003 od ok. 2,2 s klipu |
| UJ5-06 | referencje | OK: 1 osoba, kamera jedzie bokiem, uśmiech | usta ok. 1,75–2,25 (zgodnie z oknem), 3,5–5,0 patrzy przed siebie |
| UJ5-06b | referencje | OK z uwagą: drzwi otwierają się NA KORYTARZ (Aga ciągnie je do siebie, wchodzi za skrzydło), zamknięte od 5,5 s; 0–1,0 s plecy Agi tuż przy kamerze | w montażu zacząć od ok. 1,25 s; efekty drzwi przesunąć: klamka ok. 2,6 s, otwarcie 2,75–3,5, domknięcie ok. 5,3 s klipu |
| UJ5-02/03 | referencje | ODRZUCONY: zdublowana blondynka-studentka (6 osób zamiast 5), Aga i Paweł zatrzymują się twarzą w twarz | `wideo/odrzucone/UJ5-02_03_v1_zdublowana_studentka.mp4` |

### Nowa inscenizacja korytarza — wynik (2026-12-06)
Klatki UJ5-02 v2: widok ściśle z boku, ściana równoległa do kadru, wszyscy na środku korytarza (v1 odrzucona — „wychodzą ze ściany”).
| Klip | Kontrola | Montaż |
|---|---|---|
| UJ5-02_rozmowa (10 s, klatka start+koniec) | OK: 5 osób, studenci mijają parę od strony okien i wychodzą lewą krawędzią ok. 6,5 s; Aga i Paweł stoją ok. 0,8 m od siebie; przy 8,5 s skok kadru do klatki końcowej | 0–8,4 s; 001 od 2,5 s, 002 od 6,3 s; kroki studentów ×0,3 |
| UJ5-04_pocalunek (6 s, klatka start) | OK: 2 osoby; pocałunek w czoło 2,5–3,5 s, Aga zamyka oczy i się uśmiecha | 0–5,6 s; 003 od 0,75 s, 004 od 4,2 s |
| UJ5-05_rozejscie (5 s, klatka = koniec UJ5-02) | OK: Paweł w lewo, Aga w prawo, mijają się ok. 2 s (Paweł przed nią, bez przenikania) | 0–4,6 s |
Głosy nałożone skryptem `media/scena4/montaz/naloz_glos.py` (`wideo/z_glosem/`). Podgląd `S4_podglad_korytarz_i_sala_z_glosem.mp4` (37,9 s): UJ5-01 → 02 → 04 → 05 → 06b (od 1,25 s) → 07 → 08; STT: każda kwestia raz, w kolejności. Odrzucone z wersji v1 klatek: UJ5-02_rozmowa i UJ5-05_rozejscie (ok. 1,05 USD).
