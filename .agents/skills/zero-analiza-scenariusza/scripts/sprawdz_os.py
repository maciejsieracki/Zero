#!/usr/bin/env python3
"""Kontrola tabeli ujęć. Bez sieci i generowania."""
import argparse, csv, math
p=argparse.ArgumentParser()
p.add_argument('csv')
p.add_argument('--fps',type=float,required=True)
p.add_argument('--czas',type=float,required=True)
a=p.parse_args()
def num(v):
    x=float(v)
    if not math.isfinite(x): raise ValueError(v)
    return x
if not (num(a.fps)>0 and num(a.czas)>0): p.error('FPS i czas muszą być dodatnie')
ids=set()
lines=set()
last=total=0.
errors=[]
with open(a.csv,encoding='utf-8-sig',newline='') as f:
    data=csv.DictReader(f)
    keys='id klip in out start koniec kwestia postac tekst usta_od usta_do mowa_od mowa_do'.split()
    if not set(keys)<=set(data.fieldnames or []): p.error('Brak wymaganych kolumn')
    for n,r in enumerate(data,2):
        def check(ok,msg):
            if not ok: errors.append(f"{n} {r['id']} • {msg}")
        try:
            if None in r or any(r[k] is None for k in keys): raise ValueError('liczba pól')
            k,i,o,s,e=[num(r[x]) for x in keys[1:6]]
            check(r['id'].strip() and r['id'] not in ids,'brak lub dubel ID')
            ids.add(r['id'])
            check(0<=i<o<=k and 0<=s<e,'granice klipu')
            check(abs(s-last)<.001 and abs(e-s-o+i)<.001,'luka, nakładka lub długość')
            check(all(abs(x*a.fps-round(x*a.fps))<.01 for x in (i,o,s,e)),'poza siatką klatek')
            total+=k
            last=e
            if any(r[x].strip() for x in keys[6:]):
                check(all(r[x].strip() for x in keys[6:]),'niepełna kwestia')
                check(r['kwestia'] not in lines,'dubel kwestii')
                lines.add(r['kwestia'])
                u,v,m,t=[num(r[x]) for x in keys[9:]]
                check(i<=u<v<=o and s<=m<t<=e,'mowa poza cięciem')
                check(max(abs(s+u-i-m),abs(s+v-i-t))<=.040001,'rozjazd ponad 40 ms')
        except (ValueError,TypeError) as err:
            errors.append(f'{n} • błędny wiersz {err}')
if not ids or abs(last-a.czas)*a.fps>1.00001: errors.append('Pusta oś lub niezgodny czas')
print(f'Ujęcia {len(ids)}, kwestie {len(lines)}, materiał {total:.3f} s, montaż {last:.3f} s')
if errors: raise SystemExit(chr(10).join(errors))
print('Oś spójna arytmetycznie')
