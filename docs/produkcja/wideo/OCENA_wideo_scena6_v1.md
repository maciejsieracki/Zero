# OCENA — wideo sceny 6 v1 (ZERO-E01-S6-WIDEO-007), Evaluator niezależny

Plik: `media/E01_ADAM_sceny_finalne/E01_SCENA06_ADAM_PSE_Marta_i_Karolina.mp4` (854×480, 24 kl./s, AAC 48 kHz).
Źródła wymagań: scenariusz E01 scena 6 (L829+), `KARTY_UJEC_scena5.md` (sek. 3–4, po korekcie E0), DECYZJE ECHO-170/172/173/176/180,
plansza `media/scena5/klatki/S6_klatki_FINAL_v2_do_akceptacji.jpg`. Raportów Operatora, KONTROLA_czasow, json-ów filmu, meta klipów
i skryptów Operatora NIE czytałem. Wszystkie pomiary moje (wycinki: scratchpad `ewal_s6_wideo/`). Data: 2026-12-07.

## Werdykt: **FAIL** (wszystkie poprawki montażowe, bez kosztu, bez ponownej generacji)

| K | Wynik | Podstawa (pomiar własny) |
|---|---|---|
| K1 Treść | PASS-WITH-NOTES | 9/9 kwestii, kolejność zgodna (Marcin, Marta, Marta, Karolina, Marta, Karolina, Marta, Karolina, Marta); korelacja z wzorcem audio 0,99–1,00 dla Marcina/Karoliny; nic nie ucięte. Głosy: F0 Marcin 129 Hz, Marta 174–195 Hz, Karolina 225–296 Hz (pasmo węższe). **Brak** nakładki „Karolina” na ekranie telefonu (scenariusz: „Wyświetlacz: Karolina”; karta UJ7-04: nakładka w montażu). |
| K2 Usta | PASS-WITH-NOTES | Start mowy vs otwarcie ust (ROI ust, −35 dB, klatki co 0,1 s obejrzane): 002 −0,03 s; 003 −0,08/−0,04; 005 −0,03; 007 −0,09/−0,01; 009 −0,09/+0,02/−0,02 — wszystkie ≤ 0,15. Pauzy wewnątrz kwestii: usta domknięte. UJ7-06/-08/-11: usta zamknięte cały czas. Uwaga: UJ7-02 S 11,3–12,9 usta lekko rozchylone (zęby), od 11,9 nieruchomo; S 12,35–12,9 bez dźwięku (0,55 s). |
| K3 Pauzy | **FAIL** | Karolina 004 koniec 31,80 → Marta 005 33,10 = **1,30 s**; Marcin 001 koniec ~12,35 → Marta 002 13,40 = 1,05–1,12 s; Marta 005 → Karolina 006 = 1,00 s (granica). Pozostałe 0,65–0,97 s. Cisza 41,18–45,30 = zapisana cisza CS-05 (wyjątek). |
| K4 Muzyka | **FAIL** (poziom) | Regresja względem `..._CS05.mp3` (przesunięcie 0,000 s): przed 1. kwestią −18,7 dB, pod dialogiem −23,2 dB, po −18,7 dB (krok −4,5 dB = 50→30 ✓). Rampy 5,0–5,5 (1. kwestia 5,51) i 57,56–58,1 = 0,5 s ✓. Ale 100% (podgląd v1, 100/50/100) = −14,2 dB, zatwierdzony v2 (ECHO-173) = −19,9/−24,4 → film jest **+1,2…1,4 dB za głośno**: −4,5 dB / −9,1 dB zamiast −6,0 / −10,5. Dodatkowo fade-in 0–1,7 s (brak w v2; uwaga). |
| K5 Obraz | PASS-WITH-NOTES | Start każdego ujęcia zgodny z planszą FINAL v2; telefon w PRAWEJ ręce przy PRAWYM uchu w UJ7-05…12 ✓; słuchawki zdjęte w kadrze i leżą; beżowy telefon na blacie (UJ7-04, -08, -11, -14), wzięty w UJ7-14, schowany do kieszeni w UJ7-15 ✓. Brak czarnych klatek (blackdetect), 13 cięć dokładnie na granicach, brak zamrożeń generatora (najdłuższe statyczne ujęcie 1,1 s — „hold”). Brak napisów/logo (monitory i klawiatura telefonu nieczytelne). Uwagi: UJ7-09/10 oczy zamknięte 1,5 s (42,4–43,9; karta: jedno mrugnięcie); UJ7-01 brak widocznej reakcji na trzask radia 3,55; „I co? Przypomina?” szerokie otwarcie ust przy cichym głosie. |
| K6 Efekty | PASS | Wibracja 21,95 s = klatka rozświetlenia ekranu 21,96 ✓; trzask radia 3,55 (cichy, −48 dB); słuchawki na blat ~20,2; telefon na blat ~64,0 (klik tła 63,98); kciuki 66,1–67,6; kurtka/kieszeń 69,45–69,7 i krzesło 70,2–71,5 zgodne z obrazem; krzesło UJ7-06 31,9–32,2. |
| K7 Długość | PASS | 73,708 s (karta 73,7), 12,3 MB < 90 MB. Po poprawce K3 scena skróci się o ok. 0,55 s (dozwolone: ECHO-172/176 — tylko pauzy w rozmowie). |

## Co poprawić (montaż, 0 USD)

1. **K3 (004→005):** skończyć UJ7-06 na S 32,35 (zamiast 32,71; dźwięk krzesła 31,9–32,2 zostaje), UJ7-07 bez zmiany wycinka; UJ7-07 i wszystko dalej (obraz + dialog + efekty razem) przesunąć o **−0,35 s** → przerwa 0,95 s.
2. **K3 (001→002) + K2 UJ7-02:** skończyć UJ7-02 na S 12,30 (usuwa 0,55 s rozchylonych ust bez dźwięku); UJ7-03 wstawić od S 12,30 tak, by otwarcie ust (K 1,1 w klipie) wypadło na nową pozycję kwestii 002 = 13,20; UJ7-03 i dalej **−0,20 s** → przerwa ok. 0,85 s (trzask końca radia kończy się 0,4 s przed Martą). Łącznie scena ok. 73,15 s.
3. **K4:** obniżyć szynę muzyki o 1,4 dB: przed/po = −20,1 dB, pod dialogiem = −24,6 dB względem `..._CS05.mp3` (= −6,0/−10,5 dB od 100% z podglądu v1); rampy 0,5 s na nowych pozycjach 1. i ostatniej kwestii; fade-in na początku usunąć albo skrócić do 0,5 s.
4. **K1:** nakładka „Karolina” na ekranie telefonu w UJ7-04 od rozświetlenia (S 21,96) do wejścia dłoni (~22,9), przyklejona do ekranu (telefon nieruchomy).
5. Po zmianach: ponowna kontrola K2 (przesunięte bloki muszą przesuwać obraz i dźwięk razem), K3, K4.

Ponowienie klipów: **niepotrzebne**. Opcjonalnie (do decyzji właściciela, ok. 0,81 USD): UJ7-02 z ustami zamkniętymi, jeśli rozchylone usta 11,3–12,3 będą przeszkadzać po poprawce 2.
