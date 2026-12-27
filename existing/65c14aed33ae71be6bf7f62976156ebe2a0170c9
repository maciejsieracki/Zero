# E01 — Scena 10 (pokój Karoliny, T−5): karty ujęć z rozpisaniem sekunda po sekundzie

Polecenie właściciela (2026-12-06): „tak dokładnie musisz opisywać wszystkie sceny na podstawie obecnych błędów […] sekundę po
sekundzie, co się ma dziać, co ktoś ma robić, jak ma otwierać, jak ma przechodzić, skąd ma wchodzić”.

Podstawa: plan `docs/produkcja/ujecia/UJ17_scena10.md` (zdarzenia Z01–Z16, kwestia K01, kolejność, sek. 2, 3A–3G, 5, 6),
okna z realnego audio `docs/produkcja/wideo/E01_ujecia_dopasowane_do_audio.md` (sekcja `## UJ17_scena10`) i
`docs/produkcja/audio/E01_czasy_realne.json` (E01-S10-001), rejestr błędów `INSTRUKCJA_unikanie_bledow_generowania_wideo.md`
(§0, §3, §9, §11, §12, §14 i dodatki ECHO-103), wzór `KARTY_UJEC_P1.md`. Obrazy referencyjne obejrzane na planszach
`/tmp/claude-0/plansze/UJ17_scena10_*.jpg` (M16_POKOJ_KAROLINY: glowny, widok_N/E/S/W, zero_day; KAROLINA_19: wszystkie
widoki; MICHAL_22_glowny i _tyl tylko jako wzór swetra). Ten plik niczego nie generuje i nic nie kosztuje.

Sekwencja jest cicha: jedyny głos to nagrany komunikat automatu z telefonu (K01). Karolina nie mówi w żadnym ujęciu —
**usta zamknięte w każdym klipie**.

## A0. Przegląd po produkcji scen 0–6 i wstawki T−10 (ZERO-E01-UJECIA-014, 2026-12-07)

**Sekwencja w filmie:** **scena 14** (dawna scena 10, UJ17, pokój Karoliny, T−5) (`docs/produkcja/NUMERACJA_SCEN_E01.md`).

Ta sekcja jest nadrzędna wobec sekcji 0–7 tej karty tam, gdzie się z nimi różni. Każdy punkt ma źródło (ECHO z `autobot/DECYZJE.md` albo plik oceny). Treść scenariusza i dialogów bez zmian. Zestawienie wszystkich kart: `docs/produkcja/wideo/PRZEGLAD_planow_po_scenach_0-6.md`. Koszt 0, nic nie generowano.

### A0.1 Zasady ogólne z produkcji scen 0–6 i T−10

- **Klatki i referencje:** od wznowienia prac obrazy (klatki startowe, ostatnie klatki, poprawki referencji) robimy przez API GPT; Seedream tylko jako zapas. Płatnie zlecamy wyłącznie wideo, zawsze za zgodą z kwotą. Wszędzie, gdzie ta karta podaje „Seedream, ok. 0,04 USD”, czytaj „GPT (opłacone z góry), test na jednym obrazie przed pierwszą serią” [ECHO-141, ECHO-201].
- **Kolejność pracy:** audio sceny → pomiar → oś czasu w scenariuszu i karcie → klatki (Operator → niezależny Evaluator → Final Control wg checklisty, jedna automatyczna runda poprawek) → plansza z dużymi białymi podpisami I werdyktami Evaluatora → „tak” właściciela → wideo po jednym ujęciu [ECHO-153, ECHO-155, ECHO-164 Q02, ECHO-187; `FINAL_CONTROL_S6_klatki_i_scenopis.md` pkt 4; B-158, B-169].
- **Czasy mowy:** okna ust liczone z pomiaru pliku (próg −35 dBFS, ramki 10 ms), nie z szacunku; rozbieżność > 40 ms względem karty poprawiamy PRZED generowaniem; dźwięk kwestii startuje w klatce otwarcia ust; w razie rozjazdu zwalniamy obraz (≤ ok. 30 %) tylko w oknie mowy, głosu nigdy nie przyspieszamy [ECHO-153, ECHO-180; `AUDYT_czasow_dialogow_E01.md`; B-131].
- **Tempo dialogu:** odpowiedź zaczyna się ≤ 1,0 s po końcu poprzedniej kwestii; dłużej tylko przy akcji lub ciszy zapisanej w scenariuszu. Fragmentów bez dialogu (przejścia, chodzenie, drzwi, gesty) NIE skracamy bez polecenia właściciela [ECHO-172, ECHO-176; B-133, B-134].
- **Rekwizyty:** liczba i stan każdego rekwizytu identyczne we wszystkich klatkach i klipach; w poleceniu podajemy liczbę wprost („exactly two sheets of paper”); Evaluator liczy je na każdej klatce [ECHO-182].
- **Strony w poleceniach:** w układzie kadru („frame-left / frame-right”), strona anatomiczna tylko dodatkowo; telefon przy uchu ekranem do policzka [`DECYZJE_ORKIESTRATORA_klatki_S6_runda1.md` pkt 3–4].
- **Zachowanie postaci:** akcja dzieje się w Polsce/Europie — nikt się nie kłania (w poleceniu „no bowing”), ukłon w klipie = cięcie albo odrzucenie [ECHO-190].
- **Dźwięk:** mowa ok. −20,5 LUFS na odcinkach mowy, szczyt ≤ −1 dBTP, bez limitera na mowie; tło jako cichy szum pod dialogiem (wzorzec sceny 6 v4: tło −6 dB, klawiatura łącznie −12 dB względem pierwszych podglądów); efekty na zmierzone klatki zdarzeń, najpierw z biblioteki [ECHO-179, ECHO-185, ECHO-188, ECHO-199; `docs/produkcja/audio/POMIAR_poziomow_E01_sc0-6.md`].
- **Muzyka:** w miksie każdej sceny (zapisy „bez muzyki” w tej karcie dotyczą tylko poleceń dla generatora wideo — klip bez muzyki); kształt 50 % do pierwszej kwestii → 30 % pod dialogiem → 50 % po ostatniej, rampy 0,5 s; poziom względem pliku muzyki ok. −18,8 dB poza dialogiem i −23,2 dB pod dialogiem; najpierw przegląd `media/muzyka/E01/`, generowanie dopiero, gdy scena jest w produkcji [ECHO-169, ECHO-171 Q18, ECHO-173, ECHO-174, ECHO-179, ECHO-184]. Opis muzyki w `docs/produkcja/audio/MUZYKA_E01_opis_scen.md` jest starszy niż Q18 B — przy sprzeczności obowiązuje ECHO.
- **Skróty w nagraniach:** czytane fonetycznie po polsku (WHO = „wu-ha-o”); w tekście dla generatora głosu zapis fonetyczny, na ekranie zapis literowy [ECHO-189].
- **Napis czasu:** jeśli scena ma napis, to w formacie „T−5” (litera T, znak minus U+2212, liczba; bez „dni”, bez „minus”), na początku sceny, w montażu [decyzja właściciela 2026-12-06 w `DECYZJE_karty_ujec.md`; scenariusz E01 L89–90; B-151]. Scenariusz ma ten nagłówek na początku sceny, więc napis jest częścią kanonu (nota produkcyjna scenariusza, ECHO-107).

