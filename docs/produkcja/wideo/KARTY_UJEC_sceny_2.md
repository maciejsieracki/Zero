# E01_SCENA02_ADAM — Centrum dyspozytorskie PSE („Normalna środa”) — karty ujęć (wersja 3)

> **ZERO-DOC-12/R1** · S03. Tomek mówi What? raz. Marta zachowuje kobiecy głos. W razie rozbieżności pierwszeństwo mają [decyzje montażowe](../../../docs/produkcja/ODCINKI_01_02_MONTAZ.md) i [testy Q01–Q15](../../../docs/produkcja/QA_ODCINKI_01_02.md). Starsze zatwierdzenia dotyczą ówczesnych wersji.


Stan: **do akceptacji właściciela; nic z tej wersji nie wygenerowano.** Przegląd wg rejestru błędów scen 00–01 (instrukcja §12) wykonany 2026-12-05 (ECHO-103).
Pliki: specyfikacja `media/scena2/spec_scena2_flash480.json` budowana skryptem `media/scena2/zbuduj_spec_scena2.py` (zmiany TYLKO w skrypcie, potem przebudowa); referencje sali z mapą Polski `media/scena2/spec_ref_M02_mapa_Polski.json`. Poprzednie wersje: `spec_scena2_flash480_v1_statyczne.json`.
Audio: `media/scena2/SCENA2_audio_FINAL.mp3` (61 s) — kwestie bez zmiany tempa.

## Wyniki przeglądu (co poprawiłem przed generowaniem)
| # | Problem znaleziony w przeglądzie | Ryzyko | Poprawka |
|---|---|---|---|
| 1 | **Na telebimie we wszystkich referencjach sali jest mapa Japonii**, nie Polski (także w nagranym ujęciu A i rezerwowym K02) | widz od razu zobaczy „Japonię” | 5 obrazów sali poprawionych na mapę Polski (Seedream, ok. 0,22 USD) przed wideo; ujęcie A nagrane od nowa; K02 i stare A tylko w archiwum |
| 2 | Szafa na teczkę: brak szafy na widoku S użytym w H | model dorobi inną szafę/pokój | H na widoku `glowny` (szara szafa przy ścianie jest na obrazie) |
| 3 | Oś akcji: w B Tomek patrzy w prawo, a w D/E Marta była po lewej i patrzyła w prawo | „skaczące” strony przy cięciach | stała zasada w KAŻDYM prompcie: Tomek zawsze z LEWEJ kadru, Marta z PRAWEJ |
| 4 | Przypisanie głosu: zdanie „osoba N = Audio N” było błędne w D (obraz 1 = Marta, audio 1 = Tomek) | zły głos / mówi zła osoba | w każdym ujęciu jawnie „Tomek (voice of Audio 1)”, kolejność obrazów = osoba mówiąca pierwsza |
| 5 | Kwestie zaczynały się 0,18–0,30 s po starcie klipu | pierwsze klatki generatora są najsłabsze, ruch ust nie trafia | 1 s zapasu na początku klipu w C, D, E, F, I, J (okna przesunięte o +1 s); zapas wycinamy w montażu |
| 6 | Strój Marty w opisie („bluza, plecak”) ≠ referencja (ciemnografitowa kurtka na zamek) | niespójny wygląd między ujęciami | opis = referencja; plecak tylko jako rekwizyt w A i C |
| 7 | Ciągłość rekwizytów: plecak, kawa, tablet, raport | rekwizyty pojawiają się/znikają | plecak od C na oparciu krzesła; kawa od C na biurku; tablet zostaje na biurku od G; raport od H do L w ręce Marty |
| 8 | Dźwięki nie zgadzają się z nowym podziałem: krzesło 13,9 s (Marta siada dopiero w C ok. 14,4–14,8 s); kroki 49,6 s (Marta jeszcze mówi, wychodzi ok. 50,9 s) | dźwięk przed ruchem | po wideo: krzesło → ok. 14,5 s, kroki → ok. 50,9 s (przesunięcie bez zmiany tempa; dokładnie wg pomiaru klatek) |
| 9 | Statyczne ujęcie A wbrew poleceniu o ruchu kamery | „sucho” | A z powolnym zjazdem kamery i wejściem Marty przez szklane drzwi po prawej |
| 10 | Postacie tła podobne do bohaterów | pomyłka widza | „none of them looks like Marta or Tomek” |
| 11 | Wyjście Marty w J | znikanie | wychodzi z kadru w prawo celowo (cięcie na L), w L widoczna do końca |

