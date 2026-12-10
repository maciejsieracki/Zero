# FC — PORZADKI-sc7-sc8-01, rundy 1–2 (Final Control)

- Zlecenie: `autobot/zlecenia/PORZADKI-sc7-sc8-01.md` (8c06363). Noty: DECYZJE 8bdf113 (poz. 1b), 8343ede (zakres r2, poz. 5).
- Commity Operatora: 6d58fe6, 31c5cc6 (scalony w ce7b82b), 2072573. Oceny: EVAL r1 0a72264 (PASS-WITH-NOTES), EVAL r2 ab829f3 (PASS).
- Stan sprawdzenia: HEAD = ab829f3 po `git pull --no-edit`. Data: 2026-12-10.
- Punkt odniesienia: wytwór (pliki w HEAD, diff, skrypty, ZIP, URL), raporty i oceny tylko porównane na końcu.

## WERDYKT: **PRZYJĘTA**

## 1. Kolejność zapisów (czasy UTC, author = committer)

| Czas | Commit | Co |
|---|---|---|
| 05:32:11 | 8c06363 | zlecenie (jedyny commit pliku zlecenia — GOAL bez zmian) |
| 05:35:47 | 6d58fe6 | Operator r1, poz. 1–4 |
| 05:36:02 | 1f0197d | właściciel |
| 05:36:12 | 8bdf113 | nota: poz. 1b do zakresu |
| 05:36:34 / 05:36:59 | 5361a86 / 4a22ccb | właściciel |
| 05:37:17 | 31c5cc6 | Operator r1, poz. 1b |
| 05:43:01 | 0a72264 | EVAL r1 PASS-WITH-NOTES |
| 05:43:44 | 8343ede | nota: zakres r2 = poz. 5 |
| 05:44:25 | 2072573 | Operator r2, poz. 5 |
| 05:45:18 | ab829f3 | EVAL r2 PASS |

- Zlecenie powstało przed pierwszą pracą Operatora. `git log` pliku zlecenia: tylko 8c06363, więc GOAL i allowlista nie zmieniły się po drodze.
- 1b zapisano 65 s przed jej wykonaniem, a poz. 5 zapisano 41 s przed jej wykonaniem. Obie poszerzenia mają notę PRZED commitem Operatora.
- Drobna niezgodność: nota 8bdf113 mówi „wykona ją runda 2 albo poprawka po werdykcie r1”, a 1b wykonano jako dopisek do r1 przed oceną. Evaluator r1 ocenił ją jawnie (6d58fe6 + 31c5cc6). Nie jest to ukrycie, więc bez wpływu na werdykt.

## 2. ID i licznik rund

ID `PORZADKI-sc7-sc8-01` jest identyczne w zleceniu, w obu notach, w 3 commitach Operatora, w obu raportach i w obu ocenach. Licznik: raport r1 „1”, raport r2 „2”, EVAL r1 i r2. Brak resetu. Brak rundy >3, więc nota z reguły zlecenia nie była potrzebna.

## 3. Werdykty Evaluatora

- EVAL r1 opiera się na artefaktach: parsowanie tabel A/B przed i po, `check`, skan na HEAD i na drzewie 31c5cc6, własny grep z ZIP, SHA ZIP i 3 oryginałów UJ8-22/-26/-30. Sam to powtórzyłem i wyniki się zgadzają.
- PASS-WITH-NOTES r1 niczego nie ukrywa. Uwaga główna (brak ścieżki do paczki 01 po 5361a86, skan 23 pliki) wróciła jako poz. 5 i jest naprawiona w r2 (sprawdzone niżej). Uwagi 1, 3, 4 są jawne i poza zakresem: rozdzielenie wierszy 23 start/koniec przyjęte; nagłówek i prompt B2 w briefie („poszerzona”) zostały, bo prompty są poza allowlistą, a status to ZASTĄPIONY; reguła dziedziczenia w kolejce (8bdf113 b).
- EVAL r2: sprawdzenie „pkt 4 znak w znak po usunięciu URL-i i śladów” powtórzyłem własnym skryptem — wynik `True`.

## 4. Wytwór — własne sprawdzenia

**(a) Zakres diffu.** `git diff 8c06363 HEAD` bez `autobot/` i raportów/ocen dotyka: BRIEF_GRAFIKI_E01_sc7_sc8.md, KARTY_UJEC_P2.md, KARTY_UJEC_scena6.md, INSTRUKCJA_DLA_CZATU.md, POPRAWKI_PACZKA_01_sc7_sc8.md, narzedzia/macierz_zaleznosci.py (wszystko na allowliście) oraz INSTRUKCJA_WERYFIKACJI_ZDJEC.md i `.agents/skills/zero-weryfikacja/*`. Te ostatnie pochodzą wyłącznie z commitów właściciela (1f0197d, 2802a0c, 9529319), nie z tematu. Commity Operatora po odfiltrowaniu wierszy tabel macierzy zmieniają tylko:
- 2 wiersze „Zależność” bloków 31 i 44 (skrypt);
- 3 wiersze kuchni w P2 (182, 192, 427) i sek. 5 pkt 3 (1b);
- zdanie pkt 5 instrukcji o etykiecie;
- 3 zdania paczki 01 (42, 177, 901) i zdanie §0.6 o bloku 18;
- skrypt macierzy;
- pkt 4 instrukcji (dopisane URL-e).

