# E01 — Wstawka medialna T-7 (ekrany, kolejki, telefon Karoliny): karty ujęć z rozpisaniem sekunda po sekundzie

> **ZERO-DOC-12/R1** · T−7 zamyka odcinek 2 po S11. Polsat, TVN24 i CNN kolejno z głosem. Różne studia i budynki. W razie rozbieżności pierwszeństwo mają [decyzje montażowe](../../../docs/produkcja/ODCINKI_01_02_MONTAZ.md) i [testy Q01–Q15](../../../docs/produkcja/QA_ODCINKI_01_02.md). Starsze zatwierdzenia dotyczą ówczesnych wersji.


Polecenie właściciela (2026-12-06): „tak dokładnie musisz opisywać wszystkie sceny na podstawie obecnych błędów […] sekundę po
sekundzie, co się ma dziać, co ktoś ma robić, jak ma otwierać, jak ma przechodzić, skąd ma wchodzić”.

Podstawa: plan `docs/produkcja/ujecia/UJ10_wstawka_t7.md` (sek. 2, 3A–3G, 4, 5, 6; teksty ekranowe T01–T04, kolejność,
źródła), rejestr błędów `INSTRUKCJA_unikanie_bledow_generowania_wideo.md` (§0, §3, §9, §10, §11, §12, §14, dodatki ECHO-103),
wzór `KARTY_UJEC_P1.md`. **Audio:** w `docs/produkcja/wideo/E01_ujecia_dopasowane_do_audio.md` NIE MA sekcji
„## UJ10_wstawka_t7”, a w `docs/produkcja/audio/E01_czasy_realne.json` nie ma żadnego wpisu „WSTAWKA MEDIALNA T-7”
(są tylko T-10, T-5, T-1) — zgodnie z planem (SCEN L588–L603: nikt nie mówi). W całej sekwencji **nie ma okien ust**.
Referencje obejrzane (zestawione na roboczych planszach poza repo): `media/referencje/miejsca/M11_*`, `M12_*`, `M08_*`, `M16_*`,
`media/referencje/postacie/KAROLINA_19_*` oraz wycinki drzwi z `M11…widok_N` i `M12…glowny`.
Ten plik niczego nie generuje i nic nie kosztuje.

## A0. Przegląd po produkcji scen 0–6 i wstawki T−10 (ZERO-E01-UJECIA-014, 2026-12-07)

**Sekwencja w filmie:** wstawka T−7 (UJ10), w filmie po scenie 9, przed sceną 10 (`docs/produkcja/NUMERACJA_SCEN_E01.md`).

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

- **Pasek T02 — nowy tekst ze scenariusza:** „WIRUS Y -- ŚMIERTELNOŚĆ BARDZO WYSOKA U HOSPITALIZOWANYCH MĘŻCZYZN” (66 znaków; było „BLISKA 100%”, 64 znaki) — czytanie 0,5–4,90 s ujęcia (15 zn./s), mieści się w 6 s; plan UJ10 i sek. 4 tej karty mają stare brzmienie [ECHO-111 7A; scenariusz E01, wstawka T−7].
- **Każdy pasek tylko na swoim ujęciu** (T01 na UJ10-01, T02 na UJ10-02, T03 na UJ10-03) — znika na cięciu, nie przechodzi na następne ujęcie [ECHO-194].
- **Dżingiel:** w bibliotece jest wersja robocza `media/muzyka/E01/E01_M_wstawkaT7_dzingiel_TV_v1.mp3` (inny nadawca niż T−10) — najpierw odsłuch właściciela, generowanie nowych tylko po odrzuceniu [ECHO-166 Q11 B, ECHO-169, ECHO-179]; wejście bez rampy 0,5 s [ECHO-193].
- **Telefon Karoliny:** ten sam model i to samo etui we wstawkach T−7, T−5 i w scenach 12 i 14; PROPOZYCJA (nie decyzja): liczba widocznych dłoni = 2 i stała w ujęciu — rozwinięcie zasady stałej liczby rekwizytów [ECHO-182 dotyczy kartek; N9 oceny].
- Pozostałe ujęcia (kolejki, apteka) — przejrzano, bez zmian poza A0.1.

### A0.3 Aktualizacja przed klatkami (PRZYGOTOWANIE-sc9-T7, 2026-12-09)

Nadrzędna wobec A0.1–A0.2 i sek. 0–7 tam, gdzie się różni. Treść wstawki bez zmian. Analiza:
`docs/produkcja/wideo/ANALIZA_gotowosci_scena9_Oslo_i_T7.md`; brief klatek: `docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc9_T7.md`.
Kopia karty sprzed zmian: `docs/produkcja/wideo/_kopie_przed_PRZYGOTOWANIE-sc9-T7/KARTY_UJEC_wstawka_T7.md`.

**1. Zgodność ze scenariuszem (L1445–L1461).** Brak kwestii mówionych (ECHO-209/210 bez wpływu). T01 (65 zn.), T02 (66 zn.,
ECHO-111 7A), T03 (31 zn.), T04 (118 zn.) zgodne. T04: przy 15 zn./s czytanie do ok. 8,37 s (karta: 8,70 s) — wyrównanie w
montażu, klatek nie dotyczy. „WHO” na pasku literowo; zapis fonetyczny tylko w nagraniach (ECHO-189) — nagrań brak.

