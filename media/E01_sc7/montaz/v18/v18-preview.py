from pathlib import Path
import tempfile,hashlib,subprocess as sp,os,json,numpy as np
os.chdir(Path(__file__).parent)
def sha(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()
def ff(*args):sp.run(['ffmpeg','-n','-v','error',*args],check=True)
def stream(f,st):return sp.check_output(['ffmpeg','-v','error','-i',f,'-map',st,'-c','copy','-f','hash','-']).decode().strip()
def hashes(f):return [r.split(',')[-1].strip() for r in sp.check_output(['ffmpeg','-v','error','-i',f,'-an','-f','framemd5','-']).decode().splitlines() if not r.startswith('#')]
v='v17-preview.mp4';target='v18-preview.mp4';cut='v18-cut.mp4'
assert sha(v)=='612ca45869440e71c9f5b09da2df459f737872b7b331a14a9325f54debb5c372'
from PIL import Image
W,H=854,480
def frames(start,n):
 z=sp.check_output(['ffmpeg','-v','error','-ss',str(start),'-i',v,'-frames:v',str(n),'-f','rawvideo','-pix_fmt','yuv420p','-'])
 return np.frombuffer(z,np.uint8).reshape((n,-1))
def smooth(x):
 x=np.clip(x,0,1)
 return x*x*(3-2*x)
def plane(data,q):
 return data[:W*H].reshape(H,W) if q==0 else data[W*H+(q-1)*W*H//4:W*H+q*W*H//4].reshape(H//2,W//2)

import io,base64,sys
seed="seed16/UJ8-16.mp4"
assert sha(seed)==json.loads(Path("seed16/16.json").read_text())["sha256"]=="af3add2a2d1580e2182b309f52b3b2fd9a2c41588bdde479fa3b95b4cf00862c"
r=sp.check_output(['ffmpeg','-v','error','-i',seed,'-f','rawvideo','-pix_fmt','yuv420p','-'])
src=np.frombuffer(r,np.uint8).reshape((-1,W*H*3//2))

assert sha("seed16/START.png")=="5ab0f332d0dbd42e8954b7025778a49ae56b2a782b4745a6ff19dabf9b052741"
assert len(src)==169
# Keep the head turn natural, compress the two silent holds and fit the mouth.
# v17 RMS speech windows [31,51) and [64,108), measured on untouched AAC at 24 fps.
out=np.empty_like(src[:168])
for i in range(168):
 t=np.interp(i,[0,20,30,31,50,51,63,64,107,108,117,129,167],[0,20,42,43,60,61,91,92,131,132,137,147,168])
 j=int(t);r=t-j
 out[i]=src[j] if r==0 else np.rint(src[j].astype('float32')*(1-r)+src[j+1].astype('float32')*r).astype('uint8')
with tempfile.TemporaryDirectory(dir='.') as tmp:
 t=Path(tmp)
 ff('-i',v,'-frames:v','1776','-an','-c:v','copy',str(t/'a.mp4'))
 ff('-ss','81','-i',v,'-an','-c:v','copy',str(t/'c.mp4'))
 sp.run(['ffmpeg','-n','-v','error','-f','rawvideo','-s','854x480','-pix_fmt','yuv420p','-r','24','-i','-','-vf','setsar=1','-c:v','libx264','-preset','veryfast','-crf','11','-video_track_timescale','12288',str(t/'b.mp4')],input=out.tobytes(),check=True)
 (t/'list').write_text("file a.mp4\nfile b.mp4\nfile c.mp4\n")
 ff('-f','concat','-safe','1','-i',str(t/'list'),'-i',v,'-map','0:v:0','-map','1:a:0','-c','copy','-movflags','+faststart',target)
ff('-ss','70','-i',target,'-t','14','-c:v','libx264','-crf','15','-preset','veryfast','-c:a','aac','-b:a','192k','-movflags','+faststart',cut)
for f in [target,cut]:print(f,sha(f),flush=True)
assert stream(v,'0:a:0')==stream(target,'0:a:0')
a=hashes(v);b=hashes(target)
print('total',len(a),len(b),'diff count',sum(u!=w for u,w in zip(a,b)),flush=True)
assert len(a)==len(b)==3516 and a[:1776]==b[:1776] and a[1944:]==b[1944:]
assert len(hashes(cut))==336
print('verified unchanged audio and all other frames')



