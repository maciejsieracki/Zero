"""Kontrola dokumentacji offline. Bez wysyłania zleceń."""
from pathlib import Path
from hashlib import sha256
import csv, json, sys, re
from xml.etree import ElementTree
if not __debug__:
    raise RuntimeError("Uruchom bez -O")
root=Path(__file__).resolve().parent
def table(name):
    with (root/name).open(encoding="utf-8") as f:
        return list(csv.reader(f,delimiter="\t"))[1:]
def check(p):
    rows=p["clips"]
    assert p["dispatch"] is False and p["budget_usd"]==0 and p["timeline_fps"]==24
    assert len(rows)==len(table("MONTAZ.tsv"))==len(table("ODBIOR.tsv"))==45
    files={a:b for a,b,n in table("ZRODLA.tsv")}
    index=table("KLATKI.tsv")
    assert len(index)==47
    assert index[21][5]=="644adddc147de3d8968b12dc9e36dbdee62d4c21dd9b9a65443a6dcef39a2ae8"
    assert all("/v3/" in index[i-1][6] for i in [20,25])
    cards=(root/"KARTY.md").read_text(encoding="utf-8")
    cursor=0
    shots=0
    voices=[]
    for c,t in zip(rows,table("MONTAZ.tsv")):
        i=c["id"]
        a,b=c["src"]
        u,v=c["timeline"]
        assert t[0]==i and list(map(int,t[1:6]))==[c["seconds"],a,b,u,v],i
        assert u==cursor and 0<=a<b<=24*c["seconds"] and v-u==b-a,i
        cursor=v
        assert c["dispatch"] is False and c["prompt"] in cards and len(c["prompt"].split())<=650,i
        assert [f["role"] for f in c["frames"]]==(["START","END"] if i in ["UJ11-08b","UJ11-35"] else ["START"]),i
        for f in c["frames"]:
            plate,key,role,_,_,h,url=index[shots]
            assert [plate,key,role,h,url]==[f["plate"],i,f["role"],f["sha256"],f["url"]],i
            assert re.fullmatch("[a-f0-9]{64}",h) and min(f["size"])>0,i
            shots+=1
        assert c["audio_mode"]==("SFX_ONLY" if c["generate_audio"] else "SILENT") and "dialogue" in c["prompt"]
        d=c["dialog"]
        if not d: continue
        voices.append(d["id"])
        assert d["txt"] in c["prompt"] and t[8]==d["txt"],i
        if i=="UJ11-32":
            assert "dofinansowanie" in d["txt"] and d["file"].endswith("017_v3.flac") and d["local_ms"]==[995,3942] and d["scene_ms"]==[139870,142817] and d["pause_local_ms"]==[2269,2585]
        assert d["file"] in files and d["local_ms"][0]<d["local_ms"][1],i
        for x,y in zip(d["local_ms"],d["scene_ms"]):
            assert a*1000<=x*24<=b*1000 and abs(x+(u-a)*1000/24-y)<=1,i
    assert voices==["E01-P3-%03d"%j for j in range(1,26)]
    assert cursor==4828 and shots==47 and sum(c["seconds"] for c in rows)==255
    for name in ("M03","M04","M10","BV"):
        ElementTree.parse(root/"pokoje"/("POKOJ_"+name+".svg"))
    if "--pliki" in sys.argv:
        repo=root.parents[1]
        for path,h in list(files.items())+[(r[6].split("/blob/")[1].split("/",1)[1],r[5]) for r in index]:
            assert sha256((repo/path).read_bytes()).hexdigest()==h,path
p=json.loads((root/"PLAN.json").read_text(encoding="utf-8"))
check(p)
print("OK dokumentacja · 45 klipów · 47 PNG · 4828 klatek · 25 okien · 017 v3 · wysyłka zablokowana")