**2. Telefon Karoliny — sprzeczność źródeł (DO DECYZJI D-T7-7) [B-030, B-184; K-08, K-26].** Sek. 2 tej karty: „czarny
smartfon bez etui” (PROPOZYCJA); A0.2 i karty T−5 / sc. 14: „to samo / ciemne etui”; A06 RW-05a: jeden telefon we wszystkich
scenach. Zaakceptowany film sceny 2 (`media/E01_ADAM_sceny_finalne/E01_SCENA02_ADAM_Nowy_Swiat_Michal_i_Karolina_v2.mp4`):
w dłoni telefon z **jasnoniebieskim tyłem** (ok. 47 s), na murku ciemny front z **różowo-miedzianą ramą** (ok. 40 s). Wariant
domyślny wg zasady „film = prawda” (ECHO-111): ciemny ekran z cienką ramką, różowo-miedziana rama boczna, tył jasnoniebieski,
bez logo; ten sam w T−5 i sc. 12, 14.
Zastępuje opis z sek. 2 do czasu decyzji.

**3. Liczba osób — „whole frame” [B-006, B-007; K-03; ocena briefu sc. 7–8 r1 U3].** UJ10-01…03: zero osób (w studiu i przed
ekranem). UJ10-04: „EXACTLY 13 people in the whole frame”. UJ10-05: „EXACTLY 6 people in the whole frame”. UJ10-06: zero osób,
zero dłoni. UJ10-07: jedna osoba — tylko dwie dłonie Karoliny (dziesięć palców), bez twarzy i włosów.

**4. Stan ust w klatkach startowych [B-113; K-17].** Statyści: usta zamknięte, nikt nie mówi widocznie, twarze daleko (tył,
profil). Karolina: twarz poza kadrem.

**5. Referencje — ostrzeżenia [ocena briefu sc. 7–8 r2 N1].** Dłonie Karoliny tylko z `KAROLINA_19_glowny` i `_3_4_prawo`;
NIE `AGA_P3_19_*` (inna postać w tym samym wieku, podobne ciemne włosy). Ekrany: tylko `M08_…_widok_N` i `_widok_W`; klatki
T−10 (prezenterka) nie są wzorem — studio na ekranach jest PUSTE (D3).

**6. Zakazy w każdym poleceniu.** Zero liter, cyfr, logo, flag, pasków i znaczków stacji w obrazie (paski T01–T03, T04, 18:23
tylko montaż) [B-060, B-062, K-13, K-35]; drzwi szpitala i apteki zamknięte [G-05]; kartki na drzwiach szpitala puste; bez
maseczek (Q-07 A); nikt w oliwkowej kurtce ani w żółtym swetrze z naszywką [B-009; K-04]; bez ukłonu (ogólnie) [ECHO-190];
16:9 bez pasów [K-14]; strony w układzie kadru [K-27].

**7. Klatki do zrobienia.** 7 ujęć = 7 klatek startowych (UJ10-01…07), trybu klatek brak; obrazy bazowe: stacja 2 (z
`M08_…_widok_N`), stacja 3 (z `M08_…_widok_W`), apteka ze stojakiem (z `M12_…_glowny`) — sek. 5 pkt 1–2. Pierwsza klatka
UJ10-06 pełni rolę referencji telefonu (sek. 5 pkt 4) dla UJ10-07.

**8. Decyzje otwarte i zależne ujęcia** (ta sama lista w nagłówkach bloków briefu, w briefie sek. 6 i w analizie sek. 6):
- D-T7-3 — puste studio na ekranach: BT1, BT2, UJ10-01…03.
- D-T7-4 — bez krzyża aptecznego i znaku szpitala: BT3, UJ10-04, -05.
- D-T7-5 — otoczenie Karoliny o 18:23 (ciemne nieostre tło, daleka ciepła lampka): UJ10-06, -07.
- D-T7-6 — pora dnia kolejek (dzień jak M11/M12): BT3, UJ10-04, -05.
- D-T7-7 — wygląd telefonu (pkt 2): UJ10-06, -07.
- Nie zmieniają klatki: D-T7-1 (wariant A/B) — UJ10-01…03, -06; D-T7-8 (napis „T−7”, montaż) — żadne.

## 0. Co zmieniam względem planu UJ10 (i dlaczego — z rejestru błędów)

