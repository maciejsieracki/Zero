#!/bin/bash
# Testy SEEDREAM-G, bez sieci i bez kosztow: unshare -rn bash media/grafika_seedream/E01_sc7_sc8/test_zlecenia_G.sh
# Kopia do testu atrapy, nienadpisywania i ponowien powstaje w katalogu T (domyslnie scratchpad sesji, EVAL_G_r1 U7).
R=$(cd "$(dirname "$0")/../../.." && pwd); S=media/grafika_seedream/E01_sc7_sc8/zlecenia_seedream_G.py
T=${T:-/tmp/claude-0/-home-user-Zero/3337db06-529b-5b00-81d6-a0a7013a451d/scratchpad/test_G}
# KOSMETYKA-G r1 (FC_G_PODPIECIE U3): odmowa poza wlasna kopia repo; rejestr wydatkow nie moze sie zmienic ani byc dowiazaniem
TOP=$(git -C "$R" rev-parse --show-toplevel 2>/dev/null)
if [ -z "$TOP" ] || [ "$(cd "$TOP" && pwd -P)" != "$(cd "$R" && pwd -P)" ]; then
  echo "ODMOWA: test dziala tylko w wlasnej kopii repozytorium (git rev-parse --show-toplevel != $R). Nic nie uruchomiono."; exit 2; fi
REJ=media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json
if [ -L "$R/$REJ" ]; then echo "ODMOWA: rejestr wydatkow w tej kopii jest dowiazaniem. Nic nie uruchomiono."; exit 2; fi
REJ_SHA0=$(sha256sum "$R/$REJ" | cut -c1-64)
mkdir -p $T
cd $R; FAIL=0
ok(){ echo "OK   $1"; }; bad(){ echo "FAIL $1"; FAIL=1; }
# 0. KOSMETYKA-G r1: spojnosc cytatow wierszy STATUS (kotwica w wierszu, nie samo przesuniecie o +2)
python3 -I - "$R" <<'PYC' || FAIL=1
import json, os, re, sys; os.chdir(sys.argv[1])
D = 'media/grafika_seedream/E01_sc7_sc8/'
S = open('media/grafika_api/STATUS_WERYFIKACJI_2026-12-10.md', encoding='utf-8').read().split('\n')
row = lambda n: S[n - 1].replace('**', '') if 1 <= n <= len(S) else ''
rd = lambda p: open(p, encoding='utf-8').read()
b = []; n = 0
# (1) krotki (ST, nr, 'kotwica') w obu skryptach: kotwica stoi w wierszu o tym numerze
for f in ('zlecenia_seedream_sc7_sc8.py', 'zlecenia_seedream_G.py'):
    for m in re.finditer(r"\bST, (\d+), '((?:[^'\\]|\\.)*)'", rd(D + f)):
        n += 1
        if m.group(2).replace('**', '') not in row(int(m.group(1))): b.append(f'{f}: ST:{m.group(1)} bez "{m.group(2)[:30]}"')
# (2) JSON sc7_sc8: zrodlo ...STATUS:N, tekst_zrodla stoi w wierszu N
def walk(x):
    if isinstance(x, dict):
        if 'zrodlo' in x and 'tekst_zrodla' in x and str(x['zrodlo']).startswith('media/grafika_api/STATUS_'):
            yield x
        for v in x.values(): yield from walk(v)
    elif isinstance(x, list):
        for v in x: yield from walk(v)
for x in walk(json.load(open(D + 'ZLECENIA_sc7_sc8.json'))):
    k = int(x['zrodlo'].rsplit(':', 1)[1]); n += 1
    if x['tekst_zrodla'].replace('**', '') not in row(k): b.append(f'ZLECENIA_sc7_sc8.json: :{k}')
# (3) JSON G: wiersz_g to wiersz tej klatki
for z in json.load(open(D + 'ZLECENIA_G_sc7_sc8.json'))['zlecenia']:
    k = int(z['wiersz_g'].rsplit(':', 1)[1]); n += 1
    if not row(k).startswith('| ' + z['klatka'].split(' (')[0]): b.append(f'ZLECENIA_G: {z["id"]} :{k}')
