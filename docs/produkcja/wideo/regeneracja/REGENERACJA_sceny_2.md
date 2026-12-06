# Scena 2 — Centrum dyspozytorskie PSE, „Normalna środa” (Marta i Tomek): poprawki i zasady do ponownego generowania

Cel: przy generowaniu sceny 2 w lepszej jakości nie powtórzyć żadnego błędu, który już raz naprawialiśmy.
Dosłowne polecenia przyjętych klipów: `PROMPTY_sceny_2.md` (kotwice `#s2-a` … `#s2-l`); tutaj ich nie kopiuję.
Procedura i zapisy wspólne dla wszystkich scen: `README_REGENERACJA_E01.md`.

Źródła: `docs/produkcja/wideo/KARTY_UJEC_sceny_2.md` (karty v3 i wyniki ujęć), `ROZPISKA_sceny_2_okna_mowy.md`
(wersja statyczna, ZASTĄPIONA), `INSTRUKCJA_unikanie_bledow_generowania_wideo.md` (dodatki ECHO-103), `DECYZJE_karty_ujec.md`,
`ZBIORCZE_decyzje_kart_ujec_E01.md` sek. 7, `autobot/DECYZJE.md` (ECHO-102, 103, 106), `media/scena2/zbuduj_spec_scena2.py`,
`media/scena2/miks_podglad_scena2.py`, `media/scena2/spec_ref_M02_mapa_Polski.json`, `media/scena2/klatki/generuj_pierwsza_klatke_L.py`,
historia gita `media/scena2` (2026-12-05). Czego nie ma w źródłach — oznaczone **BRAK DANYCH**.

---

## 0. Status

| Pozycja | Wartość |
|---|---|
| Plik końcowy | `media/E01_ADAM_do_testow/E01_SCENA02_ADAM_Centrum_PSE_Normalna_sroda.mp4` (identyczny bajt w bajt z `media/scena2/montaz/S2_podglad_A-L.mp4`, md5 `7d9a8131…`) |
| Parametry | 65,27 s (ffprobe 65,274898 s), 854×480, 24 kl./s, AAC; Seedance 2.5 Flash 480p |
| Złożenie | skrypt `media/scena2/miks_podglad_scena2.py` (wycięcie zapasu, dźwięk, sklejenie `concat`) |
| Plik roboczy 2+3 | `media/E01_ADAM_do_testow/E01_SCENA02-03_ADAM_PSE_i_Oslo.mp4` (114,77 s) — roboczy; właściciel 2026-12-06 (Q-08 A): kolejność w odcinku to scena 2 → blok P1 → scena 3 |
| Akceptacja | **ZAMKNIĘTA** 2026-12-05. Właściciel: „Jest ok, możemy zamknąć” — scena zamknięta w obecnej postaci (65,3 s, A–J + L v3), **ujęcie H bez poprawki** (`DECYZJE_karty_ujec.md`; karta, sekcja „Scena 2 — ZAMKNIĘTA”) |
| Koszt wideo | ok. 5,51 USD za ujęcia przyjęte i I v1, plus A v1/A v2, K02, L v1, L v2 (po ok. 0,68 USD), referencje sali z mapą Polski ok. 0,22 USD, klatka L v3 ok. 0,07 USD |

Uwaga do dat: karta podaje „S2-L v3 … (2026-12-06)”, ale commity S2-L v3 (`dddca20`, `d72d398`) mają datę 2026-12-05, a decyzja o zamknięciu też 2026-12-05. Przyjmuję 2026-12-05.

---

## 1. Kolejność montażu (stan końcowy)

Czasy w scenie zmierzone na pliku końcowym (wykrywanie cięć ffmpeg: 10,06 / 15,15 / 20,15 / 25,15 / 28,15 / 31,36 / 36,36 /
41,36 / 49,77 / 55,27 s). Wycinki z klipów = parametry `U` w `miks_podglad_scena2.py` (zapas wycinany na początku klipu).
Wszystkie klipy: `dreamina-seedance-2-5-flash-261115`, 480p, 16:9, styl ANIME. Referencje sali = `media/referencje/miejsca/M02_PSE_SALA_PL_*.jpg`
(wersje z mapą Polski); postacie = `media/referencje/postacie/`.

