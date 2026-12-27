# E01 — Blok P4 (Oslo, dwa lata po wyjeździe z Warszawy): karty ujęć z rozpisaniem sekunda po sekundzie

Polecenie właściciela (2026-12-06): „tak dokładnie musisz opisywać wszystkie sceny na podstawie obecnych błędów […] sekundę po
sekundzie, co się ma dziać, co ktoś ma robić, jak ma otwierać, jak ma przechodzić, skąd ma wchodzić”.

Podstawa: plan `docs/produkcja/ujecia/UJ15_blok_p4.md` (sek. 2, 3A–3C, 3D, 3E, 3.4, 5, 6; zdarzenia, kolejność, źródła), okna
ust z realnego audio `docs/produkcja/wideo/E01_ujecia_dopasowane_do_audio.md` (TYLKO sekcja `## UJ15_blok_p4`), mowa netto
`docs/produkcja/audio/E01_czasy_realne.json` (E01-P4-001), rejestr błędów `INSTRUKCJA_unikanie_bledow_generowania_wideo.md`
(§0, §3, §9, §11, §12, §14 i dodatki po scenie 02), wzór `KARTY_UJEC_P1.md`. Obrazy referencyjne obejrzane na planszach
`/tmp/claude-0/plansze/UJ15_blok_p4_*.jpg` (M18 gabinet w Oslo — 5 widoków, M19 laboratorium nocne — 5 widoków,
VERA_P4_52 — 7 widoków; powiększenia M18 `glowny`, `widok_E`, `widok_S`, `widok_W`, M19 `glowny`, `widok_S`, `widok_W`).
Ten plik niczego nie generuje i nic nie kosztuje.

Sekwencja ma 18 ujęć i JEDNĄ kwestię (K01 „To było moje.”, UJ15-12; ECHO-359, było: „Moje.”). Jedyna postać w kadrze: Vera (ok. 52 lata). Nikt inny.

## A0. Przegląd po produkcji scen 0–6 i wstawki T−10 (ZERO-E01-UJECIA-014, 2026-12-07)

**Sekwencja w filmie:** **scena 13** (dawny blok P4, UJ15) (`docs/produkcja/NUMERACJA_SCEN_E01.md`).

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
- **Napis czasu:** na ekranie po angielsku „OSLO. 12 YEARS AGO” — lewy dolny róg, 0,5–4,5 s sceny, wejście i zanik 0,4 s, `#F2F2F2` z cieniem, dodawany w montażu `narzedzia/napis_czasu.sh` (bez kosztu); poprzednie brzmienia napisu w tej karcie nieaktualne [ECHO-151, ECHO-152; B-152].
- **Epoka w poleceniach:** scena dzieje się ok. 12 lat przed teraźniejszością (Vera ok. 52 lat); w poleceniach tylko „about 12 years ago”; każde inne określenie epoki niż ok. 12 lat (np. „about 40 years ago”, „about 15 years ago”) = błąd [poprawka po `OCENA_UJECIA-014_przeglad_planow.md` N1] [ECHO-150 pkt 2; B-180].
- **Muzyka przeszłości:** motyw TM-02 na fortepian, poziomy jak w zaakceptowanej scenie 5 (wzorzec) [ECHO-166 Q07 A, Q08 A, ECHO-184].

### A0.2 Zmiany i ryzyka właściwe tej karcie

- **Napis** — zamiast „OSLO. DWA LATA PO WYJEŹDZIE Z WARSZAWY.” (sek. 4, UJ15-01) obowiązuje „OSLO. 12 YEARS AGO”, 0,5–4,5 s, lewy dolny róg [ECHO-152].
- **Okna mowy:** 1 kwestia (E01-P4-001) z rozbieżnością > 40 ms (próg) — poprawić wg `AUDYT_czasow_dialogow_E01.md` sek. 4 „Scena 13” [ECHO-180].
- **„Moje.” — język** — ZAMKNIĘTE: po polsku, bez napisu (ECHO-319; scenariusz zmieniony, nagranie zgodne; było: otwarte — scenariusz „po norwesku z polskim napisem” [`ZBIORCZE_decyzje_kart_ujec_E01.md` sek. 2 pkt 2]; norweski zostaje tylko w sc. 1, ECHO-109).
- **Muzyka:** wersja robocza `media/muzyka/E01/E01_M_scena13_TM02w4_przeszlosc_v1.mp3` — sprawdzić przy produkcji [ECHO-169, ECHO-179].

## 0. Co zmieniam względem planu UJ15 (i dlaczego — z rejestru błędów)