# (4) cytaty opisowe "STATUS w. N" / "...md:N" w dokumentach i komentarzach: numer -> oczekiwana tresc wiersza
OCZ = {
 D + 'zlecenia_seedream_sc7_sc8.py': {93: 'wzorcu B', 33: 'UJ8-14 START', '108-110': 'UJ8-20 START'},
 D + 'README.md': {25: 'Eksporty HD', 33: 'UJ8-14 START', '108-110': 'UJ8-20 START', 133: 'M09', 73: 'UJ7-01_start_v5'},
 D + 'zlecenia_seedream_G.py': {'306-337': 'UJ8-01 START', '364-368': 'Wartości ostateczne'},
 D + 'PROMPTY_PILOT_G.md': {307: 'UJ8-02 START', 300: 'Zasady wejść', 365: 'black flat shoes', 318: 'UJ8-16 START', 336: 'UJ9-16 START'},
 'media/E01_wspolne/bramka_klatek.py': {25: 'Eksporty HD', 372: 'Bilans 54 klatek'},
 'media/E01_sc7/spec_sc7_flash480.json': {25: 'Eksporty HD', 372: 'Bilans 54 klatek'},
 'media/referencje/INWENTARZ_REF_sc7_sc8.md': {365: 'black flat shoes', 309: 'UJ8-04 START', 322: 'UJ8-21 START', 310: 'UJ8-05-06 START',
     358: 'UJ8-03', 323: 'UJ8-23 START', 307: 'UJ8-02 START', 319: 'UJ8-17 START', 334: 'UJ9-07 START', 329: 'UJ9-02 START',
     340: 'DU-1', 331: 'UJ9-04 START', '292-368': 'Tabela obowiązująca'},
}
for f, oc in OCZ.items():
    txt = rd(f); got = set()
    for m in re.finditer(r"STATUS_WERYFIKACJI_2026-12-10\.md:(\d+)", txt): got.add(int(m.group(1)))
    for m in re.finditer(r"\b(?:ST|G|STATUS(?: sek\. [A-Z])?) w\. (\d+(?:/\d+|, \d+)*)(?:[-–](\d+))?", txt):
        if m.group(2): got.add(f'{m.group(1)}-{m.group(2)}')
        else: got.update(int(v) for v in re.findall(r'\d+', m.group(1)))
    for m in re.finditer(r"\(w\. (\d+)–(\d+)\)", txt): got.add(f'{m.group(1)}-{m.group(2)}')
    if f.endswith('zlecenia_seedream_G.py'): got.update({'306-337', '364-368'} & set(re.findall(r'\d+-\d+', txt)))
    if f.endswith('bramka_klatek.py') or f.endswith('flash480.json'): got = {x for x in got if x in (25, 372)}
    if f.endswith('README.md') or f.endswith('sc7_sc8.py'): got = {x for x in got if isinstance(x, str) or x in oc}
    for k in got:
        n += 1
        if k not in oc: b.append(f'{f.split("/")[-1]}: cytat STATUS {k} bez oczekiwanej tresci w tescie')
    for k, frag in oc.items():
        n += 1
        rows = range(int(k.split('-')[0]), int(k.split('-')[1]) + 1) if isinstance(k, str) else [k]
        if not any(frag in row(r) for r in rows): b.append(f'{f.split("/")[-1]}: STATUS {k} bez "{frag}"')
        if k not in got and not (isinstance(k, str) and f.endswith('G.py')): b.append(f'{f.split("/")[-1]}: oczekiwany cytat {k} nie wystepuje')
# (5) sc. 7-8 w skrypcie G: zakresy i stale
G = rd(D + 'zlecenia_seedream_G.py')
if 'G_LINIE = (306, 337)' not in G or 'R5_LINIE = (364, 368)' not in G: b.append('G_LINIE/R5_LINIE')
if '306-337' not in G or '306-335' in G: b.append('komentarz G: zakres 306-337')
if '106-105' in rd(D + 'zlecenia_seedream_sc7_sc8.py') or 'brak kotwicy' in os.popen('python3 -I ' + D + 'zlecenia_seedream_sc7_sc8.py 2>&1').read(): b.append('sc7_sc8: zly zakres lub brak kotwicy')
print('OK  ' if not b else 'FAIL', f'cytaty wierszy STATUS: {n} sprawdzen (krotki ST, JSON, komentarze i dokumenty), kazdy numer wskazuje wiersz z oczekiwana trescia', b[:12] or '')
sys.exit(1 if b else 0)
PYC
# 0b. ECHO-285: wyjatek rund tylko dla UJ8-28_START (6), reszta 3; licznik bez resetu
python3 -I - "$R/$S" <<'PYW' && ok "ECHO-285: UJ8-28_START gotowa w r4, STOP w r7; UJ8-09/UJ8-17 STOP przy 3/3" || { bad "ECHO-285 wyjatek rund"; }
import sys, importlib.util
spec = importlib.util.spec_from_file_location('g', sys.argv[1]); g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
z = lambda i: {'id': i, 'zal': [], 'warunek': None}
ok = g.MAX_RUND == 3 and g.MAX_RUND_WYJATKI == {'UJ8-28_START': 6}
ok &= g.stan_p0(z('UJ8-28_START'), set(), {'UJ8-28_START': 3}, []) == []
ok &= g.stan_p0(z('UJ8-28_START'), set(), {'UJ8-28_START': 5}, []) == []
ok &= any('STOP' in x for x in g.stan_p0(z('UJ8-28_START'), set(), {'UJ8-28_START': 6}, []))
for i in ('UJ8-09_START', 'UJ8-17_START'):
    ok &= any('STOP' in x for x in g.stan_p0(z(i), set(), {i: 3}, []))
    ok &= g.stan_p0(z(i), set(), {i: 2}, []) == []
