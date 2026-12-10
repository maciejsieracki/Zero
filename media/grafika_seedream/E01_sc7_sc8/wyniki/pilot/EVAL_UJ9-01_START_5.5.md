# EVAL — UJ9-01 START, Seedream 5.5, v1 (pilot)

**STATUS:** FAIL
**TEMAT:** KLATKI-sc7-sc8-SEEDREAM-PILOT
**GOAL:** niezależna ocena `UJ9-01_START_5.5_v1.png` (SHA e699322a…, 2560×1440) wobec FIX z `ZLECENIA_sc7_sc8.json` (źródło: STATUS_WERYFIKACJI w. 72–74, FC GRAF-API-009 §3, §6) i obrazu GPT `E01_SC08_UJ9-01_start_v2.png`.
**Metoda:** własne wycinki ×2–×6 i zestawienia GPT|Seedream (Seedream przeskalowany ×3/4 do HD), autokontrast, mapa różnic |A−G| (scratchpad, poza repo).

## Ocena FIX
1. **Długopis w PRAWEJ ręce: NIESPEŁNIONY (BLOCK).** Poza Marty jest taka sama jak w GPT. Twarz z profilu w lewo kadru, widać lewe ucho (teraz z nausznikiem). Ramię z długopisem biegnie wzdłuż lewego konturu pleców, od strony kamery, z dłonią przy HD ≈1250/745. To LEWA ręka, czyli dokładnie ten sam zarzut co w FC 009 §3a. Prawego przedramienia zza tułowia nie ma.
2. **Przewód i smuga (x 1095–1140, y 720–745): SPEŁNIONY.** Smugi już nie ma, a blat ma jednolitą fakturę bez pasa starego tła. Przewód zza lewego monitora kończy się przy podstawie monitora, a nie w powietrzu. Uwaga: kabel nadal widać na blacie, nie jest ukryty.
3. **Słuchawki, smartfon, mysz: NIESPEŁNIONY częściowo.** Słuchawki z mikrofonem są poprawne. Smartfon leży na blacie na lewo od klawiatury (≈1080, 740 HD). Myszy nie widać, a raportu z wyjaśnieniem brak.

## Zmiany spoza FIX
- Kadr jest przerysowany w całości (średnia |Δ| 10,9, krawędzie przesunięte po całym obrazie), ale kompozycja 16:9, sala PSE, telebim, okna, drzwi, rozstawienie operatorów, roślina i szafa zostają zgodne z GPT i kanonem UJ7-01 v5. Szwów maski nie ma.
- Tożsamość Marty (kok, kolor włosów, czarna kurtka, profil) jest zgodna z GPT.
- **Regres:** operator w bieli na prawym pierwszym planie stracił długopis (w GPT pisze, HD ≈1450/690). Ta zmiana wykracza poza FIX („everything else stays”).
- Desk phone (ECHO-224) bez zmian.

## Artefakty
Dłoń Marty ma poprawne palce. Nie widać halo, tekstu, logotypów ani dodatkowych osób. Blat w strefie FIX 2 ma cieplejszy, beżowy odcień, ale bez widocznej krawędzi.

## Porównanie z GPT
Obraz jest **nieznacznie lepszy**: usunięto smugę i wiszący kabel, a słuchawki i smartfon są dodane. Główny zarzut blokujący, czyli ręka z długopisem, został jednak nietknięty. Model zachował pozę z obrazu wejściowego i zignorował polecenie 1. Pojawił się też drobny regres u operatora po prawej.

## Werdykt
**FAIL.** Wady:
1. Długopis nadal w LEWEJ ręce (V-22, B-185), to BLOCK.
2. Brak myszy i brak wyjaśnienia.
3. Operator po prawej bez długopisu (zmiana spoza FIX).
4. Kabel widoczny na blacie (uwaga).

Kierunek: polecenie 1 wymaga jawnej zmiany pozy, a nie samej redakcji. Na przykład: „left arm resting on desk edge, right forearm emerging from behind her torso on the far side, pen in right hand”. Warto też rozważyć referencję z prawą ręką.
