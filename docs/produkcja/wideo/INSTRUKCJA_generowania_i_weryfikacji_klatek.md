# Instrukcja: generowanie i weryfikacja klatek (obrazów startowych i referencyjnych) — proces AutoBot (ECHO-155 i ECHO-215)

> **ZERO-DOC-12/R1** · Sprawdź cztery ściany, kamery, strony rekwizytów i kontakt palców. Porównaj pierwszą, środkową i ostatnią klatkę oraz momenty przesłonięć. W razie rozbieżności pierwszeństwo mają [decyzje montażowe](../../../docs/produkcja/ODCINKI_01_02_MONTAZ.md) i [testy Q01–Q15](../../../docs/produkcja/QA_ODCINKI_01_02.md). Starsze zatwierdzenia dotyczą ówczesnych wersji.


Dotyczy każdej sceny E01 i kolejnych odcinków. Polecenie właściciela (2026-12-07): „przygotuj instrukcję weryfikacji bardzo
szczegółową dla subagentów, jak będą generować zdjęcia, żeby wiedzieli, jak je mają generować i jak je mają weryfikować.
Poza tym dobrze było zastosować metodę AutoBot do weryfikacji. […] zaoszczędzi mi to mnóstwo pracy i opisywania, co jest nie tak”.

Do każdej sceny powstaje osobna **checklista sceny** (np. `CHECKLISTA_klatek_scena6.md`) z częścią B „konkretne ujęcia”.
Ta instrukcja jest wspólna; checklista sceny ją uzupełnia, nie zastępuje.

## 1. Role (AutoBot)

```
Orkiestrator (zlecenie + checklista) → OPERATOR (tworzy) → EVALUATOR (niezależna ocena)
FAIL → ten sam OPERATOR jako OBRONA poprawia wskazane błędy → niezależny EVALUATOR ocenia ponownie
CLEAR → odrębny FINAL CONTROL sprawdza dokładnie tę samą wersję → Orkiestrator przedstawia właścicielowi
```

| Rola | Kto | Robi | Nie robi |
|---|---|---|---|
| Orkiestrator | sesja główna | zlecenie z budżetem i zgodą właściciela, checklista sceny, rozmowa z właścicielem, ECHO | nie generuje, nie ocenia sam swojego zlecenia |
| Operator | subagent 1 | generuje klatki według kart ujęć, planszę, commit | **nie ocenia własnych klatek jako dowodu**, nie poprawia na własną rękę poza rundą poprawek |
| Obrona | ten sam subagent co Operator | odpowiada dowodem na każdy zarzut; poprawia wskazane miejsca i przekazuje nową wersję | nie zamyka sam zarzutów i nie zmienia kanonu |
| Evaluator | subagent 2 (inny niż Operator) | ogląda każdą klatkę od zera, w pełnej rozdzielczości i powiększeniach, wypełnia checklistę, werdykt per klatka | **nie czyta raportu Operatora przed oceną** (dostaje tylko pliki, karty i checklistę) |
| Final Control | subagent 3 (inny niż oba) | sprawdza, że werdykty opierają się na obrazach (wycinki/pomiary z identyfikacją pliku i werdykty per zarzut), że na planszy są najnowsze wersje, koszt, pliki, odrzucone w `odrzucone/` | nie wystawia „gotowe” — to robi orkiestrator |

**Limit dla klatek (ECHO-215): pięć ocenionych przebiegów na klatkę bez dodatkowej zgody właściciela, w granicach zatwierdzonego zlecenia i budżetu.** Pierwsza ocena wariantu to przebieg 1. Numeruj dalej bez resetu; powtórzenie wadliwego raportu bez nowej wersji, brak artefaktu lub awaria nie są nowym przebiegiem. To zastępuje wcześniejszy limit jednej poprawki z ECHO-155 tylko dla klatek, nie dla innych tematów. „Do skutku” nie znosi tej granicy: po wyczerpaniu każdej autoryzowanej puli (domyślnie po pięciu przebiegach), jeżeli klatka nadal nie przechodzi kontroli, wykonaj §5 pkt 5.

## 2. Operator — jak generować

1. **Przed generowaniem przeczytaj:** karty ujęć sceny (geografia, postacie, tabela ciągłości rekwizytów, „Kadr” i „Start”
   każdego ujęcia), scenopis wg audio sceny w scenariuszu, checklistę sceny i tę instrukcję. Obejrzyj referencje postaci i miejsc
   oraz klatki z już zaakceptowanych scen z tymi samymi postaciami/miejscem.
