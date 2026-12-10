# FC PORZADKI-sc7-sc8-04 — rundy 1–3 (Final Control)

Zakres oceny:
- zlecenie `autobot/zlecenia/PORZADKI-sc7-sc8-04.md` (00a6b04);
- nota 0e4d354;
- commity Operatora: r1 2a7698d, r2 8001198 i eb06ae3, r3 992f9ed;
- Eval r1+r2 b11554a (PASS-WITH-NOTES) i Eval r3 295fcd9 (PASS-WITH-NOTES).

Punktem odniesienia jest wytwór (`git diff 00a6b04 HEAD`, `git show`), nie raporty. Przed pracą `git pull` przeszedł czysto, a `.git/MERGE_HEAD` nie było.

**WERDYKT: PRZYJĘTA.**

## 1. Proces
- **Zlecenie i GOAL.** Zlecenie ma jeden commit (00a6b04, 15:10:54). Powstało przed r1 (2a7698d, 15:15:01), a później go nie zmieniano. Wszystkie commity mają jedno ID.
- **Kolejność:** r1 → nota 0e4d354 (15:15:29) → r2 (15:16:35) → Eval r1+r2 (15:19:34) → r3 (15:20:28) → Eval r3 (15:21:05). Licznik r1–r3 się zgadza.
- **Poszerzenie zakresu w r2** obejmowało liczniki i nazwy `(h)` oraz warunek K-004. Zapisano je w nocie 0e4d354 przed commitem 8001198.
- **Runda 3** (N1: przeniesienie śladu pod tabelę §0.1; N3: pole „Stan” i „Wynik” w K-005) nie wyszła poza allowlistę. Allowlista obejmuje wiersze §0.x dla UJ8-04 i UJ8-11 oraz wpis rejestru UJ8-11, który opisuje metodę. Osobna nota nie była więc potrzebna.
- **Werdykty Evaluatora opierają się na artefaktach:** diff liczony od 9e49574, grep, definicja z FC GRAF-API-010, sprawdzenie R5 przez Read i SHA, `ls` na obu gałęziach. Moje pomiary się z nimi zgadzają.
- **PASS-WITH-NOTES nie ukrywa uwagi o GOAL.** GOAL dotyczy tylko UJ8-04 (§3.2) i UJ8-11 (§3.3), a ich wiersze w §0.1, §0 i §1 są poprawne. Przeniesienie pozostałych uwag do PORZADKI-sc7-sc8-05 jest słuszne:
  - N2 (wiersz „other 12 … pass 2 of 5”, rozjazd §0.1 z §1);
  - liczniki i pola `(h)` w §3.4–3.10;
  - N4 (pole „Wynik” w K-004 bez v2).
  Leżą one poza GOAL i poza allowlistą („tylko UJ8-04 i UJ8-11”). Ryzyko nadpisania plików `_vN` w §3.4–3.10 jest realne, ale istniało już przed tym tematem i ma swój temat w kolejce: rejestr w. 160, „start po FC -04”.

## 2. Wytwór — własne sprawdzenie
**§3.2 bez polecenia maski.** Grep w całej paczce: linie z UJ8-04 lub 3.2 × mask/M1/local edit/4–6/EDIT SCOPE/byte-identical/0 changed. Trafienia to wyłącznie:
- ślady „was”;
- zakaz w (c): „No mask, no patch, no composite”;
- uzasadnienie metody;
- K2-001 („does not hold the UJ8-04 full regeneration”);
- L6 i §1 („full regeneration, no mask”).

Metoda (c) to pełna regeneracja. Opis maski M1 przeniesiono w całości do śladu. Prompt (d) nie ma zdania EDIT SCOPE. Checklista (g) jest zgodna z pełną regeneracją. Wersja v2 nie jest dołączana.