## Karty ujęć
Wspólne: sala jak na referencji `M02_PSE_SALA_PL_*` (biurka, monitory, okna, sufit, szklane drzwi, szara szafa), telebim z ZIELONĄ spokojną mapą Polski przez całą scenę; Tomek zawsze z lewej, Marta z prawej; tło bez osób podobnych do bohaterów; bez napisów i muzyki; słuchacz ma zamknięte usta. „Zapas” = sekundy na początku klipu wycinane w montażu; okna mowy podane w czasie klipu (z zapasem).

| Ujęcie | Czas w scenie | Plan / kąt / ruch | Referencje (obrazy; głos) | Akcja i okna mowy (czas klipu) | Czego nie może być | Ostatnia klatka | Zapas / gen. | Koszt |
|---|---|---|---|---|---|---|---|---|
| A | 0–10,0 | ogólny z góry, powolny zjazd i najazd | Marta, Tomek, sala `glowny` | Tomek z lewej z wydrukami; drzwi szklane z prawej ZAMKNIĘTE na starcie; ok. 6,0 s Marta OTWIERA drzwi (łokciem, kawa w prawej, tablet w lewej, plecak na ramieniu), wchodzi powoli; ok. 7,5 s ZAMYKA je za sobą (zamknięte do 8,0 s); ok. 9 s Tomek odwraca głowę. Dźwięk: otwarcie i zamknięcie drzwi kładzione na klatki z gotowego klipu | mapa Japonii, rozmowa | Marta w sali, Tomek patrzy na nią | 0 / 10 s | 0,67 |
| B | 10,0–14,17 | zbliżenie średnie Tomka, lekko z dołu, najazd | Tomek + 3/4 prawo, `widok_W`; głos Tomka | 0,2 s kiwa głową w prawo; **0,50–3,97** „Dobry. Rogowiec znowu dał znać o sobie.” | ruch ust poza oknem | patrzy w prawo | 0 / 5 s | 0,34 |
| C | 14,17–18,62 | średni Marty z przodu z lewej, najazd do półzbliżenia | Marta + 3/4 lewo, `widok_N`; głos Marty | 0–1,6 siada, kawa na biurko, plecak na oparcie, wzrok w tablecie; **1,20–5,25** „Wiem. Widziałam wieczorem. Mamy Marcina na miejscu?” | odrywanie wzroku | siedzi, tablet | 1 / 6 s | 0,40 |
| D | 18,62–23,3 | dwójka z boku, jazda wzdłuż biurka | Tomek, Marta, `widok_E`; głos Tomka | **1,20–2,51** Tomek „Od siódmej.”; ok. 3,5 s Marta lekko kiwa głową | Marta mówi | oboje | 1 / 6 s | 0,40 |
| E | 23,3–26,1 | zbliżenie twarzy Marty 3/4 z lewej, minimalny najazd | Marta + 3/4 lewo, `widok_W`; głos Marty | 0,9 s podnosi wzrok w lewo; **1,20–3,31** „To czekamy na raport. Co innego?” | — | wraca do tabletu | 1 / 4 s | 0,27 |
| F | 26,1–29,2 | Tomek z dołu, telebim z mapą Polski za nim, statyczna | Tomek + 3/4 prawo, `widok_N`; głos Tomka | wzrusza ramionami; **1,23–3,63** „Nic pilnego. Normalna środa.” | zmiana koloru mapy | usta zamknięte | 1 / 5 s | 0,34 |
| G | 29,2–34,0 | detal z góry, najazd na żółtą teczkę | Marta, `glowny` | raporty, kawa, tablet, żółta twarda teczka płasko w połowie pod papierami; 3,5 s dłoń Marty z prawej bierze teczkę | napis na teczce | teczka w dłoni | 0 / 5 s | 0,34 |
| H | 34,0–38,7 | średni, kamera podąża bokiem | Marta, Tomek, `glowny` (szafa) | idzie bez plecaka do szarej szafy; 1,0 otwiera; chowa teczkę; drzwiczki **1,6–3,6** (dźwięk szafy 35,6–37,6 s); 4,0 Tomek z lewej podaje raport, 4,4 bierze | rozmowa, inna szafa | raport w ręce | 0 / 5 s | 0,34 |
| I | 38,7–46,3 | podąża do szklanych drzwi, potem dwójka zza lewego ramienia Tomka | Marta, Tomek, `widok_S`; głos Marty | 0–1,0 idzie z raportem; 1,0 staje przy Tomku; **1,30–8,01** „Słuchaj — ta koleżanka Agi Bryk ze studiów, Marta, ma na imię jak ja, dzwoniła ostatnio?” | Tomek rusza ustami | Tomek zdziwiony | 1 / 9 s | 0,61 |
| J | 46,3–51,2 | kontrplan zza prawego ramienia Marty na Tomka | Tomek, Marta, `widok_S`; głosy Tomka i Marty | **1,18–1,90** Tomek „Co?”; **2,57–5,37** Marta „Nieważne, za dużo na głowie. Idę do sali.” (macha ręką); 5,6 wychodzi w prawo | — | Tomek sam przy drzwiach | 1 / 6 s | 0,40 |
| L | 51,2–61,0 | ogólny z góry, odjazd i wznoszenie | Marta, `glowny` | wraca z raportem między biurkami, siada ok. **5,8 s** (krzesło 57,0 s), zwraca się do monitorów | Marta znika | Marta mała przy biurku | 0 / 10 s | 0,67 |

