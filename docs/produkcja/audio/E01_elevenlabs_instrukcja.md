# E01 — instrukcja generowania audio w ElevenLabs

> **ZERO-DOC-12/R1** · Głos przypisz do postaci i języka w każdej kwestii. Porównaj oryginał z EN, oddechy, akcent i granice widocznej mowy. Szept norweski pozostaje. W razie rozbieżności pierwszeństwo mają [decyzje montażowe](../../../docs/produkcja/ODCINKI_01_02_MONTAZ.md) i [testy Q01–Q15](../../../docs/produkcja/QA_ODCINKI_01_02.md). Starsze zatwierdzenia dotyczą ówczesnych wersji.


| Pole | Wartość |
|---|---|
| ID tematu | ZERO-PAKIET-026-instrukcja-elevenlabs-e01 |
| Data | 2026-12-05 |
| Etap | Operator, runda 2 z 5 (Sonnet 5.5, ECHO-042); poprawki z rundy 1: pole roli Agi z przeszłości, zapis słowny w polach wklejenia, ustawienia i definicje głosów w `.txt`, okna w ms i klatkach 24 fps |
| Zlecenie | ECHO-067 (konkretna instrukcja generowania audio w ElevenLabs dla E01, ze wszystkimi kwestiami i poprawkami, żeby generować audio przed wideo), ECHO-036 (czasy w ms), ECHO-046 (synchronizacja tekstów), ECHO-047 (warstwa wykonania), ECHO-062 (głosy przez ElevenLabs), ECHO-068 (cały kontekst sytuacji i roli), ECHO-072 (głos i wideo osobno, długość audio wyznacza długość klipu), ECHO-073 (ffmpeg najpierw, styl anime pierwszy), ECHO-070 (instrukcje dopiero po wprowadzeniu zmian z pytań) |
| Para plików | `docs/produkcja/audio/E01_elevenlabs_instrukcja.md` (ten plik) oraz `docs/produkcja/audio/E01_elevenlabs_kwestie.txt` (150 bloków wypowiedzi gotowych do wklejenia; na początku pliku komplet zasad stałych, ustawień i definicji 27 symboli głosów, a w każdym bloku pole USTAWIENIA, więc plik `.txt` wystarcza do generowania bez tego pliku) |
| Zakres | Wszystkie wypowiedzi mówione E01 ze scenariusza: 149 kwestii z etykietą mówcy oraz komunikat „Automat” ze Sceny 10 (SC L989), razem 150 wypowiedzi. Sceny 8 i 15 oraz wstawka T-7 nie mają kwestii mówionych. Dźwięki głosowe bez słów (śmiech, tło głosów) są na osobnej liście DZWIEK-E01-01..11 w pliku `.txt` i w sekcji 9 tej instrukcji. |
| Poza zakresem | Wideo, muzyka, efekty dźwiękowe, wybór głosów z biblioteki, konta, klucze, wywołania API, generowanie czegokolwiek. Nic z tego pliku nie zostało jeszcze wygenerowane. |
| Kto czyta | Właściciel (decyzje ABC w sekcji 8), orkiestrator i operator skryptu REST z ECHO-069 (późniejszy temat), osoba prowadząca generowanie |

## 0. Źródła, hierarchia i legenda

### 0.1 Źródła z hashami (pliki stałe, SHA-256 przeliczone 2026-12-05 tuż przed oddaniem)

| Źródło | SHA-256 |
|---|---|
| `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md` (scenariusz E01, rząd 1; linie „SC Lnnn” liczone w tym pliku) | `07ebe3047986166d4f1ea070fc3d46d5436cc3e38825e487782216706d27b75f` |
| `scenariusze/MANIFEST.sha256` | `0595a2cdf10ae83c86216eec202816ba91928f0874c121664b224baabb154911` |
| `docs/analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/raport.md` | `785f9e30f8a7491086aa04816791d0264c22f66819d3e52f153cd497fe01f43e` |
| `docs/analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/tabela_rozbieznosci.md` | `2126bfb0cc8a01916201121b6548ffdc69e3710ec964a233aa4cd0b5c846e8c3` |

### 0.2 Źródła bez hasha (pliki żywe lub w toku rund; cytowane po identyfikatorach)

