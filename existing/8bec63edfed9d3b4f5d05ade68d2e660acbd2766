# E01 — Scena 14 ZERO DAY (montaż równoległy, T ZERO): karty ujęć z rozpisaniem sekunda po sekundzie

Polecenie właściciela (2026-12-06): „tak dokładnie musisz opisywać wszystkie sceny na podstawie obecnych błędów […] sekundę po
sekundzie, co się ma dziać, co ktoś ma robić, jak ma otwierać, jak ma przechodzić, skąd ma wchodzić”.

Podstawa: plan `docs/produkcja/ujecia/UJ22_scena14_zero_day.md` (sek. 2, 3A–3G, 4.1–4.3, 5, 6, 7 — kolejność, akcje,
czasy, pytania Q-01…Q-19), okna ust z `docs/produkcja/wideo/E01_ujecia_dopasowane_do_audio.md` (TYLKO sekcja
„## UJ22_scena14_zero_day”), mowa netto z `docs/produkcja/audio/E01_czasy_realne.json` (E01-S14-001, E01-S14-002), rejestr
błędów `INSTRUKCJA_unikanie_bledow_generowania_wideo.md` (§0, §3, §9, §11, §12, §14 i dodatki ECHO-103 do S2-L v3), wzór
`KARTY_UJEC_P1.md`. Pauzy wewnątrz kwestii rzeczniczki zmierzyłem lokalnie (ffmpeg `silencedetect=-40dB:d=0.15` na
`media/elevenlabs_nowe/E01/E01-S14-001.mp3`, bez kosztów). Referencje obejrzane na planszach
`/tmp/claude-0/plansze/UJ22_scena14_zero_day_*.jpg`: miejsca `M20_GENEWA_SALA_KONFERENCYJNA_WHO_*`, `M02_PSE_SALA_PL_*`
(w tym `_zero_day`, `_mapa_pomaranczowa`, `_mapa_czerwona`), `M01_NOWY_SWIAT_zero_day`, `M06_SZPITAL_KORYTARZ_ODDZIALU_*`,
`M16_POKOJ_KAROLINY_*` (w tym `_zero_day`), `M21_OSLO_HOTEL_*`, `M22_ESA_DARMSTADT_KONTROLA_*`, `M23_LABORATORIUM_AGI_*`;
postacie `RZECZNICZKA_WHO_50_*`, `MARTA_38_*`, `AGA_dzis34_*`, `KAROLINA_19_*`, `MICHAL_22_glowny/_tyl` (sweter),
`VERA_dzis64_*`, `KONSOLA_ESA_40_*`. Ten plik niczego nie generuje i nic nie kosztuje.

**Cecha sekwencji:** montaż 17 ujęć w 9 miejscach, prawie bez dialogu: jedna kwestia rzeczniczki WHO (UJ22-09) i szept Agi
(UJ22-15). Kamera chłodna, stabilna, statyczna (NOTA L14) — wyjątki tylko w UJ22-05 (z ręki, wolny korytarz) i UJ22-11
(minimalny najazd, nikt nie chodzi). Czarny ekran (UJ22-17) jest elementem montażu, NIE klipem; UJ22-13 to zwykłe cięcie bez czerni [ECHO-111 9A; dawniej: dwa czarne ekrany UJ22-13, UJ22-17].

## A0. Przegląd po produkcji scen 0–6 i wstawki T−10 (ZERO-E01-UJECIA-014, 2026-12-07)

**Sekwencja w filmie:** **scena 18 — Zero Day** (dawna scena 14, UJ22, T0) (`docs/produkcja/NUMERACJA_SCEN_E01.md`).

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
- **Muzyka:** w miksie każdej sceny, poza wyjątkiem opisanym w A0.2 tej karty [N8 oceny] (zapisy „bez muzyki” w tej karcie dotyczą tylko poleceń dla generatora wideo — klip bez muzyki); kształt 50 % do pierwszej kwestii → 30 % pod dialogiem → 50 % po ostatniej, rampy 0,5 s; poziom względem pliku muzyki ok. −18,8 dB poza dialogiem i −23,2 dB pod dialogiem; najpierw przegląd `media/muzyka/E01/`, generowanie dopiero, gdy scena jest w produkcji [ECHO-169, ECHO-171 Q18, ECHO-173, ECHO-174, ECHO-179, ECHO-184]. Opis muzyki w `docs/produkcja/audio/MUZYKA_E01_opis_scen.md` jest starszy niż Q18 B — przy sprzeczności obowiązuje ECHO.
- **Skróty w nagraniach:** czytane fonetycznie po polsku (WHO = „wu-ha-o”); w tekście dla generatora głosu zapis fonetyczny, na ekranie zapis literowy [ECHO-189].
- **Serwis TV:** pasek/belka widoczna tylko tak długo, jak trzeba — znika na cięciu do zbliżenia lub do innego ujęcia [ECHO-194, zmienia ECHO-186]; ujęcie wstępne przed pierwszym słowem w studiu ≤ ok. 3 s w montażu (generujemy dłużej, tniemy) [ECHO-195]; koniec ujęcia tniemy przed niechcianym ruchem (obrót głowy, wstawanie) [ECHO-194]; dżingiel typowo telewizyjny, wejście bez rampy 0,5 s (ok. 20 ms), wybrzmiewa przed pierwszym słowem [ECHO-190, ECHO-192, ECHO-193].

### A0.2 Zmiany i ryzyka właściwe tej karcie

- **UJ22-13 — czerń usunięta:** scenariusz po ECHO-111 (9A) ma w tym miejscu „Cięcie.” (zamiast „Czarny ekran.”) — po UJ22-12 zwykłe cięcie na UJ22-14, bez 2 s czerni. Jedyny czarny ekran sceny = UJ22-17 na końcu [ECHO-111 9A; scenariusz E01 sc. 18].
- **Sala PSE w Zero Day — wyjątek od pełnej sali:** ok. 80 % pustych stanowisk, przewrócone krzesło (kanon sceny 18); reguła „każde biurko zajęte” NIE dotyczy tej sceny [ECHO-175 pkt 1].
- **Rzeczniczka WHO:** bez ukłonu [ECHO-190]; kartka A4 = dokładnie jedna przez UJ22-02 i UJ22-09 [ECHO-182]; skrót „HYV-1” w nagraniu fonetycznie („ha-igrek-fał-jeden” — tak jest w specyfikacji) [ECHO-189]; język wypowiedzi (scenariusz: po angielsku z napisami, nagranie po polsku) — otwarte [`ZBIORCZE_decyzje_kart_ujec_E01.md` sek. 2 pkt 2].
- **Napis „ARES IV — SIGNAL INTERRUPTED.”** tylko w montażu i tylko na czas UJ22-08 [ECHO-194]; termin milknięcia Ares IV czeka na decyzję z E03 [ECHO-111 6C].
- **Muzyka:** koniec — muzyka gaśnie, dwa ostatnie kadry w ciszy (Q10 A); druga połowa sceny (od „Powrót do Marty”) — wyjątek do rozstrzygnięcia przy produkcji; wersje robocze `E01_M_scena18_TM03_zero_day_v1.mp3`, `E01_M_scena18_TM04_motyw_glowny_v1.mp3` [ECHO-166 Q10 A, ECHO-171, ECHO-174].
- **Czas sceny:** bez 2 s czerni UJ22-13 montaż sceny krótszy o 2 s; koszt wideo bez zmian (czerń nie była generowana) [ECHO-111 9A].
- **Napis czasu:** scenariusz ma nagłówek „MONTAŻ -- T0”; scena 17 (poprzednia) też jest w T0 — czy powtarzać napis „T0”, PYTANIE w `PRZEGLAD_planow_po_scenach_0-6.md` [nota produkcyjna scenariusza, ECHO-107].
- **Okna mowy:** S14-001 i S14-002 z rozbieżnością > 40 ms (próg) — wg `AUDYT_czasow_dialogow_E01.md` sek. 4 „Scena 18” [ECHO-180].

## 0. Co zmieniam względem planu UJ22 (i dlaczego — z rejestru błędów)

| Plan UJ22 | Zmiana | Błąd z rejestru, który to wymusza |
|---|---|---|
| UJ22-09: okna EN 47,0–57,5 s sekwencji (2,0 sł/s, 14 s ujęcia); kwestia „po angielsku — napisy polskie” | okno ust z REALNEGO nagrania: 4,00–13,71 s klipu (mowa netto 9,71 s), klip 18 s; wewnętrzne pauzy zmierzone i wpisane. Nagranie E01-S14-001 jest po POLSKU — decyzja właściciela (D-1) | S2-D: okno z mowy netto, nie z założonego tempa; §9 |
| UJ22-09: „opuszcza kartkę, podnosi głowę” 0–3 s, mowa od 3,0 s | akcja fizyczna 1,0–3,0 s, potem 1 s bezruchu; mowa od 4,00 s | S2-C: akcja kończy się PRZED oknem mowy |
| UJ22-15: szept 1,0–3,0 s ujęcia (4 s) | okno 2,00–3,51 s (mowa netto 1,51 s), klip 5 s | S2-B / dodatek ECHO-103: 1 s zapasu + mowa netto |
| UJ22-02: „dłoń z boku podaje szklankę”, 6 s | dłoń i przedramię wchodzą z PRAWEJ krawędzi NA WYSOKOŚCI MÓWNICY (nie przy kamerze); w promptach „EXACTLY ONE person … only a hand and forearm enter”; klip 7 s (nadmiar 1 s wycinany) | S2-I: część ciała na pierwszym planie = zdublowana postać; S2-C: dużo akcji w krótkim klipie = spóźnienia |
| UJ22-04 i UJ22-11: telebim „prawie cały pomarańczowy” (SCEN L1201); referencja `M02_PSE_SALA_PL_zero_day` ma mapę CZERWONĄ i czerwone światło | przed wideo poprawić referencję (Seedream): mapa Polski prawie cała pomarańczowa, od brzegów ku środkowi, kilka czerwonych punktów; światło chłodne bez czerwonej poświaty | §10 / §12 pkt 3: element referencji pojawia się w wideo mimo zakazu w prompcie |
| UJ22-11: „plan półśredni z wolnym najazdem”, mapa ZA Martą | kadr z boku (`widok_W`): Marta w profilu 3/4 patrzy w prawo, telebim w tle po prawej; najazd najwyżej ok. 10 % kadru, BEZ zmiany planu | S2-H: zmiana planu w jednym klipie = przenikanie; geometria referencji (konsole są zwrócone ku telebimowi) |
| UJ22-06/12: Karolina po PRAWEJ, fotel ze swetrem po LEWEJ | Karolina z LEWEJ pod oknem (przed kaloryferem), fotel ze swetrem z PRAWEJ — tak stoi fotel na referencji `M16…zero_day`; półmrok i wolna podłoga pod oknem z poprawionej referencji | §3: model trzyma się referencji miejsca; pozycje L/P w planie to tylko PR |
| UJ22-12: „identyczny kadr jak UJ22-06” | pierwsza klatka UJ22-12 = klatka z gotowego UJ22-06 przerobiona (Seedream) tak, że Karolina patrzy przed siebie | rejestr scen 0–1: ten sam punkt widzenia bez wspólnej klatki = „urwana klatka” / inny pokój |
| UJ22-03: pies „przechodzi z lewej do prawej”, światło chłodne | pies JUŻ JEST na referencji `M01_NOWY_SWIAT_zero_day` (na chodniku przy schodach) — używamy tego jednego psa; biegnie ukośnie przez jezdnię w prawo i w dół kadru; światło jak na referencji (ciepłe, niskie słońce) — D-4 | ECHO-103: nie dopuścić drugiego psa; §3: światło z referencji |
| UJ22-05: „plan śledzący z boku, kamera z ręki” | zostaje (korytarz bez mebli po stronie biegu — `widok_W`); droga po wolnej podłodze wzdłuż ściany z oknami; zakaz odbić w szybach | S2-L: ruchoma kamera tylko tam, gdzie postać nie mija mebli |
| UJ22-08: centrum ESA | referencja `M22` ma za oknami KOSMOS i na ekranach orbity — NTECH L125 „Nie pokazujemy statku ani przestrzeni kosmicznej w E01”. Przed wideo poprawić referencję (Seedream). Komunikat ESA tylko w montażu, ekran płaski, kamera statyczna | §12 pkt 3 i dodatek ECHO-103 (treść referencji niezgodna z miejscem akcji) |
| UJ22-10: sala dziennikarzy | referencja `M20…widok_S` ma PUSTE krzesła i szklankę po złej stronie mówicy — poprawić (Seedream): siedzący dziennikarze, szklanka po lewej stronie blatu (z tego widoku) | §10: model nie dorysuje wiarygodnie tłumu bez referencji; ciągłość szklanki |
| UJ22-01: mapa świata — brak referencji | pierwsza klatka mapy bez napisów z Seedream (do akceptacji), wideo od pierwszej klatki | AN3 R-45 / ECHO-103: generator psuje napisy, wymyśla mapy |
| UJ22-13, UJ22-17 (czerń): w pliku dopasowania „Generować 4 s” | NIE generujemy — czerń UJ22-17 (3 s) dodaje montaż; **UJ22-13 nieaktualne: zwykłe cięcie, bez 2 s czerni [ECHO-111 9A]**; oszczędność ok. 0,54 USD bez zmian | plan sek. 3A: „element montażu, nie klip” |
| UJ22-07 / UJ22-16 (hotel): pozycja Very nieokreślona | Vera siedzi na brzegu łóżka (koniec od strony telewizora); dwa RÓŻNE kąty (`widok_N` / `widok_E`); dłonie w UJ22-16 nieruchome od pierwszej klatki | §11: ten sam kąt dwa razy = „skok”; S2-C: mniej ruchu = mniej błędów |
| Komunikat „ARES IV — SIGNAL INTERRUPTED.”, napisy PL, tytuł | tylko w montażu; w każdym prompcie zero tekstu w kadrze | AN3 R-45, Q-08 A |

## 1. Geografia miejsc (z obrazów referencyjnych)

**Mapa świata (UJ22-01).** Brak referencji. Płaska, stylizowana mapa kontynentów bez granic państw, nazw, siatki i legendy;
tło ciemne (ocean), lądy szare; pomarańcz rozlewa się od wybrzeży do wnętrza lądów. Ten sam styl mapy ma być w telewizorze
Very (UJ22-07: na `M21…glowny/widok_N` w TV widać już mapę świata z pomarańczowymi plamami — zgodne).

**Sala konferencyjna WHO, Genewa (M20).** Widok `glowny`/`widok_N` (z sali na scenę): rzędy szarych foteli z przejściem
środkiem, z przodu niska scena; na scenie mównica z mikrofonem, za nią jasnoniebieska ściana z ekranem; LEWA ściana —
wysokie okna (miasto za szybą); kamery TV na statywach przy lewej ścianie przed sceną; głośniki po prawej stronie sceny.
Widok `widok_S` (zza mównicy na salę): mównica na pierwszym planie, za nią rzędy foteli i okna w ścianie tylnej. Drzwi: nie
widać ich na żadnym widoku — w kadrach nie ma drzwi. **Mównica na starcie UJ22-02: bez szklanki** (na `glowny` blat mównicy
pusty, tylko mikrofon). Strona szklanki (stała): z widoku sali — PRAWA strona blatu (= lewa ręka mówczyni); z widoku zza
mównicy (`widok_S`) — LEWA strona blatu.

**Centrum PSE (M02, wersja PL).** Widok `glowny`/`zero_day` (z narożnika przy szklanych drzwiach): na ścianie czołowej
telebim z mapą POLSKI; PRAWA ściana — okna; z PRAWEJ na pierwszym planie przeszklona ściana ze szklanymi drzwiami
(ZAMKNIĘTE przez całą sekwencję, nikt ich nie dotyka); przy LEWEJ ścianie szara szafa; kilka rzędów konsol z monitorami;
monitory odwrócone ekranami ku kamerze, krzesła operatorów po stronie kamery — **operatorzy siedzą tyłem/bokiem do kamery,
twarzą do telebimu**. Na `zero_day`: przewrócone krzesło na podłodze w przejściu na środku pierwszego planu, kubki na
blatach (dwa na biurku z lewej, jeden przy centralnej konsoli), kartki. Główna konsola Marty = środkowe biurko w drugim
rzędzie (dwa monitory, telefon, kubek). Widok `widok_W` (z boku): telebim po PRAWEJ w głębi, rzędy konsol w poprzek kadru.
Nikt w tej sekwencji nie chodzi po sali PSE.

**Ulica Warszawy (M01 `zero_day`, Nowy Świat).** Fasady kamienic równolegle do kadru, w głębi; z LEWEJ kawiarnia z pustymi
stolikami i krzesłami na chodniku i księgarnia; na środku drewniane drzwi z trzema schodkami; jezdnia z kostki z poziomymi
torami tramwajowymi na pierwszym planie; ciepłe, niskie słońce, cień na jezdni. **Pies (mały, rudy) stoi na chodniku na
prawo od schodków** — to jedyny pies w ujęciu.

**Korytarz szpitala (M06).** Długi korytarz: LEWA ściana (patrząc wzdłuż, `glowny`) — okna; PRAWA — drzwi sal, krzesła
przy ścianie i wózek zabiegowy. Widok `widok_W` = kamera po stronie drzwi, patrzy na ścianę z oknami: między kamerą a oknami
**wolna podłoga bez mebli** — po niej biegnie Aga, z lewej do prawej. Krzesła i wózek są za kamerą (nie w kadrze).

**Pokój Karoliny (M16 `zero_day`).** Widok od drzwi (otwarte skrzydło przy LEWEJ krawędzi kadru, nieruchome): na wprost okno,
pod nim kaloryfer; z LEWEJ regał z książkami; pod oknem z lewej mały okrągły stolik (do usunięcia, sek. 5); z PRAWEJ od okna
zielony fotel w kwiaty, na nim ŻÓŁTY sweter Michała z zielonym dinozaurem w okularach (dinozaur przodem do kamery); dalej
z prawej biurko z laptopem i lampką, łóżko na prawym pierwszym planie; dywan na środku. Na referencji telefon leży na
podłodze — w wideo telefon jest w dłoniach Karoliny (usunąć z podłogi, sek. 5). Pora: półmrok (do poprawy, sek. 5).

**Pokój hotelowy, Oslo (M21).** Noc. Drzwi wejściowe przy LEWEJ krawędzi (`glowny`), szafa i lustro przy drzwiach;
na wprost okno z zasłonami, za nim nocne miasto; podwójne łóżko na środku, lampki nocne; PRAWA ściana — komoda z dużym
telewizorem zwróconym ku łóżku; fotel w narożniku przy oknie. Drzwi pokoju ZAMKNIĘTE w obu ujęciach. Vera siedzi na brzegu
łóżka, na rogu od strony telewizora, twarzą ku telewizorowi (w prawo z `widok_N`).

**Centrum ESA, Darmstadt (M22).** Ciemna sala, rzędy konsol z jasnymi ekranami, nad nimi duże ekrany; na referencji wysokie
okna z gwiazdami i ekrany z orbitami — DO USUNIĘCIA (sek. 5): okna zastąpione ścianą/zasłoniętymi żaluzjami, duże ekrany
ciemne lub z prostymi wykresami bez kosmosu. Kobieta siedzi przy konsoli na pierwszym planie.

**Laboratorium Agi (M23).** Widok `glowny` (od drzwi): na pierwszym planie z LEWEJ otwarte skrzydło drzwi z klamką
(nieruchome przez oba ujęcia, nikt przez nie nie wchodzi), z PRAWEJ zasłona; na wprost biały blat pod oknem: mikroskop,
monitor z kolorowymi pasami (sekwencje — nieczytelne, dobre), statyw z probówkami, roślina; turkusowy taboret przed
blatem. Widok `widok_E`: blat po skosie, monitor zwrócony w lewo; Aga na taborecie przed monitorem.

**Oś akcji (stała):** rzeczniczka patrzy w salę lekko w LEWO od obiektywu (UJ22-02, UJ22-09); Marta i kobiety PSE patrzą
w PRAWO/w głąb ku telebimowi; Aga biegnie z LEWEJ do PRAWEJ; Karolina z LEWEJ, fotel z PRAWEJ; Vera zwrócona w PRAWO ku
telewizorowi; kobieta ESA — twarz z LEWEJ, ekran z PRAWEJ; Aga w laboratorium — twarz z LEWEJ, monitor z PRAWEJ.

**Barwa i kamera (każdy prompt):** chłodna, stonowana paleta, kamera stabilna i statyczna („as if it stopped breathing”),
bez muzyki w klipie, bez logo, bez czytelnego tekstu, „No cut inside the clip”. Światło każdego miejsca jak na jego
referencji (WHO dzienne, PSE chłodne robocze, ulica ciepłe niskie słońce, hotel nocne z lampką i poświatą TV, ESA ciemne,
laboratorium dzienne chłodne).

## 2. Postacie (opis stroju z obrazów referencyjnych, nie ze scenariusza)

| Postać | Referencje | Wygląd do promptu |
|---|---|---|
| Rzeczniczka WHO (ok. 50) | `RZECZNICZKA_WHO_50_glowny`, `_3_4_lewo` (patrzy w lewo) | ciemnobrązowe włosy upięte w niski kok, kilka luźnych kosmyków przy twarzy; granatowy/czarny żakiet, biała bluzka z rozpiętym kołnierzykiem; kartka A4 w dłoniach (rekwizyt spoza referencji — opisywać w każdym prompcie) |
| Marta (38) | `MARTA_38_glowny`, `_3_4_prawo`, `_sylwetka` | ciemnobrązowe włosy związane z tyłu, luźne kosmyki przy twarzy; grafitowa bluza z wysokim kołnierzem i suwakiem, ciemna koszulka pod spodem, ciemne spodnie |
| Dwie kobiety PSE | BRAK referencji (statystki) | siedzą daleko, nieostre, w ciemnych bluzach innych niż Marty; jedna z krótkimi siwymi włosami, druga z czarnymi włosami w kok (PROPOZYCJA, żeby żadna nie wyglądała jak Marta) |
| Aga (34) | `AGA_dzis34_glowny`, `_3_4_lewo`, `_3_4_prawo`, `_sylwetka` | ciemnobrązowe włosy do brody (bob); biały fartuch lekarski rozpięty, stetoskop na szyi, identyfikator na kieszeni, koszulka w kolorze przygaszonego różu, granatowe spodnie, ciemne buty |
| Karolina (19) | `KAROLINA_19_glowny`, `_3_4_lewo`, `_sylwetka` | długie ciemnobrązowe włosy rozpuszczone; oliwkowa koszula-kurtka rozpięta, kremowa koszulka z dekoltem w serek, beżowe spodnie, jasne tenisówki; smartfon z CZARNYM ekranem w obu dłoniach (rekwizyt spoza referencji) |
| Sweter Michała (rekwizyt) | `MICHAL_22_glowny`, `_tyl` | jasnożółty sweter w warkocze z ZIELONYM dinozaurem w okularach (jeden nadruk z przodu, jeden z tyłu); leży na fotelu przodem do kamery |
| Vera (64) | `VERA_dzis64_glowny`, `_3_4_prawo` (patrzy w prawo) | krótkie, potargane srebrnosiwe włosy z jasnym odcieniem; grafitowa koszulka z okrągłym dekoltem na ciemnej bluzce z długim rękawem, ciemne spodnie; bez biżuterii |
| Kobieta przy konsoli ESA (ok. 40) | `KONSOLA_ESA_40_glowny`, `_3_4_prawo` | ciemnobrązowe włosy w niski kucyk; czarny sweter z okrągłym dekoltem, spod niego kołnierzyk ciemnoszarej koszuli |
| Dziennikarze (UJ22-10) | BRAK referencji (statyści, z poprawionej `M20…widok_S`) | 15–25 osób siedzących w rzędach, twarze nierozpoznawalne, ciemne marynarki i swetry; NIKT nie przypomina rzeczniczki |
| Osoba podająca wodę (UJ22-02) | BRAK (tylko dłoń) | dłoń i przedramię w ciemnym rękawie marynarki; twarzy ani ciała nie widać |

## 3. Ciągłość rekwizytów i drzwi (stan na początku → na końcu każdego ujęcia)

| Ujęcie | Rekwizyty: start → koniec | Drzwi |
|---|---|---|
| UJ22-01 | mapa: pomarańcz tylko przy wybrzeżach, 0 punktów → pomarańcz w ok. 1/3 lądów, 3 czerwone punkty | brak |
| UJ22-02 | kartka w OBU dłoniach, blat mównicy bez szklanki → kartka w PRAWEJ dłoni; szklanka wody (pełna) stoi na PRAWEJ (z widoku sali) stronie blatu | brak w kadrze |
| UJ22-03 | jeden pies na chodniku przy schodkach → pies poza kadrem (wybiegł prawą krawędzią) | drzwi kamienicy zamknięte cały klip |
| UJ22-04 | przewrócone krzesło na podłodze (środek), kubki na blatach, Marta i dwie kobiety siedzą → bez zmian | szklane drzwi z prawej ZAMKNIĘTE cały klip |
| UJ22-05 | fartuch, stetoskop na szyi → bez zmian (nic nie zgubiła) | drzwi sal za kamerą — nie w kadrze |
| UJ22-06 | telefon (czarny ekran) w obu dłoniach na kolanach; sweter na fotelu dinozaurem do kamery → bez zmian | skrzydło drzwi pokoju przy lewej krawędzi — otwarte, nieruchome |
| UJ22-07 | TV włączony (mapa świata), dłonie Very na kolanach → bez zmian | drzwi pokoju zamknięte (poza kadrem lub przy lewej krawędzi) |
| UJ22-08 | dłonie na klawiaturze konsoli; ekran z prawej jednolity, miga → dłonie zastygłe na blacie | brak w kadrze |
| UJ22-09 | kartka w dłoniach (podniesiona), szklanka na prawej stronie blatu → kartka leży płasko na blacie pod dłońmi; szklanka nietknięta | brak w kadrze |
| UJ22-10 | mównica (pierwszy plan): mikrofon, szklanka po LEWEJ stronie blatu, kartka leży na blacie → bez zmian | brak w kadrze |
| UJ22-11 | Marta przy głównej konsoli, dłonie przy klawiaturze; mapa prawie cała pomarańczowa, kilka punktów → kilkanaście czerwonych punktów | szklane drzwi poza kadrem (zamknięte) |
| UJ22-12 | jak koniec UJ22-06 (telefon w obu dłoniach, sweter na fotelu) → bez zmian | jak UJ22-06 |
| UJ22-13 | ~~czerń (montaż)~~ zwykłe cięcie, nieaktualne [ECHO-111 9A] | — |
| UJ22-14 | Aga siedzi na taborecie; PRAWA dłoń na myszy, LEWA płasko na blacie → bez zmian (dłonie nie drżą) | skrzydło drzwi laboratorium przy lewej krawędzi — otwarte, nieruchome |
| UJ22-15 | dłonie poza kadrem → bez zmian | poza kadrem |
| UJ22-16 | TV WYŁĄCZONY (czarny ekran), dłonie otwarte wnętrzem do góry na kolanach od pierwszej klatki → bez zmian | drzwi pokoju zamknięte (poza kadrem) |
| UJ22-17 | czerń (montaż) | — |

Uwaga ciągłości między pokazami: sweter, fotel, pozycja Karoliny i telefonu identyczne w UJ22-06 i UJ22-12; szklanka i
kartka rzeczniczki identyczne w UJ22-02 → UJ22-09 → UJ22-10; pokój hotelowy ten sam w UJ22-07 i UJ22-16 (zmienia się tylko
stan TV); mapa PSE w UJ22-11 dalej niż w UJ22-04 (więcej punktów), nigdy mniej.

## 4. Karty ujęć

Oznaczenia: **czas klipu** = sekundy od początku generowanego klipu (z zapasem; nadmiar wycinany w montażu). „Okno ust” =
jedyny czas, gdy dana osoba porusza ustami. Każdy prompt zawiera: barwę i kamerę z sek. 1, opis postaci z sek. 2, oś akcji,
„EXACTLY N people … each appears ONCE, nobody close to the camera”, „No cut inside the clip”, zakaz tekstu, muzyki i logo.
Mówiąca osoba = Image 1 i „(voice of Audio 1)”.

### UJ22-01 — mapa świata, pierwsze czerwone punkty (bez mowy) — 5 s
- **Kadr:** mapa na cały kadr, kamera statyczna (Q-02 A). Brak referencji miejsca → pierwsza klatka z Seedream (sek. 5 pkt 1).
- **Start:** = pierwsza klatka: ciemny ocean, szare lądy, pomarańczowe pasy tylko wzdłuż wybrzeży; zero punktów.
- **Sekunda po sekundzie:** 0–5,0 pomarańcz powoli i równomiernie wnika od wybrzeży w głąb lądów (nie skacze, nie
  pulsuje); 2,0 pierwszy mały czerwony punkt zapala się w głębi jednego kontynentu i zostaje; 3,0 drugi punkt na innym
  kontynencie; 4,0 trzeci; 4,0–5,0 kolor dalej się rozlewa, mapa NIE jest cała pomarańczowa.
- **Dźwięk:** przy każdym punkcie (ok. 2,0 / 3,0 / 4,0 s, wg klatek zapalenia) cichy, odległy sygnał syreny, powtarzający
  się; tło: cisza (bez szumu i buczenia — pomiar < 200 Hz). Muzyka (pierwszy smyczek) tylko w montażu.
- **Koniec:** mapa z pomarańczem w ok. 1/3 lądów i trzema czerwonymi punktami.
- **NIGDY:** żadnych liter, nazw państw, granic, siatki, legendy, ikon; kamera się nie rusza; punkty nie znikają.

### UJ22-02 — rzeczniczka nie może skończyć; szklanka wody (bez mowy) — 7 s (plan 6; nadmiar 1 s wycinany)
- **Kadr:** plan średni (od pasa, mównica w dolnej części kadru), kamera statyczna na wysokości oczu z przejścia między
  fotelami, na wprost sceny (`M20…glowny`/`widok_N`); za nią niebieska ściana. Rzeczniczka centralnie, patrzy w dół na
  kartkę, ciało lekko w lewo (`RZECZNICZKA…_glowny`, `_3_4_lewo`). „EXACTLY ONE person; only a hand and forearm of a second
  person enter from the right edge at the height of the lectern; nobody close to the camera.”
- **Start:** stoi za mównicą, kartka A4 w obu dłoniach na wysokości piersi; blat mównicy bez szklanki.
- **Sekunda po sekundzie:** 0–2,0 czyta wzrokiem, usta poruszają się bezgłośnie przy czytaniu (słów nie słychać —
  audio klipu nie jest używane); 2,0 usta zatrzymują się w pół słowa, krótki wdech, brwi lekko w górę; 2,0–3,4 wzrok unosi
  się znad kartki w przestrzeń, przełyka ślinę, usta zaciśnięte; 3,4–4,2 z PRAWEJ krawędzi kadru, na wysokości blatu, wsuwa
  się dłoń w ciemnym rękawie ze szklanką wody i zatrzymuje przy jej lewym boku; 4,2–4,8 rzeczniczka puszcza kartkę LEWĄ
  ręką (kartka zostaje w prawej) i lewą ujmuje szklankę; dłoń podająca wycofuje się w prawo za krawędź kadru; 4,8–5,6 stawia
  szklankę na PRAWEJ (z widoku kamery) stronie blatu, nie pije; 5,6–7,0 stoi nieruchomo, wzrok na szklance, płytki oddech,
  usta zamknięte.
- **Okno ust:** brak kwestii; ruch ust tylko bezgłośne czytanie 0–2,0 s, od 2,0 s usta zamknięte.
- **Dźwięk:** szelest kartki (ok. 0,5 s), stuk szklanki o blat (moment postawienia z klatek, ok. 5,3 s); tło: szmer dużej
  sali, cichy, bez buczenia.
- **Koniec:** stoi za mównicą, kartka w prawej dłoni, szklanka na prawej stronie blatu.
- **NIGDY:** w kadrze nie ma twarzy ani tułowia osoby podającej; ręka nie wchodzi przy kamerze; rzeczniczka nie pije i nie
  mówi na głos; brak logo WHO i napisów na mównicy i ścianie.
- **Kontrola:** dłoń podająca: czy z prawej, na wysokości blatu, czy nie wyrasta z niej druga postać.

### UJ22-03 — puste ulice Warszawy, jeden pies (bez postaci) — 5 s
- **Kadr:** plan szeroki, kamera statyczna na wysokości oczu (`M01_NOWY_SWIAT_zero_day`, bez zmian kadru). Pusto: bez
  ludzi, samochodów, tramwaju.
- **Start:** = referencja: pies stoi na chodniku na prawo od schodków, bokiem do kamery.
- **Sekunda po sekundzie:** 0–1,0 pusto, pies stoi, unosi łeb; 1,0–3,0 pies schodzi z krawężnika i truchta (nie pędzi)
  ukośnie przez jezdnię w prawo i w stronę kamery, po kostce, przecina tory; ok. 3,0 wybiega za PRAWĄ krawędź kadru;
  3,0–5,0 pusta ulica, nic się nie rusza poza cieniem.
- **Dźwięk:** stukot pazurów po kostce 1,0–3,0 (z klatek); wiatr; w tle odległa syrena alarmowa (Q-03 / BEAT L21).
- **Koniec:** pusta ulica, pies poza kadrem.
- **NIGDY:** drugi pies; ludzie w oknach i drzwiach; tramwaj, samochody; czytelne szyldy (szyld „Cafe” nieczytelny lub
  pusty).
- **Kontrola:** jeden pies przez cały klip, łapy na ziemi, nie przenika przez tory/krawężnik.

### UJ22-04 — centrum PSE: trzy kobiety, puste stanowiska (bez mowy) — 6 s
- **Kadr:** plan szeroki sali, kamera statyczna, wysokość oczu, z narożnika przy szklanych drzwiach (poprawiona
  `M02_PSE_SALA_PL_zero_day`, sek. 5 pkt 3): telebim z mapą Polski w głębi, NIEOSTRY (Q-09). „EXACTLY THREE people,
  each appears ONCE, all seated, nobody close to the camera.”
- **Start:** Marta siedzi przy głównej konsoli (środkowe biurko, drugi rząd), plecami w 3/4 do kamery, twarzą w profilu
  ku monitorom; kobieta A przy konsoli z LEWEJ kilka stanowisk dalej; kobieta B przy konsoli z PRAWEJ, kilka stanowisk dalej;
  pozostałe krzesła puste; przewrócone krzesło leży na podłodze w przejściu na pierwszym planie; kubki na blatach.
- **Sekunda po sekundzie:** 0–3,0 wszystkie trzy patrzą w ekrany, prawie bez ruchu, dłonie przy klawiaturach; ok. 3,0 każda
  jedno wolne mrugnięcie (widoczne w profilu); 3,0–4,0 kobieta B odwraca głowę w lewo, w stronę Marty, brwi lekko
  zmarszczone; 4,0–6,0 wraca wzrokiem do swojego ekranu; Marta i kobieta A bez zmian.
- **Dźwięk:** cichy szum klimatyzacji (bez buczenia; pomiar < 200 Hz); brak efektów.
- **Koniec:** trzy kobiety siedzą przy konsolach, krzesło na podłodze, kubki.
- **NIGDY:** nikt nie wstaje i nie chodzi; przewrócone krzesło się nie podnosi; szklane drzwi zamknięte; telebim nie zmienia
  się w ostrą mapę z napisami; nikt nie wygląda jak Marta.

### UJ22-05 — Aga biegnie korytarzem szpitala (bez mowy) — 4 s
- **Kadr:** plan średni-pełny z boku, kamera z ręki (drgania lekkie), jedzie równolegle do biegu, po stronie drzwi, patrzy
  na ścianę z oknami (`M06…widok_W`). Aga widoczna od stóp do głowy lub od kolan, cały czas w środkowej części kadru.
  „EXACTLY ONE person, appears ONCE, no reflection of her in the windows.”
- **Start:** Aga już w biegu w lewej połowie kadru, profil w prawo (`AGA_dzis34_3_4_prawo`, `_sylwetka`).
- **Sekunda po sekundzie:** 0–4,0 biegnie równym krokiem z LEWEJ do PRAWEJ po wolnej podłodze między kamerą a oknami,
  ok. 1 m od ściany z oknami; ramiona pracują, fartuch rozwiany za nią, stetoskop podskakuje na szyi; wzrok przed siebie,
  nie ogląda się; ok. 2,0 jedno szybkie mrugnięcie; nie zwalnia ani razu; w 4,0 s nadal biegnie.
- **Dźwięk:** kroki biegu na posadzce (bieg — kroki dozwolone), urywany oddech; tło pustego korytarza, bez buczenia.
- **Koniec:** Aga w biegu w środku/prawej połowie kadru.
- **NIGDY:** inni ludzie; Aga nie zatrzymuje się, nie wchodzi w drzwi, nie przenika przez ścianę; stetoskop nie znika.
- **Kontrola:** stopy na podłodze co 0,25 s (bieg = łatwo o „pływanie”); brak drugiej Agi w odbiciu szyb.

### UJ22-06 — Karolina pod oknem, telefon, sweter (bez mowy) — 6 s
- **Kadr:** plan średni, kamera statyczna, nisko (na wysokości oczu siedzącej), od strony drzwi (poprawiona
  `M16…zero_day`, sek. 5 pkt 5): Karolina z LEWEJ pod oknem, fotel ze swetrem z PRAWEJ, okno w kadrze, półmrok.
  „EXACTLY ONE person, appears ONCE.”
- **Start:** Karolina siedzi na podłodze przed kaloryferem pod oknem, plecami oparta o ścianę pod parapetem, kolana
  podciągnięte; smartfon z CZARNYM ekranem w obu dłoniach na kolanach; wzrok na ekranie (`KAROLINA_19_glowny`,
  `_3_4_lewo`). Na fotelu po prawej żółty sweter, dinozaur w okularach przodem do kamery, wyraźny.
- **Sekunda po sekundzie:** 0–3,0 nieruchomo, wzrok na czarnym ekranie, brwi lekko ściągnięte; ok. 3,5 jedno wolne
  mrugnięcie; ok. 4,5 głębszy wdech (ramiona lekko w górę i w dół); 4,5–6,0 bez ruchu, wzrok się nie unosi.
- **Dźwięk:** cichy szum mieszkania, odległe dźwięki zza okna (bez buczenia); wdech ok. 4,5 s tylko jeśli słychać w obrazie.
- **Koniec:** jak start.
- **NIGDY:** ekran telefonu się nie zapala; sweter się nie przesuwa; dinozaur nie zmienia kształtu/koloru; drzwi pokoju się
  nie ruszają; Karolina nie płacze.

### UJ22-07 — Vera przed telewizorem z mapą świata (bez mowy) — 7 s
- **Kadr:** zbliżenie (od piersi), kamera statyczna na wysokości oczu (`M21…widok_N`): Vera siedzi na brzegu łóżka, w 3/4
  profilu zwrócona w PRAWO; róg włączonego TV przy prawej krawędzi kadru, nieostry, mapa świata (styl jak UJ22-01, bez
  napisów); poświata ekranu na jej twarzy; noc, lampka nocna ciepło w tle. „EXACTLY ONE person, appears ONCE.”
- **Start:** siedzi wyprostowana, dłonie na kolanach (poza kadrem), patrzy w ekran (`VERA_dzis64_3_4_prawo`).
- **Sekunda po sekundzie:** 0–3,0 twarz bez wyrazu, powieki równe, usta zamknięte; 3,0–5,0 brwi ledwie unoszą się
  (rozpoznanie), kąciki ust opadają; 5,0–7,0 wzrok zastyga, oddech płytszy (ledwie widoczny ruch ramion).
- **Dźwięk:** cichy szum pokoju; TV bez mowy i bez muzyki; cisza.
- **Koniec:** jak start, twarz zastygła.
- **NIGDY:** triumf, uśmiech, łzy; Vera nie wstaje, nie dotyka twarzy; drzwi pokoju nie otwierają się; brak napisów na TV.

### UJ22-08 — centrum ESA, „ARES IV — SIGNAL INTERRUPTED.” (bez mowy) — 5 s
- **Kadr:** plan zbliżony, kamera statyczna (poprawiona `M22…glowny`, sek. 5 pkt 6): twarz kobiety z LEWEJ w 3/4 w prawo
  (`KONSOLA_ESA_40_3_4_prawo`), z PRAWEJ ekran konsoli, płaski, prawie na wprost kamery (pod nakładkę tekstu w montażu).
  „EXACTLY ONE person, appears ONCE.”
- **Start:** siedzi, palce lekko na klawiaturze, wzrok na ekranie; ekran jednolity ciemnoszary.
- **Sekunda po sekundzie:** 0–3,0 ekran miga: jednolite czerwone pole zapala się i gaśnie trzy razy (ok. 0,3 / 1,3 / 2,3 s),
  BEZ liter; 0–1,5 palce lekko się poruszają; 1,5 ruch palców urywa się, dłonie zastygają na blacie; 1,5–3,0 oczy otwierają
  się szerzej, brwi w górę, usta lekko się rozchylają; 3,0–5,0 całkowity bezruch, wstrzymany oddech; ekran po 3,0 s świeci
  stałym czerwonym polem.
- **Dźwięk:** cichy sygnał przy każdym mignięciu (z klatek); cisza sali, bez buczenia.
- **Koniec:** kobieta zastygła, dłonie na blacie, ekran czerwony.
- **NIGDY:** kosmos, gwiazdy, statek, orbity za oknem i na ekranach (NTECH L125); żadnych liter w kadrze (komunikat
  wkłada montaż — Q-08 A); kamera się nie rusza.
- **Kontrola:** czy ekran jest płaski i nieruchomy (nakładka tekstu bez śledzenia).

### UJ22-09 — rzeczniczka: „Wirus Y. Klinicznie HYV-1…” (okno rzeczniczki) — 18 s
- **Kadr:** plan zbliżony (od piersi), INNY niż UJ22-02 (bliżej, kamera nieco niżej), ta sama oś: z przejścia sali na
  mównicę (`M20…glowny`); rzeczniczka patrzy w salę lekko w LEWO od obiektywu (`RZECZNICZKA…_3_4_lewo`); szklanka na prawej
  stronie blatu w dolnym rogu kadru. Kamera statyczna. „EXACTLY ONE person, appears ONCE. She (voice of Audio 1).”
- **Start:** stoi za mównicą, kartkę trzyma w obu dłoniach na wysokości blatu, wzrok na kartce, usta zamknięte.
- **Sekunda po sekundzie:** 0–1,0 patrzy jeszcze w kartkę (czytanie skończone, usta zamknięte); 1,0–2,0 obiema dłońmi
  kładzie kartkę płasko na blacie, dłonie zostają na kartce; 2,0–3,0 powoli podnosi głowę i wzrok na salę; 3,0–4,0 krótki
  wdech nosem, bez ruchu; **4,00–13,71 mówi** równo, sucho, bez emocji, dłonie nieruchomo na kartce; przy pauzie
  ok. 9,9–10,1 jedno krótkie zaciśnięcie szczęki przed „sto procent”; 13,71–18,0 stoi nieruchomo, usta zamknięte, patrzy w
  salę.
- **Okno ust:** rzeczniczka **4,00–13,71** (E01-S14-001, mowa netto 9,71 s, plik 9,95 s). Fragmenty wewnątrz (mój pomiar
  silencedetect, ±0,1 s): „Wirus Y.” 4,00–5,20; pauza 5,20–5,61; „Klinicznie HYV-1.” 5,61–7,97; pauza 7,97–8,44;
  „Śmiertelność u mężczyzn:” 8,44–9,89; pauza 9,89–10,09; „sto procent.” 10,09–10,92; pauza 10,92–11,42; „Nie odnotowano
  żadnego przypadku przeżycia.” 11,42–13,71. W pauzach usta zamknięte.
- **Dźwięk:** tło sali cichnie przed 4,0 s; brak efektów. Plik audio kładziony na zmierzony początek ust.
- **Koniec:** stoi, dłonie na kartce, szklanka nietknięta, usta zamknięte.
- **NIGDY:** gesty rękami, sięganie po szklankę, picie; usta poruszają się przed 4,00 lub po 13,71; łzy; napisy, logo.
- **Uwaga:** w montażu ujęcie ok. 16,7 s (plik dopasowania), reszta bezruchu wycinana.

### UJ22-10 — sala bez pytań (bez mowy) — 4 s
- **Kadr:** plan ogólny zza mównicy w głąb sali (poprawiona `M20…widok_S`, sek. 5 pkt 2): na pierwszym planie blat mównicy
  z mikrofonem, kartką i szklanką (szklanka po LEWEJ stronie blatu z tego widoku), za nim siedzący dziennikarze, kamery TV
  na statywach. Rzeczniczki NIE ma w kadrze (kamera stoi na jej miejscu). Kamera statyczna.
- **Start:** 15–25 dziennikarzy siedzi nieruchomo, wzrok na mównicy.
- **Sekunda po sekundzie:** 0–2,0 nikt się nie rusza, rzadkie mrugnięcia, usta zamknięte; 2,0–3,0 dwie osoby w środkowych
  rzędach powoli opuszczają wzrok; 3,0–4,0 bezruch, nikt nie podnosi ręki, nikt nie mówi.
- **Dźwięk:** pełna cisza sali, ledwie słyszalny oddech; bez kaszlu i szmeru, bez buczenia.
- **Koniec:** jak start, dwie osoby z opuszczonym wzrokiem.
- **NIGDY:** ktoś wstaje, podnosi rękę, mówi; ręka lub sylwetka rzeczniczki na pierwszym planie; napisy na mikrofonach i
  kamerach.

### UJ22-11 — Marta sama przy konsoli, mapa za nią (bez mowy) — 10 s
- **Kadr:** plan półśredni z boku, wysokość oczu (poprawiona `M02_PSE_SALA_PL_widok_W` w stanie zero day, sek. 5 pkt 4):
  Marta w lewej połowie kadru, w profilu 3/4 zwrócona w PRAWO (`MARTA_38_3_4_prawo`), przed nią monitory konsoli; telebim
  z mapą Polski w tle po PRAWEJ, nad konsolami. Bardzo wolny, ciągły najazd najwyżej ok. 10 % kadru — plan się NIE zmienia
  (nikt nie chodzi, ruch kamery dozwolony). „EXACTLY ONE person, appears ONCE.”
- **Start:** siedzi przy głównej konsoli, dłonie przy klawiaturze, wzrok w monitor; mapa prawie cała pomarańczowa, kilka
  czerwonych punktów.
- **Sekunda po sekundzie:** 0–6,0 Marta bez ruchu, wzrok na monitorze; na mapie za nią kolejno zapalają się czerwone punkty
  (co ok. 0,4–0,5 s, razem do kilkunastu), każdy zostaje; 3,0–6,0 wzrok powoli unosi się znad monitora; 6,0–7,0 podnosi
  głowę i patrzy na mapę (w prawo i w górę); 7,0–8,0 brwi lekko w górę, usta lekko rozchylone; 8,0–10,0 zastyga, wstrzymany
  oddech, potem powolny wydech.
- **Dźwięk:** przy każdym punkcie cichy sygnał alarmowy (z klatek zapalenia, ok. co 0,4 s); cichy szum klimatyzacji, bez
  buczenia. Muzyka wygasa w montażu.
- **Koniec:** Marta patrzy na mapę, kilkanaście punktów, mapa prawie cała pomarańczowa (jeszcze nie cała).
- **NIGDY:** dwie kobiety z UJ22-04 w kadrze (Q-10 A); Marta wstaje; mapa robi się cała czerwona; napisy na mapie;
  zmiana planu na zbliżenie.

### UJ22-12 — Karolina, drugi pokaz (bez mowy) — 4 s — PIERWSZA KLATKA
- **Kadr:** identyczny jak UJ22-06 (ta sama referencja, ta sama pozycja kamery). Kamera statyczna.
- **Metoda:** pierwsza klatka = klatka z gotowego UJ22-06 przerobiona Seedream tak, że Karolina patrzy przed siebie (wzrok
  na wysokości kamery, w pustkę), telefon nadal w obu dłoniach (Q-06 A). Do akceptacji.
- **Sekunda po sekundzie:** 0–4,0 patrzy przed siebie, nie mruga, brwi i usta bez zmian, oddech niewidoczny.
- **Dźwięk:** cisza z cichym tłem mieszkania; brak muzyki.
- **Koniec:** jak start. Po klipie twarde cięcie na UJ22-14 (bez czerni) [ECHO-111 9A; było: cięcie w czerń].
- **NIGDY:** jak UJ22-06.

### UJ22-13 — ~~czarny ekran — 2 s~~ ZWYKŁE CIĘCIE (MONTAŻ, bez generowania) [ECHO-111 9A]
- **[ECHO-111 9A]** Scenariusz: „Cięcie.” — po UJ22-12 twarde cięcie wprost na UJ22-14, bez czerni i bez 2 s ciszy. Dawny zapis (nieaktualny): natychmiastowe cięcie w czerń po UJ22-12, 2 s ciszy, twarde cięcie na UJ22-14 (Q-04 A, Q-05 A).

### UJ22-14 — Aga porównuje dwie sekwencje (bez mowy) — 6 s
- **Kadr:** plan średni-zbliżony, kamera statyczna (`M23…widok_E`): Aga na turkusowym taborecie, twarz z LEWEJ w 3/4 w prawo
  (`AGA_dzis34_3_4_prawo`), monitor z PRAWEJ z dwiema kolumnami kolorowych pasów obok siebie (nieczytelne); fartuch i
  stetoskop jak w UJ22-05 (ZAŁOŻENIE planu). „EXACTLY ONE person, appears ONCE.”
- **Start:** siedzi wyprostowana; PRAWA dłoń na myszy, LEWA płasko na blacie; wzrok na lewej kolumnie.
- **Sekunda po sekundzie:** 0–4,0 wzrok przeskakuje między lewą a prawą kolumną (ok. 4 razy), brwi ściągnięte, oczy
  zwężone, dłonie zupełnie nieruchome; 4,0–6,0 wzrok zatrzymuje się na prawej kolumnie (wynik), powieki otwierają się
  szerzej, oddech staje.
- **Dźwięk:** cichy szum urządzeń laboratorium (bez buczenia — pomiar < 200 Hz); brak efektów.
- **Koniec:** wzrok na wyniku, dłonie na myszy i blacie.
- **NIGDY:** drżenie rąk; klikanie, pisanie; drzwi (lewy pierwszy plan) się ruszają, ktoś wchodzi; czytelne litery na
  ekranie.

### UJ22-15 — „To niemożliwe.” szeptem (okno Agi) — 5 s
- **Kadr:** zbliżenie twarzy, INNY kąt niż UJ22-14 (bardziej od przodu, od strony monitora), kamera statyczna; monitor poza
  kadrem z prawej, jego zimne światło na twarzy; tło laboratorium nieostre. Dłonie poza kadrem. „EXACTLY ONE person,
  appears ONCE. Aga (voice of Audio 1).”
- **Start:** patrzy w prawo na ekran poza kadrem, oczy szeroko otwarte, usta zamknięte.
- **Sekunda po sekundzie:** 0–2,0 bez ruchu, wzrok na ekranie; **2,00–3,51 szepcze** do siebie, usta ledwie się poruszają,
  brwi lekko w górę; 3,51–5,0 usta zamknięte, wzrok bez zmian, oddech wstrzymany.
- **Okno ust:** Aga **2,00–3,51** (E01-S14-002, mowa netto 1,51 s; „one short whispered line, mouth moves only about 1.5 s”).
- **Dźwięk:** cisza z oddechem; plik szeptu na zmierzony początek ust.
- **Koniec:** twarz nieruchoma, usta zamknięte.
- **NIGDY:** głośna mowa, łzy, ruch głowy; usta ruszają się poza oknem.

### UJ22-16 — Vera patrzy na własne dłonie, TV wyłączony (bez mowy) — 6 s
- **Kadr:** zbliżenie od góry klatki piersiowej (Q-17 A), INNY kąt niż UJ22-07 — bardziej od przodu (`M21…widok_E`):
  Vera siedzi na tym samym brzegu łóżka, w tle z PRAWEJ ciemny, WYŁĄCZONY telewizor, nieostry; dłonie w dolnej części
  kadru. Kamera statyczna. „EXACTLY ONE person, appears ONCE.”
- **Start:** dłonie otwarte, wnętrzem do góry, leżą na kolanach (już w pierwszej klatce — dłonie się nie ruszają); wzrok
  przed siebie (`VERA_dzis64_glowny`).
- **Sekunda po sekundzie:** 0–2,0 wzrok powoli opada z przestrzeni na dłonie, głowa lekko się pochyla; 2,0–6,0 patrzy na
  dłonie nieruchomo, mruga rzadziej niż zwykle, oddech coraz cichszy.
- **Dźwięk:** cisza, ledwie słyszalne tło pokoju; brak muzyki.
- **Koniec:** głowa pochylona, wzrok na dłoniach. Po klipie natychmiastowe cięcie w czerń (montaż).
- **NIGDY:** TV się włącza; dłonie zmieniają ułożenie, splatają się; Vera wstaje; drzwi pokoju.

### UJ22-17 — czarny ekran — 3 s (MONTAŻ, bez generowania)
- HARD CUT TO BLACK po UJ22-16, cisza co najmniej 3 s (PRZ L169); co dalej (SCENA 15 czy napisy) — Q-16.

## 5. Przygotowanie przed generowaniem (tanie kroki, do zgody właściciela)

1. **Mapa świata — pierwsza klatka UJ22-01** (Seedream, ok. 0,04 USD): mapa bez żadnych napisów i granic, pomarańcz tylko
   przy wybrzeżach; styl zgodny z mapą na TV w `M21…glowny`. Brak referencji — do akceptacji.
2. **`M20…widok_S` z dziennikarzami** (Seedream, ok. 0,04 USD): 15–25 siedzących dziennikarzy, twarze nierozpoznawalne;
   na mównicy mikrofon, kartka i szklanka po LEWEJ stronie blatu; reszta sali bez zmian.
3. **`M02_PSE_SALA_PL_zero_day` poprawiona** (Seedream, ok. 0,04 USD): mapa Polski prawie cała POMARAŃCZOWA (od brzegów ku
   środkowi), kilka czerwonych punktów; usunąć czerwoną poświatę z sufitu i podłogi (światło chłodne, przygaszone);
   przewrócone krzesło, kubki, szklane drzwi zamknięte — bez zmian.
4. **`M02_PSE_SALA_PL_widok_W` w stanie zero day** (Seedream, ok. 0,04 USD): ta sama mapa co pkt 3, puste krzesła, kubki na
   blatach; wolne miejsce przy głównej konsoli (dla Marty).
5. **`M16_POKOJ_KAROLINY_zero_day` poprawiona** (Seedream, ok. 0,04 USD): półmrok (lampki i lampa wyłączone, szare światło
   z okna), usunięty okrągły stolik spod okna (wolna podłoga przed kaloryferem), usunięty telefon z podłogi; fotel i sweter
   bez zmian (dinozaur w okularach przodem).
6. **`M22_ESA_DARMSTADT_KONTROLA_glowny` poprawiona** (Seedream, ok. 0,04 USD): okna z gwiazdami zastąpione ścianą lub
   zasłoniętymi żaluzjami; duże ekrany bez orbit i kosmosu (ciemne lub z prostymi wykresami bez liter).
7. **Pierwsza klatka UJ22-12** (Seedream, ok. 0,04 USD, po wygenerowaniu UJ22-06): Karolina patrzy przed siebie.
8. **Odsłuchy:** (a) E01-S14-001 — nagranie jest po POLSKU, a SCEN L1194 każe mówić po angielsku z napisami PL (D-1);
   nagranie trwa 9,71 s mowy netto wobec celu 7,0 s (14 słów, cztery pauzy 0,20–0,50 s) — czy tempo nie za wolne; (b)
   E01-S14-002 — czy to rzeczywiście szept (prawie bezdźwięczny), a nie cicha mowa.
9. **Tła dźwiękowe** (sala WHO, PSE, szpital, mieszkanie, hotel, ESA, laboratorium): przed użyciem pomiar pasma < 200 Hz i
   przerw ciszy (rejestr: buczenie).

Razem obrazy: 7 (ok. 0,28 USD).

## 6. Długości i koszt (Seedance 2.5 Flash 480p, ok. 0,0675 USD/s)

| Ujęcie | W planie (s) | Generować (s) | Koszt (USD) |
|---|---|---|---|
| UJ22-01 | 5 | 5 | 0,34 |
| UJ22-02 | 6 | 7 | 0,47 |
| UJ22-03 | 5 | 5 | 0,34 |
| UJ22-04 | 6 | 6 | 0,41 |
| UJ22-05 | 4 | 4 | 0,27 |
| UJ22-06 | 6 | 6 | 0,41 |
| UJ22-07 | 7 | 7 | 0,47 |
| UJ22-08 | 5 | 5 | 0,34 |
| UJ22-09 | 14 | 18 | 1,22 |
| UJ22-10 | 4 | 4 | 0,27 |
| UJ22-11 | 10 | 10 | 0,68 |
| UJ22-12 | 4 | 4 | 0,27 |
| UJ22-13 | 0 (cięcie, było 2 s czerni) [ECHO-111 9A] | 0 (montaż) | 0,00 |
| UJ22-14 | 6 | 6 | 0,41 |
| UJ22-15 | 4 | 5 | 0,34 |
| UJ22-16 | 6 | 6 | 0,41 |
| UJ22-17 | 3 | 0 (montaż) | 0,00 |
| **Razem wideo** | **95 s** | **98 s (15 klipów)** | **ok. 6,62 USD** (98 × 0,0675 = 6,615; suma zaokrągleń wierszy 6,65) |
| Obrazy przygotowawcze (sek. 5) | | 7 obrazów | ok. 0,28 USD |

Długość sekwencji po montażu: ok. 97,7 s (plan 95 s po usunięciu 2 s UJ22-13 + 2,7 s dłuższa kwestia rzeczniczki; plik dopasowania). Deklarowane
`ok. 4 min` — luka bez zmian (Q-01). Plik dopasowania podaje dla czerni UJ22-13 i UJ22-17 „Generować 4 s” — nie generujemy
(−8 s, ok. −0,54 USD). Generowanie: po jednym ujęciu, każde pokazane osobno (§11), tylko na wyraźne polecenie z kwotą.

**Decyzje dla właściciela (krótko):**
- **D-1 (język kwestii rzeczniczki, RZ-07/Q-07/Q-15):** nagranie E01-S14-001 jest po polsku. A) zostaje PL w klipie (bez
  napisów) — okna jak w karcie; B) nagrać EN zgodnie z SCEN L1194 (napisy PL w montażu) — okna do przeliczenia z nowego
  nagrania; to samo pytanie dla szeptu Agi (Q-15).
