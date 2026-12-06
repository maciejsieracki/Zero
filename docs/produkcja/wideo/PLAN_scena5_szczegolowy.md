# E01 — Scena 5 (Centrum PSE, popołudnie, T minus 9 dni): plan szczegółowy przed generowaniem

Polecenie właściciela (2026-12-06, po zamknięciu sceny 4): „przygotuj cały plan bardzo szczegółowo kolejnej sceny,
z uwzględnieniem różnych błędów […] sprawdź listę dotychczasowych błędów i typów błędów, żeby się nie powielały […]
trzeba bardzo szczegółowo mówić kreatorowi, którą ręką otwiera, jak wchodzi, wszystko mega szczegółowo”.

Ten plik **zastępuje w części wykonawczej** `KARTY_UJEC_scena5.md` (kwestie, kolejność i dramaturgia zostają stamtąd).
Niczego nie generuje i nic nie kosztuje. Plan z góry: `media/scena5/plansze/S5_plan_stanowiska_kamery.jpg`.

Uwaga o kolejności odcinka: w scenariuszu między sceną 4 a sceną 5 jest **Wstawka T-10** (serwis TV, WHO, karta
`KARTY_UJEC_wstawka_T10.md`). Pytanie A/B/C na końcu (sek. 10).

---

## 1. Przegląd dotychczasowych błędów → jak zapobiegamy w scenie 5

Przejrzane: INSTRUKCJA §0–§18 (rejestr scen 0–1, dodatki ECHO-103 ze sceny 2, §15–§18 ze sceny 4), DECYZJE_karty_ujec,
odrzucone klipy scen 2 i 4.

| # | Typ błędu (gdzie wystąpił) | Czy grozi w scenie 5 | Zapobieganie w tej scenie |
|---|---|---|---|
| B1 | Drzwi: zła strona klamki, zawias odwrócony, drzwi „przesuwne”, drzwi zamykają się same (S4 UJ5-15 v1–v5, 15a, 16 v1) | tak — szklane drzwi sali są w kadrze UJ7-01 | nikt nie dotyka drzwi; w KAŻDYM prompcie z drzwiami w kadrze: „the glass door stays CLOSED and still the whole clip, nobody touches it, nobody enters or leaves”; w ujęciach bliskich drzwi nie ma w kadrze |
| B2 | Ręka niezdefiniowana → generator dobiera rękę sam, ruch nienaturalny (S4 drzwi, S2-C plecak w złej kolejności) | **tak — główne ryzyko tej sceny** (słuchawki, 2 telefony, klawiatura, kieszeń) | dla KAŻDEJ sekundy podane położenie OBU rąk (prawa i lewa osobno), także „lewa ręka leży na kolanie, nie rusza się”; ręka zawsze ta po stronie przedmiotu (rzecz z lewej bierze lewa ręka) — sek. 4 |
| B3 | Nienaturalny chwyt (S4 klamka podparta od spodu) | tak — telefon przy uchu, zdejmowanie słuchawek | gotowe opisy chwytów w sek. 4 (wzorce W1–W7), wklejane do promptów słowo w słowo |
| B4 | Przedmioty znikają między ujęciami (S4 krzesło przy wezgłowiu; S2 plecak, kubek) | tak — słuchawki, telefon służbowy, telefon prywatny, telefon stacjonarny, krzesło | tabela ciągłości (sek. 5) ze stanem na początku i końcu każdego ujęcia; w każdej klatce startowej wszystkie przedmioty, które powinny być w kadrze; zakaz plecaka i kubka (nie ma ich w tej scenie, więc nie mogą się pojawić) |
| B5 | Plansza/klatka bez osoby, która ma być (S4 puste łóżko v2) | tak | każda klatka startowa sprawdzana listą: Marta jest, ma właściwe rekwizyty, właściwą ręką, właściwe ucho, słuchawki na głowie lub na blacie zgodnie z tabelą |
| B6 | Druga postać wchodzi / duplikat osoby (S4 UJ5-15b drugi lekarz; S2-I drugi Tomek z ramienia) | tak — statyści w UJ7-01, operatorzy w tle | „EXACTLY ONE person in the foreground (Marta), she appears ONCE”; w ujęciach bliskich: „nobody else in the frame, the background is empty and out of focus”; w UJ7-01 dokładnie 2 statystów, siedzą przez cały klip, nie wstają, nie podobni do Marty; zero ujęć zza ramienia |
| B7 | Zdublowane części ciała (S4 UJ5-08: dwie głowy) | tak — dłonie przy telefonach | kontrola: liczba głów, rąk i dłoni w pełnej klatce na początku, w środku i na końcu; w insertach z góry „exactly two hands belonging to one woman, both from the bottom edge” |
| B8 | Szum łańcucha „ostatnia klatka → pierwsza klatka” (S4 §17, 5 ogniw) | tak, gdyby łączyć 14 klipów | **zero łańcuchów**: każde ujęcie ma własną czystą klatkę startową z Seedream (sek. 6); ciągłość pilnowana tabelą, nie kopiowaniem klatki |
| B9 | Ten sam kadr po cięciu = „urwana klatka” (sceny 0–1, §3) | tak — dużo zbliżeń jednej osoby | 6 ustawień kamery K1–K6, sąsiednie ujęcia nigdy z tego samego ustawienia (sek. 3) |
| B10 | Zmiana planu w klipie → generator robi przenikanie (S2-H) | niski | jeden klip = jeden plan, kamera statyczna (wyjątek: bardzo wolny odjazd w UJ7-15 — proponuję zrezygnować, sek. 9) |
| B11 | Mowa za wcześnie po starcie / spóźniona po akcji (S2-B, S2-C) | tak | 1 s zapasu przed każdą kwestią; ŻADNEJ akcji rąk przed oknem mowy ani w jego trakcie; akcje dopiero po mowie |
| B12 | Okno ust z długości pliku zamiast mowy netto (S2-D) | tak | okna z mowy netto `E01_czasy_realne.json` (sek. 7), przy krótkich: „one short line, mouth moves only about X s” |
| B13 | Usta ruszają się pod cudzy głos | **tak** — 4 klipy z głosem Marcina/Karoliny | do generatora NIE podajemy ich nagrań; w prompcie: „she is only listening, her lips stay closed and still the whole clip, she does not talk”; kontrola ust co 0,1 s |
| B14 | Głos przypisany złej osobie (ECHO-103) | niski (mówi tylko Marta) | „Marta (voice of Audio 1)”, Marta = Image 1 |
| B15 | Przerwy w dialogu > 1 s bez powodu (S4, decyzja właściciela) | tak | rozpisane cięcia montażowe z przerwami ≤ 1 s (sek. 7); dłuższe tylko: akcja słuchawki+telefon i cisza 3 s ze scenariusza |
| B16 | Strój ze scenariusza zamiast z referencji (S2) | tak („marynarka” w BEAT) | strój z `MARTA_38_*`: ciemnografitowa kurtka na zamek ze stójką, BEZ widocznych kieszeni (sprawdzone na `MARTA_38_glowny`) — dlatego zmieniam „chowa telefon do kieszeni kurtki” (sek. 9, decyzja D3) |
| B17 | Mapa innego kraju na referencji (S2-A, mapa Japonii) | tak | tylko `M02_PSE_SALA_PL_*`; mapa zielona, Polska; nigdy `_mapa_pomaranczowa`, `_mapa_czerwona`, ani M02 bez „PL” |
| B18 | Postać przechodzi przez meble (S2-L v1, v2) | niski (Marta siedzi) | obrót krzesła w miejscu, kółka nie jeżdżą; „her knees and the chair never pass through the desk” |
| B19 | Tekst na ekranach psuje generator (P1) | tak — telefon, monitory, SMS | brak czytelnego tekstu w obrazie; „Karolina” i ewentualny SMS tylko nakładką w montażu |
| B20 | Tło z buczeniem, głos „z pudełka” (S2) | tak | tło sali ze sc. 2 po poprawce (bez buczenia), kontrola `lowpass/highpass 200`; głos z radia/telefonu zawężony pasmowo, bez pogłosu |
| B21 | Plik po miksie bez audio (S2-D) | tak | `ffprobe` + `volumedetect` po każdym miksie |
| B22 | Moja kontrola przepuściła błąd (S2-L v2, S4 UJ5-08, S4 pomyłka stron klamki) | tak | kontrola co 0,25 s CAŁEGO klipu w pełnej rozdzielczości + wycinki dłoni 10 kl./s; przed pokazaniem właścicielowi opis słowny tego, co widać, w kategoriach z tabeli „ręka/ucho/przedmiot” |
| B24 | Pusta sala przy gwarze biura (uwaga właściciela do planu sceny 5, 2026-12-06: „za mało ludzi przy biurkach […] praktycznie wszystko powinno być zajęte […] normalny biurowy harmider”) | tak | sala prawie pełna (ok. 90% stanowisk zajętych) w każdym ujęciu, w którym widać tło; tło dźwiękowe = gwar rozmów, klawiatury, kliknięcia. Ryzyka tłumu (B6, B7, B18) opisane w sek. 2a |
| B23 | Mylenie stron (moje: „klamka po lewej/prawej”) | tak — prawa/lewa Marty vs kadru | w tym pliku ZAWSZE piszę „jej prawa ręka” (strona ciała Marty) albo „prawa krawędź kadru” (strona obrazu) — nigdy samo „po prawej” |

