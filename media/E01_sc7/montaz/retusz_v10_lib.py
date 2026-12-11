"""Wspolne funkcje retuszy sceny 7 v10 (0 USD, lokalnie): odczyt/zapis klatek, meta, podglady przed/po."""
import hashlib, json, os, subprocess
import numpy as np
W, H = 854, 480
PODGLAD = 'media/E01_sc7/podglad_v10'
def read(path):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-vf', 'scale=854:480', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.uint8).reshape(-1, H, W, 3)
def write(frames, path, crf=14):
    if os.path.exists(path): raise SystemExit(f'{path} istnieje - nie nadpisuje')
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '24', '-i', '-',
                          '-c:v', 'libx264', '-crf', str(crf), '-preset', 'slow', '-pix_fmt', 'yuv420p', '-an', '-movflags', '+faststart', path], stdin=subprocess.PIPE)
    p.communicate(np.ascontiguousarray(frames).tobytes())
    if p.returncode: raise SystemExit('ffmpeg blad')
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def meta(out, src, sid, opis, skrypt, extra=None):
    d = dict(id=os.path.basename(out)[:-4], poprawka=sid, typ='retusz lokalny (0 USD, bez generacji)', opis=opis, zrodlo=src, zrodlo_sha256=sha(src),
             wynik=os.path.basename(out), wynik_sha256=sha(out), koszt_USD=0, audio=False, skrypt=skrypt,
             uwaga='niezatwierdzone do czasu niezaleznego EVAL i FC (ECHO-314)')
    if extra: d.update(extra)
    json.dump(d, open(out[:-4] + '.meta.json', 'w'), indent=1, ensure_ascii=False)
def prepost(sid, a, b, idx, tag):
    """podglad: kolumna przed | kolumna po dla wybranych klatek (polowa rozdzielczosci)"""
    from PIL import Image
    os.makedirs(PODGLAD, exist_ok=True)
    rows = [np.concatenate([a[min(i, len(a) - 1)][::2, ::2], b[min(i, len(b) - 1)][::2, ::2]], 1) for i in idx]
    Image.fromarray(np.concatenate(rows, 0)).save(f'{PODGLAD}/{sid}_{tag}_przed_po.png')
