# E01 — Scena 15 „Statek widmo” (Bałtyk, gazowiec LNG, świt): karty ujęć z rozpisaniem sekunda po sekundzie

Polecenie właściciela (2026-12-06): „tak dokładnie musisz opisywać wszystkie sceny na podstawie obecnych błędów […] sekundę po
sekundzie, co się ma dziać, co ktoś ma robić, jak ma otwierać, jak ma przechodzić, skąd ma wchodzić”.

Podstawa: plan `docs/produkcja/ujecia/UJ23_scena15.md` (sek. 2, 3A–3G, 4.3, 5, 6, 7; kolejność i zdarzenia Z01–Z24 ze
SCEN L1226–L1263), rejestr błędów `INSTRUKCJA_unikanie_bledow_generowania_wideo.md` (§0, §3, §9, §10, §11, §12, §14 i
dodatki ECHO-103 aż do S2-L v3), wzór `KARTY_UJEC_P1.md`; pomocniczo `docs/produkcja/pakiet/A07_biblia_dzwieku.md`
(KD-17…KD-19, CS-18, CS-19) i `A01_biblia_serialu.md` (TE-24, KB-25). Referencje obejrzane na planszach
`/tmp/claude-0/plansze/UJ23_scena15_M24.jpg` i `…_M24_detale.jpg`. Ten plik niczego nie generuje i nic nie kosztuje.

**Mowa:** w sekwencji nie ma ani jednej kwestii (plan sek. 2.3). W `E01_ujecia_dopasowane_do_audio.md` nie ma sekcji
„## UJ23_scena15”, a w `docs/produkcja/audio/E01_czasy_realne.json` nie ma żadnego wpisu ze sceną 15 — sprawdzone. Dlatego
w żadnym ujęciu nie ma okna ust; jedyni ludzie w kadrze (UJ23-03) są martwi i nieruchomi.

## A0. Przegląd po produkcji scen 0–6 i wstawki T−10 (ZERO-E01-UJECIA-014, 2026-12-07)

**Sekwencja w filmie:** **scena 19 — Statek widmo** (dawna scena 15, UJ23, T+8) (`docs/produkcja/NUMERACJA_SCEN_E01.md`).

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
- **Napis czasu:** jeśli scena ma napis, to w formacie „T+8” (litera T, znak plus, liczba; bez „dni”) [N7 oceny], na początku sceny, w montażu [decyzja właściciela 2026-12-06 w `DECYZJE_karty_ujec.md`; scenariusz E01 L89–90; B-151]. Scenariusz ma ten nagłówek na początku sceny, więc napis jest częścią kanonu (nota produkcyjna scenariusza, ECHO-107).

### A0.2 Zmiany i ryzyka właściwe tej karcie

- **Muzyka:** scena 19 była wyjątkiem ciszy (Q18 B), potem „muzyka do wszystkich scen” — wyjątek do rozstrzygnięcia przy produkcji [ECHO-171, ECHO-174].
- Brak kwestii mówionych; inscenizacja, kadry i koszty — przejrzano, bez zmian poza A0.1.

## 0. Co zmieniam względem planu UJ23 (i dlaczego — z rejestru błędów)

