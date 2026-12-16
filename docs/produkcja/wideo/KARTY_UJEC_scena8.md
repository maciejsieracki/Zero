# E01 — Scena 8 (Oslo, mieszkanie Very, T−8): karty ujęć z rozpisaniem sekunda po sekundzie

> **ZERO-DOC-12/R1** · S09. Usuń przekładanie dokumentów, wydłuż czytanie o 36 klatek. Spokojny wydech. W razie rozbieżności pierwszeństwo mają [decyzje montażowe](../../../docs/produkcja/ODCINKI_01_02_MONTAZ.md) i [testy Q01–Q15](../../../docs/produkcja/QA_ODCINKI_01_02.md). Starsze zatwierdzenia dotyczą ówczesnych wersji.


Polecenie właściciela (2026-12-06): „tak dokładnie musisz opisywać wszystkie sceny na podstawie obecnych błędów […] sekundę po
sekundzie, co się ma dziać, co ktoś ma robić, jak ma otwierać, jak ma przechodzić, skąd ma wchodzić”.

Podstawa: plan `docs/produkcja/ujecia/UJ13_scena8.md` (sek. 2, 3A–3G, 4, 5, 6, 7 — kolejność, akcje, czasy), rejestr błędów
`INSTRUKCJA_unikanie_bledow_generowania_wideo.md` (§0, §3, §9, §11, §12, §14 i dodatki ECHO-103 do S2-L v3), wzór
`KARTY_UJEC_P1.md`. Referencje obejrzane (zestawione na roboczych planszach poza repo):
`media/referencje/miejsca/M17_OSLO_MIESZKANIE_VERY_{glowny,widok_N,widok_E,widok_S,widok_W}.jpg`,
`media/referencje/postacie/VERA_dzis64_*.jpg`, `AGA_dzis34_glowny.jpg`.
**Audio:** sekwencja nie ma żadnej kwestii (plan sek. 2.3). W `docs/produkcja/audio/E01_czasy_realne.json` nie ma ani jednej
pozycji „SCENA 8”, a w `E01_ujecia_dopasowane_do_audio.md` nie ma sekcji „## UJ13_scena8” — zgodnie z planem. W żadnym ujęciu
nie ma okna ust: usta Very zamknięte przez cały czas (wyjątek tylko przy wyborze opcjonalnej KP1, Q-02 — sek. 4, UJ13-12).
**Przyjęte audio sceny (KARTY-sc9-sc10-SYNC-01, 2026-12-10):** `media/audio_scen/E01/E01_SCENA09_dialog_v1.flac`, sha256 `5f29bf7ff9ead0df4ae34dfbc48bb2f5be9d5f8181c26c22eb0570fb7478ff9f` (kopia `E01_SCENA09_dialog_v1.mp3`, sha256 `4d57cfd40d201ad7664c6591148a840e3df1a0ae5f981debde1275a9447dcec4`); ffprobe 57,000 s = długość montażu (sek. 6); cyfrowa cisza, 0 kwestii (KP1 tylko przy Q-02 B/C); oś: klucz `sc9` w `media/audio_scen/E01/E01_SCENA10_dialog_os_v4.json`; przyjęcie: `docs/produkcja/audio/FC_AUDIO_sc9_T7_sc10.md` (runda 3 PASS) [było — karta nie podawała nazwy ani sha256 pliku audio].
Ten plik niczego nie generuje i nic nie kosztuje.

## A0. Przegląd po produkcji scen 0–6 i wstawki T−10 (ZERO-E01-UJECIA-014, 2026-12-07)

**Sekwencja w filmie:** **scena 9** (dawna scena 8, UJ13, Vera w Oslo, T−8) (`docs/produkcja/NUMERACJA_SCEN_E01.md`).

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
- **Napis czasu:** jeśli scena ma napis, to w formacie „T−8” (litera T, znak minus U+2212, liczba; bez „dni”, bez „minus”), na początku sceny, w montażu [decyzja właściciela 2026-12-06 w `DECYZJE_karty_ujec.md`; scenariusz E01 L89–90; B-151]. Scenariusz ma ten nagłówek na początku sceny, więc napis jest częścią kanonu (nota produkcyjna scenariusza, ECHO-107).

### A0.2 Zmiany i ryzyka właściwe tej karcie

- **Wydruki na biurku:** liczba kartek/plików ustalona na klatce startowej i stała w każdym ujęciu (np. „exactly three printouts”) [ECHO-182].
- **Zdjęcie profilowe Agi z dwiema dziewczynkami** — rozstrzygnięte ECHO-230 (Q45 B): generujemy według karty, wygląd do akceptacji właściciela przed wideo; wieku dziewczynek nie podajemy liczbą (jak ECHO-223); D-S9-1 rozstrzygnięte [KARTY-sc9-sc10-SYNC-01: było „wymaga decyzji o wizerunku dzieci (otwarte) [`ZBIORCZE_decyzje_kart_ujec_E01.md` sek. 2 pkt 1]”].
- **Odbicie w szybie okna** = ryzyko drugiej postaci — w kontroli klatek liczyć osoby łącznie z odbiciem [B-012].
- **Wygląd Very** jak w zaakceptowanej scenie 1 (Oslo BSL-4, ta sama epoka) — Evaluator porównuje z klatkami sceny 1 [`INSTRUKCJA_generowania_i_weryfikacji_klatek.md`, ECHO-155].
- **Muzyka:** TAK — Q18 B wprost zastępuje dawne „NIE — brak muzyki ma być najgłośniejszą rzeczą” dla sceny 9; scena bez dialogu → 50 % przez całą scenę; w bibliotece nie ma pliku dla tej sceny — generowanie dopiero przy produkcji [ECHO-171 Q18 B, ECHO-173, ECHO-169].
- Brak kwestii mówionych — sekcje czasów mowy nie dotyczą.

### A0.3 Aktualizacja przed klatkami (PRZYGOTOWANIE-sc9-T7, 2026-12-09)

Nadrzędna wobec A0.1–A0.2 i sek. 0–7 tam, gdzie się różni. Fabuła i kolejność akcji bez zmian. Analiza:
`docs/produkcja/wideo/ANALIZA_gotowosci_scena9_Oslo_i_T7.md`; brief klatek: `docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc9_T7.md`.
Kopia karty sprzed zmian: `docs/produkcja/wideo/_kopie_przed_PRZYGOTOWANIE-sc9-T7/KARTY_UJEC_scena8.md`.

