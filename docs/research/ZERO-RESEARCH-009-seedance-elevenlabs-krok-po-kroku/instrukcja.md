# ZERO-RESEARCH-009 — Seedance 2.5 + ElevenLabs: instrukcja krok po kroku (cztery sciezki)

## 1. Naglowek

| Pole | Wartosc |
|---|---|
| Data | 2026-12-05 (wszystkie odczyty zrodel z tego dnia) |
| Temat | ZERO-RESEARCH-009-seedance-elevenlabs-krok-po-kroku (zlecenie wlasciciela: ECHO-066; narzedzie docelowe: Seedance 2.5, ECHO-048; sterowanie przez REST, ECHO-069) |
| Rola, runda | Operator, runda 1 z 3 |
| Zakres | Cztery sciezki laczenia Seedance 2.5 z ElevenLabs: **A** — Seedance 2.5 wewnatrz ElevenLabs (aplikacja ElevenCreative, Flows, API ElevenLabs); **B** — wgrywanie audio jako referencji bezposrednio w Seedance 2.5 (BytePlus ModelArk, ByteDance); **C** — platformy posredniczace; **D** — wideo z Seedance 2.5, potem osobny modul ElevenLabs Lip Sync ze sciezka glosowa ElevenLabs. Dla kazdej sciezki: kroki, wejscia, wyjscia, limity, koszty, jezyk polski, mozliwosc wykonania przez REST (ECHO-069). |
| Czego plik NIE robi | Nie wybiera sciezki ani narzedzia i nie porzadkuje sciezek (ECHO-027). Nie zaklada kont ani kluczy, nie wola API, nie generuje wideo ani audio, nic nie instaluje; nie zawiera sekretow. Wybor sciezki: pytanie ABC w sekcji 5. Kolejnosc sciezek A-D jest kolejnoscia ze zlecenia, nie ocena. |
| Zrodla zywe | `autobot/DECYZJE.md`, `autobot/SCENARIUSZE.md`, `autobot/REJESTR_TEMATOW.md` cytowane po identyfikatorach (ECHO-xxx, S-Rxx), bez hashy. Hashe plikow RESEARCH-001..008: sekcja 7.4. |

### 1.1 Legenda rzedow zrodel

| Rzad | Znaczenie | Status faktu |
|---|---|---|
| **1** | Dokumentacja, cennik, strona produktu lub komunikat dostawcy modelu albo uslugi (BytePlus/ByteDance, ElevenLabs) o jego wlasnej ofercie. Strona marketingowa dostawcy to tez rzad 1, ale opisuje deklaracje, nie pomiar. | fakt o deklaracji dostawcy |
| **4** | Dokumentacja lub repozytorium posrednika, blog, test, opinia, post w mediach spolecznosciowych (takze konto oficjalne, gdy odczyt jest posredni). | zawsze **NIEPOTWIERDZONE** (rzad 4 nie jest faktem; ECHO-066) |
| **5** | Agregatory, strony niezidentyfikowanych autorow, streszczenia wyszukiwarki bez odczytu samej strony. | zawsze **NIEPOTWIERDZONE** |

### 1.2 Sposob odczytu

| Znacznik | Znaczenie |
|---|---|
| **B** | Odczyt bezposredni: HTTP GET (kod 200) przez proxy sesji, tresc dokumentacji z osadzonego markdownu strony (BytePlus) lub z wersji `.md` strony (ElevenLabs). Narzedzie WebFetch zwrocilo dla `docs.byteplus.com` tylko szkielet nawigacji bez tresci, dlatego uzyto GET. |
| **P** | Odczyt posredni: streszczenie wyszukiwarki (WebSearch); strona nie zostala odczytana. Kazde twierdzenie z odczytu P ma status NIEPOTWIERDZONE, o ile nie potwierdza go zrodlo B. |
| **Z** | Host zablokowany lub odmowa (kod 000 albo 403) w tej sesji: `x.com`, `fal.ai`, `glitchwire.com`, `artrealmai.com`, `tonpit.com`, `github.com` (strony zgloszen), tez `elevenlabs.io/docs/eleven-creative/flows` i strony poradnikowe Flows (403). Tresci tych stron nie zmyslam. |

### 1.3 Oznaczenia wyniku

**POTWIERDZONE** — zrodlo pierwotne (rzad 1) mowi to samo, z URL i data. **NIEPOTWIERDZONE** — tylko rzad 4-5, albo zrodlo pierwotne milczy. **SPRZECZNE** — zrodlo pierwotne mowi inaczej (dwa cytaty) albo dwa zrodla pierwotne rozchodza sie. **BRAK DANYCH** — nie znaleziono tresci w dostepnych zrodlach (podano, gdzie szukano).

### 1.4 Ustalenia pomocnicze (bez rankingu, bez wyboru)

1. ElevenLabs oferuje Seedance 2.5 we wlasnej aplikacji i w API (`model_id` `bytedance-seedance-v2.5`); w API modele ByteDance sa domyslnie wylaczone i wymagaja zatwierdzenia przez wsparcie ElevenLabs; API wymaga planu Pro lub wyzszego (Z9, Z11, Z12, Z16).
2. Dokumentacja BytePlus Seedance 2.5 opisuje wgrane audio jako **referencje** (barwa glosu, dialog, muzyka, ton), a nie jako gotowa sciezke do wklejenia; API ElevenLabs opisuje pole `audios` jako "Up to 10 reference audios, e.g. for lipsync" (Z9), czyli podaje lip-sync jako przyklad zastosowania, bez gwarancji; dlugosc klipu ustawia parametr `duration` (4-30 s calkowite albo `-1`), nie dlugosc nagrania (Z1, Z3). Twierdzenie, ze dlugosc wideo dopasowuje sie do nagrania, jest NIEPOTWIERDZONE.
3. Polski nie jest na liscie 11 jezykow Seedance 2.5; jest na liscie jezykow Eleven v4 (Z2, Z17). Brak testu polskiej mowy w Seedance 2.5 w dostepnych zrodlach.
4. "Lip Sync w ElevenLabs" to nie jeden modul: to zestaw modeli podmiotow trzecich (Sync 3, Sync Lipsync 2 Pro, Veed Lipsync, Veed Lipsync 2.0, OmniHuman 1.5, Creatify Aurora i inne) dostepny w Image & Video, Flows i Studio (Z11, Z12, Z14); dokumentacja Dubbing nie wspomina o lip-sync (Z25: wyszukanie slowa "sync" w tresci strony nie zwraca trafien; strona opisuje zachowanie oryginalnego tla i podglad wideo, nie lip-sync).
5. W dokumentowanej liscie modeli `POST /v1/flows/video` jest lip-sync obraz+audio (Creatify Aurora, Aurora 2); lip-sync wideo+audio (Sync, Veed) nie jest tam wymieniony — wykonanie przez REST wymagaloby szablonu Flows zbudowanego w interfejsie webowym (Z9, Z12, Z24).

---

## 2. Weryfikacja twierdzen wlasciciela (ECHO-066) i twierdzenia innego agenta

Twierdzenia wlasciciela rozbito na skladniki, bo czesc jest prawdziwa, a czesc nie ma zrodla pierwotnego. ID zrodel (Zxx) opisuje sekcja 7. Cytaty doslowne (angielski oryginal), wielkosc liter zachowana.

