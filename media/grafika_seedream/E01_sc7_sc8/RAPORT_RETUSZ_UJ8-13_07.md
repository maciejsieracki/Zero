# RAPORT retusz lokalny UJ8-13 i UJ8-07 (0 USD)

Skrypt: retusz_UJ8-13_07.py (PIL/numpy/cv2, `python3 -I`, bez nadpisywania). Wyjscia: wyniki/przejecie/UJ8-13_START_5.5_r2_lokalny.png oraz UJ8-07_START_5.5_r2_lokalny.png, z .meta.json (SHA-256 zrodla i wyniku). Rejestr wydatkow, licznik rund i prompty nietkniete.

Poza maska roznica = 0 (sprawdzone osobnie, porownanie pikseli).

## UJ8-13: but przy nodze krzesla
Zamalowany podloga i listwa. Powiekszenie przed/po: bez szwow, noga krzesla nienaruszona. Czysto. Uwaga: dolna krawedz nogi jest plaska (wczesniej zaslonieta butem), akceptowalne.

## UJ8-07
- Zolta kreda na polce: usunieta, drewno czysto. OK.
- Kredka w opuszczonej rece: biala czesc i zolty czubek usuniete, piesc zamknieta. Lekko postrzepiona krawedz kciuka (widoczna dopiero przy 12x). Do oceny Evaluatora.
- Tablica: zolty ptaszek i biala strzalka usuniete, tlo czyste, linia pionowa odtworzona. Pozostal mikroprzeskok linii (ok. 1 px) w miejscu skrzyzowania, widoczny dopiero przy 8x.

Werdykt wlasny: UJ8-13 czysty; UJ8-07 czysty w skali 1:1, drobne niedoskonalosci tylko w mocnym powiekszeniu. Decyzja o przyjeciu u Evaluatora.