**1. Zgodność ze scenariuszem (L1414–L1443, po ECHO-209/210).** Scena nie ma kwestii mówionych ani „Wiem.” — bez zmian.
Teksty ekranowe TE01–TE04 identyczne ze scenariuszem, wszystkie w montażu [K-35, B-060]. Audio: pliki `E01-S09-…` i wpisy
„SCENA 9” w `E01_czasy_realne.json` to DAWNA scena 9 (nowa 12) — nie należą do tej sceny [B-160].

**2. Geografia — poprawka do sek. 1 [B-055, B-056, B-105; G-08, G-14].** `widok_S` NIE jest spójny z `glowny`/`widok_W`: ma na
pierwszym planie ramę okna z klamką, szybę i parapet (kamera „za szybą”), a regał stoi za tą szybą po prawej. Nie podajemy go
generatorowi jako tła. Kolejność obrazów bazowych:
- **B1 (widok od drzwi)** = `widok_W` poprawiony wg sek. 5 pkt 1 (drzwi zamknięte, stolik z roślinką i lampa stojąca ok. 1 m w
  prawo do narożnika, wolna podłoga ok. 0,8 m na prawo od końca biurka, przed prawą kwaterą okna i dolnym brzegiem zasłony (zasłona może lekko zasłaniać Verę), rekwizyty na biurku wg pkt 4). Tło UJ13-10.
- **B2 (widok z narożnika przy regale)** = nowy widok zrobiony z B1 jako mastera; kąt jak opisany w sek. 1 dla `widok_S`
  (okno po LEWEJ biegnie w głąb, biurko pod nim, krzesło, zamknięte drzwi w tle po PRAWEJ), BEZ ramy okna, szyby i parapetu
  na pierwszym planie. Tło UJ13-01, -03, -06, -08 (zastępuje sek. 5 pkt 2).
- Strony w układzie kadru w widoku B2: Vera siedzi przodem do okna, czyli twarzą w LEWO kadru; jej PRAWA dłoń jest dalej od
  kamery; „na prawo od laptopa” z punktu widzenia Very = dalej od kamery [K-27; DECYZJE_ORKIESTRATORA_klatki_S6_runda1 pkt 3].

**3. Liczba osób [B-012, B-006; K-03; ocena briefu sc. 7–8 r1 U3].** W poleceniach „EXACTLY ONE person in the whole frame”
(UJ13-01, -03, -06, -08, -10, -12; łącznie z odbiciem w szybie i w ekranie laptopa — zero odbić postaci). UJ13-05, -07, -09:
tylko PRAWA dłoń Very, jedna dłoń, bez drugiej. UJ13-02, -04, -11: zero osób. UJ13-07/-09: na zdjęciu w telefonie dokładnie
trzy postacie (Aga i dwie małe dziewczynki) — to obraz na ekranie, nie osoby w pokoju.

**4. Rekwizyty — liczby stałe [ECHO-182; B-183, B-030; K-25] (DO DECYZJI D-S9-3, wariant domyślny z `widok_W`).** Na biurku
dokładnie: 1 czarny laptop (ekran włączony, treść nieczytelna), 1 czarna lampka na wysięgniku (włączona), **3 stosy wydruków A4**
(jeden z lewej laptopa; **stos A** tuż z prawej laptopa; jeden z prawej lampki), **1 zszyty wydruk** ze stroną tytułową na
wierzchu stosu A, **1 płaski plik luźnych kartek B** (kilkanaście kartek) między stosem A a podstawą lampki, **1 czarny
smartfon** bez logo przed stosem A przy przedniej krawędzi; innych luźnych kartek, kubków i przedmiotów brak. Po UJ13-05: wydruk
zsunięty przed dawne miejsce pliku B i przykryty plikiem B (stos A bez wydruku; miejsce między stosem A a lampką puste). Od
UJ13-09: telefon ekranem w dół [B-184; K-26]. Od UJ13-10: krzesło odsunięte ok. 30 cm.

**5. Stan ust i twarzy w klatkach startowych [B-113; K-17].** Usta zamknięte w każdej klatce (UJ13-01, -03, -06, -08, -10, -12),
bez łez [B-074]. Wyraz: UJ13-01/-03 skupienie; UJ13-06 wzrok na laptopie (start, przed spojrzeniem na telefon); UJ13-08 wzrok w
dół na telefon; UJ13-12 kamienna twarz, oczy otwarte.

**6. Wygląd Very — poprawka do A0.2 [B-004; K-01].** W scenie 1 Vera jest w kombinezonie BSL-4; twarz widać tylko w kapturze
(ok. 32 s pliku `media/E01_ADAM_sceny_finalne/E01_SCENA01_ADAM_Oslo_BSL4_v2.mp4`). Evaluator porównuje TWARZ z `VERA_dzis64_*`
i tym momentem; strój wyłącznie z `VERA_dzis64_*`. Nie używać referencji Very w innym wieku (`VERA_P1_24`, `VERA_P2_35`,
`VERA_P3_49`, `VERA_P4_52`) ani klatek STYL jako wzoru twarzy [ocena briefu sc. 7–8 r2 N1–N2].

**7. Zakazy w każdym poleceniu.** Bez tekstu i liter (ekran laptopa, wydruk, telefon) [K-13, K-29]; drzwi zamknięte [G-05]; bez
odbicia postaci w szybie i w ekranie [B-012]; bez ukłonu (ogólnie, scena nie ma powitań) [ECHO-190]; 16:9 bez pasów [B-103,
K-14]; strony w układzie kadru [K-27]; kamera statyczna (karty sek. 4).

**8. Decyzje otwarte i zależne ujęcia** (ta sama lista w nagłówkach bloków briefu, w briefie sek. 6 i w analizie sek. 6):
- D-S9-1 — wizerunek dwóch dziewczynek: **rozstrzygnięte ECHO-230 (Q45 B)** — zdjęcie w telefonie generujemy według karty;
  UJ13-07, UJ13-09 nie są już wstrzymane z powodu D-S9-1; jedyny warunek z tego tytułu: **wygląd zdjęcia w telefonie (FA)
  zaakceptowany przez właściciela przed wideo UJ13-07 i UJ13-09** (wieku dziewczynek nie podajemy liczbą, jak ECHO-223)
  [KARTY-sc9-A03: było „D-S9-1 — wizerunek dwóch dziewczynek: **UJ13-07, UJ13-09 WSTRZYMANE** (brak referencji, LK-05;
  `ZBIORCZE_decyzje_kart_ujec_E01.md` sek. 2 pkt 1).”].
- D-S9-2 — wieża za oknem, domyślnie zostaje (sek. 5 pkt 3; bez „no recognisable landmarks”): B1, B2, UJ13-01, -06, -10, -11.
- D-S9-3 — liczby rekwizytów (pkt 4): B1, B2, UJ13-01, -04, -05, -06, -10.
- Nie zmieniają klatki: D-S9-4 (język nakładek) — UJ13-02, -04, -07; D-S9-5 (KP1) — UJ13-12; D-S9-6 (wideo czy stopklatka) —
  UJ13-02, -07.