- **D-2 (mapa PSE, Q-09):** w karcie mapa Polski z referencji (prawie cała pomarańczowa w obu pokazach, w UJ22-04 nieostra);
  referencja `_zero_day` ma mapę czerwoną — poprawiam na pomarańczową wg SCEN L1201.
- **D-3 (Karolina, strony kadru):** Karolina z lewej, fotel z prawej (zgodnie z referencją), zamiast odwrotnie z planu.
- **D-4 (ulica):** światło ciepłe z referencji `M01…zero_day` zamiast chłodnego z planu; pies z referencji.
- **D-5 (ESA):** referencja pokazuje kosmos — poprawa wg NTECH L125.
- Pozostałe pytania planu (Q-01…Q-19) bez zmian; karta przyjmuje warianty A.

## 7. Kontrola każdego wygenerowanego ujęcia (zanim pokażę właścicielowi)

1. Cały klip od 0 s w pełnej rozdzielczości, co 0,25 s; przy biegu Agi (UJ22-05) i psie (UJ22-03) dodatkowo 10 kl./s na
   wycinku stóp/łap.
2. Stopy i łapy zawsze na podłodze/jezdni; sylwetki nie nachodzą na konsole, mównicę, krzesła, łóżko, fotel.
3. Liczba osób = tyle, ile w karcie; nikt nie jest zdublowany (dłoń w UJ22-02 bez drugiej postaci; brak odbić Agi w
   szybach); strony kadru zgodne z osią (sek. 1).
4. Drzwi: szklane drzwi PSE, drzwi pokoju Karoliny, hotelu i laboratorium — nieruchome przez cały klip.
5. Usta: pomiar na wycinku ust co 0,1 s (UJ22-09 z podziałem na pięć fragmentów, UJ22-15); poza oknami usta zamknięte;
   plik audio przesuwany do ruchu ust (bez ponownego generowania).
6. Rekwizyty zgodne z tabelą w sek. 3 na początku i na końcu klipu (kartka, szklanka, telefon z czarnym ekranem, sweter z
   dinozaurem, przewrócone krzesło, stan TV, stan mapy).
7. Brak czytelnego tekstu, logo, kosmosu (UJ22-08) i nazw na mapach (UJ22-01, UJ22-04, UJ22-11).
8. Po miksie: strumień audio i poziom > -60 dB; tło bez buczenia (pasmo < 200 Hz); efekty (syreny, sygnały, szklanka,
   pazury, kroki) na zmierzonych klatkach.
