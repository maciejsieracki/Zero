---
name: zero-budowanie-scenariuszy
description: Jak budować karty ujęć, podział sceny na krótkie ujęcia, prompty wideo i plan dźwięku w serialu ZERO (E01), żeby wideo wygenerowało się poprawnie razem z dźwiękiem, także z zatwierdzonych zdjęć. Użyj, gdy: "napisz kartę ujęcia", "scenariusz", "podział na ujęcia", "prompt wideo", "dźwięk", "okna ust", "klatka START/KONIEC", "ElevenLabs", "Seedance".
---

# ZERO — budowanie kart ujęć i promptów wideo z dźwiękiem

## 0. Zasady nadrzędne
- **REGUŁA KONTYNUACJI (ECHO-385/387/388, obowiązek; bez tego nie generuj; blok: `autobot/BLOK_REGULA_KONTYNUACJI.md`, bramka w kodzie `media/E01_wspolne/bramka_kontynuacji.py`):** gdy scena i widok się nie zmieniają, karta i prompt klipu kontynuacyjnego wskazują jako START (pierwszą klatkę generacji) OSTATNIĄ DOBRĄ klatkę poprzedniego ujęcia, wyciągniętą bez przetwarzania, z SHA; prompt opisuje tylko ruch, referencje pokoju/postaci tylko uzupełniają. Start z samych referencji/opisu tylko przy zmianie sceny lub widoku, z uzasadnieniem w karcie i raporcie. Wada tej klatki idzie do raportu i do właściciela, bez cichej podmiany.
- ECHO-314: każda karta i scenariusz przechodzi pełną ścieżkę Operator → Evaluator → Final Control; bez niej wytwór jest „niezatwierdzony”.
- Płatne generowanie (wideo, obrazy, audio) tylko na wyraźne polecenie właściciela z kwotą, skryptem z bramką, bez obchodzenia blokad. Sekretów nie zapisuj (repo publiczne).
- Fabuły i dialogów nie zmieniasz. Propozycje idą na listę dla właściciela (G2, G3 w `autobot/WYBORY_TRWALE.md`; BG-527).
- Numeracja: w rozmowie numery filmowe, w plikach dawne. Zawsze sprawdź `docs/produkcja/NUMERACJA_SCEN_E01.md` (pułapka: `UJ3-…` występuje w dwóch scenach, podawaj folder). Nazwy `media/scena7` i `scena8` to INNE sceny.
- Przed pracą przeczytaj: `docs/produkcja/wideo/INSTRUKCJA_unikanie_bledow_generowania_wideo.md`, `media/grafika_seedream/LISTA_KONTROLNA_KARTY_UJECIA.md`, `media/grafika_seedream/WYTYCZNE_AGENTOW_GRAFIKA.md`. Rejestry błędów: `docs/produkcja/REJESTR_BLEDOW_E01.md` (B-xxx), `media/grafika_seedream/REJESTR_BLEDOW_GENERACJI_sc7_sc8.md` i `..._sc9_sc10_PROCES.md` (BG-xxx).

## 1. Kolejność pracy
1. Dialogi nagrane (ElevenLabs) i zmierzone: `docs/produkcja/audio/E01_czasy_realne.json` (mowa netto), osie `media/audio_scen/E01/`.
2. Karta ujęcia z sekundami i oknami ust.
3. Klatki START/KONIEC (Operator, niezależny Evaluator, Final Control), akceptuje wyłącznie kontrola wewnętrzna (ECHO-219).
4. Wideo po jednym ujęciu, po akceptacji klatek i zgodzie z kosztem.
5. Pomiar ust, montaż, miks, kontrola poziomów.

## 2. Podział sceny na ujęcia
- Jedno ujęcie = jedna przestrzeń, jeden plan, jedna akcja. Nie łącz dojścia z daleka z detalem akcji. Jeśli ważna akcja przy szafie czy drzwiach, zacznij klip już przy nich.
- Długość generacji: liczba całkowita 4–30 s; nadmiar przycinasz w montażu. Kwestia nie w pierwszej klatce: zapas 0,5–1 s na początku.
- Cięcia zmieniają KĄT, nie tylko odległość. Mieszaj plany, kąty i ruch; najwyżej dwa kolejne ujęcia z tym samym planem i kątem.
- Łańcuch „ostatnia klatka → pierwsza klatka” najwyżej 2–3 ogniwa (narasta szum, §17 instrukcji); potem czysta klatka z zaakceptowanej bazy.