### A0.2 Zmiany i ryzyka właściwe tej karcie

- **Okna mowy:** E01-S10-001 (głos z telefonu) — koniec mowy −0,48 s względem karty; poprawić wg `AUDYT_czasow_dialogow_E01.md` sek. 4 „Scena 14” [ECHO-180].
- **Telefon Karoliny** — ten sam co we wstawkach T−7 i T−5 [ECHO-182].
- **Muzyka:** scenariusz ma „Cisza. Bez muzyki.”, ale właściciel w Q18 B wprost zastąpił „NIE” dla sceny 14 → muzyka TAK (50/30/50); decyzja podjęta; informacyjnie: jeśli cisza ma zostać, wystarczy sprostowanie jednym zdaniem [ECHO-171 Q18 B, ECHO-174; N3 oceny].
- Przejrzano pozostałe sekcje — bez zmian poza A0.1.

## 0. Co zmieniam względem planu UJ17 (i dlaczego — z rejestru błędów)

| Plan UJ17 | Zmiana | Błąd z rejestru, który to wymusza |
|---|---|---|
| Sek. 3.1: okno po P, krzesło w kącie po L ok. 3 m od Karoliny (ZAŁOŻENIE, Q-11) | układ wzięty z referencji M16: okno na ścianie na wprost drzwi, Karolina pod LEWĄ częścią okna, fotel w PRAWYM rogu przy oknie, między nimi okrągły stolik; oś odwrócona: Karolina z LEWEJ, fotel z PRAWEJ, ona patrzy w PRAWO | §3: model trzyma się obrazu referencyjnego, słowny opis kamery/układu nie wygrywa z referencją; dodatki ECHO-103: rekwizyt musi być na widoku miejsca |
| „Krzesło w kącie” (SCEN L993; RZ-03, Q-15) | sweter leży na zielonym FOTELU z referencji (ten sam fotel co w Scenie 14 i na `M16…zero_day`); **decyzja właściciela** — jeśli ma być krzesło, najpierw poprawić referencję (sek. 5) | §10 i §12 pkt 3: element referencji pojawia się w wideo, prompt go nie usunie; najpierw poprawić obraz |
| Prompty 3G: „light hair, sweatshirt and trousers” (RZ-05, Q-09) | strój i włosy z obrazów `KAROLINA_19_*`: ciemnobrązowe włosy, oliwkowa koszula-kurtka, kremowy T-shirt, jasne spodnie (sek. 2) | dodatki ECHO-103: opis stroju niezgodny z obrazem referencyjnym |
| UJ17-02: tekst wiadomości „Gorączka trochę spada…” i znacznik generowane na ekranie | ekran generowany BEZ liter (pusty dymek), tekst TE01/TE02 nakładany w montażu; zalecane: kadr nieruchomy z Seedream zamiast klipu (sek. 5, decyzja D3) | zasada „brak tekstu w obrazie, napisy tylko w montażu” (AN3 R-45; generator psuje napisy i polskie znaki, LK-09) |
| UJ17-03: lista połączeń „bez czytelnych liter” | ekran nieostry (głębia ostrości na kciuku), żadnych liter, cyfr, nazw | jw. |
| UJ17-07: wstaje, kładzie telefon, idzie do krzesła — 4 s, ruch po pokoju z meblami | 6 s, kamera STATYCZNA, droga po wolnym dywanie opisana (krok w przód, w prawo, staje przed fotelem, stolik omija od strony pokoju); TRYB KLATEK | S2-L v1/v2: ruch między meblami = przechodzenie przez meble; S2-C: dużo akcji w krótkim klipie = spóźnienia |
| UJ17-08 i UJ17-09 „w jednym klipie” (sek. 4.5 planu) | dwa osobne klipy po 4 s (dłonie z bliska → nadruk z bliska to zmiana planu) | S2-H: zmiana planu w jednym klipie = przenikanie / skok |
| Ujęcia 3 s (UJ17-03, -08, -09, -10, -11) | generowane po 4 s (minimum generatora), w montażu przycięte do 3 s — podany wycinek | wymóg generatora 4–15 s; §9 pkt 4 |
| UJ17-04: „w pierwszych 0,5 s unosi telefon do ucha”, okno 12,5–15,6 s | klip 7 s; telefon przy uchu do 1,3 s, komunikat automatu 1,50–3,93 (realne audio 2,43 s); Karolina usta zamknięte cały klip | S2-C: akcja fizyczna kończy się PRZED oknem dźwięku; S2-B: 1 s zapasu |
| UJ17-10: „osuwa się plecami po ścianie” — skąd przychodzi? | start klipu: stoi już plecami do okna w swoim miejscu pod oknem (powrót od fotela pominięty cięciem z UJ17-09); siada przodem do kamery, sweter w obu rękach | §14: wejście postaci = miejsce z poprzedniego ujęcia; S2-L: droga postaci jawna |
| Dźwięki 3B: „miękkie kroki na podłodze” (UJ17-07) | kroków NIE dodajemy (spokojny chód po dywanie); tylko szelest ubrania i stuk odkładanego telefonu | decyzja właściciela ze sc. 2: kroków nie dodawać przy spokojnym chodzie |
| Drzwi pokoju: plan ich nie wymienia; wszystkie widoki M16 mają otwarte drzwi i futrynę na pierwszym planie | drzwi ZAMKNIĘTE i poza kadrem przez całą sekwencję; tła bez futryny (nowy widok z wnętrza pokoju, sek. 5) | S2-A: drzwi zawsze ze stanem jawnym; S2-I: element na pierwszym planie generator „dopowiada” |
| Sweter na zdjęciu tylko na Michale (`MICHAL_22_*`) | osobna referencja samego swetra (sek. 5); obrazów Michała NIE podajemy do żadnego ujęcia | S2-I: postać z referencji pojawia się w kadrze; „EXACTLY ONE person” |

