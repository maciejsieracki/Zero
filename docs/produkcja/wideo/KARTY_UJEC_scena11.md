# E01 — Scena 11 (Centrum PSE, T−4, ranek): karty ujęć z rozpisaniem sekunda po sekundzie

Polecenie właściciela (2026-12-06): „tak dokładnie musisz opisywać wszystkie sceny na podstawie obecnych błędów […] sekundę po
sekundzie, co się ma dziać, co ktoś ma robić, jak ma otwierać, jak ma przechodzić, skąd ma wchodzić”.

Podstawa: plan `docs/produkcja/ujecia/UJ18_scena11.md` (kwestie, kolejność, akcje: sek. 2, 3A–3G, 3.1, 4.5), okna ust i
długości z realnego audio `docs/produkcja/wideo/E01_ujecia_dopasowane_do_audio.md` (sekcja `## UJ18_scena11`), mowa netto
`docs/produkcja/audio/E01_czasy_realne.json` (E01-S11-001…006) i pomiar pauz w plikach `media/elevenlabs_nowe/E01/E01-S11-00*.mp3`
(ffmpeg `silencedetect`, lokalnie, bez kosztów), rejestr błędów `INSTRUKCJA_unikanie_bledow_generowania_wideo.md` (§0, §3, §9,
§11, §12, §14 i dodatki ECHO-103 aż do S2-L v3), wzór `KARTY_UJEC_P1.md`, ustalenia sali PSE ze sceny 2 (`KARTY_UJEC_sceny_2.md`).
Obejrzane referencje: plansze `/tmp/claude-0/plansze/UJ18_scena11_*.jpg`. Ten plik niczego nie generuje i nic nie kosztuje.

## A0. Przegląd po produkcji scen 0–6 i wstawki T−10 (ZERO-E01-UJECIA-014, 2026-12-07)

**Sekwencja w filmie:** **scena 15** (dawna scena 11, UJ18, PSE, T−4) (`docs/produkcja/NUMERACJA_SCEN_E01.md`).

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
- **Pełna sala PSE:** przy każdym biurku w kadrze siedzi pracujący operator; wolne są wyłącznie miejsca ustalone dla tej sceny (niżej); nikt z tła nie stoi i nikt nie przypomina Marty ani Tomka; gęstość ludzi zgodna z planem ogólnym sceny. Zapisy „2–3 operatorów daleko w głębi” w tej karcie są nieaktualne [ECHO-160, ECHO-167, ECHO-170].
- **Referencje sali:** pełna sala `media/referencje/miejsca/M02_PSE_SALA_PL_*_v6` (i _v3–_v5 wg `OCENA_referencji_sali_pelnej_runda5.md`, PASS) — plansza `REF_sala_pelna_FINAL_do_akceptacji.jpg` CZEKA na akceptację właściciela [ECHO-201]; tylko warianty „PL” (bez „PL” na telebimie jest mapa Japonii) [B-058].
- **Stanowisko i stałe błędy generatora w tej sali:** jeden telebim (nigdy dwa), jeden telefon stacjonarny na biurku Marty przy PRAWYM monitorze, geografia jak kanon tła `media/scena5/klatki/UJ7-11_start_v5.jpg` (telebim z lewej kadru, okna w głębi i z prawej), sala nie może wyjść w lustrze; drzwi sali SZKLANE, zamknięte [`DECYZJE_ORKIESTRATORA_klatki_S6_runda1.md` pkt 2, 5, 7, 9; `OCENA_klatek_S6_runda1.md`].
- **Napis czasu:** jeśli scena ma napis, to w formacie „T−4” (litera T, znak minus U+2212, liczba; bez „dni”, bez „minus”), na początku sceny, w montażu [decyzja właściciela 2026-12-06 w `DECYZJE_karty_ujec.md`; scenariusz E01 L89–90; B-151]. Scenariusz ma ten nagłówek na początku sceny, więc napis jest częścią kanonu (nota produkcyjna scenariusza, ECHO-107).

### A0.2 Zmiany i ryzyka właściwe tej karcie

- **Wolne miejsca:** scenariusz: „Sala normalnie wyglądająca -- ale dwa miejsca są puste.” → w UJ18-01 i każdym kadrze z biurkami zajęte są wszystkie biurka poza DWOMA ustalonymi w sek. 1 karty (stanowisko Tomka + sąsiednia konsola, krzesło wsunięte, monitor ciemny); od UJ18-09 Marta siedzi przy konsoli Tomka. Stanowiska R-19 i R-22 dla Agnieszki i Eli („wolnych stanowisk”) — jeśli to inne biurka niż dwa puste, nie mogą być widoczne w UJ18-01 (inaczej sala ma więcej niż dwa wolne miejsca) — PYTANIE w `PRZEGLAD_planow_po_scenach_0-6.md`. Wiersz „Statyści (UJ18-01) 2–3 operatorów daleko w głębi” nieaktualny [ECHO-160, ECHO-167; scenariusz E01 sc. 15].
- **Okna mowy:** 4 z 5 kwestii z rozbieżnością > 40 ms — poprawić wg `AUDYT_czasow_dialogow_E01.md` sek. 4 „Scena 15” [ECHO-180].
- **Tempo dialogu:** „Gdzie jest Tomek?” → odpowiedź Beaty ≤ 1,0 s; „Beata urywa. Patrzą na siebie.” to zapisana pauza [ECHO-172, ECHO-176].
- **Drzwi przy wejściu Agnieszki i Eli:** pokazane na wprost, ręka wg strony klamki, drzwi nie zamykają się same; efekt dźwiękowy tylko na widoczne otwarcie/zamknięcie [scenariusz E01 L91–93; B-143].

## 0. Co zmieniam względem planu UJ18 (i dlaczego — z rejestru błędów)

