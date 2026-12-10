# ZERO-RESEARCH-010: klatki startowe, tańsze i lokalne alternatywy dla Seedream 5.5

Zlecenie: `autobot/zlecenia/ZERO-RESEARCH-010-klatki-alternatywy.md`, runda 1, Operator. Data odczytu wszystkich źródeł: **2026-12-10**. Płatnych wywołań: **0**. Kont i kluczy: **0**.

Uzupełnienia właściciela przekazane w trakcie rundy (uwzględnione jako wymogi twarde):
- (W1) wiele obrazów wzorcowych w jednym wywołaniu, jak w Seedream;
- (W2) sterowanie z Claude Code przez API;
- (W3) preferencja: model na własnym komputerze;
- (W4) sprzęt: RTX 5070 12 GB (Blackwell), Ryzen 7 7800X3D, 64 GB RAM, Windows 64-bit, ok. 800 GB wolnego dysku;
- (W5) modele z małą liczbą aktywnych parametrów (MoE albo małe) i z odciążaniem do RAM;
- (W6) osobna sekcja o Qwen-Image-Edit w GGUF;
- (W7) na początku ranking najlepszych modeli edycji.

---

## Część 1. Dla właściciela (zwykłym językiem)

### Odpowiedź w jednym zdaniu

**Na Twoim sprzęcie: TAK, pod warunkiem 12 GB VRAM (tyle ma Twoja RTX 5070) i pod warunkiem, że szczegółowy opis klatki („prompt”) pisze Claude według wzoru producenta.** Model FLUX 3 Image Klein¹ przyjmuje do 10 obrazów wzorcowych naraz (pokój, postacie, rekwizyty), a jego producent podaje, że wersja¹ᵃ dla ComfyUI² działa już na kartach 8 GB.

*Zmiana w r2 (N1):* producent zastrzega, że model trzeba używać razem z drugim modelem, który rozpisuje krótkie polecenie na szczegółowy opis⁷. Ten drugi model jest duży (9 mld parametrów) i razem z pierwszym nie zmieści się w 12 GB. README producenta pozwala jednak, żeby ten opis napisał zewnętrzny model językowy według gotowych instrukcji producenta. Tę rolę może pełnić Claude, więc karta liczy tylko obraz. Druga droga: uruchomić model opisów osobno, przed obrazem, z odciążeniem do RAM 64 GB. Działa to wolniej i w 12 GB jest niepotwierdzone.

Nie wiemy jeszcze, czy jakość będzie wystarczająca dla naszych klatek. To trzeba sprawdzić jedną bezpłatną próbą (opis na końcu tej części).

### Czy lokalnie „nie będzie żadnego kosztu”?

Prawie. Nie ma opłaty za obraz, ale koszt nie jest zerowy:

| Co kosztuje | Ile (paczka 54 klatki × 3 podejścia = 162 obrazy) |
|---|---|
| Karta graficzna | 0 zł, już ją masz. Gdybyś jej nie miał, to byłby największy koszt (zakup karty). |
| Prąd | ok. **1–2 zł** za całą paczkę, gdy opis pisze Claude (ok. 0,4 kW przez 1,5–4 godziny, ok. 1,1 zł za kWh³). Do ok. **5 zł**, gdy model opisów działa na Twoim komputerze (do ok. 12 godzin). |
| Czas pracy komputera | 162 klatki × 30–90 s = ok. **1,5–4 godziny** na paczkę, gdy opis pisze Claude. Z lokalnym modelem opisów dochodzi ok. 1–3 min na klatkę, razem ok. **4–12 godzin**. Komputer musi być włączony i podłączony do sesji. Wszystkie czasy to szacunek, niepotwierdzony. |
| Przygotowanie | jednorazowo ok. **2–4 godziny**: instalacja programu, pobranie ok. 20–40 GB plików, pierwsza próba. Szacunek. |
| Twój czas | ocena klatek zostaje taka sama jak dziś. |

Dla porównania: ta sama paczka w Seedream 5.5 kosztuje ok. **8–11 USD** (ok. 35–45 zł). Oszczędność na jednej paczce jest więc niewielka. Prawdziwa korzyść jest inna: przy pracy lokalnej każda dodatkowa próba jest darmowa, więc nie trzeba prosić Cię o zgodę na kwotę przed każdą serią poprawek.

Pośrednia droga to wynajęta karta w chmurze, płatna za sekundę: ok. **1,34 USD za godzinę** karty RTX 4090⁴, czyli ok. 2–4 USD za paczkę. Wymaga jednak założenia konta i przygotowania serwera, więc jest to opcja dopiero na później.

### Ranking najlepszych modeli do edycji (NIEPOTWIERDZONY, odczyt pośredni 2026-12-10)

Źródło: tabela Artificial Analysis „Image Editing v2.1”⁵, jest to ranking z głosowań użytkowników. Wyższa liczba oznacza lepszy wynik.

**Uwaga (N4):** strona rankingu była zablokowana w sieci sesji. Liczby pochodzą ze streszczeń wyszukiwarki i artykułów z 6.11–10.12.2026, więc ranking jest **niepotwierdzony**. Wyszukiwarka mogła zwrócić starszy stan tabeli.

| Miejsce | Model | Wynik | U Ciebie na RTX 5070? |
|---|---|---|---|
| 1 | MAI-Image-2.7 (Microsoft) | 1217 | **ODPADA:** wagi zamknięte, jest tylko usługa w chmurze. |
| 2 | GPT Image 2.6 Sunburst (OpenAI) | 1211 | **ODPADA:** wagi zamknięte. To model, którego używa czat GPT. |
| 3 | GPT Image 2.6 Flare (OpenAI) | 1207 | **ODPADA:** wagi zamknięte. |
| 5 | Nano Banana 3 (Google) | 1189 | **ODPADA:** wagi zamknięte. Przez API przyjmuje do 14 obrazów wzorcowych. |
| brak danych | Seedream 5.5 (ByteDance, nasz obecny) | brak danych | **ODPADA:** wagi zamknięte. Przez API przyjmuje do 10 obrazów wzorcowych. |
| 1 wśród otwartych | MiniMax H3-Image | 1131 | **ODPADA:** licencja wyklucza Unię Europejską, a model ma 33 mld parametrów. |
| 2 wśród otwartych | Fibo 2.0 (Bria) | ok. 1089 | **ODPADA:** pobierane wagi mają licencję niekomercyjną. Wymaga też ok. 40 GB pamięci karty. |
| 3 wśród otwartych | Qwen-Image-2.1 (Alibaba) | 1082 | **ODPADA lokalnie:** licencja tylko badawcza, bez użytku komercyjnego. Przez płatne API Alibaby jest dozwolony. |
| ok. 4 wśród otwartych | **FLUX 3 Image Klein** (Black Forest Labs) | ok. 1070 | **DA SIĘ:** wersja 8-bitowa (int8, FP8) albo 4-bitowa (NVFP4, dla kart RTX 50); część modelu tekstowego odciążona do RAM 64 GB. Do 10 obrazów wzorcowych. Warunek (N1): szczegółowy opis klatki pisze Claude, bo model opisów 9 mld nie mieści się razem z modelem obrazu. |
| niżej | Qwen-Image-Edit-2511 (Alibaba) | 992 | **DA SIĘ:** wersja GGUF Q4 z częściowym odciążeniem do RAM. Ograniczenie: tylko 3 obrazy wzorcowe naraz. |

