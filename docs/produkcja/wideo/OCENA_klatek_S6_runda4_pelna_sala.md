# Ocena klatek startowych — scena 6 (PSE, Marta), runda 4 „pełna sala” (ECHO-160) — Evaluator (AutoBot)

Data: 2026-12-07. Oceniono 13 nowych obrazów z `media/scena5/klatki/`: `UJ7-01_start_v2`, `S6-stanowisko_ref_v2`,
`UJ7-02/03/05/07/08/09-10/11/13/15_start_v3`, `UJ7-06_start_v2`, `UJ7-12_start_v4`. Każdy porównany z bezpośrednio
poprzednią wersją w `odrzucone/` (baza edycji). Podstawa: ECHO-160 (`autobot/DECYZJE.md`), `CHECKLISTA_klatek_scena6.md`,
`CHECKLISTY_KONTROLI_E01.md`, `KARTY_UJEC_scena5.md` (§1, §3, karty), `OCENA_klatek_S6_runda2.md`, `_runda3.md`.
Nie czytałem `*.meta.json`, `S6_koszt_log.json`, raportów ani commitów Operatora. Wszystkie obrazy 1708×960; współrzędne
w pikselach klatki (x od lewej, y od góry). Wycinki ×1,3–4 z siatką 50/100 px, mapy różnic nowa/poprzednia (próg 30)
i wycinki twarzy poprzednia|nowa: scratchpad `ewaluator4/`.

## Pomiar zmian względem poprzedniej wersji (udział pikseli z różnicą > 30)

| Klatka | Zmienione | Gdzie |
|---|---|---|
| UJ7-01_v2 | ok. 4 % | tylko pas ludzi y 490–720 i krawędzie; Marta (x 1030–1180, y 520–830) bez zmian |
| S6-ref_v2 | 6,0 % | ludzie w tle y 350–560; biurko, telefony, krzesło bez zmian |
| 02_v3 / 03_v3 / 08_v3 / 11_v3 | 9,8 / 8,9 / 10,4 / 7,9 % | tło + kontur Marty (przerysowanie), kadr bez zmian |
| 06_v2 / 13_v3 / 12_v4 | 10,2 / 14,6 / 13,6 % | tło; kadr bez zmian |
| 09-10_v3 / 15_v3 | 16,8 / 18,6 % | tło (09-10: wróciła mapa) |
| **07_v3** | 26,1 % | kadr przesunięty/zbliżony, dodany telebim z lewej |
| **05_v3** | **38,0 %** | **inny kadr: kamera oddalona, Marta mniejsza** |

## Werdykty