- `autobot/DECYZJE.md`: ECHO-020, -027, -030, -031, -036, -046, -047, -048, -050 do -065, -067, -068, -069, -070, -072, -073, -075, -076, -077.
- `autobot/SCENARIUSZE.md`: sekcja „Temat ZERO-PAKIET-026-instrukcja-elevenlabs-e01” (kryteria S-V1..S-V7 oraz S-D1..S-D3 i S-D5).
- `docs/produkcja/kanon/KANON_WDROZENIE_RAPORT.md` (tabela zmian kanonicznych, KANON-002) i `docs/produkcja/pakiet/E01_rejestr_decyzji_kanonicznych.md` (w toku, tylko odczyt).
- `docs/produkcja/pakiet/A03_biblia_postaci.md`, `A04_arkusze_glosow.md` (źródło opisów głosów i rozbieżności RG-01..RG-16), `A07_biblia_dzwieku.md`.
- `docs/produkcja/ujecia/UJ02..UJ23` (tabele czasów kwestii; UJ07, UJ09, UJ15 i UJ19 są w toku rund: tekst kwestii zawsze ze scenariusza, czas z UJ z adnotacją „UJ w toku” przy bloku) oraz `docs/produkcja/ZERO-PROD-002-scena1-kling/scena1_kling.md` (Scena 1, oś w ms).
- `media/test_scena1/audio_scena1_otwarcie.json` i `media/elevenlabs_historia/indeks.json` (pliki właściciela, tylko odczyt; test niezatwierdzony; praktyka: model `eleven_v4`, stabilność 0,5, krótki opis emocji w nawiasie kwadratowym przed tekstem).
- Dokumentacja ElevenLabs (oficjalna, pobrana 2026-12-05 przez curl z `elevenlabs.io/docs/*.md`; indeks: https://elevenlabs.io/docs/llms.txt). Adresy przy każdym twierdzeniu w sekcji 3.

### 0.3 Hierarchia przy sprzeczności

Scenariusz E01 (rząd 1) wygrywa z decyzjami ECHO, te z plikami UJ i pakietu. Jeżeli sprzeczność jest wewnątrz scenariusza, nie jest rozstrzygana: pokazuję dwa cytaty (sekcja 7) i pytam w sekcji 8. Rozstrzygnięcia nie dopisuje ani ta instrukcja, ani plik `.txt`.

### 0.4 Legenda oznaczeń

- **SC Lnnn**: numer linii w scenariuszu E01 (plik z 0.1). Etykieta mówcy ma zwykle numer o jeden mniejszy niż pierwsza linia tekstu kwestii.
- **PROPOZYCJA REZYSERSKA**: element dodany przez operatora (znacznik emocji, tempo, odległość, wersja tłumaczenia), nie kanon.
- **BRAK DANYCH**: źródła nie podają; nie wymyślam (granice G2, G3).
- **WYLICZENIE**: wartość policzona z podanej metody, nie z pliku źródłowego.
- **NIEPOTWIERDZONE**: twierdzenia o ElevenLabs, których nie znalazłem w oficjalnej dokumentacji pobranej 2026-12-05.
- **RG-nn**: rozbieżność źródeł z `A04_arkusze_glosow.md`, sekcja 2.
- **Symbol głosu** (np. G-KAROLINA): etykieta stała w obu plikach; inny symbol dla innego wieku Very, Dąbrowskiego i Agi (sekcja 2).
- **ID kwestii**: `E01-<sekwencja>-<numer>`. Sekwencje: S01..S14 (sceny), P1..P4 (bloki przeszłości), W10, W05, W01 (wstawki medialne T-10, T-5, T-1).

## 1. Zasady stałe

1. **Tekst kanoniczny nie jest zmieniany.** Pole „TEKST DOSŁOWNY PL” w pliku `.txt` jest identyczne ze scenariuszem (sprawdzone skryptem: 150 z 150 wypowiedzi, 0 różnic literalnych). Zmiana tekstu to decyzja kanoniczna właściciela (G2, G3).
2. **Znaczniki tylko w osobnym polu.** Do ElevenLabs wklejasz pole „TEKST DO WKLEJENIA”. Znacznik w nawiasie kwadratowym przed tekstem (np. `[amused, teasing, smiling]`) to PROPOZYCJA REZYSERSKA wzorowana na Twoim teście Sceny 1; tekst po nawiasie jest dosłowny. Dydaskalia scenariusza (nawiasy przy etykiecie, np. „cicho”) nie są czytane na głos.
3. **Jedna wypowiedź, jeden plik.** Długość pliku audio wyznacza długość klipu wideo (ECHO-072: klip 4-30 s), więc każda wypowiedź ma własny plik, a scalanie i odstępy robi montaż (ffmpeg, ECHO-073).
4. **Model.** Wszędzie `eleven_v4` (ECHO-072, ECHO-030/031: tylko najnowsza wersja). Inne modele ElevenLabs nie są opisane w tej instrukcji.
5. **Głosy wybierasz Ty.** Instrukcja podaje opisy i kryteria; nie rankinguje głosów ani narzędzi i nie wskazuje konkretnego głosu z biblioteki (ECHO-027).
6. **Czas docelowy jest celem kontroli, nie parametrem.** Czy `eleven_v4` pozwala regulować tempo przez Speed, jest NIEPOTWIERDZONE (sprzeczność źródeł, sekcje 3.2 i 3.3); długość mierzysz po generacji i porównujesz z polem „CZAS DOCELOWY (ms)”. Rozbieżności źródeł czasu są w bloku pokazane, nie rozstrzygane.
7. **Brak sekretów w repozytorium.** Klucza API ani danych konta nie wpisujesz do żadnego pliku w repo ani do czatu. Ta instrukcja niczego nie wywołuje.
8. **Nie nadpisuj.** Każdy take ma własny sufiks wersji (sekcja 3.8); zatwierdzony take zapisujesz w rejestrze kontroli (sekcja 5).
9. **Rozbieżności i luki zgłaszasz, nie zgadujesz.** Jeśli kwestia ma w polu uwagi „RG-nn” albo „BRAK DANYCH”, generujesz wersję testową i pytasz (sekcja 8).
10. **Prawa i licencje głosów** (biblioteka głosów, okresy wypowiedzenia, użycie komercyjne) nie są tu rozstrzygane: temat PAKIET-010 jest w kolejce. Zob. luki, sekcja 10.

## 2. Głosy postaci

### 2.1 Jak to działa

E01 ma 150 wypowiedzi i 27 symboli głosu (tabela zbiorcza w sekcji 4 podaje symbol przy każdej wypowiedzi). Jedna osoba w kilku wiekach ma kilka symboli: Vera pięć (G-VERA-P1, -P2, -P3, -P4, -DZIS), Dąbrowski trzy (G-DABROWSKI-P1, -P2, -P3), Aga trzy (G-AGA-MALA, -19, -DZIS). Dla każdego symbolu poniżej jest opis do pola Voice Design (po angielsku, w formacie z dokumentacji), tembr i akcent z arkuszy A04 oraz uwagi. Wszystkie opisy to PROPOZYCJA REZYSERSKA z `A04_arkusze_glosow.md`, nie kanon scenariusza (ECHO-047).

### 2.2 Dwie drogi do głosu: biblioteka albo Voice Design

Decyzja, którą drogą idziesz dla którego symbolu, jest Twoja (pytanie Q5 w sekcji 8). Dokumentacja opisuje obie drogi:

- **Voice Design** tworzy głos z opisu tekstowego. Po „Generate” dostajesz trzy podglądy; opłata dotyczy tylko znaków tekstu podglądu, raz, nie trzy razy; zapis wybranego głosu zajmuje jeden slot głosu. Głosy z Voice Design działają z Eleven v4 i są oznaczone jako eksperymentalne, na v4 „mogą być mniej performatywne niż na wcześniejszych modelach”; dokumentacja wskazuje, że Professional Voice Clones dają najwyższą jakość i spójność (https://elevenlabs.io/docs/eleven-creative/voices/voice-design, pobrano 2026-12-05).
- **Voice Library** to publiczna biblioteka głosów (https://elevenlabs.io/docs/eleven-creative/voices/voice-library, pobrano 2026-12-05). Filtry w dokumentacji: język, akcent (po wybraniu języka), przypadek użycia, płeć, wiek, okres wypowiedzenia (notice period), wykluczenie Live Moderation, poziom jakości. Głos z biblioteki można użyć bez zapisywania do „My Voices”; zapis przyciskiem „+” jest opcjonalny i, wg dokumentacji, nie zajmuje slotów własnych głosów. Dokumentacja podaje też, że głosy z biblioteki nie są dostępne przez API dla użytkowników planu darmowego.

### 2.3 Kryteria wyboru głosu z biblioteki (bez rankingu i bez wskazania konkretnego głosu)

Kryteria do odhaczenia przy odsłuchu, w kolejności sprawdzania. Instrukcja nie mówi, który głos je spełnia (ECHO-027).

1. **Język i akcent zgodne z kartą symbolu** (sekcja 2.5): polski standardowy dla większości (Vera i Aga po polsku, bez napisów, poza szeptem Very „Nå er alt over.” w pierwszej scenie w laboratorium; ECHO-319, było: norweski akcent w polskim dla Very); angielski dla Rzecznika WHO. Dokumentacja: filtr języka zwraca głosy trenowane na danym języku, a głosy oznaczone językiem „najlepiej działają w tym języku” (Voice Library, link wyżej).
2. **Płeć i zakres wieku brzmienia** zgodne z kartą (A04: zakresy wieku głosu).
3. **Barwa i tempo** zgodne z opisem tembru z karty; tempo źródłowe w słowach na sekundę jest w polu „Tempo i pauzy” przy każdej kwestii w `.txt`.
4. **Zakres emocji.** Dokumentacja: tagi działają łatwiej, gdy dana emocja jest w danych treningowych głosu, a głos medytacyjny nie będzie przekonująco krzyczał (https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices#prompting-eleven-v4, sekcja „Voice selection” i „Single speaker examples”). Sprawdź na próbce: czy głos potrafi ściszyć się do szeptu (Vera dziś, Aga zmęczona), zaśmiać się (Karolina, Michał), mówić urzędowo (Prezenterka, Premier).
5. **Spójność w rodzinach głosu.** Vera P1..dziś, Dąbrowski P1..P3 i Aga mała..dziś mają „rozpoznawalnie tę samą osobę” (to wymóg opisu twarzy w materiałach MAT-R4 ARCH-02 L56, przyjęty dla głosu jako PROPOZYCJA w A04). Zob. sekcja 2.4.
6. **Jakość nagrania głosu referencyjnego.** Dokumentacja Eleven v4: model wiernie odtwarza cechy głosu źródłowego, w tym szum i niedoskonałości; jakość materiału źródłowego ma znaczenie (https://elevenlabs.io/docs/overview/capabilities/text-to-speech/eleven-v4, pobrano 2026-12-05). Filtr jakości „Studio Quality” istnieje w bibliotece.
7. **Okres wypowiedzenia i warunki użycia.** Dokumentacja bibliotek podaje, że głosy mogą mieć okres wypowiedzenia (maksymalnie 2 lata). Czy to zgodne z planem komercyjnym serialu, rozstrzyga temat praw i licencji (PAKIET-010), nie ta instrukcja.
8. **Próbka na trzech kwestiach.** Przed zatwierdzeniem głosu wygeneruj trzy kwestie z karty symbolu o różnym rejestrze (pole „Kwestie próbne” w karcie symbolu, sekcja 2.5) i odsłuchaj kolejno.

### 2.4 Rodziny głosu w różnym wieku i języku

- **Ten sam człowiek w kilku wiekach.** Droga a) osobny głos na każdy okres (z opisu z karty); droga b) jeden głos bazowy, zmiana wieku tylko tagiem i tekstem. Czy `eleven_v4` pozwala „postarzyć” głos tagiem, jest NIEPOTWIERDZONE w dokumentacji (v4 opisuje tagi emocji i dźwięków, nie wiek). Wybór drogi: Q5 i Q10.
- **Podobieństwo głosów Very i Agi** (matka i córka) zależy od odpowiedzi na ECHO-020 i od sprzeczności w sekcji 7 (RG-10); nie rozstrzygam.
- **Język obcy w polskim głosie.** Dokumentacja Eleven v4 (rozdział „Native accent handling”): gdy język generowanej mowy zgadza się z językiem głosu referencyjnego, akcent jest zachowany; gdy się różni, v4 „generuje płynną, naturalną mowę w języku docelowym”, a nie przenosi akcentu głosu referencyjnego (https://elevenlabs.io/docs/overview/capabilities/text-to-speech/eleven-v4, pobrano 2026-12-05). Skutki dla E01: kwestię norweską (szept Very, ECHO-109, pierwsza scena w laboratorium) i angielską (Rzecznik WHO) trzeba generować z tekstem w danym języku (sekcja 3.7); Vera i Aga poza tym szeptem mówią po polsku (ECHO-318/319), a polski z norweskim akcentem (Vera P1; siła akcentu otwarta, Q9) wymaga testu: dokumentacja wspomina, że tagami można próbować kierować akcentem, „ale wyniki mogą się różnić”.

### 2.5 Karty symboli

Kolejność jak w tabeli zbiorczej: role główne, potem drobne. „Opis źródłowy” to cytat z A04; „Prompt do pola Voice Design” to ten sam opis dopasowany do formatu zalecanego w dokumentacji: `Native <język>. <płeć, wiek>. <poziom jakości>. <barwa, tempo, sposób mówienia>`, z usuniętymi słowami efektów („phone”, „radio”, „echo”), bo dokumentacja odradza słowa FX w opisie głosu (https://elevenlabs.io/docs/eleven-creative/voices/voice-design, „Common pitfalls to avoid”). Poziom jakości „Good quality” to PROPOZYCJA (dokumentacja podaje listę: Ok, Good, Very good, Excellent, Studio, Broadcast quality; zastrzega, że takie frazy mogą obniżać dokładność przy bardzo niszowych głosach).

#### G-KAROLINA — Karolina, 19 lat

- Arkusz źródłowy: GL-01 (A04 4.1). Wypowiedzi: 14 (E01-S01-001 do E01-S09-008).
- Tembr (A04, PROPOZYCJA REZYSERSKA): jasny, ciepły, średnio-wysoki; lekko przydymiony przy śmiechu.
- Język i akcent: polski standardowy; akcent w SC i materiałach: BRAK DANYCH (A04, szukano: SZ-AK); PROPOZYCJA: neutralna polszczyzna warszawska.
- Opis źródłowy z A04 (EN, bez zmian): `Young woman, 19. Warm, bright, mid-high voice with a quick, easy delivery and an unforced laugh; everyday Warsaw Polish speech rhythm; when worried she drops to a soft, close, slightly breathy murmur with short broken sentences.`
- **Prompt do pola Voice Design (PROPOZYCJA, format z dokumentacji):** `Native Polish. Young woman, 19. Good quality. Warm, bright, mid-high voice with a quick, easy delivery and an unforced laugh; everyday Warsaw Polish speech rhythm; when worried she drops to a soft, close, slightly breathy murmur with short broken sentences.`
- Kwestie próbne (różny rejestr i długość; sekcja 2.3 pkt 8): E01-S01-001 (2500 ms); E01-S05-006 (6400 ms); E01-S09-008 (500 ms).
- Uwaga: Trzy rejestry: głośna radość (S1), przyciszony głos „z knajpy” (S5, przez telefon), ciche urwane zdania (S9).

#### G-MICHAL — Michał, 22 lata

- Arkusz źródłowy: GL-02 (A04 4.2). Wypowiedzi: 4 (E01-S01-002 do E01-S01-011).
- Tembr (A04, PROPOZYCJA REZYSERSKA): spokojny, ciepły, średnio-niski; szczery, bez ironii.
- Język i akcent: polski standardowy; akcent w SC i materiałach: BRAK DANYCH (A04, szukano: SZ-AK); PROPOZYCJA: neutralna polszczyzna warszawska.
- Opis źródłowy z A04 (EN, bez zmian): `Young man, 22. Warm, calm, slightly low-mid voice; relaxed and unhurried; entirely sincere — no irony, no performing; a faint smile in the voice.`
- **Prompt do pola Voice Design (PROPOZYCJA, format z dokumentacji):** `Native Polish. Young man, 22. Good quality. Warm, calm, slightly low-mid voice; relaxed and unhurried; entirely sincere, no irony, no performing; a faint smile in the voice.`
- Kwestie próbne (różny rejestr i długość; sekcja 2.3 pkt 8): E01-S01-002 (2875 ms); E01-S01-004 (4000 ms); E01-S01-011 (2250 ms).
- Uwaga: Mówi tylko w Scenie 1 (4 wypowiedzi).

#### G-MARTA — dr Marta Kowalska, 38 lat

- Arkusz źródłowy: GL-03 (A04 4.3). Wypowiedzi: 24 (E01-S01-008 do E01-S11-006).
- Tembr (A04, PROPOZYCJA REZYSERSKA): niskośredni, opanowany, szybka dykcja, lekko szorstki od długich zmian.
- Język i akcent: polski standardowy; akcent w SC i materiałach: BRAK DANYCH (A04, szukano: SZ-AK); PROPOZYCJA: neutralna polszczyzna warszawska.
- Opis źródłowy z A04 (EN, bez zmian): `Woman, 38. Low-mid, controlled, brisk professional voice with clipped phrasing, slightly rough from long shifts; neutral and efficient at work; with her daughter the same voice warms, slows and softens. Over a phone speaker: thin, tinny, hurried.`
- **Prompt do pola Voice Design (PROPOZYCJA, format z dokumentacji):** `Native Polish. Woman, 38. Good quality. Low-mid, controlled, brisk professional voice with clipped phrasing, slightly rough from long shifts; neutral and efficient at work; with her daughter the same voice warms, slows and softens.`
- Kwestie próbne (różny rejestr i długość; sekcja 2.3 pkt 8): E01-S01-008 (2500 ms); E01-S02-006 (6000 ms); E01-S11-006 (5000 ms).
- Uwaga: Z opisu A04 usunięto zdanie o głośniku telefonu: dokumentacja Voice Design odradza słowa typu „phone” w opisie głosu (sekcja 2.5, akapit wstępny: Common pitfalls to avoid); filtr telefonu dodaje się w montażu (A07).

#### G-TOMEK — Tomek Wiśniewski, 35 lat

- Arkusz źródłowy: GL-04 (A04 4.4). Wypowiedzi: 6 (E01-S02-001 do E01-S06-007).
- Tembr (A04, PROPOZYCJA REZYSERSKA): swobodny, średnio-niski, zmęczony dyżurem, przyjazny.
- Język i akcent: polski standardowy; akcent w SC i materiałach: BRAK DANYCH (A04, szukano: SZ-AK); PROPOZYCJA: neutralna polszczyzna warszawska.
- Opis źródłowy z A04 (EN, bez zmian): `Man, 35. Easygoing mid-low voice, tired but friendly; short plain sentences with a half-smile; a reassuring tone that is slightly too casual.`
- **Prompt do pola Voice Design (PROPOZYCJA, format z dokumentacji):** `Native Polish. Man, 35. Good quality. Easygoing mid-low voice, tired but friendly; short plain sentences with a half-smile; a reassuring tone that is slightly too casual.`
- Kwestie próbne (różny rejestr i długość; sekcja 2.3 pkt 8): E01-S02-001 (2800 ms); E01-S06-007 (1600 ms).

#### G-VERA-P1 — Vera, 24 lata (blok P1)

- Arkusz źródłowy: GL-05, kolumna P1 (A04 4.5). Wypowiedzi: 6 (E01-P1-001 do E01-P1-012).
- Tembr (A04, PROPOZYCJA REZYSERSKA): jasny, lekki, średnio-wysoki.
- Język i akcent: polski (ECHO-319; Vera mówi po polsku poza szeptem w pierwszej scenie w laboratorium); akcent norweski w polskim: siła SPRZECZNA w SC (L190-L191 "lekki akcent" vs L193 "silnym akcentem"; A04 RG-13): nie rozstrzygać, test wariantów.
- Opis źródłowy z A04 (EN, bez zmian): `Young woman, 24, Norwegian. Light, clear mid-high voice; careful, slightly stiff Polish with a Norwegian accent (strength per RG-13: light or strong, to be decided), correct grammar, deliberate pauses; shy confidence.`
- **Prompt do pola Voice Design (PROPOZYCJA, format z dokumentacji):** `Native Norwegian, speaking Polish. Young woman, 24. Good quality. Light, clear mid-high voice; careful, slightly stiff Polish with a [slight | thick] Norwegian accent (RG-13 open: test both words), correct grammar, deliberate pauses; shy confidence.`
- Kwestie próbne (różny rejestr i długość; sekcja 2.3 pkt 8): E01-P1-001 (2000 ms); E01-P1-005 (5200 ms); E01-P1-012 (4400 ms).
- Uwaga: Siła akcentu sprzeczna w SC (RG-13, sekcja 7). Dokumentacja Voice Design: „thick” często daje lepsze wyniki niż „strong” przy opisie siły akcentu (https://elevenlabs.io/docs/eleven-creative/voices/voice-design, pobrano 2026-12-05).

#### G-VERA-P2 — Vera, ok. 35 lat (blok P2)

- Arkusz źródłowy: GL-05, kolumna P2 (A04 4.5). Wypowiedzi: 7 (E01-P2-001 do E01-P2-016).
- Tembr (A04, PROPOZYCJA REZYSERSKA): niższy, rozluźniony, pewny.
- Język i akcent: polski „prawie bez akcentu” (SC L432); do córki także po polsku, bez napisów (zmiana SC w ECHO-318; było: norweski, SC L513-L517).
- Opis źródłowy z A04 (EN, bez zmian): `Woman, about 35. Settled, lower, relaxed voice; fluent Polish with almost no accent; quick overlapping exchanges with a colleague; quiet certainty.`
- **Prompt do pola Voice Design (PROPOZYCJA, format z dokumentacji):** `Native Polish. Woman, about 35. Good quality. Settled, lower, relaxed voice; fluent Polish with almost no accent; quick overlapping exchanges with a colleague; quiet certainty.`
- Kwestie próbne (różny rejestr i długość; sekcja 2.3 pkt 8): E01-P2-001 (8800 ms); E01-P2-016 (1700 ms).
- Uwaga: Do córki (E01-P2-016) mówi po polsku, bez napisów (ECHO-318; było: po norwesku, SC L516, RG-02) — wariant NO dla P2-016 nieaktualny; dla bloku P3 bez zmian.

#### G-VERA-P3 — Vera, ok. 49 lat (blok P3)

- Arkusz źródłowy: GL-05, kolumna P3 (A04 4.5). Wypowiedzi: 13 (E01-P3-002 do E01-P3-025).
- Tembr (A04, PROPOZYCJA REZYSERSKA): równy, głęboki, kontrolowany.
- Język i akcent: polski; akcent w SC: BRAK DANYCH (MAT-R4 BP3 L12: „bez akcentu”, A04 RG-04); do córki także po polsku, bez napisów (ECHO-319; było: norweski, SC L711-L714).
- Opis źródłowy z A04 (EN, bez zmian): `Woman, about 49. Level, controlled, low-mid voice; calm to the point of flatness; minimal accent; no raised volume, no tremor.`
- **Prompt do pola Voice Design (PROPOZYCJA, format z dokumentacji):** `Native Polish. Woman, about 49. Good quality. Level, controlled, low-mid voice; calm to the point of flatness; minimal accent; no raised volume, no tremor.`
- Kwestie próbne (różny rejestr i długość; sekcja 2.3 pkt 8): E01-P3-002 (1600 ms); E01-P3-023 (6800 ms); E01-P3-025 (1200 ms).
- Uwaga: Akcent w SC: BRAK DANYCH (RG-04). W gabinecie także po polsku, bez napisów (ECHO-319; było: po norwesku, SC L714).

#### G-VERA-P4 — Vera, ok. 52 lata (blok P4)

- Arkusz źródłowy: GL-05, kolumna P4 (A04 4.5). Wypowiedzi: 1 (E01-P4-001).
- Tembr (A04, PROPOZYCJA REZYSERSKA): cienki, przygaszony, prawie bez dźwięczności.
- Język i akcent: polski, bez napisu (ECHO-319; było: norweski, SC L900); jedno zdanie „To było moje.” (ECHO-359; było: jedno słowo „Moje.”).
- Opis źródłowy z A04 (EN, bez zmian): `Woman, about 52. Thin, muted voice; a single whispered word in Norwegian, barely voiced.`
- **Prompt do pola Voice Design (PROPOZYCJA, format z dokumentacji):** `Native Polish. Woman, about 52. Good quality. Thin, muted voice; a single whispered sentence, barely voiced.`
- Kwestie próbne (różny rejestr i długość; sekcja 2.3 pkt 8): E01-P4-001 (1200 ms, SZACUNEK; było 1000).
- Uwaga: Jedna wypowiedź, jedno zdanie (SC L901; ECHO-359).

#### G-VERA-DZIS — Vera, 64 lata (czasy teraźniejsze, Scena 3)

- Arkusz źródłowy: GL-05, kolumna „dziś” (A04 4.5). Wypowiedzi: 1 (E01-S03-001).
- Tembr (A04, PROPOZYCJA REZYSERSKA): niski, suchy; szept, w którym barwa jest ledwie słyszalna.
- Język i akcent: norweski szept (SC L281); nota SC L52: polski z „wyraźnym norweskim akcentem” (RG-01).
- Opis źródłowy z A04 (EN, bez zmian): `Woman, 64. Low, dry, steady whisper in Norwegian; unhurried; the calm of someone who has arrived where she wanted to be.`
- **Prompt do pola Voice Design (PROPOZYCJA, format z dokumentacji):** `Native Norwegian. Woman, 64. Good quality. Low, dry, steady whisper; unhurried; the calm of someone who has arrived where she wanted to be.`
- Kwestie próbne (różny rejestr i długość; sekcja 2.3 pkt 8): E01-S03-001 (1500 ms).
- Uwaga: Jedna wypowiedź (SC L282). Nota SC L52 mówi o polskim z norweskim akcentem (RG-01, sekcja 7).

#### G-DABROWSKI-P1 — Marek Dąbrowski, 30 lat (blok P1)

- Arkusz źródłowy: GL-06, P1 (A04 4.6). Wypowiedzi: 6 (E01-P1-004 do E01-P1-013).
- Tembr (A04, PROPOZYCJA REZYSERSKA): ciepły, lekko szorstki baryton, roztargniony.
- Język i akcent: polski standardowy; akcent w SC i materiałach: BRAK DANYCH (A04, szukano: SZ-AK); PROPOZYCJA: neutralna polszczyzna warszawska.
- Opis źródłowy z A04 (EN, bez zmian): `Man, 30. Warm, slightly rough baritone; absent-minded and a little rumpled; pauses mid-thought, then speaks with careful attention.`
- **Prompt do pola Voice Design (PROPOZYCJA, format z dokumentacji):** `Native Polish. Man, 30. Good quality. Warm, slightly rough baritone; absent-minded and a little rumpled; pauses mid-thought, then speaks with careful attention.`
- Kwestie próbne (różny rejestr i długość; sekcja 2.3 pkt 8): E01-P1-004 (800 ms); E01-P1-009 (8800 ms); E01-P1-013 (1600 ms).

#### G-DABROWSKI-P2 — Marek Dąbrowski, ok. 41 lat (blok P2)

- Arkusz źródłowy: GL-06, P2 (A04 4.6). Wypowiedzi: 9 (E01-P2-002 do E01-P2-018).
- Tembr (A04, PROPOZYCJA REZYSERSKA): stabilny, koleżeński baryton.
- Język i akcent: polski standardowy; akcent w SC i materiałach: BRAK DANYCH (A04, szukano: SZ-AK); PROPOZYCJA: neutralna polszczyzna warszawska.
- Opis źródłowy z A04 (EN, bez zmian): `Man, about 41. Grounded, collegial baritone; at ease; finishes the other person's sentences.`
- **Prompt do pola Voice Design (PROPOZYCJA, format z dokumentacji):** `Native Polish. Man, about 41. Good quality. Grounded, collegial baritone; at ease; finishes the other person's sentences.`
- Kwestie próbne (różny rejestr i długość; sekcja 2.3 pkt 8): E01-P2-002 (2800 ms); E01-P2-007 (6400 ms); E01-P2-018 (1000 ms).
- Uwaga: Wiek WYLICZONY (A04, RG-08); w SC BRAK DANYCH.

#### G-DABROWSKI-P3 — Marek Dąbrowski, ok. 55 lat (blok P3)

- Arkusz źródłowy: GL-06, P3 (A04 4.6). Wypowiedzi: 2 (E01-P3-010 do E01-P3-012).
- Tembr (A04, PROPOZYCJA REZYSERSKA): zmęczony, zamknięty, płaski baryton.
- Język i akcent: polski standardowy; akcent w SC i materiałach: BRAK DANYCH (A04, szukano: SZ-AK); PROPOZYCJA: neutralna polszczyzna warszawska.
- Opis źródłowy z A04 (EN, bez zmian): `Man, about 55. Tired, closed baritone; flat and careful; long pauses; the voice of someone who has stopped explaining himself.`
- **Prompt do pola Voice Design (PROPOZYCJA, format z dokumentacji):** `Native Polish. Man, about 55. Good quality. Tired, closed baritone; flat and careful; long pauses; the voice of someone who has stopped explaining himself.`
- Kwestie próbne (różny rejestr i długość; sekcja 2.3 pkt 8): E01-P3-010 (400 ms); E01-P3-012 (800 ms).
- Uwaga: Wiek WYLICZONY (A04, RG-08).

#### G-AGA-MALA — Aga, 4-5 lat (blok P2)

- Arkusz źródłowy: GL-07, mała Aga (A04 4.7). Wypowiedzi: 2 (E01-P2-015 do E01-P2-017).
- Tembr (A04, PROPOZYCJA REZYSERSKA): jasny, wysoki, dziecięcy; piskliwy z radości.
- Język i akcent: po polsku, także do mamy, bez napisów (ECHO-318; było: norweski do mamy, SC L513); do taty: po polsku jak nagranie.
- Opis źródłowy z A04 (EN, bez zmian): `Girl, 4–5. Bright, high, clear child's voice, bursting with excitement; short breathless phrases; Norwegian to her mother.`
- **Prompt do pola Voice Design (PROPOZYCJA, format z dokumentacji):** `Native Polish. Girl, 4-5. Good quality. Bright, high, clear child's voice, bursting with excitement; short breathless phrases.`
- Kwestie próbne (różny rejestr i długość; sekcja 2.3 pkt 8): E01-P2-015 (2700 ms); E01-P2-017 (2000 ms).
- Uwaga: GŁOS DZIECKA: polityka ElevenLabs wobec generowania głosu dziecka NIEPOTWIERDZONA (sekcja 3.10); nie generuj przed odpowiedzią na Q4.

#### G-AGA-19 — Aga, 19 lat (blok P3)

- Arkusz źródłowy: GL-07, 19 lat (A04 4.7). Wypowiedzi: 10 (E01-P3-001 do E01-P3-024).
- Tembr (A04, PROPOZYCJA REZYSERSKA): świeży, młody, naturalny, lekko zmęczony, średnio-wysoki.
- Język i akcent: polski (SC L639); w scenie pakowania także po polsku, bez napisów (ECHO-319; było: norweski, SC L711); MAT-R4 BP3 L245 „Aga podobnie” (lekki akcent w scenie pakowania, źródło rzędu 4) nieaktualne po ECHO-319.
- Opis źródłowy z A04 (EN, bez zmian): `Young woman, 19. Fresh, natural, slightly tired mid-high voice; direct; switches quietly to Norwegian with her mother in the packing scene.`
- **Prompt do pola Voice Design (PROPOZYCJA, format z dokumentacji):** `Native Polish. Young woman, 19. Good quality. Fresh, natural, slightly tired mid-high voice; direct; she switches quietly to Norwegian with her mother in one scene.`
- Kwestie próbne (różny rejestr i długość; sekcja 2.3 pkt 8): E01-P3-001 (3300 ms); E01-P3-020 (4000 ms); E01-P3-024 (400 ms).
- Uwaga: Po polsku (SC L639); w gabinecie także po polsku, bez napisów (ECHO-319; było: po norwesku, SC L711, RG-03).

#### G-AGA-DZIS — dr Aga Bryk, 34 lata (czasy teraźniejsze)

- Arkusz źródłowy: GL-07, dziś (A04 4.7). Wypowiedzi: 18 (E01-S04-002 do E01-S14-002).
- Tembr (A04, PROPOZYCJA REZYSERSKA): czysty, średni, rzeczowy; z czasem niski, suchy.
- Język i akcent: polski standardowy; akcent w SC i materiałach: BRAK DANYCH (A04, szukano: SZ-AK); PROPOZYCJA: neutralna polszczyzna warszawska.
- Opis źródłowy z A04 (EN, bez zmian): `Woman, 34. Clear, brisk, exact mid-range voice with clinical focus; over the days it lowers, dries and slows into a flat, exhausted near-whisper.`
- **Prompt do pola Voice Design (PROPOZYCJA, format z dokumentacji):** `Native Polish. Woman, 34. Good quality. Clear, brisk, exact mid-range voice with clinical focus; over the days it lowers, dries and slows into a flat, exhausted near-whisper.`
- Kwestie próbne (różny rejestr i długość; sekcja 2.3 pkt 8): E01-S04-002 (2000 ms); E01-S13-005 (4400 ms); E01-S14-002 (2000 ms).
- Uwaga: Najwięcej wypowiedzi (18). Łuk zmęczenia przez sceny S4, S7, S12, S13, S14: kolejność generowania w sekcji 3.9.

#### G-PAWEL — dr Paweł Bryk, 38 lat

- Arkusz źródłowy: GL-08 (A04 4.8). Wypowiedzi: 9 (E01-S04-001 do E01-S12-012).
- Tembr (A04, PROPOZYCJA REZYSERSKA): ciepły, spokojny baryton kogoś, kto lubi tłumaczyć; w S12 ochrypły od gorączki.
- Język i akcent: polski standardowy; akcent w SC i materiałach: BRAK DANYCH (A04, szukano: SZ-AK); PROPOZYCJA: neutralna polszczyzna warszawska.
- Opis źródłowy z A04 (EN, bez zmian): `Man, 38. Warm, calm, unhurried baritone of someone who likes to explain; dry humour. In the ICU the same voice roughened by fever, quieter, with long pauses and a thin edge of effort.`
- **Prompt do pola Voice Design (PROPOZYCJA, format z dokumentacji):** `Native Polish. Man, 38. Good quality. Warm, calm, unhurried baritone of someone who likes to explain; dry humour. In one later scene the same voice is roughened by fever, quieter, with long pauses and a thin edge of effort.`
- Kwestie próbne (różny rejestr i długość; sekcja 2.3 pkt 8): E01-S04-001 (3600 ms); E01-S12-001 (6900 ms); E01-S12-012 (600 ms).
- Uwaga: Dwa rejestry: zdrowy (S4) i ochrypły od gorączki (S12). Jeden głos, dwie generacje z różnym opisem w znaczniku.

#### G-JOANNA — Joanna, pielęgniarka

- Arkusz źródłowy: GL-09 (A04 4.9). Wypowiedzi: 5 (E01-S04-006 do E01-S13-004).
- Tembr (A04, PROPOZYCJA REZYSERSKA): praktyczny, równy, średni, bez ozdób.
- Język i akcent: polski standardowy; akcent w SC i materiałach: BRAK DANYCH (A04, szukano: SZ-AK); PROPOZYCJA: neutralna polszczyzna warszawska.
- Opis źródłowy z A04 (EN, bez zmian): `Woman, an experienced ward nurse. Steady, practical mid-range voice, brisk and exact; on the night shift's last hour, quiet and tired.`
- **Prompt do pola Voice Design (PROPOZYCJA, format z dokumentacji):** `Native Polish. Woman, an experienced ward nurse. Good quality. Steady, practical mid-range voice, brisk and exact; in the last hour of a night shift, quiet and tired.`
- Kwestie próbne (różny rejestr i długość; sekcja 2.3 pkt 8): E01-S04-006 (6800 ms); E01-S13-004 (1100 ms).
- Uwaga: Wiek w SC: BRAK DANYCH (MAT-R4: „40+”).

#### G-STUDENTKA — Studentka (blok P1)

- Arkusz źródłowy: DR-01 (A04 5.1). Wypowiedzi: 1 (E01-P1-002).
- Tembr (A04, PROPOZYCJA REZYSERSKA): jasny, pomocny, rzeczowy.
- Język i akcent: polski standardowy; akcent w SC i materiałach: BRAK DANYCH (A04, szukano: SZ-AK); PROPOZYCJA: neutralna polszczyzna warszawska.
- Opis źródłowy z A04 (EN, bez zmian): `Young woman, a university student. Light, helpful, matter-of-fact voice; brisk and friendly.`
- **Prompt do pola Voice Design (PROPOZYCJA, format z dokumentacji):** `Native Polish. Young woman, a university student. Good quality. Light, helpful, matter-of-fact voice; brisk and friendly.`
- Kwestie próbne (różny rejestr i długość; sekcja 2.3 pkt 8): E01-P1-002 (2400 ms).

#### G-MARCIN — Marcin, technik PSE (Scena 5, przez radio)

- Arkusz źródłowy: DR-02 (A04 5.1). Wypowiedzi: 1 (E01-S05-001).
- Tembr (A04, PROPOZYCJA REZYSERSKA): rzeczowy, średnio-niski, podniesiony nad hałasem terenu; wąskie pasmo radia.
- Język i akcent: polski standardowy; akcent w SC i materiałach: BRAK DANYCH (A04, szukano: SZ-AK); PROPOZYCJA: neutralna polszczyzna warszawska.
- Opis źródłowy z A04 (EN, bez zmian): `Man, a field technician. Practical, steady mid-low voice, slightly raised over outdoor noise; heard through a crackling two-way radio.`
- **Prompt do pola Voice Design (PROPOZYCJA, format z dokumentacji):** `Native Polish. Man, a field technician. Good quality. Practical, steady mid-low voice, slightly raised, as if speaking outdoors.`
- Kwestie próbne (różny rejestr i długość; sekcja 2.3 pkt 8): E01-S05-001 (5600 ms).
- Uwaga: Zdanie o radiu usunięte z promptu (słowa FX odradzane, sekcja 2.5, akapit wstępny); wąskie pasmo radia robi się w montażu (A07).

#### G-DYZURNA — Dyżurna PSE (Scena 6)

> **ECHO-391 (R2): dyżurna/dyspozytorka wypada ze sceny 8 (E01-S06-001 NIEUŻYWANA, plik nagrania zostaje); telefon dzwoni na biurku Marty, odbiera siedząc. Opisy dyżurnej poniżej = historia. Nie generować.**

- Arkusz źródłowy: DR-03 (A04 5.1). Wypowiedzi: 1 (E01-S06-001).
- Tembr (A04, PROPOZYCJA REZYSERSKA): donośny, rzeczowy, niesiony przez salę, bez paniki.
- Język i akcent: polski standardowy; akcent w SC i materiałach: BRAK DANYCH (A04, szukano: SZ-AK); PROPOZYCJA: neutralna polszczyzna warszawska.
- Opis źródłowy z A04 (EN, bez zmian): `Woman, a duty operator. Clear, carrying voice raised across a large room; businesslike, not alarmed.`
- **Prompt do pola Voice Design (PROPOZYCJA, format z dokumentacji):** `Native Polish. Woman, a duty operator. Good quality. Clear, carrying voice raised across a large room; businesslike, not alarmed.`
- Kwestie próbne (różny rejestr i długość; sekcja 2.3 pkt 8): E01-S06-001 (2800 ms).

#### G-LEKARZ-BERLIN — Lekarz z Berlina (Scena 7, wideokonferencja)

- Arkusz źródłowy: DR-04 (A04 5.1). Wypowiedzi: 3 (E01-S07-001 do E01-S07-005).
- Tembr (A04, PROPOZYCJA REZYSERSKA): poważny, miarowy, średnio-niski; lekkie echo łącza konferencji.
- Język i akcent: polski standardowy; akcent w SC i materiałach: BRAK DANYCH (A04, szukano: SZ-AK); PROPOZYCJA: neutralna polszczyzna warszawska.
- Opis źródłowy z A04 (EN, bez zmian): `Man, a doctor on a video link. Serious, matter-of-fact mid-low voice, measured; the slight echo of a conference connection.`
- **Prompt do pola Voice Design (PROPOZYCJA, format z dokumentacji):** `Native [Polish | English: Q11]. Man, a doctor. Good quality. Serious, matter-of-fact mid-low voice, measured.`
- Kwestie próbne (różny rejestr i długość; sekcja 2.3 pkt 8): E01-S07-001 (5500 ms); E01-S07-003 (11800 ms); E01-S07-005 (4000 ms).
- Uwaga: Język kwestii otwarty (RG-11, sekcja 7). Efekt łącza usunięty z promptu; dokłada go montaż.

#### G-BEATA — Beata (Scena 11)

- Arkusz źródłowy: DR-05 (A04 5.1). Wypowiedzi: 2 (E01-S11-002 do E01-S11-004).
- Tembr (A04, PROPOZYCJA REZYSERSKA): zwyczajny, lekko niepewny, szybki, urywa.
- Język i akcent: polski standardowy; akcent w SC i materiałach: BRAK DANYCH (A04, szukano: SZ-AK); PROPOZYCJA: neutralna polszczyzna warszawska.
- Opis źródłowy z A04 (EN, bez zmian): `Woman, a control-room colleague. Ordinary, slightly unsure voice; speaks quickly, then trails off.`
- **Prompt do pola Voice Design (PROPOZYCJA, format z dokumentacji):** `Native Polish. Woman, a control-room colleague. Good quality. Ordinary, slightly unsure voice; speaks quickly, then trails off.`
- Kwestie próbne (różny rejestr i długość; sekcja 2.3 pkt 8): E01-S11-002 (7500 ms); E01-S11-004 (3200 ms).

#### G-PREZENTERKA — Prezenterka (wstawka T-10)

- Arkusz źródłowy: DR-06 (A04 5.1). Wypowiedzi: 1 (E01-W10-001).
- Tembr (A04, PROPOZYCJA REZYSERSKA): telewizyjny, wyraźny, równy, profesjonalny.
- Język i akcent: polski standardowy; akcent w SC i materiałach: BRAK DANYCH (A04, szukano: SZ-AK); PROPOZYCJA: neutralna polszczyzna warszawska.
- Opis źródłowy z A04 (EN, bez zmian): `Woman, a television newsreader. Clear, even, professional broadcast voice; controlled, with managed concern under the surface.`
- **Prompt do pola Voice Design (PROPOZYCJA, format z dokumentacji):** `Native Polish. Woman, a television newsreader. Good quality. Clear, even, professional voice; controlled, with managed concern under the surface.`
- Kwestie próbne (różny rejestr i długość; sekcja 2.3 pkt 8): E01-W10-001 (12800 ms).

#### G-EPIDEMIOLOG — Epidemiolog (wstawka T-5)

- Arkusz źródłowy: DR-07 (A04 5.1). Wypowiedzi: 1 (E01-W05-001).
- Tembr (A04, PROPOZYCJA REZYSERSKA): zmęczony, bezpośredni, bez łagodzenia.
- Język i akcent: polski standardowy; akcent w SC i materiałach: BRAK DANYCH (A04, szukano: SZ-AK); PROPOZYCJA: neutralna polszczyzna warszawska.
- Opis źródłowy z A04 (EN, bez zmian): `Woman, an epidemiologist. Tired, direct voice, no cushioning; speaks plainly and lets the silence after her words stand.`
- **Prompt do pola Voice Design (PROPOZYCJA, format z dokumentacji):** `Native Polish. Woman, an epidemiologist. Good quality. Tired, direct voice, no cushioning; speaks plainly and lets the silence after her words stand.`
- Kwestie próbne (różny rejestr i długość; sekcja 2.3 pkt 8): E01-W05-001 (8000 ms).

#### G-PREMIER — Premier (wstawka T-1, na żywo)

- Arkusz źródłowy: DR-08 (A04 5.1). Wypowiedzi: 1 (E01-W01-001).
- Tembr (A04, PROPOZYCJA REZYSERSKA): ochrypły, wyczerpany, formalny, powolny.
- Język i akcent: polski standardowy; akcent w SC i materiałach: BRAK DANYCH (A04, szukano: SZ-AK); PROPOZYCJA: neutralna polszczyzna warszawska.
- Opis źródłowy z A04 (EN, bez zmian): `Man, a prime minister live on air. Hoarse, exhausted, formal voice of someone who has not slept for a week; steady but fraying.`
- **Prompt do pola Voice Design (PROPOZYCJA, format z dokumentacji):** `Native Polish. Man, a prime minister. Good quality. Hoarse, exhausted, formal voice of someone who has not slept for a week; steady but fraying.`
- Kwestie próbne (różny rejestr i długość; sekcja 2.3 pkt 8): E01-W01-001 (5500 ms).
- Uwaga: Kwestia urwana w SC (L1149 „do...”): urwanie jest w tekście, nie w efekcie.

#### G-RZECZNIK-WHO — Rzecznik WHO (Scena 14, po angielsku)

- Arkusz źródłowy: DR-09 (A04 5.1). Wypowiedzi: 1 (E01-S14-001).
- Tembr (A04, PROPOZYCJA REZYSERSKA): oficjalny, opanowany, angielski; płaski, kontrolowany.
- Język i akcent: angielski (SC L1194); akcent BRAK DANYCH.
- Opis źródłowy z A04 (EN, bez zmian): `Woman (per the scene description), a WHO spokesperson. Official, composed voice, speaking English; steady after an earlier failed attempt to finish reading.`
- **Prompt do pola Voice Design (PROPOZYCJA, format z dokumentacji):** `Native English. [Woman | Man: Q8], about 50, a WHO spokesperson. Good quality. Official, composed voice; steady after an earlier failed attempt to finish reading.`
- Kwestie próbne (różny rejestr i długość; sekcja 2.3 pkt 8): E01-S14-001 (7000 ms).
- Uwaga: Płeć sprzeczna w SC (RG-09, sekcja 7; Q8). Wypowiedź po angielsku, napisy polskie (SC L1194).

#### G-AUTOMAT — Automat (Scena 10, komunikat nagrany)

- Arkusz źródłowy: DR-10 (A04 5.1). Wypowiedzi: 1 (E01-S10-001).
- Tembr (A04, PROPOZYCJA REZYSERSKA): nagrany komunikat: płaski, uprzejmy, neutralny.
- Język i akcent: polski standardowy; akcent w SC i materiałach: BRAK DANYCH (A04, szukano: SZ-AK); PROPOZYCJA: neutralna polszczyzna warszawska.
- Opis źródłowy z A04 (EN, bez zmian): `Recorded automated telephone announcement; flat, polite, neutral voice.`
- **Prompt do pola Voice Design (PROPOZYCJA, format z dokumentacji):** `Native Polish. Good quality. Flat, polite, neutral voice of a recorded announcement.`
- Kwestie próbne (różny rejestr i długość; sekcja 2.3 pkt 8): E01-S10-001 (2500 ms).
- Uwaga: Płeć BRAK DANYCH. Słowo „telephone” usunięte z promptu; filtr telefonu w montażu.

### 2.6 Głosy znane z Twojej praktyki (bez oceny i bez przypisania do postaci)

Plik `media/elevenlabs_historia/indeks.json` (Twoja historia generowania, tylko odczyt) zawiera m.in. poniższe głosy. Podaję je wyłącznie jako informację, z którymi głosami już pracowałeś; nie sprawdzałem, czy któryś spełnia kryteria z sekcji 2.3, nie porównuję ich i nie przypisuję do postaci E01 (ECHO-027). Test otwarcia Sceny 1 (`media/test_scena1/audio_scena1_otwarcie.json`, niezatwierdzony) nie podaje nazw głosów.

- Warsaw Raw - Polish Narrator (`4sTkAZ73VySRfc1SEE97`), Luiza - Crisp, Rich and Expressive (`C8ZVSJxcymeT86xT429O`), Natalia - Nice & Friendly (`AwWFxYalAvioLDuxV9WV`), Alicja (`ldzFbnOs5w23MLcNBXQx`), Patryk | Conversational Speaker (`TfkrMC39TgmIwxRUP4Bd`), Matt – Deep & Calm (`jGk1sjruA9wQTyWDbhL9`), Kinga – Warm & Energetic Polish Voice (`hq1SDzCP9HutY7Ea9PAW`), Aleksandra AGK - Calm & Warm (`aAY9hMI6VU335JUszdRs`).
- Maciej – Calm and Natural (`Felxk19qinu917ocW9Ma`), Klara PRO (`NOWYzprzTwfZQqU76pBX`), Melania PL (`ITNQJp1lNjWbRXyrydj4`), Jarosław – Naturalny i stanowczy (`ihTsqWCgsTDbANOCuZD2`), Ania (`F4S1QHSHuBfGEaPzx8aN`), Irene wise and confident (`6BJSwM3QRbAChpMT6OLF`), Liam – Warm & Articulate (`4uhvFPkbY1bS6SM5NREF`).

## 3. Kroki operacyjne ElevenLabs

Wszystkie twierdzenia o ElevenLabs w tej sekcji pochodzą z oficjalnej dokumentacji pobranej 2026-12-05 (adres przy twierdzeniu) albo są oznaczone NIEPOTWIERDZONE. Dokumentacja zmienia się; v4 sama zastrzega, że jej zachowanie może się zmieniać w czasie i zaleca okresowe testy (https://elevenlabs.io/docs/overview/capabilities/text-to-speech/eleven-v4, sekcja „The model will keep evolving”). Cennik (kredyty na znak, limity planów) nie został przeanalizowany: ceny i limity są NIEPOTWIERDZONE w tej instrukcji.

### 3.1 Przed pierwszym generowaniem

1. **Konto i plan.** Instrukcja nie zakłada konta ani klucza. Wpisz w rejestrze kontroli (sekcja 5) nazwę swojego planu: od planu zależą formaty eksportu (sekcja 3.6) i dostęp do głosów z biblioteki przez API (sekcja 2.2). Pytania Q1 i Q2 w sekcji 8.
2. **Tryb pracy.** Aplikacja web (strona Text to Speech, przycisk „Generate speech”) albo REST API (późniejszy skrypt z ECHO-069). Ta instrukcja opisuje obie ścieżki w tych samych krokach; różnice są zaznaczone. Pytanie Q13.
3. **Głosy.** Dla każdego z 27 symboli zapisz wybrany głos w „My Voices” pod nazwą równą symbolowi (np. `G-KAROLINA`). Nazwa równa symbolowi pozwala odnaleźć głos z tabeli zbiorczej bez zgadywania. Zapis głosu z biblioteki nie zajmuje slotu (sekcja 2.2); zapis Voice Design zajmuje (sekcja 2.2).
4. **Folder wyjściowy.** Wskaż katalog poza repozytorium kodu scenariuszy (np. podkatalog w `media/` jak `media/test_scena1`; PROPOZYCJA). Instrukcja niczego tam nie tworzy.
5. **Próbka Sceny 1.** Pierwszy test według ECHO-073: wypowiedzi E01-S01-001..004 (Karolina i Michał; Twój test ma 4 linie, 0-16717 ms z przerwą 400 ms). Dopiero po akceptacji generuj dalej (sekcja 3.9).

### 3.2 Model i ustawienia głosu

- **Model: `eleven_v4`** (Eleven v4), najnowszy model TTS, limit 100 000 znaków na żądanie, 90+ języków w tym polski i norweski (https://elevenlabs.io/docs/overview/models oraz https://elevenlabs.io/docs/eleven-creative/playground/text-to-speech, pobrano 2026-12-05). Najdłuższa wypowiedź E01 ma poniżej 400 znaków; limit nie ogranicza pracy. Wariant `eleven_v4_turbo` jest zaprojektowany dla zastosowań czasu rzeczywistego (https://elevenlabs.io/docs/overview/capabilities/text-to-speech/eleven-v4); do produkcji E01 go nie używamy (ECHO-072 wskazuje `eleven_v4`).
- **Ustawienia v4: Stability i Similarity; Speed w v4: SPRZECZNOŚĆ ŹRÓDEŁ, NIEPOTWIERDZONE (nie rozstrzygam).** Cytat 1 (strona modelu, https://elevenlabs.io/docs/overview/capabilities/text-to-speech/eleven-v4): „Style and Speed sliders are not available in Eleven v4, and SSML is not supported.” Cytat 2 (przewodnik TTS, https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices): ustawienie speed „is available in Text to Speech via the website and API”, zakres 0,7-1,2; pole `voice_settings.speed` (domyślnie 1) występuje też w referencji API (https://elevenlabs.io/docs/api-reference/text-to-speech/convert), bez wskazania modelu. Żadne źródło nie mówi wprost, czy speed działa z `eleven_v4` (w badaniu ZERO-RESEARCH-009 to pozycja S9; cytaty przejęte stamtąd, źródła Z18, Z42, Z43; w rundzie 3 ponowne pobranie stron było niemożliwe, bo host elevenlabs.io jest poza siecią sesji). SSML: niewspierane (cytat 1). PROPOZYCJA postępowania: Style nie ruszaj; Speed zostaw na 1 i nie używaj go do korekty czasu, dopóki test zerowy nie pokaże, czy aplikacja udostępnia suwak Speed po wybraniu `eleven_v4` (wpływ na plan korekty czasu: Q12). Jeśli aplikacja pokazuje inne suwaki dla wybranego głosu, nie ruszaj ich. Czy Speaker Boost działa w v4: NIEPOTWIERDZONE.
- **Wartości startowe.** Stability 0,5 (zgodnie z Twoją praktyką w `indeks.json` i z dokumentacją: „najczęściej stabilność ok. 50, podobieństwo ok. 75”, https://elevenlabs.io/docs/eleven-creative/playground/text-to-speech). Similarity 0,75 (domyślna wartość API: https://elevenlabs.io/docs/api-reference/text-to-speech/convert).
- **Kierunek korekty.** Dokumentacja: niższa stabilność daje szerszy zakres emocji, ale zbyt niska może dać dziwne wykonanie; wyższa daje bardziej poważne, aż do monotonii, i mniej powtórzeń do uzyskania wyniku (playground, sekcja „Stability”). PROPOZYCJA TESTOWA (nie wartość z dokumentacji): do kwestii mocno emocjonalnych (Karolina S9, Aga S14) spróbuj o 0,1 niżej; do komunikatów rzeczowych (Automat, Prezenterka) o 0,1-0,2 wyżej. Zapisz zmianę w rejestrze, bo zmiana stabilności między kwestiami jednego głosu może zmienić barwę.
- **Seed (API).** Parametr `seed` (0-4294967295) daje „best effort” powtarzalności, bez gwarancji (https://elevenlabs.io/docs/api-reference/text-to-speech/convert). Zapisuj seed każdego zatwierdzonego take’u. W aplikacji web seed: NIEPOTWIERDZONE.

### 3.3 Czas i tempo

Czy `eleven_v4` pozwala regulować tempo przez Speed: NIEPOTWIERDZONE (sprzeczność źródeł, 3.2). Do czasu testu zerowego skracanie i wydłużanie wypowiedzi robisz więc: (a) zmianą znaczników i interpunkcji (3.5), (b) wyborem innego take’u z tego samego bloku, (c) po generacji korektą tempa w montażu (ffmpeg, ECHO-073), jeśli zmiana tempa jest niewielka i nie psuje barwy; granicę dopuszczalnej korekty ustalasz w Q12. Pole „CZAS DOCELOWY (ms)” w każdym bloku podaje źródło wartości (plik UJ z numerem wiersza, `scena1_kling.md` albo WYLICZENIE). Wartość to czas mowy netto bez przerw między kwestiami; ECHO-072 mówi, że to długość gotowego audio wyznacza długość klipu wideo (4-30 s), więc niewielka różnica nie jest błędem, o ile wypowiedź mieści się w oknie klipu (pole „okno w sekwencji”, podane w ms i w klatkach 24 fps; 1 klatka = 41,667 ms; ms przeliczone z sekund pliku UJ mnożeniem przez 1000, klatki to ms x 24 / 1000 zaokrąglone do całej klatki, ECHO-036).

### 3.4 Wklejanie tekstu i wymowa

1. Wklej do pola Text wyłącznie wiersz „TEKST DO WKLEJENIA” z bloku (od pierwszego znaku znacznika do końca tekstu). Nie wklejaj etykiet, dydaskaliów ani pól kontekstu.
2. **Liczby i symbole.** Dokumentacja zaleca nie pisać liczb cyframi ani symbolami, zwłaszcza w modelach wielojęzycznych, bo cyfry bywają wymawiane niejednoznacznie; w aplikacji web działa automatyczna normalizacja tekstu, która zamienia symbole i liczby na słowa (https://elevenlabs.io/docs/eleven-creative/playground/text-to-speech, sekcja „Generate”). W API parametr `apply_text_normalization` ma wartość domyślną `auto` (convert). Dlatego w polu wklejenia skróty i liczby, które mogą być źle przeczytane (np. „R-17”, „rs1799945”), są zapisane słownie wg pola „Wymowa”, a literalny tekst kanoniczny zostaje w polu „TEKST DOSŁOWNY PL”. Po generacji odsłuchaj wszystkie wypowiedzi z liczbami, skrótami (WHO, ESA, PSE) i nazwami własnymi.
3. **Wymowa przez IPA.** Eleven v4 rozumie IPA wpisane między ukośnikami `/.../` (https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices, sekcja „IPA with Eleven v4”), ale dokumentacja zastrzega zmienność wyników zależnie od głosu i frazy. Używaj IPA tylko wtedy, gdy zapis słowny nie zadziałał, i zapisz użyty zapis w rejestrze (to zmiana pola „TEKST DO WKLEJENIA”, nie tekstu kanonicznego).
4. **Myślnik `--`.** Scenariusz używa `--` w kwestiach urywanych. W polu wklejenia zachowany jest zapis ze scenariusza; czy v4 czyta go jako pauzę, jest do sprawdzenia na próbce (dokumentacja wymienia myślniki i wielokropki jako alternatywę dla znacznika `<break>` i ocenia je jako mniej spójne: best-practices, sekcja o pauzach, napisana dla modeli ze znacznikiem `<break>`; dla v4 obowiązuje sekcja „Prompting Eleven v4”).

### 3.5 Znaczniki emocji, pauzy i struktura tekstu (v4)

Źródło: https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices (sekcja „Prompting Eleven v4”, pobrano 2026-12-05).

- **Znaczniki audio** w nawiasach kwadratowych, np. `[whispers]`, `[sighs]`, `[laughs]`, `[curious]`. v4 i v3 nie wspierają znaczników `<break>`; pauzy i tempo steruje się znacznikami, wielokropkami i strukturą tekstu.
- **Pisz znaczniki opisujące głos**, nie dźwięk: dokumentacja ostrzega, że znacznik może zostać zinterpretowany jako efekt dźwiękowy (np. `[low, gravelly voice]` zamiast czegoś, co brzmi jak sygnał dźwiękowy). Znaczniki w `.txt` są opisami głosu tego typu (praktyka z Twojego testu: `[dry, deadpan, barely holding back a laugh]`).
- **Wielokropek** dodaje pauzy i ciężar; **wielkie litery** zwiększają nacisk; standardowa interpunkcja nadaje rytm. W polu wklejenia nie zmieniam wielkości liter tekstu kanonicznego; nacisk wynika ze znacznika i interpunkcji scenariusza.
- **Dopasuj znacznik do głosu**: głos medytacyjny nie będzie przekonująco krzyczał (dokumentacja). Znaczniki „nie są doskonałe”: jeżeli znacznik zostanie przeczytany na głos albo zmieni słowa, wygeneruj ponownie bez niego albo z prostszym (to jest wyjście zapasowe; zapisz w rejestrze).
- **Znaczniki tylko o głosie.** Szablon przycisku „Enhance” w aplikacji (best-practices, sekcja „Enhancing input”) wymaga, by znaczniki opisywały coś słyszalnego, i wymienia jako niewskazane m.in. `[standing]`, `[grinning]`, `[pacing]`, `[music]`. Sześć znaczników w `.txt` zawiera słowo „smiling” (z Twojego testu Sceny 1; „uśmiech słyszalny w głosie”, A04 4.1). Jeżeli model je czyta albo ignoruje, zamień na „warm” albo usuń. **Nie używaj przycisku „Enhance”**: dopisuje własne znaczniki do tekstu, a zestaw znaczników w `.txt` jest już ustalony (PROPOZYCJA REZYSERSKA).
- **Tag jako czytany tekst** to ryzyko znane z Twojej praktyki; w v4 nie ma w dokumentacji potwierdzenia, że znacznik nigdy nie jest czytany: NIEPOTWIERDZONE, dlatego kontrola jakości (sekcja 5) ma punkt „nie czyta znaczników”.
- **Szept** (Vera dziś, SC L281; Aga S14, SC L1218) opisuje znacznik, np. `[whispers]`; v4 ma go wykonać nawet dla głosu, który nigdy nie szeptał, ale „wynik może nie być optymalny” (best-practices, ramka „Note” w sekcji Audio tags).

### 3.6 Generowanie, pobieranie i format

1. Wybierz głos (symbol z bloku), model `eleven_v4`, ustaw Stability i Similarity (3.2).
2. Wklej tekst (3.4), kliknij „Generate speech” (https://elevenlabs.io/docs/eleven-creative/playground/text-to-speech, sekcja „Generate”).
3. Odsłuchaj. Przy poprawce zmieniaj jedną rzecz naraz (znacznik, interpunkcję, stabilność) i zapisuj zmianę w rejestrze.
4. **Pobieranie.** Przycisk pobierania po generacji; wcześniejsze generacje w zakładce historii: ikona pobierania daje MP3 (128 kbps) lub WAV; po „Advanced” także MP3 192 kbps, MP3 256 kbps, M4A i FLAC (playground, sekcja FAQ „How do I download generated files”).
5. **Format w API.** `output_format` ma wartość domyślną `mp3_44100_128`; MP3 192 kbps wymaga planu Creator lub wyższego; PCM i WAV 44,1 kHz wymagają planu Pro lub wyższego (https://elevenlabs.io/docs/api-reference/text-to-speech/convert). W aplikacji web zależność formatu od planu: NIEPOTWIERDZONE.
6. **Domyślny format tej instrukcji** to `mp3_44100_128` (dostępny bez warunku planu w dokumentacji). Format docelowy pod montaż to decyzja Q1.

### 3.7 Kwestie w innym języku niż polski

W E01 jest po norwesku tylko szept Very (E01-S03-001, ECHO-109, pierwsza scena w laboratorium); E01-P2-015, -016, -017 są po polsku, bez napisów [ECHO-318/319: E01-P3-014..025 i E01-P4-001 są po polsku, bez napisów; było: po norwesku, SC L711 i L900] i jedna po angielsku (E01-S14-001). Scenariusz oznacza je adnotacją „po norwesku -- napisy polskie” albo „po angielsku -- napisy polskie”; tekst polski w scenariuszu jest więc tekstem napisów (kanon), a mowa obca to PROPOZYCJA tłumaczenia.

- W bloku są trzy pola: „TEKST DOSŁOWNY PL” (kanon, napisy), „TEKST DO WKLEJENIA” z wariantami PL, NO i EN.
- Wariant NO i EN to PROPOZYCJA tłumaczenia (nie kanon; G2). **Tekst norweski BRAK DANYCH w źródłach** poza tym, co proponuje plik `.txt`; wymaga weryfikacji przez osobę znającą norweski (Q3).
- Generacja wymaga tekstu w języku docelowym (3.2, 2.4). W API możesz dodatkowo przekazać `language_code` (ISO 639-1), który „wymusza język modelu i normalizację tekstu”; jeśli model nie wspiera kodu, jest ignorowany (convert). W aplikacji web nie wybierasz języka: piszesz tekst w danym języku, a model rozpoznaje go automatycznie (playground, FAQ).
- Akcent: v4 przy zmianie języka względem głosu referencyjnego nie przenosi akcentu głosu (sekcja 2.4). Dla szeptu Very po norwesku (E01-S03-001) wybierz głos, który jest norweski w tym języku (albo opis Voice Design „Native Norwegian”), a nie polski głos z akcentem. Aga nie mówi po norwesku (ECHO-318/319).

### 3.8 Nazewnictwo plików i wersje

- Format: `E01-<SEKW>-<NNN>_<POSTAĆ>_v01.<rozszerzenie>`, np. `E01-S01-001_KAROLINA_v01.mp3`. Nazwa jest zapisana w polu „PLIK WYJŚCIOWY” każdego bloku. Rozszerzenie zależy od Q1.
- Kolejne podejścia: `_v02`, `_v03`. Zatwierdzony take zapisz w rejestrze kontroli (sekcja 5) z numerem wersji; plik zatwierdzony nie jest nadpisywany.
- Dźwięki niemownie: `DZWIEK-E01-nn_<opis>_v01.<rozszerzenie>` (sekcja 9).
- Po zatwierdzeniu zmierz czas pliku w ms i wpisz do rejestru (sekcja 5); wartość wchodzi później do plików scen jako długość klipu (ECHO-072).

### 3.9 Kolejność generowania (PROPOZYCJA, decyzja: Q7)

1. **Próba Sceny 1** (E01-S01-001..004 i E01-S01-005..012, jeśli akceptujesz też kwestie Marty z telefonu): to test z ECHO-073 (pierwsze ok. 10 minut, styl anime pierwszy). Zmierz czasy i porównaj z oknami w `.txt`.
2. **Pierwsze dziesięć sekwencji** (ECHO-075/077: referencje pierwszych 10 sekwencji): S01, S02, P1, S03, S04, W10, S05, P2, S06, P3.
3. **Pozostałe**: S07, W05, P4, S09, S10, S11, S12, S13, W01, S14.
4. Alternatywa: generuj po symbolu głosu (cały głos naraz: spójność barwy), a potem składaj sceny. Wybór: Q7.

Ostrzeżenie dla kolejności po symbolu: Aga dziś (18 wypowiedzi) ma łuk zmęczenia od S4 po S14; generuj ją po scenach, nie hurtem, albo opisuj stan w znaczniku każdej kwestii (pole „Stan fizyczny i emocjonalny” w KONTEKŚCIE bloku).

### 3.10 Głos dziecka (mała Aga, E01-P2-015 i E01-P2-017)

W bloku P2 są dwie wypowiedzi małej Agi (4-5 lat), po polsku (ECHO-318; scenariusz miał: po norwesku). Czy ElevenLabs pozwala projektować i generować głos dziecka (Voice Design „Girl, 4-5”), jest **NIEPOTWIERDZONE**: w pobranych stronach (Voice Design, Voice Library, best-practices, v4, modele) nie znalazłem polityki dotyczącej głosów dzieci ani wprost zezwolenia, ani zakazu. Nie zakładam więc, że można; warunki użytkowania i zasady treści ElevenLabs nie były w zakresie pobranych stron. Pytanie Q4. Do czasu odpowiedzi wypowiedzi E01-P2-015 i E01-P2-017 mają w tabeli zbiorczej oznaczenie „Q4”.

### 3.11 Efekty kanału (telefon, radio, interkom, wideokonferencja)

API TTS ma parametr `audio_effects`: preset filtra głosu (dokumentacja podaje przykłady `phone`, `old_radio`), odległość od mikrofonu, pogłos pomieszczenia, szum tła i panoramę; efekty „nie zmieniają kosztu żądania”; lista identyfikatorów jest w katalogu `GET /v1/audio-effects/catalog` (https://elevenlabs.io/docs/api-reference/text-to-speech/convert). Czy ta opcja jest w aplikacji web: NIEPOTWIERDZONE. Pole „Środowisko akustyczne i kanał” w KONTEKŚCIE każdego bloku opisuje, jaki kanał jest w scenie (np. telefon w S1 i S5, radio w S5, interkom w S6, wideokonferencja w S7, telewizja w W10, W05, W01). **PROPOZYCJA:** generuj plik suchy (bez efektów), a kanał dokładaj w montażu według `A07_biblia_dzwieku.md`; dzięki temu można zmienić filtr bez ponownego generowania. Pytanie Q14.

### 3.12 Czego ta instrukcja nie zakłada

Nie zakłada Text to Dialogue (wiele głosów w jednym żądaniu; v4 je wspiera: https://elevenlabs.io/docs/overview/capabilities/text-to-dialogue), bo jedna wypowiedź ma być osobnym plikiem (3.1, zasada 3). Nie zakłada klonowania głosów, Lip Sync ani generowania wideo w ElevenLabs (ECHO-072, ECHO-073). Nie zakłada ciągłości między plikami przez `previous_text` i `previous_request_ids` (parametry API do ciągłości między kolejnymi generacjami, maks. 3 identyfikatory: convert): ich działanie z `eleven_v4` jest NIEPOTWIERDZONE w dokumentacji i może być użyte po teście.

## 4. Tabela zbiorcza wypowiedzi

Kolejność jak w scenariuszu. Pełny blok każdej wypowiedzi (tekst, KONTEKST ECHO-068, WARSTWA WYKONANIA ECHO-047, czas, zmiana kanoniczna) jest w pliku `E01_elevenlabs_kwestie.txt` pod tym samym ID. Tekst kwestii jest tylko tam, żeby ta tabela nie dublowała kanonu (G2).

Kolumny: **SC L** to numer pierwszej linii tekstu kwestii w scenariuszu (etykieta mówcy ma zwykle numer o jeden mniejszy; jedyny wyjątek to Automat w SC L989 zapisany w didaskaliach). **ms** to czas docelowy mowy netto. **Źródło ms**: UJnn w.N to numer wiersza tabeli czasów kwestii w pliku `docs/produkcja/ujecia/UJnn_*.md`; „S1 kling w.N” to wiersz tabeli kwestii w `scena1_kling.md`; zakres „w.N-M” oznacza kwestię policzoną z kilku wierszy tabeli (WYLICZENIE: suma wierszy). **Uwagi**: NO i EN to wypowiedź obcojęzyczna z wariantem tłumaczenia (sekcja 3.7); Q4 to głos dziecka (3.10); RG-nn to rozbieżność źródeł (sekcja 7); W-0nn-n to zmiana kanoniczna (sekcja 6); „UJ w toku” to czas z pliku UJ jeszcze w rundzie (ECHO-065), do potwierdzenia po zamknięciu; „pomiar testowy” to czas z niezatwierdzonego testu Sceny 1; „okno osi inne” to rozbieżność między czasem PL a oknem osi Sceny 1 (pokazana, nie rozstrzygnięta); „K07*” to wiersz z gwiazdką w UJ07 (przypis w pliku UJ).

### 4.1 Podsumowanie sekwencji

| Sekwencja | Wypowiedzi | Suma czasów docelowych (ms) |
|---|---|---|
| S01 Scena 1 | 12 | 26000 |
| S02 Scena 2 | 8 | 20000 |
| P1 Blok P1 | 13 | 36800 |
| S03 Scena 3 | 1 | 1500 |
| S04 Scena 4 | 11 | 26400 |
| W10 Wstawka T-10 | 1 | 12800 |
| S05 Scena 5 | 9 | 29000 |
| P2 Blok P2 | 18 | 44200 |
| S06 Scena 6 | 8 | 13500 |
| P3 Blok P3 | 25 | 38900 |
| S07 Scena 7 | 5 | 23600 |
| W05 Wstawka T-5 | 1 | 8000 |
| P4 Blok P4 | 1 | 1000 |
| S09 Scena 9 | 9 | 16900 |
| S10 Scena 10 | 1 | 2500 |
| S11 Scena 11 | 6 | 22600 |
| S12 Scena 12 | 13 | 29300 |
| S13 Scena 13 | 5 | 11100 |
| W01 Wstawka T-1 | 1 | 5500 |
| S14 Scena 14 | 2 | 9000 |
| **Razem** | **150** | **378600** |

Suma 378 600 ms (6 min 18,6 s) to WYLICZENIE: suma wierszy źródłowych, bez pauz między kwestiami i bez efektów. Nie jest to czas E01 (60 min, ECHO-058).

### 4.2 Wszystkie wypowiedzi

| ID | Postać | Symbol głosu | SC L | ms | Źródło ms | Plik wyjściowy | Uwagi |
|---|---|---|---|---|---|---|---|
| E01-S01-001 | KAROLINA | G-KAROLINA | L76 | 2500 | S1 kling w.180 | `E01-S01-001_KAROLINA_v01.mp3` | pomiar testowy, okno osi inne |
| E01-S01-002 | MICHAŁ | G-MICHAL | L79 | 2875 | S1 kling w.181 | `E01-S01-002_MICHAL_v01.mp3` | pomiar testowy, okno osi inne |
| E01-S01-003 | KAROLINA | G-KAROLINA | L82 | 2500 | S1 kling w.182 | `E01-S01-003_KAROLINA_v01.mp3` | pomiar testowy, okno osi inne |
| E01-S01-004 | MICHAŁ | G-MICHAL | L85 | 4000 | S1 kling w.183 | `E01-S01-004_MICHAL_v01.mp3` | pomiar testowy |
| E01-S01-005 | KAROLINA | G-KAROLINA | L93 | 750 | S1 kling w.184 | `E01-S01-005_KAROLINA_v01.mp3` |  |
| E01-S01-006 | MICHAŁ | G-MICHAL | L96 | 750 | S1 kling w.185 | `E01-S01-006_MICHAL_v01.mp3` | okno osi inne |
| E01-S01-007 | KAROLINA | G-KAROLINA | L99 | 2250 | S1 kling w.186 | `E01-S01-007_KAROLINA_v01.mp3` | okno osi inne |
| E01-S01-008 | MARTA | G-MARTA | L102 | 2500 | S1 kling w.187 | `E01-S01-008_MARTA_v01.mp3` | okno osi inne |
| E01-S01-009 | KAROLINA | G-KAROLINA | L105 | 2250 | S1 kling w.188 | `E01-S01-009_KAROLINA_v01.mp3` | okno osi inne |
| E01-S01-010 | MARTA | G-MARTA | L108 | 2250 | S1 kling w.189 | `E01-S01-010_MARTA_v01.mp3` |  |
| E01-S01-011 | MICHAŁ | G-MICHAL | L114 | 2250 | S1 kling w.190 | `E01-S01-011_MICHAL_v01.mp3` |  |
| E01-S01-012 | KAROLINA | G-KAROLINA | L117 | 1125 | S1 kling w.191 | `E01-S01-012_KAROLINA_v01.mp3` | okno osi inne |
| E01-S02-001 | TOMEK | G-TOMEK | L138 | 2800 | UJ02 w.204 | `E01-S02-001_TOMEK_v01.mp3` |  |
| E01-S02-002 | MARTA | G-MARTA | L141 | 2800 | UJ02 w.205 | `E01-S02-002_MARTA_v01.mp3` |  |
| E01-S02-003 | TOMEK | G-TOMEK | L144 | 800 | UJ02 w.206 | `E01-S02-003_TOMEK_v01.mp3` |  |
| E01-S02-004 | MARTA | G-MARTA | L147 | 2400 | UJ02 w.207 | `E01-S02-004_MARTA_v01.mp3` |  |
| E01-S02-005 | TOMEK | G-TOMEK | L150 | 1600 | UJ02 w.208 | `E01-S02-005_TOMEK_v01.mp3` |  |
| E01-S02-006 | MARTA | G-MARTA | L164 | 6000 | UJ02 w.209 | `E01-S02-006_MARTA_v01.mp3` |  |
| E01-S02-007 | TOMEK | G-TOMEK | L168 | 400 | UJ02 w.210 | `E01-S02-007_TOMEK_v01.mp3` |  |
| E01-S02-008 | MARTA | G-MARTA | L171 | 3200 | UJ02 w.211 | `E01-S02-008_MARTA_v01.mp3` |  |
| E01-P1-001 | VERA | G-VERA-P1 | L194 | 2000 | UJ03 w.254 | `E01-P1-001_VERA_v01.mp3` | RG-13, W-051-2 |
| E01-P1-002 | STUDENTKA | G-STUDENTKA | L197 | 2400 | UJ03 w.255 | `E01-P1-002_STUDENTKA_v01.mp3` |  |
| E01-P1-003 | VERA | G-VERA-P1 | L200 | 1200 | UJ03 w.256 | `E01-P1-003_VERA_v01.mp3` |  |
| E01-P1-004 | DĄBROWSKI | G-DABROWSKI-P1 | L209 | 800 | UJ03 w.257 | `E01-P1-004_DABROWSKI_v01.mp3` |  |
| E01-P1-005 | VERA | G-VERA-P1 | L212 | 5200 | UJ03 w.258 | `E01-P1-005_VERA_v01.mp3` |  |
| E01-P1-006 | DĄBROWSKI | G-DABROWSKI-P1 | L218 | 2000 | UJ03 w.259 | `E01-P1-006_DABROWSKI_v01.mp3` |  |
| E01-P1-007 | DĄBROWSKI | G-DABROWSKI-P1 | L225 | 4400 | UJ03 w.260 | `E01-P1-007_DABROWSKI_v01.mp3` |  |
| E01-P1-008 | VERA | G-VERA-P1 | L229 | 400 | UJ03 w.261 | `E01-P1-008_VERA_v01.mp3` |  |
| E01-P1-009 | DĄBROWSKI | G-DABROWSKI-P1 | L232 | 8800 | UJ03 w.262 | `E01-P1-009_DABROWSKI_v01.mp3` |  |
| E01-P1-010 | VERA | G-VERA-P1 | L237 | 400 | UJ03 w.263 | `E01-P1-010_VERA_v01.mp3` |  |
| E01-P1-011 | DĄBROWSKI | G-DABROWSKI-P1 | L241 | 3200 | UJ03 w.264 | `E01-P1-011_DABROWSKI_v01.mp3` |  |
| E01-P1-012 | VERA | G-VERA-P1 | L244 | 4400 | UJ03 w.265 | `E01-P1-012_VERA_v01.mp3` |  |
| E01-P1-013 | DĄBROWSKI | G-DABROWSKI-P1 | L251 | 1600 | UJ03 w.266 | `E01-P1-013_DABROWSKI_v01.mp3` |  |
| E01-S03-001 | VERA | G-VERA-DZIS | L282 | 1500 | UJ04 w.187 | `E01-S03-001_VERA_v01.mp3` | NO, RG-01 |
| E01-S04-001 | PAWEŁ | G-PAWEL | L304 | 3600 | UJ05 w.235 | `E01-S04-001_PAWEL_v01.mp3` |  |
| E01-S04-002 | AGA | G-AGA-DZIS | L307 | 2000 | UJ05 w.236 | `E01-S04-002_AGA_v01.mp3` |  |
| E01-S04-003 | PAWEŁ | G-PAWEL | L310 | 800 | UJ05 w.237 | `E01-S04-003_PAWEL_v01.mp3` |  |
| E01-S04-004 | AGA | G-AGA-DZIS | L313 | 1200 | UJ05 w.238 | `E01-S04-004_AGA_v01.mp3` |  |
| E01-S04-005 | AGA | G-AGA-DZIS | L324 | 1600 | UJ05 w.239 | `E01-S04-005_AGA_v01.mp3` |  |
| E01-S04-006 | JOANNA | G-JOANNA | L327 | 6800 | UJ05 w.240 | `E01-S04-006_JOANNA_v01.mp3` |  |
| E01-S04-007 | AGA | G-AGA-DZIS | L331 | 800 | UJ05 w.241 | `E01-S04-007_AGA_v01.mp3` |  |
| E01-S04-008 | JOANNA | G-JOANNA | L334 | 400 | UJ05 w.242 | `E01-S04-008_JOANNA_v01.mp3` |  |
| E01-S04-009 | AGA | G-AGA-DZIS | L341 | 4000 | UJ05 w.243 | `E01-S04-009_AGA_v01.mp3` |  |
| E01-S04-010 | JOANNA | G-JOANNA | L345 | 3200 | UJ05 w.244 | `E01-S04-010_JOANNA_v01.mp3` |  |
| E01-S04-011 | AGA | G-AGA-DZIS | L348 | 2000 | UJ05 w.245 | `E01-S04-011_AGA_v01.mp3` |  |
| E01-W10-001 | PREZENTERKA | G-PREZENTERKA | L358 | 12800 | UJ06 w.166-168 | `E01-W10-001_PREZENTERKA_v01.mp3` |  |
| E01-S05-001 | MARCIN | G-MARCIN | L377 | 5600 | UJ07 w.278 | `E01-S05-001_MARCIN_v01.mp3` | UJ w toku |
| E01-S05-002 | MARTA | G-MARTA | L381 | 3200 | UJ07 w.279 | `E01-S05-002_MARTA_v01.mp3` | UJ w toku |
| E01-S05-003 | MARTA | G-MARTA | L386 | 1200 | UJ07 w.280 | `E01-S05-003_MARTA_v01.mp3` | UJ w toku |
| E01-S05-004 | KAROLINA | G-KAROLINA | L389 | 4000 | UJ07 w.281 | `E01-S05-004_KAROLINA_v01.mp3` | UJ w toku |
| E01-S05-005 | MARTA | G-MARTA | L392 | 1200 | UJ07 w.282 | `E01-S05-005_MARTA_v01.mp3` | UJ w toku |
| E01-S05-006 | KAROLINA | G-KAROLINA | L395 | 6400 | UJ07 w.283 | `E01-S05-006_KAROLINA_v01.mp3` | UJ w toku |
| E01-S05-007 | MARTA | G-MARTA | L402 | 2200 | UJ07 w.284 | `E01-S05-007_MARTA_v01.mp3` | UJ w toku, K07* |
| E01-S05-008 | KAROLINA | G-KAROLINA | L405 | 2800 | UJ07 w.285 | `E01-S05-008_KAROLINA_v01.mp3` | UJ w toku |
| E01-S05-009 | MARTA | G-MARTA | L408 | 2400 | UJ07 w.286 | `E01-S05-009_MARTA_v01.mp3` | UJ w toku |
| E01-P2-001 | VERA | G-VERA-P2 | L441 | 8800 | UJ08 w.370 | `E01-P2-001_VERA_v01.mp3` | W-051-1, W-051-3 |
| E01-P2-002 | DĄBROWSKI | G-DABROWSKI-P2 | L447 | 2800 | UJ08 w.371 | `E01-P2-002_DABROWSKI_v01.mp3` |  |
| E01-P2-003 | VERA | G-VERA-P2 | L450 | 1200 | UJ08 w.372 | `E01-P2-003_VERA_v01.mp3` |  |
| E01-P2-004 | DĄBROWSKI | G-DABROWSKI-P2 | L453 | 1600 | UJ08 w.373 | `E01-P2-004_DABROWSKI_v01.mp3` |  |
| E01-P2-005 | DĄBROWSKI | G-DABROWSKI-P2 | L461 | 2400 | UJ08 w.374 | `E01-P2-005_DABROWSKI_v01.mp3` |  |
| E01-P2-006 | VERA | G-VERA-P2 | L464 | 400 | UJ08 w.375 | `E01-P2-006_VERA_v01.mp3` |  |
| E01-P2-007 | DĄBROWSKI | G-DABROWSKI-P2 | L467 | 6400 | UJ08 w.376 | `E01-P2-007_DABROWSKI_v01.mp3` |  |
| E01-P2-008 | VERA | G-VERA-P2 | L473 | 2400 | UJ08 w.377 | `E01-P2-008_VERA_v01.mp3` |  |
| E01-P2-009 | DĄBROWSKI | G-DABROWSKI-P2 | L476 | 1200 | UJ08 w.378 | `E01-P2-009_DABROWSKI_v01.mp3` |  |
| E01-P2-010 | DĄBROWSKI | G-DABROWSKI-P2 | L486 | 3200 | UJ08 w.379 | `E01-P2-010_DABROWSKI_v01.mp3` |  |
| E01-P2-011 | VERA | G-VERA-P2 | L489 | 800 | UJ08 w.380 | `E01-P2-011_VERA_v01.mp3` |  |
| E01-P2-012 | DĄBROWSKI | G-DABROWSKI-P2 | L503 | 2300 | UJ08 w.381 | `E01-P2-012_DABROWSKI_v01.mp3` |  |
| E01-P2-013 | VERA | G-VERA-P2 | L506 | 2000 | UJ08 w.382 | `E01-P2-013_VERA_v01.mp3` |  |
| E01-P2-014 | DĄBROWSKI | G-DABROWSKI-P2 | L509 | 1100 | UJ08 w.383 | `E01-P2-014_DABROWSKI_v01.mp3` |  |
| E01-P2-015 | AGA | G-AGA-MALA | L514 | 2700 | UJ08 w.384 | `E01-P2-015_AGA_v01.mp3` | NO, Q4, RG-02 |
| E01-P2-016 | VERA | G-VERA-P2 | L517 | 1700 | UJ08 w.385 | `E01-P2-016_VERA_v01.mp3` | NO |
| E01-P2-017 | AGA | G-AGA-MALA | L520 | 2000 | UJ08 w.386 | `E01-P2-017_AGA_v01.mp3` | NO, Q4 |
| E01-P2-018 | DĄBROWSKI | G-DABROWSKI-P2 | L523 | 1000 | UJ08 w.387 | `E01-P2-018_DABROWSKI_v01.mp3` |  |
| E01-S06-001 | DYŻURNA | G-DYZURNA | L543 | 2800 | UJ09 w.297 | `E01-S06-001_DYZURNA_v01.mp3` | NIEUŻYWANA (ECHO-391) |
| E01-S06-002 | MARTA | G-MARTA | L548 | 800 | UJ09 w.298 | `E01-S06-002_MARTA_v01.mp3` | UJ w toku |
| E01-S06-003 | MARTA | G-MARTA | L554 | 400 | UJ09 w.299 | `E01-S06-003_MARTA_v01.mp3` | UJ w toku |
| E01-S06-004 | MARTA | G-MARTA | L559 | 1200 | UJ09 w.300 | `E01-S06-004_MARTA_v01.mp3` | UJ w toku |
| E01-S06-005 | TOMEK | G-TOMEK | L566 | 400 | UJ09 w.301 | `E01-S06-005_TOMEK_v01.mp3` | UJ w toku |
| E01-S06-006 | MARTA | G-MARTA | L569 | 4400 | UJ09 w.302 | `E01-S06-006_MARTA_v01.mp3` | UJ w toku |
| E01-S06-007 | TOMEK | G-TOMEK | L575 | 1600 | UJ09 w.303 | `E01-S06-007_TOMEK_v01.mp3` | UJ w toku |
| E01-S06-008 | MARTA | G-MARTA | L578 | 1900 | UJ09 w.304 | `E01-S06-008_MARTA_v01.mp3` | UJ w toku |
| E01-P3-001 | AGA | G-AGA-19 | L640 | 3300 | UJ11 w.484 | `E01-P3-001_AGA_v01.mp3` | W-051-4 |
| E01-P3-002 | VERA | G-VERA-P3 | L643 | 1600 | UJ11 w.485 | `E01-P3-002_VERA_v01.mp3` |  |
| E01-P3-003 | AGA | G-AGA-19 | L648 | 700 | UJ11 w.486 | `E01-P3-003_AGA_v01.mp3` |  |
| E01-P3-004 | VERA | G-VERA-P3 | L651 | 400 | UJ11 w.487 | `E01-P3-004_VERA_v01.mp3` |  |
| E01-P3-005 | AGA | G-AGA-19 | L654 | 3000 | UJ11 w.488 | `E01-P3-005_AGA_v01.mp3` |  |
| E01-P3-006 | VERA | G-VERA-P3 | L658 | 1200 | UJ11 w.489 | `E01-P3-006_VERA_v01.mp3` |  |
| E01-P3-007 | AGA | G-AGA-19 | L661 | 300 | UJ11 w.490 | `E01-P3-007_AGA_v01.mp3` |  |
| E01-P3-008 | VERA | G-VERA-P3 | L664 | 1200 | UJ11 w.491 | `E01-P3-008_VERA_v01.mp3` |  |
| E01-P3-009 | VERA | G-VERA-P3 | L676 | 1200 | UJ11 w.492 | `E01-P3-009_VERA_v01.mp3` |  |
| E01-P3-010 | DĄBROWSKI | G-DABROWSKI-P3 | L681 | 400 | UJ11 w.493 | `E01-P3-010_DABROWSKI_v01.mp3` |  |
| E01-P3-011 | VERA | G-VERA-P3 | L684 | 3600 | UJ11 w.494 | `E01-P3-011_VERA_v01.mp3` |  |
| E01-P3-012 | DĄBROWSKI | G-DABROWSKI-P3 | L690 | 800 | UJ11 w.495 | `E01-P3-012_DABROWSKI_v01.mp3` |  |
| E01-P3-013 | VERA | G-VERA-P3 | L696 | 1200 | UJ11 w.496 | `E01-P3-013_VERA_v01.mp3` |  |
| E01-P3-014 | AGA | G-AGA-19 | L712 | 800 | UJ11 w.497 | `E01-P3-014_AGA_v01.mp3` | PL (ECHO-319), RG-03 |
| E01-P3-015 | VERA | G-VERA-P3 | L715 | 400 | UJ11 w.498 | `E01-P3-015_VERA_v01.mp3` | PL (ECHO-319), RG-03 |
| E01-P3-016 | AGA | G-AGA-19 | L718 | 800 | UJ11 w.499 | `E01-P3-016_AGA_v01.mp3` | PL (ECHO-319), RG-03 |
| E01-P3-017 | VERA | G-VERA-P3 | L721 | 2400 | UJ11 w.500 | `E01-P3-017_VERA_v01.mp3` | PL (ECHO-319), RG-03 |
| E01-P3-018 | AGA | G-AGA-19 | L724 | 1200 | UJ11 w.501 | `E01-P3-018_AGA_v01.mp3` | PL (ECHO-319), RG-03 |
| E01-P3-019 | VERA | G-VERA-P3 | L729 | 1200 | UJ11 w.502 | `E01-P3-019_VERA_v01.mp3` | PL (ECHO-319), RG-03 |
| E01-P3-020 | AGA | G-AGA-19 | L734 | 4000 | UJ11 w.503 | `E01-P3-020_AGA_v01.mp3` | PL (ECHO-319), RG-03 |
| E01-P3-021 | VERA | G-VERA-P3 | L738 | 400 | UJ11 w.504 | `E01-P3-021_VERA_v01.mp3` | PL (ECHO-319), RG-03 |
| E01-P3-022 | AGA | G-AGA-19 | L741 | 400 | UJ11 w.505 | `E01-P3-022_AGA_v01.mp3` | PL (ECHO-319), RG-03 |
| E01-P3-023 | VERA | G-VERA-P3 | L744 | 6800 | UJ11 w.506 | `E01-P3-023_VERA_v01.mp3` | PL (ECHO-319), RG-03 |
| E01-P3-024 | AGA | G-AGA-19 | L750 | 400 | UJ11 w.507 | `E01-P3-024_AGA_v01.mp3` | PL (ECHO-319), RG-03 |
| E01-P3-025 | VERA | G-VERA-P3 | L754 | 1200 | UJ11 w.508 | `E01-P3-025_VERA_v01.mp3` | PL (ECHO-319), RG-03 |
| E01-S07-001 | LEKARZ Z BERLINA | G-LEKARZ-BERLIN | L772 | 5500 | UJ12 w.267 | `E01-S07-001_LEKARZ_v01.mp3` | RG-11 |
| E01-S07-002 | AGA | G-AGA-DZIS | L776 | 400 | UJ12 w.268 | `E01-S07-002_AGA_v01.mp3` |  |
| E01-S07-003 | LEKARZ Z BERLINA | G-LEKARZ-BERLIN | L779 | 11800 | UJ12 w.269-270 | `E01-S07-003_LEKARZ_v01.mp3` | RG-11 |
| E01-S07-004 | AGA | G-AGA-DZIS | L787 | 1900 | UJ12 w.271 | `E01-S07-004_AGA_v01.mp3` |  |
| E01-S07-005 | LEKARZ Z BERLINA | G-LEKARZ-BERLIN | L790 | 4000 | UJ12 w.272 | `E01-S07-005_LEKARZ_v01.mp3` | RG-11 |
| E01-W05-001 | EPIDEMIOLOG | G-EPIDEMIOLOG | L844 | 8000 | UJ14 w.282-287 | `E01-W05-001_EPIDEMIOLOG_v01.mp3` | RG-12 |
| E01-P4-001 | VERA | G-VERA-P4 | L901 | 1200 (SZACUNEK, ECHO-359; było 1000) | UJ15 w.304 | `E01-P4-001_VERA_v01.mp3` („To było moje.”; nowe nagranie do wykonania) | PL (ECHO-319), RG-06, W-051-5, UJ w toku |
| E01-S09-001 | KAROLINA | G-KAROLINA | L938 | 5400 | UJ16 w.318 | `E01-S09-001_KAROLINA_v01.mp3` |  |
| E01-S09-002 | KAROLINA | G-KAROLINA | L943 | 500 | UJ16 w.319 | `E01-S09-002_KAROLINA_v01.mp3` |  |
| E01-S09-003 | MARTA | G-MARTA | L946 | 500 | UJ16 w.320 | `E01-S09-003_MARTA_v01.mp3` |  |
| E01-S09-004 | KAROLINA | G-KAROLINA | L949 | 2000 | UJ16 w.321 | `E01-S09-004_KAROLINA_v01.mp3` |  |
| E01-S09-005 | MARTA | G-MARTA | L952 | 1500 | UJ16 w.322 | `E01-S09-005_MARTA_v01.mp3` |  |
| E01-S09-006 | KAROLINA | G-KAROLINA | L958 | 5500 | UJ16 w.323 | `E01-S09-006_KAROLINA_v01.mp3` |  |
| E01-S09-007 | MARTA | G-MARTA | L961 | 500 | UJ16 w.324 | `E01-S09-007_MARTA_v01.mp3` |  |
| E01-S09-008 | KAROLINA | G-KAROLINA | L964 | 500 | UJ16 w.325 | `E01-S09-008_KAROLINA_v01.mp3` |  |
| E01-S09-009 | MARTA | G-MARTA | L967 | 500 | UJ16 w.326 | `E01-S09-009_MARTA_v01.mp3` |  |
| E01-S10-001 | AUTOMAT | G-AUTOMAT | L989 | 2500 | UJ17 w.316 | `E01-S10-001_AUTOMAT_v01.mp3` |  |
| E01-S11-001 | MARTA | G-MARTA | L1012 | 1200 | UJ18 w.323 | `E01-S11-001_MARTA_v01.mp3` |  |
| E01-S11-002 | BEATA | G-BEATA | L1015 | 7500 | UJ18 w.324-325 | `E01-S11-002_BEATA_v01.mp3` |  |
| E01-S11-003 | MARTA | G-MARTA | L1023 | 4100 | UJ18 w.326 | `E01-S11-003_MARTA_v01.mp3` |  |
| E01-S11-004 | BEATA | G-BEATA | L1027 | 3200 | UJ18 w.327 | `E01-S11-004_BEATA_v01.mp3` |  |
| E01-S11-005 | MARTA | G-MARTA | L1030 | 1600 | UJ18 w.328 | `E01-S11-005_MARTA_v01.mp3` |  |
| E01-S11-006 | MARTA | G-MARTA | L1037 | 5000 | UJ18 w.329 | `E01-S11-006_MARTA_v01.mp3` |  |
| E01-S12-001 | PAWEŁ | G-PAWEL | L1058 | 6900 | UJ19 w.356 | `E01-S12-001_PAWEL_v01.mp3` | W-053-1, UJ w toku |
| E01-S12-002 | AGA | G-AGA-DZIS | L1062 | 2500 | UJ19 w.357 | `E01-S12-002_AGA_v01.mp3` | UJ w toku |
| E01-S12-003 | PAWEŁ | G-PAWEL | L1065 | 5000 | UJ19 w.358 | `E01-S12-003_PAWEL_v01.mp3` | UJ w toku |
| E01-S12-004 | AGA | G-AGA-DZIS | L1068 | 500 | UJ19 w.359 | `E01-S12-004_AGA_v01.mp3` | UJ w toku |
| E01-S12-005 | PAWEŁ | G-PAWEL | L1071 | 600 | UJ19 w.360 | `E01-S12-005_PAWEL_v01.mp3` | UJ w toku |
| E01-S12-006 | AGA | G-AGA-DZIS | L1074 | 1500 | UJ19 w.361 | `E01-S12-006_AGA_v01.mp3` | UJ w toku |
| E01-S12-007 | PAWEŁ | G-PAWEL | L1079 | 3500 | UJ19 w.362 | `E01-S12-007_PAWEL_v01.mp3` | UJ w toku |
| E01-S12-008 | AGA | G-AGA-DZIS | L1082 | 3600 | UJ19 w.363 | `E01-S12-008_AGA_v01.mp3` | UJ w toku |
| E01-S12-009 | PAWEŁ | G-PAWEL | L1085 | 600 | UJ19 w.364 | `E01-S12-009_PAWEL_v01.mp3` | UJ w toku |
| E01-S12-010 | PAWEŁ | G-PAWEL | L1091 | 600 | UJ19 w.365 | `E01-S12-010_PAWEL_v01.mp3` | UJ w toku |
| E01-S12-011 | AGA | G-AGA-DZIS | L1094 | 500 | UJ19 w.366 | `E01-S12-011_AGA_v01.mp3` | UJ w toku |
| E01-S12-012 | PAWEŁ | G-PAWEL | L1097 | 600 | UJ19 w.367 | `E01-S12-012_PAWEL_v01.mp3` | UJ w toku |
| E01-S12-013 | AGA | G-AGA-DZIS | L1100 | 2900 | UJ19 w.368 | `E01-S12-013_AGA_v01.mp3` | W-053-1, UJ w toku |
| E01-S13-001 | JOANNA | G-JOANNA | L1116 | 1100 | UJ20 w.292 | `E01-S13-001_JOANNA_v01.mp3` | W-053-2 |
| E01-S13-002 | AGA | G-AGA-DZIS | L1119 | 1700 | UJ20 w.293 | `E01-S13-002_AGA_v01.mp3` | W-053-2 |
| E01-S13-003 | AGA | G-AGA-DZIS | L1124 | 2800 | UJ20 w.294 | `E01-S13-003_AGA_v01.mp3` |  |
| E01-S13-004 | JOANNA | G-JOANNA | L1127 | 1100 | UJ20 w.295 | `E01-S13-004_JOANNA_v01.mp3` |  |
| E01-S13-005 | AGA | G-AGA-DZIS | L1130 | 4400 | UJ20 w.296 | `E01-S13-005_AGA_v01.mp3` |  |
| E01-W01-001 | PREMIER | G-PREMIER | L1148 | 5500 | UJ21 w.240-241 | `E01-W01-001_PREMIER_v01.mp3` |  |
| E01-S14-001 | RZECZNIK WHO | G-RZECZNIK-WHO | L1195 | 7000 | UJ22 w.371-374 | `E01-S14-001_RZECZNIK_v01.mp3` | EN, RG-09, W-053-3 wycofane (ECHO-076) |
| E01-S14-002 | AGA | G-AGA-DZIS | L1219 | 2000 | UJ22 w.376 | `E01-S14-002_AGA_v01.mp3` |  |

## 5. Kontrola jakości (checklista)

### 5.1 Checklista dla każdego pliku (po generacji)

Odhaczaj w rejestrze (5.2). Jeśli któryś punkt nie przechodzi, generuj nowy take (`_v02`) z jedną zmianą naraz.

1. **Słowa zgodne z tekstem.** Odsłuchane słowa równają się polu „TEKST DOSŁOWNY PL” (dla wypowiedzi NO i EN: wybranemu wariantowi, Q3). Zero dodanych, pominiętych i zmienionych słów; zero poprawionej gramatyki (G2).
2. **Znaczniki nie są czytane na głos** i nie zamieniły się w dźwięk efektu (np. `[sighs]` jako słowo „sighs”).
3. **Głos zgodny z symbolem** z bloku: płeć, wiek brzmienia, barwa z karty (sekcja 2.5); ten sam głos w kolejnych kwestiach tego symbolu (porównaj z poprzednią kwestią).
4. **Emocja i podtekst** zgodne z polami „Emocja i podtekst” oraz „Czy ukrywa uczucia” w KONTEKŚCIE (ECHO-068). Przykład: kwestia, w której postać ukrywa uczucia, nie brzmi jak jawna rozpacz.
5. **Tempo i pauzy** zgodne z polem „Tempo i pauzy” (pauzy przed kwestią, urwania, kropka opadająca; scenariuszowe `--` i `...` słychać jako urwanie).
6. **Akcent** zgodny z polem „Akcent” (Vera: sekcje 2.4 i 7; nie przesądzaj RG-13, testuj oba warianty, Q9).
7. **Wymowa**: liczby, skróty i nazwy własne odsłuchane osobno (WHO, ESA, PSE, HYV-1, „R-17”, „rs1799945”, nazwiska, nazwy miejsc). Przy błędzie zmień zapis w polu wklejenia (zapis słowny, ewentualnie IPA, 3.4) i zapisz zmianę w rejestrze; tekst kanoniczny się nie zmienia.
8. **Czas.** Zmierz długość pliku w ms (od pierwszego dźwięku do ostatniego, bez ciszy na początku i końcu) i wpisz do rejestru. Porównaj z polem „CZAS DOCELOWY (ms)”: różnica policzona jako wartość i procent. Jeśli wypowiedź nie mieści się w oknie sekwencji, zgłoś (nie przycinaj mowy). Tolerancja: Q12.
9. **Artefakty**: kliknięcia, szum, urwana pierwsza lub ostatnia sylaba, przesterowanie, niechciane tło, oddech tam, gdzie scenariusz go nie przewiduje (oddech w ECHO-047 jest dozwolony tylko, jeśli wynika ze scenariusza albo jest oznaczony PROPOZYCJA REZYSERSKA).
10. **Głośność**: poziomy między plikami tego samego symbolu mają być porównywalne; docelowa norma głośności nie jest ustalona (plan montażu, PAKIET-021): NIEPOTWIERDZONE w tym dokumencie.
11. **Kanał** (telefon, radio, interkom, wideokonferencja, telewizja): plik suchy lub z efektem zgodnie z Q14; w rejestrze zapisz, który wariant powstał.
12. **Nazwa pliku** zgodna ze schematem (3.8) i z polem „PLIK WYJŚCIOWY”.
13. **Rejestr uzupełniony**: głos (nazwa i identyfikator), model, Stability, Similarity, seed (jeśli API), format, wersja, data, długość w ms.
14. **Zmiana kanoniczna**: sprawdź pole „ZMIANA KANONICZNA” bloku; jeśli podaje rozbieżność źródeł (RG-nn), pomiń zatwierdzenie do czasu odpowiedzi właściciela albo oznacz take jako „wersja testowa”.
15. **Lip sync (ECHO-072, „bardzo pilnować”)**: zapisz moment startu pierwszego słowa i końca ostatniego (ms od początku pliku) oraz miejsca pauz wewnątrz kwestii; dane trafią do plików scen. Narzędzia dokumentacji pomocne przy tym: API TTS z znacznikami czasu (`/v1/text-to-speech/{voice_id}/with-timestamps`, https://elevenlabs.io/docs/api-reference/text-to-speech/convert-with-timestamps) oraz Forced Alignment (https://elevenlabs.io/docs/overview/capabilities/forced-alignment; lista wspieranych języków obejmuje polski, a norweskiego na niej nie ma: dla jedynej wypowiedzi norweskiej, szeptu Very, działanie NIEPOTWIERDZONE). To są opcje, nie wymóg tej instrukcji.

### 5.2 Rejestr kontroli (szablon do wypełnienia; plik rejestru nie jest częścią tej pary)

Pola jednej linii rejestru: ID kwestii; wersja pliku; nazwa głosu i identyfikator; model; Stability; Similarity; seed albo „brak”; format; długość w ms; różnica względem celu w ms i w procentach; czy znaczniki czytane (tak lub nie); uwagi o wymowie; status (testowy, zatwierdzony, odrzucony); data; kto odsłuchał.

### 5.3 Kontrola sekwencji (po zatwierdzeniu wszystkich kwestii sceny)

1. Odsłuchaj całą sekwencję w kolejności z tabeli zbiorczej. Przerwy między kwestiami: punkt startowy to 400 ms z Twojego testu Sceny 1 (PROPOZYCJA, `media/test_scena1/audio_scena1_otwarcie.json`); docelowe przerwy ustala plan montażu.
2. Sprawdź ciągłość emocji między kwestiami kolejnych postaci (kwestia poprzednia i następna są w KONTEKŚCIE bloku).
3. Porównaj sumę czasów z oknem sekwencji w pliku UJ; pokaż rozbieżność, nie rozstrzygaj.
4. Dla sekwencji z kwestiami zależnymi od odpowiedzi Q3, Q4, Q8, Q11 oznacz „wersja testowa”, aż odpowiedź wpłynie.

## 6. Zmiany z Twoich decyzji w E01

Stan scenariusza E01: plik z sekcji 0.1 zawiera zmiany wdrożone w ZERO-KANON-002 (PASS; tabela zmian w `KANON_WDROZENIE_RAPORT.md`). ECHO-070 wymagało, by ta instrukcja powstała po wprowadzeniu zmian z pytań; tekst kwestii jest brany z tego pliku scenariusza. Tabela poniżej pokazuje, które decyzje dotykają audio E01 i jak.

| ECHO | Twoja decyzja (skrót) | Skutek dla audio E01 | Jak odzwierciedlone w plikach |
|---|---|---|---|
| ECHO-020 | Widz wie od E01, że Vera jest matką Agi; Aga jeszcze nie | Wiedza postaci w KONTEKŚCIE kwestii Very i Agi; zapis SC L41 pozostaje inny (sekcja 7, RG-10) | Pole „Co postać wie i czego nie wie”; tekst bez zmian; sprzeczność pokazana, nie rozstrzygnięta |
| ECHO-027 | Zbieraj charakterystykę, wybór należy do Ciebie | Brak rankingu głosów i narzędzi | Sekcje 2.2, 2.3, 2.6; zasada 5 |
| ECHO-030, -031 | Tylko najnowsze wersje systemów w grze | Tylko model `eleven_v4` | Sekcja 3.2 |
| ECHO-036, -046 | Czasy w ms; teksty w pełnej synchronizacji ze scenami | Pole „CZAS DOCELOWY (ms)” w każdym bloku; tekst dosłowny | Plik `.txt`, sekcja 4 |
| ECHO-047, -068 | Warstwa wykonania i cały kontekst sytuacji i roli | Każdy blok ma KONTEKST (12 podpól) i WARSTWĘ WYKONANIA (6 podpól) | Plik `.txt` |
| ECHO-050 | Aga w E02 sc. 3 rozpoznaje oboje rodziców | Dotyczy E02; w E01 wiedza Agi bez zmian | Bez zmian w E01 |
| ECHO-051 | Jedna oś czasu Very i Agi; P2 Vera ok. 35 lat, P3 Vera ok. 49 lat; poprawić napisy | W-051-1: nagłówek bloku P2 „OK. 11 LAT PO PRZYJEŹDZIE” (SC L423) wdrożony (napis, nie mowa); W-051-2..5: napisy SC L186, L431, L615, L869 bez edycji (rok bezwzględny BRAK DANYCH do decyzji o roku teraźniejszości); wiek głosu Very: ok. 35 (P2) i ok. 49 (P3) | Symbole G-VERA-P2 i G-VERA-P3 (sekcja 2.5); pole ZMIANA KANONICZNA przy E01-P1-001, E01-P2-001, E01-P3-001 i E01-P4-001 |
| ECHO-052 | Wolska = Anna, 51 lat | W E01 tylko SC L1151 „Wicepremier Wolska” (etykieta ekranowa); Wolska nie mówi w E01 | Bez zmiany tekstu; adnotacja w polu ZMIANA KANONICZNA przy E01-W01-001 |
| ECHO-053 | Paweł umiera T0 04:14; przesunięcie nagłówków Scen 12 i 13; ujęcie Dąbrowskiego z Verą | W-053-1: nagłówek Sceny 12 „T MINUS 1 DZIEŃ” (SC L1050, było „T MINUS 2 DNI”); W-053-2: nagłówek Sceny 13 „T ZERO” (SC L1108, było „T MINUS 1 DZIEŃ”); godzina śmierci Pawła w kwestii SC L1119 bez zmiany; W-053-3 (nekrolog Dąbrowskiego) wycofane ECHO-076 | Pola ZMIANA KANONICZNA przy E01-S12-001, E01-S12-013, E01-S13-001 i E01-S13-002; kontekst S12 i S13 używa nowych nagłówków (A04 4.7a cytuje stare: luka, sekcja 10); do żadnej sekwencji nie dodano kwestii |
| ECHO-054 do -057 | Zmiany E02 (montaże, prolog, „bez mężczyzn”, telefon satelitarny) | Nie dotyczą E01; absolutna zasada „bez mężczyzn” (ECHO-056) obowiązuje E02, nie głosów męskich E01 | Bez zmian |
| ECHO-058 | E01 ok. 60 minut z czołówką i Sceną 15 | W-058-1: nagłówek formatu E01 (SC L3); mowa E01 to 6 min 18,6 s (WYLICZENIE, sekcja 4.1) w ok. 60 min; reszta to obraz, muzyka, efekty | Sekcja 4.1; brak dodanych kwestii |
| ECHO-059 | Realizować ujęcia w obu stylach (A realistyczny, B anime), decyzja później | Audio nie zależy od stylu: te same pliki obsłużą oba | Bez zmian |
| ECHO-060 | Karolina: ciemne włosy do ramion, zielona kurtka | Dotyczy wyglądu, nie głosu | Bez wpływu na audio |
| ECHO-061 | Ujęcia wypełniające pisze Operator, powiązane ze sceną | Wypełnienia są bez mowy; nie dodano ani jednej wypowiedzi (G2) | Lista ujęć wypełniających nie jest częścią tej pary |
| ECHO-062, -072 | Głosy przez ElevenLabs; głos i wideo osobno, długość audio wyznacza klip; lip sync pod szczególną kontrolą | Cała instrukcja: jedna wypowiedź, jeden plik, pomiar długości | Sekcje 1, 3.3, 5 |
| ECHO-063, -064, -065 | Kolejność tematów; warstwa aktorska w UJ; wspólna runda | Nie zmieniają tekstu; część czasów z plików UJ jest jeszcze w rundach | Adnotacja „UJ w toku” w 31 wypowiedziach |
| ECHO-067, -070 | Zlecenie instrukcji po wprowadzeniu zmian | Ta instrukcja, po KANON-002 | Sekcja 0 |
| ECHO-069 | Sterowanie skryptem REST | Późniejszy temat; ta instrukcja nie tworzy skryptu | Q13 |
| ECHO-073, -075, -077 | Scalanie ffmpeg najpierw; test Sceny 1; referencje pierwszych 10 sekwencji | Kolejność generowania i próba Sceny 1 | Sekcja 3.9 |
| ECHO-076 | Nekrolog W-053-3 wycofany | Bez nowej kwestii w ostatniej sekwencji E01 | Pole ZMIANA KANONICZNA przy E01-S14-001 |

## 7. Rozbieżności źródeł ważne dla głosu (dwa cytaty, bez rozstrzygnięcia)

Rozbieżności z `A04_arkusze_glosow.md` (sekcja 2) i kilka dodatkowych, widocznych przy pracy nad blokami. Dla każdej: dwa cytaty, wypowiedzi, których dotyczy, skutek dla generowania. Rozstrzygnięcie należy do Ciebie (pytania w sekcji 8); do czasu odpowiedzi wypowiedzi mają wersję testową.

| ID | Cytat A | Cytat B | Dotyczy | Skutek dla audio |
|---|---|---|---|---|
| RG-01 | `SC L52`: „Vera mówi po polsku przez cały E01 -- z wyraźnym norweskim akcentem.” | `SC L281`: „VERA (do siebie, szeptem, po norwesku -- napisy polskie)” | E01-S03-001 | Czy szept Very w Scenie 3 jest po polsku z akcentem, czy po norwesku (Q3) |
| RG-02 | `SC L56`: „Z Agą rozmawiały po norwesku -- ale w E01 nie ma ich wspólnej sceny.” | `SC L516`: „VERA (po norwesku, automatycznie, bez zastanowienia)” (bloki P2 i P3 są wspólnymi scenami) | E01-P2-015, -016, -017; E01-P3-014..025 | ZAMKNIĘTE ECHO-318/319: Vera i Aga po polsku, bez napisów (było: kwestie norweskie Very i Agi, Q3) |
| RG-03 | `SC L639`: „AGA (po polsku, naturalnie)” i `SC L642`: „VERA (po polsku, spokojnie)” | `SC L711`: „AGA (po norwesku -- napisy polskie)” i `SC L714`: „VERA (po norwesku, nie przerywając pakowania)” — ZAMKNIĘTE ECHO-319: SC zmieniony, w gabinecie po polsku, bez napisów | E01-P3-001..025 | zamknięte (było: zmiana języka w tej samej sekwencji bez wyjaśnienia, Q3) |
| RG-04 | `SC L52`: „z wyraźnym norweskim akcentem” | `SC L432`: „Polski prawie bez akcentu.” (w P3 scenariusz o akcencie milczy; MAT-R4 BP3 L12: „Mówi po polsku bez akcentu.”) | Vera P2 i P3 | Siła akcentu Very w P2 i P3 (Q9) |
| RG-05 | `SC L513`: „AGA (po norwesku -- napisy polskie)” | MAT-R4 BP2 L26: „Aga z mamą: po norwesku (napisy polskie). Aga z tatą: po angielsku.”; `SC L522`: „DĄBROWSKI (po polsku, bierze ją na ręce)” | E01-P2-015, -017 | ZAMKNIĘTE ECHO-318: Aga po polsku, bez napisów (było: język małej Agi, Q3); Q4 (głos dziecka) otwarte |
| RG-06 | `SC L900`: „VERA (do siebie, bardzo cicho, po norwesku -- napisy)” | MAT-R4 BP4 L12: „Mówi po angielsku z norweskim akcentem.” | E01-P4-001 | ZAMKNIĘTE ECHO-319: po polsku, bez napisu (SC zmieniony; było: po norwesku) |
| RG-09 | `SC L1194`: „RZECZNIK WHO (po angielsku -- napisy polskie)” | `SC L1191`: „Genewa. Konferencja prasowa WHO. Ta sama kobieta, co wcześniej” | E01-S14-001 | Płeć głosu Rzecznika (Q8) |
| RG-10 | `SC L41`: „Widz tego jeszcze nie wie.” | ECHO-020: „Widz wie od E01, ze Vera jest matka Agi; Aga jeszcze nie.” | Vera i Aga | Czy głos Very ma przypominać głos Agi (Q10); tekst bez zmian |
| RG-11 | `SC L771`: „LEKARZ Z BERLINA” i `SC L772`: „Śmiertelność wynosi już kilkadziesiąt procent wśród” (etykieta i kwestia bez adnotacji o języku) | MAT-R4 BS7 L13: „Mówi po angielsku.” | E01-S07-001, -003, -005 | Język Lekarza z Berlina (Q11) |
| RG-12 | MAT-R4 U04 L68: „**Wstawka T-5 — epidemiolog:** "Nie odnotowano żadnego przypadku przeżycia."” | `SC L1196`: „sto procent. Nie odnotowano żadnego przypadku przeżycia.” (Rzecznik WHO, S14) | E01-W05-001, E01-S14-001 | Obowiązuje scenariusz: zdanie wypowiada Rzecznik WHO, nie Epidemiolog |
| RG-13 | `SC L190-L191`: „lekki akcent, kiedy pyta o drogę po polsku.” | `SC L193`: „VERA (do przechodzącej studentki, po polsku z silnym akcentem)” | E01-P1-001, -003, -005, -008, -010, -012 | Siła akcentu Very w P1 (Q9) |
| CZ-01 | Czasy: `scena1_kling.md` (wiersz tabeli kwestii): np. kwestia L02, 2875 ms (WYLICZENIE 2,8 sł/s) | Okno osi w tym samym wierszu: 4375 ms (długość wersji EN); pomiar testowy `audio_scena1_otwarcie.json`: kwestia 2, 4676 ms | E01-S01-001, -002, -003, -006, -007, -008, -009, -012 (okno osi inne); E01-S01-001..004 (pomiar testowy) | Cel czasu Sceny 1 nie jest jednoznaczny (Q12); pokazane w polu „CZAS DOCELOWY” |

CZ-01 to identyfikator własny tej instrukcji dla rozbieżności czasu (nie pochodzi z A04). Identyfikatory RG-07, RG-08, RG-14, RG-15 i RG-16 z A04 nie wymagają tu decyzji: RG-07 i RG-16 (język dialogu w klipie, źródło polskiego głosu) są przesądzone przez ECHO-062 i ECHO-072, RG-08 (wiek Very i Dąbrowskiego) przez ECHO-051 i scenariusz, RG-14 i RG-15 dotyczą narzędzia wideo.

## 8. Pytania do właściciela (ABC)

Odpowiedz literą (A, B albo C). Rekomendacje Operatora dotyczą kolejności i techniki, nie wyboru głosu ani decyzji kanonicznych (ECHO-027, G3). Numeracja odpowiada odwołaniom „Q…” w pliku `.txt`.

**Q1. Format plików audio.** A) `mp3_44100_128` (domyślny w API; dokumentacja nie nakłada warunku planu); B) MP3 192 kbps (wymaga planu Creator lub wyższego); C) WAV lub PCM 44,1 kHz (wymaga planu Pro lub wyższego w API). Rekomendacja Operatora (PROPOZYCJA, nie z dokumentacji): C, jeśli plan na to pozwala, bo montaż w ffmpeg nie kodowałby wtedy stratnie po raz drugi; w przeciwnym razie A.

**Q2. Konto i plan.** Ta instrukcja nie założyła konta ani nie sprawdziła planu. Jaki masz plan? A) Creator lub wyższy; B) niższy niż Creator; C) nie wiem, sprawdzę ekran „Subscription” i wpiszę do rejestru.

**Q3. Wypowiedzi obcojęzyczne** (RG-01; RG-02, -03, -05, -06 zamknięte ECHO-318/319: Vera i Aga po polsku, bez napisów; zostaje szept Very i angielski Rzecznika WHO). A) Generować po norwesku i angielsku według wariantów NO i EN z pliku `.txt` po weryfikacji przez osobę znającą norweski; B) Dostarczysz własne teksty norweskie (wariant NO w `.txt` zostaje tylko szkicem); C) Generować wszystko po polsku (odstępstwo od adnotacji „po norwesku -- napisy polskie” w scenariuszu; decyzja kanoniczna, G3).

**Q4. Głos dziecka (mała Aga, E01-P2-015 i -017).** Polityka ElevenLabs wobec głosu dziecka jest NIEPOTWIERDZONA (3.10). A) Spróbować Voice Design „Girl, 4-5” i zapisać odpowiedź platformy; B) Użyć głosu spoza ElevenLabs (nagranie lub inne źródło, poza zakresem tej instrukcji); C) Wstrzymać dwie wypowiedzi do osobnej decyzji.

**Q5. Droga do głosów.** A) Voice Design z promptów z sekcji 2.5 (Ty wybierasz jeden z trzech podglądów dla każdego symbolu); B) Biblioteka głosów wg kryteriów 2.3 (Ty wybierasz); C) Mieszane: wskaż, które symbole z biblioteki, a które z Voice Design.

**Q6. Dźwięki głosowe bez słów (lista DZWIEK-E01-01..11, sekcja 9).** A) Jak w propozycji: śmiechy z ElevenLabs, reszta z biblioteki efektów; B) Wszystko z biblioteki efektów; C) Wszystko z ElevenLabs.

