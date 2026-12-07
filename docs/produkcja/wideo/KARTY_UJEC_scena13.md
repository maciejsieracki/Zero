# E01 — Scena 13 (Szpital Bielański, korytarz, świt, T0 [ECHO-111 2A, 10A; było: T minus 1 dzień]): karty ujęć z rozpisaniem sekunda po sekundzie

Polecenie właściciela (2026-12-06): „tak dokładnie musisz opisywać wszystkie sceny na podstawie obecnych błędów […] sekundę po
sekundzie, co się ma dziać, co ktoś ma robić, jak ma otwierać, jak ma przechodzić, skąd ma wchodzić”.

Podstawa: plan `docs/produkcja/ujecia/UJ20_scena13.md` (kwestie K01–K05, zdarzenia Z01–Z07, sek. 2, 3.1, 3A–3G, 5, 6), okna
ust z realnego audio `docs/produkcja/wideo/E01_ujecia_dopasowane_do_audio.md` (tylko sekcja „## UJ20_scena13”), mowa netto
`docs/produkcja/audio/E01_czasy_realne.json` (E01-S13-001…005), pauzy wewnątrz kwestii zmierzone lokalnie `silencedetect`
(0 USD), rejestr błędów `INSTRUKCJA_unikanie_bledow_generowania_wideo.md` (§0, §3, §9, §11, §12, §14 i dodatki po scenie 02),
wzór `KARTY_UJEC_P1.md`, geografia M06 spójna z `KARTY_UJEC_scena4.md`. Referencje obejrzane na planszach
`/tmp/claude-0/plansze/UJ20_scena13_M06.jpg`, `_M06_duze.jpg`, `_AGA.jpg`, `_JOANNA.jpg`. Ten plik niczego nie generuje i nic
nie kosztuje.

## A0. Przegląd po produkcji scen 0–6 i wstawki T−10 (ZERO-E01-UJECIA-014, 2026-12-07)

**Sekwencja w filmie:** **scena 17** (dawna scena 13, UJ20, korytarz szpitala, świt, **T0**) (`docs/produkcja/NUMERACJA_SCEN_E01.md`).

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
- **Napis czasu:** jeśli scena ma napis, to w formacie „T0” (litera T, znak minus U+2212, liczba; bez „dni”, bez „minus”), na początku sceny, w montażu [decyzja właściciela 2026-12-06 w `DECYZJE_karty_ujec.md`; scenariusz E01 L89–90; B-151]. Scenariusz ma ten nagłówek na początku sceny, więc napis jest częścią kanonu (nota produkcyjna scenariusza, ECHO-107).

### A0.2 Zmiany i ryzyka właściwe tej karcie

- **Czas akcji:** tytuł karty „T minus 1 dzień” nieaktualny — scena 17 dzieje się w **T0** (Zero Day); Paweł umiera o 4:14 w T0 („O czwartej czternaście.”) [ECHO-111 2A, 10A; scenariusz E01 sc. 17].
- **Okna mowy:** 4 z 5 kwestii z rozbieżnością > 40 ms (próg) — poprawić wg `AUDYT_czasow_dialogow_E01.md` sek. 4 „Scena 17” [ECHO-180].
- **Tempo dialogu:** „O której?” → „O czwartej czternaście.” ≤ 1,0 s; „(po długiej chwili)” to zapisana pauza; „Nie liczyłam.” → „Policz.” ≤ 1,0 s [ECHO-172, ECHO-176].

## 0. Co zmieniam względem planu UJ20 (i dlaczego — z rejestru błędów)

| Plan UJ20 | Zmiana | Błąd z rejestru, który to wymusza |
|---|---|---|
| Sek. 3.1: korytarz „ZAŁOŻENIE”, okno tylko „w głębi po P”, rząd krzeseł bez liczby | geografia z referencji M06 (sek. 1): okna na całej ścianie zachodniej, ściana z drzwiami sal na wschodzie, 3 osobne szare krzesła pod poręczą, drzwi sali zaraz na południe od krzeseł; okno w głębi istnieje na `widok_E` (koniec południowy) — kierunek odejścia Agi zgodny z planem | §12 pkt 3 (referencja z właściwej strony); ECHO-103 (strony bohaterów) |
| UJ20-01 „plan szeroki … Aga twarzą do kamery” (ten sam kąt co UJ20-02) | UJ20-01 z istniejącej referencji `M06…swit_pusty` (wzdłuż korytarza na północ): Aga na najbliższym krześle, w 3/4 z profilu, patrzy w lewo ku oknom; UJ20-02 dopiero frontalnie | §11: nie dwa kolejne ujęcia z tego samego kąta; §12 pkt 3 (gotowy widok świtu, 0 USD) |
| UJ20-06 „jak UJ20-02” (frontalnie) | dwójka z ukosa (kamera przy oknach, ok. 30° na północ), ten sam plan średni, inny kąt | §11 (różnicować kąty) |
| UJ20-02 „Joanna wchodzi … siada”; UJ20-10 „Aga wstaje … obraca się” | kamera STATYCZNA; droga Joanny po wolnej podłodze ok. 1 m przed krzesłami, skąd–dokąd, który bok; TRYB KLATEK dla UJ20-02 i UJ20-10 | S2-L v1/v2 (ruch przy meblach = przenikanie), §14 |
| UJ20-10 SFX „odsunięcie krzesła” | Aga wstaje BEZ przesuwania krzesła (krzesło stoi w miejscu); zamiast tego tylko szelest fartucha na zmierzoną klatkę | dodatki ECHO-103: generator „dopowiada” akcję z rekwizytem; prostsza akcja = mniej powtórek |
| UJ20-02 SFX „kroki Joanny” (PROPOZYCJA) | kroków Joanny NIE dodajemy (spokojny, cichy chód) | §13 dodatki S2-A (kroki tylko, gdy pasują do tempa), decyzja właściciela z sc. 2 |
| Prompty 3G: „very quiet distant ventilation hum” | tło: cisza korytarza o świcie z przerwami ciszy, rzadkie odległe dźwięki oddziału, BEZ szumu wentylacji i bez buczenia (prompt: „no hum, no fan, no ventilation noise”) | dodatki: „tło biura ze stałym szumem”, buczenie < 200 Hz |
| UJ20-11 kroki Agi „jedyny wyraźny dźwięk” | zostają (źródło: DZW L37 „Tylko kroki.”) jako wyjątek od zasady „bez kroków”; do potwierdzenia (D3) | §13 dodatki S2-A vs. źródło sceny — decyzja właściciela |
| Wózek(i) zabiegowe na `widok_E`/`glowny` | usunięte z referencji (sek. 5): w scenie nie występują, a stoją na drodze Agi | §10 (niechciany element z referencji wchodzi do wideo), S2-L |
| Okna mowy z planu (tempo 1,8 sł./s, wersje EN, np. K03 21,5–24,8 s) | okna z mowy NETTO realnego audio PL, +1 s zapasu (1,50 s od startu klipu); wersje EN nie wyznaczają długości | S2-B, S2-C, S2-D; ECHO-104 |
| Ujęcia 3-sekundowe (UJ20-01, -03, -04, -05, -08) | generowane jako klipy 4 s (zapas 1 s na początku), w montażu przycięte do długości planu | wymóg generatora 4–15 s; §9 |
| `T−1` (LK-09: napis czy nie) | zero tekstu w kadrze; ewentualny napis tylko w montażu; identyfikator Agi i tabliczki na drzwiach bez czytelnego tekstu | AN3 R-45; generator psuje napisy |
| Zbliżenia naprzemienne (ROZP „naprzemiennie”) | każda postać SAMA w zbliżeniu, rozmówczyni poza kadrem, kierunek spojrzenia z osi (sek. 1); żadnego ramienia na pierwszym planie | S2-I (ramię = zdublowana postać) |

## 1. Geografia miejsca (stała dla wszystkich ujęć)

**Korytarz oddziału (M06), świt.** Na `swit_pusty` / `glowny` (patrzymy na PÓŁNOC): po LEWEJ cała ściana wysokich okien
(zachód; za szybą bloki i drzewa, niebo blade, lekko różowe o świcie), po PRAWEJ ściana z drzwiami sal (wschód; szare drzwi
z wąską pionową szybką, klamka przy krawędzi północnej, nad drzwiami pusta biała tabliczka), wzdłuż prawej ściany biała
poręcz. Pod poręczą przy prawej ścianie stoją **3 osobne szare krzesła** (szare siedzisko i oparcie, chromowana rama na
płozach), ustawione rzędem wzdłuż ściany; zaraz na POŁUDNIE od krzeseł (bliżej kamery na `swit_pusty`) — drzwi sali,
ZAMKNIĘTE przez całą scenę. Na końcu północnym podwójne drzwi z niebieską tabliczką (bez napisu). `widok_E` = widok na
POŁUDNIE: drzwi po LEWEJ, okna po PRAWEJ, na końcu korytarza duże okno (jasne światło) — kierunek odejścia Agi. Na `widok_E`
stoją dwa wózki zabiegowe i drugi rząd krzeseł — do usunięcia (sek. 5, pkt 2). Uwaga: `widok_S` pokazuje koniec ze
schodami i okna po lewej, co nie zgadza się z `widok_E` (okno na końcu) — `widok_S` NIE jest używany.
**Wolna podłoga:** środek korytarza (ok. 3 m szerokości) między krzesłami a oknami jest pusty — droga Joanny (z północy, ok.
1 m przed krzesłami) i droga Agi (na południe, środkiem korytarza). Nikt nie przechodzi między krzesłami ani za nimi.

**Miejsca siedzące:** Aga — krzesło POŁUDNIOWE (najbliżej drzwi sali; na `swit_pusty` najbliższe kamery); Joanna — krzesło
ŚRODKOWE; krzesło północne puste przez całą scenę.

**Oś akcji Sceny 13:** w ujęciach frontalnych (kamera przy oknach, patrzy na ścianę z krzesłami) północ = LEWA strona
kadru, południe = PRAWA. Aga zawsze po PRAWEJ, Joanna po LEWEJ. Joanna nadchodzi z LEWEJ (z północy). Aga wstaje i obraca
się w PRAWO (na południe) i odchodzi na południe (w UJ20-11 od kamery w głąb, ku oknu na końcu). W zbliżeniach: Joanna
patrzy w PRAWO (na Agę); Aga patrzy przed siebie (ku oknom), w kadrze lekko w LEWO, a w K05 przenosi wzrok dalej w lewo na
Joannę. Nikt nie patrzy w kamerę.

**Barwa:** teraźniejszość, chłodna: blade, chłodne, niebieskawe światło świtu z okien, świetlówki przygaszone, lekko różowe
niebo za szybą; bez ciepłych tonów i bez wyblaknięcia P1. Kamera chłodna, stabilna, STATYCZNA we wszystkich ujęciach
([NOTA] L14) — każdy prompt.

## 2. Postacie (opis stroju z obrazów referencyjnych, nie ze scenariusza)

| Postać | Referencje | Wygląd do promptu |
|---|---|---|
| Aga (34) | `AGA_dzis34_glowny` (SIEDZI — główna dla ujęć siedzących), `_3_4_lewo` (siedzi, patrzy w lewo — zbliżenia), `_profil_prawo` (koniec UJ20-10, zwrócona w prawo), `_tyl` (UJ20-11) | ciemnobrązowe proste włosy do linii brody (bob), długi biały fartuch lekarski do kolan z bocznymi kieszeniami, pod nim gładka koszulka w kolorze przygaszonego różu, granatowe spodnie, czarne płaskie buty, stetoskop (granatowe przewody) na szyi, identyfikator przypięty do kieszonki na piersi (bez czytelnego tekstu). Twarz zmęczona, oczy SUCHE, bez łez ([SCEN] L1110–L1111) — w każdym prompcie z Agą. Nic w rękach |
| Joanna (40+) | `JOANNA_40plus_glowny`, `_3_4_prawo` (patrzy w prawo — zbliżenia), `_profil_prawo` (idzie w prawo, UJ20-02), `_sylwetka` | ciemnobrązowe włosy w niskim koku, kilka luźnych kosmyków, jasnoniebieska tunika pielęgniarska z okrągłym kołnierzykiem, guzikami i kieszonką, krótki rękaw, jasnoniebieskie spodnie, niebieskie chodaki. Nic w rękach |
| Statyści | brak | NIKT inny w korytarzu w żadnym ujęciu (scenariusz: tylko Aga i Joanna) |

Głosy: Aga — E01-S13-002, -003, -005; Joanna — E01-S13-001, -004 (pliki `media/elevenlabs_nowe/E01/`). W każdym prompcie z
mową: „X (voice of Audio 1)”, mówiąca = Image 1. Ujęcia bez mowy: bez audio referencyjnego głosu.

## 3. Ciągłość rekwizytów, krzeseł i drzwi (stan na początku i końcu każdego ujęcia)

| Element | UJ20-01 | UJ20-02 | UJ20-03–05 | UJ20-06 | UJ20-07–09 | UJ20-10 | UJ20-11 |
|---|---|---|---|---|---|---|---|
| Aga — pozycja | siedzi na krześle południowym, dłonie na kolanach | siedzi, bez ruchu | siedzi (03, 05: poza kadrem) | siedzi | siedzi (08: poza kadrem) | 1,0–2,6 wstaje; 2,6–3,2 prostuje się; 3,2–4,0 obraca się w PRAWO; stoi ok. 0,4 m przed krzesłem | 0,0 stoi tyłem do kamery; 0,5–7,0 idzie na południe środkiem korytarza |
| Joanna — pozycja | poza kadrem (na północy, niewidoczna) | 0,0–2,2 idzie z LEWEJ do krzesła środkowego; 2,2–3,3 obraca się i siada; dalej siedzi, dłonie na kolanach | siedzi (04: poza kadrem) | siedzi | siedzi (07, 09: poza kadrem) | siedzi bez ruchu | poza kadrem (siedzi za kamerą) |
| Krzesła (3) | stoją pod poręczą; Aga na południowym | Joanna siada na środkowym; nikt ich nie przesuwa | bez zmian | bez zmian | bez zmian | krzesło Agi NIE przesuwa się przy wstawaniu | poza kadrem (za kamerą) |
| Stetoskop, identyfikator Agi | na szyi / na kieszonce | to samo | to samo | to samo | to samo | to samo | stetoskop widoczny z tyłu na karku |
| Drzwi sal (ściana wschodnia), drzwi podwójne | zamknięte | zamknięte; drzwi na prawo od Agi zamknięte | zamknięte | zamknięte | zamknięte | zamknięte — Aga ich NIE dotyka | wszystkie po lewej zamknięte; Aga je mija |
| Wózki zabiegowe | brak (`swit_pusty`) | brak | brak | brak | brak | brak | brak (usunięte z referencji, sek. 5) |
| Ręce | Aga: dłonie na kolanach | Aga: na kolanach; Joanna: wzdłuż ciała, po usiądnięciu na kolanach | na kolanach | na kolanach | na kolanach | Aga: 1,0–1,6 dłonie opiera o kolana i wstaje, potem wzdłuż ciała | Aga: ręce wzdłuż ciała, bez gestu |

## 4. Karty ujęć

Oznaczenia: **czas klipu** = sekundy od początku generowanego klipu (z zapasem 1 s przed mową; zapas wycinany w
montażu). „Okno ust” = jedyny czas, gdy dana osoba porusza ustami; poza nim usta zamknięte i nieruchome. „MP3 od” = moment
wejścia pliku audio na oś klipu (początek okna minus cisza na początku pliku). Każdy prompt zawiera: barwę z sek. 1, opis
postaci z sek. 2, oś akcji, „EXACTLY N people … each appears ONCE, nobody close to the camera, no shoulder or head in the
foreground”, „static camera, No cut inside the clip”, „no text, letters, numbers or logos anywhere in the frame”, „no
music”, „no hum, no fan, no ventilation noise”, „her eyes are dry, no tears” (Aga).

### UJ20-01 — Aga sama na krześle (bez mowy) — 4 s (w montażu 3 s)
- **Kadr:** plan ogólny wzdłuż korytarza na północ (`M06…swit_pusty`), kamera statyczna na wysokości oczu stojącego, z
  południa. Aga ok. 1/3 wysokości kadru, w PRAWEJ połowie, na krześle najbliższym kamery; widać ją w 3/4 z profilu (twarz
  zwrócona w LEWO, ku oknom). Korytarz w głębi pusty. „EXACTLY ONE person”.
- **Start:** Aga już siedzi (nie siada), plecy lekko oparte o ścianę pod poręczą, dłonie na kolanach, wzrok przed siebie ku
  oknom; pozostałe dwa krzesła puste.
- **Sekunda po sekundzie:** 0–4,0 bez ruchu poza płytkim, wolnym oddechem; ok. 2,0 jedno wolne mrugnięcie; powieki ciężkie,
  oczy suche; kąciki ust lekko opuszczone; usta zamknięte cały klip.
- **Dźwięk:** cisza korytarza o świcie (z przerwami ciszy, bez buczenia); BEZ bitu monitora od pierwszej klatki (cięcie z
  SCENY 12, [PRZ] L147). Bez kroków, bez muzyki.
- **Koniec:** Aga siedzi jak na starcie.
- **NIGDY:** nikt nie wchodzi w kadr; Aga nie płacze, nie zakrywa twarzy, nie patrzy w kamerę; drzwi się nie otwierają;
  na tabliczkach i drzwiach brak liter.
- **Montaż:** wycinamy pierwszą 1,0 s (zapas), zostają 3 s.

### UJ20-02 — Joanna podchodzi i siada obok; cisza (bez mowy) — 5 s — TRYB KLATEK
- **Kadr:** plan średni szeroki, FRONTALNIE: kamera przy ścianie z oknami, patrzy na ścianę z krzesłami (referencja
  frontalna do przygotowania, sek. 5 pkt 1). W kadrze trzy krzesła pod poręczą, z PRAWEJ za krzesłem Agi zamknięte drzwi
  sali. Kamera STATYCZNA. „EXACTLY TWO people, each appears ONCE, nobody close to the camera”.
- **Metoda:** pierwsza klatka (Seedream): Aga siedzi sama na krześle prawym (południowym), Joanny nie ma; ostatnia klatka
  (Seedream): Joanna siedzi na krześle środkowym po LEWEJ od Agi, ok. 30 cm odstępu między nimi, obie patrzą przed siebie.
  Obie do akceptacji właściciela przed wideo.
- **Start:** Aga siedzi po PRAWEJ, twarzą do kamery (wzrok przed siebie, ponad kamerą), dłonie na kolanach. Joanna poza
  kadrem przy LEWEJ krawędzi.
- **Sekunda po sekundzie:** 0–0,4 nic się nie dzieje; 0,4–2,2 Joanna wchodzi w kadr z LEWEJ krawędzi, w profilu (idzie w
  prawo), spokojnie i cicho (nie biegnie), po wolnej podłodze ok. 1 m przed krzesłami (NIE między krzesłami a ścianą),
  patrzy na Agę, brwi lekko ściągnięte; mija krzesło północne i zatrzymuje się przed krzesłem ŚRODKOWYM; 2,2–2,7 obraca się
  plecami do ściany (twarzą do kamery); 2,7–3,3 siada na środkowym krześle, nie dotykając Agi, dłonie kładzie na kolanach;
  krzesło nie przesuwa się; 3,3–5,0 obie siedzą i patrzą przed siebie, cisza; ok. 2,0 Aga ledwie widocznie oddycha głębiej,
  głowy NIE odwraca do Joanny. Usta obu zamknięte cały klip.
- **Dźwięk:** tło jak UJ20-01; cichy szelest tuniki Joanny przy siadaniu (moment z klatek, ok. 3,0 s). Kroków NIE dodajemy.
- **Koniec:** = ostatnia klatka: Joanna (L) i Aga (P) siedzą obok siebie.
- **NIGDY:** Joanna nie przechodzi przez krzesło ani przez Agę; nie siada na krześle Agi ani na północnym; nie dotyka Agi;
  drzwi sali z prawej się nie otwierają; nikt trzeci w kadrze.
- **Kontrola:** cały klip co 0,25 s w pełnej rozdzielczości + wycinek na stopy Joanny i nogi krzeseł (S2-L v2).

### UJ20-03 — „O której?” (okno Joanny) — 4 s (w montażu 3 s)
- **Kadr:** zbliżenie JOANNY samej (od piersi w górę), 3/4, patrzy w PRAWO (na Agę poza kadrem z prawej); kamera z przodu
  i z lewej strony Joanny (od okien, od północy); tło: jasna ściana z poręczą, nieostra. Bez ramienia Agi. Kamera statyczna.
  „EXACTLY ONE person”. Referencja: `JOANNA_40plus_3_4_prawo`, `_glowny`.
- **Start:** siedzi, dłonie na kolanach (poza dolną krawędzią kadru), patrzy na Agę.
- **Sekunda po sekundzie:** 0–1,3 patrzy w prawo, nieruchoma; ok. 1,2 cichy wdech; 1,50–2,17 **mówi cicho** (półgłosem,
  ostrożnie), brwi lekko uniesione w środku; 2,2–4,0 usta zamknięte, wzrok na Adze, czeka; ok. 3,0 jedno wolne mrugnięcie.
- **Okno ust:** Joanna 1,50–2,17 (E01-S13-001, mowa netto 0,67 s; „one very short line, mouth moves only about 0.7 s”).
  MP3 od 1,17 s (plik ma 0,33 s ciszy na początku).
- **Koniec:** Joanna siedzi, patrzy w prawo, usta zamknięte.
- **NIGDY:** w kadrze nie ma drugiej osoby ani ramienia/głowy na pierwszym planie; Joanna nie dotyka Agi; nie patrzy w kamerę.

### UJ20-04 — „O czwartej czternaście.” (okno Agi) — 4 s (w montażu 3 s)
- **Kadr:** zbliżenie AGI samej (od piersi), 3/4 w LEWO: kamera z przodu i z prawej (od okien, od południa); Aga patrzy
  przed siebie (ku oknom), NIE na Joannę; tło: jasna ściana z poręczą, nieostra krawędź zamkniętych szarych drzwi przy
  prawej krawędzi kadru. Kamera statyczna. „EXACTLY ONE person”. Referencja: `AGA_dzis34_3_4_lewo` (siedząca), `_glowny`.
- **Start:** siedzi, stetoskop na szyi, identyfikator na kieszonce, oczy suche, wzrok przed siebie.
- **Sekunda po sekundzie:** 0–1,3 bez ruchu; ok. 1,2 krótki wydech; 1,50–3,15 **mówi** płasko, równo, jak odczyt faktu,
  usta poruszają się oszczędnie, brwi bez ruchu, głos nie drży; przy „czternaście” szczęka lekko się napina; 3,2–4,0 usta
  zamknięte, mały przełyk, wzrok przed siebie.
- **Okno ust:** Aga 1,50–3,15 (E01-S13-002, mowa netto 1,65 s). MP3 od 1,50 s.
- **Koniec:** Aga siedzi, wzrok przed siebie.
- **NIGDY:** nie płacze, nie patrzy na Joannę ani w kamerę; nikt drugi w kadrze.

### UJ20-05 — Joanna kiwa głową (bez mowy) — 4 s (w montażu 3 s)
- **Kadr:** Joanna sama, ten sam kąt co UJ20-03, ale plan nieco SZERSZY (od pasa, widać dłonie na kolanach) — różnica
  wielkości planu po cięciu przez UJ20-04. Kamera statyczna. „EXACTLY ONE person”.
- **Start:** jak koniec UJ20-03.
- **Sekunda po sekundzie:** 0–2,0 patrzy w prawo na Agę, usta zamknięte; 2,0–3,0 kiwa głową JEDEN raz, powoli; brwi
  lekko w górę i opadają; 3,0–4,0 wzrok opada na chwilę w dół, cichy wydech. Usta zamknięte cały klip.
- **Dźwięk:** tło jak UJ20-01; bez innych efektów.
- **Koniec:** Joanna siedzi, dłonie na kolanach, wzrok lekko w dół.
- **NIGDY:** nie mówi; nie kiwa kilka razy; nie kładzie dłoni na Adze.

### UJ20-06 — „po długiej chwili” — cisza we dwie (bez mowy) — 4 s
- **Kadr:** plan średni, dwójka Z UKOSA: kamera przy oknach, ok. 30° na północ od osi krzeseł, na wysokości oczu
  siedzących, ok. 3 m od krzeseł; Joanna (L) bliżej kamery, Aga (P) dalej, obie widoczne w całości od kolan w górę, bez
  zasłaniania się. Kamera statyczna. „EXACTLY TWO people, each appears ONCE, nobody close to the camera”.
- **Start:** = koniec UJ20-05: obie siedzą, dłonie na kolanach.
- **Sekunda po sekundzie:** 0–4,0 nikt się nie rusza poza oddechem; ok. 2,0 Aga mały przełyk; ok. 3,0 Joanna zerka na
  Agę i wraca wzrokiem przed siebie. Usta obu zamknięte cały klip.
- **Dźwięk:** cisza korytarza wyraźna (z przerwami ciszy), nic jej nie przykrywa.
- **Koniec:** obie siedzą jak na starcie.
- **NIGDY:** nikt nie mówi; nikt nie wstaje; trzecia osoba nie pojawia się w głębi.

### UJ20-07 — „Ilu mamy nowych od północy?” (okno Agi) — 6 s (w montażu 5 s)
- **Kadr:** zbliżenie Agi, ten sam kąt co UJ20-04, nieco BLIŻEJ (od ramion w górę) — inna wielkość planu. Kamera
  statyczna. „EXACTLY ONE person”.
- **Start:** siedzi, wzrok przed siebie, oczy suche.
- **Sekunda po sekundzie:** 0–1,3 bez ruchu; ok. 1,1–1,4 słyszalny wdech (klatka piersiowa unosi się); 1,50–3,38
  **mówi** cicho, płasko, jakby w przestrzeń, nie do Joanny; brwi bez ruchu; 3,4–6,0 usta zamknięte, wzrok trwa przed
  siebie, wolny oddech.
- **Okno ust:** Aga 1,50–3,38 (E01-S13-003, mowa netto 1,88 s). MP3 od 1,50 s. UWAGA: 5 słów w 1,88 s (2,7 sł./s) przy
  didaskaliach „po długiej chwili” i cel 2,8 s — **do odsłuchu przez właściciela** (D1).
- **Koniec:** Aga siedzi, wzrok przed siebie.
- **NIGDY:** nie patrzy na Joannę; nie płacze; nikt drugi w kadrze.

### UJ20-08 — „Nie liczyłam.” (okno Joanny) — 4 s (w montażu 3 s)
- **Kadr:** zbliżenie Joanny jak UJ20-03 (od piersi), patrzy w PRAWO. Kamera statyczna. „EXACTLY ONE person”.
- **Start:** siedzi, patrzy na Agę.
- **Sekunda po sekundzie:** 0–1,3 patrzy na Agę; 1,50–2,50 **mówi** cicho, prosto, bez usprawiedliwiania się; brwi lekko
  ściągnięte (powaga, nie wina); 2,5–4,0 usta zamknięte, wzrok na Adze, cichy oddech.
- **Okno ust:** Joanna 1,50–2,50 (E01-S13-004, mowa netto 1,00 s; „one short line, mouth moves only about 1.0 s”). MP3 od
  1,27 s (plik ma 0,23 s ciszy na początku).
- **Koniec:** Joanna siedzi, patrzy w prawo.

### UJ20-09 — „Policz. I przygotuj drugie piętro — będziemy potrzebować miejsca.” (okno Agi) — 7 s (w montażu 6 s)
- **Kadr:** zbliżenie Agi, kąt jak UJ20-04 (od piersi; ten sam co -04, ale -07 był bliżej — nie trzy razy z rzędu ten sam).
  Kamera statyczna. „EXACTLY ONE person”.
- **Start:** siedzi, wzrok przed siebie, dłonie na kolanach (poza kadrem).
- **Sekunda po sekundzie:** 0–1,3 bez ruchu; ok. 1,2 głębszy wdech; 1,50–2,05 **„Policz.”** — przy tym słowie wzrok
  przesuwa się dalej w LEWO, na Joannę poza kadrem (pierwszy raz w scenie), głowa obraca się lekko w lewo, brwi
  opuszczone w skupieniu; 2,05–2,43 pauza, wzrok na Joannie, usta zamknięte; 2,43–3,72 **„I przygotuj drugie piętro”**,
  szczęka napięta; 3,72–3,86 krótka pauza (myślnik); 3,86–5,55 **„będziemy potrzebować miejsca.”** ciszej i niżej, wzrok
  odpływa z powrotem przed siebie, głowa wraca; 5,6–7,0 usta zamknięte, spokojny oddech.
- **Okno ust:** Aga 1,50–5,55 (E01-S13-005, mowa netto 4,05 s). MP3 od 1,50 s. Pauzy zmierzone w pliku: 0,55–0,93 s
  (0,38 s, po „Policz.”) i 2,22–2,36 s (0,14 s, myślnik); plan zakładał 0,5 s i 0,3 s — do odsłuchu (D2). W prompcie
  podać trzy części okna (1,50–2,05 / 2,43–3,72 / 3,86–5,55), usta zamknięte w pauzach.
- **Koniec:** Aga siedzi, wzrok przed siebie (NIE wstaje w tym klipie).
- **NIGDY:** nie podnosi głosu; nie wstaje; nie gestykuluje dłońmi; nikt drugi w kadrze.

### UJ20-10 — Aga wstaje i prostuje się (bez mowy) — 4 s — TRYB KLATEK
- **Kadr:** plan pełny FRONTALNIE (jak UJ20-02, ale szerzej i niżej — kamera na wysokości bioder): obie postacie od stóp
  do głów, trzy krzesła, z PRAWEJ zamknięte drzwi sali. Kamera STATYCZNA. „EXACTLY TWO people, each appears ONCE, nobody
  close to the camera”.
- **Metoda:** pierwsza klatka = ostatnia klatka UJ20-02 (obie siedzą; 0 USD, jeśli zaakceptowana) albo nowa z Seedream;
  ostatnia klatka (Seedream): Aga STOI ok. 0,4 m przed swoim krzesłem, wyprostowana, w profilu zwrócona w PRAWO (ku
  południowi), krzesło za nią na swoim miejscu; Joanna siedzi na środkowym krześle i patrzy w górę na Agę. Do akceptacji.
- **Start:** obie siedzą, dłonie na kolanach.
- **Sekunda po sekundzie:** 0–1,0 Aga siedzi: oddech się zacina, brwi unoszą się w środku, oczy zamykają się na ułamek
  sekundy, usta się napinają — chce się zatrzymać i nie pozwala sobie ([POD] L131); 1,0–1,6 kładzie obie dłonie na
  kolanach i pochyla się lekko do przodu; 1,6–2,6 wstaje jednym ruchem prosto w górę, stopy w miejscu, krzesło się NIE
  przesuwa; 2,6–3,2 prostuje plecy, ręce opadają wzdłuż ciała; 3,2–4,0 obraca się w miejscu o ćwierć obrotu w PRAWO
  (profil w prawo), szczęka napięta, oczy suche; NIE robi kroku. Joanna cały klip siedzi, wzrok idzie za Agą w górę, usta
  zamknięte.
- **Dźwięk:** szelest fartucha przy wstawaniu (moment z klatek, ok. 2,0 s); bez odgłosu przesuwanego krzesła.
- **Koniec:** = ostatnia klatka.
- **NIGDY:** Aga nie dotyka drzwi po prawej ani klamki; drzwi się nie otwierają; krzesło nie przesuwa się i nie przewraca;
  Joanna nie wstaje i nie łapie Agi za rękę; nikt nie mówi.
- **Kontrola:** co 0,25 s, wycinek na stopy Agi i nogi krzesła.

### UJ20-11 — Aga odchodzi korytarzem, nie odwraca się (bez mowy) — 7 s
- **Kadr:** plan ogólny od tyłu wzdłuż korytarza na POŁUDNIE (referencja `M06…widok_E` po przygotowaniu: świt, bez wózków,
  bez krzeseł w kadrze — sek. 5 pkt 2): drzwi sal po LEWEJ, okna po PRAWEJ, duże okno na końcu. Kamera STATYCZNA (bez jazdy
  za Agą — [NOTA] L14), na wysokości oczu. Krzesła i Joanna są za kamerą, poza kadrem. „EXACTLY ONE person in the corridor”.
- **Start:** Aga stoi tyłem do kamery ok. 2,5 m od niej, w lewej połowie kadru (przy ścianie z drzwiami), widoczna od stóp do
  głów, ręce wzdłuż ciała; stetoskop widoczny na karku.
- **Sekunda po sekundzie:** 0–0,5 stoi; 0,5–7,0 idzie równym krokiem, nie przyspiesza i nie zwalnia, środkiem korytarza
  (po wolnej podłodze, ok. 1 m od ściany z drzwiami) w głąb, od kamery, ku oknu na końcu; mija po lewej 2–3 ZAMKNIĘTE drzwi
  sal; plecy proste, ramiona opuszczone, głowa nieruchoma; ok. 7,0 jest ok. 12–15 m od kamery (ok. 1/6 wysokości kadru) —
  nie dochodzi do okna, nie skręca, NIE odwraca się; widoczna do ostatniej klatki.
- **Dźwięk:** równe kroki Agi oddalające się (cichnące z odległością) — jedyny wyraźny dźwięk ([DZW] L37), nałożone na
  zmierzone klatki stawiania stóp; tło jak UJ20-01. Do potwierdzenia (D3).
- **Koniec:** Aga mała w głębi, tyłem, wciąż idzie; korytarz poza nią pusty. Cięcie do WSTAWKI T-1 (CUT TO, [PRZ] L152–L154).
- **NIGDY:** Aga nie odwraca głowy ani nie ogląda się; nie wchodzi w żadne drzwi; żadne drzwi się nie otwierają; nikt nie
  pojawia się w korytarzu; Aga nie znika ani nie rozmywa się w ostatniej klatce.
- **Kontrola:** czy Aga jest jedna, stopy na podłodze, nie przechodzi przez ścianę; widoczna w ostatniej klatce (§3).

## 5. Przygotowanie przed generowaniem (tanie kroki, do zgody właściciela)

1. **Referencja frontalna ściany z krzesłami o świcie** (Seedream na bazie `M06…swit_pusty`, ok. 0,04 USD): kamera przy
   oknach, na wprost ściany wschodniej; trzy szare krzesła pod poręczą, z prawej zaraz za krzesłami zamknięte szare drzwi
   sali z wąską szybką (klamka po lewej krawędzi drzwi), pusta tabliczka bez liter; korytarz biegnie w lewo i w prawo;
   chłodne światło świtu padające od strony kamery (od okien); bez wózków, bez ludzi. Używana w UJ20-02, -06, -10 i jako
   tło zbliżeń -03/-04/-05/-07/-08/-09. Brak takiego widoku wśród istniejących (`widok_W` pokazuje ścianę z oknami).
2. **Widok na południe o świcie bez wózków i bez krzeseł** (Seedream na bazie `M06…widok_E`, ok. 0,04 USD): usunąć oba
   wózki zabiegowe i rząd krzeseł; światło świtu jak na `swit_pusty`; reszta bez zmian (drzwi po lewej, okna po prawej, okno
   na końcu). Dla UJ20-11.
3. **Klatki do trybu klatek:** UJ20-02 (2 obrazy: Aga sama / obie siedzą), UJ20-10 (1 obraz: Aga stoi zwrócona w prawo;
   pierwsza = ostatnia klatka UJ20-02), opcjonalnie UJ20-11 (1 obraz: Aga tyłem na starcie, = stan końcowy UJ20-10 z innej
   strony) — ok. 0,04 USD każdy, razem 3–4 obrazy, każdy do akceptacji.
4. **Odsłuchy (0 USD):** E01-S13-003 „Ilu mamy nowych od północy?” — 1,88 s, wyraźnie szybciej niż cel 2,8 s, przy
   „po długiej chwili” (D1); E01-S13-005 — pauzy 0,38 s i 0,14 s zamiast planowanych 0,5 s i 0,3 s (D2); E01-S13-002, -003,
   -005 zaczynają się mową od 0,00 s pliku — sprawdzić, czy pierwsza głoska nie jest ucięta.
5. **Brakujące referencje:** postacie — komplet (AGA_dzis34, JOANNA_40plus); lokacja — brak widoku frontalnego krzeseł i
   widoku na południe bez wózków (pkt 1–2).

## 6. Długości i koszt (Seedance 2.5 Flash 480p, ok. 0,0675 USD/s)

| Ujęcie | Plan (s) | Generować (s) | Koszt (USD) |
|---|---|---|---|
| UJ20-01 | 3 | 4 | 0,27 |
| UJ20-02 | 5 | 5 | 0,34 |
| UJ20-03 | 3 | 4 | 0,27 |
| UJ20-04 | 3 | 4 | 0,27 |
| UJ20-05 | 3 | 4 | 0,27 |
| UJ20-06 | 4 | 4 | 0,27 |
| UJ20-07 | 5 | 6 | 0,41 |
| UJ20-08 | 3 | 4 | 0,27 |
| UJ20-09 | 6 | 7 | 0,47 |
| UJ20-10 | 4 | 4 | 0,27 |
| UJ20-11 | 7 | 7 | 0,47 |
| **Razem wideo** | **46 s** | **53 s** | **ok. 3,58 USD** |
| Obrazy przygotowawcze (sek. 5) | — | 5–6 obrazów | ok. 0,20–0,24 USD |

Razem ze wszystkim: ok. 3,80 USD. Generowanie: po jednym ujęciu, każde pokazane osobno (§11), tylko na wyraźne polecenie z
kwotą.

### Decyzje i pytania do właściciela
- **D1** — E01-S13-003: odsłuch; czy zostaje (1,88 s), czy nagrać wolniej (cel ok. 2,8 s). Przy nowym nagraniu okno UJ20-07
  wydłuża się, klip 6 s wystarcza do mowy ok. 3,5 s.
- **D2** — E01-S13-005: czy krótsze pauzy (0,38 / 0,14 s) są akceptowalne.
- **D3** — kroki Agi w UJ20-11: zostawić wg [DZW] L37 („Tylko kroki.”) jako wyjątek od zasady „bez kroków przy spokojnym
  chodzie” (proponuję: zostawić).
- **D4** — napis `T−1`: tylko w montażu albo wcale (LK-09 planu); w obrazie nigdy.
- **D5** — UJ20-01 z kąta wzdłuż korytarza (Aga w 3/4) zamiast frontalnie (plan) — proponuję jak w tej karcie.

## 7. Kontrola każdego wygenerowanego ujęcia (zanim pokażę właścicielowi)

1. Cały klip od 0 s w pełnej rozdzielczości, co 0,25 s; przy chodzeniu, siadaniu i wstawaniu (UJ20-02, -10, -11)
   dodatkowo 10 kl./s na wycinku stóp i nóg krzeseł.
2. Stopy zawsze na podłodze; sylwetka nie nachodzi na krzesła, ścianę, drzwi; krzesła stoją w miejscu.
3. Liczba osób = tyle, ile w karcie; nikt nie jest zdublowany; strony kadru zgodne z osią (Aga z PRAWEJ, Joanna z LEWEJ;
   Aga odchodzi na południe).
4. Drzwi: wszystkie zamknięte w każdej klatce; żadne nie drgnie.
5. Usta: pomiar na wycinku ust co 0,1 s; plik audio przesuwany do ruchu ust (bez ponownego generowania); słuchająca ma
   usta zamknięte; oczy Agi suche (bez łez).
6. Rekwizyty zgodne z tabelą w sek. 3 (stetoskop, identyfikator bez tekstu, brak wózków) na początku i na końcu klipu.
7. Brak tekstu w kadrze (tabliczki, identyfikator, tabliczka nad drzwiami podwójnymi).
8. Po miksie: strumień audio i poziom > -60 dB; tło bez buczenia (pasmo < 200 Hz) i z przerwami ciszy (`silencedetect`).
