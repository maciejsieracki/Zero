# EVAL UJ8-02 START, Seedream 5.0 Flash v1

**STATUS:** FAIL
**TEMAT:** KLATKI-sc7-sc8-SEEDREAM-PILOT
**GOAL:** niezależna ocena `UJ8-02_START_5.0-flash_v1.png` (2560x1440) względem FIX z `ZLECENIA_sc7_sc8.json` (STATUS_WERYFIKACJI_2026-12-10.md:54–56), obrazu GPT `poprawki_paczka_02/E01_SC07_UJ8-02_start_v2.png`, referencji UJ8-10, UJ8-12 v3 (wzór ścian), M09, VERA_P2, MAREK_P2 i karty UJ08_blok_p2.md:135.

## Ocena FIX
1. **Vera ok. 0,5 m od tablicy, krzesła za nią:** SPEŁNIONY częściowo. Dłoń z kredą dotyka tablicy (x≈1395, y≈620 natywne), krzesła stoją za nią po lewej. Warunek „naprzeciw przerwy między dwoma środkowymi prostokątami” jest NIEPEWNY, bo model przerysował schemat i środkowych prostokątów stanu A już nie ma.
2. **Geografia K1:** NIESPEŁNIONY. Drzwi są na ścianie frontalnej, która styka się ze ścianą tablicy w narożniku (x≈950 natywne). To jest wprost w negatywie. Długiego blatu z szufladami na dalszej ścianie nie ma. Zamiast niego jest pojedyncze biurko z lampą na pierwszym planie, pod oknem. Ujęcie ma jeden dominujący punkt zbiegu na ścianie tablicy, a nie układ z UJ8-12 v3.

## Wady spoza FIX
- **KRYTYCZNE: brak Marka.** Karta (UJ8-02: „Vera L i Marek P przy tablicy: on pisze, ona poprawia”) i obraz GPT mają dwie postacie. Model usunął Dąbrowskiego.
- **Zamienione role:** pisze Vera, kredą żółtą. W karcie pisze Marek.
- **Tablica:** inny, gęstszy schemat niż stan A z GPT. Są nowe prostokąty i okrąg, w ramkach i luzem pseudopismo (bazgroły udające tekst). To łamie ciągłość PC-01 z UJ8-01 i UJ8-19.
- **Rekwizyty:** lampa przeniesiona z blatu na biurko przy oknie. Doszło okno z parapetem i dwa włączniki światła.
- **Pozytywy:** Vera zgodna z VERA_P2 (twarz, włosy, granatowa bluza, spodnie). Dłoń z kredą ma 5 poprawnych palców, usta są zamknięte, nie ma halo ani logotypów. Styl anime i kadr 16:9 zachowane.

## Porównanie z GPT
Obraz jest **gorszy**. Jedyny zysk to odległość Very od tablicy. Pozostałe problemy GPT trwają: zamiana ścian nie jest naprawiona, drzwi nadal są na ścianie stykającej się z tablicą, a blatu nie ma wcale. Do tego doszły nowe błędy krytyczne: brak drugiej postaci, zamienione działanie i nowy stan tablicy. Model nie trzymał się zasady „everything else stays as in image 1”.

## Werdykt
**FAIL.** Nie wysyłać do STATUS jako kandydata. Wady: (1) brak Marka, (2) K1 niespełnione (drzwi na ścianie przy tablicy, brak blatu), (3) tablica poza stanem A, pseudopismo, (4) pisze Vera zamiast Marka, (5) zmienione rekwizyty i światło.
