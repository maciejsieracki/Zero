# FC PORZADKI-sc7-sc8-02 — rundy 1–4 (Final Control)

Zakres: zlecenie `autobot/zlecenia/PORZADKI-sc7-sc8-02.md` (17309b6), noty DECYZJE 17309b6, 22baea7, 1300876, 62e8e2d; commity Operatora 420f265 (r1), 0b00ea6 (r2), 556099f (r3), 7045501 (r4); Eval b104767 (r1–r3 PASS-WITH-NOTES) i 208662d (r4 PASS). Punkt odniesienia: wytwór (`git diff 17309b6 HEAD`), nie raporty. Przed pracą: `git pull` czysty, brak `.git/MERGE_HEAD`.

**WERDYKT: ODRZUCONA.** Treść wytworu jest poprawna (drzwi po lewej, pełna regeneracja, spójność §3.3 i K-005, skrypty 0). Dwa naruszenia kryteriów procesu przeszły niezauważone przez Evaluatora: (W1) prompt (d) w §3.3 zastąpiony w r2 bez śladu „was”; (W2) zmiana §6 paczki w r3 poza zakresem noty 1300876, która zabroniła „innych zmian w paczce”.

## 1. Kolejność, rundy, ID
| Krok | Commit | Czas (UTC) |
|---|---|---|
| zlecenie + kanon | 17309b6 | 13:10:10 |
| r1 karta P2 | 420f265 | 13:11:29 |
| nota zakres r2 | 22baea7 | 13:13:48 |
| r2 paczka §3.3 | 0b00ea6 | 13:15:33 |
| nota zakres r3 | 1300876 | 13:15:52 |
| r3 paczka §0/§1/§6 | 556099f | 13:16:30 |
| Eval r1–r3 | b104767 | 13:21:31 |
| nota zakres r4 + korekta 22baea7 | 62e8e2d | 13:22:15 |
| r4 K-005 + N2 | 7045501 | 13:23:43 |
| Eval r4 | 208662d | 13:24:34 |

- Każda nota poprzedza commit, który realizuje jej zakres (czas i topologia). Licznik r1–r4 zgodny, jedno ID we wszystkich commitach.
- **W2:** nota 1300876 dopuszcza w r3 tylko tabelę §1 (w. ok. 157) i listę wejść §0 (w. ok. 31) i pisze „Inne zmiany w paczce są niedozwolone”. 556099f zmienił też wiersz UJ8-11 w tabeli pokrycia §6 (w. 925: „2 + 1”→„3 + 1”, 3→4, dopisany E3). Zmiana jest merytorycznie słuszna i ma ślad, ale żadna nota jej nie objęła ani przed, ani po. Eval (§4) wymienił w. 923 jako „ze śladem r3”, nie oceniając zakresu.
- b104767 jest przypadkowym commitem scalającym (rodzice 556099f i 96614a7); opisane w DECYZJE (nota o odchyleniu merge). Nie wpływa na trzy oceniane pliki.

## 2. Uwagi Evaluatora
- **N1 (K-005):** naprawiona na wytworze. `REJESTR_UWAG_WIDEO_DO_KLATEK.md` w. 104, 105, 107: drzwi w lewej połowie, zawiasy x≈450, krawędź klamki x≈860, klamka x≈800/y≈510, skrzydło ≈410 px ± 35, ≥≈60 px od ościeża, za Markiem gładka ściana, nowa generacja, 1920×1080; referencja `widok_S` z zastrzeżeniem o tablicy; stan „pełna regeneracja”. Każda zmiana ze śladem „było”. Wiersze historyczne („Co widać”, „Wynik”) nietknięte — słusznie.
- **N2 (ościeże):** naprawiona. 450/860/800 spójnie w §3.3 (b), (d), (g) i K-005; stare 400/820/760 występują już tylko w śladach.
- **PASS-WITH-NOTES r1–r3 nie ukrywał N1/N2**, ale Eval przeoczył W1 i W2 (patrz niżej). Eval r4 „PASS” też ich nie wychwycił.

