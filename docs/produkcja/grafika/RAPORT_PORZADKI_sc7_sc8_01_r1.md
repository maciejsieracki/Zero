# RAPORT — PORZADKI-sc7-sc8-01, runda 1 (Operator)

- Zlecenie: `autobot/zlecenia/PORZADKI-sc7-sc8-01.md`. Gałąź `claude/friendly-franklin-mn4e88`. Data: 2026-12-10.
- Licznik rund: 1.
- Nie zmieniono: promptów bloków, nagłówków/statusów klatek w briefie, pól „Dołącz”, obrazów, `autobot/DECYZJE.md`, starego `INSTRUKCJA_DLA_CZATU_sc7_sc8_poprawki.md`, ZIP i INDEKS.txt.

## Poz. 1 — KARTY_UJEC_P2.md, baza kuchni = `M10_mirrored.png`

Zmienione 3 wiersze z `glowny_lustro` (pełny grep `lustr|poszerz|B2` w pliku, nie tylko dwa wskazane miejsca):

| Wiersz | Było | Jest |
|---|---|---|
| 182 (opis kuchni M10) | „ODBITY W LUSTRZE (`…glowny_lustro`, sek. 5)” | „ODBITY W LUSTRZE — jedyna baza kuchni: `M10_mirrored.png` (paczka poprawek 01 §0.6, ECHO-239; B2 ZASTĄPIONY)” + ślad |
| 192 (stanowisko KA, ten sam opis kuchni) | „KA — plan ogólny jak `glowny_lustro`” | „jak `M10_mirrored.png`” + ślad |
| 427 (UJ8-20, Kadr) | „(`M10…glowny_lustro`, poszerzony — sek. 5)” | „(baza kuchni `M10_mirrored.png` wg paczki poprawek 01 §0.6, kamera jak KA)” + ślad |

Opis wyglądu kuchni bez zmian. Wiersz 192 to trzecie wystąpienie, w tym samym akapicie opisu kuchni; zmieniony, żeby nie zostawić tej samej niespójności.

**Uwaga z pierwszej części r1:** sek. 5 pkt 3 karty zgłosiłem jako sprawę poza zakresem. Orkiestrator włączył ją do zakresu jako poz. 1b (nota DECYZJE 8bdf113).

## Poz. 1b — KARTY_UJEC_P2.md, sek. 5 pkt 3 (dopisane w r1 po nocie 8bdf113)

- Było (w. 540–541): „odbicie lustrzane `M10…glowny` (PIL, bez kosztu) i jego wersja szersza, z kamerą ok. 1,5 m dalej (Seedream, ok. 0,04 USD); widoki KB i KC na bazie wersji lustrzanej (2 × ok. 0,04 USD)”. To dawne B2.
- Jest: „jedyna baza: `M10_mirrored.png` = `M10…glowny` odbity w poziomie raz, bez innych zmian (bez kadrowania i bez poszerzania), wg §0.6 (ECHO-239; B2 ZASTĄPIONY). Wersja szersza i osobne obrazy widoków KB i KC nie powstają: każdy blok kuchni dołącza `M10_mirrored.png`, a kadr KA, KB albo KC opisuje jego prompt. Pozostałe widoki M10 nie używać (niespójne).” Do tego ślad „było → jest” w osobnym wierszu. W jednym wierszu, bo skan klasyfikuje wiersze; przy śladzie łamanym na dwa wiersze skan dał 1 fałszywe „polecenie (błąd)”.
- Podstawa zdania o KB/KC: pola „Dołącz” bloków kuchni 19–29 w briefie i listy (f) paczki 01 (3.5–3.8). Wszystkie dołączają tylko `M10_mirrored.png` i postacie. Żadne nie dołącza obrazu widoku KB/KC ani wersji szerszej.
- Szeroki przegląd:
  - Skan zestawu: 0 błędów.
  - Grep „szersz|poszerz|widened|wider” razem z „kuch|M10|kitchen|B2|baz” w karcie P2, karcie sc7, briefie, instrukcjach i INDEKS.
  - Pozostałe trafienia to ślady ECHO-239 (brief w. 128 i D5 w. 1496; INSTRUKCJA_WERYFIKACJI_ZDJEC w. 216, ślad r7) albo nagłówek zastąpionego bloku B2 (brief w. 226, status ZASTĄPIONY, nagłówek statusu poza zakresem).
  - P2 w. 192 („KA … kamera ok. 1,5 m dalej”) opisuje kadr kamery, nie obraz bazowy. Bez zmian.
  - P2 w. 148 („referencja kuchni odbita w lustrze”) jest zgodny z bazą. Bez zmian.
- Opis wyglądu kuchni i prompty bez zmian.

## Poz. 2 — POPRAWKI_PACZKA_01_sc7_sc8.md

a. W. 42: „Scene-8 blocks 30–45 are made … table A” → „Scene-8 blocks 30–45, **except blocks 31 (UJ9-02) and 44 (UJ9-16)**, are made … table A …. Blocks 31 and 44 are in INSTRUKCJA table B and are made only from this file, sections 3.9 and 3.10.” Dodany ślad. Ta sama wada występuje jeszcze w dwóch zdaniach pliku i oba poprawiłem (reguła przeciw wąskiemu grepowi):
   - w. 177 („Order of work”): „sc8 blocks 30–45: generate per … table A; this file does not hold them” → „30–45 except 31 and 44 …; 31 i 44 = kroki (6) i (7), sekcje 3.9, 3.10” + ślad;
   - w. 901 (sek. 4): pogrubione zdanie poprawione tak samo; „INSTRUKCJA table B („wstrzymane”) holds no scene-8 frame” → „holds no HELD scene-8 frame: its only scene-8 rows are blocks 31 and 44, status „W PACZCE POPRAWEK 01”” + ślad.
   Pozostałe wzmianki „table A” (L10, ECHO-224, ECHO-225, wiersze 16–20 tabeli sek. 3, tabela ocen) dotyczą innych klatek niż 31 i 44 albo „pozostałych” klatek sc8. Są zgodne z tabelami A/B, bez zmian.
