# EVAL — UJ8-16 START, Seedream 5.0 Flash v1

**STATUS:** FAIL
**TEMAT:** KLATKI-sc7-sc8-SEEDREAM-PILOT
**GOAL:** sprawdzić, czy `UJ8-16_START_5.0-flash_v1.png` (2560×1440) spełnia FIX z STATUS_WERYFIKACJI:144 i nie psuje reszty względem GPT (`582565ae…`) i referencji (UJ8-10, M09, VERA_P2, MAREK_P2).

Metoda: odczyt pełnych obrazów, wycinki ×2–×6 po zmniejszeniu do HD 1920×1080 (Lanczos, skala ×3/4). Wycinki leżą w scratchpadzie, nie w repo.

## Ocena FIX
1. **Krzesła ok. 1,5 m od ściany z tablicą: NIESPEŁNIONY.** Układ jest praktycznie identyczny z GPT. Puste krzesło (HD x≈150–310, y≈650–1050) stoi tuż przy półce tablicy, ok. 0,2–0,3 m od niej. Krzesło Very (x≈330–520) jest ok. 0,5 m dalej. Żadne nie zostało odsunięte.
2. **Vera w płaskich butach: NIESPEŁNIONY.** Wycinek ×3 (x 460–660, y 850–980) pokazuje czarne czółenka z wyraźnym słupkowym obcasem ok. 2–3 cm. To ten sam but co w GPT, tylko ostrzejszy.
3. **Usta Marka ok. 40 px: NIESPEŁNIONY.** Szerokość od kącika do kącika wynosi ≈31–33 px HD (x≈1351–1383, y≈318), a w GPT ≈30 px. Do tego usta są **rozchylone**, z widoczną ciemną szczeliną. Na klatce START poza oknem mowy (mowa 1,30–4,53 s) usta mają być zamknięte (STATUS, zasada 5). To nowa wada, której GPT nie miał.

## Poza FIX
- Tożsamość postaci: Vera zgadza się z VERA_P2 (blond, granatowy sweter, grafitowe spodnie). Jest teraz ostra, co usuwa uwagę K-45 o odwróconej głębi. Marek zgadza się z GPT (koszula z kieszenią, podwinięte rękawy). Ma lekko zmarszczoną, „zbolałą” minę zamiast rzeczowej.
- Pomieszczenie i rekwizyty: dwa okna, tablica w stanie B, kreda biała i żółta na półce, stolik z lampką, drzwi (zawiasy po lewej, dźwignia po prawej), blat z lampką. Wszystko zgodne z GPT. Kompozycja 16:9 bez zmian.
- Artefakty: dłonie mają po 5 palców i są poprawne. Na kartkach są linie pseudotekstu bez liter. Nie ma halo, smug, dodatkowych osób ani logotypów.

## Wady
1. Krzesła nadal przy tablicy (G-09/K-09).
2. Obcasy Very (K-01).
3. Usta Marka ≈32 px.
4. NOWA: usta Marka otwarte na START (K-17).
5. Uwaga: zmieniona mimika Marka.

## Porównanie z GPT
**Porównywalny, z lekką regresją.** Model w praktyce przerysował obraz GPT 1:1, w nieco wyższej ostrości i z ostrą Verą. Nie wykonał żadnej z trzech poprawek, a do tego otworzył Markowi usta. Klatka nie nadaje się na kandydata do STATUS.

**Werdykt: FAIL.**
