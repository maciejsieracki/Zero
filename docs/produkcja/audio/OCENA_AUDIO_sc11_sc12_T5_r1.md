# Ocena — AUDIO-sc11-sc12-T5, runda 1 (commit 8a7db2b)

Data: 2026-12-09. Rola: Evaluator (adwokat diabła). Zakres: ECHO-221, tylko dialogi. Mierzyłem własnym kodem
(numpy: ramki 10 ms i progi −35/−40 dBFS; ffmpeg `ebur128=peak=true` i `silencedetect`). Skryptów Operatora nie uruchamiałem.

## Werdykt: **PASS-WITH-NOTES**

GOAL jest spełniony: 15 z 15 kwestii, poziomy, TP, brak limitera, pary ≤ 1 s. Uwagi U1–U4 wymagają decyzji właściciela
albo aktualizacji kart. Żadna nie łamie granic.

## 1. Inwentarz

- Scenariusz L1622–L1733: sc. 11 ma 5 kwestii, sc. 12 ma 9, T−5 ma 1. Razem 15, teksty w osi JSON są zgodne ze scenariuszem.
  Wersje obowiązujące są zgodne z kartami: S07-002_v2 i S07-005_v2 (sc. 7 A0.3 pkt 7), S09-005_v2 i S09-008_v2 (sc. 9 A0.3 pkt 8),
  W05-001_v2 (T5 A0.3 pkt 8).
- **Stary S09-009:** zrobiłem 1 wywołanie STT (scribe_v1). Wynik: **„Jest.”**, czyli Operator ma rację. Plik ma też urwany ogon: ostatnie 10 ms
  to **−26 dBFS**.
- **S09-009_v2:** 1,12 s. Mowa trwa 0,19–0,80 s przy progu −35 dB i 0,19–0,85 s przy −40 dB. Ogon ma −80,7 dBFS. Akustycznie jest to
  samogłoska dźwięczna, po której przychodzi szczelinowe [ts], co pasuje do „Jedz”.

## 2. Poziomy (pliki końcowe)

| | sc. 11 | sc. 12 | T−5 |
|---|---|---|---|
| Długość | 71,125 | 53,083 | 44,000 |
| LUFS (cały plik, flac / mp3) | −20,6 / −20,9 | −20,8 / −21,0 | −20,5 / −20,8 |
| TP flac / mp3 [dBTP] | −2,8 / −3,1 | −4,7 / −5,0 | −4,0 / −4,3 |

- Kanały są identyczne (dual mono). Ścieżka ma 48 kHz, mp3 ma 192 kb/s.
- Limitera nie ma. W skrypcie nie ma `alimiter`, `loudnorm` ani kompresora, a TP ≥ 1,8 dB poniżej progu wyklucza obcinanie.
- Kwestie od 1 s wzwyż mają −20,3…−20,5 LUFS. Krótkie słowa (0,6–0,7 s) mają przy pomiarze samego okna mowy −18,3…−19,9.
  Bloki 400 ms są tu dłuższe niż słowo, więc to artefakt metody, a nie błąd.
- „Cicho” −1,5 dB ma podstawę w scenariuszu: S07-004 „(bardzo cicho)” i S09-006 „(cicho)”. Precedens jest w sc. 7/8 (FC: „cicho” −1,5 dB).
  Moje pomiary: −21,3 i −21,8. Zastrzeżenie: „bardzo cicho” i „cicho” dostały tę samą korektę.

## 3. Długości i tempo

- Przycinanie zapasu w parach jest zgodne ze wzorcem sc. 7/8 (`PELNE_AUDIO_sc7_sc8_runda1.md` sek. 2, FC PASS).
- Przerwy pytanie→odpowiedź (silencedetect −50 dB; w nawiasie próg −40):
  - sc. 11: 0,48 (0,66) / 0,70 (0,73) / 0,97;
  - sc. 12: 0,62 / 0,62 / 0,71 / 0,75 / 0,66 / 0,69.
  - Wszystkie są ≤ 1 s.
- Dodatkowe pary UJ16-05→06 i 08→09 (przerwanie „…to nie…”) to czysta wymiana zdań, więc ECHO-172 obowiązuje. Skrócenie jest poprawne.
- Każda kwestia mieści się w swoim klipie z osi.
- Ujęcia bez mowy są 1:1: UJ12-01/06/09–13, UJ16-01/03/12–14 i całe T−5. Akcja UJ16-08 0–4,5 s też jest 1:1.
  Na granicach klipów cisza cyfrowa ma −240 dBFS.
- **U1, karty:**
  - sc. 9, sek. 6, kolumna „W montażu”: było 57,1 s, ma być **53,1 s**. Karta przewidywała też skrócenie ujęć bez mowy
    (UJ16-03/12/13/14 do 3 s), co jest sprzeczne z ECHO-176 → poprawić na 4 s.
  - sc. 7, sek. 6: dopisać montaż **71,1 s**.
  - UJ16-11: zmienić na `E01-S09-009_v2`, okno 1,50–2,16.
  - Okna przeliczyć ze stemu (ECHO-213). Odchyłki do +0,14 s: UJ12-07 3,03 wobec 2,89, UJ12-04/05 13,92 wobec 13,80.
    Operator podał ±0,1 s, więc zaniżył.
  - Koszt generowania się nie zmienia (79/73/44 s). Opcjonalnie można skrócić UJ16-04/05/09/10 z 5 do 4 s, co daje ok. 0,27 USD.
    Decyzja należy do karty.

## 4. T−5 (U2)

W nagraniu pauza między zdaniami trwa 0,30 s. W ścieżce jest **1,82 s** (−50 dB), a w osi 2,27 s. To sztuczna dziura w ciągłym
monologu na cięciu.

Technicznie poprawne jest **zachowanie naturalnej pauzy (0,3–0,6 s) i dopasowanie klipów**, a nie wstawianie ciszy. Propozycja:
UJ14-02 out ≈ 7,3 s (mowa przy −40 dB kończy się w 7,04 s klipu), UJ14-03 in ≈ 0,7–1,0 s. Plik skróci się do ok. 42,3 s.

ECHO-172/176 nie obejmują monologu, więc decyzję podejmuje właściciel. Rekomenduję dopasować klipy.

## 5. Wycięcia (U3)

- **S09-003:** usunięty jest wdech 0,09–0,30 s pliku (ok. −35 dBFS, bezdźwięczny). Cięcie w 0,38 s wypada w ciszy −47 dBFS, mowa
  zaczyna się w 0,51 s. Karta N1 r2 na to pozwala („wycinany z odsłuchu”).
- **S09-008_v2:** odcinek 0,08–0,27 s ma −11 dBFS i szum szczelinowy bez dźwięczności. Brzmi jak bezdźwięczne „C(o)”, czyli
  zdublowany atak, a nie wdech. Cięcie w 0,32 s wypada w ciszy −41 dBFS. „Co?” zaczyna się w 0,37 s (−20 dBFS) i w ścieżce
  startuje w 36,25 s, więc **słowo nie jest ucięte**. Odsłuch zostaje u właściciela.

## 6. Higiena (U4)

- Commit zawiera 16 plików, wszystkie nowe (A). Nadpisań nie ma, największy plik ma 2,3 MB.
- Sekretów w diffie nie znalazłem.
- Allowlista jest zachowana: commit nie zawiera kart, briefów ani DECYZJE.
- Odsłuch czeka dla: S07-002_v2, S07-005_v2 (S11-D6), S09-005_v2, S09-008_v2 i S09-009_v2.
