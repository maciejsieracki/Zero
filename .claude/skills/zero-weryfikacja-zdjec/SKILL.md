---
name: zero-weryfikacja-zdjec
description: Weryfikacja klatek generowanych przez Seedream w projekcie ZERO (E01). Użyj, gdy trzeba "weryfikuj zdjęcie", napisać EVAL, działać jako Evaluator, wydać werdykt PASS/PWN/FAIL, ocenić klatkę lub retusz, zdecydować o lokalnej poprawce albo kolejnej rundzie, albo pokazać zdjęcie właścicielowi.
---

# ZERO: weryfikacja zdjęć (klatek Seedream)

Skill zwięzły; szczegóły i numery BG/ECHO są w plikach (odsyłacze na dole). Czytaj je, nie kopiuj.

## 1. Kolejność pracy Evaluatora (BG-520)
1. Karta ujęcia i referencje (przyjęte obrazy bazowe), z `media/grafika_seedream/`.
2. Obejrzyj obraz. Policz SHA-256. Sprawdź też przy jasności x3 (szwy, łaty).
3. DOPIERO POTEM raport operatora. Ocena nie może być kotwiczona cudzą opinią.
4. W EVAL zapisz linię "Kolejność: karta, obraz, hash, raport".
5. Oceniasz niezależnie. Własnego wyniku nie oceniasz (BG-525). FC sprawdza EVAL.
6. Pełna ścieżka (ECHO-314): Operator, niezależny Evaluator, FC (inny agent), dopiero włączenie. FC jest obowiązkowy także dla EVAL i dla tego skilla; wytwór bez niej ma status „po operatorze, niezatwierdzone”.
7. Piszesz tylko pliki `EVAL_*`. Raportów operatora i obrazów nie ruszasz; nowe wersje jako `_vN` lub `_lokalny` (BG-521).

## 2. Werdykty
- **PASS**: wszystko zgodne z kartą i ciągłością; brak istotnych uwag.
- **PWN (PASS-WITH-NOTES)**: ciągłość pomieszczeń i osób zachowana, są tylko uwagi kosmetyczne (lista w p. 4). Bez kolejnej płatnej rundy. Nie używaj PWN do spłaszczenia realnej wady: wymogi karty (kadr, wzrok, skala, liczba osób i rekwizytów) opisuj osobno od kosmetyki (BG-525).
- **FAIL**: niespójność pomieszczenia widoczna dla widza (układ mebli, okna, drzwi, elementy stałe, kolory ścian, zasłony, podłoga), obca osoba, zła liczba osób, nierozpoznawalna postać, zły kostium lub wada anatomii (dłoń, palce, twarz). Po FAIL: najpierw retusz lokalny (p. 5), potem runda.
- Przy retuszu: FAIL także, gdy retusz pogarsza obraz (mglisty prostokąt, szew, "walec bez stawu") lub zmienia piksele poza maską.

## 3. Formalny EVAL (maks. 250 słów) i FC
- **PUNKT BLOKUJĄCY, kryterium ciągłości (ECHO-385/387/388), bez tego nie zatwierdzaj:** dla klipu kontynuacyjnego sprawdź SHA pierwszej klatki = SHA ostatniej klatki poprzedniego ujęcia (wyciągniętej bez przetwarzania); inaczej automatyczny FAIL, chyba że jest opisany i uzasadniony wyjątek (zmiana sceny/widoku, decyzja właściciela). FC sprawdza ten wpis w EVAL.
- Werdykt i lista wad na początku. Potem: weryfikacja (SHA, kolejność), kanon karty, obraz, zalecenie.
- Limity operatora (wskazówka do oceny bramki): prompt do generatora 650 słów, raport 400 słów.
- Zmierz `wc -w` PRZED commitem; przekroczenie limitu to błąd procesu (BG-522).
- Po zmianie bazy pokoju oceń klatki zależne (BG-512).
- FC (Final Control) sprawdza EVAL, nie obraz od zera; zgłasza zbyt łagodne PWN.
- Wzorce: `media/grafika_seedream/E01_sc9_sc10/EVAL_UJ13-11_START_v2_lokalny.md`, `EVAL_UJ13-03_v1.md`, `RAPORT_BV1-4.md`; sc. 7-8: `E01_sc7_sc8/EVAL_UJ8-*`.