| ID | Twierdzenie | Wynik | Zrodlo pierwotne | Cytat |
|---|---|---|---|---|
| W1a | (1) ElevenLabs zintegrowalo Seedance 2.5 w ElevenCreative (aplikacja) | **POTWIERDZONE** | Z11 (rzad 1, B, 2026-12-05) | "#### Seedance 2.5 / The successor to Seedance 2.0 with sharper realism, up to 50 combined image, video, and audio references, and generations up to 30 seconds." |
| W1b | (1) ...w tym Seedance 2.5 Flash | **POTWIERDZONE** (strona produktu); brak sekcji Flash w dokumentacji technicznej Z11 | Z13 (rzad 1, B) | "Seedance 2.5 Flash generates video concepts fast so you can test more creative directions on ElevenLabs." Dokumentacja Z11 nie ma sekcji "Seedance 2.5 Flash" (modele 2.5: Seedance 2.5, Video Edit, Video Extend) — luka L2 |
| W1c | (1) ...w tym Video Edit | **POTWIERDZONE** (dodatkowo istnieje Video Extend, o ktorym wlasciciel nie pisal) | Z11 (rzad 1, B) | "#### Seedance 2.5 Video Edit / Edits an existing video by describing the changes. Output length and aspect ratio follow the input video." |
| W1d | (1) ...w Flows | **POTWIERDZONE** | Z12 (rzad 1, B, publ. 2026-12-04); Z26 | Z12: "New image and video models land in Flows soon after their release. Recent additions include Seedance 2.5 4K, Kling 4, GPT Image 2.6, and FLUX 3 Max." Z26 (wpis changelogu): "Seedance 2.5 unlocks the aspect ratio when a video reference is selected" |
| W1e | (1) ...i w API ElevenLabs (sam Seedance 2.5) | **POTWIERDZONE** | Z9 (rzad 1, B) | "model_id: bytedance-seedance-v2.5 (BytedanceSeedance25Request)"; opis: "Diverges from the Seedance 2.0 public shape: durations up to 30s, larger reference caps, audio-only input allowed, and no seed" |
| W1f | (1) ...w API: Flash i Video Edit | **NIEPOTWIERDZONE** | Z9 (rzad 1) milczy | Lista `model_id` w `POST /v1/flows/video` zawiera tylko: `bytedance-seedance-v2`, `-v2-fast`, `-v2-mini`, `-v2.5`, `creatify-aurora`, `creatify-aurora-2`, `veo-3.1-fast-generate-001`, `veo-3.1-generate-001`. Brak Flash, Video Edit i Video Extend. |
| W1g | (1) warunek dostepu w API | **POTWIERDZONE** (informacja dodatkowa, wlasciciel jej nie podal) | Z9, Z11, Z16 | Z9: "ByteDance models are disabled by default and require explicit approval before use. Contact support to request access." Z11: "For API requests, ByteDance models are disabled by default and require explicit approval before use. Enterprise customers can contact support to request access." Z16: "API use needs Pro or above." |
| W2a | (2) Seedance 2.5 przyjmuje do 10 plikow audio, 30 obrazow i 10 klipow | **POTWIERDZONE** | Z1 (BytePlus, rzad 1, B); Z9 (ElevenLabs) | Z1: "Dreamina-Seedance-2.5: 0-30 reference images, 0-10 reference videos, and 0-10 reference audio clips." Z9: `audios` "Up to 10 reference audios", `images` "Up to 30", `videos` "Up to 10". Dla wariantu Flash (BytePlus): 10 obrazow, 5 klipow, 5 audio (Z1). |
| W2b | (2) limity szczegolowe audio (wlasciciel nie podal) | **POTWIERDZONE** | Z1 (rzad 1, B) | "Each audio clip must be 2–30 seconds long. The total duration of all audio clips must not exceed 30 seconds." / "Format: wav, mp3" / "Each audio file must not exceed 15 MB." / "The request body size must not exceed 64 MB." Razem w jednym zadaniu: "50 (30 images + 10 videos + 10 audios)" (Z2). |
| W3a | (3) wgrane audio sluzy jako referencja brzmienia | **POTWIERDZONE** | Z3 (rzad 1, B) | "Audio reference - References audio information such as music, dialogue, voice, tone, or timbre." oraz "Image 1 depicts the protagonist John and uses the voice timbre from Audio 1." |
| W3b | (3) ...referencja rytmu | **NIEPOTWIERDZONE** dla serii 2.5 (rytm nie jest nazwany); dla serii 2.0 dokumentacja mowi o melodii i tresci | Z3 milczy o rytmie; Z4 (seria 2.0, rzad 1, B) | Z4: "timbre, music melody, and dialogue content from reference audio" |
| W3c | (3) ...a model nadal syntetyzuje sciezke (wgrane audio nie jest finalna sciezka) | **POTWIERDZONE** w sensie opisu dostawcy (`generate_audio` generuje glos, efekty i muzyke; referencja glosu bywa niewierna); dokumentacja nie obiecuje wiernej kopii nagrania | Z1; Z5 (rzad 1, B) | Z1: "`true`: The video output by the model includes synchronized audio. The model will automatically generate matching human voice, sound effects and background music based on the text prompt and visual content." Z5 (seria 2.0, sekcja "Inaccurate voice reference"): "When using reference audio to specify a voice, the audio voice in the final generated video differs significantly from the reference voice." |
| W3d | (3) ...przy jezyku spoza wspieranych mozliwe znieksztalcenia | **NIEPOTWIERDZONE** | Z2, Z3 (rzad 1) opisuja liste jezykow i regule znacznika jezyka, ale nie opisuja zachowania poza lista; Z29-Z31 (rzad 5, P): ogolne zalecenie testu jezyka przed produkcja | Z2: "Native multilingual support — Supports 11 languages: Chinese, English, Spanish, Indonesian, Malay, Thai, Arabic, Portuguese, Vietnamese, Japanese, and Korean." Z3: "For non-Chinese dialogue, it is recommended to specify the language before the dialogue." |
| W4 | (4) platformy posredniczace wpinaja API ElevenLabs | **NIEPOTWIERDZONE** (czesc o Seedance 2.5 potwierdzona w rzedzie 4; czesc o ElevenLabs tylko rzad 5) | Z28 (rzad 4, B: README repozytorium `fal-ai/seedance-2.5-api`); Z30 (rzad 5, P) | Z28: "Seedance 2.5 is available across three generation modes, plus a draft completion endpoint. All endpoints run on US-hosted infrastructure and are open to customers worldwide." Z30 (P): agregatory (np. seeddance.video) deklaruja pakiet glosow ElevenLabs; strony `seedance2video.io` nie znaleziono w wynikach wyszukiwarki. |
| W5a | (5) ElevenLabs ma lip-sync, ktory przyjmuje gotowe wideo i nowa sciezke mowy | **POTWIERDZONE** | Z11 (rzad 1, B) | Sync 3: "Generation inputs: Source Video, Speech Audio ... Video-to-video lip-sync tool, not a full video generator". Veed Lipsync: "Inputs: Source video, New speech audio file / Re-animates mouth movements in source video to match new audio". |
| W5b | (5) ElevenLabs zaleca te droge dla polskiej dykcji | **NIEPOTWIERDZONE** | Z13 (rzad 1) opisuje mozliwosc, nie zalecenie ani jezyk | Z13 (strona Seedance 2.0): "After generating video, you can add narration with Text to Speech, apply lip-sync, score with Eleven Music, layer AI sound effects, add captions in Studio, and build repeatable pipelines in Flows." |
| W5c | (5) motyw: polski nie jest wspierany w Seedance 2.5 | **POTWIERDZONE** tylko w czesci "polskiego nie ma na oficjalnej liscie jezykow"; samo "nie jest wspierany" to **BRAK DANYCH** (zrodlo pierwotne nie pisze "nie"; zgodne z RESEARCH-002 i -005) | Z2, Z3 (rzad 1, B); R002 `seedance.md` sek. 3 | Z2: lista 11 jezykow (cytat w W3d) — "Polish" nie wystepuje w Z1, Z2, Z3 (przeszukane 2026-12-05). Status polskiego w Seedance 2.5 wg RESEARCH-005: "BRAK DANYCH (polskiego brak na jawnej liscie 11 jezykow)". |
| W5d | (5) polski w lip-sync ElevenLabs | **POTWIERDZONE** tylko dla Sync 3 (deklaracja marketingowa); dla pozostalych modeli **BRAK DANYCH** | Z15 (rzad 1, B) | "Multi-language lip syncing — Supports 95+ languages for accurate lip motion in visual dubbing and cross-language content." Lista jezykow Sync 3 (czy zawiera polski): BRAK DANYCH. |
| W6a | (6) funkcja "Chimera" istnieje w ElevenCreative i laczy Eleven v4 z Seedance 2.5 | **POTWIERDZONE** (odczyt posredni konta oficjalnego) | Z29 (konto ElevenCreative na X, rzad 1 jako zrodlo, odczyt P; `x.com` zablokowany) | Fragment wyszukiwarki: "Chimera pairs two of the world's leading models, Eleven v4 and Seedance 2.5, to create realistic video with rich, emotional voices." Ogloszenie wg streszczenia wyszukiwarki: 2026-10-21 (rzad 5, P). Strony produktu ani dokumentacji Chimera nie znaleziono: `elevenlabs.io/chimera` zwraca 404. |
| W6b | (6) Chimera "utrzymuje spojny glos postaci" | **NIEPOTWIERDZONE** dla nazwanej funkcji Chimera; **POTWIERDZONE** dla wezla Voice Design w Flows | Z12 (rzad 1, B, 2026-12-04) | "The Voice Design node creates a new voice from a text prompt or an image of a character. That voice then narrates every script in the Flow, so a character sounds the same on every run." |
| W6c | (6) polski w Chimerze | **BRAK DANYCH** | szukano: Z29-Z31 (P), `elevenlabs.io/chimera` (404) | wg streszczenia wyszukiwarki ustawienie Speech trwa 4-30 s (rzad 5, NIEPOTWIERDZONE); jezyk nie jest podany |
| W7 | (innego agenta) w API Seedance przekazuje sie plik audio ElevenLabs jako `reference_audio` | **POTWIERDZONE** co do mechanizmu: pole `role` jest "Fixed to `reference_audio`", wejscie to URL, Base64 albo asset ID; pochodzenie pliku (ElevenLabs) jest dla API bez znaczenia | Z1 (rzad 1, B) | "Type of the input; in this case, set to `audio_url`. Supports audio URL or Base64-encoded string." / "Position or purpose of the audio. Fixed to `reference_audio`." |
| W8 | (innego agenta) dlugosc wideo dopasowuje sie do dlugosci nagrania | **NIEPOTWIERDZONE**; zrodlo pierwotne wskazuje inny mechanizm: parametr `duration` | Z1 (rzad 1, B); Z2 | Z1: "`duration` ... Dreamina-Seedance-2.5 series: Default `-1`; supports `[4, 30]` or `-1`." / `-1`: "The model selects an appropriate whole-second video length within the valid `duration` range." Z2: dla zadania `reference` "No special constraints on `ratio` or `duration`." Jedyny przypadek, w ktorym dlugosc podaza za wejsciem, dotyczy **edycji wideo** i obowiazuje dlugosc wideo, nie audio: "automatically keeps the output duration approximately the same as the selected video". |
| W9a | (innego agenta) rola takiego audio = lip-sync (audio jako podklad do synchronizacji ust) | **POTWIERDZONE** co do deklarowanego przeznaczenia w API ElevenLabs; **NIEPOTWIERDZONE** co do wiernosci | Z9 (rzad 1, B); Z11 (rzad 1, B); Z1 milczy o synchronizacji | Z9, pole `audios` modelu `bytedance-seedance-v2.5`: "Up to 10 reference audios, e.g. for lipsync. Cannot be combined with `start_frame`/`end_frame`." Z11: "Ideal for: ... Dialogue and performance scenes driven by reference audio". Obie deklaracje opisuja zastosowanie, nie gwarancje; BytePlus (Z1, Z3) nie ma zdania o synchronizacji ust do referencji audio. |
| W9b | (innego agenta) model wypowiada tresc nagrania dokladnie (jak gotowa sciezka) | **NIEPOTWIERDZONE** | Z3 (rzad 1, B) opisuje referencje glosu/dialogu bez gwarancji dokladnosci; Z5 (seria 2.0) opisuje przypadek rozjazdu glosu; Z28 (rzad 4) podaje przyklad promptu z "lip-synced to @Audio1"; Z31 (rzad 5, P): zgloszenie projektu zewnetrznego pyta, czy Seedance 2.5 w ogole synchronizuje usta do referencji audio ("not yet verified"), artykul o tytule "the audio reference is not a track" | Z28: "@Image1 speaks directly to the camera ... lip-synced to @Audio1." (przyklad posrednika, nie gwarancja dostawcy). Z5: "the audio voice in the final generated video differs significantly from the reference voice" (seria 2.0). Dokumentacja BytePlus nie zawiera zdania, ze referencja audio jest wypowiadana dokladnie. |

Zgodnosc z zatwierdzonymi badaniami: limity audio, brak polskiego na liscie, `generate_audio`, zakres dlugosci 4-30 s i ceny (sekcja 3.B) sa zgodne z RESEARCH-001, -002, -003, -005 (porownanie w sekcji 6.1). Nowe wzgledem nich: zatwierdzanie modeli ByteDance w API ElevenLabs, szczegoly Lip Sync w ElevenLabs, model audio BytePlus Seed Audio 1.5 (luka L12).

---

## 3. Sciezki A-D: instrukcje krok po kroku

Wspolne zasady czytania: kazdy krok ma **wejscie** i **wyjscie**; kolumna "Gdzie" mowi, czy krok da sie wykonac przez REST (ECHO-069: skrypt Python na REST API BytePlus ModelArk i ElevenLabs), czy wymaga interfejsu webowego. Przyklady zapytan zawieraja wylacznie znaczniki miejsca (`<...>`) i nazwy zmiennych srodowiskowych; nie zawieraja i nie moga zawierac kluczy. Kroki "konto" i "klucz" wykonuje wlasciciel (poza zakresem tego badania). Wartosc bez zrodla jest oznaczona BRAK DANYCH albo NIEPOTWIERDZONE.

### 3.A Sciezka A — Seedance 2.5 wewnatrz ElevenLabs (ElevenCreative / Flows / API ElevenLabs)

**Co to jest (Z9, Z11, Z12):** Seedance 2.5 uruchamiany jako model w produkcie ElevenLabs. Trzy sposoby uzycia: **A1** aplikacja (Image & Video), **A2** Flows (kanwa z wezlami, uruchamialna szablonem przez API), **A3** bezposrednie REST `POST /v1/flows/video`. Szablon "Chimera" (Eleven v4 + Seedance 2.5) to odrebna funkcja aplikacji, odczytana tylko posrednio (W6; BRAK DANYCH o API, cenie i jezyku).

**Czy da sie przez REST:** TAK dla generowania (A3 oraz uruchamiania szablonow Flows), pod warunkiem planu Pro lub wyzszego i zatwierdzenia modeli ByteDance przez wsparcie ElevenLabs (W1g). **Wymaga interfejsu webowego:** zalozenie konta i wybor planu, prosba o zatwierdzenie modeli ByteDance (kontakt ze wsparciem), zbudowanie szablonu Flows, szablon Chimera, ogladanie ceny kredytow przed generowaniem.

#### Kroki A (wspolne: konto, plan, wejscia)

| # | Krok | Wejscie | Wyjscie | Gdzie |
|---|---|---|---|---|
| A-1 | **Konto i plan.** Zaloz konto ElevenLabs i wybierz plan platny. Image & Video jest od planu Starter; API do Image & Video wymaga Pro lub wyzszego. | adres e-mail, platnosc | konto, miesieczna pula kredytow (Z16) | web |
| A-2 | **Klucz API** (jesli A3/A2-API). Klucz tworzy wlasciciel w ustawieniach konta; trafia wylacznie do zmiennej srodowiskowej (np. `ELEVENLABS_API_KEY`), naglowek `xi-api-key`. | konto Pro+ | klucz (sekret, nie zapisywac w plikach) | web |
| A-3 | **Zatwierdzenie modeli ByteDance w API.** Zgloszenie do wsparcia ElevenLabs o wlaczenie modeli ByteDance dla API. Czas rozpatrzenia, kryteria i czy wystarczy plan Pro (a nie Enterprise): BRAK DANYCH. | prosba do wsparcia | wlaczony `bytedance-seedance-v2.5` w API | web (kontakt) |
| A-4 | **Dostepnosc regionalna.** Dokumentacja oznacza kilka modeli jako niedostepne w USA (Seedance 2.0 Fast i Mini, Seedance 1.5 Pro) i podaje ogolne ostrzezenie o ograniczeniach regionalnych; przy Seedance 2.5 takiej noty nie ma w odczytanej wersji. Polska/UE: BRAK DANYCH (adresy regionalne API istnieja: `api.eu.residency.elevenlabs.io`, `api.us.elevenlabs.io`, `api.in...`, `api.sg...`). | — | — | — |
| A-5 | **Przygotuj audio glosu (opcjonalnie, gdy uzywane jako referencje).** Wygeneruj kwestie w ElevenLabs TTS (patrz sekcja 4.2), kazda jako plik audio. Do Seedance 2.5: kazda referencja audio 2-30 s, lacznie do 30 s, do 10 plikow (W2a, W2b). W API ElevenLabs plik wchodzi jako `asset` (po wgraniu), `generation` (id wczesniejszej generacji) albo `inline_base64` (mime `audio/mpeg` lub `audio/wav`, do 25 MB po zdekodowaniu) (Z9). | tekst kwestii, `voice_id`, model `eleven_v4` | plik mp3/wav | REST (TTS) |
| A-6 | **Przygotuj obrazy referencyjne** (do 30). Obrazy: JPEG, PNG, WebP, HEIC, HEIF (API ElevenLabs; inline do 25 MB). Tryb klatek (start/koniec) i referencje wykluczaja sie ("Frames and references are mutually exclusive") (Z11). | pliki obrazow | referencje obrazow | REST (wgranie) lub web |

**A1 — aplikacja ElevenCreative (Image & Video)** (Z11):

| # | Krok | Wejscie | Wyjscie |
|---|---|---|---|
| A1-1 | Wybierz tryb wideo i model: Seedance 2.5 (generowanie), Seedance 2.5 Video Edit (edycja, wejscie wideo do 30 s, dlugosc wyniku = dlugosc wejscia), Seedance 2.5 Video Extend (przedluzenie 4-30 s). Flash: wg strony produktu (Z13), bez sekcji w dokumentacji (L2). | model z listy | ustawienia specyficzne dla modelu |
| A1-2 | Wpisz prompt (opis klipu; jezyk promptu: angielski; patrz sekcja 4.1) i dodaj wejscia: obrazy (do 30), wideo (do 10, lacznie 30 s), audio (do 10, lacznie 30 s). Audio moze byc jedyna referencja ("audio-only references are accepted without an image or video"). | prompt, pliki | zestaw referencji |
| A1-3 | Ustaw: dlugosc 4-30 s ("Flexible generation lengths from 4s up to 30s"), proporcje (21:9, 16:9, 4:3, 1:1, 3:4, 9:16; przy klatce startowej lub wideo referencyjnym proporcje wynikaja z wejscia), rozdzielczosc (dokumentacja aplikacji: 480p, 720p; API: 480p, 720p, 1080p, 4k — sprzecznosc S1), dzwiek wlaczony/wylaczony ("Native sound control"), liczba wariantow (do 4 naraz). **Brak kontroli seed** ("Seedance 2.5 does not expose a seed control"). | ustawienia | gotowe zlecenie |
| A1-4 | Sprawdz cene w kredytach pokazana przed generowaniem (dokumentacja: "Cost: Varies based on selected settings and duration"; Z16: "Cost varies by model, resolution, and length and is shown before you generate"), uruchom generowanie. | — | zadanie, wynik w Historii |
| A1-5 | Wyeksportuj: pobranie MP4 (H.264, H.265; "Quality up to 4K (with upscaling)") albo "Edit in Studio". Klatki na sekunde wyniku w ElevenLabs: BRAK DANYCH (BytePlus podaje 24 fps, sekcja 4.4). | wynik | plik MP4 |