## 1. Geografia miejsca (stała dla wszystkich ujęć)

**Pokój Karoliny (M16).** Z obrazów `M16_POKOJ_KAROLINY_glowny` i `_widok_N/S/W` (wszystkie zrobione od drzwi — różnią się
tylko lekko kątem): **ściana z oknem** na wprost drzwi. Okno szerokie, trzyskrzydłowe, z szerokim drewnianym parapetem
(na parapecie: roślina w doniczce po lewej, mała biała świeczka/słoik i niebieska butelka po prawej); za oknem drzewa i
dachy domów (czerwony dach), niebo z chmurami. **Pod oknem biały kaloryfer** na całej szerokości od regału prawie do
stolika. **Lewa ściana** (od drzwi): wysoki drewniany regał z książkami stoi tuż przy lewej krawędzi okna; przy jego
podstawie, pod lewym końcem okna, ciemna doniczka z rośliną na podłodze. **Prawy róg przy oknie:** zielony fotel w liście
(tapicerowany), siedziskiem do środka pokoju; tuż na lewo od fotela, przed prawym końcem kaloryfera, **okrągły drewniany
stolik** (książki, roślina, biały kubek); za fotelem stojąca lampa. **Prawa ściana:** biurko z lampką i laptopem
(ekran ciemny, bez tekstu), brązowe krzesło obrotowe, dalej łóżko z białą pościelą (przy drzwiach). Na ścianach obrazki
z pejzażami i girlanda małych lampek nad oknem. Podłoga: jasne deski; na środku **jasny, puszysty dywan** (wolna podłoga
między oknem, fotelem, biurkiem a regałem). Plamy słońca z okna na dywanie (popołudnie).

**Drzwi pokoju:** w ścianie naprzeciw okna, klamka po prawej stronie skrzydła (od środka pokoju), otwierają się do środka.
W tej sekwencji **zamknięte cały czas i poza kadrem** — nikt nie wchodzi ani nie wychodzi.

**Miejsce Karoliny (stałe):** siedzi na podłodze pod LEWĄ częścią okna, plecami o kaloryfer/ścianę, między doniczką przy
regale (z jej prawej, patrząc od pokoju — z lewej w kadrze) a okrągłym stolikiem; kolana podciągnięte, twarzą do
pokoju. **Fotel ze swetrem** ok. 2 m od niej, w prawym rogu.

**Wolna droga (UJ17-07):** z miejsca pod oknem jeden krok w przód (od ściany) na dywan → w prawo kadru (jej lewa strona) po dywanie, przed
stolikiem od strony pokoju (NIE między stolikiem a kaloryferem) → staje na skraju dywanu przodem do fotela, ok. 0,5 m przed
nim. Bez przeszkód; telefon zostaje przy ścianie z jej prawej strony (w kadrze z lewej, od strony doniczki), poza drogą.

**Oś akcji sceny 10:** Karolina zawsze po LEWEJ stronie kadru (pod oknem), fotel ze swetrem po PRAWEJ. W zbliżeniach
Karolina w 3/4 patrzy w PRAWO (na fotel poza kadrem); okno nad nią i za nią. Kamera zawsze po stronie pokoju (dywanu),
nigdy za oknem ani od strony okna w stronę drzwi (drzwi nie mogą wejść w kadr).

**Barwa:** ciepłe światło dzienne popołudnia, ale o kilka stopni chłodniejsze i bardziej przygaszone niż w referencji
(NOTA L12 „Ciepło barw opada o kilka stopni”); plamy słońca miękkie; girlanda lampek może świecić słabo. Każdy prompt.
Bez muzyki (SCEN L979).

## 2. Postacie i rekwizyty (opis z obrazów referencyjnych, nie ze scenariusza)

