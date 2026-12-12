#!/usr/bin/env python3 -I
"""DRY-RUN klipu UJ9-13 (koncowka, ECHO-384/386): buduje cialo zadania i kontrole. ZADNYCH zadan sieciowych, zadnego klucza.
Uruchom z korzenia repo: python3 -I media/E01_sc8/dryrun_UJ9-13_koncowka.py [wersja_klatki=v1]  (nie nadpisuje plikow)"""
import sys, os, json, hashlib, base64
from PIL import Image
sys.path.insert(0, 'media/E01_wspolne')
import bramka_klatek as BR

VER = sys.argv[1] if len(sys.argv) > 1 else 'v1'
D = 'media/E01_sc8/klatki_koncowka/'
START = D + f'UJ9-13_START_kl1438_lokalny_{VER}.png'
KONIEC = 'media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/UJ9-14_START_5.5_r1_lokalny.png'
KONIEC_SHA = '8346eb207cfdb3456005c54d1f7619fd44dfddec2f65121990f3de752f476370'
OUT = D + f'UJ9-13_klip_r4_DRYRUN_{VER}.json'
if os.path.exists(OUT): sys.exit('istnieje, nie nadpisuje: ' + OUT)
MODEL = 'Seedance Flash 480p (nazwa opisowa; wlasciwa wartosc pola dostarcza spec generatora, nie ten szkic)'
USD_S, DUR, RUNDY = 0.0675, 6, 3

def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
assert sha(KONIEC) == KONIEC_SHA

# okna ust (v8: 'Pewnie zaklocenia.' 60,3-61,2 s; klip startuje w 59,92 s v8): lokalnie 0,38-1,28 s. 'Tak.' (59,3-59,8) jest przed klipem.
OKNO = (0.38, 1.28)
PROMPT = (
 "Modern Japanese anime style, clean line art, soft cel shading, detailed hand-painted anime background. Polish power grid dispatch control room (PSE), Warsaw, present day, afternoon: cool working light of the room plus warm streaks of afternoon sunlight from the large windows. "
 "The first frame is given as an image: keep EXACTLY that room, light, people and props; continue from it naturally. The last frame is also given as an image: the clip ends exactly on that frame (wider view, Marta standing at the LEFT end of the long console desk, next to an empty pushed-back chair). "
 "Marta as in the first frame: dark brown hair pinned LOW in a loose bun with a few loose strands framing the face, a loose dark graphite zip-up jacket with a stand-up collar, dark T-shirt under it, dark straight trousers, dark shoes. "
 "The desk immediately LEFT of her in the first frame is EMPTY: nobody sits there, continuous desktop, the desk phone stands at the left end of it; nobody sits down there at any time. Every other desk is occupied by a SEATED operator working calmly, nobody in the background stands up, walks, enters or leaves. EXACTLY ONE person in the foreground, nobody close to the camera. Tomek is NOT in the frame. "
 f"Second by second: 0-{OKNO[0]:.2f} s she stands looking to the left, lips closed; speaking window {OKNO[0]:.2f}-{OKNO[1]:.2f} s: very calmly, too calmly; {OKNO[1]:.2f}-1.9 s her eyes slide to the side, lips closed; "
 "1.9-5.6 s ONE continuous calm walk towards frame-LEFT along the console (never to the right, never turning back, no stop, no jump, no cut), while the camera very slowly and smoothly pulls back and widens so that the framing flows into the last frame; 5.6-6.0 s she stands still exactly as in the last frame. "
 f"LIP-SYNC RULE: Marta moves the lips ONLY inside the speaking window {OKNO[0]:.2f}-{OKNO[1]:.2f} s; before and after it the lips are closed and still; everybody else keeps the lips closed the whole clip. Polish dialogue (the voice is added in editing). No tears, no trembling lips, no melodramatic gestures. "
 "PHYSICAL RULE: desks, chairs, the cabinet and the desk phones are solid; every person walks around them, nobody passes through furniture or another person. Every person has exactly ONE head, two arms, two legs and five fingers on each hand. No bowing. No cut inside the clip, no transition. No background music, no on-screen text, no readable letters or numbers anywhere on monitors, keys, phones, the cabinet or the video wall, no logos.")

def img_info(p):
    im = Image.open(p)
    return {'plik': p, 'sha256': sha(p), 'rozmiar': list(im.size), 'base64_znakow': len(base64.b64encode(open(p, 'rb').read()))}

body_szkic = {'model': MODEL, 'content': ['<text: prompt_en>', {'image_url': 'data:image/png;base64,<...>', 'role': 'first_frame'},
              {'image_url': 'data:image/png;base64,<...>', 'role': 'last_frame'}],
              'resolution': '480p', 'ratio': 'adaptive', 'duration': DUR, 'generate_audio': False, 'watermark': False}
# bramka: klatka startowa bez odbioru -> odmowa (oczekiwana przed EVAL)
clip = {'id': 'UJ9-13', 'tryb_klatek': 'pierwsza + ostatnia'}
odm = BR.bramka(clip, 'docs/produkcja/wideo/KARTY_UJEC_scena6.md', 'UJ9')
rej = json.load(open('media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json'))
wyd_echo384 = round(sum(w.get('usd', 0) for w in rej['wpisy'] if 'ECHO-384' in json.dumps(w, ensure_ascii=False)), 4)
res = {'tryb': 'DRY-RUN (bez sieci, bez klucza, 0 USD)', 'echo': 'ECHO-384/386',
       'start': img_info(START), 'koniec_ostatnia_klatka': img_info(KONIEC),
       'prompt_en': PROMPT, 'slow_prompt': len(PROMPT.split()), 'okno_ust_Marta_s': list(OKNO),
       'audio_S06_008': {'Tak.': 'v8 59,3-59,8 s (przed startem klipu 59,92 s; bez ruchu ust w klipie)', 'Pewnie zaklocenia.': f'v8 60,3-61,2 s = klip {OKNO[0]}-{OKNO[1]} s'},
       'ciało_zadania_szkic': body_szkic,
       'koszt_rundy_usd': round(DUR*USD_S, 4), 'max_rund': RUNDY, 'koszt_max_usd': round(DUR*USD_S*RUNDY, 4), 'limit_usd': 1.30,
       'wydano_dotad_w_ECHO384_usd': wyd_echo384,
       'bramka_klatek_odmowa_oczekiwana_do_EVAL': odm}
json.dump(res, open(OUT, 'w'), ensure_ascii=False, indent=1)
print(OUT); print(json.dumps({k: res[k] for k in ('koszt_rundy_usd', 'koszt_max_usd', 'wydano_dotad_w_ECHO384_usd', 'bramka_klatek_odmowa_oczekiwana_do_EVAL')}, ensure_ascii=False, indent=1))