Wyniki otwartych modeli pochodzą z innych odczytów tej samej tabeli (z listopada i grudnia), więc mogą się różnić o kilka punktów⁵.

### Rekomendacja

**Najpierw bezpłatna próba z FLUX 3 Image Klein na Twoim komputerze, a Seedream 5.5 zostaje jako zapas dla klatek, które lokalnie nie wyjdą.**

Za:
1. Przyjmuje do 10 obrazów wzorcowych w jednym wywołaniu, tak jak Seedream. Mieści się w 12 GB VRAM, gdy opis klatki pisze Claude (N1).
2. Licencja według źródeł pośrednich pozwala na użytek komercyjny obrazów dla twórców z przychodem poniżej 5 mln USD rocznie (**niepotwierdzone, N2**: przed decyzją trzeba przeczytać plik LICENSE.md modelu). Każda kolejna próba kosztuje tylko prąd.

Przeciw:
1. W rankingu jest wyraźnie niżej niż najlepsze modele zamknięte (ok. 1070 wobec 1189–1217). Jakości w stylu anime i stałości pokoju nikt jeszcze dla nas nie sprawdził.
2. Wymaga jednorazowej instalacji, włączonego komputera i połączenia przez Remote Control. Nie wiadomo, czy Remote Control zadziała z naszej sesji w chmurze, a jedna klatka może się liczyć zapewne w minutach, nie w sekundach.

Co łatwo zmienić później:
- Model w ComfyUI to jeden plik. Można go podmienić na Qwen-Image-Edit albo na nowszy model bez zmiany reszty.
- Seedream zostaje bez zmian: ten sam klucz, ten sam skrypt.

Co trudno zmienić później:
- Własny model stylu (LoRA), gdy zainwestujemy w niego czas, jest przywiązany do jednego modelu.
- Automatyzacja zbudowana wokół Twojego komputera.
- Licencja FLUX: gdyby przychód przekroczył 5 mln USD rocznie, trzeba kupić licencję albo przejść na API. Próg jest niepotwierdzony, więc najpierw trzeba przeczytać LICENSE.md.

Najtańsza droga bez instalacji: Seedream 5.0 Flash⁶ w tym samym koncie BytePlus kosztuje 0,018 USD za obraz, obrazy wzorcowe są darmowe, przyjmuje do 10. Jakości dla naszych klatek nie sprawdzono.

### Pierwszy test bez kosztów

0. Przeczytaj plik LICENSE.md FLUX 3 Image Klein (N2). Jeśli warunki nie pasują, test nie ma sensu.
1. Zainstaluj ComfyUI Desktop dla Windows². Pobierz pliki FLUX 3 Image Klein dla ComfyUI w wersji int8 albo NVFP4¹ᵃ.
2. Otwórz gotowy szablon „image edit” dla FLUX 3 Image Klein.
2a. Opis klatki (N1): Claude ogląda obrazy wzorcowe i pisze jedno szczegółowe polecenie edycji według instrukcji producenta dla edycji (`src/flux3/pup_prompts_external_vlm.json`, klucz `i2i`)⁷. To polecenie wklejasz do szablonu. Dla porównania jedno losowanie z krótkim poleceniem, bez rozpisania.
3. Zrób jedną klatkę UJ8-01 (pokój K1). Obrazy wzorcowe:
   - zaakceptowane zdjęcie pokoju K1;
   - karty postaci z tej klatki;
   - opcjonalnie rekwizyt.
   Rozmiar 1920×1080, 3 losowania (seedy).
4. Zapisz czas jednej klatki oraz szczyt pamięci karty (VRAM) i RAM, np. z Menedżera zadań Windows.
5. To samo dla Qwen-Image-Edit-2511 GGUF Q4_K_M z LoRA Lightning 4 kroki (sekcja 4).
6. Sesja weryfikacyjna ocenia wynik według obecnych kryteriów FAIL:
   - geometria K1: ściany, krzesła, tablica, liczba okien;
   - proporcje postaci;
   - ślady masek.
7. Dopiero przy wyniku PASS łączymy Twój komputer z sesją przez Remote Control i Claude wysyła zadania sam.

---

## Część 2. Tabele

Oznaczenia pewności (jak w RESEARCH-005):

| Oznaczenie | Znaczenie |
|---|---|
| `[B]` | odczyt bezpośredni źródła rzędu 1 w tej rundzie |
| `NIEPOTW. (P)` | odczyt pośredni strony rzędu 1 (streszczenie wyszukiwarki), bo host był zablokowany w sieci sesji |
| `NIEPOTW.` | źródło rzędu 3–5 albo własny szacunek |
| `BRAK DANYCH` | źródła milczą |

Wymogi twarde:
- **W1**: kilka obrazów wzorcowych w jednym wywołaniu;
- **W2**: publiczne API REST albo sterowanie z Claude Code.

### 2.1 Usługi API (cena za obraz 16:9, obrazy wzorcowe, sterowanie)