sys.exit(0 if ok else 1)
PYW
# 0c. ECHO-286: wyjatek od 4 fraz ECHO-263 tylko dla UJ8-09_START; reszta klatek lab nadal wymaga 4 fraz
python3 -I - "$R/$S" <<'PYX' && ok "ECHO-286: tylko UJ8-09_START bez 4 fraz ECHO-263; inne klatki A/B dalej je wymagaja, UJ8-09 bez krzesel" || { bad "ECHO-286 wyjatek 4 fraz"; }
import sys, json, importlib.util
spec = importlib.util.spec_from_file_location('g', sys.argv[1]); g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
pj = json.load(open(g.REPO + '/' + g.TU + 'PROMPTY_P0_sc7_sc8.json', encoding='utf-8'))
kl = {k['id']: k for k in pj['klatki']}
fr = json.load(open(g.REPO + '/' + g.PRZYJETE, encoding='utf-8'))['opis_slowny_lab']['frazy_w_prompcie']
ok = g.WYJATKI_FRAZY_ECHO263 == frozenset({'UJ8-09_START'})
p9 = kl['UJ8-09_START']['prompt']
ok &= any(f not in p9 for f in fr) and 'There is NO chair in the frame' in p9 and kl['UJ8-09_START']['slowa'] <= 650
for i, k in kl.items():
    if k['paczka'] in ('A', 'B') and i != 'UJ8-09_START':
        ok &= all(f in k['prompt'] for f in fr)   # pozostale klatki A/B: komplet 4 fraz
sys.exit(0 if ok else 1)
PYX
# 1. dry-run wszystkich klatek G
out=$(python3 -I $S); rc=$?
echo "$out" | grep -E "^Klatek|^Bledy|^Zadania"
[ $rc -eq 0 ] && echo "$out" | grep -q "Bledy kompletnosci: 0" && echo "$out" | grep -q "Zadania sieciowe: 0" && ok "dry-run 32 wiersze G: rc=0, 0 bledow, 0 zadan" || bad "dry-run rc=$rc"
# 2. blokady w kodzie -> kod 2 z komunikatem blokady
for id in UJ8-03_START UJ8-09_START UJ8-13_START UJ8-15_START UJ8-23_START UJ8-24_START UJ8-27_START UJ8-29_START UJ9-01_START UJ8-23_KONIEC UJ9-10_START UJ8-12_START UJ9-17_START UJ8-14_START UJ8-20_START UJ9-02_START UJ9-04_START UJ9-05_START; do
  o=$(python3 -I $S --generuj --pilot --fix-z G --limit-usd 1 --tylko $id); rc=$?
  [ $rc -eq 2 ] && echo "$o" | grep -q "blokada w kodzie" && ok "blokada $id: kod 2" || bad "blokada $id rc=$rc: $o"
done
o=$(python3 -I $S --generuj --pilot --fix-z G --limit-usd 1 --tylko UJ8-01_START); rc=$?
[ $rc -eq 2 ] && echo "$o" | grep -q "sprzecznosc zrodel" && ok "konflikt UJ8-01: kod 2" || bad "konflikt UJ8-01 rc=$rc: $o"
# KOSMETYKA-G r1: UJ9-06/07 odmawiaja z powodu limitu slow (decyzja A w DECYZJE.md), a nie z braku pliku MARTA_SC2
grep -q 'Wybieram \*\*A: limit promptu 650 słów\*\*' autobot/DECYZJE.md && ok "limit 650 slow: zapis decyzji A w DECYZJE.md" || bad "brak zapisu decyzji o limicie 650"
python3 -I - <<'PYU' || FAIL=1
import json, os, re
d = json.load(open('media/grafika_seedream/E01_sc7_sc8/ZLECENIA_G_sc7_sc8.json')); z = {x['id']: x for x in d['zlecenia']}
src = open('media/grafika_seedream/E01_sc7_sc8/zlecenia_seedream_G.py', encoding='utf-8').read()
post = re.search(r"^POST = '([^']+)'", src, re.M).group(1); plik = re.search(r"'MARTA_SC2': \(POST \+ '([^']+)'", src).group(1)
b = []
if not os.path.isfile(post + plik): b.append('MARTA_SC2: brak pliku ' + post + plik)
for k in ('UJ9-06_START', 'UJ9-07_START'):
    r = [x for x in z[k]['referencje'] if x['id'] == 'MARTA_SC2']
    if len(r) != 1: b.append(k + ': MARTA_SC2 nie jest w referencjach')
    if not (z[k]['slowa'] > d['limit_slow'] == 650 and z[k]['za_dlugi'] is True): b.append(k + ': nie przekracza limitu 650')
print('OK  ' if not b else 'FAIL', 'UJ9-06/07: plik MARTA_SC2 istnieje i jest w referencjach; slow %s i %s > limit %s (za_dlugi=True)' % (z['UJ9-06_START']['slowa'], z['UJ9-07_START']['slowa'], d['limit_slow']), b or '')
raise SystemExit(1 if b else 0)
PYU
for id in UJ9-06_START UJ9-07_START; do
  o=$(python3 -I $S --generuj --pilot --fix-z G --limit-usd 1 --tylko $id); rc=$?
  [ $rc -eq 2 ] && echo "$o" | grep -q "dluzszy niz limit 650 slow: $id" && ! echo "$o" | grep -q "pliku jeszcze nie ma" && ok "$id: kod 2 z powodu limitu 650 slow (nie z braku pliku)" || bad "$id rc=$rc: $o"