| Plan UJ23 | Zmiana | Błąd z rejestru, który to wymusza |
|---|---|---|
| UJ23-01 „otwarte morze”; referencja `M24…glowny` ma na LEWYM horyzoncie skaliste wybrzeże i wysepkę z latarnią | przed wideo poprawić referencję (Seedream): horyzont pusty, bez lądu i latarni; ląd pojawia się dopiero w UJ23-07, po prawej (kierunek dziobu) | §10: niechciany element referencji pojawia się w wideo mimo zakazu w prompcie; ECHO-103: treść referencji niezgodna z miejscem akcji |
| — (`M24…widok_W`) | widoku NIE używamy: kadłub na pierwszym planie i dalsza część statku wyglądają jak dwa zachodzące na siebie kadłuby | §12 pkt 3: najpierw sprawdzić, czy referencja nie ma elementów, których nie chcemy w wideo |
| UJ23-01 „z góry” | wysoki plan lotniczy pod kątem ok. 35° w dół, jak `glowny` (nie rzut pionowy); kamera bardzo wolno płynie równolegle, statek stale na środku kadru | §3: model trzyma się referencji, słowny opis kamery jest słaby; rzut pionowy wymagałby nowej referencji (decyzja właściciela, sek. 5 pkt 9) |
| UJ23-02 prompt planu: flaga, „then the frame holds on the empty glazed bridge” (dwa kadry w jednym klipie) | jeden kadr statyczny, w którym od pierwszej klatki są i mostek (środek), i flaga (prawa część) | S2-H: zmiana planu/kadru w jednym klipie = przenikanie lub skok |
| UJ23-02, -03, -04: trzy kolejne plany średnie, „kamera nieruchoma” | różne kąty: -02 z pokładu dziobowego lekko z dołu na front nadbudówki; -03 z boku na wysokości oczu siedzącego, przez szerokość pokładu; -04 żabia perspektywa w górę masztu | §11: nie więcej niż dwa kolejne ujęcia z tego samego planu i kąta |
| UJ23-03 „co najmniej dwóch” mężczyzn, kaski „obok głów” | DOKŁADNIE trzech: dwóch leży pod ścianą nadbudówki (lewa część kadru), jeden siedzi osunięty przy relingu (prawa część); DOKŁADNIE trzy kaski, każdy przy głowie swojego człowieka; pierwsza klatka z Seedream do akceptacji (przy okazji tani test filtrów treści, AN3 Q20) | S2-I: generator dubluje osoby, gdy liczba nie jest podana; ECHO-103: rekwizyty znikają/pojawiają się; §10: klatka startowa dziedziczy błąd — więc najpierw akceptacja obrazu |
| UJ23-03 „mewa siada mu na ramieniu, po chwili odlatuje” (bez kierunku i czasu) | DOKŁADNIE jedna mewa: wlatuje z prawej znad relingu (4,5–6,0 s), siada na jego LEWYM ramieniu (bliższym kamery), siedzi 6,0–11,5 s, odlatuje w prawo nad relingiem i znika za prawą krawędzią do 13,0 s | §14 / ECHO-103: każdy ruch z czasem od–do i kierunkiem, przy wyjściu „dokąd”; ECHO-101: sekunda zdarzenia |
| UJ23-04 „lina uderza o maszt — raz, drugi” | uderzenia w 3,5 s i 6,0 s; po drugim lina PRZYLEGA do masztu i już się nie odrywa; dwa efekty dźwiękowe na zmierzone klatki | S2-A: dźwięk bez widocznego ruchu nie ma na co trafić; ECHO-103: efekty przesuwać do klatek |
| UJ23-06 tekst `SWINOUJSCIE -- GAZOPORT` i „pełzną współrzędne” w generatorze | ekran w obrazie BEZ liter i cyfr (tylko linia kursu i ikona statku albo pusty ekran); nazwa portu i współrzędne jako grafika montażowa na nieruchomym ekranie; wariant domyślny: nieruchomy obraz Seedream + grafika, bez klipu | AN3 R-45 / §12: generator psuje i dopisuje napisy; A01 KB-25: nazwa portu w [GRAF]; nakładka wymaga ekranu, który się nie porusza |
| UJ23-07 „gazowiec wychodzi z kadru” (bez opisu, jak) | TRYB KLATEK: pierwsza klatka — statek w prawej połowie, dziób przy prawej krawędzi, wycelowany w kreskę lądu; ostatnia — puste morze, ląd i światła terminalu po prawej; statek wyjeżdża PRAWĄ krawędzią kadru do 8,0 s, nie blednie i nie znika w miejscu, nie skręca | ECHO-096: znikanie w ostatniej klatce; ECHO-098: pojazd skręca; S2-L v2: tryb pierwsza + ostatnia klatka, gdy generator ma nie wymyślać układu |
| A07 KD-17 / KD-18: tło „deep distant engine rumble”, „a very low hum” | bez silnika i bez buczenia; tło = woda, wiatr, metal (plan Q-07 A, SCEN L1230 „Tylko morze, wiatr i metal”) | rejestr S2: tło z ElevenLabs z buczeniem w paśmie < 200 Hz — właściciel: „szum” |
| `T PLUS 8`, `KONIEC ODCINKA 1`, nazwa statku, bandera | w obrazie zero tekstu: bez nazwy na kadłubie i rufie, bez numerów, bez godła na fladze; ewentualne napisy tylko w montażu (Q-10 otwarte) | AN3 R-45; ECHO-103: flagi i napisy muszą pasować do miejsca — lepiej ich nie mieć |
| UJ23-08 czerń | tylko montaż (bez generatora), jak w planie 3G | — |

## 1. Geografia miejsca (z obrazów referencyjnych `M24_BALTYK_GAZOWIEC_LNG_*`)

**Statek (z `glowny`, `widok_S`, `widok_E`).** Ogromny gazowiec: CIEMNY (czarny) kadłub z czerwonawym pasem przy linii
wody; na pokładzie CZTERY białe kuliste kopuły zbiorników w jednym rzędzie, nad nimi wzdłuż statku stalowa estakada z rurami
i balustradami; pokład zielony (szarozielona farba), wzdłuż obu burt reling; na dziobie biały maszt dziobowy. Na RUFIE biała
nadbudówka (kilka pięter) z oszklonym mostkiem na górze, okna mostka patrzą do przodu, na kopuły; na dachu mostka maszt
sygnałowy z radarem (biała kopułka) i komin z trzema czarnymi wylotami; przy burcie nadbudówki pomarańczowa łódź ratunkowa.
Drzwi nadbudówki: na referencjach nieczytelne (BRAK DANYCH) — w każdym kadrze, gdzie wypadną, są ZAMKNIĘTE i nikt przez nie
nie wychodzi.

