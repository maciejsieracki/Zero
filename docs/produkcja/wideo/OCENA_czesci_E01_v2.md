# OCENA — E01 ADAM w dwóch częściach v2 (ZERO-E01-MONTAZ-012, ECHO-197/199/200), commit 82eb1d1

| Pole | Wartość |
|---|---|
| Rola | Evaluator, niezależny |
| Pliki | `media/E01_ADAM_odcinki/E01_ADAM_czesc1_v2.mp4`, `E01_ADAM_czesc2_v2.mp4`, `E01_ADAM_czesci_v2.json` |
| Werdykt | **PASS-WITH-NOTES** |
| Narzędzia | własne: ffprobe (liczenie pakietów, `pts_time` klatek), ffmpeg `ssim` / `ebur128` / `h264_mp4toannexb`, numpy (korelacja wzajemna, szczyt po nadpróbkowaniu ×8). Skryptów Operatora nie uruchamiałem |

Wszystkie liczby pochodzą z mojego pomiaru.

## 1. Skład, kolejność, klatki

- **Cz. 1** = sc 0 (840 klatek) + sc 1 v2 (1068) + sc 2 v2 (1945) + sc 3 v2 (1492) + T−10 v8 (564) = **5909 klatek**.
  Plik ma 5909 klatek i trwa 246,208 s.
- **Cz. 2** = sc 4 v2 (1740) + sc 5 podgląd v8 (2612) + sc 6 v5 (1753) = **6105 klatek**. Plik ma 6105 klatek i trwa 254,375 s.
- Kolejność i to, że każda scena występuje dokładnie raz, potwierdza SSIM wycinka części względem źródła, liczony klatka do klatki
  (tabela 2). Pierwsza i ostatnia klatka każdej sceny mają SSIM ≥ 0,9966, więc na żadnym złączu nie ma przesunięcia o klatkę.

## 2. Obraz i dźwięk względem źródeł

| Cz. | Scena | SSIM śr. / min. | Ostatnia klatka | I część / źródło [LUFS] | Mowa część / źródło [LUFS] | TP część / źródło [dBTP] | Przesunięcie audio pocz. / koniec [próbki] |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 0,99924 / 0,9966 | 1,0000 | −30,9 / −30,9 | — (bez mowy) | −12,2 / −12,2 | 0 / 0 (koniec: cyfrowa cisza w obu) |
| 1 | 1 v2 | 0,99916 / 0,9980 | 0,9995 | −22,3 / −22,3 | −21,2 / −21,2 | −7,1 / −7,1 | 0 / 0 |
| 1 | 2 v2 | 0,99927 / 0,9974 | 0,9990 | −22,6 / −22,6 | −20,1 / −20,1 | −1,9 / −1,9 | 0 / 0 |
| 1 | 3 v2 | 0,99912 / 0,9975 ¹ | 0,9992 | −23,1 / −23,1 | −19,3 / −19,3 | −3,0 / −3,0 | 0 / 0 |
| 1 | T−10 v8 | 0,99926 / 0,9980 | 0,9990 | −21,1 / −21,1 | −20,9 / −20,9 | −4,7 / −4,7 | 0 / 0 |
| 2 | 4 v2 | 0,99923 / 0,9964 | 0,9993 | −21,2 / −21,2 | −20,1 / −20,1 | −3,2 / −3,2 | 0 / 0 |
| 2 | 5 v8 | 0,99917 / 0,9966 | 0,9997 | −22,1 / −22,0 | −20,1 / −20,1 | −2,9 / −2,8 | 0 / 0 |
| 2 | 6 v5 | 0,99903 / 0,9964 | 0,9966 | −22,0 / −22,0 | −20,7 / −20,7 | −1,1 / −1,1 | 0 / 0 |

Mowę mierzyłem na tych samych odcinkach w części i w źródle (mój detektor na źródle). Wartość bezwzględna zależy od detektora,
a porównanie część/źródło od niego nie zależy. Wszystkie różnice mieszczą się w ±0,1 LU.

Szczyt całych części, nadpróbkowanie ×8: cz. 1 **−1,88 dBTP**, cz. 2 **−1,09 dBTP** (szczyt leży w scenie 6). Żadna próbka nie jest obcięta.
Zapas sceny 6 jest ten sam co w źródle, czyli 0,09 dB. Kodowanie AAC 256k go nie zjadło.

¹ W **sc 3** pierwszy pomiar z `setpts=PTS-STARTPTS` dał SSIM min. 0,50. Przyczyna leży w źródle, nie w części (uwaga 1 niżej).
Po zrównaniu numerów klatek SSIM wynosi 0,99912 / min. 0,9975.

## 3. Stream copy (pkt 2)

Surowe SPS/PPS z pierwszej klatki każdego źródła (`h264_mp4toannexb`):
- PPS różnią się: sc 2 `68ebe1b2c8b0`, sc 3 `68ef823cb0`, sc 6 `68ebe0acb22c`, a reszta ma `68ebe08cb22c`.
- SPS T−10 różni się od pozostałych (`…acd980…`, liczba ramek odniesienia ref = 5).

