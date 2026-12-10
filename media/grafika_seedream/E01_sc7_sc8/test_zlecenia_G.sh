#!/bin/bash
# Testy SEEDREAM-G, bez sieci i bez kosztow: unshare -rn bash media/grafika_seedream/E01_sc7_sc8/test_zlecenia_G.sh
# Kopia do testu atrapy, nienadpisywania i ponowien powstaje w katalogu T (domyslnie scratchpad sesji, EVAL_G_r1 U7).
R=$(cd "$(dirname "$0")/../../.." && pwd); S=media/grafika_seedream/E01_sc7_sc8/zlecenia_seedream_G.py
T=${T:-/tmp/claude-0/-home-user-Zero/3337db06-529b-5b00-81d6-a0a7013a451d/scratchpad/test_G}
mkdir -p $T
cd $R; FAIL=0
ok(){ echo "OK   $1"; }; bad(){ echo "FAIL $1"; FAIL=1; }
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
for id in UJ9-06_START UJ9-07_START; do
  o=$(python3 -I $S --generuj --pilot --fix-z G --limit-usd 1 --tylko $id); rc=$?
  [ $rc -eq 2 ] && echo "$o" | grep -q "MARTA_SC2" && ok "$id: referencja sc. 2 oczekuje na plik, kod 2" || bad "$id rc=$rc: $o"
done
o=$(python3 -I $S --generuj --pilot --fix-z G --limit-usd 1 --tylko UJ8-17_START); rc=$?
[ $rc -eq 2 ] && echo "$o" | grep -q "dluzszy niz limit" && ok "UJ8-17: prompt ponad limit slow, kod 2" || bad "limit slow rc=$rc: $o"
o=$(python3 -I $S --generuj --pilot --fix-z F --limit-usd 1 --tylko UJ8-02_START); [ $? -eq 2 ] && ok "--fix-z F: kod 2" || bad "fix-z F"
o=$(python3 -I $S --generuj --pilot --limit-usd 1 --tylko UJ8-02_START); [ $? -eq 2 ] && ok "bez --fix-z: kod 2" || bad "bez fix-z"
o=$(python3 -I $S --generuj --fix-z G --limit-usd 1 --tylko UJ8-02_START); [ $? -eq 2 ] && ok "bez --pilot: kod 2" || bad "bez pilot"
o=$(python3 -I $S --generuj --pilot --fix-z G --limit-usd 1 --tylko UJ8-02_START,UJ8-16_START,UJ9-16_START,UJ8-17_START); [ $? -eq 2 ] && ok "pilot 4 klatki: kod 2" || bad "4 klatki"
o=$(python3 -I $S --generuj --pilot --fix-z G --tylko UJ8-02_START); [ $? -eq 2 ] && ok "bez --limit-usd: kod 2" || bad "bez limitu"
o=$(python3 -I $S --model 5.0-flash --generuj --pilot --fix-z G --limit-usd 1 --tylko UJ8-02_START); [ $? -eq 2 ] && ok "Flash --generuj: kod 2" || bad "flash"
o=$(python3 -I $S --generuj --pilot --fix-z G --limit-usd 0.30 --tylko UJ8-16_START,UJ9-16_START); rc=$?
[ $rc -eq 2 ] && echo "$o" | grep -q "ECHO-259" && ok "pilot UJ8-16+UJ9-16 w repo: kod 2 (bramka ECHO-259)" || bad "pilot ECHO-259 rc=$rc $o"
o=$(python3 -I $S --generuj --pilot --fix-z G --limit-usd 0.30 --tylko UJ8-02_START,UJ8-16_START,UJ9-16_START); rc=$?
[ $rc -eq 2 ] && echo "$o" | grep -q "dluzszy niz limit 550 slow: UJ8-02_START" && ok "pilot z UJ8-02 (wierny prompt ponad 550 slow): kod 2" || bad "UJ8-02 limit rc=$rc $o"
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
if sorted(x for x in d['pilot'] if z[x]['za_dlugi']) != ['UJ8-02_START'] or L != 550: b.append('limit/za_dlugi')
br = open('docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc7_sc8.md', encoding='utf-8').read().split('\n')
k1 = re.search(r'CAMERA K1:[^.]*\.', br[291]).group(0); k2 = re.search(r'CAMERA K2:[^.]*\.', br[623]).group(0)
if k1 not in z['UJ8-02_START']['prompt']: b.append('B1 K1')
if k2 not in z['UJ8-16_START']['prompt'] or 'door in the wall opposite the blackboard' not in z['UJ8-16_START']['prompt']: b.append('B2')
if 'All mouths CLOSED' not in z['UJ8-02_START']['prompt']: b.append('N2')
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
      f'({", ".join(str(z[p]["slowa"]) for p in d["pilot"])}; ponad limit tylko UJ8-02); K1 i K2 doslownie z briefu, drzwi UJ8-16 '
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
# 4. dry-run pilota: koszt <= 0,30
o=$(python3 -I $S --pilot --tylko UJ8-02_START,UJ8-16_START,UJ9-16_START); echo "$o" | grep "PILOT"
echo "$o" | grep -q "PILOT: 3 klatek, koszt 0.177 USD, limit pilota 0.30 USD -> OK" && echo "$o" | grep -q "PILOT NIEGOTOWY.*UJ8-02_START: 645 slow > limit 550" && ok "dry-run pilota: 0,177 USD <= 0,30; UJ8-02 wypisana jako niegotowa (645 > 550)" || bad "koszt pilota"
# 5. kopia w scratchpadzie: atrapa sieci + test nienadpisywania
C=$T/kopia; rm -rf $C; mkdir -p $C
for f in media/grafika_seedream/E01_sc7_sc8 media/grafika_api/STATUS_WERYFIKACJI_2026-12-10.md autobot/DECYZJE.md docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc7_sc8.md docs/produkcja/grafika/FC_GRAF_sc7_D2_BRIEF.md media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md media/E01_wspolne/bramka_klatek.py docs/produkcja/wideo/OCENA_referencji_sali_pelnej_runda5.md docs/produkcja/wideo/KARTY_UJEC_scena6.md media/scena5/klatki/UJ7-01_start_v5.jpg media/scena5/klatki/UJ7-05_start_v4.jpg media/scena2/wideo/S2-H_klatka_3.5s.png docs/produkcja/wideo/OCENA_klatek_S6_runda7.md; do
  mkdir -p $C/$(dirname $f); cp -r $R/$f $C/$f; done