| Usługa (model) | Cena za obraz | Maks. obrazów wzorcowych (W1) | Edycja i wstawianie w stałe tło | Styl anime | Natywnie 16:9, 1920×1080 | Licencja komercyjna | API (W2): host, nagłówek klucza | Paczka 162 obrazów |
|---|---|---|---|---|---|---|---|---|
| **Seedream 5.5** (BytePlus, `dola-seedream-5-5-261028`) | 0,020 USD do 2,6 MP (1920×1080 = 2,07 MP); 0,035 USD do 4,6 MP (2K 16:9); 0,079 USD do 8,3 MP; **+0,008 USD za każdy obraz wejściowy** [B][S1] | **10** [B][S2] | tryb wielu referencji, edycja na bazie obrazu [B][S2] | BRAK DANYCH w dokumentacji; w praktyce projektu używany (niepotw.) | tak, presety 1K/1.5K/2K lub dowolne W×H od 1280×720, 16:9 do 3840×2160 [B][S3] | r2 (N6), tylko odczyt pośredni, warunki BytePlus niedostępne bezpośrednio:<br>- warunki modeli wideo: BytePlus „does not claim ownership of the Output”, a za użycie wyniku odpowiada klient. NIEPOTW. (P) [S38]<br>- dla API obrazów nie znaleziono osobnych warunków.<br>- ogólne warunki usług AI: decyzję o komercjalizacji podejmuje klient. W innym dokumencie jest klauzula o „written permission” dla użytku komercyjnego; nie wiadomo, czy dotyczy ModelArk API. NIEPOTW. (P) [S38]<br>- AI Playground (konsola, nie API): tylko użytek prywatny i niekomercyjny [S38].<br>**Przed publikacją serialu trzeba przeczytać Service Specific Terms ModelArk** | TAK. `ark.ap-southeast.bytepluses.com`, `Authorization: Bearer` (już w użyciu w `narzedzia/zero_gen/seedream_client.py`) | 1920×1080 + 4 wejścia: 162 × 0,052 = **8,42 USD**; 2K + 4 wejścia: **10,85 USD** |
| **Seedream 5.0 Flash** (BytePlus, `dola-seedream-5-0-flash-260915`) | **0,018 USD**, wejścia darmowe [B][S1] | **10** [B][S2] | jak wyżej [B][S2] | BRAK DANYCH | jak wyżej (niepotw. dla Flash) | jak wyżej | TAK, ten sam host i klucz | **2,92 USD** |
| **FLUX 3 Image Klein przez API** (BFL) | 2K: 0,014 USD; 1K: 0,009 USD; opłata za referencje: BRAK DANYCH. NIEPOTW. (P) [S4] | **10** [B][S5] | edycja z referencjami, ramki (bounding boxes) [B][S5] | BRAK DANYCH | do 4K [B][S5]; BFL rozlicza w górę do pełnego MP (NIEPOTW. (P)) [S4] | API: według regulaminu BFL (BRAK DANYCH) | TAK. `api.bfl.ai`, nagłówek `x-key`, wynik przez `polling_url`, link ważny 1 h. NIEPOTW. (P) [S6] | ok. **2,27 USD** + referencje (BRAK DANYCH) |
| **Nano Banana 3** (Google, `gemini-nano-banana-3`) | 1K 0,0336; **2K 0,0504**; 4K 0,113 USD; wejście 1,50 USD/1 mln tokenów; batch o połowę taniej [B][S7] | **14** NIEPOTW. (P) [S8] | edycja wieloobrazowa NIEPOTW. (P) [S8] | BRAK DANYCH | 16:9: 2K = 2720×1530 NIEPOTW. (P) [S8] | według warunków Gemini API (BRAK DANYCH) | TAK. `generativelanguage.googleapis.com`, nagłówek `x-goog-api-key` (niepotw. w tej rundzie) | 2K: ok. **8,2 USD** (batch ok. 4,1 USD) + wejścia |
| **GPT Image 2.6** (OpenAI, Sunburst/Flare) | tokeny: wyjście 30 USD/1 mln, wejście obrazów 8 USD/1 mln [B][S9]; tabela dla gpt-image-2 przy 1536×1024: medium 0,041, high 0,165 USD NIEPOTW. (P) [S10] | BRAK DANYCH | edycja: tak (endpoint edits) NIEPOTW. (P) | BRAK DANYCH | 1536×1024 (3:2), 16:9 BRAK DANYCH | według warunków OpenAI (BRAK DANYCH) | TAK. `api.openai.com`, `Authorization: Bearer` | high: **26,73 USD**; medium: 6,64 USD |
| **MAI-Image-2.7** (Microsoft Foundry) | ok. 0,035 USD za 1024×1024, NIEPOTW. (rząd 4–5) [S11] | 5, NIEPOTW. [S11] | edycja: tak, NIEPOTW. | BRAK DANYCH | BRAK DANYCH | BRAK DANYCH | Azure Foundry, nagłówek `api-key` albo Bearer (niepotw.) | ok. 5,67 USD (niepotw.) |
| **Qwen-Image 2.0 / 2.1 przez API** (Alibaba Model Studio) | qwen-image-2.0: 0,035 USD; 2.0-pro: 0,075 USD. NIEPOTW. (P) [S12]. 2.1 Pro/Turbo: BRAK DANYCH | 2.1: **10** [B][S13]; 2.0: BRAK DANYCH | edycja wieloobrazowa, maski, adnotacje [B][S13] | BRAK DANYCH | 2.1: natywnie 2K [B][S13] | API: według warunków Alibaba Cloud (BRAK DANYCH) | TAK. `dashscope-intl.aliyuncs.com`, `Authorization: Bearer` (niepotw.) | 2.0: ok. **5,67 USD** |
| **Runway Gen-4 Image** (`gen4_image`) | 1080p: 8 kredytów = 0,08 USD; 720p: 0,05 USD. NIEPOTW. (P) [S14] | 3, NIEPOTW. | referencje: tak, NIEPOTW. | BRAK DANYCH | 1080p | według warunków Runway (BRAK DANYCH) | TAK. `api.dev.runwayml.com`, Bearer (niepotw.) | **12,96 USD** |
| **Ideogram 4.5 / 4.6** | z obrazem wzorcowym, jakość high: 0,22 USD (4.5). NIEPOTW. (P) [S15] | 4.6: 5; 3.0: 1 (sprzeczne). NIEPOTW. (P) [S15] | remix, precise edit. NIEPOTW. (P) | BRAK DANYCH | BRAK DANYCH | BRAK DANYCH | TAK. `api.ideogram.ai`, nagłówek `Api-Key` (niepotw.) | ok. **35,64 USD** |
| Recraft | nie sprawdzono (limit czasu rundy) | BRAK DANYCH | BRAK DANYCH | BRAK DANYCH | BRAK DANYCH | BRAK DANYCH | BRAK DANYCH | BRAK DANYCH |