| Postać / rekwizyt | Referencje | Wygląd do promptu |
|---|---|---|
| Karolina (19) — jedyna osoba w sekwencji | `KAROLINA_19_glowny`, `_3_4_prawo` (twarz w prawo kadru — zbliżenia), `_profil_prawo` (UJ17-06), `_sylwetka` (plany pełne), `_tyl` (UJ17-07 przy fotelu) | długie do łopatek ciemnobrązowe włosy, rozpuszczone, z grzywką na bok, brązowe oczy; rozpięta oliwkowozielona koszula-kurtka z kieszeniami na piersi, rękawy podwinięte do przedramion; kremowy T-shirt z dekoltem w serek; jasne beżowe spodnie do kostek; jasnoszare tenisówki. Na referencjach patrzy w kamerę — w prompcie: „does NOT look at the camera” |
| Sweter Michała (rekwizyt spoza referencji postaci — opisywać w KAŻDYM prompcie, w którym jest) | wzór: `MICHAL_22_glowny` (przód), `_tyl` (tył); do promptów tylko referencja samego swetra (sek. 5, krok 4) — obrazów Michała nie podajemy | jasnożółty sweter z grubym splotem warkoczowym, okrągły dekolt; na piersi JEDEN zielony rysunkowy dinozaur w okrągłych czarnych okularach, z pomarańczowymi kolcami na grzbiecie, stoi z założonymi łapkami; ten sam dinozaur na plecach (wg `_tyl`). Nikt go nie zakłada |
| Telefon Karoliny (rekwizyt spoza referencji) | brak — opis w każdym prompcie | zwykły smartfon w ciemnym etui; ekran: UJ17-01–02 świeci (bez liter), UJ17-03 nieostry, UJ17-04 po rozłączeniu gaśnie, dalej CZARNY |
| Michał | nie gra (SCEN L984–L994) | NIE pojawia się w żadnym kadrze; nie podawać jego obrazów |
| Automat (głos) | `media/elevenlabs_nowe/E01/E01-S10-001.mp3` | tylko dźwięk z telefonu, nikt nie rusza ustami |

## 3. Ciągłość rekwizytów i drzwi (stan na początku i końcu każdego ujęcia)

| Rekwizyt | UJ17-01 | -02 | -03 | -04 | -05 | -06 | -07 | -08 | -09 | -10 | -11 | -12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Telefon | leży na PRAWYM kolanie ekranem w górę, prawa dłoń przy nim, ekran świeci | na kolanie, ekran z wiadomością (tekst w montażu) | w PRAWEJ ręce, kciuk prawej | w prawej ręce: do ucha 0,3–1,3 s, opuszcza 4,3–5,0, kciuk rozłącza, ekran gaśnie; koniec: na prawym kolanie | — (poza kadrem) | na prawym kolanie, czarny (poza kadrem lub dół kadru) | 0,5–1,5 s kładzie go prawą ręką na podłodze przy ścianie, z prawej strony biodra; leży tam do końca | leży pod oknem | leży | leży przy prawym biodrze (dół kadru albo poza nim) | — | leży obok niej, ekran czarny |
| Sweter | poza kadrem (na fotelu) | — | — | — | przewieszony przez oparcie i siedzisko fotela, dinozaur na wierzchu, w stronę kamery | poza kadrem | na fotelu do końca klipu | 0,5–2,5 s podnosi go OBIEMA rękami z fotela, trzyma przed sobą | trzyma w obu rękach przed sobą | w obu rękach → 2,5 s przytula do piersi | — | w ramionach, przy piersi |
| Fotel | poza kadrem | — | — | — | ze swetrem | — | ze swetrem | traci sweter | — | — | — | PUSTY |
| Drzwi pokoju | zamknięte, poza kadrem | jw. | jw. | jw. | jw. | jw. | jw. | jw. | jw. | jw. | jw. | jw. |
| Karolina — miejsce | siedzi pod oknem | — | — | siedzi | — | siedzi | wstaje → stoi przed fotelem | stoi przed fotelem | stoi | stoi plecami do okna → siedzi pod oknem | — | siedzi pod oknem |

## 4. Karty ujęć

Oznaczenia: **czas klipu** = sekundy od początku generowanego klipu. W ujęciach 3-sekundowych z planu generujemy 4 s i
podajemy wycinek do montażu. Każdy prompt zawiera: barwę z sek. 1, opis Karoliny z sek. 2 (gdy jest w kadrze), opis swetra
(gdy jest), oś akcji, „EXACTLY ONE person, she appears ONCE, nobody else in the room, nobody close to the camera”
(ujęcia z Karoliną) albo „NO people at all” (ujęcia bez niej), „her mouth stays closed for the whole clip, she does not
speak”, „No cut inside the clip”, „the door of the room is never visible”, zakaz tekstu, liter, cyfr, muzyki i logo.

### UJ17-01 — Karolina siedzi pod oknem, telefon na kolanie (bez mowy) — 4 s
- **Kadr:** plan pełny Karoliny siedzącej (cała sylwetka), kamera NISKO na dywanie, na wysokości jej oczu, ok. 2,5 m od niej,
  na wprost lewej części ściany z oknem (referencja: nowy widok z wnętrza bez futryny, sek. 5 krok 1; pomocniczo
  `M16…glowny`). W kadrze: z lewej skraj regału i doniczka, środek — ona pod oknem, z prawej skraj okrągłego stolika.
  **Fotel NIE w kadrze** (sweter nie może być widoczny przed UJ17-05). Kamera statyczna.
- **Start:** siedzi na podłodze plecami o kaloryfer, kolana podciągnięte, ciało lekko zwrócone w prawo kadru, głowa
  pochylona; telefon leży na prawym kolanie ekranem w górę, ekran świeci (bez liter); prawa dłoń przy telefonie, lewa
  oparta o podłogę.
- **Sekunda po sekundzie:** 0–2,0 patrzy w dół na ekran, brwi lekko ściągnięte, oddech płytki (ramiona ledwo się
  unoszą); ok. 2,0 jedno wolne mrugnięcie; 2,0–4,0 bez zmian, jeden cichy wdech i wydech. Nic więcej się nie dzieje.
- **Dźwięk:** cisza pokoju + bardzo odległy ambient dzielnicy (bez buczenia; kontrola pasma < 200 Hz); bez muzyki.
- **Koniec:** jak start (telefon na kolanie, wzrok na ekranie).
- **NIGDY:** fotel i sweter nie w kadrze; nie mówi; nie płacze (oczy suche); nie patrzy w kamerę; brak napisu
  „T−5” w obrazie (ewentualnie montaż, LK-12).