**Q7. Kolejność generowania.** A) Próba Sceny 1, potem pierwsze 10 sekwencji, potem reszta (zgodnie z ECHO-073 i ECHO-075; rekomendacja Operatora); B) Całość od początku do końca E01 w kolejności scen; C) Po symbolu głosu (cały głos naraz), potem składanie scen.

**Q8. Płeć głosu Rzecznika WHO** (RG-09). A) Kobieta (opis „Ta sama kobieta” w `SC L1191` i MAT-R4 BZD L16); B) Mężczyzna (etykieta „RZECZNIK” w `SC L1194`); C) Rozstrzygniesz później; na teraz wersja testowa jednego z wariantów. To decyzja kanoniczna.

**Q9. Siła akcentu norweskiego Very** (RG-04, RG-13). (Dotyczy akcentu w polskim; język Very to polski, ECHO-319.) A) Lekki w P1 (zgodnie z `SC L190-L191`), prawie żaden w P2 i P3; B) Wyraźny we wszystkich okresach P1-P3 (zgodnie z `SC L193` i `SC L52`); C) Test obu wariantów P1 na kwestiach E01-P1-001 i E01-P1-003, potem decyzja. Rekomendacja Operatora: C (nie rozstrzyga sprzeczności, daje odsłuch).

**Q10. Rodziny głosu w różnym wieku i podobieństwo głosów Very i Agi** (RG-10). A) Osobny głos na każdy okres i każdą postać; B) Jeden głos bazowy na postać, wiek zmieniany znacznikiem i testem (działanie v4 NIEPOTWIERDZONE, 2.4); C) Test na Verze P1, P2, P3 i decyzja po odsłuchu; osobno: czy głos Very ma przypominać głos Agi (tak, nie, bez znaczenia).

