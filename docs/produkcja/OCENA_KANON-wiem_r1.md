# OCENA — KANON-wiem, runda 1 (commit eef6ff6, ECHO-209)

Evaluator niezależny. Sprawdzone własnymi narzędziami (`git diff eef6ff6~1 eef6ff6`, `cmp`, `grep`), bez opierania się na tabeli ZMIANY_wiem_ECHO-209.md.

## Werdykt: PASS-WITH-NOTES

## 1) Allowlista
Zmienione pliki: 3 scenariusze, 3 kopie (A), tabela ZMIANY (A), ANALIZA_gotowosci_scena7_P2.md (4 linie: UJ8-13, UJ8-17 x2), KARTY_UJEC_P2.md (2 nagłówki UJ8-13/UJ8-17). Brak usunięć plików, brak zmian poza allowlistą. OK.

## 2) Kopie
`git show eef6ff6~1:scenariusze/<plik> | cmp - scenariusze/_kopie_przed_ECHO-209/<plik>` — identyczne bajtowo dla E01, E02, E03. OK.

## 3) Pozostałe „Wiem”
- E01 sc. 0–6: diff dotyka tylko l. 1296 i 1309 (SCENA 7 zaczyna się w l. 1250). OK.
- E01 sc. 7+: „Wiem o Kaśce” (treść), „To ja wiem” (kontrast do „Nie wiem”) — zasadne.
- E02: zostało tylko „Wiem że go wynosili” (treść). OK.
- E03: „Wiem, jak liczyć”, „Wiem o tym”, „wiem, że…”, „Wiem, co to jest alternator” (treść); l. 1322 AGA „Wiem.” — zasadne, bo Vera dopytuje „Co wiesz?”; l. 1341 i 1389 VERA — motyw napisu. OK.

## 4) Zamiany w kontekście
Zgodne z ustaleniami: E01 „Dlatego mówię.”, „Będę na ósmą. Dobranoc.”; E02 l. 839, 1069, 1380 (Wolska jest przez telefon — „Cisza w słuchawce” poprawne), 1500, 1894, 1932/1937; E03 l. 83, 1183, 1471, 1614, 1844. Nowych faktów brak, późniejszych cytatów „wiem” w scenariuszach brak.
Wątpliwe (do decyzji, nie blokują):
- **E03 l. 1450** VERA „Dokończę ją.” — „ją” gramatycznie najbliżej „droga” (ostatnie zdanie Agi), a Vera sama mówi „antidotum” (r. nijaki). Propozycja: „Dokończę szczepionkę.” Zmienia też ton z przyjęcia racji na deklarację (pasuje do „Pomogę ci.”).
- **E03 l. 1183** FORD „Dobrze.” — z rezygnacji na zgodę; spójne z „Wpisz to do raportu”, akceptowalne.
- **E02 l. 838–839** „MARTA (kończy za nią) / Szukałam sama.” — didaskalium „kończy za nią” słabiej uzasadnione bez „Wiem.”; ewentualnie „(wchodzi jej w słowo)”.
- **E02 l. 1932 i 1940** — dwa kiwnięcia głową pod rząd (Marta, potem Aga); kosmetyka.

## 5) „POWIEDZIAŁA: WIEM.”
Odczyt, że chodzi o l. 1341, jest dyskusyjny. W l. 1341 „Wiem.” jest reakcją, a potwierdzenie pada dopiero w „Tak.” po „powiedz mi, czy to prawda”. L. 1389 („Mamo. Wiesz, co zrobiłaś.” — „Wiem.”) dosłowniej odpowiada nocie z l. 1922 („Przyznanie”). Obie kwestie zostały, więc nic nie zostało zepsute; do sprostowania w DECYZJE/tabeli: źródłem jest raczej 1389 (lub obie).

## 6) Sekrety / identyfikatory modeli
Brak (trafienia „opus” to „opuszcza”).

## Do zrobienia poza zakresem
Stary tekst P2-009/P2-011 zostaje w docs/produkcja/audio/ (E01_elevenlabs_kwestie.txt, E01_inwentarz_audio.*, E01_czasy_realne.*). Trzeba to zaktualizować przed nagraniem P2-011.
