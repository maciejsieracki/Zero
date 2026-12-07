# E01 — Wstawka medialna T-1 (studio, premier, Wolska): karty ujęć z rozpisaniem sekunda po sekundzie

Polecenie właściciela (2026-12-06): „tak dokładnie musisz opisywać wszystkie sceny na podstawie obecnych błędów […] sekundę po
sekundzie, co się ma dziać, co ktoś ma robić, jak ma otwierać, jak ma przechodzić, skąd ma wchodzić”.

Podstawa: plan `docs/produkcja/ujecia/UJ21_wstawka_t1.md` (sek. 2, 3A–3G, 4, 5, 6; kwestia K01a+K01b, kolejność, źródła),
okna ust i długości z realnego audio `docs/produkcja/wideo/E01_ujecia_dopasowane_do_audio.md` (sekcja „## UJ21_wstawka_t1”:
UJ21-02 „Generować 13 s”, okno PREMIER W01-001 2.50–7.91), mowa netto `docs/produkcja/audio/E01_czasy_realne.json`
(E01-W01-001: plik 5,41 s, mowa 0,00–5,41, netto 5,41 s, oba zdania w jednym pliku), rejestr błędów
`INSTRUKCJA_unikanie_bledow_generowania_wideo.md` (§0, §3, §9, §11, §12, §14, dodatki ECHO-103), wzór `KARTY_UJEC_P1.md`,
studio i prezenterka spójnie z `KARTY_UJEC_wstawka_T10.md`. Referencje obejrzane na planszach
`/tmp/claude-0/plansze/UJ21_wstawka_t1_M08_studio.jpg`, `…_prezenterka.jpg`, `…_premier.jpg`, `…_M20_sala_kontrolnie.jpg`.
Pauza w pliku audio zmierzona lokalnie (`ffmpeg silencedetect`, -30/-35/-40 dB, bez kosztu). Ten plik niczego nie generuje
i nic nie kosztuje.

## A0. Przegląd po produkcji scen 0–6 i wstawki T−10 (ZERO-E01-UJECIA-014, 2026-12-07)

**Sekwencja w filmie:** wstawka T−1 (UJ21), w filmie po scenie 16, przed sceną 17 (`docs/produkcja/NUMERACJA_SCEN_E01.md`).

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
- **Serwis TV:** pasek/belka widoczna tylko tak długo, jak trzeba — znika na cięciu do zbliżenia lub do innego ujęcia [ECHO-194, zmienia ECHO-186]; ujęcie wstępne przed pierwszym słowem w studiu ≤ ok. 3 s w montażu (generujemy dłużej, tniemy) [ECHO-195]; koniec ujęcia tniemy przed niechcianym ruchem (obrót głowy, wstawanie) [ECHO-194]; dżingiel typowo telewizyjny, wejście bez rampy 0,5 s (ok. 20 ms), wybrzmiewa przed pierwszym słowem [ECHO-190, ECHO-192, ECHO-193].

### A0.2 Zmiany i ryzyka właściwe tej karcie

- **Prezenterka = ta sama osoba co w T−10** („ta sama bluzka drugi dzień z rzędu”): referencją są zaakceptowane klatki T−10 (`T10_klatki_FINAL_v2_do_akceptacji.jpg`), łącznie z kolczykami-sztyftami i fryzurą; bez ukłonu [ECHO-187, ECHO-190, ECHO-196; `OCENA_klatek_T10_runda1.md`].
- **Kartki:** „kilka rozrzuconych kartek” w UJ21-01 → dokładna liczba ustalona na klatce startowej (np. „exactly three sheets”) i stała; kartka premiera = dokładnie jedna przez cały UJ21-02/03 [ECHO-182].
- **UJ21-01 (5 s, prezenterka milczy):** zasada ujęcia wstępnego serwisu ≤ ok. 3 s dotyczy tu ujęcia z treścią („ta sama bluzka”) — długość w montażu do decyzji właściciela (propozycja ok. 3 s) [ECHO-195, ECHO-176].
- **Premier i Wolska:** bez ukłonów [ECHO-190]; okno UJ21-02 — 1 rozbieżność > 40 ms (próg) wg `AUDYT_czasow_dialogow_E01.md` sek. 4 „T−1” [ECHO-180]. Tekst E01-W01-001 zgodny ze scenariuszem (sprawdzone).
- **Muzyka:** Q18 B zastąpiło „NIE” dla T−1 — rodzaj do decyzji przy produkcji [ECHO-171].