**A2 — Flows (kanwa)** (Z12, Z24): wezly na kanwie (Voice Design, Text to Speech, wideo z Seedance 2.5, lip-sync, Studio) laczone w potok; po zbudowaniu i opublikowaniu szablonu uruchamiasz go z kodu: `POST /v1/flows/templates/{template_id}/runs` z `inputs` (wartosci kluczowane id portow wejsciowych, kazdy port wymagany), opcjonalnie `version_id` i `webhook`. Odpowiedz zawiera `outputs` wg id portow; status: `pending`, `generating`, `completed`, `failed`. Budowa szablonu wymaga interfejsu webowego; uruchamianie: REST. Wartosci portow dla audio: referencja `asset`, `generation`, `voice` albo `inline_base64`.

**A3 — REST `POST /v1/flows/video`** (Z9, Z10, Z23):

| # | Krok | Wejscie | Wyjscie |
|---|---|---|---|
| A3-1 | (opcjonalnie) wgraj plik: `POST https://api.elevenlabs.io/v1/assets` (`multipart/form-data`, pola `asset` i `name`). Maksymalny rozmiar pliku assets: BRAK DANYCH. | plik | `asset_id`, `mime_type`, `content_url` (podpisany adres, wazny okolo godziny) |
| A3-2 | Utworz generowanie: `POST https://api.elevenlabs.io/v1/flows/video`, naglowek `xi-api-key: $ELEVENLABS_API_KEY`, ciag `Content-Type: application/json`. Cialo (model Seedance 2.5): `model_id`=`bytedance-seedance-v2.5`; `prompt` (wymagane); `aspect_ratio` (domyslnie `16:9`; `auto` dopuszczalne); `resolution` (domyslnie `720p`; `480p`, `720p`, `1080p`, `4k`); `duration_secs` (liczba calkowita, domyslnie 5; zakres w schemacie: BRAK DANYCH, aplikacja podaje 4-30 s); `generate_audio` (domyslnie `true`); `images` (do 30), `videos` (do 10), `audios` (do 10), `start_frame`, `end_frame`; `webhook`. **Brak** pola `seed`. Referencje (`images`/`videos`/`audios`) i `start_frame`/`end_frame` wykluczaja sie. | prompt, referencje | `{"id":"<generation_id>","status":"pending"}` |
| A3-3 | Odpytuj: `GET https://api.elevenlabs.io/v1/flows/video/{generation_id}` do statusu `completed` (pola `content_url`, `content_mime_type`, `id`) lub `failed` (`error_message`, `failure_reason`: `timeout`, `model_error`, `moderated`, `invalid_parameters`, `dependency_failed`, `charging_failed`, `internal_error`). "Failed generations are not charged." `content_url` wygasa po okolo godzinie — pobierz od razu. Alternatywa: `webhook`. | `generation_id` | plik wideo |
| A3-4 | SDK/CLI: pomocniki `createAndWait` (JS) i `create_and_wait` (Python) w wersji 2.73.0 oraz polecenie CLI `flows video create-and-wait` w 1.6.0 (wpis changelogu Z26); w skrypcie na czystym REST (ECHO-069) odpowiada im petla `GET` z odstepem. | — | — |

Szkielet cialo zadania (znaczniki miejsca):

```json
{
  "model_id": "bytedance-seedance-v2.5",
  "prompt": "<prompt EN; kwestie w cudzyslowie, jezyk kwestii zaznaczony>",
  "aspect_ratio": "16:9",
  "resolution": "720p",
  "duration_secs": 10,
  "generate_audio": true,
  "audios": [{"type": "asset", "asset_id": "<ASSET_ID_AUDIO>"}],
  "images": [{"type": "asset", "asset_id": "<ASSET_ID_OBRAZ>"}]
}
```

**Limity A:** referencje: 30 obrazow / 10 wideo (30 s lacznie) / 10 audio (30 s lacznie), "up to 50 combined" (Z11); klip 4-30 s; wsad `inline_base64` do 25 MB; ElevenLabs podaje "Batch creation with up to 4 generations at a time" (aplikacja); limity zapytan (rate limit) Flows API: BRAK DANYCH. **Koszty A:** plan (Z16): Free 0 USD / 10 000 kredytow (obrazy tylko), Starter 6 USD/mc / 30 000 (pierwszy miesiac 1 USD), Creator 22 USD / 121 000, Pro 99 USD / 600 000, Scale 299 USD / 1 800 000, Business 990 USD / 6 000 000; Image & Video od Starter, API od Pro; cena kredytowa klipu Seedance 2.5: BRAK DANYCH (pokazywana przed generowaniem w aplikacji); TTS: 1 kredyt za znak (aplikacja; API: Eleven v4 tez 1 kredyt za znak), do 10 000 znakow na generacje w aplikacji dla Eleven v4. **Znane ograniczenia A:** modele ByteDance domyslnie wylaczone w API; brak seed; rozdzielczosci w aplikacji vs API (S1); Flash i Video Edit/Extend poza lista `model_id` (W1f); BytePlus zabrania prawdziwych twarzy w referencjach (Z1) — czy ElevenLabs dziedziczy to ograniczenie: BRAK DANYCH.

---

### 3.B Sciezka B — referencje audio wgrywane bezposrednio w Seedance 2.5 (BytePlus ModelArk, REST)

**Co to jest (Z1, Z2, Z3, Z8):** zadanie `contents/generations/tasks` w BytePlus ModelArk z elementami `audio_url` o `role` `reference_audio`. Audio (np. wygenerowane w ElevenLabs) jest referencja glosu/dialogu/muzyki; model nadal generuje wlasna sciezke dzwiekowa (W3c, W7, W8, W9a, W9b). Tryby: referencje (`reference`), edycja (`edit`), przedluzanie (`extend`), pole `omni_reference_task_type` (domyslnie `auto`).

**Czy da sie przez REST:** TAK w calosci po aktywacji modelu i wydaniu klucza (POST, GET, DELETE, lista). **Wymaga interfejsu webowego:** zalozenie konta BytePlus, zasilenie salda, aktywacja modelu, wygenerowanie klucza API (Z8). Cala sciezke da sie sterowac z jednego skryptu Pythona (RESEARCH-003 sek. 8(b); SDK `arkruntime`, instalacja poza zakresem).

| # | Krok | Wejscie | Wyjscie | Gdzie |
|---|---|---|---|---|
| B-1 | **Konto BytePlus i aktywacja.** Aktywacja Seedance 2.5/2.0 przy jednym z warunkow: saldo "Pay by Credits" co najmniej **30 USD**; plan AI Savings Plan co najmniej 30 USD (waznosc 1 miesiac dla 30 USD); pakiet zasobow co najmniej 30 USD dla wybranego modelu (waznosc 90 dni). Kolejnosc potracen: pakiet zasobow, plan, saldo. Ograniczenia rejestracji wg kraju (Polska): NIEPOTWIERDZONE (RESEARCH-003). | konto, platnosc | aktywny model | web |
| B-2 | **Klucz API** na stronie zarzadzania kluczami (region `ap-southeast-1`); do zmiennej srodowiskowej `ARK_API_KEY`, naglowek `Authorization: Bearer $ARK_API_KEY`. | konto | klucz (sekret) | web |
| B-3 | **Audio z ElevenLabs** (sekcja 4.2): wymagania wejscia Seedance 2.5: format `wav` lub `mp3`; kazdy klip 2-30 s; lacznie do 30 s; do 10 klipow (Flash: 5); plik do 15 MB; cialo zapytania do 64 MB. Linia dluzsza niz 30 s musi byc podzielona. | tekst, `voice_id` | pliki audio | REST (ElevenLabs) |
| B-4 | **Udostepnij pliki modelowi:** publicznie dostepny adres URL, ciag Base64 (`data:audio/wav;base64,...`, malym pismem; "Do not use Base64 encoding for large files") albo identyfikator zasobu. Gdzie wystawic plik w praktyce (magazyn adresu publicznego) oraz jak uzyskac identyfikator zasobu dla audio: BRAK DANYCH w odczytanych stronach; `asset://` opisano dla postaci cyfrowych. | pliki | adresy URL / Base64 | REST + wlasny hosting |
| B-5 | **Obrazy postaci** (do 30; `role`=`reference_image`): JPEG, PNG, WebP, BMP, TIFF, GIF, HEIC, HEIF (wg Z2 dla serii 2.5); proporcje 0,4-2,5; bok 300-6000 px; plik ponizej 30 MB. **Zakaz bezposredniego wgrywania obrazow i wideo z prawdziwymi twarzami**; dozwolone (Z1): oryginalne wyniki wybranych modeli zawierajace twarze (dla wideo: wygenerowane na tym samym koncie w ciagu ostatnich 30 dni; ktore modele sa "certain models": BRAK DANYCH w odczytanej stronie), predefiniowane postacie cyfrowe, autoryzowane zasoby osob rzeczywistych. Referencje (obrazy/wideo/audio) i tryby klatek pierwszej/ostatniej wykluczaja sie. | obrazy | adresy URL | REST |
| B-6 | **Prompt.** Jezyk promptu: angielski (Seedance 2.5 dodatkowo: hiszpanski, indonezyjski, portugalski, japonski, malajski, tajski, arabski, wietnamski, koreanski; polskiego brak); zalecana dlugosc do 1000 slow angielskich. Powiaz zasoby z postaciami przez numeracje: np. "Image 1 ... uses the voice timbre from Audio 1"; kwestie w nawiasach klamrowych `{}`, efekty `<>`, muzyka `()`, napisy `【】`; "no BGM" ograniczajace muzyke (nie zawsze skuteczne; dostawca opisuje obejscia). | prompt | tekst | — |
| B-7 | **Utworz zadanie:** `POST https://ark.ap-southeast.bytepluses.com/api/v3/contents/generations/tasks`. | JSON | `id` zadania | REST |
| B-8 | **Odpytuj:** `GET .../contents/generations/tasks/{id}`; statusy `queued`, `running`, `succeeded`, `failed`, `expired`, `cancelled`; anulowanie tylko zadania `queued` (`DELETE`); `callback_url` (wymaga publicznego serwera; z Claude Code praktyczny jest polling). | id | `content.video_url` | REST |
| B-9 | **Pobierz wynik w ciagu 24 h** (`video_url`, opcjonalnie `last_frame_url` przy `return_last_frame: true`, do laczenia klipow). Wynik: MP4 (H.264/H.265, audio AAC/MP3) lub MOV (H.264, PCM; zalecany do edycji i przedluzania), stereo przy `generate_audio: true`. | `video_url` | plik wideo | REST |

Szkielet zadania (znaczniki miejsca; model `dreamina-seedance-2-5-260628`, wariant Flash: `dreamina-seedance-2-5-flash-261115`):

```json
{
  "model": "dreamina-seedance-2-5-260628",
  "content": [
    {"type": "text", "text": "<prompt EN; Image 1 uses the voice timbre from Audio 1; kwestie w {}>"},
    {"type": "image_url", "image_url": {"url": "<URL_OBRAZU>"}, "role": "reference_image"},
    {"type": "audio_url", "audio_url": {"url": "<URL_AUDIO>"}, "role": "reference_audio"}
  ],
  "resolution": "720p",
  "ratio": "16:9",
  "duration": 10,
  "generate_audio": true,
  "watermark": false,
  "return_last_frame": true
}
```

**Limity B (Z1, Z7):** klip 4-30 s calkowite albo `-1` (model wybiera dlugosc); rozdzielczosci 480p, 720p, 1080p, 4k (Flash: 480p i 720p); proporcje `16:9`, `4:3`, `1:1`, `3:4`, `9:16`, `21:9`, `adaptive`; **limit zapytan: konto indywidualne 180 RPM i 3 zadania rownolegle**, przedsiebiorstwo 600 RPM i 10 rownolegle (Seedance 2.5 oraz Flash; dla 2.0 w 4K: 15 RPM i 1 rownolegle); tryb Draft (podglad 480p, potem wersja finalna z `draft_task.id`; id waznosc 14 dni dla id utworzonych od 2026-10-28 10:00 UTC+8) — parametry Draft sa automatycznie powtarzane, nie podaje sie ich ponownie; wejscie wideo do 10 klipow, lacznie 30 s (Flash: 5). `seed`: w Z1 parametr `seed` ma jako obslugiwane modele tylko Seedance-1.0-pro i Seedance-1.0-pro-fast, czyli dla serii 2.5 nie jest udokumentowany (zgodnie z ElevenLabs: brak seed); lista parametrow w RESEARCH-003 wymienia `seed` ogolnie, bez rozroznienia modeli (S4). Wyjscie 1080p i 4K w serii 2.5: "use 10-bit color depth and H.265/HEVC encoding" (Z1); kodek moze nie odtwarzac sie w niektorych odtwarzaczach. Rzeczywista dlugosc wyniku zwracana w `duration` to liczba calkowita (klatki / 24, zaokraglona w dol).

