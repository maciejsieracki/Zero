from pathlib import Path
import tempfile,hashlib,subprocess as sp,os,json,numpy as np
os.chdir(Path(__file__).parent)
def sha(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()
def ff(*args):sp.run(['ffmpeg','-n','-v','error',*args],check=True)
def stream(f,st):return sp.check_output(['ffmpeg','-v','error','-i',f,'-map',st,'-c','copy','-f','hash','-']).decode().strip()
def hashes(f):return [r.split(',')[-1].strip() for r in sp.check_output(['ffmpeg','-v','error','-i',f,'-an','-f','framemd5','-']).decode().splitlines() if not r.startswith('#')]
v='v18-preview.mp4';target='v19-preview.mp4';cut='v19-cut.mp4'
assert sha(v)=='f4398547870af078884c4a957f6b3c1eca59c85bc6a2c9794c3c06a318eac140'
from PIL import Image
import struct
def isolate(t):
 ff('-i',v,'-frames:v','2086','-an','-c:v','copy',str(t/'a.mp4'))
 ff('-ss','90.625','-i',v,'-an','-c:v','copy',str(t/'c.mp4'))
 pic=Image.open('UJ8-18-candidate/solo.png').convert('RGB')
 w,h=pic.size
 with sp.Popen('ffmpeg -n -v error -f rawvideo -s 854x480 -pix_fmt rgb24 -r 24 -i - -vf setsar=1,format=yuv420p -c:v libx264 -preset veryfast -crf 11 -video_track_timescale 12288'.split()+[str(t/'b.mp4')],stdin=sp.PIPE) as p:
  for i in range(89):
   x=i/88; d=.057*x*x*(3-2*x)
   p.stdin.write(pic.resize((854,480),Image.Resampling.LANCZOS,box=(w*.68*d,h*.36*d,w*(1-.32*d),h*(1-.64*d))).tobytes())
 assert p.returncode==0
 (t/'list').write_text("file a.mp4\nfile b.mp4\nfile c.mp4\n")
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
with tempfile.TemporaryDirectory(dir='.') as tmp:
 t=Path(tmp)
 isolate(t)
 x=read(v).copy()
 assert sp.check_output('git hash-object ef19-verified.flac'.split()).decode().strip()=='f7c455cfb0fb49f423c233126605e5d0884fd0ff'
 ef=np.frombuffer(sp.check_output('ffmpeg -v error -i ef19-verified.flac -f f32le -ac 1 -'.split()),'<f4')
 from scipy.signal import correlate
 start,end=round(89.45*48000)-62000,round(90.9*48000)-62000
 door=ef[start+62000:end+62000].copy()
 ix=np.flatnonzero(abs(door)>1e-4)
 print('door nonzero', (start+ix[[0,-1]])/48000)
 corr=correlate(x[start-2400:end+2400,0],door,mode='valid')/np.dot(door,door)
 print('lag and gain',np.argmax(corr)-2400,corr.max())
 assert np.argmax(corr)==2400 and .9<corr.max()<1.1
 door[:240]*=np.linspace(0,1,240);door[-480:]*=np.linspace(1,0,480)
 x[start:end]-=door[:,None]
 a=int(87.60*48000); handle=ef[a:a+48000].copy()
 handle[-960:]*=np.linspace(1,0,960)
 k=2086*2000
 handle=handle[k+62000-(a+26400):].copy()
 handle[:144]*=np.linspace(0,1,144)
 corr=correlate(x[k-2400:k+len(handle)+2400,0],handle,mode='valid')/np.dot(handle,handle)
 print('handle lag/gain',np.argmax(corr)-2400,corr.max())
 assert np.argmax(corr)==2400 and .85<corr.max()<1.15
 x[k:k+len(handle)]-=handle[:,None]
 patch(t,x,k/48000,end/48000)

 ff('-f','concat','-safe','1','-i',str(t/'list'),'-i',str(t/'fixed.m4a'),'-map','0:v:0','-map','1:a:0','-c','copy','-movflags','+faststart',target)
ff('-ss','82','-i',target,'-t','19','-c:v','libx264','-crf','15','-preset','veryfast','-c:a','aac','-b:a','224k','-movflags','+faststart',cut)
for f in [target,cut]:print(f,sha(f),flush=True)
a=hashes(v);b=hashes(target)
assert len(a)==len(b)==3516 and a[:2086]==b[:2086] and a[2175:]==b[2175:]
assert len(hashes(cut))==456
x=read(v);y=read(target);assert x.shape==y.shape
print('audio changes',np.flatnonzero((x!=y).any(1))[[0,-1]]/48000)

