# Ocena klatek startowych — scena 6 (PSE, Marta), runda 3 — Evaluator (AutoBot)

Data: 2026-12-07. Oceniono 3 nowe klatki z `media/scena5/klatki/`: `UJ7-04_start_v3.jpg`, `UJ7-14_start_v3.jpg`,
`UJ7-12_start_v3.jpg` oraz ich spójność z sąsiadami (`UJ7-03_v2`, `UJ7-05_v2`, `UJ7-11_v2`, `UJ7-13_v2`, `UJ7-15_v2`).
Porównanie z odrzuconymi `odrzucone/UJ7-04_start_v2`, `UJ7-12_start`, `UJ7-12_start_v2`, `UJ7-14_start_v2`.
Podstawa: `CHECKLISTA_klatek_scena6.md`, `CHECKLISTY_KONTROLI_E01.md` (K, G, mimika), `KARTY_UJEC_scena5.md` (karty UJ7-04,
12, 14, tabela §3), `DECYZJE_ORKIESTRATORA_klatki_S6_runda1.md` (pkt 6–8), `OCENA_klatek_S6_runda2.md`.
Nie czytałem `*.meta.json`, `S6_koszt_log.json`, raportów ani commitów Operatora. Wszystkie obrazy 1708×960; współrzędne
w pikselach klatki (x od lewej, y od góry). Wycinki: scratchpad `ewaluator3/` (×4–×10, z podbitym kontrastem i bez).
Podobieństwo kadrów — jak w rundzie 2: średnia różnica jasności obrazów zmniejszonych do 427×240.

## Pomiary pikselowe

| Para | Wynik |
|---|---|
| UJ7-04_v3 vs odrzucone UJ7-04_v2 | Zmiany tylko w pasie y 0–240, x ≥ 428 (klawiatura, klawiatura numeryczna, płyta w rogu). Reszta kadru (y 240–960 i x 0–428) — różnica 0: telefony, słuchawki, mysz, smuga słońca bez zmian — brak regresji. |
| UJ7-04_v3 vs UJ7-14_v3 | Różnica > 12 tylko w prostokącie x 870–1152, y 246–605 (miejsce czarnego smartfona). Poza nim średnio 0,43, maks. 11 (szum JPEG) — 14 = 04 bez czarnego smartfona. |
| UJ7-12_v3 vs UJ7-11_v2 | **62,2** (runda 2: v2 vs 11 = 18,3; różne ujęcia ≈ 44–47) — wyraźnie inny plan. |
| UJ7-12_v3 vs UJ7-13_v2 | 63,2 — różne. |
| UJ7-12_v3 vs UJ7-05_v2 | 38,9 — podobny plan (karta: „jak UJ7-05”; nie sąsiadują) — zgodne. |

## UJ7-04_start_v3 — **UWAGA** (do przyjęcia)

- **Klawisze (K-13):** klawiatura skrócona do dolnej ramki u góry kadru (x 480–1535, y 0–45); widoczne fragmenty klawiszy
  tylko przy prawym końcu (x 1290–1520, y 0–15) — gładkie, puste. W ×6–×10 z podbitym kontrastem: brak liter, cyfr,
  Ctrl/Alt, logo Windows, strzałek. Zostały 3 resztki w samym pierwszym rzędzie pikseli (dolne końce dawnych znaków):
  x 868–872, y 0 (5×1 px, +30 jasności), x 917, y 0–1 (1–2 px, +18), x 1015–1016, y 0–4 (2×5 px, +20). Uczciwie: przy 480p
  (skala 0,5) to 1–2 px ledwo jaśniejsze kropki na samej krawędzi kadru, bez kształtu — widz nie odczyta ich jako znaku.
  Jasny punkt x 1306–1311, y 2–7 to odblask narożnika klawisza (sprawdzone w powiększeniu), nie znak.
- **Prawy górny róg:** jasnoszara płyta usunięta (x 1500–1708, y 0–200) — gładki blat w słońcu, ciągła smuga.
- Czarny smartfon środek-prawo (x 895–1150, y 248–600), ekran ciemny; słuchawki z mikrofonem z lewej (x 240–770,
  y 175–520); beżowy telefon tyłem do góry z obiektywami w lewym górnym rogu (x 40–378, y 0–210); mysz (x 1360–1575,
  y 255–465). Brak monitorów, dłoni, telefonu stacjonarnego. Bez zmian względem v2: model czarnego telefonu z przyciskiem
  home (K-08 UWAGA z rundy 2, niezmieniona).