**Koszty B (Z6, odczyt 2026-12-05; wzor tokenow: (czas wejsciowego wideo + czas wyjscia) x szerokosc x wysokosc x klatki na s / 1024; cena za 1 mln tokenow, wejscie bez wideo):**

| Model | 480p i 720p | 1080p | 4K | Przyklad 5 s, 16:9 (cennik): 480p / 720p / 1080p / 4K |
|---|---|---|---|---|
| Seedance 2.5 | 10,70 USD | 11,70 USD | 4,70 USD | 0,514 / 1,156 / 2,843 / 4,568 USD |
| Seedance 2.5 Flash | 7,00 USD | nieobslugiwane | nieobslugiwane | 0,34 / 0,76 USD / — / — |

Zastosowanie wzoru (WYLICZENIE operatora, nie wartosc z cennika): 1080p 16:9 = 48 600 tokenow na sekunde, 30-sekundowy klip = 1 458 000 tokenow, czyli okolo 17,06 USD (11,70 USD za 1 mln); 720p = 21 600 tokenow na sekunde, 30 s okolo 6,93 USD (przyklady cennika 5 s zgodne). Cennik podaje osobna, nizsza stawke za wejscie z wideo (Seedance 2.5: 6,40 USD za 1 mln tokenow dla 480p i 720p, 7,00 USD dla 1080p, 2,90 USD dla 4K; Flash: 4,30 USD) oraz minimalne zuzycie tokenow przy wejsciu z wideo (Z6; tabele minimow sa na zewnetrznych stronach, nie odczytane: BRAK DANYCH). Generowanie dzwieku nie zmienia ceny w odczytanych zrodlach (RESEARCH-001 sek. o audio). Koszt audio ElevenLabs (TTS, kredyty): sekcja 3.A.

**Znane ograniczenia B:** referencja glosu bywa niewierna wzgledem nagrania (Z5, sekcja "Inaccurate voice reference"; dostawca zaleca opis cech glosu w prompcie i styl kwestii zblizony do referencji); przy wielu postaciach mozliwe przypisanie glosu do zlej postaci ("characters may be mismatched with their reference images, voice timbres, or order of appearance"; zalecenie: wgrywac zasoby w kolejnosci pojawiania sie postaci); dostawca opisuje przypadki, w ktorych zakaz muzyki ("no BGM") nie dziala, i podaje obejscia (powtorzenie ograniczenia, wyliczenie terminow muzycznych, wyizolowanie glosu po generowaniu); zachowanie przy kwestiach po polsku: BRAK DANYCH (sekcja 4.1). Referencja audio nie jest udokumentowana przez BytePlus jako sciezka wypowiadana dokladnie z synchronizacja ust (W9b); ElevenLabs podaje lip-sync jako przyklad zastosowania `audios` (W9a).

---

### 3.C Sciezka C — platformy posredniczace (Seedance 2.5 u posrednika + glos ElevenLabs)

**Co to jest:** Seedance 2.5 uruchamiany nie u ByteDance/BytePlus ani w ElevenLabs, lecz u zewnetrznego dostawcy API, do ktorego wgrywa sie referencje audio (np. wygenerowane w ElevenLabs). Zrodlem odczytanym bezposrednio jest tylko jeden posrednik: repozytorium `fal-ai/seedance-2.5-api` (Z28, rzad 4, B, odczyt README 2026-12-05). Strony `fal.ai` (cennik, dokumentacja, rejestracja) oraz strony pozostalych posrednikow byly zablokowane w sesji (odczyt Z) albo znane tylko z wyszukiwarki (P, rzad 5). Dlatego sciezka C jest opisana **tylko na podstawie jednego README rzedu 4**; kazdy krok jest **NIEPOTWIERDZONY** zrodlem pierwotnym.

**Wazne rozroznienie (twierdzenie W4):** "platforma wpina API ElevenLabs" moze znaczyc (C1) posrednik hostuje Seedance, a plik audio z ElevenLabs wgrywa uzytkownik (to jest to samo polaczenie reczne co w sciezce B, tylko pod innym adresem API), albo (C2) posrednik sam wola API ElevenLabs i dolacza glos. README `fal-ai/seedance-2.5-api` nie zawiera slowa "ElevenLabs" (sprawdzone wyszukiwaniem tekstu 2026-12-05), wiec C2 jest tam **BRAK DANYCH**; deklaracje agregatorow o glosach ElevenLabs sa rzedu 5 i NIEPOTWIERDZONE (Z30).

**Czy da sie przez REST:** wg README tak (naglowek `Authorization: Key $FAL_KEY`, adres `https://fal.run/<model_id>`; klient `fal-client` jest tylko opcja). Kolejka asynchroniczna (adresy, statusy) w README nie jest opisana: BRAK DANYCH. **Wymaga interfejsu webowego:** zalozenie konta i klucza oraz platnosc: BRAK DANYCH (strony zablokowane).

| # | Krok | Wejscie | Wyjscie | Status zrodla |
|---|---|---|---|---|
| C-1 | **Konto i klucz u posrednika** (u fal.ai: klucz `FAL_KEY` w zmiennej srodowiskowej). Wymagany plan, saldo, kraj, weryfikacja: BRAK DANYCH. README podaje: endpointy publiczne, "no request access"; hosting w USA i umowa z podmiotem amerykanskim. | konto | klucz (sekret) | NIEPOTWIERDZONE (rzad 4) |
| C-2 | **Audio z ElevenLabs** wg sekcji 4.2; ograniczenia pliku u posrednika wg README: MP3 lub WAV, **1,8-30,2 s** kazdy plik, **30,2 s lacznie**, do 15 MB kazdy, do 10 plikow (sprzecznosc z BytePlus "2-30 s": S3). | tekst, `voice_id` | plik audio | NIEPOTWIERDZONE |
| C-3 | **Udostepnij pliki przez adres URL** (`audio_urls`, `image_urls`, `video_urls` to listy adresow; sposob wgrania pliku do magazynu posrednika: BRAK DANYCH w README). Obrazy: JPG, PNG, WebP, BMP, TIFF, GIF, HEIC, HEIF do 30 MB, do 30 sztuk; wideo: MP4 lub MOV, 1,8-30,2 s kazdy, 30,2 s lacznie, do 200 MB kazdy, do 10 sztuk; wideo 300-6000 px, proporcje 0,4-2,5, 24-60 FPS; razem maks. 50 plikow. | pliki | adresy URL | NIEPOTWIERDZONE |
| C-4 | **Wybierz endpoint:** `bytedance/seedance-2.5/us/reference-to-video` (omni: obrazy, wideo, audio, edycja, przedluzanie), `.../image-to-video` (klatka startowa i koncowa), `.../text-to-video`, `.../draft/complete` (dokonczenie podgladu 480p w 1080p lub 4K; `draft_id` wazny 14 dni). | — | model_id | NIEPOTWIERDZONE |
| C-5 | **Ustawienia (reference-to-video):** `prompt` z tagami `@Image1`, `@Video1`, `@Audio1`; `task` (`reference`, `editing`, `extension`, `auto`); `resolution` (480p, 720p, 1080p, 4k; domyslnie 720p); `duration` (`auto` albo "4"-"30"; ciag znakow); `aspect_ratio` (auto, 21:9, 16:9, 4:3, 1:1, 3:4, 9:16); `generate_audio` (domyslnie true); `seed` (jest w README tego posrednika; nie ma go w API ElevenLabs: S4); `output_format` (mp4, mov); `codec` (auto, H264, H265); `bitrate_mode` (standard, high); `return_last_frame`; `end_user_id`. | JSON | zlecenie | NIEPOTWIERDZONE |
| C-6 | **Generuj i pobierz:** odpowiedz zawiera `video.url` (czas waznosci adresu: BRAK DANYCH). Eksport: MP4 lub MOV, H.264 lub H.265. | — | plik wideo | NIEPOTWIERDZONE |

**Limity C (Z28):** 4-30 s, do 4K, do 50 plikow referencyjnych lacznie; pojedyncze wideo przedluzane do 120 s (do modelu trafia ostatnie 30,2 s). **Koszty C (Z28):** "$0.0214 / 1K tokens" dla czterech endpointow; README: "Token count scales with resolution and duration. Each model page shows the cost for your settings. Generating audio does not change the price." Przeliczenie operatora na te sama jednostke co cennik BytePlus (sekcja 3.B): 21,40 USD za 1 mln tokenow (WYLICZENIE: 0,0214 x 1000); sposob liczenia tokenow u posrednika (czy taki sam jak u BytePlus): BRAK DANYCH, wiec kosztu klipu nie przeliczam. **Znane ograniczenia C:** rzad 4; polski jako jezyk mowy nie jest wymieniony (README nie mowi nic o jezykach); README zawiera przyklad "lip-synced to @Audio1" i zdanie "lip-synced speech at no extra cost" (deklaracja posrednika, W9a/W9b); zakaz prawdziwych twarzy (BytePlus) a polityka posrednika: BRAK DANYCH; pozostali posrednicy z opisu wlasciciela (`seedance2video.io`) nie zostali znalezieni ani odczytani (Z30, P).

---

### 3.D Sciezka D — wideo z Seedance 2.5, potem osobny modul ElevenLabs Lip Sync ze sciezka glosowa ElevenLabs

**Co to jest (Z9, Z11, Z12, Z14, Z15):** dwa etapy. Etap 1: klip z Seedance 2.5 (sciezka A, B albo C). Etap 2: polska sciezka mowy z ElevenLabs TTS (sekcja 4.2), potem model lip-sync, ktory przerysowuje ruch ust w gotowym wideo tak, by pasowal do nowego nagrania. "Lip Sync w ElevenLabs" to **zestaw modeli podmiotow trzecich**, nie jedno narzedzie (ustalenie 1.4/4); wlasciwosci zaleza od wybranego modelu.

**Modele wideo-na-wideo (wejscie: gotowy klip + nagranie mowy; Z11):** Sync 3, Sync Lipsync 2 Pro, Veed Lipsync, Veed Lipsync 2.0. **Modele obraz-na-wideo (wejscie: jeden obraz + nagranie; nie przerabiaja gotowego klipu):** Creatify Aurora, Creatify Aurora 2, Veed Fabric, HeyGen Avatar 4 (oraz HeyGen Avatar 6 na stronach produktu), OmniHuman 1.5 (niedostepny w USA), MiniMax H3 Max Lip Sync. Dla sciezki D, ktora ma przerobic klip z Seedance, znaczenie maja modele wideo-na-wideo; modele obraz-na-wideo tworza nowy klip "gadajacej glowy" i naleza raczej do wariantu bez gotowego wideo.

**Czy da sie przez REST:** **tylko czesciowo.** Dokumentowana lista `model_id` w `POST /v1/flows/video` zawiera lip-sync obraz+audio (`creatify-aurora`, `creatify-aurora-2`), a **nie zawiera** modeli wideo+audio (Sync, Veed) (Z9; ustalenie 1.4/5). Wideo-na-wideo da sie wywolac w kodzie wylacznie przez szablon Flows zbudowany w interfejsie webowym i uruchamiany `POST /v1/flows/templates/{template_id}/runs` (Z12, Z24, Z26); czy wezel lip-sync w szablonie przyjmuje wideo z zewnatrz (wgranie przez `/v1/assets`) i jakie sa jego limity: BRAK DANYCH (strona Flows zwraca 403, Z-odczyt zablokowany). **Wymaga interfejsu webowego:** wybor modelu lip-sync w aplikacji Image & Video, budowa szablonu Flows.

