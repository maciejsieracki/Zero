# EVAL SC7 wideo, runda 2

**Werdykt: PWN** (jedna poprawka opisowa, koszt i fabuła bez zastrzeżeń).

## Poprawki r1
1. **UJ8-09, nieuczciwy opis.** Plik `media/elevenlabs_nowe/E01/E01-P2-006_v2.mp3` ISTNIEJE w repo (git ls-files; commit 0a112aa, 15 KB). Zgłoszenie operatora jest błędne. Miks v6 (os_v6.json) go używa, a OCENA_DOGRANIA daje PASS (Vera 5/5). Karta jest sprzeczna sama ze sobą: A0.2 (l. 39, 61) mówi "BRAK AUDIO, głos Tomka", A0.4 (l. 97, 124) "jest v2, 1,28-1,83". "Głos Tomka" dotyczy starego pliku 031. SC7_DZWIEK_MONTAZ i DO_DECYZJI pkt 2b powielają nieaktualny stan ("28 z 29", "plik to głos Tomka"). Do poprawy: UJ8-09 ma nagranie v2 (PASS), czeka tylko na decyzję Q25. Zdjąć twierdzenie "głos Tomka".
2. Rozdział pkt 2 (język UJ8-25..27, głos UJ8-09 osobno): zgodny z kartą co do struktury.
3. Wariant A 11,57 (172 s x 854 x 480 x 24/1024 x 7,00/mln) = 11,6: przeliczone, zgodne z budget_guard.

## Niezależnie
- Fabuła i dialogi: diff karty vs kopia to tylko dopiski SC7-WIDEO, kwestie bez zmian.
- B: 172 x 0,2311 = 39,75; C: 29 s x 0,0675 = 1,96. Zgodne.
- Wizualnie 6 ujęć (07 S+K, 09, 15 K, 18, 27 S+K): zgodne z kartą (drzwi z lewej, K1b, stolik z lampą, Aga przy Verze, wydruk na stole).
- Pytania do właściciela (koszt, język, dźwięk, bramka, drzwi): kompletne i zrozumiałe, po korekcie pkt 2b.
