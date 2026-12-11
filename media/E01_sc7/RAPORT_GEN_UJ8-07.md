# RAPORT GEN UJ8-07 (pierwsza proba, ECHO-318 wariant A)

Komenda: `python3 -I media/E01_sc7/zbuduj_spec_sc7.py --generuj UJ8-07 --limit-usd 0.40`
Dry-run (bez --generuj): kod 0, 29 klipow, 28 gotowych, 11,61 USD calosc.

Wynik: bramka OK, zadanie cgt-20261212010210-ue5fr, status succeeded, seed 79207.

Koszt: 5 s x 0,0675 USD/s = 0,34 USD (limit 0,40). Skrypt nie prowadzi dziennika kosztow; wartosc z wyliczenia skryptu i pola duration w task.json. Nic wiecej nie uruchomiono.

Pliki:
- media/E01_sc7/wideo/UJ8-07.mp4 (1,6 MB)
- media/E01_sc7/wideo/UJ8-07.task.json (odpowiedz zadania; podpisany link pobierania usuniety)

ffprobe: h264, 854x480, 5,04 s, 24 kl./s, BRAK sciezki audio.

Co dano generatorowi (ECHO-307):
- Prompt: anime, angielski; plan statyczny, rozklad sekunda po sekundzie (odlozenie kredy, siadanie obojga na krzeslach), regula ust zamknietych, zakaz napisow/liter, zakaz muzyki.
- Klatka startowa: UJ8-07_START_5.5_r2_lokalny_v2.png (first_frame).
- Klatka koncowa: UJ8-07_KONIEC_5.5_r2_lokalny.png (last_frame).
- Parametry: Flash 480p, ratio adaptive, 5 s, watermark false.
- Dzwiek: generate_audio=false (bez --audio-echo218, brak kwestii w tym ujeciu); dzwiek tylko z osi v6 przy montazu.

Obserwacje wlasne (bez oceny): wynik zwrocony bez bledu, dlugosc 5 s zgodna ze specem, rozdzielczosc zgodna. Zawartosci obrazu nie ogladalem klatka po klatce; ocena jakosci nalezy do niezaleznego Evaluatora. Uwaga: w drzewie roboczym sa cudze zmiany, nie moje, niedodane do commitu.