| Ujęcie | Plik klipu (`media/scena2/wideo/`) | Wycinek z klipu [s] | Czas w scenie [s] | Plan / kamera / kąt | Tryb i obrazy wejściowe | Polecenie |
|---|---|---|---|---|---|---|
| A | `S2-A.mp4` (v3, 10 s) | 0–10,04 | 0,00–10,06 | ogólny z góry, powolny zjazd i najazd; Tomek z lewej, szklane drzwi z prawej | referencje: `MARTA_38_glowny`, `TOMEK_35_glowny`, `M02_PSE_SALA_PL_glowny`; bez głosu | `PROMPTY_sceny_2.md#s2-a` |
| B | `S2-B.mp4` (5 s) | 0–5,06 (plik 5,085 s, ostatnie 0,03 s bez obrazu) | 10,06–15,15 | zbliżenie średnie Tomka, lekko z dołu, najazd | `TOMEK_35_glowny`, `TOMEK_35_3_4_prawo`, `M02…PL_widok_W`; głos `ref_audio/tomek_ref.mp3` | `#s2-b` |
| C | `S2-C.mp4` (6 s) | 1,0–6,0 | 15,15–20,15 | średni Marty z przodu z lewej, najazd do półzbliżenia | `MARTA_38_glowny`, `MARTA_38_3_4_lewo`, `M02…PL_widok_N`; głos `marta_ref.mp3` | `#s2-c` |
| D | `S2-D.mp4` (6 s) | 1,0–6,0 | 20,15–25,15 | dwójka z boku, jazda wzdłuż biurka | `TOMEK_35_glowny`, `MARTA_38_glowny`, `M02…PL_widok_E`; głos `tomek_ref.mp3` | `#s2-d` |
| E | `S2-E.mp4` (4 s) | 1,0–4,0 | 25,15–28,15 | zbliżenie twarzy Marty 3/4 z lewej, minimalny najazd | `MARTA_38_glowny`, `MARTA_38_3_4_lewo`, `M02…PL_widok_W`; głos `marta_ref.mp3` | `#s2-e` |
| F | `S2-F.mp4` (5 s) | 1,0–4,2 | 28,15–31,36 | Tomek, w karcie „z dołu”, wyszło na wysokości oczu; telebim za nim; statyczna | `TOMEK_35_glowny`, `TOMEK_35_3_4_prawo`, `M02…PL_widok_N`; głos `tomek_ref.mp3` | `#s2-f` |
| G | `S2-G.mp4` (5 s) | 0–5,0 | 31,36–36,36 | detal biurka (w karcie z góry, wyszło z boku pod kątem), najazd na żółtą teczkę | `MARTA_38_glowny`, `M02…PL_glowny`; bez głosu | `#s2-g` |
| H | `S2-H.mp4` (5 s) | 0–5,0 | 36,36–41,36 | średni, podąża bokiem; w 1,33–1,46 s przenikanie generatora do bliskiego planu szafy | `MARTA_38_glowny`, `TOMEK_35_glowny`, `M02…PL_glowny` (szara szafa); bez głosu | `#s2-h` |
| I | `S2-I.mp4` (v2, 9 s) | 1,0–9,0 + stopklatka ostatniej klatki 0,4 s (`EXT`) | 41,36–49,77 | dwójka z boku przy szklanych drzwiach (zamkniętych) | `MARTA_38_glowny`, `TOMEK_35_glowny`, `M02…PL_widok_S`; głos `marta_ref.mp3` | `#s2-i` |
| J | `S2-J.mp4` (6 s) | 0,5–6,0 (zapas wycięty tylko 0,5 s, żeby zostało „Co?”) | 49,77–55,27 | dwójka z boku, bliżej, statyczna; Marta wychodzi w prawo w głąb sali | `TOMEK_35_glowny`, `MARTA_38_glowny`, `M02…PL_widok_S`; głosy `tomek_ref.mp3`, `marta_ref.mp3` | `#s2-j` |
| L | `S2-L.mp4` (v3, 10 s) | 0–10,0 | 55,27–65,27 | ogólny, kamera STATYCZNA (karta v3: „ogólny z góry, odjazd” zastąpiony statyką) | TRYB KLATEK, `ratio: adaptive`: `klatki/S2-L_v3_pierwsza_klatka.jpg` + `klatki/S2-L_v3_ostatnia_klatka.jpg`; bez referencji i głosu | `#s2-l` |

Wersji „K” w scenie nie ma (w kartach v3 po J jest od razu L). Własny dźwięk generatora jest zawsze usuwany; zostaje miks z sek. 4.

---

## 2. Rejestr poprawek (wszystkie odrzucone wersje i uwagi właściciela)

### 2a. Odrzucone wersje i poprawki obrazu