### 1a. Co w starej karcie `KARTY_UJEC_scena5.md` było opisane za słabo lub błędnie

| # | Było | Problem | Teraz |
|---|---|---|---|
| S1 | Stanowisko „drugi rząd, prawa połowa sali” | niezgodne ze sceną 2: Marta siedzi w rzędzie najbliżej szklanych drzwi, w części od strony okien (S2-L v3) | stanowisko = to z S2-L v3 (plan z góry) |
| S2 | „telefon w PRAWEJ ręce przy PRAWYM uchu” | bez chwytu — generator może trzymać telefon płasko, palcami na ekranie, łokciem w górę | wzorzec chwytu W2 |
| S3 | „oboma rękami zdejmuje słuchawki” | nie wiadomo, za co chwyta, w którą stronę unosi, gdzie kładzie, czym; ręce wychodzą z kadru | wzorzec W1 + słuchawki odkłada LEWA ręka na blat z lewej (widoczne w UJ7-04) |
| S4 | UJ7-14: prawa ręka sięga po prywatny telefon leżący z LEWEJ | ręka krzyżuje się nad klawiaturą — nienaturalne (ta sama klasa błędu co klamka) | prawa odkłada służbowy (po prawej), LEWA bierze prywatny (po lewej) |
| S5 | „chowa telefon do prawej kieszeni kurtki” | kurtka z referencji NIE ma widocznych kieszeni → telefon „zniknie” w materiale | decyzja D3: kładzie telefon ekranem w dół na dawne miejsce (proponuję) albo kieszeń spodni |
| S6 | Obrót krzesła „o ok. 30° od monitorów, ku kamerze” | brak kierunku względem ciała, brak informacji, co robią stopy i kółka | „rotates the swivel seat about 30 degrees to HER LEFT; the chair base and wheels stay in place; her feet stay on the floor; she does not stand up” |
| S7 | UJ7-01 „2–3 operatorów” | liczba „2–3” = generator dokłada ludzi | dokładnie 2, z miejscami |
| S8 | Lewa ręka w większości ujęć nieopisana | wolna ręka „improwizuje” (drapie się, dotyka twarzy, sięga po telefon) | położenie lewej ręki w każdej sekundzie |
| S9 | Ciągłość przez „Start: jak koniec poprzedniego” | w scenie 4 skończyło się szumem łańcucha | klatki startowe czyste, stan z tabeli |
| S10 | Długości klipów z planu (02: 12 s, 06: 7 s, 07: 5 s, 08: 10 s, 11: 9 s) | sekundy, które i tak wypadną w montażu przy przerwach ≤ 1 s | długości przeliczone z montażu (sek. 7, oszczędność ok. 0,34 USD); UJ7-14 wydłużone do 6 s (więcej czynności) |
| S11 | Plecak, kubek — nie wspomniane | w sc. 2 były na stanowisku; generator może je „przypomnieć” z referencji | jawny zakaz: „no backpack, no cup on the desk” |
| S12 | Plansze ujęć | nie było | każde ujęcie: klatka startowa + opis sekundowy (zasada ze sc. 4) do akceptacji |