Założenia paczki: 54 klatki × 3 podejścia = 162 obrazy, 4 obrazy wzorcowe na wywołanie (pokój K1, 2 postacie, rekwizyt), bez podatku i bez nieudanych wywołań. Seedream nie liczy obrazów odrzuconych przez moderację (NIEPOTW., rząd 4).

Punkt odniesienia z repo:
- dawna wartość ok. 0,04 USD za obraz (np. `autobot/DECYZJE.md` ECHO-101: 0,043 USD; plansza UJ5-06c: 0,035 USD);
- rachunek BytePlus: Seedream 5,51 USD za całość prac do ECHO-099.

Wartość ok. 0,04 USD jest zgodna z cennikiem [S1] dla 1–2 obrazów wejściowych.

Punkt 7 zlecenia (wymagania lokalne) nie dotyczy usług z tabeli 2.1, bo działają w chmurze dostawcy.

Wszystkie usługi z tabeli 2.1 spełniają W2. W1 spełniają wszystkie z wyjątkiem:
- GPT Image 2.6: brak danych o liczbie referencji;
- Recraft: nie sprawdzono.

### 2.2 Opcje lokalne (ranking według VRAM; sprzęt właściciela: 12 GB)

Ograniczenie środowiska: nasza sesja to kontener w chmurze bez GPU. Model lokalny jest osiągalny na dwa sposoby:
- **(a)** komputer właściciela podłączony przez Remote Control;
- **(b)** wynajęte GPU z API (sekcja 2.4).

| Model | Parametry całk./aktywne na krok | MoE | Maks. referencji (W1) | Licencja (weights / obrazy) | Min. VRAM | 12 GB + 64 GB RAM: kwantyzacja i odciążenie | Czas na klatkę 16:9 na RTX 5070 | Status |
|---|---|---|---|---|---|---|---|---|
| **FLUX 3 Image Klein** (distilled, 16 kroków) | 5,6 mld / 5,6 mld (gęsty) [B][S5]; enkoder tekstu Qwen3-VL 4B [B][S16]; **wymagany model opisów („prompt upsampler”): VLM 9 mld na bazie Qwen3.5-9B, Apache 2.0** [B][S5] | nie | **10** [B][S5] | FLUX Kommunity License: obrazy komercyjnie dla przychodu < 5 mln USD/rok. **NIEPOTW.** (P) [S17]; przed decyzją przeczytać LICENSE.md (N2). Kod Apache 2.0 [B][S5] | obraz w int8: 8 GB (RTX 3070) [B][S5]; FP8 wagi 5,6 GB, NIEPOTW. (P) [S17]. Kod referencyjny bez modelu opisów, B200, 1 MP: szczyt 25–31 GB [B][S5]; to bez zarządzania pamięcią ComfyUI, więc nie oznacza progu dla 12 GB | Model opisów i model obrazu razem się nie mieszczą. Producent dopuszcza dwie drogi [B][S5]:<br>**(1)** opis pisze zewnętrzny VLM według instrukcji producenta (`pup_prompts_external_vlm.json`, klucze t2i, i2i, t2i_bbox, i2i_bbox), a obraz dostaje gotowy opis (`--no-pup`). Tę rolę może pełnić Claude. VRAM: tylko obraz (int8/NVFP4) i enkoder 4B, odciążany do RAM ([B][S18]).<br>**(2)** model opisów uruchamiany osobno, przed obrazem, kolejno. 9B w bf16 to ok. 18 GB, więc w 12 GB potrzebne odciążenie do RAM 64 GB albo kwantyzacja; oficjalnej kwantyzacji nie znaleziono (BRAK DANYCH, niepotw.).<br>Węzła modelu opisów w rdzeniu ComfyUI nie znaleziono (`nodes_flux.py`, [B][S39]). | droga (1): ok. 30–90 s na obraz, plus ok. 10–30 s pracy Claude bez GPU. Droga (2): plus ok. 1–3 min na opis. **NIEPOTW.** (szacunek; producent: H200, 1 MP, ok. 3 s [B][S5]) | **ZALECANY do testu, drogą (1)** |
| **Qwen-Image-Edit-2511** (GGUF) | ok. 20 mld / 20 mld (gęsty), NIEPOTW. [S19]; enkoder Qwen2.5-VL 7B [B][S16] | nie | **3** (węzeł ComfyUI `TextEncodeQwenImageEditPlus`: image1–3) [B][S20] | **Apache 2.0** [B][S21] | Q4_K_M plik 12,8 GB. NIEPOTW. (P) [S22] | Q4_K_M albo Q3; częściowe odciążenie warstw do RAM (ComfyUI-GGUF i dynamiczne VRAM) | ok. 60–150 s z Lightning 4 kroki, **NIEPOTW.** (rząd 4: ok. 88 s Q5 4 kroki na nieznanej karcie [S23]) | **ZAPASOWY.** W1 tylko częściowo (3 referencje). |
| FLUX.2 [klein] 4B | 4 mld (gęsty) | nie | wielu, liczba: 4. NIEPOTW. (P) [S4] | **Apache 2.0** [B][S24] | ok. 8–13 GB (sprzeczne w źródłach producenta) [B][S24] | FP8 albo NVFP4 | BRAK DANYCH | starsza generacja niż FLUX 3 Klein; zastępowany |
| FLUX.2 [klein] 9B / FLUX.2 [dev] | 9 mld / 32 mld | nie | wielu [B][S24] | **niekomercyjna** [B][S24]. Rozróżnienie (N3): obrazy wynikowe wolno według źródeł używać komercyjnie (NIEPOTW. (P) [S40]), ale sam model wolno uruchamiać tylko niekomercyjnie. Praca nad serialem jest użytkiem komercyjnym modelu, więc potrzebna byłaby licencja komercyjna. | dev: klasa H100 [B][S24] | nie dotyczy | nie dotyczy | **ODPADA** (licencja) |
| Qwen-Image-2.1 | 7 mld + enkoder 8 mld [B][S13] | nie | 10 (ComfyUI do 16) [B][S13][S20] | **Qwen Research License, tylko niekomercyjnie** [B][S13] | GGUF Q4 ok. 10 GB, NIEPOTW. | nie dotyczy | nie dotyczy | **ODPADA** lokalnie (licencja) |
| MiniMax H3-Image | 33,1 mld (gęsty), NIEPOTW. | nie | 16, NIEPOTW. | licencja wyłącza UE, NIEPOTW. [S25] | duża | nie dotyczy | nie dotyczy | **ODPADA** (UE) |
| HunyuanImage 3.0 Instruct | 80 mld / **13 mld aktywnych** | **tak** (64 ekspertów), NIEPOTW. [S26] | 3, NIEPOTW. | Tencent Hunyuan Community: wyłącza UE, NIEPOTW. [S26] | kilka kart 80 GB, NIEPOTW. | nie dotyczy | nie dotyczy | **ODPADA** (UE, rozmiar) |
| HiDream-E1.1 | 17 mld, rzadki MoE, NIEPOTW. [S27] | **tak** | **1** | MIT, NIEPOTW. [S27] | duża | nie dotyczy | nie dotyczy | **nie spełnia wymogu wielu referencji** |
| FLUX.1 Kontext [dev] | 12 mld | nie | 1 natywnie (wiele tylko przez sklejanie obrazów = obejście) | niekomercyjna licencja wag (FLUX.1-dev), NIEPOTW. | 12 GB+ z FP8 | nie dotyczy | nie dotyczy | **nie spełnia wymogu wielu referencji**; poprzednia generacja |
| SDXL / Illustrious / NoobAI + IP-Adapter + ControlNet + LoRA | ok. 2,6 mld | nie | **obejście** (IP-Adapter dokleja cechy obrazu, to nie jest natywna edycja wieloobrazowa) | różne licencje, nie weryfikowano | 8 GB | pełny model w VRAM | BRAK DANYCH | **OBEJŚCIE, nie rekomendowane** |

