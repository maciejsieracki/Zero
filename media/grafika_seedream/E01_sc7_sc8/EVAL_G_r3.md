# EVAL r3 — KLATKI-sc7-sc8-SEEDREAM-G (6481b22, 1841b9e; decyzje 42f1f0c, 1187195)

**STATUS: PASS-WITH-NOTES**

## Sprawdzone od zera (`unshare -rn`, 0 płatnych wywołań)
- **B1:** zdanie CAMERA K1 w UJ8-02 jest dosłownie z briefu w. 292, łącznie z „blackboard runs along the RIGHT edge” i drzwiami w tle. Zamknięte.
- **B2:** zdanie CAMERA K2 i drzwi „in the wall opposite the blackboard” w UJ8-16 są dosłownie z briefu w. 624. Zamknięte.
- **N1:**
  - `M10_mirrored.png` to odbicie `M10_glowny` piksel w piksel (maks. różnica 0, 2560×1440, PNG). Obie sumy SHA zgadzają się z plikiem meta.
  - Przypis to FCD2 w. 39 i DEC w. 1730/1746. UJ8-21 używa M10_MIRR, a słowny opis orientacji usunięto.
  - Korelacja z GPT UJ8-21 wynosi ≤0,10.
- **N2:** zdanie „All mouths CLOSED, lips together” jest w RULES UJ8-02 i UJ8-16.
- **Usunięte zdania pilota (porównanie zdanie po zdaniu ze źródłem):**
  - paski, ramki, dymki, „no extra hands/limbs”, „Nobody bows” i zakaz tekstu stoją w Avoid;
  - „black flat shoes” i „mouth closed” w UJ8-16 stoją w REQUIRED i RULES;
  - słowo „lowered” zastępuje G w. 305;
  - niczego nie dopisano, a UJ9-16 nie ma strat.
- **Limit i pilot (atrapa na kopii):**
  - powyżej 650 słów kod 2 (UJ8-04, 746 słów);
  - UJ8-17 jest gotowa, ale spoza `PILOT`, więc kod 2;
  - awaria daje kod 5 i wpis `blad`; bez `--ponow` kod 2, z `--ponow` przechodzi;
  - kod 2 przy istniejącym pliku i przy udanym wpisie;
  - wyłącznie `Bearer proxy-injected`, 0 odczytów env, w rejestrze nie ma nagłówków;
  - w repo ECHO-259 daje kod 2, także z `--ponow`.
- **1841b9e:** regeneracja JSON była konieczna, bo dry-run porównuje JSON. Zmieniły się tylko `limit_slow` (×18) i `za_dlugi` (×6), prompty bez zmian. PROMPTY zmieniają tylko „limit 550 → 650”. Pliki są spójne.
- **Zakres:** commity Operatora zmieniają tylko katalog tematu, bez usunięć. Nowy jest `ref_pochodne/`, w obrębie allowlisty. DIFF RAZEM = 0, polecenie (błąd) 0.

## Uwagi
- **N3 (niebl., do świadomej akceptacji):** literalnie nie spełnia pkt 5. Bez dosłownego odpowiednika zostały usunięte:
  - rysy twarzy;
  - „shoulder-length… with loose strands”;
  - „almost black long-sleeve top, round neckline, sleeves pushed up”;
  - u Marka „collared”, „to the elbows”, kolor oczu i brwi.

  Niesie je przyjęta referencja tożsamości. Tak przewiduje zlecenie: referencje służą do tożsamości i wyglądu, a w r2 uznano to za kosmetyczne. Przywrócenie dałoby UJ8-02 ok. 700 słów, ponad limit.
- **N4 (kosm.):** rola referencji postaci to „face, hair, clothes”, bez „not pose or background”. Przed kopiowaniem pozy chroni tylko MODE.
- **N5 (ryzyko, bez zmian):** w repo nadal nie ma źródła o limicie długości promptu Seedream. UJ8-02 ma 645 słów, a poprawki z G stoją na początku, więc pilot to zweryfikuje.

**Następny krok:** FC. Płatny pilot dopiero po zdjęciu ECHO-259.