**9. Klatki do zrobienia.** 12 ujęć = 12 klatek startowych (UJ13-01…12) + klatka końcowa UJ13-10 (tryb klatek) + bazowe B1, B2.

## 0. Co zmieniam względem planu UJ13 (i dlaczego — z rejestru błędów)

| Plan UJ13 | Zmiana | Błąd z rejestru, który to wymusza |
|---|---|---|
| Sek. 4.5: klipy A–D łączą po 2–4 ujęcia (np. C = telefon w dłoni, ekran, twarz, kciuk) | każde ujęcie = osobny klip, jedna przestrzeń, jeden plan; ujęcia 3 s (UJ13-06, UJ13-11) generowane jako 4 s i przycinane w montażu | S2-H: zmiana planu w jednym klipie = przenikanie / skok; §11: każde ujęcie generujemy i pokazujemy osobno |
| UJ13-09 „bardzo bliskie zbliżenie kciuka i telefonu, potem dłoni na biurku” (dwa kadry w jednym klipie) | jeden kadr: zbliżenie dłoni nad blatem; telefon trzymany nisko (ok. 15 cm nad blatem), więc odłożenie dzieje się w tym samym kadrze | S2-H |
| UJ13-06 telefon „na wysokość wzroku”, a UJ13-08 „telefon poza kadrem u dołu” (sprzeczne) | telefon w PRAWEJ dłoni nisko nad blatem, łokieć oparty o biurko; Vera patrzy w dół | ciągłość rekwizytu (ECHO-103) |
| UJ13-05 „wsuwa gorną kartkę pod inne papiery” | prawa ręka zsuwa wydruk ze stosu A na blat, potem kładzie NA nim luźny plik kartek B (wydruk znika pod innymi papierami) — bez wsuwania papieru pod papier | S2-L (przenikanie przedmiotów); kanon „Chowa pod innymi papierami” (SCEN L821) zachowany |
| UJ13-10 „Vera wstaje, idzie ku L do okna w głębi” (układ roboczy z sek. 3.1, bez referencji) | układ z referencji M17: biurko stoi przodem do okna; Vera wstaje, odsuwa krzesło, 2 kroki w PRAWO wzdłuż biurka do wolnego pasa przy prawej kwaterze okna; kamera STATYCZNA (`widok_W`); TRYB KLATEK; 5 s zamiast 4 | S2-L v1/v2: chodzenie między meblami; S2-C: dużo akcji w krótkim czasie |
| Plan 3.1: Vera „po P kadru, 3/4 ku L, okno w głębi po L” — ZAŁOŻENIE bez obrazu | potwierdzone kadrem `widok_S` (kamera z narożnika przy regale): Vera po prawej, twarzą w lewo ku oknu i laptopowi | §12 pkt 3: referencja = widok z właściwej strony |
| Teksty TE01–TE04 (nagłówek, nazwisko, przypis, „Aga”) czytelne w obrazie | w obrazie ZERO tekstu: puste/nieczytelne linie w miejscu tekstu; teksty nakładane w montażu (język: Q-04) | AN3 R-45, KARTY P1: generator psuje napisy |
| UJ13-04 „ostrość przechodzi z nazwiska na przypis” | kamera i ostrość stałe (cała strona ostra); ewentualne przejście ostrości robione w montażu razem z napisami | nakładka tekstu na ruchomą ostrość nie trafi w klatki |
| Wygląd Very: „krótkie siwe włosy”, reszta czeka na Q-06 | strój i włosy przepisane z `VERA_dzis64_*` (sek. 2) | ECHO-103: opis stroju z obrazu referencyjnego, nie ze scenariusza |
| Dźwięki: „ciche kroki”, „odległy szum miasta” | kroków NIE dodajemy (spokojny chód po wykładzinie); tło miasta bez buczenia, z przerwami ciszy | decyzja z sc. 2 (kroki); dodatek „buczenie w niskim paśmie” |
| Drzwi pokoju: plan ich nie wymienia; na WSZYSTKICH referencjach M17 drzwi są uchylone, ze światłem z korytarza | drzwi ZAMKNIĘTE przez całą sekwencję; najpierw poprawiona referencja (sek. 5) | S2-A (drzwi bez jawnego stanu); §10: niechciany element z referencji wraca w wideo |
| UJ13-11 / UJ13-12: szyba okna | zakaz odbicia postaci w szybie (tylko słabe odblaski lampki) | S2-I: druga, zdublowana postać |

## 1. Geografia miejsca (stała dla wszystkich ujęć)

**Pokój do pracy w mieszkaniu Very (M17), noc.** Z obrazów `glowny`, `widok_W`, `widok_S` (spójne ze sobą):
- **Ściana z oknem (północ):** duże okno na trzy kwatery na prawie całą ścianę; za nim nocne miasto nad wodą, wzgórza,
  światła; po prawej stronie okna ciemnoszara zasłona. Na wszystkich widokach przez okno widać **białą, podświetloną wieżę**
  (do decyzji, sek. 5 pkt 3).
- **Biurko:** drewniane, stoi dłuższym bokiem tuż pod oknem (prawie na całą szerokość okna). Na blacie: czarny laptop
  pośrodku-lewo, ekran zwrócony do krzesła; czarna lampka na wysięgniku za laptopem przy szybie (jedyne ciepłe światło);
  stosy wydruków: jeden z lewej laptopa, dwa z prawej. **Krzesło:** ciemne drewniane, z oparciem, przed biurkiem od strony
  pokoju — kto siedzi, siedzi przodem do okna.
- **Lewa ściana (zachód), narożnik przy oknie:** regał z książkami, przy nim na podłodze stos książek.
- **Prawa strona okna (wschód):** zasłona, stolik z roślinką w doniczce, lampa stojąca z białym abażurem; dalej przy prawej
  ścianie skrzynia i fotel. Wolny pas podłogi między prawym końcem biurka a stolikiem jest na referencji wąski (ok. pół
  kroku) — **do poszerzenia** (sek. 5 pkt 1).
- **Drzwi (ściana południowa, naprzeciw okna, bliżej lewego narożnika):** drewniane, ciemne, klamka czarna; skrzydło
  otwiera się DO ŚRODKA pokoju. Na referencjach uchylone — w tej sekwencji ZAMKNIĘTE cały czas, nikt ich nie dotyka.
