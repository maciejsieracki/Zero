# RAPORT prompt UJ8-28 START, runda 4 (ECHO-285), Operator 0 USD

Bez generowania, sieci i wydatków. Obejrzałem M10_mirrored.png, klatki UJ8-24, -27, -29 START oraz UJ8-28 r1–r3.

## Kanon pokoju (kuchnia)
- Ściany: ciepły musztardowo-żółty tynk, jasny gzyms.
- Podłoga: cała z miodowo-brązowego drewnianego parkietu; dywaniki. Płytki tylko wąskim pasem za zlewem.
- Okno z prawej: biała firanka po LEWEJ stronie okna ORAZ gruba ciemnobrązowa zasłona po PRAWEJ, na jednym drewnianym karniszu; za oknem kamienice.
- Meble: kuchenka elektryczna, ciemnoszary korpus, czarne spiralne palniki, garnek z pokrywką, czarny czajnik; bez okapu i szafek wiszących (nad kuchenką goła ściana z półką z deskami). Kremowa lodówka, zielone puste krzesełko, przejście bez drzwi (w głębi zamknięte drzwi), kredens z otwartymi półkami, biały zlew w drewnianej szafce, okrągły stół z trzema krzesłami.
- Klatki 24, 27, 29 START zgodne z bazą w tych punktach.

## Co nie zgadzało się w r1–r3
- r3: podłoga z beżowych płytek zamiast parkietu, brak brązowej zasłony (tylko koronkowa firanka), płytki za kuchenką, biała kuchenka, lodówka większa, kadr szerszy.
- r1: okap, szafki wiszące, kuchenka gazowa, stalowy czajnik, płytki.
- r2: szafki wiszące, brązowa zasłona ucięta przy krawędzi.
- Przyczyna: dotychczasowy wycinek (stół, przejście) ucinał zasłonę i prawie nie pokazywał podłogi.

## Referencje (5 obrazów, limit 10)
1. WYC_M10_stol_przejscie.png (istniejący; układ)
2. WYC_M10_okno_zaslony.png (NOWY; okno z obiema zasłonami, zlew)
3. WYC_M10_podloga_parkiet.png (NOWY; parkiet, dywanik, stół)
4. DABROWSKI_P2_41_glowny.jpg (Marek)
5. AGA_P2_mala_glowny.png (Aga)

Nowe wycinki: PIL, 16:9, bez skalowania, z meta, z bazy M10_mirrored.png, bez osób i kartek; dodane do wycinki_P0.py (CROPS), nic nie nadpisano. Klatek z Verą nie użyłem jako refów.

## Zmiany
- prompty_P0_sc7_sc8.py: refy M10_OKNO, M10_PODLOGA, pokój kit_28 (parkiet, firanka plus brązowa zasłona, kanon ECHO-229), przebudowany SHOT i Avoid tylko dla UJ8-28 START. 
- Prompt: 635 słów (limit 650), 5 obrazów, koszt rundy 0,075 USD.
- Odświeżone PROMPTY_P0 i ZLECENIA_P0 (--zapisz).
- Dry-run: błędy kompletności 0, zadania sieciowe 0; macierz DIFF RAZEM = 0; skan_zestawu: błąd 0.

## Dry-run rundy 4: KOD BLOKUJE
`--tylko UJ8-28_START` wypisuje: rundy=3/3 "STOP: wyczerpane 3/3 rund (ECHO-280)". Blokady:
1. zlecenia_seedream_G.py:60 `MAX_RUND = 3`; stan_p0 (linia ok. 1116) i powtórna kontrola w generuj (ok. 1275) odrzucają rundy >= 3.
2. liczniki_rund() bierze max(licznik, rejestr), bez zmniejszania.
Nie obchodziłem. Minimalna zmiana po Twojej decyzji: w zlecenia_seedream_G.py słownik wyjątków, np. `MAX_RUND_WYJATKI = {'UJ8-28_START': 6}  # ECHO-285`, używany w stan_p0 i generuj zamiast stałego 3 (reszta klatek nadal 3; licznik bez resetu; wynik ..._5.5_r4.png).