done
o=$(python3 -I $S --generuj --pilot --fix-z G --limit-usd 1 --tylko UJ8-04_START); rc=$?
[ $rc -eq 2 ] && echo "$o" | grep -q "dluzszy niz limit 650" && ok "UJ8-04 (746 slow): prompt ponad limit 650, kod 2" || bad "limit slow rc=$rc: $o"
o=$(python3 -I $S --generuj --pilot --fix-z F --limit-usd 1 --tylko UJ8-02_START); [ $? -eq 2 ] && ok "--fix-z F: kod 2" || bad "fix-z F"
o=$(python3 -I $S --generuj --pilot --limit-usd 1 --tylko UJ8-02_START); [ $? -eq 2 ] && ok "bez --fix-z: kod 2" || bad "bez fix-z"
o=$(python3 -I $S --generuj --fix-z G --limit-usd 1 --tylko UJ8-02_START); [ $? -eq 2 ] && ok "bez --pilot: kod 2" || bad "bez pilot"
o=$(python3 -I $S --generuj --pilot --fix-z G --limit-usd 1 --tylko UJ8-02_START,UJ8-16_START,UJ9-16_START,UJ8-17_START); [ $? -eq 2 ] && ok "pilot 4 klatki: kod 2" || bad "4 klatki"
o=$(python3 -I $S --generuj --pilot --fix-z G --tylko UJ8-02_START); [ $? -eq 2 ] && ok "bez --limit-usd: kod 2" || bad "bez limitu"
o=$(python3 -I $S --model 5.0-flash --generuj --pilot --fix-z G --limit-usd 1 --tylko UJ8-02_START); [ $? -eq 2 ] && ok "Flash --generuj: kod 2" || bad "flash"
o=$(python3 -I $S --generuj --pilot --fix-z G --limit-usd 0.30 --tylko UJ8-16_START); rc=$?
[ $rc -eq 2 ] && echo "$o" | grep -q "w kolejce grafika" && ok "pilot UJ8-16 w repo: kod 2 (blokada: kolejka grafika, tabela A)" || bad "UJ8-16 kolejka rc=$rc $o"
for id in UJ8-02_START UJ9-16_START; do
  o=$(python3 -I $S --generuj --pilot --fix-z G --limit-usd 0.30 --tylko $id); rc=$?
  [ $rc -eq 2 ] && echo "$o" | grep -q "spoza listy: $id" && ok "$id poza pilotem (DT-PILOT-sc7): kod 2" || bad "$id poza pilotem rc=$rc $o"
done
# 2b. kolejnosc promptu (U1), dlugosc, Marta, S3, bez "Keep:" i "lowered" (U6)
python3 -I - "$R" <<'PY' || FAIL=1
import json, os, re, sys; os.chdir(sys.argv[1])
d = json.load(open('media/grafika_seedream/E01_sc7_sc8/ZLECENIA_G_sc7_sc8.json')); z = {x['id']: x for x in d['zlecenia']}
L = d['limit_slow']; b = []
for pid in d['pilot']:
    p = z[pid]['prompt'].split('\n')
    if not (p[0].startswith('MODE:') and p[1].startswith('REQUIRED') and p[2].startswith('IMAGES:') and p[3].startswith('DESCRIPTION:')
            and p[4].startswith('Avoid:')):
        b.append(pid)
if any(z[x]['za_dlugi'] for x in d['pilot']) or L != 650: b.append('limit/za_dlugi')
br = open('docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc7_sc8.md', encoding='utf-8').read().split('\n')
k1 = re.search(r'CAMERA K1:[^.]*\.', br[291]).group(0); k2 = re.search(r'CAMERA K2:[^.]*\.', br[623]).group(0)
if k1 not in z['UJ8-02_START']['prompt']: b.append('B1 K1')
if k2 not in z['UJ8-16_START']['prompt'] or 'door in the wall opposite the blackboard' not in z['UJ8-16_START']['prompt']: b.append('B2')
if 'All mouths CLOSED' not in z['UJ8-02_START']['prompt']: b.append('N2')
if d['pilot'] != ['UJ8-16_START']: b.append('pilot != UJ8-16 (DT-PILOT-sc7)')
if [r['id'] for r in z['UJ8-16_START']['referencje']] != ['M09', 'K2_V2', 'TABLICA_B', 'VERA', 'MAREK']: b.append('UJ8-16 referencje')
for fr in ('stands ONLY along the west wall', 'about one and a half metres in front of the board, seats facing it',
           'ONE white and ONE yellow chalk stick', 'about one and a half metres from the chairs to the bench'):
    if fr not in z['UJ8-16_START']['prompt']: b.append('UJ8-16 ECHO-263: ' + fr)
