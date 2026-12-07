# E01 — Wstawka medialna T-5 (studio + telefon Karoliny): karty ujęć z rozpisaniem sekunda po sekundzie

Polecenie właściciela (2026-12-06): „tak dokładnie musisz opisywać wszystkie sceny na podstawie obecnych błędów […] sekundę po
sekundzie, co się ma dziać, co ktoś ma robić, jak ma otwierać, jak ma przechodzić, skąd ma wchodzić”.

Podstawa: plan `docs/produkcja/ujecia/UJ14_wstawka_t5.md` (sek. 2, 3A–3G, 5, 6; kwestia K01a–K01f, zdarzenia Z01–Z09b,
kolejność, źródła), okna ust i długości z realnego audio `docs/produkcja/wideo/E01_ujecia_dopasowane_do_audio.md` (TYLKO
sekcja „## UJ14_wstawka_t5”), mowa netto `docs/produkcja/audio/E01_czasy_realne.json` (E01-W05-001), rejestr błędów
`INSTRUKCJA_unikanie_bledow_generowania_wideo.md` (§0, §3, §9, §11, §12, §14, dodatki ECHO-103), wzór `KARTY_UJEC_P1.md`,
sąsiednia karta tego samego studia `KARTY_UJEC_wstawka_T10.md` (spójność geografii M08). Referencje obejrzane na planszach
`/tmp/claude-0/plansze/UJ14_wstawka_t5_studio.jpg`, `…_epidemiolog.jpg`, `…_epi34.jpg`, `…_pokoj.jpg`, `…_karolina.jpg`.
Pauzy w pliku audio zmierzone lokalnie (`ffmpeg silencedetect`, -40 dB i -35 dB; bez kosztu). Ten plik niczego nie generuje
i nic nie kosztuje.

## A0. Przegląd po produkcji scen 0–6 i wstawki T−10 (ZERO-E01-UJECIA-014, 2026-12-07)

**Sekwencja w filmie:** wstawka T−5 (UJ14), w filmie po scenie 12, przed sceną 13 (`docs/produkcja/NUMERACJA_SCEN_E01.md`).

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

- **E01-W05-001 niezgodne ze scenariuszem:** nagranie „…jest bliska stuprocentowej.”, scenariusz (ECHO-111 7A) „…jest bardzo wysoka.”. Przed wideo nowe nagranie (głos Aleksandra AGK) — wszystkie okna UJ14-02/03 i miejsce cięcia „w pauzie po stuprocentowej.” (5,78–6,35 s pliku) do przeliczenia (brak audio nowej wersji); opisy w sek. 0 i 4 ze słowem „stuprocentowej” nieaktualne [ECHO-111 7A; scenariusz E01, wstawka T−5].
- **UJ14-01 (4 s bez mowy przed pierwszym słowem):** w montażu ≤ ok. 3 s, jak w T−10 [ECHO-195].
- **Epidemiolog:** bez ukłonu na początku i końcu wypowiedzi [ECHO-190]; jeśli na biurku są kartki — liczba stała we wszystkich ujęciach [ECHO-182].
- **Telefon Karoliny** (UJ14-05…07) — ten sam co w T−7 i scenach 12, 14 [ECHO-182].
- **Muzyka:** Q18 B zastąpiło „NIE” dla T−5 — rodzaj (dżingiel serwisu / faktura pod telefonem) do decyzji przy produkcji [ECHO-171, ECHO-169].

## 0. Co zmieniam względem planu UJ14 (i dlaczego — z rejestru błędów)

| Plan UJ14 | Zmiana | Błąd z rejestru, który to wymusza |
|---|---|---|
| UJ14-06 i UJ14-07: „plan zbliżony jak UJ14-06, ta sama oś i strona kadru” — dwa klipy z tego samego punktu widzenia, cięcie w trakcie opuszczania telefonu | jeden klip „UJ14-06/07” (11 s), kamera statyczna, jeden plan: sygnały → poczta głosowa → opuszcza telefon → patrzy w ścianę (decyzja D2) | §3 / rejestr scen 0–1: ten sam punkt widzenia po cięciu = „urwana klatka”; dwa klipy z jednym cięciem → jedno ujęcie (jak UJ3-06/07 w P1) |
| Kwestia E01-W05-001 przechodzi przez cięcie UJ14-02 → UJ14-03; plik dopasowania dzieli nagranie mechanicznie na 6,50 s mowy | okna z pliku dopasowania przepisane dokładnie (wariant A), ale 6,50 s wypada 0,15 s PO początku drugiego zdania („Wirus…” zaczyna się w pliku ok. 6,35 s; pauza zdaniowa zmierzona 5,78–6,35 s) → wariant B: cięcie w pauzie po „stuprocentowej.” (tak chce plan, sek. 3C), zalecany, decyzja D1 | S2-D: okno ust z mowy NETTO, nie z mechanicznego podziału; plan 3C: cięcie w pauzie |
| UJ14-03: plik dopasowania „Generować 14 s” przy mowie 5,56 s (A) / 5,71 s (B) | 8 s: bez ok. 7 s zamkniętych ust w zbliżeniu, w czasie których generator „dopowiada” akcję (kiwanie, uśmiech, mowę) | ECHO-103 (S2-A): generator sam dopowiada akcję; §0 pkt 1 (nie płacić za zbędne sekundy) |
| UJ14-02 → UJ14-03 z tej samej osi (kamera 1, mówi do obiektywu; plan RZ-17) | zostaje oś kamery 1 (konwencja wywiadu do obiektywu), ale zmiana planu wyraźna: od pasa → głowa i barki (ok. ×2,5); decyzja D3 jak w T-10 | §3 (sama zmiana odległości = „urwana klatka”) — świadomy wyjątek do akceptacji |
| Epidemiolog „siedzi za biurkiem”, a na referencjach M08 NIE MA krzesła | krzesło dodane najpierw na referencji (Seedream, sek. 5 — ten sam krok co w karcie T-10, jeśli już zrobiony, użyć tego obrazu); w żadnym klipie nie wstaje ani nie siada | ECHO-103: „rekwizyt z akcji nie ma go na widoku miejsca”; S2-L (krzesło „dopowiadane” przez generator) |
| 3G: „dark blazer” (BEAT L12) bez reszty stroju; Karolina „bez koloru włosów” (RZ-16) | strój i włosy obu postaci przepisane z obrazów referencyjnych (sek. 2); Karolina: ciemnobrązowe włosy wg referencji (RZ-16 dalej otwarte w kanonie, ale wideo trzyma się referencji) | ECHO-103: opis stroju z obrazu referencyjnego, nie ze scenariusza |
| Pomieszczenie Karoliny „nieustalone” (LK-02), pozycja ciała BRAK DANYCH | PROPOZYCJA: jej pokój `M16_POKOJ_KAROLINY` (ten sam dzień T-5 co Scena 10, która dzieje się w tym pokoju); siedzi na brzegu łóżka od pierwszej klatki, nie chodzi, nie wstaje; decyzja D4 | S2-L: postać bez ustalonego miejsca = generator wymyśla układ; ECHO-103: geografia przed generowaniem |
| UJ14-05–07: telefon bez opisu, ręka nieustalona | telefon opisany w każdym prompcie; cały czas w PRAWEJ ręce (UJ14-05 trzyma i stuka prawym kciukiem, UJ14-06/07 przy prawym uchu, potem opuszczony prawą ręką); ekran ciemny od chwili przyłożenia do ucha | ECHO-103: rekwizyty znikają / zmieniają rękę |
| UJ14-05: wiadomość, nazwa nadawcy, godzina 09:47, „Calling…” na ekranie | w obrazie ekran z układem czatu BEZ liter i cyfr; tekst T01, „Michał”, 09:47 i stan łączenia — tylko montaż (telefon nieruchomy, żeby nakładka trzymała się ekranu); alternatywa D5: cały insert jako grafika montażowa (0 USD) | AN3 R-45: generator psuje napisy; P1: napisy tylko w montażu |
| 3B: ambient studia „niski, równy szum wentylacji” | tło studia: cisza pomieszczenia z odległym, rzadkim szmerem; BEZ wentylacji, szumu i buczenia (kontrola pasma < 200 Hz) | S2: tło z buczeniem; właściciel „szum” |
| 3G: „slight broadcast compression”, „the shot softens at the end as if dissolving” w prompcie | kompresja/format TV i DISSOLVE do P4 tylko w montażu; z promptu usunięte | §10/AN3: efekt w generatorze = nieprzewidywalny; Q-07, PT-2 planu |
| 3F UJ14-06: „usta lekko rozchylone” przy wstrzymanym oddechu | usta ZAMKNIĘTE cały klip (oddech wstrzymany widać w ramionach); żadnego ruchu ust, który generator rozwinie w mowę | §9: poza oknem mowy usta zamknięte i nieruchome |
| 3E/3G: mowa EN w klipie (Q-02 wariant A) | nagranie istnieje po polsku (E01-W05-001, kanon SCEN L843–L848) — okna ust liczone z tego pliku; EN z planu nie jest używany (Q-02 do potwierdzenia przez właściciela) | ECHO-104: okna z realnego audio; §9 |
| Okna mowy | z mowy netto (realne audio), ≥ 1 s zapasu; żadnej akcji fizycznej przed ani w oknie mowy poza mimiką | S2-B, S2-C, S2-D |

## 1. Geografia miejsc (stała dla wszystkich ujęć)

**Studio informacyjne (M08)** — ta sama geografia co w `KARTY_UJEC_wstawka_T10.md`. Kierunki wg nazw widoków (widok_X =
kamera patrzy na X). Ciemne studio, czarne ściany i kratownica oświetleniowa; u góry trzy prostokątne panele zimnego białego
światła. Na PÓŁNOCY duża ściana wideo: niebieskie trójkąty z cienkimi białymi liniami, BEZ tekstu, logo i map (sprawdzone na
wszystkich pięciu widokach). Przed nią, w poprzek studia, długie biurko: biały blat, front granatowy w srebrnej ramie (front
na POŁUDNIE, do kamery 1); od strony ściany wnęki na nogi (`widok_S`). **Krzesła na referencjach nie ma** (sek. 5, krok 1).
Podłoga ciemnoszara, błyszcząca, kilka kabli. **Kamera studyjna na statywie** z przodu-z lewej biurka (na `glowny` w lewym
dolnym rogu) — przedmiot, nikt jej nie obsługuje. **Drzwi:** na żadnym widoku nie ma drzwi; nikt nie wchodzi ani nie wychodzi.
Blat pusty (w planie Epidemiolog nie ma kartek ani szklanki — nie dodajemy).

**Kamery (inscenizacja):** kamera 1 = na wprost biurka od południa (`widok_N`); Epidemiolog mówi do jej obiektywu (UJ14-02,
UJ14-03). Ujęcia ogólne UJ14-01 i UJ14-04 z kierunku `glowny` (z przodu-z lewej, zza statywu): Epidemiolog patrzy na
POŁUDNIE, więc z tego kierunku widać ją w 3/4 i patrzy w PRAWO kadru (na kamerę 1 poza kadrem).

**Pokój Karoliny (M16, PROPOZYCJA D4).** Mały pokój studencki w dziennym, ciepłym świetle: okno z szerokim parapetem i
grzejnikiem pod nim, girlanda lampek nad oknem; regał z książkami przy oknie; zielony fotel w kwiatowy wzór w rogu z lampą
stojącą; biurko z laptopem i czarnym krzesłem obrotowym; łóżko z białą pościelą przy ścianie z prawej (`glowny`); jasny
dywan; na ścianach małe obrazki z pejzażami (bez napisów — sprawdzone). Drzwi do pokoju: przy kamerze `glowny`/`widok_S`,
otwierają się DO ŚRODKA, klamka-dźwignia. Uwaga: widoki M16 są niespójne między sobą (okno widać na każdym z pięciu),
dlatego w sekwencji używamy JEDNEGO kadru pokoju (klatka startowa z sek. 5, na bazie `glowny` i `widok_E`) i nie
składamy geografii z kilku widoków. **Ściana, w którą patrzy Karolina** = jasna, gładka ściana przy fotelu (`widok_E`:
pusty pas ściany między lampą a regałem), poza kadrem z LEWEJ. Drzwi pokoju ZAMKNIĘTE i poza kadrem przez całą sekwencję.

**Oś akcji:** studio — jedna osoba, Epidemiolog zawsze na środku biurka (w UJ14-01/-04 biurko i ona w środkowej-prawej części
kadru, ściana wideo za nią; w UJ14-02/-03 centralnie, en face). Pokój — jedna osoba, Karolina w profilu zwrócona w LEWO kadru
(ściana po lewej) w UJ14-06/07; w UJ14-05 widać tylko jej prawą dłoń z telefonem.

**Barwa:** studio — zimne, twarde, profesjonalne światło, granat i błękit jak na referencji (BEAT L17); pokój — ciepłe
światło dzienne z boku, miękkie (BEAT L17). Kontrast zimne → ciepłe na cięciu UJ14-04 → UJ14-05 — w każdym prompcie
właściwa barwa. Format „kadru telewizyjnego” (pasek, kompresja) tylko w montażu (Q-07).

## 2. Postacie (opis stroju z obrazów referencyjnych, nie ze scenariusza)

| Postać | Referencje | Wygląd do promptu |
|---|---|---|
| Epidemiolog (ok. 50) | `EPIDEMIOLOG_50_glowny` (en face: UJ14-02, UJ14-03), `_3_4_prawo` (UJ14-01, UJ14-04: ciało zwrócone w prawo kadru), `_3_4_lewo` nie używać; `_sylwetka` tylko kontrolnie | kobieta ok. 50 lat, zmęczona twarz z drobnymi zmarszczkami, bez makijażu; ciemnobrązowe włosy do linii szczęki, cieniowane, lekko potargane, z wyraźnym siwym pasmem przy skroni; brązowe oczy; granatowo-grafitowa marynarka (rozpięta), pod nią szary T-shirt z okrągłym dekoltem; ciemnoszare spodnie, czarne płaskie buty (pod biurkiem, niewidoczne); bez biżuterii, bez mikrofonu i słuchawki (nie ma ich na referencji — nie dodawać) |
| Karolina (19) | `KAROLINA_19_profil_lewo` (UJ14-06/07: patrzy w lewo kadru), `_3_4_lewo` (pomocniczo), `_glowny` (twarz); `_tyl` nie potrzebny | długie ciemnobrązowe włosy za ramiona, rozpuszczone, grzywka na bok; brązowe oczy; oliwkowozielona koszula-kurtka (overshirt) z dwiema kieszeniami na piersi, rozpięta, rękawy podwinięte do łokci; pod nią kremowa koszulka z dekoltem w szpic; jasnobeżowe spodnie do kostek; szaro-beżowe tenisówki |
| Rekwizyty spoza referencji (w KAŻDYM prompcie) | — | studio: ciemne krzesło z oparciem za środkiem biurka (po przygotowaniu referencji); pokój: smartfon w gładkim ciemnym etui (PROPOZYCJA; nieopisany w SCEN — LK-02), w PRAWEJ ręce Karoliny |
| Michał | — | tylko jako nadawca wiadomości (tekst w montażu) i jako ten, do kogo Karolina dzwoni; NIE pojawia się w kadrze |
| Prowadzący, dziennikarz, ekipa | — | nikogo (RZ-02, Q-03 A); „EXACTLY ONE person in the whole studio, no camera operator” |

Głos: Audio 1 = `media/elevenlabs_nowe/E01/E01-W05-001.mp3` (E01-W05-001), „the epidemiologist (voice of Audio 1)”; tylko w
UJ14-02 i UJ14-03. W ujęciach z Karoliną nikt nie mówi.

## 3. Ciągłość rekwizytów (stan na początku i końcu każdego ujęcia)

| Rekwizyt / stan | UJ14-01 | UJ14-02 | UJ14-03 | UJ14-04 | UJ14-05 | UJ14-06/07 |
|---|---|---|---|---|---|---|
| Krzesło w studiu | Epidemiolog siedzi na nim cały klip | siedzi (krzesło poza kadrem) | siedzi (poza kadrem) | siedzi | — | — |
| Dłonie Epidemiolog | obie płasko na blacie, nieruchome | na blacie u dolnej krawędzi kadru, bez gestów | poza kadrem (ramiona nieruchome) | na blacie, nieruchome | — | — |
| Wzrok Epidemiolog | 0–1,5 s w blat; od 3,0 s w prawo kadru (kamera 1) | w obiektyw (kamera 1) | w obiektyw; 5,74–6,16 s na ułamek w dół i z powrotem | 0–3,0 s w prawo kadru (kamera 1); 3,0–5,0 zsuwa się w bok i w dół | — | — |
| Blat biurka | pusty | pusty | poza kadrem | pusty | — | — |
| Kamera na statywie | w kadrze z lewej, nieruchoma, bez operatora | poza kadrem | poza kadrem | jak UJ14-01 | — | — |
| Ściana wideo | niebieskie trójkąty, bez tekstu, obraz się nie zmienia | j.w. (nieostra) | j.w. (nieostra) | j.w. | — | — |
| Telefon Karoliny | — | — | — | — | w PRAWEJ ręce na wysokości piersi, ekran do niej (do kamery), nieruchomy; ekran jasny, czat bez liter; 5,0–5,8 s prawy kciuk stuka; od 6,0 s stan łączenia | start: PRAWA ręka trzyma telefon przy PRAWYM uchu (strona bliższa kamerze), ekran ciemny; 6,0–7,5 s opuszcza go na udo; koniec: telefon w prawej dłoni na prawym udzie, ekran ciemny, u dolnej krawędzi kadru |
| Karolina — pozycja | — | — | — | — | poza kadrem (tylko dłoń); siedzi na brzegu łóżka | siedzi na brzegu łóżka, profil w lewo, cały klip; nie wstaje |
| Drzwi | studio: brak w kadrze, nikt nie wchodzi | brak | brak | brak | pokój: zamknięte, poza kadrem | zamknięte, poza kadrem |
| Napisy, pasek, „Michał”, 09:47, T01, „Calling…” | tylko montaż | tylko montaż | tylko montaż | tylko montaż | tylko montaż (nakładka na nieruchomy ekran) | — |

## 4. Karty ujęć

Oznaczenia: **czas klipu** = sekundy od początku generowanego klipu (z zapasem przed mową, wycinanym w montażu). „Okno ust” =
jedyny czas, gdy dana osoba porusza ustami. Każdy prompt zawiera: barwę z sek. 1, opis postaci i rekwizytów z sek. 2,
„EXACTLY ONE person, she appears ONCE, nobody close to the camera, no shoulder or head in the foreground”, „No cut inside the
clip”, „no text, no letters, no numbers, no logos, no captions, no news ticker on screen”, „no music”, w studiu „she stays
seated, never stands up, no camera operator”, w pokoju „she stays seated on the edge of the bed, never stands up, the room
door stays closed”.

### UJ14-01 — studio, Epidemiolog przy biurku, przed wypowiedzią (bez mowy) — 4 s
- **Kadr:** plan ogólny studia (`M08…glowny` po dodaniu krzesła, sek. 5): statyw z kamerą w lewym dolnym rogu, biurko w
  środkowej-prawej części, ściana wideo za nim, trzy panele światła u góry. Kamera STATYCZNA, wysokość oczu. Epidemiolog ok.
  1/5 wysokości kadru (od pasa w górę nad blatem). Klatka startowa z sek. 5 (krok 2).
- **Start:** Epidemiolog już siedzi za środkiem biurka (nie wchodzi w kadr), plecami do ściany wideo, przodem na południe,
  w 3/4 (`_3_4_prawo`); obie dłonie płasko na blacie; wzrok w blat, powieki ciężkie.
- **Sekunda po sekundzie:** 0–1,5 patrzy w blat, nieruchoma, lekki oddech; 1,5–3,0 powoli unosi wzrok w stronę kamery 1
  (poza kadrem, w prawo kadru), głowa prawie nieruchoma, brwi proste; 3,0–4,0 jeden krótki wdech nosem (ramiona unoszą się
  minimalnie), szczęka lekko napięta, usta zamknięte.
- **Okno ust:** brak (usta zamknięte cały klip).
- **Dźwięk:** tło studia: cisza pomieszczenia z odległym, rzadkim szmerem (BEZ wentylacji, szumu i buczenia — kontrola pasma
  < 200 Hz); cichy wdech ok. 3,5 s (z klatek). Brak muzyki i jingla (DZW L31). Wejście ze Sceny 8: CUT (PT-1 planu); cisza
  Sceny 8 przechodzi w tło studia od pierwszej klatki.
- **Koniec:** siedzi za środkiem biurka, dłonie na blacie, wzrok w prawo kadru (kamera 1), usta zamknięte.
- **NIGDY:** nikt przy kamerze na statywie ani nigdzie w studiu; statyw się nie rusza; ściana wideo bez tekstu, logo, mapy i
  twarzy; Epidemiolog nie mówi, nie wstaje, nie wchodzi w kadr; brak paska.
- **Kontrola:** jedna osoba; krzesło za nią stałe; brak tekstu na ścianie i biurku.

### UJ14-02 — „Śmiertelność u mężczyzn… jest bliska stuprocentowej.” (okno Epidemiolog) — 8 s

> **[ECHO-111 7A]** Scenariusz: „…jest bardzo wysoka.” — opis ust, okno i cięcie poniżej dotyczą starego nagrania (brak audio nowej wersji); do przeliczenia po nowym nagraniu (A0.2).
- **Kadr:** plan średni z kamery 1 (`M08…widok_N`), na wprost, Epidemiolog centralnie od pasa w górę (głowa, barki, górna
  część tułowia), krawędź blatu i dłonie u dolnej krawędzi kadru, ściana wideo za nią lekko nieostra. Kamera STATYCZNA, bez
  najazdu. Inny plan i kąt niż UJ14-01. Referencja postaci `_glowny`.
- **Start:** jak koniec UJ14-01, ale już patrzy prosto w obiektyw (kamera 1); dłonie na blacie, usta zamknięte.
- **Sekunda po sekundzie:** 0–1,4 patrzy w obiektyw, nieruchoma, usta zamknięte (zapas); 1,50–7,28 **mówi** płasko, sucho,
  zmęczonym głosem, bez wstępu i bez gestów, głowa prawie nieruchoma, brwi proste; krótkie pauzy przy myślnikach ok.
  3,17–3,28 i 5,52–5,77 (z pliku: 1,67–1,78 i 4,02–4,27 s) — usta na chwilę zamknięte; jedno powolne mrugnięcie ok. 4,3;
  ostatnie słowo „stuprocentowej” wolniej i niżej; 7,28–8,00 usta zamknięte, szczęka zaciśnięta, wzrok trzyma obiektyw.
- **Okno ust (wariant A, z pliku dopasowania — przepisane dokładnie):** EPIDEMIOLOG W05-001 1.50–8.00 (ciąg dalej) = pierwsze
  6,50 s pliku. Uwaga: od 7,28 do 7,85 w tym oknie jest pauza zdaniowa (usta zamknięte), a 7,85–8,00 to już początek „Wirus”
  — klip kończyłby się na pierwszej sylabie drugiego zdania.
- **Okno ust (wariant B, zalecany, D1):** 1.50–7.28 (= plik 0,00–5,78: K01a+K01b+K01c, mowa 5,78 s); 7,28–8,00 usta
  zamknięte. Cięcie do UJ14-03 w pauzie zdaniowej (plik 5,78–6,35 s; plan 3C: „CUT w pauzie po stuprocentowej”).
- **Dźwięk:** głos (Audio 1), tło jak UJ14-01; brak SFX; wydech nosem po „stuprocentowej” jest w nagraniu (nie dokładać).
- **Koniec:** siedzi centralnie, patrzy w obiektyw, dłonie na blacie (A: usta w ruchu; B: usta zamknięte).
- **NIGDY:** nie gestykuluje, nie dotyka twarzy ani włosów, nie kiwa głową; nikt drugi w kadrze; brak paska i napisów.

### UJ14-03 — „Wirus rozpoznaje sekwencję chromosomu Y. Nie mamy leczenia przyczynowego. Pracujemy.” (okno Epidemiolog) — 8 s (zamiast 14)
- **Kadr:** zbliżenie z kamery 1 (głowa i barki, twarz ok. 1/2 wysokości kadru), na wprost, tło: nieostra niebieska ściana
  wideo. Kamera STATYCZNA, bez najazdu. Dłonie i blat poza kadrem. Zmiana planu wobec UJ14-02 wyraźna (D3). Referencja
  postaci `_glowny`.
- **Start:** patrzy w obiektyw, ten sam wyraz twarzy co na końcu UJ14-02, usta zamknięte.
- **Sekunda po sekundzie (wariant B):** 0–0,9 patrzy w obiektyw, usta zamknięte (zapas wycinany w montażu); 1,00–3,54
  **mówi** „Wirus rozpoznaje sekwencję chromosomu Y.” spokojniej, wyjaśniająco, nadal sucho; ok. 2,5 jedno powolne
  mrugnięcie; 3,54–4,09 pauza, usta zamknięte; 4,09–5,74 **mówi** „Nie mamy leczenia przyczynowego.” niżej i wolniej, brwi
  minimalnie unoszą się i ściągają ku środkowi przy „Nie mamy”; 5,74–6,16 pauza: oczy opuszczają się na ułamek sekundy i
  wracają do obiektywu, cichy wydech nosem; 6,16–6,71 **mówi** „Pracujemy.” cicho, nisko; 6,71–8,00 usta zamknięte, twarz
  bez ruchu — bez uśmiechu, bez kiwnięcia, wzrok w obiektyw.
- **Okno ust (wariant A, z pliku dopasowania — przepisane dokładnie):** EPIDEMIOLOG W05-001 1.00–6.56 (= plik 6,50–12,06;
  start w środku słowa „Wirus”); pauzy przesunięte o -0,15 s względem wariantu B (3,39–3,94 i 5,59–6,01).
- **Okno ust (wariant B, zalecany, D1):** 1.00–6.71 (= plik 6,35–12,06; mowa 5,71 s; pauzy 3,54–4,09 i 5,74–6,16).
  Granice pauz z pomiaru lokalnego — potwierdzić odsłuchem (sek. 5, krok 6).
- **Dźwięk:** głos (Audio 1, dalszy ciąg tego samego pliku — bez nowego startu linii); po „Pracujemy.” tylko tło studia
  (początek ciszy Z04).
- **Koniec:** zbliżenie, patrzy w obiektyw, usta zamknięte, twarz nieruchoma.
- **NIGDY:** nie uśmiecha się, nie płacze, nie kiwa głową, nie odwraca wzroku poza opisany ułamek sekundy; kamera się nie
  zbliża; brak tekstu.

### UJ14-04 — cisza w studiu (bez mowy) — 5 s
- **Kadr:** plan ogólny jak UJ14-01 (`M08…glowny`, ten sam kadr — plan chce, żeby cisza była widoczna jako brak ruchu;
  UJ14-01 i UJ14-04 nie sąsiadują, więc nie ma „urwanej klatki”). Kamera STATYCZNA, bez najazdu i bez ruchu. Może startować
  z tej samej klatki startowej co UJ14-01 (sek. 5, krok 2), z wzrokiem już w prawo kadru.
- **Start:** siedzi za środkiem biurka w 3/4 (`_3_4_prawo`), dłonie na blacie, wzrok w prawo kadru (kamera 1), usta zamknięte.
- **Sekunda po sekundzie:** 0–3,0 całkowicie nieruchoma, wzrok na kamerę 1, oddech ledwie widoczny; 3,0–5,0 wzrok powoli
  zsuwa się w bok i w dół (na blat po lewej stronie kadru), twarz i dłonie bez zmian; nikt nie wchodzi, nic się nie rusza.
- **Okno ust:** brak (usta zamknięte cały klip).
- **Dźwięk:** to samo tło studia bez zmiany poziomu; bez westchnienia, kaszlu i muzyki (DZW L31, L68).
- **Koniec:** siedzi nieruchomo, wzrok w dół; ostatnia klatka studia. Wyjście: CUT do UJ14-05 (BEAT L49), tło studia
  kończy się na ostatniej klatce.
- **NIGDY:** nikt się nie odzywa ani nie reaguje (bez prowadzącego, RZ-02); Epidemiolog nie mówi, nie wstaje, nie kaszle;
  statyw i ściana wideo bez zmian; brak tekstu.

### UJ14-05 — telefon Karoliny: wiadomość od Michała, wybiera numer (insert, bez mowy) — 8 s
- **Kadr:** insert: ekran telefonu wypełnia większość kadru (zbliżenie), kamera STATYCZNA, ciepłe światło dzienne z boku;
  tło wokół telefonu nieostre (jasny dywan / podłoga pokoju M16, bez kształtów postaci). Kamera z przodu ekranu — BEZ
  ramienia i głowy Karoliny na pierwszym planie. Klatka startowa z sek. 5 (krok 3).
- **Start:** telefon w PRAWEJ dłoni Karoliny (widać dłoń od nadgarstka: cztery palce z tyłu i z boku obudowy, kciuk z boku
  ekranu), trzymany pionowo i nieruchomo; ekran jasny: układ czatu — jeden dymek odebranej wiadomości, pasek z nazwą u góry,
  ale BEZ liter, cyfr i ikon z tekstem (puste szare/jasne pola). Rękaw: oliwkowa kurtka podwinięta przy nadgarstku.
- **Sekunda po sekundzie:** 0–5,0 telefon nieruchomy, ekran bez zmian (w montażu: 0,5–4,2 s wiadomość T01, nazwa „Michał”,
  09:47 — okno czytania z planu 0,5–4,17 s); 5,0–5,8 prawy kciuk spokojnie przesuwa się nad ekran i stuka w pole kontaktu u
  góry (bez pośpiechu, dłoń się nie trzęsie); 5,8–6,8 kciuk wraca na bok obudowy; 6,0 ekran zmienia się na stan łączenia
  (jednolity ciemniejszy ekran z okrągłym polem pośrodku, bez napisów); 6,8–8,0 telefon nieruchomy, stan łączenia.
- **Okno ust:** n/d (brak twarzy).
- **Dźwięk:** cisza pokoju (bez szumu); krótkie stuknięcie w ekran na zmierzoną klatkę dotyku (ok. 5,8 s); krótki dźwięk
  wybierania ok. 6,0–6,8 (BEAT L56, czasy z klatek); muzyki brak. Na cięciu z UJ14-04 tło studia → cisza pokoju.
- **Koniec:** telefon w prawej dłoni, ekran w stanie łączenia, kciuk z boku obudowy.
- **NIGDY:** nie widać twarzy, drugiej dłoni ani innej osoby; telefon nie zmienia ręki i nie wypada; na ekranie żadnych
  liter, cyfr, emotek i logo; ekran nie przechodzi w inną aplikację; dłoń ma pięć palców, kciuk nie przenika przez ekran.
- **Kontrola:** czy ekran jest nieruchomy 0–5,0 s (nakładka tekstu w montażu); palce i kciuk co 0,1 s w 5,0–6,8 s.

### UJ14-06/07 — sygnał, sygnał, poczta głosowa; odkłada telefon, patrzy w ścianę (bez mowy) — 11 s (jeden klip zamiast dwóch)
- **Kadr:** zbliżenie Karoliny w profilu (`KAROLINA_19_profil_lewo`, twarz zwrócona w LEWO kadru), od klatki piersiowej w
  górę, z zapasem miejsca u dołu na dłoń z telefonem na udzie; kamera STATYCZNA na wysokości oczu, z jej prawej strony,
  prostopadle do kierunku spojrzenia. Tło za nią (prawa część kadru): nieostry fragment pokoju M16 z ciepłym światłem
  dziennym z okna; przy lewej krawędzi kadru, nieostro, jasna gładka ściana, w którą patrzy. Bez ramienia ani głowy na
  pierwszym planie. Pierwsza klatka z sek. 5 (krok 4); opcjonalnie ostatnia klatka (tryb klatek).
- **Start:** siedzi na brzegu łóżka, plecy proste i spięte; PRAWA ręka trzyma telefon przy PRAWYM uchu (strona bliższa
  kamerze; dłoń nie zasłania oczu), ekran ciemny; wzrok przed siebie w lewo kadru, brwi lekko uniesione w oczekiwaniu, usta
  zamknięte.
- **Sekunda po sekundzie:** 0–0,5 nieruchoma, czeka; 0,5–1,5 pierwszy sygnał — bez ruchu, oddech wstrzymany (ramiona
  nieruchome); 1,5–3,0 czeka, nadal wstrzymany oddech; 3,0–4,0 drugi sygnał — brwi ściągają się ku środkowi, jedno
  przełknięcie (ruch szyi, usta zamknięte); 4,5–5,0 sygnał urwany, krótki ton poczty głosowej — brwi opadają, usta zaciskają
  się, szczęka napięta; 5,0–6,0 bez ruchu, płytki wydech nosem; 6,0–7,5 PRAWĄ ręką powoli opuszcza telefon od ucha w dół i
  kładzie dłoń z telefonem na prawym udzie (telefon u dolnej krawędzi kadru, ekran ciemny), powieki opadają o ułamek;
  7,5–9,0 patrzy w ścianę po lewej, brwi nieruchome, usta zamknięte; ok. 8,5 jedno powolne mrugnięcie; 9,0–10,0 minimalne
  zaciśnięcie ust i ruch żuchwy; 10,0–11,0 nieruchoma, płytki oddech (w montażu: DISSOLVE do P4 na tej sekundzie, PT-2).
- **Okno ust:** brak — usta ZAMKNIĘTE cały klip (Karolina nie mówi; poczta głosowa bez słów, Q-09 A).
- **Dźwięk (na zmierzone klatki / z planu):** sygnał 1 ok. 0,5–1,5; sygnał 2 ok. 3,0–4,0; urwanie i ton poczty głosowej ok.
  4,5–5,0 (dźwięk z głośnika telefonu, przytłumiony); cisza pokoju do końca; ciche stuknięcie/szelest, gdy dłoń z telefonem
  dotyka uda — na zmierzoną klatkę (ok. 7,5 s); bez westchnienia na głos, bez muzyki (muzyka P4 dopiero po dissolve, DZW L32).
- **Koniec:** siedzi w profilu, patrzy w ścianę po lewej, telefon w prawej dłoni na udzie, ekran ciemny; drzwi zamknięte.
- **NIGDY:** nie mówi, nie płacze, nie wstaje, nie odwraca się do kamery; telefon nie zmienia ręki, nie świeci po opuszczeniu,
  nie znika; nikt nie wchodzi, drzwi się nie otwierają; nikt drugi w kadrze; brak tekstu; kamera się nie rusza.
- **Kontrola:** usta zamknięte co 0,1 s na wycinku ust (żadnego „mówienia” przy sygnałach); dłoń i telefon w 6,0–7,5 s co
  0,1 s (palce, telefon nie przenika przez udo).

## 5. Przygotowanie przed generowaniem (tanie kroki, do zgody właściciela)

1. **Referencja studia z krzesłem** (Seedream na bazie `M08…glowny` i `M08…widok_N`, 2 obrazy, ok. 0,08 USD): ciemne krzesło
   z oparciem za środkiem biurka, reszta bez zmian. To ten sam krok co w karcie T-10 (sek. 5, krok 1) — jeśli zrobiony,
   koszt 0 USD.
2. **Klatka startowa studia** (Seedream, ok. 0,04 USD): Epidemiolog siedzi za biurkiem, kadr `glowny`, strój z sek. 2 — dla
   UJ14-01 i UJ14-04 (jedna klatka na oba). Opcjonalnie klatka planu średniego z kamery 1 dla UJ14-02 (ok. 0,04 USD).
3. **Klatka startowa insertu** (Seedream, ok. 0,04 USD): prawa dłoń z telefonem w ciemnym etui, ekran z układem czatu bez
   liter, ciepłe światło, tło M16 nieostre. Odpada przy D5 = B (insert jako grafika montażowa).
4. **Pierwsza klatka UJ14-06/07** (Seedream na bazie `M16…glowny` + `M16…widok_E` + `KAROLINA_19_profil_lewo`, ok. 0,04 USD):
   Karolina siedzi na brzegu łóżka w profilu w lewo, telefon przy prawym uchu; opcjonalnie ostatnia klatka (telefon na
   udzie, ekran ciemny), ok. 0,04 USD. Do akceptacji przed wideo.
5. **Brakujące referencje:** lokacje (M08, M16) i postacie (EPIDEMIOLOG_50, KAROLINA_19) są. Brak: krzesła w studiu (krok 1),
   telefonu Karoliny (opisywany w promptach; po kroku 3/4 klatka staje się wzorem telefonu także dla Sceny 10 i T-7).
   Widoki M16 są niespójne (okno na każdym) — dlatego jedna klatka startowa zamiast składania z widoków.
6. **Odsłuch E01-W05-001** (12,51 s pliku, mowa netto 0,00–12,06): 20 słów w 12,06 s = 1,66 słowa/s przy celu 8,0 s
   (+4,06 s) — wolno, ale zgodnie z „zmęczona” (plan zakładał 2,5 sł/s); nagranie nie jest podejrzane treściowo (długość
   pasuje do 4 zdań z pauzami). Do potwierdzenia uchem granice z pomiaru lokalnego: myślniki 1,67–1,78 i 4,02–4,27 s; pauza
   po „stuprocentowej.” 5,78–6,35 s; po „chromosomu Y.” 8,89–9,44 s; po „przyczynowego.” 11,09–11,51 s; koniec mowy 12,06 s.
   Bez kosztu.

Razem obrazy: 5–7 × ok. 0,04 = ok. 0,20–0,28 USD (2–4 obrazy = ok. 0,08–0,16 USD, jeśli krzesło już jest z T-10 i D5 = B).

## 6. Długości i koszt (Seedance 2.5 Flash 480p, ok. 0,0675 USD/s)

| Ujęcie | Plik dopasowania (s) | Karta (s) | Koszt karty (USD) |
|---|---|---|---|
| UJ14-01 | 4 | 4 | 0,27 |
| UJ14-02 | 8 | 8 | 0,54 |
| UJ14-03 | 14 | 8 | 0,54 |
| UJ14-04 | 5 | 5 | 0,34 |
| UJ14-05 | 8 | 8 | 0,54 |
| UJ14-06/07 | 6 + 5 = 11 | 11 | 0,74 |
| **Razem wideo** | **50 s (ok. 3,38 USD)** | **44 s** | **ok. 2,97 USD** |
| Wariant D5 = B (UJ14-05 jako grafika montażowa) | | 36 s | ok. 2,43 USD |
| Obrazy przygotowawcze (sek. 5) | | 5–7 obrazów | ok. 0,20–0,28 USD |

Wariant A/B okien (D1) nie zmienia długości klipów. Po montażu (wycięte zapasy) wstawka ma ok. 45–47 s (plik dopasowania:
47,1 s); deklarowane 60 s (Q-01) — bez zmian, nie dopisuję treści.

Generowanie: po jednym ujęciu, każde pokazane osobno (§11), tylko na wyraźne polecenie z kwotą.

**Decyzje dla właściciela:** D1 — podział kwestii: A (okna z pliku dopasowania; UJ14-02 kończy się na pierwszej sylabie
„Wirus”, UJ14-03 zaczyna w środku słowa) czy B (cięcie w pauzie po „stuprocentowej.”, zalecane). D2 — UJ14-06 i UJ14-07
jako jeden klip 11 s (zalecane) zamiast dwóch z tej samej osi. D3 — UJ14-02 → UJ14-03 z tej samej osi kamery 1 (mówi do
obiektywu) mimo §3, jak D3 w T-10. D4 — miejsce Karoliny: jej pokój M16, siedzi na brzegu łóżka (LK-02; Q-04 A — twarz w
profilu). D5 — insert telefonu: A generowany (ekran bez liter + nakładka) czy B grafika montażowa (0 USD). Otwarte z planu
bez zmian: Q-01 (60 s vs ok. 45 s), Q-02 (mowa PL z nagrania zamiast EN — do potwierdzenia), Q-05, Q-06 (treść wiadomości;
RZ-06 z Sceną 10), Q-07, Q-08 (PK1–PK3 nie wliczone), Q-09, Q-10, Q-11, Q-12.

## 7. Kontrola każdego wygenerowanego ujęcia (zanim pokażę właścicielowi)

1. Cały klip od 0 s w pełnej rozdzielczości, co 0,25 s; w UJ14-05 i UJ14-06/07 dodatkowo 10 kl./s na wycinku dłoni z
   telefonem (5,0–6,8 s i 6,0–7,5 s).
2. Epidemiolog siedzi cały czas, sylwetka nie nachodzi na biurko, krzesło nie znika; Karolina siedzi na brzegu łóżka cały
   klip, telefon nie przenika przez udo ani dłoń.
3. Liczba osób = 1 w każdym ujęciu (także przy statywie i w głębi studia; w insercie tylko jedna dłoń); nikt nie jest
   zdublowany; strój i włosy jak na referencjach; Karolina patrzy w lewo kadru.
4. Drzwi: w studiu brak, w pokoju zamknięte i poza kadrem — nikt nie wchodzi; ściana wideo i ekran telefonu bez tekstu,
   cyfr i logo; ekran telefonu nieruchomy 0–5,0 s (nakładka).
5. Usta: pomiar na wycinku ust co 0,1 s; plik audio przesuwany do ruchu ust (bez ponownego generowania); w UJ14-01, -04 i
   -06/07 usta zamknięte cały klip; stuknięcie, wybieranie, sygnały, ton poczty i stuknięcie telefonu o udo na zmierzonych
   klatkach.
6. Rekwizyty zgodne z tabelą w sek. 3 na początku i na końcu klipu (pusty blat; telefon w prawej ręce; ekran ciemny po
   przyłożeniu do ucha).
7. Po miksie: strumień audio i poziom > -60 dB; tło studia i pokoju bez buczenia (pasmo < 200 Hz); muzyki brak; DISSOLVE do
   P4 tylko w montażu na ostatniej sekundzie UJ14-06/07.
