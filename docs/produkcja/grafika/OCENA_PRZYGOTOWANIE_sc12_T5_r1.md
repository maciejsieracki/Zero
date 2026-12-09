# OCENA PRZYGOTOWANIE-sc12-T5 r1 (a93da52)

Evaluator AutoBot, własne polecenia. **Werdykt: FAIL** (jedna poprawka).

## F1 — geometria UJ14-06/07
Dotyczy bloku 20, karty T−5 (w. 179, 291) i A0.3 pkt 2. Polecenie mówi: „face turned to frame-LEFT” oraz „RIGHT ear (nearer the camera)”. Przy profilu w lewo (`KAROLINA_19_profil_lewo.jpg`) kamera widzi LEWE ucho. Tabela bloku podaje do tego „kamera z jej prawej”, a to daje profil w prawo. Błąd był już w karcie sprzed zmian, a A0.3 pkt 2 go nie poprawia. Poprawka: profil w prawo kadru albo telefon przy dalszym uchu. Ujednolicić blok 20, kartę, A0.3 i brief 4.3.

## PASS
1. Diff tylko w allowliście. Kopie są identyczne ze stanem sprzed zmian. W kartach zmieniły się tylko A0.3 i nagłówek z /tmp. D-T7-7 zgadza się z filmem sc. 2 (40 s: rama, 47 s: jasnoniebieski tył). Rękawy zgadzają się z filmem i z referencją. Akcja bez zmian.
2. silencedetect −35/−40 dB: 005_v2 0,21–1,24; W05-001 ma pauzy 4,02–4,27 / 5,78–6,35 / 8,89–9,44 / 11,09–11,51, czyli tak jak w A0.3. Pliki `_v2` są obowiązujące.
3. Jest 20 bloków ujęć i 3 bazowe. Bloki 1, 8, 13, 14 i 19 zgadzają się ze scenariuszem. Wiek 38/19/50 zgodny z referencjami. Na ekranach nie ma liter.
4. Moja macierz zbudowana z promptów zgadza się z 23 nagłówkami, z sek. 6, z A0.3 obu kart, z analizą i z instrukcją. Plików `_DOMYSLNY` jest 11. Nie ma blokady: M16 i M08 mają referencje, więc to inna sytuacja niż P3-D1, podobnie jak S11-D2.
5. Przeczenia w pozytywnych częściach: 0.
6. Wymagania OCENA_KLATEK są w każdym bloku.
7. ECHO-219, „brief wins” i folder wyników są w instrukcji. 10 URL zwraca 200.
8. 117 s × 0,0675 = 7,90 USD; wariant 109 s = 7,36 USD.
9. RZ-06 to realna sprzeczność: w sc. 14 jest „Po wczoraj: nic”, a wstawka pokazuje 09:47.
10. Brak sekretów, /tmp, /home i identyfikatorów.

## Uwagi
- N1: S09-003 ma wdech 0,14–0,24 s (−33 dB). W 008_v2 „Co?” zaczyna się od ok. 0,37 s, nie od 0,50 s.
- N2: pusty fotel i krzesło w M16 nieomówione (V-42).
- N3: w analizie brak zdania „T5-D4/S12-D1 ≠ P3-D1”.
- N4: bloki 2 i 4–7 dołączają B1 jako tło; zależność pośrednia pomijalna, ale warto ją dopisać.
