# RAPORT RETUSZ UJ9-08 START (lokalny, 0 USD, ECHO-283 wariant A)

**Wynik:** `wyniki/przejecie/UJ9-08_START_5.5_r3_lokalny.png` (+ `.meta.json`), skrypt `retusz_UJ9-08.py` (powtarzalny, nie nadpisuje).
SHA-256 wyniku: `516eab8b170164aab41889a1b5769423d8b0ca0f80e5892bd058c5b96c981614`.
Baza: UJ9-03 KONIEC r2 (`1793247e...8124ccfe`); dawca Tomka: UJ9-08 START r3 (`bf46ed9f...1737b326`). Koszt 0, bez sieci.

## Metoda
- Marta, biurka, telebim, okna i operatorzy z bazy bez zmian (ta sama kamera).
- Tomek: wycinek z r3 (GrabCut z ustalonym ziarnem, krawędź miękka 1,3 px), skala 0,92 wg perspektywy (stopy w przejściu przy lewym końcu 3. rzędu, dalej od kamery niż Marta), zwrócony w stronę Marty, korekta koloru z pierścienia, cień kontaktowy.
- W r3 nogi Tomka poniżej bioder zasłaniało biurko, więc dorobiłem je wielokątami w kolorze spodni, ze szwem i klonem buta.

## Weryfikacja
- Pikseli zmienionych: **97 076** (bbox x 416-650, y 362-1075); poza bbox różnica 0, strefa Marty 0.
- Drzwi: brak. Jeden Tomek, jedna Marta.
- Telebim: głowa Tomka na jasnych, pustych kaflach mapy, poza konturem Polski; telebim nie jest zasłonięty. Mapa nadal jest za jego tułowiem (rzut kamery, nieunikniony).
- Kontrole: macierz_zaleznosci `check` i `skan_zestawu` (błąd 0) wykonane z korzenia repo.

## Ocena szwu
Krawędź sylwetki: brak widocznego szwu przy normalnym oglądaniu. Zastrzeżenia (drobne, widoczne tylko w powiększeniu):
1. Dorobione nogi są płaskie i kolumnowe (spodnie nieco za szerokie), przy bucie nikły pionowy ślad łączenia.
2. Tomek patrzy głównie w stronę kamery, tylko lekko ku Marcie (poza z r3, bez możliwości odwrócenia lokalnie).
3. Marta patrzy na telefon, nie na Tomka (zgodnie z kartą: głowa w lewo, w dół na aparat).

## Ocena
Kompozyt naturalny w skali, świetle i cieniu; do przyjęcia jako klatka START pod klip, z zastrzeżeniami 1-2. Odległość od Marty ok. 3 m wygląda wiarygodnie.

## Warianty, jeśli właściciel chce lepiej
A. Obrót głowy Tomka: wycinek z r1 lub r2 (głowa w prawo), tylko głowa, przez ten sam skrypt.
B. Zmiana pozycji Tomka (parametry FOOT_DST i SCALE w skrypcie): bliżej Marty zwiększa ryzyko kolizji z jej ramieniem i konturem Polski za głową.
C. Dopieszczenie nóg ręcznie (dłuższy retusz) lub wygenerowanie nóg przez płatny przebieg.