| Plan UJ15 | Zmiana | Błąd z rejestru, który to wymusza |
|---|---|---|
| Strony kadru (PROPOZYCJA planu): „biurko z laptopem po LEWEJ, okno po PRAWEJ, Vera wstaje i idzie w PRAWO” | Na wszystkich widokach M18 biurko stoi POD oknem (okno za biurkiem). Oś zachowana przez dobór kamery: ujęcia przy biurku z boku, z kamerą przy ścianie okiennej patrzącą na zachód (okno przy PRAWEJ krawędzi, Vera w profilu patrzy w PRAWO); przejście do okna w widoku `glowny` (od drzwi) — Vera idzie z LEWEJ w PRAWO (sek. 1) | „Strony bohaterów zmieniają się między ujęciami” (dodatki sc. 02); §12 p. 3: referencja = widok z właściwej strony |
| UJ15-02, -04, -06 (tytuł, nagłówki, przypis „czytelny”), UJ15-15 (ekran z sekwencją), UJ15-18 (napis „Adam.” na tablicy): tekst jako treść kadru | Generator NIE pisze żadnego tekstu. Te 5 ujęć: statyczny kadr pustego ekranu / pustej tablicy (Seedream, sek. 5) + treść wstawiona w montażu (kanon PL dosłownie); ruch tylko w montażu (przewijanie, powolne przybliżenie) | AN3 R-45; brief pkt 7 „brak napisów/tekstu w obrazie”; generator psuje napisy |
| UJ15-10 „wstaje zza biurka, przechodzi z LEWEJ w PRAWO i staje przy oknie” 5 s | 6 s, kamera STATYCZNA, TRYB KLATEK; krzesło biurowe najpierw odjeżdża (Vera odpycha się od blatu), potem wstaje, potem idzie 3–4 krokami po wolnej podłodze między przodem biurka a fotelem; w montażu 5 s | S2-L v1/v2: chodzenie przy meblach; S2-C: dużo akcji w krótkim klipie; dodatki sc. 02: siadanie/wstawanie z krzesłem opisane ręką |
| UJ15-13 „stoi nieruchomo przy oknie w profilu” | od tyłu / 3/4 z tyłu w widoku `glowny` (sylwetka na tle okna); profil jest już w UJ15-12 | §11: nie powtarzać kąta; geometria referencji (okno na ścianie na wprost) |
| UJ15-08 i UJ15-09 oba „plan średni gabinetu, kamera statyczna” | UJ15-08 z boku (widok A), UJ15-09 od strony okna, na wprost twarzy (widok B) | §11: różnicować kąty; ten sam plan i kąt najwyżej dwa razy z rzędu |
| UJ15-01 „kamera statyczna lub z powolnym zbliżeniem”; UJ15-14 „powolny najazd” | UJ15-01 statyczna; UJ15-14 najazd zostaje (nikt nie chodzi), ale najwyżej ok. 10 % i bez zmiany wielkości planu (średni do końca) | S2-H: zmiana planu w jednym klipie = przenikanie / skok |
| Drzwi gabinetu: SCEN o nich milczy; na referencji `glowny` drzwi są OTWARTE (skrzydło na lewym pierwszym planie) | drzwi ZAMKNIĘTE przez całą sekwencję; nikt ich nie dotyka; poprawa referencji `glowny` przed wideo (sek. 5) | §10: element z referencji pojawia się w wideo; S2-A: drzwi bez jawnego stanu |
| Laboratorium: „Vera przy stanowisku”, 3E „siedzi”; na M19 przy stanowisku NIE MA krzesła ani taboretu | taboret laboratoryjny dodany na pierwszej klatce UJ15-14 (Seedream); Vera siedzi na nim od pierwszej klatki (nie siada w kadrze) | S2-L: siadanie bez mebla; dodatki sc. 02: „rekwizyt z akcji nie ma go na widoku miejsca” |
| Tablica „po PRAWEJ od stanowiska” (PROPOZYCJA planu) | wg M19: tablica na tylnej ścianie pod oknem, na LEWO od stanowiska (patrząc z `glowny`); w UJ15-14…17 poza kadrem (ZAŁOŻENIE planu PC-05 zachowane) | dodatki sc. 02: wybrać widok, na którym rekwizyt jest |
| Deszcz: w planie od UJ15-10 (UJ15-01…09: BRAK DANYCH, LK-06, Q-05) | na KAŻDYM widoku M18 za oknem pada deszcz → deszcz widoczny przez szybę od UJ15-01 (wariant Q-05 B); dźwięk deszczu bardzo cichy w 01–09, wyraźny przy oknie 10–13. Do potwierdzenia | §10: czego nie ma na referencji, tego słowo nie usunie (usunięcie = nowe referencje) |
| UJ15-12 okno mowy 1,5–2,5 s (tempo 1,0 słowa/s — ZAŁOŻENIE planu) | okno 1,00–2,20 (ECHO-359: „To było moje.”, mowa ok. 1,2 s — SZACUNEK do pomiaru po nowym nagraniu; było 1,00–1,68, mowa netto 0,68 s „Moje.”); klip 5 s; „one short whispered phrase, mouth moves only about 1.2 s” | S2-D: okno z mowy netto, nie z założonego tempa |
| UJ15-04, -05, -08, -11, -17: 3 s | generować 4 s (minimum generatora), przyciąć w montażu do 3 s | §9: czasy klipu całkowite, min. 4 s |
| UJ15-14 dźwięk „cichy szum wentylacji (PROPOZYCJA wg DZW L10)” | bez szumu wentylacji: cisza nocnego laboratorium + jedynie klawiatura (DZW L32) | dodatki sc. 02: tło z buczeniem w paśmie < 200 Hz |
| Ubiór „szara bluzka akademicka”, „krótkie włosy” (RZ-05) | opis z obrazów `VERA_P4_52_*` (sek. 2); na widoku `widok_S` gabinetu na biurku stoi MONITOR stacjonarny zamiast laptopa → `widok_S` tylko jako nieostre tło ściany z drzwiami; w każdym prompcie „only a laptop on the desk, no desktop monitor” | dodatki sc. 02: opis stroju z referencji; rekwizyty znikają/podmieniają się |

## 1. Geografia miejsc (stała dla wszystkich ujęć)

**Gabinet na uniwersytecie w Oslo (M18), dzień.** Patrząc z `glowny` (kamera przy drzwiach, na wprost ściany okiennej): w
ścianie na wprost DUŻE okno (cztery szyby, szare zasłony po bokach), za szybą deszcz, dachy miasta, wzgórza i ceglana wieża.
Pod oknem, w poprzek pokoju, drewniane biurko: na nim OTWARTY ciemnoszary laptop (ekranem do pokoju, tzn. do siedzącej),
termos, kubki z ołówkami, kilka książek, z lewej lampa z abażurem; pod lewym końcem szafka na kółkach, pod prawym szuflady.
Przed biurkiem (od strony pokoju) szare obrotowe krzesło biurowe na kółkach, z podłokietnikami, na szarym dywanie. Prawy koniec
biurka kończy się przed prawą częścią okna: tam przy ścianie żeliwny KALORYFER pod oknem i **wolna podłoga ok. 1 m** (tu Vera
staje przy oknie w UJ15-10…13). Dalej w prawo: niski regał z czajniczkiem i rośliną, wysoki regał z książkami; przed nimi
szary fotel z drewnianymi poręczami i okrągły stolik z filiżanką (prawy pierwszy plan `glowny`). Lewa (zachodnia) ściana:
wysokie regały z książkami. Drzwi: w lewym (południowo-zachodnim) rogu, od strony korytarza; wg `widok_S` drewniane, klamka
po PRAWEJ krawędzi skrzydła, zawiasy po lewej, obok wieszak stojący z płaszczem i tablica korkowa. Drzwi ZAMKNIĘTE przez całą
sekwencję (sek. 0). **Wolna droga do okna:** od krzesła przed środkiem biurka w prawo po dywanie, wzdłuż przodu biurka, między
biurkiem a fotelem (fotel ok. 1,2 m od biurka — do sprawdzenia na poprawionej referencji, sek. 5), do kaloryfera.

Ustawienia kamery w gabinecie (stałe oznaczenia w kartach):
- **A — z boku biurka:** kamera przy ścianie okiennej po wschodniej stronie, patrzy na zachód wzdłuż biurka. Okno przy PRAWEJ
  krawędzi kadru (widziane z boku: zasłona, krople na szybie), Vera przy biurku w profilu, patrzy w PRAWO na laptopa; w tle
  (lewa część kadru) regały zachodniej ściany i zamknięte drzwi w rogu, nieostre. Brak takiego widoku w referencjach →
  Seedream (sek. 5, pkt 2).
