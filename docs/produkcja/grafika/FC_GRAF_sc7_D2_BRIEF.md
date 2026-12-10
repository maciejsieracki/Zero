# FC GRAF-sc7-D2-BRIEF — rundy 1–2 (Final Control)

Zakres oceny:
- zlecenie `autobot/zlecenia/GRAF-sc7-D2-BRIEF.md` (5c361d8);
- commity Operatora: r1 23e2356 i cca429f, r2 f989296 i ca05bc9;
- oceny Evaluatora: r1 f5255f2 (PASS-WITH-NOTES), r2 62d0cad (PASS);
- nota orkiestratora b392505.

Punktem odniesienia jest wytwór (`git diff 5c361d8 HEAD` i `git show`), nie raporty. Przed pracą `git pull` przeszedł czysto, a `.git/MERGE_HEAD` nie było. Commit scalający 424f200 to cudzy, już domknięty pull i nie należy do tematu.

**WERDYKT: PRZYJĘTA.**

## 1. Proces
- **Zlecenie.** Jest jeden zapis (5c361d8). `git diff 5c361d8 HEAD` dla pliku zlecenia ma 0 wierszy, więc GOAL się nie zmienił. Wszystkie commity mają jedno ID: GRAF-sc7-D2-BRIEF.
- **Kolejność i rundy.** Zlecenie 13:25:24 → r1 13:36:51 → Eval r1 13:41:27 → nota b392505 13:41:59 → r2 13:43:15 → Eval r2 13:44:32. Licznik r1–r2 się zgadza.
- **Poszerzenie zakresu.** Allowlistę poszerzono o REJESTR_UWAG, tylko K-011 i K-012. Zapisano to w nocie b392505 przed commitem f989296. Diff rejestru ma 2 hunki, tylko w K-011 i K-012, i każda zmiana ma ślad.
- **Allowlista r1.** Zmienione pliki to brief, INSTRUKCJA, paczka 01 (§4 i zdania o D2: w. 1, 42, 132, 177, 689, 903–904, 915, 935), karta P2 (1 wiersz z opisem Agi), scena6 A0.5 (wiersze macierzy) i raporty. Nie ruszono obrazów, wzorców A–D, DECYZJE, INDEKS ani ZIP.
- **Werdykty Evaluatora** opierają się na artefaktach: `git show`, skrypty, obrazy A–D obejrzane narzędziem Read, porównanie promptu 28 z K-012 i FC P01-c. Moje sprawdzenia potwierdzają ich ustalenia.
- **PASS-WITH-NOTES r1 niczego nie ukrył.** N1 (blok 28 nie spełniał K-012) zgłoszono jawnie, a orkiestrator potraktował ją jako powrót do Operatora. Klasyfikacja „PASS-WITH-NOTES” przy uwadze dotyczącej GOAL była łagodna, ale nie zatajała problemu.
  - N3 (26 koniec bez C) jest zgodna z REF §6 (A, B, D). Prompt podaje profil, a nie widok ¾, więc brak C nie przeczy wzorcom.
  - N6 (A–D tylko przez raw URL): pliki są w repo (`git ls-files`), a INSTRUKCJA w. 3–9 każe czatowi pobierać je samodzielnie. Zostawienie obu uwag jest uzasadnione.

## 2. Wytwór — własne sprawdzenie
- **Wiek dziecka (S-WIEK).** Skan objął brief, INSTRUKCJA, paczkę 01, kartę P2, REF_MALA_AGA, REJESTR_UWAG, INDEKS i scenę 6, w dwóch przebiegach:
  - (a) liczba lub liczebnik (cyfry, one…eight, cztero-/pięcio-/…) w pobliżu słowa wieku (year, lat, latk, letni, wiek, age, toddler, preschool, przedszkol) i słowa o dziecku;
  - (b) wzorce „4–5/5–7/4 to 5” oraz „N lat/years”.
  Wynik: **0** liczb lat dziecka w promptach i poleceniach. Pozostałe trafienia to Vera, Marek, epoka („29 years ago”), okna czasowe i INSTRUKCJA w. 187 (wiek dorosłych w innych scenach). W śladach liczba jest zastąpiona napisem „[liczba lat — usunięta, ECHO-223]”.
