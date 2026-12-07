# ZERO E01 — Sceny 0, 1 i 2 (styl anime, najniższa jakość) — plan do akceptacji

> **Aktualizacja 2026-12-07 (ECHO-148):** plan historyczny. Scena 1 (Karolina i Michał) w filmie: v21 z przytuleniem (ECHO-146) w odcinku od ECHO-149; wcześniej v19 — scenariusz E01 i `regeneracja/REGENERACJA_sceny_1.md`, sekcje 7–8.

Stan: PROPOZYCJA do akceptacji właściciela. Nic płatnego nie zostało uruchomione.
Data: 2026-12-05. Ustawienia (zgodnie z ECHO-081): Seedance 2.5 **Flash**, **480p**, 16:9, 24 kl./s, styl japońskiego anime.
Cena odniesienia: pomiar z testu 1 = 1,1461 USD za 17 s (163 727 tokenów) = ok. 0,0674 USD/s.

## Czym jest „Scena 0”
Scenariusz nie ma Sceny 0. Rozumiem przez nią **czołówkę** (62 s, wspólna dla E01–E03; plik `ZERO_VEO3_INTRO_czolowka_ENG.md` z archiwum), bez dialogów. Do potwierdzenia przez właściciela.

## Scena 0 — czołówka (62 s: 46 s do wygenerowania + 16 s kart czarnych i napisów)

> **Nieaktualne (2026-12-06):** kolejność napisów zmieniona — ZERO na początku, ADAM na końcu (commit `d78b09c`); scena 0 w montażu skrócona do 35 s (`media/scena0/montaz/skroc_scene0_35s.sh`). Tabela poniżej to plan pierwotny.

| Klip | Czas w czołówce | Treść | Generowanie |
|---|---|---|---|
| S0-00 | 0–4 s | czerń, cisza, pierwsza nuta fortepianu | ffmpeg (czarna klatka), bez Seedance |
| S0-01 | 4–10 s (6 s) | krzesło przy stole, kubek kawy, kurtka | Seedance, text-to-video, dźwięk z tłem |
| S0-02 | 10–16 s (6 s) | telefon z czarnym ekranem na blacie | Seedance, j.w. |
| S0-03 | 16–22 s (6 s) | pusty murek, Nowy Świat | Seedance + referencja M01 (mur/murek) |
| S0-04 | 22–28 s (6 s) | żółty sweter na fotelu | Seedance, j.w. |
| S0-05 | 28–34 s (6 s) | żółta teczka na biurku | Seedance, j.w. |
| S0-06 | 34–41 s (7 s) | mapa sieci energetycznej (abstrakcyjna) | Seedance, j.w. |
| S0-07 | 41–50 s (9 s) | pusta ulica Warszawy, szerokie ujęcie, wejście tytułu ZERO | Seedance + referencja M01 |
| S0-08 | 50–55 s | tytuł serialu „ZERO” — napis w stylu anime, wjeżdża z czerni (od ok. 47 s nakłada się na pustą ulicę), potem zanika | plansza z napisem: Seedream 5.5 (1 obraz, ok. 0,04 USD), animacja wejścia i zaniku w ffmpeg |
| S0-09 | 55–57 s | czerń, cisza (ZERO i ADAM nigdy razem na ekranie) | ffmpeg |
| S0-10 | 57–62 s | karta odcinka „ADAM” — napis w tym samym stylu anime | plansza z napisem: Seedream 5.5 (1 obraz, ok. 0,04 USD), wejście i zanik w ffmpeg |

Tytuł „ZERO” i kartę „ADAM” robię jako dwie plansze graficzne w stylu anime (Seedream 5.5, bez wideo); poprawność liter sprawdzam po wygenerowaniu i w razie literówki generuję ponownie. Animację wejścia i zaniku robię w ffmpeg. Napisy produkcyjne (WYPRODUKOWAŁ, SCENARIUSZ, REŻYSERIA, PRODUKCJA) dodaję w ffmpeg zwykłym krojem, w stylu zbliżonym do planszy tytułowej. Powód: Seedance źle radzi sobie z napisami (plik czołówki zaleca nakładanie tekstu poza generatorem).
Dźwięk: „raz z tłem” = Seedance generuje ambient razem z obrazem (bez mowy), zostawiam go. Motyw fortepianowy i pad syntezatora **nie są** generowane teraz (muzyka to osobna decyzja).
Pliki Seedance łączą się w jedno ujęcie bez przerw, a A/B z pliku czołówki są scalone w jeden klip.
Do wygenerowania: 46 s wideo (ok. 3,1 USD) + 2 plansze tytułowe (ok. 0,1 USD).

