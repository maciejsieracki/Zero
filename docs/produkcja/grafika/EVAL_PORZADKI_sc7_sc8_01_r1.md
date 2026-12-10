# EVAL — PORZADKI-sc7-sc8-01, runda 1 (Evaluator)

- Zlecenie: `autobot/zlecenia/PORZADKI-sc7-sc8-01.md` + nota 8bdf113 (poz. 1b). Gałąź `claude/friendly-franklin-mn4e88`, stan po `git pull` = ce7b82b. Data: 2026-12-10.
- Ocenione zmiany Operatora: 6d58fe6 i 31c5cc6 (scalone w ce7b82b). Baza porównania: 8c06363.
- Inne commity w zakresie 8c06363..HEAD nie są Operatora: 1f0197d, 5361a86 i 4a22ccb (autor: właściciel repo) oraz 2802a0c i 9529319. Opisuję je tylko tam, gdzie wpływają na wynik.
- Metoda: najpierw własne sprawdzenia (diff, przeczytanie zmienionych zdań w kontekście, parsowanie tabel A/B, `check`, skan, własny szeroki grep, rozpakowany ZIP). Raport Operatora przeczytałem dopiero na końcu.

## WERDYKT: **PASS-WITH-NOTES**

## 1. Allowlista

Commity Operatora zmieniają tylko te pliki: `KARTY_UJEC_P2.md`, `POPRAWKI_PACZKA_01_sc7_sc8.md`, `INSTRUKCJA_DLA_CZATU.md` (tabela B i zdanie w pkt 5 o etykiecie), `BRIEF_GRAFIKI_E01_sc7_sc8.md` (tylko tabela sek. 5.0 i wiersze „Zależność” bloków 31 i 44, zmienione skryptem), `KARTY_UJEC_scena6.md` (tylko tabela A0.5, hunki w. 184–237), `narzedzia/macierz_zaleznosci.py` i raport. Wszystkie są na allowliście.

Commity nie zmieniają: promptów bloków, nagłówków bloków, pól „Dołącz”, obrazów, ZIP, INDEKS, DECYZJE ani starego `INSTRUKCJA_DLA_CZATU_sc7_sc8_poprawki.md`. `git diff 8c06363 HEAD -- '*.png' '*.jpg' '*.zip'` jest pusty.

## 2. Pozycje merytorycznie

- **Poz. 1 (P2 w. 182, 427): OK.** Usunięto `glowny_lustro` i „poszerzony”. Jedyną bazą kuchni jest teraz `M10_mirrored.png` (§0.6, ECHO-239, B2 ZASTĄPIONY). Opis wyglądu kuchni w w. 182–189 jest bez zmian. Dodatkowo zmieniono w. 192 (KA „jak `M10_mirrored.png`”). To ten sam akapit kuchni i ta sama wada, więc zmianę przyjmuję. „Kamera ok. 1,5 m dalej” w KA i „kamera jak KA” w UJ8-20 opisują kadr w prompcie, a nie osobny obraz bazowy. Jest to zgodne z §0.6 (bez kadrowania i bez poszerzania pliku).
- **Poz. 1b (P2 sek. 5 pkt 3, w. 540–544): OK.** Wersja szersza (Seedream) i osobne obrazy widoków KB i KC zostały usunięte. W tekście zostało tylko `M10_mirrored.png` („odbity raz, bez kadrowania i bez poszerzania”), z dopiskiem „było → jest”. Zdanie „każdy blok kuchni dołącza `M10_mirrored.png`” sprawdziłem w polach „Dołącz” bloków 19–29 briefu i w listach (f) paczki 01 3.5–3.8. Jest prawdziwe.
- **Poz. 2a: OK.** Paczka w. 42 wyłącza teraz bloki 31 (UJ9-02) i 44 (UJ9-16) i kieruje je do tabeli B oraz do §3.9 i §3.10. Ta sama wada była w w. 177 i 901 i tam też ją poprawiono. Jest to zgodne z tabelą B instrukcji: w tabeli B jedynymi wierszami sc8 są 31 i 44. Uwaga: właściciel w 4a22ccb przeredagował później w. 42 i 177 („remain pending in Table B…”). Wyłączenie bloków 31 i 44 zostało zachowane.
- **Poz. 2b: OK.** Blok 18 jest teraz w tabeli B i czeka na przyjęcie `E01_SC07_UJ8-01_start_v3.png` oraz na nowe polecenie właściciela. To zgadza się z wierszem 18 tabeli B i z pkt 5(2) instrukcji.
- **Poz. 3: OK, 0 zmian, i jest to poprawne.** Moje sprawdzenie: żadne pole „Dołącz” ani lista „(f) Attach” w instrukcji, briefie, kartach P2 i sc6 (sc8) ani w paczce 01 nie wskazuje UJ8-22, -26 ani -30. Te klatki występują tylko w paczce §2 (surowe URL-e do oryginałów), w pkt 4a instrukcji (eksport `_1920x1080`) i w „Plik wyniku” bloków 21, 25 i 29. Wszystkie 3 oryginały istnieją. Ich SHA-256 zgadzają się z prefiksami w paczce §2 (`d02a1c8a…`, `b3174100…`, `8cedc9c9…`).
- **Poz. 4: OK.** Tabele A/B sparsowałem w 8c06363 i w HEAD. Tabela A ma 34 wiersze, identyczne przed i po. Tabela B ma 22 wiersze, zestaw kluczy jest ten sam, a kolumny Dołącza i Dziedziczy są bez zmian. Zmieniła się tylko kolumna Status:
  - 15 wierszy straciło przedrostek „WSTRZYMANY — czeka na:”;
  - wiersze 23 start i 23 koniec dostały osobne statusy z nagłówka bloku („start — …; koniec — …”).

  `check` = **DIFF RAZEM 0**. Statystyka: gotowy 34, tabela B 22, w tym WSTRZYMANY 7 i dziedziczonych 0.

