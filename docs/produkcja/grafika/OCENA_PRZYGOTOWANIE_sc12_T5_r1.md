# OCENA PRZYGOTOWANIE-sc12-T5 — runda 1 (commit a93da52)

Evaluator: AutoBot, adwokat diabła. Wszystko sprawdzone moimi poleceniami.

**Werdykt: FAIL** (jedna konkretna poprawka, reszta PASS)

## Błąd blokujący
- **F1: geometria UJ14-06/07 (blok 20, karta T−5 A0.3 pkt 2, w. 179 i 291).** Polecenie mówi: „profile, face turned to frame-LEFT” oraz „RIGHT hand … at her RIGHT ear (the ear nearer the camera)”. Na `KAROLINA_19_profil_lewo.jpg` przy profilu w lewo kadru do kamery zwrócone jest LEWE ucho i lewe ramię. Tabela bloku podaje też „kamera z jej prawej strony”, a to daje profil w PRAWO. Błąd był już w karcie sprzed zmian, ale A0.3 pkt 2 deklaruje sprawdzenie osi i go nie poprawia. Poprawka: profil w prawo kadru (kamera z prawej, prawe ucho bliżej kamery) albo telefon przy dalszym uchu. Trzeba ujednolicić blok 20, kartę, A0.3 i pkt 4.3 briefu.

## Sprawdzone: PASS
1. Diff obejmuje tylko 7 plików z allowlisty. Kopie są identyczne z a93da52~1. W kartach zmieniły się tylko A0.3 i nagłówek z /tmp. Telefon wg D-T7-7 zgadza się z filmem sc. 2: w 40 s widać ramę różowo-miedzianą, w 47 s jasnoniebieski tył. Rękawy do połowy przedramienia też zgadzają się z filmem i referencją. Akcja bez zmian.
2. Wyniki silencedetect −35/−40 dB: 005_v2 0,21–1,24; W05-001 ma pauzy 4,02–4,27, 5,78–6,35, 8,89–9,44, 11,09–11,51 i mowę do 11,98. Zgadza się to z A0.3. Pliki `_v2` to wersje obowiązujące.
3. Jest 20 bloków ujęć, 3 bazowe i 0 końcowych. Bloki 1, 8, 13, 14 i 19 zgadzają się ze scenariuszem L1663–1733. Wiek postaci: 38, 19 i ok. 50, wszystkie referencje istnieją. Na ekranach nie ma liter.
4. Moja macierz zbudowana z treści promptów zgadza się z nagłówkami wszystkich 23 bloków, z sek. 6, z A0.3 obu kart, z analizą i z krokiem 5 instrukcji. Mam 11 plików `_DOMYSLNY`. T5-D4 nie jest blokadą, bo referencje M16 istnieją (5 widoków), a M08 ma 5 widoków. Inaczej niż w P3-D1, podobnie jak w S11-D2.
5. Przeczenia w częściach pozytywnych promptów: 0.
6. Wymagania z OCENA_KLATEK_sc7_sc8 są w każdym bloku (FIDELITY, RULES).
7. Instrukcja zawiera ECHO-219, „brief wins” i folder wyników. Sprawdziłem 10 z 54 URL: wszystkie zwracają 200.
8. Koszt: 73 + 44 = 117 s, 117 × 0,0675 = 7,90 USD; wariant 109 s = 7,36 USD.
9. RZ-06 to realna sprzeczność. W sc. 14 (T−5) jest „Po wczoraj: nic”, a wstawka T−5 pokazuje wiadomość z 09:47 tego samego dnia. Odnotowane.
10. W plikach nie ma sekretów, /tmp, /home ani identyfikatorów API.

## Uwagi
- N1: E01-S09-003 ma wdech 0,14–0,24 s (szczyt −33 dB), więc „0,54 s ciszy” to przybliżenie. W 008_v2 przy d=0,05 „Co?” zaczyna się od ok. 0,37 s, a nie od 0,50 s.
- N2: w M16 widać pusty fotel i krzesło obrotowe (V-42), sek. 2.4 ich nie omawia.
- N3: w analizie brakuje zdania wyjaśniającego, że T5-D4 i S12-D1 to nie P3-D1 (jak N1 w sc11_r1).
- N4: bloki 2 i 4–7 dołączają B1 jako tło (ściana lub lampa). Zależność pośrednia jest pomijalna, ale warto ją dopisać.