| # | Ujęcie / wersja | Co było źle | Decyzja (kto, cytat, ECHO) | Jak to rozwiązuje wersja przyjęta | Co MUSI być powiedziane przy regeneracji |
|---|---|---|---|---|---|
| 1 | **S2-A v1** `wideo/S2-A_v1_mapa_Japonii_statyczne.mp4` (leży w `wideo/`, nie w `odrzucone/`) | na telebimie mapa **Japonii** (była już na wszystkich referencjach sali M02); ujęcie statyczne wbrew poleceniu ruchu kamery | przegląd wg rejestru, ECHO-103 (pkt 3 odczytu: „ujęcie A … do powtórki”); polecenie właściciela o ruchu kamery: instrukcja §11 | 5 obrazów sali poprawionych na mapę Polski (`spec_ref_M02_mapa_Polski.json`, Seedream, ok. 0,22 USD); w KAŻDYM poleceniu „calm GREEN power-grid map of POLAND (the outline of Poland, never Japan, never islands, no text)”; A z powolnym zjazdem i najazdem | używać WYŁĄCZNIE `M02_PSE_SALA_PL_*` (widoki bez `_PL` mają Japonię — ZBIORCZE sek. 5); zdanie o mapie Polski w każdym poleceniu; sprawdzić telebim w klatkach każdego klipu |
| 2 | **S2-K02 v1** `wideo/S2-K02_v1_statyczny_mapa_Japonii.mp4` (11 s, stary podział statyczny z 3 kwestiami) | mapa Japonii, statyczny długi kadr z dialogiem | ECHO-103: „rezerwowe K02 odrzucone” | podział na ujęcia B–F ze zmiennym kadrem (ECHO-102, instrukcja §11) | nie wracać do długich statycznych ujęć z kilkoma kwestiami; najwyżej dwa kolejne ujęcia tego samego planu i kąta |
| 3 | **S2-A v2** (commit `3974ff4`, 0,6753 USD; plik nie zachowany — BRAK DANYCH) | Marta „wchodzi przez drzwi”: generator pokazał samo przejście, bez otwarcia i zamknięcia; dźwięk drzwi nie miał na co trafić | właściciel (cytat: BRAK DANYCH); lekcja w rejestrze ECHO-103 „Drzwi ze scenariusza…”; commit `5329696` | v3: drzwi ZAMKNIĘTE na starcie → ok. 6,0 s otwiera → wchodzi powoli → ok. 7,5 s zamyka za sobą, zamknięte do 8,0 s; Marta „never runs” | pełny opis drzwi wg README §3 pkt 2 (zawiasy/klamka, kierunek, „NO door closer”, ręka do otwarcia i do zamknięcia); patrz też poz. 4 |
| 4 | **S2-A v3 (przyjęte)** — odstępstwo | polecenie: otwiera **lewym łokciem**, zamyka **łokciem**; wynik z klatek: ok. 5,2 s łapie klamkę **ręką** za szybą, 5,6–6,2 s otwiera, 6,6 s w środku, 8,0–8,6 s domyka **ręką** za sobą (na klatce 6,0 s drzwi otwarte, dłoń Marty na klamce) | przyjęte (A wchodzi do sceny zamkniętej) | — | zdecydować i napisać wprost, KTÓRĄ ręką otwiera i zamyka (w rękach ma kubek na wynos i tablet — podać, co przekłada); na `M02_PSE_SALA_PL_glowny` dźwignia klamki jest przy LEWEJ krawędzi skrzydła szklanych drzwi (prawy brzeg kadru); zawiasy i kierunek otwierania — BRAK DANYCH, ustalić na planszy przed klipem (§16, §18) |
| 5 | **Kroki Marty w A** (dźwięk) | kroki nie pasowały do powolnego chodu | właściciel po odsłuchu A+B (commit `e295a6b`): kroki usunięte | bez kroków; `S2_kroki_marty.mp3`, `S2_kroki_sala.mp3` nieużywane w scenie 2 | tempo chodu w poleceniu („slowly, calmly, never runs”); kroków nie dodawać |
| 6 | **S2-B** | kwestia od 0,50 s bez zapasu → usta 1,4 s później (ok. 1,9–4,7 s) | rejestr ECHO-103; naprawa bez kosztu: plik audio przesunięty +1,78 s (commit `b635e67`) | — | KAŻDE ujęcie z mową ma 1 s zapasu na początku (okno +1 s), także B |
| 7 | **S2-C** (przyjęte) | (a) dużo akcji przed mową (kawa, plecak, siadanie) → usta ok. 1,0 s później niż okno 1,20 (mowa 2,2–5,4 s klipu); (b) kolejność odwrócona: najpierw siada (1,25–1,5 s), potem zdejmuje plecak i wiesza go na **sąsiednim krześle** z lewej kadru, nie na swoim; (c) Marta w środku kadru, nie z prawej | przyjęte; naprawa ust bez kosztu (kwestia na 2,2 s klipu); ciągłość plecaka w D i L przepisana na „krzesło obok” (commit `7d269ce`) | — | akcje fizyczne skończyć PRZED oknem mowy albo przesunąć okno o czas akcji; jednoznacznie: „hangs the backpack on the back of the EMPTY chair right next to hers” (tak już jest od C) albo na swoim — jedna wersja we WSZYSTKICH ujęciach C, D, L |
| 8 | **S2-D** (przyjęte) | (a) plecak wisi na oparciu krzesła **Marty** (w C — na krześle obok) — błąd ciągłości; (b) kubek słabo widoczny; (c) usta 1,0–2,8 s, dłużej niż „Od siódmej.” (mowa netto 0,66 s) — okno liczone z długości pliku (1,31 s) | przyjęte; mowa ustawiona w środku ruchu ust | — | okno ust z MOWY NETTO (`docs/produkcja/audio/E01_czasy_realne.json`) + „one short line, mouth moves only about 0.7 s”; plecak na krześle obok (sprawdzić klatkę); kubek na wynos widoczny na biurku |
| 9 | **S2-E** | Marta bliżej środka/lewej kadru (w karcie: z prawej) | przyjęte (zbliżenie pojedyncze, kierunek patrzenia w lewo zgodny z osią) | — | bez zmian; zachować wzrok w LEWO na Tomka |
| 10 | **S2-F** | kamera na wysokości oczu zamiast „z dołu” | przyjęte („czytelne, nie poprawiam”) | — | jeśli ma być z dołu — referencja/plansza z niskiego punktu, samo słowo nie wystarcza (instrukcja §3) |
| 11 | **S2-G** (przyjęte „mimo”) | (a) kadr z boku pod kątem, nie z góry; (b) teczka leży NA papierach, nie w połowie pod nimi; (c) **kubek na biurku czarny, ceramiczny — w A i C Marta ma kubek na wynos** | właściciel: „G przyjęte bez poprawek obrazu (kubek zostaje)”; poprawiany był tylko dźwięk | — | przy regeneracji POPRAWIĆ: „her TAKEAWAY coffee cup (white paper cup with a lid, the same as in shots A and C), NOT a ceramic mug”; „top-down view”; „the yellow folder lies flat, HALF COVERED by papers” |
| 12 | **S2-H** (przyjęte „mimo”) | generator zrobił przenikanie (1,33–1,46 s) z planu ogólnego do bliskiego planu szafy, która jest już OTWARTA — samego otwierania nie widać (wbrew „No cut inside the clip” i „szafa zamknięta na starcie”) | właściciel: „ujęcie H zostaje bez poprawki” (zamknięcie sceny, 2026-12-05) | dźwięk otwarcia pominięty (nie ma czego udźwiękowić), zostało zamknięcie i podanie raportu | przy regeneracji POPRAWIĆ: jeden klip = jedna przestrzeń i jeden plan; zacząć klip PRZY szafie (zamknięta w pierwszej klatce), dojście z teczką nagrać osobno albo pominąć; szafa z JEDNYMI drzwiczkami, otwiera LEWĄ, zamyka LEWĄ, raport bierze PRAWĄ |
| 13 | **S2-I v1** `wideo/odrzucone/S2-I_v1_podwojny_Tomek.mp4` (0,6081 USD) | ujęcie „zza lewego ramienia Tomka”: generator zrobił z ramienia DRUGIEGO mężczyznę w jasnoniebieskiej koszuli; w kadrze dwóch Tomków | odrzucone przeze mnie przed pokazaniem; commit `5a415ab`; poprawka promptów I i J `d9c1b1f` | I v2: dwójka z boku, Tomek z lewej, Marta z prawej, „EXACTLY TWO people in the foreground (each appears ONCE); nobody close to the camera, no shoulder or head in the foreground” | żadnych ujęć zza ramienia w całej scenie; zdanie o dokładnie dwóch osobach w I i J; policzyć osoby i głowy w klatkach |
| 14 | **S2-I v2** (przyjęte) | usta Marty dopiero 2,9–8,1 s, krócej niż kwestia (6,64 s mowy) | przyjęte; kwestia od 2,6 s klipu, ostatnia klatka przytrzymana 0,4 s, żeby kwestia nie weszła w J | — | długą kwestię (ok. 6,6 s) zaczynać po 1 s zapasu bez akcji; „Marta speaks the whole line from 1.30 s to 8.01 s” — sprawdzić pomiar ust |
| 15 | **S2-J** (przyjęte) | „Co?” wcześniej niż okno (0,7–1,1 s zamiast 1,18); końcówka „Idę do sali.” już w odchodzeniu | przyjęte; zapas wycięty tylko 0,5 s | Marta odchodzi w prawo **W GŁĄB SALI, NIE przez drzwi**; drzwi zamknięte cały klip | zostawić zapis „NOT through the door”; skończyć kwestię przed odwróceniem się (okno 2,57–5,37, odwrót od ok. 5,0 s — zostawić 0,3 s luzu) |
| 16 | **S2-L v1** `wideo/odrzucone/S2-L_v1_przez_biurko.mp4` (0,6753 USD) | Marta przechodzi **przez biurko i krzesło** na pierwszym planie | właściciel (uwaga; cytat dosłowny: BRAK DANYCH; karta: „w v1 Marta przechodziła przez biurko i krzesło”) | v2: droga w wolnym przejściu, obejście końca rzędu, odsunięcie krzesła ręką, PHYSICAL RULE | patrz poz. 17 i 18 |
| 17 | **S2-L v2** `wideo/odrzucone/S2-L_v2_przez_dwa_biurka.mp4` (0,6753 USD) | przy ruchomej kamerze przechodzi przez **dwa biurka** (0,5–1,0 s i 3,0–3,75 s) i startuje **ze środka sali**, a nie od szklanych drzwi, przy których była rozmowa (I/J); moja kontrola oglądała tylko 2,5–6,5 s na pomniejszonych klatkach | właściciel (uwaga do v2; commit `d72d398`) | v3: TRYB KLATEK (pierwsza + ostatnia), kamera STATYCZNA, start przy szklanych drzwiach, krótka droga w LEWO po wolnej podłodze PRZED rzędem biurek (od strony kamery), za pustym krzesłem na pierwszym planie, 4,0–5,0 s odsuwa krzesło PRAWĄ ręką, 5,0–6,0 siada, raport na biurko | start postaci = miejsce z poprzedniego ujęcia (drzwi); kamera statyczna przy chodzeniu między meblami; klatka startowa + końcowa; „desks and chairs are solid … never pass through”; kontrola CAŁEGO klipu co 0,25 s w pełnej rozdzielczości + wycinek stóp/krzesła 10 kl./s |
| 18 | **S2-L v3** (przyjęte) | wynik kontroli: 0–1,5 s stoi przy drzwiach; 1,5–3,0 s idzie w lewo przed krzesłem (nogi zasłaniają krzesło, nic nie przenika); 3,25 s chwyta krzesło; ok. 5,6 s siada; do 10 s pracuje (plansze `klatki/S2-L_v3_kontrola_*.jpg`) | zamknięcie sceny 2026-12-05 | — | sprzeczność do usunięcia w poleceniu L: tekst mówi „her own office chair with the black backpack hanging on its back”, a klatka startowa (polecenie Seedream) ma plecak na krześle OBOK (prawym), jej krzesło puste i wsunięte — przy regeneracji napisać jak na klatce |
| 19 | Przegląd ECHO-103 przed generowaniem (11 pozycji w karcie) | oś akcji skakała (B vs D/E); zdanie „osoba N = Audio N” błędne w D; kwestie 0,18–0,30 s po starcie klipu; strój Marty w opisie („bluza, plecak”) ≠ referencja; szafy nie było na widoku S użytym w H; dźwięki krzesła i kroków przed ruchem; postacie tła podobne do bohaterów | właściciel: „Sprawdź na podstawie naszych poprawek ostatnich i wszystkich błędów … Żebyśmy nie musieli generować wielu poprawek.” (ECHO-103) | stałe zdania w każdym poleceniu (oś, mapa, strój z referencji, „none of them looks like Marta or Tomek”), jawne „Tomek (voice of Audio 1)”, osoba mówiąca pierwsza = Image 1, H na widoku `glowny` (szafa), efekty na zmierzone klatki | wszystkie te zdania zostają w poleceniach; patrz sek. 3 |
| 20 | Scenografia sekunda po sekundzie C–L (commit `69168b8`) | generator „dopowiada” akcję przy drzwiach, szafie, krześle, rekwizytach — S2-A trzy razy | rejestr ECHO-103; potem polecenie właściciela §14 (2026-12-06) | każde polecenie ma START, ruchy z sekundami i ręką, listę „NEVER: no door of any kind is opened or closed…, nobody runs, nobody enters or leaves…, no props appear or disappear, no extra hands” | przy regeneracji dodać listę NIGDY także do G, H, I, J, L (w obecnych poleceniach jest w C, D, E, F; I, J, L mają własne zakazy) |

