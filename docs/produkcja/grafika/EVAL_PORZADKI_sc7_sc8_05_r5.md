# EVAL — PORZADKI-sc7-sc8-05, runda 5 (Evaluator AutoBot)

Wytwór: 6d6888f; raport `RAPORT_PORZADKI_sc7_sc8_05_r5.md`; dowody w `docs/produkcja/grafika/dowody_PORZADKI_05_r5/`. Punkt odniesienia: nota orkiestratora e6f3366 (zakres r5), mój EVAL r4 3aefdca (F1 i N1–N4), FC GRAF-API-008 §6 oraz STATUS_WERYFIKACJI (sekcja „Układ współrzędnych”, scalone w a901899). Paczka na HEAD jest identyczna z 6d6888f. `git pull` wykonany. Wszystko sprawdziłem od zera.

**WERDYKT: PASS-WITH-NOTES**

| # | Kryterium | Wynik | Dowód |
|---|---|---|---|
| 1 | F1: współrzędne §3.4 w układzie bazy natywnej | TAK | Przeliczyłem sam (x·1672/1920, y·941/1080) obszary z FIX 008 §6 (HD). Wynik: blat 759–1485 / 531–610, styk 1363–1402 / 582–592, ściana 1254–1358 / 423–444, szew 1256. Ten sam zestaw liczb stoi w (b), (c), w EDIT SCOPE (d) i w (g), z odpowiednikiem HD w nawiasie, w STATUS (l. 43) i w raporcie. Styk zgadza się z natywnym pomiarem FC 008 l. 20 (1366–1400 / 585–589). Prostokąty narysowałem na `v3_native` (1672×941) i obejrzałem przez Read. Blat obejmuje górną płaszczyznę blatu z lampą, kablem, kartkami i pasem pod listwą. Styk leży na tylnym pasie blatu. Ściana obejmuje plamę światła nad lampą, a szew 1256 przypada na lewą krawędź tego obszaru. Vera i drzwi są poza prostokątami. Dowody Operatora (`natywny_wycinek_blat_styk_sciana.jpg`, `…_HD_doslownie_BLAD.jpg`) zgadzają się z moim rysunkiem. (b) i EDIT SCOPE wprost podają układ i przelicznik. |
| 2 | Uwagi z EVAL r4 | TAK | N1: zdanie „Prompt (d) describes the pass-2 edit…” usunięte z (c), ślad pełny. N2: (b) bez celów przebiegu 2 (szafki, mikroskop), w nagłówku „pass 4: FIX of FC GRAF-API-008 §6”, ślad z pełnym E1/E2. N3: patrz pkt 3. N4: patrz pkt 4. |
| 3 | §3.7, baza „v3 lub późniejszy” | TAK | W (b), (c), (d) i (g) baza to „accepted UJ8-23 START v3 or later”. Nazwa `start_v2` nie występuje jako wejście. W EDIT SCOPE (d) zmieniła się tylko część o bazie. Ślady r5 dołożone obok śladów r3. |
| 4 | §3.10 (h), UJ9-16 | TAK | Wyjście `_v2` (RUN 2 of 5) zgadza się ze STATUS, który nie ma ocenionego przebiegu po P01. Jest dopisek „if a file with this name exists on any branch, use the next free `_vN`; never overwrite”. Ślad odsyła do wpisu właściciela b02b7bf (K-018, v2 poza repo). Sprawdziłem `ls-tree` wszystkich gałęzi `origin`: `E01_SC08_UJ9-16_start_v*` nie istnieje. |
| 5 | Bloki kodu | TAK | Po r4 i po r5 jest po 20 bloków. Zmieniły się tylko 2 bloki: §3.4 (d) i §3.7 (d). W obu tekst od „. STYLE:” jest identyczny (porównanie skryptem). W §3.4 zmieniło się samo zdanie EDIT SCOPE, w §3.7 samo wskazanie bazy. Negatywy nietknięte. |
| 6 | Ślady | TAK | Każda zmiana ma ślad „was” z pełnym poprzednim tekstem, poza blokami kodu. Ślad r5 dla (d) podaje całe poprzednie zdanie EDIT SCOPE. |
| 7 | Brak regresji r1–r4 | TAK | Commit 6d6888f zmienia tylko §3.4 (b)(c)(d)(g), §3.7 (b)(c)(d)(g), §3.10 (h), raport i katalog dowodów (allowlista z noty e6f3366). Whitelist, pozostałe pola (h), §0.1, §1, §2, Dispatch i §0.6 są bez zmian. REJESTR_UWAG w r5 nietknięty; dopis UJ8-10 pochodzi z commita właściciela f128603. |
| 8 | Narzędzia | TAK | `macierz_zaleznosci.py check`: DIFF RAZEM = 0. `skan_zestawu.py`: polecenie (błąd) 0. |
| 9 | Raport | TAK | GOAL dosłownie. 364 słowa bez znaczników markdown (`wc -w` 393). |

