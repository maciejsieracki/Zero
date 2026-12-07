# Kontrola czasów kwestii — scena 6 (PSE popołudnie, Marta i Karolina) — ETAP 0

Temat: ZERO-E01-S6-WIDEO-007 (ECHO-180, Q23 A). Data: 2026-12-07. Koszt: 0 (pomiar lokalny).

**Metoda.** Skrypt `media/scena5/montaz/kontrola_czasow_S6.py` → `media/scena5/montaz/S6_kontrola_czasow.json`. Każda kwestia
przetworzona tak jak w `zloz_audio_S6_podglad.py` (wycięcie, filtr pasmowy, wzmocnienie do −26/−28 LUFS); położenie w miksie
`S6_audio_podglad_v2.mp3` znalezione korelacją (FFT, ±1 s); początek/koniec mowy = pierwsza/ostatnia ramka 10 ms RMS ≥ −35 dBFS.
Czasy w klipie (K) = czas w scenie (S) − start ujęcia w scenie + wejście wycinka. Porównanie z oknami w kartach (sek. 4, stan
przed kontrolą) i w JSON podglądu (próg szczyt −20/−25 dB). Próg tolerancji: 40 ms.

## 1. Kwestie — początek i koniec mowy

| Kwestia | Postać | Ujęcie | Start pliku w miksie: zmierzony / JSON (s), korelacja | Mowa zmierzona K (s) | Karta przed K (s) | Δ start / Δ koniec (ms) | Wynik | Okno w karcie i spec PO korekcie (K) |
|---|---|---|---|---|---|---|---|---|
| E01-S05-001 | MARCIN | UJ7-02 | 5,40 / 5,40, 0,99 | 1,51–8,28 | 1,50–8,36 | +10 / -80 | **> 40 ms → POPRAWIONE** | 1,51–8,28; spec usta: — (głos zza kadru, usta zamknięte) |
| E01-S05-002 | MARTA | UJ7-03 | 13,34 / 13,34, 1,00 | 1,50–4,32 | 1,50–4,46 | +0 / -140 | **> 40 ms → POPRAWIONE** | 1,50–4,32; spec usta: 1,50–4,32 |
| E01-S05-003 | MARTA | UJ7-05 | 25,78 / 25,78, 1,00 | 1,50–3,19 | 1,50–3,24 | +0 / -50 | **> 40 ms → POPRAWIONE** | 1,50–3,19; spec usta: 1,50–3,19 |
| E01-S05-004 | KAROLINA | UJ7-06 | 28,58 / 28,58, 0,99 | 1,57–4,54 | 1,50–4,70 | +70 / -160 | **> 40 ms → POPRAWIONE** | 1,57–4,54; spec usta: — (głos zza kadru) |
| E01-S05-005 | MARTA | UJ7-07 | 33,04 / 33,04, 1,00 | 1,51–2,66 | 1,50–2,68 | +10 / -20 | OK | 1,51–2,66; spec usta: 1,50–2,66 |
| E01-S05-006 | KAROLINA | UJ7-08 | 35,26 / 35,26, 1,00 | 1,50–7,38 | 1,50–7,44 | +0 / -60 | **> 40 ms → POPRAWIONE** | 1,50–7,38; spec usta: — (głos zza kadru) |
| E01-S05-007 | MARTA | UJ7-09/10 | 45,22 / 45,22, 1,00 | 4,50–6,16 | 4,50–6,22 | +0 / -60 | **> 40 ms → POPRAWIONE** | 4,50–6,16; spec usta: 4,50–6,16 |
| E01-S05-008 | KAROLINA | UJ7-11 | 48,00 / 48,00, 0,99 | 1,51–5,74 | 1,50–5,76 | +10 / -20 | OK | 1,51–5,74; spec usta: — (głos zza kadru) |
| E01-S05-009 | MARTA | UJ7-12 | 53,14 / 53,14, 1,00 | 1,51–5,48 | 1,50–5,50 | +10 / -20 | OK | 1,51–5,48; spec usta: 1,50–5,48 |