2. **Wejścia do generatora (tryb edycji, lista obrazów + polecenie, 1708×960, styl serialu):** zawsze referencja postaci
   (właściwa poza: 3/4 lewo, profil, tył…), referencja miejsca dopuszczona w karcie (NIGDY wariantów z błędną mapą itd.),
   a dla ujęć z tego samego miejsca — wcześniej wygenerowany obraz stanowiska/pomieszczenia jako wzór ciągłości.
3. **Polecenie (po angielsku) zawiera zawsze:**
   - plan i kąt kamery, wysokość, w której połowie kadru jest postać i w którą stronę patrzy;
   - wygląd postaci z referencji (fryzura, strój) i **wszystkie rekwizyty spoza referencji** (np. słuchawki, telefon, w której
     ręce, przy którym uchu, mikrofon po której stronie);
   - stan rekwizytów dokładnie wg tabeli ciągłości na START ujęcia;
   - „EXACTLY ONE person in the foreground … appears ONCE … nobody close to the camera”;
   - „mouth closed”; „five fingers on each hand”; „no readable text, letters or numbers anywhere”; „no logos”;
   - elementy, które NIE mogą wystąpić (z kolumny „NIGDY”/„Nie może być” checklisty);
   - światło i pora dnia sceny.
4. **Jeden obraz na klatkę w pierwszym przebiegu.** Nie regeneruj sam. Zapisz meta (polecenie, wejścia, koszt).
5. **Plansza do akceptacji:** wszystkie klatki w kolejności ujęć, **duży biały podpis na czarnym pasku** (właściciel nie widzi
   małych ani żółtych napisów), np. „UJ7-05 Hej. Co tam?”.
6. **Nazwy:** `<ujęcie>_start.jpg`, poprawki `_v2`, `_v3`; nigdy nie nadpisuj; odrzucone do `klatki/odrzucone/`.
7. **Koszt:** licz każde wywołanie; zatrzymaj się przed przekroczeniem budżetu ze zlecenia.

## 3. Evaluator — jak weryfikować

1. Dostajesz: ścieżki klatek, karty ujęć, checklistę sceny, referencje. **Nie czytasz raportu ani meta Operatora przed
   werdyktem** (polecenie generatora to nie dowód, że obraz go spełnia).
2. Każdą klatkę oglądaj: całość w pełnej rozdzielczości + powiększenia (wycinki 2–3×) twarzy/ust, każdej dłoni, każdego
   telefonu/rekwizytu, ekranów i telebimu, krawędzi kadru i tła. Wycinki zapisuj w katalogu roboczym (nie w repo).
3. Wypełnij checklistę A (ogólne), B (to ujęcie), C (seria) — każda pozycja OK / FAIL / UWAGA, przy FAIL **gdzie** w kadrze
   (np. „lewa dłoń, dolna prawa ćwiartka, 6 palców”).
4. **Porównuj klatki ze sobą:** ta sama postać (twarz, fryzura, strój), to samo stanowisko i rekwizyty, ta sama pora dnia,
   kamera po tej samej stronie osi; stan rekwizytów na starcie ujęcia N zgodny z końcem ujęcia N−1 wg tabeli ciągłości.
5. Werdykt per klatka: **PASS** (wszystko OK), **FAIL** (choć jeden punkt krytyczny), **PASS-WITH-NOTES** (tylko drobne,
   nieistotne dla wideo). Do Final Control przekazuj klatkę wyłącznie ze statusem CLEAR: wszystkie obowiązkowe kontrole zakończone, brak otwartych zarzutów. Uwaga może pozostać informacją, jeżeli nie dotyczy niespełnionego wymagania. Przy FAIL podaj polecenie poprawki i dowód.
6. **Krytyczne zawsze (FAIL):** druga/zdublowana postać; zła liczba palców lub zlane dłonie; rekwizyt w złej ręce/uchu/
   miejscu; rekwizyt, którego nie powinno być, lub brak wymaganego; czytelny tekst; otwarte usta w klatce startowej;
   postać w złej połowie kadru lub zły kierunek patrzenia; zły plan/kąt względem karty; niezgodna mapa/ekran; otwarte drzwi,
   które mają być zamknięte; wygląd postaci niezgodny z referencją; artefakt rzucający się w oczy (przenikanie, podwójny obiekt).

## 4. Reguły przeciw samooszukiwaniu (z błędów tego projektu)