**Koszt:** referencje 0,22 USD + 11 ujęć (71 s) 4,77 USD = **ok. 5,0 USD**. Już wydane na scenę 02 i odrzucone (mapa Japonii, statyka): S2-A 0,68 + S2-K02 0,74 USD (archiwum).

## Kolejność pracy
1. Referencje sali z mapą Polski (5 obrazów) → sprawdzam (mapa, brak napisów, szafa, drzwi) → pokazuję.
2. Ujęcia po jednym, w kolejności A, B, C…; każde: arkusz klatek co 0,8 s + ostatnia, oś (Tomek lewo/Marta prawo), mapa Polski, strój, rekwizyty, pomiar ust na zbliżeniach → pokazuję właścicielowi. Poprawiamy tylko wskazane ujęcie.
3. Po akceptacji wszystkich: montaż (wycięcie zapasu), przesunięcie dźwięków krzesła i kroków wg klatek, plik `media/E01_ADAM_do_testow/E01_SCENA02_ADAM_Centrum_PSE_Normalna_sroda.mp4`.

## Poprawka dźwięku po odsłuchu A+B (właściciel, 2026-12-05)

- Tło sceny 2: zamiast `S6_tlo_PSE` (brzmiał jak transformator) — `media/elevenlabs_nowe/efekty/S2_tlo_dyspozytornia_biuro.mp3` (22 s: wentylatory komputerów, monitory, klawiatury, kliknięcia, cichy gwar biura), głośność ×2,8, ciągłe przez kolejne ujęcia (A: 0–10,04 s, B: 10,04–15,09 s; dalej zapętlone z przenikaniem).
- Kroki Marty w A usunięte (idzie powoli — bez dźwięku butów). `S2_kroki_marty.mp3` i `S2_kroki_sala.mp3` nie są używane w scenie 2. Drzwi szklane zostają.

## Ujęcie A v3 — drzwi otwierane i zamykane (właściciel, 2026-12-05)

- Nowy klip S2-A (0,6753 USD), prompt z jawną akcją drzwi. Odczyt z klatek: drzwi zamknięte na starcie; ok. 5,2 s Marta za szybą łapie klamkę; 5,6–6,2 s otwiera; 6,6 s jest w środku; 8,0–8,6 s domyka drzwi ręką za sobą.
- Dźwięk: `S2_drzwi_otwarcie.mp3` (klik klamki na 5,6 s), `S2_drzwi_zamkniecie.mp3` (zatrzask ok. 8,6 s), oba ×0,2 (szczyt poniżej głosu); tło biura jak wyżej; bez kroków. Stary `S2_drzwi_szklane.mp3` nieużywany.