## 4. Co jest pomijalne, a co nie (ECHO-290, ECHO-291; `autobot/WYBORY_TRWALE.md`)
- **Pomijalne (PWN, bez rundy):** skala i kadr, odległość postaci od mebli, gest, kierunek spojrzenia, drobny wyraz twarzy, odchylenia od karty w tych kwestiach; drobne wyposażenie (kubki, papiery, dołożone drobiazgi).
- **Liczą się:** układ i rozmieszczenie mebli, okna, drzwi, elementy stałe i ważne (kolory ścian, zasłony, podłoga, wykończenie), wygląd osób (rozpoznawalność, kostium), anatomia. Widz nie może zauważyć, że to inne pomieszczenie.
- **Wyjątek (ECHO-297, ECHO-298):** polecenie właściciela poprawienia klatek „z zastrzeżeniem” (sc. 7) ma pierwszeństwo przed pomijalnością z ECHO-290/291; takie wady poprawiamy (retusz lokalny, potem runda), scena po scenie. Nie uznawaj ich za pomijalne.
- Do właściciela trafia tylko zmiana wyglądu pomieszczenia lub osoby (nowy kanon), pieniądze, prawo, zakres. Resztę rozstrzyga orkiestrator.

## 5. Lokalny retusz przed płatną rundą (ECHO-309)
Wada do usunięcia lokalnie: najpierw retusz (0 USD), niezależna ocena, dopiero potem płatna runda.
- Narzędzia: PIL i numpy, skrypt obok obrazu (wzór: `retusz_UJ13-03.py` w `E01_sc9_sc10/`).
- Wynik jako nowy plik `_lokalny`; oryginału nie nadpisuj.
- Maska mała i dokładna; wypełnienie z sąsiednich kolumn/otoczenia plus ziarno z otoczenia; krawędź miękka tylko wewnątrz maski.
- `.meta.json`: zadanie, SHA-256 wejścia i wyjścia, skrypt, bbox i liczba pikseli maski, liczba zmienionych pikseli, **0 pikseli poza maską**, koszt 0 USD. Wzór: `E01_SC09_UJ13-03_start_v2_lokalny.meta.json`.
- Evaluator weryfikuje skryptem SHA i 0 pikseli poza maską, potem ogląda przy jasności x3.
- Unikaj: remodelu kciuka i dłoni (BG-510, ECHO-310: "walec bez stawu", FAIL), miękkiego rozmycia całej łatki (BG-509: mglisty prostokąt; usuwaj, nie rozmywaj), kolejnych retuszy tej samej plamy (BG-016: maks. 2 RL na klatkę), retuszu postaci (BG-003).
- Retusz anatomii wolno spróbować, ale gdy wygląda nienaturalnie, zgłoś właścicielowi wybór; nie generuj na własną rękę (ECHO-308).

## 6. AutoBot ZERO · aktualna procedura zdjęć

Poniższe zasady mają pierwszeństwo przed wcześniejszymi zasadami PWN, limitem 3 rund i automatycznym wyborem najlepszego wariantu. Operator tworzy grafikę wyłącznie w projektowym systemie API. Bez generatora czatu. Zachowaj niezależne ograniczenia kosztów i uprawnień.

- Oryginał ma licznik 0/5. Każda zmieniona wersja przedstawiona do oceny, także retusz, zużywa jedną poprawkę. Ten sam ID przez cały proces. Obrona bez zmiany obrazu i powtórna ocena nie zużywają poprawki.
- Niezależny Ewaluator działa jako adwokat diabła. Aktywnie szuka dowodów przeciw zgodności, również poza zgłoszoną poprawką. Ocenia obraz samodzielnie przed lekturą argumentów Operatora. Wady opisuje przez lokalizację, oczekiwanie, obserwację i dowód. Brak danych to BLOCK. Nie wymyślaj wad.
- Wyłącznie PASS bez uwag prowadzi do osobnego Final Control. Każde zastrzeżenie, także PWN, wraca do tego samego Operatora w Obronie. Operator odpowiada dowodami lub poprawia obraz. Ponowny pełny EVAL jest obowiązkowy. Obrona sama nie zatwierdza. FC sprawdza dowody, kompletność testów oraz SHA. Cofnięcie przez FC wymaga ponownej oceny. Po 5/5 bez pozytywnego wyniku zatrzymaj zmiany i zgłoś blokadę tekstowo. Nie wybieraj automatycznie wariantu. Pokazuj wyłącznie plik o SHA zatwierdzonym przez FC.

