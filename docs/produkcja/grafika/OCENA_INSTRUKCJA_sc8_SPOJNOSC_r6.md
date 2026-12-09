# OCENA — INSTRUKCJA-sc8-SPOJNOSC r6 (Evaluator)

**Commit:** aa4b673 (nota e01a03a, pkt a–c). **Werdykt: PASS.**

## 1. (a) Listy startowe
- Brief WKLEJ NAJPIERW (l. 26): `M10_mirrored.png` wg krok 4 pkt 3, „nie dołączaj oryginału M10”; oryginał tylko w śladzie „było”.
- Instrukcja l. 64: oryginał opisany jako źródło do odbicia, „never attach this original”. OK.

## 2. (b) BAZA_kuchnia
Tylko 2 trafienia: B2 l. 228 i §7 l. 1506, oba „ZASTĄPIONY przez M10_mirrored, nie powstaje”. Dołącz B2: „nie generować, nie dołączać”. OK.

## 3. (c) Pola „Dołącz”
`attach the mirrored file, never the original` = 11/11 (bloki 19–29). Krok 4 pkt 3 instrukcji to „Bases” (B1 + M10_mirrored, §0.6 dosłownie): odwołanie trafne.

## 4. Mój grep URL oryginału M10 (17 trafień, błędów 0)
- Źródło do odbicia: 11 (brief) + 1 (instr. l. 64).
- Krok 1 §0.6 „download”: 1 (instr. l. 80).
- Ślad „było”: 1 (l. 26).
- Opis referencji §4.2: 1 (l. 128, „odbita w lustrze”).
- B2 ZASTĄPIONY: 1 (l. 229).

## 5. Lektura jako agent
STYL → brief 1–7 → B1 → pobierz M10, odbij raz, sprawdź kuchenkę z LEWEJ, SHA-256 → 4 eksporty `_1920x1080` (UJ8-10/22/26/30) → 10 klatek 3.1–3.10 → tabela A. Dołączam tylko `M10_mirrored.png` jako bazę kuchni; brak drugiej bazy i sprzeczności.

## 6. Regresja
- `macierz_zaleznosci.py check`: DIFF RAZEM = 0.
- Mój skrypt domknięcia: 21 HELD + B2 = 22 = wiersze tabeli B.
- 4 PRZYJĘTE wyłącznie eksport; 10 klatek z paczki 01.
- Sekrety: 0 (jedyne trafienie to wymagana stopka Co-Authored-By).
- Diff: brief 16/16, instrukcja 1/1, DECYZJE nota; mieści się w (a)–(c).

## Uwaga (bez wpływu na werdykt)
W wariancie ręcznym WKLEJ NAJPIERW właściciel dołącza `M10_mirrored.png` już w pierwszej wiadomości, a plik powstaje dopiero w krok 4 pkt 3. Warto dopisać, że w tym wariancie odbicie wg §0.6 robi właściciel przed wysłaniem.