## 3. Struktura karty ujęcia
Wzór: `docs/produkcja/wideo/KARTY_UJEC_scena9.md` (UJ16-02) oraz `KARTY_UJEC_P2.md`. Pola:
1. ID, cytat kwestii, scena w numeracji filmowej, długość generacji i montaż in–out.
2. Kadr w PIERWSZYM zdaniu: plan, wysokość kamery, skala jako ułamek wysokości kadru, rozmycie tła. Kadr w środku promptu jest ignorowany.
3. Referencje: kolejność i rola każdego obrazu (baza pokoju pierwsza), głosy tylko osób mówiących.
4. START: kto gdzie stoi, co w której ręce, stan drzwi i mebli. KONIEC = START następnego ujęcia.
5. Sekunda po sekundzie (od–do, ręka, tempo chodu).
6. Okno ust (sekcja 6). Przykład (UJ3-12, `KARTY_UJEC_P1.md`): „Vera 1,50–2,76 (mowa 1,26 s; one short word, mouth moves only about 1.3 s)”.
7. NIGDY: zdania-strażnicy z rejestrów, opisane pozytywnie, gdzie się da.
8. Ciągłość: strój, rekwizyty (liczba i stan), pora dnia, oś lewo/prawo.
9. Status klatek START/KONIEC (PRZYJĘTA / OCZEKUJE; klatek z FAIL nie wpisuj).

## 4. Pomieszczenia i postacie
- Referencja obrazem jest silniejsza niż tekst. Pierwsza: baza pokoju; osobno tablica, drzwi, okno, kuchenka. Do referencji bierz wycinek bazy bez rzeczy, których ma nie być. Nigdy odrzuconej klatki.
- Elementy stałe wypisz lewo-prawo i osiami zdaniem („zlew pod oknem po PRAWEJ jak na obrazie 1”). Strony w układzie kadru (frame-left / frame-right), anatomiczne tylko dodatkowo. Oś akcji sceny (kto z lewej) w KAŻDYM prompcie.
- Stałe meble pokoju (biurko, stolik, lampka, szafka) opisuj w karcie lokacji i w każdej karcie ujęcia, a po generacji kontroluj między ujęciami sceny, czy są w tym samym miejscu i tego samego koloru (ECHO-342: szary mebel przy drzwiach pojawiał się i znikał w scenie 7). Mebel, którego nie ma być w pokoju, wpisz do NIGDY we wszystkich kartach sceny.
- Podaj liczby wprost: „exactly one person”, „exactly two sheets of paper”, liczba drzwi. Dublowanie drobiazgu jest typowe.
- Kolor i kształt rekwizytu oraz ubiór przepisuj z obrazu referencyjnego, nie ze scenariusza. Telefon: ekranem do policzka lub od kamery; poza dłoni prosta.
- Kontynuacja od klatki dziedziczy jej błąd.
- Dzieci: „małe, głowa wyraźnie mniejsza”. Wieku dziecka NIE podajemy liczbą (ECHO-223).

### 4a. Schemat pokoju i numerowane ściany (ECHO-360)
- Każdy pokój ma plik schematu `media/<scena>/pokoje/POKOJ_<nazwa>.md` (+ `.svg` obok): rzut z góry (ściany W1…Wn, drzwi, okna, meble, wyposażenie, wymiary względne, stanowiska kamer) i tabela ścian: numer, co stoi/wisi (JEST), czego NIE MA, które ujęcia na nią patrzą, źródło każdego ustalenia (karta lub ujęcie z numerem klatki). Sprzeczności źródeł wypisz i oznacz „DO DECYZJI”; nie zgaduj.
- Każda ściana ma własną klatkę referencyjną (istniejąca przyjęta klatka lub wycinek ma pierwszeństwo, ECHO-260; nowa tylko dla ściany bez obrazu).
- Karta ujęcia pisze „kamera patrzy na ścianę Wn” (przy narożniku: „Wn i Wm”) i podaje numer ściany; prompt dostaje schemat i klatkę tej ściany, nie opis z pamięci. To, czego ściany NIE MA, trafia do NIGDY w prompcie.
- Evaluator sprawdza zgodność ujęcia z rzutem i ścianą (patrz `zero-weryfikacja-zdjec`, p. 7).
- **Reguła ECHO-366 (scala ECHO-360/361/362; wiąże każdego agenta tworzącego zdjęcia pomieszczeń):**
  - Przy PIERWSZYM wystąpieniu pomieszczenia KAŻDA ściana dostaje własną klatkę referencyjną BEZ postaci. Ściana główna jest na pierwszym planie, a kadr ZAWSZE lekko zahacza o lewą i prawą ścianę sąsiednią (widać styki).
  - Ściany numerujemy W1…Wn; w schemacie i na liście „JEST / NIE MA” przy każdej.
  - Generator dostaje rzut z góry i numer ściany, nie opis z pamięci.
  - Przed wideo sceny orkiestrator pokazuje właścicielowi: wszystkie klatki sceny po kolei, referencje pomieszczenia (wszystkie ściany) i wszystkie postacie sceny (ECHO-362). Wideo startuje po jego uwagach.