| Plan UJ10 | Zmiana | Błąd z rejestru, który to wymusza |
|---|---|---|
| 3G UJ10-01…03: „a dark empty lower-third bar” generowany w klipie | w obrazie ZERO paska i tekstu; dolna 1/4 kadru spokojna (ciemny front biurka studia), pasek T01–T03, logo i kompresja tylko w montażu | AN3 R-45 / §12 pkt 6: generator „dopisuje” litery w pustych polach; ECHO-103: napisy tylko w montażu |
| UJ10-01, -02, -03: trzy razy ten sam „pełny kadr ekranu” | UJ10-01 i -03 pełny kadr ekranu, ale UJ10-02 = odbiornik pod kątem ok. 25° z widoczną ramką; obraz na każdym ekranie inny (studio M08 w trzech barwach) | §11: nie więcej niż dwa kolejne ujęcia z tego samego planu i kąta; §3: ten sam punkt widzenia = „urwana klatka” |
| „Obraz serwisu bez rozpoznawalnych twarzy” — źródło obrazu nieokreślone (LK-03) | obraz na ekranach = PUSTE studio z referencji `M08` (bez prezenterki), nieostre; dwie inne stacje = warianty barwne M08 (Seedream, sek. 5) | ECHO-103: bez referencji generator wymyśla treść (twarze, mapy, logo, tekst z innego kraju); R02 L57: „jeśli w kadrach ekranów ma być studio, źródłem może być M08” |
| UJ10-04: kamera „z pewnej odległości”, wejście „w głębi po L”; referencja nieokreślona | widok `M11…widok_N` (fasada na wprost): kolejka równolegle do kadru, czoło przy schodach (lewa połowa), ogon wychodzi za PRAWĄ krawędź; drzwi szpitala ZAMKNIĘTE cały klip | §10: na `glowny` i `widok_W` jest niski murek na pierwszym planie z prawej — statyści „przenikaliby” przez niego; S2-A: drzwi muszą mieć jawny stan |
| UJ10-04 (3F): „dwie osoby rozmawiają półgłosem”, „kolejka przesuwa się o krok” | nikt nie porusza ustami w widoczny sposób (szmer tylko w dźwięku); krok do przodu wykonują wszyscy naraz w 1,5–2,3 s, na luce zostawionej w pierwszej klatce (nikt nie wchodzi do budynku) | §9: usta tylko w oknie mowy, a tu okien nie ma; S2-A: generator dopowiada przyczynę ruchu (otwarte drzwi, wychodzący ludzie) |
| UJ10-05: „pusty stojak na pierwszym planie po P … przy wejściu lub przez szybę” | stojak (pusty, gołe haczyki) STOI ZA SZYBĄ, w lewej połowie witryny; dodany najpierw na referencji `M12…glowny` (Seedream); kolejka po PRAWEJ od drzwi; drzwi apteki ZAMKNIĘTE cały klip | §10: element, którego nie ma na referencji, „pojawia się” lub znika; ECHO-103: „rekwizyt z akcji nie ma go na widoku miejsca” |
| UJ10-06: ekran telefonu „wypełnia kadr”, wiadomość i 18:23 w klipie | telefon LEŻY ekranem do góry na ciemnym blacie, widok z góry; dymek czatu pusty (kształty bez liter); tekst T04 i 18:23 nakładane w montażu na nieruchomy ekran | AN3 R-45 (generator psuje tekst); nakładka montażowa wymaga ekranu, który się nie porusza |
| UJ10-07: „kciuki piszą, tekst nieczytelny”, „ekran blednie” | kamera nisko z boku: ekran pod ostrym kątem (widać tylko poświatę), ostrość na kciukach; „blednięcie” = przenikanie PT-2 w montażu, nie w klipie; dokładnie dwie dłonie | ECHO-103 (dopowiadanie treści na ekranie); S2-I (dodatkowe kończyny/osoby) |
| Rekwizyty: telefon Karoliny, telefony statystów, stojak — „BRAK DANYCH” | tabela ciągłości (sek. 3); telefon Karoliny opisany w KAŻDYM prompcie UJ10-06 i -07 jednakowo | ECHO-103: rekwizyty znikają / zmieniają wygląd |
| Dźwięk: gwar kanałów, ulica, cisza pokoju | bez muzyki w klipie; tła bez buczenia (kontrola < 200 Hz); kroków przy kroku kolejki NIE dodajemy; stuknięcia kciuków na zmierzone klatki | S2 (buczenie tła); decyzja właściciela z sc. 2 (kroki przy spokojnym ruchu) |

## 1. Geografia miejsc (z obrazów referencyjnych)

**Ekrany telewizyjne (bez własnego miejsca, R02 L55/L57).** Odbiornik stoi na ciemnym, nieokreślonym tle (bez pokoju, bez
widzów — SCEN nie mówi, kto ogląda). Obraz na ekranie = studio `M08`: ciemne studio z kratownicą, trzy białe panele
światła u góry, wielka ściana wideo z niebieskimi trójkątami i białymi liniami (bez tekstu), biurko z białym blatem i
granatowym frontem w srebrnej ramie, kamera na statywie z lewej (`glowny`). Studio jest PUSTE (nikt nie siedzi). Granatowy
front biurka wypada w dolnej ćwiartce kadru — tam w montażu kładziemy pasek. Stacja 1 (TVN-odpowiednik) = barwy oryginalne
`M08…widok_N`; stacja 2 (TVN24-odpowiednik) = ten sam układ, ściana wideo ciemnoczerwono-grafitowa; stacja 3
(CNN-odpowiednik) = ściana wideo ciemnoszaro-biała. Drzwi: brak.

**Wejście szpitala (M11).** Jasnoszara, gładka fasada z płyt, dwa rzędy okien. Na `widok_N` (na wprost fasady): wejście w
lewej połowie kadru — podwójne drzwi szklane w ciemnej ramie pod płaskim daszkiem, daszek podparty JEDNYM betonowym słupem
po prawej stronie drzwi; na szybach drzwi dwie białe, PUSTE kartki (bez liter — tak mają zostać); przed drzwiami 4 stopnie
na całą szerokość wejścia, po PRAWEJ stronie schodów metalowa poręcz na niskim cokole; dalej w prawo gładki chodnik z
płyt wzdłuż fasady (wolna podłoga — tu stoi kolejka), przed nim szeroki, pusty plac z płyt. Drzwi szpitala: dwuskrzydłowe,
klamki pionowe przy środkowym styku skrzydeł; kierunek otwierania z obrazu nieustalony — w tej sekwencji drzwi są
ZAMKNIĘTE cały czas. Na `glowny` i `widok_W` w prawym dolnym rogu jest niski murek — tych widoków NIE używamy. Brak napisów,
krzyża i nazwy szpitala (tak zamówiona referencja; czytelność „to szpital”: decyzja D4).

**Apteka (M12).** Parter jasnej, beżowej kamienicy. Na `glowny` (ukośnie z południowego zachodu): duża witryna w ciemnej
ramie w środkowo-lewej części kadru (dwie tafle, wnętrze jasne i puste), nad nią pusty beżowy fryz BEZ napisu; na PRAWO od
witryny pojedyncze drzwi szklane w ciemnej ramie, uchwyt pionowy przy LEWEJ krawędzi drzwi, zawiasy po prawej, pod drzwiami
jeden niski stopień; na prawo od drzwi na ścianie szara skrzynka elektryczna, dalej narożnik budynku, w głębi ulica i
kamienica z bramą (łuk). Z lewej na pierwszym planie oparta o ścianę drewniana płyta i rynna. Chodnik z płyt, niski
krawężnik, jezdnia pusta. Drzwi apteki: ZAMKNIĘTE cały klip, nikt ich nie otwiera. **Pusty stojak na maseczki** (do
dodania na referencji, sek. 5): metalowy stojak z gołymi haczykami za szybą, w LEWEJ tafli witryny. Brak zielonego krzyża i
napisu „apteka” (decyzja D4).

