# E01 — ponowne generowanie w lepszej jakości: zasady wspólne i spis dokumentów

Polecenie właściciela (2026-12-06): „wszystkie nasze poprawki […] wprowadź do planu, bo jak będziemy generować ponownie
w lepszej jakości, to musimy mieć już to wszystko dopięte, żeby się nie powtarzały te same błędy i te same zdarzenia.
Wszystkie sceny wstecz zaktualizuj o wszystkie poprawki, ostateczne poprawki: jak ma to wyglądać i jak zlecałeś konkretnie
pracę”.

## 1. Spis dokumentów

| Scena (dawne numery, patrz `../../NUMERACJA_SCEN_E01.md`) | Opis: montaż, poprawki, zasady, dźwięk | Dosłowne polecenia przyjętych klipów |
|---|---|---|
| 0 — Czołówka | `REGENERACJA_sceny_0.md` | `PROMPTY_sceny_0.md` |
| 1 — Nowy Świat, Michał i Karolina (v21 z przytuleniem, w odcinku od ECHO-149 — sekcja 8; polecenia K02_v2/K03_v2/K04_v2: `media/scena1/spec_scena1_v2_przytulenie.json`) | `REGENERACJA_sceny_1.md` | `PROMPTY_sceny_1.md` (bez K0x_v2) |
| 2 — Centrum PSE, normalna środa | `REGENERACJA_sceny_2.md` | `PROMPTY_sceny_2.md` |
| 3 — Oslo, BSL-4 | `REGENERACJA_sceny_3.md` | `PROMPTY_sceny_3.md` |
| 4 — Szpital, Aga | `REGENERACJA_sceny_4.md` | `PROMPTY_sceny_4.md` |
| 5 — PSE, Marta i telefon (jeszcze nie generowana) | `../PLAN_scena5_szczegolowy.md` | — |
| blok P1 = nowa scena 5 — UW, Vera i Dąbrowski (zamknięta, ECHO-144) | `../KARTY_UJEC_P1.md` (sekcja A: stan filmu, ECHO-138…147) | pliki `media/blokP1/wideo/*.meta.json` |

Pliki `PROMPTY_*` tworzy skrypt `narzedzia/regeneracja/zrzut_promptow.py`. Dla scen 0–3 źródłem jest specyfikacja sceny
(ostatnia wersja w pliku). Dla sceny 4 źródłem są pliki `wideo/*.meta.json`, czyli dokładnie to, co wysłano do
generatora. Po każdej nowej poprawce: zmienić skrypt budujący specyfikację, wygenerować, uruchomić zrzut ponownie.

Pełny rejestr błędów z przyczynami: `../INSTRUKCJA_unikanie_bledow_generowania_wideo.md` (§0–§18). Decyzje właściciela:
`../DECYZJE_karty_ujec.md`.

## 2. Procedura ponownego generowania sceny (w lepszej jakości)

1. Przeczytać `REGENERACJA_sceny_N.md` w całości, zwłaszcza sekcje 2 (poprawki) i 5 (uwagi do regeneracji).
2. **Klatki wejściowe w nowej rozdzielczości.** Klatki startowe i końcowe wycięte z klipów 480p (łańcuch „ostatnia
   klatka → pierwsza klatka”) NIE nadają się do lepszej jakości (§17). Zastąpić je czystymi klatkami Seedream w
   docelowej rozdzielczości, z tym samym ustawieniem osób i rekwizytów. Klatki, które już są czystymi obrazami Seedream
   (1280×720), wolno użyć ponownie albo wygenerować w wyższej rozdzielczości tym samym poleceniem.
3. **Polecenia:** brać z `PROMPTY_sceny_N.md` (wersja przyjęta) i nanieść poprawki z sekcji 5 `REGENERACJA_sceny_N.md`
   (defekty przyjęte przez właściciela „mimo”, które przy regeneracji trzeba poprawić).
4. **Plansza przed klipem** (§16): klatka startowa + opis sekunda po sekundzie, akceptacja właściciela, dopiero wtedy
   klip; koszt podany przed generowaniem, generowanie tylko na wyraźne polecenie.
5. **Długość klipu** jak w oryginale (okna mowy i cięcia montażu są do niej dopasowane). Zmiana długości = przeliczenie
   okien ust i przerw w dialogu (sek. 3 pkt 7).
6. **Kontrola** każdego klipu (sek. 4), potem montaż według tabeli z sekcji 1 `REGENERACJA_sceny_N.md`, dźwięk według
   sekcji 4, kontrola końcowa: zamiana mowy na tekst, przerwy, czarne klatki, poziom.
7. Ostatnią wersję sceny zostawić, nową zapisać obok; podmiana dopiero po akceptacji właściciela.

## 3. Stałe zapisy dla kreatora (wklejać do każdego polecenia, którego dotyczą)

Każda pozycja powstała z konkretnego błędu (w nawiasie scena lub paragraf instrukcji).

1. **Osoby, liczenie i duplikaty** (S2-I, S4-UJ5-08, S4-UJ5-15b, §15): „EXACTLY N people: … each appears ONCE, nobody
   else enters or leaves; every person has exactly ONE head, two arms and two legs; nobody close to the camera, no shoulder
   or head in the foreground.” Brak ujęć zza ramienia. Postać leżąca: „exactly ONE head, on the pillow”.
