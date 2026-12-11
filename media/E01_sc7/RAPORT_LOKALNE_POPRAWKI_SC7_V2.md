# Raport: lokalne poprawki sc7, runda 2 (v2, 0 USD)

Operator. Bez płatnego API, tylko ffmpeg. Pliki v1 i oryginały nietknięte. Status: niezatwierdzone (czekają na niezależny EVAL i FC, ECHO-314). Własnej pracy nie oceniam.

## Co zrobiono
Nowe klipy `media/E01_sc7/wideo/UJ8-04_lokalny_v2.mp4` i `UJ8-25_lokalny_v2.mp4` z `.meta.json` (SHA źródła i wyniku, podział klatek). Skrypt: `media/E01_sc7/montaz/lokalne_poprawki_sc7_v2.py`. Parametry jak oryginał: 854x480, 24 kl./s, bez audio.

| ID | żywe klatki oryginału | zamrożone | razem |
|---|---|---|---|
| UJ8-04 | 0-171 (172 kl., 7,1667 s) | klatka 171 x 39 | 211 kl. = 8,7917 s |
| UJ8-25 | 0-112 (113 kl., 4,7083 s) | klatka 112 x 11 | 124 kl. = 5,1667 s |

## Granica cięcia (klatka po klatce)
Średnia różnica jasności sąsiednich klatek: UJ8-04 czyste klatki do 1,9, skok 171 do 172 równy 44,6. UJ8-25 czyste do 1,4, skok 112 do 113 równy 55,7. Cięcia potwierdzone na klatkach 172 i 113.

## Klatki kontrolne (obejrzane)
Ostatnie sześć klatek przed cięciem w obu klipach (UJ8-04: 166-171, UJ8-25: 107-112) bez artefaktu, deformacji i zmiany pokoju, więc margines nie był potrzebny. W wynikach obejrzano klatki początku, środka, granicy żywe/zamrożone i końca: widać ruch ust i mimikę (Marek mówi, dziecko się śmieje), po granicy obraz stoi (różnica ≤ 0,02).

## Montaż i kontrole
- `mapowanie_klipow_lokalnych.json`: UJ8-04 i UJ8-25 na v2, UJ8-01 i UJ8-19 na v1. W `zloz_sc7.sh` tylko poprawiony komentarz; weryfikacja SHA wg meta działa dla v2.
- `zloz_sc7.sh --dry-run`: OK (brakuje tylko UJ8-09, jak wcześniej).
- `macierz_zaleznosci.py check`: DIFF RAZEM = 0.
- `skan_zestawu.py`: exit 0.
- `test_bramka_klatek.py` (media/E01_wspolne): KONTROLE: BŁĄD, UJ8-02 start, niezgodność SHA z rejestrem. Występował już w rundzie 1, niezwiązany ze zmianami; nie obchodzę, zgłaszam.

## Uwaga dla Evaluatora
Po przytrzymaniu (UJ8-04 od 7,17 s, UJ8-25 od 4,71 s) usta są zamknięte, a kwestia z dźwięku trwa do 8,43 s i 5,15 s. Rozjazd końcowy do oceny; audio i osi nie zmieniałem.
