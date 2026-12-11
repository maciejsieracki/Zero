# EVAL: plan i skrypt klatek gabinetu Very (commit 9ab4549)

Evaluator niezależny. Nic płatnego nie uruchomiono. Oceniam przygotowanie, nie obrazy (jeszcze nie istnieją).

## Werdykt: PWN (do poprawy przed pierwszym płatnym wywołaniem)

## Sprawdzone samodzielnie
1. Karta i bazy: 20 klatek zgodnych z KARTY_UJEC_P3 (UJ11-26…44, KONIEC tylko 35). Bazy zgodne z tabelą karty (BV1: 26, 27; BV2: 30, 32, 34, 37, 39, 42; BV3: 28, 29, 31, 33, 38, 41; BV4: 35, 40, 43; 44 = BV4 plus BV2). Ramki, pudła A i B, walizka, krzesło, drzwi, strój, liczby osób i rąk podane wprost. Ścieżki i SHA baz zgodne z FC_BV1_BV4_V5.md; bramka baz działa.
2. ECHO-300: pilot Flash, poprawki tylko 5.5, pilot poza rundami. Zgodne.
3. ECHO-263: git diff zlecenia_seedream_G.py i test_zlecenia_G.sh pusty; skrypt laboratorium nie jest wołany. Rejestr wydatków nietknięty.
4. Bezpieczeństwo: domyślnie dry-run bez sieci; generowanie wymaga --generuj, jednego --tylko i --limit-usd do 0,50; licznik 3 rund 5.5 z rejestru; brak nadpisywania; KONIEC wymaga --przyjeta.
5. Sekrety: tylko `Bearer proxy-injected`; brak kluczy, nazw urządzeń i liczbowego wieku. Identyfikatory modeli są tylko parametrem API w skrypcie (jak w laboratorium), nie w planie ani promptach.
6. Koszty od zera: Flash 20 × 0,018 = 0,36; trzy próby 1,08. Model 5.5: 20 × 0,035 = 0,70 plus 85 referencji (policzone ręcznie) × 0,008 = 0,68, razem 1,38. Maksimum 0,36 + 3 × 1,38 = 4,50. Zgodne z planem.
7. Testy: 7 testów OK bez sieci; dry-run kod 0, prompty 380–574 słów (limit 650). macierz_zaleznosci check: DIFF RAZEM = 0. skan_zestawu: kod 0.

## Uwagi
- U1 (istotna): UJ11-36 używa wycinka BV3, a tabela karty przypisuje BV4. Poprawić na BV4 albo uzasadnić w planie.
- U2: bramka KONIEC sprawdza tylko istnienie pliku z --przyjeta, nie status przyjęcia (meta ma "KANDYDAT"). Wymusić zapis przyjęcia albo opisać to jako odpowiedzialność operatora.
- U3: nieudane wywołanie zapisuje wpis "blad", blokujący ponowienie tego samego identyfikatora bez decyzji i niewliczany do rund. Bezpieczne, ale opisać w planie.
- U4 (kosmetyka): STYLE zawiera "no window in this room"; wzmianka dodatnia może podsuwać okno, a jest już w negatywie.

## Ryzyko
Brak ryzyka niekontrolowanego wydatku ani naruszenia ECHO-263. U1 grozi złą bazą pokoju w jednej klatce.