Punkty 3, 4, 5, 7 i 8 zlecenia dla opcji lokalnych spełniających W1:

| Model | 3. Edycja, stałe tło, inpainting | 4. Styl anime | 5. Rozdzielczość 16:9 | 7. System, instalacja | 8. Dostęp z naszego środowiska |
|---|---|---|---|---|---|
| FLUX 3 Image Klein | edycja z referencjami; pierwszy obraz wzorcowy ustala rozmiar wyniku; ramki położenia obiektów [B][S5]. Inpainting bez śladów: BRAK DANYCH. | BRAK DANYCH. Producent wymaga dodatkowego modelu, który przepisuje prompt („prompt upsampler”, Apache 2.0); bez niego wyniki są słabsze [B][S5]. | do 4K [B][S5]; 1920×1080 możliwe, gdy pierwszy obraz wzorcowy ma 16:9 (wniosek z [S5], niepotw.) | Windows przez ComfyUI Desktop albo portable [B][S33]; gotowe szablony, NIEPOTW. [S32]; instalacja ok. 2–4 h (szacunek) | droga (a) albo (b), sekcja 2.4; bez klucza |
| Qwen-Image-Edit-2511 GGUF | edycja wieloobrazowa, lepsza spójność niż w 2509 [B][S21]. Inpainting: BRAK DANYCH. | BRAK DANYCH | referencje skalowane do ok. 1 MP [B][S20]; wynik 16:9 BRAK DANYCH | Windows, ComfyUI + ComfyUI-GGUF; ok. 3–4 h (szacunek) | jak wyżej |
| FLUX.2 [klein] 4B | edycja z wieloma referencjami [B][S24] | BRAK DANYCH | BRAK DANYCH | ComfyUI, NIEPOTW. | jak wyżej |

Progi VRAM dla innych kart (W4 zawęża do 12 GB):
- **8 GB:** FLUX 3 Klein int8 [B][S5].
- **12 GB:** FLUX 3 Klein int8/NVFP4/FP8 albo Qwen-Image-Edit-2511 Q4 z odciążeniem.
- **16 GB:** Qwen-Image-Edit-2511 Q5_K_M (15,4 GB, NIEPOTW. (P) [S22]) albo FP8 z odciążeniem.
- **24 GB i więcej:** Qwen-Image-Edit-2511 Q8_0 (ok. 21,8 GB), FLUX 3 Klein bf16 (wagi 11,2 GB, NIEPOTW. (P) [S17]).

Modele MoE z małą liczbą aktywnych parametrów (W5):
- Jedyny aktualny model MoE z natywną obsługą kilku referencji to HunyuanImage 3.0 Instruct. Odpada z powodu licencji (UE) i rozmiaru.
- HiDream (MoE) przyjmuje jedną referencję.
- Najmniejszy model spełniający W1 to FLUX 3 Image Klein (5,6 mld, gęsty). W 12 GB mieści się w całości, a do RAM trafia tylko enkoder tekstu.

### 2.3 Sekcja osobna: Qwen-Image-Edit w GGUF (W6)

| Punkt | Ustalenie |
|---|---|
| Najnowsza wersja z otwartymi wagami | **Qwen-Image-Edit-2511** (23.12.2025) [B][S21]. Nowsze Qwen-Image-2.0 (luty 2026) według repo nie ma linku do wag [B][S21], a 2.1 ma licencję badawczą [B][S13]. |
| Obrazy wzorcowe naraz | wiele [B][S21]; w ComfyUI węzeł `TextEncodeQwenImageEditPlus` ma 3 wejścia (image1–3), skalowane do ok. 1 MP dla VAE [B][S20] |
| Licencja | Apache 2.0, użytek komercyjny dozwolony [B][S21] |
| GGUF | `unsloth/Qwen-Image-Edit-2511-GGUF`: Q4_K_M 12,8 GB, Q5_K_M 15,4 GB, Q6_K 17,9 GB, Q8_0 21,8 GB. NIEPOTW. (P) [S22]. Repo QuantStack: nie potwierdzono. |
| Co zmieści się w 12 GB | Q4_K_M (12,8 GB) nie mieści się w całości. Potrzebne częściowe odciążenie warstw do RAM 64 GB albo Q3_K. Spadek jakości Q4 wobec FP8: BRAK DANYCH (niepotw.). |
| Węzły ComfyUI | ComfyUI-GGUF (loader `UnetLoaderGGUF`), enkoder Qwen2.5-VL 7B (FP8 albo GGUF), VAE Qwen-Image, węzeł `TextEncodeQwenImageEditPlus` [B][S20]. Nazwa loadera NIEPOTW. |
| Przyspieszenie | `lightx2v/Qwen-Image-Edit-2511-Lightning`: LoRA 4 kroki (ok. 10× szybciej), Apache 2.0. NIEPOTW. (P) [S28]. Wariant 8 kroków dla 2511: niepotwierdzony. |
| Czas na klatkę 16:9 na RTX 5070 | ok. 60–150 s, **NIEPOTW.** [S23] |
| Styl anime | BRAK DANYCH z dokumentacji; ocena tylko próbą |
| Problemy z RTX 50xx | jak w 2.5 (PyTorch z CUDA 12.8+ albo 13.0) |
| Sterowanie z Claude Code | jak w 2.4, droga (a) |
| Wniosek | Spełnia W1 tylko częściowo: 3 referencje to np. pokój + 2 postacie, bez rekwizytu. Zapas dla FLUX 3 Klein. |

