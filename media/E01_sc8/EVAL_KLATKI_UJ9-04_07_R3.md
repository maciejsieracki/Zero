# EVAL klatek UJ9-04 i UJ9-07, runda 3/3 (niezależny Evaluator, 0 USD, niezatwierdzone do FC)

Kolejność: karta i referencja UJ9-03 KONIEC r2, obrazy, hash, jasność x3, dopiero potem raport operatora.
SHA-256: UJ9-04 r3 6742bef0…2db23; UJ9-07 r3 74cf60ae…b476; UJ9-03 r2 1793247e…ccfe (zgodne z raportem operatora).

## UJ9-04: FAIL
Wady: (1) telefon stoi na osobnym, niskim stoliku z własnym stopniem krawędzi, przed biurkiem z klawiaturą; w planie ogólnym telefon leży przy lewym końcu jednego, ciągłego blatu. Widz zobaczy inny układ mebli (liczy się wg p. 4). (2) Monitory i klawiatura są teraz za stolikiem, nie po prawej od telefonu.
Dobre: Marta rozpoznawalna, strój i upięcie włosów zgodne, dłoń nad słuchawką anatomicznie poprawna, światło i telebim zgodne z planem. Kadr bliższy niż plan, to kosmetyka.
Retusz lokalny: niewykonalny. Usunięcie stolika wymaga dorysowania lewego końca blatu pod dłonią i ciałem Marty (ok. 800 x 350 px, bez źródła w tej klatce); skala planu ogólnego uniemożliwia kompozyt z UJ9-03, a retusz postaci jest zakazany (BG-003). Skutek: mglisty prostokąt lub nowy mebel (BG-509).
Opcje: A) płatna runda 4 (decyzja właściciela, licznik 3/3 nie jest zerowany); B) przyjąć wariant najlepszy ciągłością bez nowej generacji. Rekomendacja: A, z jedną zmianą cechy (telefon na lewym końcu blatu).
Zależne: 05, 06, 10 nie pokazują stolika; po nowej wersji 04 sprawdzić 05 i 10 (biurko z telefonem w tle).

## UJ9-07: PWN warunkowe (tylko po retuszu napisu)
Wady: pseudo-napis „Polanned” na telebimie (BG-507); w ECHO-339 napis jest osobną warstwą, więc musi zniknąć z obrazu. Uwagi kosmetyczne: bliższy kadr niż plan, jasna szyba przy lewej krawędzi.
Dobre: telefon przy lewym końcu długiego, ciągłego blatu z klawiaturą i monitorami (ciągłość z UJ9-03 zachowana, w przeciwieństwie do r2); Marta, poza, strój, światło, ludzie w tle zgodni; anatomia dłoni i przewodu w porządku.
Retusz lokalny: wykonalny. Napis leży na rozmytej mapie (głębia ostrości), ok. 200 x 55 px. Próba w skrypcie roboczym (bez zapisu do repo): maska z kontrastu plus inpainting; 0 pikseli zmienionych poza maską, ale przy pierwszej masce został duch liter. Wymaga szerszej maski i wypełnienia z sąsiedniej tekstury mapy, kontrola x3 oraz .meta.json. Nie przecina twarzy ani dłoni. Jedna linia węzłów sieci przy literze „d” do odtworzenia.
Płatna runda: zbędna.
Zależne: 05, 06 i 10 bez zmian; 07 jest klatką końcową dla montażu, więc po retuszu sprawdzić zgodność z 05.