---

## 2. Geografia (stała)

Sala M02 PL (referencje `M02_PSE_SALA_PL_popoludnie` dla UJ7-01, `M02_PSE_SALA_PL_widok_E` dla tła ujęć bliskich).
- **Telebim** z zieloną mapą Polski na ścianie czołowej (północ). **Okna** na całej ścianie wschodniej (z prawej, gdy patrzy
  się na telebim), popołudniowe ciepłe słońce, smugi na podłodze. **Szklane drzwi** w ścianie południowej, w rogu przy oknach
  (pierwszy plan z prawej w `popoludnie`), ZAMKNIĘTE przez całą scenę.
- **Stanowisko Marty** — to samo co w S2-L v3: rząd biurek najbliższy szklanym drzwiom, część rzędu od strony okien. Marta
  siedzi twarzą do telebimu (na północ). Na jej biurku, patrząc jej oczami:
  - dwa monitory (lewy i prawy), bez czytelnych liter;
  - klawiatura na środku, mysz po prawej stronie klawiatury;
  - **smartfon służbowy** (czarny, gładki, bez etui) po PRAWEJ stronie klawiatury, za myszą, ekranem do góry, ciemny;
  - **smartfon prywatny** (jasne beżowe etui) po LEWEJ stronie klawiatury, ekranem w dół;
  - **telefon stacjonarny** (szary, z słuchawką na widełkach) w LEWYM tylnym rogu biurka, z lewej od lewego monitora (jak w S2-L v3) — nie dzwoni, nikt go
    nie dotyka przez całą scenę;
  - brak plecaka, kubka, papierów.
- Krzesło: czarne obrotowe na kółkach, z podłokietnikami. Marta siedzi na końcu rzędu od strony okien (z jej prawej nie ma
  już stanowiska). Stanowisko bezpośrednio z JEJ LEWEJ jest wolne, krzesło wsunięte pod biurko — to miejsce na kamerę K2–K5
  (decyzja D7); dalsze stanowiska tego rzędu są zajęte.
### 2a. Sala pełna ludzi (uwaga właściciela, 2026-12-06)
Przed epidemią to normalnie działające centrum: **prawie wszystkie stanowiska zajęte** (ok. 25–30 operatorów w kadrze
ogólnym; wolne tylko pojedyncze krzesła, w tym to z lewej strony Marty). Zasady, żeby tłum nie wywołał starych błędów:
- operatorzy SIEDZĄ przy swoich biurkach przez cały klip: piszą, klikają myszą, patrzą w monitory, niektórzy mówią do
  zestawów słuchawkowych, ktoś obraca głowę do sąsiada; NIKT nie wstaje, nie chodzi, nie przechodzi przed kamerą, nie podchodzi
  do Marty, nie patrzy w kamerę ani na Martę (B6, B18);
- nikt w tle nie wygląda jak Marta: brak kobiet z ciemnym niskim kokiem w ciemnografitowej kurtce; operatorzy w jasnych
  koszulach, swetrach w różnych kolorach, różne fryzury, kobiety i mężczyźni (B6, duplikat);
- w ujęciach bliskich (K2–K5) tłum jest w tle nieostry, mały, za Martą i z lewej, przy końcach rzędów pod oknami; nikt bliżej
  niż ok. 3 m od kamery, nikt na pierwszym planie (B6: „no shoulder or head in the foreground”);
- w insertach z góry (K6) widać tylko blat Marty — żadnych cudzych rąk;
- dźwięk: gwar sali przez całą scenę — niewyraźne rozmowy (bez słów do zrozumienia), stukot klawiatur, kliknięcia myszy,
  odległe krótkie sygnały konsol; BEZ dzwonków innych telefonów (żeby nie mylić z wibracją telefonu Marty) i BEZ buczenia;
  pod kwestiami gwar ściszany o ok. 6–8 dB; podczas „3 s ciszy” (UJ7-09/10) gwar zostaje, ale ciszej — cisza dotyczy
  rozmowy Marty, nie sali (do akceptacji, D8).

- **Oś akcji:** kamera (K2–K5) stoi po LEWEJ stronie Marty (od strony głębi sali), patrzy w stronę okien. Dlatego:
  Marta w PRAWEJ połowie kadru, patrzy w LEWO kadru (na monitory/telebim); tło za nią = jasne okna, nieostre. Jej prawe ucho
  i prawa ręka są po stronie DALSZEJ od kamery (telefon nie zasłania ust). Kamera nigdy nie przechodzi na prawą stronę Marty.
- Od UJ7-06 do UJ7-14 Marta siedzi obrócona o ok. 30° w swoje LEWO (bardziej ku kamerze). W UJ7-15 wraca obrotem w swoje
  PRAWO, przodem do monitorów.

## 3. Ustawienia kamery (plan z góry: `media/scena5/plansze/S5_plan_stanowiska_kamery.jpg`)

