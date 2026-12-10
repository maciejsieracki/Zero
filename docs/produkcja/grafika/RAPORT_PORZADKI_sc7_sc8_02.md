# RAPORT PORZADKI-sc7-sc8-02 — runda 1 (Operator)

Temat: drzwi laboratorium sc7 (M09) w karcie P2. Kanon: nota orkiestratora w `autobot/DECYZJE.md` z 2026-12-10 (`widok_S`, wariant B).

## 1. Sprawdzenie obrazu kanonu (przed zmianą)
Obejrzałem obraz `media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_widok_S.jpg` (2560×1440) narzędziem Read.
- Dwa duże okna z nocnym miastem są po LEWEJ stronie kadru. To ściana wschodnia, więc kamera patrzy na południe, a wschód wypada po lewej.
- Ściana tylna (południowa) zajmuje w kadrze x ≈ 1015–2050, więc jej środek leży przy x ≈ 1530.
- Drzwi zajmują x ≈ 1135–1415 (środek ≈ 1275). Są więc na lewo od środka ściany, czyli **na wschód od środka**.
- Klamka jest po prawej stronie skrzydła, zawiasy po lewej. To zgadza się z kartą.
- Wniosek: obraz potwierdza notę. Nie ma podstaw do BLOCK.
- Uwaga poza zakresem: na prawej (zachodniej) ścianie obrazu wisi tablica, a według karty tablica jest tylko na ścianie N. Tego obrazu nie zmieniam, zgłaszam tylko do wiadomości sesji graficznej (por. karta sek. 5: „druga tablica na złej ścianie”).

## 2. Szerokie przeszukanie i ocena ręczna
Wzorce: drzwi, door, zach, wsch, west, east oraz lewej/prawej przy K1/K2/K4.

| Miejsce | Treść | Kamera | Ocena |
|---|---|---|---|
| Karta P2, w. 163 | „nieco na zachód od środka (`widok_S`)” | — | **SPRZECZNE**, poprawione |
| Karta P2, w. 166 | od krzesła Very do drzwi prosto na S, między krzesłami a stolikiem przy oknie | — | zgodne (wschód) |
| Karta P2, w. 171, 173 | tło K1 i K2: ściana południowa z drzwiami | K1 SW, K2 SE | strona nie jest podana, zgodne |
| Karta P2, w. 176, 345 | tło K4: ściana S z drzwiami, z prawej blat zachodni, z lewej okna | K4 S (wschód = lewa) | zgodne, strona drzwi nie jest podana |
| Karta P2, w. 312 i tab. w. 222 | krzesło Very wschodnie | — | zgodne |
| Karta P2, w. 395–401 (UJ8-17) | drzwi „w głębi na środku”, droga między krzesłami a stolikiem przy oknie | K1 SW | zgodne. Z rogu NE drzwi leżą bliżej osi kadru, strona nie jest podana |
| Karta P2, w. 408–418 (UJ8-18) | drzwi „w głębi na środku”, klamka po prawej stronie skrzydła | K2 SE | zgodne. Z rogu NW drzwi wypadają blisko środka, strona nie jest podana |
| Karta P2, w. 537–539 | od wschodniego krzesła do drzwi; drzwi w ścianie S | — | zgodne |
| Brief sc7/sc8, w. 121–125 | drzwi w ścianie „południowej”, bez strony | — | zgodne, brief nie podaje strony |
| Brief, prompty lab (w. 268–706) | „door in the wall opposite the blackboard”, „in the background centre”, „in the centre” | K1/K2/K4 | strona nie jest podana, zgodne. Promptów nie zmieniałem |
| Brief, trafienia kuchnia/PSE | doorway, glass doors, two-door cabinet | — | nie dotyczy laboratorium |

Wynik: po poprawce karta P2 i brief nie mają ani jednego opisu strony drzwi sprzecznego z kanonem.

## 3. Zmiana (było → jest)
- `docs/produkcja/wideo/KARTY_UJEC_P2.md` w. 163: było „nieco na zachód od środka (`widok_S`)”, jest „nieco na wschód od środka (`widok_S`)”, ze śladem `[PORZADKI-sc7-sc8-02: było …]`.
- Brief, prompty, statusy klatek, obrazy i DECYZJE.md zostały bez zmian.

## 4. Testy (S-MACIERZ, S-ZESTAW)
- `python3 -I narzedzia/macierz_zaleznosci.py check`: DIFF RAZEM = 0.
- `python3 -I narzedzia/skan_zestawu.py`: polecenie (błąd) 0, rc = 0.

## 5. Poza zakresem (według noty)
UJ8-11 (drzwi po prawej, za Markiem) poprawia sesja graficzna. WAIT UJ8-14 (brak pliku natywnego i masek) zostaje.

---

# Runda 2 (pozycja 2, zakres z noty DECYZJE 22baea7)

Plik: `media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md`, zmieniona wyłącznie §3.3 (UJ8-11, K4, kamera patrzy na S, więc wschód = lewa strona kadru).

## Sprawdzenie obrazów
- Bazowy obraz `E01_SC07_UJ8-11_start.png` (paczka 01, 1672×941): drzwi zajmują x ≈ 855–1565, w całości w prawej połowie kadru, za Markiem. To przeczy kanonowi.
- Wzorce: na `widok_S` drzwi stoją na wschód od środka ściany. Na UJ8-14 z paczki 02 drzwi są po lewej, ale ta klatka jest nieprzyjęta, więc nie trafiła do załączników.