| Plan UJ18 | Zmiana | Błąd z rejestru, który to wymusza |
|---|---|---|
| UJ18-04: „Marta po P, w 3/4 z tyłu”; UJ18-11: „Marta po L w pierwszym planie” | dwójki zawsze z boku, obie osoby w tej samej odległości od kamery (ok. 3 m); w UJ18-11 Marty NIE ma w kadrze (tylko Agnieszka i Ela) | S2-I: ramię/postać na pierwszym planie = druga, zdublowana postać |
| UJ18-04 i UJ18-05 to ten sam plan dwójki po sobie (mowa → milczenie) | jeden klip „UJ18-04/05” (8 s): dokończenie kwestii Beaty, urwanie, wspólne spojrzenie | rejestr scen 0–1: ten sam punkt widzenia po cięciu = „urwana klatka”; dwa klipy z jednym cięciem → jedno ujęcie (§10, K07+K08) |
| Podział kwestii E01-S11-002 z pliku dopasowania: UJ18-03 okno 1.50–7.00, UJ18-04 okno 1.00–1.76 (podział mechaniczny po długości planu — cięcie wypada w środku „I Kacper powiedział, \| że…”) | cięcie w realnej pauzie pliku 2,99–3,23 s (= koniec L1015 „…od przedwczoraj.”, zgodnie z planem sek. 2.3): UJ18-03 okno **1,50–4,49**, UJ18-04/05 okno **1,50–4,53**; oba z 1,5 s zapasu | S2-B: każde ujęcie z mową ma ≥ 1 s zapasu, także po cięciu (okno 1.00 w UJ18-04 było za wcześnie); §9: okno z mowy netto. Decyzja do potwierdzenia przez właściciela (sek. 5, pkt 6) |
| UJ18-09 „plan pełny, kamera śledząca Martę”: Marta idzie i siada + dwie kobiety wchodzą + kiwnięcie — 5 s | dwa ujęcia: **UJ18-09a** Marta przechodzi 3 kroki do stanowiska Tomka i siada (kamera STATYCZNA, TRYB KLATEK, 6 s); **UJ18-09b** Agnieszka i Ela wchodzą przez szklane drzwi (drzwi rozpisane, 6 s). Kiwnięcie Marty „w stronę wolnych stanowisk” przeniesione na początek UJ18-10, PRZED okno mowy | S2-L v1/v2: ruch między meblami przy ruchomej kamerze = przechodzenie przez biurka; S2-H: dwie przestrzenie w jednym klipie; S2-C: za dużo akcji w jednym klipie |
| „Dwie inne kobiety wchodzą do sali” (bez drzwi) | szklane drzwi sali (z referencji): zamknięte → Agnieszka otwiera PRAWĄ ręką do środka sali → obie wchodzą → Ela zamyka PRAWĄ ręką; sekundy i dźwięki na klatki | S2-A: drzwi bez jawnego otwarcia/zamknięcia |
| UJ18-11: kobiety siadają i otwierają laptopy — 3 s (gen. 4 s) | 6 s: laptop na blat, krzesło odsunięte ręką, siada, otwiera laptop; kamera statyczna, tryb klatek | S2-L: siadanie bez odsunięcia krzesła; S2-C |
| UJ18-12: „Marta w profilu ku L, za nią telebim” | Marta w 3/4 od tyłu, w średniej odległości, telebim z mapą w głębi przed nią (inaczej geometria sali nie pozwala mieć jednocześnie profilu w lewo i telebimu za nią); Beata poza kadrem | S2-I (nikt blisko kamery); geografia z referencji (sek. 1) |
| UJ18-14: telefon w 4 s | 5 s; ruch telefonu jedną (PRAWĄ) ręką, rozpisany | S2-C: dużo akcji = spóźnienia |
| Telebim: widoki `M02_PSE_SALA_PL_widok_N/E/S/W` mają ZIELONĄ mapę (scena 2, „normalna środa”) | w scenie 11 mapa jak w `M02_PSE_SALA_PL_mapa_pomaranczowa` (Polska, kilkanaście pomarańczowych punktów); widoki N/E/S/W do poprawy Seedream (sek. 5); czerwonych punktów nie ma (RZ-06) | ECHO-103: treść referencji niezgodna z akcją (mapa Japonii); §12 pkt 3 |
| Plan 3B/3G: „hum systemów i klimatyzacji wyraźny” ([DZW] L74), „kroki dwóch osób” | tło bez buczenia (jak sc. 2: klawiatury, kliknięcia, przerwy ciszy, pasmo < 200 Hz wycięte); kroków NIE dodajemy (spokojny chód). Napięcie ciszy = brak głosów, nie buczenie | rejestr sc. 2: „cały czas coś buczy”, „szum”; decyzja właściciela z sc. 2 o krokach. **Rozbieżność z [DZW] — decyzja właściciela** |
| Plan 3G: prompty i mowa po angielsku (Q-04) | mowa PL z gotowych plików E01-S11-001…006 (ECHO-104); w prompcie polski tekst kwestii i „X (voice of Audio n)” | §9, ECHO-103 (przypisanie głosu) |
| Strój: plan „dark work outfit”, Beata „krótkie jasne włosy” ([BEAT]) | strój przepisany z obrazów referencyjnych (sek. 2) | ECHO-103: opis stroju z referencji, nie ze scenariusza |
| `T−4` (LK-12) | jeśli będzie napisem — tylko w montażu; w obrazie zero tekstu | AN3 R-45; generator psuje napisy |
| Okna mowy | z mowy netto (realne audio), ≥ 1 s zapasu (tu 1,5 s); ruch fizyczny kończy się PRZED oknem; słuchająca ma usta zamknięte | S2-B, S2-C, S2-D |

## 1. Geografia miejsca (stała dla wszystkich ujęć)

**Sala dyspozytorska PSE (M02, wersja z mapą Polski `M02_PSE_SALA_PL_*`).** Patrząc na telebim (`glowny`, `widok_N`,
`mapa_pomaranczowa`): telebim (wielka ściana ekranów 4×3 z mapą Polski) na ścianie w głębi, pośrodku; po prawej wysokie okna;
po lewej szara szafa i roślina przy ścianie; sufit z kratownicą kablową i klimatyzatorami kasetonowymi. Rzędy ciemnoszarych
konsol z 2–3 monitorami, telefonami i czarnymi krzesłami biurowymi na kółkach — wszystkie twarzą do telebimu. Między rzędami
przejścia z płaskiej podłogi z płytek; **przeszkoda:** w lewym przejściu otwarte kanały kablowe w podłodze (kratki z kablami,
`glowny`/`mapa_pomaranczowa`) — nikt po nich nie chodzi, droga postaci zawsze po płaskich płytkach.

**Drzwi.** Jedne szklane drzwi sali w aluminiowej ramie (`widok_S` — na wprost, po prawej stronie kadru; w `glowny` widoczne
na prawej krawędzi kadru, blisko kamery). Skrzydło pojedyncze, przeszklone na całą wysokość; **klamka (dźwignia) przy LEWEJ
krawędzi** skrzydła (widok od środka sali), zawiasy po prawej; czytnik kart na ścianie z lewej od drzwi. Drzwi **otwierają
się DO ŚRODKA sali** (jak w scenie 2: Marta pchnęła je z korytarza). Przez szybę widać korytarz/sąsiednie pomieszczenie
z monitorami. W tej scenie drzwi są ZAMKNIĘTE we wszystkich ujęciach poza UJ18-09b.