u21 = z['UJ8-21_START']
if [r['id'] for r in u21['referencje']][1] != 'M10_MIRR' or 'opposite side' in u21['prompt']: b.append('N1 UJ8-21')
for k, x in z.items():
    if x['prompt'] and ('Keep:' in x['prompt'] or 'Marta bez' in x['prompt']):
        b.append(k + ' Keep')
if 'lowered' in z['UJ8-02_START']['prompt']: b.append('UJ8-02 lowered')
u7 = z['UJ9-07_START']
if not ('black' in u7['prompt'] and 'LEFT side of the base' in u7['prompt'] and 'coiled' in u7['prompt']) or u7['konflikty']: b.append('UJ9-07 S3')
for k in ('UJ9-03_START', 'UJ9-04_START', 'UJ9-05_START', 'UJ9-06_START', 'UJ9-07_START'):
    if 'MARTA' not in [r['id'] for r in z[k]['referencje']]: b.append(k + ' bez MARTA')
if any(r['id'] == 'MAREK_34' for x in z.values() for r in x.get('referencje', [])): b.append('MAREK_34')
print('OK  ' if not b else 'FAIL', f'prompty: MODE->REQUIRED(G)->IMAGES->DESCRIPTION->Avoid, limit {L} '
      f'({", ".join(str(z[p]["slowa"]) for p in d["pilot"])}; wszystkie <= limitu); K1 i K2 doslownie z briefu, drzwi UJ8-16 '
      'na scianie naprzeciw tablicy, "All mouths CLOSED"; UJ8-21 z M10_mirrored; bez Keep/lowered; UJ9-07 wg S3', b or '')
sys.exit(1 if b else 0)
PY
# 2c. pochodna M10_mirrored: niezalezne odbicie zrodla == plik, SHA w meta (N1)
python3 -I - "$R" <<'PY' || FAIL=1
import json, hashlib, os, sys; os.chdir(sys.argv[1])
from PIL import Image, ImageOps
D = 'media/grafika_seedream/E01_sc7_sc8/ref_pochodne/'; m = json.load(open(D + 'M10_mirrored.meta.json'))
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
a = ImageOps.mirror(Image.open(m['zrodlo']).convert('RGB')); b = Image.open(D + 'M10_mirrored.png').convert('RGB')
ok = a.tobytes() == b.tobytes() and m['sha256_zrodla'] == sha(m['zrodlo']) and m['sha256'] == sha(D + 'M10_mirrored.png') \
     and m['pochodna'] is True and a.tobytes() != Image.open(m['zrodlo']).convert('RGB').tobytes()
print('OK  ' if ok else 'FAIL', 'M10_mirrored = odbicie lustrzane M10_glowny (piksele, SHA zrodla i pliku w meta)')
sys.exit(0 if ok else 1)
PY
# 3. zadne zadanie od_nowa nie zawiera obrazu GPT tej klatki (niezaleznie od kontroli w skrypcie)
python3 -I - "$R" <<'PY' || FAIL=1
import json, hashlib, os, re
import sys; os.chdir(sys.argv[1])
new=json.load(open('media/grafika_seedream/E01_sc7_sc8/ZLECENIA_G_sc7_sc8.json'))
old=json.load(open('media/grafika_seedream/E01_sc7_sc8/ZLECENIA_sc7_sc8.json'))
sha=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()
stare={o['obraz_wadliwy']['sha256'] for o in old['zlecenia']}   # WSZYSTKIE obrazy wadliwe starego JSON
gpt={}
for k,_,f in os.walk('media/grafika_wyniki/E01_sc7_sc8'):
    for p in f:
        m=re.search(r'UJ\d-\d\d',p)
        if m and not p.endswith('.md'): gpt.setdefault(m.group(0),set()).add(sha(os.path.join(k,p)))
n=bad=0
for z in new['zlecenia']:
    if z['tryb']!='od_nowa' or not z['prompt']: continue
    kod=z['klatka'].split()[0][:6]
    for o in z['obrazy_zadania']:
        n+=1
        if not os.path.exists(o['plik']): continue   # referencja oczekujaca (brak pliku): generacja i tak odmawia
        s=sha(o['plik'])
        if s!=o['sha256'] or s in stare or s in gpt.get(kod,set()) or o['plik'] in {x['obraz_wadliwy']['plik'] for x in old['zlecenia']}:
            bad+=1; print('FAIL obraz GPT w zadaniu', z['id'], o['plik'])
