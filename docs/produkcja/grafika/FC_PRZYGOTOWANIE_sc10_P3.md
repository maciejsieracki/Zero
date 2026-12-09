# FC PRZYGOTOWANIE-sc10-P3 — Final Control (AutoBot)

2026-12-09, niezależnie od Operatora i Evaluatora. Punkt odniesienia: wytwór (08a19cb, c4a6916, 025f59c). **Werdykt FC: PASS** (z uwagami).

## 1. GOAL, ID, licznik
Temat PRZYGOTOWANIE-sc10-P3 identyczny w r1–r3 i w commitach; zakres (karty sc. 10, brief, instrukcja czatu, referencje, raw URL, folder `media/grafika_wyniki/E01_sc10/`, WERYFIKACJA, REJESTR_UWAG) bez zmian. Licznik 1→2→3 (FAIL, PwN, PwN), 3/3, bez resetu.

## 2. Weryfikacja twierdzeń r3 (własne polecenia)
- **„gas” w pozytywnych promptach = 0:** `grep -i gas` w briefie — 26 trafień, wszystkie w liniach negative (`text, letters, …, gas burner, flame`); jedyne inne to „przygaszona” (w. 87). Potwierdzone.
- **Blok 12 z P3-D13:** nagłówek w. 529 „Decyzje: P3-D2, P3-D11, P3-D13”. Potwierdzone.
- Linki WERYFIKACJA i REJESTR_UWAG: HTTP 200.

## 3. N2 r3 (gaz w karcie UJ11-08a/08b)
Karta sek. 4 (w. 216, 332–345) nadal: „niebieski płomień”, „zapalenie gazu”, „wyłącza gaz”. To akcja zależna od otwartej P3-D11 (zmiana wymaga decyzji właściciela), więc tekst akcji słusznie nie został przepisany. Oznaczenie jest jawne w karcie A0.4 pkt 4 (w. 100): wymienia „sek. 4 UJ11-08a zakłada gaz”, DO DECYZJI P3-D11, i reguła czytania „gaz włączony/wyłączony, płomień w sek. 4 i 5 → kuchenka włączona/wyłączona, bez płomienia”; także w. 167. Brief bloki 8/9: nagłówki z P3-D11, prompty „electric coil hotplates”, „switched ON/OFF”, „flame” w negative. Czat czyta kartę tylko opcjonalnie, a kuchnia i tak CZEKA na P3-D2. Obrazów nie blokuje; r3 uwagi nie ukrył.

## 4. Instrukcja czytana jako czat bez kontekstu
Samowystarczalna: reguła prefiksu raw, 12 STYL, brief, tabela postaci + zakazane wiek-warianty, TERAZ tylko bloki 1–4 (`_DOMYSLNY`), K1–K3/5–26 czekać na P3-D2, BV1–BV4/27–45 BLOKADA P3-D1, macierz, nazwy plików, 1 obraz/wiadomość, „dalej”, folder wyników, WERYFIKACJA, jeden REJESTR, krok 9 przy braku pliku.

## Uwagi (nie blokują)
- **U1:** przy UJ11-08a/08b i w tabeli w. 216 brak inline odsyłacza „(P3-D11, zob. A0.4 pkt 4)” — dopisać przed promptami wideo/dźwięku.
- **U2:** instrukcja nie mówi wprost, że przy sprzeczności brief wygrywa z kartą (mówi tylko: mapy briefu > obrazy).
