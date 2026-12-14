from pathlib import Path
import tempfile,hashlib,subprocess as sp,os,json,numpy as np
os.chdir(Path(__file__).parent)
def sha(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()
def ff(*args):sp.run(['ffmpeg','-n','-v','error',*args],check=True)
def stream(f,st):return sp.check_output(['ffmpeg','-v','error','-i',f,'-map',st,'-c','copy','-f','hash','-']).decode().strip()
def hashes(f):return [r.split(',')[-1].strip() for r in sp.check_output(['ffmpeg','-v','error','-i',f,'-an','-f','framemd5','-']).decode().splitlines() if not r.startswith('#')]
v='v20-preview.mp4';target='v21b-preview.mp4';cut='v21b-cut.mp4'
assert sha(v)=='568aa5f62a3c09eaa813cdab4a24801bea2bea7f94bd2269eed3e28427e86a8c'
import struct
def read(f):return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(f),'-ac','2','-ar','48000','-f','f32le','-']),'<f4').reshape(-1,2)
def patch(t,x,start,end):
 orig=t/'orig.m4a';edit=t/'edit.m4a'
 ff('-i',v,'-vn','-c:a','copy',str(orig))
 n=int(start*48000)//1024-2;m=int(end*48000)//1024+3
 sp.run('ffmpeg -v error -f f32le -ar 48000 -ac 2 -i - -c:a aac -b:a 256k'.split()+[str(edit)],input=x[(n-20)*1024:(m+20)*1024].astype('<f4').tobytes(),check=True)
 def packets(f):
  b=bytearray(f.read_bytes()); o=b.index(b'stsz')+12; N=struct.unpack_from('>I',b,o)[0]; sizes=np.frombuffer(b,dtype='>u4',offset=o+4,count=N).copy()
  idx=b.index(b'mdat'); offset=idx+4
  assert b.index(b'moov')>offset and b.index(b'stco')>offset 
  assert sizes.sum()+8==struct.unpack_from('>I',b,idx-4)[0]
  return b,o+4,sizes,idx
 b,o,s,idx=packets(orig); y,_,z,j=packets(edit)
 i1=idx+4+int(s[:n+1].sum());i2=i1+int(s[n+1:m+1].sum())
 j1=j+4+int(z[:21].sum());j2=j1+int(z[21:21+m-n].sum())
 co=b.index(b'stco')+8; count=struct.unpack_from('>I',b,co)[0]
 offsets=np.frombuffer(b,dtype='>u4',offset=co+4,count=count).copy()
 starts=np.r_[0,s.astype('int64').cumsum()]+idx+4
 slots=np.searchsorted(starts,offsets)
 assert (starts[slots]==offsets).all()
 s[n+1:m+1]=z[21:21+m-n]
 b[co+4:co+4+4*count]=(np.r_[0,s.astype('int64').cumsum()][slots]+idx+4).astype('>u4').tobytes()
 b[o:o+4*len(s)]=s.tobytes()
 struct.pack_into('>I',b,idx-4,int(s.sum())+8)
 b[i1:i2]=y[j1:j2]
 (t/'fixed.m4a').write_bytes(b)
from scipy.signal import butter,sosfilt,correlate
import re
def speech(file,tempo):
 raw=sp.check_output(['ffmpeg','-v','error','-i',file,'-ac','1','-ar','48000','-af','aresample=48000'+tempo,'-f','f32le','-'])
 return sosfilt(butter(2,70,'high',fs=48000,output='sos'),np.frombuffer(raw,'<f4'))
def loud(y):
 p=sp.run('ffmpeg -nostats -f f32le -ar 48000 -ac 1 -i - -af ebur128=peak=true -f null -'.split(),input=np.pad(y,(24000,24000)).astype('<f4').tobytes(),capture_output=True,check=True)
 return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',p.stderr.decode())[-1])
