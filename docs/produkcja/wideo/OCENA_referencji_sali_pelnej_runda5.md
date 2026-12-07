# Ocena Evaluatora — ZERO-E01-REF-001-sala-pse-pelna, runda 5 (_v6 rodziny glowny)

Oceniam tylko obrazy i własne pomiary (PIL/numpy); bez raportów Operatora, plików meta.json, logów i skryptów.
Stan repo: commit d1ab426. Wycinki:
`/tmp/claude-0/-home-user-Zero/3337db06-529b-5b00-81d6-a0a7013a451d/scratchpad/ewaluator_ref/r5/`.

## STATUS: **PASS**

## Zarzuty z rundy 4 (6 plików _v6)

| Zarzut | Wynik |
|---|---|
| Mężczyzna w białej koszuli — półprzezroczysty front biurka na nogach | **usunięte**: pełne czarne spodnie i całe krzesło przed biurkiem, nic nie prześwituje (ok. x 1950–2260, y 1150–1440) |
| Plamy na krześle blondynki | **usunięte**: krzesło i nogi są czyste |
| Belka przez głowę lewego mężczyzny | **usunięta**: głowa cała, krawędź monitora z tła jest za postacią |

## Nowe błędy — sprawdzenie

- **Zakres zmian v5→v6:** zmiany są tylko w obszarach wklejek (x 40–160, y 778–860 oraz x 1800–2300, y 950–1440).
  Poza nimi średnia różnica wynosi 0,18–0,22 poziomu (rekompresja q=97), czego na oko nie widać.
- **Szwy i skok jasności na granicach** (średnia z 3 px po obu stronach):
  - x 1800: 0,6–1,0 (w v5 było 0,5–1,1);
  - x 2300: ≤0,2;
  - y 950: 0,1–1,1 (w v5 1,8–3,5, czyli lepiej).

  Na powiększeniu nie widać szwu ani obwódki wokół głowy. Wklejka jest dopasowana jasnością do każdego wariantu
  (różnica względem wzoru 10,6–18,3, to korekta światła, a nie surowa kopia).
- **Różowy odcień:** brak. R−G blatu i podłogi jest jak w oryginale (różnica ≤1); w obszarze wklejki −3…−1 → 0…+1,
  bez widocznego zaróżowienia.
- **Krzesło Marty:** nienaruszone. Różnica v5→v6 wynosi 0,08 w x 1620–1800 i 1,5–2,0 na skraju x 1800–1860 (granica
  wklejki, niewidoczna). Krzesło jest puste, pełne i odsłonięte.
- **Pozostałe krzesła i obsada:** wszystkie pozostałe krzesła zajęte. Obsada jest identyczna we wszystkich 7 obrazach
  glowny. Nikt nie stoi, nie ma sobowtórów Marty ani Tomka.

## Plansza i pliki

- **`REF_sala_pelna_FINAL_do_akceptacji.jpg`** (2572×12040): 15 par oryginał | FINAL, białe pogrubione podpisy na
  czarnym pasku. Wersje na planszy zgadzają się z plikami: 6 × v6, PL_mapa_czerwona_v5, PL_widok_S_v5, N/E v3,
  widok_S/W v4, PL_widok_W v4.
- **`odrzucone/`:** zawiera 6 plików _v5 z `.meta.json` oraz poprzednią planszę `REF_sala_pelna_FINAL_do_akceptacji_v5.jpg`.
- **9 obrazów zatwierdzonych w r4 nie zmieniło się:** według git log ostatnie zmiany są z commitów 60e0023, 851f0bc
  i 61e02a9, wcześniejszych niż runda 5.

## Finalny zestaw (15)

| Wersja | Obrazy |
|---|---|
| _v6 | PL_glowny, PL_popoludnie, PL_mapa_pomaranczowa, PL_mapa_czerwona_v1_mapa_pomaranczowa, glowny, wariant_swiatla |
| _v5 | PL_mapa_czerwona, PL_widok_S |
| _v4 | widok_S, PL_widok_W, widok_W |
| _v3 | PL_widok_N, widok_N, PL_widok_E, widok_E |

## Uwagi spoza zakresu tego tematu (bez wpływu na PASS)

Obrazy bez „PL” mają na telebimie mapę Japonii (widok_E pustą zieloną płaszczyznę) — tak było w oryginałach. Do kadrów
kanonicznych używać wariantów PL.
