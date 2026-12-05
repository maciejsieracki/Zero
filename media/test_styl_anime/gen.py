import json,sys,urllib.request,urllib.error,os
BASE='https://ark.ap-southeast.bytepluses.com/api/v3/images/generations'
def gen(name,prompt,size,model='dola-seedream-5-5-261028'):
    body={'model':model,'prompt':prompt,'size':size,'response_format':'b64_json','watermark':False}
    req=urllib.request.Request(BASE,data=json.dumps(body).encode(),headers={'Content-Type':'application/json','Authorization':'Bearer proxy-injected'})
    try:
        r=json.loads(urllib.request.urlopen(req,timeout=180).read())
    except urllib.error.HTTPError as e:
        print(name,'HTTP',e.code,e.read().decode()[:600]); return None
    print(name,json.dumps({k:v for k,v in r.items() if k!='data'}))
    for i,d in enumerate(r.get('data',[])):
        b=d.get('b64_json')
        if b:
            import base64
            fn=f'{name}.jpg' if len(r['data'])==1 else f'{name}_{i}.jpg'
            open(fn,'wb').write(base64.b64decode(b)); print('saved',fn,os.path.getsize(fn))
        else: print({k:str(v)[:80] for k,v in d.items()})
    return r
if __name__=='__main__':
    name,size,prompt=sys.argv[1],sys.argv[2],sys.argv[3]
    gen(name,prompt,size)
