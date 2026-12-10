# Zlecenie: ODBIOR-GRAFIK-5 (runda 1, EVAL niezależny)

- **Wyzwalacz:** właściciel 2026-12-10: „Sprawdź też te pięć zdjęć, które zaakceptował grafik.”
- **GOAL:** ustalić, które 5 klatek wykonawca grafiki ostatnio przyjął (własny EVAL + FC, przekazane „do odbioru Wideo”), i dla każdej wydać niezależny werdykt PASS/FAIL na dokładnym pliku (SHA-256).
- **Allowlista:** wyłącznie nowy katalog media/grafika_api/2026-12-10_odbior_grafik_5/ (EVAL.md + wycinki dowodów).
- **Reguła przeciw samooszukiwaniu:** nie przepisywać werdyktu grafika; obejrzeć obraz (natywny i HD) samemu, porównać z blokiem briefu, kartą KP2 i przyjętymi referencjami; policzyć SHA własnym poleceniem.
- **Kryterium binarne:** dla każdej z 5 klatek: ścieżka, SHA zgodne z pakietem, werdykt z ≥3 konkretnymi obserwacjami (plik:wiersz źródła wymagań).
- **Procedura naprawcza:** jeśli nie da się jednoznacznie ustalić piątki — wypisać kandydatów z dowodem (commit) i ocenić wszystkich, oznaczając niepewność.