Położenie każdej kwestii w miksie zgadza się z JSON co do 1 ms (korelacja 0,991–0,999) — audio nie było przesuwane.
Rozbieżności wynikały z innego progu w podglądzie (koniec = ostatnia ramka ≥ szczyt −25 dB, okno karty = mowa + zaokrąglenia);
po korekcie karta i spec mają wartości zmierzone, więc rozbieżność po korekcie = 0 ms dla wszystkich 9 kwestii.

## 2. Segmenty mowy (przerwy ≥ 0,15 s) — momenty słów używane w kartach i promptach

| Kwestia | Ujęcie | Segmenty zmierzone K (s) | Zmiany w karcie (było → jest) |
|---|---|---|---|
| E01-S05-001 | UJ7-02 | 1,51–3,50; 3,70–4,26; 4,98–8,28 | „jak myśleliśmy” 3,74–4,50 → 3,70–4,26; koniec 8,36 → 8,28; „zgody na odłączenie” 6,86–7,88 wewnątrz ciągłej frazy — progiem niemierzalne, bez zmian |
| E01-S05-002 | UJ7-03 | 1,50–2,37; 3,08–4,10; 4,28–4,32 | okno 1,50–4,46 → 1,50–4,32; „pół godziny” do 2,58 → 2,37; pauza 2,58–2,98 → 2,37–3,08; „Sprawdzę” 2,98 → 3,08 |
| E01-S05-003 | UJ7-05 | 1,50–2,18; 2,70–3,19 | „Co tam?” 2,70–3,24 → 2,70–3,19 („Hej” 1,50–2,18 zgodne) |
| E01-S05-004 | UJ7-06 | 1,57–2,02; 2,21–3,37; 3,54–4,11; 4,46–4,54 | okno 1,50–4,70 → 1,57–4,54; fraza 1 do 3,42 → 3,37; fraza 2 3,54–4,70 → 3,54–4,54 |
| E01-S05-005 | UJ7-07 | 1,51–2,66 | bez zmian (Δ ≤ 20 ms) |
| E01-S05-006 | UJ7-08 | 1,50–2,06; 2,29–3,26; 3,52–4,94; 5,41–7,38 | okno do 7,44 → 7,38; „ten wielki z wodospadem” 3,48–5,02 → 3,52–4,94; cisza Marty 4,06 → 4,12 s |
| E01-S05-007 | UJ7-09/10 | 4,50–4,91; 5,48–6,16 | okno 4,50–6,22 → 4,50–6,16; „I co?” do 4,86 → 4,91; pauza 4,86–5,46 → 4,91–5,48; „Przypomina?” 5,46–6,12 → 5,48–6,16 |
| E01-S05-008 | UJ7-11 | 1,51–1,98; 2,59–3,50; 4,35–4,77; 5,03–5,74 | „Nie wiem.” 1,50–2,14 → 1,51–1,98; „wszystko dobrze?” 4,98–5,72 → 5,03–5,74 |
| E01-S05-009 | UJ7-12 | 1,51–2,04; 2,44–3,69; 4,44–5,48 | „Idź oglądać wystawę.” do 3,66 → 3,69; pauza 3,66–4,50 → 3,69–4,44; „Dobranoc kochanie” od 4,50 → 4,44 |

## 3. Długości klipów i wycinki

| Ujęcie | Klip (s) | Wycinek K (s) | Mowa w wycinku | Uwagi |
|---|---|---|---|---|
| UJ7-02 | 12 | 0,00–8,90 | tak | mowa K 1,51–8,28 |
| UJ7-03 | 9 | 1,00–9,00 | tak | mowa K 1,50–4,32 |
| UJ7-05 | 5 | 0,50–3,90 | tak | mowa K 1,50–3,19 |
| UJ7-06 | 7 | 1,10–5,50 | tak | mowa K 1,57–4,54 |
| UJ7-07 | 5 | 1,10–3,30 | tak | mowa K 1,51–2,66 |
| UJ7-08 | 10 | 1,10–8,00 | tak | mowa K 1,50–7,38 |
| UJ7-09/10 | 8 | 1,00–6,80 | tak | mowa K 4,50–6,16 |
| UJ7-11 | 9 | 1,10–6,30 | tak | mowa K 1,51–5,74 |
| UJ7-12 | 9 | 1,10–9,00 | tak | mowa K 1,51–5,48 |