SR=48000
f=speech('Aga-laugh.mp3','').astype(np.float32)
old=f[:int(2.8*SR)].copy();old[:240]*=np.linspace(0,1,240);old[-14400:]*=np.linspace(1,0,14400)
g_new=-30-loud(old)+6-3.01
L1=f[72000:168000].copy();L2=f[:48000].copy()
L1[:240]*=np.linspace(0,1,240);L2[-960:]*=np.linspace(1,0,960)
xf=4800;w=np.linspace(0,1,xf)
sm=np.concatenate([L1[:-xf],L1[-xf:]*np.cos(w*np.pi/2)+L2[:xf]*np.sin(w*np.pi/2),L2[xf:]])*10**(g_new/20)
i0=round((133/24+132.7917)*SR)-62000
x=read('v20-preview.mp4').copy()
c=correlate(x[i0-4800:i0+len(sm)+4800,0],sm,mode='valid')/np.dot(sm,sm)
print('lag, gain, LUFS, start',c.argmax()-4800,c.max(),loud(sm),i0/SR)

assert c.argmax()==4800 and .99<c.max()<1.01
x[i0:i0+len(sm)]-=sm[:,None]
print('residual ratio',np.dot(x[i0:i0+len(sm),0],sm)/np.dot(sm,sm))
from scipy.signal import stft,istft
from scipy.ndimage import median_filter
def fragment(a,b,semi,tempo,breathy=0):
 u=f[round(a*SR):round(b*SR)].copy()
 if breathy:
  _,_,z=stft(u,fs=SR,nperseg=1536,noverlap=1344)
  mag=np.abs(z)
  z*=np.minimum(1,median_filter(mag,(19,3))/(mag+1e-10))**breathy
  u=istft(z,fs=SR,nperseg=1536,noverlap=1344)[1]
 y=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-ar','48000','-ac','1','-f','f32le','-i','-','-af',f'rubberband=pitch={2**(-semi/12)}:tempo={tempo}:pitchq=quality,lowpass=f=8500','-f','f32le','-'],input=u.astype('<f4').tobytes()),'<f4').copy()
 y[:1440]*=np.linspace(0,1,1440)
 n=min(len(y)//2,round(SR*(.13 if breathy else .082)));y[-n:]*=np.linspace(1,0,n)
 return y
for variant in ['B']:
 A=variant=='A'
 y=x.copy();fx=np.zeros_like(sm)
 def put(t,part,db):
  a=round(t*SR)-i0
  fx[a:a+len(part)]+=part*10**((db-loud(part))/20)
  print(variant,t,t+len(part)/SR,db)
 put(137.99 if A else 137.80,fragment(1.49,2.01,2.6 if A else 3,1.08 if A else .98,.68),-37 if A else -36)
 put(138.46 if A else 138.32,fragment(2.03 if A else .463,2.416 if A else .88,2.5 if A else 2,.66 if A else .74),-28.0 if A else -29)
 put(138.91 if A else 138.72,fragment(1.62,2,2.8,.74,2),-43)
 print('LUFS',loud(fx))
 y[i0:i0+len(fx)]+=fx[:,None]
 stem='v21r' if A else 'v21r-B'
 with tempfile.TemporaryDirectory(dir='.') as tmp:
  t=Path(tmp)
  patch(t,y,i0/SR,(i0+len(sm))/SR)
  if not A:
   ff('-i',v,'-i',str(t/'fixed.m4a'),'-map','0:v:0','-map','1:a:0','-c','copy','-movflags','+faststart',target)
   ff('-ss','133','-i',target,'-t','11','-c:v','libx264','-crf','15','-preset','veryfast','-c:a','aac','-b:a','224k','-movflags','+faststart',cut)
   assert stream(v,'0:v:0')==stream(target,'0:v:0')
   assert len(hashes(cut))==264
   for filename in [target,cut]:print(filename,sha(filename))
  audio=str(t/'check.m4a')
  ff('-ss','133','-i',str(t/'fixed.m4a'),'-t','11','-c:a','copy',audio)
  assert sha(audio)=='8269234cf03eae29c34979f230871a57260b764c4da0d7927bb7ab877fa4a11c';print('B verified')
  actual=read(t/'fixed.m4a')
  print('audio changes',np.flatnonzero((actual!=read(v)).any(1))[[0,-1]]/48000)