- Spójność z 03_v2/05_v2: beżowy po lewej od klawiatury, słuchawki z lewej (jak §3), czarny po prawej — zgodne.
- Bezpłatny retusz (opcjonalny): przyciąć 6 górnych rzędów (y 0–5) i przeskalować do 1708×960, albo zamalować
  x 860–1025, y 0–5 kolorem ramki klawiatury — usuwa wszystkie trzy resztki.

## UJ7-14_start_v3 — **UWAGA** (do przyjęcia)

Pikselowo = UJ7-04_v3 bez czarnego smartfona (pomiar wyżej); miejsce po nim czyste, smuga słońca ciągła, bez cienia-duch.
Te same trzy resztki w y 0–4 (x 870, 917, 1015) — ta sama ocena i ten sam opcjonalny retusz (trzeba go zrobić w OBU
klatkach identycznie, żeby 04→14 zostało pikselowo spójne). Słuchawki z lewej, beżowy w lewym górnym rogu, brak
stacjonarnego. Spójność z 13_v2/15_v2: w 15 czarny telefon leży po prawej od klawiatury — zgodne z „dawnym miejscem”;
słuchawki w 13 nadal leżą NA klawiaturze (UWAGA z rundy 2, dotyczy 13, nie 14).

## UJ7-12_start_v3 — **OK**

- **Plan:** zbliżenie od ramion (ramiona i stójka y 640–960), twarz w prawej połowie (środek twarzy x ≈ 1050), 3/4 w lewo,
  poziomo. Różnica 62,2 do UJ7-11_v2 — skok w miejscu usunięty; biurko i beżowy telefon poza kadrem (problem K-07 z v2
  znika).
- **Telefon:** w PRAWEJ ręce (ramię od lewego dołu, x 720–1000, y 380–960) przy PRAWYM uchu — po lewej stronie twarzy
  w kadrze, strona dalsza (x 850–1000, y 380–660). Widoczne, wolne ucho przy koku x 1290–1370, y 300–440 = LEWE. Do kamery
  zwrócony gładki czarny tył z portami na dolnej krawędzi, bez przycisku home — ekranem do policzka. Usta odsłonięte.
- **Tło:** jeden telebim z LEWEJ (x 0–275, y 70–580, nieostry), okna za Martą (x 470–1708, y 130–640) — kanon UJ7-11.
- **Mimika (K-20):** brwi rozluźnione, czuły półuśmiech (kąciki x 985 i 1080, y ≈ 520 lekko w górę), usta zamknięte, oczy
  suche, bez łez — zgodne z „cicho, ciepło”; regresja z v2 naprawiona.
- **Ta sama Marta:** twarz, brązowe oczy, ciemnobrązowy kok z pasmami, grafitowa kurtka ze stójką i zamkiem — zgodne z 11 i 13.
  Kreska oka nieco mocniejsza (lekka „jaskółka”, x 1100–1140, y 340) — drobne, jak w rundzie 2.
- **Kok przycięty u góry:** przycięty jest czubek głowy (włosy dochodzą do y 0), sam kok widoczny w całości
  (x 1380–1560, y 310–520) — typowe dla zbliżenia, dopuszczalne.
- **Rozmyty monitor w lewym dolnym rogu** (x 0–350, y 665–960, krzywa wykresu, pasek u góry nieczytelny): to prawy
  monitor Marty z wykresem z UJ7-11 (tam x 280–540, po jej lewej, przed telebimem) — kamera bliżej, więc większy i niżej.
  Geografia zgodna (monitor między kamerą a telebimem, po stronie patrzenia), brak tekstu — dopuszczalne tło.

## Regresje względem odrzuconych

Brak. 04/14: zmiana wyłącznie w górnym pasie (y 0–240), reszta pikselowo identyczna z v2. 12: wszystkie trzy błędy v2
(kadr = 11, brak beżowego, mimika) usunięte, telebim pozostał z lewej (nie wróciło lustro z v1).

## Podsumowanie

- **OK:** UJ7-12_v3. **UWAGA (do przyjęcia):** UJ7-04_v3, UJ7-14_v3 — czytelnych znaków brak; 3 resztki 1–5 px w y 0–4,
  przy 480p niewidoczne jako znak; opcjonalny bezpłatny retusz identycznie w obu. **NIEUDANA:** brak.