**Rozstawienie (ZAŁOŻENIE planu 3.1, przeniesione na referencję):** stanowisko Tomka = konsola z czarnym kubkiem i kartkami
na blacie (`mapa_pomaranczowa`, lewa krawędź, pierwszy rząd od kamery); krzesło Tomka odsunięte od biurka i lekko obrócone.
Drugie puste miejsce = sąsiednia konsola w tym samym rzędzie (krzesło wsunięte, monitor ciemny). Stanowisko Beaty = w tym samym
rzędzie, konsola na LEWO od stanowiska Tomka (patrząc od tyłu rzędu). Wolne stanowiska dla Agnieszki i Eli (R-dziewiętnaście,
R-dwadzieścia dwa) = dwie sąsiednie konsole w drugim rzędzie, po prawej. Drzwi po prawej → kobiety wchodzą z prawej (zgodnie
z planem „wejście z P”). **Wolna droga Marty** (UJ18-09a): przejście ZA rzędem (za oparciami krzeseł), od krzesła Beaty 3 kroki
w prawo do odsuniętego krzesła Tomka — płaska podłoga, bez mebli po drodze.

**Oś akcji:** Beata zawsze po LEWEJ i patrzy w PRAWO; Marta zawsze po PRAWEJ i patrzy w LEWO (na Beatę albo na swój ekran).
Agnieszka i Ela pojawiają się z PRAWEJ (drzwi, wolne stanowiska). Kamera nie przekracza osi Beata–Marta.

**Barwa:** ranek, chłodne równe światło robocze, ekrany jako źródła światła; mniej ciepła niż w scenie 2 ([NOTA] L12: od scen
7–11 ciepło barw opada). Referencje są słoneczne i ciepłe — w prompcie „cool, even morning working light, no warm sun
patches”, a w przygotowaniu (sek. 5) chłodniejsze widoki — każdy prompt.

## 2. Postacie (opis stroju z obrazów referencyjnych, nie ze scenariusza)

| Postać | Referencje | Wygląd do promptu |
|---|---|---|
| Marta (38) | `MARTA_38_glowny`, `_3_4_lewo` (patrzy w lewo), `_profil_lewo` (UJ18-10, -14), `_tyl` (UJ18-09a, -12) | ciemnobrązowe włosy luźno upięte w niski kok, kosmyki przy twarzy; grafitowo-czarna bluza/kurtka na zamek ze stójką, ciemna koszulka pod spodem, ciemne spodnie, ciemne buty. TELEFON (rekwizyt spoza referencji): ciemny smartfon w prawej kieszeni kurtki, ekran nigdy niewidoczny |
| Beata (40) | `BEATA_40_glowny`, `_3_4_prawo` (patrzy w prawo), `_profil_prawo` | jasne blond włosy do brody, lekko falowane, z przedziałkiem; rozpinany granatowo-szary kardigan, pod nim szarobeżowa bluzka z dekoltem na guziki (henley), ciemne spodnie, ciemne buty |
| Agnieszka (30–35) | `AGNIESZKA_30_35_glowny`, `_3_4_prawo`, `_tyl` | długie jasnobrązowe włosy związane nisko w kucyk, luźne kosmyki przy twarzy (`glowny` pokazuje włosy rozpuszczone, `_tyl` kucyk — przyjmuję kucyk; sek. 5 pkt 7); niebieska koszula dżinsowa (chambray) z podwiniętymi rękawami, granatowe spodnie. LAPTOP (spoza referencji): zamknięty srebrny laptop pod LEWĄ pachą |
| Ela (30–35) | `ELA_30_35_glowny`, `_3_4_prawo`, `_tyl` | czarne włosy do brody z grzywką (bob); ciemnooliwkowy sweter z okrągłym dekoltem, czarne spodnie z paskiem. LAPTOP (spoza referencji): zamknięty ciemnoszary laptop pod LEWĄ pachą |
| Tomek | — (nie występuje w kadrze; puste stanowisko) | — |
| Statyści (każdy kadr z biurkami) | pełna sala `M02_PSE_SALA_PL_*_v6` | **[ECHO-160, ECHO-167] przy każdym biurku w kadrze operator poza DWOMA pustymi (A0.2); zapis „2–3 operatorów” nieaktualny** — dawniej: 2–3 operatorów daleko w głębi, tyłem, nieostrzy; NIKT nie ma jasnego bobu (Beata), ciemnego koka z czarną kurtką (Marta), czarnego bobu (Ela) ani długiego kucyka (Agnieszka) |

Głosy: Marta = pliki E01-S11-001/003/005/006, Beata = E01-S11-002/004 (`media/elevenlabs_nowe/E01/`); w każdym prompcie
„Marta (voice of Audio 1)” itd., osoba mówiąca w ujęciu = Image 1.

## 3. Ciągłość rekwizytów i drzwi (stan na początku i końcu każdego ujęcia)

| Rekwizyt | UJ18-01 | UJ18-02–08 | UJ18-09a | UJ18-09b | UJ18-10 | UJ18-11 | UJ18-12–13 | UJ18-14 |
|---|---|---|---|---|---|---|---|---|
| Kubek Tomka (czarny, ceramiczny) | na blacie stanowiska Tomka, z lewej od klawiatury, obok kartki | to samo (w UJ18-02 i -04/05 nieostry w tle z prawej) | stoi; Marta go NIE dotyka | poza kadrem | stoi przy jej lewej dłoni (krawędź kadru) | poza kadrem | stoi obok klawiatury Marty | stoi |
| Krzesło Tomka | odsunięte od biurka, lekko obrócone | odsunięte (tło) | 2,5–3,2 s Marta obraca je PRAWĄ ręką, 3,2–4,2 siada, 4,2–5,0 podjeżdża do biurka | — | Marta siedzi | — | siedzi | siedzi |
| Drugie puste stanowisko | krzesło wsunięte, monitor ciemny | to samo (tło) | to samo, z prawej od Marty | — | — | — | to samo | — |
| Beata / jej krzesło | stanowisko Beaty poza kadrem | siedzi przy swojej konsoli; od UJ18-02 1,6 s obrócona głową i barkami ku Marcie, krzesło stoi w miejscu | siedzi, 0–1 s wraca wzrokiem do swojego ekranu | poza kadrem | poza kadrem | poza kadrem | poza kadrem | poza kadrem |
| Telefon Marty | — | w prawej kieszeni kurtki (niewidoczny) | w kieszeni | — | w kieszeni | — | w kieszeni | 0,3–1,0 wyjmuje PRAWĄ ręką, 1,0–2,2 patrzy, 2,2–3,0 chowa do prawej kieszeni |
| Laptop Agnieszki | — | — | — | zamknięty, pod LEWĄ pachą | poza kadrem | 0,3–1,0 kładzie na blacie, 3,0–4,0 otwiera | otwarty na blacie (sylwetka w tle UJ18-12) | — |
| Laptop Eli | — | — | — | zamknięty, pod LEWĄ pachą | poza kadrem | 0,6–1,3 kładzie na blacie, 3,5–4,5 otwiera | otwarty | — |
| Krzesła wolnych stanowisk (R-19, R-22) | wsunięte | — | — | — | — | wsunięte → 1,0–2,0 / 1,4–2,4 odsuwają PRAWĄ ręką → siadają | zajęte | — |
| Drzwi szklane | zamknięte (jeśli w kadrze) | zamknięte, poza kadrem | zamknięte, poza kadrem | zamknięte → 1,2–2,2 otwierają się do środka → 3,6–4,6 zamknięte | zamknięte | zamknięte | zamknięte | zamknięte |
| Mapa na telebimie | Polska, pomarańczowe punkty | ta sama | ta sama | (telebim poza kadrem lub ta sama) | — | — | ta sama, te same punkty | — |