**Pokój Karoliny (M16) — tylko jako tło nieostre (decyzja D5).** SCEN nie mówi, gdzie Karolina jest o 18:23. Referencja
`M16` (pokój z oknem, regałem, zielonym fotelem, biurkiem z laptopem i lampką) powstała dla Scen 10 i 14. W UJ10-06/-07
tło jest rozmyte i ciemne; jeśli właściciel zgodzi się na M16, służy wyłącznie jako barwa i światło tła (ciepła lampka).

**Oś akcji:** kolejki „od P do L” (PROPOZYCJA planu, 1.2): w UJ10-04 i UJ10-05 czoło kolejki z LEWEJ (przy drzwiach), ogon z
PRAWEJ, wszyscy stoją twarzą/bokiem w LEWO. Dłonie Karoliny po obu stronach telefonu, telefon pionowo.

**Barwa:** ekrany — chłodne, niebieskie światło telewizyjne; kolejki — zwykły dzień, równe, chłodno-neutralne światło,
blade niebo, stonowane kolory (jak na `M11`, `M12`); telefon — ciemny pokój, jedynym silnym światłem jest poświata ekranu
(18:23, pora roku: BRAK DANYCH). Ton całości: „nie panika, ale już nie spokój” (SCEN L590–L591) — każdy prompt.

## 2. Postacie i rekwizyty (opis z obrazów referencyjnych, nie ze scenariusza)

| Postać / rekwizyt | Referencje | Wygląd do promptu |
|---|---|---|
| Karolina (19) — tylko dłonie, UJ10-07 | `KAROLINA_19_glowny`, `_3_4_prawo` (kolor skóry, rękawy) | jasna skóra, smukłe palce, krótkie naturalne paznokcie bez lakieru, bez pierścionków i bransoletek (AN3 L738); na dolnej krawędzi kadru podwinięte rękawy oliwkowozielonej kurtki koszulowej (jak na referencji). Twarz i włosy POZA kadrem (włosy Karoliny: R-07 nie dotyczy tego ujęcia) |
| Statyści w kolejce do szpitala (UJ10-04) | bez referencji | 12–14 dorosłych w zwykłych, stonowanych ubraniach (szare, granatowe, beżowe, brązowe kurtki i płaszcze), różny wiek; daleko, twarze nierozpoznawalne (tył, profil); BEZ maseczek (Q-07 A); NIKT w oliwkowej kurtce i nikt w swetrze z naszywką (żeby nie powstała Karolina ani Michał); 2 osoby trzymają telefon w PRAWEJ ręce, ekran ciemny |
| Statyści w kolejce do apteki (UJ10-05) | bez referencji | 6 dorosłych, jak wyżej; inne ubrania niż w UJ10-04; jedna osoba (2. od drzwi) w szarym płaszczu — to ona zagląda przez szybę |
| Telefon Karoliny (UJ10-06, -07) | brak referencji (sek. 5, krok 4) | PROPOZYCJA: zwykły czarny smartfon bez etui i bez logo, cienka ramka, matowy tył; ten sam w obu ujęciach i we wstawce T-5 (LK-02) |
| Michał, „tata”, prezenterka | — | NIE pojawiają się w kadrze (SCEN; RZ-02) |

Głosy: brak (nikt nie mówi). Żadnego Audio 1/2 w promptach.

## 3. Ciągłość rekwizytów i drzwi (stan na początku i końcu każdego ujęcia)

| Rekwizyt / stan | UJ10-01 | UJ10-02 | UJ10-03 | UJ10-04 | UJ10-05 | UJ10-06 | UJ10-07 |
|---|---|---|---|---|---|---|---|
| Obraz na ekranie TV | studio M08, oryginalne barwy, puste, nieostre; nie zmienia się | studio M08 w czerwieni/grafitach; nie zmienia się | studio M08 w szarościach/bieli; nie zmienia się | — | — | — | — |
| Ramka odbiornika | poza kadrem (pełny ekran) | widoczna: górna i prawa krawędź, czarna | poza kadrem | — | — | — | — |
| Pasek, logo, kompresja | tylko montaż (T01) | tylko montaż (T02) | tylko montaż (T03) | — | — | — | — |
| Drzwi szpitala | — | — | — | ZAMKNIĘTE od 0 do końca; kartki na szybach puste | — | — | — |
| Kolejka do szpitala | — | — | — | start: luka ok. 1 kroku między czołem a schodami; 1,5–2,3 s krok naprzód; koniec: czoło przy dolnym stopniu | — | — | — |
| Telefony statystów | — | — | — | 2 osoby, w prawej ręce, ekrany ciemne, cały klip | 1 osoba (ostatnia), prawa ręka, ekran ciemny | — | — |
| Drzwi apteki | — | — | — | — | ZAMKNIĘTE cały klip, nikt nie dotyka uchwytu | — | — |
| Pusty stojak za szybą | — | — | — | — | w lewej tafli witryny, gołe haczyki, cały klip | — | — |
| Telefon Karoliny | — | — | — | — | — | leży ekranem do góry na ciemnym blacie, ekran WŁĄCZONY od 0 s, nieruchomy | w obu dłoniach, pionowo, ekran włączony (poświata), cały klip |
| Dłonie Karoliny | — | — | — | — | — | poza kadrem | lewa trzyma lewy bok telefonu, prawa prawy; kciuki piszą (sek. 4) |
| Treść na telefonie | — | — | — | — | — | dymek bez liter; T04 i 18:23 tylko montaż | nieczytelna (kąt, poświata) w każdej klatce |

## 4. Karty ujęć