## 3. Skan zestawu (S-ZESTAW)

- `skan_zestawu.py` w HEAD daje 0 błędów, ale obejmuje **tylko 23 pliki**. Na drzewie 31c5cc6 (rozpakowanym do scratchpadu) daje 0 błędów i obejmuje 36 plików. Przyczyna różnicy: 5361a86 (właściciel) usunął z pkt 4 instrukcji jedyną jawną ścieżkę do `POPRAWKI_PACZKA_01_sc7_sc8.md`. Skan nie dociera już przez to do paczki 01 ani do starszych plików, do których prowadziła.
- Dlatego zrobiłem własny grep na sumie obu zestawów, z paczką 01 i z rozpakowanym ZIP. Wzorce: `glowny_lustro|poszerzon|wersja szersza|wider|widened|BAZA_kuchnia|\bB2\b|M10_KUCHNIA_VERA_MAREK_(glowny|widok)|1,5 m dalej|Seedream`. Wynik: **0 poleceń dołączenia oryginału M10 albo B2 / BAZA_kuchnia i 0 opisów szerszej lub poszerzonej kuchni jako bazy.** Pozostałe trafienia należą do czterech grup:
  - ślady „było → jest”;
  - wiersze B2 ZASTĄPIONY / „nie generować” / „never attach”;
  - instrukcje §0.6, w których oryginał M10 jest tylko źródłem do jednego odbicia;
  - specyfikacja referencji R02 i DECYZJE (historia).
- ZIP: 43 pliki, a jedynym plikiem tekstowym jest INDEKS.txt. Ma w. 68 „attach to: NEVER (source for M10_mirrored.png only)”. Plik jest bajtowo równy `media/grafika_brief/INDEKS.txt`.

## 4. Wiek, sekrety, ZIP

- W liniach dodanych przez Operatora nie ma wieku dziecka podanego liczbą (tylko „small Aga” / „małej Agi”). Nie ma też sekretów.
- ZIP: SHA-256 `f210ea23…2a05` jest identyczny w 8c06363 i w HEAD. Przebudowa nie była potrzebna, bo jedyny plik tekstowy w ZIP to INDEKS, a INDEKS się nie zmienił.

## Uwagi (bez wpływu na werdykt)

1. Rozdzielenie wierszy 23 start i 23 koniec to więcej niż sama zmiana etykiety. Nie zmienia jednak statusu żadnej klatki: oba wiersze zostają w tabeli B, a treść statusu pochodzi z nagłówka bloku 23. Przyjmuję je jako konieczne, żeby etykieta nie trafiała do części „W PACZCE”.
2. **Do orkiestratora (poza tym tematem, commit właściciela 5361a86):** instrukcja, brief i INDEKS nie podają już nigdzie ścieżki ani URL-a do `POPRAWKI_PACZKA_01_sc7_sc8.md`. Piszą tylko „fix package 01”. Agent graficzny może nie znaleźć paczki, a `skan_zestawu.py` jej nie skanuje. Proponuję przywrócić URL do paczki w pkt 4 instrukcji jako osobną pozycję kolejki.
3. Blok B2 w briefie (w. 226) nadal ma nagłówek „kuchnia odbita w lustrze i poszerzona” i swój dawny prompt. Status bloku to ZASTĄPIONY, z dopiskami „nie generować” i „nie dołączać”, więc nie jest to polecenie. Zmiana promptów jest poza zakresem tematu. Można to rozważyć w kolejce.
4. Reguła dziedziczenia „dziedziczy z” dla statusów spoza wstrzymań jest już w kolejce (nota 8bdf113 b). Dziś daje 0 wierszy.

## Zgodność z raportem Operatora

Raport jest zgodny z moimi ustaleniami. Jedna różnica: liczby skanu w raporcie (36–38 plików) dotyczą stanu sprzed 5361a86. W HEAD skan obejmuje 23 pliki (uwaga 2).
