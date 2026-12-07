# E01 — Scena 12 (OIT, noc, Aga i Paweł): karty ujęć z rozpisaniem sekunda po sekundzie

Polecenie właściciela (2026-12-06): „tak dokładnie musisz opisywać wszystkie sceny na podstawie obecnych błędów […] sekundę po
sekundzie, co się ma dziać, co ktoś ma robić, jak ma otwierać, jak ma przechodzić, skąd ma wchodzić”.

Podstawa: plan `docs/produkcja/ujecia/UJ19_scena12.md` (sek. 2, 3A–3G, 3.1, 5, 6: kwestie, kolejność, akcja, wykonanie),
okna ust z realnego audio `docs/produkcja/wideo/E01_ujecia_dopasowane_do_audio.md` (tylko sekcja „## UJ19_scena12”), mowa
netto `docs/produkcja/audio/E01_czasy_realne.json` (E01-S12-001 … -013), rejestr błędów
`INSTRUKCJA_unikanie_bledow_generowania_wideo.md` (§0, §3, §9, §11, §12, §14 i dodatki po scenie 02), wzór `KARTY_UJEC_P1.md`.
Obrazy referencyjne obejrzane na planszach: `/tmp/claude-0/plansze/UJ19_scena12_M14.jpg` (`M14_SZPITAL_OIT_NOC_glowny`,
`_widok_N/E/S/W`), `/tmp/claude-0/plansze/UJ19_scena12_PAWEL.jpg` (`PAWEL_38_*`), `/tmp/claude-0/plansze/UJ19_scena12_AGA.jpg`
(`AGA_dzis34_*`). Ten plik niczego nie generuje i nic nie kosztuje.

**Charakter sekwencji (ważne dla ryzyka):** nikt nie chodzi, nikt nie wchodzi ani nie wychodzi, drzwi sali są poza kadrem
przez całą scenę. Główne ryzyka to: (1) dublowanie postaci przy ujęciach przez łóżko, (2) zmiana stron i pozycji (kto po
której stronie łóżka, które dłonie są złączone), (3) strój Pawła (referencja pokazuje go w stroju chirurgicznym, a tu jest
pacjentem), (4) oczy Pawła (otwarte do UJ19-12, potem zamknięte do końca), (5) bardzo krótkie kwestie (0,47–0,88 s).

## A0. Przegląd po produkcji scen 0–6 i wstawki T−10 (ZERO-E01-UJECIA-014, 2026-12-07)

**Sekwencja w filmie:** **scena 16** (dawna scena 12, UJ19, OIT, T−1) (`docs/produkcja/NUMERACJA_SCEN_E01.md`).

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
- **Napis czasu:** jeśli scena ma napis, to w formacie „T−1” (litera T, znak minus U+2212, liczba; bez „dni”, bez „minus”), na początku sceny, w montażu [decyzja właściciela 2026-12-06 w `DECYZJE_karty_ujec.md`; scenariusz E01 L89–90; B-151]. Scenariusz ma ten nagłówek na początku sceny, więc napis jest częścią kanonu (nota produkcyjna scenariusza, ECHO-107).

### A0.2 Zmiany i ryzyka właściwe tej karcie

- **Napis czasu:** karta (sek. 0) podaje „T−2” — scenariusz: scena 16 = **T−1** [scenariusz E01, nagłówek sceny 16; ECHO-111 2A].
- **E01-S12-005 Paweł „Co?” — BRAK AUDIO (Q25):** plik 031 = Maciej/Tomek; nagrać głosem Jarosława przed UJ19-07 [`AUDYT_czasow_dialogow_E01.md` sek. 3].
- **Okna mowy:** 10 z 13 kwestii z rozbieżnością > 40 ms — poprawić wg `AUDYT_czasow_dialogow_E01.md` sek. 4 „Scena 16” [ECHO-180].
- **Muzyka:** beep monitora + bardzo ciche smyczki (TM-03); wersja robocza `media/muzyka/E01/E01_M_scena16_TM03_smyczki_OIT_v1.mp3`; zakończenie sceny (Q16) do decyzji przy produkcji [ECHO-166 Q09 B, ECHO-169].
- **Tempo dialogu Agi i Pawła:** odpowiedzi ≤ 1,0 s poza pauzami zapisanymi w scenariuszu [ECHO-172].

## 0. Co zmieniam względem planu UJ19 (i dlaczego — z rejestru błędów)

| Plan UJ19 | Zmiana | Błąd z rejestru, który to wymusza |
|---|---|---|
| UJ19-01 wg OPIS L96: „Dopiero po chwili kamera cofa się — widzimy Pawła, potem Agę” (RZ-04) | plan już robi CUT; potwierdzam: UJ19-01 = sam detal ekranu, kamera statyczna; UJ19-02 = osobny klip ogólny | S2-H: zmiana planu w jednym klipie (detal → ogólny) = przenikanie / skok |
| Ujęcia 3-sekundowe (UJ19-01, -06…-09, -12, -14…-16, -19) i plan „łączyć w klipy ≥ 4 s” (sek. 4.5, Q-10) | każde ujęcie = OSOBNY klip 4–9 s z 1 s zapasu przed mową (długości z tabeli audio); nadmiar wycinany w montażu. Nie skleja ujęć Pawła i Agi w jeden klip | S2-H (jeden klip = jeden plan); §9 i S2-B (1 s zapasu); generator 4–15 s |
| Zbliżenia Pawła i Agi „jak UJ19-03 / jak UJ19-04” (14 zbliżeń w tym samym planie i kącie) | dwa plany dla każdej postaci na zmianę (plan zbliżony od piersi / zbliżenie twarzy), plus plan średni Agi (UJ19-08) i plan średni Pawła (UJ19-07); ogólne z dwóch wysokości kamery | §11: ten sam plan i kąt nie więcej niż dwa razy z rzędu |
| Zbliżenia Pawła z kamery po stronie Agi i odwrotnie — plan nie mówi, skąd patrzy kamera | Paweł: kamera od strony nóg łóżka, przy stronie Agi, ale ZA nią w bok (bez jej ciała w kadrze); Aga: kamera po bliższej stronie łóżka, ponad nogami Pawła, Paweł poza kadrem. W każdym prompcie: „EXACTLY ONE person, nobody close to the camera, no shoulder, head or hand in the foreground” | S2-I: ramię / głowa na pierwszym planie = druga, zdublowana postać |
| Strój Pawła: BRAK DANYCH (LK-03); referencja `PAWEL_38_*` = zielony strój chirurgiczny | twarz i włosy z referencji; strój pacjenta z NOWEJ referencji (Seedream, sek. 5 pkt 1) — decyzja właściciela | dodatek ECHO-103: opis stroju z obrazu referencyjnego; generator bierze strój z obrazu, nie z promptu |
| Układ OIT „ZAŁOŻENIE” (sek. 3.1, Q-11): łóżko w poprzek, wezgłowie po L, Aga po P | układ z `M14…widok_E` (wezgłowie po LEWEJ, okno i krzesło po DALSZEJ stronie łóżka, po prawej); jedna „klatka-matka” planu ogólnego z Seedream (sek. 5 pkt 2) jako pierwsza klatka UJ19-02, -09, -19 i obraz miejsca dla reszty | S2-L v2 / §3: bez obrazu generator wymyśla układ sali; ECHO-103: strony bohaterów stałe |
| Na referencji M14 łóżko płaskie, obie barierki podniesione, krzesło daleko od wezgłowia | na klatce-matce: wezgłowie uniesione, barierka po stronie Agi (górna połowa) opuszczona, krzesło przysunięte na wysokość piersi Pawła | §10: niechciany element referencji przechodzi do wideo; poprawić obraz, nie prompt |
| Dłonie: plan „wenflon w drugiej ręce, dalej od kamery” | Aga siedzi po dalszej stronie łóżka, więc trzyma jego LEWĄ dłoń (dalszą od kamery) swoją LEWĄ dłonią; prawa ręka Pawła (bliższa kamerze) leży POD kołdrą, linia kroplówki pod kołdrą — wenflonu nie widać w żadnym kadrze | ECHO-103: rekwizyty i ręce znikają / zamieniają się; mniej elementów = mniej błędów |
| Monitor „bije” (bit) bez czasu | jeden skok linii EKG na sekundę w stałych chwilach klipu (0,5 / 1,5 / 2,5 …); dźwięk bitu nakładany w montażu na zmierzone klatki skoku, tam gdzie ekran jest w kadrze; w pozostałych ujęciach jednolity metronom 1/s przez cięcia | S2-A / dodatek: dźwięk zdarzenia musi trafić w klatkę; LK-05 |
| Tło: „odległy szum wentylacji” (BEAT L17) | tło bez buczenia: wentylacja tylko jako bardzo cichy szum powietrza bez pasma < 200 Hz, z przerwami ciszy; kontrola jak w sc. 2 | dodatek ECHO-103: buczenie tła z ElevenLabs |
| Okna mowy z planu (7,5–14,4 s itd., tempo 1,7/2,0 sł./s) | okna z mowy NETTO realnych plików S12 (sek. 4), wszystkie od 1,50 s; ruchy (pochylenie, kiwnięcie, zamknięcie oczu) przed oknem albo po nim | S2-B, S2-C, S2-D |
| Napis „T−1” (LK-09; było „T−2” — scenariusz sc. 16 = T−1) [ECHO-111 2A] | tylko w montażu, na początku sceny (nota produkcyjna ECHO-107); w obrazie zero tekstu (identyfikator Agi pusty, ekran monitora bez cyfr) | AN3 R-45; generator psuje napisy |

## 1. Geografia miejsca (stała dla wszystkich ujęć)

**Sala OIT nocą (M14).** Z referencji: pojedyncze łóżko szpitalne na kółkach, jasna pościel, szare szczyty z uchwytami,
metalowe barierki boczne; za wezgłowiem ściana z panelem medycznym (gniazda, przyciski), nad nim stojak z dwoma–trzema
workami kroplówki; przy wezgłowiu (po stronie bliższej kamery w `widok_E`) szafka przyłóżkowa z pojemnikami i zapaloną
lampką o ciepłym świetle; monitor funkcji życiowych na wózku przy wezgłowiu, z koszykiem pod ekranem, na ekranie zielona
linia EKG; duże okno z widokiem na nocne miasto (ciemnogranatowe niebo, światła w oknach bloków); proste krzesło z
oparciem przy oknie; ściany zielonkawoszare, podłoga zielonkawa, światło przygaszone, chłodne, lampka jako jedyny ciepły
punkt. Drzwi sali (`widok_S`): w ścianie naprzeciw wezgłowia, uchylone na oświetlony korytarz — **w żadnym ujęciu tej sceny
drzwi nie są w kadrze**; nikt nie wchodzi i nie wychodzi.

Uwaga o referencjach: widoki M14 są ze sobą niespójne (okno raz po lewej, raz po prawej; `widok_S` ma okno po lewej, choć
patrzy w przeciwną stronę niż `widok_N`). Dlatego **widokiem nadrzędnym jest `M14…widok_E`**: wezgłowie po LEWEJ, nogi
łóżka po PRAWEJ, okno i krzesło po DALSZEJ stronie łóżka (w głębi, po prawej). Dla zbliżeń Pawła (tło: ściana z
panelem za wezgłowiem) używamy `M14…widok_N` w **odbiciu lustrzanym** (PIL, 0 USD: okno i krzesło po prawej, monitor po
lewej) — tak, żeby strona Agi była zawsze po prawej. Dla zbliżeń Agi tło = okno z nocnym miastem (prawa część `widok_E`).

**Ustawienie postaci (cała scena, bez zmian):** Paweł leży na plecach, wezgłowie uniesione (pół-siedzi), głowa na
poduszce, twarz obrócona ku DALSZEJ stronie łóżka (ku Adze). Aga siedzi na krześle po DALSZEJ stronie łóżka, na wysokości
jego piersi, przodem do wezgłowia (w kadrze ogólnym: profil 3/4 zwrócony w LEWO). Barierka po jej stronie (górna połowa)
opuszczona. Jej LEWA dłoń trzyma jego LEWĄ dłoń; złączone dłonie leżą na kołdrze przy brzegu łóżka między nimi. Prawa ręka
Agi leży na jej kolanie. Prawa ręka Pawła pod kołdrą. Cienki kabel monitora wychodzi spod koszuli na piersi Pawła i biegnie
do monitora.

**Pozycje kamery (żadna nie przechodzi przez łóżko i nie ma nikogo na pierwszym planie):**
- **K-A (ogólny / dwójka):** po bliższej stronie łóżka, na wysokości łóżka, jak `widok_E`; Paweł po LEWEJ, Aga po PRAWEJ.
- **K-P (Paweł sam):** u nóg łóżka, przesunięta w stronę Agi, ale za jej plecami w bok (Aga poza kadrem z prawej); Paweł
  w 3/4, patrzy w PRAWO kadru; tło: lustrzany `widok_N` (panel, kroplówki, monitor po lewej nieostro).
- **K-G (Aga sama):** po bliższej stronie łóżka, nad nogami Pawła (on poza kadrem z lewej), na wysokości twarzy Agi; Aga w
  3/4, patrzy w LEWO kadru; tło: okno z nocnym miastem, nieostre.

**Oś akcji Sceny 12:** Paweł zawsze po LEWEJ stronie kadru i patrzy w PRAWO; Aga zawsze po PRAWEJ i patrzy w LEWO — w
dwójkach i w zbliżeniach (rozmówca poza kadrem po stronie, w którą patrzy). Wpisać do KAŻDEGO promptu.

**Barwa:** chłodna, przytłumiona, zielonkawoszara, światło głównie z monitora; ciepła lampka na szafce zostaje jak na
referencji (RZ-08, Q-14: „ciepła mimo kontekstu” vs „chłodna”) — każdy prompt.

**Monitor (rytm):** jeden skok linii EKG na sekundę (ZAŁOŻENIE planu, LK-05); w promptach ujęć z widocznym ekranem: „the
green line spikes once every second, evenly”; na ekranie zero cyfr i napisów.

## 2. Postacie (opis stroju z obrazów referencyjnych, nie ze scenariusza)

| Postać | Referencje | Wygląd do promptu |
|---|---|---|
| Aga (34) | `AGA_dzis34_3_4_lewo` (patrzy w lewo — zbliżenia), `_glowny` (pokazuje ją SIEDZĄCĄ — dobra do tej sceny), `_profil_lewo` (plan ogólny) | ciemnobrązowe proste włosy do linii brody (bob); długi biały fartuch lekarski z kieszeniami; pod nim gładka koszulka w kolorze przygaszonego różu; granatowe spodnie; czarne płaskie buty; granatowy stetoskop na szyi; identyfikator przypięty do kieszonki na piersi — BEZ tekstu. Twarz zmęczona, ale opanowana (BEAT L12). Rekwizytów w rękach brak |
| Paweł (38) | `PAWEL_38_3_4_prawo` (patrzy w prawo — zbliżenia), `_glowny` (twarz); po przygotowaniu: `PAWEL_38_pacjent_lozko` (sek. 5 pkt 1) | z referencji: krótkie potargane ciemnobrązowe włosy, kilkudniowy zarost, brązowe oczy. W tej scenie (z planu, BEAT L13): twarz zarumieniona gorączką, lekki pot na czole, ciężkie powieki. **Strój: na referencji zielona bluza chirurgiczna — tu jest pacjentem.** Domyślnie (do decyzji właściciela, sek. 5 pkt 1): jasna szpitalna koszula pacjenta, przykryty kołdrą do piersi; cienki kabel monitora spod koszuli na piersi (rekwizyt spoza referencji — opisywać w każdym prompcie, w którym widać jego tors) |
| Statyści | brak | nikt inny w scenie; w każdym prompcie: „no other people, nobody in the doorway or in the background” |

Głosy: Paweł — E01-S12-001, -003, -005, -007, -009, -010, -012; Aga — E01-S12-002, -004, -006, -008, -011, -013. W każdym
ujęciu z mową: „Paweł (voice of Audio 1)” albo „Aga (voice of Audio 1)” — w ujęciu mówi tylko jedna osoba.

## 3. Ciągłość rekwizytów, rąk i oczu (stan na początku i końcu każdego ujęcia)

| Element | UJ19-01 | UJ19-02 | UJ19-03…-08 | UJ19-09 | UJ19-10…-11 | UJ19-12 | UJ19-13 | UJ19-14…-17 | UJ19-18 | UJ19-19 |
|---|---|---|---|---|---|---|---|---|---|---|
| Oczy Pawła | — | otwarte | otwarte | otwarte (od ok. 1,5 s wzrok ku sufitowi) | otwarte | otwarte do 2,9 s, 2,9–3,9 zamyka, potem zamknięte | zamknięte | zamknięte | — (twarzy brak) | zamknięte |
| Złączone dłonie (jej LEWA trzyma jego LEWĄ, na kołdrze przy brzegu łóżka) | — | widoczne, spokojny chwyt | poza kadrem (trwa) | widoczne | poza kadrem | poza kadrem | widoczne, dół kadru | poza kadrem | widoczne; 1,5–3,0 s jej palce zaciskają się mocniej, trzyma do końca | widoczne, mocny chwyt trwa |
| Prawa ręka Pawła | — | pod kołdrą | pod kołdrą | pod kołdrą | pod kołdrą | pod kołdrą | pod kołdrą | pod kołdrą | poza kadrem | pod kołdrą |
| Prawa ręka Agi | — | na jej kolanie | na kolanie (poza kadrem lub dół kadru) | na kolanie | na kolanie | — | na kolanie | na kolanie | poza kadrem | na kolanie |
| Krzesło Agi | — | po dalszej stronie łóżka, na wysokości piersi Pawła | bez zmian | bez zmian | bez zmian | — | bez zmian | bez zmian | — | bez zmian |
| Aga: pozycja | — | siedzi | siedzi (UJ19-15: lekkie pochylenie ku niemu i powrót) | siedzi | siedzi | — | siedzi | siedzi | siedzi (poza kadrem) | siedzi |
| Stetoskop i identyfikator (bez tekstu) | — | na szyi / na kieszonce | w każdym kadrze z Agą | tak | tak | — | tak | tak | — | tak |
| Kabel monitora na piersi Pawła | — | tak | tak (gdy widać tors) | tak | tak | tak | tak | tak | — | tak |
| Wezgłowie | — | uniesione | uniesione | uniesione | uniesione | uniesione | uniesione | uniesione | — | uniesione |
| Barierka po stronie Agi (górna połowa) | — | opuszczona | opuszczona | opuszczona | opuszczona | — | opuszczona | opuszczona | nie widać | opuszczona |
| Monitor | ekran w kadrze, skok co 1 s | w głębi przy wezgłowiu, świeci | poza kadrem / nieostry po lewej (tylko zbliżenia Pawła) | w głębi | j.w. | j.w. | w głębi | j.w. | poza kadrem | w głębi |
| Lampka na szafce | — | świeci ciepło | j.w. | j.w. | j.w. | j.w. | j.w. | j.w. | — | j.w. |
| Drzwi sali | poza kadrem | poza kadrem (stan jak na `widok_S`: uchylone) — nikt nie wchodzi | poza kadrem | poza kadrem | poza kadrem | poza kadrem | poza kadrem | poza kadrem | poza kadrem | poza kadrem |

## 4. Karty ujęć

Oznaczenia: **czas klipu** = sekundy od początku generowanego klipu (z zapasem 1 s przed mową; zapas wycinany w
montażu). „Okno ust” = jedyny czas, gdy dana osoba porusza ustami; mowa netto z `E01_czasy_realne.json`. Każdy prompt
zawiera: barwę z sek. 1, opis postaci z sek. 2, oś akcji (Paweł z lewej patrzy w prawo, Aga z prawej patrzy w lewo),
„EXACTLY N people … each appears ONCE, nobody close to the camera, no shoulder, head or hand in the foreground”, „No cut
inside the clip”, „static camera”, zakaz tekstu (ekran bez cyfr, identyfikator pusty), muzyki i logo, „nobody enters, the
door is never in frame”. Kamera statyczna we wszystkich ujęciach (OPIS L98 „Nieruchoma”, NOTA L14).

### UJ19-01 — ekran monitora EKG (bez postaci) — 4 s (w montażu 3 s)
- **Kadr:** detal ekranu monitora na wózku (`M14…glowny`, monitor po prawej stronie łóżka — wycinek), kamera statyczna,
  ekran prawie na wprost, lekko z boku; w półmroku. Zero cyfr, napisów i zegara na ekranie (LK-05) — sama zielona linia.
- **Start:** linia EKG przesuwa się równo z lewej do prawej, świecenie ekranu jedynym światłem w kadrze.
- **Sekunda po sekundzie:** skoki linii (zespół QRS) dokładnie w 0,5 / 1,5 / 2,5 / 3,5 s; między skokami linia płaska z
  małymi falkami; 0–4,0 nic innego się nie zmienia, żadnej ręki, żadnej osoby, żadnego odbicia postaci w ekranie.
- **Dźwięk:** bit monitora na każdy ZMIERZONY skok linii (odczyt z klatek; ok. 0,5 / 1,5 / 2,5 s w części użytej w
  montażu); most dźwiękowy z poprzedniej sceny (PT19-A/B, Q-02) — decyzja w montażu; tło: cisza sali bez buczenia.
- **Koniec:** ten sam ekran.
- **NIGDY:** cyfry, litery, logo producenta, zegar; ruch kamery (cofanie się do planu ogólnego — rejestr S2-H); osoba w
  kadrze lub odbita w ekranie.

### UJ19-02 — sala OIT: Paweł w łóżku, Aga trzyma go za rękę (bez mowy) — 4 s — TRYB PIERWSZEJ KLATKI
- **Kadr:** plan ogólny z boku, pozycja K-A (`M14…widok_E`), kamera statyczna na wysokości łóżka. Paweł po LEWEJ (głowa
  przy wezgłowiu, nogi łóżka w prawo), Aga po PRAWEJ na krześle po dalszej stronie łóżka, przed oknem. „EXACTLY TWO people,
  each appears ONCE, nobody close to the camera”.
- **Metoda:** pierwsza klatka = klatka-matka z Seedream (sek. 5 pkt 2), zaakceptowana przez właściciela.
- **Start:** = klatka-matka: Paweł pół-siedzi, oczy otwarte, twarz ku Adze; Aga siedzi, jej LEWA dłoń trzyma jego LEWĄ na
  kołdrze, prawa ręka na jej kolanie; monitor świeci w głębi przy wezgłowiu.
- **Sekunda po sekundzie:** 0–4,0 nikt się nie przemieszcza; Paweł oddycha płytko i wolno (klatka piersiowa ledwo się
  unosi), ciężkie powieki; Aga patrzy na jego twarz, siedzi prosto (lekarka), dłoń trzyma jak żona (BEAT L27); ok. 2,0–2,5
  Aga raz przełyka ślinę; skoki EKG na ekranie (jeśli czytelne) co 1 s.
- **Okno ust:** brak — oboje mają usta zamknięte przez cały klip.
- **Dźwięk:** bit monitora (metronom 1/s, w miarę możliwości na skoki widoczne na ekranie); tło bez buczenia.
- **Koniec:** jak start (dłonie złączone, oczy Pawła otwarte).
- **NIGDY:** Aga nie wstaje; nikt nie puszcza dłoni; nikt nie stoi w drzwiach ani w tle; postacie nie zamieniają się
  stronami; Paweł nie siada prosto.

### UJ19-03 — „Przepraszam, że zawsze mówiłem…” (okno Pawła) — 9 s
- **Kadr:** plan zbliżony Pawła (od piersi w górę, głowa na poduszce przy uniesionym wezgłowiu), pozycja K-P, 3/4, patrzy w
  PRAWO (na Agę poza kadrem z prawej). Tło: lustrzany `M14…widok_N` (panel za wezgłowiem, kroplówki, monitor po lewej
  nieostro). Kamera statyczna. „EXACTLY ONE person”. Referencje: `PAWEL_38_3_4_prawo` + `PAWEL_38_pacjent_lozko`.
- **Start:** Paweł oczy otwarte, ciężkie powieki, zarumieniony, kabel monitora przy piersi, kołdra do piersi.
- **Sekunda po sekundzie:** 0–1,2 patrzy w prawo, nieruchomo, płytki oddech; 1,2–1,5 płytki wdech (bez ruchu ust);
  1,50–5,63 **mówi** cicho, spokojnie, bez patosu, głosem zmienionym gorączką; brwi lekko uniesione pośrodku; na ostatnim
  słowie kącik ust ledwo się unosi; głowa nieruchoma; 5,7–9,0 usta zamknięte, patrzy dalej w prawo, oddech płytki.
- **Okno ust:** Paweł 1,50–5,63 (E01-S12-001, mowa 4,13 s, 11 słów — szybciej niż w planie, sek. 5 pkt 4). Aga poza kadrem.
- **Koniec:** jak start.
- **NIGDY:** w kadrze ramię, głowa ani dłoń Agi; Paweł nie unosi rąk; nie zamyka oczu.

### UJ19-04 — „Nie przepraszaj za to teraz.” (okno Agi) — 5 s
- **Kadr:** plan zbliżony Agi (od piersi), pozycja K-G, 3/4, patrzy w LEWO (na Pawła poza kadrem z lewej); tło: okno z
  nocnym miastem, nieostre. Kamera statyczna. Widać kołnierz fartucha, stetoskop, pusty identyfikator. „EXACTLY ONE
  person”. Referencje: `AGA_dzis34_3_4_lewo`, `_glowny`.
- **Start:** siedzi, patrzy w lewo, lewa ręka opuszczona w lewo poza dolną krawędź kadru (trzyma jego dłoń poza kadrem).
- **Sekunda po sekundzie:** 0–1,2 patrzy na niego, cichy wdech; 1,50–3,04 **mówi** spokojnie, stanowczo, bez podnoszenia
  głosu, brwi lekko ściągnięte, szczęka napina się na ostatnim słowie; 3,1–5,0 usta zamknięte, raz przełyka, wzrok stały.
- **Okno ust:** Aga 1,50–3,04 (E01-S12-002, mowa 1,54 s).
- **Koniec:** jak start.
- **NIGDY:** w kadrze głowa, ramię lub tors Pawła na pierwszym planie; Aga nie wstaje; brak tekstu na identyfikatorze.

### UJ19-05 — „Miałaś rację, że ta kuchnia jest za mała.” (okno Pawła) — 8 s
- **Kadr:** ZBLIŻENIE twarzy Pawła (ciaśniej niż UJ19-03: od podbródka do czoła), K-P, kamera nieco wyżej, 3/4, patrzy w
  PRAWO. Kamera statyczna. „EXACTLY ONE person”.
- **Start:** oczy otwarte na Agę, zarumieniony, pot na czole.
- **Sekunda po sekundzie:** 0–1,3 patrzy w prawo; 1,50–4,11 **mówi** z lekką przekorą, jakby zaczynał listę: brwi
  lekko w górę, ledwo widoczny uśmiech; 4,2–6,0 uśmiech gaśnie; 6,0–8,0 czeka na jej reakcję, usta zamknięte, płytki oddech.
- **Okno ust:** Paweł 1,50–4,11 (E01-S12-003, mowa 2,61 s).
- **Koniec:** jak start.
- **NIGDY:** nikt inny w kadrze; Paweł nie śmieje się głośno; nie zamyka oczu.

### UJ19-06 — „Paweł.” (okno Agi) — 4 s (w montażu 3 s)
- **Kadr:** ZBLIŻENIE twarzy Agi (ciaśniej niż UJ19-04), K-G, 3/4, patrzy w LEWO. Kamera statyczna. „EXACTLY ONE person”.
- **Sekunda po sekundzie:** 0–1,3 patrzy na niego, brwi ściągają się, wstrzymuje oddech; 1,50–1,97 **mówi** jedno słowo,
  krótko i nisko (ostrzeżenie i prośba); 2,0–4,0 usta zamknięte, szczęka napięta, wydech nosem, patrzy dalej.
- **Okno ust:** Aga 1,50–1,97 (E01-S12-004, mowa 0,47 s; „one short word, mouth moves only about 0.5 s”).
- **Koniec:** jak start.

### UJ19-07 — „Co?” (okno Pawła) — 5 s (w montażu ok. 3 s)
- **Kadr:** PLAN ŚREDNI Pawła (od pasa: kołdra, opuszczona barierka po prawej krawędzi kadru, uniesione wezgłowie), K-P,
  3/4, patrzy w PRAWO. Inny plan niż UJ19-03 i -05 (§11). Kamera statyczna. Jego lewa ręka wychodzi z prawej dolnej
  krawędzi kadru (dłoń poza kadrem — trzymana przez Agę). „EXACTLY ONE person, no other hand in frame”.
- **Sekunda po sekundzie:** 0–1,3 patrzy na nią; 1,50–2,22 **mówi** „Co?” lekko wznosząco, niewinnie, trochę umyślnie;
  brwi w górę, kącik ust drga; 2,3–5,0 patrzy prosto na nią, uśmiech gaśnie ok. 3,5 s, płytki oddech.
- **Okno ust:** Paweł 1,50–2,22 (E01-S12-005, mowa 0,72 s; plik z historii właściciela — sek. 5 pkt 4).
- **Koniec:** jak start.
- **NIGDY:** w kadrze dłoń Agi; prawa ręka Pawła spod kołdry.

### UJ19-08 — „Nie rób podsumowania.” (okno Agi) — 5 s (w montażu ok. 3 s)
- **Kadr:** PLAN ŚREDNI Agi (od pasa, siedzi na krześle; lewa ręka wyciągnięta w lewo, dłoń poza lewą krawędzią kadru;
  prawa dłoń na kolanie), K-G, 3/4, patrzy w LEWO; tło: okno. Kamera statyczna. „EXACTLY ONE person, no other hand in
  frame”.
- **Sekunda po sekundzie:** 0–1,2 patrzy na niego, wdech; 1,50–3,15 **mówi** cicho, bez wahania, każde słowo osobno;
  brwi lekko uniesione pośrodku, głos nie drży; 3,2–5,0 usta zamknięte, przełyka, wzrok nie ucieka.
- **Okno ust:** Aga 1,50–3,15 (E01-S12-006, mowa 1,65 s).
- **Koniec:** jak start.
- **NIGDY:** Aga nie wstaje i nie puszcza dłoni; brak tekstu na identyfikatorze.

### UJ19-09 — cisza, monitor bije (bez mowy) — 4 s (w montażu 3 s) — TRYB PIERWSZEJ KLATKI
- **Kadr:** plan ogólny jak UJ19-02, ale z WYŻSZEGO punktu (kamera nad poziomem łóżka, lekko z góry) — inny kąt niż
  UJ19-02 (rejestr §3: ten sam punkt widzenia po cięciu wygląda jak urwana klatka). Pierwsza klatka: klatka-matka
  przerobiona na wyższy punkt (sek. 5 pkt 2b) albo klatka-matka bez zmian, jeśli właściciel woli. Kamera statyczna.
  „EXACTLY TWO people”.
- **Start:** jak koniec UJ19-02; oczy Pawła otwarte (SCEN L1087; RZ-05, Q-06).
- **Sekunda po sekundzie:** 0–1,5 oboje nieruchomi, Paweł patrzy na Agę; 1,5–2,5 Paweł powoli przenosi wzrok ku
  sufitowi (oczy zostają otwarte); 2,5–4,0 bez ruchu poza oddechem; Aga patrzy na niego cały czas, usta zamknięte.
- **Okno ust:** brak.
- **Dźwięk:** bit monitora wyraźny (metronom 1/s); tło bez buczenia, cisza postaci.
- **Koniec:** Paweł patrzy w sufit, oczy otwarte; dłonie złączone.
- **NIGDY:** Paweł nie zamyka oczu; nikt się nie odzywa; nikt nie wchodzi.

### UJ19-10 — „Dziewczynki są u twojej mamy sąsiadki?” (okno Pawła) — 7 s
- **Kadr:** plan zbliżony Pawła jak UJ19-03 (K-P, od piersi, 3/4 w PRAWO). Kamera statyczna. „EXACTLY ONE person”.
- **Start:** oczy otwarte, wzrok w górę (sufit) — jak koniec UJ19-09.
- **Sekunda po sekundzie:** 0–1,0 wzrok wraca od sufitu ku Adze (w prawo) — ruch skończony PRZED oknem; 1,0–1,5 nieruchomo;
  1,50–4,19 **mówi** powoli, zwykłe pytanie, słabe wzniesienie na ostatnim słowie, brwi lekko uniesione; 4,2–7,0 czeka na
  odpowiedź, powieki ledwo opadają (nie zamyka), płytki oddech.
- **Okno ust:** Paweł 1,50–4,19 (E01-S12-007, mowa 2,69 s; brzmienie kwestii: RZ-11, Q-09 — bez zmian, G2).
- **Koniec:** patrzy w prawo, oczy otwarte.

### UJ19-11 — „Tak. U Bożeny. Śpią już pewnie.” (okno Agi) — 8 s
- **Kadr:** plan zbliżony Agi jak UJ19-04 (K-G, od piersi, 3/4 w LEWO). Kamera statyczna. „EXACTLY ONE person”.
- **Sekunda po sekundzie:** 0–1,3 patrzy na niego; 1,50–5,21 **mówi** spokojnie, rzeczowo, jak krótki raport: przy
  pierwszym słowie jedno małe kiwnięcie głową (ok. 1,5–1,8, mały ruch, bez zmiany pozycji), ostatnie zdanie ciszej i
  cieplej, kącik ust ledwo drga; 5,3–8,0 usta zamknięte, patrzy na niego, oddech wolniejszy.
- **Okno ust:** Aga 1,50–5,21 (E01-S12-008, mowa 3,71 s, z naturalnymi pauzami między trzema zdaniami).
- **Koniec:** jak start.

### UJ19-12 — „Dobrze.” i zamyka oczy (okno Pawła) — 5 s
- **Kadr:** ZBLIŻENIE twarzy Pawła jak UJ19-05 (K-P, wyżej, 3/4 w PRAWO). Kamera statyczna. „EXACTLY ONE person”.
- **Start:** oczy otwarte, patrzy na Agę.
- **Sekunda po sekundzie:** 0–1,3 patrzy; 1,50–2,81 **mówi** krótko, z ulgą, z wydechem; 2,9–3,9 powieki powoli opadają do
  końca (zamknięcie oczu PO mowie, SCEN L1087), brwi opadają, twarz się rozluźnia, głowa minimalnie zapada się w poduszkę;
  3,9–5,0 oczy zamknięte, oddech zwalnia.
- **Okno ust:** Paweł 1,50–2,81 (E01-S12-009, mowa 1,31 s dla jednego słowa — **do odsłuchu**, sek. 5 pkt 4; jeśli plik
  zostanie przycięty, okno skrócić do realnej mowy i zamknięcie oczu przesunąć wcześniej).
- **Koniec:** oczy ZAMKNIĘTE — od tej chwili do końca sceny.
- **NIGDY:** oczy nie otwierają się ponownie; głowa nie odwraca się od Agi.

### UJ19-13 — Aga patrzy na jego twarz; monitor bije dalej (bez mowy) — 5 s
- **Kadr:** plan średni, dwójka z boku, pozycja K-A bliżej niż UJ19-02 (od wezgłowia do krzesła): Paweł po LEWEJ, oczy
  zamknięte; Aga po PRAWEJ, profil 3/4 w lewo; złączone dłonie na kołdrze w dole kadru; monitor w głębi przy wezgłowiu.
  Kamera statyczna. „EXACTLY TWO people, each appears ONCE, nobody close to the camera”. Obraz miejsca: klatka-matka.
- **Start:** Paweł oczy zamknięte, twarz rozluźniona; Aga patrzy na jego twarz.
- **Sekunda po sekundzie:** 0–5,0 nikt się nie rusza poza oddechem; Paweł oddycha płytko i równo; Aga: ok. 2,0 mały
  przełyk, ok. 3,5 jedno wolne mrugnięcie; brwi lekko ściągnięte; dłonie bez ruchu.
- **Okno ust:** brak — oboje usta zamknięte.
- **Dźwięk:** bit monitora wyraźny (na skoki ekranu, jeśli czytelne); tło bez buczenia.
- **Koniec:** jak start.
- **NIGDY:** Paweł nie otwiera oczu; Aga nie puszcza dłoni; ręce nie przenikają przez barierkę (barierka po jej stronie
  opuszczona).

### UJ19-14 — „Aga.” (okno Pawła, oczy zamknięte) — 5 s (w montażu ok. 3 s)
- **Kadr:** zbliżenie twarzy Pawła z GÓRY (kamera K-P wyżej, ponad poziomem jego głowy, lekko z góry), 3/4, twarz zwrócona
  w PRAWO, oczy zamknięte. Inny kąt niż UJ19-12. Kamera statyczna. „EXACTLY ONE person”.
- **Sekunda po sekundzie:** 0–1,2 oczy zamknięte, płytki oddech (długa cisza poprzedza ujęcie); 1,2–1,5 słyszalny wdech
  bez ruchu ust; 1,50–2,22 **mówi** bardzo cicho, jakby z daleka, usta ledwo się poruszają, brwi unoszą się na ułamek
  sekundy; 2,3–5,0 usta zamknięte, oczy zamknięte.
- **Okno ust:** Paweł 1,50–2,22 (E01-S12-010, mowa 0,72 s; „one short word, lips barely move, about 0.7 s”).
- **NIGDY:** oczy się nie otwierają.

### UJ19-15 — „Jestem.” (okno Agi) — 5 s (w montażu ok. 3 s)
- **Kadr:** zbliżenie twarzy Agi (K-G), 3/4, patrzy w LEWO. Kamera statyczna. „EXACTLY ONE person”.
- **Sekunda po sekundzie:** 0–0,6 patrzy na jego twarz; 0,6–1,3 brwi unoszą się natychmiast, głowa lekko pochyla się ku
  niemu (w lewo) — ruch skończony PRZED oknem; 1,50–2,12 **mówi** miękko, z wydechem; 2,2–5,0 patrzy na jego twarz, usta
  lekko zaciśnięte, głowa zostaje pochylona.
- **Okno ust:** Aga 1,50–2,12 (E01-S12-011, mowa 0,62 s; „one short word, mouth moves only about 0.6 s”).
- **NIGDY:** Aga nie wstaje; nie wychodzi z kadru w lewo.

### UJ19-16 — „Zostań.” (okno Pawła, oczy zamknięte) — 5 s (w montażu ok. 3 s)
- **Kadr:** DETAL twarzy Pawła (od ust do brwi), K-P na wysokości twarzy, 3/4 w PRAWO, oczy zamknięte — ciaśniej niż
  UJ19-14. Kamera statyczna. „EXACTLY ONE person”.
- **Sekunda po sekundzie:** 0–1,3 oczy zamknięte, płytki oddech; 1,50–2,38 **mówi** bardzo cicho, prośba, nie rozkaz;
  brwi ściągają się na ułamek sekundy; 2,4–5,0 twarz spokojna, oddech zwalnia, usta zamknięte.
- **Okno ust:** Paweł 1,50–2,38 (E01-S12-012, mowa 0,88 s).
- **NIGDY:** oczy się nie otwierają; brak łez.

### UJ19-17 — „Jestem tu. Nigdzie nie idę.” (okno Agi) — 6 s
- **Kadr:** plan zbliżony Agi (od piersi, jak UJ19-04), K-G, 3/4, patrzy w LEWO; tło: okno. Kamera statyczna. „EXACTLY ONE
  person”.
- **Sekunda po sekundzie:** 0–1,3 patrzy na jego twarz, brwi ściągnięte; 1,50–3,66 **mówi** nisko, miękko, blisko
  szeptu, kontrolowanie; krótka pauza z małym wdechem między zdaniami; na ostatnich słowach ledwo widoczne drżenie ust;
  3,7–6,0 usta zamknięte, przełyka, wzrok na jego twarzy; ręce bez ruchu (uścisk dopiero w UJ19-18, SCEN L1102; RZ-06).
- **Okno ust:** Aga 1,50–3,66 (E01-S12-013, mowa 2,16 s).
- **NIGDY:** Aga nie płacze (Scena 13: „Oczy suche”); nie wstaje.

### UJ19-18 — insert: Aga ściska jego rękę mocniej niż trzeba (bez mowy) — 4 s
- **Kadr:** detal dwóch złączonych dłoni na jasnej kołdrze przy brzegu łóżka, z boku i lekko z góry (pozycja K-A nisko);
  kamera statyczna; ŻADNEJ twarzy w kadrze (INS L90). Z prawej wchodzi rękaw białego fartucha i jej LEWA dłoń, z lewej
  — jego LEWA dłoń i przedramię (rękaw koszuli pacjenta wg referencji z sek. 5 pkt 1). „EXACTLY TWO hands: one woman's hand
  and one man's hand, no other hands, no faces”.
- **Start:** jej dłoń obejmuje od góry jego dłoń, spokojny chwyt.
- **Sekunda po sekundzie:** 0–1,5 bez ruchu; 1,5–3,0 jej palce powoli zaciskają się, kostki bieleją — mocniej niż trzeba;
  3,0–4,0 uścisk trwa; jego dłoń bierna, palce lekko rozluźnione (nie odwzajemnia, nie puszcza).
- **Dźwięk:** bit monitora (metronom); ledwo słyszalny szelest pościeli przy zaciśnięciu (moment z klatek, ok. 1,5–2,0 s).
- **Koniec:** mocny uścisk trwa.
- **NIGDY:** trzecia dłoń; zmiana, która dłoń jest na wierzchu; biżuteria dopisana bez decyzji (obrączki: LK-03 —
  domyślnie „no rings, no jewellery”, do potwierdzenia przez właściciela); wenflon/kroplówka w kadrze.

### UJ19-19 — „Monitor bije. Bije. Bije.” (bez mowy) — 4 s (w montażu 3 s) — TRYB PIERWSZEJ KLATKI
- **Kadr:** plan ogólny jak UJ19-02 (K-A, `M14…widok_E`, ta sama wysokość co UJ19-02 — między nimi minęło 16 ujęć, więc nie
  ma efektu urwanej klatki). Pierwsza klatka: klatka-matka przerobiona na stan końcowy (oczy Pawła zamknięte, mocny
  uścisk; sek. 5 pkt 2c). Kamera statyczna. „EXACTLY TWO people”.
- **Start:** Paweł oczy zamknięte, nieruchomy; Aga siedzi, trzyma jego dłoń, patrzy na jego twarz.
- **Sekunda po sekundzie:** skoki EKG na ekranie (w głębi) dokładnie w 0,5 / 1,5 / 2,5 / 3,5 s; 0–4,0 nikt się nie rusza
  poza bardzo słabym oddechem Pawła (klatka unosi się ledwo — NIE pokazujemy śmierci, TECH L75) i cichym oddechem Agi.
- **Dźwięk:** trzy wyraźne uderzenia monitora nałożone na zmierzone skoki linii w części użytej w montażu (3 s); cisza
  między uderzeniami niewyciszana; wyjście do Sceny 13 wg Q-03 (domyślnie PT19-D: twarde cięcie po trzecim uderzeniu).
- **Koniec:** jak start (ostatnia klatka sceny).
- **NIGDY:** linia płaska, alarm, zmiana rytmu monitora; Aga nie wstaje, nie płacze; nikt nie wchodzi; drzwi nie w kadrze.

## 5. Przygotowanie przed generowaniem (tanie kroki, do zgody właściciela)

1. **Referencja Pawła jako pacjenta** (Seedream na bazie `PAWEL_38_glowny` + `_3_4_prawo`, ok. 0,04 USD): ta sama twarz i
   włosy, zarumieniony gorączką, pół-siedzi w łóżku szpitalnym pod kołdrą do piersi, jasna szpitalna koszula pacjenta,
   cienki kabel monitora spod koszuli. **Decyzja właściciela:** A) koszula pacjenta (domyślnie w kartach), B) zielona
   bluza chirurgiczna z referencji (Paweł jest lekarzem tego szpitala; spójne z referencją, mniej prawdopodobne na OIT),
   C) inny strój wg biblii postaci (LK-03).
