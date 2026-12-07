# Ocena Evaluatora — ZERO-E01-REF-001-sala-pse-pelna, runda 3 (wersje _v4)

Zasady jak w rundach 1–2: oceniam tylko obrazy, w pełnej rozdzielczości, z powiększeniami i pomiarami. Nie czytałem
raportów Operatora, plików `.meta.json`, logów kosztów ani skryptów. Obowiązuje ECHO-175: zero_day wyłączone z tematu;
miejsce Marty to prawe krzesło przy przednim centralnym biurku w kamerze glowny; w widokach N/E/S/W 0 wolnych krzeseł;
jeden zestaw statystów (wzór: `PL_mapa_czerwona`). Dla widoków N i E obowiązują wersje `_v3` z rundy 2.

Wycinki: `/tmp/claude-0/-home-user-Zero/3337db06-529b-5b00-81d6-a0a7013a451d/scratchpad/ewaluator_ref/r3/`.

## Sprawdzenie poprawek z rundy 2

| Wada z r2 | Stan w _v4 | Dowód |
|---|---|---|
| Krzesło Marty półprzezroczyste i zasłonięte | **naprawione** we wszystkich 7 obrazach glowny | krzesło (ok. x 1620–1860, y 900–1290) jest pełne, puste i odsłonięte; siwy mężczyzna siedzi teraz przy prawym przednim biurku |
| Różowy refleks na blacie i podłodze | **naprawione** | R−G (oryginał/v4): narożnik blatu −8/−8, −5/−5, −8/−8, −6/−7, −10/−10, −9/−9; podłoga ±1 od oryginału każdego wariantu |
| Duch starego krzesła w widoku W | **naprawione** (PL i bez PL) | na powiększeniu ok. x 1560–2060, y 900–1440 nie ma resztek oparcia, podłokietnika ani kółka |
| Nierozstrzygalne oparcia w środkowym rzędzie S | widok_S: **rozstrzygnięte**; PL_widok_S: 2 z 3 rozstrzygnięte | PL_widok_S: oparcie ok. x 1112–1170, y 770–830 stoi przed rudą kobietą zwróconą do kamery; nadal nie da się rozstrzygnąć, czyje jest |

Górna część kadru w rodzinie glowny jest bez zmian (średnia różnica 0,3). Nikt nie stoi ani nie chodzi. Nie ma
sobowtórów Marty ani Tomka.

## Nowe wady w _v4

1. **Podwójna ekspozycja (ghosting) w 6 wariantach glowny** (wszystkie oprócz wzoru): postacie z lewej połowy kadru
   (ok. x 0–620, y 780–1240) są przenikające — przez nie widać tło.
   - Na plecach mężczyzny w beżowym swetrze widać przezroczysty kubek.
   - Na lewym mężczyźnie i na rudej kobiecie widać pręgi i nogi krzeseł.
   - Kubek na biurku jest zielony, we wzorze czarny.

   Wzór `PL_mapa_czerwona_v4` jest w tym miejscu czysty. Pomiar odchylenia od wzoru: glowny 11–16, pozostałe warianty
   6–11 (to nie jest tylko różnica oświetlenia).
2. **Przednie prawe biurko wydłużone w lewo o ok. 200 px** (blat zaczyna się ok. x 1835, w oryginale ok. x 2040), żeby
   posadzić przy nim siwego mężczyznę. Biurko nie blokuje krzesła Marty. Ta sama zmiana jest we wszystkich 7 obrazach,
   więc kadry są ze sobą spójne. Uwaga, nie dyskwalifikacja.
3. **Blondynka obok krzesła Marty** (ok. x 1880–2000, y 880–1040): jej lewe ramię miękko rozmywa się w blat; widać
   szew. Kosmetyczne; jest też we wzorze.

Światło wklejonych postaci: przy pełnym kryciu postacie są neutralne również w PL_popoludnie (brak ciepłego tonu
popołudnia). Kosmetyczne.

## Werdykty

