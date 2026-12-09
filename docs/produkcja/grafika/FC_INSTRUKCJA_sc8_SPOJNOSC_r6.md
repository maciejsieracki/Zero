# FC: INSTRUKCJA-sc8-SPOJNOSC r4–r6 (cc2826c, a0fb4e6, d369534, aa4b673)

**Werdykt: ODRZUCONA.**

| Pkt | Wynik | Dowód |
|---|---|---|
| 1 | **NIE** (jedno miejsce) | Pkt 3 instrukcji to §0.6 paczki 01 słowo w słowo: `diff` różni się tylko znacznikiem listy. B2 ma status ZASTĄPIONY w 4 miejscach: tabela B instrukcji, brief 5.0, nagłówek B2 i A0.5. Wszystkie 11 pól „Dołącz” w blokach 19–29 brzmią „M10_mirrored … never the original”. BAZA_kuchnia ma status ZASTĄPIONY (brief l. 228, §7). **Wyjątek:** `media/grafika_brief/INDEKS.txt` l. 64–66, ta sama treść w ZIP: „M10_KUCHNIA… must be MIRRORED in block B2… attach to: FIRST MESSAGE (WKLEJ NAJPIERW); block B2”, a l. 8 mówi „E01_SC07_BAZA_*.png … produced by the chat”. Instrukcja (krok 2, l. 31) i brief §1 (ZIP) odsyłają do tego INDEKS. Oryginał M10 zostaje więc na liście startowej, a B2 nadal jest krokiem. |
| 2 | NIE (przez pkt 1) | Kolejność: STYL, brief (§0 pkt 2 → krok 4), INDEKS, referencje (l. 64 „never attach this original”), B1, `M10_mirrored`, 4 eksporty, 10 klatek z paczki 01, tabela A (blok 20 dołącza tylko `M10_mirrored`). Jedyna sprzeczność to INDEKS kontra krok 3. |
| 3 | Nie blokuje | W wariancie ręcznym brief l. 26 każe dołączyć `M10_mirrored.png` „przygotowany wg … krok 4 pkt 3 = §0.6”. Kroki 1–3 (jedno odbicie z kontrolą strony) wykonuje się przed pierwszą wiadomością. |
| 4 | TAK | `check`: DIFF RAZEM = 0. Tabela B ma 22 wiersze (B2, 4 przyjęte, 10 z paczki, blok 18, 6 D2), czyli tyle, ile domknięcie. Tabela B bez promptów; tabela A od niej nie zależy. Pkt 4a: 4 eksporty, 4b: 3.1–3.10. |
| 5 | TAK | ECHO-239 (78b91cc) przed cc2826c. bad1b23 przed a0fb4e6, ee760c5 przed d369534, e01a03a przed aa4b673. Licznik 6, ID stałe. Diff obejmuje 3 pliki z not. Brak sekretów, identyfikatorów modeli i wieku Agi liczbą. Przyjęte pliki nietknięte. |

## Najsłabszy element

INDEKS.txt, w repo i w ZIP. Instrukcja odsyła do niego, a on nadal każe dołączyć oryginał M10 w pierwszej wiadomości i zrobić B2.

## Minimalny zakres poprawki (r7, ECHO-240)

1. `media/grafika_brief/INDEKS.txt`:
   - l. 8: „BAZA_laboratorium (block B1) and `M10_mirrored.png` (INSTRUKCJA step 4 item 3 = fix package 01 §0.6)”;
   - wpis M10, l. 64–66: „source only for `M10_mirrored.png`; never attach”;
   - nowy wpis `M10_mirrored.png`: „attach to: FIRST MESSAGE; blocks 19–29”.
2. Ten sam INDEKS.txt podmienić w `E01_sc7_sc8_referencje.zip`. Reszta ZIP zostaje bez zmian.
3. Przed rundą nota z tym zakresem.
