# Ocena klatek startowych — scena 6 (PSE, Marta), runda 5 — Evaluator (AutoBot)

Data: 2026-12-07. Oceniono 3 nowe obrazy z `media/scena5/klatki/`: `UJ7-05_start_v4`, `UJ7-06_start_v3`,
`UJ7-09-10_start_v4`, wraz ze spójnością z sąsiadami (`UJ7-03_v3`, `04_v3`, `07_v3`, `08_v3`, `11_v3`, plan ogólny `01_v2`,
dla geografii stanowiska także `02_v3`, `S6-stanowisko_ref_v2`, `12_v4`, `15_v3`) i regresją względem `odrzucone/`
(05_v2, 05_v3, 06_v2, 09-10_v2, 09-10_v3). Podstawa: `OCENA_klatek_S6_runda4_pelna_sala.md`, `CHECKLISTA_klatek_scena6.md`,
`CHECKLISTY_KONTROLI_E01.md` (K, G, mimika), `KARTY_UJEC_scena5.md` (§1, §3, karty 05/06/09-10),
`DECYZJE_ORKIESTRATORA_klatki_S6_runda1.md`, ECHO-160. Nie czytałem `*.meta.json`, `S6_koszt_log.json`, raportów ani
commitów Operatora. Obrazy 1708×960; współrzędne w pikselach klatki (x od lewej, y od góry). Wycinki ×1,3–3 z siatką,
mapy różnic (próg 30) i plansze porównawcze: scratchpad `ewaluator5/`.

## Pomiar zmian (udział pikseli z różnicą > 30)

| Para | Zmienione | Gdzie |
|---|---|---|
| 06_v3 vs 06_v2 | **1,4 %** | tylko tło: x 366–610, y 360–720 i x 1342–1464, y 360–600; Marta, rekwizyty, kadr — 0 % (brak przesunięcia) |
| 05_v4 vs 05_v2 | 10,6 % | tło (zapełnione); kadr i Marta jak v2 |
| 05_v4 vs 05_v3 | 35,8 % | powrót do kadru v2 |
| 09-10_v4 vs 09-10_v3 | 23,4 % | tło (rozmyte); twarz bez zmian |

## Werdykty

| Klatka | Werdykt | Co widzę |
|---|---|---|
| **UJ7-05_v4** | **OK** | **Kadr:** zbliżenie od ramion jak v2 (głowa y 0–620, ramiona do dołu kadru) — regresja v3 usunięta; inny plan niż 06_v3 (głowa y 40–470, widać dłoń na klawiaturze): stosunek wielkości głowy ok. 1,45, kąt ten sam (3/4 w lewo) — K-15 spełnione przez zmianę planu. **Kok** wyraźny (x 1340–1500, y 300–520). **Telefon:** widoczne ucho przy koku x 1200–1290, y 310–460 = LEWE (patrzy w lewo kadru), telefon po stronie dalszej (x 800–945, y 400–660) = PRAWE ucho, ręka od dołu z przodu tułowia (x 650–900) — prawa. Linia policzka rysowana na telefonie (telefon za policzkiem); krawędź telefonu przy kąciku ust ok. x 920–925, y 530 — usta (x 917–1000, y 515–545) odsłonięte. Widoczne cztery palce (x 790–880), kciuk za telefonem, bez zrostów. Widoczna powierzchnia telefonu: ciemna, gładka, z obrzeżem, bez obiektywu i bez przycisku — nie da się rozstrzygnąć, czy to ekran czy tył (górę zasłaniają palce); bez sprzeczności z kartą. **Mimika:** ciepły półuśmiech, kącik ust uniesiony (x ≈ 1000, y 525), oczy miękkie, usta zamknięte. **Telefon stacjonarny: jeden** (x 400–610, y 825–950); lewy dolny róg (x 0–80, y 895–960) to ekran monitora — drugi telefon z v3 zniknął. **Monitor:** jedyny, x 0–390, y 570–960, telefon stacjonarny po jego prawej (od strony Marty) — patrz niżej. **Tło:** pełne, rozmyte; ok. 11 osób, wszyscy siedzą (m.in. x 100–200, 250–330, 480–580, 640–720; siwy z zestawem słuchawkowym i słuchawką x 1550–1708, y 440–720 — ten sam co w 06 x 1470–1550); wolnego biurka nie widać; jeden telebim z zieloną mapą Polski (x 0–250, y 30–480). Nikt nie przypomina Marty. |
| **UJ7-06_v3** | **OK** | Stojący mężczyzna z v2 (x 400–500, y 405–550) usunięty — w tym miejscu czyste, rozmyte okno, bez śladów retuszu (wycinek ×2,5). Druga niejednoznaczna postać z v2 (x 1340–1400, y 420–500) też usunięta, został siwy siedzący (x 1470–1550). Mężczyzna ze słuchawkami (x 560–700) ma teraz dłoń na klawiaturze zamiast przy mikrofonie — siedzi. Wszyscy w tle siedzą, głowy na jednej wysokości (y 480–545). **Kadr i Marta bez zmian** (różnica 0 % w obszarze x 700–1708 poza pasem tła), rekwizyty bez zmian: 1 telefon stacjonarny Marty (x 160–385, y 750–900), telefon w prawej ręce przy prawym uchu, telebim z lewej. Stara uwaga z rundy 1–4 (telefon ekranem na zewnątrz) bez zmian. |
| **UJ7-09-10_v4** | **OK** | Duże zbliżenie en face (czoło od y 0, broda y 750, szyja do dołu); twarz w prawej części kadru (x 700–1600). **Tło całkowicie nieostre:** brak mapy i telebimu; jedyny zielonkawy element to rozmyty prostokąt x 415–525, y 405–480 (bez kształtu mapy); sylwetki ludzi to plamy bez twarzy i słuchawek (x 105–140, y 445; x 250–290, y 495; x 1600–1708, y 490–600). **Telefon** po lewej stronie kadru = PRAWE ucho (en face), x 780–950, y 300–790; linia policzka i szczęki rysowana na telefonie (telefon za policzkiem), dolna część schodzi przed szyję, nie na policzek; do ust (x 1020–1220, y 590–630) zostaje ok. 80 px. Cztery palce (x 700–860, y 350–650), kciuk niewidoczny, bez zrostów. **Uwaga drobna:** na dole telefonu słaby owal (x ≈ 865, y ≈ 690) — jak przycisk home, czyli ekran ku kamerze (ta sama stara uwaga co w 07_v3); przy 480p niewidoczny. **Mimika:** nieruchoma, wzrok w jednym punkcie, usta zamknięte, brwi lekko ściągnięte (x 1120–1150, y 220–260) — identycznie jak v2 i v3; łez brak, oczy suche. Biały punkt światła na czubku nosa (x ≈ 1085, y ≈ 467) był już w v2 i v3. Brak regresji twarzy (plansza v2|v3|v4). |