- **B — od strony okna, na wprost twarzy:** kamera przy oknie, na prawo od laptopa (patrząc od Very — po jej lewej stronie),
  patrzy na nią; Vera w LEWEJ połowie kadru, w 3/4, patrzy w PRAWO na ekran tuż za prawą krawędzią kadru; tło: ściana z
  drzwiami jak na `widok_S` (zamknięte drzwi, wieszak z płaszczem, tablica korkowa), nieostre.
- **C — ogólny od drzwi:** `glowny` po poprawie (drzwi zamknięte, bez skrzydła na pierwszym planie). Vera przy biurku plecami
  do kamery, okno w głębi; przejście do okna z LEWEJ w PRAWO.
- **D — wzdłuż ściany okiennej, przy oknie:** ten sam kierunek co A (na zachód), kamera bliżej, na wysokości twarzy stojącej;
  okno przy PRAWEJ krawędzi, Vera w profilu/3/4 patrzy w PRAWO przez szybę; w tle nieostre biurko i regały.

**Laboratorium nocne w Oslo (M19), noc.** Patrząc z `glowny`: na tylnej ścianie poziome okno z nocnym miastem (światła w
oknach budynków), pod nim duża BIAŁA TABLICA (pusta), obok niej plakat z nieczytelnym tekstem. Z lewej wyspa laboratoryjna z
mikroskopami, statywami i probówkami, za nią regał ze szkłem. Środek-prawo: stanowisko w kształcie L — mikroskop, lampa robocza
z ciepłym światłem (jedyne ciepłe światło), statyw z probówkami, urządzenia, MONITOR z klawiaturą i myszą, butelka z niebieską
zakrętką; nad stanowiskiem półki z butelkami. Prawa krawędź: filar z piktogramem kolb (bez tekstu) i ciemne przejście.
Pierwszy plan: zlew i butelki, nieostre. **Tablica stoi na LEWO od stanowiska** (ok. 2 m). Przy stanowisku brak krzesła —
taboret do dodania (sek. 5). Vera nie chodzi w laboratorium; siedzi przez UJ15-14…17.

**Oś akcji P4:** Vera zawsze po LEWEJ stronie kadru (lub w lewej połowie) i patrzy w PRAWO — na laptopa (gabinet), na okno
(UJ15-12), na monitor (laboratorium). Przejście do okna: z LEWEJ w PRAWO. W ujęciach od tyłu (C) Vera jest plecami do kamery.

**Barwa:** gabinet — dzień, chłodne, nordyckie, stalowo-szare światło z okna (BEAT L14), lekko wyblakłe jak inne bloki
przeszłości; laboratorium — noc, ciemność, granatowe cienie, jedna ciepła lampa robocza i zimna, niebieskawa poświata ekranu
(BEAT L14). Każdy prompt zawiera barwę swojego miejsca.

## 2. Postacie (opis stroju z obrazów referencyjnych, nie ze scenariusza)

| Postać | Referencje | Wygląd do promptu |
|---|---|---|
| Vera (ok. 52) | `VERA_P4_52_glowny`; `_3_4_prawo` (patrzy w prawo: ujęcia B, D, lab); `_profil_prawo` (ujęcia A, UJ15-14); `_tyl` (ujęcia C: UJ15-10, -13); `_sylwetka` (cała postać: UJ15-10) | jasne blond włosy krótkie, do linii szczęki, z bocznym przedziałkiem i pasmami siwizny przy skroniach; szaroniebieskie oczy, drobne zmarszczki; szara koszula z kołnierzykiem zapinana na guziki, włożona w spodnie, rękawy podwinięte do połowy przedramienia (jak na `_sylwetka`, `_profil_*`, `_tyl`); czarne spodnie z prostą nogawką, czarny pasek; czarne płaskie skórzane buty; BEZ biżuterii, zegarka, okularów; nie ma fartucha laboratoryjnego (ubiór w laboratorium: BRAK DANYCH w planie, LK-05 — przyjmuję ten sam strój, do potwierdzenia) |
| Rekwizyty spoza referencji postaci (opisywać w każdym prompcie, w którym są) | — | ciemnoszary laptop (gabinet, z referencji M18); taboret laboratoryjny (do dodania, sek. 5) |

Uwaga do wyglądu: na `VERA_P4_52_glowny` i `_3_4_*` rękawy sięgają nadgarstków (kadr do pasa), na widokach całej sylwetki są
podwinięte. Przyjmuję PODWINIĘTE w całej sekwencji (widać to w UJ15-16, dłonie na klawiaturze) — decyzja do potwierdzenia.
Głos: tylko UJ15-12, Audio 1 = `media/elevenlabs_nowe/E01/E01-P4-001.mp3` („Vera (voice of Audio 1)”).

## 3. Ciągłość rekwizytów i drzwi (stan na początku i końcu każdego ujęcia)

| Rekwizyt | UJ15-01 | UJ15-02–07 | UJ15-08 | UJ15-09 | UJ15-10 | UJ15-11–13 | UJ15-14 | UJ15-15–17 | UJ15-18 |
|---|---|---|---|---|---|---|---|---|---|
| Laptop (gabinet) | otwarty, ekran świeci | otwarty (02/04/06 = jego ekran) | 1,0–2,0 s Vera zamyka go PRAWĄ dłonią; zamknięty od 2,0 s | zamknięty | zamknięty, na biurku | zamknięty (poza kadrem lub nieostry w tle UJ15-12) | — | — | — |
| Prawa dłoń Very | na touchpadzie; 2,0–2,5 s jeden klik | na touchpadzie (poza kadrem w 03/05/07) | 0–1,0 s przesuwa na górną krawędź pokrywy; od 2,0 s płasko na zamkniętej pokrywie | 0–1,5 s zsuwa z pokrywy na blat | 1,0–2,0 s obie dłonie odpychają się od krawędzi blatu; potem opuszczone | opuszczone wzdłuż ciała | na krawędzi blatu przed klawiaturą | na klawiaturze (16), poza kadrem (17) | — |
| Lewa dłoń Very | płasko na blacie obok laptopa | na blacie | na blacie | na blacie | jak prawa | opuszczona | na krawędzi blatu | na klawiaturze (16) | — |
| Krzesło biurowe | wsunięte, Vera siedzi | Vera siedzi | Vera siedzi | Vera siedzi | 1,0–2,0 s odjeżdża ok. 0,5 m do tyłu; 2,8–3,3 s Vera odsuwa oparcie w lewo; zostaje puste, odsunięte, lekko obrócone | puste, odsunięte (widoczne w UJ15-13) | — | — | — |
| Drzwi gabinetu | zamknięte (tło A) | zamknięte (tło B) | zamknięte | zamknięte (tło B) | zamknięte, poza kadrem C | zamknięte | — | — | — |
| Deszcz za oknem gabinetu | widoczny, cichy | widoczny w tle (tylko przy A) | widoczny | — (okno za kamerą) | widoczny, coraz głośniejszy od 3,3 s | widoczny, krople po szybie | — (cięcie urywa deszcz) | — | — |
| Taboret (lab) | — | — | — | — | — | — | Vera siedzi na nim od pierwszej klatki | Vera siedzi | — |
| Lampa robocza i monitor (lab) | — | — | — | — | — | — | włączone | włączone | lampa włączona (światło z boku) |
| Tablica (lab) | — | — | — | — | — | — | poza kadrem | poza kadrem | w kadrze, napis „Adam.” (montaż) |

