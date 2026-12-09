# OCENA PRZYGOTOWANIE-sc12-T5 r2 (7aa4de2)

Evaluator AutoBot, własne polecenia. **Werdykt: PASS-WITH-NOTES.**

## F1 — zamknięte
Na `KAROLINA_19_profil_lewo.jpg` twarz jest zwrócona w lewo kadru, a widoczne są lewe ucho i lewa ręka. Bloki 19–20 (prompt i negatywy), karta T−5 (sek. 0–5, 7, w. 272–323), A0.3 pkt 2, brief 3 i 4.3, instrukcja w. 43 oraz analiza w. 116 mówią to samo: kamera z jej lewej, telefon w LEWEJ dłoni przy lewym uchu, potem na lewym udzie. Grep „RIGHT hand / prawa dłoń / prawym uchu” znajduje tylko negatywy i widelec z sc. 12. Ciągłość ręki: w sc. 12 (karta `scena9`, w. 118 i 344) od UJ16-13 telefon jest w lewej dłoni, a widelec w prawej. W T−7 (UJ10-07, brief sc9_T7 blok 19) telefon jest w obu dłoniach, więc sprzeczności nie ma. Scenariusz (L1727–1733) nie określa ręki, czyli akcja się nie zmienia.

## PASS
- N1: S09-003 przy −35 dB ma wdech 0,14–0,24, a mowę 0,55–1,11. W 008_v2 jest wdech do 0,26, a „Co?” trwa 0,37–0,92. Okno 1,50–2,06 jest policzone poprawnie.
- N3: zdanie jest w analizie, w. 72.
- N4: moja macierz z dziedziczeniem (8←2, 10←4, 11←5, 3/14←1, 13←12, 17←16) zgadza się z 23 nagłówkami, sek. 6, A0.3, analizą i instrukcją. Bez dopisku jest 5 plików, z `_DOMYSLNY` 18.
- W05 `_v2`: plik ma 11,39 s, mowa trwa ok. 0,03–11,18, a pauzy przypadają na 5,27–5,80, 8,25/8,31–8,65 i 10,20–10,61. Okna 1,50–6,95 i 1,00–6,38 oraz pauzy w klipie 3,52–3,85 i 5,43–5,79 przeliczyłem z offsetów i się zgadzają. Zapas wynosi 1,05 s i 1,62 s. Blokada jest zdjęta spójnie w karcie, analizie i briefie. Koszt 117 s × 0,0675 = 7,90 USD.
- Commit Operatora zmienia 5 plików z allowlisty; pozostałe zmiany to commity AUDIO i FC. Dialog i scenariusz bez zmian. W 24 pozytywnych promptach nie ma przeczeń. 6 URL zwraca 200. W plikach nie ma ścieżek /tmp ani /home ani sekretów.

## Uwagi
- N5: karta T−5, w. 168: „Audio 1 = `E01-W05-001.mp3`” wskazuje stary plik bez odsyłacza do A0.3 pkt 8. Trzeba wpisać `_v2`.
- N6 (N2): sformułowanie o V-42 jest węższe niż sama reguła („kanon lokacji”). Furtki nie otwiera, bo dotyczy tylko M16, ale lepiej cytować kanon lokacji.
- N7 (stan sprzed rundy): S09-003 przy −40 dB kończy się na 1,19, a nie na 1,10. Według zasady późniejszych końców okno to 1,50–2,15.