| Zakaz | Skąd (zaobserwowany błąd) |
|---|---|
| Uznawać klatkę za dobrą, bo „polecenie to opisywało” | generator wielokrotnie ignorował polecenia (szczypanie zamiast głaskania, zła ręka) |
| Oceniać miniaturę bez powiększeń dłoni i rekwizytów | lewa/prawa dłoń zamienione; dodatkowe palce; przedmiot w dłoni zmieniający się |
| Sprawdzać tylko jedną klatkę bez porównania z sąsiednimi | laptop/monitor zmieniający się między ujęciami (wstawka T−10, UJ6-04); mapa zasłaniająca kadr (UJ3-01) |
| Przepuszczać „drobne” różnice mebli i drzwi | drzwi przesuwne zamiast skrzydłowych z klamką; fotel bez podłokietników; drzwi różne na korytarzu |
| Przepuszczać tekst „bo nieczytelny w miniaturze” | generator psuje napisy; w powiększeniu pojawiają się pseudo-litery |
| Akceptować mapę/ekran o innym kolorze lub kształcie | w referencjach sali istnieją warianty z mapą Japonii i pomarańczową |
| Liczyć postacie tylko na pierwszym planie | statyści podobni do głównej postaci tworzą „drugą Martę” |
| Przyjąć, że rekwizyt „gdzieś jest” | rekwizyty pojawiały się znikąd lub znikały (słuchawki, telefon) |
| Zgłaszać właścicielowi bez własnej, pełnej kontroli | właściciel prosił, by nie musiał sam wyszukiwać i opisywać błędów |

## 5. Obrona i ponowna ocena klatki

1. Evaluator działa jak adwokat diabła: szuka sprzeczności z kartą i nowych regresji, nadaje zarzutom stałe ID i wskazuje dowód. Brak dowodu wykonania obowiązkowego sprawdzenia nie jest CLEAR.
2. Orkiestrator przekazuje FAIL temu samemu Operatorowi w roli Obrony. Obrona odpowiada per zarzut, poprawia uzasadnione miejsca, zachowuje poprawne elementy i przekazuje nową wersję z dowodami według §5a checklisty. Akceptowane klatki nie wracają do generowania.
3. Niezależny Evaluator ponownie ocenia poprawioną klatkę i właściwych sąsiadów pod kątem ciągłości. Każdy nadal otwarty zarzut wraca do Obrony, póki jest dostępny przebieg; nowy błąd otrzymuje własne ID.
4. Dopiero po CLEAR osobny Final Control sprawdza dokładnie te same pliki po hashach. Jeżeli wykryje błąd, klatka wraca do Obrony i ponownej niezależnej oceny, o ile został przebieg.
5. Jeżeli po wyczerpaniu aktualnie autoryzowanej puli klatka nadal nie przechodzi kontroli, ustaw BLOCK i przekaż właścicielowi w punktach: wcześniejsze błędy i co poprawiono, wynik kolejnych przebiegów oraz ostatni otwarty bloker z dowodem. Nie pokazuj klatki jako gotowej. Każda dodatkowa pula (maks. pięć przebiegów dla wskazanej klatki) wymaga osobno zarejestrowanej, jawnej zgody właściciela ze wskazaniem klatki i zakresu; licznik zachowuje ciągłość. Taka zgoda nie odwołuje ogólnie ECHO-202, nie odblokowuje D2/D6 ani nie zmienia budżetu, dostawców lub zasad wideo.

## 6. Final Control — co sprawdza

1. Każdy werdykt Evaluatora wskazuje konkretne miejsce w obrazie (nie ogólnik).
2. Na planszy są właściwe (najnowsze) wersje, podpisy duże, białe na czarnym pasku, kolejność ujęć.
3. Pliki istnieją, nic nie zostało nadpisane, odrzucone są w `odrzucone/`, meta zapisane.
4. Koszt łączny ≤ budżet ze zlecenia; zgadza się z sumą wywołań.
5. Każda klatka na planszy ma CLEAR na dokładnie tej wersji i SHA-256. Klatki zatrzymane na BLOCK zgodnie z §5 wymień osobno, nie pokazuj ich jako gotowych.

## 8. Geografia miejsca — sprawdzana ZAWSZE (polecenie właściciela, ECHO-155)

Właściciel: „ilości drzwi w danych scenach, rozstawienie mebli, położenie okna, gdzie są klamki, jak wchodzą. To wszystko jest
mega ważne. […] zwróć uwagę na wszystkie błędy, które do tej pory mieliśmy, i to trzeba zawsze weryfikować.”

Przed generowaniem Operator, a przed oceną Evaluator, spisują z kart ujęć i referencji **mapę miejsca** (tabela w raporcie):