## 4. Karty ujęć

Oznaczenia: **czas klipu** = sekundy od początku generowanego klipu (z zapasem przed mową; zapas wycinany w montażu). „Okno
ust” = jedyny czas, gdy dana osoba porusza ustami. Każdy prompt zawiera: barwę z sek. 1, opis postaci z sek. 2, oś akcji,
„EXACTLY N people … each appears ONCE, nobody close to the camera, no shoulder or head in the foreground”, „No cut inside the
clip”, zasadę fizyczną „desks and chairs are solid, nobody passes through furniture, people walk only on the flat tiled floor”,
„the wall screen shows a map of Poland with orange points, no text anywhere”, zakaz tekstu, muzyki i logo, oraz listę
NIGDY: żadne inne drzwi się nie otwierają, nikt nie wchodzi/wychodzi poza opisanym, rekwizyty nie znikają.
**Liczby z pliku dopasowania** (`E01_ujecia_dopasowane_do_audio.md`, sekcja UJ18_scena11) są przy każdym oknie podane
dosłownie; tam, gdzie je zmieniam, jest to zapisane.

### UJ18-01 — sala, dwa puste miejsca (bez mowy) — 4 s
- **Kadr:** plan ogólny sali z tyłu, ku telebimowi (`M02_PSE_SALA_PL_mapa_pomaranczowa` po poprawie światła, sek. 5);
  powolna panorama z prawej do lewej (dozwolona: nikt nie chodzi).
- **Start:** kadr na środek sali: rzędy konsol z pracującymi monitorami, telebim z mapą Polski z pomarańczowymi punktami
  w głębi; przy KAŻDEJ konsoli w kadrze poza dwoma pustymi siedzi operator tyłem (nieruchomo, piszą) [ECHO-160, ECHO-167; było: 2–3 operatorów daleko w głębi].
- **Sekunda po sekundzie:** 0–2,5 kamera sunie powoli w lewo nad rzędami; 2,5–4,0 zatrzymuje się na pierwszym rzędzie z
  lewej: stanowisko Tomka — kubek i kartki na blacie, krzesło odsunięte i lekko obrócone; obok drugie puste stanowisko
  (krzesło wsunięte, ciemny monitor). Nikt nie wchodzi w kadr.
- **Koniec:** dwa puste stanowiska w lewej połowie kadru, telebim w głębi.
- **Dźwięk:** tło sali bez buczenia (klawiatury w oddali, kliknięcia, przerwy ciszy); bez muzyki, bez głosów.
- **NIGDY:** żaden statysta nie przypomina Marty, Beaty, Agnieszki ani Eli; nikt nie siada na pustych miejscach; drzwi
  się nie otwierają; brak napisów na monitorach i telebimie.
- **Kontrola:** pomarańczowe punkty na mapie (nie zielona, nie czerwona mapa); kubek i krzesło Tomka w ostatniej klatce.

### UJ18-02 — „Gdzie jest Tomek?” (okno Marty) — 5 s
- **Kadr:** plan średni, dwójka z boku: kamera za rzędem konsol, w przejściu, ok. 3 m od obu kobiet, na wysokości oczu
  stojącej; Beata LEWA (siedzi przy swojej konsoli, plecami do kamery, potem profil w prawo), Marta PRAWA (stoi w przejściu
  za rzędem, ok. 1 m na prawo od krzesła Beaty, profil w lewo). W głębi monitory i telebim z mapą (`widok_N` z mapą
  pomarańczową, sek. 5); przy prawej krawędzi, nieostre: puste stanowisko Tomka (kubek, odsunięte krzesło). Kamera statyczna.
  „EXACTLY TWO people, each appears ONCE, nobody close to the camera”.
- **Start:** Beata siedzi, dłonie na klawiaturze, patrzy w swój ekran; Marta już stoi obok (dojście poza ekranem), ręce
  wzdłuż ciała, patrzy na puste stanowisko Tomka z prawej.
- **Sekunda po sekundzie:** 0–1,3 Marta przenosi wzrok z pustego stanowiska Tomka na Beatę, brwi lekko ściągnięte;
  1,50–2,73 **Marta mówi** prosto, rzeczowo; ok. 1,6–3,0 Beata obraca GŁOWĘ i barki w prawo, ku Marcie (krzesło zostaje
  w miejscu, dłonie zostają na klawiaturze), usta zamknięte; 2,73–5,0 obie patrzą na siebie, usta zamknięte, Beata płytki
  wdech.
- **Okno ust:** Marta 1,50–2,73 (E01-S11-001, mowa 1,23 s; dopasowanie: „MARTA S11-001 1.50–2.73”; „one short line, mouth
  moves only about 1.2 s”). Beata: usta zamknięte cały klip.
- **Koniec:** Beata z lewej obrócona ku Marcie, Marta z prawej stoi i patrzy na nią.
- **NIGDY:** Beata nie mówi i nie wstaje; Marta nie dotyka Beaty ani jej krzesła; nikt trzeci w kadrze; kubek nie znika.

### UJ18-03 — „Dzwoniła jego żona. Ma gorączkę od przedwczoraj.” (okno Beaty) — 6 s
- **Kadr:** plan średni zbliżony BEATY samej (od piersi), 3/4, patrzy w PRAWO (na Martę poza kadrem z prawej); chłodne
  światło ekranu na twarzy; tło: rzędy konsol i okna, nieostre (`widok_W` po poprawie). Kamera statyczna. Bez ramienia Marty.
- **Start:** jak koniec UJ18-02: Beata siedzi obrócona ku prawej, dłonie na klawiaturze (krawędź kadru).
- **Sekunda po sekundzie:** 0–1,3 patrzy na Martę, płytki wdech; 1,50–4,49 **mówi** równo, jak relacja, ale z napięciem
  w gardle; brwi lekko uniesione w środku; w pauzie 2,94–3,03 jedno mrugnięcie; wzrok nie ucieka od Marty; 4,5–6,0 milczy,
  usta zaciśnięte, oddech płytki.