**Morze i światło (z `glowny`).** Płaska, ciemnoszara, stalowa woda z drobną falą; nisko nad wodą pasma mgły; świt: niskie
słońce przy lewym horyzoncie za warstwą chmur, różowo-złote pasmo nieba, reszta nieba szaroniebieska. Na lewym horyzoncie
`glowny` (a także `widok_N/E/S`) — skaliste wybrzeże i wysepka z latarnią: **do usunięcia** dla UJ23-01 (sek. 5 pkt 1).
`widok_W` — nie używać (podwójny kadłub).

**Pokład pod nadbudówką (UJ23-03) — brak referencji.** Do przygotowania (sek. 5 pkt 4): odcinek pokładu tuż przed frontem
nadbudówki, między nadbudówką a pierwszą kopułą; zielony pokład, z lewej biała stalowa ściana nadbudówki, z prawej reling
burty, za relingiem morze i mgła; pokład wolny od rur na odcinku ok. 6 m. **Mostek wewnątrz (UJ23-05, -06) — brak
referencji** (sek. 5 pkt 6–7). **Maszt sygnałowy z flagą (UJ23-02, -04) — na referencjach mały i bez flagi** (sek. 5 pkt 2–3).

**Oś akcji (kierunek płynięcia):** statek płynie zawsze od LEWEJ ku PRAWEJ stronie kadru (na `glowny` dziób w prawo i lekko
ku kamerze); rufa i nadbudówka po lewej, dziób po prawej. Kreska lądu i światła terminalu — tylko po PRAWEJ, przed dziobem
(UJ23-07). Na pokładzie (UJ23-03) ta sama oś: nadbudówka (rufa) po LEWEJ, w stronę dziobu = w prawo. Wiatr (pozorny, od
dziobu): flaga i luźne końce lin odchylają się w LEWO kadru (UJ23-02, -04).

**Barwa:** chłodna, stalowo-szara, przygaszona; jedyne ciepłe akcenty: blade różowe pasmo świtu przy horyzoncie, czerwona
lampka (UJ23-05) i dalekie żółtawe światła terminalu (UJ23-07) — każdy prompt. Bez słońca w kadrach na pokładzie (słońce
tylko w planach ogólnych, nisko, za chmurą).

## 2. Postacie i istoty w kadrze (wygląd do promptu)

W sekwencji nie ma postaci z imienia i nie ma żadnej referencji postaci (`media/referencje/postacie/` — brak załogi,
marynarzy, mewy). Wygląd poniżej to inscenizacja do zatwierdzenia na pierwszej klatce UJ23-03 (sek. 5 pkt 5).

| Kto | Referencje | Wygląd do promptu |
|---|---|---|
| Martwy marynarz 1 (UJ23-03) | brak — pierwsza klatka Seedream | dorosły mężczyzna, ciemnogranatowy roboczy kombinezon (ZAŁOŻENIE), ciężkie robocze buty; leży na boku tyłem do kamery, równolegle do ściany nadbudówki, głowa w stronę prawej krawędzi kadru; twarzy NIE widać; biały kask leży na pokładzie przy głowie |
| Martwy marynarz 2 (UJ23-03) | brak | jak 1, leży na brzuchu, twarz zwrócona do pokładu, ok. 1 m dalej od kamery niż marynarz 1, w cieniu nadbudówki; biały kask przy głowie, przewrócony na bok |
| Martwy marynarz 3 — „osunięty przy relingu” (UJ23-03) | brak | jak 1; siedzi na pokładzie oparty plecami o słupek relingu, nogi wyciągnięte w lewo, głowa opadła na pierś i lekko na bok „jakby przysnął”, oczy zamknięte, twarz w cieniu daszku włosów; ręce na udach; biały kask leży przy jego prawym biodrze |
| Mewa (UJ23-03) | brak | jedna mewa srebrzysta: biała głowa i pierś, jasnoszare skrzydła z czarnymi końcami, żółty dziób |
| Wszyscy | — | BEZ krwi, ran, rozkładu, bez widocznych twarzy z bliska (plan 3F, Q-05 A); zero ruchu ciał: bez oddechu, mrugania, drgania |

## 3. Ciągłość rekwizytów, elementów statku i drzwi (stan na początku i końcu każdego ujęcia)