| Element | Co zapisać i sprawdzić w każdej klatce |
|---|---|
| Drzwi | ile ich jest w pomieszczeniu/korytarzu i na której ścianie; rodzaj (skrzydłowe na zawiasach / przesuwne / szklane); po której stronie zawiasy i klamka; rodzaj klamki (dźwignia / pochwyt pionowy / gałka); czytnik kart; czy otwarte czy zamknięte w danym ujęciu; czy wszystkie jednakowe, jeśli mają być jednakowe |
| Okna | na której ścianie, po której stronie kadru przy danym kącie kamery; kierunek światła słonecznego |
| Meble | układ (rzędy biurek, gdzie stoi biurko postaci, krzesła — z podłokietnikami czy bez, na kółkach czy nie); liczba monitorów; co stoi na blacie i gdzie |
| Ekrany / telebim / mapy | co pokazują, kolor, położenie w pomieszczeniu |
| Wejście postaci | skąd postać wchodzi/wychodzi (które drzwi, z której strony kadru) — spójne z poprzednim i następnym ujęciem |
| Oś kamery | po której stronie osi akcji jest kamera; nie przeskakuje między ujęciami |

Każda klatka: zgodność z tą mapą przy danym kącie kamery (np. okna z prawej sali → przy kamerze od strony telebimu okna wypadają
po stronie wynikającej z planu, nie losowo). Liczba drzwi, ich strona i klamki muszą się zgadzać **co do sztuki**.

## 9. Rejestr dotychczasowych błędów — czytać przed każdą serią

Operator i Evaluator czytają w całości `INSTRUKCJA_unikanie_bledow_generowania_wideo.md` (zwłaszcza §2 ciągłość postaci
i rekwizytów, §3 kamera i „urwana klatka”, §12 rejestr błędów scen 0–1, dodatki ECHO-103, §15 zdublowane części ciała,
§17 łańcuch klatek, §18–19 drzwi) i sprawdzają każdy opisany tam błąd w nowych klatkach. Najczęstsze dotąd:

- zdublowane postacie lub części ciała (druga osoba podobna do bohatera, trzecia dłoń);
- zamiana lewej/prawej ręki lub ucha; rekwizyt pojawiający się znikąd lub znikający;
- drzwi: przesuwne zamiast na zawiasach, klamka po złej stronie, różne drzwi tam, gdzie mają być jednakowe, otwarte zamiast zamkniętych, przechodzenie przez drzwi/ścianę;
- meble: krzesło bez podłokietników zamiast z dwoma, fotel bez kółek, przedmioty przenikające przez blat;
- ekrany: monitor zamieniający się w laptopa, pseudo-napisy, mapa w złym kolorze lub złego kraju;
- przedmiot w kadrze zasłaniający pół obrazu (mapa w UJ3-01);
- usta otwarte lub mówiące poza oknem mowy; mikrofon/dłoń zasłaniające usta;
- ten sam kadr w dwóch kolejnych ujęciach („urwana klatka”), przeskok osi kamery.
Każdy nowy błąd znaleziony przez Evaluatora lub właściciela dopisuje orkiestrator do rejestru błędów i do tej listy.

**Pełny rejestr błędów E01:** `docs/produkcja/REJESTR_BLEDOW_E01.md`; **[checklisty kontroli E01](../CHECKLISTY_KONTROLI_E01.md)** (klatki, wideo, audio, montaż, geografia miejsca, mimika) — lektura obowiązkowa dla Operatora i Evaluatora przed każdą serią.

## 7. Raport do orkiestratora (każda rola, ≤ 400 słów)

```
STATUS: PASS | PASS-WITH-NOTES | FAIL | CLEAR | BLOCK
PRZEBIEG: <numer ciągły>; WERSJA: <plik i SHA-256>
TEMAT:  <np. E01-KLATKI-S6>
GOAL:   <jedno zdanie>
ZMIANY: <pliki>
TESTY:  <checklista, ID zarzutu, oczekiwane → zaobserwowane → dowód → werdykt>
KOSZT:  <USD>
NASTĘPNY KROK: <runda poprawek / Final Control / właściciel>
```

## 10. Dopisek PROCES-013 (2026-12-07) — nowe błędy klatek i generowanie przez API GPT

Ślad zmian: dopisek tematu ZERO-E01-PROCES-013 (polecenie właściciela w pauzie ECHO-201); wcześniejsze sekcje bez zmian.
Błędy zaobserwowane w klatkach sceny 6, wstawki T−10 i referencji sali PSE — pełne wpisy w `docs/produkcja/REJESTR_BLEDOW_E01.md`
(B-182…B-193), punkty kontrolne w `docs/produkcja/CHECKLISTY_KONTROLI_E01.md` sekcja 5a (K-23…K-35) i 5f (KK-01, KK-03).