Oznaczenia: **czas klipu** = sekundy od początku generowanego klipu; w nawiasie czas wstawki. **Okno ust: brak** w całej
sekwencji (nikt nie mówi; audio dopasowania nie istnieje). Każdy prompt zawiera: barwę z sek. 1, opis postaci/rekwizytów
z sek. 2, „No cut inside the clip”, „no text, no letters, no numbers, no logos, no captions, no news ticker anywhere in the
frame”, „no music”, a przy ludziach „EXACTLY N people, each appears ONCE, nobody close to the camera, nobody's mouth
moves”.

### UJ10-01 — ekran 1: studio stacji 1, miejsce na pasek T01 (bez mowy) — 6 s (0–6 s wstawki)
- **Kadr:** pełny kadr ekranu (krawędzie odbiornika poza kadrem): obraz studia z kierunku `M08…widok_N` — ściana wideo
  na środku, biurko na dole, panele światła u góry; całość lekko nieostra. Kamera STATYCZNA.
- **Start:** studio puste, biurko puste; obraz już „na antenie” (nie włącza się).
- **Sekunda po sekundzie:** 0–6,0 obraz stoi; jedyny ruch: bardzo powolne, delikatne przesuwanie się refleksów światła po
  ścianie wideo (trójkąty się nie zmieniają); nic nie wchodzi w kadr. W montażu: pasek T01 wchodzi 0,0–0,5 s i stoi;
  czytanie 0,5–4,83 s (65 znaków, 15 zn./s), pasek stoi do 6,0 s.
- **Okno ust:** brak.
- **Dźwięk:** od pierwszej klatki gwar kanałów — nakładające się, nieczytelne głosy (bez zrozumiałych słów), stała
  głośność; BEZ muzyki, BEZ buczenia (kontrola pasma < 200 Hz). Wejście ze Sceny 6: twarde cięcie, cisza Sceny 6 urywa się
  na jej ostatniej klatce (PT-1).
- **Koniec:** = start (obraz bez zmian).
- **NIGDY:** w studiu nie pojawia się człowiek ani sylwetka; brak tekstu, logo, mapy, flagi na ścianie wideo; dolna
  ćwiartka kadru bez elementów (miejsce na pasek); kamera się nie rusza.
- **Kontrola:** zero liter w całym klipie (powiększenie dolnej ćwiartki i ściany wideo).

### UJ10-02 — ekran 2: odbiornik pod kątem, stacja 2, miejsce na pasek T02 (bez mowy) — 6 s (6–12 s)
- **Kadr:** plan bliski odbiornika: kamera ok. 25° z LEWEJ od osi ekranu; ekran wypełnia ok. 85% kadru, widoczna czarna
  ramka u góry i z prawej, za nią ciemne, puste tło (bez pokoju). Na ekranie studio M08 w wariancie ciemnoczerwono-
  grafitowym (sek. 5, krok 1). Kamera STATYCZNA. Inny kąt niż UJ10-01.
- **Start:** jak w trakcie trwania programu; obraz stoi.
- **Sekunda po sekundzie:** 0–6,0 obraz stoi, refleksy jak w UJ10-01; na szkle ekranu lekki, nieruchomy odblask. Montaż:
  pasek T02 wchodzi 0,0–0,5, czytanie 0,5–4,90 s (66 znaków, nowy tekst „WIRUS Y -- ŚMIERTELNOŚĆ BARDZO WYSOKA U HOSPITALIZOWANYCH MĘŻCZYZN” [ECHO-111 7A]; było 0,5–4,77 s, 64 znaki), stoi do 6,0 s, znika na cięciu [ECHO-194]; pasek w perspektywie ekranu (śledzenie
  narożników — dlatego odbiornik nie może się ruszać).
- **Okno ust:** brak.
- **Dźwięk:** gwar kanałów jak UJ10-01 (ciągłość, bez skoku głośności; „bardzo wysoka” [ECHO-111 7A] nie podbijamy dźwiękiem).
- **Koniec:** = start.
- **NIGDY:** odbiornik nie przesuwa się ani nie obraca; brak ludzi przed ekranem i w studiu; brak tekstu i logo; ramka bez
  znaczka producenta.

### UJ10-03 — ekran 3: stacja międzynarodowa, miejsce na pasek T03 (bez mowy) — 4 s (12–16 s)
- **Kadr:** pełny kadr ekranu jak UJ10-01, ale studio w wariancie ciemnoszaro-białym i z kierunku `M08…widok_W` (biurko
  z lewej, ściana wideo ukośnie) — inny obraz niż w UJ10-01. Kamera STATYCZNA (wolny najazd NIE: jeden plan).
- **Start / sekunda po sekundzie:** 0–4,0 obraz stoi, refleksy; montaż: pasek T03 wchodzi 0,0–0,5, czytanie 0,5–2,57 s (31
  znaków), stoi do 4,0 s.
- **Okno ust:** brak.
- **Dźwięk:** gwar kanałów, o jedną warstwę gęstszy (PR planu); urywa się twardo na ostatniej klatce (cięcie na ulicę).
- **Koniec:** = start.
- **NIGDY:** jak UJ10-01; brak angielskiego ani żadnego tekstu w obrazie (EN jest tylko w pasku montażowym).

### UJ10-04 — kolejka przed szpitalem, „długa, spokojna” (bez mowy) — 4 s (16–20 s)
- **Kadr:** plan ogólny z placu, na wysokości oczu, na wprost fasady (`M11…widok_N`); fasada i wejście jak na referencji,
  ludzie ok. 1/6 wysokości kadru. Kamera STATYCZNA. „EXACTLY 13 people in the queue, each appears ONCE, nobody close to the
  camera”.