## 0. Co zmieniam względem planu UJ21 (i dlaczego — z rejestru błędów)

| Plan UJ21 | Zmiana | Błąd z rejestru, który to wymusza |
|---|---|---|
| 3B/3G: mowa premiera po angielsku w klipie (EN = PROPOZYCJA, Q-02 A), długości liczone z EN (9,0 s mowy) | mowa = gotowy polski plik E01-W01-001 (5,41 s netto, ok. 2,0 sł./s — zgodnie z tempem planu); okno ust z pliku dopasowania przepisane dokładnie: 2.50–7.91; prompt: „he speaks the Polish line (voice of Audio 1)” | S2-D: okno ust z mowy NETTO realnego nagrania; §9 |
| UJ21-02: 12 s (plan), plik dopasowania „Generować 13 s” (plan + 1 s zapasu, bez skracania) | **10 s**: 1 s zapasu + 1,5 s wejścia + 5,41 s mowy + 1,0 s trzymania po „do…” (jak w planie) + ok. 1 s zapasu na cięcie; bez 4 s zamkniętych ust, w których generator „dopowiada” akcję. Wariant 13 s z pliku dopasowania zostaje do wyboru (D1) | ECHO-103 (S2-A): generator sam dopowiada akcję; §0 pkt 1 (nie płacić za zbędne sekundy); precedens T-10 (UJ6-03 15 → 10 s) |
| 3D/3F: pauza 0,5 s między zdaniami i drugi szelest kartki „w pauzie ok. 12,2 s” | realna pauza w pliku: ok. 2,86–3,10 s pliku (zmierzona, -30 dB) → w klipie 5,36–5,60 s (0,24 s); w pauzie tylko krótki wdech, bez szelestu i bez ruchu kartki; drugi szelest usunięty | S2-C: akcja fizyczna w oknie mowy przesuwa usta; S2-D |
| UJ21-03: „kamera statyczna, ta sama oś i to samo podium co UJ21-02”, tylko plan szerszy | kamera przesunięta ok. 40° w prawo (z przodu-z prawej sali), plan ogólny; premier w lewej trzeciej w półprofilu (jak w planie), Wolska w prawej trzeciej | §3: ten sam punkt widzenia, zmieniona tylko odległość = „urwana klatka”; cięcie musi zmieniać KĄT |
| UJ21-03: Wolska „widoczna od kolan lub od pasa w górę”, „dłonie złożone z przodu lub opuszczone” | widoczna cała (od stóp do głowy), mała w kadrze (ok. 1/3 wysokości kadru), dłonie złożone z przodu na wysokości pasa przez cały klip (jedna wersja, bez wyboru dla generatora); tryb pierwszej klatki (Seedream) przypina jej miejsce i wielkość | Z07 („kamera ani razu nie trafia na jej twarz z bliska”); S2-I: dopowiadanie/dublowanie osób; ECHO-103: scenografia sekunda po sekundzie |
| UJ21-02: Wolska „poza kadrem”, ale w UJ21-03 stoi „jeden krok za nim” | ustalona geografia: Wolska stoi przez CAŁĄ sekwencję w tym samym miejscu — ok. 1 krok za premierem i ok. 1,5 m w bok (po jego lewej ręce, dla widza z prawej), poza kadrem planu średniego UJ21-02; w UJ21-02 „EXACTLY ONE person” | ECHO-103: geografia i oś akcji stałe; S2-L v2 (start/miejsce postaci = to samo co w sąsiednich ujęciach) |
| Sala konferencyjna premiera: brak referencji (plan: BRAK DANYCH, Q-05) | nowa referencja sali (Seedream, sek. 5) PRZED wideo; NIE używać `M20_GENEWA_SALA_KONFERENCYJNA_WHO` (to sala WHO ze Sceny 14: jasne okna, miasto, jeden mikrofon i szklanka — inne miejsce i ryzyko pomylenia z Genewą) | §3/§10: bez referencji model wymyśla otoczenie; ECHO-103: treść z innego miejsca na referencji |
| Wolska: brak referencji postaci (wiek RZ-07/Q-07 otwarty) | referencja `WOLSKA_*` (Seedream, sek. 5) po decyzji Q-07; do tego czasu w prompcie tylko opis z planu („woman in a dark blazer”) | ECHO-103: strój z obrazu referencyjnego, nie ze scenariusza |
| UJ21-01: „studio lekko zabałaganione”, światło „fluorescencyjne, twarde”, ambient „szum świateł i wentylacji” | studio M08 jak w T-10 (ta sama prezenterka, to samo biurko i krzesło), na blacie z prawej papierowy kubek i kilka rozrzuconych kartek bez druku (wariant referencji „T-1”, sek. 5); tło dźwiękowe: cisza studia, BEZ szumu, wentylacji i buczenia | §10 (rekwizyt musi być na referencji); S2: tło z buczeniem (< 200 Hz) |
| UJ21-01/02: „format telewizyjny z lekką kompresją”, pasek, logo | w obrazie zero tekstu, logo i paska; kompresja i ewentualny pasek tylko w montażu (Q-08 otwarte) | AN3 R-45 / §12 pkt 6: generator psuje napisy |
| UJ21-03: „usta premiera poruszają się bez dźwięku przez 2 s” (Q-04 B) | zostaje jak w planie (0,0–2,0 s), ale z twardym zamknięciem ust w 2,0 s i zakazem dalszego ruchu ust; wariant bezpieczniejszy Q-04 A (usta zamknięte cały klip) do decyzji (D3) | §9: poza oknem usta zamknięte i nieruchome; ryzyko, że ruch ust bez dźwięku wygląda jak błąd synchronizacji |