2. **Klatka-matka planu ogólnego** (Seedream na bazie `M14…widok_E` + referencje postaci, ok. 0,04 USD): wezgłowie
   uniesione; górna połowa barierki po dalszej stronie opuszczona; krzesło przysunięte na wysokość piersi Pawła po
   dalszej stronie łóżka; Paweł po lewej, oczy otwarte, twarz ku Adze; Aga po prawej na krześle, jej lewa dłoń trzyma jego
   lewą na kołdrze; ekran monitora bez cyfr; reszta sali bez zmian. Warianty z tej samej klatki (po ok. 0,04 USD każdy):
   **2b** wyższy punkt kamery (UJ19-09, opcjonalnie), **2c** stan końcowy: oczy Pawła zamknięte, mocny uścisk (UJ19-19).
   Wszystkie do akceptacji przed wideo; sprawdzić, czy nie ma drugiej osoby, napisów i czy strony są zgodne z osią.
3. **Tło zbliżeń Pawła**: `M14…widok_N` w odbiciu lustrzanym (PIL, 0 USD) — okno i krzesło po prawej; sprawdzić, czy po
   odbiciu nie ma lustrzanych napisów (na panelu są tabliczki — jeśli czytelne, rozmyć/usunąć, ok. 0,04 USD).
4. **Odsłuchy przed generowaniem (decyzja właściciela):**
   - **E01-S12-009 „Dobrze.”** — mowa netto 1,31 s na jedno słowo (plan: ok. 0,6 s); sprawdzić, czy w pliku nie ma
     oddechu/dodatkowego dźwięku liczonego jako mowa; od tego zależy okno w UJ19-12.
   - **E01-S12-001** — 11 słów w 4,13 s (ok. 2,7 sł./s), szybciej niż „powoli, głosem zmienionym gorączką” z planu (1,7 sł./s);
     mowa kończy się na ostatniej próbce pliku (4,13 = długość pliku) — sprawdzić, czy końcówka nie jest ucięta.
   - Mowa do ostatniej próbki pliku także w **-006, -007, -009** — sprawdzić końcówki.
   - **E01-S12-005 „Co?”** — jedyny plik z „historii właściciela” (reszta: nowe ECHO-104); sprawdzić, czy to ten sam głos
     i ta sama barwa gorączkowa co pozostałe kwestie Pawła.
