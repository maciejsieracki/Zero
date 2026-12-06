# Scena 0 (E01 ADAM, czołówka) — poprawki i zasady na ponowne generowanie

Cel: przy ponownym generowaniu w wyższej jakości nie powtórzyć błędów i zachować wszystko, co właściciel przyjął.
Dosłowne polecenia przyjętych klipów: `PROMPTY_sceny_0.md` (nie kopiuję ich tutaj).
Źródła: `media/scena0/`, `PLAN_sceny_0_1_2_do_akceptacji.md`, `INSTRUKCJA_unikanie_bledow_generowania_wideo.md`, historia gita (`git log -- media/scena0`), wpisy ECHO w `autobot/DECYZJE.md`.
Oznaczenia: **[W]** = uwaga lub decyzja właściciela; **[O]** = moja obserwacja przy przeglądzie plików, właściciel jej nie zgłaszał (do potwierdzenia przed regeneracją).

---

## 0. Status

| Pole | Wartość |
|---|---|
| Plik końcowy (roboczy) | `media/scena0/SCENA0_FINAL_wideo_audio.mp4` |
| Kopia do oglądania | `media/E01_ADAM_do_testow/E01_SCENA00_ADAM_Czolowka.mp4` (identyczna, ta sama suma MD5) |
| Złożenie ze sceną 1 | `media/E01_ADAM_do_testow/E01_SCENA00-01_ADAM_Czolowka_i_Nowy_Swiat.mp4` (2:18,5) |
| Długość, format | 62,0 s; 854×480, 24 kl./s; H.264 + AAC |
| Generator | Seedance 2.5 Flash (`dreamina-seedance-2-5-flash-261115`), 480p, 16:9, styl ANIME, `generate_audio: false`; plansze: Seedream 5.5 (`dola-seedream-5-5-261028`), 2560×1440 |
| Koszt | 7 klipów: 444 744 tokenów, 3,11 USD; 2 plansze ok. 0,08 USD (szacunek) |
| Wersja odrzucona | `media/scena0/SCENA0_wersja1_ZERO_przy_koncu_62s.mp4` (ZERO pod koniec, ok. 50–55 s) |
| Podgląd roboczy | `media/scena0/SCENA0_podglad_wideo_audio_v2.mp4` (50 s, same klipy z audio v2, bez plansz) |
| Akceptacja audio | 2026-12-05, `PLAN_sceny_0_1_2_do_akceptacji.md`: „Audio Sceny 2 i Sceny 0: **ZAAKCEPTOWANE przez właściciela**” → `SCENA0_audio_FINAL.mp3` |
| Akceptacja obrazu | Jawnego cytatu „akceptuję” dla wideo sceny 0: BRAK DANYCH. Pośrednio: korekta kolejności plansz (commit `d78b09c`, 2026-12-05, „korekta właściciela”), potem polecenie ECHO-102 (2026-12-05): „połącz mi w jeden klip scenę zero i scenę pierwszą […] scena zerowa jest sceną zero” — scena 0 wchodzi do zestawu testowego bez dalszych uwag. |

---

## 1. Kolejność montażu (stan końcowy)

Pomiar: wykrywanie cięć (`select=gt(scene,0.25)`) i `blackdetect` na pliku końcowym oraz porównanie klatek (PSNR ok. 45 dB) z klipami źródłowymi. Klipy Seedance mają 6,0417 s (nie 6,000 s), więc w montażu wchodzą w całości i każdy przesuwa następny o 0,04 s.

