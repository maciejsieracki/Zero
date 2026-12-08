# OCENA — KANON-wiem, runda 2 (commit 784d460, ECHO-210)

Evaluator niezależny. Sprawdzone od zera: `git diff 784d460~1 784d460`, `cmp`, `sha256sum -c`, `json.load`, `grep`.

## Werdykt: PASS-WITH-NOTES

## Wyniki
1. **Allowlista: OK.** Zmienione pliki: E02, E03, nowa kopia `_kopie_przed_ECHO-210/E03`, ZMIANY_wiem_ECHO-209.md, MANIFEST.sha256, `E01_elevenlabs_kwestie.txt`, `E01_inwentarz_audio.md/.json`, `E01_czasy_realne.md/.json`, `UJ08_blok_p2.md`, `A04_arkusze_glosow.md`. Nic poza tym, żadnych usunięć. E01 w tym commicie nietknięty.
2. **Kopia: OK.** Plik `_kopie_przed_ECHO-210/ZERO_mini_serial_E03_ARES_rev.md` jest bajtowo równy stanowi 784d460~1.
3. **ECHO-210: OK.** L. 1388–1389: „Wiem.” na „Mamo. Wiesz, co zrobiłaś.” zastąpione didaskaliami „Vera nie odpowiada. Patrzy córce prosto w oczy. Nie odwraca wzroku.”. Zgodne z decyzją („milczy i patrzy córce w oczy”). Pasuje do kontekstu: następna kwestia Agi to „(po długiej chwili) Paweł.”.
4. **„Dokończę antidotum.”: OK.** Pasuje do „Jeśli nie będę miała antidotum” Very. **„(wchodzi jej w słowo)”: OK.** Pasuje do przerwanego „Inżynier sieci bez mężczyzn...”.
5. **E03, twierdzące „Wiem.”:** zostały tylko l. 1322 (Aga) i 1341 (Vera). Pozostałe „wiem” niosą treść albo są napisem lub notą.
6. **Cytaty P2-009/011:** wszędzie nowe brzmienie, z oznaczeniem „tekst wg ECHO-209”.
7. **JSON:** oba pliki parsują się poprawnie. Diff zmienia tylko pole `tekst` i dodaje `uwaga_tekst`. Czasy i okna bez zmian.
8. **MANIFEST: `sha256sum -c` OK dla E01, E02 i E03.** Hash E01 był nieaktualny od eef6ff6 i został poprawnie przeliczony (zgadza się z E01 z eef6ff6).
9. **Sekrety i identyfikatory modeli:** brak.

## Uwagi (nie blokują)
- `E01_elevenlabs_kwestie.txt`, P2-011, „Tempo i pauzy: krótko, 5 słów”: „Będę na ósmą. Dobranoc.” ma **4 słowa**. Poprawić przy okazji.
- P2-011: `cel_ms` 800 pochodzi ze starego dwuwyrazowego tekstu. Przy 4 słowach realnie wyjdzie ok. 1,6–2,0 s. Trzeba to przeliczyć po nagraniu (ECHO-204), bo zależy od tego okno UJ8-17.
- `A04_arkusze_glosow.md` i `UJ08_blok_p2.md` odwołują się do numerów linii `SC L489` i `L475`. Te numery dotyczą innego pliku źródłowego i ich nie weryfikowałem; tekst cytatów jest poprawny.