### 2.4 Jak Claude Code steruje modelem lokalnym (W2)

| Droga | Jak działa | Koszt | Spełnia W2? |
|---|---|---|---|
| **(a) Komputer właściciela przez Remote Control** | W aplikacji Claude desktop: Settings → Claude Code → Remote Control. Sesja prosi o folder (`request_computer_folder`). Polecenia uruchamia na komputerze właściciela. ComfyUI ma lokalne API pod `127.0.0.1:8188`: `POST /prompt` (zadanie), `GET /history/{id}` (status), `GET /view` (pobranie pliku), WebSocket `/ws`, bez klucza [B][S29]. Wysyłanie obrazów wzorcowych: `POST /upload/image`. NIEPOTW. | prąd ok. 2–4 zł za paczkę | **TAK, warunkowo:** dokumentacja sesji zastrzega, że folder z danego komputera nie zawsze da się użyć z sesji w chmurze. Sprawdzi to dopiero próba. Klucz nie jest potrzebny, więc proxy nie wstrzykuje nagłówka. |
| **(b) Wynajęte GPU (serverless)** | Runpod Serverless z obrazem `runpod-workers/worker-comfyui`: `POST /runsync` z workflow i obrazami w base64, wynik w base64. Limit treści żądania 20 MB. NIEPOTW. (P) [S30] | RTX 4090: 1,34 USD/h, RTX 5090: 1,89 USD/h, rozliczane co sekundę. NIEPOTW. (P) [S4b]. Paczka ok. 2–4 USD (szacunek) | **TAK:** host `api.runpod.ai`, `Authorization: Bearer` (niepotw.). Wymaga konta i budowy obrazu, czyli osobnej zgody. |

### 2.5 RTX 5070 (Blackwell, sm_120) i ComfyUI

- Aktualna wersja ComfyUI to 0.48.0 [B][S31]. Ma natywne klasy `Flux3` i `QwenImage21` [B][S16]. FLUX 3 Klein wszedł w 0.41.0 (15.10.2026), NIEPOTW. [S32].
- Wersja portable dla Windows (Nvidia) zawiera Python 3.13 i PyTorch dla CUDA 13.0.
- Dokumentacja: „Using a cu130 or above version of pytorch is required on Nvidia 20 series and above”. Zalecana jest aplikacja desktop [B][S33].
- Blackwell jest obsługiwany od PyTorch 2.7 z CUDA 12.8, NIEPOTW. (rząd 4, forum PyTorch) [S34]. CUDA 13 wymaga sterownika z serii 580 lub nowszego, NIEPOTW. [S34].
- Znane problemy: dodatki kompilowane osobno (np. przyspieszacze uwagi) muszą mieć wersję dla sm_120, NIEPOTW. [S34].
- Format NVFP4 wymaga architektury Blackwell [B][S5], a RTX 5070 nią jest [B][S35].
- RTX 5070: 250 W TGP, 12 GB GDDR7 [B][S35].

---

### 2.6 Alternatywy API dla Seedream (W8, ECHO-254)

Warunek wejścia do tabeli: usługa chmurowa z publicznym REST API, która w jednym wywołaniu przyjmuje **co najmniej 4 obrazy wzorcowe**.

Założenia:
- „2K 16:9” oznacza ok. 2560×1440, czyli 3,7 MP;
- BFL zaokrągla w górę do pełnego megapiksela, więc liczy 4 MP (NIEPOTW. (P) [S4]);
- cena zakłada 4 obrazy wzorcowe.