Operator — przed poleceniem:
1. Tabela rekwizytów z LICZBĄ sztuk, modelem i orientacją na każde ujęcie (2 kartki, 1 telefon stacjonarny, smartfon ekranem w dół…); w poleceniu „exactly N …, no other …” (B-183, B-184).
2. Pełna sala = każde krzesło zajęte, nikt nie stoi, statyści niepodobni do bohaterów; wolne tylko miejsce ustalone w ECHO (B-182).
3. Strony w układzie KADRU („frame-left/right”, „strona bliższa kamerze”), anatomiczne tylko dodatkowo (B-185).
4. Tło zbliżeń z klatki kanonicznej sceny, nie z referencji z dwuznacznym elementem („the ONLY map screen is …”) (B-186).
5. „Blank keys, no letters, no digits, no logos”; teksty do czytania tylko w montażu (B-187, K-35).
6. Kadr detalu: gdzie stoi kamera, co przy której krawędzi, czego nie ma w kadrze (B-188).
7. Poprawka = edycja lokalna (albo bezpłatne przycięcie/retusz); po edycji porównanie z poprzednią wersją i z oryginałem w miejscu łatki (B-189, B-190, B-191).
8. Edycja hurtowa: tabela plik → scena → kanon; pliki z innym kanonem wyłączone (B-192).
9. W poleceniu postaci zwróconej do kamery/rozmówcy: „no bow, no head bow” (B-193).

Evaluator — dodatkowo: liczenie krzeseł/osób/rekwizytów na pełnej klatce, tabela lewo/prawo, liczba ekranów z mapą, dwa porównania w natywnej rozdzielczości według K-31 w §5a [checklisty E01](../CHECKLISTY_KONTROLI_E01.md) (tam obowiązujące progi), profile jasności łatek.

Generowanie przez API GPT (ECHO-201): test na jednym obrazie i potwierdzony koszt/limit przed pierwszą serią; wejście = referencja postaci + klatka kanoniczna sceny; pętla poprawek z limitem z §1 nie zwalnia z oceny — każda wersja `_vN` przechodzi Evaluatora wg sekcji 5a; nic nie nadpisujemy (stare do `odrzucone/`).

Uzupełnienie (runda 2 PROCES-013): zdjęcia (klatki, referencje) wyłącznie przez API GPT; płatna generacja obrazu u innego dostawcy = FAIL; od ECHO-202 grafika i wideo wstrzymane do odwołania (punkt PR-06). Wyjątek zaakceptowany: uśmiech prezenterki T−10 UJ6-02 (Q31 = A, ECHO-193/196; KK-04) — nie zgłaszać.

## 11. Dopisek GRAF-API-003 (2026-12-10) — błędy z weryfikacji paczki 02 sc. 7–8

Ślad zmian: dopisek tematu GRAF-API-003-reguly-P02; wcześniejsze sekcje bez zmian. Źródło: `media/grafika_api/2026-12-10_weryfikacja_P02/FC_P02.md` p. 7 (claude/grafika-api f566db1) i decyzja orkiestratora 2026-12-10 (f1a8ded). Pełne wpisy: `docs/produkcja/REJESTR_BLEDOW_E01.md` (B-239…B-242, dopis do B-112); punkty kontrolne: `docs/produkcja/CHECKLISTY_KONTROLI_E01.md` §5a „Uzupełnienie 2026-12-10” (K-47…K-52).

**B-239 — rysunek na tablicy cofa się do wcześniejszego stanu**
- Stan tablicy: stan A w UJ8-01 i na klatce startowej UJ8-02; przejście A→B w klipie UJ8-02; stan B na końcu UJ8-02 i na każdej klatce od UJ8-03 do UJ8-19 (karta P2 §3, wiersz „Schemat na tablicy”; brief §4.1 „Ciągłość” i blok 2 „tablica w stanie A na starcie”).
- GENEROWANIE — rób: w prompcie każdego ujęcia ze stanem B wpisz dosłownie „board state B: the schematic now HAS one short extra white chalk arrow between the two central rectangles and one small yellow correction mark next to it” (brief, blok 18 UJ8-19; schemat jak w UJ8-01: „same schematic”); wycinek tablicy jako wejście dołączaj tylko z klatki stanu B przyjętej przez FC.
- GENEROWANIE — nie rób: nie generuj tablicy bez opisu stanu; nie dołączaj jako wzorca klatek z BLOCK (w paczce 02 nie ma przyjętej klatki stanu B).
- WERYFIKACJA — sprawdź: wycinek tablicy ×3 z opisem stanu B (brief blok 18, karta P2 §3): jedna biała strzałka między dwoma środkowymi prostokątami, jeden mały żółty znak obok, brak liter i pseudo-znaków; prostokąty jednakowe we wszystkich klatkach stanu B paczki i zgodne z UJ8-01 przyjętą przez FC (brak przyjętej = WAIT). Różnica = FAIL K-47/K-07; tablica nieczytelna = WAIT.

