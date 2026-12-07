# OCENA klatek startowych T−10, runda 3 (Evaluator, ZERO-E01-T10-KLATKI-009, ECHO-182)

Data: 2026-12-07. Oceniany commit: f81a3d1. Raportu Operatora, meta.json ani skryptów nie czytałem.
Metoda: wycinki 3–6× (część z autokontrastem), porównanie pikseli z wersjami w `odrzucone/`, profile jasności, maski skóry i rękawów, `git log --follow`. Koszt: 0 USD.

## STATUS: PASS-WITH-NOTES

| Klatka | Kartki (moje liczenie) | Ślady łatki | Dłonie i rękawy | Git |
|---|---|---|---|---|
| T10-01_start | **2**: lewa osobno, środkowa pod dłońmi; nie ma stosów ani klinów | n/d (bez zmian) | OK | 1 commit, bez zmian |
| T10-02_start_v2 | **2**: lewa z liniami tekstu, środkowa gładka pod dłońmi; trzecia kartka po prawej i warstwy stosu usunięte | Zmiany tylko w x 734–1171, y 675–714. Po prawej nie ma ducha kartki. Ślad cienia przedramienia i pionowy refleks przy x ok. 1050 to przedłużenie refleksu blatu, który był już w v1, a nie schodek. | piksele skóry identyczne z v1 (różnica 0) | nowy plik; v1 → `odrzucone/` (R100) |
| T10-03_start | 0, blat poza kadrem; zgodne z ECHO-182 | n/d | n/d | 1 commit, bez zmian |
| T10-04_start_v4 | **2**: górna z liniami pod dłońmi, dolna gładka wysunięta w lewo; nie ma klinów spod spodu | Zmiany tylko w x 596–975, y 703–796. Profile blatu są równe (245–248), bez płaskich plam i krawędzi maski. Smuga z v2 nie wróciła. | skóra i rękawy identyczne z v3 (różnica 0) | nowy plik; v3 → `odrzucone/` (R100) |

**Plansza `T10_klatki_FINAL_v2_do_akceptacji.jpg`:** nowa nazwa, więc nic nie nadpisano. Kafle i podpisy zgadzają się z plikami (01 v1, 02 v2, 03 v1, 04 v4). Podpisy są duże, białe na czarnym pasku. Wszystkie odrzucone wersje leżą w `odrzucone/`.

## Uwagi (nieblokujące)

- **U1, spójność kartek:** w T10-02 kartka pod dłońmi jest gładka, bez linii. W T10-04 kartka pod dłońmi ma linie, a gładka jest ta wysunięta. W T10-01 i T10-02 kartki leżą obok siebie, w T10-04 częściowo na sobie. Między T10-02 a T10-04 jest zbliżenie T10-03 i zmiana kamery, więc przy cięciu raczej nie razi.
- **U2:** na górnej krawędzi górnej kartki w T10-04, przy lewej dłoni (ok. x 698, y 712), jest drobny ząbek linii. Był już w v3. Widać go dopiero przy 6×, w skali 1:1 jest niewidoczny.