## 1. Geografia miejsc (z obrazów referencyjnych)

**Studio informacyjne (M08) — ta sama geografia co w T-10.** Kierunki wg nazw widoków (widok_X = kamera patrzy na X). Ciemne
studio, czarne ściany i kratownica, u góry trzy prostokątne panele zimnego białego światła. Na PÓŁNOCY duża ściana wideo:
niebieskie trójkąty z cienkimi białymi liniami, BEZ tekstu, logo i map (sprawdzone na wszystkich pięciu widokach). Przed nią,
w poprzek, długie biurko: biały blat, front granatowy w srebrnej ramie, zwrócony na POŁUDNIE (do kamery 1); od strony
prezenterki (`widok_S`) wnęki na nogi. Podłoga ciemnoszara, błyszcząca, kable i płyta podłogowa. Kamera na statywie z
przodu-z lewej biurka (`glowny`, lewy dolny róg). **Krzesła na referencjach nie ma** (dodawane w ramach T-10, sek. 5 tamtej
karty; T-1 korzysta z tej samej poprawionej referencji). **Drzwi:** na żadnym widoku nie ma drzwi; nikt nie wchodzi ani nie
wychodzi. Kamera 1 = na wprost biurka od południa (`widok_N`) — z niej UJ21-01.

**Sala konferencyjna rządowa (BRAK REFERENCJI — do przygotowania, sek. 5).** Na podstawie planu (BEAT L13, L16, L34):
podwyższenie (estrada) z gładką, ciemną, neutralną ścianą-tłem za mówcą; na środku estrady podium (mównica) z kilkoma
mikrofonami na krótkich statywach; zimne, oficjalne światło z przodu. Bez okien w kadrze, bez flag, godła, logo i napisów
(Q-05, Q-08: flagi i godło = nowy fakt, domyślnie brak). Publiczność i dziennikarze poza kadrem (nikt z nich nie jest
widoczny). **Drzwi:** żadnych drzwi w kadrze; nikt nie wchodzi ani nie wychodzi. **Wolna podłoga:** estrada pusta poza
podium; nikt w sekwencji nie chodzi (premier stoi przy podium, Wolska stoi w miejscu), więc brak dróg do wyznaczenia.
**Ustawienie (stałe w UJ21-02 i UJ21-03):** premier stoi za podium, przodem do sali (na POŁUDNIE, do kamery A); Wolska stoi
ok. 1 krok za nim i ok. 1,5 m w bok, po jego LEWEJ ręce (dla widza z kamery A — z prawej), przodem do sali, głowę ma zwróconą
w jego stronę. Kamera A = na wprost podium z sali, na wysokości oczu (UJ21-02, plan średni). Kamera B = z przodu-z prawej
sali, ok. 40° od osi A, nieco dalej (UJ21-03, plan ogólny).

**Oś akcji:** UJ21-01 i UJ21-02 — jedna osoba, centralnie, patrzy w obiektyw/kartkę. UJ21-03 — premier zawsze w LEWEJ
trzeciej kadru, Wolska zawsze w PRAWEJ trzeciej, dalej od kamery niż on; on patrzy w kartkę/w dół, ona patrzy na niego (w
lewo kadru).