### Obowiązkowa treść każdego dispatchu EVAL, również po Obronie

Wklej wszystkie poniższe punkty do zlecenia. Uzupełnij je wartościami z karty, rzutu i kanonu. Sam link do skilla nie wystarcza. Przekaż ID, wersję, SHA, licznik, źródła, pliki porównawcze, sąsiednie kadry, listę obszarów chronionych i oczekiwany wynik. Braki uzupełnij przed oceną.

1. Porównaj plik z kartą i zatwierdzonymi wzorcami. Sprawdź wersję, proporcje, rozdzielczość, styl, ostrość i czytelność.
2. Sprawdź rzut, cztery strony pomieszczenia, ścianę Wn, pozycję i wysokość kamery, oś, perspektywę, lewo/prawo. Wypisz co musi być widać, co jest zasłonięte i czego być nie może.
3. Porównaj liczbę, położenie, otwieranie drzwi i okien, klamki, zasłony, widok za szybą, lampy, ściany, podłogę, porę, cienie i odbicia.
4. Policz meble i rekwizyty. Sprawdź odstępy, orientację i dostępność sprzętu, fronty szafek, krzesła, stronę ekranu laptopa, słuchawkę, położenie zastawy. Sprawdź każdy właściwy przypadek BG z pkt 7 i Q01–Q05 z rejestru.
5. Sprawdź tożsamość, liczbę osób, twarze, wiek, proporcje, fryzurę, ubiór, gest, emocję, spojrzenie i stan ust. Wyklucz sobowtóry, obce kończyny i osoby w tle.
6. Prześledź każdą rękę od barku do palców, strony ciała, zasłonięcia, chwyt, kontakt z przedmiotem, ciężar i fizyczną możliwość kolejnego ruchu.
7. Sprawdź stan przed i po akcji, ciągłość sąsiednich klatek i wymagane SHA z pkt 3. Porównaj całość poza poprawką. Szukaj deformacji, szwów, rozmycia, obcych napisów i artefaktów w powiększeniu.
8. Dopisz wszystkie pozostałe wymagania konkretnej karty, decyzje właściciela i ryzyka historyczne lokacji. Dla każdego testu wpisz wynik i dowód albo N/D z powodem. Oddziel szczegółową listę od krótkiego werdyktu EVAL. Żadnego PASS przy pominiętym teście.

Przykład S12 · M15. Wzorzec E po korekcie. W jego perspektywie kanapa z Martą po lewej, Karolina w fotelu po prawej, telewizor w głębi i stolik między nimi. Przy obrocie kamery zachowaj położenie w pokoju. W pustych widokach bez postaci. W kadrach akcji sprawdź jeden pełny talerz, widelec po prawej, książkę i telefon. Od UJ16-13 widelec w prawej dłoni Karoliny, telefon w lewej.