5. **Opcjonalnie:** detal ekranu monitora bez cyfr (Seedream z wycinka `M14…glowny`, ok. 0,04 USD), jeśli na wycinku są
   cyfry lub napisy.

Koszt przygotowania: 3 obrazy obowiązkowe (pkt 1, 2, 2c) ok. 0,12 USD; z opcjonalnymi (2b, poprawka tła z pkt 3, pkt 5)
do 6 obrazów, ok. 0,24 USD.

## 6. Długości i koszt (Seedance 2.5 Flash 480p, ok. 0,0675 USD/s)

| Ujęcie | Generować (s) | W montażu (s, po audio) | Koszt (USD) |
|---|---|---|---|
| UJ19-01 | 4 | 3,0 | 0,27 |
| UJ19-02 | 4 | 4,0 | 0,27 |
| UJ19-03 | 9 | 8,0 | 0,61 |
| UJ19-04 | 5 | 4,0 | 0,34 |
| UJ19-05 | 8 | 7,0 | 0,54 |
| UJ19-06 | 4 | 3,0 | 0,27 |
| UJ19-07 | 5 | 3,1 | 0,34 |
| UJ19-08 | 5 | 3,1 | 0,34 |
| UJ19-09 | 4 | 3,0 | 0,27 |
| UJ19-10 | 7 | 6,0 | 0,47 |
| UJ19-11 | 8 | 6,1 | 0,54 |
| UJ19-12 | 5 | 3,7 | 0,34 |
| UJ19-13 | 5 | 5,0 | 0,34 |
| UJ19-14 | 5 | 3,1 | 0,34 |
| UJ19-15 | 5 | 3,1 | 0,34 |
| UJ19-16 | 5 | 3,3 | 0,34 |
| UJ19-17 | 6 | 5,0 | 0,41 |
| UJ19-18 | 4 | 4,0 | 0,27 |
| UJ19-19 | 4 | 3,0 | 0,27 |
| **Razem wideo (19 klipów)** | **102 s** | **80,6 s** | **ok. 6,89 USD** (102 × 0,0675 = 6,885) |
| Obrazy przygotowawcze (sek. 5) | 3–6 obrazów | — | ok. 0,12–0,24 USD |

