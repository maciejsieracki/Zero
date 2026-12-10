# Raport startowy sesji graficznej: API OpenAI, modele, koszty

Data odczytu wszystkich źródeł: **2026-12-10**. Sesja: graficzna (kanał wykonawczy), gałąź `claude/grafika-api`.
Wykonano wyłącznie darmowe operacje. **Nie wygenerowano żadnego obrazu, koszt 0 USD.**

## 0. Wnioski (ECHO-244: koszty tylko informacyjnie)
- **API działa** (HTTP 200 na `GET /v1/models`).
- **Rekomendowany model: `gpt-image-2.6-sunburst`.** To najnowsza rodzina (2026-10-28). Według przewodnika Sunburst służy do pracy, w której „editing precision matters most”. Jest też domyślnym modelem endpointu `/v1/images/edits`. Do szybkich szkiców i iteracji pasuje `gpt-image-2.6-flare` w tej samej cenie. Rekomendacja jest moja i wynika z opisów w dokumentacji, nie z testów porównawczych.
- **Obrazy referencyjne: tak.** `/v1/images/edits` przyjmuje do 16 obrazów, także w obu modelach 2.6 (szczegóły w pkt 3). Działanie `input_fidelity` w modelach 2.5 i 2.6 jest nieudokumentowane i trzeba je sprawdzić w pierwszym zleceniu.
- Koszt obrazu 2.6 high 1024x1024 według kalkulatora wynosi ok. $0.05. Liczba jest tylko informacyjna.

## 1. Czy API odpowiada

`GET https://api.openai.com/v1/models` z nagłówkiem `Authorization: Bearer proxy-injected` (klucz wstrzykuje proxy) zwrócił **HTTP 200** i listę 100 modeli.

Modele obrazowe (nazwa zawiera „image” albo „dall-e”):

| Model | Data utworzenia (z pola `created`) | `shutdown_date` |
|---|---|---|
| gpt-image-2.6-sunburst | 2026-10-28 | brak |
| gpt-image-2.6-flare | 2026-10-28 | brak |
| gpt-image-2.5-sunburst | 2026-09-04 | brak |
| gpt-image-2.5-sunburst-2026-09-08 | 2026-09-08 | brak |
| gpt-image-2.5-flare | 2026-09-04 | brak |
| gpt-image-2.5-flare-2026-09-08 | 2026-09-08 | brak |
| gpt-image-2 | 2026-04-17 | **2027-02-10** |
| gpt-image-2-2026-04-21 | 2026-04-17 | **2027-02-10** |

Modeli `dall-e` nie ma na liście. Najnowsza rodzina to **GPT-Image-2.6** (Sunburst i Flare). `gpt-image-2` ma zaplanowane wyłączenie na 2027-02-10.

Według przewodnika: „Choose Sunburst for workflows where editing precision matters most, and Flare for fast, high-quality everyday image generation.” Źródło: https://developers.openai.com/api/docs/guides/image-generation

## 2. Koszty

### 2a. Ceny za token (tabela cennika, tekst strony)
Źródło: https://developers.openai.com/api/docs/pricing (platform.openai.com/docs/pricing przekierowuje tutaj, HTTP 301). Te same liczby są na stronach modeli:
https://developers.openai.com/api/docs/models/gpt-image-2.6-sunburst i https://developers.openai.com/api/docs/models/gpt-image-2.6-flare

| Model | Obraz, wejście | Obraz, wejście z cache | Obraz, wyjście | Tekst, wejście | Tekst, wejście z cache |
|---|---|---|---|---|---|
| gpt-image-2.6-sunburst / -flare, 2.5-sunburst / -flare, gpt-image-2 (Standard) | $8.00 / 1M | $2.00 / 1M | $30.00 / 1M | $5.00 / 1M | $1.25 / 1M |
| ten sam zestaw modeli, tryb Batch | $4.00 / 1M | $1.00 / 1M | $15.00 / 1M | $2.50 / 1M | $0.625 / 1M |

### 2b. Koszt jednego obrazu (wyjście)
Cennik nie podaje cen za obraz w tekście. Odsyła do kalkulatora w przewodniku: „For image generation cost estimates, use the calculator in the image generation guide.”
Kalkulator `GptImageTokenCalculator` ze strony https://developers.openai.com/api/docs/guides/image-generation#calculating-costs odczytano 2026-12-10. Strona była renderowana w przeglądarce bez interfejsu (Playwright), a w kalkulatorze wybierano kolejno model, jakość i rozmiar. Opis kalkulatora: „Per image at 30 USD per million image output tokens. Excludes text and image input tokens and streaming partial images.”