### UJ17-02 — ekran telefonu: ostatnia wiadomość, potem nic (bez mowy) — 5 s
- **Kadr:** zbliżenie telefonu z góry (z perspektywy Karoliny), leży nieruchomo na jej prawym kolanie; w kadrze tylko
  telefon, skraj kolana w jasnych spodniach i skraj oliwkowego rękawa; bez twarzy. Kamera statyczna.
- **Metoda (zalecana, decyzja D3):** jeden obraz Seedream (telefon na kolanie, ekran czatu z JEDNYM pustym dymkiem
  wiadomości przy lewej krawędzi i pustą przestrzenią pod nim, bez żadnych liter) wyświetlony jako kadr 5 s; tekst
  TE01 „Gorączka trochę spada. / Nie martw się.” i znacznik TE02 „wczoraj, wieczór” (forma: Q-07) wstawiane w montażu
  jako grafika na ekranie. Wariant B: klip Seedance 5 s z tym samym pustym ekranem + nakładka (ruch kolana utrudnia
  nakładkę — telefon musi leżeć nieruchomo).
- **Sekunda po sekundzie (montaż):** 0–3,2 widać dymek z wiadomością i znacznik pod nim (czas czytania 8 słów);
  3,2–5,0 kadr trzyma pustkę czatu pod wiadomością — nic nowego się nie pojawia (Z07).
- **Dźwięk:** jak UJ17-01; wiadomość nie jest czytana na głos.
- **Koniec:** telefon na kolanie, ekran z wiadomością.
- **NIGDY:** żadne litery wygenerowane przez model; brak nazwy kontaktu, godzin, ikon z napisami; nowa wiadomość się nie
  pojawia.

### UJ17-03 — kciuk wychodzi z czatu i naciska jego numer (bez mowy) — 4 s (w montażu 3 s: 0,5–3,5)
- **Kadr:** zbliżenie prawej dłoni z telefonem, z góry pod kątem ok. 45°, kamera statyczna; ostrość na kciuku, ekran
  NIEOSTRY (tylko jasne pasy listy, bez liter). Bez twarzy.
- **Start:** Karolina trzyma telefon w PRAWEJ ręce (uniosła go z kolana — telefon nad kolanem), kciuk prawej nad ekranem.
- **Sekunda po sekundzie:** 0–0,5 kciuk spoczywa; 0,5–1,3 kciuk przesuwa po ekranie w górę/w bok (wyjście z czatu, obraz
  ekranu zmienia się na nieostrą listę jasnych pasów); 1,3–2,3 kciuk przesuwa się do górnej pozycji listy; ok. 2,3–2,5
  kciuk zawisa na ułamek sekundy; 2,6 naciska (jedno stuknięcie); 2,7–4,0 kciuk zostaje na ekranie, palce mocno trzymają
  telefon.
- **Dźwięk:** cichy dotyk ekranu na zmierzone klatki przesunięcia i naciśnięcia (ok. 0,5 i 2,6 s).
- **Koniec:** telefon w prawej ręce, połączenie wybrane.
- **NIGDY:** czytelne litery/cyfry/nazwy na ekranie; druga dłoń obcej osoby; telefon nie zmienia ręki.

### UJ17-04 — „Numer jest chwilowo niedostępny.” (głos automatu; Karolina milczy) — 7 s
- **Kadr:** plan zbliżony Karoliny (głowa i ramiona), kamera na wysokości jej oczu, lekko z lewej, ona w 3/4 zwrócona w
  PRAWO kadru (ref. `KAROLINA_19_3_4_prawo`); tło: kaloryfer i dolna część okna za nią, nieostre. Kamera statyczna.
- **Start:** siedzi pod oknem, telefon w PRAWEJ ręce na wysokości piersi (koniec UJ17-03).
- **Sekunda po sekundzie:** 0–0,3 wdech; 0,3–1,3 unosi telefon PRAWĄ ręką do prawego ucha (przy zwrocie w prawo kadru to
  ucho od strony kamery — widać dłoń i telefon przy uchu, włosy odsunięte); brwi lekko uniesione, wzrok w dół w
  prawo, na punkt na podłodze; 1,3–1,5 nieruchomo, czeka; **1,50–3,93 z telefonu słychać automat** — ona słucha bez ruchu,
  na „niedostępny” (ok. 3,0–3,9) brwi opadają i ściągają się, usta zaciskają, jeden przełyk; 3,93–4,3 sekunda
  bezruchu; 4,3–5,0 opuszcza telefon przed siebie na wysokość piersi, kciuk prawej dłoni kończy połączenie (ekran gaśnie);
  5,0–5,4 kładzie telefon na prawym kolanie, wolny wydech nosem; 5,4–7,0 siedzi, wzrok opada na podłogę, ramiona opadają
  o centymetr.
- **Okno dźwięku:** AUTOMAT E01-S10-001 1,50–3,93 (mowa netto 2,43 s, plik 2,43 s, od 0,00 do 2,43 — bez ciszy w pliku).
  **Okno ust: brak** — Karolina usta zamknięte cały klip (prompt: „she does not speak, her lips stay closed; the voice
  comes from the phone”). Długość nagrania normalna dla 4 słów — bez uwag do odsłuchu.
- **Dźwięk:** głos automatu z filtrem telefonicznym w miksie (pasmo ok. 300–3400 Hz, PROPOZYCJA planu 3E; bez nowego
  generowania); sygnału wywołania nie dodajemy (LK-11); cichy klik rozłączenia na zmierzoną klatkę (ok. 4,8 s).
- **Koniec:** siedzi, telefon na prawym kolanie, ekran czarny, wzrok na podłodze.
- **NIGDY:** Karolina nie porusza ustami; nie płacze; telefon nie przechodzi do lewej ręki; nie patrzy w kamerę.