## 5. Kamera i gra aktorska
- Gra: sekunda i ręka („5,6–8,0 kciuk raz przesuwa po ekranie”), niechciane gesty zakaż wprost („does not point”).
- Ruch kamery nazwij jednym słowem i kierunkiem (statyczna, najazd, jazda boczna); zmiana kąta = inna referencja miejsca.
- Akcje fizyczne kończ PRZED oknem mowy albo przesuń okno o ich czas.

## 6. Dialog po polsku i okna ust
- Okno ust w prompcie = MOWA NETTO z `E01_czasy_realne.json` (próg −35 dBFS, ramki 10 ms), nie długość pliku MP3. Z dokładnością do 0,01 s. Poza oknem usta zamknięte i nieruchome; krótka kwestia: „mouth moves only about X s”.
- Osoba mówiąca w prompcie: „X (voice of Audio n)”. Skróty fonetycznie w tekście do generatora (WHO = „wu-ha-o”).
- Po generacji zmierz usta TYLKO na zbliżeniach ust (crop, krok 0,1 s). Dopuszczalne przesunięcie startu linii do ok. 0,15–0,2 s, tempo 1,0–1,05. Rozjazd > 40 ms względem karty poprawiasz PRZED generacją. Głosu nigdy nie przyspieszasz; w razie potrzeby zwalniasz obraz (≤ ok. 30 %, interpolacja) tylko w oknie mowy. Większe różnice to decyzja z orkiestratorem, nie cichy `atempo`.

## 7. Dźwięk
- Warstwy: dialog (ElevenLabs, czysty, bez dodanego pogłosu), foley/efekty, ambient (tło), muzyka.
- Poziomy (ECHO-199): mowa ok. −20,5 LUFS (±1) na odcinkach mowy, szczyt ≤ −1 dBTP po każdym kodowaniu, bez limitera na mowie. Muzyka względem pliku ok. −18,8 dB poza dialogiem i −23,2 dB pod dialogiem, rampy 0,5 s; tło ≥ 27 LU pod mową (próg A-21: `docs/produkcja/audio/AUDYT_PELNE_AUDIO_sc7_sc8_runda1.md`). Szczegóły: `docs/produkcja/audio/POMIAR_poziomow_E01_sc0-6.md`, §20 instrukcji.
- Tło: w prompcie „no hum, no fan, no hiss”. Po KAŻDYM miksie: `ffprobe` pokazuje strumień audio, `volumedetect` > −60 dB.
- Kiedy dźwięk razem z obrazem: tylko jako test lub dla efektów (`generate_audio=true`, ECHO-218 i ECHO-221: dialogi z ElevenLabs, efekty natywne z Seedance, słabe przykrywamy własną nakładką). Wymaga zgody właściciela. Domyślnie w specyfikacjach `generate_audio=false`.
- Kiedy osobno (ElevenLabs): każda kwestia dialogowa, polskie głosy, okna ust i poziomy muszą być kontrolowalne. Referencja głosu w wideo to prawdziwe nagrania postaci (`ref_audio`). Kolejność: wideo, pomiar ust, nagranie/dopasowanie kwestii, montaż (instrukcja §8–9; test TEST-001, wyniki w `media/test_scena1/wynik`).

## 8. Klatki START/KONIEC i zdjęcia zatwierdzone
- Gdy są zaakceptowane zdjęcia: START = zatwierdzona klatka, a prompt opisuje tylko RUCH z karty (kamera, akcja, okno ust); opis wyglądu zostaje w obrazie.
- Niechciany element w referencji (murek, ukośne szyny) trafia do wideo mimo zakazu: popraw referencję przed wideo. Nigdy nie usuwaj referencji miejsca.

## 9. Prompt: limity
- Maks. 650 słów (BG-522, 503), kadr w pierwszym zdaniu, prompt ruchu po angielsku, polskie streszczenie dla właściciela (ECHO-306/307). Raport terminalny maks. 400 słów. `wc -w` przed commitem.
- Typowe błędy (listy w rejestrach): dubel osoby lub rekwizytu, zamiana stron, wymyślone tło, ciche audio po miksie, odrzucona klatka jako referencja.