- **Podłoga:** ciemnoniebieska wykładzina; wolna od drzwi do biurka.
- **Widoki nieużywane:** `widok_N` to lustrzane odbicie `glowny` (drzwi po prawej), `widok_E` pokazuje biurko na środku pokoju
  bez okna — oba sprzeczne z resztą; nie podawać ich generatorowi.

**Widoki do ujęć:** `widok_S` = kamera w narożniku przy regale/oknie, patrzy w głąb pokoju na ukos (okno po LEWEJ, Vera przy
biurku po PRAWEJ, twarzą w lewo) — UJ13-01, -03, -06, -08. `widok_W` = kamera od strony drzwi, za plecami siedzącej Very
(biurko, krzesło, okno i wolny pas przy prawej kwaterze okna w jednym kadrze) — UJ13-10. `glowny` — tło dla UJ13-11 (widok
przez okno).

**Oś akcji sceny 8:** Vera jest jedyną postacią. We wszystkich ujęciach z jej twarzą (UJ13-01, -03, -06, -08, -12) okno i
źródła światła (laptop, lampka, miasto) są po LEWEJ stronie kadru, a Vera patrzy w LEWO. Jedyny wyjątek: UJ13-10, plan pełny od
strony drzwi — Vera tyłem, idzie w prawo kadru do prawej kwatery okna (geografia czytelna w planie pełnym). Wszystkie
czynności dłoni wykonuje PRAWA ręka; lewa leży na blacie przy laptopie.

**Barwa:** noc; pokój w chłodnych, przygaszonych granatowo-szarych tonach; jedna ciepła plama światła lampki na blacie;
chłodna poświata ekranu laptopa na twarzy; za oknem drobne ciepłe światła miasta. Paleta „Oslo — zimna” (NOTA L26 / BEAT L14)
— każdy prompt.

## 2. Postacie (opis stroju z obrazów referencyjnych, nie ze scenariusza)

| Postać | Referencje | Wygląd do promptu |
|---|---|---|
| Vera (64) | `VERA_dzis64_glowny`, `_3_4_lewo` (patrzy w lewo — UJ13-01, -03, -06, -08), `_profil_lewo` (UJ13-12), `_tyl` (UJ13-10) | krótkie, potargane włosy siwe z jasnoblond pasmami; jasnoszaroniebieskie oczy; szczupła twarz ze zmarszczkami; ciemnografitowa luźna koszulka z dzianiny z krótkim rękawem założona na czarną bluzkę z długim rękawem; ciemne proste spodnie; płaskie czarne buty. Bez biżuterii, bez okularów (brak na referencji) |
| Aga (34) — tylko na zdjęciu w telefonie | `AGA_dzis34_glowny` (tylko twarz i włosy: ciemnobrązowe włosy do ramion z grzywką) | na zdjęciu w parku: bez białego fartucha lekarskiego (z referencji brać tylko twarz i włosy); ubranie zwykłe, bez szczegółów |
| Dwie małe dziewczynki — tylko na zdjęciu | **brak referencji** | tylko jako małe postacie na zdjęciu profilowym, przy Adze, w słońcu; wiek i wygląd: BRAK DANYCH (LK-05) — bez dopisywania cech |

Rekwizyty spoza referencji postaci (opisywać w KAŻDYM prompcie, w którym są w kadrze): **telefon** — czarny smartfon bez logo
i bez napisów; **wydruk z nazwiskiem** — kilka zszytych kartek A4, na wierzchu strona tytułowa z pustymi/nieczytelnymi
liniami; **luźny plik kartek B** — kilkanaście luźnych kartek A4 leżących płasko.

## 3. Ciągłość rekwizytów i drzwi (stan na początku i końcu każdego ujęcia)

| Rekwizyt | UJ13-01–03 | UJ13-04 | UJ13-05 | UJ13-06–08 | UJ13-09 | UJ13-10 | UJ13-11–12 |
|---|---|---|---|---|---|---|---|
| Vera | siedzi na krześle przodem do okna, lewa dłoń na blacie przy laptopie, prawa przy touchpadzie | poza kadrem (siedzi) | siedzi; w kadrze tylko prawa dłoń | siedzi; od UJ13-06 telefon w prawej dłoni, łokieć na blacie | siedzi; prawa dłoń odkłada telefon, zostaje na blacie | 0–1,0 wstaje; na końcu stoi przy prawej kwaterze okna | stoi przy oknie, nieruchomo |
| Laptop | otwarty, włączony, ekran do Very | — (poza kadrem) | brzeg w kadrze lub poza | otwarty, włączony | poza kadrem | otwarty, włączony, ekran nieczytelny | poza kadrem / nieostry |
| Lampka biurkowa | włączona | włączona (światło z boku) | włączona | włączona | włączona | włączona | włączona (odblask na szybie) |
| Wydruk z nazwiskiem | na wierzchu stosu A (prawo od laptopa) | na wierzchu stosu A | 0,5–1,5 s zsunięty na blat; 1,5–3,0 s przykryty plikiem B | pod plikiem B, niewidoczny | pod plikiem B | pod plikiem B | — |
| Luźny plik kartek B | na blacie między stosem A a lampką | brzeg w kadrze | 1,5–3,0 s położony na wydruku | na wydruku | na wydruku | na wydruku | — |
| Telefon | leży na blacie przed stosem A, przy krawędzi, ekranem do góry, ekran wygaszony | brzeg w kadrze lub poza | leży (poza ręką) | UJ13-06 0,6–2,2 s prawa ręka podnosi; ekran świeci; w prawej dłoni ok. 15 cm nad blatem | 3,4–4,6 s odłożony EKRANEM DO DOŁU na blat; ekran nie świeci | leży ekranem do dołu | leży ekranem do dołu |
| Krzesło | pod Verą, przy biurku | — | — | pod Verą | pod Verą | 0–1,0 s odsunięte ok. 30 cm do tyłu, zostaje | odsunięte |
| Drzwi pokoju | ZAMKNIĘTE (w kadrze UJ13-01) | — | — | zamknięte (w tle UJ13-06, nieostre) | — | zamknięte (lewa krawędź kadru lub poza) | — |

## 4. Karty ujęć

Oznaczenia: **czas klipu** = sekundy od początku generowanego klipu; nadmiar (do długości z planu) wycinany w montażu.
**Okno ust: brak** w każdym ujęciu (brak kwestii) — w prompcie: „she does not speak, lips stay closed the whole clip”. Każdy
prompt zawiera: barwę z sek. 1, opis Very z sek. 2 (gdy jest w kadrze), oś akcji, „EXACTLY ONE person, she appears ONCE,
nobody else, no second pair of hands, no reflection of a person in the glass”, „No cut inside the clip”, zakaz tekstu,
muzyki, logo i napisów („no readable text anywhere, no letters, no subtitles”).

