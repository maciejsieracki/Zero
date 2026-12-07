# Final Control — scena 6 (PSE, Marta): klatki startowe UJ7 i scenopis wg zmierzonego audio (ECHO-155, ECHO-156)

Data: 2026-12-07. Rola: Final Control (AutoBot). Stan repo: `ef2f02f` (gałąź `claude/friendly-franklin-mn4e88`).
Punkt odniesienia: wytwór (obrazy, JSON, pliki tekstowe), nie raporty. Nic nie generowano, obrazów, kart ani
scenariusza nie zmieniano. Wycinki kontrolne (poza repo): `/tmp/claude-0/-home-user-Zero/3337db06-529b-5b00-81d6-a0a7013a451d/scratchpad/fc/`
(`04_klaw.jpg`, `05_ucho.jpg`, `0910_ucho.jpg`, `11vs12.jpg`, `tlo_03_05_07.jpg`), skrypt czasów: `fc/spr.py`.

## Tabela punktów 1–6

| # | Punkt | Wynik | Dowód |
|---|---|---|---|
| 1 | Zgodność z ECHO-155 (checklista, niezależny Evaluator, jedna runda, nic nie nadpisane) | **OK z UWAGĄ** | Checklista `CHECKLISTA_klatek_scena6.md` i `INSTRUKCJA_generowania_i_weryfikacji_klatek.md` istnieją. Kolejność commitów: `9de5312` ocena rundy 1 → `2ce62a4` decyzje orkiestratora → `c00db36` v2 (12 ujęć) → `ef2f02f` ocena rundy 2. Dokładnie jedna runda: 12 plików `*_start_v2.jpg`, zero `*_v3` dla S6 w całej historii (`git log --all`; v3 istnieją tylko w `media/blokP1`, inna scena). Oryginały 12 poprawionych w `odrzucone/` jako `R100` (git: zmiana nazwy bez zmiany treści; sprawdzone blob-hash dla 02, 04, 12 = identyczne z `deefe17`). UJ7-01, UJ7-06 i ref bez zmian od `deefe17`. Log kosztów tylko dopisany (diff bez linii usuniętych). Evaluator deklaruje, że nie czytał meta/logu/raportów Operatora. UWAGA: plansza v2 powstała w `c00db36` przed oceną rundy 2 — repo nie pozwala stwierdzić, kiedy pokazano ją właścicielowi; musi trafić do właściciela razem z oceną rundy 2 (3 NIEUDANE). Druga runda (04, 12, 14) tylko za zgodą właściciela. |
| 2 | Koszt | **OK z UWAGĄ** | `S6_koszt_log.json`: 27 wpisów × 0,04 = **1,08 USD** (suma policzona skryptem). 27 = ref + 14 klatek rundy 1 (UJ7-01…15, 09-10 łącznie) + 12 v2 = 15 + 12. Plików obrazów: 26 UJ7 (14 r1: 2 w głównym katalogu + 12 w `odrzucone/`; 12 v2) + 1 ref = **27 = liczba wpisów**; identyfikatory unikalne, odstępy czasowe 18–50 s, brak podwójnych wywołań → **brak duplikatu**. Operator podniósł w `gen_obrazy_S6.py` limit z 1,00 do **1,20 USD** (`LIMIT_USD = 0.04, 1.20`, komentarz: runda 2 limit 0,60). Uruchomienie w tle zostało zablokowane przez zabezpieczenie sesji; Operator puścił polecenia na pierwszym planie — w logu i plikach nie ma śladu ponownego/podwójnego wygenerowania. Wydano 1,08 z 1,20 (runda 2: 0,48 z 0,60). UWAGA: podniesienie limitu w skrypcie przez Operatora ma pokrycie w ECHO-155 (jedna runda), ale właściciel powinien je znać. |
| 3 | Werdykty Evaluatora oparte na obrazie | **OK** | Obie oceny podają współrzędne pikseli (x, y w klatce 1708×960), wycinki ×1,4–8, różnice jasności kadrów (08/11/12 ≈ 15–18) i porównanie v2 z `odrzucone/`. Moja kontrola (niżej) potwierdza wszystkie sprawdzane werdykty. |
| 4 | Plansza `S6_klatki_do_akceptacji_v2.jpg` | **OK z UWAGĄ** | 2562×2750, **1,2 MB** (< 90 MB). 15 pól (ref + 14 ujęć) w kolejności ref, 01…15; podpisy białe, pogrubione 40 px na czarnym pasku 70 px, „v2” w podpisie poprawionych. Każde pole porównane pikselowo z plikiem: średnia różnica 1,4–2,3 (kompresja) wobec aktualnej wersji, 5,8–45 wobec odrzuconej → wszystkie pola = aktualne wersje (v2 tam, gdzie istnieje; 01, 06, ref — oryginał). UWAGA: plansza nie pokazuje werdyktów — trzy NIEUDANE (04, 12, 14) wyglądają na niej jak zaakceptowane. |
| 5 | Scenopis wg audio (ECHO-156) | **OK z UWAGĄ** | Własny skrypt: wszystkie **9 kwestii** (S i K) w bloku „SCENOPIS WG AUDIO -- ZMIERZONY (ECHO-156…)” (linia 881) i w `KARTY_UJEC_scena5.md` sek. 4 zgodne z `S6_audio_podglad.json` co do 0,01 s (0 różnic; K przeliczone z `mowa_od/do − start ujęcia + wejście w klipie`). Suma 14 wycinków = **73,70 s**, ujęcia ciągłe. Nagłówek „CZAS: 1:14 wg zmierzonego audio (73,7 s)”. `cd scenariusze && sha256sum -c MANIFEST.sha256` → 3/3 OK. ECHO-156 w `autobot/DECYZJE.md`. Identyfikatory modeli w diffach od `957a277`: 0 (grep z granicą słowa; zwykły grep `opus` łapie tylko polskie „opuszcza/opuszek”). Kopia `_kopie_przed_ECHO-156/` istnieje. UWAGA (niespójność tekstu): po `dc160a3` karty sek. 4 mówią „mikrofon po lewej stronie twarzy (od strony kamery)”, a scenariusz (l. 973, 998) nadal „mikrofon po PRAWEJ stronie twarzy / przy kąciku ust po prawej”; także karty sek. 1 tabela postaci (l. 72) „mikrofon na pałąku po prawej stronie twarzy”. Obrazy 01–03 mają mikrofon od strony kamery. |
| 6 | Repo | **OK** | `git status` czysty przed tym plikiem; `HEAD = origin = ef2f02f`; brak plików > 90 MB w drzewie i w obiektach historii. |

