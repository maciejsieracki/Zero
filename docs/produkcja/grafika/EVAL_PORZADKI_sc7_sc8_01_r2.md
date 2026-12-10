# EVAL — PORZADKI-sc7-sc8-01, runda 2 (Evaluator)

- Zakres: pozycja 5 (DECYZJE 8343ede). Oceniany commit Operatora: 2072573. Gałąź `claude/friendly-franklin-mn4e88`, data 2026-12-10.
- Wszystko sprawdziłem sam, a raport Operatora przeczytałem dopiero na końcu.

## WERDYKT: **PASS**

## Sprawdzenia

1. **Diff instrukcji 8343ede..2072573.** Zmienił się 1 wiersz, pkt 4. Doszedł tylko URL raw paczki 01 przy (a) („per fix package 01 §§0.3 and 2”) i przy (b) („fix package 01 §§3.1–3.10”). Przy każdym URL-u jest ślad `[PORZADKI-sc7-sc8-01 r2: było … → jest: raw URL]`. Sprawdziłem to skryptem: po usunięciu obu URL-i i obu śladów wiersz jest **identyczny znak w znak** z wersją 8343ede. Treść właściciela z 5361a86 jest więc nienaruszona. Commit zmienia tylko instrukcję i raport Operatora.
2. **URL działa.** `curl` zwraca **HTTP 200**, a pobrana treść jest bajtowo równa `media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md` w repo.
3. **Skan zestawu.**
   - `skan_zestawu.py`: **38 plików tekstowych + ZIP, polecenie (błąd) 0**. Paczka jest teraz w zestawie (`[1] POPRAWKI_PACZKA_01_sc7_sc8.md <- INSTRUKCJA_DLA_CZATU.md`), a za nią 13 plików poziomu [2] (FC i OCENA P01, FC_KARTY_sc8_D6B, stara instrukcja poprawek, rejestr uwag, MANIFEST, SHA256SUMS). W r1 w HEAD było tylko 23 pliki.
   - Własny szeroki grep na tych 38 plikach i na rozpakowanym ZIP. Wzorce: `glowny_lustro|poszerzon|wersja szersza|wider|widened|BAZA_kuchnia|\bB2\b|M10_KUCHNIA_VERA_MAREK_(glowny|widok)`. Pominąłem trafienia, które są śladami historii albo wierszami ZASTĄPIONY / „never” / „only the source”. Zostały 4 trafienia i żadne nie jest poleceniem:
     - nagłówek wpisu w INDEKS, który kończy się linią „attach to: NEVER”;
     - stała w `zbuduj_paczke.py` z dopiskiem „nigdy załącznik”;
     - zdanie o oknach laboratorium w paczce w. 284;
     - wpis rejestru („B2 brak w repo”).

     **Nie ma polecenia dołączenia oryginału M10 ani B2 / BAZA_kuchnia ani opisu szerszej kuchni jako bazy.**
4. **Macierz i ZIP.** `macierz_zaleznosci.py check` = **DIFF RAZEM 0**. ZIP ma SHA-256 `f210ea23848461d6…`, ten sam co w 8c06363 i r1. Przebudowa ZIP nie była potrzebna.
5. **Pozycje 1–4 z r1 są nienaruszone.** `git diff 0a72264 HEAD` nie pokazuje żadnych zmian w kartach, paczce 01, briefie ani w `narzedzia/`.
6. Brak wieku dziecka podanego liczbą. Brak sekretów.

## Zgodność z raportem Operatora

Raport jest zgodny z moimi ustaleniami. Liczby skanu (38 plików, 91 trafień, 0 błędów) i DIFF 0 się zgadzają. Zgadzam się też, że brief, INDEKS i `zbuduj_paczke.py` nie wymagały zmian, bo nigdy nie miały ścieżki do paczki.
