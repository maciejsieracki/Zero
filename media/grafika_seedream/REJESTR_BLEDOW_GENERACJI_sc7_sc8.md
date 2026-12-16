# Rejestr błędów generacji obrazów, sc. 7 i 8 (E01)

> **ZERO-DOC-12/R1** · S07. W odcinku 2 po v40 zastosowano v41 i bliższy plan w przedziale [2025, 2086) klatek, aby ominąć dryf krzesła. W razie rozbieżności pierwszeństwo mają [decyzje montażowe](../../docs/produkcja/ODCINKI_01_02_MONTAZ.md) i [testy Q01–Q15](../../docs/produkcja/QA_ODCINKI_01_02.md). Starsze zatwierdzenia dotyczą ówczesnych wersji.


ECHO-313. Źródła: EVAL, FC, RAPORT_* w `E01_sc7_sc8/`, AUDYT_KOMPLETU_SC7-10. Wzorzec: OCENA_PROCES-013. Skróty: S/K = start/koniec, ZT = zakaz tekstowy w prompcie, RL = retusz lokalny (0 USD).

## Tabela

| ID | Objaw | Klatki | Przyczyna | Zadziałało / nie | Rada dla karty i promptu |
|---|---|---|---|---|---|
| BG-001 | Za dużo kredy, druga gąbka, "kreda-widmo" | 01, 04, 08, 09, 17, 18, 19 | Model kopiuje półkę z referencji | RL półki tak (17 S/K, 09, 08). ZT nie; 3 płatne rundy 17 bez efektu | Półka pusta w referencji; kredy w dłoniach |
| BG-002 | Dodatkowe lub puste krzesło; puste biurka zamiast zajętych | UJ8-05/06, 07K, 08, 11; UJ9-01, 02 | Referencja pokoju z krzesłami; liczba tylko w tekście | Wycinek bazy bez krzeseł + "exactly TWO, both occupied" pomaga; samo ZT nie | Podaj liczbę i zajęcie krzeseł; ref bez krzeseł |
| BG-003 | Obca postać (nogi, bezgłowa sylwetka) w tle | UJ8-09 r1, 13 r1 | Model dopełnia scenę ludźmi | Zamalowanie postaci RL: 3 iteracje, ślady. Pomogła runda z kadrem "chest up" | Kadruj ciasno; zakaz wprost: "nikogo poza X"; nie planuj RL postaci |
| BG-004 | Drzwi dodatkowe, w oknach, zły kolor | UJ8-03, 17 r1, 19 r1 | Brak referencji drzwi; kamera K3 patrzy w inną ścianę | Ref drzwi + "no door visible" tak; RL drzwi z pasa okien tak | Karta wskazuje ścianę kamery i drzwi; dodaj ref drzwi |
| BG-005 | Szklane drzwi, tafla, szklana przegroda zamiast okien | UJ9-03, 07, 08 r2, 13 r3, 14 | Wzorzec sali z szkłem; ZT ignorowany | RL: panele okna w miejsce drzwi (14 S/K), usunięta rama (07). 13 r3 odrzucona | Opisz okna pozytywnie, nie zakazem; ref okien; tylko RL |
| BG-006 | Kuchenka gazowa/biała/srebrzysta, okap, szafki wiszące | UJ8-21, 23, 28 | Domyślny wzorzec kuchni; baza nie w pierwszej referencji | "ELECTRIC, flat black spiral coils, NO hood" częściowo; 21 S: RL na ciemnoszarą | Opis + ref kuchenki z bazy; kolor korpusu w karcie |
| BG-007 | Płytki, drugi obraz, kaloryfer, nowe wyposażenie ścian | UJ8-28 r1-r6 | Model "ozdabia" kuchnię; 6 rund (ECHO-285) | Każda runda naprawia jedno, psuje inne; RL v4 domknęła | Zamknij kanon ścian w karcie; po 2 rundach RL |
| BG-008 | Utrata stałych elementów: półka z deskami, kredens, ława z szufladami, pojemnik, obraz | UJ8-08 r4, 23K, 27, 28 | Regeneracja redrawuje pokój | Płatna runda gubi elementy; r4 odrzucona, zostaje r3 | Ref obrazem poprzedniej klatki + "bez zmian poza X"; lista elementów stałych |
| BG-009 | Pusta lub zmieniona tablica, zmieniony schemat | UJ8-17K, 18 r3, 08 r4 | Ref tablicy ignorowany | Ref tablicy tak; samo "draw diagram" nie | Tablica jako osobna referencja; opis stanu A/B |
| BG-010 | Pokój inny niż baza: okna zamiast ściany, skyline, lampa sufitowa, K2 zamiast K1 | UJ8-04, 13, 17 r1, 18 | Karta rozbieżna z przyjętym obrazem | Kierować się przyjętą klatką; karta do korekty (KOREKTA_KARTY_UJ8-18) | Karta zgodna z przyjętą bazą |
| BG-011 | Drugi aparat/telefon, obcy przedmiot, luźne arkusze, kabel, druga roślina | UJ9-03, 04, 06, 07; UJ8-12, 21 | Rekwizyt z referencji powielany; "handset" czytany jako telefon | RL małych obiektów tak; opis "corded desk-phone handset" tak | Opisz rekwizyt jednoznacznie; Avoid: smartphone |
| BG-012 | Anatomia: dłoń przed słuchawką, gest | UJ9-04, 13 | Poza dłoni w modelu niestabilna | RL niemożliwy (zniekształcenie); płatna runda tak | Poza dłoni upraszczaj; pomijalna wg ECHO-290/291 |
| BG-013 | Pozycje i odległości par, kierunek wzroku | UJ8-02, 08, 09K; UJ9-08, 14K | Odległości względne ignorowane | RL z "dawcą" nóg: widoczny szew. Płatne rundy nie ustawiły pary | Podawaj ustawienie wobec stałego mebla; obniż wymagania |
| BG-014 | Kolor stałego elementu: lampa, wyświetlacz, bluzka, pas na nogawce | UJ8-12/13, 17K, 18; UJ9-02, 04/07 | Brak ref koloru | RL pasa tak; kolor w prompcie tylko część | Kolor rekwizytu w karcie; wyrównanie w montażu |
| BG-015 | Kadr i skala: zbyt szeroko, kamera nie wyżej, tablica w zbliżeniu | UJ8-04 r2, UJ9-08 r2, 13 | Kadr ignorowany | Ciaśniejszy kadr tak; "kamera wyżej" nie, 3/3 | Podaj wysokość kamery i plan; ref kadru |
| BG-016 | Łaty i szwy po RL: szew pionowy, cyjanowy pas, plama półki, płaskie nogi | UJ8-12, 17, 28; UJ9-09 | Wypełnienie kopiuje kolor; kolejne RL pogłębiają | Wypełnienie z otoczenia + ziarno tak; trzeci retusz nie | Maks. 2 RL na klatkę; maska mała; sprawdź w 3x |
| BG-017 | Runda płatna pogarsza lub nie zmienia | UJ8-08 r4, 24K r2, 29 r2; UJ9-13 r3 | Pełna regeneracja | Odrzucone; liczniki 3/3, wyjątek 6 rund | RL przed płatną rundą; zmieniaj jedną cechę |
| BG-018 | Tryb próbny (tani) ignoruje układ i referencję, gubi stałe elementy, kreda | UJ8-08, 11, 17K, 23 | Słabsze trzymanie referencji | Zniknął tylko pas na spodniach | Nie używać do ujęć z kanonem pokoju |

## Najważniejsze

- Zakaz tekstowy jest najsłabszym środkiem: ignorowany przy kredzie, szkle i kuchni. Pomaga referencja obrazem i opis pozytywny.
- Retusz lokalny działa dla małych obiektów, nie dla postaci i dłoni.
- Regeneracja płatna wymienia pokój; najpierw RL, potem jedna zmiana w prompcie.
- Karta zgodna z przyjętą bazą (K1b, kuchnia, drzwi) oszczędza rundy.


## Powiązanie z kontrolą E01 · 14.12.2026

Dalsze zgłoszenia i rozstrzygnięcia zapisano w [rejestrze głównym B-245–264](../../docs/produkcja/REJESTR_BLEDOW_E01.md#kontrola-ciaglosci). Przed przyjęciem każdego źródła, START i END wypełnij [K-56–61 oraz T-13–14](../../docs/produkcja/CHECKLISTY_KONTROLI_E01.md#kontrola-ciaglosci). Sprawdzaj osobno możliwość wykonania ruchu i kontaktu w planowanym klipie. Wycofany wariant pozostaje wykluczony po zmianie numeracji plansz.
