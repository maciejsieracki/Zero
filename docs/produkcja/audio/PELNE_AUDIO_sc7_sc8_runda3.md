# E01 — pełne audio scen 7 i 8, runda 3 (v3)

Data: 2026-12-08. Rola: Operator. Podstawa: ECHO-206 (Q35 = A), ECHO-207 (głos małej Agi), ECHO-208 (Q36 = B, „E-es-a”).
Wynik jako `_v3`. Plików v2 nie nadpisano. Wariant B v2 przeniesiono do `media/audio_scen/E01/odrzucone/`.

## Pliki

| Plik | Co |
|---|---|
| `media/audio_scen/E01/E01_SCENA07_audio_v3.flac` / `.mp3` | sc. 7: wariant A (muzyka także w kuchni od 95,917 s), nowy głos Agi |
| `media/audio_scen/E01/E01_SCENA08_audio_v3.flac` / `.mp3` | sc. 8: S06-006 w wariancie literowanym „E-es-a” |
| `…_stem_{mowa,tlo,efekty,muzyka}_v3.flac`, `…_os_v3.json`, `…_pomiar_v3.json` | stemy, oś montażu, pomiar |
| `zloz_audio_sc7_sc8_v3.py`, `pomiar_audio_sc7_sc8_v3.py`, `gen_glos_agi_v3.py`, `koszt_log_v3.json` | skład, pomiar, generacje, kredyty |
| `media/elevenlabs_nowe/E01/E01-P2-015_v2…v4.mp3`, `E01-P2-017_v2…v4.mp3` | kandydaci i próby głosu Agi |
| `media/elevenlabs_nowe/E01/E01-S06-006_v4.mp3` | kopia `nagrania/E01-S06-006_v3lit_proba1.mp3` (pełna kwestia) |

## Głos małej Agi (ECHO-207)

- **Projekt głosu z opisu został zablokowany.** ElevenLabs zwrócił 403 `blocked_generation` („prompt potentially doesn't follow our
  safety guidelines”), więc nie można stworzyć głosu dziecka z opisu. Zgodnie ze zleceniem nie obchodziłem blokady
  (bez przeformułowań).
- **Biblioteka głosów:** nie ma polskiego głosu dziecka. Wziąłem trzy wielojęzyczne głosy dziecięce (hindi/angielski)
  i nagrałem nimi kwestię P2-015 (`eleven_v4`, pl, stability 0,5, similarity 0,75):

| Kandydat (plik) | voice_id | F0 średnio / mediana [Hz] | STT |
|---|---|---|---|
| v2 (Mithi) | MIl0Flub6Sc9KSkX2A42 | 393 / 397 | „Mama! Papa powiedział, że możemy jutro do parku!” |
| **v3 (Munni) — wybrany** | **VOGEEZj2Kly5dP9LrQy8** | **417 / 417** | j.w. |
| v4 (Piku) | EeQEodFZVtBkjtgK3HBc | 361 / 372 | j.w. (kropka) |
| stare v1 (Kinga, dorosła) | — | 317 / 320 | — |

- P2-017 nagrałem tym samym głosem (Munni) w trzech próbach. v2: STT „Pa, pa.” (to samo co stare nagranie). v3: „Papa!”,
  F0 318. **v4: „Papa! Jutro park?”, F0 338 — wybrana.** Stare P2-017 miało 278 Hz.
- **Uwaga do kryterium F0:** stara, dorosła wersja też przekracza 250 Hz (317 i 278 Hz), bo jest mówiona podniesionym
  głosem. Sam próg F0 nie odróżnia więc dziecka od dorosłej. Nowe nagrania są wyżej o 100 Hz (P2-015) i 53 Hz (P2-017).
- **Brak odsłuchu porównawczego:** nie mogę go wykonać. Podaję tylko liczby. Nie sprawdziłem też, czy w polskiej wymowie
  słychać obcy akcent (STT jest zgodne). Potrzebny odsłuch właściciela.
- Końcówki nagrań: ostatnie 10 ms ma −83,2 dBFS (P2-015 v3) i −83,0 dBFS (P2-017 v4).
- Okna czasowe: nowe kwestie są dłuższe o 0,36 s i 0,37 s. Obie mieszczą się w swoich klipach (UJ8-25 i UJ8-27), więc oś
  się nie zmieniła. Przerwa 015→016 skróciła się z 0,79 s do 0,44 s.

## S06-006 „E-es-a” (ECHO-208)

Plik `odsluch_WY03/E01-S06-006_ESA_wariant_literowany.mp3` to tylko fragment (3,1–5,0 s). Dlatego skopiowałem pełne
nagranie, z którego go wycięto: `nagrania/E01-S06-006_v3lit_proba1.mp3` → `E01-S06-006_v4.mp3`. To ten sam głos co v3.
STT: „Ares cztery milczy od czterdziestu ośmiu godzin. E-esa nie ma kontaktu. Z Piotrem też.” Ostatnie 10 ms: −80,9 dBFS.
Kwestia trwa 6,12 s i mieści się w UJ9-10. Nowe nagranie nie było potrzebne.

## Pomiar v3 (stereo, ta sama funkcja co v2)

| Warunek | sc. 7 | sc. 8 |
|---|---|---|
| Mowa w gotowym pliku / bez muzyki [LUFS] | −20,78 / −20,52 | −20,79 / −20,61 |
| Kontrola sc. 5 v7 w tym samym przebiegu | −20,56 | −20,56 |
| Kwestie (w tym nowe) | −20,5 ±0,0 LU | −20,5 ±0,0 LU |
| Muzyka przed / pod / po [dB wzgl. pliku] | −18,8 / −23,3 (lab i kuchnia) / −18,8 | −18,8 / −23,3 / −18,8 |
| TP flac / mp3 [dBTP] | −1,3 / −1,5 | −2,5 / −2,8 |
| Przerwy w parach dialogowych [s] | ≤ 0,93 (010→011 = 2,89 s: akcja, ECHO-176) | 0,82 / 0,72 |
| Różnica v3 − v2 poza zmienionymi kwestiami | −240 dBFS (bitowo identyczne), długość ta sama | −240 dBFS |

Muzyka sc. 7 po 95,917 s jest obecna i identyczna z wariantem A v2 (różnica stemu: 0). **Informacyjnie:** plik muzyki
kuchni wybrzmiewa ok. 134,4 s. Od ok. 136 s do końca sceny (147,8 s) muzyka jest poniżej −60 LUFS, więc pod „Jutro park.
Obiecuję.” i w zakończeniu jej nie słychać. Tak samo było w v2. Wydłużenie muzyki naruszyłoby warunek „reszta jak v2”,
więc tego nie zmieniałem. To do decyzji.

## Kredyty

Licznik konta: 52 666 → 52 886 = **220 kredytów** (limit 3000). Zużycie: 6 nagrań, 7 kontroli STT, 3 głosy dodane z biblioteki.