print(('OK  ' if not bad else 'FAIL'), f' od_nowa: {n} obrazow w {sum(1 for z in new["zlecenia"] if z["prompt"])} zadaniach, 0 obrazow GPT tej klatki / starych obrazow wadliwych' if not bad else '')
raise SystemExit(1 if bad else 0)
PY
# 4. dry-run pilota (DT-PILOT-sc7: tylko UJ8-16): koszt <= 0,30, przyjete referencje z SHA zgodnymi z plikiem przyjec
o=$(python3 -I $S --pilot --tylko UJ8-16_START); echo "$o" | grep -E "PILOT|sha="
echo "$o" | grep -q "PILOT: 1 klatek, koszt 0.075 USD, limit pilota 0.30 USD -> OK" && [ $(echo "$o" | grep -c "PRZYJETA ECHO-263 (P[24]), SHA ZGODNE") -eq 2 ] \
  && ! echo "$o" | grep -q "BRAMKA REFERENCJI" && echo "$o" | grep -q "PILOT NIEGOTOWY.*UJ8-16_START: blokada" \
  && ok "dry-run pilota: UJ8-16, 5 wejsc, 0,075 USD; K2 v2 i tablica_B v3 SHA ZGODNE z PRZYJETE_REF; bramka referencji pusta; niegotowy tylko przez blokade kolejki grafika" || bad "dry-run pilota"
python3 -I - "$R" <<'PY' || FAIL=1
import json, hashlib, os, sys; os.chdir(sys.argv[1])
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
d = json.load(open('media/grafika_seedream/E01_sc7_sc8/ZLECENIA_G_sc7_sc8.json')); prz = json.load(open('media/referencje/PRZYJETE_REF_sc7_sc8.json'))
pp = {e['plik']: e['sha256'] for e in prz['referencje']}
z = [x for x in d['zlecenia'] if x['id'] == 'UJ8-16_START'][0]
uz = [o for o in z['obrazy_zadania'] if o['plik'] in pp]
ok = len(prz['referencje']) == 9 and all(sha(p) == s for p, s in pp.items()) and len(uz) == 2 \
     and all(o['sha256'] == pp[o['plik']] == sha(o['plik']) for o in uz)
print('OK  ' if ok else 'FAIL', 'niezaleznie: 9 przyjetych referencji = pliki na dysku; UJ8-16 ma 2 z nich, SHA zadania = PRZYJETE = plik')
sys.exit(0 if ok else 1)
PY
# 5. kopia w scratchpadzie: atrapa sieci + test nienadpisywania
C=$T/kopia; rm -rf $C; mkdir -p $C
for f in media/grafika_seedream/E01_sc7_sc8 media/grafika_api/STATUS_WERYFIKACJI_2026-12-10.md autobot/DECYZJE.md docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc7_sc8.md docs/produkcja/grafika/FC_GRAF_sc7_D2_BRIEF.md media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md media/E01_wspolne/bramka_klatek.py docs/produkcja/wideo/OCENA_referencji_sali_pelnej_runda5.md docs/produkcja/wideo/KARTY_UJEC_scena6.md docs/produkcja/wideo/KARTY_UJEC_P2.md media/grafika_brief/INSTRUKCJA_DLA_CZATU.md media/scena5/klatki/UJ7-01_start_v5.jpg media/scena5/klatki/UJ7-05_start_v4.jpg media/scena2/wideo/S2-H_klatka_3.5s.png docs/produkcja/wideo/OCENA_klatek_S6_runda7.md; do
  mkdir -p $C/$(dirname $f); cp -rL $R/$f $C/$f; done   # -L: kopia tresci, nigdy dowiazan do repo (rejestr w kopii)
cp -rs $R/media/referencje $C/media/referencje; ln -s $R/media/grafika_wyniki $C/media/grafika_wyniki   # referencje: drzewo dowiazan, zmieniany plik zastepuje kopia
CS=$C/$S
[ ! -L $C/$REJ ] && [ "$(readlink -f $C/$REJ)" != "$(readlink -f $R/$REJ)" ] && ok "kopia: rejestr wydatkow to osobny plik, nie dowiazanie do repo" || { bad "kopia: rejestr dowiazany do repo"; exit 2; }
sed -i "/^BLOKADY\['UJ8-16 START'\]/d" $CS   # w kopii zdjeta blokada kolejki grafika, zeby dojsc do bramek
cat > $T/atrapa.py <<'PY'
import sys, json, base64, importlib.util, urllib.request
spec = importlib.util.spec_from_file_location('g', sys.argv[1]); g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
zadania = []
PNG = base64.b64encode(bytes.fromhex('89504e470d0a1a0a0000000d4948445200000001000000010806000000') + b'ATRAPA').decode()
class Odp:
    def __init__(s, b): s.b = b
    def read(s): return s.b
def urlopen(req, timeout=None):
    if '--awaria' in sys.argv:
        raise OSError('atrapa: awaria sieci')
    zadania.append({'url': req.full_url, 'auth': req.get_header('Authorization'), 'body': json.loads(req.data)})
    return Odp(json.dumps({'data': [{'b64_json': PNG}]}).encode())
urllib.request.urlopen = urlopen
rc = g.generuj(sys.argv[2:])
json.dump([{'url': z['url'], 'auth': z['auth'], 'model': z['body']['model'], 'n_img': len(z['body']['image']),
            'img_sha': [__import__('hashlib').sha256(base64.b64decode(i.split(',', 1)[1])).hexdigest() for i in z['body']['image']],
            'prompt_start': z['body']['prompt'][:60]} for z in zadania], open(sys.argv[2 + sys.argv[2:].index('--zrzut') + 1] if '--zrzut' in sys.argv else '/dev/null', 'w'))