- **Start:** drzwi szpitala ZAMKNIĘTE. Kolejka stoi na chodniku wzdłuż fasady, ok. 1,5 m od ściany, w jednym rzędzie:
  czoło (1. osoba) na chodniku tuż na PRAWO od końca poręczy, ok. jeden krok od linii dolnego stopnia (luka), dalej osoby
  co ok. 0,7 m w prawo; ostatnie 2 osoby przy PRAWEJ krawędzi kadru, ogon wychodzi poza kadr. Wszyscy stoją bokiem/tyłem,
  twarzą w LEWO (ku wejściu). Plac przed nimi pusty.
- **Sekunda po sekundzie:** 0–1,5 wszyscy stoją spokojnie, lekko przestępują z nogi na nogę, 2 osoby (5. i 10.) patrzą w
  telefon trzymany w prawej ręce; 1,5–2,3 czoło robi JEDEN mały krok w lewo do linii dolnego stopnia, a cały rząd za nim
  przesuwa się o ten sam krok, równo, bez pośpiechu (po wolnym chodniku, nikt nie wchodzi na schody); 2,3–4,0 znowu stoją;
  ktoś poprawia pasek torby; nikt nie mówi widocznie, nikt nie kaszle, nikt nie odwraca się do kamery.
- **Okno ust:** brak; usta statystów nieruchome.
- **Dźwięk:** przyciszony szmer rozmów bez zrozumiałych słów, daleki ruch uliczny (bez klaksonów, bez syren); kroków
  przy przesunięciu NIE dodajemy; bez buczenia (< 200 Hz); bez muzyki.
- **Koniec:** czoło kolejki przy dolnym stopniu, z prawej strony poręczy; drzwi zamknięte; wszyscy stoją.
- **Zadanie montażowe (obowiązkowe):** klatka startowa UJ10-04 v3 przed użyciem: przyciąć prawą krawędź do x≈2510 (14. osoba zaczyna się w x≈2513) i skalować do 2560x1440; numeracja osób 1–13 bez zmian, telefony u osób 5. i 10.
- **NIGDY:** drzwi się nie otwierają, nikt nie wchodzi ani nie wychodzi z budynku; nikt nie wchodzi na schody ani nie
  przechodzi przez poręcz i słup; nikt nie biegnie, nie przepycha się; brak maseczek na twarzach (Q-07 A), brak karetki,
  aut, napisów; kartki na drzwiach puste; nikt w oliwkowej kurtce.
- **Kontrola:** stopy na chodniku w każdej klatce (co 0,25 s, wycinek nóg); liczba osób stała (13) przed i po kroku;
  nikt nie „przenika” przez poręcz.

### UJ10-05 — kolejka przed apteką, pusty stojak za szybą (bez mowy) — 4 s (20–24 s)
- **Kadr:** plan ogólny z chodnika, ukośnie z południowego zachodu na witrynę (`M12…glowny` po dodaniu stojaka, sek. 5);
  INNY kąt niż UJ10-04 (ukos zamiast fasady na wprost). Ludzie ok. 1/3 wysokości kadru. Kamera STATYCZNA. „EXACTLY 6
  people in the queue, each appears ONCE, nobody close to the camera”.
- **Start:** drzwi apteki ZAMKNIĘTE. Czoło (1. osoba) stoi na chodniku przed stopniem drzwi, twarzą w LEWO, do drzwi;
  kolejka w jednym rzędzie wzdłuż krawężnika w PRAWO, ostatnia (6.) osoba ok. 4 m od kamery przy prawej krawędzi kadru, z
  telefonem w prawej ręce. Pusty stojak z gołymi haczykami widoczny za LEWĄ taflą witryny. Przed witryną nikt nie stoi.
- **Sekunda po sekundzie:** 0–1,8 wszyscy stoją spokojnie; 1,8–2,6 osoba 2. (szary płaszcz) wychyla głowę w LEWO i patrzy
  przez szybę witryny na pusty stojak (nie podchodzi, stopy w miejscu); 2,6–3,2 cofa wzrok, prostuje się; 3,2–4,0 wszyscy
  stoją, nikt się nie przesuwa.
- **Okno ust:** brak; usta nieruchome.
- **Dźwięk:** szmer jak UJ10-04, ciszej; daleki ruch uliczny; bez buczenia i bez muzyki. Cięcie twarde na końcu, tło
  ulicy urywa się na ostatniej klatce.
- **Koniec:** = start (wszyscy na swoich miejscach, drzwi zamknięte, stojak pusty).
- **NIGDY:** drzwi się nie otwierają, nikt nie wchodzi ani nie wychodzi z apteki; nikt nie dotyka szyby ani uchwytu; w
  witrynie i na stojaku brak towaru, maseczek i pudełek (bez „ręki po ostatnie pudełko”, Q-07 A); brak napisów na fryzie i
  szybie; nikt nie stoi przy drewnianej płycie z lewej.
- **Kontrola:** stojak obecny i pusty od pierwszej do ostatniej klatki; liczba osób = 6.

### UJ10-06 — telefon Karoliny: wiadomość od Michała, 18:23 (bez mowy) — 10 s (24–34 s)
- **Kadr:** detal z góry, prostopadle do ekranu: telefon Karoliny leży ekranem do góry na środku ciemnego, matowego blatu,
  pionowo, zajmuje ok. 70% wysokości kadru; blat i otoczenie ciemne, bez innych przedmiotów. Kamera STATYCZNA. Inny plan i
  kąt niż UJ10-05 (detal z góry).
- **Start:** ekran WŁĄCZONY od pierwszej klatki: prosty interfejs czatu, u góry pusty pasek stanu (miejsce na 18:23 i
  nazwę nadawcy — montaż), jeden szary dymek odebranej wiadomości po lewej, wysoki na ok. 1/3 ekranu, PUSTY (bez liter),
  pod nim pusty pasek pola tekstowego.
