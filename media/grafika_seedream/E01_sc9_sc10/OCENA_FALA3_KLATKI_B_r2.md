# Ocena Operatora, fala 3B (klatki sc. 10), runda 2

Każdy obraz obejrzany narzędziem Read i porównany z promptem i kartą (`KARTY_UJEC_P3.md`). „Kandydat" kieruje klatkę do osobnego Evaluatora (ECHO-245), „odrzucony" oznacza brak przyjęcia; to nie jest akceptacja.

**Metoda r2 (zmiana względem r1):** obraz 1 = wycinek K1/K3 wycięty lokalnie (PIL, 0 USD) i przeskalowany Lanczosem do 2560x1440 (`ref_pochodne/UJxx_wycinek_K1|K3.png`, ramka w `log_wywolan.jsonl`), obrazy 2-3 = twarz (UJ11-15: 2-5), bez M10_mirrored. W prompcie jawnie „exactly ONE Vera/Aga/Marek", układ trzech krzeseł z bazy (Vera na tylnym), brak dodatkowych garnków i talerzy, blok kuchni przepisany pod wycinek. Karty nie podają ogniskowych; dobrałem je do wielkości planu z karty: 100 mm (bardzo duże zbliżenie), 85 mm (zbliżenie), 50 mm (plan zbliżony), 35 mm (dwójka, plan średni). Prompty 441–611 słów (limit 650, liczone przed wywołaniem), negatyw z briefu w pełnym brzmieniu, dopisane tylko dodatkowe hasła (druga kopia postaci, odbicie, plan szeroki). Jedna próba na klatkę, pliki `_v2`, v1 nietknięte. Koszt rundy 0,488 USD z 0,70; razem 5,467 USD z 7.

| Klatka | Plik (media/grafika_seedream/E01_sc9_sc10/) | SHA-256 (16) | USD | Ocena |
|---|---|---|---|---|
| UJ11-12 | E01_SC10_UJ11-12_start_v2.png | c04ed26321d380fd | 0,059 | kandydat z zastrzeżeniem |
| UJ11-13 | E01_SC10_UJ11-13_start_v2.png | 87468b797d93228b | 0,059 | kandydat z zastrzeżeniem |
| UJ11-14 | E01_SC10_UJ11-14_start_v2.png | 5fb72331e4c34022 | 0,059 | kandydat |
| UJ11-15 | E01_SC10_UJ11-15_start_v2.png | 9960ffec98b807b6 | 0,075 | ODRZUCONY |
| UJ11-17 | E01_SC10_UJ11-17_start_v2.png | 6c39763ee2bfd833 | 0,059 | ODRZUCONY |
| UJ11-19 | E01_SC10_UJ11-19_start_v2.png | 0c9350aba896ab56 | 0,059 | kandydat z zastrzeżeniem |
| UJ11-21 | E01_SC10_UJ11-21_start_v2.png | 98942b4f24fa53a1 | 0,059 | ODRZUCONY |
| UJ11-23 | E01_SC10_UJ11-23_start_v2.png | cd7356a0e38656a0 | 0,059 | ODRZUCONY |

## Uzasadnienia

**UJ11-12, kandydat z zastrzeżeniem.** Jedna Vera na tylnym krześle przed kredensem, wzrok na stół i na dokładnie jeden biały kubek w obu dłoniach, blat bez talerza i widelca (usterka r1 usunięta), dwa krzesła widoczne (lewe puste, tylne). Zastrzeżenia: kadr średni (tors i dłonie) zamiast zbliżenia z wyższego kąta, tło ostre, nie rozmyte; ciało prawie z profilu.