| Usługa (model) | Limit referencji | Cena: obraz 2K 16:9 / referencja | Licencja komercyjna na obrazy | Host API / nagłówek klucza | Stała geometria pomieszczenia |
|---|---|---|---|---|---|
| **Seedream 5.5** (punkt odniesienia) | 10 [B][S2] | 0,035 / 0,008 USD [B][S1]; razem ok. 0,067 USD | jak w 2.1 (N6): NIEPOTW. | `ark.ap-southeast.bytepluses.com` / `Authorization: Bearer` | niepotwierdzone; brak mechanizmu w dokumentacji |
| **Seedream 5.0 Flash** | 10 [B][S2] | 0,018 / 0 USD [B][S1] | jak Seedream 5.5 | jak wyżej | niepotwierdzone |
| **Nano Banana 3** (Google, Gemini API) | 14, NIEPOTW. (P) [S8] | 0,0504 USD [B][S7] / wejście 1,50 USD za 1 mln tokenów [B][S7] (kwota za obraz: BRAK DANYCH) | Google nie przypisuje sobie własności wyników; warunki wymagają użytku „professional or business”, nie konsumenckiego. NIEPOTW. (P) [S41]. Pytanie o pkt 5(e) Google APIs Terms nie ma oficjalnej odpowiedzi (rząd 4). | `generativelanguage.googleapis.com` / `x-goog-api-key` (niepotw.) | niepotwierdzone |
| **FLUX 3 Image Klein** (BFL API albo fal.ai) | 10 [B][S5] | 0,014 USD; opłaty za referencje w fal brak, NIEPOTW. (P) [S4][S42] | BFL Developer Terms: BFL nie rości sobie praw do wyników, użytek komercyjny dozwolony. BFL może używać wejść i wyników do trenowania (opt-out możliwy). NIEPOTW. (P) [S40] | `api.bfl.ai` / `x-key` NIEPOTW. (P) [S6]; fal: host BRAK DANYCH, nagłówek `Authorization: Key …` (niepotw.) | mechanizm: ramki położenia obiektów (bounding boxes) [B][S5]; skutek niepotwierdzony |
| **FLUX 3 Image** (pełny, BFL API albo fal.ai) | 10, NIEPOTW. (P) [S42] | BFL: 2K 0,100 USD; fal: 0,048 USD za 1 MP, referencje bez dopłaty. NIEPOTW. (P) [S4][S42] | jak wyżej | jak wyżej | niepotwierdzone |
| **FLUX.2 [max] / [pro]** (BFL API) | [max] 8 przez API, [pro] 8. NIEPOTW. (P) [S4] | [max]: 0,07 USD za 1. MP + 0,03 USD za kolejne MP, referencja 0,03 USD za MP. Razem ok. 0,16 + 4 × 0,03 = **0,28 USD**. [pro]: edycja od 0,045 USD/MP. NIEPOTW. (P) [S4] | jak wyżej | `api.bfl.ai` / `x-key` | niepotwierdzone |
| **Qwen-Image-2.1 Pro/Turbo** (Alibaba Model Studio) | 10 (open model [B][S13]; dla API niepotw.) | BRAK DANYCH (qwen-image-2.0: 0,035 USD, NIEPOTW. (P) [S12]) | API: BRAK DANYCH (wagi: tylko niekomercyjnie [B][S13]) | `dashscope-intl.aliyuncs.com` / `Authorization: Bearer` (niepotw.) | mechanizm: lokalne edycje przez kółka, adnotacje i maski [B][S13]; skutek niepotwierdzony |
| **MAI-Image-2.7** (Microsoft Foundry) | 5, NIEPOTW. (rząd 4–5) [S11] | ok. 0,035 USD za 1 MP, NIEPOTW. [S11]; 2K: BRAK DANYCH | BRAK DANYCH | Azure Foundry / `api-key` (niepotw.) | niepotwierdzone |
| **Ideogram 4.6** | 5, NIEPOTW. (P) [S15] | 4.5 high z referencją: 0,22 USD; 4.6 przy 2K: BRAK DANYCH [S15] | BRAK DANYCH | `api.ideogram.ai` / `Api-Key` (niepotw.) | niepotwierdzone |
| Replicate (zbiorczy) | zależnie od modelu | BRAK DANYCH (nie odczytano) | według modelu | `api.replicate.com` / `Authorization: Bearer` (niepotw.) | nie dotyczy |

Poza tabelą, bo mają mniej niż 4 referencje albo brak danych o limicie:
- Runway Gen-4 Image: 3 referencje, niepotw.;
- Qwen-Image-Edit (Plus) w Model Studio: 3 referencje według węzła 2509/2511 [S20];
- GPT Image 2.6: limit referencji BRAK DANYCH.

Ocena stałej geometrii pomieszczenia: żaden dostawca nie dokumentuje jej wprost. Opisują tylko mechanizmy sterowania (ramki, maski), a nie to, czy wynik zachowa geometrię. Rozstrzyga dopiero próba.

**Rekomendacje do porównania z Seedream 5.5 na tej samej klatce** (UJ8-01, te same 4 obrazy wzorcowe, 3 losowania):
1. **Nano Banana 3, 2K**: najwyżej w rankingu (niepotw.) wśród usług z co najmniej 4 referencjami i znaną ceną. Do 14 referencji, ok. 0,05 USD za obraz plus wejście.
2. **FLUX 3 Image Klein przez API** (BFL albo fal.ai): ok. 0,014 USD za obraz. To ten sam model co w teście lokalnym, więc próba przez API pokazuje też jakość wariantu na Twoim komputerze, zanim cokolwiek zainstalujesz.

Obie wymagają nowego konta i klucza (`request_credential`) oraz Twojej zgody na kwotę. Trzy klatki na model kosztują razem poniżej 0,25 USD.

## Część 3. Przypisy techniczne

1. **FLUX 3 Image Klein**: otwarty model obrazowy Black Forest Labs (5,6 mld parametrów, wersja „distilled” 16 kroków). ¹ᵃ Pliki dla ComfyUI w precyzjach bf16, int8 i NVFP4 [S5].
2. **ComfyUI**: program do uruchamiania modeli obrazowych na własnej karcie, z lokalnym API HTTP.
3. Cena prądu z dystrybucją ok. 1,13 zł/kWh brutto (2026): NIEPOTW., rząd 4 [S36]. Pobór: karta 250 W [S35] + reszta komputera ok. 150 W (szacunek).
4. Cena wynajmu: NIEPOTW. (P) [S4b].
5. Ranking Artificial Analysis to rząd 3–4, odczyt pośredni (host zablokowany). Wartości dla otwartych modeli pochodzą z odczytów z 6.11 do 10.12.2026 [S37].
6. Seedream 5.0 Flash: cennik [S1], limit 10 referencji [S2].
7. Model opisów FLUX 3 Image Klein („prompt upsampler”, `black-forest-labs/flux-3-image-klein-pup`, 9 mld parametrów, Apache 2.0). README [S5]:
   - „Do not use either model without the prompt upsampler”;
   - „An external vision-language model can also write the caption in place of the upsampler: give it the system prompts and pass its answer with `--no-pup`”;
   - „When the upsampler and the model do not fit on the GPU together, run the upsampler on its own first”.

   Instrukcja `i2i` zakłada, że model opisów widzi obrazy wzorcowe w kolejności ref_image_0, ref_image_1 i dalej [B][S5]. Claude może je obejrzeć.

Słowniczek:
- **VRAM**: pamięć karty graficznej.
- **Kwantyzacja** (int8, FP8, NVFP4, GGUF Q4–Q8): zapis modelu z mniejszą precyzją, żeby zmieścił się w pamięci, kosztem jakości.
- **Odciążenie (offload)**: przenoszenie części modelu do RAM komputera.
- **LoRA**: mały dodatek uczący model stylu albo postaci.
- **MoE**: model złożony z „ekspertów”, z których na każdym kroku pracuje tylko część.

## Część 4. Źródła (odczyt 2026-12-10)

