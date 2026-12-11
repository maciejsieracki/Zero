# EVAL UJ11-36 KADR_V1 (wycięcie lokalne z r1, 0 USD)

**Werdykt: PWN.** Bez rundy 2. Wady istotne: brak. Uwagi kosmetyczne: miękkość po skalowaniu, plamy na ścianie, wąski pas w rogu.

Kolejność: karta (l. 270-271, 744), referencje (AGA_P3_19_glowny, 3_4_lewo), baza BV4 v5, obraz (cały, twarz, włosy, krawędź, jasność x3), hash, dopiero raport operatora.

## Weryfikacja
SHA źródła 62c82268…23ac i wyniku 204d5b2c…8d zgodne z meta (przeliczone). Skrypt: box 1070-1970 x 480-986, Lanczos, UnsharpMask 1,0/30/3; zgodny z meta.

## Wymogi karty
- Postać sama: TAK. Oglądałem źródło: Vera kończy się ok. x 545, wycięcie od 1070; w kadrze brak jej ręki, rękawa, włosów.
- Jedna osoba, jedno krzesło, matka poza kadrem: TAK.
- Spojrzenie w lewo-w górę, 3/4, od piersi: TAK (dłonie poza kadrem, pomijalne, ECHO-290/291).

## Obraz
Tożsamość Agi zgodna z referencją (bob, oczy, szary sweter). Pokój: biurko, pudło z książkami, krzesło, listwa, parkiet jak w BV4. Wąski szary pas przy prawej krawędzi to narożnik pokoju (ściana z drzwiami w cieniu, cienka linia styku), nie artefakt ani osoba. Ściana ma plamy (kropki) odziedziczone z r1, kosmetyka.

## Miękkość (2,84x)
Widoczna w powiększeniu 1:1 (włosy, kontury), brak halo, szwów i schodków; styl ilustracyjny ją maskuje. Dla wideo 854x480 skala wynosi ok. 0,33x względem 2560x1440, więc miękkość znika po downsamplingu; klatka nadaje się na START (ECHO-300).

## Zalecenie
Przyjąć do FC jako START UJ11-36. Runda 2 zbędna.
