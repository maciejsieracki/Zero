---
name: zero-budowanie-filmow
description: Jak budować gotowe filmy (scena jako całość) w serialu ZERO (E01) z ujęć wideo i dźwięku: generacja ujęć, kontrola, montaż z dźwiękiem, eksport i pokazanie właścicielowi. Użyj, gdy: "zmontuj film", "scena jako całość", "generowanie wideo", "montaż z dźwiękiem", "eksport", "złóż scenę", "podgląd filmu".
---

# ZERO: budowanie filmów (ujęcia + dźwięk = jedna całość)

Skrót. Szczegóły w plikach. Karty i prompty: skill `zero-budowanie-scenariuszy`. Ocena klatek: skill `zero-weryfikacja-zdjec`.

## Synchronizacja mowy i dogrywki START/END · 14.12.2026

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

## MediaKit w postprodukcji ZERO · 14.12.2026

Najpierw wykonaj zwykły montaż i bezpłatną korektę lokalną. Jeśli nie dają wymaganego efektu, możesz użyć dodatkowych funkcji BytePlus AI MediaKit przed decyzją o dogrywce. Wybierz najmniejszy potrzebny zakres i zakończ po pierwszej skutecznej naprawie. Przy dialogach zachowaj kolejność z sekcji o synchronizacji.

| Problem | Narzędzie i kontrola wyniku |
|---|---|
| Głos złączony z tłem | Voice and Background Audio Separation. Sprawdź spółgłoski, oddechy, pogłos i zachowanie efektów po ponownym miksie. |
| Szarpanie ruchu | Frame Interpolation lub Video Smoothness Enhancement. Sprawdź dłonie, kontury, tempo i synchronizację. Nie interpoluj przez cięcie. |
| Zbędny obiekt lub artefakt | Precision Erasure lub Smart Erasure. Sprawdź maskę, odbicia, cienie i stabilność tła przez całe ujęcie. |
| Potrzeba oddzielenia postaci od tła | Video Matting. Sprawdź włosy, krawędzie, skalę i zasłanianie obiektów. |
| Niedostateczna jakość obrazu | Video Enhancement. Najpierw porównaj krótki test z oryginałem. Skaluj zaakceptowany materiał tylko przy zachowaniu twarzy, faktury i stylu. |
| Złożony montaż | Multi-track Editing do warstw, przejść, tempa, koloru, dźwięku i napisów. Sprawdź rytm, ekspozycję, głośność i ciągłość rekwizytów. |

Inne efekty dobieraj do konkretnej wady po sprawdzeniu dostępności i ograniczeń w aktualnej dokumentacji. Przed płatnym zadaniem sprawdź cennik, zatwierdzony zakres, limit kosztów i ponowień. Zgoda na metodę nie rozszerza budżetu. Chroń sekret MEDIAKIT, korzystaj z prywatnego przesyłania materiału.

Zachowaj oryginał. Zapisz zakres czasowy, powód użycia narzędzia, parametry, identyfikator zadania, koszt i wersję wyniku. Porównaj oryginał i wynik w ruchu z dźwiękiem oraz klatka po klatce na obu łączeniach. Sprawdź obszary chronione i przeprowadź niezależną ocenę oraz Final Control. Przy regresji wróć do ostatniej zatwierdzonej wersji.

## 0. Zasady nadrzędne
- **REGUŁA KONTYNUACJI (ECHO-385/387/388, obowiązek; bez tego nie generuj; blok: `autobot/BLOK_REGULA_KONTYNUACJI.md`, bramka w kodzie `media/E01_wspolne/bramka_kontynuacji.py`):** gdy scena i widok się nie zmieniają, nowy klip kontynuacyjny zaczyna się OSTATNIĄ DOBRĄ klatką poprzedniego ujęcia jako PIERWSZĄ klatką generacji (wyciągnięta bez przetwarzania, z SHA). Referencje pokoju i postaci tylko uzupełniają. Generowanie z samych referencji/opisu wyłącznie przy zmianie sceny lub widoku, z uzasadnieniem w raporcie. Wada ostatniej klatki idzie do raportu i do pokazania właścicielowi, bez cichej podmiany. Evaluator i FC sprawdzają SHA pierwszej klatki = SHA ostatniej klatki poprzedniego ujęcia (lub opisany wyjątek).
- **Płatna generacja tylko na wyraźne polecenie właściciela.** Koszt (kwota, liczba ujęć, model) podajesz PRZED startem; pieniądze to decyzja właściciela. Bramka kosztu w skrypcie (`--budget-usd`), bez obchodzenia blokad. Zablokowane = opisz i zgłoś.
- Sekretów nie zapisujesz (repo publiczne). Kluczy nie ma w plikach ani w logach.
- Fabuły i dialogów nie zmieniasz. Propozycje trafiają na listę dla właściciela.
- **Pełna ścieżka AutoBot dla każdego ujęcia i filmu (ECHO-314):** Operator, niezależny Evaluator, Final Control, dopiero potem włączenie. Bez oceny film ma status „niezatwierdzony” i nikt go nie używa dalej.
- Numeracja: w rozmowie filmowa, w plikach dawna (`docs/produkcja/NUMERACJA_SCEN_E01.md`). Nazwy `media/scena7` i `scena8` to INNE sceny niż film 7 i 8.