## Scenografia sekunda po sekundzie C–L (przegląd przed generowaniem, 2026-12-05)

Wszystkie poniższe ustalenia są wpisane w prompty (`zbuduj_spec_scena2.py`); każdy prompt kończy lista „NIGDY” (żadne drzwi poza opisanymi, nikt nie biegnie, rekwizyty nie znikają).

| Ujęcie | Ryzyko znalezione | Ustalenie w prompcie |
|---|---|---|
| C | siadanie (krzesło mogło odjechać/zniknąć), kolejność rąk z kawą, tabletem i plecakiem | start: stoi przy odsuniętym krześle, kawa w PRAWEJ, tablet w LEWEJ, plecak na ramieniu; 0,0–0,4 kawa na biurko; 0,4–0,9 plecak na oparcie; 0,9–1,6 siada; potem siedzi, wzrok w tablecie |
| D | Marta mogła wstać / Tomek odejść | oboje na miejscach cały klip; Tomek z wydrukami, kawa i plecak bez zmian |
| E | — | wzrok: w dół → 0,9 s na Tomka → po kwestii z powrotem w tablet |
| F | mapa zmienia kolor, Tomek idzie | stoi, wydruki w ręce, wzruszenie ramion 1,1 s, mapa ZIELONA |
| G | druga ręka, znikający tablet/kawa | tylko jedna dłoń z prawej od 3,5 s; 3,5–4,2 odsuwa papiery; 4,2–5,0 bierze teczkę |
| H | **drzwiczki szafy** (jak drzwi w A) | szafa z JEDNYMI drzwiczkami, zamknięta na starcie; 0,9–1,5 otwiera LEWĄ ręką; 1,5–2,4 teczka na półkę; 2,4–3,6 zamyka, zamknięta do końca; 4,0 Tomek z lewej z raportem, 4,4 Marta bierze PRAWĄ. Dźwięk: otwarcie i zamknięcie szafy kładzione na klatki |
| I | **szklane drzwi wyjściowe** w kadrze — ktoś mógł je otworzyć/przejść | drzwi ZAMKNIĘTE cały klip, nikt ich nie dotyka; Tomek z pustymi rękami, Marta z raportem |
| J | Marta „wychodzi w prawo” — mogła wyjść przez drzwi | drzwi zamknięte; „Idę do sali” = odchodzi w prawo W GŁĄB SALI, NIE przez drzwi; spokojnie |
| L | siadanie, plecak/kawa | plecak wisi na krześle, kawa na biurku; 0–5,0 idzie; 5,0–5,8 siada; raport na biurko. Dźwięk krzesła na klatki |

## Ujęcie C — wynik (2026-12-05)

- Klip S2-C 6 s (0,4063 USD), scenografia sekunda po sekundzie. Odczyt z klatek: 0,75–1,25 s kawa na biurko; 1,25–1,5 s siada; 1,5–2,75 s zdejmuje plecak już na siedząco i wiesza go na **sąsiednim krześle** (z lewej kadru), nie na swoim oparciu — kolejność odwrócona względem promptu, ale czytelna; od 3,0 s siedzi z tabletem. Marta w środku kadru (nie z prawej) — ujęcie pojedyncze, oś nie cierpi.
- Usta (wycinki co 0,1 s): „Wiem.” 2,2–2,4; „Widziałam wieczorem.” ok. 3,3–3,9; „Mamy Marcina na miejscu?” ok. 4,5–5,4 → ok. 1,0 s później niż okno 1,20 (mimo zapasu). Naprawa bez kosztów: plik 028 wchodzi w 2,2 s klipu (= 1,2 s po wycięciu zapasu); pauzy w pliku (0,58–0,82 i 1,95–2,38) trafiają w zamknięte usta.
- Dźwięk: tło biura 15,09–20,09, krzesło (`dzwieki_dodatkowe/S2_krzeslo.mp3`, ×0,6) przy siadaniu. Zapas 1 s wycięty → `media/scena2/montaz/S2-C_z_dzwiekiem.mp4` (5,0 s); podgląd `S2_podglad_A-C.mp4` (20,15 s).
- Ciągłość dla D i L poprawiona w promptach: plecak wisi na krześle OBOK krzesła Marty.

