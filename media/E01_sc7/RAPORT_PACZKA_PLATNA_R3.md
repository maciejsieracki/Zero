# Raport: paczka płatna r3 (sceny 7 i 8)

Status: niezatwierdzony do czasu Evaluatora i FC (ECHO-314). Klatki oglądane tylko pod kątem awarii; nie ocena. Jedno wywołanie na ID, sufiks `_r3`, bez nadpisań.

## Kod (0 USD)
- `zbuduj_spec_sc7.py` i `zbuduj_spec_sc8.py`: sufiks `_r1.._r9` był już dozwolony; dodano słownik `DOPISEK_R3` (UJ8-03, UJ8-30, UJ9-10). Dopisek r3 ZASTĘPUJE dopisek r2 (nie sumuje się). Bramki, SHA, ECHO-263 bez zmian.
- Testy bez sieci: `test_bramka_klatek.py` 37 OK (exit 0), `test_sc8.py` 31 OK (exit 0); dodano po jednym teście r3. Macierz DIFF RAZEM = 0, skan zestawu exit 0.

## Koszt i pliki
| ID | s | USD | SHA-256 (16) |
|---|---|---|---|
| UJ8-03_r3 | 14 | 0,945 | 9a2c7dbc5e13669b |
| UJ8-30_r3 | 4 | 0,270 | 83ea6c9a0417da4d |
| UJ9-10_r3 | 8 | 0,540 | 32b477abe2781a83 |

Razem 1,755 USD (limit 1,95). ffprobe: 854x480, 24 kl./s, bez audio; długości 14,04, 4,04 i 8,04 s.

## Uwagi z klatek (bez oceny)
- UJ8-03: jeden pokój, bez cięcia; na klatkach 1 s nie widać żółtego prostokąta ani „X”. Vera w pierwszych sekundach ma dłoń z kredą przy tablicy (jak START), później opuszcza rękę.
- UJ8-30: ten sam pokój, bez cięcia; kadr na Verze (ojca i dziecka w kadrze nie widać).
- UJ9-10: jeden kadr, ten sam pokój, bez cięcia; usta do pomiaru na zbliżeniach (zlecenie: start 0,4 s, ciągły ruch do ok. 4,7 s, potem do ok. 7,6 s; okno karty to 1,5-7,65 s, więc start 0,4 s jest przed oknem karty, zgodnie ze zleceniem).

## Propozycja zdania do karty UJ8-30 (karty nie edytowano; decyzja właściciela)
„Vera patrzy na dziecko tulone przez ojca; ciepły, miękki uśmiech pojawia się w pierwszej sekundzie i jest utrzymany do końca ujęcia (ulga i czułość, oczy wilgotne, bez żałoby).”

`*.task.json` nie commitowane.
