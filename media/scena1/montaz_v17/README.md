Klipy sceny 01 przycięte i znormalizowane (854x480, 24 kl/s, bez dźwięku) użyte do złożenia `SCENA1_wideo_audio_v17.mp4`:
c1 = S1-K01 (9 s), c2 = K02 (6), c3 = K03 (4), c4 = K04 (20), c5 = K05 (22), c6 = K06 (5,5), c78 = S1-K0708 (10).
Złożenie (z katalogu repozytorium):
`ffmpeg -f concat -safe 0 -i media/scena1/montaz_v17/lista_concat_v17.txt -i media/scena1/SCENA1_audio_pod_wideo_v6.mp3 -t 76.5 -c:v libx264 -crf 23 -pix_fmt yuv420p -c:a aac -b:a 160k media/scena1/SCENA1_wideo_audio_v17.mp4`
