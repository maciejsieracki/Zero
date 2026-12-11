# RAPORT retusz UJ9-08 START r3_lokalny_v2 (ECHO-283, wariant A, 0 USD)

**Pliki:** `wyniki/przejecie/UJ9-08_START_5.5_r3_lokalny_v2.png` (+ `.meta.json`), skrypt `retusz_UJ9-08_v2.py` (powtarzalny, nie nadpisuje). Poprzednia wersja i jej skrypt nietknięte.

**Dawca:** obejrzałem UJ9-08 START r1, r2, r3. Wybrany r2: Tomek w całości, obie nogi i buty na podłodze przejścia bez zasłaniających biurek, głowa i wzrok zwrócone w prawo. Nogi i buty użyte w całości z dawcy, bez klonowania i bez dorysowanych kształtów. r1 odpadł (mały, wzrok mniej wyraźny), r3 (zasłonięte nogi, wzrok w dół).

**Metoda:** baza UJ9-03 KONIEC r2; maska GrabCut (stałe ziarno) plus ręczne wycięcie aureoli tła przy głowie i krawędzi cudzego biurka przy nogawce; miękka krawędź (sigma 1 px); skala 1,06, stopy w przejściu przy lewym końcu 3. rzędu, ok. 3 m od Marty, dalej od kamery; łagodna korekta koloru (30%); miękki cień kontaktowy pod butami, padający w lewo, zgodnie ze światłem z okien po prawej.

**Weryfikacja:**
- Zmienionych pikseli: **68 243**, bbox x 414–665, y 434–1091.
- Poza maską piksele identyczne z UJ9-03 KONIEC r2 (0 zmian w x<414, x>665, y>1091).
- Strefa Marty (x>830): 0 zmian.
- SHA-256 wyniku: `75c938ce75d262bbedc8b8d5c805dcc645858a49d0ec854d78540c3b679c91fa`.
- Brak drzwi, jeden Tomek, jedna Marta.
- Kontrole: macierz_zaleznosci check, DIFF RAZEM = 0; skan_zestawu, polecenie (błąd) 0.

**Ocena (własna, do potwierdzenia przez Evaluatora):**
- Szew: w pełnym kadrze niewidoczny. Przy 3× drobny, jasny, wąski pas przy prawej krawędzi koszuli (pozostałość tła dawcy). Nogi mają gradient i fałdy z dawcy, but przylega do nogawki i stoi na podłodze z cieniem.
- Spojrzenie: głowa i oczy w prawo, lekko przed siebie, nie wprost na Martę (jest niżej i bliżej kamery). Kompromis: nie przekręcałem głowy, bo rodzi artefakty.
- Dłoń wisi przy biodrze, nie dotyka krawędzi blatu (przesunięcie stóp w prawo względem v1 odsunęło ją od narożnika).
- Telebim: głowa Tomka na tle dolnej krawędzi mapy (przy tej perspektywie nie da się inaczej bez karłowacenia postaci). Mapa nie jest zasłonięta.
- Zasłania część monitorów biurka za nim; dopuszczalne.

**Warianty, gdyby Evaluator odrzucił:** (a) przesunięcie Tomka ok. 60 px w lewo i w dół do wolnej podłogi, z ręcznym dopracowaniem pasa przy koszuli; (b) nowa płatna generacja z referencją UJ9-03 KONIEC, ostateczność, decyzja właściciela (nie wykonywano).
