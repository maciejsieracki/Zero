# ZERO — instrukcja: jak unikać błędów przy generowaniu wideo i audio

> **ZERO-DOC-12/R1** · Sprawdź cztery ściany, kamery, strony rekwizytów i kontakt palców. Porównaj pierwszą, środkową i ostatnią klatkę oraz momenty przesłonięć. W razie rozbieżności pierwszeństwo mają [decyzje montażowe](../../../docs/produkcja/ODCINKI_01_02_MONTAZ.md) i [testy Q01–Q15](../../../docs/produkcja/QA_ODCINKI_01_02.md). Starsze zatwierdzenia dotyczą ówczesnych wersji.


Obowiązkowa lektura przed każdym zleceniem generowania (Seedance, Seedream, ElevenLabs) i przed każdym
montażem sceny. Powstała 2026-12-05 na podstawie scen 0, 1 i 2 (E01) i prośby właściciela:
„zapisz, jakie problemy napotkaliśmy i jak je rozwiązaliśmy, żebyśmy zawsze to czytali”.
Decyzja: ECHO-097. Każdy nowy błąd dopisujemy tutaj (data, objaw, przyczyna, rozwiązanie).

## 0. Zasady nadrzędne (w skrócie)

1. Każdą scenę najpierw zaplanuj z czasami z gotowego audio, potem generuj wideo, potem dopasuj audio do wideo.
   Nie generuj wideo drugi raz, żeby naprawić timing — audio da się przesunąć za darmo, wideo kosztuje.
2. Przed pokazaniem właścicielowi wideo obejrzyj je sam: arkusz klatek co ok. 0,8 s plus ostatnia klatka.
3. Zmieniaj jedną rzecz naraz. Wszystko, co właściciel zaakceptował, zostaje nietknięte (klipy, linie audio).
4. Każdą starą wersję klipu archiwizuj pod nazwą z powodem (np. `S1-K07_v5_daleko_za_murkiem_znikaja.mp4`).
5. Każdy plik produkcyjny: commit + push od razu (ECHO-082), wpis ECHO z cytatem właściciela i „ODCZYT ORKIESTRATORA”.
6. Płatne generowanie: tylko po wyraźnym poleceniu właściciela, z podaniem kwoty (dry-run → `--execute --budget-usd`).

## 1. Dopasowanie głosu do ruchu ust

| Objaw | Przyczyna | Rozwiązanie |
|---|---|---|
| „Mówi Karolina, a film pokazuje Michała i odwrotnie” | Audio zatwierdzone przed wideo; Seedance układa ruch po swojemu | Zmierz ruch ust w gotowym wideo i przesuń linie audio (ECHO-088). Wideo nie generuj ponownie. |
| „Moja mama” 1 s za wcześnie/za późno, kilka poprawek z rzędu (ECHO-092, 094) | Mierzyłem ruch w całej okolicy twarzy: wyłapywał ruch głowy i włosów, nie ust | Mierz TYLKO na zbliżeniach ust (crop ok. 130x70 px, klatka co 0,1 s, arkusz 4x3). Szukaj klatek z otwartymi ustami; początek mowy = pierwsza klatka z otwartymi ustami. Przesuń tylko tę jedną linię; resztę zostaw. |
| Linia audio ma w pliku ciszę/oddech na początku lub końcu | ElevenLabs dodaje oddech/ogon | Dopasuj początek MOWY (nie pliku): `start = czas_ust − offset_mowy_w_pliku / tempo`; ogon obetnij `trim=` + `fade_out=` |
| Nakładanie się linii po przesunięciu | Za późny start jednej, za wczesny drugiej | Sprawdź obwiednię RMS w oknie ±3 s (skrypt w sesji) i kolejną linię drugiej postaci |

Kolejność pracy: (1) audio zatwierdzone, (2) wideo z promptem z osią czasu, (3) pomiar ust na zbliżeniach,
(4) przeliczenie startów linii, (5) tylko niezbędne przesunięcia, (6) nowa wersja audio `..._vN.mp3`, (7) montaż.

## 2. Ciągłość postaci i rekwizytów

- Naszywka z dinozaurem w okularach: ZAWSZE z przodu I z tyłu swetra Michała, ten sam rozmiar, w KAŻDYM
  klipie i w KAŻDYM prompcie („visible in every frame”). Błąd: w ostatnim ujęciu dinozaur „pojawiał się
  znikąd” na plecach, bo wcześniejszy klip kończył się widokiem z tyłu bez naszywki. Rozwiązanie: naszywka w
  promptach wszystkich klipów + przycięcie klipu, który kończył się widokiem z tyłu (K06 do 5,5 s).
  Do zrobienia: dodać plecy z naszywką do obrazów referencyjnych i do E02.
- Michał nie wskazuje palcem dinozaura (wyglądało dziwnie): w prompcie wprost „does not point at the dinosaur”,
  początek sceny: siedzą spokojnie i patrzą na siebie. Karolina ma dotknąć swetra przy dinozaurze, zanim zapyta „skąd to masz”.
- Śmiech: zgodnie ze scenariuszem. W K07 śmieje się cicho Karolina; Michał uśmiecha się i rozkłada ręce, nie śmieje się głośno.
- Tło musi się zgadzać między klipami (szyldy, kamienice). Problem otwarty: tło K04/K05/K06 różni się (ściana vs szyld).

## 3. Kamera, kąt i cięcie („urwana klatka”)

To kosztowało najwięcej prób (K07: 8 wersji, ok. 0,34 USD każda).

| Objaw | Przyczyna | Rozwiązanie |
|---|---|---|
| Nowe ujęcie wygląda jak urwany kadr/przeskok | Ten sam punkt widzenia, tylko postacie „skaczą dalej” | Cięcie musi zmieniać KĄT, nie tylko odległość: kamera ok. 60° w bok i dalej |
| Prompt „dwa razy dalej / bardziej z lewej” nic nie zmienia | Model trzyma się zdjęcia referencyjnego miejsca; instrukcje słowne o kamerze są słabe | Zmień zdjęcie referencyjne miejsca na widok z INNEGO kąta tej samej lokalizacji (`M01_NOWY_SWIAT_MUREK_widok_S/E/N/W.jpg`) |
| Po usunięciu zdjęcia miejsca pojawiają się inne kamienice i szyldy | Bez referencji model wymyśla otoczenie (K07 v7: szare kamienice) | NIE usuwaj referencji miejsca. Podaj widok z nowego kąta i napisz „keep exactly the same buildings, shop fronts and signs as Image 3” |
| Postacie „wskakują” za murek i znikają w ostatniej klatce | Prompt nie określał strony murku ani widoczności do końca | Napisz: strona murku (street side, wall on their right), „fully visible head to feet in every frame”, „remain clearly visible in the very last frame, do NOT disappear/fade out” |
| Odległość | Rozmiar postaci zależy też od referencji | Podawaj proporcje (np. „about one eighth/tenth of the frame height”) i sprawdzaj pierwszą oraz ostatnią klatkę |

Tanie sprawdzenie kadru: najpierw obraz Seedream (ok. 0,02–0,08 USD) z nowego kąta na bazie referencji miejsca,
dopiero potem klip wideo (0,34 USD za 5 s). Użyj go jako zdjęcia miejsca (obraz referencyjny).

## 4. Niejasne polecenia właściciela

Gdy sformułowanie jest dwuznaczne („po prawej, po lewej stronie murku”): wybierz najbardziej prawdopodobną
interpretację wizualną, zapisz ją w ECHO jako „ODCZYT ORKIESTRATORA” i wyraźnie napisz o niej właścicielowi
przy wysyłce pliku. Nie pytaj o rzeczy, które da się obejrzeć na kadrze.

## 5. Koszty i konto BytePlus (ModelArk)