**B-240 — postać poza przypisanym miejscem**
- GENEROWANIE — rób: każdej postaci podaj kotwicę miejsca względem stałych obiektów i to, co ma za plecami i po bokach, np. „within arm's reach of the board surface, between the board and the chairs; chairs behind them”, „the back chair between the table and the dresser, dresser directly behind him; the doorway-side chair stays empty”, „seated centred in front of her two monitors, her own desk telephone to her RIGHT, keyboard directly in front of her”; dołącz przyjęte sąsiednie ujęcie tego miejsca.
- GENEROWANIE — nie rób: nie podawaj samej odległości od kamery („nearer to the camera, about 3 m”), samej strony kadru ani ogólnika („facing her monitors”).
- WERYFIKACJA — sprawdź: tabela „postać → kotwica → co za plecami / po lewej / po prawej (anatomicznie)” obok sąsiedniego ujęcia; x środka głowy vs środek kotwicy: odchyłka > ½ szerokości monitora lub krzesła = FAIL; mebel między postacią a obiektem akcji = FAIL; rekwizyt po innej stronie postaci niż w karcie = FAIL (K-48). Wskazówka K4 (decyzja orkiestratora 2026-12-10 (f1a8ded)): „ok. 0,5 m od siebie” = odstęp środków siedzisk (krzesła prawie obok siebie, wąska szczelina); „barki prawie się stykają” dotyczy siedzących postaci, nie krzeseł.

**B-241 — eksport z cyfrowego zbliżenia małego wycinka**
- GENEROWANIE — rób: generuj plan docelowy natywnie. Gdy karta wprost przewiduje wycinek: zapisz prostokąt `[x0,y0,x1,y1)`, skalę, metodę próbkowania, SHA-256 pliku natywnego i dołącz plik natywny do paczki.
- GENEROWANIE — nie rób: nie eksportuj z cyfrowego zbliżenia małego wycinka, jeśli karta ujęcia wprost tego nie przewiduje — ZABRONIONE (decyzja orkiestratora 2026-12-10 (f1a8ded)).
- WERYFIKACJA — sprawdź: rozmiar natywny vs eksport i współczynnik skali (szerokość eksportu / szerokość wycinka). Eksport z cyfrowego zbliżenia małego wycinka bez przewidzenia w karcie ujęcia = BLOCK (decyzja orkiestratora 2026-12-10 (f1a8ded)). Próg (decyzja orkiestratora 2026-12-10, wariant A (autobot/DECYZJE.md, commit 581464d)): skala > ×1,5 przy cyfrowym zbliżeniu albo wycinku, którego karta nie przewiduje = BLOCK; skala od ×1 do ×1,5 dozwolona pod warunkiem, że w paczce jest zapisana skala i dołączony plik natywny — jeśli ich brak, WAIT procesowy (ECHO-215) do czasu uzupełnienia paczki (decyzja orkiestratora 17309b6 pkt 4 oraz KOREKTA 2 zlecenia GRAF-API-003; K-52); skala = długość boku eksportu / długość boku użytego wycinka natywnego. Uzasadnienie: natywne wyjście generatora (np. 1536×1024) wymaga ok. ×1,25 do 1920×1080. Kontrola niezależna „zmniejsz ×1,5 i wróć”: obraz w odcieniach szarości (PIL `convert('L')`), zmniejszenie 1920×1080 → 1280×720 i powiększenie z powrotem do 1920×1080 filtrem Lanczos (PIL `Image.LANCZOS`) w obu krokach; wskaźnik = średnia \|eksport − wynik\| w skali 0–255; < ok. 0,5 = obraz przeskalowany (P02 tą metodą: klatki natywne 0,74–2,05; UJ8-21 0,39; UJ9-15/-17 0,29–0,30 — pomiar powtórzony w GRAF-API-003 r2) (K-49).

