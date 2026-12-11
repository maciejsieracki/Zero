# RAPORT RETUSZ UJ8-19 START r2 (Operator 0 USD)

## Cel
Usunięcie drzwi z lewej krawędzi (EVAL_UJ8-19_START_r2.md, jedyna poprawka): brązowe skrzydło z ościeżnicą i klamką, x 0-115 px.

## Wynik
- Nowy plik: wyniki/przejecie/UJ8-19_START_5.5_r2_lokalny.png (+ .meta.json). Źródło r2 nietknięte.
- Skrypt powtarzalny: retusz_UJ8-19.py (python3 -I retusz_UJ8-19.py; nie nadpisuje istniejącego wyniku).
- Koszt: 0 USD, bez sieci, bez zmian w promptach, zleceniach, rejestrze wydatków i liczniku rund.

## Metoda
Kamera w UJ8-19 r2 i UJ8-01 r3_lokalny jest praktycznie ta sama (lampa, narożnik, listwa w tych samych miejscach), więc wycinek lewej ściany wklejono 1:1, bez skalowania i przesunięcia. Pas x 0-128 / y 0-1000 ma maskę pełną, z miękkim spadkiem do x 168 i y 1030 (smoothstep). Dopasowanie jasności i koloru: korekta niskoczęstotliwościowa (stosunek, wygładzony) liczona na sąsiednim pasie x 150-260, gdzie ściana jest w obu obrazach ta sama. Lampa, stół, listwa z gniazdem i kartki są poza maską.

## Weryfikacja
- Pikseli zmienionych: 163 184 (bbox x 0-166, y 0-1028).
- Poza maską różnica względem r2: 0 pikseli (sprawdzone asercją w skrypcie).
- SHA-256 wejścia (r2): b9a98549fa5e670e5a05c361d790e9a43ed12b1ffb435fbff89ff5009510774a
- SHA-256 dawcy (UJ8-01 r3_lokalny): fe73d2a4409c5471b37aeddc0f502272c7ec6a4401cf06d98439607ac7919a72
- SHA-256 wyniku: eddd281abe5ce8c2f90d1c0aa486e06428abf5c978d8254e207a0db7a574123a
- Oględziny (pełny kadr lewego pasa i powiększenie 3x dołu): brak drzwi, ościeżnicy i klamki; ściana ciągła z gradientem światła lampy; szew pionowy i poziomy niewidoczny; dolna granica nad listwą/gniazdem bez artefaktu.

## Ocena szwu
Niewidoczny. Pozostaje drobna różnica ziarna plam na ścianie między pasem a resztą (naturalna dla tej ściany), nie do odróżnienia w skali kadru.

## Kontrole repo
macierz_zaleznosci check: DIFF RAZEM = 0. skan_zestawu: błąd 0.

## Uwaga dla Evaluatora
Do przeglądu: czy akceptacja tego pliku zastępuje r2 w zestawie (decyzja Final Control).