## Ujęcie D — wynik (2026-12-05)

- Klip S2-D 6 s (0,4063 USD). Oboje na miejscach, Tomek z wydrukami z lewej, Marta siedzi z prawej z tabletem, mapa Polski na ścianie z lewej — zgodnie ze scenografią. Odstępstwo: plecak wisi na oparciu krzesła MARTY (w C — na krześle obok); kubek z kawą słabo widoczny.
- Usta Tomka: ruch ok. 1,0–2,8 s (dłużej niż kwestia „Od siódmej.”, która w pliku 021 trwa netto 0,66 s: 0,28–0,94). Przyczyna: okno w karcie 1,20–2,51 liczone z DŁUGOŚCI PLIKU (1,31 s), nie z mowy netto. Ustawienie: mowa w 1,45–2,11 s klipu (środek ruchu ust).
- Dźwięk: tło biura 20,09–25,09 (zapętlenie z przenikaniem 0,15 s na 22,04). Zapas 1 s wycięty → `S2-D_z_dzwiekiem.mp4`; podgląd `S2_podglad_A-D.mp4` (25,15 s).

- Okna ust E, F, I, J przeliczone z mowy netto (pliki 024, 030, 026, 031, 023 — mowa od 0 s, koniec bez ciszy): E 1,20–3,31; F 1,23–3,63; I 1,30–8,01; J Tomek 1,18–1,90, Marta 2,57–5,37.

## Ujęcie E — wynik (2026-12-05)

- Klip S2-E 4 s (0,2718 USD). Zbliżenie Marty, patrzy w lewo w stronę Tomka (kierunek zgodny z osią), po kwestii opuszcza wzrok. Twarz bliżej środka/lewej kadru — zbliżenie pojedyncze, oś nie cierpi.
- Usta: 1,1–2,4 s, pauza 2,5–2,6, 2,6–3,1 s, zamknięte od 3,2 → plik 024 wchodzi w 1,1 s klipu (pauza w pliku 1,20–1,46 trafia w zamknięte usta).
- Dźwięk: tło 25,09–28,09 (zapętlenie `-stream_loop`). Zapas 1 s wycięty → `S2-E_z_dzwiekiem.mp4` (3,0 s); podgląd `S2_podglad_A-E.mp4` (28,15 s). Kontrola audio wszystkich ujęć A–E: ścieżka obecna, poziomy -43…-31 dB.

## Poprawka brzmienia głosów (właściciel: „mówi jak z pudełka, ze środka”, 2026-12-05)

- Głosy to nagrania właściciela z historii ElevenLabs (Flows, eleven_v4): Marta = „Alicja” (ldzFbnOs5w23MLcNBXQx), Tomek = „Maciej – Calm and Natural” (Felxk19qinu917ocW9Ma) — nic nie generowałem.
- Przyczyna: suchy głos mono, dokładnie na środku, bez akustyki sali, na tle szerokiego stereo biura. Poprawka: filtr 90 Hz + krótkie odbicia sali, różne w lewym i prawym kanale (głos „siedzi” w pomieszczeniu). Miks A–E w jednym skrypcie `media/scena2/miks_podglad_scena2.py` (z kontrolą obecności audio).

## Ujęcie F — wynik (2026-12-05)

- Klip S2-F 5 s (0,3391 USD). Tomek stoi z lewej, patrzy w prawo, wydruki w ręce, lekki uśmiech; za nim zielona mapa Polski. Kamera bardziej na wysokości oczu niż „z dołu” — czytelne, nie poprawiam.
- Usta: 1,3–2,2 s, pauza 2,3–2,5, 2,6–3,6 s → plik 030 wchodzi w 1,25 s klipu (pauza w pliku 1,10–1,41 trafia w zamknięte usta).
- Po wycięciu zapasu 3,2 s; tło 28,09–31,29. Podgląd `S2_podglad_A-F.mp4` (31,35 s); starsze podglądy A-B…A-E usunięte (zastąpione).