- **Sekunda po sekundzie:** 0–10,0 telefon i ekran nieruchome; jasność ekranu stała; nic nie wchodzi w kadr. Montaż:
  T04 (118 znaków) i 18:23 nakładane na dymek i pasek stanu od 0,0 s; czytanie 0,5–8,70 s; 8,7–10,0 ekran stoi, cisza.
- **Okno ust:** brak (głos Michała: tylko wariant T04-V, poza osią, Q-11).
- **Dźwięk:** gwar ulicy już ucięty; cicha przestrzeń pokoju (bez buczenia, bez wentylacji, z przerwami ciszy:
  `silencedetect -65 dB`); opcjonalnie cichy dźwięk komunikatora 0,0–0,3 s (PR planu); bez wibracji telefonu w obrazie.
- **Koniec:** = start.
- **NIGDY:** ekran nie gaśnie, nie przewija się, nie pojawia się klawiatura ani powiadomienia; brak liter, cyfr, emoji i
  logo w obrazie; brak dłoni i ludzi; telefon nie przesuwa się (nakładka montażowa musi trzymać się ekranu).
- **Kontrola:** porównanie pierwszej i ostatniej klatki — narożniki ekranu w tym samym miejscu (±2 px).

### UJ10-07 — Karolina pisze odpowiedź, treści nie widać (bez mowy) — 4 s (34–38 s)
- **Kadr:** zbliżenie dłoni z boku i lekko z dołu (od prawej-przodu Karoliny): telefon pionowo w obu dłoniach na wysokości
  podołka, ekran odchylony od kamery pod ostrym kątem — widać tylko jasną poświatę na kciukach i palcach, nie treść.
  Ostrość na kciukach, tło ciemne i rozmyte (ciepła, odległa lampka; D5). Kamera STATYCZNA. „EXACTLY ONE person, only her
  two hands visible, ten fingers, no face, no hair in frame”.
- **Start:** ten sam telefon co w UJ10-06 (czarny, bez etui i logo), teraz w dłoniach: LEWA dłoń obejmuje lewy bok i tył
  telefonu, PRAWA prawy bok; oba kciuki uniesione nad dolną częścią ekranu. Rękawy oliwkowej kurtki podwinięte, na dolnej
  krawędzi kadru. (Między UJ10-06 a -07 podniosła telefon — skrócone cięciem.)
- **Sekunda po sekundzie:** 0–0,5 kciuki zawisają nad ekranem, nieruchomo; 0,5–2,5 piszą w umiarkowanym tempie, na
  przemian: lewy kciuk stuka w lewą połowę dolnej części ekranu, prawy w prawą (ok. 3 stuknięcia na sekundę), telefon
  stoi w dłoniach; 2,5–3,0 oba kciuki unoszą się i zatrzymują — krótkie wahanie; 3,0–3,5 PRAWY kciuk przesuwa się w
  prawy dolny róg ekranu i zawisa nad nim, NIE naciska; 3,5–4,0 bez ruchu. „Blednięcie ekranu” i przenikanie do Sceny P3
  (PT-2, 1 s: 3,0–4,0 klipu = 37–38 s wstawki) robimy w montażu.
- **Okno ust:** brak (twarz poza kadrem).
- **Dźwięk:** cisza pokoju; ciche stuknięcia kciuków — każde na zmierzoną klatkę dotknięcia (odczyt z klatek, nie z
  promptu); cichy, nieco płytszy oddech (PR); po 3,0 s cisza pod przenikaniem do P3.
- **Koniec:** kciuk nad prawym dolnym rogiem, telefon w obu dłoniach, ekran świeci.
- **NIGDY:** nie widać treści ekranu ani klawiatury z literami; nie ma trzeciej dłoni ani drugiej osoby; telefon nie
  wypada, nie zmienia wyglądu (bez etui, bez logo); brak pierścionków; twarz i włosy nie wchodzą w kadr; ekran nie gaśnie
  w klipie.
- **Kontrola:** liczba palców na wycinku dłoni co 0,25 s (10 kl./s przy pisaniu); kciuki nie przenikają przez ekran.

## 5. Przygotowanie przed generowaniem (tanie kroki, do zgody właściciela)

1. **Obrazy na ekrany TV** (Seedream na bazie `M08…widok_N` i `M08…widok_W`, 2 obrazy, ok. 0,08 USD): wariant stacji 2
   (ściana wideo ciemnoczerwono-grafitowa) i stacji 3 (ciemnoszaro-biała), studio puste, bez tekstu i logo. Stacja 1 =
   oryginał `M08…widok_N` (0 USD).
2. **Pusty stojak w aptece** (Seedream na bazie `M12…glowny`, ok. 0,04 USD): metalowy stojak z gołymi haczykami za lewą
   taflą witryny; reszta bez zmian. Przy okazji (ten sam obraz) — tylko po zgodzie D4 — zielony krzyż apteczny bez napisu
   na ścianie obok drzwi.
3. **Szpital** (opcjonalnie, Seedream na bazie `M11…widok_N`, ok. 0,04 USD): usunąć dwie białe kartki z szyb drzwi
   (ryzyko, że generator „dopisze” na nich litery); po zgodzie D4 — czytelny znak szpitala bez napisu.
4. **Referencja telefonu Karoliny** (Seedream, ok. 0,04 USD): czarny smartfon bez etui i logo, widok z góry, ekran z pustym
   dymkiem czatu — służy jako pierwsza klatka UJ10-06 (lub cały UJ10-06 w wariancie B) i referencja do UJ10-07 i T-5.
5. **Pierwsza klatka UJ10-07** (Seedream na bazie `KAROLINA_19_glowny` + kroku 4, ok. 0,04 USD): dłonie z telefonem z
   boku, ekran pod kątem, rękawy jak na referencji — do akceptacji (liczba palców!).