### 2b. Wady przyjęte „mimo” — do poprawy przy regeneracji

| Ujęcie | Wada | Poprawka przy regeneracji |
|---|---|---|
| G | czarny ceramiczny kubek zamiast kubka na wynos z A i C | jawnie „takeaway paper cup with a lid, same as in A and C, NOT a ceramic mug” |
| G | kadr z boku zamiast z góry; teczka na papierach zamiast w połowie pod nimi | „top-down insert”, „half covered by papers” |
| H | przenikanie w środku klipu, szafa już otwarta, otwierania nie widać | klip zaczyna się przy zamkniętej szafie; dojście osobno; dźwięk otwarcia wtedy wraca |
| C | plecak na sąsiednim krześle (zamiast na swoim) i siadanie przed zdjęciem plecaka | wybrać jedną wersję (dotąd obowiązuje: krzesło obok) i opisać kolejność: kawa → plecak → siada |
| D | plecak na krześle Marty (sprzeczne z C i L) | plecak na krześle obok, jak w C i L |
| C, E | Marta w środku kadru, nie z prawej | „Marta on the RIGHT third of the frame” + referencja 3/4 lewo |
| F | kamera na wysokości oczu, nie z dołu | plansza/klatka z niskiego punktu |
| A | drzwi otwierane i zamykane ręką, nie łokciem (polecenie) | jedna spójna wersja z ręką i przełożeniem kubka/tabletu |
| B, C, D, I, J | ruch ust poza oknem (naprawione przesunięciem audio) | 1 s zapasu, okna z mowy netto, bez akcji przed mową; po generacji pomiar ust co 0,1 s |