print('ZADAN:', len(zadania), 'rc', rc); sys.exit(rc)
PY
P3="--generuj --pilot --fix-z G --limit-usd 0.30 --tylko UJ8-16_START"
o=$(python3 -I $T/atrapa.py $CS $P3); rc=$?
[ $rc -eq 2 ] && echo "$o" | grep -q "ECHO-259 (autobot/DECYZJE.md:1703)" && echo "$o" | grep -q "ZADAN: 0" && ok "stala ECHO-259 = None (referencje zgodne): kod 2 jak dotad, 0 zadan" || bad "stala None rc=$rc $o"
sed -i 's/^ECHO_259_KOMPLET_REFERENCJI = None/ECHO_259_KOMPLET_REFERENCJI = "TEST (kopia w scratchpadzie)"/' $CS
# PODPIECIE r1: zmiana 1 bajtu DOWOLNEJ przyjetej referencji (kopia) -> bramka blokuje, 0 zadan (stala w kopii ustawiona)
for f in $(python3 -I -c "import json,sys;print(' '.join(e['plik'] for e in json.load(open(sys.argv[1]))['referencje']))" $R/media/referencje/PRZYJETE_REF_sc7_sc8.json); do
  rm "${C:?}/${f:?}"; cp $R/$f $C/$f
  python3 -I -c "import sys;p=sys.argv[1];b=bytearray(open(p,'rb').read());b[-1]^=1;open(p,'wb').write(b)" $C/$f
  o=$(python3 -I $T/atrapa.py $CS $P3); rc=$?
  [ $rc -eq 2 ] && echo "$o" | grep -q "bramka ECHO-259 (referencje" && echo "$o" | grep -q "ZADAN: 0" && ok "1 bajt zmieniony w $(basename $f): kod 2, 0 zadan" || bad "bajt $f rc=$rc $o"
  rm "${C:?}/${f:?}"; ln -s $R/$f $C/$f
