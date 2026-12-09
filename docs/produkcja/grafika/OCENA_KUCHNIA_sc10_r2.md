# Ocena Evaluatora — GRAF-sc10-KUCHNIA-ECHO229, runda 2 (bea55ba)

**Werdykt: FAIL** (1 poprawka obowiązkowa).

| # | Punkt | Wynik | Dowód |
|---|---|---|---|
| 1a | Wiek liczbą | OK | Skan 34 promptów, WKLEJ NAJPIERW i tabeli postaci instrukcji: 0 wieków liczbą. Diff słowo po słowie zmienia tylko wiek (oraz „about 25 cm” → „roughly 25 cm”). Słowa zgadzają się z referencjami P3: Vera „middle-aged” (siwe pasma), Marek „grey-haired middle-aged” (siwe włosy), doktorantka i Aga „young woman”. |
| 1b | Q49, Q83 | OK | Brief sek. 0.1, 10, BG-01 i karta A0.6 pkt 1 (dodatkowo sek. 5 pkt 7). |
| 2 | „about 15 years ago”, karta l. 117 | OK, słusznie | To epoka, nie wiek postaci (ECHO-150 pkt 2, B-180, napis ECHO-152). „Vera ok. 49 lat” w l. 117 stoi w dokumencie roboczym, nie w prompcie (odczyt ECHO-223). |
| 3 | Q49/Q83 w macierzy | **FAIL (luka)** | Sek. 10 przypisuje Q49 blokom 5–18, 20, 23, 24 i 27–45, ale macierz w 4 miejscach ich nie ma. Bloki 8, 10, 14 mają „—” i status GOTOWY. Instrukcja (krok 5) każe dodawać `_DOMYSLNY` według decyzji z macierzy, a Q49 w niej w ogóle nie występuje. Te klatki zapisano by więc bez znacznika wariantu domyślnego. Z tabel nie wynika, że te bloki czekają na decyzję. Q83 (blok 37) ma ON HOLD z innego powodu, więc brak ma znaczenie tylko formalne. |
| 4 | Regresja | OK | Okna ust: 340 zakresów, 0 różnic względem c618aec^. Macierz (własny skrypt): 52 × 4, DIFF 0. Sek. 9: 0 bloków kodu. URL 45/45 = 200. Strony i oś bez zmian. |
| 5 | Zakres | OK | Zmieniono tylko 3 pliki z allowlisty. Nic nie usunięto poza wymienionymi poprawkami. Brak sekretów. |

## Poprawka obowiązkowa

Wpisać P3-STR (Q49) w kolumnie „Decyzje otwarte” bloków 5–18, 20, 23, 24 i 27–45 oraz UJ11-36 (Q83) w bloku 37. Zrobić to w 4 miejscach: nagłówki bloków, brief sek. 6, karta A0.6 pkt 10, instrukcja krok 5. Usunąć zdanie „macierz w tej rundzie bez zmian” (brief l. 1263). Statusy zostają bez zmian, a `_DOMYSLNY` obejmie wtedy także bloki 8, 10 i 14. BG-01 i BG-04 nadal uczciwie pokazują NIE.
