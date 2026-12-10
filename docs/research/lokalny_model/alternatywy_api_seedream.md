# Alternatywy API dla Seedream 5.5: generator klatek startowych do wideo

Data odczytu: 2026-12-10. Płatnych wywołań: 0. Uzupełnia `docs/research/ZERO-RESEARCH-010-klatki-alternatywy/zestawienie.md`, sekcja 2.6, przyjętą przez Final Control. Nie dubluje jej: dodaje nowe odczyty bezpośrednie (OpenAI, Gemini), Runway i Grok oraz kryterium „generator pod film”.

Oznaczenia: `[B]` odczyt bezpośredni dokumentacji producenta w tej sesji; `(P)` odczyt pośredni (streszczenie wyszukiwarki, host zablokowany); `NIEPOTW.` szacunek albo źródło nieoficjalne.

## Wymóg: „typowo generator zdjęć pod filmy”

Co to znaczy dla naszych klatek startowych:
1. Wiele obrazów wzorcowych naraz: pokój, postacie, rekwizyty.
2. Natywny kadr 16:9 w rozdzielczości co najmniej 1920×1080.
3. Stała geometria lokacji i proporcje postaci między ujęciami.
4. Klatka idzie dalej do modelu wideo. W repo najczęściej używany jest Seedance 2.5 (ByteDance), potem Kling 4.0 i Veo 3.1.
5. API do sterowania z Claude Code i licencja komercyjna.

Wniosek z rozpoznania: **dedykowanych „filmowych” generatorów obrazu jest mało i żaden nie bije Seedream w liczbie referencji.** Runway Gen-4 Image jest robiony dla filmowców (referencje oznaczane tagami w prompcie), ale przyjmuje tylko 3 referencje (P). Pozostałe to modele ogólne, które dobrze trzymają spójność postaci i miejsca.

## Zestawienie (klatka 2K 16:9, 4 obrazy wzorcowe)

Paczka = 54 klatki × 3 podejścia = 162 obrazy, jak w RESEARCH-010.

| Usługa | Referencje naraz | Kadr 16:9 | Cena za klatkę (4 ref.) | Paczka 162 | Konto i klucz | Uwagi |
|---|---|---|---|---|---|---|
| **Seedream 5.5** (obecny) | 10 [B] | 2K, dowolne W×H do 3840×2160 [B] | 0,035 + 4 × 0,008 = **0,067 USD** [B] | **10,85 USD** | jest | ten sam producent co Seedance 2.5, czyli wspólny ekosystem |
| **Seedream 5.0 Flash** | 10 [B] | jak wyżej (niepotw. dla Flash) | **0,018 USD**, referencje darmowe [B] | **2,92 USD** | jest (ten sam klucz) | najtańsza próba bez nowego konta |
| **Nano Banana 3** (Google, `gemini-nano-banana-3`) | **14 [B]**: do 4 postaci + do 10 obiektów | **2K 16:9 = 2720×1530 [B]**, także 4K i 8K | 0,0504 [B] + wejście ok. 0,007 (NIEPOTW.: ok. 1120 tokenów na obraz × 1,50 USD/1 mln) ≈ **0,057 USD** | **ok. 9,25 USD**; tryb batch ok. połowa | nowe (Google AI Studio) | najwyżej w rankingu edycji wśród usług z ≥ 4 ref. (ranking niepotw.); **limit 4 postaci na klatkę** |
| **FLUX 3 Image Klein** (BFL API / fal.ai) | 10 [B] | do 4K [B] | ok. **0,014 USD** (P) | **ok. 2,27 USD** | nowe | ten sam model co planowany lokalnie, więc próba przez API sprawdza też wariant domowy; ramki położenia obiektów [B] |
| **GPT Image 2.6 Sunburst** (OpenAI) | kilka (`image[]`), limitu w dokumentacji nie podano [B] | dowolne W×H, wielokrotności 16, do 3840; powyżej 2560×1440 eksperymentalnie [B] | wyjście 30 USD/1 mln tokenów, wejście obrazów 8 USD/1 mln [B]; za klatkę 2K: **ok. 0,17–0,25 USD** (NIEPOTW., z tabeli gpt-image-2 high 1536×1024 = 0,165 USD [B]) | **ok. 27–40 USD** | **jest** (OpenAI podłączony w tej sesji) | ta sama rodzina co czat GPT, który dał 6/54. Przez API są maski i markup [B], ale ryzyko tych samych wad |
| **Runway Gen-4 Image** | 3 (P) | 1080p | **0,08 USD**, referencje bez dopłaty (P); Turbo 0,02 (P) | **12,96 USD** (Turbo 3,24) | nowe | jedyny „typowo filmowy”, ale 3 ref. = pokój + 2 postacie |
| **Grok Imagine Image 2.0** (xAI) | 5 (P, docs.grok.com) | BRAK DANYCH | **0,04 USD** (P) | **6,48 USD** | nowe | mało danych o spójności |