## 4. Karty ujęć

Oznaczenia: **czas klipu** = sekundy od początku generowanego klipu. Jedyne okno ust w sekwencji: UJ15-12. W pozostałych
ujęciach usta Very zamknięte przez cały klip. Każdy prompt zawiera: barwę z sek. 1, opis postaci z sek. 2, oś akcji, „EXACTLY ONE
person, she appears ONCE, nobody else in the room, no reflection of her in the glass or screen”, „No cut inside the clip”,
zakaz tekstu (napisów, liter, cyfr na ekranach, tablicach, okładkach), muzyki i logo; w gabinecie „only a laptop on the desk,
no desktop monitor, the door in the background is CLOSED”.

### UJ15-01 — Vera otwiera link (bez mowy) — 4 s
- **Kadr:** plan średni (od pasa), ustawienie A (sek. 1): Vera siedzi przy biurku, profil w PRAWO (`VERA_P4_52_profil_prawo`),
  w lewej połowie kadru; laptop przed nią po prawej; okno przy prawej krawędzi z kroplami deszczu; w tle regały i zamknięte
  drzwi, nieostre. Kamera statyczna. Referencja miejsca: poprawiony widok A (sek. 5, pkt 2).
- **Start:** siedzi na krześle wsuniętym do biurka; laptop otwarty, ekran świeci (z boku widać tylko poświatę); PRAWA dłoń na
  touchpadzie, LEWA płasko na blacie obok laptopa.
- **Sekunda po sekundzie:** 0–2,0 patrzy w ekran, nieruchoma, oddycha spokojnie; 2,0–2,5 palec wskazujący PRAWEJ dłoni stuka
  raz w touchpad (otwiera link); 2,5–3,0 lekko unosi brodę, wzrok przesuwa się ku górze ekranu (strona się ładuje);
  3,0–4,0 brwi zsuwają się o ułamek, zaczyna czytać.
- **Napis** „OSLO. 12 YEARS AGO” tylko w montażu, 0,5–4,5 s, lewy dolny róg, `narzedzia/napis_czasu.sh` (dawniej „OSLO. DWA LATA PO WYJEŹDZIE Z WARSZAWY.”, od 0 s, ok. 3 s) [ECHO-151, ECHO-152].
- **Dźwięk:** klik touchpada na zmierzoną klatkę stuknięcia (ok. 2,2 s); tło: cisza pokoju + bardzo cichy deszcz za szybą,
  bez buczenia (kontrola pasma < 200 Hz); muzyki brak.
- **Koniec:** siedzi, prawa dłoń na touchpadzie, patrzy w ekran.
- **NIGDY:** ekran nie pokazuje czytelnego tekstu; brak monitora stacjonarnego; drzwi w tle nie są otwarte; nikt inny w
  pokoju; Vera nie mówi.

### UJ15-02 — ekran: tytuł i autor artykułu (bez postaci) — 4 s — MONTAŻ, bez Seedance
- **Obraz:** zbliżenie ekranu laptopa z punktu widzenia Very, lekko z góry; ramka ekranu i fragment klawiatury u dołu nieostre.
  Baza: statyczny obraz Seedream z PUSTYM jasnym ekranem (sek. 5, pkt 5).
- **Treść w montażu (kanon PL dosłownie):** u góry neutralny pasek strony czasopisma BEZ nazwy i logo (nazwy czasopisma
  scenariusz nie podaje); tytuł „Selektywna kaskada odpornościowa przy sekwencji chromosomu Y -- nowy mechanizm i implikacje
  kliniczne.”; pod nim „prof. Marek Dąbrowski, Uniwersytet Warszawski.”; niżej szare, nieczytelne linie tekstu.
- **Sekunda po sekundzie:** 0–4,0 kadr stoi; tytuł i autor widoczne cały czas (plan: 4–7 tytuł, 7–8 autor — oko widza czyta
  w tej kolejności); bez kursora.
- **Dźwięk:** cisza pokoju, cichy deszcz.
- **NIGDY:** inna nazwa autora lub uczelni; logo prawdziwego czasopisma; tekst wygenerowany przez model.

### UJ15-03 — Vera czyta, twarz „nic” (bez mowy) — 4 s
- **Kadr:** zbliżenie (głowa i ramiona), ustawienie B: Vera w lewej połowie kadru, 3/4, patrzy w PRAWO na ekran tuż za prawą
  krawędzią kadru (`_3_4_prawo`); twarz w chłodnym świetle z okna i lekkiej poświacie ekranu; tło: ściana z zamkniętymi
  drzwiami, wieszak z płaszczem (`widok_S`), nieostre. Kamera statyczna. Laptopa nie widać.
- **Start:** = koniec UJ15-01 (siedzi, patrzy w ekran).
- **Sekunda po sekundzie:** 0–1,0 oczy przesuwają się po jednej linii od lewej do prawej i wracają na początek następnej;
  1,0–4,0 kolejne linie w tym samym rytmie; jedno mrugnięcie ok. 2,5 s; brwi równe, usta zamknięte, szczęka rozluźniona; twarz
  bez wyrazu („Jej twarz -- nic. Absolutnie nic.”).
- **Dźwięk:** cisza; oddech ledwie słyszalny (opcjonalnie).
- **Koniec:** patrzy w prawo na ekran, twarz bez zmian.
- **NIGDY:** usta się nie ruszają; brak łez; nie odwraca głowy do kamery; brak drugiej osoby i odbicia.

### UJ15-04 — ekran: Metodologia, Wyniki, Dyskusja (bez postaci) — 3 s — MONTAŻ, bez Seedance
- **Obraz:** ta sama baza co UJ15-02 (ten sam ekran).
- **Treść w montażu:** strona przewija się w górę płynnie przez cały czas: 0–1,0 nagłówek „Metodologia”, 1,0–2,0 „Wyniki”,
  2,0–3,0 „Dyskusja”; akapity jako szare nieczytelne linie.