| Element | UJ23-01 | UJ23-02 | UJ23-03 | UJ23-04 | UJ23-05 | UJ23-06 | UJ23-07 | UJ23-08 |
|---|---|---|---|---|---|---|---|---|
| Statek (kierunek) | płynie w prawo, na środku kadru od 0 do 12 s | — (jesteśmy na pokładzie) | — | — | — | — | płynie w prawo; 0 s dziób przy prawej krawędzi; 8,0 s rufa za prawą krawędzią | — |
| Kopuły | cztery, białe | poza kadrem (za kamerą) | poza kadrem | poza kadrem | za oknami mostka, nieostre, cztery w rzędzie | poza kadrem | cztery, białe, do wyjścia statku | — |
| Flaga (postrzępiona, bez godła) | za mała, by ją widzieć | na rei masztu sygnałowego po PRAWEJ, łopocze w lewo, cały klip | poza kadrem | u górnej krawędzi kadru, łopocze w lewo, cały klip | — | — | za mała | — |
| Luźna lina (fał flagowy) | — | zwisa z rei, kołysze się, NIE dotyka masztu | — | 0–3,5 s kołysze się; uderza 3,5 i 6,0 s; od 6,0 s przylega do masztu | — | — | — | — |
| Ciała (3) i kaski (3) | niewidoczne (pod nadbudówką, za małe — RZ-05) | poza kadrem (pod nadbudówką, poniżej kadru) | 2 leżą z lewej, 1 siedzi przy relingu z prawej; 3 kaski przy głowach/biodrze; bez zmian 0–15 s | — | — | — | — | — |
| Mewa | — | — | 0–4,5 s poza kadrem; 6,0–11,5 s na lewym ramieniu marynarza 3; od 13,0 s poza kadrem z prawej | — | — | — | (mewy tylko w dźwięku) | — |
| Czerwona lampka | — | — | — | — | miga równo, 1 raz/s (0,5 s świeci / 0,5 s gaśnie), cały klip | przy lewej krawędzi ekranu, miga w tym samym rytmie (jeśli w kadrze) | — | — |
| Ekran nawigacji | — | — | — | — | poza ostrością lub poza kadrem, ciemnoniebieska poświata | nieruchomy, bez liter; grafika montażowa 0–9 s | — | — |
| Drzwi nadbudówki/mostka | — | ZAMKNIĘTE cały klip | ZAMKNIĘTE (jeśli w kadrze) | — | ZAMKNIĘTE (jeśli w kadrze) | — | — | — |
| Ludzie żywi | 0 | 0 (za szybami mostka nikogo) | 0 | 0 | 0 | 0 | 0 | — |

## 4. Karty ujęć

Oznaczenia: **czas klipu** = sekundy od początku generowanego klipu; czas w scenie w nawiasie (oś planu 4.3, 0–75 s).
Okien ust brak (brak mowy — wpis „Okno ust: brak” w każdej karcie). Każdy prompt zawiera: barwę z sek. 1, kierunek płynięcia
z osi akcji, „No people / EXACTLY N …”, „No cut inside the clip”, „No text, letters, numbers, logos or flags with emblems
anywhere in the frame”, „No music”, „No dialogue”. Zapas 1 s przed mową nie dotyczy (brak mowy); zamiast niego każdy klip
zaczyna się 0,5–1 s „spokojnej” klatki do przycięcia w montażu.

### UJ23-01 — statek widmo z góry (bez mowy) — 12 s (0–12 s sceny)
- **Kadr:** bardzo szeroki plan lotniczy, wysoko, pod kątem ok. 35° w dół, jak `M24…glowny` PO poprawce (sek. 5 pkt 1:
  horyzont pusty). Statek na środku kadru, zajmuje ok. 1/2 szerokości. Kamera bardzo wolno płynie w prawo równolegle do
  statku, tak że statek pozostaje na środku (dozwolone: brak postaci i mebli; §11 — ruch kamery).
- **Start:** statek na środku, dziób w prawo i lekko ku kamerze, za rufą (lewa część kadru) kilwater; mgła nisko nad wodą;
  słońce nisko przy lewym horyzoncie za chmurą.
- **Sekunda po sekundzie:** 0–3,0 statek płynie powoli, równo i prosto w kierunku, w który wskazuje dziób; mgła przesuwa
  się wolno; 3,0–6,0 widać ciemny kadłub i cztery białe kopuły „jak katedry”; 6,0–9,0 za rufą rozchodzi się leniwy
  kilwater (V), fala przy dziobie niska; 9,0–12,0 na pokładzie, estakadzie, nadbudówce i skrzydłach mostka nie ma żadnej
  sylwetki; statek dalej płynie, nie skręca, nie zwalnia.
- **Okno ust:** brak (brak mowy).
- **Koniec:** statek nadal na środku kadru, płynie w prawo; kilwater za rufą.
- **Dźwięk:** tło: otwarta woda, bardzo cichy wiatr (bez silnika, bez buczenia — kontrola pasma < 200 Hz); ok. 7–8 s
  ledwo słyszalny daleki trzask metalu (PROPOZYCJA planu); muzyki brak.
- **NIGDY:** statek nie skręca i nie płynie bokiem; brak lądu, latarni, innych statków i łodzi; brak sylwetek ludzi; brak
  nazwy, liter i numerów na kadłubie; brak dymu z komina (statek bez załogi — ZAŁOŻENIE, do decyzji: sek. 5 pkt 9); brak ptaków
  na pierwszym planie.
- **Kontrola:** liczba kopuł = 4 w pierwszej i ostatniej klatce; kilwater zgodny z kierunkiem dziobu; horyzont pusty.

### UJ23-02 — pokład: postrzępiona flaga i pusty mostek (bez mowy) — 6 s (12–18 s sceny)
- **Kadr:** plan średni ogólny frontu nadbudówki z pokładu przed nią, kamera na wysokości ok. 1,5 m, lekko z dołu,
  STATYCZNA (referencja: nowy obraz „nadbudówka z bliska”, sek. 5 pkt 2, na bazie `M24…glowny`/`widok_S`). W kadrze: rząd
  okien mostka w środkowej-górnej części kadru, nad nim dach z masztem sygnałowym; flaga na rei masztu w PRAWEJ części kadru;
  niebo szare z mgłą. Kopuły za kamerą (poza kadrem).