### UJ13-01 — Vera przy laptopie (bez mowy) — 4 s
- **Kadr:** plan średni (Vera od pasa w górę + biurko, lampka, okno), z narożnika przy regale (`M17…widok_S` po poprawie,
  sek. 5); okno po LEWEJ, Vera po PRAWEJ w 3/4, twarzą w lewo. Kamera: bardzo wolny najazd, najwyżej ok. 10% — plan zostaje
  średni (bez przejścia do zbliżenia).
- **Start:** Vera siedzi przodem do okna, tułów lekko pochylony ku laptopowi; lewa dłoń płasko na blacie z lewej laptopa,
  prawa przy touchpadzie; ekran laptopa zwrócony do niej (dla kamery widoczny z boku, tylko poświata). Na blacie stos A z
  wydrukiem na wierzchu i telefon (ekran wygaszony) z prawej, przy jej prawej dłoni; lampka włączona. W tle za Verą zamknięte
  drzwi.
- **Sekunda po sekundzie:** 0–3,0 czyta: oczy przesuwają się drobno w poziomie, jedno rzadkie mrugnięcie, dłonie
  nieruchome, kamera powoli się zbliża; 3,0–4,0 wzrok przeskakuje niżej na ekranie (następna linia); najazd się kończy.
- **Okno ust:** brak — usta zamknięte cały klip.
- **Dźwięk:** tło pokoju + odległe miasto (bez buczenia, z przerwami ciszy); opcjonalnie ledwo słyszalny klik touchpada —
  tylko jeśli palec widocznie klika (moment z klatek). Bez muzyki.
- **Koniec:** Vera siedzi jak na starcie, kadr ok. 10% ciaśniejszy.
- **NIGDY:** tekst na ekranie czytelny dla kamery; otwarte drzwi; druga osoba; Vera nie wstaje i nie bierze telefonu.

### UJ13-02 — ekran laptopa z nagłówkiem (bez postaci) — 4 s
- **Kadr:** zbliżenie ekranu laptopa na wprost, ekran płaski i równoległy do kadru, wypełnia ok. 80% kadru; kamera
  statyczna. Vera poza kadrem.
- **Start = koniec:** strona portalu informacyjnego: u góry szeroki pusty pas nagłówka (miejsce na TE01), pod nim szare
  nieczytelne bloki i prostokąt zdjęcia bez treści; bez logo, bez liczb, bez liter.
- **Sekunda po sekundzie:** 0–4,0 nic się nie porusza; jedynie lekkie migotanie poświaty ekranu. Strona się nie przewija.
- **Montaż:** TE01 `"TAJEMNICZA CHOROBA MĘŻCZYZN -- TRZECI PRZYPADEK W BERLINIE."` (albo wersja EN, Q-04) nakładany na pusty
  pas od 0,0 s, czytelny do końca (2,8 s czytania + zapas).
- **Dźwięk:** tło jak UJ13-01. Nagłówka nikt nie czyta na głos.
- **NIGDY:** litery wygenerowane przez model; dłoń/kursor na ekranie; ruch kamery.
- **Wariant tańszy (do decyzji):** zamiast wideo — nieruchomy obraz Seedream (ok. 0,04 USD) + nakładka w montażu; ekran
  i tak się nie rusza.

### UJ13-03 — twarz Very: skupienie, kalkulacja (bez mowy) — 6 s
- **Kadr:** zbliżenie twarzy (od ramion w górę), 3/4, patrzy w LEWO (na ekran poza kadrem z lewej); `VERA_dzis64_3_4_lewo`;
  tło: ciemny pokój, nieostry. Kamera statyczna, mała głębia ostrości. Światło: chłodna poświata ekranu i ciepła lampka —
  oba z LEWEJ.
- **Start:** jak koniec UJ13-01 (ta sama postawa, wzrok na ekranie).
- **Sekunda po sekundzie:** 0–3,0 czyta: oczy wzdłuż linii tekstu, brwi lekko ściągnięte, jedno wolne mrugnięcie, głowa
  nieruchoma; 3,0–4,5 ruch oczu ustaje, wzrok zatrzymany w jednym punkcie, powieki minimalnie się zwężają, wargi zwarte w
  prostą linię; 4,5–6,0 jeden dłuższy wdech i wolny wydech (ramiona ledwo się unoszą), wyraz bez zmian — spokój, nie strach.
- **Okno ust:** brak — usta zamknięte cały klip.
- **Dźwięk:** tło; oddech tylko ledwo słyszalny (4,5–6,0 s, z klatek), albo wcale.
- **Koniec:** Vera nieruchoma, wzrok w jednym punkcie w lewo.
- **NIGDY:** łzy, strach, ruch ust; dłoń przy twarzy; druga postać w tle.

### UJ13-04 — wydruk: nazwisko autora i przypis (bez postaci) — 6 s
- **Kadr:** insert z góry pod kątem ok. 60°, stos A na blacie: strona tytułowa wypełnia ok. 2/3 kadru; z boku ciepłe
  światło lampki, po bokach nieostre inne papiery i brzeg pliku B. Kamera i ostrość stałe — cała strona ostra.
- **Start = koniec:** strona tytułowa publikacji: w środkowej części jedna wyraźna pusta linia (miejsce na nazwisko autora,
  TE02), u dołu strony jedna drobna pusta linia przypisu (miejsce na TE03); reszta strony to szare, nieczytelne linie.
- **Sekunda po sekundzie:** 0–6,0 nic się nie rusza; tylko bardzo delikatne drganie światła lampki. Dłonie poza kadrem.
- **Montaż:** 0,0–3,0 s nakładka TE02 `prof. Marek Dąbrowski`; 3,0–6,0 s nakładka TE03 `V. Strand (dane własne,
  niepublikowane).` (drobny druk). Ewentualne przejście ostrości z TE02 na TE03 — cyfrowo w montażu. Język: Q-04.
- **Dźwięk:** cisza pokoju.
- **NIGDY:** litery, tytuł czasopisma, logo wygenerowane przez model; dłoń w kadrze; ruch kartek.

### UJ13-05 — prawa dłoń chowa wydruk pod innymi papierami (bez mowy) — 5 s (zamiast 4)
- **Kadr:** zbliżenie blatu z niższego kąta niż UJ13-04 (ok. 35°, z boku, od strony Very), szerzej: w kadrze stos A z
  wydrukiem i obok, z prawej, płasko leżący luźny plik kartek B. Kamera statyczna. Twarzy nie ma w kadrze.