**Q11. Język Lekarza z Berlina** (RG-11). A) Po polsku (brak adnotacji w SC); B) Po angielsku z napisami polskimi (MAT-R4 BS7 L13); C) Rozstrzygniesz później. To decyzja kanoniczna.

**Q12. Tolerancja długości i korekta tempa.** A) Zostaje długość wygenerowana; długość klipu dopasowana do audio (ECHO-072), bez korekty tempa; B) Cel ±10% czasu docelowego; poza tym nowy take (granica to PROPOZYCJA); C) Korekta tempa w ffmpeg do ±8% (granica to PROPOZYCJA), jeśli nie psuje barwy; poza tym nowy take.

**Q13. Kto uruchamia generowanie.** A) Ty ręcznie w aplikacji według tej instrukcji; B) Skrypt REST (ECHO-069) po akceptacji głosów i próbki; C) Próba ręcznie, reszta skryptem.

**Q14. Efekty kanału** (telefon, radio, interkom, wideokonferencja, telewizja). A) Plik suchy z ElevenLabs, efekty w montażu według A07 (rekomendacja Operatora, 3.11); B) Efekty w ElevenLabs (parametr `audio_effects` w API); C) Test obu na Scenie 5 i Scenie 6.

**Q15. Znaczniki emocji w tekście.** A) Używać znaczników z pola „TEKST DO WKLEJENIA”; B) Tekst bez znaczników, emocja tylko z doboru głosu; C) Test obu na Scenie 1 (rekomendacja Operatora, bo Twój test ma znaczniki, a skutek w v4 jest NIEPOTWIERDZONY dla tych głosów).

