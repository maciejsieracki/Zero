# EVAL — UJ9-01 START, Seedream 5.0 Flash v1

**STATUS:** FAIL
**TEMAT:** KLATKI-sc7-sc8-SEEDREAM-PILOT
**GOAL:** ocenić `UJ9-01_START_5.0-flash_v1.png` (2560×1440) wobec FIX z `ZLECENIA_sc7_sc8.json` (źródło: STATUS_WERYFIKACJI w. 72–74, FC GRAF-API-009 §3, §6) i obrazu GPT `E01_SC08_UJ9-01_start_v2.png`.
**Metoda:** wycinki własne ×3–×6 (PIL, autokontrast) w scratchpadzie, współrzędne HD ×4/3, mapa różnic po skalowaniu do HD.

## Ocena FIX
1. **Długopis w PRAWEJ ręce: NIESPEŁNIONY (BLOCK).** Poza jest identyczna jak w GPT. Głowa z profilu w lewo kadru, widać LEWE ucho (teraz pod słuchawką). Ramię z długopisem biegnie wzdłuż konturu pleców od strony kamery: bark ≈(1780, 905), łokieć ≈(1715, 1010), dłoń ≈(1665, 990) natywnie. To LEWA ręka (B-185). Prawe przedramię nie wychodzi zza tułowia.
2. **Przewód i smuga (HD 1095–1140 × 720–745, natywnie ≈1460–1520 × 960–993): SPEŁNIONY.** Smugi po telefonie brak, blat jest czysty. Przewód wychodzi zza lewego monitora ≈(1475, 958) i wpada w podstawę ≈(1515, 970), więc nie kończy się w powietrzu. Uwaga: kabel jest widoczny, a nie schowany za podstawą.
3. **Słuchawki, smartfon, mysz: NIESPEŁNIONY.** Nauszne słuchawki z mikrofonem są dodane. Smartfona i myszy na biurku Marty nie ma (wycinek blatu ×3). Telefon ≈(1940–2000, 920–975) stoi na biurku za Martą.

## Poza FIX
- **Tożsamość Marty** (wobec GPT, brak przyjętej referencji): kok, brązowe włosy, ciemna kurtka. Zgodna.
- **Pozostałe elementy:** Tomek sam, przed telebimem, twarzą w prawo. Mapa Polski zielona, szafa zamknięta. Puste stanowisko z telefonem na widełkach i odsuniętym krzesłem. Szklane drzwi zamknięte. Pierwszy plan jak w kanonie. Kadr 16:9 bez przesunięcia: telebim x≈385–1505 natywnie, w GPT ≈387–1507.
- **Zakres zmian:** cały kadr jest przerysowany (średnia różnica ≈9/255, równomierna, na krawędziach). To nie jest lokalna poprawka, ale układ się zgadza.

## Artefakty
Dłonie Marty i operatorów bez zniekształceń. Brak czytelnego tekstu, logo i halo. Nie ma dodatkowej postaci podobnej do Marty ani do Tomka. Brak śladów maski.

## Porównanie z GPT
Obraz jest **nieco lepszy, ale z tym samym blokującym błędem**. Plusy: znika B-234 (przewód i smuga), dochodzą słuchawki, rysunek jest ostrzejszy przy natywnych 2560 px. Minus: główny zarzut FC (ręka V-22) zostaje bez zmian. Model skopiował pozę z obrazu 1 i nie wykonał punktu 1.

## Wady
- W1 (BLOCK): długopis w LEWEJ ręce, V-22 / B-185.
- W2: brak smartfona i myszy (brief w. 138). Wymaga WAIT z powodem albo dorysowania.
- W3 (uwaga): kabel widoczny, a nie schowany za podstawą.
- W4 (proces, poza oceną pikseli): do paczki potrzebne są parametry przebiegu (model, seed, ustawienia).

**Werdykt:** FAIL. Nie wysyłać do STATUS jako kandydata. Kierunek: w promptcie opisać ramię wprost (np. „right arm on the far side of her body, partly hidden by the torso; left hand flat on the desk edge”) albo odwrócić profil głowy.
