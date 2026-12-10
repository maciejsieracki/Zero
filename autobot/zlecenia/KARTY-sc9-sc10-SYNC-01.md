# KARTY-sc9-sc10-SYNC-01: karty sc9 i sc10 zgrane z przyjętym audio (BG-02)

## Wyzwalacz
Właściciel, 2026-12-10, poprosił o sprawdzenie, czy sc9 i sc10 są przygotowane tak samo jak sc7–8. Inwentarz orkiestratora pokazał, że BG-02 ma NIE:
- karta sc10 (P3) jest zgrana z audio v3, a przyjęte jest v4;
- UJ11-30 i UJ11-38 mają „ON HOLD, okno do aktualizacji”;
- karta sc9 nie ma nazwy i sha256 audio, a wiersz 39 jest nieaktualny po ECHO-230.

## GOAL
Karty `KARTY_UJEC_P3.md` (sc10) i `KARTY_UJEC_scena8.md` (sc9) wskazują nazwę i sha256 przyjętego audio. Wszystkie okna ust i czasy w karcie sc10 zgadzają się z `OKNA_UST_sc10_v4.md` i osią `E01_SCENA10_dialog_os_v4.json`. Żadne okno nie ma ON HOLD z powodu audio.

## Allowlista
- `docs/produkcja/wideo/KARTY_UJEC_P3.md`: tylko okna ust, czasy, nagłówek audio, odsyłacz P3-D11 przy UJ11-08a/08b (uwaga U1).
- `docs/produkcja/wideo/KARTY_UJEC_scena8.md`: nagłówek audio z sha256, wiersz 39 według ECHO-230.
- `docs/produkcja/wideo/RAPORT_KARTY_sc9_sc10_SYNC_01_r*.md`.

**Poza zakresem:**
- inscenizacja kuchni A0.6: ocena FC to osobny krok, robi ją FC tego tematu;
- decyzje Q47–Q85;
- warianty `_DOMYSLNY`;
- briefy grafiki.

## Kryterium końca (PRAWDA/FAŁSZ)
1. Każde okno ust w karcie sc10 jest równe wartości z `OKNA_UST_sc10_v4.md`, z tolerancją 1 klatki przy 24 kl./s. Sprawdza to skrypt.
2. W karcie sc10 jest 0 wystąpień „ON HOLD” z powodu okna audio.
3. Obie karty podają nazwę pliku audio i jego sha256, zgodne z `sha256sum`.
4. Zmiany wyłącznie w allowliście. Każda zmieniona wartość ma ślad z poprzednią wartością.
5. Macierz DIFF 0, skan 0.

## Reguła przeciw samooszukiwaniu
- Wartości bierze się z pliku osi i z `OKNA_UST_sc10_v4.md`, nie z FC.
- Nie przepisuje się okien z karty v3 z przesunięciem „na oko”.
- Nie zdejmuje się ON HOLD z powodów innych niż audio, na przykład gabinetu BV.

## Procedura naprawcza
- Evaluator wskazuje rozbieżne ujęcia.
- Poprawka obejmuje tylko te ujęcia, pod tym samym ID.
- Przed rundą 4 nota orkiestratora.
