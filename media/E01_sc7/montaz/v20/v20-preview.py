from pathlib import Path
import tempfile,hashlib,subprocess as sp,os,json,numpy as np
os.chdir(Path(__file__).parent)
def sha(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()
def ff(*args):sp.run(['ffmpeg','-n','-v','error',*args],check=True)
def stream(f,st):return sp.check_output(['ffmpeg','-v','error','-i',f,'-map',st,'-c','copy','-f','hash','-']).decode().strip()
def hashes(f):return [r.split(',')[-1].strip() for r in sp.check_output(['ffmpeg','-v','error','-i',f,'-an','-f','framemd5','-']).decode().splitlines() if not r.startswith('#')]
v='v19-preview.mp4';target='v20-preview.mp4';cut='v20-cut.mp4'
assert sha(v)=='488a6956bf530261146fa8697b4bf4fa8a66122048dbd9c1e551cc8fa0e31fbb'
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
with tempfile.TemporaryDirectory(dir='.') as tmp:
 t=Path(tmp);x=read(v).copy()
 # Only phase B, +460 ms after source phase A offset. Align high-passed voice to AAC.
 old=speech('E01-P2-014.mp3','')[round(1.44*48000):]*10**(2/20)
 old[:960]*=np.linspace(0,1,960);old[-960:]*=np.linspace(1,0,960)
 k=round(109.62*48000)
 q=x[k:k+len(old),0].copy()
 corr=correlate(x[k-2400:k+len(old)+2400,0],old,mode='valid')/np.dot(old,old)
 print('lag and gain',np.argmax(corr)-2400,corr.max())
 assert np.argmax(corr)==2400 and .98<corr.max()<1.02
 x[k:k+len(old)]-=old[:,None]
 print('voice projection, residual',np.dot(old,x[k:k+len(old),0])/np.dot(old,old))
 new=speech('E01-P2-014B_v1.mp3',',atempo=1.08')
 new[:960]*=np.linspace(0,1,960);new[-960:]*=np.linspace(1,0,960)
 j=round(109.55*48000)
 new*=10**((loud(old)-loud(new))/20)
 print('LUFS old/new',loud(old),loud(new),'new speech range',(j+np.flatnonzero(abs(new)>.025)[[0,-1]])/48000)
 x[j:j+len(new)]+=new[:,None]
 print('peak',abs(x[j:j+len(new)]).max())
 assert abs(x[j:j+len(new)]).max()<.94
 patch(t,x,j/48000,(j+len(new))/48000)
 ff('-i',v,'-i',str(t/'fixed.m4a'),'-map','0:v:0','-map','1:a:0','-c','copy','-movflags','+faststart',target)
ff('-ss','103','-i',target,'-t','11','-c:v','libx264','-crf','15','-preset','veryfast','-c:a','aac','-b:a','224k','-movflags','+faststart',cut)
for f in [target,cut]:print(f,sha(f),flush=True)
assert stream(v,'0:v:0')==stream(target,'0:v:0')
assert len(hashes(cut))==264
x=read(v);y=read(target);assert x.shape==y.shape
print('audio changes',np.flatnonzero((x!=y).any(1))[[0,-1]]/48000)