**Q16. Prawa i licencje głosów** (okres wypowiedzenia głosów z biblioteki, użycie komercyjne). A) Generuj próby teraz, zatwierdzaj głosy dopiero po wyniku PAKIET-010; B) Czekaj z generowaniem do wyniku PAKIET-010; C) Generuj i zatwierdzaj teraz na własną odpowiedzialność.

## 9. Dźwięki głosowe bez słów (DZWIEK-NIEMOWNY)

Pełne opisy z cytatem scenariusza są w pliku `.txt` (osobna lista). Skrót i propozycja decyzji (Q6):

| ID | Scena i linia | Dźwięk | Propozycja |
|---|---|---|---|
| DZWIEK-E01-01 | S1, SC L87 | Głośny śmiech Karoliny i Michała | ElevenLabs (dwa pliki, te same głosy co w S1) |
| DZWIEK-E01-02 | S1, SC L119-L120 | Krótki śmiech Karoliny | ElevenLabs |
| DZWIEK-E01-03 | P2, SC L498-L499 | Odgłosy zabawy dziecka z drugiego pokoju | Efekty (głos dziecka: Q4) |
| DZWIEK-E01-04 | P2, SC L525 | Śmiech małej Agi | Efekty lub głos z Q4 |
| DZWIEK-E01-05 | P3, SC L624 | Krótki śmiech doktorantki za drzwiami | Efekty |
| DZWIEK-E01-06 | T-10, SC L365-L366 | Dalszy ciąg wiadomości bez treści | Efekty (treść BRAK DANYCH) |
| DZWIEK-E01-07 | S6, SC L550, L556 | Rozmówca Marty w słuchawce | Efekty (treść BRAK DANYCH) |
| DZWIEK-E01-08 | S7, SC L795-L796 | Stłumione głosy Pawła i rezydentki za szybą | Efekty |
| DZWIEK-E01-09 | T-5, SC L855-L856 | Sygnał połączenia i poczta głosowa | Efekty (treść BRAK DANYCH) |
| DZWIEK-E01-10 | S9, SC L972 | Głos z telewizora w tle | Efekty (treść BRAK DANYCH) |
| DZWIEK-E01-11 | S14, SC L1166-L1167 | Kobieta czyta z kartki i nie może skończyć | Efekty albo ElevenLabs głosem G-RZECZNIK-WHO (Q6, Q8); treść BRAK DANYCH |

