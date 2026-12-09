# Final Control klatek sc. 7 — paczka 01, węzeł P01-a

Etap: FINAL CONTROL wobec `OCENA_KLATEK_sc7_sc8_P01_a_r1.md`. Punktem odniesienia są obrazy, nie raporty `.md` ani MANIFEST. SHA-256 wszystkich 5 PNG zgodne z SHA256SUMS.txt (sprawdzone ponownie). Cropy ×1,2–4 zostają w scratchpadzie (`fc_p01a/`).

| Klatka | Evaluator | FC | Zgoda |
|---|---|---|---|
| UJ8-01 | BLOCK | **ODRZUCONA** | tak |
| UJ8-04 | CLEAR | **ODRZUCONA** | **nie** |
| UJ8-10 | CLEAR | **PRZYJĘTA** (statycznie) | tak |
| UJ8-11 | BLOCK | **ODRZUCONA** | tak |
| UJ8-12 | BLOCK | **ODRZUCONA** | tak |

Najsłabsza klatka: **UJ8-12**. Ma dwa niezależne odstępstwa od M09 i zajmują one ok. 40% kadru.

## UJ8-01 (K3) — ODRZUCONA
K-001, punkt po punkcie:
- Szara ściana: usunięta. Ściana jest ciepła, ochra (crop `01tl`, `01tr`).
- Uchwyty: brak, crop `01tl` i `01tr`.
- Szare pasy pod kredą: **są**. Crop `01chalk` (x 820–1100, y 930–990, ×4) pokazuje jasny prostokąt pod białą i pod żółtą kredą, y≈960–962. Na `01tl`/`01tr` widać też jasnoszary obrys lewej i górnej krawędzi ramy.
- Błąd realny (V-03 C, B-234). Poprawka Evaluatora jest jednoznaczna.

**Poprawka:** maską tylko pas półki pod obiema kredami oraz zewnętrzny obrys ramy. Przemalować pas pomarańczowobrązowym drewnem półki, a obrys brązem ramy. Reszta bez zmian (B-235).

## UJ8-04 (K2) — ODRZUCONA (Evaluator przeoczył)
- **V-55/V-56 C, B-228, ciągłość K2:** filar między oknami ma przy górnej krawędzi (y=20, gdzie nie zasłaniają go włosy) szerokość x 689–1130, czyli ≈440 px. Lewe okno ma ≈550 px, więc filar to ≈0,8 szerokości okna.
- W UJ8-10 (ta sama K2, ta sama ściana) filar ma x 521–649, czyli ≈128 px przy oknie ≈477 px (≈0,27).
- W M09 (crop `m09win`) filar ma ≈0,4–0,6 szerokości okna.
- Zastrzeżenie Evaluatora o „zasłonięciu włosami” nie dotyczy górnego pasa (crop `04top`).
- Pozostałe punkty TRUE:
  - V-11–V-14: twarz, włosy, koszula z kieszenią po jego lewej, zgodnie z `DABROWSKI_P2_41_glowny`.
  - V-17: usta zamknięte (`04face`).
  - V-20: patrzy w lewo.
  - V-16: dłoni brak.
  - B-236: okna miękko nieostre, bez ostrych wysp (`04win`).

**Poprawka:** tylko tło. Filar między oknami zwęzić do ok. 1/3 szerokości okna, jak w UJ8-10 i M09. Okna, parapet i Marek bez zmian.

## UJ8-10 (K2) — PRZYJĘTA (klatka statyczna)
Sprawdzone:
- V-09: dokładnie 1 osoba.
- V-11–V-14: twarz, fryzura, strój jak w referencji.
- V-17: usta zamknięte (`10mouth`).
- V-19: siedzi; oparcie jest drewniane i jedno, bez deformacji (`10chair`).
- V-20: patrzy w lewo w górę.
- V-35: dwa okna wschodnie, noc.
- V-08: lampka i stolik z epoki (`10lamp`).
- V-45: brak logo.
- B-229: brak widocznych dłoni.

Uwagi niebokujące:
- Stolik z lampką stoi po lewej, czyli od strony tablicy. W M09 stolik jest bliżej południa, więc geometria K2 zostaje WAIT do bazy B1.
- Ciągłość z UJ8-09: WAIT.

## UJ8-11 (K4) — ODRZUCONA
- **V-31/V-33, B-228:** skrzydło ma x≈855–1565 (≈710 px). Od górnej krawędzi do klamki jest ≈390 px, co daje szerokość ≈1,8 m.
- W UJ8-12 skrzydło ma ≈260 px przy ≈300 px do klamki, czyli ≈0,9 m. Błąd realny.
- Klamka po prawej, zawiasy po lewej, drzwi zamknięte: TRUE.
- Vera lewa, Marek prawy, usta zamknięte: TRUE.

Uwagi:
- Lekki uśmiech Very, a negatyw zawiera „smiling”.
- Nie widać końca blatu z prawej. To dopuszczalne przy ciasnej dwójce.

**Poprawka:** tylko drzwi. Skrzydło o połowę węższe (≈90 cm) przy tej samej wysokości, a odsłonięty pas po lewej ma być gładką ścianą. Przy okazji: usta Very neutralne, bez uśmiechu.

## UJ8-12 (K1) — ODRZUCONA
- **V-41/V-36:** szafki blatu zachodniego są kremowobiałe (x 775–1490, y 600–941). W M09 są brązowe, drewniane.
- **V-23/V-25:** mikroskop (x≈1230–1350, y≈400–615) jest spoza briefu §4.1 i M09.
- Błędy realne. Poprawka wykonalna.
- TRUE: drzwi (klamka prawa, zawiasy lewe, ≈0,9 m), tablica przy prawej krawędzi, obie kredy na półce, usta zamknięte, spojrzenie w prawo.

**Poprawka:** szafki brązowe, drewniane, z szufladami jak w M09; usunąć mikroskop (zostają lampka i jeden stos kartek). Reszta identyczna.

## Uwagi wspólne
- UJ8-04/10/11/12 mają 1672×941 (16:9, bez ramek; V-01 TRUE co do formatu). Przed montażem trzeba zrobić eksport 1920×1080 przez bezstratne skalowanie, bez nowej generacji.
- Marek wygląda młodziej niż na 41 lat, ale zgodnie z referencją `glowny`. Nie blokuje.
- Werdykty Evaluatora opierają się na cropach i pomiarach, nie na deklaracjach wykonawcy. Jedyny błąd metody: przy UJ8-04 nie zmierzono filara w odsłoniętym pasie.
