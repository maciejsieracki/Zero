# Raport retuszu UJ9-07 START r2 (lokalny, 0 USD)

Rola: Operator. Bez oceny własnej pracy.

## Co zrobiono
Z FC_SC8_r1 (Z ZASTRZEŻENIEM): w tle za Martą usunięto ramę drzwi ze szybami (x ok. 1567-1693, y ok. 380-553) i drugą roślinę (x ok. 1493-1550, y ok. 480-557). Zastąpiono je gładką, rozmytą ścianą: normalizowana konwolucja kolorów z sąsiedztwa (bez głowy osoby w tle, włosów Marty i biurka), ziarno dopasowane do otoczenia, miękka maska (sigma 4). Głowa osoby w tle chroniona eliptyczną maską.

## Pliki
- Wejście: wyniki/przejecie/UJ9-07_START_5.5_r2.png (SHA-256 44782f40...9652), nie nadpisane.
- Wynik: wyniki/przejecie/UJ9-07_START_5.5_r2_lokalny.png (SHA-256 w .meta.json) + .meta.json.
- Skrypt: retusz_UJ9-07.py (wzór: retusz_UJ9-09.py).

## Zmiany
- Pikseli zmienionych: 37 757 (z 3 686 400).
- bbox zmian: [1475, 365, 1709, 567].
- Poza maską 0 zmian (Marta, Tomek, pozostałe osoby, ekrany bez zmian).

## Oględziny (1:1 i powiększenie 3x)
- Rama, szyby i roślina nieobecne.
- Szwy i pozostałości (uczciwie): na ścianie widać łagodne ukośne przejście tonu (szarawo-liliowy po lewej, kremowy po prawej), wynik interpolacji między sąsiedztwem po obu stronach; w oryginale ściana jest równiej oświetlona. Bardzo słaby pionowy pas ok. x 1600 w powiększeniu 3x. Ziarno ścian zgrubnie zgodne, nieco gładsze niż otoczenie. Wokół głowy osoby w tle brak halo po korekcie maski, ale brzeg sylwetki w pasie y 528-556 jest miękki. Dolny brzeg maski (y ok. 556-567) leży tuż nad linią biurek; szwu nie zauważono.
- Nowe elementy nie dodane; kanon sali: brak szklanych drzwi w tym fragmencie.

## Kontrole
- macierz_zaleznosci.py check: DIFF RAZEM = 0.
- skan_zestawu.py: błędów 0 (polecenie (błąd) 0).
- Rejestr wydatków i licznik: bez dopisków.