- **Okno ust:** Beata 1,50–4,49 = plik E01-S11-002 od 0,00 do 2,99 s (zdania L1015; pauza wewnątrz ok. 2,94–3,03). Plik
  dopasowania podaje „BEATA S11-002 1.50–7.00 (ciąg dalej)” — **zmienione** (sek. 0): cięcie w realnej pauzie pliku
  2,99–3,23 s, nie w środku zdania o Kacprze.
- **Koniec:** Beata patrzy w prawo, usta zamknięte.
- **NIGDY:** nie wstaje, nie płacze; w kadrze nie ma drugiej osoby ani ramienia/głowy na pierwszym planie.

### UJ18-04/05 — „I Marek też nie będzie. I Kacper powiedział, że…”, urwanie i spojrzenie (okno Beaty) — 8 s (jeden klip zamiast dwóch)
- **Kadr:** plan średni zbliżony, dwójka z boku (od pasa w górę), kamera niżej niż w UJ18-02, na wysokości oczu siedzącej
  Beaty, z tej samej strony osi, ok. 30° bardziej z boku; telebim poza kadrem, w tle rzędy konsol i okna (`widok_E` po
  poprawie). Beata LEWA (siedzi, profil w prawo), Marta PRAWA (stoi, profil w lewo), obie ok. 2,5–3 m od kamery. Kamera
  statyczna. „EXACTLY TWO people, each appears ONCE, nobody close to the camera”.
- **Start:** jak koniec UJ18-03 / UJ18-02: Beata obrócona ku Marcie, Marta stoi, ręce wzdłuż ciała.
- **Sekunda po sekundzie:** 0–1,3 obie patrzą na siebie; 1,50–2,75 **Beata mówi** „I Marek też nie będzie.” szybciej,
  cieńszym głosem, wzrok na ułamek sekundy ucieka w prawo ku pustemu stanowisku i wraca; 2,75–2,87 pauza; 2,87–4,53
  „I Kacper powiedział, że…” wolniej, ciszej, ostatnie słowo zawieszone; 4,53 **urywa** — usta zostają lekko otwarte,
  oddech wstrzymany; 4,53–5,0 usta zamykają się powoli; 5,0–8,0 obie patrzą na siebie w milczeniu: Beata cichy wydech nosem
  (ok. 5,8), brwi ściągnięte; Marta nieruchoma, szczęka lekko napięta, jeden przełyk (ok. 6,5). Żadna nie kończy zdania,
  żadna nie odwraca wzroku. Marta przez cały klip usta zamknięte.
- **Okno ust:** Beata 1,50–4,53 = plik E01-S11-002 od 3,23 do 6,26 s (L1016; pauza wewnątrz 2,75–2,87). Plik dopasowania
  podaje „BEATA S11-002 1.00–1.76” dla UJ18-04 i „—” dla UJ18-05 — **zmienione** (sek. 0). Marta: usta zamknięte cały klip.
- **Dźwięk:** po urwaniu tło sali bez buczenia, prawie cisza (to jest „cisza” sceny — nie dodawać humu).
- **Koniec:** obie patrzą na siebie, usta zamknięte; Marta stoi, Beata siedzi obrócona ku niej.
- **NIGDY:** Beata nie dopowiada słowa po „że”; nikt nie płacze; Marta nie odchodzi; nikt trzeci w kadrze.

### UJ18-06 — „Dobrze. Przejmujemy ich stanowiska. Ty dajesz radę przy R-szesnaście?” (okno Marty) — 7 s
- **Kadr:** plan średni zbliżony MARTY samej (od piersi), 3/4, patrzy w LEWO (na Beatę poza kadrem z lewej); tło: rzędy
  konsol i okna, nieostre (`widok_E` po poprawie). Kamera statyczna. Bez ramienia Beaty. Referencja `MARTA_38_3_4_lewo`.
- **Start:** stoi, ręce wzdłuż ciała (poza kadrem), patrzy w lewo.
- **Sekunda po sekundzie:** 0–1,3 patrzy na Beatę, wdech; 1,50–1,96 **„Dobrze.”** z jednym małym kiwnięciem głowy; pauza
  1,96–2,24; 2,24–3,65 „Przejmujemy ich stanowiska.” równo; pauza 3,65–4,00; 4,00–5,55 „Ty dajesz radę przy R-szesnaście?”,
  brwi minimalnie w górę na „Ty”, wzrok mocno na Beacie; 5,6–7,0 czeka na odpowiedź, usta zamknięte, oddech równy.
- **Okno ust:** Marta 1,50–5,55 (E01-S11-003, mowa 4,05 s; dopasowanie: „MARTA S11-003 1.50–5.55”); pauzy w pliku 0,46–0,74
  i 2,15–2,50 s.
- **Koniec:** Marta patrzy w lewo, usta zamknięte.
- **NIGDY:** nie wskazuje ręką; nie rusza się z miejsca; nikt inny w kadrze.

### UJ18-07 — „Dawałam radę na szkoleniu trzy lata temu.” (okno Beaty) — 6 s
- **Kadr:** zbliżenie BEATY (twarz i ramiona) — bliżej niż UJ18-03 (inna wielkość planu), 3/4, patrzy w PRAWO; tło jak
  UJ18-03, bardziej rozmyte. Kamera statyczna. Referencja `BEATA_40_3_4_prawo`.
- **Sekunda po sekundzie:** 0–1,0 patrzy na Martę, brwi ściągnięte; 1,0–1,4 wahanie: wzrok na ułamek sekundy opada i wraca,
  krótki wdech; 1,50–4,13 **mówi** cicho, szczerze, wolniej na „Dawałam”, cichnie na „temu”; 4,2–6,0 patrzy na Martę,
  usta zamknięte, oddech zwalnia.
- **Okno ust:** Beata 1,50–4,13 (E01-S11-004, mowa 2,63 s; dopasowanie: „BEATA S11-004 1.50–4.13”).
- **Koniec:** Beata patrzy w prawo, usta zamknięte.
- **NIGDY:** w kadrze nie ma drugiej osoby; nie odwraca się do ekranu.

### UJ18-08 — „To dajesz radę teraz.” (okno Marty) — 5 s
- **Kadr:** zbliżenie MARTY (twarz) — bliżej niż UJ18-06, 3/4, patrzy w LEWO; tło nieostre jak UJ18-06. Kamera statyczna.
- **Sekunda po sekundzie:** 0–1,3 patrzy na Beatę, spokojnie; 1,50–2,99 **mówi** bez pytania w głosie, definitywnie, na
  „teraz” odrobina zmiękczenia wokół oczu; 3,0–3,4 patrzy dalej; 3,4–4,0 jedno małe kiwnięcie głową; 4,0–5,0 patrzy na
  Beatę, usta zamknięte.