- **Start:** flaga już łopocze (postrzępiona od pierwszej klatki), za szybami mostka ciemne, puste wnętrze; drzwi w ścianie
  nadbudówki (jeśli w kadrze) zamknięte; luźny fał zwisa z rei, nie dotyka masztu.
- **Sekunda po sekundzie:** 0–3,0 wiatr szarpie flagą w lewo kadru, szybkie, nierówne łopotanie, strzępy na końcu flagi
  furkoczą; mostek nieruchomy; 3,0–6,0 flaga dalej łopocze; szyby mostka odbijają szare niebo, za nimi nikogo — żadnego
  ruchu poza flagą, fałem i mgłą.
- **Okno ust:** brak.
- **Koniec:** jak start (flaga w ruchu, mostek pusty).
- **Dźwięk:** wiatr, cicha woda; łopot flagi (dopasować do ruchu flagi z klatek); ciche skrzypnięcie metalu ok. 4 s
  (PROPOZYCJA); muzyki brak.
- **NIGDY:** w oknach mostka nie pojawia się żadna postać ani odbicie postaci; drzwi się nie otwierają; brak godła, barw
  państwowych, liter i numerów na fladze i nadbudówce; brak przenikania i zmiany kadru (kamera nie przesuwa się z flagi na
  mostek — oba elementy są w kadrze od początku).

### UJ23-03 — martwa załoga pod nadbudówką; mewa (bez mowy) — 15 s (18–33 s sceny) — PIERWSZA KLATKA Z SEEDREAM
- **Kadr:** plan średni ogólny przez szerokość pokładu, kamera na wysokości ok. 1 m (wysokość oczu siedzącego), z boku,
  STATYCZNA. Z LEWEJ biała ściana nadbudówki (rufa), przy niej na pokładzie dwaj leżący; z PRAWEJ reling burty, przy nim
  siedzi osunięty marynarz 3 (ok. 2/5 wysokości kadru); za relingiem szare morze i mgła. „EXACTLY THREE men, each appears
  ONCE, all motionless; EXACTLY ONE seagull; nobody close to the camera.”
- **Metoda:** pierwsza klatka = zatwierdzony obraz Seedream (sek. 5 pkt 5) — trzech mężczyzn, trzy kaski, bez mewy;
  generator dostaje ją jako klatkę startową (tryb `first_frame`). Opcjonalnie ostatnia klatka = ten sam obraz (ciała w tym
  samym miejscu, mewy już nie ma) — wybór po teście (sek. 5 pkt 5).
- **Start:** marynarz 1 leży na boku tyłem do kamery przy ścianie nadbudówki (lewa 1/3 kadru), kask przy głowie; marynarz 2
  leży na brzuchu dalej, w cieniu, kask przewrócony przy głowie; marynarz 3 siedzi oparty o reling (prawa 1/3), głowa na
  piersi i lekko w lewo, ręce na udach, kask przy prawym biodrze. Mewy nie ma w kadrze.
- **Sekunda po sekundzie:** 0–3,0 bezruch: tylko mgła za relingiem i lekki ruch tkaniny kombinezonów na wietrze; 3,0–4,5
  dalej bezruch, kamera stoi; 4,5–6,0 jedna mewa wlatuje z PRAWEJ znad relingu, nad morzem, szybuje nisko, hamuje skrzydłami
  i siada na LEWYM ramieniu marynarza 3 (bliższym kamery); marynarz nie drgnie; 6,0–11,5 mewa siedzi, składa skrzydła,
  obraca głowę dwa razy (w prawo, potem w lewo), przestępuje raz z łapy na łapę; marynarz bez reakcji (bez ruchu głowy i
  powiek); 11,5–13,0 mewa rozkłada skrzydła, odbija się od ramienia i odlatuje w PRAWO nad relingiem, w stronę morza, znika za
  prawą krawędzią kadru do 13,0 s; 13,0–15,0 bezruch jak na początku.
- **Okno ust:** brak; wszyscy trzej mają usta zamknięte i nieruchome cały klip.
- **Koniec:** = start (te same trzy pozycje, trzy kaski w tych samych miejscach), mewy nie ma.
- **Dźwięk:** wiatr, cicha woda, skrzypienie metalu ok. 2 s; szum skrzydeł przy lądowaniu (ok. 5,5–6,0 s) i przy
  odlocie (ok. 11,5–12,3 s), jeden krótki krzyk mewy przy odlocie (ok. 11,8 s) — wszystko na zmierzone klatki; muzyki brak.
- **NIGDY:** nikt nie oddycha, nie mruga, nie porusza palcami, nie podnosi głowy; nikt nie wstaje i nie przewraca się;
  nie pojawia się czwarty człowiek ani druga mewa; kaski nie toczą się i nie znikają; brak krwi, ran, rozkładu i zbliżeń
  twarzy; drzwi nadbudówki zamknięte; mewa nie siada na głowie ani na leżących.
