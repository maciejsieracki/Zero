# Raport regeneracji UJ9-07 (scena 8), runda _r2

## Powód
EVAL_MONTAZ_SC8 i EVAL_KLIPY_SC8_1: w oryginalnym UJ9-07 usta kończyły ruch ok. 0,6 s przed końcem kwestii „Przekażę dalej" (druga część okna 2,6-3,48 s bez ruchu ust).

## Zmiana promptu
Karta i prompt bazowy bez zmian (klatka START ta sama, bramka klatek i SHA przeszły bez luzowania). Dopisek tylko przy nowej opcji `--sufiks _r2` w `zbuduj_spec_sc8.py` (wzór z sc7, test bez sieci w `test_sc8.py`): jeden ciągły kadr bez cięcia, kamera nie przechodzi do innego pokoju, usta Marty ruszają się przez całe okno mowy 1,51-3,48 s (pauza tylko 2,20-2,60 s) i zamykają dopiero o 3,48 s. Oryginał `UJ9-07.mp4` nietknięty.

## Koszt
Jedno wywołanie, Seedance 2.5 Flash 480p, 6 s po 0,0675 USD = 0,405 USD (limit 0,60). Do wpisu w rejestrze wydatków. Bez dźwięku generatora.

## Wynik (pomiar, nie ocena)
- Plik `media/E01_sc8/wideo/UJ9-07_r2.mp4`, 1,8 MB, SHA-256 (16 zn.) 440dd1cc543db8fa.
- ffprobe: 854x480, 24 kl./s, brak strumienia audio, 6,042 s (spec 6 s plus 0,04 s, jak reszta klipów).
- Klatki co 0,5 s oraz zbliżenie ust co 0,2 s obejrzane: jedna osoba, ten sam pokój, kamera stała, brak cięcia, słuchawka odłożona na widełki ok. 4,8 s. Usta w oknie widocznie ruszają się (ok. 1,6-2,2 s, ponownie ok. 2,9-3,3 s); ostatnie ok. 0,2 s okna wyglądają na zamknięte, do sprawdzenia przez Evaluatora.
- Status: niezatwierdzony; wymaga niezależnego Evaluatora i FC. Pliku `.task.json` nie commitowano.
