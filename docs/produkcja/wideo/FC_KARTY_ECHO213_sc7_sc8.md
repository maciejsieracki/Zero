# FC KARTY-ECHO213-sc7-sc8 (Final Control)

**STATUS:** PASS

**DOMAIN:** produkcja wideo E01, karty ujęć sc. 7 (UJ8, `KARTY_UJEC_P2.md`) i sc. 8 (UJ9, `KARTY_UJEC_scena6.md`).

**TEMAT:** KARTY-ECHO213-sc7-sc8. Stan po 2603d1c (później bez zmian).

**GOAL:** ECHO-213 (sc. 7 v6 wg sprostowania ECHO-222): okna ust z sygnału, pauzy, mówiący i kadr, montaż, ruchy zgodne z efektami.

**ZMIANY:** tylko ten plik.

**TESTY (mój pomiar):**
1. **Ciągłość.** ID i GOAL bez zmian w r1–r4. Rundy: r1 PASS, r2 FAIL, r3 FAIL, r4 dodatkowa (ECHO-222). Bez resetu. Diff r4 obejmuje 3 pliki i 8 linii: UJ8-15, UJ8-20, ślady UJ8-23 oraz R3. Mieści się w ECHO-222.
2. **Okna ust.** silencedetect −35/−40, d = 0,2, później kończący się próg; czas klipu z os_v6/os_v3. Wyniki w s klipu:
   - UJ9-10: 1,50–7,65; pauzy 4,73–5,00 i 6,38–6,80 (tylko −35);
   - UJ8-12: 1,51–4,02;
   - UJ8-17: 1,51–3,75;
   - UJ8-21: 1,27–4,56;
   - UJ8-23: 1,51–3,59, pauza 2,72–2,98;
   - UJ9-13: 1,47–3,50.

   Wszystkie zgodne z A0.4, mówiący zgodni z JSON.
   **Efekty** (stem efektów i źródła, ramki 10 ms):
   - UJ8-17: krzesło 3,49–4,27, karta „wstaje 3,5–4,9”;
   - UJ8-23: kartki 3,46–4,26, krzesło 3,90–5,11, karta „kartki 3,6–4,3, wstaje 3,9–5,3” po mowie do 3,59;
   - UJ8-15: krzesło 0,90–1,96 (karta 0,6–1,8), kartki 3,46 do ok. 4,2.

   Ruchy nie przeczą audio.
   **ffprobe:** 147,791688 s i 88,833354 s, czyli A0.4 147,792 / 88,833.
3. **Tekst kart.** Sprawdzone zapisy:
   - UJ9-10: nagłówek zawiera „Z Piotrem też.”;
   - UJ8-17: wstaje 3,5–4,9, „Dobranoc.” zgodnie z ECHO-209 i JSON;
   - UJ8-23: sek. 4 „na siedząco”, a nagłówek, l. 146, sek. 5 i R3 mają ślad „nieaktualne”.
4. **Diffy b512277, c95c754, fdf3f5d, 2603d1c.** Zmieniły się tylko pliki z allowlisty: 2 karty, BRIEF, 2 × ANALIZA i OKNA_UST. Jedyne zmiany „mouth moves only about” to cztery liczby z oznaczeniem „było”:
   - UJ8-09: 0.7 → 0.6;
   - UJ9-04: 1.4 → 1.2;
   - UJ9-06: 0.5 → 0.4;
   - UJ9-09: 0.7 → 0.6.

   Usunięte linie wróciły ze śladem „było → jest”. Sekretów brak.
5. **UJ8-20.** Kartka ze źródła zaczyna się w 2,38 s, główna energia trwa 2,53–3,08 s. Czas „ok. 2,4” jest poprawny. Nawias „2,27–3,21, szczyt 2,28” opisuje łyżkę, więc to uwaga kosmetyczna.

**Najsłabsze ogniwo:** liczby w nawiasach przy efektach:
- UJ8-20: 2,27–3,21 zamiast 2,38–3,08;
- UJ8-23: „dźwięk kartek 3,46–4,36” zamiast 3,46–4,26.

Nagłówek UJ8-17 nadal ma nieaktualne „P2-011: do nagrania”. Pozostałe 20 okien też zmierzyłem: zgodne. Niezmierzone: efekty poza czterema ujęciami.

**BLOKADY:** brak.

**NASTĘPNY KROK:** zamknąć temat; nawiasy i nagłówek UJ8-17 poprawić przy następnej edycji.

**DEPLOY:** nie dotyczy.

**PUSH:** NIE WYKONANO