- **Kontrola:** liczba ludzi = 3 i kasków = 3 w KAŻDEJ klatce (co 0,25 s); pozycje ciał w 0 s i 15 s identyczne (różnica
  klatek); mewa tylko jedna; filtr treści — wynik zapisać (AN3 Q20).

### UJ23-04 — maszt: trzeszczy metal, lina uderza dwa razy (bez mowy) — 9 s (33–42 s sceny)
- **Kadr:** plan średni z dachu mostka w górę wzdłuż masztu sygnałowego (żabia perspektywa, ok. 60° w górę), STATYCZNA;
  maszt pionowo w środku kadru, reja z flagą przy górnej krawędzi (flaga łopocze w lewo); luźna lina (fał) zwisa z rei po
  PRAWEJ stronie masztu; tło: szare, zamglone niebo. Ten sam maszt i ta sama flaga co w UJ23-02 (referencja: sek. 5 pkt 3).
- **Start:** lina kołysze się po prawej, ok. 0,5 m od masztu.
- **Sekunda po sekundzie:** 0–1,0 bezruch masztu, kołysanie liny; 1,0–2,0 metal trzeszczy (maszt i reja lekko drżą od
  wiatru, bez przesunięcia); 2,0–3,5 podmuch: lina odchyla się w lewo ku masztowi; 3,5 PIERWSZE uderzenie liny o maszt,
  lina odbija w prawo; 3,5–6,0 lina wraca po łuku; 6,0 DRUGIE uderzenie; od 6,0 lina przylega do masztu i już się nie
  odrywa; 6,0–9,0 „poza tym nic”: tylko flaga u góry i mgła.
- **Okno ust:** brak.
- **Koniec:** lina przylega do masztu, flaga łopocze, kamera nieruchoma.
- **Dźwięk:** trzeszczenie metalu (ok. 1,0–2,0 s), dwa wyraźne puknięcia liny o metal — osobny efekt na KAŻDY zmierzony
  moment uderzenia (ok. 3,5 i 6,0 s); po drugim ok. 1 s ciszy samego wiatru (plan 3B); muzyki brak.
- **NIGDY:** trzecie uderzenie; lina nie owija się wokół masztu i nie urywa się; brak ludzi, ptaków na maszcie, liter na
  maszcie i radarze.

### UJ23-05 — detal mostka: czerwona lampka miga „w pustkę” (bez mowy) — 6 s (42–48 s sceny)
- **Kadr:** detal pulpitu mostka, kamera nisko tuż nad blatem, z boku pod kątem ok. 30°, STATYCZNA; czerwona lampka w
  PRAWEJ 1/3 kadru, ostra; za nią, nieostro: pusty mostek, okna, za oknami mgła i białe kopuły (referencja: „mostek wewnątrz”,
  sek. 5 pkt 6).
- **Start:** lampka świeci (faza „wł.”).
- **Sekunda po sekundzie:** 0–6,0 lampka miga równo, raz na sekundę (świeci 0,0–0,5, gaśnie 0,5–1,0 itd., 6 cykli);
  czerwony odblask na blacie przy każdym błysku; poza tym nic się nie rusza.
- **Okno ust:** brak.
- **Koniec:** lampka w fazie „wył.” lub „wł.” — dowolnie (cięcie twarde).
- **Dźwięk:** wiatr za szybą, daleki metal; lampka BEZ sygnału dźwiękowego (plan 3B; A07 KD-18 bez „low hum”); muzyki brak.
- **NIGDY:** w tle nikt nie siedzi i nie przechodzi; brak liter, cyfr i etykiet na przyciskach; brak drugiej migającej lampki.
- **Kontrola:** rytm migania równy (jeśli nierówny — decyzja: zostawić albo podmienić miganie w montażu).

### UJ23-06 — ekran nawigacji: kurs, autopilot, `SWINOUJSCIE -- GAZOPORT` (bez mowy) — 9 s (48–57 s sceny) — WARIANT A: OBRAZ + GRAFIKA
- **Kadr:** zbliżenie monitora nawigacji, od przodu pod kątem ok. 15°, STATYCZNE; ekran zajmuje ok. 2/3 kadru, wokół
  ciemna ramka i fragment pulpitu; przy lewej krawędzi, nieostro, czerwona lampka z UJ23-05 (ta sama). Inny kąt i wielkość
  niż UJ23-05 (§11).
- **Metoda (wariant A, domyślny):** nieruchomy obraz Seedream (sek. 5 pkt 7): ekran świeci ciemnoniebiesko, na nim TYLKO
  cienka jasna linia kursu i mały trójkąt statku — bez liter, cyfr, linii brzegowej i nazw. W montażu na ekran (narożniki
  stałe): 0–3,0 trójkąt statku przesuwa się po linii kursu o kilka pikseli (prędkość stała); 3,0–6,0 w kolumnie z prawej
  pełzną w górę drobne, nieczytelne cyfry współrzędnych (wartości nieokreślone — LK-05); 6,0–9,0 czytelny jest jeden wiersz:
  `SWINOUJSCIE -- GAZOPORT` (pisownia wg SCEN L1250–L1251; Q-11 otwarte); lampka z lewej miga w rytmie z UJ23-05 (nakładka).
  **Wariant B:** klip Seedance 9 s z tym samym kadrem i pustym ekranem (+0,61 USD), grafika jak wyżej.
