# EVAL montażu sceny 7 v12 (ECHO-370)

Evaluator niezależny, 0 USD. Pomiar własny (OpenCV, ffmpeg), raport operatora czytany potem.

**Werdykt: PASS**

## Obraz
- v11b: różnica klatek 2085→2086 (86,917 s) 5,6 przy tle 0,5. Ten sam kadr z Verą, inny render: to „przeskok jak Matrix”. Następne cięcie na Marka przy kl. 2117 (46,4).
- v12: w okolicy 1:26–1:28 jest jedno twarde cięcie, kl. 2086 (47,5): z Very idącej do drzwi od razu na Marka. Przeskoku nie ma.
- Klatki 0–2084 są równe v11b (różnica 0). Klatki od 2086 v12 są równe kl. 2117 v11b (różnica 0 w czterech próbkach). Kl. 2085: 1,6, to tylko kodowanie.
- Sens jest zachowany. Vera idzie w stronę drzwi, cięcie na Marka, klik klamki ok. 87,0 s, zamknięcie ok. 88,3 s. Wyjście za kadrem jest czytelne i nie razi.

## Dźwięk
- Przesunięcie po cięciu: korelacja przy 90/100/120/140 s daje opóźnienie 0 próbek (−1,2917 s). Obraz i dźwięk przesunięte równo.
- W miejscu cięcia poziom ok. −46 dBFS. Największy skok próbki ±50 to 0,0004, mniej niż tło (0,0012). Nie ma kliknięcia. Mowa nie jest przecięta (cisza dialogowa).
- Razem z obrazem wypadł krótki dźwięk ok. 87,5 s v11b (−38 dB, 0,1 s, prawdopodobnie krok). To nie wada.

## Parametry
3516 kl. (3547−31), 146,500 s, obraz = dźwięk. −21,7 LUFS (przyjęty wyjątek), TP −1,9 dBFS. Macierz DIFF RAZEM=0, skan kod 0.

## 31 klatek zamiast „kilku”
Uzasadnione. Szew łączy dwa rendery tego samego kadru, więc wycięcie kilku klatek przeskoku nie usuwa. Właściciel chciał przejść od przeskoku od razu do Marka ok. 1:28. Dokładnie to zrobiono: wypadło całe 1,29 s szerokiego dogranego fragmentu. Mogłoby być inaczej: wyciąć koniec UJ8-17 i zostawić Verę przy klamce. Takie wycięcie pokazałoby drzwi, ale jest sprzeczne z prośbą.

Uwaga do pokazu: zapytać właściciela, czy wyjście za kadrem mu odpowiada.