## 10. Kontrola przed wysłaniem do generatora
- [ ] Kadr w 1. zdaniu; liczba osób i rekwizytów; lewo/prawo; elementy stałe.
- [ ] Referencje przyjęte i w kolejności; brak odrzuconych klatek.
- [ ] Okna ust z mowy netto; zapas 1 s; akcja kończy się przed oknem.
- [ ] START i KONIEC zgodne z ujęciami sąsiednimi.
- [ ] Prompt ≤ 650 słów; brak wieku dziecka liczbą; brak sekretów.
- [ ] Dry-run skryptu; kwota podana; zgoda właściciela; limit 3 rund na klatkę.

## 11. Kto decyduje (ECHO-245, WYBORY_TRWALE)
- **Właściciel:** wygląd (postacie, miejsca, kadry, styl, nowy kanon wyglądu), zmiany w scenariuszu, pieniądze, prawo, zakres.
- **Orkiestrator i operator (informują, nie pytają):** wszystko techniczne: model, długości, okna, poziomy, kolejność, sposób wykonania, wybór wariantu najlepiej zachowującego ciągłość po 3 rundach.
- Rundę poprawkową uzasadnia tylko niespójność pomieszczenia, wada anatomii lub nierozpoznawalna postać; reszta to uwagi kosmetyczne. Najpierw retusz lokalny (ECHO-309).

## 12. Opis drzwi (obowiązkowy, po uwadze właściciela do UJ8-18)
Drzwi generator odwraca i łamie fizykę najczęściej. Każda karta i prompt z drzwiami podaje:
- po której stronie kadru klamka i po której zawiasy (klamka po prawej ⇒ zawiasy po lewej i odwrotnie; zawiasy zawsze po stronie przeciwnej niż klamka);
- kierunek otwarcia (do wnętrza / na zewnątrz): skrzydło obraca się wokół zawiasów, a krawędź z klamką odchyla się od framugi ku osobie ciągnącej drzwi do siebie;
- którą ręką postać otwiera i którą zamyka (zamykając z drugiej strony zwykle drugą ręką), ruch ręki (naciska klamkę, ciągnie, puszcza) i ciała (krok, obrót) z sekundami;
- stan drzwi na START i KONIEC.
Gdy scena nie wymaga pokazania ruchu skrzydła, nie pokazuj go: tnij na drzwi już otwarte lub zamknięte, postać wychodzi poza kadrem, dźwięk drzwi spoza kadru (wariant zastępczy). Bez przesady: nie unikaj drzwi całkiem, tylko opisuj je precyzyjnie. Kontrola klipu: klatki co 0,1–0,2 s w czasie ruchu skrzydła; zła strona zawiasów to wada PWN do poprawki lokalnej (cięcie przed ruchem i po nim), a dopiero potem regeneracji.

## ZERO · Kontrola po montażu odcinków 1–2

Każda karta wskazuje źródło poprzedniej klatki, pozycję kamery na rzucie, stan na wejściu i wyjściu, obiekty chronione oraz powód zmiany osi. Rozpisz gest na podejście, kontakt, ruch i spoczynek. Dla telefonu słuchawka leży na widełkach, dłoń ją chwyta, unosi do ucha i odkłada na widełki przed puszczeniem. Gdy gest jest zbędny, można zaproponować dłuższe czytanie zamiast przekładania papierów.

W dialogu zapisz adresata, intencję, pauzy, język, ID głosu i widoczność ust. Smutek Very to jedno opuszczenie głowy, dwie sekundy w dole i powrót. Odróżnij szept myślowy od rozmowy. Rozpisz wejście głosu na telebimie i kontynuację po cięciu oraz czasy ciszy i muzyki. Aktualizuj równocześnie źródło, kartę, numerację i manifest wersji.

Stosuj [testy Q01–Q15](../../../docs/produkcja/QA_ODCINKI_01_02.md) oraz [mapę wersji](../../../docs/produkcja/ODCINKI_01_02_MONTAZ.md). Przy każdym błędzie zapisz ID ujęcia, wersję, objaw, pomiar, poprawkę, dowód po poprawce i wynik ponownego testu. Bez dowodu pozostaw WAIT. Akceptację właściciela odnotuj osobno. [Arkusz odcinka 3](../../../docs/produkcja/ODCINEK_03/KONTROLA_UJEC.tsv) służy jako wzór.
