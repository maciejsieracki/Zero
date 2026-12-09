# OCENA KARTY ECHO-213 sc. 7–8, runda 2 (c95c754)

Evaluator, 2026-12-09. Okna ust z własnego pomiaru r1, efekty z `os_v6.json` w czasie klipu.

## Werdykt: **FAIL**

**Pozycja:** UJ9-10 (`KARTY_UJEC_scena6.md`, sek. 4). Nagłówek podaje kwestię bez „Z Piotrem też.”. Notka ECHO-111 nadal mówi, że „obecny plik jej nie ma” i że „opis dotyczy starego pliku”. Tymczasem zaakceptowane audio v3 używa `E01-S06-006_v4.mp3` z pełnym tekstem (JSON). Mój pomiar pokazuje ostatnią frazę 6,80–7,65 s klipu po pauzie 6,38–6,80. Karta przeczy zaakceptowanemu audio.

**Poprawka:** w nagłówku dopisać „Z Piotrem też.”, a notkę ECHO-111 zastąpić śladem „było → jest” (plik v4, okno 1,50–7,65). Linię „Okno ust: 1,50–6,20 (4,70 s)” oznaczyć jako „było”.

## Kontrole

| # | Wynik |
|---|---|
| 1 | Wszystkie 25 ujęć z mową mają poprawne znaczniki ust. Ruch przeczy zaakceptowanemu audio w dwóch ujęciach (patrz niżej). |
| 2 | Zamiana „Idę.” → „Dobranoc.” ma podstawę. ECHO-209 daje P2-011 „Będę na ósmą. Dobranoc.”, JSON pokazuje tekst i plik `E01-P2-011_v3.mp3`, STT jest w raporcie r4. Mowa trwa 2,21 s (wcześniej 1,35 s). Kadr UJ8-27, R13 i UJ9-10 w ANALIZA są w porządku. |
| 3 | Liczby w promptach pasują do pomiaru: P2-006 0,55 → 0.6, S06-002 1,23 → 1.2, S06-003 0,43 → 0.4, S06-005 0,63 → 0.6. |
| 4 | Ślad „było → jest” jest w kartach i ANALIZA. Brakuje go przy zmianie UJ8-27 w `OKNA_UST_sc7_sc8.md`. Sekretów brak. |

## Pozostałe niezgodności (też do poprawy przed PASS)

1. **UJ8-17, regres r2.**
   - Audio ma „krzesło: Vera wstaje” w 3,50–4,86 s klipu, co ECHO-214 zaakceptowało jako nakładkę na „Dobranoc”.
   - Karta r2 przesunęła wstawanie na 4,0–5,0, a w 3,8–4,0 Vera „patrzy w dół”. Dźwięk krzesła zabrzmiałby więc, gdy ona jeszcze siedzi.
   - Poprawka: wstaje 3,5–4,9, a w 3,5–3,75 kończy „Dobranoc” już podczas wstawania.
2. **UJ8-23, zgłoszenie Operatora jest trafne: to sprzeczność.**
   - A0.2 (nadrzędna) mówi, że obowiązuje wariant „wstaje dopiero po kwestii” (Q-12 C). Notka A0.4 mówi to samo.
   - Sek. 4 każe odłożyć kartki i wstać w pauzie 0,26 s, a potem mówić „Już widzę.” na stojąco.
   - Audio się z tym nie zgadza: kartki 3,46–4,26 s, krzesło 3,90–5,26 s, czyli po końcu mowy 3,59.
   - W 0,26 s nie da się wstać. Model wideo wstawałby w trakcie mowy, co psuje i usta, i ruch.
   - Poprawka: obie frazy na siedząco (1,51–3,59), kartki 3,5, wstaje 3,9–5,3, potem wyjście.
3. Linie „Okno ust:” z dawnymi liczbami (np. UJ8-17 1,50–2,86, UJ9-10 1,50–6,20) nie mają oznaczenia „było”. Do oznaczenia.