## Fakt zewnętrzny: eksport UJ8-10 (16bddfd, c04f983) — rozstrzygnięcie

**Nie jest to zarzut wobec wytworu r5. To osobna zmiana statusu, do zrobienia po weryfikacji eksportu przez sesję graficzną.**

- **Kolejność zdarzeń.** Plik `eksporty_hd_paczka_01/UJ8-10_START_v2/E01_SC07_UJ8-10_start_1920x1080.png` dodano w 16bddfd (15:40 UTC) i podmieniono bajty w c04f983 (15:43:49 UTC). Commit r5 (15:44:11 UTC) ma c04f983 jako rodzica, czyli powstał na stanie, w którym plik już był. Nota e6f3366 wydała jednak zakres r5 wcześniej i nie obejmowała §1 w. 3, §2 ani Dispatch. Ich zmiana wyszłaby poza allowlistę r5.
- **Źródło prawdy.** GOAL każe być zgodnym ze STATUS i ze stanem repo. STATUS (l. 25 i l. 132) nadal podaje „Brakuje eksportu UJ8-10 … do zrobienia”. Paczka jest więc dziś zgodna ze STATUS, a rozjazd wobec repo powstał przez dostawę spoza procesu tej rundy.
- **Weryfikacja.** „Evaluator PASS i Final Control PASS” we wpisie f128603 to deklaracja dostawcy. W STATUS nie ma odbioru przez sesję weryfikacyjną. Tak samo eksporty 22, 26 i 30 zmieniły status w paczce dopiero po FC GRAF-API-012 (615cae6).
- **Ryzyko i co zrobić teraz.** §1 w. 3, §2 („STILL TO DO”) i Dispatch (1) wskazują dziś istniejącą nazwę jako wyjście. Grozi ponowny eksport i nadpisanie (§0.2 zabrania nadpisywania). Rekomenduję od razu wpis w `OD_ORKIESTRATORA_DLA_GRAFIKI.md`: „UJ8-10 export exists (c04f983), do not re-export, awaiting verification”. Obecny wpis w l. 25 („DO ZROBIENIA: eksport HD UJ8-10”) jest nieaktualny. Po odbiorze przez sesję graficzną i aktualizacji STATUS zmienić w paczce §1 w. 3, §2 i Dispatch (1) na „DONE”, ze śladem. To mały temat porządkowy albo dopisek do następnego tematu paczki 01.

## Uwagi (nieblokujące)
- N1: prawa krawędź obszaru blatu (natywnie x 1485, HD 1705) zachodzi o ok. 10–15 px na lewy narożnik półki tablicy (półka zaczyna się przy natywnym x≈1470). Wynika to z samego FIX 008 i na HD jest tak samo. Zakaz „do not touch … the blackboard” w (b), (c) i (d) rozstrzyga sprawę. Sesja graficzna może przy kolejnym FIX zawęzić prostokąt do ≈1465 natywnie.
- N2: dopisek w §3.10 (h) o „next free `_vN`” przy zgłoszonym pliku v2 spoza repo może dać nazwę `_v3` przy liczniku 2/5. Jeśli v2 właściciela zostanie dostarczony i oceniony, licznik i nazwę ustali STATUS. Dopisek dobrze chroni przed nadpisaniem.
