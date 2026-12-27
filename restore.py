"""Reconstruct project files safely. Python 3.9+ and zstd."""
import hashlib,sys,subprocess,tarfile,json
from pathlib import Path
src=Path(__file__).resolve().parent
dst=Path(sys.argv[1]).resolve()
def verify(b,sha):
 if hashlib.sha256(b).hexdigest()!=sha: raise ValueError(sha)
for row in (src/'SHA256SUMS').read_text().splitlines():
 sha,name=row.split('  ',1)
 verify((src/name).read_bytes(),sha)
items=json.loads((src/'manifest.json').read_text())
todo={}
for name,meta in items.items():
 target=dst/name
 if not target.resolve().is_relative_to(dst) or target.is_symlink(): raise ValueError(name)
 if target.exists():
  verify(target.read_bytes(),meta['sha256'])
 todo.setdefault(meta['sha256'],[]).append((target,meta['mode']))
def save(key,b):
 verify(b,key)
 for target,mode in todo.pop(key):
  target.parent.mkdir(parents=True,exist_ok=True)
  if target.exists(): continue
  with target.open('xb') as f:f.write(b)
  target.chmod(mode&0o777)
for name,meta in items.items():
 key=meta['sha256']
 if 'control' in meta and key in todo:save(key,meta['control'].encode())
 if 'blob' in meta and key in todo:save(key,(src/'existing'/meta['blob']).read_bytes())
 if name.startswith('ZERO-HANDOFF/') and key in todo:save(key,(src/name).read_bytes())
with subprocess.Popen(['cat',*sorted((src/'parts').glob('zero.zst.*'))],stdout=subprocess.PIPE) as feed:
 with subprocess.Popen(['zstd','-dc'],stdin=feed.stdout,stdout=subprocess.PIPE) as p:
  feed.stdout.close()
  with tarfile.open(fileobj=p.stdout,mode='r|') as t:
   for item in t:
    if not item.isfile():raise ValueError(item.name)
    save(item.name,t.extractfile(item).read())
  p.stdout.read()
  if p.wait() or feed.wait():raise ValueError('zstd')
if todo:raise ValueError(len(todo))
for name,meta in items.items():verify((dst/name).read_bytes(),meta['sha256'])
print('SHA256 OK',len(items))