## Ujęcie G — wynik (2026-12-05)

- Klip S2-G 5 s (0,3391 USD). Żółta teczka bez napisu leży na papierach; ok. 2,5 s dłoń Marty (ciemny rękaw) wchodzi z prawej, 3,25–4,25 s dotyka teczki, 4,5–4,75 s ją podnosi. Jedna dłoń, telebim z zieloną mapą Polski w tle.
- Odstępstwa: kadr z boku pod kątem, nie z góry; teczka leży NA papierach (nie w połowie pod nimi); **kubek na biurku jest czarny, ceramiczny — w A i C Marta ma kubek na wynos** (błąd ciągłości rekwizytu).
- Dźwięk: `S2_teczka_papiery.mp3` (szelest papieru i teczki, ×0,35, wejście dźwięku ok. 3,5 s); tło 31,29–36,29. Podgląd `S2_podglad_A-G.mp4` (36,36 s).

## Nowe tło i czysty głos Marty (właściciel, 2026-12-05)

- **Tło:** stare `S2_tlo_dyspozytornia_biuro.mp3` usunięte (stały szum — nigdy nie schodziło poniżej -65 dB). Nowe `media/elevenlabs_nowe/efekty/S2_tlo_biuro_czyste.mp3` (ElevenLabs, 22 s: pojedyncze stuknięcia klawiatur, kliknięcia, daleki cichy gwar; między dźwiękami prawie cisza — 13 przerw > 0,3 s poniżej -65 dB; bez buczenia, wentylatorów, klimatyzacji, szumu), głośność ×4, zapętlane.
- **Marta:** 4 kwestie sceny 2 nagrane od nowa w ElevenLabs głosem „Alicja” (eleven_v4, te same teksty i znaczniki): `media/elevenlabs_nowe/E01_S02_marta_czysta/tts/S2_MARTA_{C_wiem,E_raport,I_sluchaj,J_niewazne}.mp3` (koszt 0,0279 USD w kredytach). Pauzy prawie identyczne jak w starych nagraniach → te same wejścia w C (1,20 s) i E (0,10 s) trafiają w usta.
- **Głosy bez pogłosu:** usunięte moje echo sali; głos czysty (tylko filtr 70 Hz), na środku.
- G przyjęte przez właściciela bez poprawek obrazu (kubek zostaje); poprawiany był tylko dźwięk (2026-12-05).

## Ujęcie H — wynik (2026-12-05)

- Klip S2-H 5 s (0,3391 USD). 0–1,3 s Marta idzie z żółtą teczką (szeroki plan sali); **1,33–1,46 s generator zrobił przenikanie do bliskiego planu szafy, która jest już OTWARTA** — samego otwierania nie widać (wbrew „No cut inside the clip” i „szafa zamknięta na starcie”); 1,5–2,5 s kładzie teczkę na półkę; 3,1–3,4 s zamyka drzwiczki (zamknięte od 3,4); 3,5 s Tomek wchodzi z lewej z raportem; 4,25–4,5 s Marta bierze raport.
- Dźwięk: `S2_szafa_zamkniecie.mp3` (zatrzask na 3,4 s, ×0,1), `S2_raport_podanie.mp3` (szelest kartek ok. 4,3 s, ×0,6); bez dźwięku otwierania (otwarcia nie widać); tło 36,29–41,29. Podgląd `S2_podglad_A-H.mp4` (41,36 s).

## Tło bez buczenia (właściciel: „cały czas coś buczy”, 2026-12-05)

