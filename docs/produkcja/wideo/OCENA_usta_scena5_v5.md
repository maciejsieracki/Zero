# Ocena: synchronizacja ust w scenie 5, v5 (MONTAZ-005, runda 4) — Evaluator

**Werdykt: FAIL** (R5: trzy kwestie z odcinkiem ≥ 0,4 s albo przesunięciem > 0,15 s; R1–R4 i R6 bez zastrzeżeń)

Pliki: `E01_SCENA05_ADAM_UW_Vera_i_Dabrowski_v5.mp4` (108,833 s) i podgląd `E01_SCENA05_z_muzyka_podglad_v6.mp4`.
Punkty odniesienia: v1 (134,0 s) i v4.

Metoda, wszystko mierzone od zera:
- Pliki kwestii (lista z `S5_audio_podglad.json`) odszukane korelacją w audio v1, v4 i v5.
- Obwiednia RMS w ramkach 10 ms.
- Obraz porównany klatka po klatce metodą MAE (v5↔v4 i v5↔v1).
- Usta: wycinki twarzy klatka po klatce (24 kl/s, a dla długich kwestii co 0,1 s), oglądane ręcznie. Sama korelacja nie wystarcza.

Wycinki zostały w scratchpadzie sesji: `ewal_s5_v5/fr/`.

## Co zmieniła v5 względem v4
- Obraz identyczny z v4: MAE = 0 we wszystkich 2612 klatkach. Podgląd v6 ma ten sam obraz co v5.
- Audio przesunięte w czterech kwestiach:
  - 001: fraza podzielona w ciszy po „Przepraszam…” (poziom v4 w punkcie podziału −51…−54 dBFS, czyli samo tło). Reszta kwestii jest o +1,083 s później.
  - 002: −83 ms.
  - 003: +83 ms.
  - 008: +83 ms.
- Pozostałe kwestie bez zmian (przesunięcie 0, r ≈ 1,00).

## Pierwsza kwestia Very (001), co 0,1 s, a tam, gdzie trzeba, klatka po klatce
- Usta:
  - 5,5–5,79 s: zamknięte.
  - 5,83 s: rozchylają się.
  - 5,875–6,79 s: otwarte.
  - 6,83–6,92 s: półotwarte.
  - 6,96–7,79 s: zamknięte.
  - 7,83 s: rozchylają się.
  - 7,96–8,42 s: otwarte.
  - **8,46–8,92 s: zamknięte (12 klatek).**
  - 8,96–11,05 s: otwarte. Tu jest tylko krótkie przymknięcie, a 10,0–11,0 s cały czas otwarte.
  - Od 11,08 s: zamknięte.
- Dźwięk:
  - 6,00–6,74 s: „Przepraszam…”.
  - 6,75–7,95 s: tło.
  - 7,95–10,15 s: mowa.
  - 10,15–10,45 s: pauza.
  - 10,45–11,15 s: „Numer…”.
- Wynik:
  - Start: usta otwarte od 5,875 s, dźwięk od 6,00 s, czyli Δ ≈ −0,13 s (OK).
  - Druga fraza: Δ ≈ 0 s (OK).
  - Koniec: 11,15 s wobec 11,08 s (OK).
  - **8,46–8,92 s: głośna mowa (−1…−5 dB względem szczytu) przy zamkniętych ustach, 0,46 s → narusza R5.** W v4 taki odcinek trwał ok. 0,9 s, więc jest poprawa, ale nie do progu.

## R5: pozostałe kwestie
Start mowy wg obwiedni miksu; usta wg pierwszej klatki z otwarciem.