## 7. Najczęstsze błędy generatora (sprawdzaj w tej kolejności)
- Kreda i gąbka: za dużo, kreda-widmo (BG-001). Dodatkowe lub puste krzesła (BG-002).
- Szklane drzwi, tafle, przegrody zamiast okien (BG-005, 508); dodatkowe lub źle pokolorowane drzwi (BG-004).
- Kuchenka gazowa, biała, okap, szafki wiszące (BG-006); płytki i nowe wyposażenie ścian (BG-007).
- Utrata elementów stałych: półka, kredens, tablica, stos książek (BG-008, 009, 501); dryf mebli bazy (BG-501, 010).
- Obce osoby, nogi, buty za krzesłem (BG-003, 500); dubel rekwizytu: telefon, łyżka, kartka (BG-011, 506); pseudo-napisy (BG-507).
- Anatomia dłoni, palców, zamienione dłonie (BG-012, 510); wiek i proporcje dzieci (BG-511).
- Kadr szerszy niż karta, tło ostre, wzrok (BG-015, 503, 514, tylko kosmetyka wg p. 4); lewo/prawo i osie (BG-505); tłum (BG-513).
- Ślady retuszu: szwy, plamy, mglisty prostokąt (BG-016, 509).
- Zgodność z rzutem pokoju (ECHO-360): porównaj klatkę ze schematem pokoju (`media/<scena>/pokoje/POKOJ_*.md`) i numerem ściany z karty („kamera patrzy na ścianę Wn”): każdy mebel z listy „JEST” na swojej ścianie, nic z listy „NIE MA”, drzwi i okna po właściwej stronie. Dodatkowy lub przeniesiony mebel to błąd pomieszczenia (podstawa rundy, p. 5 retusz lokalny najpierw).
- Referencje ścian (ECHO-366): przy pierwszym wystąpieniu pomieszczenia sprawdź, że istnieje klatka referencyjna każdej ściany W1…Wn bez postaci, ściana główna na pierwszym planie, kadr lekko zahacza o lewą i prawą ścianę sąsiednią, a klatka pomieszczenia zgadza się z rzutem (lista „JEST / NIE MA”). Brak referencji ściany lub niezgodność z rzutem to błąd (nie PWN).
- Pełna tabela z radami: oba rejestry BG oraz `docs/produkcja/REJESTR_BLEDOW_E01.md`.

## 8. Błędy procesu (BG-520…528)
Evaluator czytał raport przed obrazem; przekroczony limit słów; zbyt łagodne PWN spłaszczające wymóg karty; ocena własnego wyniku; nadpisanie cudzego raportu; płatna runda bez kompletu referencji obrazem; karta zmieniona po cichu; generowanie przy ON HOLD; obejście bramki.

## 9. Prezentacja zdjęcia właścicielowi (ECHO-306, ECHO-307)
Jedno zdjęcie naraz. Zwykły język, bez ścieżek i ID w zdaniach. Układ:
1. **Kontekst sceny:** kto w kadrze, co się dzieje, co widz ma poczuć, na co patrzeć (co ma być i czego nie ma). Braki źródeł: "brak w źródłach".
2. **Opis zlecenia do generatora (po polsku):** kto, gdzie, poza, światło, kadr, czego unikać, które referencje, model i numer rundy. Pełny prompt (plik meta) na życzenie.
3. **Co dobre, co złe** (wyniki EVAL i FC).
4. **Opcje A/B/C**, każda z dwoma argumentami za i dwoma przeciw, oraz rekomendacja.
5. Odpowiedź bez litery ("okej, super") odczytaj jawnie i zapisz odczyt (BG-528).

## 10. Zakazy bezpieczeństwa
- Żadnych kluczy, tokenów ani sekretów w plikach i raportach (repo jest publiczne).
- Nic nie publikować przez Artifact ani na zewnątrz.
- Nie obchodzić blokad, bramek, limitów ani odmów kontroli: zatrzymaj się i opisz w raporcie (BG-524).
- Bez nazw urządzeń i identyfikatorów modeli w plikach.
- Bez wieku dziecka liczbowo (opisowo: "małe, głowa wyraźnie mniejsza od dorosłej").
- Nie generuj obrazów bez jawnego zlecenia i bramki; start generacji po "odblokowane".

## Odsyłacze
`media/grafika_seedream/`: `REJESTR_BLEDOW_GENERACJI_sc7_sc8.md`, `REJESTR_BLEDOW_GENERACJI_sc9_sc10_PROCES.md`, `LISTA_KONTROLNA_KARTY_UJECIA.md`, `WYTYCZNE_AGENTOW_GRAFIKA.md`, `AUDYT_KOMPLETU_SC7-10.md`. Dalej: `docs/produkcja/REJESTR_BLEDOW_E01.md`, `autobot/WYBORY_TRWALE.md`, `autobot/DECYZJE.md` (ECHO-250…314).

## ZERO · Kontrola po montażu odcinków 1–2