| ID | Źródło | Rząd | Odczyt |
|---|---|---|---|
| S1 | https://docs.byteplus.com/docs/en/modelark/model-pricing.md | 1 | [B] |
| S2 | https://docs.byteplus.com/docs/en/modelark/image-generation-api.md | 1 | [B] |
| S3 | https://docs.byteplus.com/docs/en/modelark/seedream-5-5.md | 1 | [B] |
| S4 | https://bfl.ai/pricing, https://docs.bfl.ai/quick_start/pricing, https://help.bfl.ai (koszty, zaokrąglanie MP) | 1 | P (host zablokowany) |
| S4b | https://www.runpod.io/product/serverless, https://docs.runpod.io/serverless/pricing | 1 | P (host zablokowany) |
| S5 | https://github.com/black-forest-labs/flux-3-image-klein (README) | 1 | [B] |
| S6 | https://docs.bfl.ai/quick_start/get_started | 1 | P |
| S7 | https://aistudio.google.com/docs/pricing (przekierowanie z ai.google.dev/gemini-api/docs/pricing) | 1 | [B] |
| S8 | https://docs.cloud.google.com/gemini/platform/models/capabilities/image-generation | 1 | P |
| S9 | https://developers.openai.com/api/docs/pricing.md | 1 | [B] |
| S10 | https://developers.openai.com/api/docs/guides/image-generation | 1 | P |
| S11 | productbuilder.net/models/mai-image-2-7, llmreference.com | 4–5 | NIEPOTW. |
| S12 | https://www.alibabacloud.com/help/en/model-studio/model-pricing | 1 | P |
| S13 | https://github.com/QwenLM/Qwen-Image-2.1 (README, LICENSE: Qwen Research License z 20.09.2026, „FOR NON-COMMERCIAL PURPOSES ONLY”) | 1 | [B] |
| S14 | https://docs.dev.runwayml.com/guides/pricing/ | 1 | P |
| S15 | https://ideogram.ai/pricing/, https://ideogram.ai/features/ai-character-generator/ | 1 | P |
| S16 | https://raw.githubusercontent.com/Comfy-Org/ComfyUI/master/comfy/supported_models.py | 1 | [B] |
| S17 | https://bfl.ai/blog/flux-3-image-klein; teksty licencji: wiki.licenseware.io, itechguides.com | 1 / 4 | P / NIEPOTW. |
| S18 | https://raw.githubusercontent.com/Comfy-Org/ComfyUI/master/comfy/cli_args.py (`--lowvram`, `--novram`, `--reserve-vram`, `--async-offload`) | 1 | [B] |
| S19 | thundercompute.com, comfyui-wiki.com (rozmiar Qwen-Image) | 4 | NIEPOTW. |
| S20 | https://raw.githubusercontent.com/Comfy-Org/ComfyUI/master/comfy_extras/nodes_qwen.py | 1 | [B] |
| S21 | https://github.com/QwenLM/Qwen-Image (lista wydań, licencja Apache 2.0) | 1 | [B] |
| S22 | https://huggingface.co/unsloth/Qwen-Image-Edit-2511-GGUF | 1–2 | P (host zablokowany) |
| S23 | aitierlist.com (benchmark Q5_K_S), note.com/mayu_hiraizumi | 4 | NIEPOTW. |
| S24 | https://github.com/black-forest-labs/flux2 | 1 | [B] |
| S25 | casrai.org, atlascloud.ai (licencja H3-Image) | 4–5 | NIEPOTW. |
| S26 | therundown.ai, hivebook.wiki (HunyuanImage 3.0) | 4 | NIEPOTW. |
| S27 | https://huggingface.co/HiDream-ai/HiDream-E1-1, arXiv 2505.22705 | 1 | P |
| S28 | https://huggingface.co/lightx2v/Qwen-Image-Edit-2511-Lightning | 1–2 | P |
| S29 | https://raw.githubusercontent.com/Comfy-Org/ComfyUI/master/script_examples/websockets_api_example.py | 1 | [B] |
| S30 | https://github.com/runpod-workers/worker-comfyui | 1 | P |
| S31 | https://raw.githubusercontent.com/Comfy-Org/ComfyUI/master/comfyui_version.py | 1 | [B] |
| S32 | artrealmai.com, comfyui-wiki.com (ComfyUI v0.41.0) | 4 | NIEPOTW. |
| S33 | https://github.com/Comfy-Org/ComfyUI/blob/master/docs/installation.md | 1 | [B] |
| S34 | discuss.pytorch.org, github.com/Comfy-Org/ComfyUI/discussions/6643 | 4 | NIEPOTW. |
| S35 | https://www.nvidia.com/en-us/geforce/graphics-cards/50-series/rtx-5070-family/ | 1 | P |
| S36 | muratordom.pl, money.pl (taryfa URE 2026: 495,16 zł/MWh netto) | 4 | NIEPOTW. |
| S37 | https://artificialanalysis.ai/image/leaderboard/editing i /open-weights; orcarouter.ai (odczyty 6.11 i 14.11) | 3–4 | P / NIEPOTW. |

| S38 | https://docs.byteplus.com/en/docs/legal/docs-service-specific-terms, https://docs.byteplus.com/en/docs/ModelArk/Specific_Terms_for_the_BytePlus_Video_Generation_Model_Services, https://docs.byteplus.com/en/docs/legal/tos_modelark_playground | 1 | P (strony JS, treść tylko ze streszczeń) |
| S39 | https://raw.githubusercontent.com/Comfy-Org/ComfyUI/master/comfy_extras/nodes_flux.py | 1 | [B] |
| S40 | https://bfl.ai/legal/non-commercial-license-terms, https://bfl.ai/legal/developer-terms-of-service, https://bfl.ai/legal/flux-api-service-terms, https://help.bfl.ai/articles/4375863104 | 1 | P |
| S41 | https://aistudio.google.com/docs/terms (Gemini API Additional Terms) | 1 | P |
| S42 | https://fal.ai/models/blackforestlabs/flux-3/klein/edit-image, https://fal.ai/flux | 1–2 | P |

Hosty zablokowane w sieci sesji, więc dane tylko z odczytu pośredniego:
- docs.bfl.ai, bfl.ai;
- huggingface.co;
- runpod.io;
- docs.comfy.org, comfy.org;
- artificialanalysis.ai;
- docs.modelstudio.console.alibabacloud.com.