ln -s $R/media/referencje $C/media/referencje; ln -s $R/media/grafika_wyniki $C/media/grafika_wyniki
CS=$C/$S
sed -i 's/^ECHO_259_KOMPLET_REFERENCJI = None/ECHO_259_KOMPLET_REFERENCJI = "TEST (kopia w scratchpadzie)"/' $CS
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
P3="--generuj --pilot --fix-z G --limit-usd 0.30 --tylko UJ8-16_START,UJ9-16_START"   # UJ8-02 ponad limit slow
# U4: nieudane wywolanie -> wpis "blad" 0 USD; ponowienie tylko z --ponow
o=$(python3 -I $T/atrapa.py $CS $P3 --awaria); rc=$?
nb=$(python3 -I -c "import json,sys;r=json.load(open(sys.argv[1]));print(len([w for w in r['wpisy'] if w.get('temat')=='SEEDREAM-G' and w.get('status')=='blad' and w['usd']==0]))" $C/media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json)
[ $rc -eq 5 ] && [ "$nb" = "1" ] && [ ! -e $C/media/grafika_seedream/E01_sc7_sc8/wyniki/pilot_g/UJ8-16_START_5.5_v1.png ] && ok "awaria: kod 5, wpis blad 0 USD w rejestrze, brak pliku" || bad "awaria rc=$rc nb=$nb $o"
o=$(python3 -I $T/atrapa.py $CS $P3); rc=$?
[ $rc -eq 2 ] && echo "$o" | grep -q -- "--ponow" && echo "$o" | grep -q "ZADAN: 0" && ok "ponowienie po bledzie bez --ponow: kod 2, 0 zadan" || bad "ponow rc=$rc $o"
python3 -I $T/atrapa.py $CS $P3 --ponow --zrzut $T/zadania.json; rc=$?
ls $C/media/grafika_seedream/E01_sc7_sc8/wyniki/pilot_g/
[ $rc -eq 0 ] && [ $(ls $C/media/grafika_seedream/E01_sc7_sc8/wyniki/pilot_g/*_5.5_v1.png | wc -l) -eq 2 ] && ok "atrapa: 2 pliki pilot_g/<klatka>_5.5_v1.png" || bad "atrapa rc=$rc"
python3 -I - $T/zadania.json $C <<'PY' || FAIL=1
import json, sys
z = json.load(open(sys.argv[1])); r = json.load(open(sys.argv[2] + '/media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json'))
nowe = [w for w in r['wpisy'] if w.get('temat') == 'SEEDREAM-G' and w.get('status') == 'ok']
bl = [w for w in r['wpisy'] if w.get('temat') == 'SEEDREAM-G' and w.get('status') == 'blad']
ok = len(z) == 2 and all(x['auth'] == 'Bearer proxy-injected' and x['model'] == 'dola-seedream-5-5-261028' and x['n_img'] == 3 for x in z) \
     and all(x['prompt_start'].startswith('MODE:') for x in z) \
     and len(nowe) == 2 and len(bl) == 1 and all(len(w['sha256']) == 64 for w in nowe) \
     and abs(sum(w['usd'] for w in nowe + bl) - 0.118) < 1e-9
print('OK  ' if ok else 'FAIL', 'atrapa --ponow: 2 zadania, Bearer proxy-injected, model 5.5, 3 obrazy/zadanie; rejestr +2 wpisy ok z SHA '
      '(0.118 USD) obok 1 wpisu blad (0 USD)')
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
sed -i 's/^LIMIT_SLOW = 550$/LIMIT_SLOW = 5000/' $CS
o=$(python3 -I $T/atrapa.py $CS --generuj --pilot --fix-z G --limit-usd 0.30 --tylko UJ8-17_START); rc=$?
[ $rc -eq 2 ] && echo "$o" | grep -q "spoza listy: UJ8-17_START" && echo "$o" | grep -q "ZADAN: 0" && ok "klatka spoza listy PILOT (UJ8-17): kod 2" || bad "lista pilota rc=$rc $o"
# repo nietkniete
[ ! -d $R/media/grafika_seedream/E01_sc7_sc8/wyniki/pilot_g ] && ok "repo: brak wyniki/pilot_g (nic nie wygenerowano)" || bad "pilot_g w repo"
echo "WYNIK: $([ $FAIL -eq 0 ] && echo WSZYSTKIE OK || echo SA BLEDY)"
exit $FAIL