- **Dźwięk:** ciche przewijanie (opcjonalnie), cisza.

### UJ15-05 — rozpoznanie własnych wyników (bez mowy) — 4 s generowania, 3 s w montażu
- **Kadr:** zbliżenie CIAŚNIEJSZE niż UJ15-03 (sama twarz, od podbródka do czoła), ten sam kierunek (B), patrzy w PRAWO.
  Kamera statyczna.
- **Start:** patrzy w ekran, oczy czytają.
- **Sekunda po sekundzie:** 0–1,5 oczy przesuwają się po linii; 1,5 oczy zatrzymują się w jednym punkcie (rozpoznanie);
  1,5–3,0 wzrok nieruchomy, brwi bez zmian, ledwie widoczne zaciśnięcie kącika ust; ok. 2,5 przełknięcie śliny; 3,0–4,0 bez
  ruchu. Usta zamknięte cały klip.
- **Montaż:** 3 s (np. 0,5–3,5).
- **Dźwięk:** cisza; tu ewentualnie wchodzi muzyka montażowa (Q-09 planu, nie w klipie).
- **NIGDY:** grymas, łzy, ruch ust.

### UJ15-06 — ekran: przypis na stronie czternastej (bez postaci) — 4 s — MONTAŻ, bez Seedance
- **Obraz:** ta sama baza ekranu (UJ15-02).
- **Treść w montażu:** dół strony, stopka z numerem strony „14”, nad nią drobnym drukiem przypis „Dane wstępne: V. Strand
  (materiały niepublikowane).” (SCEN L889; brzmienie do decyzji Q-03 planu).
- **Sekunda po sekundzie:** 0–4,0 powolne przybliżenie w montażu (ok. 100 % → 115 %) na wiersz przypisu; od 1,5 s przypis
  w środku kadru i czytelny do końca.
- **Dźwięk:** cisza.

### UJ15-07 — trzy czytania przypisu (bez mowy) — 6 s
- **Kadr:** detal oczu (pas od brwi do nasady nosa, kadr szeroki poziomy), ustawienie B, patrzy w PRAWO. Kamera statyczna.
- **Start:** patrzy w ekran, wzrok nisko (dół strony).
- **Sekunda po sekundzie:** 0–2,0 pierwsze czytanie: oczy przesuwają się krótkim odcinkiem od lewej do prawej, skok z
  powrotem na początek; 2,0–4,0 drugie czytanie, ok. 3,0 jedno mrugnięcie; 4,0–6,0 trzecie czytanie, WOLNIEJ, na końcu oczy
  zatrzymują się i nie ruszają; brwi nieruchome cały klip.
- **Dźwięk:** cisza; wstrzymany oddech (opcjonalnie, 4,0–5,0).
- **Koniec:** oczy nieruchome na jednym punkcie.
- **NIGDY:** zmiana planu (bez odjazdu do twarzy); łzy; ruch brwi.

### UJ15-08 — Vera zamyka laptopa (bez mowy) — 4 s generowania, 3 s w montażu
- **Kadr:** plan średni, ustawienie A (jak UJ15-01), Vera w profilu w PRAWO, laptop przed nią. Kamera statyczna.
- **Start:** siedzi, laptop otwarty, PRAWA dłoń na touchpadzie, LEWA na blacie.
- **Sekunda po sekundzie:** 0–1,0 PRAWA dłoń przesuwa się z touchpada na górną krawędź pokrywy; 1,0–2,0 jednym spokojnym
  ruchem zamyka pokrywę ku sobie i w dół — pokrywa domknięta w 2,0; 2,0–4,0 dłoń zostaje płasko na zamkniętej pokrywie, wzrok
  na pokrywie, bez ruchu.
- **Dźwięk:** domknięcie pokrywy na zmierzoną klatkę domknięcia (ok. 2,0 s); muzyka montażowa (jeśli Q-09 A) wygasa na tym
  dźwięku.
- **Montaż:** 3 s (np. 0,5–3,5).
- **Koniec:** laptop zamknięty, prawa dłoń na pokrywie.
- **NIGDY:** pokrywa nie otwiera się ponownie; nie trzaska; nie odsuwa laptopa; nie wstaje.

### UJ15-09 — bardzo długa chwila ciszy (bez mowy) — 9 s
- **Kadr:** plan średni (od pasa), ustawienie B (od strony okna, na wprost twarzy, 3/4), Vera w lewej połowie kadru; zamknięty
  laptop przy dolnej krawędzi kadru, nieostry; tło: ściana z zamkniętymi drzwiami. Kamera statyczna, BEZ ruchu.
- **Start:** = koniec UJ15-08 (prawa dłoń na zamkniętej pokrywie).
- **Sekunda po sekundzie:** 0–1,5 PRAWA dłoń powoli zsuwa się z pokrywy i kładzie płasko na blacie obok; 1,5–9,0 siedzi
  nieruchomo, wzrok w pusty punkt na blacie, mrugnięcia ok. 3,5 i 7,0 s, oddech widoczny w ramionach (ok. co 4 s); nic innego
  się nie rusza.
- **Dźwięk:** cisza pokoju, deszcz bardzo cicho; muzyki brak.
- **Koniec:** obie dłonie na blacie, patrzy w dół.
- **NIGDY:** płacz, dotykanie twarzy, otwieranie laptopa; nikt nie wchodzi; kamera się nie rusza.

### UJ15-10 — wstaje i podchodzi do okna (bez mowy) — 6 s (zamiast 5) — TRYB KLATEK
- **Kadr:** plan ogólny, ustawienie C (`glowny` po poprawie: drzwi zamknięte, poza kadrem). Vera widoczna od tyłu / 3/4 z
  tyłu (`_tyl`, `_sylwetka`). Kamera STATYCZNA.
- **Metoda:** pierwsza klatka (Seedream): Vera siedzi na krześle biurowym wsuniętym do biurka, plecami do kamery, oba
  przedramiona na blacie, przed nią zamknięty laptop. Ostatnia klatka (Seedream): Vera stoi na wolnej podłodze przed prawą
  częścią okna (przed kaloryferem), między prawym końcem biurka a fotelem, twarzą do szyby, plecami do kamery, ręce opuszczone;
  krzesło biurowe puste, odsunięte ok. 0,5 m od biurka, lekko obrócone; laptop zamknięty na biurku. Obie do akceptacji.
