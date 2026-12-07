# Ocena: synchronizacja ust w scenie 5, v6 (MONTAZ-005, runda 5) — Evaluator

**Werdykt: FAIL tylko przez kwestię 005 (UJ3-08).** Kwestie 001 i 013 są naprawione. Reszta reguł przechodzi.

Pliki: `E01_SCENA05_ADAM_UW_Vera_i_Dabrowski_v6.mp4` (108,833 s) oraz podgląd `E01_SCENA05_z_muzyka_podglad_v7.mp4`.

Metoda taka jak w rundzie 4 (`OCENA_usta_scena5_v5.md`):
- korelacja odcinków audio v5 i v6;
- obwiednia RMS w ramkach 10 ms;
- porównanie obrazu klatka po klatce (MAE);
- wycinki ust oglądane ręcznie, klatka po klatce (24 kl/s) albo co 1/12 s.

## Zmiany względem v5
- **Obraz:** identyczny z v5 (MAE = 0), a podgląd v7 = v6.
- **Kwestia 001:**
  - mowa 7,95–8,58 s przesunięta o −83 ms;
  - mowa 8,72–10,12 s przesunięta o +208 ms;
  - pauza przed „Numer…” skrócona z 0,30 do ok. 0,08 s.
  - Wypadł tylko fragment v5 8,60–8,70 s o poziomie −35…−44 dBFS, czyli tło lub oddech, nie słowo.
- **Kwestia 005:** odcinek do 42,74 s przesunięty o −417 ms, końcówka od 43,02 s bez zmian. Pauza w środku urosła z 0,3 do ok. 0,85 s.
- **Kwestia 013:** całość przesunięta o +417 ms.

## 001, klatka po klatce
| Odcinek [s] | Usta | Dźwięk |
|---|---|---|
| 7,83–8,42 | otwarte | mowa 7,90–8,50 |
| 8,458–8,917 | zamknięte | 8,46–8,55 cichnięcie (−8…−16 dB), od 8,60 do 8,88 cisza |
| od 8,958 | otwarte | mowa od 8,90–8,95 |

- Przy zamkniętych ustach mowy jest najwyżej 0,1 s. **Usterka 0,46 s usunięta.**
- Start całej kwestii i jej koniec bez zmian: OK.

## 013, klatka po klatce
- Usta zamknięte do 93,75 s, otwierają się w 93,79 s, a w 93,875 s są szeroko otwarte.
- Dźwięk zaczyna się w 93,75 s, pełną głośność ma od 93,80 s. **Δ ≈ +0,04 s.**
- W pauzie 94,55–94,80 s usta są tylko przymknięte (0,25 s).
- Mowa kończy się w 95,475 s, usta zamykają się ok. 95,45–95,5 s. **OK.**

## 005 (UJ3-08): osobno
Ocena orientacyjna: Vera jest w profilu, usta mają ok. 6 px wysokości.

| Odcinek [s] | Usta | Dźwięk | Wynik |
|---|---|---|---|
| 35,78–36,03 | otwarte | „Tak.” | zgodne (Δ ≈ 0) |
| 36,12–36,45 | zamknięte | cicha mowa (−15…−22 dB) | 0,33 s, poniżej progu |
| 38,37–38,53 | zamknięte | mowa | 0,17 s |
| 39,37–39,70 | otwarte | cisza | 0,33 s |
| 40,45–40,78 | zamknięte | głośna mowa | 0,33 s |
| 41,20–41,45 | otwarte | cisza | 0,25 s |
| **42,37–43,10** | **otwarte** | **cisza** | **0,73 s, FAIL** |
| **43,20–45,0** | **zamknięte do końca ujęcia (45,208)** | **ostatnia fraza 43,28–44,80** | **1,5 s, FAIL** |

Ten sam błąd na końcu był już w v1. W klipie UJ3-08 usta przestają się ruszać ok. 1,75 s przed końcem nagrania kwestii.

**Czy da się to naprawić samym dźwiękiem?** Nie.
- Ruch ust w ujęciu trwa ok. 35,78–43,10 s, z czego ok. 1,1 s to przerwy z zamkniętymi ustami. Czynnej artykulacji jest ok. 6,2 s.
- Mowa netto kwestii to ok. 7,4 s.
- Żadne przesunięcie ani podział nie zmieszczą 1,2 s mowy więcej. Wymagałoby to przyspieszenia mowy o ok. 16% albo wycięcia słów, a to łamie R6.

Możliwe drogi (do decyzji, z kosztem):
- **(a)** Nowy klip UJ3-08 z oknem ust na całe nagranie, ok. 12 s × 0,0675 USD/s ≈ 0,81 USD.
- **(b)** Zmiana obrazu: ostatnią frazę (43,28–44,80 s) położyć na ujęciu, w którym Very nie widać od przodu, np. reakcja Dąbrowskiego. To zmiana montażu obrazu i wymaga zgody.

## R1–R6
| Reguła | Wynik | Pomiar |
|---|---|---|
| R1 odpowiedź ≤ 1 s | PASS | L2 0,96; L4 0,42; L5 0,90; L7 0,86; L8 0,41; L9 0,78; L10 0,59; L11 0,77 s |
| R2 akcja jak v1 | PASS | obraz = v5 = v4. L12 (kiwnięcie): cisza w audio 8,67 → 9,09 s, obraz bez zmian |
| R3 Q21A | PASS z uwagą | jak w rundzie 4 |
| R4 muzyka | PASS | −18,8 / −23,2 / −18,8 dB; rampa 5,5–6,0 s; druga rampa 95,47–95,95 s, czyli od nowego końca 013 |
| R5 usta | **FAIL (005)** | 001 i 013 OK; 002–004 i 006–011 bez zmian względem rundy 4, OK |
| R6 treść | PASS | 13/13 kwestii w kolejności, żadne słowo nie ucięte; tło ciągłe (min. −50 dBFS w miejscach cięć, najdłuższa cisza cyfrowa 22 ms, jak w v5) |
