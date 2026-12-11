# EVAL klip UJ8-07 (Flash 480p, tryb START+KONIEC)

**Werdykt: PWN** (użyteczny po decyzji właściciela lub jednej poprawce; nie FAIL).

**Ffprobe:** 854x480, 24 kl./s, 5,04 s, brak audio: zgodne ze specem (okno ust: brak, bez mowy).

**Zgodność z kartą:** akcja się odbywa: odkładanie kredy (kreda na półce, ok. 1 s), Vera siada pierwsza, Marek za nią, oboje twarzą do tablicy, usta zamknięte, drzwi zamknięte, krzesła nie znikają. Rytm zgodny (siedzą od ok. 3,5 s do końca).

**Spójność:** twarze, fryzury, ubrania (granat, szaro-oliwkowa koszula), tablica i pokój stałe przez cały klip. Brak napisów, deformacji dłoni, morfingu, migotania.

**Wady:**
1. Kamera NIE jest statyczna: widok dryfuje (wjeżdża biurko z lampą po prawej, krzesła przesuwają się w kadrze). Przyczyna: klatka KONIEC ma inny kadr niż START (inne ustawienie kamery, widać biurko z szufladami), więc model interpoluje ruch kamery. To wada pary klatek, nie generatora.
2. Siadanie: ok. 2,5–4 s Vera pochyla się wręcz w pas, dłonie na kolanach (karta: "No bowing"), Marek głęboko schylony; krzesła obrócone bokiem, Marek dotyka oparcia. Wygląda nienaturalnie, ale bez przenikania przez meble.

**Zalecenie:** ten typ promptu i ustawień jest sprawny, nie zmieniać. Dla kolejnych klipów START i KONIEC muszą mieć IDENTYCZNY kadr i ustawienie kamery (sprawdzić przed generacją). Dla ujęć z siadaniem rozważyć dłuższy opis ruchu ("lowers herself straight down, back upright") i zaakceptować PWN lub ponowić UJ8-07 z nowym KONIEC o kadrze START.
