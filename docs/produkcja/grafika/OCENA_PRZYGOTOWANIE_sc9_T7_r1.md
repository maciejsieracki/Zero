# Ocena PRZYGOTOWANIE-sc9-T7 — runda 1 (commit 1e03bfe)

Evaluator niezależny (adwokat diabła), 2026-12-09. Wszystko sprawdzone od nowa, bez opierania się na raporcie Operatora.

**Werdykt: PASS-WITH-NOTES**

## Co sprawdziłem

1. **Diff i allowlista: OK.** Zmieniło się 7 plików, wszystkie z allowlisty. Obie kopie w `_kopie_przed_PRZYGOTOWANIE-sc9-T7/` są bajt w bajt równe `1e03bfe~1` (`cmp`). W kartach diff tylko dodaje wiersze (A0.3), żaden nie został usunięty. Akcja i dialog bez zmian.
2. **Scenariusz i ID: OK.** SCENA 9 zaczyna się w L1414, T−7 w L1445. Długości pasków policzone: 65, 66, 31 i 118 znaków. Wyrywkowo sprawdziłem B-160, B-183, B-184, B-113, B-004, B-012 oraz K-17, K-25, K-26, K-27, K-35 i G-08, G-14. Wszystkie ID istnieją i pasują treścią. Q-07 A („bez maseczek”) pochodzi z `UJ10_wstawka_t7.md` L368.
3. **Liczba ujęć i promptów: OK.** Karty mają 12 + 7 = 19 ujęć. Brief ma 19 promptów klatki startowej, 1 klatkę końcową i 5 obrazów bazowych. ID się zgadzają. Wyrywkowo porównałem z kartą bloki UJ13-01, -05, -06, -10 (start i koniec), -12 oraz UJ10-04 i -07. Postać, strój, strony kadru, ręka, stan rekwizytów i drzwi są zgodne z kartą. Niczego nie dopisano od siebie. STYL służy tylko jako wzór stylu, prompty używają „whole frame” i ogólnego „bowing”. Scena nie ma powitań, więc to wystarcza.
4. **Ścieżki i URL: OK.** Wszystkie 15 plików z pól „Dołącz” istnieje. Instrukcja ma 44 URL raw. 10 losowych zwraca HTTP 200, a wszystkie istnieją lokalnie. Instrukcja ma tabelę postaci z głównym zdjęciem i ostrzeżeniami (VERA_P1–P4, AGA_P3_19). Wskazuje też INSTRUKCJA_WERYFIKACJI_ZDJEC, folder wyników i REJESTR_UWAG_WIDEO_DO_KLATEK.
5. **Twierdzenia, które sprawdziłem obrazem:**
   - `M17…widok_S` obejrzany. Na pierwszym planie jest rama okna z klamką, szyba i parapet, a regał stoi za szybą. Twierdzenie prawdziwe.
   - Wyciąłem klatki z filmu sc. 2 (`ffmpeg`). Na 47 s telefon w dłoni Karoliny ma jasnoniebieski tył, prawda. Na 40 s telefon leży na murku z ciemnym ekranem, a jego rama jest różowo-miedziana.
6. **Sekrety i identyfikatory: OK.** Nowa treść nie zawiera sekretów, ścieżek bezwzględnych ani identyfikatorów modeli.

## Uwagi (do poprawy w r2)

- **N1 (ważna, powtórka U1 z oceny sc7–8 r1).** Brief w sek. 6 twierdzi, że „lista zależności jest ta sama w kartach (A0.3), w analizie (sek. 6) i w nagłówkach bloków”. To nieprawda:
  - Nagłówki oznaczają tylko D-S9-1 i D-T7-7.
  - Bloki zależne od D-S9-2 (B1, B2, UJ13-01, -06, -10, -11) i od D-S9-3 (B1, B2, UJ13-01, -04, -05, -06, -10) nie mają w nagłówku dopisku „ZALEŻNE OD”.
  - A0.3 karty T−7 wymienia tylko D-T7-7.
  - W analizie D-T7-3 i D-T7-4 nie obejmują BT1, BT2 i BT3, a w briefie obejmują.

  Trzeba ujednolicić te listy i dopisać oznaczenia w nagłówkach albo poprawić zdanie w sek. 6.
- **N2.** Krok 5 instrukcji dla czatu powinien wymienić także bloki zależne od D-S9-2 i D-S9-3.
- **N3.** W D-T7-7 i w promptach UJ10-06/-07 warto podać kolor ramy telefonu: na 40 s filmu sc. 2 jest różowo-miedziana, a „thin bezel” zostawia go generatorowi.
- **N4 (stara sprawa, nie z tego commitu).** W kartach są ścieżki `/tmp/claude-0/plansze/...`: `KARTY_UJEC_scena8.md` L8 i `KARTY_UJEC_wstawka_T7.md` L11. Można je usunąć przy następnej zmianie.
- **N5.** Folder `media/grafika_wyniki/E01_sc9_T7/` jeszcze nie istnieje. Link w instrukcji prowadzi do folderu nadrzędnego, co jest poprawne. Wystarczy to zaznaczyć w briefie sek. 7.