## 3. Wytwór — własne sprawdzenie
**(a) `git diff 17309b6 HEAD`, trzy pliki (24+/22−):**
- `KARTY_UJEC_P2.md`: 1 wiersz (w. 163), „zachód”→„wschód”, ślad. OK.
- `REJESTR_UWAG_WIDEO_DO_KLATEK.md`: 3 wiersze K-005, każdy ze śladem. OK.
- `POPRAWKI_PACZKA_01_sc7_sc8.md`: zmiany w w. 31, 157, §3.3 (w. 348–410) i w. 925. Pozostałe sekcje (§3.1, 3.2, 3.4–3.10, §2, §0.x) nietknięte.
- **W1:** w §3.3 (d) r2 zastąpił cały prompt pozytywny (usunięte: zdanie EDIT SCOPE, „THE DOOR behind Marek … handle at about x 1490 … hinge edge at about x 1210 … wall band x 855–1210”, „window at the LEFT side”) bez śladu „was”. Jedyny ślad pod (d) to r4 (N2) i odwołuje się do wersji r2, nie do oryginału. Usunięcie EDIT SCOPE wynika z §0.5, ale opis drzwi za Markiem zniknął bez śladu. Dopisek w (e) (3 frazy negatywu) też nie ma znacznika „added” (to dopis, nie usunięcie — drobne).

**(b) Kanon:** obejrzałem `media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_widok_S.jpg` (2560×1440) narzędziem Read. Okna (ściana E) po lewej, blaty (W) po prawej. Ściana S x≈1020–2050 (środek ≈1535), drzwi x≈1135–1415 (środek ≈1275): na lewo od środka = na wschód. Klamka po prawej stronie skrzydła, zawiasy po lewej. Tablica na prawej ścianie obrazu (nieobowiązująca). Kanon potwierdzony; w K4 drzwi po LEWEJ.

**(c) §3.3 ↔ K-005:** spójne we wszystkich wymaganych punktach: lewa połowa, zawiasy x≈450, klamka x≈800, krawędź x≈860, pełna regeneracja (c), prompt (d) „THE DOOR in the LEFT half … behind Vera”, negatyw (e) „door behind the man, door on the right side of the frame, door frame on the right half”, checklista (g), załączniki (f) z `widok_S` i zastrzeżeniem „blackboard on the RIGHT wall … NOT valid”; to samo zastrzeżenie w §0 w. 31 i w K-005.

**(d) Szeroki grep** (`media/grafika_brief`, `docs/produkcja`; UJ8-11 × door/drzwi/local/lokaln/M1/maska/1490/1210/855/prawej/right; osobno wzorce „door behind Marek/the man”, „frame-right … door”, „za Markiem … drzwi”, x≈1490/1210): 17 plików wymienia UJ8-11. Żadna instrukcja ani kryterium nie utrzymuje prawych drzwi ani edycji lokalnej dla UJ8-11. Brief blok 10 jest WSTRZYMANY i odsyła do §3.3; jego prompt mówi „behind them”, bez strony. INSTRUKCJA_DLA_CZATU w. 141 odsyła do §3.3. Trafienia x 775–1490 to szafki UJ8-12; pozostałe „drzwi po prawej” dotyczą innych scen. OCENA/FC P01 to zapisy historyczne.

**(e) Skrypty:** `python3 -I narzedzia/macierz_zaleznosci.py check` → DIFF RAZEM = 0, rc 0; `python3 -I narzedzia/skan_zestawu.py` → polecenie (błąd) 0, rc 0.

**(f)** W dodanych liniach brak wieku dziecka podanego liczbą (jedyne wieki: dorośli „about 35/41”, sprzed tematu). Brak sekretów, tokenów, kluczy.