| # | Krok | Wejscie | Wyjscie | Gdzie |
|---|---|---|---|---|
| D-1 | **Wygeneruj klip w Seedance 2.5** (kroki A, B albo C). Ustaw `generate_audio` zgodnie z celem: dzwiek z Seedance moze zostac jako tlo albo zostac wylaczony. Czy lip-sync zachowuje inne warstwy dzwieku z klipu: BRAK DANYCH (dokumentacja modeli mowi tylko o "New speech audio file" i o przeanimowaniu ust). Tlo, efekty i muzyke trzeba wiec planowac osobno (sekcja 4.5). | prompt, referencje | klip MP4 | wg A/B/C |
| D-2 | **Konto i plan ElevenLabs** (jak A-1; Image & Video od Starter, API od Pro; modele lip-sync sa w tej samej puli kredytow). | — | — | web |
| D-3 | **Wygeneruj polska sciezke mowy** w ElevenLabs: TTS Eleven v4, `language_code` `pl` (polski jest na liscie jezykow v4), `output_format` np. `wav_44100` (wymaga planu Pro) albo `mp3_44100_128`, endpoint `with-timestamps` zwraca zarazem znaczniki czasu znakow (sekcja 4.2). Jedna linia = jeden plik (nazwy: sekcja 5). Dla dialogu wielu postaci: Text to Dialogue (`/v1/text-to-dialogue/with-timestamps`) daje segmenty glosow z czasami. | tekst PL, `voice_id` | plik audio + `alignment` | REST |
| D-4 | **Wgraj klip i nagranie** do aplikacji (Image & Video) albo jako zasoby Flows (`/v1/assets`). Limity wideo i audio dla Sync 3, Sync Lipsync 2 Pro, Veed Lipsync (dlugosc, rozdzielczosc, rozmiar, liczba mowcow w kadrze): **BRAK DANYCH** w odczytanej dokumentacji. Znane granice innych modeli lip-sync: Creatify Aurora 2 — nagranie najwyzej 59,7 s (14,375 s przy 2K); MiniMax H3 Max Lip Sync — nagranie 5-14,8 s. Uwaga dokumentacji: "For best results, the video should contain a detectable figure." (Sync 3, Veed Lipsync, Veed Lipsync 2.0). | klip, plik audio | zasoby | web / REST |
| D-5 | **Wybierz model lip-sync** (lista w sekcji powyzej) i uruchom; ElevenLabs podaje liczbe wariantow naraz: Sync Lipsync 2 Pro do 4, Veed Lipsync 2.0 do 4. Cena: "Varies based on input, settings and duration" (kwota w kredytach pokazywana przed generowaniem). Rozdzielczosc wyniku: Sync 3 "native 4K" (strona produktu Z15), Sync Lipsync 2 Pro "support 4K output" (Z11); Veed: BRAK DANYCH. | wybor modelu | zlecenie | web |
| D-6 | **Pobierz wynik:** MP4 (H.264, H.265) albo "Edit in Studio" (Z11); do dalszego skladania w Studio lub w Flows (wezel Studio, Z12). Czas generowania i limit rownoleglych zlecen lip-sync: BRAK DANYCH. | wynik | plik MP4 | web / REST (szablon) |
| D-7 | **Kontrola zgodnosci z osia czasu:** transkrypcja wyniku ze znacznikami slow (Scribe v3, "Precise word-level timestamps", Z17) albo Forced Alignment (Z22) i porownanie z planem w ms (sekcja 4.4). | wynik, tekst | roznice w ms | REST |

**Limity D:** zrodlo nagrania mowy: tekst do 100 000 znakow na zapytanie Eleven v4 (dokumentacja modeli, Z17) wobec limitu 10 000 znakow na generacje w aplikacji webowej (Z16; sprzecznosc powierzchni: S5); lip-sync: patrz D-4. **Koszty D:** TTS: 1 kredyt za znak (Eleven v4); lip-sync: kredyty zalezne od wejscia i dlugosci, BRAK DANYCH o stawce; klip Seedance: sekcje 3.A i 3.B. **Znane ograniczenia D:** dokumentacja Dubbing (Z25) nie wspomina o lip-sync (milczenie zrodla, nie zaprzeczenie), a podaje, ze zdubbingowane wideo to "a high-quality preview, not a production master" i ze oryginalne tlo audio jest zachowane; jezyki: Sync 3 deklaruje 95+ jezykow (strona marketingowa, Z15), strona "Lip Sync AI" ElevenLabs podaje "over 30 languages" dla syntezy glosu w tym narzedziu (Z14) — sprzecznosc S6; lista jezykow poszczegolnych modeli lip-sync z polskim: BRAK DANYCH; zalecenie "ta droga dla polskiej dykcji" nie wystepuje w dokumentacji (W5b).

---

## 4. Polski, lip-sync i os ms / 24 fps

Ta sekcja zbiera fakty bez wyboru sciezki (ECHO-027). Zasada: co zrodlo pierwotne mowi, jest podane z cytatem; czego nie mowi, jest BRAK DANYCH.

### 4.1 Polski w Seedance 2.5

| Pole | Wynik | Zrodlo (rzad, odczyt) |
|---|---|---|
| Jezyki mowy z lista oficjalna | 11: chinski, angielski, hiszpanski, indonezyjski, malajski, tajski, arabski, portugalski, wietnamski, japonski, koreanski. **Polskiego na liscie nie ma.** Slowo "Polish" nie wystepuje w odczytanych stronach Z1, Z2, Z3 (przeszukane 2026-12-05). | Z2 (1, B): "Supports 11 languages: Chinese, English, Spanish, Indonesian, Malay, Thai, Arabic, Portuguese, Vietnamese, Japanese, and Korean." |
| Jezyki promptu | Wszystkie modele: angielski; seria 2.5 dodatkowo: hiszpanski, indonezyjski, portugalski, japonski, malajski, tajski, arabski, wietnamski, koreanski. Polskiego brak. Zalecana dlugosc: do 1000 slow angielskich. | Z1 (1, B): "Supported prompt languages: All models support English prompts. Dreamina-Seedance-2.5 series additionally supports Spanish, Indonesian, Portuguese, Japanese, Malay, Thai, Arabic, Vietnamese, and Korean." |
| Co zrodlo mowi o jezyku kwestii | "For non-Chinese dialogue, it is recommended to specify the language before the dialogue." Kwestie w `{}`; "It is recommended to put dialogue content in double quotes" (opis `generate_audio`). | Z3 (1, B); Z1 (1, B) |
| Czy polski dziala w praktyce | **BRAK DANYCH.** RESEARCH-002 i RESEARCH-005: polski w Seedance 2.5 = BRAK DANYCH (dostawca nie pisze "nie"; "jedyna droga do ustalenia to test probny"). Zadnego testu polskiej mowy w odczytanych zrodlach nie znaleziono. Zgodne z ECHO-062: szczegoly techniczne sa NIEPOTW. do sprawdzenia w tescie zerowym, nie faktem. | R002, R005 (zatwierdzone badania, odczyt 2026-12-05) |
| Zachowanie poza lista | NIEPOTWIERDZONE (W3d): zrodla pierwotne nie opisuja, co sie dzieje dla jezyka spoza listy; zadne zrodlo rzedu 1 nie potwierdza ani nie wyklucza znieksztalcen. | Z2, Z3 milcza; Z29-Z31 (5, P) |
| Wiernosc glosu referencyjnego | Dokumentacja serii 2.0 opisuje, ze glos w wyniku moze sie "differs significantly" od referencji; dla serii 2.5 odpowiedniej sekcji w odczytanych stronach nie ma (BRAK DANYCH, czy poprawiono). | Z5 (1, B, seria 2.0) |
| Technika dla zmiany jezyka mowy w istniejacym wideo | Dokumentacja opisuje (na przykladzie tlumaczenia na chinski) sposob promptu: pelny tekst kwestii kazdej postaci, os czasu dla kazdej postaci i wymog "word-level lip synchronization" z kryteriami odbioru; jako typowe bledy podaje m.in. pozostawanie mowy w jezyku zrodlowym, przypisanie glosu do zlej postaci i nieprecyzyjny ruch ust ("the Chinese lip movements may be inaccurate"). Zastosowanie do polskiego: BRAK DANYCH. | Z3 (1, B) |

### 4.2 Polski w ElevenLabs (TTS, glosy, klonowanie, znaczniki czasu)

| Pole | Wynik | Zrodlo |
|---|---|---|
| Model mowy | `eleven_v4`: "90+ languages", limit "100,000 character limit" (dokumentacja modeli, API); polski (`pl`) jest na liscie jezykow Eleven v4 (Polish (pl)). | Z17 (1, B); Z18 (1, B, strona Eleven v4) |
| Sterowanie odczytem | Znaczniki dzwiekowe (np. `[whispering]`, `[shouting]`, `[laughing]`); "Style and Speed sliders are not available in Eleven v4, and SSML is not supported." Dokumentacja zastrzega: znaczniki "They're not perfect yet". Skutek dla osi czasu: w odczytanej dokumentacji v4 nie ma parametru zadanej dlugosci kwestii; czas trwania wynika z syntezy (BRAK DANYCH o innej kontroli tempa). | Z18 (1, B) |
| Powtarzalnosc | `seed` w TTS: "best effort to sample deterministically ... Determinism is not guaranteed". `previous_text` i kolejne pola poprawiaja ciaglosc przy laczeniu generacji. | Z19 (1, B) |
| Klonowanie glosu i akcent | Eleven v4 przy klonie: wymowa w jezyku docelowym ma byc naturalna, nie z akcentem jezyka referencji ("natural, fluent English rather than English spoken with a Korean accent"). Zachowanie dla polskiego klonu i polskiego tekstu: BRAK DANYCH (przyklad dokumentacji dotyczy angielskiego). | Z18 (1, B) |
| Wiele postaci | Text to Dialogue (`POST /v1/text-to-dialogue/with-timestamps`): wejscie to lista linii z `voice_id`; odpowiedz: `voice_segments` z `start_time_seconds`, `end_time_seconds`, `dialogue_input_index`, indeksami znakow; plus `alignment` znakow. Eleven v4 "Support for natural multi-speaker dialogue". Czy polski w Text to Dialogue: BRAK DANYCH (strona endpointu nie podaje listy jezykow). | Z20 (1, B); Z17 |
| Znaczniki czasu TTS | `POST /v1/text-to-speech/{voice_id}/with-timestamps`: odpowiedz `audio_base64`, `alignment` oraz `normalized_alignment` z tablicami `characters`, `character_start_times_seconds`, `character_end_times_seconds` (liczby zmiennoprzecinkowe, w **sekundach**). Dokumentacja nie podaje dokladnosci (rozdzielczosci) tych wartosci: BRAK DANYCH. | Z19 (1, B) |
| Formaty wyjscia audio | m.in. `mp3_44100_128` (domyslny), `mp3_44100_192` (od planu Creator), `wav_44100` i `pcm_44100` (sample rate 44,1 kHz: od planu Pro), `wav_48000`, `wav_24000`, `opus_48000_*`. | Z19 (1, B) |
| Dopasowanie nagrania do tekstu po fakcie | Forced Alignment: "turns spoken audio and text into a time-aligned transcript"; polski jest na liscie jezykow strony ("Polish"); limity: plik do 3 GB, nagranie do 10 godzin, tekst do 675 000 znakow; diaryzacja nieobslugiwana; cena jak Speech to Text. Dokladnosc czasu: BRAK DANYCH. | Z22 (1, B) |
| Rozpoznawanie mowy ze znacznikami slow | Scribe v3: "Precise word-level timestamps", diaryzacja do 32 mowcow (opis modelu). Czy Scribe v3 obsluguje polski i dokladnosc: BRAK DANYCH w odczytanym fragmencie (lista jezykow nie byla czytana). | Z17 (1, B) |
| Plany i kredyty | TTS: 1 kredyt za znak (w aplikacji; w API Eleven v4 tez 1 kredyt, modele Turbo i Flash 0,5); w aplikacji pojedyncza generacja do 10 000 znakow na v4 (5 000 na innych modelach). Plany: Z16. | Z16 (1, B) |

### 4.3 Polski i lip-sync w ElevenLabs Lip Sync

| Pole | Wynik | Zrodlo |
|---|---|---|
| Jezyki | Sync 3: "Supports 95+ languages for accurate lip motion in visual dubbing and cross-language content" (deklaracja marketingowa, bez listy). Strona "Lip Sync AI": "over 30 languages" dla syntezy glosu w narzedziu Aurora (sprzecznosc S6). Polski dla Sync Lipsync 2 Pro, Veed Lipsync, Veed Lipsync 2.0: **BRAK DANYCH**. | Z15 (1, B); Z14 (1, B) |
| Wejscia | Sync 3, Sync Lipsync 2 Pro, Veed Lipsync, Veed Lipsync 2.0: "Source Video" + "Speech Audio" (video-to-video). Aurora, Aurora 2, Veed Fabric, HeyGen Avatar, OmniHuman 1.5, MiniMax H3 Max Lip Sync: obraz + nagranie. | Z11 (1, B) |
| Limity dlugosci wideo i rozdzielczosci | Sync 3 i Sync Lipsync 2 Pro: dlugosc wejscia BRAK DANYCH; rozdzielczosc "native 4K" (Sync 3, marketing) i "support 4K output" (Sync Lipsync 2 Pro). Veed: BRAK DANYCH. Aurora: 480p, 720p; Aurora 2: 480p, 720p, 1080p, 2K, nagranie do 59,7 s (14,375 s przy 2K); MiniMax H3 Max Lip Sync: nagranie 5-14,8 s, wynik do 2K. | Z9, Z11, Z15 |
| Liczba mowcow | Dokumentacja modeli lip-sync nie podaje liczby mowcow w kadrze: **BRAK DANYCH**. Sync 3 deklaruje: "Automatically detects and adapts to obstructions like hands or objects" i "Handles tricky angles, partial faces, close-ups" (marketing). | Z11, Z15 |
| Co dzieje sie z reszta dzwieku klipu | BRAK DANYCH (patrz D-1). | Z11 milczy |
| Co dzieje sie przy rozbieznosci dlugosci wideo i nagrania | BRAK DANYCH. | Z11, Z15 milcza |
| Czy kwestia Seedance po polsku moze zostac nadpisana | Mechanizm lip-sync przyjmuje "New speech audio file" i przeanimowuje usta (Veed Lipsync); to opis mozliwosci, nie zalecenie dla polskiego (W5b). | Z11 |

### 4.4 Os czasu: ms i 24 fps (ECHO-036, ECHO-046)