- Seedance 2.5 Flash 480p: ok. 0,067 USD za sekundę wideo; klip 5 s ≈ 0,34 USD, 20 s ≈ 1,35 USD. Rozliczane za udane klipy.
- Konto: płatność za zużycie (pay-as-you-go) **pokryta planem oszczędnościowym** (Savings plan) kupionym za 30 USD miesięcznie. Bill details (zrzut właściciela, 2026-12-05): „AI-SavingsPlans”, tryb Yearly/monthly, 30,00 USD; zużycie z odliczeniem od planu: ModelArk_video_generation 12,985 USD (= ok. 1,855 mln tokenów × 0,007 USD/1K, zgodne z moim liczeniem), Seedream (obrazy) 5,514 USD; razem odliczone 18,499 USD; do zapłaty 30,00 USD (sam plan). Pozostało w planie ok. 11,5 USD (30,00 − 18,50) — sprawdzić w Billing center → „Savings plans”.
- Saldo ani limit nie są dostępne przez klucz API; tokeny z API (suma z zadań) zgadzają się z rachunkiem co do centa, więc można je liczyć samemu: koszt = tokeny × 0,007 USD/1K (bez wideo na wejściu).
- Pakiety: Billing center → „Resource package” (lewe menu). Sprawdzone 2026-12-05 (zrzut właściciela): lista PUSTA („There is currently no content”) — brak wykupionego pakietu, więc nie ma „pozostałych tokenów”; płacimy za zużycie. Limit można tylko ustawić samemu (patrz niżej).
- Automatyczne obciążenie karty przy saldzie 50 USD lub 2. dnia miesiąca — to próg rozliczenia, nie limit.
- Limit zużycia można ustawić w konsoli ModelArk (opcja „upper limit of model usage”) — niewłączony.

## 6. Narzędzia i pliki

- `narzedzia/zero_gen/zero_gen.py klip SPEC --id ID [--execute --budget-usd N] --out DIR` (SPEC pozycyjnie; domyślnie dry-run).
  Klucze przez proxy (`ARK_API_KEY=proxy-injected`), nigdy w repozytorium. Wynik poza repo, potem kopia do `media/scenaN/wideo/`.
- Audio: `narzedzia/zloz_audio_scen.py`, `narzedzia/zloz_audio_scena1_pod_wideo.py` (lista zdarzeń `dl(...)`, `Z.fx(...)`).
- Montaż: ffmpeg concat z klipów przyciętych do 854x480/24 fps + audio (patrz lista w sesji), potem plik `SCENAN_wideo_audio_vK.mp4`.
- Limit pliku 90 MB (ECHO-083). Pliki wersji zostawiamy; stare klipy archiwizujemy pod nazwą z powodem.

## 7. Lista kontrolna przed wysłaniem sceny właścicielowi

### Obowiązkowe testy każdego filmu · 14.12.2026

**Obowiązkowo przed odbiorem.** Każdy punkt oceniaj na właściwym materiale. Zapisz ID, wersję i SHA-256, wynik OK albo FAIL, zakres, dowód oraz osobę sprawdzającą. Jeśli cecha nie występuje, udokumentuj jej brak. Puste pole, brak dowodu lub niezgodność oznacza FAIL i blokuje odbiór. Po poprawce niezależny Ewaluator powtarza test, sprawdza skutki uboczne i przekazuje te same bajty do osobnego Final Control. Wynik cząstkowy nie zamyka całości.

