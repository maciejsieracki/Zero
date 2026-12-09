# ZERO E01 — uwagi Wideo do klatek scen 7 i 8

To wspólny rejestr zespołów Wideo i Grafiki. Nie zastępuje briefu, kanonu ani kontroli AutoBot. Dopisuj nowe uwagi osobnym commitem w tym pliku. Zawsze najpierw pobierz najnowszą wersję; nie nadpisuj dopisków drugiej strony.

## Jak przekazać uwagę

1. **Wideo** dodaje jedną pozycję na jeden problem. Podaje ID ujęcia i START/END, dokładną wersję klatki (ścieżka i commit Git, opcjonalnie SHA-256), wersję klipu i czas problemu. Opisuje, co widać, co klatka powinna pokazywać, i jak sprawdzić poprawkę. Jeśli dotyczy ciągłości, dodaje sąsiednie ujęcie oraz zgodny materiał referencyjny. Gdy nie wiadomo, czy przyczyną jest obraz, animacja lub prompt, oznacza „do diagnozy”.
2. **Grafika** potwierdza odbiór w tej samej pozycji: wykonawca, następny krok i stan. Zmienia tylko to, co jest konieczne. Nie podmienia uzgodnionego pliku bez śladu; podaje ścieżkę nowej wersji, commit i wynik oceny.
3. **Ewaluator / Final Control** sprawdzają dokładnie te same bajty zgodnie z checklistą AutoBot. Wideo potwierdza poprawkę po ponownym użyciu klatki w klipie. Jeśli błąd wróci, dopisz dowód do tego samego ID. Wpis nie jest zgodą na publikację ani zmianę kanonu lub zdjęcie blokady.

**Stany:** NOWA → PRZYJĘTA → W POPRAWIE → DO TESTU WIDEO → ZAMKNIĘTA. Przy braku materiału: BLOKADA, z przyczyną i następnym krokiem.

## Zgłoszenia

### WIDEO-E01-K2-001 — UJ8-04 START — DO DIAGNOZY

- **Klatka / klip:** brak wersji do przekazania; jest to problem referencji przed generowaniem, nie zgłoszenie z gotowego klipu.
- **Zbadane źródła:** [karty ujęć sceny 7, topologia](../../docs/produkcja/wideo/KARTY_UJEC_P2.md#L95-L119), [kierunek K2](../../docs/produkcja/wideo/KARTY_UJEC_P2.md#L460-L467) i [M09 główny](../referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg). Karty opisują układ i kierunek NW→SE. M09 potwierdza tablicę, blat, wnęki okienne i parapet, ale nie pokazuje południowej ściany z drzwiami.
- **Czego brakuje:** pomiaru lub wiarygodnego rzutu/kadru kotwiczącego położenie drzwi względem obu okien i kamery K2. Nie używać odrzuconych alternatywnych zdjęć M09 jako wzorca geometrii.
- **Warunek zaliczenia:** szeroki pusty K2 zachowuje jedną tablicę po lewej, dwoje wschodnich okien i jedne zamknięte południowe drzwi, z uzgodnionym położeniem. Oznaczyć na rzucie, które relacje są kanonem, a które estymacją.
- **Priorytet / następny krok:** blokuje wykonanie; Wideo i Grafika ustalają brakującą geometrię na podstawie materiału lub uzgodnionego rzutu. Potem niezależna ocena szerokiej bazy. Nie ma nowego PNG ani kolejnej ocenionej próby.

- **Minimalny materiał do diagnozy (po niezależnej kontroli źródeł):** jeden uzgodniony szkic B1 z góry z osią kamery NW→SE i względnym położeniem ościeża względem narożnika południowo-wschodniego (wystarczy wielokrotność szerokości drzwi), albo autentyczna klatka tej samej sali pokazująca razem narożnik S/E, drzwi i znany wschodni filar okienny. M09 potwierdza w pikselach tablicę N, blat W i dwie wnęki E, lecz nie wygląd ściany S. Dokładne proporcje południa i wygląd ościeża pozostają niewiadomą. To podstawa ewentualnego późniejszego pustego K2, nie zatwierdzona geometria klatki.

### Szablon (skopiuj pod spodem)

- **ID:** WIDEO-E01-… | **Ujęcie:** … | **START/END:** …
- **Klatka:** ścieżka w Git i commit …
- **Klip i czas:** wersja/ścieżka …, od … do …
- **Co widać i jaki jest wpływ:** …
- **Oczekiwany efekt i warunek zaliczenia:** …
- **Sąsiednie ujęcie / dowód / referencja:** …
- **Priorytet:** blokuje montaż / ważne / kosmetyka
- **Stan, wykonawca, następny krok:** NOWA …
- **Wynik Grafiki / oceny / testu Wideo:** …

Nie wpisuj poufnych adresów ani tokenów, nie dołączaj niezatwierdzonych klipów ani klatek.
