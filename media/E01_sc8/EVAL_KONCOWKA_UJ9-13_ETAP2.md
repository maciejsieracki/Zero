# EVAL: końcówka UJ9-13, etap 2 (klatka startowa kl1438 v1 + dry-run)

**Werdykt: FAIL** (retusz zostawia ślady widoczne dla widza; BG-509/BG-016).

Wady:
1. Mglista łata za prawym monitorem (miejsce głowy operatora): szare rozmycie zasłania biurka i operatorów w tle; prawy monitor wygląda na ucięty.
2. Krawędź czołowa przedłużonego blatu ma schodki; koniec klawiatury to ostry prostokąt; blat płaski, bez faktury.
3. Pod blatem łukowaty ślad po krześle (widoczny przy jasności x3).
4. Ciągłość z UJ9-14 START: tam przy tym stanowisku stoi puste krzesło; v1 usuwa krzesło, więc klip musi je „dobudować” (ryzyko przeskoku).

Kolejność: karta, obraz, hash, raport.

Weryfikacja (własny skrypt): SHA wejścia c61c2af9…abc33c, wyniku fd8f1355…27e0, maski b7c6ae31…3fef, końca 8346eb20…6f476370 (= plik źródłowy UJ9-14 START): zgodne. Maska 22180 px, zmienionych 22156, **0 poza maską**. Rozmiar 854x480.

Obraz: operator usunięty, stanowisko bez osoby, telefon na lewym końcu nietknięty, Marta bez zmian; blat ciągły geometrycznie, ale z wadami 1–3. Liczba osób i kostium poprawne.

Dry-run: brak kodu sieciowego i klucza (skrypt i bramka bez importów HTTP), 0 USD; rejestr wydatków bez wpisów ECHO-384; plan 3 x 0,405 = 1,215 USD ≤ 1,30 USD. Bramka poprawnie odmawia (koniec bez odbioru). Uwaga: identyfikator modelu w pliku (jak w istniejącym zbuduj_spec_sc8.py); spec nadal wskazuje starą klatkę r2.

Kontrole: macierz DIFF RAZEM = 0, skan_zestawu exit 0.

Zalecenie: retusz v2 (drugi i ostatni RL wg BG-016): tło za monitorem z sąsiednich rzędów, nie inpaint; krawędź blatu jedną linią; pozostawić puste, odsunięte krzesło jak w UJ9-14. Przy kolejnym FAIL edycja do 0,20 USD. Klip dopiero po PASS/PWN i FC.