**Barwa:** studio — chłodne, twarde światło studyjne, granat i błękit jak na referencjach M08; sala — zimne, oficjalne
światło, szarości i granat; obraz czysty 16:9 (efekt „kadru telewizyjnego”, kompresja i ewentualny pasek — w montażu) —
każdy prompt.

## 2. Postacie (opis stroju z obrazów referencyjnych, nie ze scenariusza)

| Postać | Referencje | Wygląd do promptu |
|---|---|---|
| Prezenterka (35–40) | `PREZENTERKA_35_40_glowny` (en face, UJ21-01); `_3_4_*`, `_sylwetka` tylko kontrolnie | włosy kasztanowo-rude (ciemny miedziany brąz) do ramion, cieniowane, przedziałek z boku, rozpuszczone; piwnozielone oczy; ciemnobordowa (śliwkowo-brązowa) bluzka z wykładanym kołnierzem i dekoltem w szpic, długie rękawy lekko podwinięte — TA SAMA bluzka co w T-10 (SCEN L1144); bez marynarki, biżuterii, mikrofonu i słuchawki; zmęczenie: cięższe powieki i lekkie cienie pod oczami (PROPOZYCJA, wg BEAT L28), bluzka lekko pognieciona (PROPOZYCJA, „drugi dzień z rzędu”) |
| Premier (ok. 55) | `PREMIER_55_glowny` (en face, UJ21-02), `_3_4_lewo` (UJ21-03: kamera B z prawej, widać go w półprofilu, twarzą w lewo kadru), `_sylwetka` (UJ21-03, cała postać) | szpakowate, popielatobrązowe włosy zaczesane do tyłu z przedziałkiem z boku, siwe skronie; bardzo zmęczona twarz, ciemne worki pod oczami, bladość (SCEN L1145 „blady, tygodniowy brak snu”); granatowy, prawie czarny garnitur jednorzędowy, biała koszula, granatowy krawat, czarne buty |
| Wicepremier Wolska | **BRAK REFERENCJI** (sek. 5, krok 2; wiek: Q-07) | do czasu referencji tylko z planu: kobieta w ciemnej marynarce (BEAT L14), wyprostowana; wiek NIE podawany liczbą (RZ-07); po wygenerowaniu referencji opis przepisać z obrazu |
| Rekwizyty spoza referencji (w KAŻDYM prompcie danego ujęcia) | — | UJ21-01: papierowy kubek i kilka rozrzuconych białych kartek bez druku na prawej części blatu; UJ21-02/03: jedna biała kartka A4, druk nieczytelny (bez liter), w OBU dłoniach premiera; podium z kilkoma mikrofonami (wg referencji sali) |
| Publiczność, dziennikarze, ekipa | — | nikogo w kadrze w żadnym ujęciu; „EXACTLY ONE person” (UJ21-01, -02) / „EXACTLY TWO people” (UJ21-03) |

Głos: Audio 1 = `media/elevenlabs_nowe/E01/E01-W01-001.mp3` (E01-W01-001), „the prime minister (voice of Audio 1)” — tylko
w UJ21-02. Prezenterka i Wolska nie mówią (brak plików audio — zgodnie z planem).

## 3. Ciągłość rekwizytów (stan na początku i końcu każdego ujęcia)

| Rekwizyt / stan | UJ21-01 | UJ21-02 | UJ21-03 |
|---|---|---|---|
| Krzesło prezenterki | siedzi na nim cały klip (krzesło poza dolną krawędzią/za nią) | — | — |
| Dłonie prezenterki | złożone na blacie przed nią, nieruchome cały klip | — | — |
| Kubek i rozrzucone kartki na biurku | prawa część blatu, nikt ich nie dotyka | — | — |
| Kartka premiera | — | start: w obu dłoniach, na wysokości dolnej części piersi, nad blatem podium; 8,4–8,9 s opuszcza się o kilka cm; koniec: w obu dłoniach, nieco niżej | start i koniec: w obu dłoniach, nisko (na krawędzi podium), nie odkłada jej, nie odwraca |
| Dłonie premiera | obie trzymają kartkę cały klip (palce lekko drżą) | obie trzymają kartkę cały klip | obie trzymają kartkę cały klip |
| Mikrofony na podium | — | stoją, nikt ich nie dotyka | stoją, nikt ich nie dotyka |
| Wolska | — | poza kadrem (stoi w swoim stałym miejscu, sek. 1) | stoi w tym miejscu cały klip, dłonie złożone z przodu na wysokości pasa |
| Wzrok premiera | — | 0–7,4 s głównie kartka (jedno krótkie spojrzenie w obiektyw ok. 4,0 s); 7,4–7,9 s podnosi wzrok; od 7,9 s w obiektyw | 0–0,5 s wzrok opada na kartkę; potem kartka/w dół |
| Drzwi | brak w kadrze | brak w kadrze | brak w kadrze |
| Pasek, logo, kompresja | tylko montaż | tylko montaż | tylko montaż |