**Stale z dokumentacji (Z1, Z7, Z32):** tabela "Output" w Z7 (model-list) podaje dla `dreamina-seedance-2-5-260628` i `-flash-261115`: formaty `.mp4` i `.mov`, "24 fps", "4-30 seconds" (zgodnie z RESEARCH-001 i ECHO-036/ECHO-048); odpowiedz GET zwraca pole `framespersecond` (Z32); zwracane `duration` to liczba calkowita: "returned `duration` = actual total frames / 24, rounded down" (przyklad dokumentacji: 133 klatki = 5,54 s, zwracane `duration` = 5). Zlecenie: `duration` calkowite 4-30 s albo `-1` (model wybiera calkowita liczbe sekund). Dlugosc wejsciowego wideo przy edycji: "approximately aligned", roznica do okolo 0,3 s; wideo wygenerowane przez Seedance 2.5 jako wejscie edycji nie zmienia dlugosci (Z3).

**Przeliczenie (WYLICZENIE operatora, wzor z ECHO-036):** 1 klatka = 1000/24 = 41,667 ms; numer klatki = zaokraglenie(ms x 24 / 1000); blad zaokraglenia do polowy klatki, czyli najwyzej 20,833 ms. Przyklady: 500 ms = klatka 12 (0 ms bledu); 1000 ms = klatka 24; 2400 ms = 57,6 = klatka 58 (2416,667 ms, blad +16,667 ms); 5540 ms = 132,96 = klatka 133 (blad +1,667 ms); 12 345 ms = 296,28 = klatka 296 (12 333,333 ms, blad -11,667 ms).

**Czego dostarczaja zrodla do osi czasu:**

| Co | Daje | Jednostka i dokladnosc | Zrodlo |
|---|---|---|---|
| ElevenLabs TTS `with-timestamps` | start i koniec kazdego znaku nagrania | sekundy, liczba zmiennoprzecinkowa; dokladnosc nieopisana (BRAK DANYCH) | Z19 |
| ElevenLabs Text to Dialogue `with-timestamps` | start i koniec segmentu kazdej postaci + znaki | sekundy; jw. | Z20 |
| ElevenLabs Forced Alignment | znaczniki czasu slow lub fraz dla istniejacego nagrania i tekstu | dokumentacja: "exact timestamps for each word or phrase"; jednostka i dokladnosc: BRAK DANYCH | Z22 |
| ElevenLabs Scribe v3 | znaczniki slow w transkrypcji wyniku | "Precise word-level timestamps"; dokladnosc: BRAK DANYCH | Z17 |
| Seedance (BytePlus) | w promptach przyklady odcinkow czasu: naglowek ujecia "Shot 1" z zakresem "0-2s" oraz zapis "[0:00-0:03]"; edycja z "timestamps to specify when edits should take effect" | sekundy; **w odczytanych zrodlach nie ma opisu precyzji milisekundowej** (BRAK DANYCH) | Z3, Z2 |
| Seedance, referencja audio w trybie `reference` | "The input asset is used only as a semantic reference, so users can specify the output video's aspect ratio and duration." (tryb "Unlocked"); audio nie jest wkladane na os czasu | — | Z3 |

**Co wymaga recznego dopasowania (WNIOSEK z powyzszych zrodel, bez wyboru sciezki):**
1. Przeliczenie sekund z `with-timestamps` na milisekundy i klatki wg wzoru powyzej (ElevenLabs nie zwraca klatek).
2. Przesuniecie czasu kazdej kwestii o jej poczatek w scenie (nagrania sa liczone od zera; pauzy miedzy kwestiami nie sa czescia nagrania).
3. Dlugosc klipu: `duration` jest calkowita (sekundy); ujecie o dlugosci niecalkowitej wymaga zaokraglenia i przyciecia w montazu; zadne zrodlo nie obiecuje trafienia w milisekunde (ECHO-036 pkt 3, ECHO-046 pkt 3).
4. Dlugosc referencji audio: do 30 s lacznie na zapytanie (Z1); dluzsza kwestia lub scena wymaga podzialu na klipy i skladania (przedluzanie: `omni_reference_task_type` `extend`, Z1).
5. Weryfikacja po generowaniu: transkrypcja ze znacznikami slow wyniku i porownanie z planem w ms (ECHO-036 pkt 3; narzedzia: Z17, Z22).
6. Sciezka D: wynik lip-sync moze miec inna dlugosc, rozdzielczosc i klatkaz niz wejscie: **BRAK DANYCH** (Z11); trzeba sprawdzic na probie.

### 4.5 Role dzwieku wynikajace ze zrodel (opis, bez wyboru)

- W Seedance 2.5 `generate_audio=true` daje glos, efekty i muzyke w jednej sciezce; `false` daje wideo bez dzwieku (Z1). Audio wgrane jako referencja nie jest dokumentowane jako gotowa sciezka (W3c, W8, W9a, W9b).
- W Seedance 2.5 istnieje edycja audio ("Audio editing - Adds, removes, or modifies audio in video": dodanie lub usuniecie glosu, muzyki, efektow; Z3), z `output_format` `mov` i kodowaniem PCM dla edycji i przedluzania (Z2).
- W sciezce D polska sciezka mowy pochodzi z ElevenLabs TTS i jest dolaczana do klipu przez lip-sync (Z11); zachowanie pozostalych warstw dzwieku: BRAK DANYCH.
- Dubbing ElevenLabs: "The original background audio is retained" (Z25), ale to osobna funkcja tlumaczenia, bez opisu lip-sync w odczytanej dokumentacji.

---

## 5. Co plik sceny musi dostarczyc dla kazdej sciezki i pytanie ABC o sciezke

Plik opisuje **wymagania na plik sceny** wynikajace ze zrodel (sekcje 2-4); nie wybiera sciezki (ECHO-027). Nazwy pol i plikow ponizej to **PROPOZYCJA OPERATORA** (nie decyzja wlasciciela i nie kanon, G2/G3); nazewnictwo plikow audio ma ustalic temat ZERO-PAKIET-026 (ECHO-067, wstrzymany wg ECHO-070). Ostateczny ksztalt pol w plikach scen dostaje temat plikow scen po odpowiedzi na pytanie 5.4 (ECHO-066 pkt 5). Przyklad istniejacej konwencji tabel osi czasu: `docs/produkcja/ZERO-PROD-002-scena1-kling/scena1_kling.md` (klipy K, kwestie L, kolumny "start ms", "koniec ms", "klatka start", "klatka koniec"; odczyt, bez zmian).

### 5.1 Czesc wspolna dla wszystkich sciezek

| Pole w pliku sceny | Tresc | Skad wymog |
|---|---|---|
| Przelacznik stylu | `STYL = REALISTYCZNY / ANIME` i **dwa bloki promptow** (A realistyczny film, B manga/anime) obok wspolnej czesci (kanon, czas, dzwiek, kwestie). Audio (tekst, czas) jest wspolne dla obu stylow; zachowanie modeli audio i lip-sync wobec stylu anime: patrz 5.3. | ECHO-059 |
| Tabela klipow | dla kazdego klipu: `duration` w **calych sekundach** (4-30), start i koniec w ms w scenie, numery klatek (24 fps, wzor sekcji 4.4) | ECHO-036, ECHO-046, Z1 |
| Tabela kwestii | dla kazdej kwestii: identyfikator, mowca, tekst PL doslownie z scenariusza (G2), start i koniec w ms w scenie, start i koniec w ms w klipie (od zera), klatki, plik audio (patrz nizej), referencja glosu | ECHO-046, ECHO-047 |
| Jezyk kwestii | Prompt po angielsku; kwestie w `{}` z jawnym znacznikiem jezyka przed kwestia (zalecenie Z3 dla jezykow nie-chinskich); status polskiego: NIEPOTW. do sprawdzenia w tescie zerowym (sekcja 4.1) | ECHO-048, ECHO-062, Z3 |
| Warstwa wykonania | wymowa, tempo, pauzy, akcent, tembr, emocja, kontekst sytuacji i rozmowy (kto slyszy, co przed i po kwestii, kanal), w dwoch formach: opis do promptu EN i rezyseria glosu PL | ECHO-047, ECHO-068 |
| Nazwa pliku audio kwestii | PROPOZYCJA: `E01_S<nn>_L<nn>_<POSTAC>_pl_v<nn>.wav` (lub `.mp3`), jedna kwestia = jeden plik; nazwa wiaze plik z wierszem tabeli kwestii | ECHO-067 (nazewnictwo w PAKIET-026) |
| Parametry TTS na kwestie | `voice_id` lub opis Voice Design, model `eleven_v4`, `language_code` `pl`, znaczniki dzwiekowe, `previous_text` / `next_text` dla ciaglosci, `seed` (best effort), format wyjscia (sekcja 4.2) | Z18, Z19 |
| Znaczniki czasu | po generowaniu: `alignment` z `with-timestamps` zapisane obok pliku (sekundy) i przeliczone na ms i klatki wg 4.4; dla wielu mowcow `voice_segments` | Z19, Z20 |
| Kontrola | tabela porownania plan (ms) a wynik (transkrypcja ze znacznikami slow) z tolerancja ustalona przez wlasciciela (BRAK DANYCH: zadne zrodlo nie podaje osiagalnej tolerancji) | ECHO-036 pkt 3 |
| Wypelnienia | klipy i kwestie dodane jako WYPELNIENIE oznaczone etykieta i powiazane ze scena | ECHO-061 |
| Pola produktowe, ktorych plik nie zgaduje | wybor glosow z biblioteki i konto ElevenLabs/BytePlus naleza do wlasciciela | ECHO-067 pkt 5 |

### 5.2 Pola zalezne od sciezki

| Pole | A: Seedance 2.5 w ElevenLabs | B: referencje audio w BytePlus | C: posrednik | D: wideo + ElevenLabs Lip Sync |
|---|---|---|---|---|
| Narzedzie i punkt wejscia (wpis jawny w pliku) | aplikacja (A1), szablon Flows (A2) albo `POST /v1/flows/video` (A3) | `POST .../contents/generations/tasks` | adres API posrednika (np. `bytedance/seedance-2.5/us/reference-to-video`) | etap 1 wg A, B lub C; etap 2: model lip-sync w aplikacji lub w szablonie Flows |
| Identyfikator modelu | `bytedance-seedance-v2.5` | `dreamina-seedance-2-5-260628` (Flash: `...-flash-261115`) | wg posrednika | etap 1 jak wyzej; etap 2: nazwa modelu lip-sync (Sync 3, Sync Lipsync 2 Pro, Veed Lipsync 2.0 itd.) |
| Wejscie audio klipu | `audios`: do 10 referencji, lacznie 30 s; format asset / generation / inline_base64 mp3, wav do 25 MB | `audio_url` z `role` `reference_audio`: wav/mp3, 2-30 s, lacznie 30 s, do 15 MB; URL, Base64 albo asset ID | `audio_urls`: MP3/WAV, 1,8-30,2 s, lacznie 30,2 s, do 15 MB (rzad 4) | etap 1: opcjonalnie jak A/B/C; etap 2: jeden plik mowy na linie, limity wg modelu (BRAK DANYCH dla Sync i Veed) |
| Przypisanie referencji do postaci w prompcie | sposob odwolania sie w `prompt` w API ElevenLabs: BRAK DANYCH (pole `prompt` to zwykly tekst; dokumentacja nie podaje skladni znacznikow) | numeracja zasobow w prompcie, np. "Image 1 ... uses the voice timbre from Audio 1" (Z3); kolejnosc zasobow = kolejnosc pojawiania sie postaci (Z3) | tagi `@Image1`, `@Video1`, `@Audio1` (Z28, rzad 4) | etap 2: brak promptu, para wideo + nagranie; przy wielu mowcach kazdy fragment osobno (BRAK DANYCH o wielu mowcach w kadrze) |
| Dlugosc klipu | `duration_secs` calkowite (aplikacja 4-30 s) | `duration` 4-30 lub `-1`; zwracane `duration` = klatki / 24 w dol | `duration` `auto` albo "4"-"30" | dlugosc klipu etapu 1; dlugosc wyniku lip-sync: BRAK DANYCH |
| `generate_audio` | domyslnie `true`; wybor wpisany w plik dla kazdego klipu | domyslnie `true` | domyslnie `true` | wybor wpisany dla kazdego klipu: dzwiek z modelu zostaje, albo jest wylaczony; los pozostalych warstw po lip-sync: BRAK DANYCH |
| Referencje obrazowe postaci | do 30; JPEG, PNG, WebP, HEIC, HEIF; start/koniec klatki wykluczaja referencje | do 30; zakaz wgrywania obrazow z prawdziwymi twarzami (omijanie: zasoby z biblioteki, wyniki modeli, autoryzowane zasoby); `asset://` | do 30; polityka twarzy: BRAK DANYCH | obraz lub wideo z etapu 1; "detectable figure" wymagana przez modele wideo |
| Tryb i powtarzalnosc | brak `seed`; Draft: BRAK DANYCH | brak `seed` w serii 2.5 (Z1); Draft 480p z `draft_task.id` (14 dni) | `seed` w README (rzad 4); Draft 14 dni | `seed` TTS: best effort |
| Eksport i pobranie | MP4 H.264/H.265 (aplikacja); w API `content_url` wazny ok. 1 h | MP4 lub MOV, `video_url` wazny 24 h; 1080p/4K = 10-bit H.265 | MP4 lub MOV, H.264/H.265; waznosc adresu BRAK DANYCH | MP4 H.264/H.265 lub Edit in Studio; Studio / montaz dla warstw dzwieku |
| Plik z danymi do skryptu REST (ECHO-069) | tak dla A3 i A2 (uruchomienie szablonu); budowa Flows w WWW | tak, w calosci | tak (wg README), kolejka BRAK DANYCH | etap 1 tak; lip-sync wideo-na-wideo w REST tylko przez szablon Flows (BRAK DANYCH o portach) |
| Pole kosztu w pliku | kredyty pokazane przed generowaniem (BRAK DANYCH o stawce) + znaki TTS | tokeny wg wzoru Z6 (cennik w sekcji 3.B) + znaki TTS | USD za 1K tokenow (Z28) + znaki TTS | koszt etapu 1 + znaki TTS + kredyty lip-sync (BRAK DANYCH o stawce) |