**B-242 — CLEAR mimo uwag przypisanych do rejestru (reguła oceny)**
- OCENA — rób: widoczna na obrazie uwaga z numerem B-xxx/K-xx = FAIL danego punktu i werdykt BLOCK (ECHO-215 pkt 2: widoczna regresja = FAIL).
- OCENA — nie rób: nie obniżaj wagi uwagi z powodu powiększenia potrzebnego do jej zobaczenia; nie wystawiaj „CLEAR z uwagami” z uwagą przypisaną do rejestru.
- WERYFIKACJA (Final Control) — sprawdź: w każdym CLEAR wyszukaj w uwagach „B-” i „K-”; każde trafienie obejrzyj na wskazanym wycinku; potwierdzony ślad = FAIL oceny (K-50).

**Dopis do B-112 / K-17 — próg ust w planach średnich (decyzja orkiestratora 2026-12-10 (f1a8ded))**
- GENEROWANIE — rób: w klatkach z mową (okno mowy z karty) kadruj tak, by szerokość ust od kącika do kącika ≥ ok. 40 px w eksporcie 1920×1080; ok. 29 px w ujęciach dwuosobowych, w których karta przewiduje „usta małe” (ECHO-226). Ślad: było „kadruj tak, by wycinek ust miał ≥ ok. 40 px wysokości w 1920×1080.” → jest „kadruj tak, by szerokość ust od kącika do kącika ≥ ok. 40 px w eksporcie 1920×1080; ok. 29 px w ujęciach dwuosobowych, w których karta przewiduje „usta małe” (ECHO-226)” (decyzja orkiestratora 2026-12-10, nota 48eb079 (K-17/K-51, wariant C)).
- GENEROWANIE — nie rób: nie oddawaj klatki z mową z ustami poniżej progu.
- WERYFIKACJA — sprawdź: zmierz w px szerokość ust od kącika do kącika ≥ ok. 40 px w eksporcie 1920×1080; ok. 29 px w ujęciach dwuosobowych, w których karta przewiduje „usta małe” (ECHO-226) (wycinek ×3). Mowa i usta poniżej progu = BLOCK (B-112). Bez mowy i usta poniżej progu: sprawdź tylko, czy usta są zamknięte i nieruchome (K-51). Ślad: było „zmierz wysokość ust w px w eksporcie 1920×1080 (wycinek ×3). Mowa i < ok. 40 px = BLOCK (B-112). Bez mowy i < ok. 40 px: sprawdź tylko, czy usta są zamknięte i nieruchome (K-51).” → jest brzmienie powyżej (decyzja orkiestratora 2026-12-10, nota 48eb079 (K-17/K-51, wariant C)).

**Zawartość paczki od wykonawcy (lista elementów: decyzja orkiestratora 2026-12-10 (f1a8ded); B-241, B-242, ECHO-215)**
- GENEROWANIE — rób: każda paczka zawiera plik natywny prosto z generatora (przed eksportem), maski i łaty retuszu (jeśli były), prompt i negatyw dosłownie, parametry oraz SHA-256 każdego pliku.
- GENEROWANIE — nie rób: nie przekazuj samego eksportu ani streszczenia promptu.
- WERYFIKACJA — sprawdź: lista plików paczki pozycja po pozycji i `sha256sum -c`; brak któregokolwiek elementu = WAIT procesowy (ECHO-215), klatka niezweryfikowalna, do czasu uzupełnienia paczki (decyzja orkiestratora 17309b6 pkt 4 oraz KOREKTA 2 zlecenia GRAF-API-003; K-52).

### Dopisek GRAF-API-013 (2026-12-10) — metoda z paczki, ręka, kadr

Ślad zmian: dopisek tematu GRAF-API-013-reguly-metoda-reka-kadr; wcześniejsze sekcje bez zmian. Źródła: GRAF-API-006 EVAL_a N1 (566bfe0) i FC §6 (9d8979f); GRAF-API-009 FC §2b, §3a, §5 (4fc22ab); paczka poprawek 01 §0.4, §0.5 i §3.3(c); decyzja orkiestratora 2026-12-10 (PORZADKI-sc7-sc8-04, zlecenie 00a6b04: pełna regeneracja, R5 UJ8-11 tylko jako wzór kadru); reguła FAIL za metodę: według wiadomości orkiestratora do sesji graficznej 2026-12-10 (zlecenie GRAF-API-013 pkt 3). Przykład naruszenia: UJ8-11 v2 i przekazanie Dot 21ffa34 („wyłącznie w masce ust”). Pełne wpisy: `docs/produkcja/REJESTR_BLEDOW_E01.md` (B-243, dopisy 2026-12-10 do B-227 i B-185); punkty kontrolne: `docs/produkcja/CHECKLISTY_KONTROLI_E01.md` §5a „Uzupełnienie 2026-12-10 (2): GRAF-API-013” (K-53…K-55).

