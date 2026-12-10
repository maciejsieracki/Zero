# RAPORT KARTY-sc9-sc10-SYNC-01 r1 — tabela kontrolna sc. 10 (UJ11)

Źródło „v4”: `docs/produkcja/audio/OKNA_UST_sc10_v4.md` sek. 4 (kolumna „Okno [s klipu]”), sprawdzone skryptem z osią `E01_SCENA10_dialog_os_v4.json` (okno klipu = okno sceny − `start_s` + `in_s`, zgodność ≤ 0,002 s dla 25/25). „Przed” = ostatnia wartość „jest” karty P3 (A0.5) przed tym tematem. „Po” = wartość w karcie po zmianie (A0.5, linia „aktualizacja KARTY-sc9-sc10-SYNC-01” w sek. 4 i zakres „mówi” w „Sekunda po sekundzie”). Tolerancja 1 klatka = 0,0417 s.

| Ujęcie | Kwestia | Okno w karcie przed [s klipu] | Okno z v4 [s klipu] | Po [s klipu] | Δ przed→v4 maks. [s] | Montaż in–out przed → po |
|---|---|---|---|---|---|---|
| UJ11-06 | E01-P3-001 | 1,00–4,71 | 1,000–4,727 | **1,000–4,727** | 0,017 | 0,000–5,125 (bez zmian) |
| UJ11-07 | E01-P3-002 | 1,00–2,97 | 1,003–2,993 | **1,003–2,993** | 0,023 | 0,708–7,000 (bez zmian) |
| UJ11-09 | E01-P3-003 | 1,00–1,93 | 0,963–1,960 | **0,963–1,960** | 0,037 | 0,000–2,333 (bez zmian) |
| UJ11-10 | E01-P3-004 | 1,00–1,58 | 0,978–1,580 | **0,978–1,580** | 0,022 | 0,708–1,833 (bez zmian) |
| UJ11-11 | E01-P3-005 | 2,00–5,13 | 2,005–5,136 | **2,005–5,136** | 0,006 | 0,000–7,000 (bez zmian) |
| UJ11-12 | E01-P3-006 | 1,50–3,06 | 1,505–3,062 | **1,505–3,062** | 0,005 | 0,000–3,375 (bez zmian) |
| UJ11-13 | E01-P3-007 | 1,00–1,48 | 0,928–1,494 | **0,928–1,494** | 0,072 (>1 kl.) | 0,708–1,875 (bez zmian) |
| UJ11-14 | E01-P3-008 | 1,00–2,72 | 0,972–2,719 | **0,972–2,719** | 0,028 | 0,708–5,000 (bez zmian) |
| UJ11-17 | E01-P3-009 | 1,00–1,96 | 0,992–1,970 | **0,992–1,970** | 0,010 | 0,000–2,375 (bez zmian) |
| UJ11-18 | E01-P3-010 | 3,00–3,79 | 2,997–3,792 | **2,997–3,792** | 0,003 | 1,000–3,917 (bez zmian) |
| UJ11-19 | E01-P3-011 | 1,00–4,51 | 0,997–4,510 | **0,997–4,510** | 0,003 | 0,917–8,000 (bez zmian) |
| UJ11-21 | E01-P3-012 | 2,50–3,30 | 2,367–3,299 | **2,367–3,299** | 0,133 (>1 kl.) | 0,000–7,000 (bez zmian) |
| UJ11-23 | E01-P3-013 | 1,00–1,82 | 0,997–1,822 | **0,997–1,822** | 0,003 | 0,000–7,000 (bez zmian) |
| UJ11-29 | E01-P3-014 | 1,00–2,44 | 0,987–2,445 | **0,987–2,445** | 0,013 | 0,000–2,750 (bez zmian) |
| UJ11-30 | E01-P3-015 | 1,00–1,60 (rezerwa, w v3 cisza) | 0,995–1,546 | **0,995–1,546** | 0,054 (>1 kl.) | 0,708–2,000 → **0,708–1,875** |
| UJ11-31 | E01-P3-016 | 1,00–1,96 | 0,988–1,959 | **0,988–1,959** | 0,012 | 0,708–2,292 (bez zmian) |
| UJ11-32 | E01-P3-017 | 1,00–3,92 | 0,995–3,920 | **0,995–3,920** | 0,005 | 0,708–7,000 (bez zmian) |
| UJ11-33 | E01-P3-018 | 1,50–2,41 | 1,495–2,445 | **1,495–2,445** | 0,035 | 0,000–5,000 (bez zmian) |
| UJ11-34 | E01-P3-019 | 1,80–3,01 | 1,745–3,009 | **1,745–3,009** | 0,055 (>1 kl.) | 0,000–5,000 (bez zmian) |
| UJ11-36 | E01-P3-020 | 1,00–5,22 | 0,995–5,221 | **0,995–5,221** | 0,005 | 0,000–5,625 (bez zmian) |
| UJ11-37 | E01-P3-021 | 1,00–1,50 | 0,998–1,504 | **0,998–1,504** | 0,004 | 0,708–1,917 (bez zmian) |
| UJ11-38 | E01-P3-022 | 1,00–1,72 (rezerwa, w v3 cisza) | 0,970–1,393 | **0,970–1,393** | 0,327 (>1 kl.) | 0,708–2,125 → **0,708–1,792** |
| UJ11-39 | E01-P3-023 | 1,00–8,47 | 0,977–8,500 | **0,977–8,500** | 0,030 | 0,708–10,000 (bez zmian) |
| UJ11-41 | E01-P3-024 | 1,00–1,82 | 0,997–1,821 | **0,997–1,821** | 0,003 | 0,000–2,083 (bez zmian) |
| UJ11-42 | E01-P3-025 | 3,00–4,62 | 3,003–4,628 | **3,003–4,628** | 0,008 | 1,000–7,000 (bez zmian) |

Ujęcia bez mowy (20): okien brak, montaż in–out bez zmian (oś v4 = v3). Długość montażu: 201,625 → **201,167 s** (suma 45 klipów = ffprobe `E01_SCENA10_dialog_v4.flac`).

Kontrola po zmianie (skrypt operatora): 75 wartości (A0.5, sek. 4 „aktualizacja”, sek. 4 „Sekunda po sekundzie”) — 0 rozbieżności > 1 klatki; linie z „ON HOLD” i powodem audio: 0; sha256 obu plików audio w kartach = `sha256sum`.