Usunięcia: tylko przedrostek „WSTRZYMANY — czeka na:” w 15 wierszach (cel poz. 4) i zastąpione sformułowania kuchni (cel poz. 1/1b), każde ze śladem „było → jest”. Nie zmieniono promptów bloków, nagłówków statusów, pól „Dołącz”, obrazów, ZIP ani INDEKS. Status żadnej klatki się nie zmienił: tabela A 34 wiersze, tabela B 22, zestaw bloków w B ten sam.

**(b) Tekst właściciela.**
- Każdy dodany wiersz z 1f0197d, 4a22ccb i z 5361a86 (poza pkt 4) jest w HEAD dosłownie.
- Pkt 4 instrukcji po usunięciu 2 URL-i i 2 śladów r2 = wiersz z 5361a86 znak w znak.
- 4a22ccb: w. 42 i 177 paczki zostały w wersji właściciela; nie był później ruszany.

**(c)** `python3 -I narzedzia/macierz_zaleznosci.py check` → **DIFF RAZEM = 0**. Statusy: gotowy 34, tabela B 22, w tym WSTRZYMANY 7, dziedziczony 0.

**(d)** `python3 -I narzedzia/skan_zestawu.py` → **38 plików tekstowych + ZIP, polecenie (błąd) 0**. `--lista` pokazuje `[1] POPRAWKI_PACZKA_01_sc7_sc8.md <- INSTRUKCJA_DLA_CZATU.md` i 13 plików [2] za nią.

**(e) Szeroki skan.** Zakres: 38 plików z listy skanu oraz ZIP rozpakowany do scratchpadu (43 pliki, tekstowy tylko INDEKS.txt; ZIP SHA-256 `f210ea23…2a05`, bez zmian od 8c06363). Wzorce: `glowny_lustro|poszerzon|szersz|wider|widened|BAZA_kuchnia|\bB2\b|M10_KUCHNIA_VERA_MAREK_(glowny|widok)|1,5 m dalej|Seedream`. Każde trafienie poza śladami i wierszami ZASTĄPIONY/never przejrzałem ręcznie:
- oryginał M10 występuje tylko jako źródło jednego odbicia (instrukcja w. 80, paczka 125/521/588/664/720) albo w INDEKS z „attach to: NEVER”;
- R02 to historyczna specyfikacja referencji;
- „szerszy/wider” dotyczy kadrów innych ujęć (UJ8-15, UJ8-27, sc6, UJ9-03), nie bazy kuchni;
- „B2” w FC/OCENA/rejestrze to „brak B2 w repo”.

**Brak polecenia dołączenia oryginału M10, B2 albo BAZA_kuchnia. Brak opisu szerszej kuchni jako bazy.**

**(f)** W liniach dodanych w temacie nie ma wieku dziecka podanego liczbą („small Aga”, „małej Agi”). Nie ma też tokenów, kluczy ani haseł.

**(g)** URL `https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md` zwraca **HTTP 200**. SHA-256 pobranej treści = pliku w repo (`8f209861…4626`).

## 5. Rejestr tematów — NIEZGODNY ze stanem (zgłoszenie, bez poprawki)

`autobot/REJESTR_TEMATOW.md` w. 138: „PORZADKI-sc7-sc8-01 | w toku, runda 1 | —”. Stan faktyczny jest inny:
- r2 jest wykonana;
- EVAL r1 PASS-WITH-NOTES (0a72264) i EVAL r2 PASS (ab829f3) nie są wpisane;
- po tym FC temat powinien być „zamknięty”.

Wiersz „Porządki po sc7–8, sc10 decyzje, sc9 drobiazgi | w kolejce” też nie odnotowuje, że część sc7–8 jest w realizacji. Ostatni commit rejestru to 8c06363. Do poprawy przez orkiestratora.

## 6. Najsłabszy element

KARTY_UJEC_P2 w. 192 nadal opisuje stanowisko KA jako „jak `M10_mirrored.png`, ale kamera ok. 1,5 m dalej”, a nagłówek i prompt zastąpionego bloku B2 w briefie dalej mówią o kuchni „poszerzonej”. Agent graficzny może to odczytać jako przyzwolenie na szerszy obraz kuchni niż jedyna baza. Formalnie to opis kadru, a nie bazy, i jest poza zakresem promptów.