## Zmiany w §3.3 (każda ze śladem „[PORZADKI-sc7-sc8-02 r2: was …]”)
- **(a) Tabela błędów:** dodałem błąd E3: drzwi po złej stronie, za Markiem po prawej, a w K4 powinny być po lewej. Podałem dowody (`widok_S`, karta P2 §1, noty DECYZJE).
- **TRUE, keep:** zostają jedno skrzydło, klamka po prawej, zawiasy po lewej, drzwi zamknięte, Vera po lewej i Marek po prawej. Położenie drzwi z paczki 01 jest wprost oznaczone jako nieprawdziwe.
- **(b) Poprawka E1 + E3 (wymiary dla 1920×1080):**
  - drzwi w LEWEJ połowie kadru, skrzydło ≈ 0,9 m (≈ 410 px);
  - krawędź zawiasów ≈ x 400, częściowo za głową Very; krawędź klamki ≈ x 820; klamka ≈ x 760, y 510, widoczna między głowami;
  - za Markiem (x ≈ 960–1920) tylko gładka ściana, bez drzwi i bez futryny.
- **(c) Metoda:** zamiast lokalnej edycji z maskami M1 i M2 jest pełna regeneracja (V-63). Uzasadnienie: przeniesienie drzwi na drugą połowę kadru wymaga przemalowania tła wzdłuż włosów obu postaci i całej prawej połowy, a właśnie tam maski zostawiały wcześniej szwy i halo (§0.4, B-234). Masek już nie ma.
- **(d) Prompt pozytywny:**
  - usunąłem zdanie EDIT SCOPE, tak jak każe §0.5 przy pełnej regeneracji;
  - drzwi opisane są teraz w lewej połowie, za Verą, a za Markiem jest gładka ściana;
  - kadr i pozy wzorowane na paczce 01;
  - reszta promptu (styl, światło, postacie, usta Very E2, reguły) bez zmian.
- **(e) Negatyw:** dopisałem „door behind the man, door on the right side of the frame, door frame on the right half”. Ani prompt, ani negatyw nie utrzymują już prawych drzwi.
- **(f) Załączniki:**
  - plik z paczki 01 jest tylko wzorem kadru i póz („NOT a base”, drzwi po prawej są błędne);
  - UJ8-12 zostaje, tylko jako wzór szerokości skrzydła;
  - dodałem `widok_S` z dopiskiem, że tablica na prawej ścianie tego obrazu NIE obowiązuje.
- **(g) Checklista:** sprawdza drzwi w lewej połowie (pozycje i szerokość), prawą połowę bez drzwi i bez śladów futryny, pełną regenerację (zamiast diffu masek) oraz kotwice K-36 bez „pozycji klamki jak w paczce 01”.
- Bez zmian: skrzydło 0,9 m, klamka po prawej, zawiasy po lewej, drzwi zamknięte; Vera po lewej, Marek po prawej; plik wyjściowy (h). Pozostałe sekcje paczki są nietknięte.

## Niespójność poza zakresem (do decyzji orkiestratora)
§1 paczki, w. 157 (tabela podsumowania), nadal podaje dla UJ8-11 metodę „local edit”. W. 31 (lista wejść) nie wymienia `widok_S`. Zakaz ruszania innych sekcji nie pozwolił mi tego poprawić. Agent graficzny powinien kierować się §3.3.

## Testy r2
- `macierz_zaleznosci.py check`: DIFF RAZEM = 0.
- `skan_zestawu.py`: polecenie (błąd) 0.

---

# Runda 3 (pozycja 3, zakres z noty DECYZJE 1300876)

Plik: `media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md`. Zmieniłem tylko wiersze dotyczące UJ8-11. Każda zmiana ma ślad „[PORZADKI-sc7-sc8-02 r3: was …]”.

## Zmiany
- **Lista wejść (§0, w. 31), wiersz 3:**
  - przy pliku UJ8-11 z paczki 01 dopisałem „framing guide only”;
  - dopisałem `M09…widok_S` z zastrzeżeniem „door position only; the blackboard on the RIGHT wall of that image is NOT valid”, tak samo jak w §3.3 (f).
- **Tabela podsumowania (§1, w. 157), wiersz 4:** typ poprawki zmieniłem z „local edit” na „full regeneration (door moves to frame-LEFT, see 3.3)”. Pozostałe kolumny już zgadzały się z §3.3 i zostały bez zmian: REJECTED (a), yes, 2/5, plik `_v2`.
- **Tabela pokrycia (§6, w. 923), wiersz UJ8-11:**
  - liczba błędów: było „2 + 1”, jest „3 + 1” (E3 dodany w r2);
  - pokrycie: było 3, jest 4;
  - identyfikatory: było „E1, E2, V-01”, jest „E1, E2, E3, V-01”.
  - Ta pozycja wyszła przy przeszukaniu. Ślad zapisałem bez znaków „|”, więc wiersz ma tyle samo kolumn co sąsiednie.

## Przeszukanie całej paczki (local edit, M1, EDIT SCOPE, frame-right, door, UJ8-11)
- Inne trafienia dla UJ8-11 poza §3.3: kolejność wysyłki (w. 177) podaje tylko priorytet, nie metodę, więc ją zostawiłem.
- §0.3, §0.4 i §0.7 to ogólne reguły lokalnej edycji, które nie wskazują UJ8-11.
- Trafienia „local edit”, M1 i drzwi w innych sekcjach (§3.1, 3.2, 3.4–3.10) nie dotyczą UJ8-11 i zostały nietknięte.
- Wynik: poza §3.3 paczka nie ma już ani „local edit”, ani M1, ani prawych drzwi przy UJ8-11.

## Testy r3
- `macierz_zaleznosci.py check`: DIFF RAZEM = 0.
- `skan_zestawu.py`: polecenie (błąd) 0.
