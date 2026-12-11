#!/usr/bin/env python3
"""Pomiar montazu sc. 9 v3 (0 USD): obraz=audio, LUFS/TP/volumedetect, szwy (roznica klatek na ciecach vs mediana), kolejnosc ujec,
sprawdzenie ladowania telefonu UJ13-09 i nakladek. Uzycie: python3 -I pomiar_sc9_v1.py [plik.mp4] [plik.json]"""
import json, os, re, subprocess, sys, cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__))
VID = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, 'E01_SCENA09_v3_z_dzwiekiem.mp4')
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(H, 'pomiar_sc9_v3.json')
spec = json.load(open(os.path.join(H, '../spec_sc9_flash480.json'), encoding='utf-8'))
run = lambda c: subprocess.run(c, capture_output=True, text=True)
R = {}
pr = lambda s, e: float(run(['ffprobe', '-v', 'error', '-select_streams', s, '-show_entries', e, '-of', 'csv=p=0', VID]).stdout.split()[0])
cap = cv2.VideoCapture(VID); g = []
while True:
    ok, f = cap.read()
    if not ok: break
    g.append(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).astype(np.float32))
d = np.array([np.abs(g[i] - g[i - 1]).mean() for i in range(1, len(g))])
R['dlugosc'] = dict(klatek=len(g), obraz_s=pr('v:0', 'stream=duration'), audio_s=pr('a:0', 'stream=duration'), kl_os=round(sum(c['montaz_karta']['out_s'] - c['montaz_karta']['in_s'] for c in spec['clips']) * 24))
R['dlugosc']['roznica_obraz_audio_s'] = round(R['dlugosc']['obraz_s'] - R['dlugosc']['audio_s'], 4)
r = run(['ffmpeg', '-nostats', '-i', VID, '-af', 'ebur128=peak=true,volumedetect', '-f', 'null', '-']).stderr
lu = re.findall(r'I:\s+(-?[\d.inf]+) LUFS', r); tp = re.findall(r'Peak:\s+(-?[\d.inf]+) dBFS', r); mx = re.findall(r'max_volume: (-?[\d.]+) dB', r)
R['poziomy'] = dict(calosc_LUFS=lu[-1], TP_dBFS=tp[-1], max_volume_dB=mx[-1], mowa_LUFS='brak mowy (0 kwestii)', uwaga='v3: tlo + foley (8 efektow), bez muzyki i bez mowy; efekty i obwiednie w E01_SCENA09_dzwiek_v3.json')
cuts = []; t = 0
for c in spec['clips']:
    t += round((c['montaz_karta']['out_s'] - c['montaz_karta']['in_s']) * 24); cuts.append((c['id'], t))
sz = []
for i, (cid, k) in enumerate(cuts[:-1]):
    med = float(np.median(d[max(0, k - 30):k + 30])); sz.append(dict(po=cid, klatka=k, czas_s=round(k / 24, 3), roznica=round(float(d[k - 1]), 2), mediana=round(med, 2)))
R['szwy'] = sz
R['kolejnosc_ujec'] = [c['id'] for c in spec['clips']] == [f'UJ13-{i:02d}' for i in range(1, 13)]
# ladowanie telefonu UJ13-09 (start 36 s): ostatnia klatka z duzym ruchem >2 w oknie 40-43 s
a = 36 * 24; dd = d[a + 24 * 3:a + 24 * 7 - 3]; idx = [i for i, v in enumerate(dd) if v > 2.0]
R['UJ13-09_ruch_do_s_klipu'] = round((24 * 3 + idx[-1]) / 24, 2) if idx else None
R['UJ13-09_pierwsze_6_kl_stopklatka'] = bool(max(d[a:a + 6]) < 0.5)
b = 24 * 24  # UJ13-06 start 24 s: klatki zamrozone od 2,4 s klipu (58 kl.)
R['UJ13-06_stopklatka_od_s_klipu'] = round(min([i for i in range(58, 71) if max(d[b + 58:b + 71]) < 0.5] or [0]) / 24, 2)
R['UJ13-06_ostatnie_klatki_stopklatka'] = bool(max(d[b + 58:b + 71]) < 0.5)
json.dump(R, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps(R, ensure_ascii=False, indent=1))