Odpadają z powodu licencji lub limitu: Qwen-Image-2.1 lokalnie (niekomercyjna), FLUX.2 [max] (0,28 USD za klatkę, 8 ref., za drogi), Ideogram 4.6 (ok. 0,22 USD), MAI-Image-2.7 (dane niepotwierdzone).

## Rekomendacja

**Główna alternatywa: Nano Banana 3, 2K 16:9.**
- Za: 14 referencji z osobną obsługą postaci i obiektów, natywne 2720×1530 (wystarczy przeskalować do 1920×1080), cena porównywalna z Seedream 5.5 (ok. 0,057 wobec 0,067 USD), tryb batch o połowę tańszy.
- Przeciw: najwyżej 4 postacie na klatkę; trzeba założyć konto Google AI Studio i dodać klucz; licencja wyników tylko z odczytu pośredniego.

**Najtańsza próba: FLUX 3 Image Klein przez API (ok. 0,014 USD) albo Seedream 5.0 Flash (0,018 USD, bez nowego konta).** Klein ma ten plus, że od razu pokazuje, czego się spodziewać po wersji lokalnej.

**Nie polecam GPT Image 2.6 jako zamiennika**, choć klucz już jest: to ta sama rodzina co czat GPT, który miał problem z geometrią, a jest 3–4 razy droższy od Seedream.

Proponowany test porównawczy na jednej klatce UJ8-01 (pokój K1 + postacie, te same 4 referencje, 3 losowania na model), ocena według kryteriów FAIL:

| Model | Koszt 3 klatek |
|---|---|
| Seedream 5.5 (punkt odniesienia) | ok. 0,20 USD |
| Nano Banana 3 2K | ok. 0,17 USD |
| FLUX 3 Klein API | ok. 0,04 USD |
| Seedream 5.0 Flash | ok. 0,05 USD |
| **Razem** | **ok. 0,46 USD** |

Wymaga zgody właściciela na kwotę oraz kont i kluczy dla Google i BFL (lub fal.ai).

## Niepewności

- Licencje: warunki BytePlus, Google i BFL tylko z odczytu pośredniego. Przed publikacją odcinka przeczytać je wprost.
- Koszt wejścia Nano Banana 3 za obraz wzorcowy: liczba tokenów na obraz niepotwierdzona.
- Cena GPT Image 2.6 dla 2K 16:9: dokumentacja daje tylko kalkulator, więc wartość to szacunek.
- Runway i Grok: tylko streszczenia wyszukiwarki (host Runway zablokowany w sieci sesji).
- Stałej geometrii pokoju żaden dostawca nie dokumentuje. Rozstrzyga tylko próba.

## Źródła (odczyt 2026-12-10)

| Źródło | Odczyt |
|---|---|
| https://aistudio.google.com/docs/image-generation.md (14 ref., 4 postacie + 10 obiektów, 16:9 2K = 2720×1530, 1680 tokenów) | [B] |
| https://developers.openai.com/api/docs/guides/image-generation.md (GPT-Image-2.6, rozmiary, `image[]`, tabela gpt-image-2) | [B] |
| https://developers.openai.com/api/docs/pricing.md (gpt-image-2.6: 8 / 30 USD za 1 mln tokenów) | [B] |
| `docs/research/ZERO-RESEARCH-010-klatki-alternatywy/zestawienie.md` (Seedream, Klein, BFL, Nano Banana: ceny) | wg tamtych oznaczeń |
| https://docs.dev.runwayml.com/guides/pricing/ , https://dev.runwayml.com/pricing | (P) |
| https://docs.grok.com/developers/model-capabilities/imagine | (P) |
| https://app.cinevva.com/guides/long-reference-video-models (Seedance 2.5: do 30 ref.) | NIEPOTW. |
