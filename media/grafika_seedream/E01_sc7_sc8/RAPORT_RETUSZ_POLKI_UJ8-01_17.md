# RAPORT retusz polki UJ8-01 / UJ8-17 (0 USD, lokalnie)

Skrypt: `retusz_polki_UJ8-01_17.py` (PIL/numpy, `python3 -I`). Rejestr wydatkow, licznik rund i prompty nietkniete. Zrodla nie nadpisane.

## UJ8-01: GOTOWE
Wynik: `wyniki/przejecie/UJ8-01_START_5.5_r3_lokalny.png` + `.meta.json` (SHA-256 zrodla i wyniku w meta).
Szary ogryzek zamalowany pasem zielonej tablicy z sasiednich pikseli (396 px). Zostaly: biala kreda, zolta kreda, gabka. Obejrzane powiekszenie przed/po: brak szwow. Roznica poza maska: 0 pikseli.

## UJ8-17: NIE WYSZEDL CZYSTO, brak pliku wynikowego
Probowalem kopiowania drewna polki wzdluz jej kierunku (twarde i miekkie krawedzie). Przy srodkowym kawalku zostaje widmo i znieksztalcony szary pasek krawedzi tablicy. Grupa u gory (biala, brazowy ogryzek, zolta, plaska biala) lezy na skosnej polce z perspektywa, przy narozniku ramy, a czystego drewna do skopiowania jest za malo. Nie wciskam. Skrypt ma probe pod flaga `--17` (nie uzywac).

Zalecenie: reczny retusz w edytorze albo decyzja wlasciciela (UJ8-17 zostaje FAIL).