| Obraz | Wersja | Werdykt |
|---|---|---|
| PL_mapa_czerwona (wzór) | _v4 | OK-Z-UWAGĄ (biurko +200 px, szew blondynki) |
| PL_glowny | _v4 | **NIEUDANA** (ghosting) |
| PL_popoludnie | _v4 | **NIEUDANA** (ghosting) |
| PL_mapa_pomaranczowa | _v4 | **NIEUDANA** (ghosting) |
| PL_mapa_czerwona_v1_mapa_pomaranczowa | _v4 | **NIEUDANA** (ghosting) |
| glowny | _v4 | **NIEUDANA** (ghosting, najsilniejszy) |
| wariant_swiatla | _v4 | **NIEUDANA** (ghosting) |
| PL_widok_W | _v4 | OK |
| widok_W | _v4 | OK-Z-UWAGĄ (kadr −6 px z v2, mapa Japonii) |
| PL_widok_S | _v4 | OK-Z-UWAGĄ (1 oparcie nierozstrzygalne) |
| widok_S | _v4 | OK-Z-UWAGĄ (sufit przerysowany z v2) |

**Jedna poprawka dla 6 NIEUDANYCH:** warstwę ludzi z lewej połowy przenieść ze wzoru `PL_mapa_czerwona_v4` z pełnym
kryciem i twardą maską (bez mieszania z v2/v3). Kubek ma być czarny jak we wzorze. Nie ruszać krzesła Marty ani blatu,
bo te są już poprawne.

## Czy GOAL jest spełniony

**Nie w całości.** Wszystkie widoki N/E/S/W i wzór spełniają GOAL. Sześć obrazów kamery glowny (poza wzorem) czeka
na poprawkę ghostingu.

## Finalny zestaw (15 obrazów, bez zero_day)

| Obraz | Wersja finalna |
|---|---|
| PL_mapa_czerwona | **_v4** |
| PL_glowny | brak — wymaga _v5 (baza: _v4) |
| PL_popoludnie | brak — wymaga _v5 (baza: _v4) |
| PL_mapa_pomaranczowa | brak — wymaga _v5 (baza: _v4) |
| PL_mapa_czerwona_v1_mapa_pomaranczowa | brak — wymaga _v5 (baza: _v4) |
| glowny | brak — wymaga _v5 (baza: _v4) |
| wariant_swiatla | brak — wymaga _v5 (baza: _v4) |
| PL_widok_N | **_v3** |
| widok_N | **_v3** |
| PL_widok_E | **_v3** |
| widok_E | **_v3** |
| PL_widok_S | **_v4** |
| widok_S | **_v4** |
| PL_widok_W | **_v4** |
| widok_W | **_v4** |

## Do `media/referencje/miejsca/odrzucone/`

- **Teraz** (wszystkie wersje zastąpione):
  - `M02_PSE_SALA_PL_mapa_czerwona_v2`
  - `M02_PSE_SALA_PL_glowny_v2`, `_v3`
  - `M02_PSE_SALA_PL_popoludnie_v2`, `_v3`
  - `M02_PSE_SALA_PL_mapa_pomaranczowa_v2`, `_v3`
  - `M02_PSE_SALA_PL_mapa_czerwona_v1_mapa_pomaranczowa_v2`, `_v3`
  - `M02_PSE_SALA_glowny_v2`, `_v3`
  - `M02_PSE_SALA_wariant_swiatla_v2`, `_v3`
  - `M02_PSE_SALA_PL_widok_N_v2`, `M02_PSE_SALA_widok_N_v2`
  - `M02_PSE_SALA_PL_widok_E_v2`, `M02_PSE_SALA_widok_E_v2`
  - `M02_PSE_SALA_PL_widok_S_v2`, `_v3`; `M02_PSE_SALA_widok_S_v2`, `_v3`
  - `M02_PSE_SALA_PL_widok_W_v2`, `_v3`; `M02_PSE_SALA_widok_W_v2`, `_v3`
  - `M02_PSE_SALA_PL_zero_day_v2`, `M02_PSE_SALA_PL_zero_day_v1_mapa_pomaranczowa_v2` (ECHO-175)

  Każdy plik razem z jego `.meta.json`.
- **Po przyjęciu _v5:** `_v4` sześciu wariantów glowny oznaczonych w tabeli jako „wymaga _v5”.
