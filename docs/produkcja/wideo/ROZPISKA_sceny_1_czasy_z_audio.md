# Scena 1 — rozpiska ujęć z czasami z audio (do akceptacji)

Źródło czasów: `media/scena1/SCENA1_audio_FINAL.json` (79 s, zaakceptowane). Specyfikacja klipów: `media/scena1/spec_scena1_flash480.json` (Seedance 2.5 Flash 480p, styl anime, dry-run wykonany, nic nie wysłano). Czasy lokalne = od początku klipu.

| Klip | Czas w scenie | Czas lokalny i zdarzenia | Kwota |
|---|---|---|---|
| K01 | 0–9 s | widok z góry, tramwaj przejeżdża ok. 3 s, kamera przy murku od ok. 7 s; brak mowy | 0,61 USD |
| K02 | 9–15 s | dwójka na murku, Karolina patrzy na sweter i uśmiecha się ok. 3,5 s; brak mowy | 0,40 USD |
| K03 | 15–19 s | sweter z dinozaurem w okularach, oddech w 2 s; brak mowy | 0,27 USD |
| K04 | 19–39 s | Karolina 0,5–3,3; Michał 3,7–8,4; Karolina 8,8–12,7; Michał 13,1–17,2; wspólny śmiech 17,4–19,2 (dźwięk śmiechu Karoliny w scenie 36,4 s); telefon zapala się i wibruje 19,2 (38,2 s w scenie) | 1,35 USD |
| K05 | 39–61 s | „Moja mama.” 0,5–2,6; Michał „No weź, odbierz.” 3,0–5,3; odbiera 5,5; Karolina 5,7–9,1; Marta z telefonu 8,7–12,2; Karolina 11,9–14,9; Marta z telefonu 15,3–18,6; rozłącza 19,0; Michał wstaje i podaje rękę od 20,0 | 1,48 USD |
| K06 | 61–69 s | Michał 0,5–2,9; Karolina 3,3–5,3; od 5,5 idą w stronę budynku | 0,54 USD |
| K07 | 69–74 s | szeroki plan od tyłu; Karolina odwraca się i śmieje ok. 1,2 s (śmiech 70,2 s w scenie); Michał rozkłada ręce | 0,34 USD |
| K08 | 74–79 s | pusty murek, tramwaj daleko ok. 2 s | 0,34 USD |

Razem: 79 s, ok. **5,32 USD** (ok. 79 tys. tokenów × 9,65 = ok. 762 tys. tokenów).

Montaż: dźwięk Seedance usuwany ze wszystkich klipów, nakładam `SCENA1_audio_FINAL.mp3`. Dopasowanie po wygenerowaniu: sprawdzam usta i zdarzenia względem audio, rozjazdy do ok. 0,5 s korygują ffmpeg.
Referencje: MICHAL_22_glowny, KAROLINA_19_glowny, M01_NOWY_SWIAT_MUREK_glowny (K01: widok_N), referencje głosu z testu 1 w K04–K06.

## Poprawki (ECHO-086)
- Scenariusz: SC l. 96 „No weź, odbierz.”, SC l. 87 śmiech Karoliny cichy, Michał uśmiecha się (zgodnie z audio, w którym jest tylko śmiech Karoliny).
- Prompty K04 i K07: Michał uśmiecha się, nie śmieje się na głos. K04–K06: „single continuous shot”.
- Treść kwestii w promptach = tekst nagrań ElevenLabs (sprawdzone dla wszystkich 12 kwestii); czasy kwestii = czasy z `SCENA1_audio_FINAL.json`.
- Brakujących nagrań nie ma: nic nie zlecono do ElevenLabs.