**GPT-Image-2.6 (Sunburst i Flare mają tę samą cenę), najnowszy model:**

| Jakość | 1024x1024 | 1024x1536 | 1536x1024 |
|---|---|---|---|
| low | 824 tok. = **$0.02472** | 664 tok. = **$0.01992** | 664 tok. = **$0.01992** |
| medium | 1 449 tok. = **$0.04347** | 1 132 tok. = **$0.03396** | 1 132 tok. = **$0.03396** |
| high | 1 756 tok. = **$0.05268** | 1 372 tok. = **$0.04116** | 1 372 tok. = **$0.04116** |
| xhigh | 3 122 tok. = $0.09366 | 2 459 tok. = $0.07377 | 2 459 tok. = $0.07377 |
| max | 7 024 tok. = $0.21072 | 5 488 tok. = $0.16464 | 5 488 tok. = $0.16464 |

Do porównania, z tego samego kalkulatora:
- GPT-Image-2.5 (Sunburst i Flare): low $0.00588 / $0.00474 / $0.00474; medium $0.01317 / $0.01029 / $0.01029; high, xhigh i max jak w 2.6.
- gpt-image-2: low $0.00588 / $0.00474 / $0.00474; medium $0.05268 / $0.04116 / $0.04116; high $0.21072 / $0.16464 / $0.16464.

Zastrzeżenia:
- W kalkulatorze formaty pionowe i poziome (1024x1536, 1536x1024) dają **mniej** tokenów niż kwadrat 1024x1024. Liczby przepisano tak, jak je pokazał kalkulator. Prawdziwy koszt trzeba sprawdzić w polu `usage` odpowiedzi API przy pierwszym płatnym zadaniu.
- To koszt samego wyjścia. Dochodzą tokeny promptu (tekst $5/1M) oraz, przy edits, tokeny obrazów referencyjnych ($8/1M). Każdy obraz cząstkowy w streamingu (`partial_images`) dolicza 100 tokenów wyjścia.
- Parametr `complexity` (low/medium/high, domyślnie high dla Sunburst i Flare) według przewodnika nie ma osobnej opłaty: „Adjusting complexity has no separate fee.”

## 3. Endpoint edits a obrazy referencyjne

**Tak, `POST /v1/images/edits` przyjmuje obrazy referencyjne, do 16 sztuk.**
Źródło: https://developers.openai.com/api/reference/resources/images/methods/edit (odczyt 2026-12-10)
- „For GPT image models, you can provide up to 16 images.” (schemat: minItems 1, maxItems 16). W multipart obrazy idą jako pola `image[]`, w JSON jako tablica `images` z elementami `{file_id | image_url}`.
- Obsługiwane modele: gpt-image-2(-2026-04-21), gpt-image-2.5-sunburst / -flare (z wersjami datowanymi), gpt-image-2.6-sunburst, gpt-image-2.6-flare. Domyślny model to `gpt-image-2.6-sunburst`. Strony obu modeli 2.6 oznaczają `v1/images/edits` jako „Supported”.
- Maska (`mask`) jest opcjonalna.
- `input_fidelity`: „Control how much effort the model will exert to match the style and features, especially facial features, of input images.” Dokumentacja referencyjna podaje go tylko dla gpt-image-1.5 i gpt-image-1-mini, a dla gpt-image-2 każe go pominąć. **Dla 2.5 i 2.6 dokumentacja nic o nim nie mówi.** Zanim oprzemy na nim spójność postaci, trzeba to sprawdzić.
- Limit `image_url`: 20 MB (maxLength w schemacie). Formaty PNG, JPEG i WebP oraz limit 50 MB pochodzą tylko z automatycznego streszczenia przewodnika i **nie są potwierdzone dosłownie**.
- Rozmiar wyjścia: boki podzielne przez 16, proporcje od 1:3 do 3:1, maksymalnie 3840x2160.

## 4. Czego nie ustalono
- Cen za obraz nie ma w tekście żadnej strony. Pochodzą wyłącznie z interaktywnego kalkulatora (pkt 2b).
- Około 104 tys. znaków przewodnika image-generation odczytano tylko przez streszczenie. Punkty opisane jako niepotwierdzone wymagają sprawdzenia.
- Hosty cdn.openai.com, cdn.platform.openai.com i chatgpt.com są zablokowane w sieci sesji. Nie przeszkodziło to w odczycie.
