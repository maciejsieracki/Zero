# RAPORT_GEN_SC9: generacja klipów sceny 9 (Oslo, UJ13), wariant A

Status: NIEZATWIERDZONY (czeka na Evaluatora i FC). Operator płatny, ECHO-323. Wytwór, nie ocena.

## Przebieg
- Dry-run całości: 12 klipów, 61 s, 4,1175 USD, bramki 12/12 OK, bez sieci.
- Generacja po jednym ID: najpierw UJ13-05 (limit 0,40), potem 01, 02, 03, 04, 06, 07, 08, 09, 10, 11, 12 (limit per klip = czas x stawka, zaokrąglony w górę).
- Parametry ze spec: Flash 480p, bez audio w klipach, prompty bez zmian. Po jednej rundzie na klip, bez powtórek, limit sceny 5,00 USD niepoprzekroczony.

## Klipy (koszt = sekundy x 0,0675 USD)
| ID | s | USD | rozmiar B | SHA-256 (16 zn.) |
|---|---|---|---|---|
| UJ13-01 | 4 | 0,2700 | 863774 | 1c3a36f38c18f7e6 |
| UJ13-02 | 4 | 0,2700 | 1230220 | 39d904fafc4c59d8 |
| UJ13-03 | 6 | 0,4050 | 1518112 | 7e479ae209ec78a5 |
| UJ13-04 | 6 | 0,4050 | 1082428 | 89ae8bb9268e4a74 |
| UJ13-05 | 5 | 0,3375 | 1599148 | 2025fc259138dd83 |
| UJ13-06 | 4 | 0,2700 | 917354 | ae6c915b381cf343 |
| UJ13-07 | 4 | 0,2700 | 879716 | 0e57fe887e704f5a |
| UJ13-08 | 5 | 0,3375 | 1445514 | 3e3476052f0bdbc4 |
| UJ13-09 | 7 | 0,4725 | 1870166 | c53b197e46176f3b |
| UJ13-10 | 5 | 0,3375 | 1311324 | ac4acba01fa3a1ec |
| UJ13-11 | 4 | 0,2700 | 768019 | 43872291e3310771 |
| UJ13-12 | 7 | 0,4725 | 1670178 | b8fdd46f2cb30436 |
| Razem | 61 | 4,1175 | | |

## ffprobe
Wszystkie: H.264, 854x480, 24 kl./s, jeden strumień (wideo), bez audio. Długości: 4,042 s (4 s, 97 kl.), 5,042 s (121 kl.), 6,042 s (145 kl.), 7,042 s (169 kl.); czyli zamówiona długość plus jedna klatka.

## Kontrola awarii (nie ocena)
Arkusz klatek co 0,8 s dla każdego klipu: pliki odtwarzalne, bez czarnych klatek, bez urwania, bez dryfu rozdzielczości. UJ13-05 i UJ13-10 (ryzykowne, KONIEC) wygenerowane za pierwszym razem; fallback nie był potrzebny. Ocena treści (ciągłość, anatomia, zgodność z kartą) należy do Evaluatora.

## Uwagi
- Pliki: media/E01_sc9/wideo/UJ13-NN.mp4. Pliki *.task.json zostały lokalnie i nie są commitowane.
- Do wpisu w rejestrze wydatków: 4,1175 USD, 61 s, jedna runda na klip.
- Dźwięk (muzyka, tło, foley) osobno w montażu; klipy są ciche.
