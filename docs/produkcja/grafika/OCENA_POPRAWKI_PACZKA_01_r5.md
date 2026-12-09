# Ocena: POPRAWKI_PACZKA_01_sc7_sc8 (a84bea3, affa62f), r5

**Werdykt: PASS.**

| Pkt | Wynik |
|---|---|
| 1 | TAK. Trzy zdania z r4 mają tekst z oceny: l. 3 (sc8 według tabeli A, wstrzymane tylko D2 sc. 7), L10 (l. 19), §5 ECHO-225 (l. 912). |
| 2 | TAK. §0.6, l. 135: UJ8-01 v3 powstaje w 3.1, a blok 18 „is not part of this fix package and is not made from this file”. Zgodne z białą listą. |
| 3 | TAK. L. 123: „HELD (D2) or WAIT”, bez D6. |
| 4 | TAK. Grep po on hold, held, wstrzym, czeka, D6 i new sc8. Każde trafienie to: D2 sc. 7 (§0, §1, §4, 3.8); ślad „było” (l. 42, §1 wiersze 16–20 i „+”); historia lub decyzja (L1, 0.6 D6 decided, „D6 does not apply”, §5 ECHO-224 „not held”); albo liczba błędów FC „hold D6” w §6, l. 935–939 (zapis FC). Żadne zdanie nie wstrzymuje sc8. |
| 5 | TAK. Diff od 60dd253 obejmuje 5 linii: l. 3, 19, 123, 135, 912. To zakres ECHO-236 + noty ea7a8ba. Brak sekretów. |
| 6 | TAK, bez regresji. Brief i INSTRUKCJA nie zmieniły się od r4. Mój skrypt nadal daje domknięcie D2 = 6 klatek (23k, 24, 26s/k, 27, 28), tak jak tabela B i §4. Biała lista: 10 klatek. 3.9, załączniki i prompty są bez zmian (r4: 16/16 URL = 200, 0 negacji, brak telefonu ściennego). |

## Znane, poza oceną tej rundy

- §0.6 (l. 135) i 3.1(f) (l. 252) wiążą blok 18 z UJ8-01 v3 („accepted UJ8-01 v3”). Tabela A instrukcji podaje blok 18 jako „gotowy”, a INSTRUKCJA ma sprzeczne kroki 4 i 6. Rozstrzyga INSTRUKCJA-sc8-SPOJNOSC przed wydaniem linków.
- Negative bloku 31 w briefie zawiera „handset”, a prompt 3.9 ma słuchawkę na widełkach.