| Klatka | Werdykt | Co widzę |
|---|---|---|
| UJ7-01_v2 | **UWAGA** | Osób przy pracy ok. 26 + Marta (było ok. 15; liczenie z dokładnością ±3, tło drobne). Stanowisk z monitorami widocznych ok. 27. **Wolne stanowisko: dokładnie jedno** — w konsoli Marty, bezpośrednio po jej LEWEJ (monitory x 640–870, y 565–670; telefon stacjonarny x 545–650, y 640–680; puste krzesło x 730–900, y 630–890) — czyta się jako miejsce nieobecnej koleżanki. Dodatkowo dwa **fragmenty biurek na pierwszym planie bez monitorów** z pustymi krzesłami: lewy (blat x 100–360, y 720–960, kubek i kartki; krzesło x 0–230) i prawy (blat x 1210–1470, y 730–960, kartki; krzesło x 1130–1370) — te same co w v1; obsadzenie ich wymagałoby osób tuż przy kamerze (zakazane), więc dopuszczalne, ale właściciel może je odczytać jako kolejne wolne biurka. Nowy sąsiad z PRAWEJ Marty (siwy, x 1290–1380, y 525–700, mówi do słuchawki), siedzi. Nikt nie stoi; nikt podobny do Marty (kobieta z kucykiem x 690–745 — jasnobrązowe włosy, beżowa bluza). Drzwi szklane zamknięte (x 1510–1708); za szybą siedząca osoba z telefonem (x 1640–1708, y 510–700) — była już w v1, nie stoi w drzwiach. Telebim jeden, zielona Polska. |
| S6-stanowisko_ref_v2 | **UWAGA** | Tło zapełnione (ok. 16 osób, wszyscy siedzą, przy pracy). **Wolne biurko:** monitory x 1245–1400, y 395–500 z telefonem x 1165–1280, y 485–535 — przed nimi nikogo (zasłonięte tylko krzesłem Marty do y 470, głowa siedzącej osoby byłaby widoczna). Kobieta z prawej (x 1590–1700, y 350–560): rudobrązowy niski kok, słuchawki, telefon przy uchu, jasnoszara koszula — nie Marta (brak grafitowej kurtki), ale kok + telefon przy uchu w ujęciu stanowiska Marty — drobne ryzyko pomyłki. Biurko, 1 telefon stacjonarny przy prawym monitorze, czarny smartfon, beżowy, puste krzesło, telebim z lewej — bez zmian. |
| UJ7-02_v3 | **OK** | Tło pełne, wszyscy siedzą (mężczyzna przodem do kamery x 110–185, y 300–370 — za monitorami pod telebimem, siedzi). Wolnego biurka nie widać (możliwe puste krzesło x 930–985, y 425–540 w nieostrym tle — niejednoznaczne). Marta: twarz, kok, słuchawki z mikrofonem od strony kamery, kurtka — jak v2; różnica tylko nieco cieplejszy rumieniec policzka i ust. Rekwizyty bez zmian (czarny smartfon x 645–810, y 722–752; beżowy x 230–435, y 835–885; 1 telefon stacjonarny x 465–660). |
| UJ7-03_v3 | **OK** | Tło pełne, siedzący (kobieta z telefonem x 360–470, y 480–720 — rozpuszczone włosy do ramion, beżowy sweter, nie Marta). Możliwe puste krzesło x 580–625, y 550–610 (nieostre, niejednoznaczne). Twarz Marty jak v2 (minimalnie cieplejsza skóra), mikrofon przy kąciku ust, dłonie na klawiaturze. Telefon stacjonarny z prawej krawędzi (x 1600–1708, y 655–720) należy do biurka sąsiada — był w v2. |
| **UJ7-05_v3** | **NIEUDANA** | **Regresja kadru:** zamiast zbliżenia od ramion (v2: głowa y 0–520, ramiona do dołu) kamera oddalona — plan zbliżony od piersi (głowa y 195–640, Marta x 850–1420), prawie ten sam plan co sąsiedni UJ7-06 (K-15/K-16). **Geografia stanowiska:** w kadrze tylko JEDEN monitor (x 75–495, rozmyta mapa = lewy) z telefonem stacjonarnym tuż obok (x 450–735, y 780–890) i **drugi telefon stacjonarny** w lewym dolnym rogu, z lewej strony tego monitora (szary aparat z wyświetlaczem, x 0–80, y 895–960) — wbrew „jeden telefon przy prawym monitorze”. **Fryzura:** kok praktycznie niewidoczny (tył głowy x 1250–1300, y 500–540 — tylko pasmo), w v2 wyraźny kok x 1300–1500, y 160–330. Twarz ta sama, mimika neutralno-poważna (jak v2). Telefon w PRAWEJ ręce przy PRAWYM uchu (x 960–1050, y 480–635), widoczne ucho x 1215–1260 = lewe — OK. W tle kobieta z jasnobrązowym kokiem i telefonem przy uchu (x 1345–1500, y 445–620), beżowy żakiet — nie Marta, ale podobna poza. Tło pełne, siedzący. |
| **UJ7-06_v2** | **NIEUDANA** | **Stoi mężczyzna w jasnej koszuli** za monitorami z lewej Marty (x 400–500, y 400–550): głowa na y 405, tułów do y 545 nad linią monitorów, wyżej niż siedzący obok na tej samej głębokości (głowy y 490–560) i większy od nich — postawa stojąca. Druga postać x 1340–1400, y 420–500 (przed oknem, nad siwym mężczyzną) — głowa wyżej niż siedzący, możliwie stoi (niejednoznaczne). Marta, telefon (prawa ręka/prawe ucho, ekranem na zewnątrz z przyciskiem — jak v1), mimika, 1 telefon stacjonarny (x 160–385, y 750–900), telebim z lewej — bez zmian względem v1. |
| UJ7-07_v3 | **OK** | Kadr nieco bliżej (głowa y 0–720), dodany telebim z LEWEJ (x 0–330, y 120–430) — zgodne z geografią; 1 telefon stacjonarny przy monitorze najbliższym Marcie (x 180–410, y 820–930). Tło pełne, wszyscy siedzą. Twarz: ten sam półuśmiech, oczy, kok z tyłu (x 1330–1400, y 470–560) — bez regresji. Stara uwaga: przycisk home na telefonie (x ≈ 785, y ≈ 690). |
| UJ7-08_v3 | **UWAGA** | **Wolne biurko** przy prawej krawędzi: monitor x 1655–1708, y 425–520, puste krzesło x 1620–1700, y 490–760. Reszta tła pełna, siedzący. Marta (twarz, kok, kurtka, telefon prawa/prawe) — jak v2. Rekwizyty bez zmian (beżowy x 165–330, y 785–825; telefon stacjonarny x 545–735; ciemny pasek za myszą x 655–750, y 680–695 — stara uwaga). Drzwi w prawej ścianie szare (stara uwaga). |
| **UJ7-09-10_v3** | **NIEUDANA** | **Regresja tła względem karty („duże zbliżenie, tło całkowicie nieostre”)**: wróciła czytelna zielona mapa Polski z LEWEJ (x 0–330, y 100–395) — usunięta w rundzie 2 jako poprawka; dodatkowo jasnozielony mniejszy ekran x 430–545, y 400–470; ludzie w tle tylko lekko rozmyci, rozpoznawalne twarze i słuchawki (mężczyzna x 60–320, y 530–870; postać z telefonem x 1590–1708, y 510–700). Z prawej (x 1620–1708, y 100–300) jasne okno z zielenią — nie mapa. Twarz Marty jak v2 (te same brwi, wzrok w obiektyw), telefon i 4 palce przy prawym uchu, usta zamknięte — bez regresji. |
| UJ7-11_v3 | **UWAGA** | **Wolne biurko** przy prawej krawędzi (jak w 08): monitor x 1660–1708, y 440–500, puste krzesło x 1610–1700, y 485–760. Krzesło x 640–720, y 455–560 obok kobiety w słuchawkach — niejednoznaczne. Marta — jak v2, rekwizyty bez zmian. |
| UJ7-12_v4 | **OK** | Tło pełne, siedzący. Dodany 1 telefon stacjonarny przy prawym monitorze z wykresem (x 360–610, y 810–930) — zgodne z geografią, jedyny. Monitor x 640–760, y 645–810 bez osoby przed nim — jego użytkownik byłby za przedramieniem Marty (x 760–1000), więc niejednoznaczne. Twarz: ciepły półuśmiech jak v3, kok widoczny, prawa ręka/prawe ucho. Kadr od ramion bez zmian (różnica do UJ7-11_v3: 61,4). |
| UJ7-13_v3 | **OK** | Tło pełne, siedzący. Twarz identyczna z v2; telefon w prawej dłoni tyłem z obiektywami do kamery (ekranem ku niej); słuchawki, beżowy, 1 telefon stacjonarny — bez zmian. Stare uwagi (telefon wysoko, słuchawki na klawiaturze, szare drzwi) bez zmian. |
| UJ7-15_v3 | **UWAGA** | Tło pełne, siedzący. Siwa osoba z krótkofalówką/słuchawką tuż za Martą (x 900–1035, y 390–600) przy sąsiednim biurku — siedzi, nie przypomina Marty; ale w UJ7-01 wolne stanowisko jest bezpośrednio po LEWEJ Marty, a siwy sąsiad po jej PRAWEJ — tu siwa osoba wypada po stronie wolnego biurka (ciągłość niejednoznaczna przy tym kącie). Twarz Marty jak v2 (brwi minimalnie bardziej smutne), beżowy w obu dłoniach, czarny na blacie tyłem z obiektywem (x 640–785, y 705–740), słuchawki na blacie, 1 telefon stacjonarny. |

