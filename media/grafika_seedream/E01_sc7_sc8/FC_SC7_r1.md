# FC sceny 7, r1 (klatki bez dotychczasowego FC)

Kolejność: baza K1, UJ8-01 r3_lokalny, trzy klatki, potem karta, EVAL-e, raporty.

## Zakres ustalony z porównania EVAL z FC_*
Bez FC były tylko: UJ8-17 START r3, UJ8-17 KONIEC r2, UJ8-19 START r2_lokalny. Reszta UJ8-* z EVAL jest objęta paczkami A, B, C, D/E lub dalszym FC. Poza zakresem: UJ8-09, UJ8-18, UJ8-28 START.

## Kontrole twarde
- **SHA-256:** START r3 (002454ef…), KONIEC r2 (b8ff7b03…), r2 źródło UJ8-19 (b9a98549…) zgodne z rejestrem. Lokalny UJ8-19 (eddd281a…) zgodny z meta; w rejestrze go nie ma (0 USD, oczekiwane).
- **Licznik:** 17 START 3, 17 KONIEC 2, 19 START 2 równe wpisom rejestru; wartości w HEAD i w kopii roboczej identyczne dla tych kluczy; brak resetu. Niezatwierdzona zmiana UJ8-18 (3) cudza, nietknięta.
- **ECHO-284:** START r3 przyjęta decyzją właściciela, licznik zostaje 3/3; to nie reset ani wyjątek rund.
- **Zlecenie i GOAL:** wpisy promptów tych klatek bez zmian względem HEAD; karta (UJ8-17 odchodzi ku drzwiom, UJ8-19 insert stanu B) niezmieniona.
- **EVAL-e:** opisy zgodne z obrazami; lektura meta przed obrazem w UJ8-19 lokalnym bez wpływu.

## Werdykty
| Klatka | Werdykt | Uwaga |
|---|---|---|
| UJ8-19 START r2_lokalny | ZAAKCEPTOWANA | Lewy pas bez szwu, drzwi brak; K3 jak UJ8-01 (lampa, okno, stół, krzesła). Stan B (biała strzałka, żółty ptaszek). Kreda 1+1 plus gąbki. Drobne: stos kartek większy, w oknie widać świecące okna miasta (w UJ8-01 ciemno). |
| UJ8-17 START r3 | Z ZASTRZEŻENIEM | Zgodna z bazą K1: drzwi brązowe z lewej, dolny pas ściany oliwkowy, podłoga, lampa, dwa krzesła, blat tylko pod ścianą. Na półce około czterech kredek (dwie białe, dwie żółte) zamiast dwóch; EVAL FAIL zdjęty decyzją właściciela. Vera w profilu, spokojna. |
| UJ8-17 KONIEC r2 | Z ZASTRZEŻENIEM | Ten sam pokój i kadr, Vera odchodzi plecami ku drzwiom. Jasny pas wzdłuż prawej nogi Very mimo zakazu (w starcie brak). Kreda jak w starcie. Lewe krzesło obrócone inaczej, kontakt na ścianie znika. |

## Ciągłość
Kolory ścian, podłoga, drzwi i światło lampy spójne między 17 START, 17 KONIEC i bazą K1. UJ8-19 spójna z UJ8-01. Firanek brak, kuchnia poza zakresem.

## Najsłabszy punkt
UJ8-17 KONIEC r2: jasny pas na spodniach Very jest widoczny przy kroku i zostanie w klipie. Poprawka lokalna 0 USD (przyciemnienie pasa): decyzja właściciela.

## Dalej
Scena 7 po tym FC: wszystkie klatki poza UJ8-09, UJ8-18 i UJ8-28 START mają werdykt FC.