- **Start:** jak koniec UJ13-04: wydruk na wierzchu stosu A; plik B z prawej; żadnej dłoni w kadrze.
- **Sekunda po sekundzie:** 0–0,5 PRAWA dłoń wchodzi w kadr od dolnej krawędzi (od strony Very); 0,5–1,5 palcami chwyta
  wydruk za prawy brzeg i zsuwa go płasko po blacie w prawo, ze stosu A na wolny blat przed plikiem B; 1,5–3,0 ta sama dłoń
  podnosi plik B (kilka cm nad blat) i kładzie go płasko NA wydruku, tak że wydruk jest całkiem zakryty; 3,0–3,5 palce
  wyrównują brzeg pliku B; 3,5–5,0 dłoń cofa się i wychodzi dolną krawędzią kadru; papiery leżą nieruchomo.
- **Okno ust:** nie dotyczy (twarzy brak).
- **Dźwięk:** szelest papieru 0,5–1,5 (zsuwanie) i ok. 2,8 (położenie pliku) — z klatek; cicho, nie głośniej niż tło.
- **Koniec:** wydruk niewidoczny pod plikiem B; stos A bez wydruku; brak dłoni w kadrze.
- **NIGDY:** papier przenika przez papier lub przez dłoń; druga dłoń; wydruk wraca na wierzch; czytelny tekst.
- **Kontrola:** klatki co 0,25 s na krawędzie kartek i palce (czy nic nie przenika).

### UJ13-06 — Vera bierze telefon i patrzy na ekran (bez mowy) — 4 s (w montażu 3 s)
- **Kadr:** plan średni zbliżony (Vera od piersi w górę + blat), ten sam kierunek co UJ13-01 (`widok_S`), ale ciaśniej;
  okno po LEWEJ, Vera po PRAWEJ, 3/4 w lewo. Kamera statyczna.
- **Start:** Vera siedzi jak w UJ13-03; telefon leży na blacie przy jej prawej dłoni, ekranem do góry, wygaszony.
- **Sekunda po sekundzie:** 0–0,6 wzrok przechodzi z ekranu laptopa w dół na telefon; 0,6–1,4 PRAWA dłoń bierze telefon z
  blatu; 1,4–2,2 unosi go ok. 15 cm nad blat, prawy łokieć oparty o blat, ekran zwrócony do niej (kamera widzi tył telefonu);
  ekran zapala się — ciepła poświata na dłoni i podbródku; 2,2–4,0 patrzy w dół na ekran, krótkie zatrzymanie oddechu,
  bezruch. Lewa dłoń cały czas na blacie.
- **Okno ust:** brak — usta zamknięte.
- **Dźwięk:** ciche podniesienie telefonu z blatu (ok. 0,8–1,0 s, z klatek).
- **Koniec:** telefon w prawej dłoni nisko nad blatem, Vera patrzy na niego w dół.
- **NIGDY:** telefon przy uchu; Vera nie dzwoni, nie pisze; ekran widoczny dla kamery; otwarte drzwi w tle.

### UJ13-07 — ekran telefonu: kontakt „Aga”, zdjęcie profilowe (bez mowy) — 4 s — TRYB PIERWSZEJ KLATKI
- **Kadr:** zbliżenie telefonu w prawej dłoni, ekran na wprost, wypełnia ok. 60% kadru; widoczne palce na krawędzi telefonu,
  kciuk przy dolnej krawędzi ekranu; tło: nieostry blat i ciepła plama lampki. Kamera statyczna.
- **Metoda:** pierwsza klatka z Seedream (sek. 5 pkt 4): ekran kontaktu z okrągłym zdjęciem profilowym (Aga — twarz i włosy z
  `AGA_dzis34_glowny` — z dwiema małymi dziewczynkami w słonecznym parku, ciepłe dzienne kolory), pod zdjęciem pusty pas na
  imię, u dołu okrągły przycisk bez ikony i bez napisu. Do akceptacji właściciela przed wideo.
- **Sekunda po sekundzie:** 0–4,0 dłoń trzyma telefon nieruchomo (łokieć oparty), co najwyżej minimalne drżenie światła;
  ekran się nie zmienia, nic się nie przewija.
- **Montaż:** imię `Aga` (TE04) nakładane w pusty pas pod zdjęciem przez cały klip (telefon nieruchomy, nakładka bez
  śledzenia).
- **Dźwięk:** cisza.
- **NIGDY:** inne napisy, godzina, ikony, logo; zdjęcie się zmienia lub animuje; druga dłoń.
- **Wariant tańszy:** sam obraz pierwszej klatki jako stopklatka w montażu (0 USD za wideo).

### UJ13-08 — Vera patrzy na zdjęcie (bez mowy) — 5 s
- **Kadr:** zbliżenie twarzy, 3/4 w lewo, nieco z dołu i ciaśniej niż UJ13-03 (inna wielkość i kąt); Vera patrzy w DÓŁ i
  lekko w lewo na telefon poza dolną krawędzią kadru; ciepła poświata ekranu od dołu na twarzy, chłodne światło z lewej.
  Kamera statyczna.
- **Start:** jak koniec UJ13-06 (wzrok w dół na telefon).
- **Sekunda po sekundzie:** 0–3,0 wzrok utkwiony w zdjęciu, drobne przesunięcia oczu w obrębie zdjęcia, cichy wolny wdech;
  ok. 1,5–2,0 ledwo widoczne zmiękczenie wokół oczu, natychmiast opanowane; 3,0–5,0 jedno wolne mrugnięcie, oddech zatrzymany
  na ok. 1 s, twarz wraca do spokoju.
- **Okno ust:** brak — usta zamknięte (bez drżenia warg).
- **Dźwięk:** cisza; ewentualny wdech ledwo słyszalny.
- **Koniec:** Vera patrzy dalej w dół, nieruchoma.
- **NIGDY:** łzy, westchnienie, uśmiech szeroki; telefon wchodzi w kadr; ręka przy twarzy.

### UJ13-09 — kciuk przy przycisku, nie naciska; telefon ekranem do dołu (bez mowy) — 7 s
- **Kadr:** zbliżenie prawej dłoni z telefonem nisko nad blatem (ok. 15 cm) i fragmentu blatu pod nią — w JEDNYM kadrze
  mieści się i kciuk nad ekranem, i miejsce, gdzie telefon zostanie położony. Kamera statyczna, z boku, lekko z góry. Twarzy
  brak.
- **Start:** telefon w prawej dłoni, ekran (ten sam kontakt, bez napisów) zwrócony lekko ku kamerze, kciuk przy dolnej
  krawędzi telefonu; łokieć poza kadrem na blacie.