### 5.3 Styl A i styl B a warstwa audio

- **Wspolne dla obu stylow:** tekst PL, czas w ms, glos (ElevenLabs lub model), plik audio. Zmienia sie tylko blok promptu obrazu (ECHO-059).
- **Lip-sync a styl anime (BRAK DANYCH):** dokumentacja Sync 3 i Sync Lipsync 2 Pro mowi: "Optimized for all content types including live-action, 3D animation, and AI-generated video" (Z11); o animacji 2D / manga w odczytanych zrodlach brak zdania. Modele obraz-na-wideo (Aurora, OmniHuman itd.) maja w dokumentacji przyklady stylizowane (Z14: "hand-drawn anime, 3D animated cartoon-style"), ale to inna funkcja niz przerobienie gotowego klipu.
- **Zakaz twarzy a styl A (BytePlus):** referencje z prawdziwymi twarzami nie sa przyjmowane wprost (Z2); Z1 dopuszcza jako wejscie "original outputs containing human faces from certain models", predefiniowane postacie cyfrowe i autoryzowane zasoby osob rzeczywistych; czy obraz postaci fikcyjnej wygenerowany w innym narzedziu liczy sie jako takie wyjscie, i ktore modele sa "certain": BRAK DANYCH w odczytanych stronach (strona przewodnika portretowego nie byla czytana).
- **Plik sceny musi wskazac `STYL`** przy kazdym zleceniu do modelu, by ten sam plik audio mogl byc uzyty dla obu stylow bez ponownego generowania glosu (zalozenie organizacyjne Operatora, nie wymog zrodla).

### 5.4 Pytanie ABC do wlasciciela

**ZERO-RESEARCH-009-Q1 — Ktora sciezke polaczenia Seedance 2.5 z ElevenLabs wybierasz do dalszych plikow scen?** Warianty opisane neutralnie, bez rekomendacji i bez rankingu (ECHO-027). Wybor sciezki nie wyklucza testu zerowego na jednym klipie (ECHO-062), ktory moze go poprzedzic. Odpowiedz jedna litera; wpis w `autobot/DECYZJE.md` powstaje po jednoznacznej odpowiedzi.

A) **Sciezka A: Seedance 2.5 w ElevenCreative / Flows / API ElevenLabs.** *Skutek:* konto ElevenLabs (plan od Pro dla API; Starter dla aplikacji), zatwierdzenie modeli ByteDance w API przez wsparcie (czas i kryteria BRAK DANYCH), glos i wideo w jednym rozliczeniu kredytow; brak `seed`; rozdzielczosc w aplikacji i w API roznia sie w dokumentacji (S1); pola pliku sceny wg 5.2 kolumna A.
B) **Sciezka B: referencje audio wgrywane wprost w Seedance 2.5 (BytePlus ModelArk).** *Skutek:* konto BytePlus z saldem od 30 USD, klucz API; pelne sterowanie przez REST; glos z ElevenLabs trzeba wgrac jako plik 2-30 s pod publicznym adresem lub Base64; polski poza lista jezykow, BRAK DANYCH o wynikach; zakaz prawdziwych twarzy w referencjach; pola wg 5.2 kolumna B.
C) **Sciezka C: platforma posredniczaca.** *Skutek:* dodatkowy dostawca i umowa (fal.ai wg README: hosting i umowa w USA); w odczytanych zrodlach tylko jedno README rzedu 4; brak potwierdzonej integracji z ElevenLabs po stronie posrednika (W4); pola wg 5.2 kolumna C.
D) **Sciezka D: wideo z Seedance 2.5, potem ElevenLabs Lip Sync ze sciezka glosowa ElevenLabs.** *Skutek:* dwa etapy i dwa rozliczenia; wideo-na-wideo w REST tylko przez szablon Flows zbudowany w interfejsie WWW (BRAK DANYCH o portach); limity dlugosci, rozdzielczosci i liczby mowcow dla Sync i Veed BRAK DANYCH; los dzwieku tla z etapu 1 BRAK DANYCH; polska dykcja zalezy od modelu TTS (polski jest na liscie Eleven v4) i od wybranego modelu lip-sync (polski BRAK DANYCH poza deklaracja Sync 3); pola wg 5.2 kolumna D.
*Uwaga:* kolejnosc A-D jest kolejnoscia ze zlecenia, nie ocena. Sciezki mozna laczyc (np. etap 1 wg B lub C, etap 2 wg D); wtedy odpowiedz "D z etapem 1 wg B" jest pelna odpowiedzia.

---

## 6. Sprzecznosci i luki

### 6.1 Zgodnosc z zatwierdzonymi badaniami RESEARCH-001..008 (tylko odczyt)

| Pole | Co mowia zatwierdzone badania | Co mowi ten plik (odczyt 2026-12-05) | Wynik |
|---|---|---|---|
| Referencje audio Seedance 2.5 | R002 `seedance.md` pole 6: `reference_audio` do 10 klipow, 2-30 s, lacznie do 30 s; mozliwe samo audio bez obrazu | Z1: identycznie (W2a, W2b) | zgodne |
| Polski w Seedance 2.5 | R002, R005: BRAK DANYCH (brak na liscie 11 jezykow; dostawca nie pisze "nie") | Z2, Z1, Z3: brak polskiego na listach; status w praktyce BRAK DANYCH (W5c, sekcja 4.1) | zgodne |
| `generate_audio`, zakres klipu | R001, R005: domyslnie `true`, klip 4-30 s lub `-1`, 24 fps | Z1, Z7: jak wyzej (sekcja 4.4) | zgodne |
| Cennik tokenowy | R001: 11,7 USD za 1 mln tokenow (1080p), 7,0 USD (Flash 720p), wzor tokenow z cennika, 24 fps | Z6: 10,70 / 11,70 / 4,70 USD za 1 mln (480p-720p / 1080p / 4K), Flash 7,00 USD; przyklady 5 s zgodne ze wzorem (sekcja 3.B) | zgodne (R001 podaje stawke 1080p i Flash; stawki 480p/720p i 4K sa nowe w tym pliku) |
| Prog aktywacji i limity | R003: saldo, plan lub pakiet >= 30 USD; R001: 180 RPM i 3 zadania rownolegle | Z8, Z7: jak wyzej (sekcja 3.B) | zgodne |
| Prawdziwe twarze | R003, R005: tylko przez `asset://` | Z1: "do not support directly uploading ... real human faces"; wyjatki: wyniki wybranych modeli, postacie cyfrowe, zasoby autoryzowane | zgodne co do zakazu; wyjatki opisane dokladniej w Z1 |
| `seed` | R003 wymienia `seed` w ogolnym ciele zapytania | Z1: `seed` ma jako obslugiwane tylko Seedance-1.0-pro i -pro-fast; ElevenLabs: brak seed dla 2.5 | pozorna sprzecznosc: S4 |
| ElevenLabs | R002..R008 praktycznie nie opisuja ElevenLabs (R008: 3 wzmianki) | cala sekcja 3.A, 3.D i 4.2-4.3 jest nowa | nowe, bez konfliktu |
| Audio-wejscie poza Seedance (BytePlus) | R005 nie wymienia BytePlus Seed Audio 1.5 | Z7, Z6: osobny model audio `dola-seed-audio-1-5-261128` (text-to-audio, multimodal reference-to-audio, audio track separation, video translation and dubbing; .mp3; napisy .srt/.jsonl) | nowe (luka L12) |

### 6.2 Sprzecznosci miedzy zrodlami (nie rozstrzygam)

| ID | Sprzecznosc | Strona 1 (zrodlo, cytat) | Strona 2 (zrodlo, cytat) |
|---|---|---|---|
| S1 | Rozdzielczosc Seedance 2.5 w ElevenLabs | Z11 (aplikacja, rzad 1): "Resolutions: 480p, 720p" | Z9 (API, rzad 1): `resolution` "Allowed values: 480p, 720p, 1080p, 4k"; Z12 (blog, rzad 1): "Seedance 2.5 4K" w Flows |
| S2 | Kto moze uzyskac modele ByteDance w API ElevenLabs | Z11: "Enterprise customers can contact support to request access." | Z9: "Contact support to request access." (bez Enterprise); Z12 i Z16: "API ... Pro plans and above" |
| S3 | Minimalna dlugosc pliku audio | Z1 (rzad 1): "Each audio clip must be 2-30 seconds long"; lacznie 30 s | Z28 (rzad 4): "1.8-30.2s each, 30.2s combined" |
| S4 | `seed` dla Seedance 2.5 | Z1 (rzad 1): `seed` dla Seedance-1.0-pro i -pro-fast, nie dla 2.5; Z11 i Z9: "does not expose a seed control" / "no seed" | Z28 (rzad 4): `seed` "Random seed for reproducibility" w reference-to-video; R003: `seed` w ogolnym ciele |
| S5 | Limit znakow Eleven v4 | Z17 i Z21 (API): "100,000 character limit" | Z16: "In the web app, a single generation can run to 10,000 characters on Eleven v4" (powierzchnie roznia sie; nie sprzecznosc w sensie logicznym, ale rozne limity dla tego samego modelu) |
| S6 | Jezyki lip-sync | Z15 (Sync 3): "Supports 95+ languages" | Z14 (strona Lip Sync AI): "Produce content in over 30 languages with seamless voice integration" |
| S7 | Rozdzielczosc wyniku lip-sync | Z14: "Download 480p or 720p MP4" (Aurora) | Z9: Aurora 2 "480p, 720p, 1080p, 2K"; Z15: Sync 3 "native 4K" |
| S8 | Lista modeli lip-sync | Z11 (dokumentacja): Creatify Aurora, Veed Fabric, HeyGen Avatar 4, Sync 3, Sync Lipsync 2 Pro, OmniHuman 1.5, MiniMax H3 Max Lip Sync, Veed Lipsync, Veed Lipsync 2.0; w "Enhancing your creations": tylko Omnihuman 1.5 i Veed LipSync | Z14 (strona produktu): Creatify Aurora, Aurora 2.0, HeyGen Avatar 6, HeyGen Avatar 4, Veed Fabric 1.0, Sync 3, OmniHuman 1.5 |

### 6.3 Luki (BRAK DANYCH; gdzie szukano)

| ID | Luka | Gdzie szukano |
|---|---|---|
| L1 | Kryteria i czas zatwierdzenia modeli ByteDance w API ElevenLabs; czy wystarczy plan Pro | Z9, Z11, Z16, Z12 |
| L2 | Seedance 2.5 Flash w dokumentacji technicznej ElevenLabs (jest tylko na stronie produktu Z13) | Z11, Z9, Z17 |
| L3 | Video Edit i Video Extend w `POST /v1/flows/video` (lista `model_id` ich nie zawiera) | Z9 |
| L4 | Polska mowa w Seedance 2.5: wynik testu, zachowanie poza lista jezykow | Z1, Z2, Z3, R002, R005; brak testu |
| L5 | Polski w modelach lip-sync poza deklaracja Sync 3; listy jezykow Sync Lipsync 2 Pro i Veed | Z11, Z14, Z15 |
| L6 | Limity wideo (dlugosc, rozdzielczosc, rozmiar) i liczba mowcow dla Sync 3, Sync Lipsync 2 Pro, Veed Lipsync | Z11, Z15 |
| L7 | Co lip-sync robi z pozostalymi warstwami dzwieku, klatkazem i dlugoscia wyniku | Z11, Z15 |
| L8 | Funkcja Chimera: strona produktu, dokumentacja, API, cena, jezyki (tylko wpis konta na X, rzad 5, odczyt P) | Z27 (brak w indeksie), `elevenlabs.io/chimera` i `elevenlabs.io/templates/chimera` (strony bez tresci o Chimera), Z29 |
| L9 | Flows: lista wezlow, id portow, wezel lip-sync, limity i przyklady uruchomienia szablonu (strony dokumentacji Flows zwrocily 403/"not logged in") | Z27, strony `docs/eleven-creative/flows` i poradnik Flows |
| L10 | Kredyty za klip Seedance 2.5 i za lip-sync w ElevenLabs; limity zapytan API Flows | Z11, Z16, Z9 |
| L11 | Posrednicy poza fal.ai (w tym `seedance2video.io`): strony niedostepne lub nieznalezione; fal.ai: rejestracja, cennik na stronie, kolejka (hosty zablokowane) | Z28, Z30 |
| L12 | Model audio BytePlus `dola-seed-audio-1-5-261128` (strony tutorial i API audio nie byly czytane): jezyki w tym polski, jakosc | Z7, Z6 |
| L13 | Czy ElevenLabs dziedziczy zakaz prawdziwych twarzy z BytePlus; polityka tresci posrednika | Z1, Z11, Z28 |
| L14 | Dokladnosc (rozdzielczosc) znacznikow czasu ElevenLabs, Forced Alignment i Scribe v3; polski w Scribe v3 | Z19, Z20, Z22, Z17 |
| L15 | Skladnia odwolan do referencji audio w polu `prompt` API ElevenLabs (czy obowiazuje `@Audio1`) | Z9, Z11 |
| L16 | Gdzie wystawic pliki pod publiczny adres dla BytePlus i jak uzyskac `asset ID` dla audio | Z1, Z2 |

