#!/usr/bin/env python3
"""ECHO-194: pomiar poczatku obrotu glowy prezenterki w klipie UJ6-04 (UJ6-04_v1.mp4, 24 kl/s, 854x480). Bez kosztu.
Twarz: ROI x 490-550, y 155-220 (wyznaczone na klatkach z siatka). Dla kazdej klatki: srednia bezwzgledna roznica do poprzedniej
klatki (ruch) i przesuniecie poziome twarzy wzgledem klatki 0 (korelacja fazowa, px; dodatnie = obrot ku kamerze, w lewo postaci).
Reka/kartka: ROI x 250-550, y 250-400 (ruch). Poczatek obrotu = pierwsza klatka k z ruchem twarzy > 1,0, od ktorej przesuniecie twarzy az do
konca obrotu (maksimum przesuniecia) pozostaje wieksze niz w klatce k-1 (twarz nie wraca do polozenia spoczynkowego). Koniec odlozenia kartki = ostatnia klatka z ruchem reki > 1,0
przed poczatkiem obrotu. Wynik: media/wstawkaT10/montaz/T10_UJ604_pomiar_obrotu.json"""
import json, subprocess
import numpy as np
x = np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', 'media/wstawkaT10/wideo/UJ6-04_v1.mp4', '-vf', 'format=gray',
                                           '-f', 'rawvideo', '-']), np.uint8).reshape(-1, 480, 854).astype(float)
f = x[:, 155:220, 490:550]; hand = x[:, 250:400, 250:550]
dz = np.concatenate([[0], np.abs(np.diff(f, axis=0)).mean((1, 2))]); dr = np.concatenate([[0], np.abs(np.diff(hand, axis=0)).mean((1, 2))])
def shift(a, b):
    A = np.fft.fft2(a - a.mean()); B = np.fft.fft2(b - b.mean()); R = A * np.conj(B); R /= np.abs(R) + 1e-9
    c = np.abs(np.fft.ifft2(R)); i = np.unravel_index(np.argmax(c), c.shape)
    return int(i[1] if i[1] < c.shape[1] / 2 else i[1] - c.shape[1])
sx = np.array([shift(f[i], f[0]) for i in range(len(f))])
end_turn = int(np.argmax(sx[:100]))
# pierwsza klatka k z ruchem twarzy > 1,0, po ktorej twarz juz nigdy (do konca obrotu) nie wraca do polozenia sprzed k
k = next(k for k in range(1, end_turn + 1) if dz[k] > 1.0 and all(sx[j] > sx[k - 1] for j in range(k, end_turn + 1)))
put = max(i for i in range(k) if dr[i] > 1.0 and i < k)
rows = [dict(klatka=i, t_s=round(i / 24, 3), ruch_twarzy=round(float(dz[i]), 2), przesuniecie_twarzy_px=int(sx[i]), ruch_reki=round(float(dr[i]), 2))
        for i in range(max(0, k - 8), min(len(f), k + 8))]
out = dict(opis=__doc__.split('\n')[0], poczatek_obrotu_klatka=k, poczatek_obrotu_s=round(k / 24, 3), koniec_obrotu_klatka=end_turn,
           ostatnia_klatka_ruchu_reki_przed_obrotem=put, odlozenie_przed_obrotem=bool(put < k), klatki_wokol=rows)
for r in rows: print(r)
print({kk: v for kk, v in out.items() if kk != 'klatki_wokol'})
json.dump(out, open('media/wstawkaT10/montaz/T10_UJ604_pomiar_obrotu.json', 'w'), ensure_ascii=False, indent=1)