| # | Ujęcie | Plik źródłowy | Zakres w klipie (s) | Czas w scenie (s) | Plan / kamera | Tryb i obrazy wejściowe | Polecenie |
|---|---|---|---|---|---|---|---|
| 1 | Tytuł „ZERO” | `media/scena0/plansze/ZERO_tytul.jpg` (plansza Seedream) na czerni | — (obraz) | 0–4,0 (wejście 0,3–1,5; zanik 3–4) | plansza, napis na środku | Seedream text-to-image, bez referencji; animacja w ffmpeg | `spec_plansze_tytulowe.json` (`ZERO_tytul`) |
| 2 | S0-01 krzesło, kubek kawy, kurtka | `media/scena0/wideo/S0-01.mp4` | 0–6,04 | 4,00–10,04 | statyczna, bardzo wolny najazd | text-to-video, bez obrazów | [PROMPTY_sceny_0.md#s0-01](PROMPTY_sceny_0.md#s0-01) |
| 3 | S0-02 telefon z czarnym ekranem | `media/scena0/wideo/S0-02.mp4` | 0–6,04 | 10,04–16,08 | statyczna, detal | text-to-video, bez obrazów | [#s0-02](PROMPTY_sceny_0.md#s0-02) |
| 4 | S0-03 pusty murek, Nowy Świat | `media/scena0/wideo/S0-03.mp4` | 0–6,04 | 16,08–22,13 | szeroki, statyczny | referencje: `media/referencje/miejsca/M01_NOWY_SWIAT_MUREK_glowny.jpg` | [#s0-03](PROMPTY_sceny_0.md#s0-03) |
| 5 | S0-04 żółty sweter na fotelu | `media/scena0/wideo/S0-04.mp4` | 0–6,04 | 22,13–28,17 | statyczna, wolny najazd | text-to-video, bez obrazów | [#s0-04](PROMPTY_sceny_0.md#s0-04) |
| 6 | S0-05 żółta teczka na biurku | `media/scena0/wideo/S0-05.mp4` | 0–6,04 | 28,17–34,21 | statyczna, wolny najazd | text-to-video, bez obrazów | [#s0-05](PROMPTY_sceny_0.md#s0-05) |
| 7 | S0-06 mapa sieci energetycznej na monitorze | `media/scena0/wideo/S0-06.mp4` | 0–7,04 | 34,21–41,25 | statyczna, ekran na cały kadr | text-to-video, bez obrazów | [#s0-06](PROMPTY_sceny_0.md#s0-06) |
| 8 | S0-07 pusta ulica Warszawy | `media/scena0/wideo/S0-07.mp4` (klip 9,04 s) | 0–8,75 (przycięty) | 41,25–50,00 | szeroki, statyczny | referencje: `M01_NOWY_SWIAT_MUREK_glowny.jpg` | [#s0-07](PROMPTY_sceny_0.md#s0-07) |
| 9 | Czerń | (`media/scena0/montaz/black4.mp4` — 4 s czerni z montażu; dokładny przepis złożenia: BRAK DANYCH) | — | 50,00–56,08 | czerń, cisza | ffmpeg | — |
| 10 | Karta odcinka „ADAM” | `media/scena0/plansze/ADAM_karta.jpg` | — (obraz) | 56–62 (wejście 1 s, zanik 1,5 s) | plansza | Seedream, referencja `ZERO_tytul` (ten sam krój) | `spec_plansze_tytulowe.json` (`ADAM_karta`) |

Skrypt złożenia obrazu sceny 0 nie jest zapisany w repozytorium (BRAK DANYCH); opis czasów z `PLAN_sceny_0_1_2_do_akceptacji.md`, sekcja „Zamknięcie audio Scen 0 i 2 oraz złożenie Sceny 0”, potwierdzony pomiarem.

---

## 2. Rejestr poprawek

### 2a. Wersje odrzucone i uwagi właściciela

| # | Co było źle | Decyzja właściciela | Jak rozwiązano w wersji końcowej | Co MUSI zostać przy regeneracji |
|---|---|---|---|---|
| 1 | **[W]** Wersja 1 (`SCENA0_wersja1_ZERO_przy_koncu_62s.mp4`): czerń 0–4 s, klipy 4–50 s, tytuł ZERO ok. 50–55 s (zgodnie z planem: ZERO wjeżdża z pustej ulicy), czerń ok. 55–57 s, ADAM 57–62 s. | Korekta właściciela: **ZERO na początku, ADAM na końcu** (commit `d78b09c`, 2026-12-05; dosłowny cytat: BRAK DANYCH, numer ECHO: BRAK). | ZERO 0–4 s na czerni (zamiast samej czerni), czerń 50–56 s, ADAM 56–62 s. Wersja 1 zachowana obok (commit `d917656`). | Kolejność: ZERO → 7 klipów → czerń → ADAM. ZERO i ADAM nigdy razem na ekranie. Planu z `PLAN_sceny_0_1_2…` (S0-08 ZERO na końcu) NIE stosować. |
| 2 | **[W]** Plan „Scena 0 = czołówka” był moją interpretacją (scenariusz nie ma sceny 0). | ECHO-102 (2026-12-05): „scena zerowa jest sceną zero”; nazwy plików `E01_SCENA00_ADAM_Czolowka.mp4` (ECHO-102/103, instrukcja §13). | Plik do testów pod nazwą wg §13. | Nazwa i numer: SCENA00 = czołówka. |
| 3 | **[W]** Lektor w filmie. | ECHO-084: „część scen jest opisem lektora […] bardziej było pod audiobook” → film bez Lektora. | Scena 0 bez głosu, tylko tło + fortepian + pad. | Bez Lektora i bez mowy w czołówce. |
| 4 | Napisy generowane przez Seedance (ryzyko błędnych liter). | Decyzja planu (nie uwaga właściciela): napisy jako osobne plansze Seedream + animacja w ffmpeg. | Plansze sprawdzone („napisy poprawne”, PLAN). | Napisy NIGDY w generatorze wideo; plansze Seedream z poleceniem „spelling exactly the four letters …”, sprawdzić litery przed montażem. |

Innych odrzuconych wersji klipów S0-01…S0-07 nie ma (każdy klip wygenerowany raz, commit `b6e1a11`).

### 2b. Usterki przyjęte bez poprawki — do naprawy przy regeneracji

Właściciel nie zgłaszał usterek obrazu w scenie 0. Poniższe to **[O]** — moje obserwacje z arkusza klatek co 2,5 s; przed regeneracją potwierdzić z właścicielem:

| Ujęcie | Obserwacja | Propozycja przy regeneracji |
|---|---|---|
| S0-04 sweter | Sweter wyszedł musztardowo-żółty, dinozaur bardzo mały (polecenie: „about the size of a fist”), okulary nieczytelne w 480p. W scenie 1 i na referencji `MICHAL_22_glowny.jpg` sweter jest **jasnożółty (pale yellow)**, a dinozaur duży, w okrągłych okularach. Polecenie S0-04 mówi „bright canary-yellow” — niezgodne z poleceniami sceny 1 („pale yellow cable-knit”). | Użyć referencji `MICHAL_22_glowny.jpg` (sam sweter) i opisu stroju przepisanego z referencji (instrukcja §13 rejestru: „opis stroju przepisać z obrazu referencyjnego”). Kanon ECHO-089/090: naszywka dinozaura **z przodu i na plecach**, ta sama wielkość — jeśli sweter na fotelu pokaże plecy, naszywka musi tam być. |
| S0-03 i S0-07 | Oba ujęcia z tej samej referencji `M01_NOWY_SWIAT_MUREK_glowny.jpg` wyszły w prawie tym samym kadrze (murek po prawej na pierwszym planie, ulica w głąb). Plan zakładał w S0-07 „pustą ulicę, szerokie ujęcie”. | S0-07 z innego widoku lokalizacji (`_widok_E/S/W`) albo z referencji bez murka, żeby nie było powtórzenia S0-03 (zasada §3 instrukcji: zmiana kąta = zmiana zdjęcia miejsca). |
| S0-06 mapa sieci | W środku sieci widoczny jasny punkt zbieżności linii; polecenie mówi „One node sits near the center without any highlight”. | Sprawdzić z właścicielem, czy jasny środek przeszkadza (fabularnie węzeł nie ma się wyróżniać). |
| Dryf czasu | Klipy mają 6,0417 s zamiast 6 s; S0-07 startuje w 41,25 s zamiast 41,0 s, więc zdarzenia z polecenia przesuwają się względem nut fortepianu do ok. 0,25 s (np. rozjaśnienie nieba S0-07 ok. 42,25 s, nuta 42,0 s). | Przy regeneracji przycinać każdy klip do pełnych sekund planu (6/6/6/6/6/7/9) albo przeliczyć nuty do faktycznych cięć. |
| Muzyka po zmianie kolejności | Audio nie zmieniono po przestawieniu plansz (ta sama ścieżka w wersji 1 i końcowej — identyczna suma MD5 strumienia audio). Najgłośniejsza nuta (−12 dB, 42,0 s) była planowana pod wejście ZERO na pustej ulicy; teraz pada na samą ulicę. Karta ADAM (56–62 s) jest w ciszy. | Zdecydować z właścicielem: zostawić (zaakceptowane) czy przy regeneracji dać nutę pod ADAM / zmienić akcent w 42 s. |

---

## 3. Jak ma wyglądać (zasady sceny)

- **Styl:** nowoczesne anime, czysta kreska, miękki cel-shading, tło jak w pełnometrażowym anime, 16:9; nastrój spokojny, kontemplacyjny, miękkie naturalne światło. Wspólny początek poleceń jest w `PROMPTY_sceny_0.md` — zachować bez zmian.
- **Ludzie:** w żadnym klipie nie ma ludzi (ani sylwetek), samochodów, rowerzystów. Żadnych napisów, logo, muzyki, mowy z generatora.
- **Ruch:** kamera statyczna lub bardzo wolny najazd; ruchome są tylko drobne elementy (para z kubka, odbicie w telefonie, kurz, liście, niebo, impuls światła na sieci). Przedmioty się nie przesuwają („The cup does not move”, „The phone does not move or light up”).
- **Rekwizyty i ciągłość z resztą odcinka:**
  - kubek: jeden, złamana biel, ⅔ czarnej kawy; krzesło dosunięte do stołu, granatowa kurtka na oparciu, rękaw zwisa po prawej; światło z okna po lewej;
  - telefon: ekran czarny, wyłączony, bez marki, rysa na górnej krawędzi;
  - sweter Michała: zgodnie z referencją `MICHAL_22_glowny.jpg` / `_tyl.jpg` (jasnożółty, warkocze, zielony dinozaur w okrągłych okularach z przodu i taki sam na plecach) — patrz 2b;
  - żółta teczka A4: zamknięta, matowa, bez etykiety, bez widocznych dokumentów (instrukcja §12 p. 8: „żółta teczka bez napisu”);
  - mapa sieci: abstrakcyjna, granatowe tło, jasnoniebieskie/białe linie, nieczytelne etykiety, żaden węzeł się nie wyróżnia.
- **Lokalizacja M01 (Nowy Świat):** S0-03 i S0-07 z referencji miejsca — nigdy bez referencji (rejestr: bez referencji model wymyśla inne kamienice, ECHO-097). Murek w S0-03 pusty: „No person on the wall, no bag, no object”. Jeśli w kadrze są tory i tramwaj — obowiązują zasady sceny 1 (koła na szynach, tor równoległy do kierunku jazdy, ECHO-101); w czołówce tramwaju nie ma.
- **Plansze:** czarne tło, duże białe litery z szerokim odstępem, delikatna poświata, kilka słabych poziomych smug; jedyny tekst to „Z E R O” / „A D A M”. ADAM generowana z referencją ZERO (ten sam krój).

---

## 4. Dźwięk

Plik: `media/scena0/SCENA0_audio_FINAL.mp3` (62 s) = kopia `SCENA0_audio_pelne_v2.mp3` (te same bajty i ten sam JSON). Skrypt: `narzedzia/zloz_audio_scen.py` (gałąź sceny 0). Dźwięk z Seedance nie był generowany (`generate_audio: false`).

| Element | Plik | Czas w scenie | Poziom (szczyt docelowy) |
|---|---|---|---|
| Tło A+C | `media/scena0/tlo/tlo_scena0_A_C_62s.mp3` (A „miasto za szybą” + C „ulica Nowy Świat”, ElevenLabs, generator efektów; dopełnione ciszą do 62 s) | dźwięk od ok. 4,3 s do ok. 51,0 s (pomiar `silencedetect −55 dB`), potem cisza | 0 dB (bez zmiany) |
| Fortepian A4 | `S0_pianino_A4.mp3` | 2,0 (pod ZERO) | −14 dB |
| Fortepian A4 | j.w. | 6,0 | −14 dB |
| Fortepian B♭4 | `S0_pianino_Bb4.mp3` | 11,0 | −14 dB |
| Fortepian A4 (dwie nuty) | `S0_pianino_A4.mp3` | 22,5 i 23,7 | −16 dB |
| Fortepian A4 | j.w. | 31,0 | −18 dB |
| Pad a-moll | `S0_pad_Amoll.mp3` | 29,5–49,5 (wejście 4 s, zanik 3 s) | −30 dB |
| Fortepian A4 | `S0_pianino_A4.mp3` | 42,0 | −12 dB |

- Zdarzenia w poleceniach klipów są ustawione pod nuty (np. S0-01 para „gnie się” w 2,0 s klipu = 6,0 s sceny; S0-02 odbicie w 1,0 s = 11 s; S0-04 kurz w 0,5 i 1,7 s = 22,5 i 23,7 s; S0-05 światło w 3,0 s = 31 s; S0-07 niebo w 1,0 s = 42 s). Zachować to powiązanie przy regeneracji.
- Nieużyte: `tlo_B_pusty_pokoj.mp3`; `SCENA0_audio_pelne_tlo.mp3` (wersja tylko z tłem, przed dodaniem fortepianu i padu — zastąpiona v2).
- Odrzucone: brak zapisanych odrzuceń audio sceny 0 (v2 przyjęta w całości).
- Kontrola pliku końcowego: średnio −38,2 dB, szczyt −12,2 dB.

---

## 5. Uwagi do regeneracji

1. **Wejścia pochodzące z klipów 480p:** brak. Żaden przyjęty klip sceny 0 nie używa klatki z innego klipu (`return_last_frame: false`, bez `first_frame`). Wszystkie wejścia to polecenia tekstowe, referencja miejsca 2560×1440 i plansze 2560×1440 — można użyć bez odtwarzania.
2. **Do odtworzenia w wyższej jakości:** wszystkie 7 klipów (obecnie 480p Flash) i animacje plansz (plansze mają 2560×1440, wystarczą).
3. **Polecenia do wzmocnienia:**
   - S0-04: kolor swetra i wygląd dinozaura z referencji Michała; naszywka z tyłu wg kanonu (patrz 2b);
   - S0-07: inny widok lokalizacji niż S0-03;
   - S0-06: jeśli właściciel potwierdzi — „no bright point, no glow at the center”;
   - wszystkie: czasy zdarzeń przeliczone do faktycznych cięć (patrz dryf 0,04 s/klip).
4. **Montaż:** zapisać skrypt złożenia obrazu (ZERO 0–4 s, klipy, czerń 50–56 s, ADAM 56–62 s) — dziś go nie ma w repozytorium.
5. **Otwarte sprawy (do decyzji właściciela):** akcent muzyczny po przestawieniu ZERO na początek (nuta 42 s, cisza pod ADAM); punkty z 2b oznaczone [O].
6. Przed regeneracją przeczytać `INSTRUKCJA_unikanie_bledow_generowania_wideo.md` (§0, §3, §7, §12, rejestr błędów scen 0–1); płatne generowanie tylko po zgodzie z kwotą.
