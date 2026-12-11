# RAPORT retusz UJ9-07 r3: napis z telebimu (po operatorze, niezatwierdzone)

**Wynik:** pseudo-napis „Polanned” usunięty lokalnie, 0 USD, bez generacji. Nowy plik `UJ9-07_START_5.5_r3_lokalny.png` + `.meta.json` (katalog `wyniki/przejecie/`), podgląd `PODGLAD_UJ9-07_START_r3_lokalny.png`. Plik r3 nietknięty. Moja ocena nie zastępuje Evaluatora.

**Hash:** wejście `74cf60ae…b476` (zgodne z EVAL), wyjście `de2cc4e1…` (pełne w meta).

**Metoda** (skrypt `retusz_UJ9-07_r3.py`): maska z ciemnych pikseli napisu, poszerzona o 13 px, gładki obrys (bbox 813,254–1026,321; 10789 px). Tło z sąsiedztwa (normalizowana konwolucja), ziarno z otoczenia, krawędź miękka tylko wewnątrz maski. Odtworzone: szew paneli telebimu (pion) oraz dwie linie węzłów sieci, w tym ta przy literze „d”, wzdłuż polilinii. Nic nie dorysowano, bez tekstu (ECHO-339).

**Kontrole:**
- Zmienione piksele: 10205, **poza maską 0** (sprawdzone skryptem i niezależnie porównaniem obrazów); reszta kadru, Marta, dłoń bez zmian.
- Jasność ×3 (kontrast wzmocniony trzykrotnie): brak ducha liter, brak szwu i mglistego prostokąta; zmiana na krawędzi maski średnio 1,4 poziomu; jasność wnętrza 209 wobec 208 w otoczeniu; ziarno zbliżone (×3: 7,9 wobec 9,2). Lekko jaśniejszy fioletowawy placek przy dawnym „n” (kosmetyka).
- Zależna UJ9-05 (r1): ten sam telebim, ta sama mapa i sieć, w 05 bez napisu; po retuszu 07 jest z nią zgodna. UJ9-06 i 10 bez zmian wg EVAL.

**Stan:** ODBIORY w bramce klatek nie ruszone; r3 nadal bez odbioru, wymaga Evaluatora i FC. Pozostaje UJ9-04 (FAIL, decyzja właściciela o rundzie 4).