W obu częściach są więc źródła z różnymi parametrami. Zwykły stream copy do jednego pliku MP4 (jeden `avcC`) da strumień
niepoprawny dla części odtwarzaczy. **Ponowne kodowanie było uzasadnione.** CRF 8 i CRF 5 dla sc 2/3 dają SSIM ≥ 0,999
w każdej scenie (najniżej sc 6: 0,99903).

## 4. Złącza i synchronizacja (pkt 4)

- W żadnym pliku części nie ma luk w znacznikach czasu klatek (`pts_time` co 1/24 s).
- Na każdym złączu przesunięcie audio względem źródła wynosi 0 próbek, na początku i na końcu każdej sceny (korelacja ≥ 0,9995).
  RMS ostatnich i pierwszych 50 ms jest taki sam jak w źródle. Nie wstawiono ciszy ani czerni: czerń i cisza na końcu sc 0 pochodzą ze źródła.
- **Sc 3, przesunięcie 0,023 s:** obsłużone poprawnie. Audio przycięto o 0,023 s, a przesunięcie na początku sceny wynosi 0 próbek.
- **Uwaga 1 (sc 3):** źródło `E01_SCENA03_…_v2.mp4` (obraz = podgląd v2) ma lukę w znacznikach czasu: klatka 363 (15,065 s)
  jest wyświetlana 85 ms, czyli dwie klatki. Skład `setpts=N/24` tę lukę usuwa. Od ok. 15,1 s do końca sceny 3 (ok. 47 s)
  obraz jest więc **o 1 klatkę (42 ms) wcześniej** względem dźwięku niż w źródle. To mieści się w kryterium „≤ 1 klatka”.
  Poprawka bez kosztu: zdublować klatkę 363, wtedy sc 3 ma 1493 klatki. Do decyzji Orkiestratora. JSON części tej luki nie odnotowuje.
- Przy końcu sc 3 obcięto ok. 0,02 s dźwięku, który wychodził poza obraz.

## 5. Plik (pkt 5)

- Cz. 1: **77,1 MB**. Cz. 2: **55,4 MB**. Obie poniżej 90 MB.
- Kolejność atomów: `ftyp, moov, free, mdat`, czyli moov jest na początku (faststart).
- Pełne dekodowanie obu plików przechodzi bez błędów. Format: H.264 High, 854×480, 24 kl./s, yuv420p, AAC 48 kHz stereo.
- Pliki przekraczają 25 MB. To zgodne z ECHO-200 (pełna jakość).
- Commit 82eb1d1 dodaje pliki tylko w `media/E01_ADAM_odcinki/`, niczego nie nadpisuje.

---

## Dodatek — część 1 v3 (commit b9d2c30): poprawka luki w sc 3

**Werdykt: PASS.** Plik `media/E01_ADAM_odcinki/E01_ADAM_czesc1_v3.mp4`. Wszystkie liczby z mojego pomiaru.

1. **A/V sc 3 względem źródła = 0 klatek.** Źródło sc 3 rozwinąłem do stałych 24 kl./s (`fps=24`, klatka 15,065 s powtórzona)
   i porównałem SSIM z klatkami 3853–5345 części (1493 klatki). Po 15,1 s SSIM przy przesunięciu 0 wynosi
   **0,99928** (min. 0,9976). Przy przesunięciu ±1 klatka spada do 0,975 (min. 0,50), więc pomiar jest czuły na jedną klatkę.
   Przesunięcie dźwięku względem źródła wynosi 0 próbek w 1., 14., 16., 40. i 60. sekundzie sceny (korelacja ≥ 0,9998).
   Dźwięk sc 3 ma 62,2083 s wobec 62,2065 s w źródle: dopełnienie 1,9 ms ciszy (RMS −100 dBFS). Głośność i szczyt
   −23,1 LUFS / −3,0 dBTP, tak jak w źródle.
2. **Reszta = v2.**
   - Sc 0–2: obraz SSIM 1,0 (3853 klatki), dźwięk identyczny co do próbki.
   - T−10: obraz SSIM 1,0 (564 klatki) względem v2 przesuniętej o 1 klatkę. Dźwięk: przesunięcie 0 na początku i końcu
     wstawki względem źródła, −21,1 LUFS / −4,7 dBTP, tak jak w źródle. Różnice próbek do ±0,024 względem v2 wynikają
     z ponownego kodowania AAC (inny podział ramek po przesunięciu o 1 klatkę), nie ze zmiany miksu.
3. **5910 klatek**, 246,250 s. Brak luk w znacznikach czasu. Kolejność atomów: `ftyp, moov, free, mdat`. 77,1 MB.
   Całość: −22,9 LUFS / −1,9 dBTP.
4. **Pozostałe 7 źródeł bez luk:** sc 0, sc 1 v2, sc 2 v2, T−10 v8, sc 4 v2, sc 5 podgląd v8, sc 6 v5 mają 0 odstępów
   `pts_time` innych niż 1/24 s (sprawdzone ffprobe, klatka po klatce). Część 2 v2 nie wymaga poprawki.