[Checklista główna E01](../CHECKLISTY_KONTROLI_E01.md#kontrola-ciaglosci) · Wpisz wyniki pod tymi samymi ID w jednym raporcie. Przy ocenie zdjęcia stosuj także kontrolę źródeł i pliku wynikowego. W filmie wymagaj wcześniejszego odbioru klatek oraz sprawdzenia gotowego eksportu.

| ID | Sprawdź | Test i naprawa | Rejestr | Wynik |
|---|---|---|---|---|
| K-56 | Weryfikuj źródło, dawcę i poprzednika po identyfikatorze, fazie, wersji i SHA, również po zmianie numeracji. | Zestaw manifest z ostatnimi decyzjami. Wyklucz wycofane pochodne i przebuduj zależne kadry z przyjętej bazy. | B-245 | ☐ OK ☐ FAIL |
| K-57 | Porównaj każdy kierunek kamery z rzutem i dwiema stałymi kotwicami przestrzennymi. | Zaznacz ściany, otwory, zawiasy, kierunek ruchu i dostęp do stanowiska. Przy sprzeczności zmień ustawienie kamery lub odbuduj kadr. | B-246 | ☐ OK ☐ FAIL |
| K-58 | Zablokuj model, proporcje, materiał, front, uchwyty i kolor wyposażenia we wszystkich planach. | Porównaj wycinki 1:1 w świetle i cieniu z bazą. Przy zmianie konstrukcji odtwórz przedmiot z referencji zamiast zmieniać tylko kolor. | B-247 | ☐ OK ☐ FAIL |
| K-59 | Rozpisz obsadę, pozycje, kierunki spojrzeń i fazy czynności przed i po zdarzeniu. | Nałóż kierunek spojrzenia na cel. Sprawdź cień, odbicie i przedmioty pozostałe po wyjściu. Przywróć właściwy stan i sprawdź sąsiednie plany. | B-248 | ☐ OK ☐ FAIL |
| K-60 | Przed animacją sprawdź, czy w docelowej skali da się obserwować wargi i żuchwę przez wymagane frazy. | Pokaż wycinek twarzy po eksporcie oraz plan zasłonięć. Zmień kąt lub skalę. Mowę spoza kadru uznaj tylko zgodnie z kartą. | B-249 | ☐ OK ☐ FAIL |
| K-61 | Zapisz stan otwarcia, położenie, orientację, zawartość, liczbę i rękę właściciela dla każdego rekwizytu czynnego. | Zestaw END z następnym START. Każda różnica wymaga akcji lub uzasadnionego upływu czasu. Odtwórz zgodny stan po obu stronach. | B-250 | ☐ OK ☐ FAIL |
| W-34 | Po wyrównaniu tła śledź w całym klipie wysokość głowy, szerokość barków i punkty podparcia względem dwóch stałych elementów. | Pokaż przebieg i skrajne klatki. Odróżnij perspektywę i zmianę pozy od rozciągania. Ustabilizuj warstwę lub dograj bez deformacji. | B-251 | ☐ OK ☐ FAIL |
| W-35 | Śledź każdą wymaganą postać i jej czynność od pierwszej do ostatniej klatki, również przy zmianie głównego bohatera. | Zapisz momenty zasłonięcia i powrotu. Brak uzasadnionej trajektorii lub wymaganego ruchu wymaga odtworzenia ruchomej warstwy albo dogrywki. | B-252 | ☐ OK ☐ FAIL |
| W-36 | Sprawdź każdą fazę chwytu, kontaktu, okluzji, przeniesienia ciężaru i puszczenia przedmiotu lub osoby. | Przejrzyj zbliżenie klatka po klatce. Popraw razem dłoń, obiekt, przesłonięcie i cień. Sprawdź krawędzie maski, rozmycie i liczbę palców. | B-253 | ☐ OK ☐ FAIL |
| W-37 | Dla każdej frazy i krótkiej odpowiedzi porównaj wargi mówiącego oraz słuchaczy z rzeczywistym miksem na początku, w środku, w pauzach i na końcu. | Dołącz wycinki z czasami i obwiednię dźwięku. Przy braku ruchu dograj obraz. Przy błędnym czasie dopasuj lokalnie i sprawdź ponownie, bez przesuwania całej sceny. | B-254 | ☐ OK ☐ FAIL |
| W-38 | Oddziel ruch kamery od ruchu postaci i tła. Porównaj wykonanie z czasownikami w karcie ujęcia. | Po wyrównaniu kadru sprawdź gesty, oddech i kierunek ruchu. Usuń pętle, cofanie ruchu i zamrożenia. Statyczny plan oznacz jawnie i dopuść tylko przy zgodnej intencji. | B-255 | ☐ OK ☐ FAIL |
| A-28 | Odsłuchaj eksport bez podpowiedzi, zapisz słowa i mówcę, porównaj z ostatnią decyzją i tym, co postać widzi lub wie. | Podaj plik głosu i czas. Usuń poprzednią frazę, dopasuj nową do pauzy i sprawdź brak podwójnego głosu, także po scaleniu części. | B-256 | ☐ OK ☐ FAIL |
| A-29 | Porównaj głos mówiący, oddech i reakcję z zatwierdzonym głosem tej samej postaci na danym etapie historii. | Przeprowadź odsłuch porównawczy bez tekstu. Gdy słowa są niezrozumiałe lub barwa zmienia wiek, popraw interpretację i nagraj ponownie. Sam pomiar wysokości nie rozstrzyga. | B-257 | ☐ OK ☐ FAIL |
| A-30 | Przed nagraniem określ bodziec, intencję, siłę i wygaszenie reakcji. Odsłuchaj z poprzednią kwestią i następnym gestem. | Porównaj moment wdechu, akcent i wybrzmienie z mimiką. Usuń powtórzony akcent lub wymień wykonanie, jeśli odbiorca rozpoznaje inną emocję. | B-258 | ☐ OK ☐ FAIL |
| A-31 | Po każdym cięciu zestaw wszystkie efekty, ich początki i pogłosy z widoczną akcją lub uzasadnionym źródłem poza kadrem. | Odsłuchaj osobne ścieżki i miks po obu stronach cięcia. Usuń osierocony efekt z wybrzmieniem, zachowaj atmosferę i muzykę. | B-259 | ☐ OK ☐ FAIL |
| A-32 | Sprawdź ciągłość oddechu i obwiedni po połączeniu próbek oraz głośność względem sąsiednich wypowiedzi. | Porównaj solo i miks w słuchawkach. Usuń sztuczne luki, trzaski, pętle i zbyt długi ogon. Skontroluj oba kanały i poziomy po kodowaniu. | B-260 | ☐ OK ☐ FAIL |
| T-11 | Obejrzyj sekwencję w normalnym tempie. Dla każdego cięcia nazwij nową informację i potwierdź czas na jej odczyt. | Zapisz długości planów. Scal zbędne przebitki lub wydłuż plan w istniejącym oknie. Przy zmianie długości przelicz muzykę, efekty i dialogi. | B-261 | ☐ OK ☐ FAIL |
| T-12 | Porównaj ostatnią fazę gestu przed cięciem i pierwszą po nim, z uwzględnieniem zmiany osi i skali. | Dołącz parę klatek i fragment w ruchu. Dopasuj kierunek, prędkość, punkty podparcia i stan otoczenia. Przesuń cięcie lub odbuduj brakujący gest. | B-262 | ☐ OK ☐ FAIL |
| T-13 | Przed montażem sprawdź SHA bazy i listę przyjętych poprawek. Po eksporcie porównaj zakres zmian z planem. | Porównaj klatki, próbki, czas i synchronizację poza edycją. Przy ponownym kodowaniu udokumentuj różnice. Cofnij niezamierzoną zmianę i sprawdź cały eksport. | B-263 | ☐ OK ☐ FAIL |
| T-14 | Otwórz dostarczony plik z miejsca docelowego, sprawdź wersję, rozmiar, dekodowanie obrazu i audio oraz zgodność SHA z oceną. | Zastąp niedziałający link, sprawdź odczyt ponownie. Oddziel wynik fragmentu, całej sceny, publikacji i odbioru zewnętrznego. Bez dowodu nie zamykaj etapu. | B-264 | ☐ OK ☐ FAIL |

### Pozostałe warunki odbioru


- [ ] Arkusz klatek co 0,8 s + ostatnia klatka: postacie widoczne, naszywka z dinozaurem (przód i tył) obecna
- [ ] Tło i szyldy zgodne z referencją miejsca (bez nowych budynków)
- [ ] Cięcia: nowy kąt, nie ten sam punkt widzenia
- [ ] Usta vs głos zmierzone na zbliżeniach ust, nie na całej twarzy
- [ ] Tylko to, co właściciel wskazał, zostało zmienione; reszta bez zmian (porównaj `git show --stat`)
- [ ] ECHO dopisane, commit i push, plik wysłany, podany koszt

## 8. Zmiana procesu: najpierw wideo, potem audio (decyzja właściciela, 2026-12-05)
Cytat: „W kolejnych scenach będziemy generować najpierw wideo, a potem audio, żeby tak nie robić [przyspieszać dialogów]. Być może użyjemy tego Eleven Labs leap.”
- Dotychczas (sceny 0–1): audio zaakceptowane → wideo → audio dopasowane do ruchu ust (`atempo` do 1,3×, linie przyspieszone). To powodowało przyspieszone dialogi.
- Od sceny 3 (i scena 2 po potwierdzeniu): (1) rozpiska ujęć i opis działań BEZ narzucania czasów kwestii, (2) generowanie wideo, (3) pomiar ruchu ust na zbliżeniach, (4) nagranie kwestii w ElevenLabs tak, żeby trafiały w usta (długość kwestii dopasowana do czasu mowy w wideo), (5) montaż.
- „ElevenLabs leap” — nazwa narzędzia podana przez właściciela, do potwierdzenia i sprawdzenia (zakres, cena, polski) przed użyciem; nie zakładamy, co robi.

## 9. Okna mowy: ruch ust ma trwać dokładnie tyle, co kwestia (decyzja właściciela, ECHO-100)
Cytat: „ruch warg trwał dokładnie tyle, ile trwają dialogi, żeby nie trzeba było przyspieszać dźwięku albo dźwięk nie wychodził poza ruszanie lub też ruch nie był dłuższy niż sam dźwięk”.
- W prompcie KAŻDEJ kwestii podajemy okno mowy (czas lokalny od początku klipu, z dokładnością do 0,01 s) = faktyczny czas trwania nagrania z `SCENAN_audio_FINAL.json`. Poza oknem usta są zamknięte i nieruchome. Słuchacz ma zamknięte usta.
- Dopisek w prompcie: kwestia ma być wypowiedziana spokojnie tak, żeby wypełniła okno dokładnie (ani krócej, ani dłużej).
- Granice klipów układamy tak, żeby kwestia nie zaczynała się w pierwszej klatce klipu (zapas ok. 0,5–1 s). Czasy klipu muszą być całkowite (4–30 s, wymóg generatora).
- Referencja głosu: jako Audio 1/2 podajemy rzeczywiste nagrania danych postaci z ElevenLabs (`media/scenaN/ref_audio/`), nie próbki przypadkowe.
- Po wygenerowaniu: zmierz początek i koniec ruchu ust (zbliżenia ust, krok 0,1 s) i porównaj z oknem. Dopuszczalne przesunięcie startu linii (bez zmiany tempa) do ok. 0,2 s; tempo 1,0–1,05. Większa różnica = decyzja z właścicielem, nie cichy `atempo`.
- Hipoteza do sprawdzenia na pierwszym klipie z dialogiem sceny 2: czy Seedance trzyma okna co do 0,2 s. Wynik dopisać tutaj.

## 10. Lekcje z poprawek końcówki sceny 1 (2026-12-05)
- Niechciany element w obrazie referencyjnym (np. murek w widoku miejsca) pojawia się w wideo, nawet gdy prompt każe go pominąć. Najpierw popraw REFERENCJĘ: obraz z Seedream na bazie istniejącego zdjęcia z poleceniem usunięcia elementu (ok. 0,04 USD), sprawdź go, dopiero potem wideo. Instrukcja słowna „bez murka” nie wystarcza.
- Kontynuacja od klatki (`first_frame`) dziedziczy błąd z klatki — nie naprawia go. Jeśli błąd jest od pierwszej sekundy, trzeba przerobić cały klip.
- Jeśli właściciel mówi „tu nie można oszczędzać”, zlecamy cały klip od nowa, nie łatamy fragmentu.
- Dwa klipy z jednym cięciem można zastąpić jednym ujęciem (K07+K08), gdy cięcie jest widoczne jako skok.
- Tramwaj musi jechać KOŁAMI PO SZYNACH. Jeśli szyny w referencji biegną ukośnie, a tramwaj w wideo jedzie poziomo, koła lądują na bruku — sam opis w prompcie tego nie naprawi. Rozwiązanie (K01, ECHO-101): poprawić referencję tak, by był jeden wyraźny tor równoległy do kierunku jazdy (`M01_NOWY_SWIAT_SZYNY_POZIOME_widok_N.jpg`), i w prompcie opisać kierunek jazdy zgodny z torem. Przed wysłaniem sprawdzić powiększenie kół (wycinek dołu kadru).
- Zachowanie ludzi ma być naturalne: przy przejeździe tramwaju czekają, aż tył tramwaju ich minie, i od razu przechodzą — nie stoją bez celu do końca i nie ruszają, zanim tramwaj ich minie. W prompcie podać sekundę, w której tył pojazdu mija postacie, i to, że ruszają dokładnie wtedy.

## 11. Ruch kamery i różnorodność kadrów (polecenie właściciela, 2026-12-05)
- Właściciel: „Staraj się też manewrować kadrem, odległością, przybliżeniami [...] w innych scenach w całym filmie. Żeby to nie było suche i jednostronne.”
- Każda scena od sceny 2: mieszać plany (ogólny, średni, zbliżenie, detal), kąty (z dołu, z góry, przez ramię) i ruch (najazd, odjazd, jazda boczna, podążanie). Nie więcej niż dwa kolejne ujęcia z tego samego planu i kąta.
- Każde ujęcie generujemy osobno i pokazujemy właścicielowi osobno; scalamy dopiero po akceptacji wszystkich, poprawiamy tylko wskazane ujęcie.

## 12. Karta ujęcia — obowiązkowa dla KAŻDEGO ujęcia (polecenie właściciela, 2026-12-05)
Cytat: „każde ujęcie musi mieć swój referencyjny opis”. Przed wygenerowaniem każde ujęcie ma w pliku `KARTY_UJEC_sceny_N.md` wiersz z polami:
1. **Czas w scenie** i czas lokalny (granice na pełnych sekundach generatora, 4–30 s; nadmiar przycinamy w montażu).
2. **Plan, kąt, ruch kamery** (§11) — inny niż w poprzednim ujęciu.
3. **Referencja miejsca = widok z właściwej strony** (`_widok_N/E/S/W`), nie zawsze `glowny`. Najpierw sprawdzić, czy na obrazie NIE MA elementów, których nie chcemy w wideo (murek, ukośne szyny). Jeśli są — najpierw poprawić obraz (Seedream, ok. 0,04 USD), potem wideo.
4. **Referencje postaci** (główny + widok 3/4 zgodny z kierunkiem patrzenia) i **głosy** tylko osób mówiących w ujęciu.
5. **Akcja z sekundami** i **okna mowy** co do 0,01 s (§9); naturalne zachowanie ludzi (np. ruszają, gdy tylko tramwaj ich minie).
6. **Czego nie może być** (zdania-strażnicy: „does NOT …”) — z listy błędów poniżej, jeśli dotyczą.
7. **Stan ostatniej klatki** (kto jest w kadrze, gdzie stoi) — żeby kolejne ujęcie się kleiło i nikt nie znikał.
8. **Ciągłość**: strój, rekwizyty (dinozaur przód i tył, żółta teczka bez napisu), kolor mapy, pora dnia.
9. Długość generowania i koszt.

### Rejestr błędów scen 0–1 i zastosowanych rozwiązań (do przejrzenia przy każdej nowej scenie)
| Błąd | Przyczyna | Rozwiązanie | Gdzie |
|---|---|---|---|
| Murek „wyrasta” za tramwajem | murek był na obrazie referencyjnym | nowa referencja bez murka, całe ujęcie od nowa | ECHO-100 |
| Tramwaj jedzie obok szyn / koła na bruku | szyny na referencji ukośne, tramwaj poziomo | referencja z jednym torem równoległym do kierunku jazdy + opis kierunku; sprawdzić powiększenie kół | ECHO-101 |
| Tramwaj skręca przez budynki | brak toru na wprost w kadrze | widok z toru na wprost, „does NOT turn” | ECHO-098 |
| Postacie znikają w ostatniej klatce / za murkiem | brak warunku widoczności i strony murku | „visible head to feet in every frame, until the last frame”, strona murku | ECHO-096 |
| Cięcie wygląda jak urwana klatka | ten sam punkt widzenia | inny kąt (widok z innej strony), albo jedno ujęcie zamiast dwóch | ECHO-097, 099 |
| Inne kamienice po usunięciu referencji | model wymyśla tło | nigdy nie usuwać referencji miejsca, zmieniać widok | ECHO-097 |
| Dinozaur pojawia się na plecach znikąd | brak naszywki z tyłu w poprzednich klipach | naszywka z przodu i z tyłu w każdym prompcie | ECHO-089, 090 |
| Michał wskazuje dinozaura (sztuczne) | prompt | „does not point” | ECHO-089 |
| Głos nie trafia w usta, poprawki po kilka razy | pomiar ruchu całej twarzy | pomiar tylko na zbliżeniu ust, krok 0,1 s | ECHO-094 |
| Przyspieszone dialogi | audio przed wideo | wideo najpierw, okna mowy w prompcie | ECHO-099, 100 |
| Kontynuacja od klatki powiela błąd | `first_frame` dziedziczy klatkę | przerobić cały klip | ECHO-100 |
| Ludzie stoją bez celu albo ruszają za wcześnie | brak opisu naturalnego zachowania | podać sekundę zdarzenia i reakcję „od razu, gdy …” | ECHO-101 |
| Zadania nie da się anulować | API anuluje tylko kolejkę | nie zlecać `--all`, zanim plan jest zatwierdzony; zlecać po jednym ujęciu | ECHO-101 |
| Odwrotne zrozumienie uwagi właściciela | dwuznaczne zdanie | przed płatnym generowaniem jednym zdaniem napisać, co zmieniam | ECHO-101 |

## 13. Nazwy plików do oglądania i testów (polecenie właściciela, 2026-12-05)
Cytat: „najpierw scena, potem E01, potem […] ADAM […] chcę, żeby się układały chronologicznie […] scena zerowa jest sceną zero”.
- Wzór (poprawiony przez właściciela, żeby całe odcinki układały się po kolei): `E<EE>_SCENA<NN>_<TYTUŁ_ODCINKA>_<Tytuł_sceny>.mp4`, numer sceny dwucyfrowy od `00` (czołówka), np. `E01_SCENA00_ADAM_Czolowka.mp4`. Złożenie kilku scen: `E01_SCENA00-01_ADAM_<Tytuł>.mp4`.
- Pliki do pokazywania i testów trafiają do `media/E01_ADAM_do_testow/` (kopie gotowych wersji). Pliki robocze w `media/scenaN/` zostają bez zmian.
- Tytuły E01: SCENA00 Czołówka; SCENA01 Nowy Świat — Michał i Karolina; SCENA02 Centrum dyspozytorskie PSE — Normalna środa.

### Dodatki do rejestru po przeglądzie sceny 02 (ECHO-103)
| Błąd / ryzyko | Rozwiązanie |
|---|---|
| Na referencji miejsca treść z innego kraju (mapa Japonii na telebimie PSE) | przy każdej referencji sprawdzić mapy, flagi, napisy, tablice: muszą pasować do miejsca akcji; poprawić obraz przed wideo |
| Strony bohaterów zmieniają się między ujęciami | ustalić oś akcji dla sceny (kto z lewej, kto z prawej) i wpisać do KAŻDEGO promptu |
| Błędne przypisanie głosu do osoby | w każdym ujęciu jawnie „X (voice of Audio n)”; osoba mówiąca pierwsza = Image 1 |
| Kwestia tuż po starcie klipu | 1 s zapasu na początku klipu, okna mowy +1 s, zapas wycinany w montażu |
| Opis stroju niezgodny z obrazem referencyjnym | opis stroju przepisać z obrazu referencyjnego, nie ze scenariusza |
| Rekwizyty znikają/pojawiają się | w karcie ujęcia stan rekwizytów na początku i końcu (plecak, kubek, tablet, teczka, raport) |
| Efekt dźwiękowy przed ruchem po zmianie podziału na ujęcia | po montażu przesunąć efekty do klatek (bez zmiany tempa) |
| Rekwizyt z akcji nie ma go na widoku miejsca (szafa) | wybrać widok, na którym rekwizyt jest |
| Specyfikacja poprawiana ręcznie w JSON | specyfikację budować skryptem z kart ujęć (`media/scenaN/zbuduj_spec_scenaN.py`) |
| Elementy scenografii nie przemyślane przed generowaniem (drzwi, szafa, krzesło, rekwizyty w rękach) — generator sam „dopowiada” akcję, każda niespodzianka to płatna powtórka (S2-A trzy razy) | PRZED każdym płatnym ujęciem rozpisać SCENOGRAFIĘ SEKUNDA PO SEKUNDZIE: (1) stan początkowy — gdzie kto stoi, co trzyma w której ręce, czy drzwi/szafa są zamknięte, gdzie krzesło; (2) każdy ruch z czasem od-do i ręką, którą jest wykonywany (otwiera / przechodzi / zamyka, siada, odkłada); (3) stan końcowy = stan początkowy następnego ujęcia (ciągłość rekwizytów); (4) tempo chodu („spokojnie, nie biegnie”); (5) lista „NIGDY” w prompcie: żadne inne drzwi się nie otwierają, nikt nie wchodzi/wychodzi poza opisanym, rekwizyty nie znikają; (6) przy wyjściu postaci napisać, DOKĄD idzie (np. „w głąb sali, NIE przez drzwi”). Ten przegląd robić dla CAŁEJ sceny przed pierwszym ujęciem, nie dopiero po błędzie |
| Mowa z zapasem 1 s i tak weszła ok. 1,0 s za późno (S2-C: okno 1,20, usta od 2,2), gdy na początku klipu jest dużo akcji (kawa, siadanie, plecak) | przed generowaniem: akcje fizyczne kończyć PRZED oknem mowy albo przesunąć okno o tyle, ile trwa akcja; po generacji zawsze mierzyć usta i przesuwać plik audio (bez kosztów); dalsze audio sceny przesuwa się o tyle samo |
| Okno mowy liczone z długości pliku MP3 (z ciszą na początku i końcu), a nie z mowy netto (S2-D: okno 1,31 s, mowa 0,66 s) — generator rusza ustami dłużej niż trwa kwestia | okno ust w prompcie = MOWA NETTO z `docs/produkcja/audio/E01_czasy_realne.json` (mowa_od_s–mowa_do_s), nie długość pliku; przy krótkich kwestiach dopisać „one short line, mouth moves only about X s” |
| Plik po miksie bez ścieżki dźwiękowej (S2-D: złożony filtr zapętlania tła nie dał audio, ffmpeg nie zgłosił błędu) — właściciel dostał podgląd z ciszą | po KAŻDYM miksie przed wysłaniem: `ffprobe` musi pokazać strumień audio, a `volumedetect` na każdym ujęciu w podglądzie — poziom > -60 dB; tło zapętlać przez `-stream_loop`, nie przez sklejanie filtrów |
| Tło biura ze stałym szumem (wentylatory/„nie wiadomo co”) i sztuczny pogłos na głosie — właściciel: „szum”, „głos z pudełka” | tło: w prompcie ElevenLabs jawnie „no hum, no fan, no air conditioning, no hiss, no white noise”, „space between sounds almost silent”; sprawdzić `silencedetect=-65dB`: tło musi mieć przerwy ciszy (nie może stale szumieć). Głos: czysty z ElevenLabs, BEZ dodawanego pogłosu/efektów; jeśli nagranie brzmi „z pudełka” — nagrać od nowa tym samym głosem |
| Przejście z planu ogólnego do bliskiego w jednym klipie (S2-H: idzie przez salę → szafa z bliska) — generator zrobił przenikanie, a szafa „pojawiła się” już otwarta; zakazane „No cut” nie wystarczyło | jeden klip = jedna przestrzeń i jeden plan: jeśli akcja przy szafie/drzwiach jest ważna, ZACZĄĆ klip już przy szafie (szafa zamknięta w pierwszej klatce), a dojście nagrać osobnym ujęciem; nie łączyć „dojścia z daleka” i „detalu akcji” w jednym klipie |
| Tło z ElevenLabs zawsze ma buczenie w niskim paśmie, nawet gdy prompt go zabrania (S2: 4 próby, pasmo < 200 Hz tak głośne jak biuro) | każde tło przed użyciem: zmierzyć `lowpass=200` vs `highpass=200` (volumedetect); jeśli niskie pasmo nie jest ≥ 15 dB ciszej — filtr `highpass=250` ×2 + `afftdn=nf=-60` + `lowpass=12000`; efekty z filtrem 120 Hz |
| Ujęcie „zza ramienia” postaci (S2-I: over Tomek's shoulder) — generator zrobił z ramienia DRUGIEGO mężczyznę podobnego do Tomka; w kadrze dwóch Tomków | nie używać ujęć zza ramienia / z ramieniem na pierwszym planie; zamiast tego dwójka z boku. W prompcie zawsze: „EXACTLY TWO people in the foreground, each appears ONCE, nobody close to the camera, no shoulder or head in the foreground” |
| Postać idzie „między biurkami” bez wyznaczonej drogi (S2-L) — generator przeprowadził ją PRZEZ biurko i krzesło na pierwszym planie | w scenografii wyznaczyć drogę: „szerokie puste przejście”, „obchodzi koniec rzędu”, „odsuwa krzesło ręką, potem siada”; w prompcie zasada fizyczna: „desks and chairs are solid, her body never passes through or overlaps furniture”; po generacji sprawdzić klatki co 0,25 s z wycinkiem na nogi |
| Poprawka „droga przez przejście” sama w prompcie nie wystarczyła (S2-L v2): przy ruchomej kamerze generator i tak przeprowadził Martę przez DWA biurka (0,5–1,0 s i 3,0–3,75 s), a start postaci wziął ze środka sali, nie od strony drzwi, gdzie toczyła się rozmowa (I/J). Moja kontrola oglądała tylko 2,5–6,5 s na pomniejszonych klatkach i przepuściła błąd | (1) GEOGRAFIA: początek ruchu postaci = miejsce, gdzie była w poprzednim ujęciu (wejście z tej strony kadru, od drzwi/miejsca rozmowy); koniec = miejsce z ujęć wcześniejszych/późniejszych (to samo krzesło). (2) Przy przejściu postaci przez umeblowaną salę: kamera STATYCZNA, krótka droga po wolnej podłodze; najlepiej tryb klatka startowa + końcowa (pierwsza i ostatnia klatka podane obrazem), żeby generator nie wymyślał układu sali. (3) KONTROLA po generacji: CAŁY klip od 0 s, pełna rozdzielczość, co 0,25 s; dla każdej klatki sprawdzić, czy stopy stoją na widocznej podłodze i czy sylwetka nie nachodzi na zarys biurka/krzesła; dopiero potem wysyłać właścicielowi |
| Drzwi ze scenariusza opisane w prompcie jako „wchodzi przez drzwi” (S2-A): generator pokazał przejście, bez otwierania i zamykania, a dźwięk drzwi nie miał na co trafić | gdy scenariusz ma drzwi: w prompcie JAWNIE „drzwi zamknięte na starcie → w X s otwiera (czym: ręką/łokciem) → przechodzi → w Y s zamyka za sobą, zamknięte do Z s”; po generacji odczytać z klatek moment otwarcia i zamknięcia i dopiero na nie nałożyć dwa osobne dźwięki (otwarcie, zamknięcie). Tempo chodu w prompcie (np. „powoli, nie biegnie”) i dźwięk kroków tylko, gdy pasuje do tempa |
| Ujęcie z kwestią bez zapasu (S2-B, okno 0,50–3,97 s): generator zaczął ruch ust 1,4 s później (1,9–4,7 s) | KAŻDE ujęcie z mową ma 1 s zapasu, także gdy kwestia jest od razu po cięciu; jeśli już się stało: nie generować ponownie, przesunąć plik audio do zmierzonego ruchu ust (pomiar wycinków ust co 0,1 s) i przesunąć dalsze audio sceny |

## 14. Rozpisanie sekunda po sekundzie — obowiązkowe dla każdej sekwencji (polecenie właściciela, 2026-12-06)
Cytat: „tak dokładnie musisz opisywać wszystkie sceny na podstawie obecnych błędów […] sekundę po sekundzie, co się ma dziać, co ktoś ma robić, jak ma otwierać, jak ma przechodzić, skąd ma wchodzić”.
Wzór: `docs/produkcja/wideo/KARTY_UJEC_P1.md`. Każda sekwencja dostaje plik `KARTY_UJEC_<sekwencja>.md` PRZED jakimkolwiek generowaniem, z sekcjami:
0. Zmiany względem planu UJnn i błąd z rejestru, który je wymusza (ramię na pierwszym planie, zmiana planu w klipie, ruch kamery przy chodzeniu między meblami, drzwi bez otwarcia/zamknięcia, za dużo akcji przed mową).
1. Geografia miejsca z obrazów referencyjnych: gdzie drzwi (w którą stronę się otwierają, gdzie klamka), okna, meble, wolne drogi; oś akcji (kto z lewej, kto z prawej).
2. Postacie: strój przepisany z obrazów referencyjnych; rekwizyty spoza referencji opisane w każdym prompcie.
3. Tabela ciągłości rekwizytów i drzwi: stan na początku i końcu KAŻDEGO ujęcia (która ręka, gdzie leży).
4. Karta każdego ujęcia: kadr i kamera (statyczna, gdy ktoś chodzi między meblami), START, sekunda po sekundzie (kto, co, którą ręką, skąd–dokąd, po jakiej wolnej podłodze), okna ust z mowy netto (ruch kończy się przed oknem), dźwięki do nałożenia na zmierzone klatki, KONIEC = START następnego, lista NIGDY.
5. Tanie przygotowanie (poprawa referencji, klatki do trybu klatek) z kosztem, do akceptacji.
6. Długości i koszt.
7. Lista kontrolna po generacji (cały klip co 0,25 s, stopy, liczba osób, drzwi, usta, rekwizyty, audio).

## 15. Scena 4 — zdublowane części ciała (zgłoszenie właściciela, 2026-12-06)
| Błąd | Zasada |
|---|---|
| S4-UJ5-08 v1 (tryb referencji, kadr „przez łóżko”): pacjent ma DWIE głowy — jedną na poduszce, drugą do góry nogami na pierwszym planie przy kamerze, przy jednym tułowiu. Przeoczone w mojej kontroli (opisałem to jako „głowa do góry nogami przy kamerze”) — wyłapał właściciel. | Kontrola KAŻDEGO klipu: dla każdej osoby policzyć głowy, ręce, dłonie i nogi w pełnej klatce (nie w miniaturce) na początku, w środku i na końcu klipu; dziwny element ciała przy krawędzi kadru = podejrzenie duplikatu, nie „inny kąt”. Leżąca postać: w prompcie „he has exactly ONE head, on the pillow at the far end of the bed”; kadr przez łóżko tylko w TRYBIE KLATEK (klatka z Seedream sprawdzona przed wideo). |

## 16. Plansza przed klipem (decyzja właściciela, 2026-12-06)
| Błąd | Zasada |
|---|---|
| Scena 4: klipy odrzucone za inscenizację (postacie oddalają się w trakcie rozmowy, stoją za daleko, idą „ze ściany” przy perspektywicznym widoku korytarza) — ok. 2,1 USD | Przed każdym ujęciem jedna plansza Seedream: kadry co 1 s, podpis akcji pod każdym; akceptacja właściciela → klatka startowa → klip. Ujęcia z ruchem w poprzek korytarza: widok ściśle z boku, ściana równoległa do kadru, wszyscy na środku korytarza, stopy na jednej linii podłogi. |

## §17. Łańcuch „ostatnia klatka → pierwsza klatka” kumuluje szum
Każde przejście (wyjęcie ostatniej klatki z klipu 480p i podanie jej jako first_frame) dokłada kolorowy szum
(fioletowo-zielone plamy na gładkich ścianach). W scenie 4 po 5 ogniwach (UJ5-09→14) obraz był wyraźnie zniszczony,
a kamera zaczęła dryfować. Zasada: łańcuch najwyżej 2–3 ogniwa; potem nowy start z CZYSTEJ klatki (pierwotna klatka
zaakceptowana lub ostatnia klatka najwcześniejszego klipu), z tymi samymi pozycjami osób. Filtry odszumiające
(hqdn3d, nlmeans) nie usuwają plam bez rozmycia konturów. Porównanie: `media/scena4/plansze/ciaglosc/S4_narastanie_szumu_09_11_13_14.jpg`.

## §18. Drzwi na zawiasach — kręcić na wprost, nie wzdłuż ściany

Lekcja z UJ5-15 (scena 4): gdy kamera patrzy na drzwi z boku, prawie wzdłuż ściany, Seedance i Seedream nie umieją pokazać obrotu skrzydła na zawiasie. Odwracają zawias, przerzucają klamkę na drugą krawędź albo przesuwają skrzydło jak w drzwiach przesuwnych. Opis słowny ani klatka docelowa tego nie naprawiły (pięć prób wideo, dwie klatki).

Zasada:
- otwieranie i zamykanie drzwi kręcimy osobnym ujęciem z kamery na wprost drzwi;
- najpierw plansza w Seedream z zamkniętymi drzwiami, z widocznymi zawiasami po jednej stronie i klamką po drugiej;
- w opisie: „swing door on hinges, NOT a sliding door, rotates around the vertical line of its hinge edge”;
- w ujęciu bocznym kończymy na ręce na klamce i tniemy na ujęcie na wprost.

Uzupełnienie §18 (uwagi właściciela do UJ5-16 v2, pozostawione bez poprawki):
- chwyt klamki: dłoń obejmuje dźwignię od góry, palce na dźwigni, kciuk po stronie drzwi; nie „podpieramy” klamki od spodu ani bokiem dłoni;
- przy zamykaniu za sobą postać jest już po drugiej stronie drzwi i trzyma klamkę ZEWNĘTRZNĄ (od strony korytarza); klamki wewnętrznej (od strony kamery) wtedy nie dotyka. W opisie: "from the corridor side she grips the OUTER lever (on the corridor face of the door); her hand never touches the room-side lever".
- ręka do otwierania i zamykania zgodna z ruchem: klamka po prawej, otwiera lewą, po przejściu odwraca się i zamyka prawą.

## §19. Otwieranie drzwi — pełny opis i lista zakazów (polecenie właściciela, ECHO-137)

Zgłoszenie właściciela do UJ3-06/07: drzwi „przenikają się, bardzo dziwacznie się otwierają”, „są kolejne drzwi z tyłu otwarte do środka”, „po otwarciu kadr i szerokość drzwi się rozsuwają … jakby podwójne drzwi”. Polecenie: przy KAŻDYM otwieraniu drzwi wypisać WSZYSTKO — kierunek, zawias, rękę, sposób obrotu, wygląd w każdej fazie — i DOPISAĆ ZAKAZY.

Każdy prompt z otwieraniem lub zamykaniem drzwi zawiera blok z `drzwi_blok()` (`media/blokP1/zbuduj_spec_P1.py`):
1. **Geometria (stała przez cały klip):** jedno skrzydło, jedna klamka, jedna ościeżnica; zawiasy po stronie X kadru, klamka po stronie Y; otwór drzwiowy ma STAŁĄ szerokość i położenie; kamera nie rusza się.
2. **Kierunek:** do środka pokoju (od kamery) albo do kamery — jedno, zapisane słowami.
3. **Ruch:** sztywne skrzydło OBRACA SIĘ wokół pionowej osi na krawędzi z zawiasami; najpierw od strony klamki otwiera się wąska szczelina, która rośnie; widoczna szerokość skrzydła MALEJE (skrót perspektywiczny), aż skrzydło jest prawie bokiem przy ścianie po stronie zawiasów.
4. **Ręka:** która ręka, na której klamce (wewnętrznej/zewnętrznej), chwyt od góry; druga ręka — co trzyma.
5. **Czas:** klamka w dół X–Y s, obrót Y–Z s, zatrzymanie w Z s.
6. **ZAKAZY (zawsze w całości):** nie przesuwa się na bok (nie przesuwne), nie składa się, nie dzieli na dwa skrzydła; brak drugich drzwi, drugiego skrzydła, drugiej klamki ani drugiej ościeżnicy gdziekolwiek w kadrze; otwór nie poszerza się i nie podwaja; ościeżnica i ściana się nie ruszają; skrzydło nie przenika przez ścianę, ościeżnicę ani osobę, nie jest przezroczyste, nie znika i nie pojawia się; zawias nie zmienia strony; klamka nie zmienia strony ani nie przeskakuje; kadr nie rozszerza się.
7. **Klatka końcowa (Seedream):** skrzydło otwarte ok. 80–90°, widziane prawie bokiem jako WĄSKI pas przy ościeżnicy po stronie zawiasów — nie szeroki panel w świetle drzwi (to wygląda jak drugie drzwi).
8. **Kontrola po generacji:** cały ruch drzwi co 0,1 s; szerokość otworu zmierzona na pierwszej i ostatniej klatce (musi być ta sama).

## §20. Dopisek PROCES-013 (2026-12-07) — błędy scen 5–6, wstawki T−10, miksu i części

Ślad zmian: dopisek tematu ZERO-E01-PROCES-013 (polecenie właściciela w pauzie ECHO-201); wcześniejsze sekcje bez zmian.
Pełne wpisy: `docs/produkcja/REJESTR_BLEDOW_E01.md` B-194…B-226; punkty kontrolne: `docs/produkcja/CHECKLISTY_KONTROLI_E01.md` sekcje 5b–5h.

- **Przed nagraniem wideo:** okna ust, długości klipów i momenty gestów z pliku audio, który faktycznie wchodzi do miksu (−35 dBFS, ≥ 3 ramki 10 ms), |Δ| ≤ 40 ms; klip ≥ wycinek + 1 s; plik kwestii z właściwym głosem (indeks.json) (B-197, B-198, B-199, B-217).
- **Wideo:** zwolnienie obrazu tylko interpolacją; brak ust otwartych bez dźwięku ≥ 0,4 s; |Δ start| ≤ 0,15 s; brak ukłonów (Polska) (B-193…B-196).
- **Audio:** mowa −20,5 LUFS ±1 na odcinkach mowy; muzyka względem pliku −18,8 / −23,2 / −18,8 dB (±0,5), rampy 0,5 s od faktycznego początku dźwięku, dla dżingla ok. 20 ms; tło (z klawiaturą) ≥ 27 LU pod mową; TP ≤ −1 dBTP po każdym kodowaniu; bez limitera; najpierw biblioteka muzyki (B-200…B-206, B-218).
- **Wymowa:** skróty zapisane fonetycznie w polu do wklejenia (WHO = „wu-ha-o”), lista skrótów E01 w checkliście WY-02, odsłuch fragmentu przez właściciela (B-207).
- **Montaż:** odpowiedź ≤ 1 s; NIE skracamy ujęć bez dialogu bez polecenia; cięcie przed niechcianym ruchem; pasek tylko gdzie decyzja; wyciszenie końca po ostatnim efekcie; audio = obraz ±1 ms; ciągłe pts źródeł; napisy ekranów z listy scenariusza (B-208…B-217).
- **Dostarczenie:** części ok. 4 min na granicy scen, pełna jakość (bez limitu 25 MB; SSIM ≥ 0,999), ≤ 90 MB, nowe pliki i plansze jako `_vN`, wersje obowiązujące wg ostatniego ECHO (B-224…B-226).
- **Wyjątki (runda 2 PROCES-013, nie zgłaszać jako błąd):** muzyka sceny 1 celowo cicha pod szeptem, czołówka sc. 0 bez zmian (ECHO-199; A-27); uśmiech prezenterki T−10 UJ6-02 zostaje (Q31 = A, ECHO-193/196; KK-04).
- **Zakres płatnych generacji (ECHO-201, 202; PR-06):** zdjęcia tylko przez API GPT po odnowieniu limitu; audio dozwolone po zakończeniu tematów PROCES-013 i UJECIA-014; wideo i grafika wstrzymane do odwołania.

<a id="sc7-qc"></a>
## §21. Scena 7 · kontrola ruchu, ciągłości i napraw · 14 grudnia 2026

Otwórz ostatni zaakceptowany obraz, cały klip i oba sąsiednie ujęcia. Obejrzyj z dźwiękiem w normalnym tempie, następnie klatka po klatce przez zmianę i oba cięcia. Porównaj także eksport docelowy. Pierwsza i ostatnia klatka nie ujawnią zniknięcia w środku.

| Przykład | Jak wykryć i naprawić | Warunek odbioru |
|---|---|---|
| UJ8-24, 01:53,25–01:57,25 · wzrost Wery naprawiony w v15 | Po wyrównaniu tła śledź czubek głowy względem lodówki oraz stopy, barki i blat. Odstęp wzrósł z ok. 8 do 22 px w 480p. W v15 od lokalnej klatki 42 wykorzystano w masce wolniejszy, odwrócony ruch mieszania z początku. | Sprawdź wszystkie 96 klatek. Bez rozciągania postaci, przesuwania stóp, cofania pary i zasłaniania Agi. Nie przenoś wartości pikseli na inne rozdzielczości. Osobno oceń przeskok garnka na wejściu i łyżki na wyjściu. |
| UJ8-27 → 28 → 29 · „Jutro park” | W starym UJ8-28 brakuje Wery przez 3156–3323 włącznie przy 24 kl./s od zera. Zachowaj ruch ojca i Agi. Dopasuj ruchomą warstwę Wery do kuchni albo dograj z potwierdzonego kadru 3155 z trzema postaciami. | Wera widoczna przy kuchence i kontynuuje gotowanie przez 168 klatek. Sprawdź rękę, łyżkę, garnek, pokrywkę, parę, front piekarnika, światło, krawędzie maski i ciągłość ruchu na obu cięciach. Statyczna wklejka nie wystarcza. |
| UJ8-16 i 18 · układ laboratorium | Wyklucz błędny plan z biurkiem przy drzwiach także z referencji. Sprawdź rewers względem rzutu, ruch kartek i moment wyjścia Wery. | Po wyjściu brak Wery i jej cienia. Profesor patrzy na drzwi. Odjazd ze zdjęcia w v14 był podglądem, nie dowodem artykulacji. |

**Dialog.** Oznacz początek, pauzy i koniec każdej frazy na rzeczywistym miksie. Sprawdź aktywnego mówcę i milczących słuchaczy. Obejrzyj krótkie „Co?” Wery (44,05–44,42 s) klatka po klatce. U Dąbrowskiego sprawdź 31,63–33,06 s, oba krańce pytania 41,42–43,26 s, 47,25–48,13 s, domknięcie po 61,16 s oraz 75,30–78,51 s. W UJ8-28 rozdziel „Jutro park” i „Obiecuję”, zachowaj pauzę oraz śmiech Agi. Stałe przesunięcie koryguj zgodnie z planem miksu. Brak ruchu wymaga naprawy obrazu lub dogrywki. Twarz niewidoczna oznacza brak możliwości oceny ust.

**Po naprawie.** Porównaj zakres zmienionych klatek, czas, FPS i audio z bazą. Zapisz SHA-256 wejścia i wyniku, dawcę, maskę, metodę, ograniczenia i dowód przed/po. Ewaluator i osobny Final Control sprawdzają ten sam eksport. Podaj zakres werdyktu, otwarte uwagi, odbiór Wideo i publikację oddzielnie. Przy wadzie wróć do operatora z numerem klatki i warunkiem odbioru. Przed płatną dogrywką sprawdź zgodę, rezerwację, historię zadań i limit. Nie ponawiaj przy nieznanym wyniku.

**Próba UJ8-28.** Przy powiększeniu sprawdź, czy łyżka wchodzi do otwartego garnka. W wersji z pokrywką sama obecność Wery nie dowodzi gotowania. Odrzuć przenikanie przez pokrywkę. Dopasuj lokalnie otwarty garnek z sąsiedniego planu wraz z dłonią i cieniem. Jeżeli pokrywka pojawia się na następnym cięciu, pokaż jej założenie lub zachowaj otwarty garnek. Sprawdź kontakt w każdym obrocie. Przy zbyt wczesnym ruchu ust porównaj lokalne klatki z obiema frazami. Korygując czas obrazu zachowaj płynne podniesienie Agi i długość ujęcia. Nie przenoś błędu na ruch dziecka ani dźwięk.

**UJ8-16 · korekta wyboru referencji.** Rewers 17S odrzucony dla tej kwestii. Poprawna ściana nie wystarcza, jeśli pojawia się drewniane biurko zamiast szarego stanowiska albo nie widać ust. Użyj profilu z UJ8-15 KONIEC. Sprawdź szary metal blatu i tylnej listwy w ciepłym świetle lampy. Porównaj kartki i ręce przed cięciem i po nim. Przy „Jest późno” oraz „Jutro o ósmej mamy radę wydziału” oceń oddzielnie ruch warg i żuchwy, ich spoczynek w pauzie i po ostatniej sylabie. Sam obrót głowy ani ruch kamery nie zalicza wypowiedzi.

## §22. Synchronizacja mowy i dogrywki START/END · 14.12.2026

Obowiązuje przy tworzeniu i poprawianiu filmów ZERO. Przy błędzie mowy stosuj poniższą kolejność. Zakończ po pierwszej skutecznej naprawie. Odnotuj przyczynę pominięcia niewykonalnego kroku. Przed płatnym wywołaniem potwierdź dostęp, zakres i zgodę na koszt. Akceptacja procedury nie upoważnia do wydatków.

1. **Dopasuj dźwięk bez generowania.** Zmierz w miksie każdą frazę, pauzy i widoczną artykulację. Przesuń tylko głos mówcy o różnicę między środkiem czasu ruchu ust a środkiem czasu mowy. Przy nierównych długościach rozłóż różnicę po obu stronach. Chroń tempo, oddechy, sąsiednie kwestie, muzykę i efekty. Sprawdź początek, środek i ostatnią sylabę.
2. **Popraw usta lokalnie bez płatnego API.** Gdy brakuje ruchu, animuj wargi lub wykorzystaj zgodny materiał. Śledź twarz, dopasuj kształty do głosek, domknięcia i spoczynek w pauzach. Zachowaj zatwierdzony głos.
3. **BytePlus AI MediaKit Video Lip Sync.** Jeśli lokalna korekta nie wystarcza, sprawdź zgodność modelu z postacią i kątem twarzy. Wyślij tylko potrzebny fragment czasowy z jedną twarzą i czystym głosem. Wyceń czas wyniku. Samo kadrowanie twarzy nie obniża stawki za czas.
4. **Wkomponuj wynik w oryginał.** Przenieś tylko zatwierdzony obszar ust przez maskę śledzącą ruch. Przywróć oryginalny miks. Sprawdź krawędzie, migotanie, mimikę, tożsamość i brak zmian poza maską przed kompresją. Po eksporcie sprawdź też słuchacza i zgodność czasu.
5. **Dograj w Seedance tylko konieczny odcinek.** Dopiero gdy wcześniejsze metody nie wystarczą, przygotuj minimalną dogrywkę według reguły poniżej. Chroń zaakceptowane sąsiednie ujęcia.

### Obowiązkowa kontrola granic generacji

- [ ] Dla ciągłego ujęcia pobierz z zatwierdzonego montażu dokładne klatki bez retuszu. **START** to ostatnia prawidłowa klatka przed wstawką. **END** to pierwsza prawidłowa klatka po niej. Podaj je generatorowi odpowiednio jako pierwszą i ostatnią klatkę. Przy zastępowaniu klatek od A do B włącznie pobierz A−1 i B+1. Generuj tylko brakujący ruch między nimi.
- [ ] Zapisz wersję źródła, FPS, numery klatek, czasy i SHA-256 obu plików. Sprawdź osobno obie pary plik źródłowy ↔ wejście generatora. Niezgodność oznacza FAIL. Nie zastępuj klatki opisem ani podobnym obrazem. Jeśli model nie przyjmuje obu wymaganych klatek, wybierz zgodny tryb albo wstrzymaj tę dogrywkę.
- [ ] Przy generowaniu od początku, gdy kolejny fragment jeszcze nie istnieje, użyj zatwierdzonego END z karty, jeśli jest wymagany. Po odbiorze ostatnia dobra klatka staje się START następnej kontynuacji. Przy świadomej zmianie sceny lub widoku opisz wyjątek dla danej granicy. Nie wymuszaj płynnego przejścia przez zamierzone cięcie.
- [ ] W montażu pozostaw każdą klatkę graniczną tylko raz. Jeżeli wynik zawiera obie kotwice, zachowaj oryginały w sąsiednich klipach i wstaw wyłącznie środek o długości B−A+1 klatek. Sprawdź czas, FPS i synchronizację po eksporcie.
- [ ] Ewaluator i osobny Final Control sprawdzają oba połączenia klatka po klatce i w normalnym tempie z dźwiękiem. Porównaj pozycje i skalę postaci, gesty, wzrok, rekwizyty, perspektywę, światło, kierunek i prędkość ruchu kamery oraz postaci. Zapisz wynik wejścia i wyjścia oddzielnie. Skok, powtórzenie, zamrożenie lub rozjazd głosu blokuje odbiór. SHA wejść nie zastępuje kontroli zdekodowanego filmu.