- **Okno ust:** Marta 1,50–2,99 (E01-S11-005, mowa 1,49 s; dopasowanie: „MARTA S11-005 1.50–2.99”; „one short line, mouth
  moves only about 1.5 s”).
- **Koniec:** Marta patrzy w lewo, usta zamknięte (start ruchu w UJ18-09a).

### UJ18-09a — Marta przechodzi do stanowiska Tomka i siada (bez mowy) — 6 s — TRYB KLATEK
- **Kadr:** plan pełny z boku, z tej samej strony osi co UJ18-02, szerzej (widać od stóp do głów obie kobiety i dwa
  stanowiska); kamera STATYCZNA (zamiast „kamera śledząca” — rejestr S2-L). Beata LEWA przy swojej konsoli, stanowisko Tomka
  PRAWA połowa kadru. „EXACTLY TWO people, each appears ONCE”.
- **Metoda:** pierwsza klatka (Seedream): Marta stoi w przejściu za rzędem obok krzesła Beaty, Beata siedzi obrócona ku niej,
  krzesło Tomka odsunięte, kubek na blacie; ostatnia klatka (Seedream): Marta siedzi przy stanowisku Tomka twarzą do jego
  monitorów (tyłem-bokiem do kamery), Beata siedzi twarzą do swojego ekranu; kubek na tym samym miejscu. Obie klatki do
  akceptacji właściciela przed wideo.
- **Sekunda po sekundzie:** 0–0,5 Marta odwraca się od Beaty w prawo; 0,5–2,5 idzie spokojnie (nie biegnie) 3 kroki w prawo
  po wolnej podłodze przejścia ZA oparciami krzeseł, obok sąsiedniego pustego stanowiska (nie dotyka go); jednocześnie
  0,5–1,5 Beata obraca głowę i barki z powrotem do swojego ekranu i kładzie dłonie na klawiaturze; 2,5–3,2 Marta staje przy
  odsuniętym krześle Tomka, PRAWĄ ręką bierze oparcie i obraca krzesło siedziskiem do siebie; 3,2–4,2 siada; 4,2–5,0
  obiema rękami na krawędzi blatu przysuwa się z krzesłem do biurka; 5,0–6,0 kładzie dłonie na klawiaturze,
  wzrok na monitorze Tomka, na ułamek sekundy na kubku. Kubka nikt nie dotyka.
- **Dźwięk:** krzesło przy siadaniu i podjeżdżaniu (moment z klatek, ok. 3,5 i 4,5 s); kroków nie dodajemy.
- **Koniec:** = ostatnia klatka: Marta siedzi przy konsoli Tomka, Beata pracuje przy swojej.
- **NIGDY:** Marta nie przechodzi przez krzesło, biurko ani kanał kablowy; nie siada bez obrócenia krzesła; kubek nie
  znika i nie zmienia miejsca; kamera się nie rusza; nikt trzeci w kadrze.
- **Kontrola:** cały klip co 0,25 s w pełnej rozdzielczości + wycinek na stopy Marty i krzesło (rejestr S2-L v2).

### UJ18-09b — Agnieszka i Ela wchodzą przez szklane drzwi (bez mowy) — 6 s
- **Kadr:** plan pełny na drzwi od środka sali (`M02_PSE_SALA_PL_widok_S` po poprawie mapy i światła): drzwi w prawej
  połowie kadru, przed nimi wolna podłoga z płytek; kamera STATYCZNA, ok. 4–5 m od drzwi. Marty i Beaty NIE ma w kadrze.
  „EXACTLY TWO people, each appears ONCE, nobody close to the camera”.
- **Start:** drzwi ZAMKNIĘTE; za szybą, w korytarzu, dwie kobiety podchodzą do drzwi (Agnieszka pierwsza, Ela za nią),
  każda z zamkniętym laptopem pod LEWĄ pachą.
- **Sekunda po sekundzie:** 0–1,0 drzwi zamknięte, kobiety za szybą dochodzą; 1,0–1,2 Agnieszka PRAWĄ ręką naciska klamkę
  od strony korytarza; 1,2–2,2 pcha drzwi — skrzydło otwiera się DO ŚRODKA sali, obracając się na zawiasach po prawej
  (w stronę prawej krawędzi kadru); 2,0–3,0 Agnieszka wchodzi jednym-dwoma krokami, przytrzymuje skrzydło prawą ręką i robi
  krok w lewo, zwalniając przejście; 2,6–3,6 Ela wchodzi za nią; 3,6–4,6 Ela PRAWĄ ręką dopycha skrzydło do zamknięcia —
  drzwi całkowicie zamknięte w 4,6 s i zamknięte do końca; 4,6–6,0 obie skręcają w lewo, w głąb sali, i robią 1–2 spokojne
  kroki po wolnej podłodze; pozostają w kadrze, twarze skupione, wzrok przed siebie (na wolne stanowiska poza kadrem).
- **Dźwięk:** klamka (ok. 1,1 s), otwieranie (1,2–2,2 s), zatrzask zamknięcia (ok. 4,6 s) — nakładane na zmierzone klatki,
  efekty z filtrem 120 Hz; kroków nie dodajemy.
- **Koniec:** drzwi zamknięte; Agnieszka i Ela stoją/idą po wolnej podłodze przed drzwiami, laptopy pod lewą pachą.
- **NIGDY:** drzwi nie otwierają się na korytarz; drzwi nie zostają otwarte; nikt nie przechodzi przez szybę; laptopy nie
  znikają ani nie zmieniają ręki; kobiety nie biegną; brak napisów na drzwiach i czytniku.

### UJ18-10 — kiwnięcie i „Agnieszka — bierz R-dziewiętnaście…” (okno Marty) — 10 s
- **Kadr:** plan średni zbliżony (od pasa, widać klawiaturę i krawędź monitora) MARTY samej, siedzi przy konsoli Tomka,
  PROFIL w LEWO (twarz ku monitorom); tło: rzędy konsol w głębi, nieostre, puste. Kamera statyczna. Referencja
  `MARTA_38_profil_lewo`. Agnieszki i Eli NIE ma w kadrze (są za nią, poza prawą krawędzią).
- **Start:** jak koniec UJ18-09a: siedzi, dłonie na klawiaturze, wzrok na ekranie; kubek przy lewej krawędzi kadru.
- **Sekunda po sekundzie:** 0–0,3 patrzy w ekran; 0,3–1,1 krótko kiwa głową w PRAWO, w stronę wolnych stanowisk (sam ruch
  głowy, oczy wracają od razu, tułów się nie obraca — „nie odwracając się”); 1,1–1,5 twarz znów ku ekranowi; 1,50–7,93
  **mówi** jak listę poleceń, nieco głośniej (mówi ponad salą), NIE odwraca głowy; pauzy 2,12–2,28 („Agnieszka — | bierz”),
  3,71–4,04, 4,42–4,64 („Ela — | R-dwadzieścia dwa”), 5,57–5,84; ostatnie zdanie ciszej i równiej; 8,0–10,0 cichy wydech,
  palce zaczynają pisać, usta zamknięte.