**B-243 — metoda poprawki inna niż zapisana w paczce (sprawdzać jako pierwsze)**
- GENEROWANIE — rób: stosuj dokładnie metodę z paczki poprawek (typ poprawki w tabeli i punkt (c) klatki) albo z późniejszej decyzji orkiestratora z commitem, która ją jawnie zmienia. Dokument wykonawcy (raport, MANIFEST, `_produkcja.md`, przekazanie) nie zmienia metody. Gdy uważasz inną metodę za lepszą, zgłoś DECISION_REQUIRED przed generowaniem. W MANIFEST i `_produkcja.md` zapisz metodę tymi samymi słowami co paczka.
- GENEROWANIE — nie rób: nie zastępuj „full regeneration, no masks” łatą maską (UJ8-11 v2 „mouth-only pass”; przekazanie Dot 21ffa34 zapowiada kolejną poprawkę tą samą metodą, „wyłącznie w masce ust” — to naruszenie, nie zmiana metody), nie łataj własnego przebiegu pośredniego i nie oddawaj go jako wykonania paczki. Bez decyzji orkiestratora dozwolona jest tylko zmiana, którą przewiduje sama paczka (§0.5 i punkty (c)/(g) klatki: przejście z lokalnej edycji na pełną regenerację).
- WERYFIKACJA — sprawdź (przed oceną pikseli): metodę z paczki i not obok metody z MANIFEST/`_produkcja.md` oraz pliki. Przy pełnej regeneracji: brak maski, łaty, bazy do edycji i zdania EDIT SCOPE, a porównanie z poprzednim przebiegiem tej klatki nie pokazuje kadru identycznego poza małym obszarem. Przy lokalnej edycji: baza, maska i diff według §0.4. Niezgodność = FAIL (BLOCK) niezależnie od wyglądu (według wiadomości orkiestratora do sesji graficznej 2026-12-10 (zlecenie GRAF-API-013 pkt 3)); brak zapisu metody = WAIT procesowy (K-52, K-55).

**Dopis do B-227 — kadr zbliżony lub przycięty pod próg ust**
- GENEROWANIE — rób: wklej prompt bloku i jego negatyw dosłownie; gdy próg ust K-17/K-51 jest nieosiągalny w planie z karty, zatrzymaj się i zgłoś DECISION_REQUIRED.
- GENEROWANIE — nie rób: nie zmieniaj kamery, planu, skali ani rozmieszczenia postaci i nie przycinaj ani nie zbliżaj kadru (także cyfrowo, B-241) w celu spełnienia progu ust (UJ8-27 R3/R4: „NOT an establishing master shot… frame Vera and Aga at knees”). Na START/END bez okna mowy próg ust nie obowiązuje (dopis do B-112).
- WERYFIKACJA — sprawdź: plan i skalę wobec karty (kto najbliżej kamery, linia cięcia każdej postaci, obiekty wymagane w całości) oraz wykonany prompt zdanie po zdaniu wobec bloku. Dodane zdanie o kamerze lub planie bez noty orkiestratora = FAIL V-51/K-19; plan lub skala inne niż w karcie = FAIL K-53, niezależnie od ust.

**Dopis do B-185 — pomylona ręka (ramię od strony kamery)**
- GENEROWANIE — rób: podaj rękę anatomicznie i w układzie kadru, gdy postać jest zwrócona tyłem lub profilem w głąb (np. „pen in her RIGHT hand, the hand on the far side from the camera”).
- GENEROWANIE / OCENA — nie rób: nie ustalaj ręki po stronie kadru ani po tym, która ręka jest lepiej widoczna; ramię z barku od strony kamery nie jest automatycznie prawą ręką (UJ9-01 r7 i v2: długopis w LEWEJ; fałszywe TRUE V-22 w EVAL P02-d, przeoczenie w FC_P02).
- WERYFIKACJA — sprawdź: (1) które ucho widać, czyli która strona twarzy jest bliżej kamery; (2) z którego barku wychodzi ramię (bark od strony kamery = strona widocznego ucha); (3) wycinek ×3 ramię–łokieć–dłoń ze współrzędnymi barku, łokcia i dłoni; (4) tabela „ucho → strona bliższa kamerze → bark → ręka anatomiczna → karta”. Niezgodność = FAIL K-54/K-27; ciąg nieprześledzalny = WAIT. FC sprawdza rękę niezależnie, także przy BLOCK z innego powodu.