| Ustawienie | Gdzie | Plan | Ujęcia |
|---|---|---|---|
| K1 | przy szklanych drzwiach, wysokość stojącego człowieka | ogólny sali, Marta od tyłu w 3/4 | UJ7-01 |
| K2 | po lewej stronie Marty, ok. 2,5 m, wysokość jej oczu | średni (od pasa, widać biurko) | UJ7-02, UJ7-15 |
| K3 | j.w., ok. 1,5 m | zbliżony (od piersi) | UJ7-03, -06, -08, -11 |
| K4 | j.w., ok. 1 m, lekko z dołu | zbliżenie (od ramion) | UJ7-05, -12 |
| K5 | z przodu-lewej, ok. 0,8 m (po obrocie krzesła prawie en face) | duże zbliżenie twarzy | UJ7-07, -09/10; UJ7-13 ten sam kąt, ale plan średni z góry |
| K6 | nad biurkiem, prawie pionowo w dół; góra kadru = monitory, dół kadru = krawędź blatu od strony Marty | detal blatu | UJ7-04, UJ7-14 |

Kolejność ustawień: K1 → K2 → K3 → K6 → K4 → K3 → K5 → K3 → K5 → K3 → K4 → K5(wyżej) → K6 → K2 — nigdy to samo ustawienie
dwa razy z rzędu (B9).

## 4. Wzorce ruchów i chwytów (wklejane do promptów słowo w słowo)

- **W1 — zdjęcie słuchawek (UJ7-03):** „She lifts both hands to her head: her RIGHT hand holds the RIGHT ear cup, her LEFT
  hand holds the LEFT ear cup, fingers on the outside of each cup. She lifts the headset straight UP off her head (not
  forward, not backward), her hair bun stays untouched. Then she lowers the headset in front of her chest, transfers it to
  her LEFT hand only, and her LEFT hand puts it down on the desk to the LEFT of the keyboard. The headset never disappears,
  it is always visible in a hand or on the desk.”
- **W2 — telefon przy uchu (UJ7-05…UJ7-12):** „She holds the black phone in her RIGHT hand against her RIGHT ear: the phone
  is upright, its screen faces her cheek, her four fingers are wrapped around the BACK of the phone, her thumb on the front
  edge near the bottom; her right elbow is down, close to her body. The phone is on the far side of her face from the
  camera; her mouth and the near cheek are fully visible.”
- **W3 — podniesienie telefonu z blatu (UJ7-04):** „Her RIGHT hand comes in from the bottom-right edge, the palm over the
  phone, the thumb on its near long edge and the fingers on its far long edge; she picks it up by its sides (she does not
  touch the screen), lifts it upright and carries it up and out of the top-right of the frame.”
- **W4 — rozłączenie (UJ7-12):** „She lowers the phone from her ear with her RIGHT hand to chest height, screen turned
  toward her face (the camera does not see the screen), and taps the screen once with her RIGHT thumb. The phone stays in
  her right hand.”
- **W5 — odłożenie służbowego i wzięcie prywatnego (UJ7-14):** „Her RIGHT hand lays the black phone face DOWN on the desk,
  right of the keyboard, in its old place, and releases it. At the same time her LEFT hand comes in from the bottom-left
  edge, picks up the beige-cased phone from the left of the keyboard by its sides and turns it face up. Then she holds it
  with BOTH hands above the desk, thumbs on the screen.”
- **W6 — pisanie SMS (UJ7-14):** „She types with both thumbs, slowly, the phone held in both hands at a slight angle, the
  screen is a soft blur, no readable letters.”
- **W7 — obrót krzesła (UJ7-06 i UJ7-15):** „Seated, she rotates the swivel seat about 30 degrees to HER LEFT [UJ7-15:
  back to HER RIGHT, to face the monitors]. The chair base and wheels stay exactly in place, her feet stay on the floor,
  she does not stand up, the chair does not roll, her knees never pass through the desk.”
- **Lewa ręka, gdy nic nie robi:** „her LEFT hand rests still on her left thigh” (od UJ7-05 do UJ7-13; przed telefonem —
  na blacie obok klawiatury).

## 5. Tabela ciągłości (stan NA POCZĄTKU → NA KOŃCU ujęcia)

| Ujęcie | Słuchawki | Służbowy (czarny) | Prywatny (beżowy) | Prawa ręka | Lewa ręka | Krzesło |
|---|---|---|---|---|---|---|
| UJ7-01 | na głowie → na głowie | blat, ekranem w górę, ciemny | blat z lewej, ekranem w dół | na myszy | na blacie z lewej od klawiatury | przodem do monitorów |
| UJ7-02 | na głowie | j.w. | j.w. | mysz → klawiatura | blat → klawiatura | j.w. |
| UJ7-03 | na głowie → na blacie z lewej od klawiatury | j.w. (poza kadrem) | j.w. (poza kadrem) | klawiatura → przycisk na słuchawce → muszla → na blacie | klawiatura → muszla → odkłada słuchawki → na blacie | j.w. |
| UJ7-04 | leżą na blacie z lewej | wibruje, ekran świeci → w prawej ręce, wyniesiony z kadru | leży, ekranem w dół | wchodzi i bierze telefon (W3) | poza kadrem | — |
| UJ7-05 | blat (poza kadrem) | przy prawym uchu (W2) | blat (poza kadrem) | trzyma telefon | na lewym udzie | przodem do monitorów |
| UJ7-06 | j.w. | j.w. | j.w. | j.w. | blat → na lewym udzie | obrót 30° w JEJ lewo |
| UJ7-07, -08, -09/10, -11 | j.w. | j.w. | j.w. | j.w. | na lewym udzie | obrócone |
| UJ7-12 | j.w. | przy uchu → przy piersi, rozłączony (W4) | j.w. | trzyma telefon | na lewym udzie | obrócone |
| UJ7-13 | j.w. | w prawej dłoni przy piersi | j.w. | j.w. | na lewym udzie | obrócone |
| UJ7-14 | widoczne na blacie z lewej, nieruszane | odłożony ekranem w DÓŁ na dawne miejsce | wzięty LEWĄ ręką, w obu dłoniach, SMS | odkłada służbowy → na prywatnym | bierze prywatny | — (poza kadrem) |
| UJ7-15 | widoczne na blacie z lewej | leży ekranem w dół | wg decyzji D3: odłożony ekranem w dół na dawne miejsce | → klawiatura | → klawiatura | obrót z powrotem w JEJ prawo |

