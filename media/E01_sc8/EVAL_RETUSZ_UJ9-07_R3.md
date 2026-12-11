# EVAL retusz UJ9-07 START r3 (lokalny)

**Werdykt: PWN.** Wady kosmetyczne: (a) jasna, rozmyta plama pod węzłem sieci (dawne „n”, lewa część łatki); (b) załamanie linii sieci kątem w punkcie z jasnym węzłem, lekko sztuczne; (c) łatka gładsza niż otoczenie, widoczna dopiero przy dużym zbliżeniu i wzmocnionym kontraście. Bez wad blokujących; płatna runda zbędna.

Kolejność: karta, obraz, hash, raport.

**Weryfikacja (własny skrypt):**
- SHA wejścia i wyjścia zgodne z .meta.json (74cf60ae…, de2cc4e1…); oba 2560x1440.
- (1) Zmienione 10205 px, wszystkie w bbox 813-1026 x 255-320; poza maską 0 (zgodnie z meta).
- (2) Napis „Polanned”: jasność x3 i x5 saturuje obraz, więc sprawdziłem też wzmocnienie kontrastu x3 i x5 wokół średniej. Brak liter, ghostingu i krawędzi po napisie.
- (3) Telebim: pionowy szew paneli ciągły, linie sieci i węzły spójne, brak mglistego prostokąta; placek opisany w (a).
- (4) Zgodność z UJ9-05 i UJ9-03_KONIEC r2: jasne biurko, czarny telefon ze sprężynowym przewodem, zielony wyświetlacz, układ sali, mapa i światło takie same.
- (5) Marta, poza, strój i reszta kadru: identyczne bajt w bajt poza maską.
- (6) ECHO-339: brak jakiegokolwiek nowego tekstu na telebimie. Czytelny napis pozostaje osobną warstwą.

**Zalecenie:** przyjąć klatkę jako bazę. Nie ponawiać retuszu (BG-016, limit 2 RL). Wymagany FC innego agenta (ECHO-314). Ocena bez kotwiczenia raportem operatora.