**Proporcja.** FC GRAF-API-010 (FC.md w. 26–30 i 64, EVAL_a F5) definiuje pomiar tak: plik natywny, y=20, filar to ściana między wewnętrznymi ościeżami, okno liczone od ramy zewnętrznej do ościeża, wartość 0,27–0,36 dla KAŻDEGO okna, bez średniej. §3.2 (b), (g), prompt (d) i K-004 podają to samo. Kontrola rachunku: 200/600–700 daje 0,29–0,33.

**R5 w §3.3 (f).**
- Plik `poprawki_paczka_01/uj8_11_v2/DOWOD_UJ8-11_R5_native.png` jest w repo (`git ls-files`).
- Rozmiar 1672×941 RGB, SHA-256 `d0b189ec…b029c`, zgodny z (f), z MANIFEST i z `_produkcja.md` („Exact immutable R5 PNG”).
- Obejrzałem go narzędziem Read. Drzwi zajmują x≈415–810, ich środek leży w lewej połowie kadru; klamka po prawej stronie skrzydła; Vera po lewej, Marek po prawej.
- Cel jest ograniczony: tylko kadr, pozy i strona drzwi. Plik nie jest wzorem ust ani warg i nie jest bazą. Współrzędne drzwi pochodzą z (b) i (g), nie z R5. Prompty §3.3 są bez zmian.

**Nazwy `_v3`.** Pola `(h)` §3.2 i §3.3, whitelista §0 i §1 podają `_v3`, „RUN: 3 of 5” i „never overwrite `_v2`”. Plików `*UJ8-04*v3*` ani `*UJ8-11*v3*` nie ma ani w drzewie, ani na `origin/claude/grafika-api`.

**K-004** nie ma sprzeczności. Warunek dotyczy pełnej regeneracji: kadr i poza jak w pliku P01, okna i parapet jak w UJ8-10, 0,27–0,36 dla każdego okna mierzone natywnie przy y=20, brak śladów i halo, usta ≥ ok. 40 px. „Stan” podaje przebieg 3/5 i `_v3`. Wzmianka o paczce 01 jako „przebiegu 1 z 5” w polu „Wynik” zgadza się z §0.1. Brak wyniku v2 w tym polu to N4, kosmetyka.

**Tabela §0.1** jest ciągła: nagłówek, separator i 7 wierszy bez przerwy. Ślady r2 i r3 stoją pod tabelą.

**Ślady.**
- Na diffie `00a6b04..HEAD` (27 hunków) każdy usunięty wiersz prozy ma zamiennik ze śladem PORZADKI-sc7-sc8-04 z pełnym poprzednim tekstem.
- Trzy hunki bez śladu w samym hunku (wiersz „other 14”, nagłówek (c), zdanie EDIT SCOPE) mają ślad w sąsiednim miejscu: pod tabelą, pod (c) i pod (d). Sprawdziłem to ręcznie.
- Żaden blok ```text w §3.2 i §3.3 nie zawiera śladu. Bloki §3.3 są bez zmian.

**Pozostałe sprawdzenia:**
- **Wiek:** w dodanych liniach nie ma liczby lat dziecka.
- **Macierz:** `macierz_zaleznosci.py check` daje DIFF RAZEM = 0.
- **Skan:** `skan_zestawu.py` daje polecenie (błąd) 0.

## 3. Rejestr tematów — rozbieżności (nie poprawiałem)
- **W. 146:** „w toku, runda 3”, a kolumna werdyktu wymienia tylko Eval r1+r2 (b11554a). Brakuje Eval r3 PASS-WITH-NOTES (295fcd9).
- **W. 160 (PORZADKI-05):** zakres wymienia §3.4–3.10, §0.1/§1 i N2. Nie ma w nim N4 (pole „Wynik” K-004), mimo że według Eval r3 i koordynatora N4 ma tam trafić.

## 4. Najsłabszy element
Tabela §0.1, którą agent graficzny czyta jako pierwszą, nadal podaje „the other 12 rejected frames … pass 2 of 5”, co dla UJ8-12 i kilku innych klatek jest nieprawdą, dopóki PORZADKI-05 tego nie poprawi.