### 2c. Dźwięk — odrzucone wersje (szczegóły w sek. 4)

| Co było | Uwaga właściciela | Rozwiązanie |
|---|---|---|
| tło `S6_tlo_PSE` | „brzmiał jak transformator” (karta, poprawka po odsłuchu A+B) | tło biurowe zamiast sali energetycznej |
| tło `S2_tlo_dyspozytornia_biuro.mp3` (wentylatory, monitory) | stały szum (nigdy poniżej -65 dB) — „szum” | `S2_tlo_biuro_czyste.mp3` (stuknięcia, kliknięcia, przerwy ciszy) |
| tło `S2_tlo_biuro_czyste.mp3` i 3 kolejne próby ElevenLabs | „cały czas coś buczy” — pasmo < 200 Hz tak głośne jak biuro (np. -56,6 vs -58,3 dB) | `S2_tlo_biuro_bez_buczenia.mp3` + filtry (sek. 4) |
| głosy suche mono na środku | „mówi jak z pudełka, ze środka” | najpierw dodałem odbicia sali L/P — odrzucone: głos ma być czysty, BEZ pogłosu (commit `9294550`) |
| stare nagrania Marty (plik 028, 024, 026, 023) | j.w. | 4 kwestie nagrane od nowa głosem „Alicja” (eleven_v4) |
| nowe nagrania Marty | nadal „pudło”, odbicia; biuro wygłuszone | izolator głosu ElevenLabs + korekcja -4 dB/400 Hz, +2 dB/3,5 kHz; tło ciszej o 40% (×3 → ×1,8) |
| kroki Marty w A | (odsłuch A+B) | usunięte, bez kroków w całej scenie |
| dźwięki wg starego planu (krzesło 13,9 s, kroki 49,6 s; `SCENA2_audio_FINAL.json`) | przed ruchem po zmianie podziału ujęć (ECHO-103 pkt 8) | efekty kładzione na zmierzone klatki gotowych klipów |
| podgląd A–D bez ścieżki audio | właściciel dostał ciszę | kontrola w skrypcie: strumień audio i `volumedetect` > -60 dB na każdym ujęciu |

---

## 3. Jak ma wyglądać — zasady stałe sceny 2

### 3.1 Geografia i widoki referencyjne (sala M02, tylko wersje `_PL_`)

- Referencje: `M02_PSE_SALA_PL_glowny` (kamera w narożniku SE przy szklanych drzwiach, ukośnie ku NW przez całą salę),
  `_PL_widok_N` (środek sali → telebim), `_PL_widok_E` (→ okna), `_PL_widok_S` (→ wejście, szklane drzwi), `_PL_widok_W`
  (→ biurko Marty i szafa). Stare widoki bez `_PL` mają mapę Japonii — nie używać.
- Przydział widoków: A, G, H — `glowny` (tylko na nim jest szara szafa); B, E — `widok_W`; C, F — `widok_N`; D — `widok_E`;
  I, J — `widok_S`; L — klatki v3 (kadr jak `glowny`).
- Telebim: ZIELONA spokojna mapa Polski (kontur Polski, wybrzeże u góry, bez napisów) przez całą scenę; nie zmienia koloru.
  Pomarańczowa/czerwona/zero day to inne sceny.
- Okna: wysokie okna wzdłuż prawej ściany w `glowny` (strona wschodnia).
- **Szklane drzwi** wejściowe: prawy brzeg kadru `glowny`, w narożniku przy oknach; dźwignia klamki widoczna przy lewej
  krawędzi skrzydła (odczyt z obrazu). Kierunek otwierania i strona zawiasów: BRAK DANYCH — ustalić na planszy.
  W A: zamknięte → otwarte → zamknięte. W I i J: ZAMKNIĘTE cały klip, nikt ich nie dotyka. W L: nikt ich nie otwiera.
- **Szara szafa** metalowa przy ścianie z lewej od telebimu (na `glowny`), JEDNE drzwiczki na zawiasach.
- **Biurko Marty (stałe, także dla sceny 5):** wg S2-L v3 — rząd biurek NAJBLIŻSZY szklanym drzwiom, prawy koniec rzędu,
  od strony okien. W L v3: dwa krzesła na końcu rzędu — lewe (jej) puste i wsunięte na starcie, prawe z czarnym plecakiem.
  `PLAN_scena5_szczegolowy.md` sek. 2 przyjmuje to samo stanowisko („to samo co w S2-L v3: rząd biurek najbliższy szklanym
  drzwiom, część rzędu od strony okien”, telefon stacjonarny w lewym tylnym rogu biurka jak w S2-L v3).
- Stanowisko Tomka: BRAK DANYCH (Tomek stoi z wydrukami między biurkami z lewej w A, B, D, F).

### 3.2 Oś akcji (ekran)

- **Tomek zawsze z LEWEJ kadru i patrzy w prawo; Marta zawsze z PRAWEJ i patrzy w lewo** (gdy są zwróceni do siebie).
  Zdanie w KAŻDYM poleceniu (stała `P` w `zbuduj_spec_scena2.py`).
- W H Tomek wchodzi w kadr z LEWEJ z raportem. W J Marta wychodzi PRAWĄ krawędzią w głąb sali (nie przez drzwi).
  W L idzie od drzwi (prawa strona) w LEWO do swojego krzesła.

### 3.3 Stroje (przepisane z obrazów referencyjnych, nie ze scenariusza)

| Postać | Opis w poleceniu | Referencje |
|---|---|---|
| Marta (ok. 38) | ciemnobrązowe włosy luźno związane z tyłu, ciemnografitowa kurtka na zamek, ciemna bluzka (w klatce L: ciemne spodnie) | `MARTA_38_glowny`, `_3_4_lewo` (patrzy w lewo) |
| Tomek (ok. 35) | jasnoniebieska koszula z podwiniętymi rękawami, ciemne spodnie | `TOMEK_35_glowny`, `_3_4_prawo` (patrzy w prawo) |
| Operatorzy w tle | kilka osób pracuje cicho; „none of them looks like Marta or Tomek”; daleko i mali w I/J | — |

### 3.4 Ciągłość rekwizytów

