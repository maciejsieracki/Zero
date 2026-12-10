# EVAL UJ10-06 START v2 (AutoBot, Evaluator)

**Werdykt: PASS-WITH-NOTES** (kandydat do FC; to nie przyjęcie).

Plik `E01_T07_UJ10-06_start_v2.png`: SHA-256 d151eb75… zgodny z `log_wywolan.jsonl` (id UJ10-06_START_v2, Flash, 0,018 USD); referencje 40 s i 47 s zgodne z logiem. Obraz obejrzany przed czytaniem OCENY r2.

**Zgodne z kartą (blok T7-06):** telefon sam, ekranem do góry, na środku ciemnego blatu; ok. 77% wysokości kadru (karta: ok. 70%); bez postaci, rąk i obcych osób. Rama różowo-miedziana, bok jasnoniebieski, ciemny ekran jak w referencji z filmu sc. 2 (Q54 = A). Ekran: jasny pusty pasek nazwy i pusty szary dymek bez treści, miejsce na tekst z montażu. Światło ciemne, jedna ciepła lampka z lewej, nieostra. Cyfr, liter i pseudo-napisów brak (wada v1 „16:23” usunięta).

**Uwagi:**
1. Pasek stanu ma ikony sygnału, Wi-Fi, baterii oraz linię home, choć prompt (zamiennik r2) i negatyw wprost ich zakazywały: model zignorował polecenie. Brief zakazuje tekstu i liter (K-13, K-29), nie symboli; ikony nie są napisem, więc nie powód do FAIL. Ryzyko: kolizja z nakładką godziny 18:23 w montażu; nakładka musi je przykryć albo wyciąć.
2. Tło za blatem pokazuje rozmytą lampkę i ślady ścian zamiast jednolitego blatu („bez innych przedmiotów”); to nieostre bokeh, nie rekwizyt.
3. Kadr lekko skośny, nie ściśle prostopadły z góry.

**Poprawka promptu:** nie jest wymagana; gdyby właściciel chciał czysty ekran, dopisać do negatywu „status bar, icons” i w pozytywie „screen filled only with the empty bubble and empty bar, edge to edge”.