### UJ17-05 — fotel w rogu, na nim sweter (bez postaci) — 4 s
- **Kadr:** plan półśredni fotela z perspektywy siedzącej Karoliny: kamera NISKO (ok. 70 cm nad podłogą) pod lewą częścią
  okna, patrzy w prawo wzdłuż ściany z oknem na prawy róg; w kadrze: skraj kaloryfera i okrągły stolik na pierwszym planie
  z lewej (nieostre), fotel ze swetrem w środku-prawo, lampa stojąca za nim. Referencja: nowy widok POV (sek. 5, krok 2).
  Kamera statyczna.
- **Start = Koniec:** sweter przewieszony przez oparcie i siedzisko fotela, przód z dinozaurem na wierzchu, zwrócony w
  stronę kamery (jak na `M16…zero_day`, ale w świetle popołudnia).
- **Sekunda po sekundzie:** 0–4,0 nic się nie rusza; tylko światło z okna (lekkie drżenie cienia liści na fotelu, jeśli
  model je doda — dopuszczalne).
- **Dźwięk:** cisza + odległy ambient.
- **NIGDY:** żadnej osoby w kadrze; sweter nie spada, nie zmienia koloru; dokładnie JEDEN dinozaur w okularach; brak
  tekstu na książkach na stoliku.

### UJ17-06 — Karolina patrzy na sweter „przez długi czas” (bez mowy) — 6 s
- **Kadr:** zbliżenie twarzy (INNY plan i kąt niż UJ17-04): kamera niżej i bardziej z boku, Karolina prawie w profilu,
  patrzy w PRAWO poza kadr (ref. `KAROLINA_19_profil_prawo` + `_3_4_prawo`); tło: parapet i szyba okna nad nią, nieostre;
  światło z okna na policzku. Kamera statyczna.
- **Start:** siedzi jak koniec UJ17-04, telefon na kolanie (poza kadrem), wzrok już przenosi się w prawo.
- **Sekunda po sekundzie:** 0–1,0 oczy zatrzymują się na punkcie poza kadrem z prawej (fotel); 1,0–6,0 wzrok nie schodzi:
  brwi minimalnie ściągnięte, usta lekko zaciśnięte; ok. 3,0 wolny przełyk; ok. 4,0 jedno wolne mrugnięcie; oddech wolny,
  bez westchnienia; głowa lekko przechylona w prawo.
- **Dźwięk:** cisza, oddech ledwo słyszalny (PROPOZYCJA planu; tylko jeśli nie brzmi sztucznie).
- **Koniec:** patrzy w prawo, nieruchoma.
- **NIGDY:** łzy; ruch ust; spojrzenie w kamerę; zmiana kierunku spojrzenia w lewo.

### UJ17-07 — wstaje, odkłada telefon, podchodzi do fotela (bez mowy) — 6 s (zamiast 4) — TRYB KLATEK
- **Kadr:** plan pełny szeroki, kamera STATYCZNA na wysokości oczu stojącej osoby, od strony biurka/dywanu (nie od drzwi),
  na ścianę z oknem: z lewej regał, środek okno z kaloryferem i Karolina pod nim, z prawej stolik i fotel ze swetrem
  (referencja: nowy widok z wnętrza bez futryny, sek. 5 krok 1). Drzwi i łóżko poza kadrem.
- **Metoda:** pierwsza klatka (Seedream): Karolina siedzi pod lewą częścią okna, telefon na prawym kolanie, patrzy w
  prawo na fotel; sweter na fotelu. Ostatnia klatka (Seedream): Karolina stoi na skraju dywanu ok. 0,5 m przed fotelem,
  przodem do fotela (bokiem/plecami w 3/4 do kamery), ręce opuszczone; telefon leży na podłodze pod oknem przy prawym
  biodrze miejsca, gdzie siedziała; sweter nadal na fotelu. Obie klatki do akceptacji przed wideo.
- **Sekunda po sekundzie:** 0–0,5 siedzi, wdech; 0,5–1,5 PRAWĄ ręką bierze telefon z kolana i kładzie go na podłodze
  przy ścianie, z prawej strony, ekranem w dół lub w górę (czarny); 1,5–3,0 opiera LEWĄ dłoń o podłogę i powoli wstaje
  (najpierw na kolano, potem na nogi), bez pośpiechu; 3,0–3,6 robi jeden krok w przód, od ściany, na dywan; 3,6–5,2 skręca
  w prawo kadru (w swoją lewą) i idzie dwa–trzy spokojne kroki po dywanie, PRZED stolikiem (od strony pokoju), nie dotyka go; 5,2–6,0 staje
  ok. 0,5 m przed fotelem, przodem do niego, wstrzymuje oddech, ręce opuszczone.
- **Dźwięk:** stuk telefonu o podłogę (ok. 1,3 s, z klatek), szelest ubrania przy wstawaniu (1,5–3,0); kroków NIE
  dodajemy (dywan, spokojny chód); bez muzyki.
- **Koniec:** = ostatnia klatka.
- **NIGDY:** nie przechodzi przez stolik ani między stolikiem a kaloryferem; nie depcze telefonu; nie dotyka swetra w tym
  klipie; nikt inny w pokoju; drzwi niewidoczne; nie biegnie.
- **Kontrola:** cały klip co 0,25 s w pełnej rozdzielczości + wycinek na stopy (stopy na podłodze/dywanie, sylwetka nie
  nachodzi na stolik i fotel) — rejestr S2-L v2.

### UJ17-08 — bierze sweter w dwie ręce, nie zakłada (bez mowy) — 4 s (w montażu 3 s: 0,3–3,3)
- **Kadr:** zbliżenie dłoni i swetra na fotelu, kamera z boku na wysokości siedziska (od strony stolika), statyczna; w
  kadrze: siedzisko/oparcie fotela ze swetrem, od góry wchodzą dłonie i przedramiona w oliwkowych podwiniętych rękawach.
  Bez twarzy (najwyżej skraj tułowia w kremowym T-shircie).