| Rekwizyt | A | B | C | D | E | F | G | H | I | J | L |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Kubek z kawą | na wynos, w PRAWEJ ręce Marty | — | 0,0–0,4 s na biurko | na biurku | na biurku (poza kadrem) | — | na biurku: **ma być na wynos** (wyszedł czarny ceramiczny) | — | — | — | na biurku |
| Tablet | w LEWEJ ręce | — | w obu dłoniach | w obu dłoniach | w dłoniach, wzrok w nim | — | leży na biurku | — | — | — | — |
| Plecak (czarny, mały) | na ramieniu | — | zdejmuje → na oparcie krzesła obok (wynik) | ma być na krześle obok (wyszedł na jej krześle) | — | — | — | Marta bez plecaka | — | — | wisi na krześle obok |
| Wydruki Tomka | w ręce | — | — | w ręce | — | w ręce | — | podaje raport | puste ręce | puste ręce | — |
| Żółta twarda teczka (bez napisu) | — | — | — | — | — | — | płasko na biurku, w połowie pod papierami → dłoń Marty z PRAWEJ bierze ją | w PRAWEJ ręce → na półkę w szafie | — | — | — |
| Raport | — | — | — | — | — | — | — | od 4,4 s w PRAWEJ ręce Marty | w prawej ręce | trzyma | niesie, odkłada na biurko |
| Szafa | — | — | — | — | — | — | — | zamknięta → otwiera LEWĄ → zamyka LEWĄ, zamknięta do końca | — | — | — |
| Szklane drzwi | zamknięte → otwarte → zamknięte | — | — | — | — | — | — | — | zamknięte | zamknięte | zamknięte |
| Krzesło Marty | — | — | odsunięte, siada | siedzi | siedzi | — | — | — | — | — | wsunięte → odsuwa PRAWĄ → siada |

### 3.5 Liczba osób

- A: Tomek + Marta + kilku operatorów w tle. B, F: tylko Tomek z bliska. C, E: tylko Marta. D: dwoje.
- G: tylko JEDNA dłoń Marty (od 3,5 s, z prawej krawędzi). H: Marta, od 4,0 s Tomek z lewej.
- I, J: **dokładnie dwie osoby na pierwszym planie, każda RAZ**; nikt blisko kamery, bez ramienia/głowy na pierwszym planie.
- L: Marta + operatorzy siedzący w tle; nikt inny nie chodzi.

### 3.6 Kamera

- Zróżnicowane plany (§11): ogólny z góry (A) → zbliżenie (B) → średni (C) → dwójka z boku z jazdą (D) → zbliżenie (E) →
  Tomek z dołu (F) → detal (G) → średni z podążaniem (H) → dwójki z boku (I, J) → ogólny (L).
- **Bez ujęć zza ramienia** (S2-I v1). **Statyczna kamera**, gdy postać chodzi między meblami (L) albo obsługuje drzwi.
- Jeden klip = jedna przestrzeń i jeden plan (S2-H). „No cut inside the clip” w każdym poleceniu (nie wystarcza samo).
- Bez napisów, liter na ekranach i papierach, logo, muzyki.

---

## 4. Dźwięk

Skrypt: `media/scena2/miks_podglad_scena2.py` (jedyne źródło prawdy; poprzednie miksy i `SCENA2_audio_FINAL.json` z 61 s są
nieaktualne). Wideo najpierw, potem audio dopasowane do zmierzonego ruchu ust; tempo nagrań bez zmian.

### 4.1 Kwestie

Głosy: nagrania właściciela z historii ElevenLabs. Tomek = „Maciej – Calm and Natural” (`media/elevenlabs_historia/`);
Marta = „Alicja” (eleven_v4), 4 kwestie nagrane od nowa i przepuszczone przez izolator głosu
(`media/elevenlabs_nowe/E01_S02_marta_czysta/izolowane/`).

| Ujęcie | Postać | Kwestia | Plik | Okno ust w poleceniu (czas klipu) | Zmierzony ruch ust (czas klipu) | Start pliku w scenie [s] |
|---|---|---|---|---|---|---|
| B | Tomek | „Dobry. Rogowiec znowu dał znać o sobie.” | `022_…T9VMZBk9HnTVi7GigAYv.mp3` (3,47 s) | 0,50–3,97 (bez zapasu) | ok. 1,9–4,7 | 11,84 |
| C | Marta | „Wiem. Widziałam wieczorem. Mamy Marcina na miejscu?” | `S2_MARTA_C_wiem.mp3` (4,00 s) | 1,20–5,25 | 2,2–5,4 | 16,35 |
| D | Tomek | „Od siódmej.” | `021_…WxOSkn8rclTHofDX38aS.mp3` (1,31 s; mowa netto 0,28–0,94) | 1,20–2,51 | 1,0–2,8 | 20,32 |
| E | Marta | „To czekamy na raport. Co innego?” | `S2_MARTA_E_raport.mp3` (2,30 s) | 1,20–3,31 | 1,1–2,4, pauza, 2,6–3,1 | 25,25 |
| F | Tomek | „Nic pilnego. Normalna środa.” | `030_…tPchUh1XZ1VlSF13Xutz.mp3` (2,59 s) | 1,23–3,63 | 1,3–2,2, pauza, 2,6–3,6 | 28,40 |
| I | Marta | „Słuchaj — ta koleżanka Agi Bryk ze studiów, Marta, ma na imię jak ja, dzwoniła ostatnio?” | `S2_MARTA_I_sluchaj.mp3` (6,97 s) | 1,30–8,01 | 2,9–8,1 | 42,96 |
| J | Tomek | „Co?” | `031_…f0UqNzqYf8HyC83PXKbC.mp3` (0,99 s) | 1,18–1,90 | 0,7–1,1 | 49,97 |
| J | Marta | „Nieważne, za dużo na głowie. Idę do sali.” | `S2_MARTA_J_niewazne.mp3` (3,27 s) | 2,57–5,37 | 2,4–4,0 (reszta w odchodzeniu) | 51,67 |

Obróbka głosu: `highpass=70`, mono na oba kanały (środek), głośność ×0,67; Marta dodatkowo `equalizer 400 Hz -4 dB`,
`3500 Hz +2 dB`. **Bez pogłosu i efektów.**