Telefon stacjonarny: przez całą scenę stoi w lewym tylnym rogu biurka, nie dzwoni, nie świeci, nikt go nie dotyka.
Szklane drzwi: zamknięte. Telebim: zielona mapa Polski. Plecaka i kubka nie ma.

## 6. Klatki startowe i plansze (zasady ze sceny 4)

1. **Dwa obrazy-wzorce** (Seedream, 2 × 0,035 USD):
   - **W-MARTA**: Marta przy biurku w ustawieniu K3, słuchawki na głowie (mikrofon na pałąku przy prawym kąciku ust, po stronie
     dalszej od kamery, NIE zasłania ust), z `MARTA_38_3_4_lewo` + `M02_PSE_SALA_PL_widok_E`;
   - **W-BLAT**: detal blatu z góry (K6) ze wszystkimi przedmiotami z sek. 2, słuchawki leżą z lewej.
2. **Klatka startowa każdego ujęcia** = edycja Seedream wzorca (obraz 1 = wzorzec, obraz 2 = referencja postaci/sali) do stanu
   z tabeli w sek. 5 i ustawienia kamery z sek. 3. Nigdy klatka wycięta z poprzedniego klipu (B8).
3. **Plansza ujęcia** = klatka startowa + opis sekunda po sekundzie złożone lokalnie (bez kosztu). Każdą sprawdzam listą B5
   (Marta jest, ręce, ucho, słuchawki, telefony, krzesło, nikt więcej) zanim pokażę.
4. Klip dopiero po akceptacji planszy przez właściciela; płatne generowanie po jednym ujęciu, na polecenie z kwotą.

## 7. Montaż i przerwy w dialogu (wyliczone przed generowaniem)

Mowa netto: S05-001 Marcin 6,95 s; 002 Marta 3,27; 003 Marta 1,86; 004 Karolina 3,47; 005 Marta 1,28; 006 Karolina 6,02;
007 Marta 1,80; 008 Karolina 4,77; 009 Marta 4,04.

| Ujęcie | Długość klipu | Okno mowy w klipie | Wycinek do montażu | Czas w scenie | Przerwa przed kwestią |
|---|---|---|---|---|---|
| UJ7-01 | 4 s | — | 0–4,0 | 0,0–4,0 | — |
| UJ7-02 | 10 s | Marcin 1,50–8,45 (głos zza kadru) | 0–8,9 | 4,0–12,9 | — |
| UJ7-03 | 9 s | Marta 1,50–4,77 | 1,0–9,0 | 12,9–20,9 | 0,95 s |
| UJ7-04 | 4 s | — | 0–4,0 | 20,9–24,9 | — |
| UJ7-05 | 5 s | Marta 1,50–3,36 | 0,5–3,9 | 24,9–28,3 | 9,2 s — uzasadnione akcją (słuchawki, telefon wibruje, odbiera) |
| UJ7-06 | 6 s | Karolina 1,50–4,97 (zza kadru) | 1,1–5,5 | 28,3–32,7 | 0,94 s |
| UJ7-07 | 4 s | Marta 1,50–2,78 | 1,1–3,3 | 32,7–34,9 | 0,93 s |
| UJ7-08 | 9 s | Karolina 1,50–7,52 (zza kadru) | 1,1–8,0 | 34,9–41,8 | 0,92 s |
| UJ7-09/10 | 8 s | Marta 4,50–6,30 | 1,5–6,8 | 41,8–47,1 | 3,5 s — zamierzona cisza ze scenariusza („3 sekundy ciszy”) |
| UJ7-11 | 8 s | Karolina 1,50–6,27 (zza kadru) | 1,1–6,8 | 47,1–52,8 | 0,90 s |
| UJ7-12 | 9 s | Marta 1,50–5,54 | 1,1–9,0 | 52,8–60,7 | 0,93 s |
| UJ7-13 | 4 s | — | 1,0–4,0 | 60,7–63,7 | — |
| UJ7-14 | 6 s | — | 0–6,0 | 63,7–69,7 | — |
| UJ7-15 | 5 s | — | 0–5,0 | 69,7–74,7 | — |

Scena ok. **74,7 s**. Po wygenerowaniu mierzę rzeczywiste usta i przesuwam pliki audio (bez kosztu), przerwy przeliczam
ponownie (cel ≤ 1 s). Cięcia tylko tam, gdzie postawa Marty w obu klipach się zgadza (ręka, telefon, obrót krzesła).

## 8. Karty ujęć — sekunda po sekundzie

Każdy prompt zawiera bloki stałe:
- STYL: anime, barwa „cool working light of the control room + warm afternoon sunlight from the windows”;
- MARTA: „38, dark brown hair in a low loose bun with a few loose strands, dark graphite zip-up jacket with a stand-up collar
  and NO visible pockets, dark t-shirt, dark trousers”;
- OŚ: „Marta is in the RIGHT half of the frame and looks toward the LEFT of the frame; the bright windows are behind her, out of
  focus”;
- JEDNA OSOBA NA PIERWSZYM PLANIE: „EXACTLY ONE person in the foreground (Marta), she appears ONCE. Behind her, small and out
  of focus, the control room is full: many operators sit at their desks and work (typing, looking at monitors, some talking
  into headsets). They all stay seated the whole clip, nobody stands up, nobody walks, nobody comes closer, nobody looks at
  Marta or at the camera; none of them has a dark bun or a graphite jacket. No shoulder or head in the foreground.”;
- FIZYKA: „the desk, keyboard, phones, headset and chair are solid; her hands never pass through them; she has exactly two
  hands”;
- ZAKAZY: „No cut inside the clip. Static camera. No readable text anywhere (screens, phones, map). No music. No backpack,
  no cup.”