2. **Drzwi** (S2-A, S4-UJ5-15/16/06b/06c, §18): kamera NA WPROST drzwi, statyczna. Opis zawsze pełny:
   - gdzie są zawiasy (lewa albo prawa krawędź) i gdzie klamka (krawędź przeciwna), tak samo po obu stronach drzwi;
   - „normal swing door on hinges, NOT a sliding door, rotates around the vertical line of its hinge edge; the hinge
     edge never moves”;
   - w którą stronę się otwiera (do pomieszczenia / na korytarz, ku kamerze / od kamery);
   - „There is NO door closer: the door moves ONLY when <osoba> moves it with her hand”;
   - którą ręką otwiera, przechodzi, odwraca się i którą ręką zamyka. Zasada właściciela: od strony, z której klamka
     jest po prawej, otwiera LEWĄ, a po przejściu zamyka PRAWĄ; gdy klamka jest po lewej, otwiera PRAWĄ i zamyka LEWĄ;
   - przy zamykaniu od drugiej strony trzyma klamkę po SWOJEJ stronie drzwi, drugiej klamki nie dotyka;
   - chwyt: dłoń obejmuje dźwignię od góry, palce na dźwigni, kciuk po stronie drzwi;
   - ten sam wygląd drzwi z obu stron (np. sala w sc. 4: gładkie szare drzwi bez okienka). Widok od drugiej strony =
     lustrzane odbicie: klamka i zawiasy zamieniają się stronami.
3. **Ręce** (S2-C, S4 drzwi, plan sc. 5): dla każdej czynności podać rękę; przedmiot po lewej bierze lewa ręka, po prawej
   prawa (bez krzyżowania nad stołem); dla wolnej ręki podać, gdzie leży; przekładanie rzeczy z ręki do ręki opisać,
   jeśli potrzebna jest druga ręka.
4. **Rekwizyty i scenografia nie znikają** (S2 plecak/kubek, S4 krzesło przy wezgłowiu): w każdym poleceniu wymienić
   przedmioty, które są w kadrze, i dopisać „stay exactly in place for the whole clip; nothing disappears”; rekwizyt
   spoza referencji postaci opisać w każdym poleceniu (np. naszywka dinozaura z przodu i z tyłu).
5. **Fizyka i droga** (S2-L, S1 tramwaj): „furniture is solid, nobody passes through or overlaps furniture or another
   person; feet always on the floor”; wyznaczyć drogę po wolnej podłodze (obchodzi koniec rzędu); tramwaj tylko po
   szynach równoległych do kierunku jazdy; przy przejściu przez umeblowaną salę kamera statyczna, najlepiej klatka
   startowa + końcowa.
6. **Miejsce i referencje** (S1 murek, S2 mapa Japonii): używać poprawionych referencji (bez murka, szyny poziome, mapa
   Polski w PSE); nigdy nie usuwać referencji miejsca (model wymyśla tło); widok referencji z właściwej strony.
7. **Usta i dialog** (S2-B/C/D, §9): okno ruchu ust = mowa NETTO z `docs/produkcja/audio/E01_czasy_realne.json`, 1 s zapasu
   przed kwestią, żadnej akcji rąk przed mową i w jej trakcie; krótkie kwestie: „one short line, mouth moves only about
   X s”; osoby słuchające: „her lips stay closed and still, she does not talk”; nagrań głosów zza kadru nie podawać
   generatorowi; przerwy między kwestiami w montażu ≤ 1 s, dłuższe tylko uzasadnione akcją.
8. **Kamera i kadr** (sc. 0–1, §3, §11): po cięciu inny kąt albo plan; jeden klip = jedna przestrzeń i jeden plan;
   „No cut inside the clip”; „STATIC CAMERA” zawsze, gdy ktoś chodzi między meblami albo obsługuje drzwi.
9. **Oś akcji** (ECHO-103): kto z lewej, kto z prawej, w którą stronę idzie — w każdym poleceniu sceny.
10. **Wygląd postaci** z obrazów referencyjnych, nie ze scenariusza; zakaz tekstu, napisów, logo i muzyki w obrazie
    (napisy tylko w montażu).
11. **Łańcuch klatek** (§17): najwyżej 2–3 ogniwa, potem czysta klatka.
12. **Dźwięk** (sc. 2): tło bez buczenia (kontrola pasma < 200 Hz, filtry), głos bez dodanego pogłosu; efekty (drzwi,
    krzesło, kroki) nakładane na zmierzone klatki ruchu, nie przed ruchem.
13. **Napisy czasu akcji** (decyzja 2026-12-06): tylko w montażu, format „T−N” (znak minus U+2212), bez słowa
    MINUS i bez „dni”; ten sam w każdej wersji językowej.

## 4. Kontrola każdego klipu (bez zmian przy wyższej jakości)

Cały klip od 0 s, pełna rozdzielczość, co 0,25 s, wycinki dłoni/drzwi/stóp 5–10 kl./s. Policzyć osoby, głowy, ręce i
dłonie (początek, środek, koniec). Sprawdzić drzwi (zawiasy, klamka, kierunek, kto zamyka), rekwizyty z tabeli ciągłości,
stopy na podłodze, przenikanie przez meble, usta na wycinku co 0,1 s, brak tekstu. Opis słowny wyniku dla właściciela
przed wysłaniem.