## 1. Pipeline
1. **Karty ujęć** (`docs/produkcja/wideo/KARTY_UJEC_*.md`, wzory `KARTY_UJEC_P2.md`, `KARTY_UJEC_scena9.md`) z oknami ust.
2. **Klatki START/KONIEC zatwierdzone** (Evaluator + FC). Bez zatwierdzonej klatki ujęcia nie generujesz.
3. **Generacja ujęć wideo**, po jednym, z dry-runem (`narzedzia/zero_gen/`, README i `spec_schema.md`).
4. **Kontrola każdego ujęcia** (sekcja 3).
5. **Dźwięk** (sekcja 5).
6. **Montaż** (sekcja 6).
7. **Eksport i podgląd** (sekcja 7), potem Evaluator, FC, właściciel.

Analiza gotowości i plan sceny: `docs/produkcja/wideo/ANALIZA_gotowosci_scena*.md`, plany `SC7_WIDEO_*.md` powstają w trakcie planu sceny 7 i mogą jeszcze nie istnieć (cudzych plików nie edytuj).

## 2. Tryb próbny a pełna jakość; koszt
- **Próbny, tani:** Seedance Flash, 480p, ok. 0,067 USD za sekundę (klip 5 s ≈ 0,34 USD). Wzorzec: TEST-001 (`media/test_scena1/`): Flash plus dźwięk ElevenLabs sklejony ffmpegiem; właściciel ocenił go pozytywnie (dosłownego cytatu w źródłach brak). Tak sprawdzasz ruch, ciągłość i okna ust przed droższą rundą.
- **Pełna jakość** (wyższa rozdzielczość, model nie-Flash) dopiero po akceptacji próbnej i osobnej zgodzie właściciela na kwotę.
- Retusz lokalny (0 USD) przed płatną rundą (ECHO-309).
- **Rejestr wydatków:** każdy płatny klip dopisujesz (data, ID ujęcia, model, sekundy, USD) do wspólnego rejestru (`autobot/DECYZJE.md`, wpis kosztu).
- Limit rund: 3 na ujęcie; potem decyzja, nie czwarta runda „na ślepo”.
- Instrukcja błędów i cen: `docs/produkcja/wideo/INSTRUKCJA_unikanie_bledow_generowania_wideo.md` §5–6.

## 3. Kontrola każdego ujęcia (zanim wejdzie do montażu)
Obejrzyj arkusz klatek co ok. 0,8 s plus ostatnią klatkę (nie tylko pierwszą):
- **Ciągłość pomieszczeń:** układ mebli, okna, drzwi, elementy stałe, lewo/prawo, pora dnia zgodne z bazą pokoju i ujęciami sąsiednimi. KONIEC ujęcia = START następnego.
- **Ciągłość postaci:** strój, naszywka (przód i tył), rekwizyty (liczba i stan), liczba osób w każdej fazie.
- **Ruch ust:** zmierz na zbliżeniach ust (crop, krok 0,1 s), nie na całej twarzy. Start linii do ok. 0,2 s różnicy, tempo 1,0–1,05; poza oknem usta zamknięte. Większy rozjazd to decyzja, nie cichy `atempo`.
- **Anatomia:** dłonie, palce, twarz, zdublowane części ciała; ramię na pierwszym planie to nie druga osoba.
- **Artefakty:** kolorowe plamy na gładkich ścianach, dryf kamery, skok na cięciu. Łańcuch „ostatnia klatka → pierwsza” najwyżej 2–3 ogniwa (§17).
- **Fizyka:** drzwi na zawiasach, tramwaj kołami po szynach, naturalne zachowanie tła.
- **Długość:** liczba całkowita 4–30 s; zapas ok. 0,5–1 s przed pierwszą kwestią; nadmiar przycinasz w montażu.
Wada ujęcia = poprawiasz TYLKO to ujęcie (nowa wersja `_vN`), reszta zostaje. Błędy: `docs/produkcja/REJESTR_BLEDOW_E01.md` (B-xxx) i `CHECKLISTY_KONTROLI_E01.md`.

