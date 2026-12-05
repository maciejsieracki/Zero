# ZERO-REF-002-referencje-miejsc-e01-anime

WYZWALACZ:  ECHO-075 (2026-12-05): wlasciciel zaakceptowal styl anime z probki (ECHO-074) i zlecil referencyjne obrazy miejsc pierwszych dziesieciu scen, kazde miejsce w czterech widokach "z czterech stron", do ponownego uzycia w pozniejszych scenach.
GOAL:       Istnieje zweryfikowana specyfikacja generowania obrazow referencyjnych miejsc pierwszych 10 sekwencji E01 w stylu anime: `docs/produkcja/referencje/R02_miejsca_E01_sc1-10_anime_spec.md` (katalog do przegladu wlasciciela) i `docs/produkcja/referencje/R02_miejsca_E01_sc1-10_anime_spec.json` (lista zadan dla skryptu): kazde miejsce z trwala nazwa, obrazem glownym i czterema widokami z czterech stron wyprowadzonymi z obrazu glownego, z gotowymi opisami EN, bez nowych faktow kanonu.
KONIEC:     PRAWDA gdy scenariusze S-RF1..S-RF6 z `autobot/SCENARIUSZE.md` (sekcja "Tematy ZERO-REF-001 i ZERO-REF-002") przechodza (dla tego tematu w wersji dla miejsc).

WEJSCIA (tylko odczyt; hierarchia: scenariusz E01 rank 1 > decyzje wlasciciela ECHO > dokumenty produkcyjne rank 4; scenariusz E01 jest w trakcie edycji (ZERO-KANON-002): NIE opieraj sie na numerach linii ani hashach scenariusza, tylko na nazwach sekwencji i decyzjach ECHO oraz tabeli `docs/produkcja/kanon/KANON_ZMIANY_E01_E02.md`):
 - `docs/produkcja/pakiet/A05_biblia_lokacji.md` (mapa pokrycia, karty lokacji, stale i zmienne elementy), `A02_przewodnik_wizualny.md`, `A06_biblia_rekwizytow_i_ciaglosci.md`;
 - `autobot/DECYZJE.md` (ECHO-050..060, -073, -074, -075);
 - probka stylu: `media/test_styl_anime/podglad/scena1_kadr_anime_01.jpg` (kadr otwarcia Sceny 1 w stylu docelowym) oraz portrety w tym samym katalogu; `media/test_styl_anime/gen.py`.
 - "pierwsze 10 sekwencji" (ECHO-074 pkt 3) = w kolejnosci pliku E01: Scena 1, Scena 2, Blok P1, Scena 3, Scena 4, Wstawka T-10, Scena 5, Blok P2, Scena 6, Wstawka T-7 (jesli wstawki medialne nie maja wlasnego miejsca, wpisz to jawnie i odeslij do miejsca, ktore pokazuja).

ZADANIE: (1) z A05 i scenariusza wypisz wszystkie MIEJSCA wystepujace w tych 10 sekwencjach (miejsce = trwala lokacja, ktora moze wrocic w pozniejszych scenach, np. ulica i budynek uczelni, centrum dyspozytorskie, laboratorium, szpital), scal powtorzenia tego samego miejsca w jedno z listą sekwencji; zachowaj trwale nazwy i ID wg A05 tam, gdzie istnieja; (2) dla kazdego miejsca: obraz GLOWNY (szeroki establishing, z samego opisu) i CZTERY WIDOKI "z czterech stron" (widok z kazdej z czterech stron miejsca, np. N/E/S/W lub przod/tyl/lewo/prawo tego samego miejsca, jawnie nazwane; jedno z nich moze pokrywac sie z kadrem glownym, wtedy opisz to i nie generuj duplikatu), wyprowadzone z obrazu glownego jako obrazu wejsciowego (to samo miejsce, ta sama architektura i swiatlo); (3) jesli scenariusz wymaga innej pory dnia lub stanu miejsca w tych sekwencjach (np. dzien/noc, przed/po), dodaj JEDEN dodatkowy wariant swiatla/stanu na miejsce, wyprowadzony z obrazu glownego, z uzasadnieniem w scenariuszu; (4) kazdy opis EN: blok stylu zgodny z probka (modern Japanese anime and manga style, clean line art, soft cel shading; swiatlo i barwy zgodne z paleta sceny wg A02), opis miejsca z A05, "czego NIE ma" (bez ludzi w kadrze, bez napisow i logo, bez dodatkowych rekwizytow spoza A05/A06), proporcje 16:9 (2560x1440); (5) JSON: lista zadan z polami `id`, `miejsce`, `rola` (glowny / widok_N / widok_E / widok_S / widok_W / wariant_swiatla), `prompt_en`, `size`, `reference_ids`, `out_path` (`media/referencje/miejsca/<id>.jpg`), `sekwencje` (w ktorych sekwencjach miejsce wystepuje), `status_zrodla`; (6) szacunek liczby obrazow i kosztu z zalozeniem NIEPOTWIERDZONYM 0,02-0,035 USD za obraz plus 0,008 USD za kazdy obraz wejsciowy; (7) pozycje bez zrodel oznacz BRAK DANYCH i zaproponuj jako PROPOZYCJA; nie wymyslaj faktow kanonu (G2, G3).

REGULA PRZECIW SAMOOSZUKIWANIU:
 - zakaz twierdzen z pamieci o API; zakaz generowania obrazow, wywolan API i sieci; zakaz sekretow; zakaz edycji poza allowlista; zywe pliki cytuj po identyfikatorach, bez hashy i numerow linii.

PROCEDURA NAPRAWCZA PRZY FAIL: Evaluator numeruje zarzuty; Operator odpowiada PRZYJMUJE/ODRZUCAM z dowodem; po werdykcie NAPRAW poprawia tylko wskazane miejsca.

ALLOWLISTA:
  - `docs/produkcja/referencje/R02_miejsca_E01_sc1-10_anime_spec.md`
  - `docs/produkcja/referencje/R02_miejsca_E01_sc1-10_anime_spec.json`
ZAKAZANE BEZWZGLEDNIE: `scenariusze/`, `autobot/`, `docs/analiza/`, `docs/research/`, `docs/produkcja/pakiet/`, `docs/produkcja/kanon/`, `media/`, `narzedzia/`, pozostale pliki, polecenia git zmieniajace stan (poza Integration), sekrety, siec.

MIEJSCE PRACY: `docs/produkcja/referencje/`
BAZA:          HEAD galezi roboczej
OBIEG:         Operator -> Evaluator (10 punktow) -> Obrona -> Final Control (per zarzut) -> Integration
RUNDA: rundy 1-3 z 3, Sonnet 5.5 (ECHO-042).
