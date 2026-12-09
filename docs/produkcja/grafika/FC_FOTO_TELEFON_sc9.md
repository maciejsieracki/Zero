# FC — GRAF-sc9-ZDJECIE-TELEFON-ECHO230

Final Control, runda 1/3. Wytwór: commit `82edd81`. Ocena: `OCENA_FOTO_TELEFON_sc9_r1.md` (`15a214b`, `c747873`).

**WERDYKT: PRZYJĘTA**

| # | Punkt | Wynik | Dowód (sprawdzone samodzielnie) |
|---|---|---|---|
| 1 | GOAL i ID | TAK | ID ECHO-230 / Q45 B identyczne w DECYZJE, briefie (4A, sek. 6 D-S9-1), instrukcji (krok 5a), commitach. GOAL bez zmian: opis, prompt EN, negative, akceptacja przed wideo, UJ13-07/-09 ON HOLD. |
| 2 | Twierdzenia Evaluatora | potwierdzone | Prompt FA: cyfry tylko „1:1”, „1024x1024”; dziewczynki „two little girls, young children”. Bloki 7 i 9 (wiersze 389–444) bez bloku ```text; fence 420–427 należy do bloku 8. Prompt, negative i macierz identyczne w obu plikach (diff = 0). Karta sc. 9 (`KARTY_UJEC_scena8.md` w. 69, 270, 368) zgodna. |
| 3 | Uwaga „AGA_P3_19_*” | nie blokuje | Wiersz dotyczy Karoliny (dorosła, „19” jawnie w tym samym wierszu), ostrzega przed złą referencją; nie opisuje treści obrazu. „Same age” = wiek Karoliny/dorosłej Agi ze sc. 10, nie dziecka. ECHO-223 obejmuje małą Agę, ECHO-230 dziewczynki — oba nienaruszone. Tekst sprzed `82edd81` (linia kontekstu w diffie). Sformułowanie Evaluatora „wiek Agi” nieprecyzyjne. |
| 4 | Limit słów oceny | uchybienie procesowe | `15a214b`: 490 słów (> 400). Poprawione w `c747873` (344). Nie wpływa na werdykt. |
| 5 | Allowlista / sekrety | TAK | `82edd81`: tylko 2 pliki z allowlisty. 0 sekretów i identyfikatorów modeli w obu plikach i w ocenie. |
| 6 | Rundy | 1/3 | — |

## Do osobnych tematów (poza allowlistą)
1. `KARTY_UJEC_scena8.md` wiersz 39: „wymaga decyzji … (otwarte)” — nieaktualne po ECHO-230.
2. Kosmetyka instrukcji: „another girl of the same age” → „another young woman with similar dark hair”.
3. Linki `tree/` (400) w instrukcji.
4. Przy akceptacji FA sprawdzić kadr „from the knees up”.
