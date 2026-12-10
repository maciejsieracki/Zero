# FC — KLATKI-sc7-sc8-SEEDREAM-G (stan d58efee)

**WERDYKT: PRZYJĘTA Z ZASTRZEŻENIEM**

## 1. GOAL
Zlecenie (5aedbea) nie zmieniło się w historii, a GOAL w RAPORT_G_r1–r3 jest dosłowny. Limit słów (500, potem 550, potem 650) to stała techniczna spoza GOAL, więc GOAL nie zmienił się po cichu. Limit nie ma jednak źródła i był podnoszony do najdłuższego promptu pilota (645 słów). Nie jest więc zabezpieczeniem, tylko ryzykiem (N5). Prompt ma 17 z 19 klatek „od nowa” (UJ8-03 blokada, UJ8-23 KONIEC); gotowych jest 7, a 9 przekracza limit.

## 2. ID i rundy
ID było takie samo, licznik doszedł do 3/3 bez resetu. Zaliczenie 1841b9e do r3 jest uczciwe: zmieniła się stała, testy, a w JSON tylko `limit_slow` i `za_dlugi`. Prompty się nie zmieniły (sprawdził to EVAL r3, ja potwierdzam testem K1/K2).

## 3. Powtórzone (`unshare -rn`, 0 USD)
- `test_zlecenia_G.sh`: 43 × OK.
- Dry-run pilota: 645/549/529 słów, 0,177 USD, 0 żądań.
- Własny test GPT: 62 obrazy w 17 żądaniach porównane po SHA ze wszystkimi obrazami w repo, które mają w nazwie kod klatki. Trafień: 0.
- K1 (brief w. 292) i K2 (w. 624) są dosłownie w promptach. Słowa „lowered” nie ma, zgodnie z G w. 305.
- Bramka ECHO-259 daje kod 2 bez flag oraz z `--ponow`, fałszywą flagą i zmienną środowiska.

Werdykty EVAL zgadzają się z artefaktami.

## 4. Uwagi EVAL
N3 (rysy twarzy i strój w referencji) jest zgodna ze zleceniem, ponieważ referencja przenosi tożsamość i wygląd. Orkiestrator przyjął ją świadomie, więc nie ukrywa uwagi o GOAL. N4 jest kosmetyczna. N5 to otwarte ryzyko, które sprawdzi pilot. Zakwalifikowano je poprawnie.

## 5. REJESTR
Wiersz 177 zgadza się ze stanem („FC w toku”).

## 6. Granice
- Tylko `Bearer proxy-injected`, bez sekretów i bez odczytów env.
- Brak identyfikatorów modeli asystenta. Pliki < 90 MB (`M10_mirrored.png`: 3,6 MB).
- Bez usunięć, wszystko w katalogu tematu (README tylko dopisany).
- DIFF RAZEM = 0, polecenie (błąd) 0.

## 7. Najsłabszy element (zastrzeżenie Z1)
Bramka ECHO-259 to sama stała `ECHO_259_KOMPLET_REFERENCJI`, niezwiązana z inwentarzem referencji. Inwentarz (`media/referencje/INWENTARZ_REF_sc7_sc8.md` w. 48–49) planuje nowe referencje P1 „Lab K1” dla UJ8-02 i P2 „Lab K2” dla UJ8-16. Pilot tych klatek ma tylko M09 glowny. Samo przestawienie stałej uruchomiłoby pilota bez wzorcowych pomieszczeń, czego zakazuje ECHO-259. Tego nie wykazał żaden EVAL.

Z2 (kosm.): G w. 305 wymienia `widok_S` (skrzydło drzwi). Skrypt pomija go z udokumentowanym powodem (opis słowami).

## Płatny pilot (UJ8-02, UJ8-16, UJ9-16, 0,177 USD)
**Ruszy warunkowo.** UJ9-16 ma komplet przyjętych referencji. UJ8-02 i UJ8-16 mogą ruszyć dopiero wtedy, gdy orkiestrator rozstrzygnie P1 i P2:
- (a) dołączyć przyjęte P1 i P2 jako referencje „look only” i powtórzyć test GPT oraz EVAL tych żądań; albo
- (b) zapisać decyzję, że ECHO-259 nie wymaga P1 i P2 dla pilota.

Bramkę zdjąć osobnym commitem, który wskaże zatwierdzenie właściciela (ECHO-245). Jedno wywołanie, bez `--ponow`. Rejestr: 0,271 + 0,177 ≤ 7 USD.
