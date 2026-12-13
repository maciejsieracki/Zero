from pathlib import Path
import tempfile,hashlib,subprocess as sp,os,json,numpy as np
os.chdir(Path(__file__).parent)
def sha(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()
def ff(*args):sp.run(['ffmpeg','-n','-v','error',*args],check=True)
def stream(f,st):return sp.check_output(['ffmpeg','-v','error','-i',f,'-map',st,'-c','copy','-f','hash','-']).decode().strip()
def hashes(f):return [r.split(',')[-1].strip() for r in sp.check_output(['ffmpeg','-v','error','-i',f,'-an','-f','framemd5','-']).decode().splitlines() if not r.startswith('#')]
v='v14-preview.mp4';target='v15-preview.mp4';cut='v15-cut.mp4'
assert sha(v)=='88da32d9dc0b5de580bc8fec96fa3695e34a15a2f042f6026c6cca0df78c939b'
W,H=854,480
z=sp.check_output(['ffmpeg','-v','error','-ss','113.25','-i',v,'-frames:v','96','-f','rawvideo','-pix_fmt','yuv420p','-'])
src=np.frombuffer(z,np.uint8).reshape((96,-1))
out=src.copy()
def smooth(x):
 x=np.clip(x,0,1)
 return x*x*(3-2*x)
y,x=np.mgrid[0:H,0:W]
right=216+52*smooth((239-y)/38)
left=84+30*smooth((261-y)/50)
mask=smooth((x-left+11)/18)*smooth((right-x)/7)*smooth((y-112)/27)
uv=mask.reshape(H//2,2,W//2,2).mean((1,3))
weight=np.concatenate((mask.ravel(),uv.ravel(),uv.ravel())).astype('float32')
idx=np.where(weight>0)[0];weight=weight[idx]
# Stable pre-growth arm motion in reverse, eased; steam and running child stay forward.
for n in range(42,96):
 t=41*(95-n)/54
 k=int(t);r=t-k
 mix=src[k,idx]*(1-r)+src[k+1,idx]*r
 out[n,idx]=np.rint(src[n,idx]*(1-weight)+mix*weight).astype('uint8')
assert (out[:42]==src[:42]).all()
assert (out[:, :H*W].reshape(96,H,W)[:,239:,216:]==src[:,:H*W].reshape(96,H,W)[:,239:,216:]).all()
with tempfile.TemporaryDirectory(dir='.') as tmp:
 t=Path(tmp)
 ff('-i',v,'-frames:v','2718','-an','-c:v','copy',str(t/'a.mp4'))
 ff('-ss','117.25','-i',v,'-an','-c:v','copy',str(t/'c.mp4'))
 sp.run(['ffmpeg','-n','-v','error','-f','rawvideo','-s','854x480','-pix_fmt','yuv420p','-r','24','-i','-','-vf','setsar=1','-c:v','libx264','-preset','veryfast','-crf','11','-video_track_timescale','12288',str(t/'b.mp4')],input=out.tobytes(),check=True)
 (t/'list').write_text("file a.mp4\nfile b.mp4\nfile c.mp4\n")
 ff('-f','concat','-safe','1','-i',str(t/'list'),'-i',v,'-map','0:v:0','-map','1:a:0','-c','copy','-movflags','+faststart',target)
ff('-ss','111','-i',target,'-t','9','-c:v','libx264','-crf','15','-preset','veryfast','-c:a','aac','-b:a','192k','-movflags','+faststart',cut)
for f in [target,cut]:print(f,sha(f),flush=True)
assert stream(v,'0:a:0')==stream(target,'0:a:0')
a=hashes(v);b=hashes(target)
print('total',len(a),len(b),'diff count',sum(u!=w for u,w in zip(a,b)),flush=True)
assert len(a)==len(b)==3516 and a[:2718]==b[:2718] and a[2814:]==b[2814:]
assert len(hashes(cut))==216
print('verified unchanged audio and all other frames')

