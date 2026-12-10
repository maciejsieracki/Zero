import re,subprocess,os
subprocess.run(["git","fetch","-q","origin"],check=True)
br=[b.strip() for b in subprocess.run(["git","branch","-r"],capture_output=True,text=True).stdout.split("\n") if b.strip() and "->" not in b]
names=set()
for b in br:
    for f in subprocess.run(["git","ls-tree","-r","--name-only",b],capture_output=True,text=True).stdout.split("\n"):
        names.add(os.path.basename(f))
for r,d,fs in os.walk("media/grafika_wyniki"): names|=set(fs)
s=open("media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md",encoding="utf-8").read().split("\n")
def strip(t):
    out=[];depth=0
    for i,ch in enumerate(t):
        if t.startswith("[PORZADKI",i) or t.startswith("[GRAF-",i) or t.startswith("[r4",i) or (depth and ch=="["): depth+=1;continue
        if depth and ch=="]": depth-=1;continue
        if not depth: out.append(ch)
    return "".join(out)
SAFE=re.compile(r"(never overwrite|do not overwrite|is delivered|delivered \(|delivered and accepted|is accepted|ACCEPTED|none \(|v2 is delivered|has FAIL|of the delivered)",re.I)
BLOCK=re.compile(r"BLOCK GRAF-API-014")
BOUND=re.compile(r";|\||\. |—")
def clause(t,a,b):
    st=0
    for m in BOUND.finditer(t,0,a): st=m.end()
    m=BOUND.search(t,b); en=m.start() if m else len(t)
    return t[st:en]
def locs():
    i0=[i for i,l in enumerate(s) if l.startswith("**WHITELIST")][0]
    j=i0
    while not s[j].startswith("| 1 |"): j+=1
    while s[j].startswith("|"): yield ("§0 whitelist (output column)",j,s[j].split(" | ")[1]); j+=1
    k=[i for i,l in enumerate(s) if l.startswith("The lossless exports of section 2")][0]; yield ("§0 exports",k,s[k])
    i=[i for i,l in enumerate(s) if l.startswith("| # | Frame | FC verdict")][0]+2
    while s[i].startswith("|"): yield ("§1",i,s[i]); i+=1
    k=[i for i,l in enumerate(s) if l.startswith("**Dispatch priority")][0]; yield ("Dispatch",k,s[k])
    i=[i for i,l in enumerate(s) if l.startswith("| Frame | Package-01 file")][0]+2
    while s[i].startswith("|"): yield ("§2",i,s[i].split(" | ")[2]); i+=1
    for i,l in enumerate(s):
        if l.startswith("**(h) Output:**"): yield ("(h)",i,l)
bad=0;rows=[];falsenot=[]
for where,i,l in locs():
    t=strip(l)
    for m in re.finditer(r"`([^`/]+\.png)`",t):
        n=m.group(1); ex=n in names
        ctx=clause(t,m.start(),m.end())
        if BLOCK.search(ctx): cls="RE-PUSH same file (BLOCK GRAF-API-014, per STATUS)"; new=False
        else:
            new = not SAFE.search(ctx); cls="NEW OUTPUT" if new else "not new (delivered/accepted/never overwrite)"
        if ex and new: bad+=1
        if (not ex) and (not new) and not cls.startswith("RE-PUSH"): falsenot.append((where,i+1,n,ctx))
        rows.append((where,i+1,n,"exists" if ex else "free",cls))
for r in rows: print(" | ".join(map(str,r)))
for f in falsenot: print("FREE BUT NOT-NEW:",f)
print("branches checked:",len(br),br,"| bad (existing file named as new output):",bad,"| free names classified not new:",len(falsenot))