## Scena 1 — Nowy Świat / murek (plan ujęć z `scena1_kling.md`: 75 s; długości zmienione tylko tam, gdzie wymaga tego audio lub minimum Flasha 4 s)

Uwaga o czasie: nagłówek scenariusza podaje ok. 3,5 min, ale plan ujęć (K01–K08) i same kwestie mieszczą się w ok. 75–80 s. Brakujące ok. 135 s to montaż miejski, którego scenariusz nie rozpisuje (decyzja P-1 w planie). Robię wersję 75–80 s.

| Klip | Długość | Treść | Referencje obrazowe | Kwestie (pliki ElevenLabs z historii) |
|---|---|---|---|---|
| K01 | 9 s | Nowy Świat z góry, kamera schodzi do ulicy | M01 (widok N) | brak mowy, tylko ambient |
| K02 | 6 s | dwójka na murku, plan średni (Michał LEWA, Karolina PRAWA) | MICHAL_22, KAROLINA_19, M01 | brak mowy |
| K03 | 4 s (w planie 3 s) | insert: sweter z dinozaurem | MICHAL_22 (sweter) | brak mowy |
| K04 | 20 s | dialog o swetrze | MICHAL_22, KAROLINA_19, M01 | 006 Karolina, 008 Michał, 012 Karolina, 016 Michał |
| K05 | 22 s (w planie 19 s) | telefon od mamy | j.w. | 005 „Moja mama.”, 014 „Odbierz, odbierz.”, 011 Karolina, 018 Marta (telefon), 013 Karolina, 010 Marta (telefon) |
| K06 | 8 s | rytuał: kawa po wykładzie | j.w. | 009 Michał, 017 Karolina |
| K07 | 5 s | plan szeroki, idą do budynku | j.w. | brak mowy |
| K08 | 5 s | pusty murek | M01 | brak mowy |

Razem do wygenerowania: 79 s, ok. 5,3 USD. Wszystkie 12 kwestii ze scenariusza już mam w ElevenLabs (nie generuję nowych głosów).
K05 wydłużony do 22 s, bo kwestie z ElevenLabs trwają łącznie ok. 16 s i potrzebują przerw na odebranie telefonu.

## Scena 2 — Centrum Dyspozytorskie PSE (plan ujęć `UJ02_scena2.md`: 60 s)

Ujęcia UJ2-01..13 zgrupowane w klipy po min. 4 s (Flash).

| Klip | Ujęcia | Długość | Treść | Referencje | Kwestie (pliki ElevenLabs) |
|---|---|---|---|---|---|
| S2-A | UJ2-01..02 | 10 s | Marta wchodzi na salę, mapa sieci na telebimie | MARTA_38, M02_PSE_SALA | brak mowy |
| S2-B | UJ2-03..05 | 13 s | Tomek i Marta: „Rogowiec”, „Mamy Marcina?”, „Od siódmej” | MARTA_38, TOMEK_35, M02 | 022 Tomek, 028 Marta, 021 Tomek |
| S2-C | UJ2-06..07 | 8 s | „To czekamy na raport”, „Nic pilnego. Normalna środa.” | j.w. | 024 Marta, 030 Tomek |
| S2-D | UJ2-08..09 | 7 s | żółta teczka na biurku, Marta odkłada ją do szafy | MARTA_38, M02 | brak mowy |
| S2-E | UJ2-10..12 | 18 s (w planie 17 s) | przy wyjściu: pytanie o koleżankę Agi, „Co?”, „Nieważne…” | j.w. | 026 Marta (7,1 s), 031 Tomek, 023 Marta |
| S2-F | UJ2-13 | 5 s | szeroki plan sali, Marta siada | M02 | brak mowy |

Razem do wygenerowania: 61 s, ok. 4,1 USD. Pliki 025, 027, 029, 032 to narracja didaskaliów (z audiobooka), nie wchodzą do filmu.

## Sposób wykonania (jak w teście 1, który właściciel ocenił jako „super”)
1. Klipy w Seedance Flash 480p: obrazy referencyjne (postacie, miejsce) + opis ujęcia w stylu anime.
   Dla ujęć z mową zachowuję recepturę testu 1 (referencja audio z ElevenLabs użyta tylko dla rytmu mówienia).
