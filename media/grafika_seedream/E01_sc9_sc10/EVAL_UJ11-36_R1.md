# EVAL UJ11-36 START r1 (5.5, runda 1/3 po FAIL pilota flash_v1)

**Werdykt (A): FAIL wobec karty (liczba osób). Tożsamości i pokój dobre.**
Wady: (1) dwie osoby, karta wymaga Agi samej; (2) Vera przy kamerze, wzorzec S2-I; (3) wzorce PWN: ściany i podłoga szarzejsze niż BV4, pusta ramka, półka zasłonięta.
Zalecenie: kadr z r1 (0 USD), a gdy zbyt miękki, runda 2 na 5.5 z samą Agą.

Kolejność: karta, referencje (VERA_P3_49_glowny, 3_4_prawo, AGA_P3_19_3_4_lewo, BV4 r2), obraz z powiększeniami (twarze, dłonie, krzesło, drzwi), hash, dopiero potem raport. SHA 62c82268…23ac zgodne z meta.

## Obraz
- Aga siedzi: twarz, bob, szary sweter, dżinsy, tenisówki zgodne z referencją. Dłonie na kolanach, palce poprawne, jedno krzesło.
- Stojąca blondynka (kok, siwizna, czarny żakiet, kremowa bluzka) to Vera, zgodna z referencją. Dwie różne kobiety: błąd pilota (dwie Agi) usunięty.
- Drzwi, krzesło, biurko, pudło A, pudło B, walizka, włącznik jak w BV4. Wady: ramka bez zdjęcia, tło szare zamiast kremowego, podłoga chłodniejsza, żółte plamki przy krześle. Pomijalne (PWN).
- Skala, kadr szeroki, spojrzenia: pomijalne (ECHO-290/291).

## (B) Obsada kadru wg karty
Źródło: `docs/produkcja/wideo/KARTY_UJEC_P3.md`.
- Sek. 0, l. 270-271: zbliżenia „postać SAMA w kadrze; rozmówca poza kadrem”; „UJ11-28 … Aga sama w drzwiach … (Very nie ma w kadrze)”, uzasadnienie S2-I.
- UJ11-28, l. 667-668: „Very NIE ma w kadrze, bez ramienia na pierwszym planie”.
- UJ11-32, l. 705: „plan średni Very przy biurku … Sama.” Agi w kadrze nie ma.
- UJ11-36, l. 744: „zbliżenie Agi siedzącej (od piersi) … (matka stoi); sama.” „Matka stoi” to cel spojrzenia.

Rozbieżność jest między kartą a planem `docs/produkcja/ujecia/UJ11_blok_p3.md` (l. 174: „Vera L, pakuje”; l. 178: „Aga nieostro P-kadru”; l. 182: „Vera L-kadru nieostro”). Karta sek. 0 jawnie zastępuje plan. Sprzeczności wewnątrz karty nie ma.

Wniosek: operator ma rację. Poprzedni Evaluator oparł się na planie, nie na karcie. EVAL_A (UJ11-28 FAIL „brak Very”) i uwaga o Adze w UJ11-32 są błędne wobec karty. EVAL_B dla UJ11-36 trafnie wskazał dwie Agi, ale zalecenie „Vera w kadrze” było błędne. Do korekty przez FC. Operator w raporcie słusznie zgłosił odstępstwo od karty. Zmiana karty wymaga decyzji właściciela (BG-527), nie operatora.

## Zalecenie
Retusz usunięcia Very jest wykluczony (duża postać pierwszoplanowa, odtwarzanie regału, BG-003). Wariant kadru (jak UJ11-23): wycięcie x ok. 600-2500 z Agą od piersi, 0 USD, do oceny. Jeśli rozdzielczość zbyt miękka: runda 2 na 5.5, prompt bez Very i bez jej referencji, „exactly ONE person”, matka poza kadrem.