### 3a. Bramka przed wideo sceny (ECHO-362, ECHO-366)
Zanim ruszy generowanie klipów sceny, orkiestrator pokazuje właścicielowi: wszystkie klatki sceny po kolei, referencje pomieszczenia (klatka każdej ściany W1…Wn, bez postaci, kadr zahaczający o sąsiednie ściany) i wszystkie postacie sceny. Brak klatki którejś ściany albo zgodności z rzutem = nie startuj. Wideo rusza po uwagach właściciela. Zasady klatek ścian: skill `zero-budowanie-scenariuszy` §4a.

## 4. Typowe błędy wideo
Dublowanie osoby lub rekwizytu, zamiana stron, ruch ust dłuższy lub krótszy niż mowa, niechciany element z referencji (murek, ukośne szyny) mimo zakazu w prompcie, zła naszywka, wymyślone tło po usunięciu referencji, szum w łańcuchu klatek, ciche audio po miksie, to samo cięcie kątem, zbyt długa pauza. Najpierw popraw referencję, potem wideo; ciągłość od klatki dziedziczy jej błąd.

## 5. Dźwięk
- Warstwy: dialog (ElevenLabs, czysty, bez dodanego pogłosu), foley/efekty, ambient (tło), muzyka (`docs/produkcja/audio/MUZYKA_E01_opis_scen.md`).
- Kwestie z `docs/produkcja/audio/E01_czasy_realne.json` (mowa netto), inwentarz `E01_inwentarz_audio.md`; osie scen w `media/audio_scen/E01/`.
- **Poziomy (ECHO-199):** mowa ok. −20,5 LUFS (±1) na odcinkach mowy, szczyt ≤ −1 dBTP po każdym kodowaniu, bez limitera na mowie. Muzyka ok. −18,8 dB poza dialogiem i −23,2 dB pod dialogiem, rampy 0,5 s. Wyjątki i pomiary: `docs/produkcja/audio/OCENA_pomiaru_poziomow_E01.md`.
- Głosu nigdy nie przyspieszasz (ECHO-099, 100). Tempo 1,0–1,05 to tolerancja POMIARU okna ust, nie zgoda na przyspieszenie; większy rozjazd to decyzja z właścicielem. W razie potrzeby zwalniasz obraz (≤ ok. 30 %).
- Po KAŻDYM miksie: `ffprobe` pokazuje strumień audio, `volumedetect` powyżej −60 dB, brak buczenia i szumu tła.
- Dźwięk natywny generatora (`generate_audio=true`) tylko jako test lub efekty, za zgodą właściciela; domyślnie prawda (`narzedzia/zero_gen/spec_schema.md`), więc ustaw `false`.
- Audio składasz do długości OBRAZU (skrypty `narzedzia/zloz_audio_scen.py`, `zloz_audio_scena1_pod_wideo*.py`).

## 6. Montaż: przejścia i rytm
- Narzędzie: `narzedzia/zlacz_sceny.sh WYJŚCIE PLIK1 PLIK2 ...` (obraz i dźwięk od 0 s, 854x480, 24 kl./s, 48 kHz stereo; błąd nie sumuje się na kolejnych częściach).
- Cięcia zmieniają KĄT, nie tylko odległość. Mieszaj plany (ogólny, średni, zbliżenie, detal), kąty i ruch kamery; nie więcej niż dwa kolejne ujęcia z tym samym planem i kątem (`INSTRUKCJA_unikanie_bledow_generowania_wideo.md` §11).
- Cięcie proste jest domyślne (zalecenie niepotwierdzone w źródłach). Przenikanie (DISSOLVE) wg `docs/produkcja/pakiet/A02_przewodnik_wizualny.md` (R-T3): przy wejściu w przeszłość i gdy łączy je motyw, 1000–1500 ms (propozycja); reguła „upływ czasu lub zmiana miejsca” jest zaleceniem niepotwierdzonym w źródłach.
- Dźwięk może wyprzedzać obraz (J-cut) lub trwać po cięciu (L-cut), ambient ciągły przez cięcia, crossfade ambientu 250 ms na szwach (`docs/produkcja/pakiet/A07_biblia_dzwieku.md`). Długość nakładki 0,2–0,5 s: zalecenie niepotwierdzone w źródłach.
- Pauzy dialogowe wg kart (`docs/produkcja/wideo/OCENA_pauz_scena5_v4.md` jako wzór), nie dłuższe niż potrzeba.
## 7. Eksport, rozmiar, nazwy
- Jeden film z dźwiękiem na scenę (ECHO-311). **Limit 90 MB na plik w repo (ECHO-083)**, podgląd dla właściciela też ≤ 90 MB. Części dłuższych filmów składasz bez pogorszenia jakości (ECHO-200). Kontrola: `narzedzia/kontrola_rozmiaru.sh` (staged); dłuższe dzieli `--podziel PLIK.mp4` na części ≤ 85 MB bez ponownego kodowania, z oznaczeniem części.
- Format: MP4 (H.264, AAC), `-movflags +faststart`, 854x480, 24 kl./s do podglądu.
- **Nazwy:** `SCENAN_wideo_audio_vK.mp4`; nowa wersja = nowy numer `_vN`, NIGDY nie nadpisuj. Stare klipy archiwizuj z powodem w nazwie; wyniki generatora poza repo, potem kopia do `media/scenaN/wideo/`.
- Sprawdź: długość obrazu = długość dźwięku, ostatnia klatka, `ffprobe`, rozmiar, SHA-256.