- **Sekunda po sekundzie:** 0–1,0 siedzi, oddech; 1,0–2,0 opiera obie dłonie o krawędź blatu i odpycha się — krzesło na
  kółkach odjeżdża ok. 0,5 m do tyłu po dywanie; 2,0–2,8 wstaje; 2,8–3,3 obraca się w prawo i PRAWĄ ręką odsuwa oparcie
  krzesła na bok (krzesło zostaje po jej lewej); 3,3–5,2 idzie spokojnie (nie biegnie) 3–4 krokami w PRAWO wzdłuż przodu
  biurka po wolnej podłodze między biurkiem a fotelem, fotela nie dotyka; 5,2–6,0 staje przed prawą częścią okna, twarzą do
  szyby, ręce opuszczone.
- **Montaż:** 5 s (np. 1,0–6,0 albo 0,5–5,5 — do wyboru po obejrzeniu).
- **Dźwięk:** kółka krzesła 1,0–2,0 (moment z klatek); kroków NIE dodajemy (spokojny chód, płaskie buty — decyzja właściciela
  z sc. 2); deszcz o szybę narasta od 3,3; bez buczenia.
- **Koniec:** = ostatnia klatka.
- **NIGDY:** nie przechodzi przez biurko, krzesło, fotel ani stolik; krzesło nie znika i nie przenika; drzwi nie pojawiają
  się; nie wychodzi z kadru; kamera się nie rusza.
- **Kontrola:** cały klip co 0,25 s w pełnej rozdzielczości + wycinek na stopy i kółka krzesła (rejestr S2-L v2).

### UJ15-11 — Oslo w deszczu za szybą (bez postaci) — 4 s generowania, 3 s w montażu
- **Kadr:** punkt widzenia Very przez szybę: na pierwszym planie ostre krople spływające po szkle, za nimi nieostre dachy,
  wzgórza i ceglana wieża jak w oknie `glowny`. Kamera statyczna. Referencja: wycinek okna z `M18…glowny` (sek. 5, pkt 6).
- **Sekunda po sekundzie:** 0–4,0 krople spływają, deszcz pada równo; nic więcej się nie dzieje.
- **Dźwięk:** deszcz o szybę, daleki szum miasta (bez buczenia).
- **Montaż:** 3 s.
- **NIGDY:** odbicie postaci w szybie; ludzie; napisy, szyldy, flagi; ruch kamery.

### UJ15-12 — „To było moje.” (okno Very) — 5 s
- **Kadr:** plan zbliżony (głowa i ramiona), ustawienie D: Vera w lewej połowie kadru, profil / 3/4 w PRAWO (`_profil_prawo`,
  `_3_4_prawo`), patrzy przez szybę; prawą krawędź kadru zajmuje okno z kroplami deszczu; tło: nieostre biurko i regały.
  Kamera statyczna. Referencja miejsca: widok A/D (sek. 5, pkt 2).
- **Start:** = koniec UJ15-10 (stoi przed oknem, ręce opuszczone — poza kadrem).
- **Sekunda po sekundzie:** 0–1,0 patrzy w deszcz, nieruchoma, krótki wdech nosem ok. 0,6; 1,00–2,20 **szepcze jedno zdanie**
  do siebie, wargi ledwie się rozchylają, wzrok zostaje na mieście; 2,2–3,5 usta zamknięte, powolny wydech nosem, powieki
  opadają o ułamek; 3,5–5,0 bez ruchu, patrzy dalej. (ECHO-359: wydech i cisza przesunięte o ok. 0,5 s względem wersji
  „Moje.” — 1,7–3,0 / 3,0–5,0; wdech ok. 0,6 przed oknem bez zmiany.)
- **Okno ust:** Vera 1,00–2,20 (E01-P4-001 „To było moje.”, mowa ok. 1,2 s — SZACUNEK, do pomiaru po nowym nagraniu; było
  1,00–1,68, mowa netto 0,68 s „Moje.”). W prompcie: „one short whispered phrase, mouth moves only about 1.2 s, Vera
  (voice of Audio 1)”.
- **Napis** „To było moje.” — brak: Vera mówi po polsku (ECHO-319; było: napis w montażu, plan sek. 6.3).
- **Montaż:** plan 4 s — np. 0–4,0 (1,0 s przed zdaniem, 1,8 s ciszy po nim; plan zakładał 1,5 / 1,5 — przesunięcie granic
  bez kosztów).
- **Dźwięk:** deszcz o szybę; szept bez pogłosu.
- **Koniec:** stoi przy oknie, patrzy w prawo.
- **NIGDY:** usta ruszają się poza oknem; odbicie twarzy w szybie; łzy; dotykanie szyby; nikt inny.

### UJ15-13 — stoi przy oknie, deszcz pada (bez mowy) — 5 s
- **Kadr:** plan ogólny, ustawienie C (`glowny` po poprawie), Vera od tyłu przed prawą częścią okna, sylwetka na tle szarego
  światła; puste odsunięte krzesło przy biurku z lewej. Kamera statyczna. Pierwsza klatka = ostatnia klatka UJ15-10 (ta sama
  geografia, bez kosztu dodatkowego obrazu).
- **Start:** stoi przed oknem, ręce opuszczone, plecami do kamery.
- **Sekunda po sekundzie:** 0–5,0 stoi nieruchomo; ok. 1,5 i 4,0 ramiona unoszą się i opadają z oddechem; krople spływają po
  szybie, deszcz pada.
- **Dźwięk:** deszcz o szybę; urywa się twardo na cięciu do UJ15-14 („Cięcie. Laboratorium. Noc.”, SCEN L907).
- **Koniec:** jak start.
- **NIGDY:** nie odwraca się, nie odchodzi; krzesło nie wraca na miejsce samo; nikt nie wchodzi; brak odbicia w szybie.

### UJ15-14 — laboratorium nocą, Vera przy stanowisku (bez mowy) — 4 s — PIERWSZA KLATKA z Seedream
- **Kadr:** plan średni (od pasa), z boku: Vera siedzi na taborecie w lewej połowie kadru, profil w PRAWO (`_profil_prawo`);
  monitor po prawej, ekranem do niej (widzimy go z boku, tylko poświata), klawiatura przed nią; lampa robocza z ciepłym
  światłem; tło: półki z butelkami, nieostre, ciemność. Tablica POZA kadrem (z lewej, za kamerą). Bardzo wolny najazd (do ok.
  10 %), plan średni do końca. Referencja: `M19…glowny` + pierwsza klatka z Seedream (sek. 5, pkt 4).
- **Start:** siedzi, obie dłonie na krawędzi blatu przed klawiaturą, patrzy w monitor.
- **Sekunda po sekundzie:** 0–2,0 bez ruchu, wzrok w ekranie; 2,0–4,0 pochyla się lekko ku ekranowi, brwi lekko zsunięte;
  dłonie zostają na krawędzi blatu.