### UJ7-01 — K1, plan ogólny sali, bez mowy — 4 s
- **Start (klatka z `popoludnie`):** Marta siedzi przy swoim biurku, widziana od tyłu w 3/4, słuchawki na głowie; prawa ręka
  na myszy, lewa na blacie z lewej od klawiatury. Sala **prawie pełna**: przy niemal każdym biurku siedzi
  operator (ok. 25–30 osób, widzianych głównie od tyłu), wolne tylko pojedyncze krzesła, w tym stanowisko z lewej strony
  Marty; wszyscy pracują (klawiatury, myszy, kilku mówi do zestawów słuchawkowych); nikt nie wygląda jak Marta (sek. 2a). Szklane drzwi na prawym pierwszym planie ZAMKNIĘTE.
- **0,0–1,5** wszyscy siedzą i pracują, kilku operatorów lekko porusza głowami i rękami nad klawiaturą; Marta patrzy w swój lewy monitor. **1,5–3,0** Marta powoli przenosi wzrok na prawy
  monitor (lekki obrót głowy w prawo). **3,0–4,0** nieruchomieje, jakby słuchała w słuchawkach; ręce bez zmian.
- **Koniec:** jak start, wzrok na prawym monitorze.
- **NIGDY:** drzwi się otwierają; ktoś wstaje, wchodzi, przechodzi; ktoś stoi przy Marcie; mapa zmienia kolor; operator z
  ciemnym kokiem w graficie (druga Marta); ludzie zlewają się w jedno ciało lub przenikają przez biurka.
- **Dźwięk:** pełny gwar sali (sek. 2a); w ostatniej 0,5 s cichy trzask radia (wejście Marcina).

### UJ7-02 — K2, plan średni, Marcin przez radio (Marta milczy) — 10 s
- **Start:** Marta przodem do monitorów, słuchawki na głowie (mikrofon przy prawym kąciku ust, po stronie dalszej od kamery);
  prawa ręka na myszy, lewa na blacie obok klawiatury; w kadrze krawędź biurka, klawiatura, lewy monitor z lewej.
- **0,0–1,5** patrzy w prawy monitor. **1,5–3,0** słucha, brwi minimalnie ściągnięte; ok. 2,8 jedno małe kiwnięcie głową.
  **3,0–5,5** prawa ręka przechodzi z myszy na klawiaturę, lewa z blatu na klawiaturę; pisze kilka słów oboma rękami, wzrok na
  monitorze. **5,5–8,5** przestaje pisać, obie dłonie zostają na klawiaturze, nieruchomo; ok. 7,5 krótko wstrzymuje oddech.
  **8,5–10,0** przenosi wzrok na lewy monitor, dłonie na klawiaturze.
- **Usta:** zamknięte przez cały klip („she is only listening to the radio in her headset, her lips stay closed and still,
  she does not talk”). Głos Marcina tylko w montażu, pasmo radia.
- **Koniec:** obie dłonie na klawiaturze, słuchawki na głowie.
- **NIGDY:** ruch ust; dotyka telefonu; zdejmuje słuchawki.

### UJ7-03 — K3, zbliżony, „Daj mi pół godziny. Sprawdzę obciążenie na odcinku.” + zdjęcie słuchawek — 9 s
- **Start:** jak koniec UJ7-02 z innego kąta: słuchawki na głowie, obie dłonie na klawiaturze (dolna krawędź kadru).
- **0,0–1,3** patrzy w monitor, nieruchomo, usta zamknięte. **1,3** podnosi wzrok przed siebie. **1,50–4,77 mówi**
  (Marta, voice of Audio 1) rzeczowo, zdecydowanie; ręce na klawiaturze, BEZ ruchu rąk w czasie mowy.
  **4,8–5,5** krótki wydech nosem, usta zamknięte. **5,5–6,0** PRAWA ręka podnosi się do prawej muszli i naciska na niej
  przycisk (koniec łączności); lewa ręka na klawiaturze. **6,0–7,2** wzorzec W1: lewa ręka dołącza do lewej muszli, zdejmuje
  słuchawki w górę z głowy (kok bez zmian). **7,2–8,4** opuszcza słuchawki przed piersią, przekłada je do LEWEJ ręki i lewa
  ręka odkłada je w dół, na blat z lewej od klawiatury (ręka schodzi do dolnej krawędzi kadru, słuchawki widoczne do końca
  ruchu). **8,4–9,0** obie dłonie na blacie, patrzy w monitor.
- **Okno ust:** 1,50–4,77 („mouth moves only during this line, about 3.3 s”).
- **Dźwięk:** stuknięcie słuchawek o blat na zmierzoną klatkę (ok. 8,2 s).
- **Koniec:** bez słuchawek, włosy bez zmian, dłonie na blacie.
- **NIGDY:** ręce ruszają się przed 4,8 s; słuchawki znikają w powietrzu; zostają ślady słuchawek na głowie (drugi pałąk);
  dotyka telefonu.

### UJ7-04 — K6, detal blatu z góry, telefon wibruje — 4 s
- **Start (klatka z W-BLAT):** góra kadru = podstawy monitorów; środek = klawiatura; z LEWEJ od klawiatury beżowy telefon
  ekranem w dół i słuchawki leżące tuż przy krawędzi; z PRAWEJ od klawiatury mysz i czarny telefon ekranem w górę, ciemny.
  Rąk brak. Telefon stacjonarny poza kadrem.
- **0,0–0,3** ekran ciemny. **0,3–2,2** ekran rozjaśnia się (połączenie przychodzące: jasne tło, okrągła ikona, BEZ liter);
  telefon drży w miejscu, nie przesuwa się. **2,2–3,0** wzorzec W3: PRAWA dłoń wchodzi od prawej dolnej krawędzi i bierze
  telefon za boki. **3,0–4,0** unosi go pionowo i wynosi przez prawy górny róg kadru.
- **Koniec:** na blacie: klawiatura, mysz, słuchawki, beżowy telefon — bez zmian; miejsce po czarnym telefonie puste.
- **NIGDY:** druga dłoń; trzeci telefon; świeci beżowy telefon; dotyka ekranu palcem; litery na ekranie.
- **Montaż:** nakładka „Karolina” na ekran 0,3–2,2 s (telefon nieruchomy).

