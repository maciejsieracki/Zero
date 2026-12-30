import os,json,base64,hashlib,time,http.client,urllib.request,re
from pathlib import Path
plan=json.loads(Path('plan.json').read_text())
if not __debug__: raise SystemExit('BLOCK optimization')
assert plan['model']=='dreamina-seedance-2-5-flash-261115' and plan['resolution']=='480p'
if plan.get('maxUSD')!=2.32 or plan['estimateUSD']>2.32:raise SystemExit('BLOCK budget')
durations={'SC15A-C': 29}
if plan.get('id') not in durations or plan.get('duration')!=durations[plan['id']]: raise SystemExit('BLOCK shot/duration')
if [f['role'] for f in plan['frames']] != ['reference_image']*9: raise SystemExit('BLOCK frame roles')
assert plan['generate_audio'] is True
content=[dict(type='text',text=plan['prompt'])]
for frame in plan['frames']:
 data=Path(Path(frame['file']).name).read_bytes()
 assert hashlib.sha256(data).hexdigest()==frame['sha256']
 content.append(dict(type='image_url',role=frame['role'],image_url=dict(url=('data:image/jpeg;base64,' if frame['file'].endswith('.jpg') else 'data:image/png;base64,')+base64.b64encode(data).decode())))
audio=plan['audio']
assert audio['role']=='reference_audio'
data=Path(audio['file']).read_bytes()
assert hashlib.sha256(data).hexdigest()==audio['sha256']
content.append(dict(type='audio_url',role='reference_audio',audio_url=dict(url='data:audio/wav;base64,'+base64.b64encode(data).decode())))
if not os.environ.get('BYTEPLUS'):raise SystemExit('BLOCK missing BYTEPLUS')
api='/api/v3/contents/generations/tasks'
def request(path,body=None):
 conn=http.client.HTTPSConnection('ark.ap-southeast.bytepluses.com',timeout=480 if body else 120)
 conn.request('POST' if body else 'GET',path,json.dumps(body) if body else None,{'Authorization':'Bearer '+os.environ['BYTEPLUS'],'Content-Type':'application/json'})
 r=conn.getresponse();j=json.loads(r.read())
 if r.status not in (200,201,202):raise SystemExit('HTTP '+str(r.status)+' '+str(j.get('error',{}).get('code',''))[:75])
 return j
recent=request(api+'?page_size=500&page_num=1')
assert len(recent['items'])==recent['total'], 'HOLD incomplete list'
assert not any(item['model']==plan['model'] and item.get('duration')==29 and int(item['created_at'])>=1798654518 for item in recent['items']), 'HOLD possible duplicate'
print('Preflight: no earlier 29 second match',flush=True)
tid=request(api,dict(model=plan['model'],content=content,duration=plan['duration'],resolution='480p',generate_audio=True,ratio="16:9",omni_reference_task_type="reference",watermark=False))['id']
assert re.fullmatch('[a-zA-Z0-9_-]+',tid)
print('START',tid,flush=True)
for _ in range(180):
 time.sleep(8)
 j=request(api+'/'+tid)
 if j['status'] in ['running','queued','pending']:continue
 info={k:j.get(k) for k in ('id','status','usage','duration','resolution','model','framespersecond')}
 print(info,flush=True)
 if j['status']!='succeeded':raise SystemExit('STOP')
 url=j['content']['video_url'];assert url.startswith('https://')
 with urllib.request.urlopen(url,timeout=100) as r:data=r.read()
 assert data[4:8]==b'ftyp'
 Path('out').mkdir()
 Path('out/'+plan['id']+'.mp4').write_bytes(data)
 info['sha256']=hashlib.sha256(data).hexdigest()
 Path('out/result.json').write_text(json.dumps(info))
 break
else:raise SystemExit('UNKNOWN')