Teksty na ekranie (napisy, paski, wiadomości) nie są generowane jako audio; lista w pliku `.txt`.

## 10. Luki i „Co jeszcze dołożyć”

### 10.1 Luki (nic z tego nie zostało wymyślone)

1. **Tekst norweski szeptu Very**: scenariusz podaje tylko polskie napisy; warianty NO i EN w `.txt` to PROPOZYCJA tłumaczenia. BRAK DANYCH w źródłach; wymagają weryfikacji (Q3).
2. **Czasy z plików UJ w rundach** (UJ07, UJ09, UJ15, UJ19): 31 wypowiedzi z adnotacją „UJ w toku”; czas do potwierdzenia po zamknięciu rund (ECHO-065).
3. **Czas Sceny 1**: trzy wartości (WYLICZENIE z 2,8 sł/s, okno osi z wersji EN, pomiar testowy) pokazane w blokach; nie rozstrzygnięte (sekcja 7, CZ-01).
4. **Dokumentacja ElevenLabs**: NIEPOTWIERDZONE są: polityka głosu dziecka; cennik i limity planów; seed w aplikacji web; Speaker Boost w v4; `audio_effects` w aplikacji web; działanie `previous_text` i `previous_request_ids` z v4; czy znacznik nie jest czytany na głos; czy `--` daje pauzę; czy Voice Design wytworzy polski głos z norweskim akcentem; czy v4 postarza głos znacznikiem; zależność formatów od planu w aplikacji web.
5. **Akcent**: A04 ma BRAK DANYCH o akcentach dla ról polskich (szukano SZ-AK); „polski standardowy” to ZAŁOŻENIE z A04.
6. **Wiek ról drobnych**: BRAK DANYCH w scenariuszu (SZ-WI); wartości z MAT-R4 ± 3 lata (A04).
7. **Nagłówki T w Scenach 12 i 13 w A04 4.7a**: A04 cytuje stare nagłówki („T MINUS 2 DNI”, „T MINUS 1 DZIEŃ”); scenariusz po W-053-1 i W-053-2 ma „T MINUS 1 DZIEŃ” i „T ZERO”. Pliki `.txt` i ta instrukcja używają scenariusza; A04 wymaga aktualizacji (poza zakresem).
8. **Otwarte decyzje kanoniczne właściciela**, które zmieniają kontekst, ale nie tekst kwestii: Piotr (ojciec Karoliny), Michał, status Dąbrowskiego wobec Very (mąż, partner), rok teraźniejszości, wątek Marty i Agi, Scena 15. Przy kwestiach, których to dotyczy, pole KONTEKST ma BRAK DANYCH.
9. **Poziomy głośności i normy**: nie ustalono (PAKIET-021).
10. **Prawa i licencje**: PAKIET-010 (Q16).
11. **Dźwięki bez słów**: treść poczty głosowej, głosu z telewizora, rozmówcy Marty: BRAK DANYCH, nie generowane.
12. **Kwestie wypowiadane po angielsku i norwesku a napisy** (norweski: tylko szept Very; Vera i Aga poza nim po polsku, bez napisów, ECHO-319): czy napisy polskie to osobna ścieżka (scenariusz: „napisy polskie”), nie jest tu rozstrzygane.