| Kwestia | Twarz | Start dźwięku / ust [s] | Δ | Dźwięk bez ust (najdłużej) | Wynik |
|---|---|---|---|---|---|
| 002 studentka | zbliżenie | 14,92 / 14,875 | +0,05 | 0,24 (koniec 17,29→17,53) | OK |
| 003 Vera | półzbliżenie | 18,50 / 18,46–18,58 | ≤ 0,09 | 0,10 | OK |
| 004 Dąbrowski | plan średni | 34,41 / 34,458 | −0,05 | — | OK |
| **005 Vera** | **profil, mała twarz (pomiar orientacyjny)** | **36,20 / 35,79** | **+0,41 (usta przed dźwiękiem)** | „Tak.” 36,20–36,45 przy ustach zamkniętych; 40,45–40,8 to samo | **FAIL** |
| 006 Dąbrowski | zbliżenie | 45,85 / 45,79 | +0,06 | 0,30 (46,33–46,6) i 0,30 (48,04–48,35) | OK, uwaga |
| 007 Dąbrowski | plan średni | 59,80 / 59,917 | −0,12 | — | OK |
| 008 Vera | zbliżenie | 63,45 / 63,50 | −0,05 | 0,2 (wybrzmienie) | OK |
| 009 Dąbrowski | zbliżenie | 64,92 / 64,958 | −0,04 | ok. 0,3 (65,7–65,9) | OK |
| 010 Vera | zbliżenie | 75,07 / 75,083 | −0,01 | 0,2 | OK |
| 011 Dąbrowski | zbliżenie | 76,78 / 76,79 | −0,01 | 0,30 (79,25–79,55) | OK, uwaga |
| 012 Vera | plan ogólny | — | — | — | niemierzalna |
| **013 Dąbrowski** | **plan ogólny, twarz en face, usta czytelne** | **93,35 / 93,79** | **−0,44 (dźwięk przed ustami)** | **0,44 (93,35–93,79)** | **FAIL** |

Kwestie 005 i 013 nie zmieniły się od v1. To błędy odziedziczone, ale R5 obejmuje całą scenę.

## Pozostałe reguły
| Reguła | Wynik | Pomiar |
|---|---|---|
| R1 odpowiedź ≤ 1 s | PASS | Luki: L2 0,96; L4 0,83; L5 0,90; L7 0,86; L8 0,41; L9 0,78; L10 0,59; L11 0,77 s |
| R2 akcja jak v1 | PASS | Obraz = v4. Odcinki bez dialogu = v1 (MAE 0,00–0,18): 0–6 s, 19,6–35,7 s (mapa, odejście, pukanie, drzwi), UJ3-10, UJ3-17, UJ3-19/20 |
| R3 Q21A | PASS z uwagą | Milczenie po otwarciu drzwi = v1 co do klatki. Pauza przed odpowiedzią studentki ma obraz jak v1. Cisza w audio skróciła się z 4,91 do 3,75 s, bo mowa Very trwa teraz do zamknięcia ust (11,1 s), tak jak ruch ust w v1 |
| R4 muzyka | PASS | Wzmocnienie względem źródła `..._v1_amoll.mp3`: −18,8 dB do 5,5 s, rampa 5,5–6,0 s, −23,2 dB pod dialogiem, rampa 95,0–95,5 s, potem −18,8 dB. Różnica 4,4 dB. Muzyka v6 = v5 (różnica −56 dB) |
| R6 treść | PASS | 13/13 kwestii w kolejności (r 0,81–0,97). Długość mowy = v4. Podział 001 wypada w ciszy, nic nie ucięte. Tło ciągłe (min. −55 dBFS w 6,7–8,0 s; najdłuższa cisza cyfrowa 22 ms, jak w v4) |

## Co poprawić (v6), koszt 0
1. **001:**
   - Podzielić drugą frazę na granicy słów najbliższej spadkowi obwiedni w 8,60–8,70 s (osi v5).
   - Część od tego miejsca do 10,15 s przesunąć o ok. +0,30 s, tak by startowała przy ponownym otwarciu ust (8,958 s).
   - Pauzę 10,15–10,45 s skrócić o tyle samo, żeby „Numer…” zostało na 10,45–11,15 s.
   - Cel: przy zamkniętych ustach (8,46–8,92 s) brak mowy głośniejszej niż −20 dB względem szczytu.
2. **013:** przesunąć kwestię o ok. +0,42 s (10 klatek), start 93,77–93,79 s. Usta poruszają się w 93,8–95,4 s, więc koniec wypadnie ok. 95,48 s. Potem trzeba ponownie zmiksować muzykę: rampa „po ostatniej kwestii” od nowego końca.
3. **005:**
   - Zweryfikować w powiększeniu ×4. Profil daje sygnał: usta otwarte 35,79–36,08 s przed „Tak.”, a pauzy w ruchu ust wypadają ok. 0,4 s przed pauzami w dźwięku.
   - Jeśli to się potwierdzi, przesunąć kwestię o ok. −0,40 s. L4 wyniesie wtedy ok. 0,43 s.
4. Po poprawkach wykonać kontrolę R5 klatka po klatce dla 001, 005 i 013 oraz R1 dla L4 i L12.