**UJ11-13, kandydat z zastrzeżeniem.** Jedna Aga na lewym krześle, wzrok w prawo z troską, łyżka w ręce nad jednym talerzem zupy, na blacie nic więcej, tło: obrazek, włącznik, przejście, kredens (zgodne z kartą), trzy krzesła kompletne (lewe z Agą, tylne, prawe przednie). Dublowania postaci brak (usterka r1 usunięta). Zastrzeżenia: kadr szeroki (do kolan, cały stół), nie „od pasa"; kamera nie z niskiego kąta; tło ostre; w tle po prawej grzejnik, którego baza nie ma.

**UJ11-14, kandydat.** Bardzo duże zbliżenie twarzy jednej Very, powieki opuszczone, głowa lekko pochylona, usta zamknięte, tło (kredens, okno z firanką, lampa) rozmyte. Kadr zgodny z kartą, bez drugiej postaci (usterka r1 usunięta). Do sprawdzenia przez Evaluatora: zgodność twarzy z referencją.

**UJ11-15, odrzucony.** Układ poprawny: dwie osoby, Aga lewa w profilu z łyżką nad talerzem, Vera prawa na tylnym krześle, jeden garnek z jedną chochlą na podstawce, jedna ścierka, jeden talerz, jeden kubek, trzy krzesła, brak garnka na kuchence (usterki r1 usunięte). Ale Vera unosi kubek do ust jedną dłonią i patrzy na Agę, a karta mówi: obie dłonie na kubku, wzrok w kubek, NIGDY nie podnosi kubka do ust. Kamera na wysokości oczu, nie blatu.

**UJ11-17, odrzucony.** Dwie Very: zbliżenie w pierwszym planie i druga siedząca przy stole w tle, plus ciemny fragment postaci przy prawej krawędzi. Wycinek nie powstrzymał dublowania w zbliżeniu nocnym, mimo „exactly ONE Vera".

**UJ11-19, kandydat z zastrzeżeniem.** Jedna Vera na tylnym krześle, obie dłonie na pustym blacie, wzrok w prawo (spokojny, twardy), usta zamknięte, trzy krzesła (lewe puste, tylne, prawe przednie u dołu), blat bez przedmiotów, noc, czarne okno ze światłami. Zastrzeżenia: kadr szerszy niż „od pasa" (cały stół), kąt nie niższy niż w UJ11-17 (kamera nad blatem), tło ostre, na półce kredensu dołożone książki.

**UJ11-21, odrzucony.** Marek stoi bokiem i sięga ręką do kranu, druga dłoń w kieszeni, patrzy w dół w lewo; karta wymaga zbliżenia, pleców o zlew i spojrzenia na Verę. W pierwszym planie po lewej obca ręka z szarym rękawem i brązowy kształt (druga osoba lub jej fragment), co łamie „jedna osoba". Kadr średni, nie zbliżenie.

**UJ11-23, odrzucony.** Poprawne: Vera na tylnym krześle (prawym), lewe krzesło puste, trzy krzesła i brak czwartego (usterka r1), pusty blat, drzwi korytarza zamknięte. Błąd: Vera patrzy prosto w kamerę, a ma patrzeć w prawo na Marka (negatyw „looking at camera"). Kadr prawie pełna sylwetka, nie „od kolan".

## Wnioski
Wycinek K1/K3 jako referencja kadru usunął dwa z trzech głównych błędów r1: dublowanie postaci w UJ11-12, -13, -14 i drugi garnek/czwarte krzesło w UJ11-15 i -23. Nadal zawodzą: nocne zbliżenia (UJ11-17 dublowanie, UJ11-21 obca ręka), kierunek spojrzenia (UJ11-23, UJ11-15) oraz zwężenie kadru (zbliżenia wychodzą jako plan średni z ostrym tłem). Odrzucone (UJ11-15, -17, -21, -23) mają wykorzystane 2 z 3 rund; r3 tylko po EVAL i w dalszym limicie 2,0 USD (zostało 1,533 USD). Sensowna droga dla -23 i -15: lokalna poprawa spojrzenia/dłoni; dla -17 i -21: węższy wycinek i referencja twarzy w kadrze zbliżenia.