## 4. Karty ujęć

Oznaczenia: **czas klipu** = sekundy od początku generowanego klipu (z zapasem 1 s przed mową, wycinanym w montażu). „Okno
ust” = jedyny czas, gdy dana osoba porusza ustami. Każdy prompt zawiera: barwę z sek. 1, opis postaci i rekwizytów z sek. 2,
oś akcji, „EXACTLY N people … each appears ONCE, nobody close to the camera”, „No cut inside the clip”, „no text, no
letters, no logos, no flags, no captions, no news ticker on screen”, „no music”.

### UJ21-01 — studio, prezenterka milczy w tej samej bluzce (bez mowy) — 5 s
- **Kadr:** plan zbliżony (od połowy tułowia w górę) z kamery 1, na wprost (`M08…widok_N` w wariancie „T-1”, sek. 5),
  poziom oczu; prezenterka centralnie; u dołu kadru krawędź białego blatu z jej złożonymi dłońmi, z PRAWEJ na blacie
  papierowy kubek i kilka rozrzuconych kartek; za nią nieostra niebieska ściana wideo. Kamera STATYCZNA, bez najazdu.
  „EXACTLY ONE person in the whole studio”.
- **Start:** siedzi już za środkiem biurka (nie wchodzi w kadr), patrzy prosto w obiektyw, dłonie złożone na blacie, usta
  zamknięte.
- **Sekunda po sekundzie:** 0–1,5 patrzy w obiektyw, powieki ciężkie, brwi proste, kąciki ust lekko w dół, nieruchoma;
  1,5–3,0 cichy wdech nosem, ramiona minimalnie unoszą się, prostuje plecy, żuchwa lekko napięta; 3,0–3,6 jedno wolne
  mrugnięcie; 3,6–5,0 patrzy w obiektyw, spokojna twarz „profesjonalizmu trzymanego siłą woli”, oddech cichy. Dłonie, kubek i
  kartki nieruchome cały klip.
- **Okno ust:** brak (usta zamknięte cały klip; Q-03 A planu).
- **Dźwięk:** cisza studia (bardzo cichy pogłos pomieszczenia), BEZ wentylacji, szumu i buczenia — kontrola pasma < 200 Hz;
  brak SFX; brak muzyki. Wejście ze Sceny 13: CUT, kroki Agi urywają się na ostatniej klatce Sceny 13 (PT-1 planu).
- **Koniec:** siedzi centralnie, patrzy w obiektyw, dłonie złożone na blacie, usta zamknięte.
- **NIGDY:** nie mówi i nie porusza ustami; nie wstaje, nie dotyka twarzy, włosów, kubka ani kartek; nikt drugi w studiu
  (także przy kamerze na statywie); ściana wideo nie pokazuje tekstu, logo, map ani twarzy; brak tekstu na kartkach i kubku.
- **Kontrola:** jedna osoba; bluzka i włosy jak na referencji i jak w T-10; kubek i kartki nie zmieniają miejsca.

### UJ21-02 — „Ogłaszam stan wyjątkowy… Wzywam wszystkich obywateli do…” (okno premiera) — 10 s (plik dopasowania: 13 s)
- **Kadr:** plan średni (od pasa w górę) z kamery A, na wprost podium, poziom oczu (referencja sali, widok na wprost, sek.
  5); premier centralnie za podium, blat podium i mikrofony w dolnej części kadru, kartka nad blatem w obu dłoniach; za nim
  gładka, ciemna ściana-tło estrady, lekko nieostra. Kamera STATYCZNA. Wolskiej NIE ma w kadrze. „EXACTLY ONE person, he
  appears ONCE, nobody else on the stage or in the frame”.
- **Start:** stoi już za podium (nie wchodzi), ciężar ciała oparty o podium, ramiona opadnięte, kartka w obu dłoniach, wzrok
  na kartce, usta zamknięte.
