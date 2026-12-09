# Ocena klatek sc. 7 — paczka 01, węzeł P01-a, runda 1 (niezależny Evaluator)

Etap: INDEPENDENT, nie Final Control. Paczka `media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/`. Dla wszystkich pięciu plików SHA-256 = SHA256SUMS.txt. Raporty `.md` wykonawcy przeczytano po werdykcie. Cropy ×2–4 leżą poza repo.

| Klatka | px / SHA (8) | Werdykt | Przebieg |
|---|---|---|---|
| UJ8-01 | 1920×1080 / c585a724 | **BLOCK** | 2 z 5 |
| UJ8-04 | 1672×941 / 16dc0b42 | **CLEAR** | 1 |
| UJ8-10 | 1671×941 / 09e097d3 | **CLEAR** | 1 |
| UJ8-11 | 1672×941 / c73b1d42 | **BLOCK** | 1 |
| UJ8-12 | 1672×941 / 7afe329a | **BLOCK** | 1 |

Wspólne dla 04/10/11/12: proporcje 1,777 (16:9), bez ramek. Brakuje eksportu 1920×1080 („Dowód dla klatki” pkt 1), więc trzeba go dostarczyć przed FC. Ciągłość z niedostarczonymi poprzednikami (UJ8-03 END, -07, -09) ma status WAIT. CLEAR obejmuje tylko klatkę statyczną.

## UJ8-01 (K3, insert) — BLOCK
Zarzuty K-001 sprawdzone po kolei:
- Szara ściana: **usunięta**. Średnie RGB ściany wynosi 159/128/84 przy dole, 129/108/71 u góry i 139/119/83 przy prawej krawędzi, przy M09 ≈140/109/69. Przy lewej krawędzi ciepła poświata lampki (225/179/113).
- Uchwyty: **brak**, potwierdzone na cropach `01tl` i `01tr`.
- Szare pasy pod kredą: **nadal są** (V-03/V-04, C). W `c_01` ×4, w pasie y 961–962 pod kredami (x 867–948 i 978–1048), jest odbarwiony prostokąt (RGB 154–179/117–137/100–118). Poza kredami ta sama linia półki ma pomarańczowy blask 205–235/133–151/83–92. Na brzegach pasów widać ciemne „zęby” maski. W rzędzie y=81 przez górną ramę biegnie też neutralnie szara linia (142/140/142 i 118/118/125), a przy prawej krawędzi ramy (x≈1843–1847) szary obrys.

Wynik TRUE: V-01, V-07, V-09 (0 osób), V-23 (1 biała i 1 żółta kreda), V-25 (stan A), V-41, V-44.
**Poprawka:** „Zmień TYLKO: pasek blasku półki pod obiema kredami (y≈961–962) przemaluj tym samym pomarańczowym blaskiem co reszta półki. Szarą linię na górnej krawędzi ramy i szary obrys po prawej zamień na brąz ramy. Reszta bez zmian.”

## UJ8-04 (K2, Marek) — CLEAR
Sprawdzone punkty i dowody:
- V-09: dokładnie 1 osoba.
- V-11–V-14 (crop `04eye`, obok `DABROWSKI_P2_41_glowny` i `_3_4_lewo`): kanciasta twarz, mocne brwi, ciemnobrązowe oczy, gładko ogolony, wiek jak na referencji. Szarooliwkowa koszula z kieszenią na jego lewej piersi.
- V-17 (crop `04m`): usta zamknięte.
- V-18/V-20: patrzy w LEWO kadru, brwi lekko ściągnięte.
- V-16/V-22: dłoń z kredą poza kadrem, zgodnie z kartą.
- V-35/V-64 (crop `04bg`): dwa okna z filarem i parapetem, wzór okien jak w M09, okna miękko nieostre.
- V-07: ciepłe światło z lewej.
- V-08, V-44: brak urządzeń i tekstu.

## UJ8-10 (K2, Marek siedzi) — CLEAR
Sprawdzone punkty i dowody:
- V-09: 1 osoba.
- V-11–V-14: twarz, włosy i koszula jak w UJ8-04 i na referencji.
- V-17 (crop `10m`): usta zamknięte.
- V-19: siedzi, z prawej oparcie drewnianego krzesła.
- V-20: patrzy w lewo, w górę.
- V-35 (crop `10l`): okna z nocnymi światłami, przed nimi stolik z lampką jak w M09.
- V-16: dłonie poza kadrem.
- V-44: brak tekstu.

Uwaga, nie bloker: filar między oknami jest węższy niż w UJ8-04. Część filara w UJ8-04 zasłaniają włosy, więc pomiar jest niejednoznaczny. Do sprawdzenia w FC.

## UJ8-11 (K4, dwójka) — BLOCK
- **V-33/V-31 (C), B-228:** skrzydło drzwi ma ok. 655 px szerokości (x 885–1540), a od górnej krawędzi do klamki jest ok. 385 px (y 55→440). Przy klamce na ok. 1 m daje to ok. 1,7 m szerokości. W UJ8-12 te same drzwi mają ok. 0,9 m (260 px na 305 px). Crop `c_11door`.

Wynik TRUE: B-227 (bliska dwójka, nie pełne sylwetki), V-21 (Vera z lewej, Marek z prawej), V-30 (klamka po prawej, zawiasy po lewej), V-32 (drzwi zamknięte), V-35 (okno z lewej), V-17 (crop `11v` i `11m`), V-20.
Uwaga: Vera ma lekko uniesione kąciki ust, a negatyw promptu zawiera „smiling”.
**Poprawka:** „Zmień TYLKO drzwi: pojedyncze skrzydło ok. 90 cm, czyli o połowę węższe przy tej samej wysokości i klamce po prawej. Zamknięte, jak w UJ8-12. Postaci i reszta identyczne.”

## UJ8-12 (K1, Vera) — BLOCK
- **V-41/V-36 (C), B-228:** blat zachodni ma kremowobiałe szafki (x 775–1490, y 600–941). W M09 blat ma brązowe drewniane szuflady.
- **V-23/V-25 (C):** na blacie stoi mikroskop (x 1230–1350, y 400–615). Nie ma go w briefie §4, w M09 ani w innych klatkach.

Wynik TRUE:
- V-11–V-14 (crop `12m`, obok `VERA_P2_35_glowny`).
- V-17: usta zamknięte.
- V-20: patrzy w prawo.
- V-30: klamka po prawej, skrzydło ok. 90 cm.
- V-23: kredy na półce.
- V-44: brak tekstu.
- Tablica przy prawej krawędzi.
- Crop `12h`: brak halo wokół postaci.

**Poprawka:** „Zmień TYLKO blat: szafki brązowe, drewniane, z szufladami jak w M09, jasnoszary blat. Usuń mikroskop. Zostaw lampkę i jeden stos kartek. Vera, tablica i drzwi identyczne.”

## Krok 8
Wykonawca nie wskazał resztek maski w UJ8-01, szerokości drzwi w UJ8-11 ani mikroskopu i szafek w UJ8-12.