### UJ7-05 — K4, zbliżenie, „Hej. Co tam?” — 5 s
- **Start:** Marta przodem do monitorów, bez słuchawek; telefon wg W2 przy PRAWYM uchu; lewa ręka na lewym udzie (poza kadrem).
- **0,0–0,5** nieruchomo, słucha. **0,5–1,3** uśmiech w oczach i kącikach ust, ramiona lekko opadają.
  **1,50–3,36 mówi** miękko, ciepło (Marta, voice of Audio 1). **3,4–5,0** słucha, usta zamknięte, głowa lekko pochylona ku
  telefonowi.
- **Okno ust:** 1,50–3,36 („one short line, mouth moves only about 1.9 s”).
- **NIGDY:** telefon w lewej ręce lub przy lewym uchu; dłoń zasłania usta; słuchawki na głowie.

### UJ7-06 — K3, zbliżony, Karolina mówi (Marta milczy), obrót krzesła — 6 s
- **Start:** jak koniec UJ7-05 z innego kąta; lewa ręka na lewym udzie.
- **0,0–1,5** słucha, brwi lekko w górę. **1,5–3,5** wzrok mięknie, odrywa się od monitorów, półuśmiech (usta zamknięte).
  **3,5–5,0** wzorzec W7: obraca siedzisko o ok. 30° w SWOJE LEWO, ku kamerze; telefon zostaje przy prawym uchu (W2), lewa
  ręka zostaje na udzie. **5,0–6,0** nieruchomo, wzrok tuż obok obiektywu z lewej.
- **Usta:** zamknięte cały klip.
- **NIGDY:** krzesło jedzie; obrót większy niż ok. 30°; wstaje; mówi.

### UJ7-07 — K5, duże zbliżenie prawie en face, „Tej w Zachęcie?” — 4 s
- **Start:** obrócona, twarz prawie en face, telefon przy prawym uchu (widać palce i krawędź telefonu za policzkiem).
- **0,0–1,2** słucha. **1,2** brwi w górę. **1,50–2,78 mówi** krótko, z zaciekawieniem, głowa lekko przechylona.
  **2,8–4,0** półuśmiech, usta zamknięte.
- **Okno ust:** 1,50–2,78 („one short line, mouth moves only about 1.3 s”).

### UJ7-08 — K3, zbliżony, Karolina o obrazie z wodospadem (Marta milczy) — 9 s
- **Start:** obrócona, telefon wg W2, lewa ręka na udzie.
- **0,0–7,0** słucha nieruchomo, oddech równy, bez gestów. **7,0–7,5** oczy przestają się poruszać. **7,5–9,0** zastyga:
  wzrok w jednym punkcie, usta zamknięte.
- **Usta:** zamknięte cały klip. **NIGDY:** łzy, drżenie ust, gest ręką.

### UJ7-09/10 — K5, duże zbliżenie, cisza 3 s, potem „I co? Przypomina?” — 8 s
- **Start:** zastygła twarz, telefon przy prawym uchu.
- **0,0–1,0** zapas, nieruchomo. **1,0–4,0** cisza: nic się nie zmienia, oddech wstrzymany, usta zamknięte. **4,0–4,4** cichy
  wdech, wewnętrzne końce brwi lekko w górę. **4,50–6,30 mówi** ciszej, cieplej, mała pauza po „I co?”. **6,3–8,0** czeka,
  usta zamknięte.
- **Okno ust:** 4,50–6,30. **NIGDY:** ruch kamery; ruch ust przed 4,5 s; łzy.

### UJ7-11 — K3, zbliżony, „Nie wiem. Może trochę. Mamo — wszystko dobrze?” (Marta milczy) — 8 s
- **0,0–3,5** słucha, skupiona. **ok. 4,5** brwi minimalnie się ściągają. **4,8–5,8** wzrok na sekundę w dół i wraca.
  **5,8–8,0** patrzy przed siebie; palce prawej dłoni minimalnie zaciskają się na telefonie (telefon się nie przesuwa).
- **Usta:** zamknięte cały klip.

### UJ7-12 — K4, zbliżenie, „Tak. Idź oglądać wystawę. Dobranoc kochanie.” + rozłączenie — 9 s
- **0,0–1,0** patrzy przed siebie. **1,0–1,4** mały wdech. **1,50–5,54 mówi** ciepło, ale na zakończenie; telefon nieruchomo
  przy uchu. **5,6–6,5** usta zamknięte, nieruchomo. **6,5–7,3** wzorzec W4: PRAWA ręka opuszcza telefon na wysokość piersi,
  ekranem do siebie. **7,3–8,0** kciuk prawej dłoni dotyka ekranu raz. **8,0–9,0** trzyma telefon przy piersi, twarz gaśnie
  do neutralnej. Lewa ręka cały czas na udzie.
- **Okno ust:** 1,50–5,54. **NIGDY:** opuszcza telefon przed 5,6 s; telefon do lewej ręki.

### UJ7-13 — K5 wyżej, plan średni, chwila ciszy — 4 s
- **Start:** obrócona, telefon w prawej dłoni przy piersi, lewa na udzie.
- **0,0–1,0** zapas. **1,0–2,0** wzrok w jeden punkt; ok. 2,0 przełknięcie. **2,5–3,8** powolny wdech i wydech. **3,8–4,0**
  nieruchomo.
- **NIGDY:** łzy, ruch ust, ruch kamery, gest.

### UJ7-14 — K6, detal blatu z góry, SMS do Agi — 6 s
- **Start (W-BLAT, bez czarnego telefonu):** klawiatura, mysz, słuchawki z lewej, beżowy telefon ekranem w dół z lewej,
  puste miejsce z prawej.