### 10.2 Co jeszcze dołożyć (PROPOZYCJE; nie są częścią zlecenia)

1. Plik rejestru kontroli (CSV z polami z 5.2) wypełniany przy generowaniu.
2. Parser pliku `.txt` dla skryptu REST (ECHO-069): bloki mają stałe etykiety pól (ID, SCENA, TEKST DO WKLEJENIA, CZAS DOCELOWY, PLIK WYJŚCIOWY), więc da się je czytać maszynowo, bez zmiany pliku.
3. Zweryfikowany tekst norweski (szept Very) i angielski (Rzecznik WHO) kwestii obcojęzycznych (Q3).
4. Zestaw odsłuchowy „kwestie próbne” po trzy na symbol (sekcja 2.5) jako pierwszy test głosów.
5. Pomiar długości plików po generacji i raport różnic względem celu (wejście do planu montażu i do plików scen Seedance, ECHO-072).
6. Plan przerw między kwestiami (ms) dla każdej sekwencji (plan montażu).
7. Jeśli kiedyś zajdzie potrzeba rozmowy dwóch głosów w jednym pliku: Text to Dialogue (v4, https://elevenlabs.io/docs/overview/capabilities/text-to-dialogue); obecnie nieużywane (3.12).
8. Lista tekstów ekranowych jako osobny arkusz napisów (nie audio).

## 11. Jak sprawdzić, że para plików jest spójna

1. Plik `.txt` ma 150 bloków `ID: E01-...`, każdy ID jest unikalny, a każda wypowiedź ze scenariusza występuje raz (sprawdzone skryptem odczytującym scenariusz: 149 kwestii z etykietą plus Automat w SC L989).
2. Pole „TEKST DOSŁOWNY PL” każdego bloku równa się tekstowi kwestii w scenariuszu (po usunięciu dydaskaliów w nawiasach) znak w znak: 150 z 150.
3. Tabela w sekcji 4 ma 150 wierszy, a ID i nazwy plików są takie same jak w `.txt`.
4. Plik `.txt` nie zawiera tabel (znak `|`) ani bloków kodu (znaki odwrotnego apostrofu); jest w UTF-8.
5. Suma czasów docelowych w sekcji 4.1 równa się 378 600 ms (tyle w nagłówku `.txt`).
5a. Każdy blok `.txt` ma pole USTAWIENIA (150 z 150), a na początku pliku są sekcje ZASADY STAŁE I USTAWIENIA oraz DEFINICJE SYMBOLI GŁOSÓW (27 symboli, te same co w sekcji 2.5). Pole „okno w sekwencji” jest w ms i w klatkach 24 fps w 138 blokach; żadne pole TEKST DO WKLEJENIA nie zawiera cyfr (zapis słowny wg sekcji 3.4 pkt 2). Pole roli Agi w blokach G-AGA-MALA i G-AGA-19 opisuje wiek sceny (4-5 lat; 19 lat), nie wiek Agi z teraźniejszości.
6. Zmiany w repozytorium: tylko dwa pliki w `docs/produkcja/audio/`. Nic nie zostało wygenerowane, żadne konto ani klucz nie zostały użyte, żadne wywołanie API nie zostało wykonane.

DEPLOY/PUSH: NIE WYKONANO.