## 4. Rejestr tematów — rozbieżności (bez poprawiania)
- `autobot/REJESTR_TEMATOW.md` w. 143: „w toku, runda 1”, werdykt „—”. Stan faktyczny: rundy 1–4 zakończone, Eval r1–r3 PASS-WITH-NOTES (b104767), r4 PASS (208662d), FC niniejsze.
- Nazwa „drzwi laboratorium w karcie P2” nie oddaje zakresu poszerzonego notami o paczkę 01 i REJESTR_UWAG K-005.
- W. 144: GRAF-sc7-D2-BRIEF startuje „po FC PORZADKI-sc7-sc8-02” — przy tym werdykcie nadal czeka.

## 5. Naprawa (runda 5, ta sama pozycja)
1. W1: pod blokiem (d) §3.3 dopisać ślad r2 z treścią usuniętego opisu drzwi (za Markiem, x 1490/1210, pas 855–1210) i zdania EDIT SCOPE (z odwołaniem do §0.5); pod (e) znacznik „r2: added …”. Bez zmiany treści promptów.
2. W2: orkiestrator notą rozstrzyga wiersz §6 w. 925 (zatwierdzenie z adnotacją odchylenia albo cofnięcie) — przed commitem r5.

## 6. Najsłabszy element
Prompt (d) §3.3, czyli tekst, który agent graficzny wkleja dosłownie, został w r2 przepisany bez śladu „było”, a Evaluator tego nie wychwycił w żadnej rundzie.

---

# Po r5 (nota 16a46ab, Operator 899da76, Eval r5 PASS 4178299)

**WERDYKT po r5: PRZYJĘTA.** Przed pracą: `git pull` czysty, brak `.git/MERGE_HEAD`.

## Sprawdzenie
1. **W1 jest naprawione.** Sprawdziłem to własnym skryptem (`git show` 17309b6 / 208662d / HEAD, §3.3):
   - Bloki ```text (d) i (e) w HEAD są identyczne co do znaku z 208662d (2 bloki, porównanie `==`).
   - Trzy cytaty „was” pod (d) to dosłowne podciągi oryginalnego promptu z 17309b6: EDIT SCOPE, „…the window at the LEFT side of the frame.” oraz opis drzwi za Markiem z x 1490/1210/855.
   - Każde zdanie usunięte z oryginalnego promptu jest objęte którymś z tych cytatów; nic nie zostało usunięte bez śladu.
   - Znacznik „added” pod (e) jest dosłowny: oryginał z dopiskiem po „second door, ” daje dokładnie obecny negatyw.
   - Żaden ślad nie leży wewnątrz bloku kodu.
   - Commit 899da76 to wyłącznie +4 wiersze w paczce (plus raport), bez usunięć.
2. **W2 jest rozstrzygnięte.** Nota 16a46ab (13:27:25) jawnie zatwierdza wiersz §6 jako odchylenie po fakcie, bez antydatowania. Powstała przed 899da76 (13:28:08).
3. **Licznik rund jest jawny.** Rundy 1–5 są oznaczone w commitach, a nota 16a46ab zapisuje zakres r5 przed dispatchem („runda > 3, ECHO-240”). ID jest jedno.
4. **Skrypty:** macierz `check` daje DIFF RAZEM = 0, `skan_zestawu` daje polecenie (błąd) 0.
5. **Rejestr tematów** (w. 143): stan „w toku, runda 5” i poszerzona nazwa odpowiadają stanowi sprzed FC. Rozbieżność: kolumna werdyktu nie wymienia Eval r5 PASS (4178299), bo rejestr zaktualizowano w 16a46ab, przed oceną. Ustalenia z r1–r4 (kanon, §3.3 ↔ K-005, grep, brak wieku dziecka i sekretów) pozostają aktualne, a r5 nie zmienił treści.

## Najsłabszy element
Wiersz §6 (w. 925) wszedł bez noty i został zalegalizowany dopiero po fakcie; to odchylenie procesu, nie zakres zapisany z góry.