- **Dźwięk:** cisza laboratorium, bez szumu wentylacji i bez buczenia; deszczu brak.
- **Koniec:** pochylona ku ekranowi, dłonie przy klawiaturze.
- **NIGDY:** tablica w kadrze; inni ludzie; fartuch laboratoryjny (do decyzji LK-05); czytelne etykiety na butelkach; zmiana
  planu w czasie najazdu.

### UJ15-15 — ekran stanowiska: sekwencja (bez postaci) — 5 s — MONTAŻ, bez Seedance
- **Obraz:** zbliżenie monitora stanowiska nocą (ramka monitora widoczna, ekran ok. 80 % kadru), w kącie ciepłe światło
  lampy. Baza: statyczny obraz Seedream z pustym, świecącym ekranem (sek. 5, pkt 5).
- **Treść w montażu:** kolorowe pasy sekwencji genetycznej BEZ liter i cyfr (Q-08 planu, stan „nieczytelny”); 0–3,0 obraz
  stoi; 3,0–5,0 sekwencja delikatnie przewija się w poziomie.
- **Dźwięk:** cisza; klawiatury jeszcze nie słychać.

### UJ15-16 — dłonie wpisują zmiany (bez mowy) — 4 s
- **Kadr:** detal dłoni na klawiaturze, z boku i lekko od przodu; podwinięte szare rękawy, BEZ pierścionków i zegarka; ekran
  nieostry w tle (tylko poświata); ciepłe światło lampy z boku. Kamera statyczna. Twarz poza kadrem.
- **Start:** obie dłonie nad klawiaturą (ciągłość z UJ15-14: dłonie z krawędzi blatu przesunięte na klawisze).
- **Sekunda po sekundzie:** 0–0,5 palce nad klawiszami; 0,5–1,8 pierwsza seria pisania obiema dłońmi, pewnie, bez wahania;
  1,8–2,4 pauza, palce nieruchomo nad klawiszami; 2,4–3,6 druga seria; ok. 3,6 jedno mocniejsze uderzenie palcem wskazującym
  PRAWEJ dłoni w klawisz po prawej stronie klawiatury; 3,6–4,0 palce nieruchomo.
- **Dźwięk:** klawiatura nakładana na zmierzone uderzenia (seria 1, seria 2, mocny klawisz) — jedyny dźwięk (DZW L32).
- **Koniec:** dłonie na klawiaturze, nieruchome.
- **NIGDY:** więcej niż dwie dłonie; obrączka; czytelny tekst na ekranie.

### UJ15-17 — twarz skupiona, zimna (bez mowy) — 4 s generowania, 3 s w montażu
- **Kadr:** zbliżenie twarzy, kamera obok monitora (od strony ekranu); Vera w lewej połowie kadru, 3/4, patrzy w PRAWO na
  monitor tuż za prawą krawędzią (`_3_4_prawo`); twarz w zimnej niebieskawej poświacie ekranu, ciepły refleks lampy z boku; tło
  ciemne, nieostre, BEZ tablicy. Kamera statyczna.
- **Start:** patrzy w ekran, ramiona lekko poruszają się (pisze poza kadrem).
- **Sekunda po sekundzie:** 0–2,5 wzrok utkwiony w ekranie, oczy krótko przesuwają się po wpisywanej linii, ramiona minimalnie
  pracują (pisanie poza kadrem); ok. 2,0 jedno mrugnięcie; 2,5–4,0 ramiona nieruchome, szczęka napięta, wzrok bez ruchu.
  Usta zamknięte cały klip.
- **Dźwięk:** klawiatura do momentu zatrzymania ramion (ok. 2,5, z klatek), potem cisza.
- **Montaż:** 3 s (np. 0,5–3,5).
- **NIGDY:** dłonie podniesione do twarzy; tablica w tle; emocja na twarzy.

### UJ15-18 — tablica z jednym słowem (bez postaci) — 5 s — MONTAŻ (domyślnie bez Seedance)
- **Obraz:** zbliżenie fragmentu białej tablicy w ciemnym laboratorium, oświetlonej poświatą nocnego miasta z okna nad nią i
  słabym ciepłym światłem lampy z boku (z prawej). Baza: statyczny obraz Seedream pustej tablicy (sek. 5, pkt 5). Kamera stoi
  („Kamera zostaje na tym słowie.”).
- **Treść w montażu:** jedno słowo „Adam.” (z kropką, SCEN L919), odręczne, ciemnym markerem, na środku kadru, od 0 s (słowo
  „właśnie napisane”, nie pisane — Q-07 planu, stan A).
- **Sekunda po sekundzie:** 0–5,0 kadr stoi; nic się nie rusza.
- **Dźwięk:** cisza; brak muzyki. Wyjście: CUT TO do Sceny 9 (twarde, PRZ L118).
- **Wariant:** Seedance 5 s tej samej pustej tablicy (żywe światło, migotanie miasta za oknem) + napis w montażu — +0,34 USD.
- **NIGDY:** model nie pisze żadnych liter; Vera ani jej dłoń w kadrze (stan A); marker w ręku.

## 5. Przygotowanie przed generowaniem (tanie kroki, do zgody właściciela)

1. **Poprawa `M18…glowny`** (Seedream, ok. 0,04 USD): drzwi ZAMKNIĘTE — usunąć otwarte skrzydło z lewego pierwszego planu
   (płaszcz zostaje na wieszaku przy ścianie); wolna podłoga ok. 1 m przed kaloryferem przy prawym końcu biurka (fotel lekko w
   prawo, jeśli trzeba); reszta pokoju bez zmian. Sprawdzić: laptop na biurku, krzesło biurowe przed środkiem biurka.
2. **Widok A/D „wzdłuż ściany okiennej od wschodu”** (Seedream na bazie `glowny` i `widok_W`, ok. 0,04 USD): okno przy prawej
   krawędzi (z deszczem), biurko z laptopem bokiem do kamery, regały zachodniej ściany i zamknięte drzwi w głębi. Używany w
   UJ15-01, -08 i -12 (żaden z 5 widoków M18 nie pokazuje biurka z boku).
3. **Klatki do trybu klatek UJ15-10:** pierwsza i ostatnia (2 obrazy, ok. 0,08 USD), obie do akceptacji; ostatnia służy też
   jako pierwsza klatka UJ15-13.
4. **Pierwsza klatka UJ15-14** (Seedream na bazie `M19…glowny` + `VERA_P4_52_profil_prawo`, ok. 0,04 USD): taboret
   laboratoryjny przed klawiaturą, Vera siedzi profilem w prawo, tablica poza kadrem.