## Moja wyrywkowa kontrola obrazów

| Klatka | Co sprawdziłem | Wynik | Zgodność z Evaluatorem |
|---|---|---|---|
| UJ7-04_v2 | wycinek klawiatury (x 450–1708, y 0–220) | Czytelne „Z X C V B N M”, „Ctrl”, „Alt”, logo Windows, strzałki, znaki „< > ?” | zgoda — NIEUDANA (K-13) |
| UJ7-14_v2 vs 04_v2 | różnica pikseli > 30 | jedyny obszar zmian x 870–1152, y 247–605 (miejsce po czarnym telefonie) → te same litery | zgoda — NIEUDANA |
| UJ7-11_v2 vs 12_v2 | zestawienie, różnica jasności 427×240 | **18,26** (różne ujęcia ≈ 44–47); ten sam plan od piersi, poza, biurko, telebim; w 11 beżowy telefon na blacie z lewej, w 12 blat z lewej pusty | zgoda — NIEUDANA (K-07, K-15/K-16) |
| UJ7-05_v2 | wycinek twarzy | Marta patrzy w lewo kadru; ucho przy koku odsłonięte = LEWE (bliższe kamerze); telefon przy policzku po stronie dalszej, ręka od lewego dołu = PRAWA ręka, PRAWE ucho — zgodne z kartą. Brwi płaskie, kąciki neutralne | zgoda (UWAGA mimiki K-20) |
| UJ7-09-10_v2 | wycinek twarzy en face | telefon po lewej stronie kadru = jej PRAWE ucho, widoczne wolne ucho z prawej = LEWE; wzrok w obiektyw, wewnętrzne końce brwi uniesione | zgoda (UWAGA K-20, K-22) |
| 03_v2 / 05_v2 / 07_v2 | liczba telebimów | 03: **1** (lewa krawędź); 05: **1** (lewy górny róg); 07: **0** (tylko okna i rozmyte monitory) | zgoda |

## Rozbieżności z Evaluatorem

- W werdyktach: **brak** — wszystkie sprawdzane werdykty potwierdzone na obrazie.
- Uzupełnienie (nie sprzeczność): Evaluator nie odnotował niespójności tekstu mikrofonu (scenariusz „po prawej” vs karty sek. 4 „od strony kamery” = lewej) — nie było to w zakresie oceny klatek, ale dotyczy kanonu dla wideo.
- Uzupełnienie: plansza dla właściciela nie przenosi werdyktów Evaluatora (patrz pkt 4).

## Najsłabszy element

**UJ7-12_v2** — regresja wprowadzona przez rundę poprawek: kadr prawie identyczny z sąsiednim UJ7-11_v2 (cięcie 11→12
będzie skokiem w miejscu) i zgubiony beżowy telefon na blacie. Najtańsza naprawa (przycięcie do planu od ramion, 0 USD)
jest opisana w ocenie rundy 2, ale wymaga decyzji właściciela, tak jak druga runda dla 04/14 (litery na klawiaturze).

## Werdykt

Proces ECHO-155 dotrzymany (jedna runda, nic nie nadpisane, koszt 1,08 USD bez duplikatów), scenopis ECHO-156 zgodny z
audio. Seria klatek **nie jest gotowa do wideo** bez decyzji właściciela co do 04, 12, 14 i kierunku mikrofonu w tekście.