- **Sekunda po sekundzie:** 0–1,0 nieruchomo, wzrok na kartce (zapas montażowy); 1,0–2,5 cichy wdech nosem, palce lekko drżą
  na kartce, usta zamknięte (krótki szelest kartki ok. 1,2 s); 2,50–5,36 **mówi** pierwsze zdanie, płasko, wolno, bez
  retoryki, głos słaby; wzrok na kartce, jedno krótkie spojrzenie w obiektyw ok. 4,0–4,4 i z powrotem na kartkę;
  5,36–5,60 krótka pauza: usta na chwilę zamknięte, słaby wdech (bez ruchu kartki); 5,60–7,91 **mówi** drugie zdanie,
  wolniej i jeszcze ciszej; na ostatnim słowie „do…” (ok. 7,4–7,9) unosi wzrok z kartki w obiektyw, brwi unoszą się o
  ułamek, głos gaśnie; 7,91–8,9 usta lekko rozchylone i NIERUCHOME, patrzy w obiektyw, płytki oddech; 8,4–8,9 kartka
  opuszcza się o kilka centymetrów; 8,9–10,0 stoi nieruchomo, usta zamykają się, wzrok w obiektyw.
- **Okno ust:** PREMIER W01-001 **2.50–7.91** (z pliku dopasowania; mowa netto 5,41 s, plik 0,00–5,41). Wewnątrz: zdanie 1
  ok. 2,50–5,36, pauza ok. 5,36–5,60 (plik 2,86–3,10 s, pomiar -30 dB; przy -35 dB 2,93–3,05), zdanie 2 ok. 5,60–7,91.
  Dopisek do promptu: „the line fills the window exactly, mouth moves only between 2.5 and 7.9 s, closed and still outside”.
- **Dźwięk:** głos (Audio 1, plik wchodzi na oś klipu w 2,50 s); szelest kartki ok. 1,2 s (na zmierzoną klatkę ruchu palców;
  jeśli w klatkach nie ma ruchu kartki — bez szelestu); tło: daleki, cichy „oddech sali” (szmer dużego pomieszczenia), BEZ
  buczenia; brak muzyki. Od 7,91 s tylko tło (cisza po słowach).
- **Koniec:** stoi za podium, patrzy w obiektyw, kartka w obu dłoniach nieco niżej, usta zamknięte.
- **NIGDY:** nie dokańcza zdania i nie mówi po 7,91 s; nie gestykuluje, nie odkłada kartki, nie dotyka mikrofonów; nie
  odchodzi od podium; nikt drugi w kadrze (Wolska poza kadrem); kamera się nie zbliża; brak flag, godła, logo i napisów na
  podium i ścianie; brak tekstu na kartce.
- **Kontrola:** usta zamknięte 0–2,5 i po 7,91 s; dłonie (po 5 palców) trzymają jedną kartkę; liczba mikrofonów stała.

### UJ21-03 — Wolska za premierem; „Ale stoi tam. Patrzy.” (bez dźwięku mowy) — 6 s — TRYB PIERWSZEJ KLATKI
- **Kadr:** plan ogólny z kamery B (z przodu-z prawej sali, ok. 40° od osi UJ21-02, poziom oczu); w kadrze estrada, podium,
  ściana-tło i dwie osoby, obie widoczne od stóp do głowy; premier za podium w LEWEJ trzeciej, w półprofilu
  (`PREMIER_55_3_4_lewo`/`_sylwetka`, twarzą w lewo kadru), Wolska w PRAWEJ trzeciej, krok za nim i ok. 1,5 m w bok, dalej od kamery niż on;
  jej postać ok. 1/3 wysokości kadru, twarz mała. Kamera STATYCZNA: bez najazdu, bez zmiany ostrości na jej twarz (Z07).
  „EXACTLY TWO people, each appears ONCE, nobody close to the camera, no shoulder or head in the foreground”.
- **Metoda:** pierwsza klatka (Seedream, na bazie referencji sali z kamery B + `PREMIER_55` + `WOLSKA_*`): premier za
  podium w lewej trzeciej, kartka nisko w obu dłoniach; Wolska stoi w prawej trzeciej, dłonie złożone z przodu, patrzy na
  niego. Do akceptacji właściciela przed wideo. Ostatnia klatka nie jest potrzebna (nikt się nie przemieszcza).
