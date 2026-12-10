# FC — REF-sc7-sc8-INWENTARZ (wytwór r2 a6db3a7, EVAL r2 93cdc52)

**WERDYKT: PRZYJĘTA Z ZASTRZEŻENIEM**

## Kontrole
1. **Zlecenie i GOAL:** plik ma jeden commit (9ec1eb5), więc GOAL się nie zmienił. TAK.
2. **ID i licznik:** to samo ID w r1 (ac0a5fc, EVAL dcc9bae) i r2. REJESTR w. 178 podaje „runda 2 z 3”, bez wyzerowania. TAK.
3. **Dowody (próba 8 przypisów):** wszystkie trafiają w treść odbioru: FCD2 w. 39, AGA_zatwierdzenie w. 5–8, OS6 w. 39, DEC w. 129, 510, 926, 1224–1231, FC_r3 w. 5 oraz `bramka_klatek.py` w. 22–34.
   - **Piksele S3:** w UJ7-05 v4 (1708×960, x≈400–610, y≈825–945) widać ciemny aparat, słuchawkę przy LEWYM boku i spiralny przewód. Zgodne z KS8 w. 401.
   - **Wideo sc. 2:** v2 ma 854×480 i 62,23 s. Klatka 37 s pokazuje stojącą Martę w grafitowej kurtce, z kokiem. Klatki 3, 20, 50 i 58 s pokazują zawsze ścianę z telebimem, więc tylnej ściany nie ma i P5 jest zasadne.
4. **PASS-WITH-NOTES:** niczego nie ukrywa. K1–K5 dotyczą precyzji opisu i przypisów, a nie GOAL ani granic.
   - **Korekta r1 jest słuszna:** UJ8-22, -25 v2 i -26 pokazują tylko stronę kuchenki. Stół, talerz i kredens są wyłącznie na `M10_glowny`.
5. **Plan P1–P6:** zgodny z ECHO-260.
   - M09 nie występuje we wcześniejszych scenach, a jego widoki E/N/W są nieprzyjęte.
   - Tylnej ściany PSE nie ma w sc. 2 ani w sc. 6.
   - Dyżurna pojawia się pierwszy raz (A03 „sc. 6” to film sc. 8).
   - Każde P ma przyjęte wejście. Koszt przeliczyłem według DEC w. 1660 (0,035 + 0,008 × liczba wejść): 1,104 / 0,741 / 0,612 USD. Zgadza się.
6. **Do właściciela:** S4, S5, DU-1, DYZURNA_30 i UJ9-04 dotyczą wyglądu albo inscenizacji. Sprawy techniczne (S1–S3, S6–S8, M10_mirrored) rozstrzygnął orkiestrator (DEC w. 1715–1723). Zgodne z ECHO-245.
7. **Granice:** brak sekretów i identyfikatorów modeli w wytworze i EVAL. Macierz: DIFF RAZEM = 0. Skan: polecenie (błąd) 0.

## Zastrzeżenia (do REF-INWENTARZ-KOSMETYKA, nie blokują GOAL)
- **Z1.** Kosmetyka K1–K5 z EVAL r2 jest wciąż otwarta.
- **Z2.** W r2 skrót „bramka” nie ma definicji w legendzie. W r1 była pełna ścieżka `media/E01_wspolne/bramka_klatek.py`. EVAL r2 tego nie wskazał.
- **Z3.** REJESTR w. 178 podaje „Q98–Q102 u właściciela”, ale te numery nie występują w DECYZJE ani w PRZEKAZANIE. Nie ma śladu, które Q odpowiada któremu punktowi §6.

## Najsłabszy element
Odbiór `M10_glowny`. Na nim opiera się 7 rekwizytów kuchni oznaczonych jako PRZYJĘTA, a jedynym zapisem jest wtrącenie „przyjętego M10_glowny” w DEC w. 1723. FCD2 w. 39 przyjmuje tylko `M10_mirrored`, a przyjęte klatki pokazują wyłącznie stronę kuchenki. Łańcuch dowodu jest formalnie zamknięty decyzją orkiestratora, ale nie ma osobnego zapisu odbioru tego pliku.
