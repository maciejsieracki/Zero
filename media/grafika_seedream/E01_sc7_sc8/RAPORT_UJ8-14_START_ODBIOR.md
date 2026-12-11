# RAPORT UJ8-14 START: odbiór procesowy

**Wynik: PRAWDA (braki nazwane z wariantami). Klatka NIE jest odebrana.**

## Stan
- Obraz dobry. Drzwi po wschodniej (lewej) stronie K4 to kanon (DECYZJE 17309b6), G-08 TRUE bez warunku (FC P02 r2). Kosmetyka jest pomijalna (WYBORY_TRWALE, Zasady oceny klatek).
- W repo jest plik HD 1920x1080, 2125553 B, SHA-256 `515c31f2…5e89`. Policzyłem go sam, zgadza się z SHA256SUMS i raportem.

## Czego brakuje
1. Plik natywny RGB 1672x941 (R8), deklarowany SHA `73fa5438…5063`.
2. Maski poprawek ściany (suma masek, deklarowany SHA `b73fd702…c20f`).
Źródło: ECHO-215 pkt 1–2 oraz K-52 (SHA każdego pliku binarnego paczki). Pliki są tylko opisane w raporcie klatki, nie leżą w Git.

## Co sprawdziłem lokalnie
- Zmniejszenie HD do 1672x941 czterema filtrami nie daje deklarowanego SHA. Rekonstrukcja nie jest oryginałem i nie dowodzi lokalności łaty, więc jej nie zapisałem jako natywnego (byłoby to samooszukiwanie).
- Zapisałem stan: `E01_SC07_UJ8-14_start_odbior_stan.meta.json` (SHA HD, lista braków).
- Wpisu do ODBIORY ani STATUS nie dodaję: wymaga FC PASS, a go nie ma.

## Warianty
- **A, 0 USD:** wykonawca grafik dokłada do Git swoje pliki: natywny i maski. Sprawdzam SHA i zgodność Lanczos(natywny) z HD, potem FC wystawia odbiór. Zalecany.
- **B, 0 USD, decyzja orkiestratora:** wyjątek od K-52, przyjęcie samego HD z zastrzeżeniem braku natywnego. Bez ochrony lokalności łaty w Wideo, więc ryzyko procesowe.
- **C, płatne (ok. 0,11 USD na klatkę: 3,779 USD na 35 klatek sc. 7, REJESTR_TEMATOW):** nowa generacja z natywnym i maską. Zmienia obraz, który jest dobry. Odradzam.

DEPLOY/PUSH: tylko push własnych plików.
