#!/usr/bin/env python3
"""Seedream 5.5 (edycja / generowanie): gen_obraz.py WYJSCIE.jpg ROZMIAR PLIK_PROMPTU [OBRAZ1 OBRAZ2 ...]
Klucz z ARK_API_KEY (proxy). Koszt ok. 0,035 USD za obraz."""
import sys, os, json
sys.path.insert(0, '/home/user/Zero/narzedzia/zero_gen')
import seedream_client as sd, seedance_client as sc
out, size, pf, imgs = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
P = open(pf).read().strip()
urls = []
for p in imgs:
    data = open(p, 'rb').read()
    if not sd.is_jpeg(data):
        import subprocess, tempfile
        t = tempfile.mktemp(suffix='.jpg'); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', p, '-q:v', '2', t], check=True)
        data = open(t, 'rb').read()
    urls.append(sd.data_url_jpeg(data))
body = sd.build_request(sd.DEFAULT_SEEDREAM_MODEL, P, size, urls)
c = sd.SeedreamClient(os.environ.get('ARK_BASE_URL', sc.DEFAULT_ARK_BASE_URL), os.environ['ARK_API_KEY'], model=sd.DEFAULT_SEEDREAM_MODEL)
raw, usage = c.generate(body)
open(out, 'wb').write(raw)
json.dump({'prompt': P, 'size': size, 'inputs': imgs, 'usage': usage}, open(out.rsplit('.', 1)[0] + '.meta.json', 'w'), ensure_ascii=False, indent=1)
print(out, json.dumps(usage))