2. Dźwięk Seedance usuwam z klipów z mową; kwestie z ElevenLabs nakładam w ffmpeg w miejsca, w których w wideo faktycznie padają głosy (wykrywanie po ciszach).
3. Klipy bez mowy zachowują ambient Seedance.
4. Sklejam klipy w sceny, a sceny w jeden plik (ffmpeg, bez ponownego kodowania, jeśli parametry są te same).

## Koszt i ograniczenie
- Jeden przebieg: 46 + 79 + 61 = 186 s ≈ **12,5 USD** (Flash 480p, 0,0674 USD/s).
- Z poprawkami (zakładam ok. 1,5 generacji na klip): ok. **19 USD**. Proponowany limit: **20 USD**.
- Wcześniejsze szacunki ECHO-081 (20/31/46 USD) zakładały 5 min (3,5+1,5), a plany ujęć mają 2,3 min.

## Czego nie robię teraz
- Muzyka (fortepian, pad), ambient z ElevenLabs Sound Effects dla Scen 1–2 (do decyzji właściciela).
- Lip Sync w ElevenLabs (odrzucony przez właściciela po teście 1).
- Sceny po Scenie 2 — kolejna do wyboru po akceptacji tej trójki (propozycja: blok przeszłości P1, 4 min; potem Scena 3 Oslo).

## Aktualizacja 2026-12-05 (ECHO-084)
- Film **bez Lektora**: kwestie postaci z `media/scena1/audio_scena1_bez_lektora.mp3` (42,0 s) i `media/scena2/audio_scena2_bez_lektora.mp3` (28,0 s), plan czasowy w pliku `.json` obok.
- Tla: Scena 0 = `media/scena0/tlo/tlo_scena0_A_C_62s.mp3`; Scena 1 = `media/elevenlabs_projekt/tla/S1_tlo_ulica_Warszawa_tramwaj_*.mp3`; Scena 2 = `media/elevenlabs_projekt/tla/S6_tlo_PSE_2026-12-05T09-01-58.mp3` (pętla w ffmpeg).
- Klipy Sceny 1 z mową: K04 (20 s, 4 kwestie, ok. 15,5 s dialogu), K05 (22 s, 6 kwestii, ok. 19 s), K06 (8 s, 2 kwestie). Sceny 2 z mową: S2-B, S2-C, S2-E. Długości klipów bez zmian.
- Stan: czeka na zgodę właściciela z kwotą (Scena 0 ok. 3,2 USD; limit całości 20 USD).

## Stan akceptacji audio (2026-12-05)
| Element | Stan |
|---|---|
| S1 krótki śmiech Karoliny (`S1_smiech_Karolina_krotki_delikatny.mp3`) | ZAAKCEPTOWANY przez właściciela |
| S1 wspólny śmiech Karoliny i Michała (`..._Michal_delikatny.mp3`) | czeka na ocenę |
| S1 kwestia „No weź, odbierz.” (podejście B) | ZAAKCEPTOWANA przez właściciela; Scena 1 złożona w `media/scena1/SCENA1_audio_FINAL.mp3` (kopia v4). Zmiana tekstu w scenariuszu (SC l. 96) do wpisania w partii poprawek kanonicznych |
| Reszta audio Scen 0, 1 i 2 (v2/v4) | czeka na ocenę |

### Zamknięcie audio Sceny 1 (2026-12-05)
Scena 1: audio **ZAAKCEPTOWANE przez właściciela** (`media/scena1/SCENA1_audio_FINAL.mp3`, 79 s; plan czasowy w `.json`). Temat audio Sceny 1 zamknięty. Czeka akceptacja audio Sceny 0 (`SCENA0_audio_pelne_v2.mp3`) i Sceny 2 (`SCENA2_audio_pelne_v2.mp3`).

## Zamknięcie audio Scen 0 i 2 oraz złożenie Sceny 0 (2026-12-05)
- Audio Sceny 2 i Sceny 0: **ZAAKCEPTOWANE przez właściciela** → `media/scena2/SCENA2_audio_FINAL.mp3` (61 s), `media/scena0/SCENA0_audio_FINAL.mp3` (62 s); plany czasowe w `.json`.
- Scena 0: 7 klipów Seedance Flash 480p w `media/scena0/wideo/` (444 744 tokenów, 3,11 USD; razem z testem 1: 608 471 tokenów). Prompty zawierają czasy zsynchronizowane z nutami fortepianu.
- Plansze tytułowe (Seedream 5.5, ok. 0,08 USD): `media/scena0/plansze/ZERO_tytul.jpg`, `ADAM_karta.jpg`; napisy poprawne.
- Złożenie (korekta właściciela: ZERO na początku, ADAM na końcu): `media/scena0/SCENA0_FINAL_wideo_audio.mp4` (62 s): „ZERO” 0–4 s na czarnym tle (wejście 0,3–1,5 s, nuta fortepianu w 2 s, zanik 3–4 s), klipy 4–50 s, czerń 50–56 s, „ADAM” 56–62 s (wejście 1 s, zanik 1,5 s).
- Kroki Marty w audio Sceny 2 (11,0 s) → przy rozpisce ujęć S2-A dopasowuję wideo (wejście Marty na salę ok. 10,5–11 s), audio nie jest zmieniane.