- **Okno ust:** brak.
- **Koniec:** napis portu czytelny na ekranie; nikogo przed ekranem.
- **Dźwięk:** wiatr, daleki metal; ekran bez dźwięku; muzyki brak.
- **NIGDY:** generowany tekst na ekranie; mapa z linią brzegową innego kraju; dłoń, odbicie postaci w ekranie.

### UJ23-07 — powrót na szeroko: statek wychodzi z kadru ku lądowi (bez mowy) — 12 s (57–69 s sceny) — TRYB KLATEK
- **Kadr:** bardzo szeroki plan, wysoko, z boku statku (niżej i bardziej z boku niż UJ23-01 — §3), kamera STATYCZNA. Po
  prawej przy horyzoncie cienka ciemna kreska lądu, na niej kilka dalekich, małych żółtawych świateł terminalu.
- **Metoda:** pierwsza klatka (Seedream, sek. 5 pkt 8): statek w prawej połowie kadru, dziób ok. 1/10 szerokości od prawej
  krawędzi, wycelowany w kreskę lądu; ostatnia klatka (Seedream): ten sam kadr BEZ statku — puste morze, mgła, kilwater
  rozmywający się z lewej ku prawej, ląd i światła po prawej. Obie do akceptacji przed wideo.
- **Sekunda po sekundzie:** 0–2,0 statek płynie w prawo, dziób dochodzi do prawej krawędzi; 2,0–8,0 statek płynie dalej
  równo i prosto, wyjeżdża PRAWĄ krawędzią kadru: najpierw dziób i kopuły, na końcu nadbudówka i rufa — rufa mija prawą
  krawędź w 8,0 s; 8,0–12,0 pusty kadr: płaska woda, rozchodzący się kilwater, mgła, kreska lądu i daleko światła terminalu;
  nic się nie dzieje.
- **Okno ust:** brak.
- **Koniec:** = ostatnia klatka (puste morze, ląd i światła po prawej).
- **Dźwięk:** mewy (dalekie, 2–3 krzyki w 1–6 s), woda, trochę wiatru, trzeszczący metal (ok. 3 s); od 9,0 s dźwięki
  cichną do samej wody, w 12,0 s twarde cięcie (CS-18 z A07: ok. 5 s ciszy morza — tu 8,0–12,0 s, decyzja Q-04); muzyki brak.
- **NIGDY:** statek nie blednie, nie znika w miejscu, nie skręca, nie przyspiesza skokowo; ląd i światła tylko po prawej;
  brak innych statków, mew na pierwszym planie i liter.
- **Kontrola:** pozycja rufy co 0,25 s (ruch jednostajny); w 8,0–12,0 s brak fragmentu statku w kadrze.

### UJ23-08 — czarny ekran; cisza (bez mowy) — 6 s (69–75 s sceny) — MONTAŻ
- **Kadr:** czysta czerń, twarde cięcie z ostatniej klatki UJ23-07 (HARD CUT TO BLACK, PT23-D).
- **Sekunda po sekundzie:** 0–6,0 czerń; pełna cisza (cyfrowa cisza dozwolona tylko po cięciu w czerń — A07 PM-14).
- **Okno ust:** brak. **Dźwięk:** brak. **Koniec:** koniec odcinka; napisy — BRAK DANYCH (Q-10).

## 5. Przygotowanie przed generowaniem (tanie kroki, do zgody właściciela)

1. **`M24…glowny` bez lądu** (Seedream na bazie `glowny`, ok. 0,04 USD): usunąć skaliste wybrzeże i wysepkę z latarnią z
   lewego horyzontu; reszta bez zmian (statek, cztery kopuły, kilwater, mgła). Do UJ23-01.
2. **Nadbudówka z bliska** (Seedream na bazie `glowny` + `widok_S`, ok. 0,04 USD): front białej nadbudówki z oknami mostka,
   na dachu maszt sygnałowy z radarem, na rei postrzępiona flaga BEZ godła (wyblakła, jednolita — ZAŁOŻENIE, decyzja
   właściciela) i luźny fał; drzwi zamknięte; za szybami pusto. Do UJ23-02.
3. **Maszt sygnałowy z dołu** (Seedream na bazie obrazu z pkt 2, ok. 0,04 USD). Do UJ23-04.
4. **Pokład pod nadbudówką, pusty** (Seedream na bazie `widok_E` + obrazu z pkt 2, ok. 0,04 USD): ściana nadbudówki z lewej,
   reling z prawej, morze za relingiem. Referencja miejsca.
5. **Pierwsza klatka UJ23-03 z trzema marynarzami** (Seedream na bazie pkt 4, ok. 0,04 USD): układ z sek. 2; jednocześnie
   test filtrów treści (AN3 Q20). Jeśli filtr odrzuci — pytanie Q-05 (warianty B/C planu) przed dalszymi krokami.