done
# K2 v2 bez jawnego nadpisania blatu w prompcie -> kod 2 (ECHO-263)
sed -i 's/The long bench with drawers stands ONLY along the west wall/The long bench with drawers stands along the west wall/' $CS
o=$(python3 -I $T/atrapa.py $CS $P3); rc=$?
[ $rc -eq 2 ] && echo "$o" | grep -q "K2_V2: wejscie tylko z jawnym nadpisaniem" && echo "$o" | grep -q "ZADAN: 0" && ok "K2 v2 bez nadpisania blatu: kod 2" || bad "K2 nadpisanie rc=$rc $o"
sed -i 's/The long bench with drawers stands along the west wall/The long bench with drawers stands ONLY along the west wall/' $CS
# pozycja inwentarza P4 bez przyjetej referencji w pliku przyjec -> WSTRZYMANE, kod 2
PJ=media/referencje/PRZYJETE_REF_sc7_sc8.json; rm "${C:?}/${PJ:?}"
python3 -I -c "import json,sys;d=json.load(open(sys.argv[1]));d['referencje']=[e for e in d['referencje'] if e['id']!='TABLICA_B'];json.dump(d,open(sys.argv[2],'w'))" $R/$PJ $C/$PJ
o=$(python3 -I $T/atrapa.py $CS $P3); rc=$?
[ $rc -eq 2 ] && echo "$o" | grep -q "P4: pozycja inwentarza obejmuje UJ8-16, brak przyjetej referencji" && echo "$o" | grep -q "ZADAN: 0" && ok "P4 bez przyjecia: WSTRZYMANE, kod 2" || bad "P4 rc=$rc $o"
rm "${C:?}/${PJ:?}"; ln -s $R/$PJ $C/$PJ
# U4: nieudane wywolanie -> wpis "blad" 0 USD; ponowienie tylko z --ponow
o=$(python3 -I $T/atrapa.py $CS $P3 --awaria); rc=$?
nb=$(python3 -I -c "import json,sys;r=json.load(open(sys.argv[1]));print(len([w for w in r['wpisy'] if w.get('temat')=='SEEDREAM-G' and w.get('status')=='blad' and w['usd']==0]))" $C/media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json)
[ $rc -eq 5 ] && [ "$nb" = "1" ] && [ ! -e $C/media/grafika_seedream/E01_sc7_sc8/wyniki/pilot_g/UJ8-16_START_5.5_v1.png ] && ok "awaria: kod 5, wpis blad 0 USD w rejestrze, brak pliku" || bad "awaria rc=$rc nb=$nb $o"
o=$(python3 -I $T/atrapa.py $CS $P3); rc=$?
[ $rc -eq 2 ] && echo "$o" | grep -q -- "--ponow" && echo "$o" | grep -q "ZADAN: 0" && ok "ponowienie po bledzie bez --ponow: kod 2, 0 zadan" || bad "ponow rc=$rc $o"
python3 -I $T/atrapa.py $CS $P3 --ponow --zrzut $T/zadania.json; rc=$?
ls $C/media/grafika_seedream/E01_sc7_sc8/wyniki/pilot_g/
[ $rc -eq 0 ] && [ $(ls $C/media/grafika_seedream/E01_sc7_sc8/wyniki/pilot_g/*_5.5_v1.png | wc -l) -eq 1 ] && ok "atrapa: 1 plik pilot_g/UJ8-16_START_5.5_v1.png" || bad "atrapa rc=$rc"
python3 -I - $T/zadania.json $C <<'PY' || FAIL=1
import json, sys
z = json.load(open(sys.argv[1])); r = json.load(open(sys.argv[2] + '/media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json'))
nowe = [w for w in r['wpisy'] if w.get('temat') == 'SEEDREAM-G' and w.get('status') == 'ok']
bl = [w for w in r['wpisy'] if w.get('temat') == 'SEEDREAM-G' and w.get('status') == 'blad']
prz = {e['sha256'] for e in json.load(open(sys.argv[2] + '/media/referencje/PRZYJETE_REF_sc7_sc8.json'))['referencje']}
ok = len(z) == 1 and all(x['auth'] == 'Bearer proxy-injected' and x['model'] == 'dola-seedream-5-5-261028' and x['n_img'] == 5 for x in z) \
     and all(x['prompt_start'].startswith('MODE:') for x in z) and len(prz & set(z[0]['img_sha'])) == 2 \
     and len(nowe) == 1 and len(bl) == 1 and all(len(w['sha256']) == 64 for w in nowe) \
     and abs(sum(w['usd'] for w in nowe + bl) - 0.075) < 1e-9
print('OK  ' if ok else 'FAIL', 'atrapa --ponow: 1 zadanie UJ8-16, Bearer proxy-injected, model 5.5, 5 obrazow (2 z SHA z PRZYJETE_REF); '
      'rejestr +1 wpis ok z SHA (0.075 USD) obok 1 wpisu blad (0 USD)')
sys.exit(0 if ok else 1)
PY
before=$(sha256sum $C/media/grafika_seedream/E01_sc7_sc8/wyniki/pilot_g/UJ8-16_START_5.5_v1.png | cut -c1-64)
rj_before=$(sha256sum $C/media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json | cut -c1-64)
o=$(python3 -I $T/atrapa.py $CS $P3); rc=$?
after=$(sha256sum $C/media/grafika_seedream/E01_sc7_sc8/wyniki/pilot_g/UJ8-16_START_5.5_v1.png | cut -c1-64)
rj_after=$(sha256sum $C/media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json | cut -c1-64)
[ $rc -eq 2 ] && echo "$o" | grep -q "nigdy nie nadpisuje" && echo "$o" | grep -q "ZADAN: 0" && [ "$before" = "$after" ] && [ "$rj_before" = "$rj_after" ] && ok "istniejacy plik: kod 2, 0 zadan, plik i rejestr bez zmian" || bad "nadpisanie rc=$rc $o"
rm $C/media/grafika_seedream/E01_sc7_sc8/wyniki/pilot_g/UJ8-16_START_5.5_v1.png
o=$(python3 -I $T/atrapa.py $CS --generuj --pilot --fix-z G --limit-usd 0.30 --tylko UJ8-16_START --ponow); rc=$?
[ $rc -eq 2 ] && echo "$o" | grep -q "udany wpis" && echo "$o" | grep -q "ZADAN: 0" && ok "udany wpis w rejestrze (plik usuniety): kod 2 takze z --ponow" || bad "udany wpis rc=$rc $o"
# U3: klatka spoza listy PILOT (w kopii limit slow podniesiony, zeby dojsc do tej kontroli)
sed -i 's/^LIMIT_SLOW = 650$/LIMIT_SLOW = 5000/' $CS
o=$(python3 -I $T/atrapa.py $CS --generuj --pilot --fix-z G --limit-usd 0.30 --tylko UJ8-17_START); rc=$?
[ $rc -eq 2 ] && echo "$o" | grep -q "spoza listy: UJ8-17_START" && echo "$o" | grep -q "ZADAN: 0" && ok "klatka spoza listy PILOT (UJ8-17): kod 2" || bad "lista pilota rc=$rc $o"
# repo nietkniete
[ ! -d $R/media/grafika_seedream/E01_sc7_sc8/wyniki/pilot_g ] && ok "repo: brak wyniki/pilot_g (nic nie wygenerowano)" || bad "pilot_g w repo"
[ "$(sha256sum "$R/$REJ" | cut -c1-64)" = "$REJ_SHA0" ] && ok "prawdziwy REJESTR_WYDATKOW_SEEDREAM.json bez zmian po tescie (sha256 jak na starcie)" || bad "REJESTR_WYDATKOW_SEEDREAM.json zmieniony przez test"
echo "WYNIK: $([ $FAIL -eq 0 ] && echo WSZYSTKIE OK || echo SA BLEDY)"
exit $FAIL