- **Okno ust:** Marta 1,50–7,93 (E01-S11-006, mowa 6,43 s; dopasowanie: „MARTA S11-006 1.50–7.93”, ujęcie 7 → 8,4 s); pauzy
  w pliku 0,62–0,78, 2,21–2,53, 2,92–3,14, 4,07–4,34 s.
- **Dźwięk:** klawiatura od ok. 8,0 s (z klatek).
- **Koniec:** Marta pisze, wzrok na ekranie.
- **NIGDY:** nie wskazuje ręką; nie odwraca tułowia; w kadrze nikt inny (ani kobiety w tle); kubek nie znika.

### UJ18-11 — Agnieszka i Ela siadają bez słowa (bez mowy) — 6 s — TRYB KLATEK
- **Kadr:** plan średni z boku-z tyłu, kamera statyczna: dwie sąsiednie wolne konsole drugiego rzędu (`widok_E` po poprawie);
  Agnieszka LEWA, Ela PRAWA; obie ok. 3 m od kamery. Marty NIE ma w kadrze (zmiana względem planu, sek. 0). „EXACTLY TWO
  people, each appears ONCE”.
- **Metoda:** pierwsza klatka (Seedream): obie stoją za wsuniętymi krzesłami swoich konsol, laptopy pod lewą pachą; ostatnia
  klatka (Seedream): obie siedzą, otwarte laptopy na blatach obok monitorów. Do akceptacji.
- **Sekunda po sekundzie:** 0,3–1,0 Agnieszka PRAWĄ ręką kładzie laptop na blacie (z lewej od monitorów); 0,6–1,3 Ela to samo
  przy swojej konsoli; 1,0–2,0 Agnieszka PRAWĄ ręką odsuwa krzesło od biurka; 1,4–2,4 Ela odsuwa swoje; 2,0–3,0 Agnieszka siada;
  2,4–3,4 Ela siada; 3,0–4,0 Agnieszka obiema rękami otwiera laptop; 3,5–4,5 Ela otwiera swój; 4,5–6,0 obie patrzą w ekrany,
  pierwsze klawisze; żadna nie patrzy na drugą, usta zamknięte, barki lekko napięte.
- **Dźwięk:** laptopy o blat (ok. 0,7 i 1,0 s), krzesła (ok. 1,5 / 1,9 i przy siadaniu), klapy laptopów, pierwsze klawisze —
  wszystko z klatek.
- **Koniec:** = ostatnia klatka: obie siedzą przy otwartych laptopach.
- **NIGDY:** żadna nie siada bez odsunięcia krzesła; krzesło nie przenika przez biurko; laptop nie pojawia się otwarty od razu;
  nikt nie mówi; nikt trzeci w kadrze.

### UJ18-12 — Marta przy konsoli, za nią w głębi telebim (bez mowy) — 4 s
- **Kadr:** plan ogólny z tyłu-z boku (`M02_PSE_SALA_PL_mapa_pomaranczowa` / `glowny` po poprawie): Marta siedzi przy
  konsoli Tomka w LEWEJ części kadru, w średniej odległości (ok. 4 m), 3/4 od tyłu, twarz lekko w lewo ku monitorom; w głębi
  telebim z mapą Polski i pomarańczowymi punktami; w drugim rzędzie z prawej, małe i nieostre, Agnieszka i Ela tyłem przy
  laptopach. Beata poza lewą krawędzią kadru. Kamera statyczna. „EXACTLY THREE people (Marta, two women far right), each
  appears ONCE, nobody close to the camera”.
- **Sekunda po sekundzie:** 0–4,0 Marta pisze, jedno mrugnięcie (niewidoczne z tyłu — ruch głowy minimalny); nie odwraca się
  ku mapie; kobiety w głębi piszą; mapa NIERUCHOMA (punkty się nie mnożą w klipie).
- **Dźwięk:** tło sali bez buczenia, klawisze; ewentualnie bardzo odległe niezrozumiałe komunikaty radiowe (plan 3B) — decyzja
  przy miksie.
- **Koniec:** bez zmian.
- **NIGDY:** nikt nie wstaje; mapa nie zmienia koloru; brak tekstu na telebimie.

### UJ18-13 — telebim: pomarańczowe punkty (bez postaci) — 4 s
- **Kadr:** zbliżenie telebimu (mapa Polski z pomarańczowymi punktami, jak wycinek `mapa_pomaranczowa`), kamera statyczna
  (dopuszczalny minimalny najazd, bez zmiany planu). Zero osób.
- **Sekunda po sekundzie:** 0–4,0 mapa nieruchoma; punkty i linie w tych samych miejscach co za Martą w UJ18-12; lekkie
  świecenie ekranów.
- **Wariant tańszy (decyzja właściciela):** zamiast wideo — wycinek referencji `mapa_pomaranczowa` (2560×1440, sama mapa) jako
  stopklatka z powolnym najazdem w montażu: 0 USD.
- **NIGDY:** brak napisów, nazw miast, legendy; mapa nie zmienia koloru na czerwony (RZ-06).

### UJ18-14 — telefon „przez sekundę” (bez mowy) — 5 s (zamiast 4)
- **Kadr:** zbliżenie MARTY (od piersi, widać dłonie), PROFIL w LEWO, ta sama strona co UJ18-10, bliżej; tło nieostre. Kamera
  statyczna. EXACTLY ONE person.
- **Start:** pisze, dłonie na klawiaturze (dolna krawędź kadru), wzrok na ekranie.
- **Sekunda po sekundzie:** 0–0,3 pisze; 0,3–1,0 PRAWĄ ręką wyjmuje telefon z prawej kieszeni kurtki i unosi go na wysokość
  piersi; 1,0–2,2 patrzy na telefon ok. sekundę (ekran niewidoczny, odwrócony od kamery), brwi ledwie w górę, oddech
  wstrzymany; 2,2–3,0 chowa telefon do tej samej kieszeni, szczęka się napina, krótki wydech nosem; 3,0–3,6 prawa dłoń wraca
  na klawiaturę; 3,6–5,0 wzrok na ekranie, twarz znów zawodowa, pisze.
- **Dźwięk:** ledwie słyszalny szelest kieszeni (ok. 0,5 i 2,6 s, z klatek); w ostatniej sekundzie ewentualny most dźwiękowy
  EKG (PT18-E/F — decyzja właściciela Q-03).