Przed zatwierdzeniem lokacji porównaj rzut z kamerami oraz widoki czterech ścian. Zidentyfikuj każde okno i widok za nim, drzwi i kierunek otwierania, lampy, sprzęty i meble. Oznacz krzesła i zapisz, które są zasłonięte lub poza kadrem. Sprawdź położenie ekranu względem klawiatury, zewnętrzna pokrywa laptopa pozostaje niezmienna przy wyłączeniu.

Zestaw zdjęcia według kolejności montażu. Sprawdź liczbę osób, tożsamość wchodzącej postaci, przebieg przedramienia do dłoni, kontakt palców z rekwizytem oraz odległości talerza i łyżki od krawędzi stołu z uwzględnieniem perspektywy. Porównaj obszary poza poprawką. Do PDF i generacji wybierz ten sam zatwierdzony wariant, także po powrocie do wcześniejszej wersji.

Stosuj [testy Q01–Q15](../../../docs/produkcja/QA_ODCINKI_01_02.md) oraz [mapę wersji](../../../docs/produkcja/ODCINKI_01_02_MONTAZ.md). Przy każdym błędzie zapisz ID ujęcia, wersję, objaw, pomiar, poprawkę, dowód po poprawce i wynik ponownego testu. Bez dowodu pozostaw WAIT. Akceptację właściciela odnotuj osobno. [Arkusz odcinka 3](../../../docs/produkcja/ODCINEK_03/KONTROLA_UJEC.tsv) służy jako wzór.

## ZERO · Pierwsza paczka referencji do każdej sceny

1. Najpierw postacie i pomieszczenia. Dla każdej powracającej osoby odszukaj zatwierdzone zdjęcia z wcześniejszych scen i użyj dokładnie tych samych plików. Zachowaj źródło, scenę, wersję i SHA. Bez ponownego generowania portretu. Brak pliku lub niepewny kanon zgłoś jako BLOCK dla tej pozycji.
2. Dla każdego pomieszczenia przygotuj jeden rzut z kamerami i cztery spójne widoki, po jednym na ścianę. Zweryfikuj wzajemne położenie wyposażenia, otworów, oświetlenia i widok za oknami. Nowe grafiki wykonuje Operator tylko przez projektowe API. Bez generatora czatu.
3. W każdym dispatchu niezależnego Ewaluatora umieść pełną, wypełnioną dla danego zdjęcia checklistę z pkt 6 skilla zero-weryfikacja-zdjec. Dodaj porównanie SHA powracających postaci z zatwierdzonymi oryginałami oraz porównanie czterech stron z rzutem. Ewaluator szuka błędów także poza obszarem poprawki. Wszystkie uwagi wracają do Operatora w Obronie, potem pełna ponowna ocena. Limit pięciu poprawek na zdjęcie po oryginale. Bez resetowania licznika. Po wyczerpaniu bez PASS zgłoś blokadę bez obrazu.
4. Tylko czysty PASS kieruj do osobnego Final Control. Pokaż właścicielowi kompletną paczkę zatwierdzonych wersji po FC. Dopiero potem przejdź do kadrów ujęć.


## ZERO • Obowiązkowa kontrola produkcji P1–P5

Scenę 12 (M15, salon Marty), w tym jej korekty i dogrywki, kończymy dotychczasową metodą. Zachowaj rzut, zatwierdzone referencje, kontrolę ciągłości, niezależną ocenę i Final Control. Nie wymagaj makiety 3D ani animowanej prewizualizacji. Ich brak w tej scenie nie powoduje WAIT ani FAIL.

[Standard P1–P5](../../../docs/produkcja/ZERO_P1_P5.md) i [karta ujęcia](../../../docs/produkcja/KARTA_P1_P5.md) obowiązują od kolejnego bloku po scenie 12. Przed generacją wymagaj rzutu i jednej makiety 3D. Porównaj W1–W4 z planem i portretami. Kontroluj styk nóg z podłogą, fronty szafek, widok przez otwór, stronę ekranu i kierunek sztućców. Przy korekcie nazwij maskę, wzorzec oraz wszystkie elementy chronione. Sprawdź również obszar poza maską.