Wspólne: wszędzie jeden telebim z LEWEJ, okna w głębi/z prawej, monitory bez czytelnego tekstu, usta zamknięte, łez brak.
Gęstość ludzi w tle 02–15 zgodna z UJ7-01_v2 (rzędy zapełnione). Światło bez zmian.

## Naprawa klatek NIEUDANYCH (kolejnej rundy nie zlecam)

**UJ7-05_v3.** (a) Poprzednia `odrzucone/UJ7-05_start_v2` ma poprawny kadr, ale puste tło — gorsza dla celu ECHO-160.
(b) **Bezpłatnie — przycięcie** v3 do x 560–1460, y 140–646 (900×506, 16:9) i przeskalowanie do 1708×960: zostaje zbliżenie
od ramion, Marta w prawej części (środek twarzy ok. 64 % szerokości), pełne tło; wypadają monitor i OBA telefony
stacjonarne oraz telebim (jak w UJ7-07_v2 — dopuszczalne). 900×506 ≥ 854×480, więc przy 480p bez straty; próba: `ewaluator4/05_przyciecie_proba2.png`.
Kok nadal słabo widoczny (UWAGA). Rekomendacja: przycięcie; gdy właściciel nie chce — zostaw v2.
(c) EN: „Edit UJ7-05_start_v3.jpg: reframe to a close-up from the shoulders up (like UJ7-05 v2), Marta in the right half,
her low messy bun clearly visible at the back of her head; keep the full room of seated operators behind her; remove the
second desk phone in the bottom-left corner — only one desk phone, next to her right monitor; keep the face, the phone in
her RIGHT hand at her RIGHT ear.” PL: Klatka 5 oddaliła się do planu jak w 6 i ma dwa telefony stacjonarne — najtaniej przyciąć.