- **0,0–1,2** PRAWA dłoń wchodzi od prawej dolnej krawędzi z czarnym telefonem i kładzie go ekranem w DÓŁ na dawne miejsce,
  puszcza go. **1,2–2,2** LEWA dłoń wchodzi od lewej dolnej krawędzi, bierze beżowy telefon za boki, odwraca ekranem do góry
  i unosi nad blat (W5); prawa dłoń dołącza. **2,2–2,6** kciuk odblokowuje (przesunięcie w górę). **2,6–4,8** oba kciuki
  piszą powoli (W6); ok. 4,3 krótka pauza palców. **4,8–5,1** kciuk dotyka ekranu raz (wysłanie). **5,1–6,0** telefon
  nieruchomo w obu dłoniach.
- **Koniec:** czarny telefon leży ekranem w dół; słuchawki bez zmian; beżowy w obu dłoniach.
- **NIGDY:** trzecia dłoń; prawa ręka sięga przez klawiaturę; czytelny tekst; dłonie przenikają przez telefony.
- **Dźwięk:** odłożenie telefonu ok. 1,0 s; stuknięcia kciuków 2,6–4,8 (na zmierzone klatki).
- **Montaż:** treść SMS-a — decyzja D4.

### UJ7-15 — K2, plan średni, powrót do pracy — 5 s
- **Start:** obrócona o 30° w lewo, beżowy telefon w obu dłoniach przy piersi; na blacie w kadrze: słuchawki z lewej, czarny
  telefon ekranem w dół z prawej.
- **0,0–1,0** patrzy na telefon. **1,0–2,0** (D3 = A) pochyla się lekko i LEWĄ ręką kładzie beżowy telefon ekranem w dół na
  blat z lewej od klawiatury (dawne miejsce); prawa ręka opada na udo. **2,0–3,2** W7: obraca się z powrotem w SWOJE PRAWO,
  przodem do monitorów. **3,2–4,0** kładzie obie dłonie na klawiaturze, prostuje plecy. **4,0–5,0** pracuje spokojnie.
- **Koniec:** przodem do monitorów, dłonie na klawiaturze, słuchawki i oba telefony leżą na blacie, telebim zielony.
- **NIGDY:** zakłada słuchawki; telefon znika; krzesło jedzie; ktoś wchodzi; ruch kamery.

## 9. Decyzje właściciela (A/B/C)

- **D1 — kolejność pracy:** A) najpierw Wstawka T-10 (jest przed sceną 5 w odcinku), B) najpierw scena 5, T-10 później,
  C) tylko scena 5, T-10 pominąć na razie.
- **D2 — zatwierdzenie tego planu:** A) przyjęty, B) poprawki (jakie).
- **D3 — prywatny telefon na końcu (kurtka nie ma kieszeni):** A) odkłada go ekranem w dół na biurko (proponuję — nic nie
  znika), B) chowa do prawej przedniej kieszeni spodni, C) trzyma go w dłoni do końca sceny.
- **D4 — SMS „Aga, jutro możesz pogadać? Przepraszam, że znowu o złej porze. M.”:** A) ekran nieczytelny, tekst tylko w
  dźwięku/kontekście, B) nakładka z treścią w montażu, C) pominąć.
- **D5 — „Karolina” na ekranie (UJ7-04):** A) nakładka w montażu (proponuję), B) bez imienia.
- **D6 — UJ7-15 kamera:** A) statyczna (proponuję, B10), B) bardzo wolny odjazd.
- **D7 — miejsce dla kamery w ujęciach bliskich:** A) jedno wolne stanowisko z lewej strony Marty, reszta rzędu zajęta
  (proponuję — inaczej sąsiad byłby na pierwszym planie, a to rodzi duplikaty postaci, B6), B) sąsiad z lewej siedzi, kamera
  tylko z dalszej odległości (plany średnie, bez dużych zbliżeń).
- **D8 — gwar w „3 s ciszy” (UJ7-09/10):** A) gwar zostaje, ściszony (proponuję), B) gwar normalny, C) prawie cisza.

## 10. Koszty (do akceptacji, nic nie generuję bez polecenia)

| Pozycja | Ilość | Koszt |
|---|---|---|
| Wzorce W-MARTA, W-BLAT (Seedream) | 2 | ok. 0,07 USD |
| Klatki startowe ujęć (Seedream; UJ7-04 i -14 z W-BLAT) | 14 | ok. 0,49 USD |
| Plansze (klatka + opis, składane lokalnie) | 14 | 0 |
| Wideo Seedance 2.5 Flash 480p | 91 s (14 klipów) | ok. 6,14 USD |
| Kontrola STT (ElevenLabs, w abonamencie) | — | 0 |
| **Razem** | | **ok. 6,70 USD** |

Kolejność wykonania: (1) wzorce → akceptacja; (2) klatki startowe partiami po 3–4 ujęcia → plansze → akceptacja;
(3) klipy po jednym, każdy kontrolowany co 0,25 s, na polecenie z kwotą.

## 11. Kontrola każdego klipu (przed pokazaniem)

1. Cały klip od 0 s, pełna rozdzielczość, co 0,25 s; dłonie (UJ7-03, -04, -12, -14, -15) i obrót krzesła (UJ7-06, -15)
   dodatkowo 10 kl./s na wycinku.
2. Liczę: osoby na pierwszym planie (tylko Marta), głowy, ręce, dłonie — początek, środek, koniec; w tle: nikt nie wstaje,
   nie chodzi, nie zbliża się, żadna postać nie zlewa się z inną ani z biurkiem, nikt nie wygląda jak Marta.
3. Tabela sek. 5: która ręka, które ucho, gdzie słuchawki, gdzie oba telefony, krzesło — na początku i na końcu klipu.
4. Usta na wycinku co 0,1 s: ruch tylko w oknie; w UJ7-02, -06, -08, -11 brak ruchu przez cały klip.
5. Drzwi zamknięte, telefon stacjonarny w miejscu, mapa zielona, brak plecaka/kubka, brak tekstu.
6. Po miksie: `ffprobe` (jest audio), `volumedetect` > −60 dB, tło bez buczenia, STT kwestii w kolejności, przerwy ≤ 1 s
   (wyjątki z sek. 7).