b. W. 135 (§0.6): „it belongs to INSTRUKCJA table A, where its input „result of block 1” is the accepted UJ8-01 v3” → „it is in INSTRUKCJA **table B** (WAIT): it waits for the acceptance of `E01_SC07_UJ8-01_start_v3.png` (3.1), and only then, after a new instruction from the owner, is it made …” + ślad. Podstawa: wiersz 18 tabeli B i pkt 5(2) instrukcji.

## Poz. 3 — odniesienia do UJ8-22/-26/-30 w polach „Dołącz”

Sprawdziłem w całości instrukcję, brief (wszystkie pola „Dołącz” bloków 19–29 i 30–45), karty P2, sc6, sc7 i sc8, FC_KARTY_sc8_D6B oraz wszystkie listy „(f) Attach” paczki 01 (3.1–3.10). **Żadne pole „Dołącz”/„Attach” nie wskazuje UJ8-22, -26 ani -30.** Te klatki występują tylko w trzech miejscach:
- paczka 01 §2: oryginały `paczka_01_21_do_weryfikacji/E01_SC07_UJ8-{22,26,30}_start.png`. Wszystkie 3 pliki istnieją w repo; to przyjęte oryginały z SHA;
- instrukcja pkt 4a: eksporty `_1920x1080`;
- „Plik wyniku” w blokach 21, 25 i 29 briefu: przyjęty oryginał i eksport.

Nie znalazłem błędnych ani nieistniejących ścieżek. **Zmian: 0** (zgodnie z „poprawić tylko błędne”).

## Poz. 4 — narzedzia/macierz_zaleznosci.py

- Nowa funkcja `status_label`: etykieta „WSTRZYMANY — czeka na:” trafia tylko do statusu z nagłówka zaczynającego się od „czeka na”. Statusy ZASTĄPIONY, PRZYJĘTY (eksport) i W PACZCE POPRAWEK 01 przechodzą bez tej etykiety.
- Nagłówek bloku 23 „start — …; koniec — …” jest dzielony na klatki: 23 start = „W PACZCE POPRAWEK 01 — sekcja 3.8 …”, 23 koniec = „WSTRZYMANY — czeka na: … małej Agi …”.
- Zmienione: docstring, komunikat `gen` i statystyka `check` („tabela B N (w tym WSTRZYMANY n)”). Logika `check` i dziedziczenia bez zmian.
- `gen` odświeżył macierz w 4 miejscach: brief sek. 5.0, wiersze „Zależność” bloków 31 i 44, karta sc6 A0.5, instrukcja (tabela B). W tabeli A zmian nie ma, bo żaden wiersz nie zmienił tabeli.
- Instrukcja pkt 5: zdanie o skrypcie, który „puts WSTRZYMANY in front of every table B status”, zaktualizowane do nowego zachowania + ślad.
- Wynik: tabela B 22 wiersze, w tym WSTRZYMANY 7 (18, 23 koniec, 24, 26 start, 26 koniec, 27, 28), dziedziczonych 0.
- Uwaga: dziedziczenie „WSTRZYMANY — dziedziczy z” nadal liczy każdy blok ze statusem w nagłówku. Dziś nie daje żadnego wiersza (0 dziedziczonych). Gdyby w przyszłości blok załączył wynik klatki PRZYJĘTEJ, dostałby tę etykietę. Do rozważenia w kolejnej rundzie; nie zmieniam tego teraz.
- Ślad historyczny w briefie w. 149 („Aktualizacja KARTY-sc8-D6B r2 … Status: „WSTRZYMANY — czeka na: …” z nagłówka bloku”) zostawiony jako historia.

## Testy

- `python3 -I narzedzia/macierz_zaleznosci.py check`: **DIFF RAZEM = 0** (przed `gen`: 16 brak + 16 nadmiar na miejsce, co jest oczekiwane po zmianie etykiet).
- `python3 -I narzedzia/skan_zestawu.py`: **polecenie (błąd) 0**; 38 plików + INDEKS, 89 trafień (po 1b: 92 trafienia, błędów 0, ZASTĄPIONY 31, ślad 24). ZASTĄPIONY 30 (było 29), źródło §0.6 22 (było 23): KARTY_UJEC_P2:182 przeszła do klasy ZASTĄPIONY.
- ZIP: **nie przebudowany**. W ZIP jest tylko INDEKS.txt jako plik tekstowy, a INDEKS powstaje z pól „Dołącz”, sekcji WKLEJ i ścieżek .jpg briefu. Żadnego z tych elementów nie zmieniłem.
- Wiek dziecka nie jest nigdzie podany liczbą. Brak sekretów.

## DECISION_REQUIRED

Brak dla poz. 1, 1b, 2, 3 i 4. Reguła dziedziczenia w macierzy pozostaje poza tematem (nota 8bdf113).