**UJ7-06_v2.** (a) Poprzednia `odrzucone/UJ7-06_start` ma puste tło — gorsza dla celu. (b) Bezpłatny retusz możliwy:
zamalować stojącego (x 395–505, y 400–550) fragmentem okna i rozmytych monitorów z x 520–630 tych samych wierszy, z miękką
krawędzią; wymaga sprawdzenia w powiększeniu (nieostre tło ułatwia). Przycięcie nie wystarczy (stracony telebim i telefon).
(c) EN: „Edit UJ7-06_start_v2.jpg: remove the standing man in the light shirt behind the monitors to the left of Marta;
in his place show the blurred window and one operator SEATED at a desk, head at the same height as the other seated
operators; nobody stands or walks; everything else identical.” PL: W tle klatki 6 stoi mężczyzna — trzeba go usunąć lub posadzić.

**UJ7-09-10_v3.** (a) Poprzednia `odrzucone/UJ7-09-10_start_v2` zgodna z kartą (tło całkowicie nieostre), ale bez pełnej sali.
(b) **Bezpłatnie — rozmycie tła** v3: rozmycie Gaussa (promień ok. 12 px) obszaru x 0–560 (cała wysokość) i x 560–690,
y 0–800, z miękkim przejściem przy dłoni i włosach; ludzie i mapa stają się plamami, Marta nietknięta. Rekomendacja: retusz;
gdy niewykonalny — zostaw v2. (c) EN: „Edit UJ7-09-10_start_v3.jpg: keep Marta, her hand and phone pixel-identical; make the
whole background strongly out of focus so no faces, headsets or map outlines are recognisable — only soft blobs of seated
people, monitors and window light; no green map shape.” PL: Za Martą w dużym zbliżeniu wróciła wyraźna mapa i ostre twarze — tło trzeba rozmyć.

## Podsumowanie

- **OK (5):** UJ7-02_v3, 03_v3, 07_v3, 12_v4, 13_v3; **UWAGA (5):** UJ7-01_v2 (1 wolne stanowisko po lewej Marty + 2 fragmenty
  biurek na pierwszym planie), S6-ref_v2 (wolne biurko x 1245–1400), 08_v3 i 11_v3 (wolne biurko przy prawej krawędzi),
  15_v3 (ciągłość sąsiada). **NIEUDANA (3):** UJ7-05_v3 (kadr + drugi telefon stacjonarny), UJ7-06_v2 (stojący mężczyzna),
  UJ7-09-10_v3 (mapa i ostre tło w dużym zbliżeniu) — wszystkie trzy z bezpłatną naprawą (przycięcie / retusz / rozmycie).
- Marta: twarz, kurtka i rekwizyty bez regresji we wszystkich klatkach; jedyna regresja wyglądu — słabo widoczny kok w 05_v3.
- Nowy punkt kontrolny (ECHO-160) sprawdzony: wolne biurka w tle zostały w ref, 08, 11 (pojedyncze, przy krawędzi kadru).