Metraż: scena po montażu ok. 80,6 s wobec deklarowanych 300 s (RZ-01, Q-01 w planie — bez zmian, nie dopełniam treścią).
Kadry PK19-1…PK19-6 z planu (sek. 6.2) nie są tu rozpisane — tylko na decyzję właściciela.
Generowanie: po jednym ujęciu, każde pokazane osobno (§11), tylko na wyraźne polecenie z kwotą.

## 7. Kontrola każdego wygenerowanego ujęcia (zanim pokażę właścicielowi)

1. Cały klip od 0 s w pełnej rozdzielczości, co 0,25 s (ruchu postaci jest mało, więc szczególnie: czy nikt nie
   „wstaje”, nie przesuwa się, nie pojawia się w drzwiach lub w tle).
2. Liczba osób = tyle, ile w karcie; nikt nie jest zdublowany; w zbliżeniach brak ramienia, głowy lub dłoni drugiej osoby
   na pierwszym planie; strony kadru zgodne z osią (Paweł z lewej patrzy w prawo, Aga z prawej patrzy w lewo).
3. Oczy Pawła zgodne z tabelą w sek. 3 (otwarte do UJ19-12 / zamknięte od końca UJ19-12); dłonie: jej LEWA na jego LEWEJ,
   ta sama dłoń na wierzchu; w UJ19-18 dokładnie dwie dłonie.
4. Usta: pomiar na wycinku ust co 0,1 s; plik audio przesuwany do ruchu ust (bez ponownego generowania); słuchający ma
   usta zamknięte; przy kwestiach < 1 s sprawdzić, czy ruch ust nie trwa dłużej niż mowa netto.
5. Monitor: ekran bez cyfr i napisów; skoki linii zmierzone z klatek, bit nałożony na nie; rytm bez przyspieszeń, bez linii
   płaskiej; identyfikator Agi bez tekstu.
6. Strój i rekwizyty zgodne z sek. 2–3 (stetoskop, identyfikator, kabel monitora, wezgłowie uniesione, barierka po stronie
   Agi opuszczona) na początku i na końcu klipu; drzwi poza kadrem.
7. Po miksie: strumień audio i poziom > -60 dB; tło bez buczenia (pasmo < 200 Hz), przerwy ciszy między bitami.
