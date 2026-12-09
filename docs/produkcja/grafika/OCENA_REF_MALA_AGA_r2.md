# OCENA — GRAF-sc7-REF-MALA-AGA-ECHO223, runda 2 (Evaluator)

Commit 486c8a9 zmienia tylko `media/grafika_brief/REF_MALA_AGA_sc7.md` (`git show --stat`).

**WERDYKT: PASS** (jedna uwaga nieblokująca dla FC).

## P1–P4 z r1
- **P1 — wykonane.** A dołącza tylko `AGA_dzis34_glowny`. B, C i D dołączają wynik A i `AGA_dzis34_glowny`, nic więcej (§4.0, §4.1). Odwołań do STYL_sc0* w pliku: 0. Obrazów Very i Marka nie ma. Kolory podane są tekstem („COLOURS: dark-brown hair, dark-brown eyes, fair skin”). W promptach pozytywnych „34” występuje 0 razy.
- **Stykówka 12 klatek STYL** (zrobiona i obejrzana). Każda pokazuje twarze dorosłych:
  - sc05: młoda Vera, Marek, studentka;
  - sc06: Marta i operatorzy, także na planie ogólnym `t001.5s`.
  Nie ma klatki bez twarzy, więc decyzja orkiestratora („styl tekstem”) ma podstawę.
- **P2 — wykonane.** BG-01 cytuje blokadę Q-10 z R01 §6.7.3 i RF-Z6 z A03. Wskazuje ECHO-223: „Następny krok: obraz wzorcowy małej Agi”.
- **P3 — wykonane.** BG-02 ma status „nie dotyczy” z uzasadnieniem. Sumy sha256 sprawdziłem `sha256sum` i obie są zgodne: `E01_SCENA07_audio_v6.flac` 62c5d241…, stem 65231478…
- **P4 — wykonane.** D jest oznaczony jako „required” w §4.0, §4.5 i BG-05, zgodnie z §6.

## Styl tekstem
Prompty zawierają cały blok stylu z R01 §2:
- „modern Japanese anime and manga style, clean line art, soft cel shading”;
- „plain light-grey studio background, soft even daylight”;
- „natural semi-realistic proportions, muted natural colours”.

Do tego dochodzi „hand-painted feature-film anime” z bloku STYLE briefu §3. Załączony obraz dorosłej Agi jest referencją R01 w tym samym stylu. To wystarcza.

## Kontrole z r1 (powtórzone)
- **Wiek.** Brak liczby lat.
- **Negacje.** Prompty pozytywne mają 0 słów no, not, never, without, zero, instead.
- **URL.** Jedyny załącznik `AGA_dzis34_glowny.jpg` zwraca `curl -sI` 200.
- **D2.** UJ8-24 KONIEC, -25, -27, -28 i -29 mają ON HOLD i nie mają promptów (§6).
- **Macierz.** Macierz §6 zgadza się z §4.0, §4.4 i §4.5. B–D dziedziczą status po A.
- **Treść.** Opisy dziecka są neutralne. Sekretów i identyfikatorów modeli brak.

## BG-01: odczyt orkiestratora
Odczyt jest zapisany jawnie jako „ODCZYT ORKIESTRATORA”, z dopiskiem „The owner may correct this reading”.

**Uwaga nieblokująca:** pogrubione zdanie „is closed by ECHO-223” brzmi jak decyzja. Wiersz „Następny krok” w ECHO-223 jest zapisem orkiestratora, a nie cytatem właściciela. Proponuję brzmienie: „closed by the orchestrator's reading of ECHO-223”.

## Bramka
- BG-01, -03, -04, -05, -07: TAK, z dowodem.
- BG-02: nie dotyczy, z uzasadnieniem.
- BG-06: ta ocena (PASS) plus FC.