- **Start:** sweter na fotelu jak w UJ17-05/07; dłonie jeszcze poza kadrem u góry.
- **Sekunda po sekundzie:** 0–0,5 nic; 0,5–1,3 OBIE dłonie wchodzą z góry i dotykają swetra, palce zamykają się na
  splocie (lewa przy lewym ramieniu swetra, prawa przy prawym); 1,3–2,5 ostrożnie unoszą sweter z fotela, jakby mógł się
  rozpaść — sweter rozwija się przodem do kamery, dinozaur widoczny; 2,5–4,0 trzymają go przed sobą nieruchomo na
  wysokości piersi; NIE zakłada.
- **Dźwięk:** szelest tkaniny 1,3–2,5 (z klatek).
- **Koniec:** sweter w obu dłoniach przed nią, fotel pusty w tle.
- **NIGDY:** nie wkłada swetra przez głowę ani na ramiona; trzecia dłoń; drugi sweter; dwa dinozaury na przodzie.

### UJ17-09 — nadruk: jeden dinozaur w okularach (bez mowy) — 4 s (w montażu 3 s: 0,5–3,5)
- **Kadr:** zbliżenie przodu swetra trzymanego w dłoniach, kamera na wprost nadruku (od strony fotela, czyli od przodu
  swetra), statyczna. Dinozaur w środku kadru; palce na brzegach kadru; tło: nieostry pokój (dywan, ściana). Bez twarzy.
- **Start = koniec UJ17-08:** sweter rozwinięty w obu dłoniach.
- **Sekunda po sekundzie:** 0–2,0 kadr trzyma nadruk; ok. 2,0–2,5 palce lekko zaciskają się na tkaninie (splot się marszczy);
  2,5–4,0 bez ruchu.
- **Dźwięk:** cisza.
- **Koniec:** sweter w dłoniach.
- **NIGDY:** zmiana kształtu/koloru dinozaura (zielony, okrągłe czarne okulary, pomarańczowe kolce, łapki złożone); żadnych
  liter na swetrze; twarz w kadrze.

### UJ17-10 — siada z powrotem pod oknem, sweter w ramionach (bez mowy) — 4 s (w montażu 3 s: 0,5–3,5)
- **Kadr:** plan zbliżony-średni (od pasa w górę), kamera na dywanie na wysokości jej oczu po usadzeniu, lekko z lewej;
  Karolina w 3/4 w prawo; tło: kaloryfer, parapet, dolna część okna. Kamera statyczna (jedyny ruch: ona w dół — kamera NIE
  podąża).
- **Start:** stoi plecami do kaloryfera w swoim miejscu pod lewą częścią okna (powrót od fotela pominięty cięciem), sweter
  w obu rękach przed sobą (jak UJ17-09); w kadrze od piersi w górę.
- **Sekunda po sekundzie:** 0–0,5 stoi; 0,5–2,5 ugina kolana i powoli osuwa się plecami po kaloryferze/ścianie na
  podłogę (sylwetka schodzi w kadrze w dół, kończy w planie od pasa); 2,5–3,2 obejmuje sweter obiema rękami i przyciska do
  piersi, broda lekko opiera się o jego brzeg; 3,2–4,0 wzrok unosi się w górę i w prawo, ku oknu; wdech.
- **Dźwięk:** szelest ubrania i swetra 0,5–2,5.
- **Koniec:** siedzi pod oknem, sweter przy piersi, wzrok w górę ku oknu; telefon przy prawym biodrze (dół kadru lub poza
  nim).
- **NIGDY:** nie zakłada swetra; nie siada na kaloryferze ani parapecie; nie siada w innym miejscu niż w UJ17-01.

### UJ17-11 — okno i niebo (bez postaci) — 4 s (w montażu 3 s: 0,5–3,5)
- **Kadr:** z podłogi pod oknem, kamera skierowana w górę na okno: szyba, skraj parapetu z rośliną i ramy; za szybą
  głównie niebo z chmurami i czubki drzew (dachy najwyżej na dole kadru). Referencja: sek. 5 krok 3 (na bazie
  `M16…glowny`). Kamera statyczna.
- **Sekunda po sekundzie:** 0–4,0 chmury przesuwają się bardzo wolno; liście drzew lekko się ruszają; nic więcej.
- **Dźwięk:** odległy ruch uliczny i jeden ptak ledwo słyszalne (DZW L64; RZ-08 — poziom bardzo niski, „Cisza” zostaje).
- **NIGDY:** ludzie za oknem; ptak w kadrze nie musi być; brak tekstu; brak odbicia postaci w szybie.

### UJ17-12 — Karolina ze swetrem pod oknem, fotel pusty (bez mowy) — 4 s
- **Kadr:** plan pełny szeroki z TEGO SAMEGO miejsca co UJ17-07 (statyczna, od strony biurka/dywanu); z lewej ona pod
  oknem, z prawej PUSTY fotel. Pierwsza klatka może być obrazem Seedream (D4, opcjonalnie).
- **Start:** siedzi pod lewą częścią okna, sweter w ramionach przy piersi, patrzy w okno; telefon na podłodze przy prawym
  biodrze, ekran czarny; fotel pusty.
- **Sekunda po sekundzie:** 0–1,5 bez ruchu; 1,5–2,5 głębszy wdech (ramiona się unoszą); 2,5–4,0 długi wydech, bez ruchu.
- **Dźwięk:** cisza i odległy ambient do końca; przejście wyjściowe CUT TO do Sceny 11 (Q-03 planu).
- **Koniec:** jak start — ostatnia klatka sekwencji.
- **NIGDY:** sweter z powrotem na fotelu; telefon znika lub świeci; druga osoba; drzwi w kadrze.

## 5. Przygotowanie przed generowaniem (tanie kroki, do zgody właściciela)