6. **Mostek wewnątrz** (Seedream na bazie `glowny`, ok. 0,04 USD): pusty mostek, pulpit z jedną czerwoną lampką, okna na
   kopuły we mgle; przyciski bez napisów. Do UJ23-05.
7. **Monitor nawigacji** (Seedream na bazie pkt 6, ok. 0,04 USD): ekran tylko z linią kursu i trójkątem, bez tekstu. Do UJ23-06
   (wariant A = obraz końcowy).
8. **Klatki UJ23-07** (2 obrazy Seedream, ok. 0,08 USD): pierwsza ze statkiem przy prawej krawędzi, ostatnia bez statku; ląd
   i światła terminalu po prawej.
9. **Decyzje właściciela (krótko):** (a) liczba ciał — 3 (2 + 1 przy relingu) czy 2 (1 + 1); (b) kolor kombinezonów —
   granatowe (ZAŁOŻENIE) czy pomarańczowe; (c) flaga bez godła czy konkretna bandera; (d) dym z komina — brak (ZAŁOŻENIE);
   (e) „z góry” w UJ23-01 jako wysoki plan 35° (domyślnie) czy rzut pionowy (+1 obraz, 0,04 USD); (f) UJ23-06 wariant A
   (obraz + grafika) czy B (klip); (g) tło bez silnika (domyślnie, plan Q-07 A) wbrew A07 KD-17/KD-18; (h) otwarte w planie:
   Q-01 (logika `T PLUS 8` vs „jakby przysnął”), Q-04 (długość czerni), Q-10 (napisy), Q-11 (pisownia portu).
10. **Odsłuchy:** brak kwestii — brak odsłuchu mowy. Do odsłuchu: tło morza/wiatru po wygenerowaniu (ElevenLabs, osobne
    zlecenie) — kontrola buczenia < 200 Hz i przerw ciszy, zanim trafi pod obraz.
11. **Brakujące referencje:** pokład pod nadbudówką, mostek wewnątrz, maszt z flagą (miejsca); marynarze i mewa (postacie) —
    zastępują je obrazy z pkt 2–8.

Razem przygotowanie: 9 obrazów (10 z wariantem (e)), ok. 0,36 USD (0,40 USD).

## 6. Długości i koszt (Seedance 2.5 Flash 480p, ok. 0,0675 USD/s)

| Ujęcie | Generować (s) | Koszt (USD) |
|---|---|---|
| UJ23-01 | 12 | 0,81 |
| UJ23-02 | 6 | 0,41 |
| UJ23-03 | 15 | 1,01 |
| UJ23-04 | 9 | 0,61 |
| UJ23-05 | 6 | 0,41 |
| UJ23-06 | 0 (wariant A: obraz Seedream + grafika; wariant B: 9 s = 0,61) | 0,00 |
| UJ23-07 | 12 | 0,81 |
| UJ23-08 | 0 (czerń w montażu) | 0,00 |
| **Razem wideo** | **60 s** | **ok. 4,05 USD** (60 × 0,0675; suma zaokrągleń wierszy 4,06) |
| Wariant B UJ23-06 | 69 s | ok. 4,66 USD |
| Obrazy przygotowawcze (sek. 5) | 9 obrazów | ok. 0,36 USD |

Czas na ekranie bez zmian względem planu: 75 s (montaż przycina 0,5–1 s „spokojnych” klatek na początkach klipów tylko,
jeśli właściciel wybierze krótszy metraż — Q-02). Generowanie: po jednym ujęciu, każde pokazane osobno (§11), tylko na
wyraźne polecenie z kwotą.

## 7. Kontrola każdego wygenerowanego ujęcia (zanim pokażę właścicielowi)

1. Cały klip od 0 s w pełnej rozdzielczości, co 0,25 s; przy ruchu statku (UJ23-01, -07) i mewy (UJ23-03) dodatkowo
   10 kl./s na wycinku obiektu.
2. Statek: cztery kopuły, ciemny kadłub, płynie w prawo, nie skręca, nie znika/nie blednie; ląd tylko w UJ23-07 po prawej.
3. Liczba osób = tyle, ile w karcie (0 albo dokładnie 3 w UJ23-03), nikt zdublowany, nikt się nie rusza; kaski = 3; mewa = 1.
4. Drzwi i okna: drzwi zamknięte, za szybami mostka nikogo; brak tekstu, liter, numerów i godeł w całym obrazie.
5. Zdarzenia z sekundą: lądowanie i odlot mewy, dwa uderzenia liny, miganie lampki, wyjście statku — odczytane z klatek;
   dźwięki nałożone na zmierzone klatki (bez zmiany tempa).
6. Ciągłość z tabelą w sek. 3 na początku i na końcu klipu (flaga, lina, ciała, kaski, lampka).
7. Po miksie: strumień audio i poziom > -60 dB (poza UJ23-08); tło bez buczenia (pasmo < 200 Hz), bez silnika; w UJ23-08
   cyfrowa cisza.