Długości klipów bez zmian (14 klipów, 96 s); każda kwestia mieści się w swoim wycinku z zapasem ≥ 0,4 s na wejście/wyjście.
Długość sceny 73,7 s bez zmian.

## 4. Ślad korekty

- `docs/produkcja/wideo/KARTY_UJEC_scena5.md` sek. 4: wartości poprawione, oznaczone **[E0]** (z wartością „było”), notka pod nagłówkiem sek. 4.
- `media/scena5/spec_S6_flash480.json` (budowany `media/scena5/zbuduj_spec_S6.py`): okna ust i pauzy wg kolumny „po korekcie”.
- Scenariusz (blok „SCENOPIS WG AUDIO — ZMIERZONY (ECHO-156)”) nie był zmieniany (chroniony MANIFEST.sha256); jego okna są
  szersze o 20–160 ms na końcu — do naniesienia przy najbliższej zmianie scenariusza. Źródłem dla wideo są karty i spec.
- Wynik binarny ETAP 0: **PASS** — po korekcie 0 rozbieżności > 40 ms.

## 5. Po generowaniu i montażu (ETAP 1–2)

- Klipy: 14 × `media/scena5/wideo/UJ7-xx_v1.mp4`, koszt faktyczny **6,4954 USD** (limit 7,00; log `S6_wideo_koszt_log.json`), 0 ponowień.
- Usta w obrazie (`pomiar_ust_S6.py`: udział ciemnych/jasnych pikseli w ROI ust; kontrola krzyżowa ścieżką dźwięku generatora)
  były w klipach przesunięte względem okien: UJ7-03 −0,33 s, UJ7-05 +0,96 s, UJ7-07 +0,83 s, UJ7-09/10 +0,38 s (druga fraza +0,77),
  UJ7-12 0 / +0,17 / +0,38 s dla trzech fraz. Korekta w montażu `zloz_S6_v1.py` bez ruszania osi sceny: przesunięty wycinek
  obrazu w klipie (UJ7-03, -05, -07, -09/10) + przesunięte części kwestii w ciszy wewnątrz kwestii (002: druga fraza −0,347;
  003: „Co tam?” +0,35; 007: „Przypomina?” +0,40; 009: +0,167 i +0,375). Inne kwestie nie ruszone.
- Wynik (`S6_v1_kontrola_ust.json`, film gotowy): przesunięcie początku kwestii usta–mowa: 002 +58 ms, 003 +17, 005 +57,
  007 −50, 009 −43 ms (wszystkie frazy ≤ 58 ms). Uwaga: w 005, 003 i 009 usta zamykają się wcześniej niż koniec dźwięku
  (korelacja −170…−250 ms) — generator mówił krócej niż nagranie.
- UJ7-08: od K 7,21 generator dał otwarte usta i wytrzeszcz (westchnienie) — cięcie do UJ7-09/10 przesunięte z S 41,8 na 41,0
  (dźwięk bez zmian). UJ7-13: przy przełknięciu (S ok. 62,7–63,0) usta lekko się rozchylają — zostawione, opisane.
- Efekty dopasowane do obrazu: wibracja od rozświetlenia ekranu (UJ7-04 K 1,04, nie 0,2), słuchawki na blat (UJ7-03 K 7,875),
  telefon na blat (UJ7-14 K 0,45).
- Muzyka (`miks_muzyka_pod_scene.py`, pierwsza 5,51, ostatnia 57,555): odczyt −6,01 / −10,52 / −6,01 dB = 50/30/50.
