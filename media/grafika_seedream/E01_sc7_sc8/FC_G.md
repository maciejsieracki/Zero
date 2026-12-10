# FC — KLATKI-sc7-sc8-SEEDREAM-G (stan d58efee)

**WERDYKT: PRZYJĘTA Z ZASTRZEŻENIEM**

## 1. GOAL
Zlecenie (5aedbea) bez zmian, a GOAL w raportach r1–r3 jest dosłowny. Limit słów (500, potem 550, potem 650) to stała spoza GOAL, więc GOAL nie zmienił się po cichu. Limit nie ma jednak źródła i podnoszono go do najdłuższego promptu pilota (645), dlatego jest ryzykiem (N5), a nie zabezpieczeniem. Prompt ma 17 z 19 klatek „od nowa”, z czego 7 jest gotowych, a 9 przekracza limit.

## 2. Rundy
ID się nie zmieniło, licznik 3/3 bez resetu. Zaliczenie 1841b9e do r3 jest uczciwe: zmieniły się tylko stała, testy i `limit_slow`/`za_dlugi`. Prompty pozostały te same.

## 3. Powtórzone (`unshare -rn`, 0 USD)
- `test_zlecenia_G.sh`: 43 × OK.
- Dry-run pilota: 645/549/529 słów, 0,177 USD, 0 żądań.
- Własny test: 62 obrazy w 17 żądaniach porównane po SHA ze wszystkimi obrazami repo, które mają kod klatki. Trafień: 0.
- K1 (brief w. 292) i K2 (w. 624) są w promptach dosłownie.
- ECHO-259 daje kod 2 także z `--ponow`, fałszywą flagą i zmienną środowiska.

Werdykty EVAL opierają się na artefaktach.

## 4. Uwagi
N3 jest zgodna ze zleceniem: referencja przenosi tożsamość i wygląd, a orkiestrator przyjął to świadomie. N4 jest kosmetyczna, N5 to ryzyko dla pilota. Kwalifikacja jest poprawna.

## 5. REJESTR
Wiersz 177 zgadza się ze stanem.

## 6. Granice
- Tylko `Bearer proxy-injected`, 0 odczytów env, brak identyfikatorów modeli asystenta.
- Pliki < 90 MB, bez usunięć, wszystko w katalogu tematu.
- DIFF RAZEM = 0, polecenie (błąd) 0.

## 7. Najsłabszy element (Z1)
Bramka ECHO-259 to sama stała, niezwiązana z inwentarzem. `INWENTARZ_REF_sc7_sc8.md` (w. 48–49) planuje nowe referencje P1 „Lab K1” (UJ8-02) i P2 „Lab K2” (UJ8-16). Pilot ma tylko M09 glowny. Samo przestawienie stałej uruchomi pilota bez wzorcowych pomieszczeń, wbrew ECHO-259. Żaden EVAL tego nie wykazał.

Z2 (kosm.): `widok_S` z G w. 305 jest pominięty, z udokumentowanym powodem.

## Pilot (UJ8-02, UJ8-16, UJ9-16, 0,177 USD)
**Warunkowo TAK.** UJ9-16 ma komplet przyjętych referencji. UJ8-02 i UJ8-16 ruszą dopiero po decyzji orkiestratora:
- (a) dołączyć przyjęte P1 i P2 i powtórzyć test GPT oraz EVAL tych żądań; albo
- (b) zapisać, że ECHO-259 nie wymaga P1 i P2 dla pilota.

Bramkę zdjąć osobnym commitem ze wskazaniem zatwierdzenia właściciela. Jedno wywołanie, bez `--ponow`. Rejestr: 0,271 + 0,177 ≤ 7 USD.