### 4.2 Efekty (na zmierzonych klatkach; filtr `highpass=120`)

| Efekt | Plik | Głośność | Start w scenie [s] | Klatka, do której pasuje |
|---|---|---|---|---|
| otwarcie szklanych drzwi | `elevenlabs_nowe/efekty/S2_drzwi_otwarcie.mp3` | ×0,2 | 5,41 | klik klamki ok. 5,6 s, otwieranie 5,6–6,2 s |
| zamknięcie szklanych drzwi | `S2_drzwi_zamkniecie.mp3` | ×0,2 | 8,20 | zatrzask ok. 8,6 s |
| krzesło (C) | `dzwieki_dodatkowe/S2_krzeslo.mp3` | ×0,6 | 15,18 | siadanie 1,25–1,5 s klipu C |
| teczka i papiery (G) | `S2_teczka_papiery.mp3` | ×0,35 | 34,20 | dłoń dotyka teczki 3,25–4,25 s klipu G |
| zamknięcie szafy (H) | `S2_szafa_zamkniecie.mp3` | ×0,1 | 39,26 | drzwiczki zamknięte ok. 3,4 s klipu H |
| podanie raportu (H) | `S2_raport_podanie.mp3` | ×0,6 | 40,31 | Marta bierze raport 4,25–4,5 s klipu H |
| krzesło (L) | `S2_krzeslo.mp3` | ×0,6 | 60,62 (5,35 s klipu L) | siadanie ok. 5,6 s |

Nieużywane: `S2_drzwi_szklane.mp3`, `S2_kroki_marty.mp3`, `S2_kroki_sala.mp3`, `S2_szafa_drzwiczki.mp3` (otwierania szafy
w H nie widać). Przy regeneracji H z widocznym otwarciem — dodać dźwięk otwarcia szafy na zmierzoną klatkę.

### 4.3 Tło bez buczenia

- Plik: `media/elevenlabs_nowe/efekty/S2_tlo_biuro_bez_buczenia.mp3` (22 s, ElevenLabs: tylko klawiatury, kliknięcia,
  kartki; wariant 2 z 3), zapętlany `-stream_loop`, ciągły przez całą scenę (każde ujęcie bierze kolejny odcinek tła).
- Filtry (już w pliku): 2× górnoprzepustowy 250 Hz, odszumianie `afftdn` -60 dB, dolnoprzepustowy 12 kHz. Wynik: pasmo
  < 200 Hz -85 dB (25 dB pod biurem), 9 przerw ciszy.
- Głośność ×1,8 (było ×3, „ciszej o 40%”); wejście 0,6 s w A, wyciszenie ostatnie 1,5 s w L.
- Kontrola każdego nowego tła: `lowpass=200` vs `highpass=200` (niskie pasmo ≥ 15 dB ciszej), `silencedetect=-65dB`
  (muszą być przerwy). ElevenLabs dokłada buczenie mimo zakazu w opisie.

### 4.4 Czego nie robić (odrzucone)

- tło sali energetycznej (`S6_tlo_PSE` — „brzmiał jak transformator”), tła z wentylatorami/klimatyzacją;
- dodany pogłos/odbicia na głosie („głos z pudełka”); suchy głos z nagrania z „pudłem” bez izolatora;
- kroki przy powolnym chodzie; efekty kładzione wg planu zamiast wg klatek;
- miks bez sprawdzenia ścieżki audio (S2-D).

---

## 5. Uwagi do regeneracji w lepszej jakości

### 5.1 Obrazy wejściowe pochodzące z klipów 480p — do odtworzenia

| Plik | Pochodzenie | Co zrobić |
|---|---|---|
| `media/scena2/klatki/S2-L_v3_ostatnia_klatka.jpg` (1708×960) | ostatnia klatka odrzuconego klipu **S2-L v2** (480p, powiększona) | nowa czysta klatka Seedream w docelowej rozdzielczości: Marta siedzi na swoim krześle przy biurku (rząd najbliżej szklanych drzwi, koniec od strony okien), raport na biurku, plecak na krześle obok, mapa Polski |
| `media/scena2/klatki/S2-L_v3_pierwsza_klatka.jpg` (1708×960) | edycja Seedream (`generuj_pierwsza_klatke_L.py`) obrazu `koniec_1708.jpg` (ta sama klatka końcowa v2 z 480p; pliku nie ma w repozytorium — BRAK DANYCH) + `MARTA_38_glowny` | wygenerować od nowa na bazie `M02_PSE_SALA_PL_glowny` (2560×1440), nie z klatki 480p; Marta stoi na wolnej podłodze tuż za szklanymi drzwiami z raportem w prawej ręce; jej krzesło puste i wsunięte, plecak na krześle obok |

Pozostałe ujęcia (A–J) są w trybie referencji: sala `M02_PSE_SALA_PL_*` (2560×1440) i postacie — można użyć ponownie.
Nagrania referencyjne głosu: `media/scena2/ref_audio/marta_ref.mp3`, `tomek_ref.mp3`.

### 5.2 Fragmenty poleceń do wzmocnienia (względem `PROMPTY_sceny_2.md`)

- **A:** pełny opis drzwi (README §3 pkt 2): strona zawiasów i klamki, kierunek, „NO door closer”, którą ręką otwiera
  (z kubkiem w prawej i tabletem w lewej — co przekłada) i którą zamyka za sobą; najlepiej plansza z klatką drzwi (§16, §18).
  Powolny chód, bez kroków.
- **B:** 1 s zapasu (generować 6 s, okno 1,50–4,97), jak w C–J.
- **C:** akcje (kawa, plecak, siadanie) skończone przed 1,0 s albo okno przesunięte o czas akcji; jedna wersja plecaka.
- **D:** „one short line, mouth moves only about 0.7 s” (mowa netto 0,66 s); plecak na krześle obok; kubek na wynos widoczny.
- **F:** kadr z dołu wymuszony obrazem (plansza), nie słowem.
- **G:** kubek na wynos (nie ceramiczny), kadr z góry, teczka w połowie pod papierami, lista NIGDY.
- **H:** zacząć przy zamkniętej szafie; bez dojścia z daleka w tym samym klipie; lista NIGDY.
- **I/J:** zostawić „EXACTLY TWO people… no shoulder or head in the foreground”; żadnych ujęć zza ramienia.
- **J:** kwestia Marty skończona przed odwróceniem się; „walks INTO the room to the right, NOT through the door”.
- **L:** usunąć sprzeczność „her own office chair with the black backpack” → „her own chair is EMPTY and pushed in; the
  black backpack hangs on the neighbouring chair to its right” (jak na klatce startowej).
