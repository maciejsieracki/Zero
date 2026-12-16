# E01 — Scena 7 (Szpital Bielański, sala wideokonferencji, wieczór, T−7): karty ujęć z rozpisaniem sekunda po sekundzie

> **ZERO-DOC-12/R1** · S11 po akceptacji v8b. Kontroluj liczbę krzeseł, jednolity tył laptopa i dłoń na szybie. Lekarz mówi od szerokiego planu. Myśl Agi bez ruchu ust. W razie rozbieżności pierwszeństwo mają [decyzje montażowe](../../../docs/produkcja/ODCINKI_01_02_MONTAZ.md) i [testy Q01–Q15](../../../docs/produkcja/QA_ODCINKI_01_02.md). Starsze zatwierdzenia dotyczą ówczesnych wersji.


Polecenie właściciela (2026-12-06, §14 instrukcji): „tak dokładnie musisz opisywać wszystkie sceny na podstawie obecnych
błędów […] sekundę po sekundzie, co się ma dziać, co ktoś ma robić, jak ma otwierać, jak ma przechodzić, skąd ma wchodzić”.

Podstawa: plan `docs/produkcja/ujecia/UJ12_scena7.md` (sek. 2, 3A–3G, 5, 6, 7; kwestie, kolejność, akcja), okna ust i
długości z realnego audio `docs/produkcja/wideo/E01_ujecia_dopasowane_do_audio.md` (sekcja „## UJ12_scena7”), mowa netto
i pauzy `docs/produkcja/audio/E01_czasy_realne.json` (E01-S07-001…005) oraz pomiar pauz w plikach MP3 (`silencedetect`
-40 dB / 0,2 s, lokalnie, bez kosztu), rejestr błędów `INSTRUKCJA_unikanie_bledow_generowania_wideo.md` (§0, §3, §9, §11,
§12, §14, dodatki ECHO-103 aż do S2-L v3), wzór `KARTY_UJEC_P1.md`. Obrazy referencyjne obejrzane na planszach
roboczych poza repozytorium (ścieżka lokalna usunięta: OCENA_PRZYGOTOWANIE_sc9_T7_r1 N4). Ten plik niczego nie generuje i nic nie kosztuje.

## A0. Przegląd po produkcji scen 0–6 i wstawki T−10 (ZERO-E01-UJECIA-014, 2026-12-07)

**Sekwencja w filmie:** **scena 11** (dawna scena 7, UJ12, T−7) (`docs/produkcja/NUMERACJA_SCEN_E01.md`).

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
- **Napis czasu:** jeśli scena ma napis, to w formacie „T−7” (litera T, znak minus U+2212, liczba; bez „dni”, bez „minus”), na początku sceny, w montażu [decyzja właściciela 2026-12-06 w `DECYZJE_karty_ujec.md`; scenariusz E01 L89–90; B-151]. Scenariusz ma ten nagłówek na początku sceny, więc napis jest częścią kanonu (nota produkcyjna scenariusza, ECHO-107).

### A0.2 Zmiany i ryzyka właściwe tej karcie

- **E01-S07-005 „Mechanizm wyklucza ewolucję naturalną. WHO i Interpol prowadzą śledztwo.”** — tekst dla generatora głosu miał „WHO” literowo; przed wideo ponowne nagranie (głos lekarza: Liam) z zapisem fonetycznym „wu-ha-o”; okno UJ12-08 (4,66–6,94 dla drugiego zdania) do przeliczenia po nagraniu (brak audio nowej wersji) [ECHO-189; spec `media/elevenlabs_nowe/spec_tts_E01_brakujace.json`].
- **E01-S07-002 Aga „Mechanizm?” — BRAK AUDIO (Q25):** przypisany plik 047 to Dąbrowski z P1 („mechanizmy selekcji”), nie Aga; sek. 5 pkt 7 (wycięcie z pliku 047) nieaktualny — nagrać głosem Kingi [`AUDYT_czasow_dialogow_E01.md` sek. 3].
- **Okna mowy:** 4 z 5 kwestii z rozbieżnością > 40 ms — poprawić wg `AUDYT_czasow_dialogow_E01.md` sek. 4 „Scena 11” [ECHO-180].
- **Lekarz na wideokonferencji:** bez ukłonu na powitanie/pożegnanie [ECHO-190]; logo WHO/Interpolu nigdy w obrazie (bez zmian).
- **Stan po dograniach (PRZYGOTOWANIE-sc11):** punkty 1–3 tej listy są nieaktualne — „Mechanizm?” ma nagranie `E01-S07-002_v2.mp3` (Kinga), „wu-ha-o” ma nagranie `E01-S07-005_v2.mp3`; obowiązują okna z A0.3 pkt 7 [`DOGRANIA_sc7_sc8_runda1.md` sek. 2; B-199; ECHO-180].

### A0.3 Uzupełnienia przed klatkami (PRZYGOTOWANIE-sc11, 2026-12-09)

Ta podsekcja jest nadrzędna wobec A0.1–A0.2 i sek. 0–7 tam, gdzie się różnią. Fabuła, akcja, kwestie i kolejność ujęć bez zmian (sprawdzone ze scenariuszem `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md`, SCENA 11: 5 kwestii karty = 5 kwestii scenariusza, słowo w słowo; „Wiem.” w scenie nie występuje, więc ECHO-209/210 jej nie dotyczą; głos dorosłej Agi = Kinga, ECHO-212 dotyczy tylko małej Agi). Każda zmiana akcji jest zapisana niżej jako otwarta decyzja S11-Dn, nie w tekście ujęć. Brief klatek: `docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc11.md`; instrukcja dla czatu: `media/grafika_brief/INSTRUKCJA_DLA_CZATU_sc11.md`; analiza: `docs/produkcja/wideo/ANALIZA_gotowosci_scena11.md`. Kopia karty sprzed zmian: `docs/produkcja/wideo/_kopie_przed_PRZYGOTOWANIE-sc11/KARTY_UJEC_scena7.md`.

**1. Geografia i osie kamery (ujednolicone z referencjami M13)** [G-09, G-14; ECHO-138/142 — zasada jawnego stanu drzwi i klamki-dźwigni]:
   - Sala M13: ściany ciemnogranatowe, sufit z płyt z małymi lampkami (jak `M13…glowny`); ściana N — dwa ekrany ścienne obok siebie, na prawo od nich okrągły zegar (tylko tarcza z kreskami); ściana E — długa szyba na jasny korytarz (kontuar pielęgniarski, drzwi sal), pod szybą w narożniku NE niska szafka z doniczką i kilkoma kartkami; ściana W — JEDYNE drzwi sali (skrzydło z wąskim pionowym okienkiem, klamka-dźwignia), w narożniku NW szafka z drukarką; stół z segmentów wzdłuż osi N–S, obrotowe krzesła po obu długich bokach.
   - **Drzwi:** ZAMKNIĘTE w każdym kadrze, w którym są widoczne (UJ12-01, -06); nikt ich nie dotyka. `M13…widok_E` pokazuje dodatkowe drzwi na lewo od szyby, sprzeczne z `glowny` i mapą sek. 1 — **ZALEŻNE OD S11-D3** (UJ12-10); domyślnie jedne drzwi w ścianie W, w widoku na wschód poza kadrem (za kamerą). W sek. 3 zapis „zamknięte (lewa krawędź, jeśli w kadrze)” przy UJ12-10 czytać wg S11-D3.
   - **`widok_E` — tylko materiały i światło, nie geometria** (runda 2, ocena r1 U2; G-09, G-14): poza drzwiami ma też stół biegnący w głąb kadru (W–E) zamiast N–S, a drzwi stoją na ścianie, na której wg `glowny` wiszą ekrany. Geometria wszystkich widoków na wschód (UJ12-03, -07, -09, -10, -11, -12) idzie z mapy sek. 1 i `glowny`: w UJ12-10 stół biegnie w poprzek kadru od lewej (N) do prawej (S), równolegle do szyby. `widok_E` dołącza tylko obraz bazowy korytarza BZ3 (wygląd korytarza, szyby, materiałów, światła); pozostałe bloki biorą korytarz z wyniku BZ3. Ujęcia UJ12-03, -07, -09, -11, -12 pokazują tylko odcinek szyby za Agą albo samą taflę, więc drzwi z wariantu B S11-D3 (północny koniec ściany E) nie wchodzą w kadr — nie zależą od S11-D3; ich negative wyklucza „door on the east wall, door next to the glass”.
   - Osie: kamera w rogu SW na N (UJ12-01, -06; Aga w prawej połowie kadru, ekrany na wprost); kamera po zachodniej stronie stołu na E (UJ12-03, -07, -09, -10; Aga patrzy w LEWO kadru = na ekrany i laptop, za nią szyba); POV na E przez szybę (UJ12-11; Paweł z LEWEJ, rezydentka z PRAWEJ); kamera od S wzdłuż szyby (UJ12-12, -13; Aga patrzy w PRAWO kadru, ku szybie); lekarz en face w obiektyw kamerki (UJ12-02, -04/05, -08) — tylko on patrzy w obiektyw.

**2. Ciągłość z poprzednimi scenami** [B-004, K-01; `KARTY_UJEC_scena4.md` sek. 2–3; film `E01_SCENA04_ADAM_Szpital_Aga_v2.mp4`, klatki 8 s, 18 s, 30 s, 55 s obejrzane]:
   - Poprzednia scena filmu (10) to retrospekcja — brak ciągłości bezpośredniej. Ostatnie pojawienie się Agi i Pawła w teraźniejszości: scena 4 (T−9, ranek, ten sam szpital). Strój Agi jak w sc. 4 i na `AGA_dzis34_glowny`: długi biały fartuch do kolan, rozpięty; koszulka w kolorze przygaszonego różu; granatowe spodnie; czarne płaskie buty; stetoskop z granatowymi przewodami na szyi; pusty identyfikator na smyczy przy kieszonce; włosy — ciemnobrązowy bob do brody. Paweł jak w sc. 4 i na `PAWEL_38_glowny`: zielony (szałwiowy) strój chirurgiczny z krótkim rękawem, czarne buty.
   - Pora i światło: wieczór T−7 (inny dzień niż sc. 4 — ranek, dzienne światło). Sala ciemnawa, ekrany głównym źródłem światła; korytarz za szybą jasny, chłodnobiały (jarzeniówki). Od UJ12-09 (1,4 s) ekrany ciemne, sala ciemniejsza. Barwa — **ZALEŻNE OD S11-D1** (domyślnie chłodna, jak referencje M13).
   - Lekarz z Berlina, Paweł w tej sali i rezydentka pojawiają się w filmie pierwszy raz (lekarz i rezydentka) — wygląd wyłącznie z referencji.

**3. Liczba osób na klatce startowej (fizycznie w kadrze; ekrany osobno)** [K-03; B-006…B-008]:
   | Ujęcie | Osoby w kadrze | Na ekranach |
   |---|---|---|
   | UJ12-01, UJ12-06 | 1 (Aga) | lewy ekran: lekarz (1), prawy: 4 małe kafelki z milczącymi lekarzami; laptop: obraz rozmowy, nieczytelny |
   | UJ12-02, -04/05, -08 | 1 (lekarz, pełny kadr kamerki) | — |
   | UJ12-03, -07, -09 | 1 (Aga); korytarz za szybą pusty | ekrany poza kadrem (w UJ12-09 tylko tył pokrywy laptopa) |
   | UJ12-10 start i koniec | 3 (Aga w sali + Paweł i rezydentka mali przy kontuarze za szybą) | ekrany ciemne |
   | UJ12-11 | 2 (Paweł, rezydentka) | — |
   | UJ12-12 | 0 (sama szyba; dłoń wchodzi dopiero w klipie od 1,5 s) | — |
   | UJ12-13 | 1 (Aga, profil) | ekrany ciemne, nieostre |
   Każda osoba raz; nikt przy obiektywie; żadnej twarzy ani sylwetki w odbiciu szyby; kafelki bez kogoś podobnego do Agi (ciemny bob + biały fartuch) ani do Pawła (zielony strój) [B-182 (statysta podobny do postaci); `OCENA_KLATEK_sc7_sc8_r1.md` F2 UJ9-03].

**4. Rekwizyty — liczby wprost** [ECHO-182; K-25, K-26]: dokładnie 1 laptop (ciemnoszary, otwarty, ekranem do Agi; świeci do UJ12-09 1,4 s, potem ciemny, zostaje otwarty — Q-05 A); 2 ekrany ścienne; 1 zegar ścienny (tarcza bez cyfr); 1 stetoskop i 1 pusty identyfikator (Aga); krzesło Agi wsunięte do UJ12-10 0,8 s, potem odsunięte ok. 0,5 m w tył; pozostałe krzesła puste i dosunięte (w tej scenie w sali jest tylko Aga — puste krzesła są tu zgodne z kartą). Lekarz: okulary w ciemnych oprawkach, dłonie poza kadrem. Nic poza tym — żadnych kubków, notatek, telefonów w rękach (karta ich nie przewiduje).

**5. Usta na klatce startowej i końcowej:** zamknięte (wargi złączone) w KAŻDEJ klatce, także u lekarza (mowa od 1,50 s) i u Pawła w UJ12-11 (mówi bezgłośnie dopiero w klipie) [B-113, K-17]. Mówiący ma usta widoczne, niezasłonięte [B-112].

**6. Zakazy w każdym poleceniu obrazu i wideo:** nikt się nie kłania, także przy rozłączeniu i na ekranach (negative: „bowing, head bow”); kiwnięcie Agi w UJ12-09 (0–0,6 s) jest w karcie i jest dozwolone [ECHO-190, B-193, KK-01]. Brak napisów, liter, cyfr, logo, flag i interfejsu wideorozmowy w kadrze (ekrany, laptop, zegar, identyfikator, korytarz, tło lekarza); „T−7” tylko w montażu [K-13; sek. 0 wiersz „T−7”]. 16:9 bez pasów [B-103, K-14]. Słowa zakazane tylko w negative prompt; część pozytywna bez przeczeń (brief sek. 2.4). Lekcje z oceny klatek sc. 7–8 (`OCENA_KLATEK_sc7_sc8_r1.md`): kolor i światło ścian jak na referencji M13 (granat, nie szarość), bez resztek poprzedniej wersji, bez wymyślonych uchwytów i sprzętów, kadr nie ciaśniejszy niż w karcie, bez sobowtórów, bez kopiowania kadru z innego ujęcia (wyjątek z karty: UJ12-08 = ta sama klatka co UJ12-02).

**7. Okna mowy z plików (pomiar 2026-12-09, ffprobe + szczyt w ramkach 10 ms, mowa = ≥ 3 ramki > −35 dBFS, scalenie przerw < 0,2 s; kontrolnie `silencedetect` −35/−40 dB, d = 0,2 s; **koniec mowy = późniejszy z dwóch pomiarów: ramki szczytowe albo początek końcowej ciszy w `silencedetect` −35 dB** — runda 2, ocena r1 U3: dla S07-001 i S07-003 silencedetect daje 6,97 i 12,40 s (−40 dB: 6,98 i 12,42), czyli ciche wybrzmienie ostatniej sylaby, które ramki szczytowe ucinały przy 6,76 i 12,28; usta zamykamy po wybrzmieniu; początek pauzy wewnątrz kwestii = późniejszy z dwóch pomiarów (runda 3, ocena r2 N5: S07-003 9,88 → 10,01 s wg `silencedetect` −35 dB, −40 dB: 10,05; tą samą regułą 1,05 → 1,17, 7,71 → 7,79, S07-001 3,90 → 4,00, S07-005_v2 2,44 → 2,56; pauzy widoczne tylko w ramkach szczytowych — 2,68–2,95, 7,00–7,25, 10,62–10,82 — bez zmian))** [ECHO-180, ECHO-213; B-197, B-199; `AUDYT_czasow_dialogow_E01.md` sek. 4 „Scena 11”]. Mowa startuje w klipie przy 1,50 s (plik przesunięty o 1,50 − początek mowy). Obowiązuje zamiast okien w sek. 4:
   > **Aktualizacja ECHO-213, data 2026-12-09:** kolumna „Okno ust w klipie” jest nieaktualna — obowiązuje **A0.4** (okna z zaakceptowanej ścieżki `E01_SCENA11_dialog_os_v2.json`, końce mowy mierzone po wzmocnieniu, odchyłka do +0,14 s). Tabela zostaje jako ślad.

   | Ujęcie | Plik (`media/elevenlabs_nowe/E01/`) | ffprobe [s] | Mowa w pliku (netto) | Pauzy ≥ 0,2 s w pliku | **Okno ust w klipie** | Pauzy w klipie | Klip [s] / zapas po mowie | Było w sek. 4 |
   |---|---|---|---|---|---|---|---|---|
   | UJ12-02 | `E01-S07-001.mp3` | 7,31 | 0,06–6,97 (6,91) | 2,68–2,95; 4,00–4,57 (granica zdań) | **1,50–8,41** | 4,12–4,39; 5,44–6,01 | 11 / 2,59 | 1,50–8,48 |
   | UJ12-03 | `E01-S07-002_v2.mp3` (Kinga) | 1,65 | 0,19–1,24 (1,05) | — | **1,50–2,55** | — | 4 / 1,45 | 1,50–1,90 (plik 047 = zły głos) |
   | UJ12-04/05 | `E01-S07-003.mp3` | 12,83 | 0,10–12,40 (12,30) | 1,17–1,76; 5,12–5,37; 7,00–7,25; 7,79–8,42; 10,01–10,42; 10,62–10,82 | **1,50–13,80** | 2,57–3,16 (po „Chromosom Y.”); 6,52–6,77; 8,40–8,65; 9,19–9,82 (przed „To nie jest…”); 11,41–11,82 (przed „Nikt…”); 12,02–12,22 (po „Nikt”) | 15 / 1,20 | 1,50–13,92 |
   | UJ12-07 | `E01-S07-004.mp3` | 1,65 | 0,18–1,57 (1,39) | — | **1,50–2,89** | — | 5 / 2,11 | 1,50–3,15 |
   | UJ12-08 | `E01-S07-005_v2.mp3` („wu-ha-o”) | 5,72 | 0,11–5,52 (5,41) | 2,56–3,02 (granica zdań) | **1,50–6,91** | 3,95–4,41 | 10 / 3,09 | 1,50–6,94 (stary plik z „WHO” literowo) |
   Skutki w sek. 4 (tylko czasy, akcja bez zmian): UJ12-03 — Aga czeka z zamkniętymi ustami od 2,55 s (było 1,9); UJ12-07 — wydech od 2,9 s; UJ12-02/-04/05/-08 — gesty mimiczne (brwi, mrugnięcie, pochylenie) przypadają w tych samych miejscach zdań, czasy przesunąć do pauz z tabeli. **Nie używać:** `E01-S07-005.mp3` (WHO literowo, ECHO-189), pliku 047 (głos Dąbrowskiego, B-199), plików `_proba1`. Brakujących nagrań kwestii: **brak** (5/5). Do odsłuchu: „wu-ha-o” w `E01-S07-005_v2.mp3` (WY-03, nierozstrzygnięty — **S11-D6**). Efekty (klik touchpada, krzesło na kółkach, dłoń o szybę, ton łącza) i muzyka sceny 11 — nie istnieją (w `media/muzyka/E01/` brak pliku sceny 11) [ECHO-174, ECHO-179].

**8. ECHO-218 (test dźwięku natywnego Seedance):** pierwsze klipy tej sceny, jeśli trafią do testu, generujemy z dźwiękiem natywnym i BEZ zakazu muzyki i mowy w poleceniu; zapisy „bez muzyki” w sek. 4 dotyczą klipów docelowych po rozstrzygnięciu Q41. **ECHO-219:** wynik czatu GPT to tylko kontrola wstępna; klatkę akceptuje wewnętrzna weryfikacja Claude (Evaluator + Final Control).

**9. Otwarte decyzje S11-Dn i macierz blok × decyzja** (ta sama w nagłówkach bloków i sek. 6 briefu, w analizie sek. 7 i w instrukcji czatu krok 5; policzona skryptem z treści promptów). Bez decyzji czat generuje wariant domyślny i oznacza plik `_DOMYSLNY`; żadna decyzja nie ma statusu BLOKADA ani „czekać”.
   - **S11-D1 — barwa sceny (RZ-05, sek. 5 pkt 8f):** A chłodna, ekrany głównym źródłem światła (domyślnie; [BEAT] L17, A05 KL-04c, referencje M13); B ciepła, złocista „Warszawa teraźniejszość” ([NOTA] L24) — wtedy nowa wersja M13 i wszystkich klatek sali.
   - **S11-D2 — tło gabinetu lekarza (brak referencji miejsca, sek. 5 pkt 8g):** A ciemne, nieostre wnętrze gabinetu wieczorem: gładka ściana i ciepła lampka biurkowa (domyślnie, sek. 1); B jasny szpitalny pokój lekarski; C inne wskazane przez właściciela.
   - **S11-D3 — drzwi w widoku na wschód:** A jedne drzwi w ścianie W, w widoku E poza kadrem, w miejscu drzwi z `widok_E` gładka granatowa ściana (domyślnie; mapa sek. 1, `glowny`); B drzwi jak na `widok_E`, w ścianie E na lewo od szyby, zamknięte — zmiana geografii sek. 1 (dwie pary drzwi albo przeniesienie drzwi z UJ12-01/-06).
   - **S11-D4 — Q-08, kadr UJ12-08:** A obraz kamerki lekarza (domyślnie; karta, BEAT 8); B twarz Agi słuchającej, lekarz z offu (ROZP L850) — zmiana kadru i akcji UJ12-08.
   - **S11-D5 — Q-09 i Q-06:** A Paweł bez śmiechu, myśl „Chromosom Y…” niewypowiedziana (domyślnie, karta); B krótki śmiech Pawła / myśl szeptem z offu. Nie zmienia żadnej klatki (usta zamknięte) — tylko wideo i audio UJ12-11, -13.
   - **S11-D6 — odsłuch „wu-ha-o” (WY-03) w `E01-S07-005_v2.mp3`:** A przyjąć; B nagrać ponownie (wtedy przeliczyć okno UJ12-08). Tylko audio.
   - Przyjęte 2026-12-05 („Akceptuję poprawki”, `DECYZJE_karty_ujec.md`): sek. 0 tej karty, w tym pełny kadr kamerki lekarza (sek. 5 pkt 8a), rozmowa na ekranach ściennych + laptop (8b), Q-05 A (8c), głos bez pogłosu (8e).

   | Blok briefu (ujęcie) | Zależność |
   |---|---|
   | BZ1 sala, rozmowa na ekranach | ZALEŻNE OD S11-D1, S11-D2 |
   | BZ2 sala, ekrany ciemne | ZALEŻNE OD S11-D1 |
   | BZ3 korytarz przez szybę (POV) | ZALEŻNE OD S11-D1 |
   | 1 (UJ12-01) | ZALEŻNE OD S11-D1, S11-D2 |
   | 2 (UJ12-02) | ZALEŻNE OD S11-D2 |
   | 3 (UJ12-03) | ZALEŻNE OD S11-D1 |
   | 4 (UJ12-04/05) | ZALEŻNE OD S11-D2 |
   | 5 (UJ12-06) | ZALEŻNE OD S11-D1, S11-D2 |
   | 6 (UJ12-07) | ZALEŻNE OD S11-D1 |
   | 7 (UJ12-08) | ZALEŻNE OD S11-D2, S11-D4 |
   | 8 (UJ12-09) | ZALEŻNE OD S11-D1 |
   | 9 (UJ12-10, start i koniec) | ZALEŻNE OD S11-D1, S11-D3 |
   | 10 (UJ12-11) | ZALEŻNE OD S11-D1 |
   | 11 (UJ12-12) | ZALEŻNE OD S11-D1 |
   | 12 (UJ12-13) | ZALEŻNE OD S11-D1 |
   S11-D5 i S11-D6 nie dotyczą żadnego bloku obrazu. **TERAZ można generować wszystkie bloki (BZ1–BZ3, 1–12, w tym koniec bloku 9), każdy w wariancie domyślnym z dopiskiem `_DOMYSLNY`**; po decyzji zgodnej z domyślną dopisek się usuwa, po innej blok generuje się ponownie. Kolejność: blok 2 → BZ1 → BZ2 → BZ3 → bloki 1, 3–12 (brief sek. 0).

**10. Liczba ujęć:** 12 klipów (UJ12-01…13, UJ12-04/05 jako jeden); tryb klatek (start + koniec) tylko UJ12-10. Klatki bazowe karty sek. 5: pkt 1 → BZ1, pkt 2 → BZ2, pkt 3 → blok 9, pkt 4 → blok 2 (ta sama klatka dla UJ12-02, -04/05, -08), pkt 5 → BZ3, pkt 6 → blok 3 (klatka startowa UJ12-03 jest bazą dla UJ12-07 i -09).

### A0.4 Okna ust i montaż wg zaakceptowanej ścieżki sceny 11 (aktualizacja ECHO-213, data 2026-12-09)

Źródło: `media/audio_scen/E01/E01_SCENA11_dialog_os_v2.json` (oś montażu ścieżki `E01_SCENA11_dialog_v2.flac`, ffprobe 71,125 s; Final Control PASS, `docs/produkcja/audio/FC_AUDIO_sc11_sc12_T5.md`). Okno = mowa z JSON (`mowa_od_s`–`mowa_do_s`, sekundy ścieżki) przeliczona na sekundy klipu: okno = mowa − `start_s` ujęcia + `in_s`. Okna zastępują okna z A0.3 i z sek. 4 (tamte zostają jako ślad). „Montaż in–out” = fragment wygenerowanego klipu, który wchodzi do montażu.

| Ujęcie | Kwestia (plik w ścieżce) | Okno ust — było [s klipu] | **Okno ust — jest (JSON)** [s klipu] | Montaż in–out [s klipu] | W montażu [s] | Generować [s] |
|---|---|---|---|---|---|---|
| UJ12-01 | — (bez mowy) | — | — | 0,000–4,000 | 4,000 | 4 |
| UJ12-02 | E01-S07-001 (`E01-S07-001.mp3`) | 1,50–8,41 | **1,50–8,45** | 0,000–8,750 | 8,750 | 11 |
| UJ12-03 | E01-S07-002 (`E01-S07-002_v2.mp3`) | 1,50–2,55 | **1,50–2,64** | 1,042–2,958 | 1,917 | 4 |
| UJ12-04/05 | E01-S07-003 (`E01-S07-003.mp3`) | 1,50–13,80 | **1,50–13,92** | 1,042–15,000 | 13,958 | 15 |
| UJ12-06 | — (bez mowy) | — | — | 0,000–4,000 | 4,000 | 4 |
| UJ12-07 | E01-S07-004 (`E01-S07-004.mp3`) | 1,50–2,89 | **1,50–3,03** | 0,000–3,333 | 3,333 | 5 |
| UJ12-08 | E01-S07-005 (`E01-S07-005_v2.mp3`) | 1,50–6,91 | **1,50–6,92** | 0,833–10,000 | 9,167 | 10 |
| UJ12-09 | — (bez mowy) | — | — | 0,000–4,000 | 4,000 | 4 |
| UJ12-10 | — (bez mowy) | — | — | 0,000–6,000 | 6,000 | 6 |
| UJ12-11 | — (bez mowy) | — | — | 0,000–5,000 | 5,000 | 5 |
| UJ12-12 | — (bez mowy) | — | — | 0,000–5,000 | 5,000 | 5 |
| UJ12-13 | — (bez mowy) | — | — | 0,000–6,000 | 6,000 | 6 |
| **Razem** | | | | | **71,125** (suma 71,125) | **79** |

Długość montażu: było — brak (karta podawała tylko generowanie 79 s) → jest **71,125 s** = długość `E01_SCENA11_dialog_v2.flac`; generowanie bez zmian **79 s**. Pliki kwestii bez zmian względem A0.3 pkt 7 (`E01-S07-002_v2`, `E01-S07-005_v2` — nadal czekają na odsłuch właściciela, S11-D6). Pary ≤ 1 s wg JSON: S07-001→002, 002→003, 004→005; bez skracania UJ12-06 „Cisza na połączeniu”.

## 0. Co zmieniam względem planu UJ12 (i dlaczego — z rejestru błędów)

| Plan UJ12 | Zmiana | Błąd z rejestru, który to wymusza |
|---|---|---|
| UJ12-02: „krawędź ramienia Agi nieostro po P” | lekarz sam w kadrze, bez ramienia i bez nikogo na pierwszym planie | S2-I: ramię na pierwszym planie = druga, zdublowana postać |
| UJ12-04 i UJ12-05: ten sam kadr ekranu po sobie, jedna replika (plik S07-003) „przez cięcie” | jeden klip „UJ12-04/05” (15 s), jedno nagranie, bez cięcia | rejestr scen 0–1 (ECHO-097, 099): ten sam punkt widzenia po cięciu = urwana klatka; precedens UJ3-06/07 w P1 |
| UJ12-02, -04, -05, -08: „zbliżenie ekranu” (ekran w ekranie) | lekarza generujemy jako PEŁNOKADROWY obraz jego kamerki (wideorozmowa), bez ramki ekranu; ewentualną ramkę ekranu i powolny najazd cyfrowy dokłada montaż (decyzja właściciela, sek. 5) | LK-10 planu: generator słabo trzyma usta i mimikę w małym ekranie w kadrze; S2-H: zmiana planu/przestrzeni w jednym klipie |
| Sek. 3.1 planu (ZAŁOŻENIE): wideokonferencja tylko na laptopie, stół „w prawej połowie”, szyba „w głębi po P” | wg referencji M13: rozmowa na DWÓCH ekranach ściennych (ściana północna) i na laptopie przed Agą; Aga siedzi przy długim boku stołu plecami do szyby (ok. 1 m), więc droga do okna jest krótka i po wolnej podłodze | §12 pkt 3 i dodatek ECHO-103 „rekwizyt z akcji ma być na widoku miejsca”; S2-L: droga postaci po wolnej podłodze, krótka |
| Ekrany ścienne na referencji M13 pokazują jasne „niebo”, nie rozmowę | najpierw poprawić referencję (Seedream): rozmowa na ekranach + wariant z ekranami wygaszonymi | §10: niechciany element na referencji przechodzi do wideo; dodatek ECHO-103: treść ekranów/tablic sprawdzić przed wideo |
| Drzwi sali: plan ich nie wymienia; na referencji (`glowny`, `widok_E/S/W`) są UCHYLONE | drzwi ZAMKNIĘTE przez całą sekwencję, w każdym prompcie; poprawić referencję | S2-A: drzwi bez jawnego stanu; generator sam „dopowiada” wejście |
| UJ12-09: „ręka sięga poza kadr do przycisku lub pokrywy laptopa” (RZ-04) | plan średni zbliżony: laptop widoczny przy lewej dolnej krawędzi; PRAWA ręka klika touchpad, ekrany gasną; laptop zostaje otwarty (Q-05 A, zgodnie ze SCEN L793 „rozłącza”) | S2-A / dodatek ECHO-103: akcja z rekwizytem rozpisana jawnie, inaczej generator ją wymyśla |
| UJ12-10: 4 s, ruch kamery BRAK DANYCH, wstaje i idzie do okna | 6 s, kamera STATYCZNA, TRYB KLATEK; krzesło odsuwa (odjeżdża w tył), wychodzi w bok przez wolną przerwę, 2 kroki do szyby | S2-L v1/v2: ruch między meblami + ruchoma kamera = przechodzenie przez meble; S2-C: dużo akcji = spóźnienia |
| UJ12-11: „szyba z lekkim odbiciem” | odbicia TYLKO lamp sufitowych; żadnej twarzy ani sylwetki w odbiciu | S2-I: druga, zdublowana postać |
| UJ12-12: „w głębi opcjonalnie nieostra sylwetka Pawła” (PROPOZYCJA reżyserska) | nie używam: korytarz rozmyty, BEZ ludzi; w kadrze tylko prawa dłoń Agi | S2-I / zasada „EXACTLY N people”: każda dodatkowa sylwetka to ryzyko dubla |
| Dźwięk: „szum wentylacji”, „lekki reverb łącza” ([BEAT] L19, [DZW] L29) | tło bez szumu wentylacji i bez buczenia; głos lekarza czysty, bez dodanego pogłosu (decyzja właściciela, jeśli chce inaczej) | dodatki ECHO-103: „szum”, „głos z pudełka”, buczenie < 200 Hz |
| Okna mowy z tempa „ok. 2,5 sł/s” (plan, sek. 4.1) | okna z mowy NETTO realnych plików (S07-001…005), +1,5 s zapasu; pauzy wewnątrz kwestii zmierzone w plikach | S2-B, S2-C, S2-D |
| „T−7” (nagłówek SCEN L767) | tylko w montażu, jeśli w ogóle (LK-12); w prompcie zero tekstu w kadrze | AN3 R-45; generator psuje napisy |

## 1. Geografia miejsca (stała dla wszystkich ujęć)

**Sala wideokonferencji (M13).** Z referencji `M13…glowny` (kamera w rogu południowo-zachodnim, patrzy na północ) i
`M13…widok_E` (ściana z szybą na wprost). Kierunki umowne: ściana z ekranami = PÓŁNOC.
- **Ściana północna (na wprost w `glowny`):** dwa duże ekrany ścienne obok siebie, nad nimi zegar (bez cyfr do odczytu
  w kadrze — tylko tarcza). W prawym rogu (NE) niska szafka pod oknem z doniczką i papierami.
- **Ściana wschodnia (prawa w `glowny`, na wprost w `widok_E`):** długa przeszklona ściana (okno wewnętrzne) na JASNY
  korytarz oddziału: kontuar pielęgniarski z monitorami, w głębi drzwi sal. To jest „okno” i „szyba” ze scenariusza.
  Szyba ok. 1,2 m nad podłogą do ok. 2,2 m (parapet na wysokości bioder).
- **Ściana zachodnia (lewa w `glowny`):** DRZWI (skrzydło z wąskim pionowym okienkiem, klamka po stronie bliższej
  kamery). Na referencji są uchylone — w tej sekwencji **zamknięte przez cały czas, nikt ich nie dotyka**; kierunek
  otwierania nieistotny (nikt nie wchodzi i nie wychodzi). W rogu NW szafka z drukarką.
- **Stół:** długi, jasnoszary, z segmentów, wzdłuż osi północ–południe, przez środek sali; po obu długich bokach obrotowe
  krzesła biurowe na kółkach.
- **Aga:** siedzi przy WSCHODNIM długim boku stołu (plecami do szyby, ok. 1 m od niej), na trzecim krześle licząc od
  ekranów; twarzą na zachód. Ekrany ścienne ma po swojej PRAWEJ (północ). Laptop stoi na stole przed nią, lekko na prawo
  (bliżej ekranów), ekranem do niej.
- **Wolna droga do szyby** (do przygotowania na klatce startowej UJ12-10, sek. 5): krzesło Agi odjeżdża w tył (ku szybie,
  ok. 0,5 m, nie dotyka szyby); między jej krzesłem a sąsiednim od POŁUDNIA przerwa ok. 1 m; pas wolnej podłogi między
  rzędem krzeseł a szybą ok. 1 m. Droga: wstaje → krok w lewo (na południe) w przerwę → obrót → 2 kroki do szyby obok
  odsuniętego krzesła.
- **Niespójność referencji:** widoki `widok_N`, `widok_S`, `widok_W` pokazują ten sam układ (ekrany na wprost, szyba z
  prawej) z innych miejsc — nie są widokami z przeciwnych stron. Używam tylko `glowny` i `widok_E`; kadry od strony ekranów
  i wzdłuż szyby budujemy obrazami z Seedream (sek. 5).

**Korytarz za szybą.** Ten widoczny w oknie M13 (kontuar pielęgniarski, chłodne białe światło jarzeniówek, drzwi sal).
Referencja `M06_SZPITAL_KORYTARZ_ODDZIALU` NIE pasuje (dzień, okna zewnętrzne z miastem) — nie używać; widok POV przez szybę
przygotować z `M13…widok_E` (sek. 5).

**Lekarz z Berlina.** Widziany wyłącznie jako obraz z kamerki wideorozmowy (pełny kadr, en face, patrzy w obiektyw).
Tło: brak referencji miejsca — neutralne, ciemne, nieostre wnętrze gabinetu wieczorem (ściana, lampa biurkowa), bez
napisów, bez flag i bez logo (nie dodaję faktów o miejscu; decyzja właściciela, sek. 5).

**Oś akcji Sceny 7:** w zbliżeniach Aga patrzy w LEWO kadru (na ekrany i laptop); lekarz patrzy prosto w obiektyw
(konwencja kamerki). W UJ12-10…UJ12-13 Aga idzie i patrzy w PRAWO kadru (ku szybie). W POV (UJ12-11) Paweł po LEWEJ
(patrzy w prawo), rezydentka po PRAWEJ (patrzy w lewo).

**Barwa (każdy prompt):** chłodna, ciemnawa sala; ekrany jako główne źródło światła (zimny niebieskawy blask na twarzy
Agi), przez szybę jaśniejsze, chłodnobiałe światło korytarza; po rozłączeniu (od UJ12-09) sala ciemniejsza, światło
głównie od korytarza ([BEAT] L17). Rozbieżność z [NOTA] L24 („Warszawa teraźniejszość ciepła”) — RZ-05, decyzja
właściciela; referencje M13 są chłodne, więc trzymam chłodną.

## 2. Postacie (opis stroju z obrazów referencyjnych, nie ze scenariusza)

| Postać | Referencje | Wygląd do promptu |
|---|---|---|
| Aga (34) | `AGA_dzis34_glowny`, `_3_4_lewo` (patrzy w lewo; UJ12-01…-09), `_profil_prawo` (UJ12-13), `_tyl` (UJ12-10, koniec) | ciemnobrązowe proste włosy do brody (bob, grzywka na bok), biały fartuch lekarski rozpięty, pod nim koszulka w kolorze przygaszonego różu, granatowe spodnie, czarne buty; stetoskop (ciemne przewody) na szyi; identyfikator na smyczy przypięty do kieszeni — PUSTY, bez tekstu |
| Lekarz z Berlina (ok. 45) | `LEKARZ_BERLIN_45_glowny`, `_3_4_lewo` (wersja z fartuchem; `_v1_bez_fartucha` to wersja archiwalna) | krótkie potargane brązowe włosy z siwizną na skroniach, prostokątne okulary w ciemnych oprawkach, zmęczona twarz, czarna koszula z kołnierzykiem, na niej rozpięty biały fartuch; widoczny od piersi w górę |
| Paweł (38) | `PAWEL_38_glowny`, `_3_4_prawo` (patrzy w prawo) | krótkie potargane ciemnobrązowe włosy, kilkudniowy zarost, ciemnozielona (szałwiowa) bluza szpitalna z dekoltem w serek i krótkim rękawem, spodnie w tym samym kolorze ze sznurkiem, czarne buty |
| Rezydentka (28) | `REZYDENTKA_28_glowny`, `_3_4_lewo` (patrzy w lewo) | ciemne włosy upięte w niski kok, kilka luźnych kosmyków, JASNOMIĘTOWA (jaśniejsza niż u Pawła) bluza szpitalna z kieszonką, spodnie w tym samym kolorze, białe buty |
| Inni lekarze na ekranach | bez referencji | 4 małe kafelki na prawym ekranie ściennym, nieruchome, milczące, nieostre; nikt z nich nie ma krótkich ciemnych włosów i białego fartucha jak Aga (żeby nie powstała druga Aga) |

Głosy (Audio do promptu, tylko w ujęciach z mową): lekarz — pliki E01-S07-001/003/005; Aga — E01-S07-004 i wycięty
fragment z pliku S07-002 (sek. 5).

## 3. Ciągłość rekwizytów i drzwi (stan na początku i końcu każdego ujęcia)

| Rekwizyt | UJ12-01 | UJ12-02 | UJ12-03 | UJ12-04/05 | UJ12-06 | UJ12-07 | UJ12-08 | UJ12-09 | UJ12-10 | UJ12-11 | UJ12-12 | UJ12-13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Drzwi sali | zamknięte | (poza kadrem) | (poza kadrem) | (poza kadrem) | zamknięte | (poza kadrem) | (poza kadrem) | (poza kadrem) | zamknięte (lewa krawędź, jeśli w kadrze — ZALEŻNE OD S11-D3, A0.3 pkt 1) | — | — | zamknięte (jeśli w tle) |
| Ekrany ścienne | rozmowa: lewy = lekarz duży, prawy = 4 kafelki | — | blask na twarzy z lewej | — | rozmowa, wszyscy milczą | blask z lewej | — | 1,4–1,9 s gasną | ciemne | — | — | ciemne (w tle, nieostre) |
| Laptop | otwarty, ekranem do Agi, świeci | — | (poza kadrem) | — | otwarty, świeci | (poza kadrem) | — | widoczny w lewym dolnym rogu, tyłem pokrywy; 1,4 s ciemnieje; zostaje otwarty | otwarty, ciemny, na stole | — | — | — |
| Dłonie Agi | złożone na stole | — | złożone (poza kadrem) | — | złożone na stole | złożone (poza kadrem) | — | 0,6–1,4 PRAWA do touchpada, do 2,2 wraca na stół | 0–0,8 obie na podłokietnikach, potem wzdłuż ciała | (Aga poza kadrem) | 1,5–3,0 PRAWA unosi się i kładzie płasko na szybie | prawa na szybie (poza kadrem, prawa dolna krawędź) |
| Krzesło Agi | wsunięte, Aga siedzi | — | siedzi | — | siedzi | siedzi | — | siedzi | 0,8–1,8 odjeżdża ok. 0,5 m w tył i stoi tam do końca sekwencji | — | — | — |
| Stetoskop, identyfikator | na szyi / pusty | — | na szyi | — | na szyi | na szyi | — | na szyi | na szyi | — | (rękaw fartucha widoczny) | na szyi |
| Paweł i rezydentka (korytarz) | nie ma ich w oknie | — | korytarz rozmyty, bez ludzi | — | nie ma ich w oknie | korytarz rozmyty, bez ludzi | — | korytarz rozmyty, bez ludzi | stoją przy kontuarze, mali, w głębi | stoją przy kontuarze, rozmawiają | korytarz rozmyty, bez ludzi | — |

## 4. Karty ujęć

Oznaczenia: **czas klipu** = sekundy od początku generowanego klipu (z zapasem 1,5 s przed mową; zapas wycinany w
montażu). „Okno ust” = jedyny czas, gdy dana osoba porusza ustami; okna przepisane z `E01_ujecia_dopasowane_do_audio.md`
(sekcja UJ12_scena7), pauzy wewnątrz z pomiaru plików MP3. Każdy prompt zawiera: barwę z sek. 1, opis postaci z sek. 2,
oś akcji, „EXACTLY N people … each appears ONCE, nobody close to the camera”, „No cut inside the clip”, „the door is
closed” (gdy sala w kadrze), zakaz tekstu (identyfikator, zegar, ekrany bez napisów), muzyki i logo.

### UJ12-01 — sala, Aga czeka na rozmowie (bez mowy) — 4 s
- **Kadr:** plan ogólny sali z rogu południowo-zachodniego, kamera na wysokości oczu, na północ (`M13…glowny` po poprawce:
  drzwi zamknięte, rozmowa na ekranach). Kamera statyczna.
- **Start:** Aga siedzi przy wschodnim boku stołu (prawa połowa kadru), dłonie złożone na stole; widać ją z boku i
  trochę z tyłu, głowa zwrócona w głąb, ku ekranom (lewy profil). Lewy ekran: lekarz z Berlina duży, prawy: 4 małe
  kafelki. Laptop przed nią ekranem do niej (widać krawędź). Drzwi po lewej ZAMKNIĘTE. Za szybą jasny, PUSTY korytarz.
- **Sekunda po sekundzie:** 0–4,0 nikt się nie rusza; Aga oddycha spokojnie, raz mruga (ok. 2,5); twarze na ekranach
  nieruchome, usta zamknięte.
- **Koniec:** jak start.
- **Dźwięk:** cisza sali, odległe sygnały oddziału, bardzo cichy wysoki ton łącza; BEZ szumu wentylacji i bez buczenia
  (kontrola pasma < 200 Hz). Kroków brak.
- **NIGDY:** nikt nie wchodzi; drzwi się nie otwierają; na ekranach i zegarze brak tekstu i cyfr; nikt na korytarzu.
- **Kontrola:** jedna Aga w sali; kafelki nie „wychodzą” z ekranów.

### UJ12-02 — „Śmiertelność wynosi już…” (okno lekarza) — 11 s
- **Kadr:** pełnokadrowy obraz kamerki wideorozmowy: lekarz z Berlina en face, od piersi w górę, w centrum, patrzy w
  obiektyw; tło nieostre, ciemne wnętrze z lampą. Kamera statyczna (kamerka). W kadrze tylko on.
- **Referencje:** `LEKARZ_BERLIN_45_glowny`, `_3_4_lewo`; pierwsza klatka z Seedream (sek. 5) — ta sama dla UJ12-02,
  -04/05, -08. Głos: Audio 1 = E01-S07-001.
- **Start:** siedzi, patrzy w obiektyw, usta zamknięte.
- **Sekunda po sekundzie:** 0–1,0 nieruchomo, powieki ciężkie; 1,0–1,5 krótki wdech; 1,50–5,50 **mówi** „Śmiertelność
  wynosi już kilkadziesiąt procent wśród hospitalizowanych.” (brwi lekko ściągnięte przy „kilkadziesiąt”); 5,50–6,07
  pauza, usta zamknięte; 6,07–8,48 **mówi** „Samo leczenie objawowe nie daje efektów.”; 8,5–11,0 milknie, trzyma wzrok w
  obiektywie, wydech nosem.
- **Okno ust:** [NIEAKTUALNE — obowiązuje A0.3 pkt 7, ECHO-180] lekarz 1,50–8,48 (E01-S07-001, mowa netto 6,98 s; pauza w pliku 4,00–4,57 → w klipie 5,50–6,07).
- **Okno ust — aktualizacja ECHO-213, data 2026-12-09:** było 1,50–8,41 → jest **1,50–8,45** (`E01-S07-001.mp3`; montaż klipu 0,000–8,750 s; A0.4).
- **Koniec:** patrzy w obiektyw, usta zamknięte.
- **NIGDY:** brak ramienia/głowy kogokolwiek na pierwszym planie; brak napisów, nazwisk i paska interfejsu; nie zdejmuje
  okularów; dłonie poza kadrem.

### UJ12-03 — „Mechanizm?” (okno Agi) — 4 s
- **Kadr:** zbliżenie Agi (od piersi w górę), kamera po drugiej stronie stołu (zachodniej), na wysokości oczu; Aga w 3/4,
  patrzy w LEWO kadru (na ekrany i laptop); za nią szyba z jasnym, mocno rozmytym korytarzem (bez rozpoznawalnych ludzi).
  Zimny blask ekranów na twarzy od lewej. Kamera statyczna. Referencja: `AGA_dzis34_3_4_lewo` + kadr bazowy (sek. 5).
  Głos: Audio 1 = wycięty fragment S07-002.
- **Start:** siedzi prosto, dłonie złożone na stole (poza kadrem), patrzy w lewo.
- **Sekunda po sekundzie:** 0–1,3 patrzy na ekran, nieruchoma; 1,3–1,5 krótki wdech; 1,50–1,90 **mówi** „Mechanizm?”,
  brwi minimalnie w górę; 1,9–4,0 czeka, usta zaciśnięte, wzrok na ekranie.
- **Okno ust:** [NIEAKTUALNE — obowiązuje A0.3 pkt 7, ECHO-180] Aga 1,50–1,90 (E01-S07-002; „plik wspólny: okno z planu” — 0,4 s; „one short word, mouth moves only about
  0.4 s”). UWAGA: plik ma 7,75 s mowy w trzech fragmentach (0–4,58 / 4,98–6,03 / 6,62–7,75 s) — **do odsłuchu i wycięcia
  przez właściciela przed generowaniem**; jeśli wycięte słowo trwa dłużej niż 0,4 s, okno wydłużyć do realnej mowy.
- **Okno ust — aktualizacja ECHO-213, data 2026-12-09:** było 1,50–2,55 → jest **1,50–2,64** (`E01-S07-002_v2.mp3`; montaż klipu 1,042–2,958 s; A0.4).
- **Koniec:** jak start, usta zamknięte.
- **NIGDY:** nikt inny w kadrze, także w odbiciu szyby i w rozmytym korytarzu; nie wstaje; nie gestykuluje.

### UJ12-04/05 — „Chromosom Y… Nikt nie ewoluuje z taką precyzją.” (okno lekarza) — 15 s (jeden klip zamiast dwóch)
- **Kadr:** jak UJ12-02 (ta sama pierwsza klatka z Seedream), lecz CIAŚNIEJ: zbliżenie, od ramion w górę (inna wielkość
  planu niż UJ12-02 i UJ12-08). Kamera statyczna. Głos: Audio 1 = E01-S07-003.
- **Start:** patrzy w obiektyw, usta zamknięte.
- **Sekunda po sekundzie:** 0–1,2 nieruchomo; 1,2–1,5 wdech; 1,50–2,67 **mówi** „Chromosom Y.” (brwi lekko w górę);
  2,67–3,26 pauza, usta zamknięte; 3,26–9,32 **mówi** precyzyjnie, równo „Wirus rozpoznaje specyficzną sekwencję na
  ramieniu krótkim i uruchamia kaskadę w komórkach odpornościowych.” (krótka pauza 6,66–6,88; raz mrugnie ok. 5,0);
  9,32–9,92 pauza: minimalnie pochyla się ku obiektywowi, wzrok prosto w kamerę; 9,92–11,55 **mówi** „To nie jest mutacja
  naturalna.”; 11,55–11,92 pauza; 11,92–13,92 **mówi** „Nikt nie ewoluuje z taką precyzją.” (brwi ściągnięte na „Nikt”,
  ostatnie słowa ciszej); 13,92–15,0 cisza na łączu: usta zamknięte, szczęka napięta, wzrok nie schodzi z obiektywu.
- **Okno ust:** [NIEAKTUALNE — obowiązuje A0.3 pkt 7, ECHO-180] lekarz 1,50–13,92 (E01-S07-003, mowa netto 12,42 s). Plik dopasowania podawał dla dwóch klipów: UJ12-04
  1,50–10,00 („ciąg dalej”) i UJ12-05 1,00–4,92 (razem 8,50 + 3,92 = 12,42 s) — po złączeniu jedno okno. Granica zdań
  (koniec K03a / początek K03b) zmierzona w pliku: pauza 7,82–8,42 s → w klipie 9,32–9,92 s.
- **Okno ust — aktualizacja ECHO-213, data 2026-12-09:** było 1,50–13,80 → jest **1,50–13,92** (`E01-S07-003.mp3`; montaż klipu 1,042–15,000 s; A0.4).
- **Koniec:** patrzy w obiektyw, milczy.
- **NIGDY:** cięcie w środku; zmiana planu lub najazd; dłonie w kadrze; tekst/interfejs.

### UJ12-06 — cisza na połączeniu (bez mowy) — 4 s
- **Kadr:** plan ogólny sali z tego samego rogu co UJ12-01, ale z WYŻSZEGO punktu (z góry, ok. 2,3 m), inny kąt niż
  UJ12-01 (§11). Kamera statyczna. Referencja: `M13…glowny` po poprawce.
- **Start:** jak koniec UJ12-01: Aga siedzi bez ruchu, dłonie złożone; ekrany: lekarz duży po lewej, 4 kafelki po prawej,
  wszyscy milczą. Drzwi zamknięte. Korytarz pusty.
- **Sekunda po sekundzie:** 0–4,0 zawieszony oddech: nikt się nie rusza, nikt nie mówi; jedyny ruch to płytki oddech Agi.
- **Dźwięk:** cisza łącza (bez głosów), cichy ton łącza, odległy oddział; bez szumu.
- **Koniec:** jak start.
- **NIGDY:** nikt na ekranach nie porusza ustami; nikt nie wchodzi; brak tekstu.

### UJ12-07 — „Ktoś to zaprojektował.” (okno Agi, bardzo cicho) — 5 s
- **Kadr:** zbliżenie Agi CIAŚNIEJ niż UJ12-03 (twarz od podbródka do czoła), ten sam kierunek: 3/4, patrzy w LEWO; za nią
  rozmyte jasne światło korytarza. Kamera statyczna. Referencja: `AGA_dzis34_3_4_lewo` + kadr bazowy. Głos: Audio 1 =
  E01-S07-004.
- **Start:** patrzy na ekran, usta zamknięte.
- **Sekunda po sekundzie:** 0–1,2 nieruchomo, wzrok „przez” ekran; 1,2–1,5 cichy wdech; 1,50–3,15 **mówi** prawie
  szeptem, do siebie, usta ledwo się poruszają, brwi lekko ściągnięte; 3,2–5,0 cichy wydech, usta zamknięte, wzrok bez
  ruchu.
- **Okno ust:** [NIEAKTUALNE — obowiązuje A0.3 pkt 7, ECHO-180] Aga 1,50–3,15 (E01-S07-004, mowa netto 1,65 s; „one short whispered line, mouth moves only about 1.65 s”).
- **Okno ust — aktualizacja ECHO-213, data 2026-12-09:** było 1,50–2,89 → jest **1,50–3,03** (`E01-S07-004.mp3`; montaż klipu 0,000–3,333 s; A0.4).
- **Koniec:** nieruchoma, usta zamknięte.
- **NIGDY:** łzy, drżenie ust, gest; nikt w odbiciu ani w tle.

### UJ12-08 — „Mechanizm wyklucza ewolucję naturalną…” (okno lekarza) — 10 s
- **Kadr:** obraz kamerki jak UJ12-02 (plan od piersi, ta sama pierwsza klatka); różnica względem UJ12-04/05 = szerszy
  plan. Kamera statyczna. Głos: Audio 1 = E01-S07-005.
- **Start:** patrzy w obiektyw, usta zamknięte („po krótkim zatrzymaniu”, [BEAT] L78).
- **Sekunda po sekundzie:** 0–1,5 zatrzymanie, wzrok w obiektywie, nieruchomo; 1,50–4,12 **mówi** urzędowo „Mechanizm
  wyklucza ewolucję naturalną.”; 4,12–4,66 pauza; 4,66–6,94 **mówi** „WHO i Interpol prowadzą śledztwo.” (lekko przymyka
  powieki przy „Interpol”); 6,94–10,0 milknie, patrzy w obiektyw, raz mruga ok. 8,0.
- **Okno ust:** [NIEAKTUALNE — obowiązuje A0.3 pkt 7, ECHO-180] lekarz 1,50–6,94 (E01-S07-005, mowa netto 5,44 s; pauza w pliku 2,62–3,16 → w klipie 4,12–4,66).
- **Okno ust — aktualizacja ECHO-213, data 2026-12-09:** było 1,50–6,91 → jest **1,50–6,92** (`E01-S07-005_v2.mp3`; montaż klipu 0,833–10,000 s; A0.4).
- **Koniec:** patrzy w obiektyw, milczy (koniec klipu przycinany w montażu na cięcie do UJ12-09).
- **NIGDY:** napisy, logo WHO/Interpolu, flagi; nikt drugi w kadrze.

### UJ12-09 — kiwa głową, rozłącza, siedzi bez ruchu (bez mowy) — 4 s
- **Kadr:** plan średni zbliżony Agi (od pasa w górę), kamera po drugiej stronie stołu jak UJ12-03, ale szerzej: widać
  blat i TYŁ pokrywy laptopa przy lewej dolnej krawędzi kadru. Aga 3/4, patrzy w lewo (na laptop/ekrany). Kamera statyczna.
  Referencja: `AGA_dzis34_3_4_lewo` + kadr bazowy.
- **Start:** siedzi, dłonie złożone na stole, blask ekranów na twarzy od lewej.
- **Sekunda po sekundzie:** 0–0,6 minimalnie kiwa głową raz; 0,6–1,4 PRAWA dłoń odrywa się od lewej i przesuwa po blacie
  do touchpada laptopa; 1,4 jedno kliknięcie palcem wskazującym; 1,4–1,9 zimny blask na jej twarzy od lewej gaśnie (ekrany
  wygaszone), twarz oświetla już tylko chłodne światło korytarza zza pleców; 1,9–2,2 prawa dłoń wraca na stół, kładzie się
  na lewej; 2,2–4,0 siedzi bez ruchu, wzrok w ciemny ekran, wstrzymany oddech, ok. 3,3 powolny cichy wydech.
- **Dźwięk:** klik touchpada na zmierzonej klatce (ok. 1,4 s); ton łącza urywa się na tej samej klatce; potem cisza sali.
- **Koniec:** siedzi, dłonie złożone, laptop otwarty i ciemny; sala ciemniejsza.
- **NIGDY:** nie zamyka laptopa (Q-05 A); nie mówi; laptop nie przesuwa się i nie znika; ręka nie przechodzi przez pokrywę.

### UJ12-10 — wstaje i idzie do szyby (bez mowy) — 6 s (zamiast 4) — TRYB KLATEK
- **Kadr:** plan średni ogólny z zachodniej strony sali (zza stołu), na wschód, na przeszkloną ścianę (`M13…widok_E` po
  poprawce: drzwi zamknięte, ekrany ciemne). Aga na wprost, za stołem, plecami do szyby; za szybą jasny korytarz. Kamera
  STATYCZNA (rejestr S2-L).
- **Metoda:** pierwsza klatka (Seedream): Aga siedzi przy wschodnim boku stołu twarzą do kamery, laptop otwarty i ciemny,
  przerwa ok. 1 m między jej krzesłem a sąsiednim po prawej stronie kadru (południe), w głębi korytarza przy kontuarze
  dwie MAŁE postacie: Paweł (zielony) i rezydentka (miętowa); ostatnia klatka (Seedream): Aga stoi plecami do kamery ok.
  0,3 m przed szybą, na prawo w kadrze od swojego odsuniętego krzesła, ręce wzdłuż ciała; krzesło odsunięte ok. 0,5 m w
  tył, nie dotyka szyby. Obie klatki do akceptacji właściciela przed wideo.
- **Sekunda po sekundzie:** 0–0,8 kładzie obie dłonie na podłokietnikach; 0,8–1,8 wstaje, łydkami odpycha krzesło —
  odjeżdża ok. 0,5 m w tył i zatrzymuje się; 1,8–2,6 robi krok w swoją LEWĄ stronę (w prawo kadru) w wolną przerwę obok
  krzesła; 2,6–3,2 obraca się przez prawe ramię plecami do kamery, twarzą do szyby; 3,2–5,0 dwa spokojne kroki (nie
  biegnie) po wolnym pasie podłogi do szyby, obok krzesła; 5,0–6,0 stoi ok. 0,3 m przed szybą, ręce wzdłuż ciała, patrzy
  w korytarz. Postacie w korytarzu cały czas stoją w miejscu przy kontuarze (Paweł lekko gestykuluje).
- **Dźwięk:** krzesło na kółkach (ok. 0,8–1,8, z klatek); kroków NIE dodajemy (spokojny chód); tło bez buczenia.
- **Koniec:** = ostatnia klatka.
- **NIGDY:** nikt nie przechodzi przez stół, krzesło ani szybę; krzesło nie znika i nie przenika przez stół; Aga nie
  obchodzi stołu; postacie z korytarza nie podchodzą do szyby; drzwi zamknięte; EXACTLY THREE people (Aga w sali, dwie
  małe postacie za szybą), each appears ONCE.
- **Kontrola:** cały klip co 0,25 s w pełnej rozdzielczości + wycinek na stopy Agi i kółka krzesła (rejestr S2-L v2).

### UJ12-11 — POV przez szybę: Paweł rozmawia z rezydentką (bez mowy w ścieżce) — 5 s
- **Kadr:** POV Agi: kamera na wysokości jej oczu, ok. 0,3 m od szyby, na wschód, przez szybę na jasny korytarz (widok
  przygotowany z `M13…widok_E`, sek. 5). Szyba ledwo widoczna: tylko odbicia lamp sufitowych. Paweł w LEWEJ połowie kadru,
  3/4, patrzy w prawo; rezydentka w PRAWEJ połowie, 3/4, patrzy w lewo; stoją ok. 1 m od siebie przy kontuarze, ok. 4–5 m
  za szybą, widoczni od stóp do głów (ok. połowa wysokości kadru). Kamera statyczna. Referencje: `PAWEL_38_glowny`,
  `_3_4_prawo`, `REZYDENTKA_28_glowny`, `_3_4_lewo`.
- **Start:** stoją naprzeciw siebie, Paweł z rękami na wysokości piersi.
- **Sekunda po sekundzie:** 0–5,0 Paweł mówi do niej żywo (usta się ruszają, dźwięku brak), gestykuluje obiema dłońmi —
  „rysuje” coś w powietrzu na wysokości piersi, tłumaczy; uniesione brwi, zaangażowanie; rezydentka słucha, usta
  zamknięte, kiwa głową ok. 1,5 i ok. 3,5. Oboje stoją w miejscu.
- **Dźwięk:** przytłumione odgłosy korytarza przez szybę; rozmowa niesłyszalna; bez śmiechu (Q-09 A); bez buczenia.
- **Koniec:** jak start, Paweł w trakcie gestu.
- **NIGDY:** odbicie twarzy lub sylwetki Agi w szybie; ktokolwiek trzeci; Paweł patrzy w kamerę; ktoś podchodzi do szyby;
  napisy na drzwiach i tablicach; EXACTLY TWO people, each appears ONCE.

### UJ12-12 — dłoń na szybie (insert, bez mowy) — 5 s
- **Kadr:** detal: kamera w sali, przy szybie, na wysokości ramienia, od POŁUDNIA (z prawej strony Agi), patrzy wzdłuż
  szyby lekko na nią; tafla szkła wypełnia kadr, za nią korytarz mocno rozmyty, BEZ ludzi. Kamera statyczna.
- **Start:** sama szyba i rozmyte światła korytarza; dłoni nie ma w kadrze (Aga stoi przy szybie, ręce wzdłuż ciała).
- **Sekunda po sekundzie:** 0–1,5 nic się nie dzieje; 1,5–2,6 od dolnej krawędzi wchodzi w kadr PRAWA dłoń Agi (widać
  mankiet białego fartucha), unosi się powoli; 2,6–3,0 kładzie się płasko na szybie, palce lekko rozstawione; 3,0–5,0
  nieruchoma, opuszki lekko bieleją od nacisku.
- **Dźwięk:** ledwo słyszalny dotyk dłoni o szkło (ok. 2,8, z klatek); przytłumiony oddział.
- **Koniec:** prawa dłoń płasko na szybie.
- **NIGDY:** druga dłoń; dłoń przenika przez szkło; twarz lub sylwetka w odbiciu; ludzie w korytarzu; pierścionki i
  napisy.

### UJ12-13 — twarz Agi przy szybie (bez mowy, koniec sekwencji) — 6 s
- **Kadr:** zbliżenie Agi w PROFILU, patrzy w PRAWO kadru (ku szybie), kamera od południa w sali, na wysokości oczu;
  chłodne światło korytarza z prawej na twarzy; za nią ciemna sala (ciemne ekrany ścienne, nieostre). Prawa ręka uniesiona
  do szyby wychodzi z kadru przy prawej dolnej krawędzi (dłoń poza kadrem). Kamera statyczna. Referencja:
  `AGA_dzis34_profil_prawo`, tło: wariant M13 z wygaszonymi ekranami (sek. 5).
- **Start:** stoi przy szybie, prawa dłoń na szybie (poza kadrem), usta zamknięte.
- **Sekunda po sekundzie:** 0–1,5 skupienie lekarki: wzrok utkwiony w korytarz (w Pawła poza kadrem), brwi lekko
  ściągnięte, oddech równy; 1,5–3,0 oczy ledwo się przesuwają, jakby czytała (myśl „Chromosom Y. Selektywna sekwencja.
  Kaskada odpornościowa.” — NIEWYPOWIEDZIANA, Q-06 A); 3,0–4,5 szczęka minimalnie napięta, mały przełyk; 4,5–6,0 twarz
  wraca do chłodu, kadr trzyma się do końca.
- **Okno ust:** brak — usta zamknięte cały klip.
- **Dźwięk:** przytłumiony oddział; cisza do cięcia na Scenę 8 (CUT TO, PT12-D).
- **Koniec:** profil Agi przy szybie, nieruchoma.
- **NIGDY:** łzy, drżenie ust, porusza ustami; nikt w tle; dłoń nie „odpada” od szyby.

## 5. Przygotowanie przed generowaniem (tanie kroki, do zgody właściciela)

1. **Poprawa `M13…glowny`** (Seedream, ok. 0,04 USD): drzwi ZAMKNIĘTE; na lewym ekranie ściennym lekarz z Berlina (z
   `LEKARZ_BERLIN_45_glowny`), na prawym 4 małe kafelki z nieostrymi twarzami lekarzy; zero tekstu i interfejsu; zegar bez
   cyfr do odczytu; reszta bez zmian. Dla UJ12-01, -06.
2. **Wariant „ekrany wygaszone”** (Seedream z obrazu z pkt 1, ok. 0,04 USD): ekrany ciemne, sala ciemniejsza. Dla tła
   UJ12-13 i klatek UJ12-10.
3. **Klatki do trybu klatek UJ12-10** (2 obrazy na bazie `M13…widok_E` z zamkniętymi drzwiami, ok. 0,04 USD każdy):
   pierwsza i ostatnia wg karty; sprawdzić przerwę ok. 1 m przy krześle Agi i wolny pas przy szybie.
4. **Pierwsza klatka kamerki lekarza** (Seedream z `LEKARZ_BERLIN_45_glowny`, ok. 0,04 USD): en face, od piersi, tło
   neutralne nieostre, bez tekstu — jedna dla UJ12-02, -04/05, -08 (ciągłość tła i światła).
5. **Widok POV przez szybę** (Seedream z `M13…widok_E`, przybliżenie okna, wieczór, ok. 0,04 USD): korytarz z kontuarem,
   bez ludzi (ludzi dodaje prompt). Dla UJ12-11 i jako tło UJ12-12.
6. **Kadr bazowy zbliżenia Agi przez stół** (Seedream z `AGA_dzis34_3_4_lewo` + M13, ok. 0,04 USD, opcjonalny): Aga
   siedzi, za nią rozmyty jasny korytarz, blask ekranu od lewej. Dla UJ12-03, -07, -09.
7. **Odsłuch i wycięcie E01-S07-002 „Mechanizm?”** (bez kosztu): plik wspólny z „historii właściciela”, 7,75 s mowy w
   trzech fragmentach (0–4,58 / 4,98–6,03 / 6,62–7,75 s) dla jednego słowa — właściciel wskazuje fragment, wycinamy;
   potem okno UJ12-03 dostosować do mowy netto wyciętego słowa.
8. **Decyzje właściciela (krótko):** (a) lekarz jako pełny kadr kamerki, ramka ekranu tylko w montażu — tak/nie;
   (b) rozmowa na ekranach ściennych + laptop (wg referencji M13) zamiast samego laptopa; (c) Q-05 A — rozłącza
   kliknięciem, laptop zostaje otwarty; (d) Q-09 A — Paweł bez śmiechu; Q-06 A — Z08 niewypowiedziane; Q-08 A — kadr
   lekarza przy K05; (e) głos lekarza bez pogłosu łącza; (f) barwa chłodna (RZ-05); (g) tło gabinetu lekarza neutralne
   (brak referencji miejsca Berlin).

Brakujące referencje: miejsce lekarza z Berlina (brak `Mnn` — pkt 4 zastępuje); spójne widoki M13 z innych stron (N/S/W
nie są widokami z przeciwnych stron — pkt 1–3, 6); korytarz za szybą wieczorem (M06 jest dzienny i inny — pkt 5).
Referencje postaci komplet: Aga, lekarz, Paweł, rezydentka.

## 6. Długości i koszt (Seedance 2.5 Flash 480p, ok. 0,0675 USD/s)

| Ujęcie | Generować (s) | Koszt (USD) |
|---|---|---|
| UJ12-01 | 4 | 0,27 |
| UJ12-02 | 11 | 0,74 |
| UJ12-03 | 4 | 0,27 |
| UJ12-04/05 | 15 | 1,01 |
| UJ12-06 | 4 | 0,27 |
| UJ12-07 | 5 | 0,34 |
| UJ12-08 | 10 | 0,68 |
| UJ12-09 | 4 | 0,27 |
| UJ12-10 | 6 | 0,41 |
| UJ12-11 | 5 | 0,34 |
| UJ12-12 | 5 | 0,34 |
| UJ12-13 | 6 | 0,41 |
| **Razem wideo** | **79 s** | **ok. 5,33 USD** (79 × 0,0675; suma zaokrągleń wierszy 5,35) |
| Obrazy przygotowawcze (sek. 5) | 6–7 obrazów | ok. 0,24–0,28 USD |

**Długość montażu (aktualizacja ECHO-213, data 2026-12-09):** było — nie podana → jest **71,125 s** (≈ 71,1 s) wg `E01_SCENA11_dialog_os_v2.json` = długość `E01_SCENA11_dialog_v2.flac`; generowanie bez zmian 79 s. In–out każdego klipu: A0.4.

Dla porównania plik dopasowania: UJ12-04 (10 s) + UJ12-05 (9 s) = 19 s; złączenie oszczędza 4 s (ok. 0,27 USD). UJ12-10
wydłużone z 4 do 6 s (+0,14 USD). Generowanie: po jednym ujęciu, każde pokazane osobno (§11), tylko na wyraźne polecenie
z kwotą.

## 7. Kontrola każdego wygenerowanego ujęcia (zanim pokażę właścicielowi)

1. Cały klip od 0 s w pełnej rozdzielczości, co 0,25 s; przy wstawaniu i chodzie (UJ12-10) dodatkowo 10 kl./s na wycinku
   stóp i kółek krzesła.
2. Stopy zawsze na podłodze; sylwetka nie nachodzi na stół, krzesła, szybę; dłoń w UJ12-12 nie przenika przez szkło.
3. Liczba osób = tyle, ile w karcie; nikt nie jest zdublowany (także w odbiciach szyby i na ekranach); strony kadru zgodne z
   osią (Aga patrzy w lewo przy stole, w prawo przy szybie; Paweł z lewej, rezydentka z prawej).
4. Drzwi sali zamknięte w każdym kadrze, w którym są widoczne; ekrany: rozmowa do UJ12-09 (1,4 s), potem ciemne.
5. Usta: pomiar na wycinku ust co 0,1 s (lekarz, Aga); plik audio przesuwany do ruchu ust (bez ponownego generowania);
   słuchający i milczący — usta zamknięte (kafelki, rezydentka, Aga w UJ12-13).
6. Rekwizyty zgodne z tabelą w sek. 3 na początku i na końcu klipu (laptop otwarty, krzesło odsunięte od UJ12-10,
   stetoskop, pusty identyfikator, prawa dłoń na szybie).
7. Brak tekstu w obrazie (ekrany, identyfikator, zegar, korytarz).
8. Po miksie: strumień audio i poziom > -60 dB; tło bez buczenia (pasmo < 200 Hz); głos lekarza bez dodanego pogłosu.