- **Start:** = pierwsza klatka; ta sama chwila co koniec UJ21-02, widziana z boku.
- **Sekunda po sekundzie:** 0–0,5 premier opuszcza wzrok z sali na kartkę; 0,0–2,0 jego usta poruszają się BEZ dźwięku
  (dokańcza zdanie, niesłyszalne; Q-04 B planu); 2,0 usta zamykają się i od tej chwili są zamknięte do końca; 2,0–2,6 płytki
  wdech; 2,6–6,0 stoi nieruchomo, wzrok w dół i przed siebie, twarz bez wyrazu, kartka nisko w obu dłoniach. Wolska przez cały
  klip stoi w tym samym miejscu, wyprostowana, ciężar na obu stopach, dłonie złożone z przodu, głowa zwrócona w lewo kadru
  (na premiera): 0–4,0 bez ruchu głowy i bez mrugania; 4,0–4,6 jedno wolne mrugnięcie; 4,6–6,0 wzrok bez zmian, usta
  zamknięte. Nikt nie robi kroku.
- **Okno ust:** brak dźwięku mowy. Premier: ruch ust bez dźwięku tylko 0,0–2,0 (wariant D3-A: usta zamknięte cały klip).
  Wolska: usta zamknięte cały klip.
- **Dźwięk:** ten sam daleki „oddech sali” co w UJ21-02, bez zmian poziomu do 5,0 s; 5,0–6,0 tło cichnie do ciszy (w
  montażu), żeby muzyka Zero Day weszła „od zera” w Scenie 14 (PT-2 planu); brak SFX; brak muzyki. Wyjście: CUT na pierwszą
  klatkę Sceny 14, bez efektu (PRZ L158–L161).
- **Koniec:** premier nieruchomo za podium (lewa trzecia), usta zamknięte; Wolska stoi w prawej trzeciej i patrzy na niego.
- **NIGDY:** kamera się nie zbliża i nie zmienia ostrości na Wolską; Wolska nie podchodzi, nie mówi, nie gestykuluje, nie
  patrzy w obiektyw; premier nie mówi po 2,0 s, nie odchodzi od podium, nie odkłada kartki; nikt trzeci w kadrze
  (publiczność, dziennikarze, ochrona); brak flag, godła, logo i napisów.
- **Kontrola:** dokładnie dwie osoby, Wolska nigdy większa niż ok. 1/3 wysokości kadru; stopy obu na podłodze estrady, nikt
  nie nachodzi na podium; premier z lewej, Wolska z prawej.

## 5. Przygotowanie przed generowaniem (tanie kroki, do zgody właściciela)

1. **Referencja sali konferencyjnej rządowej** (Seedream, nowa lokacja „M25_SALA_KONFERENCYJNA_RZAD” — nazwa do akceptacji;
   2 obrazy: widok na wprost podium z sali = kamera A, oraz widok z przodu-z prawej ok. 40° = kamera B; ok. 0,08 USD):
   estrada z gładką ciemną ścianą-tłem, podium z kilkoma mikrofonami, zimne oficjalne światło, BEZ okien w kadrze, flag,
   godła, logo i napisów, nikt w kadrze. Najpierw decyzja Q-05 (sala vs studio). Sprawdzić, czy na obrazie nie ma tekstu ani
   symboli z innego kraju (ECHO-103).
2. **Referencja Wolskiej** (Seedream, `WOLSKA_glowny`, `_3_4_lewo` — patrzy w lewo kadru, `_sylwetka`; 3 obrazy, ok. 0,12 USD):
   kobieta w ciemnej marynarce; wiek po decyzji Q-07 (48 wg BEAT vs 58 wg E02). Po akceptacji przepisać strój do sek. 2.
   Referencja przyda się też w E02 (SCEN2 L42, L115).
3. **Studio w wariancie „T-1”** (Seedream na bazie referencji studia Z KRZESŁEM przygotowanej dla T-10, widok kamery 1; 1
   obraz, ok. 0,04 USD): na prawej części blatu papierowy kubek i kilka rozrzuconych kartek bez druku; reszta studia bez
   zmian. Zależy od decyzji D2 karty T-10 (prezenterka siedzi) — jeśli tam „stoi”, tu też „stoi za biurkiem”.
4. **Pierwsza klatka UJ21-03** (Seedream, 1 obraz, ok. 0,04 USD, po krokach 1–2): układ dwóch postaci i wielkość Wolskiej.
   Opcjonalnie pierwsza klatka UJ21-02 (1 obraz, ok. 0,04 USD) — przypina podium, kartkę i garnitur.
