# EVAL_r1: ZERO-RESEARCH-010-klatki-alternatywy

**Werdykt: PASS-WITH-NOTES** (Evaluator, 2026-12-10, commit 20c200c)

## Sprawdzone od zera
Odczyt bezpośredni [B]:
- README FLUX 3 Image Klein: 5,6 mld, 10 referencji, Kommunity License, int8 na 8 GB;
- README i LICENSE Qwen-Image-2.1: 10 referencji, „NON-COMMERCIAL ONLY”;
- Qwen-Image-Edit-2511: z 23.12.2025; węzeł ComfyUI image1–3;
- FLUX.2 dev: 32 mld, licencja Non-Commercial;
- BytePlus: 0,020/0,035 USD, wejście 0,008 USD, Flash 0,018 USD, do 10 referencji;
- Gemini: Nano Banana 3, 0,0504 USD za 2K.

Nie znaleziono zmyślonego modelu. Rachunki paczek się zgadzają. Ceny są spójne z repo: 0,043 USD = 0,035 + 0,008. Commit ma 2 pliki i nie zawiera identyfikatorów urządzenia. Raport ma 373 słowa.

## Uwagi
- **N1 (najważniejsza).** README Klein zakazuje używania modelu bez prompt upsamplera, czyli VLM 9 mld. Zestawienie pomija go w „mieści się w 12 GB” i w planie testu. Upsampler trzeba uruchomić osobno, albo podpis napisze zewnętrzny VLM według promptów BFL, np. Claude. Szczyt ok. 11 GB na 12 GB pochodzi tylko ze streszczenia wyszukiwarki (rząd 4).
- **N2.** Próg < 5 mln USD w licencji Kommunity potwierdzają tylko źródła rzędu 4 i streszczenie, bo huggingface.co jest zablokowany. Przed decyzją przeczytać LICENSE.md.
- **N3.** FLUX.2 dev: obrazy wynikowe wolno używać komercyjnie, ale sam model tylko niekomercyjnie. Werdykt „ODPADA” jest obronny. Dopisać to rozróżnienie.
- **N4.** Rankingu Artificial Analysis z grudnia 2026 nie potwierdzono, wyszukiwarka zwraca starsze stany. W części dla właściciela oznaczyć go jako niepotwierdzony.
- **N5.** Paczka 4–8 h nie zgadza się z 30–90 s na klatkę (wychodzi 1,4–4 h). Nie policzono czasu upsamplera.
- **N6.** Licencja BytePlus dla Seedream ma „BRAK DANYCH”, choć Seedream to punkt odniesienia i zapas, a serial ma być publikowany.
- **N7.** Q4_K_M 12,8 GB nie potwierdzono (dla 2512 podawane jest 13,1 GB). Oznaczenie P wystarcza.
- **N8.** Remote Control: sesja ma `request_computer_folder`, więc `curl 127.0.0.1:8188` wykona się na komputerze właściciela i W2 jest spełniony. Ocena „warunkowo” jest trafna, bo folder może być niedostępny dla sesji w chmurze.
- **N9.** H3-Image (licencja bez UE) potwierdzono tylko źródłami rzędu 4–5. Werdykt się nie zmienia.
- **N10.** Według repo klatki robi dziś GPT, a Seedream jest zapasem (ECHO-141/201). Warto to dopisać jednym zdaniem.

Kryteria 1–6 są spełnione. Rekomendacja ma 2 argumenty za i 2 przeciw. W1 spełniają Klein i Flash. Uwagi nie blokują bezpłatnej próby.