- Wszędzie: oś (Tomek lewo / Marta prawo), mapa Polski zielona, „none of them looks like Marta or Tomek”, stroje z referencji.

### 5.3 Kontrola po generacji (bez zmian)

Cały klip od 0 s w pełnej rozdzielczości co 0,25 s; przy chodzeniu wycinek stóp/krzesła 10 kl./s; policzyć osoby i głowy
(I, J), dłonie (G); telebim (Polska, zielony); drzwi (A, I, J, L); szafa (H); rekwizyty z tabeli 3.4; usta na wycinku co
0,1 s i przesunięcie plików audio; po miksie: strumień audio i poziom > -60 dB każdego ujęcia.

### 5.4 Sprawy otwarte

- Brak plików meta dla klipów sceny 2: polecenia w `PROMPTY_sceny_2.md` są odtworzone ze specyfikacji
  (`spec_scena2_flash480.json`, ostatnia wersja = przyjęte klipy). Dla A, I i L istniały wcześniejsze wersje polecenia;
  wersja w specyfikacji odpowiada klipom przyjętym (A v3, I v2, L v3) — sprawdzić z kartą przed użyciem.
- Plik S2-A v2 nie został zachowany; cytatów właściciela do A v2 i S2-L v1/v2 nie ma w repozytorium (BRAK DANYCH).
- Ujęcie A v1 i K02 leżą w `wideo/`, nie w `wideo/odrzucone/` (niespójne z konwencją; tylko porządek).
- Strona zawiasów szklanych drzwi i kierunek ich otwierania — nieustalone (BRAK DANYCH); ważne także dla scen 5, 6, 11, 14.
- Stanowisko Tomka w sali — nieustalone (BRAK DANYCH).

## 6. Poprawki dokumentów 2026-12-06

- **S2-L, plecak:** polecenie mówiło, że czarny plecak wisi na oparciu krzesła Marty. Pierwsza klatka pokazuje plecak na sąsiednim krześle (po prawej), a krzesło Marty jest puste i wsunięte pod biurko. Tekst polecenia w `media/scena2/zbuduj_spec_scena2.py` poprawiony tak, żeby zgadzał się z klatką.

## 7. Rozbieżności zostają w filmie — scenariusz dopasowany (właściciel 2026-12-06, odpowiedź 5, ECHO-110)

Cytat: „5 — zostawiamy i poprawiamy w ten sposób scenariusz, jak mamy we filmie”.
- **G (teczka):** w filmie czarny ceramiczny kubek, teczka leży na papierach, ujęcie z boku — scenariusz poprawiony na to.
- **H (szafa):** w filmie szafa już otwarta na początku ujęcia, otwierania nie ma — scenariusz poprawiony na to.
- **D (plecak):** w filmie Marta najpierw siada, potem wiesza plecak — scenariusz poprawiony na tę kolejność.
- Przy regeneracji w lepszej jakości odtwarzać to, co jest w filmie (nie starą wersję scenariusza).

## 8. Kwestia Marty przy drzwiach (właściciel 2026-12-06, seria 2 odp. 12A, ECHO-111)

- Scenariusz: „Słuchaj — Aga Bryk dzwoniła ostatnio?” zamiast „ta koleżanka Agi Bryk ze studiów, Marta, ma na imię jak ja, dzwoniła ostatnio?”.
- W obecnym filmie jest stara kwestia. Nowe nagranie (głos Marty) i synchronizacja ust — dopiero przy regeneracji, po pytaniu kontrolnym (zasada: film = prawda).
- **Nagranie wybrane (2026-12-06):** `media/elevenlabs_nowe/E01_S02_marta_czysta/izolowane/S2_MARTA_I_aga.mp3` (próba 3, 3,00 s, mowa 0,22–2,74 s). Przy regeneracji ujęcia I okno ust ok. 2,5 s (zamiast 1,30–8,01).

## 9. Poprawki na następną wersję (właściciel 2026-12-06, ECHO-114)

1. **Ciągłość plecaka:** w filmie plecak najpierw jest obok Marty / na krześle obok, a potem nagle wisi na jej krześle (L). Przy regeneracji: od powieszenia plecak cały czas na oparciu krzesła OBOK Marty, w każdym ujęciu (C, D, G, H, L) ten sam stan.
2. **Pełna sala:** dźwięk to gwar i stukot klawiatur, a w kadrze prawie nikogo. Przy regeneracji: w ujęciach A, D, H, L prawie wszystkie stanowiska zajęte przez pracujących dyspozytorów, jedno wolne — Marty. Dopisać do poleceń „the room is almost full: nearly every desk is occupied by a dispatcher working at the keyboard; only Marta's desk is free”.

## 10. Nowa kwestia Marty w filmie (ECHO-120/121, 2026-12-06)
- Ujęcie I w filmie = `media/scena2/wideo/S2-I_aga.mp4`: S2-I od 1,0 s, odcinek 0–3,75 s zwolniony ×1,3 + 3,75–4,25 s; 5,375 s. Kwestia „Słuchaj, Aga Bryk dzwoniła ostatnio?” (`S2_MARTA_I_aga.mp3`, take3) od 2,17 s w ujęciu, mowa 2,38–4,92 s, usta ok. 2,25–4,75 s.
- Scena 2 = 62,2 s (I 41,3–46,7, J 46,7–52,2, L 52,2–62,2). Skrypt: `media/scena2/miks_podglad_scena2.py`.
- Przy regeneracji w innym stylu: ujęcie I generować od razu jako ok. 5,4 s z jednym oknem ust ok. 2,3–4,8 s (zamiast zwalniania).
