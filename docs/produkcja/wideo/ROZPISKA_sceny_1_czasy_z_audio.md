# Scena 1 — rozpiska ujęć z czasami z audio (do akceptacji)

> **Aktualizacja 2026-12-07 (ECHO-148):** rozpiska historyczna (plan 79 s sprzed generowania). Aktualny stan sceny: zaakceptowana v19 (76,5 s) i kandydat v21 z przytuleniem (81,0 s, czeka na akceptację) — scenariusz E01 (SCENOPIS WG FILMU sceny 2, dawnej 1) i `regeneracja/REGENERACJA_sceny_1.md`, sekcje 7–8.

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

## STAN KOŃCOWY ZGODNY Z WIDEO (ECHO-099, 2026-12-05) — obowiązuje zamiast tabeli wyżej

Tabela na początku tego pliku to plan z audio FINAL (79 s). Wyprodukowana scena ma **76,5 s** i audio dopasowane do wideo (`SCENA1_audio_pod_wideo_v6.mp3`; wideo `SCENA1_wideo_audio_v13.mp4`).

| Klip | Czas w scenie | Plik | Zdarzenia (stan faktyczny) |
|---|---|---|---|
| K01 | 0–9 s | `S1-K01.mp4` | widok z góry, tramwaj, kamera przy murku |
| K02 | 9–15 s | `S1-K02.mp4` | siedzą spokojnie i patrzą na siebie (nikt nie wskazuje dinozaura) |
| K03 | 15–19 s | `S1-K03.mp4` | Karolina dotyka swetra przy dinozaurze, zanim zapyta „Skąd ty to masz” |
| K04 | 19–39 s | `S1-K04.mp4` | dialog + śmiech Karoliny i cichy śmiech Michała; telefon wibruje 37,8 s |
| K05 | 39–61 s | `S1-K05.mp4` | „Moja mama.” 41,4–42,15 s (otwarcie ust, pomiar na zbliżeniach ust, ECHO-094); rozmowa z Martą; Michał wstaje |
| K06 | 61–66,5 s | `S1-K06.mp4` (przycięty z 8 s) | idą w stronę budynku; przycięty, żeby nie kończył się widokiem z tyłu bez naszywki (ECHO-090) |
| K07+K08 | 66,5–76,5 s | `S1-K0708.mp4` (jedno ujęcie 10 s, widok S lokalizacji M01) | idą po bruku przed murkiem, Karolina odwraca się i śmieje ok. 69 s, Michał rozkłada ręce; zatrzymują się przy torach; tramwaj przejeżdża prosto po torach za nimi; gdy tył tramwaju ich minie (ok. 74 s), od razu przechodzą przez tory na drugą stronę, widoczni do końca (ECHO-101; wcześniej ECHO-099) |

Zmiany względem planu: K07 i K08 zastąpione jednym ujęciem; poprzednie wersje zarchiwizowane w `media/scena1/wideo/` (`S1-K07_v*.mp4`, `S1-K08_v1_*.mp4`). Naszywka z dinozaurem: z przodu i na plecach, w każdym klipie.

Audio (v6) — przyspieszenia linii wprowadzone przy dopasowaniu do ruchu ust (`atempo`): Karolina 1,30 (19,4 s), Michał 1,25 (21,6 s), Karolina 1,15 (26,05 s), Michał 1,17 (29,6 s), „Moja mama.” 1,30 (40,92 s), Michał „No weź, odbierz.” 1,30 (42,1 s), pozostałe 1,0–1,3. Śmiech Karoliny 33,3 s i 68,9 s, śmiech Michała (take A) 34,7 s, wibracja telefonu 37,8 s. Decyzja właściciela: w kolejnych scenach najpierw wideo, potem audio, żeby nie przyspieszać dialogów (ECHO-099).

Koszt wideo Sceny 1 (Seedance 2.5 Flash 480p, bez wersji odrzuconych): ok. 5,3 USD; łącznie z poprawkami K02, K03, K07 (8 wersji) i K08 oraz obrazami referencyjnymi — patrz rachunek w `INSTRUKCJA_unikanie_bledow_generowania_wideo.md`, sekcja 5.
