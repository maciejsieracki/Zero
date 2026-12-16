# E01 — Wstawka medialna T-10 (studio informacyjne): karty ujęć z rozpisaniem sekunda po sekundzie

> **ZERO-DOC-12/R1** · T−10 należy do odcinka 1 między S03 i S04. W razie rozbieżności pierwszeństwo mają [decyzje montażowe](../../../docs/produkcja/ODCINKI_01_02_MONTAZ.md) i [testy Q01–Q15](../../../docs/produkcja/QA_ODCINKI_01_02.md). Starsze zatwierdzenia dotyczą ówczesnych wersji.


Polecenie właściciela (2026-12-06): „tak dokładnie musisz opisywać wszystkie sceny na podstawie obecnych błędów […] sekundę po
sekundzie, co się ma dziać, co ktoś ma robić, jak ma otwierać, jak ma przechodzić, skąd ma wchodzić”.

Podstawa: plan `docs/produkcja/ujecia/UJ06_wstawka_t10.md` (sek. 2, 3A–3C, 3.4, 5, 6; kwestia K01a–K01c, kolejność, źródła),
okna ust i długości z realnego audio `docs/produkcja/wideo/E01_ujecia_dopasowane_do_audio.md` (sekcja „## UJ06_wstawka_t10”),
mowa netto `docs/produkcja/audio/E01_czasy_realne.json` (E01-W10-001), rejestr błędów
`INSTRUKCJA_unikanie_bledow_generowania_wideo.md` (§0, §3, §9, §11, §12, §14, dodatki ECHO-103), wzór `KARTY_UJEC_P1.md`.
Referencje obejrzane na planszach `/tmp/claude-0/plansze/UJ06_wstawka_t10_studio.jpg` i `..._prezenterka.jpg`.
Pauzy w pliku audio zmierzone lokalnie (`ffmpeg silencedetect`, -40 dB i -35 dB, bez kosztu). Ten plik niczego nie generuje
i nic nie kosztuje.

## 0. Co zmieniam względem planu UJ06 (i dlaczego — z rejestru błędów)

| Plan UJ06 | Zmiana | Błąd z rejestru, który to wymusza |
|---|---|---|
| 3.5: „navy blazer” (BEAT L10), „seated at a news desk” | strój z obrazów referencyjnych: ciemnobordowa (śliwkowo-brązowa) bluzka, nie marynarka; zgodne z SCEN L1144 „ta sama bluzka” (RZ-09/Q-06 dalej otwarte dla właściciela) | ECHO-103: opis stroju z obrazu referencyjnego, nie ze scenariusza |
| Prezenterka „siedzi” (3.5, A03), a na referencjach M08 NIE MA krzesła | krzesło prezenterki dodane najpierw na referencji (Seedream, sek. 5); w żadnym klipie nie wstaje ani nie siada | ECHO-103: „rekwizyt z akcji nie ma go na widoku miejsca”; S2-L (krzesło „dopowiadane” przez generator) |
| UJ6-01 „ekrany z logo kanału” | ściana wideo z referencji (niebieskie trójkąty), BEZ logo i tekstu; ident/logo tylko w montażu (Q-05) | AN3 R-45: generator psuje napisy; zakaz tekstu w obrazie |
| UJ6-04 pasek „WHO -- POSIEDZENIE KRYZYSOWE.” i zmieniające się nagłówki | w obrazie zero tekstu i paska; pasek i nagłówki tylko w montażu (moment pojawienia się: Q-03 otwarte) | AN3 R-45; §12 pkt 6 |
| UJ6-01 „kamera telewizyjna w tle” | kamera na statywie jest na `glowny` z LEWEJ na pierwszym planie (nie w tle) — zostaje jako przedmiot; w prompcie: nikt jej nie obsługuje | S2-I / ECHO-103: dopowiadanie osób; „EXACTLY ONE person” |
| UJ6-02 + UJ6-03: kwestia przechodzi przez cięcie; plik dopasowania dzieli nagranie na 10,50 s pliku | okna z pliku dopasowania przepisane dokładnie (wariant A), ale 10,50 s wypada w środku słowa „Skandynawii” (pauza zdaniowa zmierzona: 10,86–11,11 s pliku) → wariant B (cięcie w pauzie zdaniowej) do decyzji właściciela, zalecany | S2-D: okno ust z mowy NETTO, nie z mechanicznego podziału |
| UJ6-03: plik dopasowania „Generować 15 s” przy mowie 6,51 s | 10 s (wariant A) / 9 s (wariant B): bez 7,5 s zamkniętych ust w zbliżeniu, w czasie których generator „dopowiada” akcję | ECHO-103 (S2-A): generator sam dopowiada akcję; §0 pkt 1 (nie płacić za zbędne sekundy) |
| UJ6-03 zbliżenie po UJ6-02 planie średnim z tej samej kamery | zostaje oś kamery 1 (prezenterka mówi do obiektywu), ale plan zmienia się wyraźnie (od pasa → głowa i barki, ok. ×2,5); decyzja D3 | §3 („urwana klatka” przy samej zmianie odległości) — świadomy wyjątek do akceptacji |
| UJ6-04 „odwraca stronę, patrzy w inną kamerę” (BEAT 3; LK-07, Q-10 otwarte) | rozpisane z ręką i sekundami: najpierw kartka (prawa ręka), POTEM obrót głowy do kamery 2 — nie jednocześnie; kartki opisane w każdym prompcie | ECHO-103 (rekwizyty spoza referencji, scenografia sekunda po sekundzie) |
| Ambient „stukot klawiatury, wentylacja” (BEAT L14) | tylko daleki stukot klawiatury i cisza studia; BEZ wentylacji i buczenia; jingle tylko w montażu (Q-04) | S2: tło z buczeniem (< 200 Hz); PROD2 Z8 „bez muzyki w klipie” |
| Okna mowy | z pliku dopasowania (mowa netto), ≥ 1 s zapasu; żadnej akcji fizycznej w oknie mowy poza minimalną mimiką | S2-B, S2-C, S2-D |

## 1. Geografia miejsca (stała dla wszystkich ujęć)

**Studio informacyjne (M08).** Kierunki wg nazw widoków (widok_X = kamera patrzy na X). Ciemne studio, czarne ściany i
kratownica oświetleniowa; u góry trzy prostokątne panele światła (zimne białe). Na PÓŁNOCY duża ściana wideo (ekran LED):
niebieskie trójkąty z cienkimi białymi liniami, BEZ tekstu, logo i map (sprawdzone na wszystkich widokach — nie ma treści z
innego kraju, rejestr ECHO-103). Przed ścianą, w poprzek studia, długie biurko prezenterskie: biały blat, front granatowy w
srebrnej ramie (front zwrócony na POŁUDNIE, do kamery 1). Od strony ściany (strona prezenterki, `widok_S`) biurko ma wnęki
na nogi — biurko do siedzenia. **Krzesła na referencjach nie ma** (sek. 5, krok 1). Podłoga ciemnoszara, błyszcząca, kilka
kabli i płyta podłogowa. **Kamera studyjna na statywie** („kamera 2”): z przodu-z lewej (południowy zachód) biurka — na
`glowny` w lewym dolnym rogu kadru, na `widok_S` po prawej w głębi. **Drzwi:** na żadnym widoku nie ma drzwi; w sekwencji
nikt nie wchodzi ani nie wychodzi — w prompcie „no doors, nobody enters or leaves”.

**Kamery (inscenizacja):** kamera 1 = na wprost biurka od południa (`widok_N`), prezenterka mówi do jej obiektywu
(UJ6-02, UJ6-03). Kamera 2 = statyw z przodu-z lewej (kierunek jak `glowny`); z niej UJ6-04. Ujęcie ogólne UJ6-01 z
`glowny` (zza kamery 2, szerzej). Prezenterka patrzy na POŁUDNIE; z kierunku `glowny`/kamery 2 widać ją w 3/4 i patrzy w
PRAWO kadru (zgodnie z PROPOZYCJĄ 3A „wzrok w prawo kadru”).

**Oś akcji:** jedna osoba. Prezenterka zawsze siedzi na środku biurka; w UJ6-01 i UJ6-04 biurko i ona w środkowej/prawej
części kadru, ściana wideo za nią; w UJ6-02 i UJ6-03 centralnie, en face. Ta sama pozycja ma obowiązywać w T-1 (SCEN L1144).

**Barwa:** chłodne, profesjonalne światło studyjne („Chłodne, profesjonalne oświetlenie studyjne”, BEAT L12), granat i
błękit jak na referencjach, czysty kadr 16:9 (efekt „kadru telewizyjnego”, kompresja i pasek — w montażu, Q-09) — każdy prompt.

## 2. Postacie (opis stroju z obrazów referencyjnych, nie ze scenariusza)

| Postać | Referencje | Wygląd do promptu |
|---|---|---|
| Prezenterka (35–40) | `PREZENTERKA_35_40_glowny` (en face: UJ6-02, UJ6-03), `_3_4_prawo` (UJ6-01 i początek UJ6-04: patrzy w prawo kadru), `_3_4_lewo` nie używać; `_sylwetka` tylko kontrolnie | włosy kasztanowo-rude (ciemny miedziany brąz) do ramion, cieniowane, przedziałek z boku, rozpuszczone; piwnozielone oczy; ciemnobordowa (śliwkowo-brązowa) bluzka z wykładanym kołnierzem i dekoltem w szpic, długie rękawy lekko podwinięte; ciemnografitowe spodnie i czarne buty na niskim obcasie (pod biurkiem, niewidoczne); bez marynarki, bez biżuterii, bez mikrofonu i słuchawki (nie ma ich na referencji — nie dodawać) |
| Rekwizyty spoza referencji (w KAŻDYM prompcie) | — | kilka białych kartek A4 w równym stosie na środku blatu przed nią, druk nieczytelny (bez liter); krzesło prezenterki: ciemne, z oparciem, za biurkiem (po przygotowaniu referencji) |
| Rzecznik WHO | — | tylko wzmianka w kwestii; NIE pojawia się w kadrze |
| Ekipa / operator | — | nikogo; „EXACTLY ONE person in the whole studio” |

Głos: Audio 1 = `media/elevenlabs_historia/086_1795800183_jmSyFZaWKgFI9X7ASWP9.mp3` (E01-W10-001), „the presenter (voice of Audio 1)”.

## 3. Ciągłość rekwizytów (stan na początku i końcu każdego ujęcia)

| Rekwizyt / stan | UJ6-01 | UJ6-02 | UJ6-03 | UJ6-04 |
|---|---|---|---|---|
| Kartki A4 | stos na środku blatu; obie dłonie leżą na nim | stos; dłonie płasko na kartkach, bez ruchu | poza kadrem (zbliżenie), nikt ich nie rusza | start: stos; 1,0–2,2 s PRAWĄ ręką odwraca górną kartkę i kładzie ją zadrukiem w dół na LEWO od stosu; koniec: dwa stosiki, lewa dłoń na lewym |
| Krzesło prezenterki | siedzi na nim cały klip | siedzi | siedzi (krzesło poza kadrem) | siedzi |
| Dłonie | na kartkach | na kartkach | poza kadrem (ramiona nieruchome) | prawa: kartka 1,0–2,2 s, potem na blacie; lewa: na blacie |
| Wzrok | 0–1,5 s w kartki, od 1,5 s w kamerę 1 (poza kadrem, prawo kadru) | w obiektyw (kamera 1) | w obiektyw (kamera 1) | 0–2,4 s w prawo kadru (kamera 1), od 3,4 s w obiektyw (kamera 2) |
| Kamera 2 na statywie | w kadrze z lewej, nieruchoma, bez operatora | poza kadrem | poza kadrem | to z niej patrzymy (niewidoczna) |
| Ściana wideo | niebieskie trójkąty, bez tekstu, obraz się nie zmienia | j.w. (nieostra) | j.w. (nieostra) | j.w. |
| Drzwi | brak w kadrze; nikt nie wchodzi | brak | brak | brak |
| Pasek, ident, nagłówki | tylko montaż | tylko montaż | tylko montaż | tylko montaż (Q-03) |

## 4. Karty ujęć

Oznaczenia: **czas klipu** = sekundy od początku generowanego klipu (z zapasem przed mową, wycinanym w montażu). „Okno ust” =
jedyny czas, gdy prezenterka porusza ustami. Każdy prompt zawiera: barwę z sek. 1, opis postaci i rekwizytów z sek. 2,
„EXACTLY ONE person, she appears ONCE, nobody else in the studio, no camera operator”, „No cut inside the clip”, „no text, no
letters, no logos, no captions, no news ticker on screen”, „no music”, „she stays seated, never stands up”.

### UJ6-01 — studio, prezenterka przy biurku (bez mowy) — 4 s
- **Kadr:** plan ogólny studia (`M08…glowny` po dodaniu krzesła, sek. 5): kamera 2 na statywie w lewym dolnym rogu, biurko
  w środku-prawej części, ściana wideo za nim, trzy panele światła u góry. Kamera STATYCZNA. Prezenterka ok. 1/5 wysokości
  kadru (od pasa w górę nad blatem).
- **Start:** prezenterka już siedzi za środkiem biurka (nie wchodzi w kadr), plecami do ściany wideo, przodem na południe;
  w lekkim 3/4 (`_3_4_prawo`), obie dłonie na stosie kartek, wzrok w kartki.
- **Sekunda po sekundzie:** 0–1,5 patrzy w kartki, nieruchoma (lekki oddech); 1,5–2,5 unosi głowę i wzrok w stronę
  kamery 1 (poza kadrem, w prawo kadru), prostuje plecy; 2,5–4,0 siedzi nieruchomo, uprzejmy, neutralny wyraz twarzy,
  usta zamknięte — gotowa do czytania.
- **Okno ust:** brak (usta zamknięte cały klip).
- **Dźwięk:** tło studia: daleki, rzadki stukot klawiatury, poza tym cisza (BEZ wentylacji, szumu i buczenia — kontrola
  pasma < 200 Hz); jingle newsowy tylko jako warstwa montażu (Q-04). Wejście ze Sceny 4: CUT, ambient szpitala kończy się
  na ostatniej klatce Sceny 4 (PT-1 planu).
- **Koniec:** siedzi za środkiem biurka, dłonie na kartkach, wzrok w stronę kamery 1.
- **NIGDY:** nikt przy kamerze na statywie ani nigdzie indziej w studiu; kamera na statywie się nie rusza; ściana wideo nie
  pokazuje tekstu, logo, mapy ani twarzy; prezenterka nie wstaje, nie mówi, nie wchodzi w kadr.
- **Kontrola:** jedna osoba; krzesło widoczne/za nią i stałe; brak tekstu na ścianie wideo i biurku.

### UJ6-02 — „Światowa Organizacja Zdrowia… i Skandynawii.” (okno prezenterki, ciąg dalej) — 12 s
- **Kadr:** plan średni z kamery 1 (`M08…widok_N`), na wprost, prezenterka centralnie od pasa w górę, krawędź blatu i kartki
  na dole kadru, ściana wideo za nią lekko nieostra. Kamera STATYCZNA. Inny plan i kąt niż UJ6-01.
- **Start:** jak koniec UJ6-01 (siedzi, dłonie na kartkach), ale już patrzy prosto w obiektyw (`_glowny`).
- **Sekunda po sekundzie:** 0–1,3 patrzy w obiektyw, usta zamknięte, krótki wdech; 1,50–12,00 **mówi** spokojnie,
  rzeczowo, jak każdą wiadomość („zarządzany niepokój”: ani uśmiechu, ani grozy), głowa prawie nieruchoma, dłonie płasko na
  kartkach bez gestów; w środku dwie krótkie pauzy (ok. 5,97–6,31 i 6,80–7,39 — pauzy z pliku: 4,47–4,81 i 5,30–5,89 s) —
  usta przy nich na chwilę zamknięte; klip kończy się w trakcie mowy (zdanie przechodzi do UJ6-03).
- **Okno ust (wariant A, z pliku dopasowania — przepisane dokładnie):** PREZENTERKA W10-001 1.50–12.00 (ciąg dalej) = pierwsze
  10,50 s pliku. Uwaga: koniec okna wypada w środku słowa „Skandynawii”.
- **Okno ust (wariant B, zalecany, D1):** 1.00–11.86 (= plik 0,00–10,86, czyli całe K01a+K01b do pauzy zdaniowej), pauzy ok.
  5,47–5,81 i 6,30–6,89; 11,86–12,00 usta zamknięte. Cięcie do UJ6-03 w pauzie zdaniowej (plik 10,86–11,11 s).
- **Dźwięk:** głos (Audio 1), tło jak UJ6-01; brak SFX.
- **Koniec:** siedzi centralnie, patrzy w obiektyw, dłonie na kartkach (A: usta w ruchu; B: usta zamknięte).
- **NIGDY:** nie gestykuluje, nie dotyka twarzy ani włosów, nie przekłada kartek; nikt drugi w kadrze; brak paska i napisów.

### UJ6-03 — „Rzecznik WHO zapewnił…” (okno prezenterki) — 10 s (zamiast 15; wariant B: 9 s)
- **Kadr:** zbliżenie z kamery 1 (głowa i barki, twarz ok. 1/2 wysokości kadru), na wprost, tło: nieostra niebieska ściana
  wideo. Kamera STATYCZNA, bez najazdu. Kartki i dłonie poza kadrem. Zmiana planu wobec UJ6-02 wyraźna (D3).
- **Start:** patrzy w obiektyw, wyraz twarzy taki sam jak na końcu UJ6-02 („bez zmiany wyrazu twarzy”, BEAT 2).
- **Sekunda po sekundzie:** 0–0,9 patrzy w obiektyw, usta zamknięte (zapas wycinany w montażu); 1,00–7,51 **mówi**
  dalej tym samym spokojnym tonem, bez zmiany wyrazu twarzy, głowa nieruchoma; 7,6–8,6 jedno lekkie, powolne kiwnięcie
  głową (koniec informacji, BEAT 2), usta zamknięte; 8,6–10,0 patrzy w obiektyw, nieruchoma, usta zamknięte.
- **Okno ust (wariant A, z pliku dopasowania — przepisane dokładnie):** PREZENTERKA W10-001 1.00–7.51 (= plik 10,50–17,01;
  w pliku od 16,79 s jest już cisza, więc usta realnie zamkną się ok. 7,29).
- **Okno ust (wariant B, zalecany, D1):** 1.00–6.68 (= plik 11,11–16,79, samo K01c „Rzecznik WHO … niepokoju.”, 5,68 s);
  kiwnięcie 6,8–7,8; 7,8–9,0 patrzy, usta zamknięte → klip 9 s.
- **Dźwięk:** głos (Audio 1, dalszy ciąg tego samego pliku — bez nowego startu linii), tło jak UJ6-01.
- **Koniec:** zbliżenie, patrzy w obiektyw kamery 1, usta zamknięte, głowa po kiwnięciu z powrotem prosto.
- **NIGDY:** nie uśmiecha się, nie marszczy brwi; nie odwraca wzroku; kamera się nie zbliża; brak tekstu.

### UJ6-04 — przechodzi do następnego tematu: odwraca kartkę, patrzy w kamerę 2 (bez mowy) — 5 s
- **Kadr:** plan średni z kamery 2 (z przodu-z lewej, ok. 40° od osi biurka; kierunek jak `M08…glowny`, ale bliżej i bez
  statywu w kadrze): prezenterka od pasa w górę w środkowej części kadru, przed nią blat z kartkami, za nią ściana wideo
  biegnąca w prawo w głąb. Kamera STATYCZNA. Inny kąt niż UJ6-03 (ok. 40°) i inny plan.
- **Start:** siedzi, w 3/4 (`_3_4_prawo`), wzrok w PRAWO kadru (na kamerę 1 poza kadrem) — ta sama chwila co koniec UJ6-03,
  widziana z boku; dłonie na stosie kartek.
- **Sekunda po sekundzie:** 0–1,0 nieruchoma, patrzy w prawo kadru, usta zamknięte; 1,0–2,2 PRAWĄ ręką chwyta górną kartkę
  za prawy górny róg, odwraca ją i kładzie zadrukiem w dół na LEWO od stosu; lewa dłoń spoczywa płasko na blacie;
  2,2–2,4 prawa dłoń wraca na blat; 2,4–3,4 spokojnie obraca głowę i barki w lewo (ku obiektywowi), aż patrzy prosto w
  obiektyw kamery 2 (en face, `_glowny`); 3,4–5,0 patrzy w obiektyw, spokojna, „normalność” — lekko łagodniejszy wyraz,
  usta ZAMKNIĘTE (w SCEN nie ma kwestii: RZ-08, Q-08).
- **Okno ust:** brak.
- **Dźwięk:** szelest odwracanej kartki — jeden efekt na zmierzony moment z klatek (ok. 1,3–2,0 s); tło jak UJ6-01; jingle,
  pasek „WHO -- POSIEDZENIE KRYZYSOWE.” i nagłówki (gospodarka, wybory lokalne w Austrii) — tylko montaż. Wyjście: CUT na
  pierwszą klatkę Sceny 5, ambient studia kończy się na ostatniej klatce (PT-2 planu).
- **Koniec:** siedzi, patrzy w obiektyw kamery 2, dwa stosiki kartek, dłonie na blacie.
- **NIGDY:** nie odwraca kartki i głowy jednocześnie; nie bierze kartek do rąk w górę, nie wstaje; nie mówi; nikt nie
  wchodzi; ściana wideo nie zmienia obrazu; brak tekstu na kartkach i w kadrze.
- **Kontrola:** dłonie (5 palców, kartka nie przenika przez blat ani dłoń), kartka ląduje na lewo i zostaje.

## 5. Przygotowanie przed generowaniem (tanie kroki, do zgody właściciela)

1. **Referencja studia z krzesłem** (Seedream na bazie `M08…glowny` i `M08…widok_N`, 2 obrazy, ok. 0,08 USD): ciemne krzesło
   z oparciem za środkiem biurka, reszta studia bez zmian (ściana wideo bez tekstu, statyw w tym samym miejscu). Jeśli
   właściciel woli prezenterkę STOJĄCĄ (D2) — krok odpada, a w kartach „siedzi” → „stoi za biurkiem”.
2. **Klatki startowe** (Seedream, ok. 0,04 USD każda, do akceptacji): UJ6-01 (prezenterka siedzi, kartki na blacie, kadr
   `glowny`) oraz UJ6-04 (plan średni z kamery 2, ten sam strój i kartki). Tryb klatek nie jest konieczny (nikt nie chodzi),
   ale pierwsza klatka przypina krzesło, kartki i strój.
3. **Odsłuch E01-W10-001** (17,01 s): 32 słowa w 17,01 s = 1,88 słowa/s przy celu 12,8 s (+4,21 s) — czy tempo czytania
   serwisu jest akceptowalne; plik dopasowania podaje mowę 0,00–17,01 (bez wykrytych granic), pomiar lokalny: pauzy 4,47–4,81,
   5,30–5,89, 10,86–11,11 s, cisza końcowa 16,79–17,01 s — potwierdzić uchem, że 10,86–11,11 to pauza po „Skandynawii.”.
4. **Brakujące referencje:** lokacja i postać są (M08, PREZENTERKA_35_40); brak tylko krzesła (krok 1) — kartki opisywane
   w promptach.

Razem obrazy: 4 × ok. 0,04 = ok. 0,16 USD (2 obrazy = 0,08 USD przy wariancie „stoi”).

## 6. Długości i koszt (Seedance 2.5 Flash 480p, ok. 0,0675 USD/s)

| Ujęcie | Plik dopasowania (s) | Karta, wariant A (s) | Koszt A (USD) | Wariant B (s) | Koszt B (USD) |
|---|---|---|---|---|---|
| UJ6-01 | 4 | 4 | 0,27 | 4 | 0,27 |
| UJ6-02 | 12 | 12 | 0,81 | 12 | 0,81 |
| UJ6-03 | 15 | 10 | 0,68 | 9 | 0,61 |
| UJ6-04 | 5 | 5 | 0,34 | 5 | 0,34 |
| **Razem wideo** | **36 s (ok. 2,43 USD)** | **31 s** | **ok. 2,09 USD** | **30 s** | **ok. 2,03 USD** |
| Obrazy przygotowawcze (sek. 5) | | 2–4 obrazy | ok. 0,08–0,16 USD | 2–4 obrazy | ok. 0,08–0,16 USD |

Generowanie: po jednym ujęciu, każde pokazane osobno (§11), tylko na wyraźne polecenie z kwotą.

**Decyzje dla właściciela:** D1 — podział kwestii: A (okna z pliku dopasowania, cięcie w środku „Skandynawii”) czy B
(cięcie w pauzie zdaniowej, zalecane). D2 — prezenterka siedzi (krzesło dodane na referencji) czy stoi za biurkiem.
D3 — UJ6-02 → UJ6-03 z tej samej osi kamery 1 (konwencja serwisu, mówi do obiektywu) mimo §3; jeśli po teście cięcie
wygląda jak skok, zbliżenie z kamery 2 bez patrzenia w obiektyw. Otwarte z planu bez zmian: Q-03 (pasek), Q-04 (jingle),
Q-05 (logo), Q-06 (strój — tu z referencji), Q-08, Q-09, Q-10.

## 7. Kontrola każdego wygenerowanego ujęcia (zanim pokażę właścicielowi)

1. Cały klip od 0 s w pełnej rozdzielczości, co 0,25 s; w UJ6-04 dodatkowo 10 kl./s na wycinku dłoni i kartki.
2. Prezenterka siedzi cały czas; sylwetka nie nachodzi na biurko; krzesło nie znika i nie zmienia miejsca.
3. Liczba osób = 1 (także przy kamerze na statywie i w głębi studia); nikt nie jest zdublowany; strój i włosy jak na referencji.
4. Drzwi: brak w kadrze, nikt nie wchodzi; ściana wideo bez tekstu/logo; brak napisów na kartkach i biurku.
5. Usta: pomiar na wycinku ust co 0,1 s; plik audio przesuwany do ruchu ust (bez ponownego generowania); w UJ6-01 i UJ6-04
   usta zamknięte cały klip; szelest kartki na zmierzonej klatce.
6. Rekwizyty zgodne z tabelą w sek. 3 na początku i na końcu klipu (stos kartek; po UJ6-04 dwa stosiki).
7. Po miksie: strumień audio i poziom > -60 dB; tło bez buczenia (pasmo < 200 Hz); jingle tylko z montażu.