---

## 7. Zrodla

### 7.1 Legenda
Rzad: 1 dostawca (dokumentacja, cennik, strona produktu), 4 posrednik/repozytorium/media spolecznosciowe, 5 agregator/streszczenie wyszukiwarki. Odczyt: B bezposredni (HTTP 200), P posredni (WebSearch, strona nieodczytana), Z zablokowany. Data odczytu wszystkich pozycji: 2026-12-05. Metadane stron BytePlus: `UpdatedTime` 2026-12-05T09:54:24Z (identyczny na wszystkich stronach, nie jest data edycji tresci). Wersje produktu: Seedance 2.5 = `dreamina-seedance-2-5-260628`, Flash = `dreamina-seedance-2-5-flash-261115`; ElevenLabs: Eleven v4, Seedance 2.5 w aplikacji i API, SDK JS 2.73.0 / Python 2.73.0 i CLI 1.6.0 (Z26).

### 7.2 Zrodla pierwotne (rzad 1)

| ID | URL | Rodzaj | Wersja produktu | Rzad | Odczyt |
|---|---|---|---|---|---|
| Z1 | https://docs.byteplus.com/en/docs/modelark/create-video-generation-task-api | dokumentacja API | Seedance 2.5, 2.5 Flash, 2.0 | 1 | B |
| Z2 | https://docs.byteplus.com/en/docs/modelark/seedance-2-5 | tutorial serii | Seedance 2.5 | 1 | B |
| Z3 | https://docs.byteplus.com/en/docs/modelark/seedance-2-5-prompt-guide | przewodnik promptow | Seedance 2.5 | 1 | B |
| Z4 | https://docs.byteplus.com/en/docs/modelark/seedance-2-0 | tutorial serii | Seedance 2.0 | 1 | B |
| Z5 | https://docs.byteplus.com/en/docs/modelark/seedance-2-0-prompt-guide | przewodnik promptow | Seedance 2.0 | 1 | B |
| Z6 | https://docs.byteplus.com/en/docs/modelark/model-pricing | cennik | modele Seedance, Seed Audio 1.5 | 1 | B |
| Z7 | https://docs.byteplus.com/en/docs/modelark/model-list | lista modeli, wyjscie, limity | Seedance 2.5, Flash, Seed Audio 1.5 | 1 | B |
| Z8 | https://docs.byteplus.com/en/docs/modelark/seedance-model-activation-usage-and-refund | aktywacja i rozliczenie | Seedance 2.x | 1 | B |
| Z9 | https://elevenlabs.io/docs/api-reference/flows/video/create (wersja .md) | referencja API | `bytedance-seedance-v2.5`, Aurora, Veo | 1 | B |
| Z10 | https://elevenlabs.io/docs/api-reference/flows/video/get (wersja .md) | referencja API | Flows video | 1 | B |
| Z11 | https://elevenlabs.io/docs/eleven-creative/playground/image-video (wersja .md) | dokumentacja aplikacji | ElevenCreative Image & Video | 1 | B |
| Z12 | https://elevenlabs.io/blog/image-video-api (publ. 2026-12-04, autor: Renee Zhang) | blog produktowy | Flows, API Image & Video | 1 | B |
| Z13 | https://elevenlabs.io/video/seedance-2 | strona produktu (tresc o Flash) | Seedance 2.x / 2.5 Flash | 1 | B |
| Z14 | https://elevenlabs.io/lip-sync | strona produktu | Creatify Aurora i inne | 1 | B |
| Z15 | https://elevenlabs.io/video/sync-3 | strona produktu | Sync 3 | 1 | B |
| Z16 | https://elevenlabs.io/pricing | cennik | plany Free..Business | 1 | B |
| Z17 | https://elevenlabs.io/docs/overview/models (wersja .md) | dokumentacja modeli | Eleven v4, Scribe v3 | 1 | B |
| Z18 | https://elevenlabs.io/docs/overview/capabilities/text-to-speech/eleven-v4 (wersja .md) | dokumentacja modelu | Eleven v4 | 1 | B |
| Z19 | https://elevenlabs.io/docs/api-reference/text-to-speech/convert-with-timestamps (wersja .md) | referencja API | TTS with-timestamps | 1 | B |
| Z20 | https://elevenlabs.io/docs/api-reference/text-to-dialogue/convert-with-timestamps (wersja .md) | referencja API | Text to Dialogue | 1 | B |
| Z21 | https://elevenlabs.io/docs/overview/capabilities/text-to-speech (wersja .md) | dokumentacja | TTS (modele, limity znakow) | 1 | B |
| Z22 | https://elevenlabs.io/docs/overview/capabilities/forced-alignment (wersja .md) | dokumentacja | Forced Alignment | 1 | B |
| Z23 | https://elevenlabs.io/docs/api-reference/assets/create (wersja .md) | referencja API | Assets | 1 | B |
| Z24 | https://elevenlabs.io/docs/api-reference/introduction | indeks referencji API (lista endpointow Flows templates) | API v1 | 1 | B |
| Z25 | https://elevenlabs.io/docs/overview/capabilities/dubbing | dokumentacja | Dubbing v1/v2 | 1 | B |
| Z26 | https://elevenlabs.io/docs/changelog (wersja .md) | dziennik zmian | SDK JS/Python 2.73.0, CLI 1.6.0, API | 1 | B |
| Z27 | https://elevenlabs.io/docs/llms.txt | indeks dokumentacji | — | 1 | B |
| Z32 | https://docs.byteplus.com/en/docs/modelark/get-video-generation-task-api | dokumentacja API | zadanie wideo (pola `duration`, `framespersecond`) | 1 | B |

### 7.3 Zrodla rzedu 4 i 5

| ID | URL | Rodzaj | Rzad | Odczyt | Uwaga |
|---|---|---|---|---|---|
| Z28 | https://raw.githubusercontent.com/fal-ai/seedance-2.5-api/main/README.md | README repozytorium posrednika (fal.ai) | 4 | B | strona `fal.ai` zablokowana (Z) |
| Z29 | https://x.com/ElevenCreative/status/2112911862451048478 | wpis konta ElevenCreative (fragment w wyszukiwarce) | 5 | P (host `x.com` zablokowany) | fragment: "Chimera pairs two of the world's leading models, Eleven v4 and Seedance 2.5 ..."; data wpisu wg streszczenia: 2026-10-21 |
| Z30 | https://seeddance.video/ai-voice (wynik wyszukiwarki; strona nieodczytana) oraz wyniki zapytania o `seedance2video.io` (strony nie znaleziono) | agregator / strona posrednika | 5 | P | deklaracja pakietu glosow; wyszukiwarka: "no source confirms an official ElevenLabs integration" |
| Z31 | https://github.com/openstory-so/openstory/issues/1551 oraz https://www.tonpit.com/blog/seedance-2-5-lip-sync-real-recording | zgloszenie projektu zewnetrznego; artykul | 5 | P / Z (hosty zablokowane) | "not yet verified" (zgloszenie); tytul artykulu "Lip-sync to a real recording in Seedance 2.5: the audio reference is not a track" |

Pliki zatwierdzonych badan czytane jako zrodla wtorne (R002 `seedance.md`, R005 `zestawienie_zbiorcze.md`, R001 `seedance.md`, R003 `seedance.md`, R008 `omni_vs_kling.md`): identyfikowane sciezka w 7.4, bez przepisywania tresci.

### 7.4 Hashe SHA-256 zatwierdzonych badan RESEARCH-001..008 (tylko odczyt)

Obliczone 2026-12-05 tuz przed oddaniem poleceniem `sha256sum`. Pliki nie byly zmieniane przez ten temat (`git diff` dla RESEARCH-001..008: pusty). Zrodla zywe (`autobot/DECYZJE.md`, `autobot/SCENARIUSZE.md`, `autobot/REJESTR_TEMATOW.md`) sa cytowane po identyfikatorach, bez hashy.

| Plik (wzgledem `docs/research/`) | SHA-256 |
|---|---|
| `ZERO-RESEARCH-001-porownanie-generatorow-wideo/kling.md` | `acfa1275f3c927908d6946a81309f452072584132df7e948fbf01ba9d3d019f0` |
| `ZERO-RESEARCH-001-porownanie-generatorow-wideo/minimax.md` | `6391a52337edf60815e82847f411d1ccbf95c2524446bf6323e130ac909b7e3a` |
| `ZERO-RESEARCH-001-porownanie-generatorow-wideo/seedance.md` | `8b96637c192a59720af293fada9c31fb811b73c4c79f88710f3ea10bb21a75a0` |
| `ZERO-RESEARCH-001-porownanie-generatorow-wideo/sora2.md` | `03cd1666cad038415ddd13810630e6235b060f1421790e19b12b65d808bbd1c0` |
| `ZERO-RESEARCH-001-porownanie-generatorow-wideo/veo.md` | `d7b7fe3481347328b56b2c7dca7b0006ff7f5d4e82b53fb48775390b472a2fd1` |
| `ZERO-RESEARCH-001-porownanie-generatorow-wideo/zestawienie.md` | `c5c553be852005abaecf9d0b75c42497ad280d413244e4e727fcd841aa13f628` |
| `ZERO-RESEARCH-002-audio-i-jezyk-polski/kling.md` | `a6742ebf2a36c0dab9eea06cadfe5cf6cc31a5ff0e0f843cf3eba3e509ca2671` |
| `ZERO-RESEARCH-002-audio-i-jezyk-polski/minimax.md` | `54f1798bc4f325890bb67e75a1a42c4280b9ff2b40a93e636bcf1ebb621991cd` |
| `ZERO-RESEARCH-002-audio-i-jezyk-polski/seedance.md` | `7eb598b6da6a9eed173ca113ef64f93eec5048ded4d38d01fb3a020ab1ccf7dd` |
| `ZERO-RESEARCH-002-audio-i-jezyk-polski/sora2.md` | `6f9e7dc60c38cb6d4a907cbbac7f300459f144662d7f8035aef1cf5691432006` |
| `ZERO-RESEARCH-002-audio-i-jezyk-polski/veo.md` | `48631cb60fa7dd550f90a29bf1762840c91b133b5a4beb25cffe038b6b8867f3` |
| `ZERO-RESEARCH-002-audio-i-jezyk-polski/zestawienie_audio.md` | `a5fc400e9174b0e1b3007fefb5933aad1673b7d67530e090198e2e99983b79f0` |
| `ZERO-RESEARCH-003-api-i-mcp-sterowanie/kling.md` | `7f0058f7e38511cad68e53d2f349c00cac4f726bc8773c7e27d0e170a69ca670` |
| `ZERO-RESEARCH-003-api-i-mcp-sterowanie/minimax.md` | `1787b5de619216adeab721b76e7412fe918bfe9a56ad72fe32d8298b2d78bc49` |
| `ZERO-RESEARCH-003-api-i-mcp-sterowanie/seedance.md` | `534edcb5f8c6e10c9ada819300b4ebcf5e6d7623db80255bd5a97ef5d8726239` |
| `ZERO-RESEARCH-003-api-i-mcp-sterowanie/sora2.md` | `23c13e34443a7fb495ac3be545684c6df9aed95dc797be626acbac2f794376b4` |
| `ZERO-RESEARCH-003-api-i-mcp-sterowanie/veo.md` | `92c9c7cc878d7ca1523ab5ecf0cb7dedf6453dce0ec8b0f8c3cfb4e3758c9b42` |
| `ZERO-RESEARCH-003-api-i-mcp-sterowanie/zestawienie_api_mcp.md` | `13bd31ca8189641d1862075934073dc4fea4ba361f08b4f92c33907052a8c74e` |
| `ZERO-RESEARCH-005-zestawienie-zbiorcze/zestawienie_zbiorcze.docx` | `45601e073b9b35f9e599df815e664633134246e1261fab779a09696406a5f896` |
| `ZERO-RESEARCH-005-zestawienie-zbiorcze/zestawienie_zbiorcze.md` | `a83887cee35b637973197bad62f1025420419fd378e06c2a1acb2969ae902df2` |
| `ZERO-RESEARCH-008-omni-vs-kling-jakosc/omni_vs_kling.md` | `d5f4a5b558c94a9e1d3b5860fd7700b913fa5650c1160679509b5dd1940afbc3` |

Uwagi: (1) w tym pliku nie ma sekretow, kluczy ani tokenow; zadne konto nie zostalo zalozone, zadne API nie zostalo wywolane, zadne wideo ani audio nie zostalo wygenerowane. (2) Nie ma w nim rankingu ani wyboru sciezki: wybor jest w pytaniu ZERO-RESEARCH-009-Q1 (sekcja 5.4). (3) DEPLOY/PUSH: NIE WYKONANO.