## 8. Kolejność oceny filmu

Przy odbiorze istniejącego montażu i po poprawkach wypełnij [checklistę odbioru filmu i diagnostyki MediaKit](../../../docs/produkcja/wideo/CHECKLISTA_ODBIORU_FILMU_MEDIAKIT.md). Obowiązkowe są testy i dowody. Płatne narzędzia dobieraj tylko w granicach udzielonej zgody.
1. Operator składa film i raport (koszt, wersje, pomiary).
2. **Evaluator** (niezależny) ogląda film: najpierw karta i film, potem raport (kolejność jak w skillu weryfikacji). Werdykt PASS/PWN/FAIL, EVAL ≤ 250 słów, `wc -w` przed commitem.
3. **FC** sprawdza EVAL i próbkuje film; zbyt łagodne PWN odrzuca.
4. Dopiero po FC film trafia do właściciela. Właściciel akceptuje, nie agent.

## 9. Jak pokazać film właścicielowi
Właściciel nie ma scenariusza w głowie (ECHO-306, 307). Do każdego filmu:
- **Kontekst:** kto jest w kadrze, co się dzieje i co widz ma poczuć, na co patrzeć (co ma być, czego nie ma być), co jest dobrze, a co źle. Zwykły język, bez ścieżek i ID; czego brak, to „brak w źródłach”.
- **Opis zlecenia:** polskie streszczenie tego, co zamówiono u generatora (ujęcia, kadry, okna ust, dźwięk, model, runda).
- **Koszt:** kwota tej rundy i łączny rejestr.
- **Wybór A/B/C:** gdy trzeba decyzji, krótkie warianty z rekomendacją; decyzje techniczne podejmuje i ogłasza orkiestrator, wygląd, fabuła, pieniądze i zakres należą do właściciela.
- Plik (< 90 MB), nazwa wersji, lista ujęć z długościami.

## ZERO · Kontrola po montażu odcinków 1–2

1. Pracuj z ostatnią dobrą klatką i czystym źródłem. Dla tej samej osi przenieś klatkę graniczną bez powtarzania jej w montażu. Przy zmianie kadru porównaj stan akcji. Ruch całego pokoju sprawdź na ościeżnicy, blacie i podłodze przed stabilizacją krzesła. Gdy tło się wygina, wróć do źródła. Lokalną poprawkę dopuść po kontroli konturów, cieni, zasłonięć i sąsiednich klatek.

2. Przed generacją zmierz docelową kwestię i pauzy. Jeśli głos prowadzącego przechodzi z szerokiego planu w zbliżenie, zachowaj ciągłą ścieżkę i odrębne okna artykulacji obu planów. Seedance dostaje rytm i wzorzec głosu. Zostaw jego efekty bez powielania dialogu. Nie nakładaj kolejnych korekt na rozmyte usta. Porównaj próbę ze źródłem w tempie 1× i klatkami. Odrzuć drżenie, grymas i utratę ostrości.

3. Dubbing wykonuj kwestia po kwestii w tym samym głosie, dla EN z naturalną brytyjską wymową. Zachowaj oryginalny norweski szept. Sprawdź obie granice mowy i brak zmiany rozmówcy. Miksuj efekty względem kontaktu. Muzyka podąża za dramaturgią, od pierwszej do ostatniej kwestii ma mnożnik amplitudy 0,50, także w pauzach. Zachowaj zaplanowaną ciszę.

4. Sprawdź eksport PL i EN oddzielnie. Porównaj klatki obrazu przy wymianie audio, sąsiedztwo każdego cięcia ±2 s, synchronizację PTS na początku i końcu, LUFS, dBTP i sumę czasu. Przy 24 fps i 48 kHz przypada 2000 próbek na kanał na klatkę przed kodowaniem. Otwórz pobrany plik, zweryfikuj SHA i właściwą wersję.

Stosuj [testy Q01–Q15](../../../docs/produkcja/QA_ODCINKI_01_02.md) oraz [mapę wersji](../../../docs/produkcja/ODCINKI_01_02_MONTAZ.md). Przy każdym błędzie zapisz ID ujęcia, wersję, objaw, pomiar, poprawkę, dowód po poprawce i wynik ponownego testu. Bez dowodu pozostaw WAIT. Akceptację właściciela odnotuj osobno. [Arkusz odcinka 3](../../../docs/produkcja/ODCINEK_03/KONTROLA_UJEC.tsv) służy jako wzór.