- **Opis dziecka a obrazy A–D.** Obejrzałem A–D narzędziem Read na wspólnym arkuszu. Widać:
  - ciemnobrązowy prosty bob od brody do szyi, przedziałek lekko z boku, pasma na czole i policzkach, nic we włosach;
  - duże ciemnobrązowe oczy, jasną cerę, dziecięce proporcje;
  - sweter w kolorze przybrudzonego różu z okrągłym dekoltem i ściągaczami, łupkowoniebieskie spodnie, białe trampki;
  - na C twarz w ¾ zwróconą ku lewej krawędzi kadru i w górę.
  Wszystkie 6 opisów w promptach jest identycznych i zgodnych z obrazami. Sprzeczności nie ma.
- **Dołącz.** Wzorce w poszczególnych blokach: 23 koniec A, B, C; 24 A, C, D; 26 A, B, D; 27 A, B; 28 A, B oraz UJ8-24 START v2. Dotychczasowe wejścia (M10_mirrored, Vera, Marek) zostały. Żaden blok D2 nie dołącza odrzuconej klatki z paczki 01.
- **Negatywy.** Wszystkie 6 negatywów z Agą ma „hair bow, bows, ribbons, …, teenager, adult proportions, blond hair, blue eyes, long hair, ponytail, print on sweater”. Negatyw 23 start (bez Agi) jest bez zmian. Negatywy były tylko uzupełniane, nic z nich nie usunięto. Kokardy mają podstawę w nocie b392505 (sprostowanie ECHO-246).
- **Ślady.** Żaden z 16 bloków kodu w blokach 23–28 nie zawiera „było/was/→/ECHO/[GRAF”. Ślady stoją w cytatach poza blokami kodu. Mój skrypt porównał zdania promptów 5c361d8 i HEAD: każdy zastąpiony fragment ma ślad, ale w r1 jest to ślad skrócony („…”, z liczbą lat zastąpioną napisem).
- **Statusy i wejścia.**
  - 23 koniec i 28 są WSTRZYMANE i czekają na przyjęcie `E01_SC07_UJ8-24_start_v2.png`. Ta klatka nie jest przyjęta (K-010 W POPRAWIE).
  - 24, 26 i 27 są gotowe. Ich wejścia (M10_mirrored, referencje Very i Marka, A–D zatwierdzone 341bb68) są przyjęte.
  - 26 koniec dołącza 26 start z tego samego bloku, według tej samej konwencji co bloki 6, 14 i 16.
- **K-011 i K-012** odsyłają do bloków 24 i 28 briefu i opisują nową generację. Warunek K-012 pokrywa się z promptem 28 (łyżka przy biodrze, 3 kartki, talerz, kubek, wydruk na brzegu od strony przejścia).
- **Skrypty.** `macierz_zaleznosci.py check` daje DIFF RAZEM = 0. `skan_zestawu.py` daje polecenie (błąd) 0.

## 3. Rejestr tematów — rozbieżność (nie poprawiałem)
W. 144: „w toku, runda 2”, a w kolumnie werdyktu jest tylko Eval r1 (f5255f2). Brakuje Eval r2 PASS (62d0cad). Rejestr zaktualizowano w b392505, czyli przed oceną r2. Po tym FC trzeba wiersz zamknąć.

## 4. Najsłabszy element
Ślady r1 przy zmienionych promptach są skrócone („short dark-brown hair, … a plain pastel sweater …”), więc z pliku nie da się odtworzyć pełnego poprzedniego opisu dziecka, np. „straight dark eyebrows”. Nie jest to zatajenie, bo liczbę lat trzeba było usunąć, a reszta jest w git. Jest to jednak słabszy standard niż „pełny poprzedni tekst” z lekcji 16a46ab.
