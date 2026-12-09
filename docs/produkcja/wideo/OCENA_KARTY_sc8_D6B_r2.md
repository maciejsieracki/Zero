# Ocena KARTY-sc8-D6B, runda 2

Evaluator, 2026-12-09. Wytwór: `c54609d` i `cacf422`. **Werdykt: FAIL (pkt 5, negacja w prompcie pozytywnym).**

| Pkt | Wynik | Dowód |
|---|---|---|
| 1. Macierz | TAK | Macierz zbudowałem własnym parserem pól „Dołącz”, „Plik wyniku” i nagłówków klatek końcowych, z domknięciem i dziedziczeniem statusów. Wyszło 56 wierszy. Porównałem ją z briefem 5.0, kartą A0.5 i instrukcją (tabele A+B): 0 różnic. Wiersze „Zależność” bloków 30–45 też się zgadzają. Instrukcja nie zawiera promptów, a bloki wstrzymane są tylko w tabeli B. |
| 2. Geometria | TAK | Obejrzałem `UJ7-01_start_v5` i `popoludnie_v6`. Przed konsolą Marty są 3 rzędy (lewe końce blatów z telefonami), więc Marta siedzi w 4. rzędzie. Za nią jest 5. rząd (pierwszy plan), więc kamera stoi między 4. a 5. rzędem. Tomek zaczyna przy 3. rzędzie i idzie ok. 3 m w 2,8 s, około 1 m/s. S2-L (B-051) jest zachowane: Tomka nie ma w kadrze przez 46 s (UJ9-02…07), a sek. 0 opisuje, że zszedł poza kadrem. |
| 3. Krzesła | TAK | Krzesło sąsiadki jest odsunięte, jak na `UJ7-01`. Krzesło Marty jest przysunięte. W sek. 3 karty nie ma sprzeczności. |
| 4. UJ9-10 w ANALIZA | TAK | Status „gotowe” (S06-006_v4, okno 1,50–7,65). |
| 5. Pozostałe z r1 | **NIE** | Stem efektów v3 bez zmian (sha `781c0f54…`), pomiary zgodne. A0.4 jest identyczne z wersją sprzed `8c3754e` (diff = 0). Telefonu ściennego brak. Jest jednak nowa negacja: blok 32, prompt klatki KOŃCOWEJ (linia 1105): „…pulled-back empty chair, **which she does not touch**…”. |
| 6. Allowlista, sekrety | TAK | Zmiany są tylko w 5 plikach i `narzedzia/macierz_zaleznosci.py`. Skrypt importuje tylko `re` i `sys`, czyta i zapisuje pliki lokalne, nie łączy się z siecią. Brak sekretów i identyfikatorów modeli. |

## Poprawka (jedna)

Blok 32, klatka końcowa: zamienić „which she does not touch” na sformułowanie pozytywne, np. „with a small gap of air between her and the chair”. Następnie ponownie sprawdzić prompty 30–45 grepem na negacje.

## Uwagi (do poprawienia w tej samej rundzie, bo dotyczą tematu)

W `ANALIZA_gotowosci_scena8_PSE_Ares.md` zostały aktywne zapisy sprzed r2:

- l. 89: „krzesło wsunięte” (puste stanowisko);
- l. 94: „second row”;
- l. 101: „Tomek far back in front of the screen” i „Tomek startuje tam, gdzie był w UJ9-01”;
- l. 161 (R10): trasa „wolne przejście przy oknach i wolny pas przed telebimem”.