- **Sekunda po sekundzie:** 0–0,5 kciuk unosi się znad krawędzi; 0,5–3,0 kciuk zawisa ok. 1 cm nad okrągłym przyciskiem u
  dołu ekranu i ZATRZYMUJE się — nie dotyka ekranu, reszta palców sztywna, bez drżenia; 3,0–3,4 kciuk cofa się na krawędź;
  3,4–4,6 dłoń obraca nadgarstek, telefon odwraca się ekranem w dół i zostaje położony płasko na blacie (dotyk blatu ok.
  4,5 s); poświata ekranu znika; 4,6–7,0 dłoń zostaje nieruchomo, opuszki palców na tyle telefonu, potem dłoń leży obok —
  długa sekunda bezruchu.
- **Okno ust:** nie dotyczy.
- **Dźwięk:** cichy stuk telefonu o blat na zmierzonej klatce dotyku (ok. 4,5 s); poza tym cisza.
- **Koniec:** telefon leży ekranem do dołu, ekran nie świeci; prawa dłoń nieruchoma obok.
- **NIGDY:** kciuk dotyka ekranu / ekran reaguje (połączenie); telefon ekranem do góry na końcu; telefon przenika przez blat
  lub dłoń; druga dłoń; napisy na ekranie.
- **Kontrola:** klatki co 0,1 s w 0,5–3,0 s (czy kciuk nie dotyka) i 3,4–4,6 s (orientacja telefonu).

### UJ13-10 — Vera wstaje i podchodzi do okna (bez mowy) — 5 s (zamiast 4) — TRYB KLATEK
- **Kadr:** plan pełny od strony drzwi (`M17…widok_W` po poprawie, sek. 5): biurko pod oknem, krzesło, okno, a z prawej
  zasłona i wolny pas podłogi przy prawej kwaterze okna; Vera cała, od stóp do głowy, ok. 1/3 wysokości kadru. Kamera
  STATYCZNA.
- **Metoda:** pierwsza klatka (Seedream): Vera siedzi na krześle przy biurku plecami do kamery (lekko 3/4), lampka i laptop
  włączone, telefon ekranem do dołu przy jej prawej dłoni, drzwi zamknięte (lewa krawędź kadru) lub poza kadrem. Ostatnia
  klatka (Seedream): krzesło odsunięte ok. 30 cm od biurka, puste; Vera stoi przy prawej kwaterze okna, na wolnej podłodze
  na prawo od końca biurka, przed prawą kwaterą okna i dolnym brzegiem zasłony (ok. 0,8 m; zasłona może lekko zasłaniać Verę), przodem do szyby, ok. pół kroku od niej, ręce wzdłuż ciała. Obie do akceptacji właściciela.
- **Sekunda po sekundzie:** 0–1,0 Vera wstaje jednym płynnym ruchem; łydkami i prawą dłonią na oparciu odsuwa krzesło do
  tyłu (ok. 30 cm, po wykładzinie); 1,0–1,5 stoi między biurkiem a odsuniętym krzesłem, prawa dłoń puszcza oparcie;
  1,5–3,5 dwa spokojne kroki w PRAWO wzdłuż przedniej krawędzi biurka (po wolnej podłodze między biurkiem a krzesłem), mija
  prawy koniec biurka — nie dotyka go; 3,5–4,3 obraca się przodem do szyby na wolnej podłodze przed prawą kwaterą okna i dolnym brzegiem zasłony (ok. 0,8 m; zasłona może lekko zasłaniać Verę) i staje; 4,3–5,0
  stoi nieruchomo, głowa lekko uniesiona, patrzy za szybę.
- **Okno ust:** brak (twarz niewidoczna).
- **Dźwięk:** ciche przesunięcie krzesła po wykładzinie (0,3–0,9 s, z klatek); kroków NIE dodajemy (spokojny chód,
  wykładzina); tło pokoju.
- **Koniec:** = ostatnia klatka.
- **NIGDY:** Vera przechodzi przez biurko, krzesło, stolik z roślinką lub zasłonę; wychodzi za zasłonę; otwiera okno lub
  drzwi; bierze telefon; krzesło znika lub przesuwa się samo; odbicie Very w szybie jako druga postać.
- **Kontrola:** cały klip co 0,25 s w pełnej rozdzielczości + wycinek na stopy i nogi krzesła (rejestr S2-L v2).

### UJ13-11 — Oslo w nocy za szybą (bez postaci) — 4 s (w montażu 3 s)
- **Kadr:** widok przez prawą kwaterę okna, z wysokości oczu stojącej Very (spojrzenie Very, ale bez niej w kadrze): nocne
  miasto nad wodą, wzgórza, rzędy świateł — ten sam widok co za oknem na `M17…glowny` / `widok_W` (ciągłość); przy prawej
  krawędzi brzeg zasłony; na szybie bardzo słaby ciepły odblask lampki. Kamera statyczna.
- **Sekunda po sekundzie:** 0–4,0 spokój: światła na wodzie lekko drgają, pojedyncze okna świecą; brak ruchu na pierwszym
  planie, ruch uliczny niewymagany (RZ-09).
- **Dźwięk:** odległe miasto nieco wyraźniej niż w pokoju — bez buczenia, z przerwami ciszy.
- **NIGDY:** odbicie twarzy lub sylwetki w szybie; ludzie; napisy, neony z literami; deszcz (RZ-09).

### UJ13-12 — profil Very przy oknie (bez mowy) — 7 s
- **Kadr:** zbliżenie profilu (od ramion w górę), Vera zwrócona w LEWO ku szybie (`VERA_dzis64_profil_lewo`); kamera z jej
  lewej strony, od strony biurka, patrzy wzdłuż szyby; tło za nią: ciemna prawa ściana, zasłona, nieostre. Światło miasta i
  chłodne odblaski z LEWEJ na twarzy. Kamera statyczna, mała głębia ostrości.
- **Start:** jak koniec UJ13-10 (stoi przodem do szyby, ręce wzdłuż ciała — poza kadrem).
- **Sekunda po sekundzie:** 0–3,0 całkowity bezruch, oczy otwarte, wzrok daleko za szybą, odblaski świateł w oczach,
  bardzo wolny oddech; 3,0–6,0 jedno powolne mrugnięcie (ok. 4,0 s), ledwo widoczne przełknięcie (ok. 5,0 s, 0,3 s), wolny
  wydech; 6,0–7,0 ostatnia klatka bez zmiany wyrazu — twarz kamienna.
- **Okno ust:** brak — usta zamknięte cały klip (wariant kanoniczny, Q-02 A). Jeśli właściciel wybierze KP1 (Q-02 B/C):
  najpierw nagranie kwestii, potem okno ust z mowy NETTO z pliku, od 1,0 s klipu (+1 s zapasu) — dopiero wtedy generować to
  ujęcie.