## Monitor w UJ7-05 — „przy prawym monitorze”

Na planach z dwoma monitorami (`02_v3`, `S6-stanowisko_ref_v2`, `15_v3`) telefon stacjonarny stoi po prawej stronie
PRAWEGO monitoru (z wykresem), czyli tego bliżej Marty. W zbliżeniach `03_v3`, `05_v4`, `06_v3`, `12_v4` widać tylko jeden
monitor — ten najbliżej Marty, przy lewej krawędzi kadru, z telefonem stacjonarnym między monitorem a Martą. Układ jest więc
zgodny z „przy prawym monitorze” i taki sam w 03, 05 i 06 (03: monitor x 0–190, telefon x 160–340; 06: monitor x 0–190,
telefon x 160–385; 05: monitor x 0–390, telefon x 400–610 — większy, bo kamera bliżej). **Skoku w wideo nie będzie.**
Jedyna formalna różnica: rozmyta treść ekranu w 05 (jasna plama, x 100–300, y 650–850) przypomina mapę z LEWEGO monitora,
a nie wykres z 12_v4 — przy tym rozmyciu i w ujęciu 3,4 s nieczytelne; bez naprawy.

## NIEUDANE

Brak. Naprawy i kolejna runda niepotrzebne.

## Zdanie dla właściciela

Trzy poprawione klatki (5, 6 i 9-10) są dobre: w 5 wrócił bliski kadr z kokiem i jednym telefonem stacjonarnym, w 6 nikt
już nie stoi, w 9-10 tło jest całkiem rozmyte, bez mapy — cały zestaw 15 klatek nadaje się do wideo.

## FINALNY zestaw 15 klatek (rekomendacja do wideo)

| # | Plik | Werdykt (runda) |
|---|---|---|
| 1 | `S6-stanowisko_ref_v2.jpg` | UWAGA (r4: wolne biurko w tle) — referencja, nie klip |
| 2 | `UJ7-01_start_v2.jpg` | UWAGA (r4: jedno wolne stanowisko po lewej Marty — zgodne z ECHO-160) |
| 3 | `UJ7-02_start_v3.jpg` | OK (r4) |
| 4 | `UJ7-03_start_v3.jpg` | OK (r4) |
| 5 | `UJ7-04_start_v3.jpg` | UWAGA do przyjęcia (r3: drobne resztki klawiszy przy górnej krawędzi) |
| 6 | `UJ7-05_start_v4.jpg` | **OK (r5)** |
| 7 | `UJ7-06_start_v3.jpg` | **OK (r5)** |
| 8 | `UJ7-07_start_v3.jpg` | OK (r4) |
| 9 | `UJ7-08_start_v3.jpg` | UWAGA (r4: wolne biurko przy prawej krawędzi) |
| 10 | `UJ7-09-10_start_v4.jpg` | **OK (r5)** |
| 11 | `UJ7-11_start_v3.jpg` | UWAGA (r4: wolne biurko przy prawej krawędzi) |
| 12 | `UJ7-12_start_v4.jpg` | OK (r4) |
| 13 | `UJ7-13_start_v3.jpg` | OK (r4) |
| 14 | `UJ7-14_start_v3.jpg` | UWAGA do przyjęcia (r3; = 04_v3 bez czarnego telefonu) |
| 15 | `UJ7-15_start_v3.jpg` | UWAGA (r4: ciągłość siwego sąsiada) |

Żadnej klatki z `odrzucone/` nie rekomenduję w miejsce obecnych. Kolejnej rundy nie zlecam.