1. **Widok pokoju z wnętrza, bez futryny i drzwi** (Seedream na bazie `M16…glowny`, ok. 0,04 USD): kamera przy biurku/na
   dywanie, na ścianę z oknem; ten sam regał, kaloryfer, stolik, fotel; ZE swetrem na fotelu (wg `zero_day`, ale światło
   popołudnia). Drugi obraz (ok. 0,04 USD): ten sam kadr z PUSTYM fotelem (UJ17-12). Uwaga: `widok_E` jest niezgodny z
   `glowny` (fotel przy innej ścianie, regał po prawej) — nie używać; wszystkie widoki N/E/S/W mają futrynę drzwi na
   pierwszym planie.
2. **Widok POV spod okna na fotel ze swetrem** (UJ17-05, -08; Seedream z obrazu z kroku 1, ok. 0,04 USD).
3. **Okno od dołu** (UJ17-11; Seedream z `glowny`, ok. 0,04 USD) — sprawdzić, że za szybą nie ma ludzi ani napisów.
4. **Sweter sam** (referencja rekwizytu, Seedream z `MICHAL_22_glowny`/`_tyl`: sam sweter rozłożony płasko, przód; bez
   osoby; ok. 0,04 USD) — żeby w promptach sceny 10 nie podawać obrazów Michała.
5. **UJ17-02 — kadr telefonu** (Seedream, ok. 0,04 USD): telefon na kolanie, ekran z pustym dymkiem, zero liter; tekst
   TE01/TE02 jako grafika w montażu (koszt 0).
6. **Klatki do trybu klatek UJ17-07** (2 obrazy, ok. 0,04 USD każdy); opcjonalnie pierwsza klatka UJ17-12 (1 obraz).
   Każdy do akceptacji.
7. **Odsłuch:** E01-S10-001 (2,43 s, 4 słowa) — długość normalna, bez podejrzeń; do decyzji tylko filtr „z telefonu” w
   miksie (D5).

Decyzje właściciela (krótko):
- **D1 fotel czy krzesło** (Q-15): zalecam fotel z referencji (zgodny ze Sceną 14). Jeśli krzesło — poprawka referencji
  (+0,04 USD) przed krokiem 1.
- **D2 kostium:** referencja ma kurtkę i tenisówki — w domu zostają (zgodnie z obrazem) czy bez kurtki/boso (poprawka
  referencji postaci)?
- **D3 UJ17-02:** kadr nieruchomy + nakładka tekstu (zalecane, 0,04 USD) czy klip 5 s (+0,34 USD) + nakładka.
- **D4 tryb klatek UJ17-12** opcjonalnie (+0,04 USD).
- **D5 słuchanie automatu:** telefon przy uchu (Q-08 A, jak w kartach) + filtr telefoniczny w miksie.
- Metraż 48 s wobec deklarowanych 150 s (Q-01 planu) — karty niczego nie dokładają; PK17-1…4 tylko po decyzji.

## 6. Długości i koszt (Seedance 2.5 Flash 480p, ok. 0,0675 USD/s)

| Ujęcie | W montażu (s) | Generować (s) | Koszt (USD) |
|---|---|---|---|
| UJ17-01 | 4 | 4 | 0,27 |
| UJ17-02 | 5 | 0 (kadr Seedream, sek. 5 krok 5) | 0,00 |
| UJ17-03 | 3 | 4 | 0,27 |
| UJ17-04 | 6 | 7 | 0,47 |
| UJ17-05 | 4 | 4 | 0,27 |
| UJ17-06 | 6 | 6 | 0,41 |
| UJ17-07 | 6 | 6 | 0,41 |
| UJ17-08 | 3 | 4 | 0,27 |
| UJ17-09 | 3 | 4 | 0,27 |
| UJ17-10 | 3 | 4 | 0,27 |
| UJ17-11 | 3 | 4 | 0,27 |
| UJ17-12 | 4 | 4 | 0,27 |
| **Razem wideo** | **50 s** (plan 48 s; +2 s za UJ17-07) | **51 s** | **ok. 3,44 USD** (51 × 0,0675) |
| Obrazy przygotowawcze (sek. 5) | | 8 obrazów (+1 opcjonalny) | ok. 0,32 USD (0,36 z opcją) |
| Wariant D3 B (UJ17-02 jako klip 5 s) | | +5 s | +0,34 USD |

Generowanie: po jednym ujęciu, każde pokazane osobno (§11), tylko na wyraźne polecenie z kwotą.

## 7. Kontrola każdego wygenerowanego ujęcia (zanim pokażę właścicielowi)

1. Cały klip od 0 s w pełnej rozdzielczości, co 0,25 s; przy wstawaniu, chodzeniu i siadaniu (UJ17-07, -10) dodatkowo
   10 kl./s na wycinku stóp i bioder.
2. Stopy/pośladki na podłodze; sylwetka nie nachodzi na stolik, fotel, kaloryfer, regał.
3. Liczba osób = 1 (albo 0 w UJ17-02, -05, -11); nikt nie jest zdublowany; Michała nie ma; Karolina zawsze z lewej, fotel z prawej.
4. Drzwi pokoju niewidoczne w żadnej klatce.
5. Usta Karoliny zamknięte w całym klipie (wycinek ust co 0,1 s); głos automatu ustawiony na okno 1,50–3,93 w UJ17-04 i
   reakcja brwi na „niedostępny” — plik audio przesuwany do reakcji (bez ponownego generowania).
6. Rekwizyty zgodne z tabelą w sek. 3 (telefon w prawej ręce i na podłodze od UJ17-07, sweter na fotelu do UJ17-08, potem w
   rękach; jeden dinozaur w okularach); zero liter na ekranie telefonu, książkach i laptopie.
7. Po miksie: strumień audio i poziom > -60 dB; tło bez buczenia (pasmo < 200 Hz ≥ 15 dB ciszej); w tle są przerwy ciszy
   (`silencedetect`); bez muzyki.