- **Dźwięk:** cisza pokoju; brak muzyki; na ostatniej klatce cięcie (wyjście: Q-03).
- **Koniec:** Vera w tej samej pozycji do ostatniej klatki.
- **NIGDY:** odbicie twarzy Very w szybie (druga Vera); łzy; ruch ust (w wariancie A); ruch kamery.

## 5. Przygotowanie przed generowaniem (tanie kroki, do zgody właściciela)

1. **Referencja `M17…widok_W` poprawiona** (Seedream, ok. 0,04 USD): drzwi ZAMKNIĘTE (bez światła z korytarza); stolik z
   roślinką i lampa stojąca przesunięte ok. 1 m w prawo, do narożnika — wolna podłoga ok. 0,8 m na prawo od końca biurka, przed prawą kwaterą
   okna i dolnym brzegiem zasłony (zasłona może lekko zasłaniać Verę); na blacie: telefon przed stosem z prawej laptopa, plik luźnych kartek obok;
   reszta pokoju bez zmian.
2. **Referencja `M17…widok_S` poprawiona tak samo** (ok. 0,04 USD): drzwi w tle zamknięte, ten sam przesunięty stolik i lampa;
   krzesło na wprost laptopa. Sprawdzić zgodność obu widoków (biurko, lampka, stosy, telefon).
3. **Decyzja: biała wieża za oknem.** Jest na wszystkich referencjach; plan (3G) zakazuje rozpoznawalnych budynków. Albo
   zostaje (ciągłość z referencjami — wtedy w promptach usunąć „no recognisable landmarks”), albo usuwamy ją w krokach 1–2
   (bez dodatkowego kosztu).
4. **Pierwsza klatka UJ13-07** (Seedream, ok. 0,04 USD): telefon w prawej dłoni, ekran kontaktu ze zdjęciem (Aga + dwie
   małe dziewczynki, park, słońce), pusty pas na imię, przycisk bez ikony. Brak referencji dziewczynek — wygląd do akceptacji
   na tym obrazie.
5. **Klatki do trybu klatek UJ13-10:** pierwsza i ostatnia (2 × ok. 0,04 USD), na bazie poprawionego `widok_W`.
6. **Opcjonalnie:** pierwsza klatka UJ13-04 (strona tytułowa z pustymi liniami w miejscach TE02/TE03, ok. 0,04 USD) i
   UJ13-12 (profil przy oknie bez odbicia w szybie, ok. 0,04 USD).
7. **Odsłuchy:** brak — sekwencja nie ma nagranych kwestii. Tylko przy wyborze KP1 (Q-02 B/C): nagranie i odsłuch przed
   UJ13-12.
8. **Tło dźwiękowe:** pokój + odległe miasto — przed użyciem pomiar pasma < 200 Hz i przerw ciszy (rejestr: buczenie).

Razem obrazy: 5 obowiązkowych (ok. 0,20 USD) + do 2 opcjonalnych (ok. 0,08 USD).

## 6. Długości i koszt (Seedance 2.5 Flash 480p, ok. 0,0675 USD/s)

| Ujęcie | W planie (s) | Generować (s) | Koszt (USD) |
|---|---|---|---|
| UJ13-01 | 4 | 4 | 0,27 |
| UJ13-02 | 4 | 4 | 0,27 |
| UJ13-03 | 6 | 6 | 0,41 |
| UJ13-04 | 6 | 6 | 0,41 |
| UJ13-05 | 4 | 5 | 0,34 |
| UJ13-06 | 3 | 4 | 0,27 |
| UJ13-07 | 4 | 4 | 0,27 |
| UJ13-08 | 5 | 5 | 0,34 |
| UJ13-09 | 7 | 7 | 0,47 |
| UJ13-10 | 4 | 5 | 0,34 |
| UJ13-11 | 3 | 4 | 0,27 |
| UJ13-12 | 7 | 7 | 0,47 |
| **Razem wideo** | **57 s** | **61 s** | **ok. 4,12 USD** (61 × 0,0675 = 4,1175; suma zaokrągleń wierszy 4,13) |
| Obrazy przygotowawcze (sek. 5) | | 5–7 obrazów | ok. 0,20–0,28 USD |

Długość sceny po montażu: 57 s (jak w planie; nadmiar 4 s wycinany). Deklarowane 90 s — luka 33 s bez zmian (Q-01).
Możliwa oszczędność: UJ13-02 i UJ13-07 jako stopklatki z obrazu (−0,54 USD wideo). Generowanie: po jednym ujęciu, każde
pokazane osobno (§11), tylko na wyraźne polecenie z kwotą.

**Decyzje dla właściciela (krótko):** Q-04 — język nakładek TE01–TE04 (tekst zawsze w montażu); Q-02 — KP1 (domyślnie bez
mowy); wieża za oknem (sek. 5 pkt 3); wygląd Very wzięty z referencji `VERA_dzis64` (zamyka włosy z Q-06, strój: ciemna
warstwowa koszulka, nie szary sweter z BEAT); UJ13-02 / UJ13-07 wideo czy stopklatka; Q-01, Q-03, Q-05, Q-07 bez zmian
z planu.

## 7. Kontrola każdego wygenerowanego ujęcia (zanim pokażę właścicielowi)

1. Cały klip od 0 s w pełnej rozdzielczości, co 0,25 s; przy wstawaniu i chodzeniu (UJ13-10) dodatkowo 10 kl./s na wycinku
   stóp i nóg krzesła; przy dłoniach (UJ13-05, -09) wycinek na palce i krawędzie przedmiotów.
2. Stopy zawsze na podłodze; sylwetka nie nachodzi na biurko, krzesło, stolik, zasłonę; papier i telefon nie przenikają przez
   dłoń ani blat.
3. Liczba osób = 1 (albo 0); jedna para dłoni; brak odbicia Very w szybie i na ekranie; okno i światło po lewej w ujęciach z
   twarzą.
4. Drzwi zamknięte we wszystkich kadrach, w których są widoczne.
5. Usta zamknięte przez cały klip (pomiar na wycinku ust co 0,1 s) — chyba że wybrano KP1.
6. Rekwizyty zgodne z tabelą w sek. 3 na początku i na końcu klipu (wydruk, plik B, telefon ekranem w dół od UJ13-09,
   krzesło odsunięte od UJ13-10, lampka i laptop włączone).
7. Brak liter i napisów w obrazie (teksty tylko z montażu).
8. Po miksie: strumień audio i poziom > -60 dB; tło bez buczenia (pasmo < 200 Hz); dźwięki zdarzeń na zmierzonych klatkach.