- Pomiar: w poprzednim tle (i w każdej z 3 nowych prób ElevenLabs) pasmo poniżej 200 Hz było tak głośne jak samo biuro (np. -56,6 vs -58,3 dB) — to jest to buczenie; ElevenLabs dokłada je mimo zakazu w opisie.
- Nowe tło `media/elevenlabs_nowe/efekty/S2_tlo_biuro_bez_buczenia.mp3`: tylko klawiatury, kliknięcia, kartki (wariant 2 z 3) + filtr: 2× górnoprzepustowy 250 Hz, odszumianie (afftdn -60 dB), dolnoprzepustowy 12 kHz. Wynik: pasmo < 200 Hz -85 dB (o 25 dB ciszej niż biuro), 9 przerw ciszy. Głośność ×3. Efekty (drzwi, szafa, kartki) też z filtrem 120 Hz. W gotowych ujęciach niskie pasmo 17–24 dB poniżej reszty. Dialogi bez zmian (przyjęte).

## Ujęcie I v1 — ODRZUCONE przeze mnie (2026-12-05)

- Klip S2-I 9 s (0,6081 USD). Błąd krytyczny: ujęcie „zza lewego ramienia Tomka” — generator zrobił z ramienia drugiego mężczyznę w jasnoniebieskiej koszuli, podobnego do Tomka, a obok stoi „prawdziwy” Tomek → w kadrze dwóch Tomków. Klip w `media/scena2/wideo/odrzucone/S2-I_v1_podwojny_Tomek.mp4` (+ arkusz klatek). Nie użyty.
- Poprawka w promptach I i J (J miało to samo ryzyko „zza ramienia Marty”): dwójka z boku, Tomek z lewej, Marta z prawej, „EXACTLY TWO people… each appears ONCE… no shoulder or head in the foreground”.

## Głos Marty bez „pudła” + ciszej tło (właściciel, 2026-12-05)

- Właściciel: głos Marty brzmi jak w pudle z odbiciami; biuro jest wygłuszone. Nowe nagrania z ElevenLabs („Alicja”) nadal miały ten charakter — to cecha samego głosu/nagrania, nie miksu.
- Poprawka: 4 kwestie Marty przepuszczone przez izolator głosu ElevenLabs (audio-isolation; krótkie dopełnione ciszą do 5,2 s, bo minimum to 4,6 s, potem obcięte do oryginalnej długości) → `media/elevenlabs_nowe/E01_S02_marta_czysta/izolowane/`; w miksie dodatkowo korekcja „pudła”: -4 dB w 400 Hz, +2 dB w 3,5 kHz. Pauzy bez zmian (synchronizacja ust zachowana).
- Tło ciszej o 40% (×3 → ×1,8).

## Ujęcie I v2 — wynik (2026-12-05)

- Klip S2-I 9 s (0,6081 USD), prompt „dwójka z boku, dokładnie dwie osoby”. W kadrze tylko Tomek (z lewej, puste ręce) i Marta (z prawej, z raportem); szklane drzwi w tle zamknięte; mapa Polski. Błąd z v1 (podwójny Tomek) nie wystąpił.
- Usta Marty (półprofil): zamknięte do ok. 2,8 s, ruch ok. 2,9–8,1 s — później i krócej niż kwestia (nowy plik `S2_MARTA_I_sluchaj` 6,64 s mowy). Ustawienie: kwestia od 2,6 s klipu (1,6 s po wycięciu zapasu), ostatnia klatka przytrzymana 0,4 s (`EXT` w skrypcie), żeby kwestia nie weszła w J. Po wycięciu zapasu 8,4 s; tło 41,29–49,69. Podgląd `S2_podglad_A-I.mp4` (49,76 s).

## Ujęcie J — wynik (2026-12-05)

- Klip S2-J 6 s (0,4063 USD). Dwójka z boku przy szklanej ścianie/drzwiach: Tomek z lewej, Marta z prawej z raportem; dokładnie dwie osoby. Ok. 2,5–2,75 s Marta macha ręką; 4,5 s odwraca się i odchodzi w głąb (tyłem do kamery), ok. 5,75 s wychodzi z kadru w prawo. Drzwi nie są otwierane.
- Usta (klatki co 0,25 s): Tomek „Co?” ok. 0,7–1,1 s (wcześniej niż okno 1,18); Marta ok. 2,4–4,0 s, końcówka „Idę do sali.” już w odchodzeniu. Zapas wycinany tylko 0,5 s (żeby „Co?” zostało); „Co?” (031) na 0,2 s, Marta (`S2_MARTA_J_niewazne`, izolowana) na 1,9 s po wycięciu. Długość 5,5 s; tło 49,69–55,19. Podgląd `S2_podglad_A-J.mp4`.

