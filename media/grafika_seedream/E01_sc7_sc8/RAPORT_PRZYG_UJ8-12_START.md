# RAPORT PRZYG UJ8-12 START (edycja lokalna 0 USD)

**Co było potrzebne.** Wpis UJ8-12_START w PROMPTY_P0 i ZLECENIA_P0 ma `warunek: UJ8-12`. Kod bramki wymaga `--po-edycji-lokalnej UJ8-12_START`. Plan (ECHO-279, DECYZJE 1647, README) mówi: FIX jest pikselowy, pod maskę, więc najpierw edycja lokalna na zamrożonej bazie v3, a generacja od nowa dopiero po jej niepowodzeniu w EVAL. Zakres edycji: `FC_FIX_UJ8-12_korekta.md` (664c160), współrzędne natywne: blat (wielokąt, bez pomarańczowych wysp, plama światła lampy, ciemniejsza ciepła krawędź), prosty styk ściana/blat, szew ściany.

**Co zrobiono.** Skrypt `retusz_UJ8-12.py` (PIL/numpy/cv2, bez sieci, 0 USD), nowe pliki w `wyniki/przejecie/`:
- `UJ8-12_START_v4_lokalny.png` (1672x941), SHA-256 `7d4afd40ae675151fb78f3a956588e29ad9daf6adafb0eb78af2f39176e03f1d`; wejście `…_v3_native.png` bez zmian;
- `…_v4_lokalny_HD.png` (1920x1080, jeden eksport Lanczos), `…_maska.png` (maska zmian), `….meta.json` (SHA-256 wejścia, wyniku, HD, maski i skryptu).

Wynik: blat jednolity, jasny, ciepłoszary z łagodną plamą światła, krawędź ciemniejsza ciepła, wyspy usunięte, styk prosty, szew wygładzony (słaby ślad pionu x≈1256 poza prostokątem FIX). Zmieniono 50 438 px, w bbox 763–1487 / 390–671.

**Zmiana wobec litery FIX (do decyzji Evaluatora).** Prostokąty chronione FC dla kartek (902–1060 / 558–600) i kabla (1135–1185 / 575–602) są ramkami z wyspami w środku. Pikselowo chronię sam stos (wielokąt) i same ciemne pasma kabla, a podstawę lampy jako elipsę; tło w ramce jest edytowane, bo inaczej zostaje widoczny prostokąt. Pełna ochrona w prostokątach FC dałaby 0 zmian, ale zostawia ostre krawędzie maski, czyli wadę, którą FIX ma usunąć. W polach chronionych nietkniętych w całości (Vera x<762, tablica z półką, klosz/ramię, trzon lampy) różnic 0. Wokół kabla i krawędzi kartek został cienki pomarańczowy obrys.

**Pola promptu do zmiany.** Brak: edycja lokalna nie wymaga zmian we wpisie. Jeśli EVAL oceni v4_lokalny jako FAIL, wejdzie płatna ścieżka z obecnym wpisem (refy K1_BLAT, VERA, warunek UJ8-12) i flagą `--po-edycji-lokalnej UJ8-12_START`.

**Co zostało do kroku płatnego.** Nic, jeśli kandydat przejdzie EVAL. Płatna generacja tylko po FAIL kandydata. Klatka: kandydat do EVAL (nie przyjęty), nie jest „gotowa do płatnej generacji”, bo warunek jej bramki nie jest jeszcze spełniony.

**Sprawdzenia:** `macierz_zależności check` i `skan_zestawu` DIFF RAZEM = 0; skan_zestawu: błąd 0.