## Scena 1: audio zamknięte, wideo zlecone (2026-12-05)
- `media/scena1/SCENA1_audio_FINAL.mp3` = wersja z cichym śmiechem Michała (take A, 36,6 s), **ZAAKCEPTOWANA** przez właściciela (ECHO-087). Poprzednia: `SCENA1_audio_FINAL_v1_bez_smiechu_Michala.mp3`.
- Wideo: 8 klipów Seedance Flash 480p, ok. 5,31 USD, limit 6 USD, zlecone na polecenie właściciela („zlecaj wideo sceny 1”).

## Scena 1: audio dopasowane do wideo (ECHO-088, 2026-12-05)
Po ocenie wersji 1 (kwestie nie pasowały do ruchu ust) przesunięto audio do gotowych klipów, bez generowania nowych. Czasy wzięto z pomiaru ruchu ust w klipach (różnica klatek w obszarze twarzy każdej postaci) i z mowy Seedance (tempo i wysokość głosu). Kwestie ElevenLabs przyspieszono (atempo 1,0–1,3), żeby mieściły się w oknach ruchu ust; Marta (telefon) w K05 obcięta w 50,0 s zgodnie ze scenariuszem („bo --”). Śmiech Karoliny 33,3 s, Michała 34,7 s, wibracja telefonu 37,8 s, śmiech Karoliny przy odwróceniu w K07: 71,7 s.
Pliki: `media/scena1/SCENA1_audio_pod_wideo_v1.mp3/.json`, `SCENA1_wideo_audio_v2_audio_pod_wideo.mp4`; skrypt `narzedzia/zloz_audio_scena1_pod_wideo.py`.

## Cennik i limity Seedance — potwierdzone ze zrzutu konsoli (2026-12-05)
- Konsola ModelArk → Model activation → Vision models: `Dreamina-Seedance-2.5-flash` oraz `Dola-Seedream-5.5` są **Activated**, kolumna „Free inference quota” = „–” (brak darmowej puli dla tych modeli; darmowe 500 tys. tokenów dotyczy wybranych modeli językowych).
- Cena Seedance 2.5 Flash: **0,0070 USD / 1000 tokenów** (wejście bez wideo), 0,0043 USD / 1000 tokenów (z wideo na wejściu). Seedream 5.5: 0,020–0,079 USD za obraz wyjściowy. Sprawdzenie: 1 612 848 tokenów × 0,0070 = ok. 11,29 USD, zgodnie z naszym szacunkiem (0,0674 USD/s).
- Płatność według zużycia, bez limitu tokenów; przełącznik „upper limit of model usage” wyłączony. Saldo konta: w sekcji rozliczeń konsoli, nie na tym ekranie.

## Aktualizacja 2026-12-05 (ECHO-099) — zgodność z wideo
- Scena 1: stan końcowy w `ROZPISKA_sceny_1_czasy_z_audio.md`, sekcja „STAN KOŃCOWY ZGODNY Z WIDEO”; wideo `SCENA1_wideo_audio_v13.mp4` (76,5 s), audio `SCENA1_audio_pod_wideo_v6.mp3`. K07 i K08 zastąpione jednym ujęciem (idą, zatrzymują się, tramwaj przejeżdża, stoją).
- Zmiana procesu (decyzja właściciela): sceny 2 i kolejne — najpierw wideo, potem audio dopasowane do ruchu ust (bez przyspieszania dialogów). Scena 2 ma zaakceptowane audio FINAL; sposób postępowania ze sceną 2 (zachować audio FINAL i dopasować wideo albo zrobić audio od nowa) wymaga potwierdzenia właściciela przed generowaniem.
- Dokumentacja zsynchronizowana z wideo: scenariusz E01 (naszywka z przodu i z tyłu, dotyk swetra, „No weź, odbierz.”, zakończenie przy torach), A02, A03, A04, A06, `E01_elevenlabs_kwestie.txt`, audiobook.
