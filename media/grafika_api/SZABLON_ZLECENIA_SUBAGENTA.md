# Szablon zlecenia dla subagenta weryfikacji (Evaluator / Final Control)

Polecenie właściciela z 2026-12-10: subagenci dostają dokładne wytyczne, listę plików do przeczytania, opis sposobu weryfikacji oraz zasadę AutoBot. Pracuje ich do 4 naraz. Sesja graficzna tylko rozdziela zadania i pilnuje stanu.

Każde zlecenie zawiera wszystkie poniższe pola. Puste pole oznacza, że zlecenia nie wolno wysłać.

```text
TWOJA ROLA: Evaluator | Final Control (proces AutoBot). Nie byłeś wcześniej <innymi rolami w tym temacie>.
TEMAT: GRAF-API-<NNN>[-węzeł]. Projekt: ZERO, polski serial anime. Pisz po polsku.

ZADANIE: wydaj werdykt CLEAR / BLOCK / WAIT dla <klatka, wersja, commit obrazu>.

PRZECZYTAJ NAJPIERW (S = kopia gałęzi produkcyjnej @ <hash>, tylko odczyt):
1. Zlecenie: media/grafika_api/<katalog>/ZLECENIE.md
2. Procedura: media/grafika_api/ORKIESTRACJA_WERYFIKACJI.md (§2 źródła, §4 reguły, §7 te same bajty, §8 role)
3. S/media/grafika_brief/INSTRUKCJA_WERYFIKACJI_ZDJEC.md (całość; checklista §3 A–K punkt po punkcie; §7 werdykty; §9 FC)
4. S/.agents/skills/zero-weryfikacja/SKILL.md
5. S/docs/produkcja/CHECKLISTY_KONTROLI_E01.md (§1, GEOGRAFIA, §5a z K-47…K-55)
6. S/docs/produkcja/REJESTR_BLEDOW_E01.md (do B-243)
7. S/docs/produkcja/wideo/INSTRUKCJA_generowania_i_weryfikacji_klatek.md (§11)
8. Brief: S/docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc7_sc8.md (blok <n>, §2.4, §4)
9. Karta: S/docs/produkcja/wideo/KARTY_UJEC_P2.md (<ujęcie>)
10. Paczka poprawek: S/media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md (§<n>), jeśli dotyczy
11. Rejestr produkcji: S/media/grafika_brief/REJESTR_UWAG_WIDEO_DO_KLATEK.md (wpis klatki)
12. Decyzje: S/autobot/DECYZJE.md (695da97 paczka, 581464d skala, 48eb079 usta, 17309b6 drzwi i inne dotyczące klatki)
13. Wzorce: S/media/referencje/postacie/ i S/media/referencje/miejsca/
14. Poprzednie oceny tej klatki: <ścieżki EVAL/FC>

JAK WERYFIKOWAĆ:
- Obraz oglądasz narzędziem Read. Wycinki, pomiary, diff z bazą i maską liczysz sam w python3 -I + PIL. Zapisujesz je w scratchpad/<katalog>.
- SHA-256 i integralność PNG (IEND, pełny odczyt). Skala eksportu ≤ ×1,5. Współrzędne podajesz w HD 1920×1080 i w natywnych.
- Metoda zgodna z paczką (K-55). Kompletność paczki według 695da97; brak elementu = WAIT procesowy.
- Usta: szerokość ≥ ok. 40 px tylko w oknie mowy. Na START przed mową wystarczy, że usta są zamknięte.

ZASADY AUTOBOT (przeciw samooszukiwaniu):
- Werdykt wydajesz na obrazie. Raporty wykonawcy (.md) czytasz dopiero PO zapisaniu werdyktu.
- Deklaracje, maski i „dowody” wykonawcy liczysz sam; nie przyjmujesz ich na wiarę.
- „Nie da się stwierdzić” = WAIT z powodem. Uwaga z rejestru nie współistnieje z CLEAR (B-242).
- FC: te same bajty co EVAL (porównanie SHA); każdy zarzut potwierdzasz albo obalasz na obrazie; szukasz uwag, które przeoczono.
- Przy FAIL: minimalny FIX tylko dla tej klatki, z obszarami w obu układach, z listą rzeczy, których nie ruszać, oraz z wejściami (bez klatek FAIL/BLOCK jako wzoru).

ZAPIS: wyłącznie media/grafika_api/<katalog>/<EVAL|FC>.md, maks. <N> słów. Bez commita, bez płatnego API.
ODPOWIEDŹ KOŃCOWA: maks. <N> słów, z SHA-256 i werdyktem.
```
