# Ocena Evaluatora — ZERO-E01-REF-001-sala-pse-pelna, runda 4 (_v5 + plansza FINAL)

Oceniam tylko obrazy, w pełnej rozdzielczości, własnymi pomiarami (PIL/numpy) i oglądaniem wycinków. Nie czytałem
raportów Operatora, plików meta.json, logów kosztów ani skryptów gen_*. Stan repo: commit 61e02a9. Wycinki:
`/tmp/claude-0/-home-user-Zero/3337db06-529b-5b00-81d6-a0a7013a451d/scratchpad/ewaluator_ref/r4/`.

## STATUS: **FAIL**

Wzór `PL_mapa_czerwona_v5` i `PL_widok_S_v5` przechodzą. Pozostałych 6 wariantów kamery glowny ma nowy błąd
kompozycji przy mężczyźnie z pierwszego planu.

## Zarzuty z rundy 3

| Zarzut | Wynik |
|---|---|
| Ghosting w lewej połowie rodziny glowny | **usunięty**: postacie w x 0–620, y 780–1240 są kryjące; kubek czarny jak we wzorze |
| Wydłużone biurko we wzorze | **korekta mojej oceny z r3:** w oryginale przednie prawe biurko też sięga ok. x 1830 (blat widać za dużym krzesłem z pierwszego planu), więc nie było wydłużenia. W v5 blat zaczyna się ok. x 1890 — mieści się w obrysie oryginału. Brak wady. |
| Szew przy blondynce (wzór) | **usunięty**: ramię kryjące, bez rozmycia |
| Puste oparcie w PL_widok_S | **rozstrzygnięte**: oparcie (ok. x 1106–1203, y 746–832) zasłania teraz ruda kobieta siedząca przy nim; łata czysta, poza nią v5 = v4 |

## Lista z rund 1–3

- **Krzesło Marty:** we wszystkich 7 obrazach glowny pełne, puste i odsłonięte (ok. x 1620–1860, y 900–1290).
  Pozostałe krzesła przy biurkach są zajęte.
- **Różowy odcień:** brak. R−G (oryginał/v5) na blacie i podłodze różni się o ≤1 w każdym wariancie.
- **Górna część kadru i telebim:** bez zmian (średnia różnica 0,26–0,35).
- **Postacie:** nikt nie stoi ani nie chodzi; nie ma sobowtórów Marty ani Tomka; obsada jest jednakowa w całej rodzinie
  glowny.
- **odrzucone/:** zawiera wszystkie v2, v3 i v4 zgodnie z listą z r3, plus oba zero_day_v2. W katalogu głównym zostały
  tylko wersje finalne: N/E v3, widok_S i W v4, PL_widok_S v5, glowny v5.
- **Plansza `REF_sala_pelna_FINAL_do_akceptacji.jpg`** (2572×12040): 15 par oryginał | FINAL, białe pogrubione podpisy
  na czarnym pasku, czytelne. Wersje na planszy zgadzają się z plikami.

## Błędy w _v5

Dotyczą: `PL_glowny_v5`, `PL_popoludnie_v5`, `PL_mapa_pomaranczowa_v5`, `PL_mapa_czerwona_v1_mapa_pomaranczowa_v5`,
`glowny_v5`, `wariant_swiatla_v5`. Wzór ich nie ma.

1. **Mężczyzna w białej koszuli przy prawym przednim biurku** (ok. x 1950–2260, y 1150–1440):
   - Jego spodnie, nogi i dolna część krzesła są przykryte półprzezroczystym frontem biurka. Widać ciemne plamy
     i kontur krzesła prześwitujący przez szafkę.
   - Obok, na krześle blondynki (ok. x 1850–2000, y 1000–1150), są ciemne plamy-resztki.

   We wzorze mężczyzna ma pełne czarne spodnie i krzesło przed biurkiem.
2. **Lewy mężczyzna w słuchawkach** (ok. x 60–140, y 800–830): przez czubek jego głowy przechodzi ciemna belka —
   górna krawędź monitora z tła, narysowana na wierzchu postaci. We wzorze głowa jest cała.

**Poprawka (6 plików):** obszar prawego przedniego biurka z mężczyzną (ok. x 1800–2300, y 950–1440) oraz głowę lewego
mężczyzny (ok. x 40–160, y 780–860) wkleić z `PL_mapa_czerwona_v5` z pełnym kryciem i twardą maską, w kolejności
warstw: postać nad meblami. Potem zrobić korektę jasności do wariantu (popołudnie cieplej) bez przezroczystości.

## Wersje po tej rundzie

- **Gotowe (9):** PL_mapa_czerwona_v5, PL_widok_N_v3, widok_N_v3, PL_widok_E_v3, widok_E_v3, PL_widok_S_v5,
  widok_S_v4, PL_widok_W_v4, widok_W_v4.
- **Do poprawy (6):** PL_glowny_v5, PL_popoludnie_v5, PL_mapa_pomaranczowa_v5, PL_mapa_czerwona_v1_mapa_pomaranczowa_v5,
  glowny_v5, wariant_swiatla_v5.
- **Plansza:** po poprawkach zaktualizować te 6 pozycji.