5. **Bazy do ujęć montażowych** (3 obrazy, ok. 0,12 USD): ekran laptopa z punktu widzenia Very, pusty jasny ekran (UJ15-02,
   -04, -06); monitor stanowiska nocą z pustym świecącym ekranem (UJ15-15); pusta tablica nocą, zbliżenie (UJ15-18). Treść
   (tytuł, przypis, sekwencja, „Adam.”) wstawiana w montażu (PIL/ffmpeg, 0 USD).
6. **Widok przez szybę UJ15-11:** wycinek okna z `M18…glowny` jako referencja (0 USD); sprawdzić, czy widok miasta nie ma
   napisów ani flag i czy wieża nie kojarzy się z innym miastem niż Oslo (rejestr: treść z innego kraju na referencji).
7. **Odsłuch E01-P4-001 „To było moje.”** (nowe nagranie po ECHO-359; stary plik „Moje.” 0,68 s nieaktualny) — długość do sprawdzenia przez
   właściciela: język pliku — ZAMKNIĘTE: po polsku (ECHO-319; było: SCEN L900 po norwesku z napisami) — i czy to SZEPT („bardzo cicho”).

Brakujące referencje: widok gabinetu z boku biurka (pkt 2); taboret w laboratorium (pkt 4); zbliżenia ekranów i tablicy
(pkt 5). Referencje postaci (VERA_P4_52, 7 widoków) i miejsc (M18, M19, po 5 widoków) są komplet. Obrazy: 8 szt., ok. 0,32 USD.

## 6. Długości i koszt (Seedance 2.5 Flash 480p, ok. 0,0675 USD/s)

| Ujęcie | Metoda | W montażu (s) | Generować (s) | Koszt (USD) |
|---|---|---|---|---|
| UJ15-01 | Seedance | 4 | 4 | 0,27 |
| UJ15-02 | montaż na obrazie (pkt 5) | 4 | 0 | 0,00 |
| UJ15-03 | Seedance | 4 | 4 | 0,27 |
| UJ15-04 | montaż | 3 | 0 | 0,00 |
| UJ15-05 | Seedance | 3 | 4 | 0,27 |
| UJ15-06 | montaż | 4 | 0 | 0,00 |
| UJ15-07 | Seedance | 6 | 6 | 0,41 |
| UJ15-08 | Seedance | 3 | 4 | 0,27 |
| UJ15-09 | Seedance | 9 | 9 | 0,61 |
| UJ15-10 | Seedance, tryb klatek | 5 | 6 | 0,41 |
| UJ15-11 | Seedance | 3 | 4 | 0,27 |
| UJ15-12 | Seedance + Audio 1 | 4 | 5 | 0,34 |
| UJ15-13 | Seedance, pierwsza klatka | 5 | 5 | 0,34 |
| UJ15-14 | Seedance, pierwsza klatka | 4 | 4 | 0,27 |
| UJ15-15 | montaż | 5 | 0 | 0,00 |
| UJ15-16 | Seedance | 4 | 4 | 0,27 |
| UJ15-17 | Seedance | 3 | 4 | 0,27 |
| UJ15-18 | montaż (wariant Seedance +5 s / +0,34) | 5 | 0 | 0,00 |
| **Razem wideo** | 13 klipów Seedance | **78 s** | **63 s** | **ok. 4,25 USD** (63 × 0,0675 = 4,2525; suma zaokrągleń w tabeli 4,27) |
| Obrazy przygotowawcze (sek. 5) | Seedream | | 8 obrazów | ok. 0,32 USD |
| Wariant: wszystkie 5 ujęć tekstowych w Seedance (02, 04, 06 po 4 s; 15, 18 po 5 s) | | | +22 s = 85 s | ok. 5,74 USD (85 × 0,0675) |

Kontrola: suma „W montażu” 4+4+4+3+3+4+6+3+9+5+3+4+5+4+5+4+3+5 = 78 s = oś planu (sek. 4.3 planu). Suma „Generować”
4+4+4+6+4+9+6+4+5+5+4+4+4 = 63 s. Generowanie: po jednym ujęciu, każde pokazane osobno (§11), tylko na wyraźne polecenie z kwotą.

## 7. Kontrola każdego wygenerowanego ujęcia (zanim pokażę właścicielowi)

1. Cały klip od 0 s w pełnej rozdzielczości, co 0,25 s; przy wstawaniu i chodzeniu (UJ15-10) dodatkowo 10 kl./s na wycinku
   stóp i kółek krzesła.
2. Stopy zawsze na podłodze; sylwetka nie nachodzi na biurko, krzesło, fotel, stolik; krzesło nie przenika przez biurko.
3. Liczba osób = 1 (w UJ15-16 tylko dwie dłonie); brak odbicia Very w szybie i w ekranie; strona kadru zgodna z osią (Vera z
   lewej, patrzy w prawo; w C plecami).
4. Drzwi gabinetu zamknięte we wszystkich kadrach, w których są widoczne; na biurku tylko laptop (bez monitora); tablica w
   laboratorium niewidoczna w 14–17.
5. Usta: poza UJ15-12 zamknięte przez cały klip; w UJ15-12 pomiar na wycinku ust co 0,1 s; plik audio przesuwany do ruchu ust
   (bez ponownego generowania).
6. Rekwizyty zgodne z tabelą w sek. 3 na początku i na końcu klipu (laptop otwarty/zamknięty, dłonie, krzesło, taboret).
7. Brak jakiegokolwiek tekstu w wygenerowanym obrazie (ekran, tablica, etykiety, okładki książek); teksty tylko z montażu,
   zgodne co do litery z kanonem PL.
8. Po miksie: strumień audio i poziom > -60 dB; tło bez buczenia (pasmo < 200 Hz); deszcz urywa się na cięciu 13 → 14.

## Decyzje i pytania dla właściciela (krótko)

1. Deszcz widoczny od UJ15-01 (bo jest na wszystkich referencjach M18) — tak / nie (wtedy nowe referencje bez deszczu).
2. Ujęcia z tekstem (02, 04, 06, 15, 18) robione w montażu na statycznym obrazie — tak / wariant Seedance (+1,49 USD).
3. Język tekstów na ekranie laptopa: PL (kanon SCEN) czy EN (BEAT 2, 4).
4. Ubiór w laboratorium nocnym: ta sama szara koszula (przyjęte) czy fartuch; rękawy podwinięte w całej sekwencji (przyjęte).
5. Odsłuch E01-P4-001: język zamknięty — po polsku (ECHO-319); do sprawdzenia tylko, czy to szept (sek. 5, pkt 7).
6. Tablica na lewo od stanowiska (wg referencji M19), nie na prawo (PROPOZYCJA planu).
