# ZERO-REF-001-referencje-postaci-e01-anime

WYZWALACZ:  ECHO-075 (2026-12-05): wlasciciel zaakceptowal styl anime z probki (ECHO-074) i zlecil referencyjne obrazy wszystkich postaci E01 w kazdym wieku, do akceptacji.
GOAL:       Istnieje zweryfikowana specyfikacja generowania obrazow referencyjnych postaci E01 w stylu anime: `docs/produkcja/referencje/R01_postacie_E01_anime_spec.md` (katalog do przegladu wlasciciela) i `docs/produkcja/referencje/R01_postacie_E01_anime_spec.json` (lista zadan dla skryptu), obejmujaca kazda postac z twarza i kazdy wariant wieku, z jednym rdzeniem twarzy na osobe, lancuchem referencji obrazu i gotowymi opisami EN, bez nowych faktow kanonu.
KONIEC:     PRAWDA gdy scenariusze S-RF1..S-RF6 z `autobot/SCENARIUSZE.md` (sekcja "Tematy ZERO-REF-001 i ZERO-REF-002") przechodza.

WEJSCIA (tylko odczyt; hierarchia: scenariusz E01 rank 1 > decyzje wlasciciela ECHO > dokumenty produkcyjne rank 4; sprzecznosci zapisuj jawnie z dwoma cytatami, nie rozstrzygaj; scenariusz E01 jest w trakcie edycji (ZERO-KANON-002): wiec NIE opieraj sie na numerach linii ani hashach scenariusza, tylko na nazwach sekwencji i na decyzjach ECHO-050..060 oraz tabeli `docs/produkcja/kanon/KANON_ZMIANY_E01_E02.md`):
 - `docs/produkcja/pakiet/A03_biblia_postaci.md` (rejestr CH-01..CH-30, karty, sekcja 8 ZR-xx z gotowymi opisami fotorealistycznymi, sekcja 9, zasady W-1..W-7 i RF-Z1..Z9) i `A02_przewodnik_wizualny.md`, `A04_arkusze_glosow.md`;
 - `docs/produkcja/kanon/KANON_ZMIANY_E01_E02.md`, `autobot/DECYZJE.md` (ECHO-050..060, -073, -074, -075);
 - probka stylu: `media/test_styl_anime/podglad/` (karolina_anime_01.jpg, michal_anime_01.jpg, scena1_kadr_anime_01.jpg) — WZORZEC STYLU; opis uzytych polecen: `media/test_styl_anime/gen.py` i odczyt w ECHO-074/-075; test lancucha referencji: obraz wejsciowy przekazany modelowi (Michal, widok 3/4 lewo) utrzymal twarz, wlosy, sweter i dinozaura.

ZADANIE: (1) z A03 i scenariusza E01 (po decyzjach ECHO) ustal liste osob z twarza i wszystkich wariantow wieku (np. Vera 35 i 49 wg ECHO-051, Wolska Anna 51 wg ECHO-052, Karolina ciemne wlosy do ramion i zielona kurtka wg ECHO-060; pomijaj postacie bez twarzy wg A03 RF-Z7, z uzasadnieniem); (2) dla kazdej osoby jeden rdzen twarzy opisany jednym blokiem tekstu; zmieniaja sie tylko wiek, wlosy i ubior; (3) dla kazdego wariantu: obraz GLOWNY (twarz z przodu; pierwszy wariant osoby z samego opisu, kolejne warianty wieku z obrazu glownego pierwszego wariantu jako referencji), potem 3/4 w lewo, 3/4 w prawo i pelna sylwetka z przodu wyprowadzone z obrazu glownego tego wariantu; (4) kazdy opis EN: blok stylu zgodny z probka (modern Japanese anime and manga style, clean line art, soft cel shading, plain light-grey studio background, soft even daylight), opis postaci i ubioru w formie "co ma i czego NIE ma" (np. bez torby, bez biżuterii/kolczykow, o ile nie wynika ze zrodel), bez tekstu i logo, bez innych osob; (5) JSON: lista zadan z polami `id`, `osoba`, `wariant_wieku`, `rola` (glowny / 3_4_lewo / 3_4_prawo / sylwetka), `prompt_en`, `size` (portret 1728x2304), `reference_ids` (id wczesniejszych zadan jako obrazy wejsciowe; lista pusta tylko dla pierwszego obrazu glownego osoby), `out_path` (`media/referencje/postacie/<id>.jpg`), `status_zrodla` (zrodlo opisu i oznaczenie PROPOZYCJA tam, gdzie zrodla milcza); (6) szacunek liczby obrazow i kosztu z zalozeniem NIEPOTWIERDZONYM 0,02-0,035 USD za obraz plus 0,008 USD za kazdy obraz wejsciowy; (7) pozycje, w ktorych kanon milczy lub jest otwarta decyzja wlasciciela (np. wyglad Piotra, Dabrowskiego, wiek-warianty bez zrodel), oznacz BRAK DANYCH i zaproponuj opis jako PROPOZYCJA do akceptacji; nie wymyslaj faktow kanonu (G2, G3).

REGULA PRZECIW SAMOOSZUKIWANIU:
 - zakaz twierdzen z pamieci o API; zakaz generowania obrazow, wywolan API i sieci (generowanie wykona osobny temat po PASS); zakaz sekretow; zakaz edycji poza allowlista; zywe pliki (DECYZJE.md, SCENARIUSZE.md, REJESTR_TEMATOW.md, scenariusze E01/E02) cytuj po identyfikatorach, bez hashy i numerow linii.

PROCEDURA NAPRAWCZA PRZY FAIL: Evaluator numeruje zarzuty; Operator odpowiada PRZYJMUJE/ODRZUCAM z dowodem; po werdykcie NAPRAW poprawia tylko wskazane miejsca.

ALLOWLISTA:
  - `docs/produkcja/referencje/R01_postacie_E01_anime_spec.md`
  - `docs/produkcja/referencje/R01_postacie_E01_anime_spec.json`
ZAKAZANE BEZWZGLEDNIE: `scenariusze/`, `autobot/`, `docs/analiza/`, `docs/research/`, `docs/produkcja/pakiet/`, `docs/produkcja/kanon/`, `media/`, `narzedzia/`, pozostale pliki, polecenia git zmieniajace stan (poza Integration), sekrety, siec.

MIEJSCE PRACY: `docs/produkcja/referencje/`
BAZA:          HEAD galezi roboczej
OBIEG:         Operator -> Evaluator (10 punktow) -> Obrona -> Final Control (per zarzut) -> Integration
RUNDA: rundy 1-3 z 3, Sonnet 5.5 (ECHO-042).