- **Koniec (ostatnia klatka sceny):** Marta przy konsoli, ręce na klawiaturze, telefon schowany.
- **NIGDY:** ekran telefonu nie jest widoczny; brak tekstu; telefon nie zostaje w dłoni ani na blacie; nikt inny w kadrze.

## 5. Przygotowanie przed generowaniem (tanie kroki, do zgody właściciela)

1. **Widoki sali z mapą pomarańczową i chłodnym porannym światłem** (Seedream na bazie `M02_PSE_SALA_PL_widok_N`, `_E`, `_S`,
   `_W`: mapa jak w `M02_PSE_SALA_PL_mapa_pomaranczowa`, bez plam słońca, reszta bez zmian) — 4 obrazy × ok. 0,04 = ok. 0,16 USD.
   Sprawdzić: brak tekstu, mapa Polski (nie Japonii), drzwi i klamka jak w sek. 1.
2. **`mapa_pomaranczowa` w chłodnym świetle + stanowisko Tomka**: krzesło przy biurku z kubkiem odsunięte i lekko obrócone,
   sąsiednie stanowisko z ciemnym monitorem i wsuniętym krzesłem; otwarte kanały kablowe w podłodze przykryte płaskimi kratkami
   (żeby nikt „nie wpadał”) — 1 obraz, ok. 0,04 USD.
3. **Klatki do trybu klatek:** UJ18-09a (2 obrazy), UJ18-11 (2 obrazy) — ok. 0,04 USD każdy (0,16 USD), każdy do akceptacji.
4. **Kąt UJ18-02 / -09a (z tyłu rzędu, z boku):** sprawdzić, czy któryś poprawiony widok pokazuje rząd od tyłu z przejściem; jeśli
   nie — pierwsza klatka UJ18-09a posłuży też jako referencja miejsca dla UJ18-02 i -04/05 (bez dodatkowego kosztu).
5. **Odsłuch E01-S11-002** (6,26 s mowy, 6,69 s pliku): potwierdzić, że pauza 2,99–3,23 s leży między „…od przedwczoraj.”
   a „I Marek…” (pauza zmierzona ffmpeg `silencedetect`; potwierdzić odsłuchem) — od tego zależy cięcie UJ18-03 / UJ18-04/05.
6. **Decyzja:** zgoda na zmianę okien S11-002 względem pliku dopasowania (1,50–4,49 i 1,50–4,53 zamiast 1.50–7.00 i 1.00–1.76).
7. **Agnieszka:** referencja `glowny` (włosy rozpuszczone) vs `_tyl` (kucyk) — przyjmuję niski kucyk; ewentualna poprawa
   `glowny` ok. 0,04 USD.
8. Żadne nagranie sceny nie jest podejrzanie długie względem liczby słów (S11-006: 6,43 s na 11 wyrazów z długimi „R-…”,
   4 naturalne pauzy; S11-002 krótsze od celu o 1,24 s) — odsłuch S11-006 tylko kontrolnie.

Brakujące referencje: postacie i sala są kompletne; brak tylko rekwizytów (telefon Marty, laptopy Agnieszki i Eli) — opisywane
w każdym prompcie; brak widoków sali z mapą pomarańczową (pkt 1).

## 6. Długości i koszt (Seedance 2.5 Flash 480p, ok. 0,0675 USD/s)

| Ujęcie | Generować (s) | Koszt (USD) | Plik dopasowania (s) |
|---|---|---|---|
| UJ18-01 | 4 | 0,27 | 4 |
| UJ18-02 | 5 | 0,34 | 5 |
| UJ18-03 | 6 | 0,41 | 7 |
| UJ18-04/05 | 8 | 0,54 | 6 + 4 |
| UJ18-06 | 7 | 0,47 | 7 |
| UJ18-07 | 6 | 0,41 | 6 |
| UJ18-08 | 5 | 0,34 | 5 |
| UJ18-09a | 6 | 0,41 | 5 (całe UJ18-09) |
| UJ18-09b | 6 | 0,41 | — |
| UJ18-10 | 10 | 0,68 | 10 |
| UJ18-11 | 6 | 0,41 | 4 |
| UJ18-12 | 4 | 0,27 | 4 |
| UJ18-13 | 4 (albo 0 — stopklatka) | 0,27 (albo 0) | 4 |
| UJ18-14 | 5 | 0,34 | 4 |
| **Razem wideo** | **82 s** (14 klipów) | **ok. 5,54 USD** (82 × 0,0675 = 5,535; suma zaokrągleń z tabeli 5,57) | 75 s |
| Obrazy przygotowawcze (sek. 5) | 9 obrazów (+1 opcjonalny) | ok. 0,36 USD (0,40 z pkt 7) | |

Wariant ze stopklatką UJ18-13: 78 s, ok. 5,27 USD. Czas sceny po montażu (zapasy wycięte) ok. 68–70 s wobec 62,5 s w pliku
dopasowania (+ rozdzielenie UJ18-09, dłuższe UJ18-11 i -14) — do ustalenia w montażu.

Generowanie: po jednym ujęciu, każde pokazane osobno (§11), tylko na wyraźne polecenie z kwotą.

## 7. Kontrola każdego wygenerowanego ujęcia (zanim pokażę właścicielowi)

1. Cały klip od 0 s w pełnej rozdzielczości, co 0,25 s; przy chodzeniu i siadaniu (09a, 09b, 11) dodatkowo 10 kl./s na wycinku
   stóp i krzeseł.
2. Stopy zawsze na płaskiej podłodze (nie w kanale kablowym); sylwetka nie nachodzi na konsolę, krzesło, drzwi, szybę.
3. Liczba osób = tyle, ile w karcie; nikt nie jest zdublowany; strony kadru zgodne z osią (Beata z lewej, Marta z prawej,
   Agnieszka i Ela z prawej); statyści niepodobni do bohaterek.
4. Drzwi: zamknięte wszędzie poza 09b; w 09b otwarcie do środka i zamknięcie widoczne tam, gdzie w karcie; dźwięki klamki
   i zatrzasku nałożone na zmierzone klatki.
5. Usta: pomiar na wycinku ust co 0,1 s; plik audio przesuwany do ruchu ust (bez ponownego generowania); w 04/05 usta Beaty
   zamknięte po urwaniu, usta Marty zamknięte cały klip.
6. Rekwizyty zgodne z tabelą w sek. 3 na początku i na końcu klipu (kubek Tomka, krzesło Tomka, telefon, laptopy); mapa
   pomarańczowa, bez tekstu.
7. Po miksie: strumień audio i poziom > -60 dB; tło bez buczenia (pasmo < 200 Hz co najmniej 15 dB ciszej), przerwy ciszy.