5. **Odsłuch E01-W01-001** (5,41 s, 11 słów, ok. 2,0 sł./s — długość względem liczby słów NIE jest podejrzana): (a) mowa
   trwa do samego końca pliku (ostatnie 0,1 s nadal głośne) — sprawdzić uchem, czy „do…” zawisa i gaśnie, czy jest ucięte
   na końcu pliku; (b) pauza między zdaniami tylko ok. 0,24 s (plan: 0,5 s z oddechem) — czy wystarcza.

Razem obrazy: 7 obrazów (8 z opcjonalnym) × ok. 0,04 = ok. 0,28 USD (0,32 USD).

## 6. Długości i koszt (Seedance 2.5 Flash 480p, ok. 0,0675 USD/s)

| Ujęcie | Plik dopasowania (s) | Karta (s) | Koszt karty (USD) | Wykorzystane w montażu (s) |
|---|---|---|---|---|
| UJ21-01 | 5 | 5 | 0,34 | 5 (0–5) |
| UJ21-02 | 13 | 10 | 0,68 | ok. 8 (1,0–9,0) |
| UJ21-03 | 6 | 6 | 0,41 | 6 (0–6) |
| **Razem wideo** | **24 s (ok. 1,62 USD)** | **21 s** | **ok. 1,42 USD** | **ok. 19 s** |
| Obrazy przygotowawcze (sek. 5) | | 7–8 obrazów | ok. 0,28–0,32 USD | |

Rachunek: 21 s × 0,0675 = 1,4175 ≈ 1,42 USD (wariant 13 s dla UJ21-02: 24 s × 0,0675 = 1,62 USD). Generowanie: po jednym
ujęciu, każde pokazane osobno (§11), tylko na wyraźne polecenie z kwotą.

**Decyzje dla właściciela:** D1 — UJ21-02: 10 s (karta, zalecane) czy 13 s z pliku dopasowania (+0,20 USD, 4 s ciszy z
zamkniętymi ustami). D2 — wstawka po audio trwa ok. 19 s (plan 23 s, etykieta SCEN 45 s; Q-01 planu otwarte — PK1–PK4 nie są
tu rozpisane). D3 — UJ21-03: ruch ust premiera bez dźwięku 0–2 s (plan, Q-04 B) czy usta zamknięte cały klip (Q-04 A,
bezpieczniejsze dla synchronizacji). D4 — mowa premiera po polsku w klipie (gotowy plik PL) zamiast EN z planu (Q-02 —
potwierdzić). Otwarte z planu bez zmian: Q-05 (miejsce premiera — od niego zależy krok 1), Q-07 (wiek Wolskiej — krok 2),
Q-08 (pasek, logo), Q-03 (prezenterka milczy — tak w karcie), Q-13 (ostatni obraz = Wolska — tak w karcie).

## 7. Kontrola każdego wygenerowanego ujęcia (zanim pokażę właścicielowi)

1. Cały klip od 0 s w pełnej rozdzielczości, co 0,25 s; w UJ21-03 dodatkowo 10 kl./s na wycinku stóp obu postaci i twarzy
   premiera (ruch ust tylko 0–2,0 s).
2. Stopy zawsze na podłodze estrady; sylwetki nie nachodzą na podium; prezenterka siedzi cały czas, krzesło nie znika.
3. Liczba osób = tyle, ile w karcie (1 / 1 / 2); nikt nie jest zdublowany; Wolska nigdy w zbliżeniu (Z07); premier z lewej,
   Wolska z prawej w UJ21-03.
4. Drzwi: brak w kadrze, nikt nie wchodzi ani nie wychodzi; brak tekstu, logo, flag i godła na ścianach, podium, kartce,
   kubku i ścianie wideo.
5. Usta: pomiar na wycinku ust co 0,1 s; plik audio przesuwany do ruchu ust (bez ponownego generowania); w UJ21-01 usta
   zamknięte cały klip; w UJ21-02 zamknięte poza 2,50–7,91.
6. Rekwizyty zgodne z tabelą w sek. 3 na początku i na końcu klipu (kartka w obu dłoniach, kubek i kartki na biurku).
7. Po miksie: strumień audio i poziom > -60 dB; tło bez buczenia (pasmo < 200 Hz); cisza w ostatniej sekundzie UJ21-03.