6. **Odsłuchy:** kwestii do odsłuchu brak (brak nagrań T-7 w `E01_czasy_realne.json`). Do sprawdzenia przed montażem tylko
   tła (gwar kanałów, ulica, pokój): pasmo < 200 Hz co najmniej 15 dB ciszej, przerwy ciszy w tle pokoju.
7. **Brakujące referencje:** miejsca „ekrany TV” i „telefon” nie istnieją jako referencje (R02 L55–L57: nośnik graficzny i
   rekwizyt) — zastąpione krokami 1 i 4. Postaci: brak potrzeby (Karolina tylko dłonie — `KAROLINA_19` wystarcza).

Razem obrazy: 5 obrazów (kroki 1, 2, 4, 5) = ok. 0,20 USD; z krokiem 3 — 6 obrazów, ok. 0,24 USD.

## 6. Długości i koszt (Seedance 2.5 Flash 480p, ok. 0,0675 USD/s)

| Ujęcie | Plan UJ10 (s) | Generować (s) | Koszt A (USD) | Wariant B |
|---|---|---|---|---|
| UJ10-01 | 6 | 6 | 0,41 | obraz nieruchomy z kroku 1 + ruch refleksów w montażu (0 USD wideo) |
| UJ10-02 | 6 | 6 | 0,41 | obraz z kroku 1 w ramce odbiornika (Seedream ok. 0,04 USD) |
| UJ10-03 | 4 | 4 | 0,27 | obraz z kroku 1 (0 USD wideo) |
| UJ10-04 | 4 | 4 | 0,27 | wideo 0,27 |
| UJ10-05 | 4 | 4 | 0,27 | wideo 0,27 |
| UJ10-06 | 10 | 10 | 0,68 | obraz z kroku 4 + nakładka T04 (0 USD wideo) |
| UJ10-07 | 4 | 4 | 0,27 | wideo 0,27 |
| **Razem wideo** | **38 s** | **38 s** | **ok. 2,57 USD** (38 × 0,0675 = 2,565; suma zaokrągleń pozycji 2,58) | **12 s wideo = ok. 0,81 USD** + 1 obraz ok. 0,04 USD |
| Obrazy przygotowawcze (sek. 5) | | 5–6 obrazów | ok. 0,20–0,24 USD | jak A |

Długości bez zmian względem planu (brak mowy = brak zapasu 1 s; każdy klip ≥ 4 s). Generowanie: po jednym ujęciu, każde
pokazane osobno (§11), tylko na wyraźne polecenie z kwotą.

**Decyzje dla właściciela (krótko):**
- **D1 — wariant A czy B.** Zalecam B dla UJ10-06 (nakładka tekstu wymaga idealnie nieruchomego ekranu, wideo 10 s
  „stojącego” telefonu to 0,68 USD bez zysku) i rozważenie B dla UJ10-01…03 (ekrany i tak stoją; „życie” obrazu i
  kompresja w montażu).
- **D2 — forma „Kilka ekranów naraz”** (RZ-04, Q-02 planu): karty realizują serię trzech ekranów; split screen = osobne
  przeliczenie.
- **D3 — puste studio na ekranach** (bez prezenterki, RZ-02/Q-03 planu) — akceptacja, że na antenie widać puste studio.
- **D4 — rozpoznawalność miejsc:** referencje szpitala i apteki celowo nie mają krzyża ani napisu; widz może nie rozpoznać
  „szpitala” i „apteki”. Czy dodać symbol bez tekstu (zielony krzyż apteczny; znak szpitala) — sek. 5, kroki 2–3.
- **D5 — gdzie jest Karolina o 18:23** (SCEN milczy): tło nieostre neutralne (zalecane) czy pokój `M16` jako barwa tła.
- **D6 — pora dnia kolejek:** referencje M11/M12 są dzienne, wiadomość ma 18:23; kolejki zostawiam w dziennym świetle
  (scenariusz nie wiąże ich z godziną) — do potwierdzenia.
- Otwarte z planu bez zmian: Q-01 (metraż 38 s wobec 60 s), Q-04, Q-05, Q-06, Q-08 (PK1–PK4 nierozpisane), Q-09, Q-10, Q-11.

## 7. Kontrola każdego wygenerowanego ujęcia (zanim pokażę właścicielowi)

1. Cały klip od 0 s w pełnej rozdzielczości, co 0,25 s; przy kroku kolejki (UJ10-04) i pisaniu (UJ10-07) dodatkowo
   10 kl./s na wycinku stóp / dłoni.
2. Stopy statystów zawsze na chodniku; nikt nie nachodzi na poręcz, słup, schody, szybę, drewnianą płytę.
3. Liczba osób = tyle, ile w karcie (0 / 13 / 6 / tylko dwie dłonie); nikt nie jest zdublowany; nikt nie przypomina
   Karoliny ani Michała; kolejki stoją twarzą w lewo.
4. Drzwi szpitala i apteki zamknięte od pierwszej do ostatniej klatki; nikt nie wchodzi ani nie wychodzi.
5. Usta: w całej sekwencji nikt nie mówi — sprawdzić, czy statyści nie poruszają ustami w widoczny sposób.
6. Zero liter, cyfr i logo w każdej klatce (ekrany TV, szyby, kartki na drzwiach, fryz, telefon); ekran telefonu
   nieruchomy w UJ10-06 (±2 px), treść nieczytelna w UJ10-07.
7. Rekwizyty zgodne z tabelą w sek. 3 na początku i na końcu klipu (stojak pusty, telefon ten sam, telefony statystów w
   prawej ręce).
8. Po miksie: strumień audio i poziom > -60 dB; tła bez buczenia (pasmo < 200 Hz); brak muzyki; stuknięcia kciuków na
   zmierzonych klatkach; twarde cięcia 16 s i 24 s z urwaniem tła, przenikanie do P3 na ostatniej sekundzie.