## Ujęcie L i cała scena (2026-12-05)

- Klip S2-L 10 s (0,6753 USD). Plan ogólny z góry, kamera odjeżdża i się wznosi; Marta z raportem idzie między biurkami, siada ok. 4,5–5,0 s, do końca widoczna (mała) przy biurku; plecak na krześle obok; zielona mapa Polski. Dźwięk: krzesło przy siadaniu (`S2_krzeslo`, wejście 4,35 s), tło 55,19–65,19 z wyciszeniem na ostatnie 1,5 s.
- **Scena 2 kompletna:** `media/E01_ADAM_do_testow/E01_SCENA02_ADAM_Centrum_PSE_Normalna_sroda.mp4` (65,3 s, A–L, zapasy wycięte). Koszt wideo sceny 2 dziś: A 0,6753 + B 0,3391 + C 0,4063 + D 0,4063 + E 0,2718 + F 0,3391 + G 0,3391 + H 0,3391 + I v1 0,6081 (odrzucone) + I v2 0,6081 + J 0,4063 + L 0,6753 = **5,51 USD** (plus wcześniejsze A v1/v2).

### S2-L v2 — poprawka: Marta omija biurko i krzesło (2026-12-05)

- Uwaga właściciela: w v1 Marta przechodziła przez biurko i krzesło. v1 w `media/scena2/wideo/odrzucone/S2-L_v1_przez_biurko.mp4`.
- Prompt: start state (Marta w wolnym przejściu, jej biurko na końcu rzędu), ruch sekunda po sekundzie (0–3 s przejście, 3–3,8 s obejście końca rzędu, odsunięcie krzesła ręką, siadanie), PHYSICAL RULE (biurka i krzesła są twarde, chodzi tylko po wolnej podłodze).
- Wynik (kontrola klatek 4 fps + zbliżenie 6 fps): idzie przejściem, obchodzi koniec rzędu, staje obok krzesła, siada ok. 6,3 s. Brak przenikania przez meble.
- Dźwięk krzesła przesunięty na 6,05 s (siadanie). Koszt: 0,6753 USD.

### S2-L v3 — tryb klatek, Marta idzie od drzwi i obchodzi meble (2026-12-06)

- Uwaga właściciela do v2: przechodzi przez dwa biurka (potwierdzone: 0,5–1,0 s i 3,0–3,75 s) i idzie ze środka sali zamiast od drzwi, przy których była rozmowa (I/J). v2 w `wideo/odrzucone/S2-L_v2_przez_dwa_biurka.mp4`.
- Metoda: pierwsza + ostatnia klatka (`klatki/S2-L_v3_pierwsza_klatka.jpg` z Seedream: Marta przy szklanych drzwiach, krzesło z plecakiem wsunięte; `klatki/S2-L_v3_ostatnia_klatka.jpg` = koniec v2: siedzi na tym samym krześle). Kamera statyczna. Prompt w `zbuduj_spec_scena2.py`.
- Kontrola (cały klip, pełna rozdzielczość, co 0,25 s; mijanie krzesła 10 kl./s): 0–1,5 s stoi przy drzwiach; 1,5–3,0 s idzie w lewo po wolnej podłodze PRZED krzesłem (nogi zasłaniają krzesło, nic nie przenika); 3,25 s chwyta krzesło; ok. 5,6 s siada; do 10 s pracuje. Plansze: `klatki/S2-L_v3_kontrola_*.jpg`.
- Dźwięk krzesła 5,35 s. Koszt: klatka startowa 2× Seedream ok. 0,07 USD + wideo 0,6753 USD.

## Scena 2 — ZAMKNIĘTA (właściciel, 2026-12-05)
- Właściciel przejrzał całą scenę i zamknął ją w obecnej postaci: `media/E01_ADAM_do_testow/E01_SCENA02_ADAM_Centrum_PSE_Normalna_sroda.mp4` (65,3 s). Ujęcie H zostaje bez poprawki.
