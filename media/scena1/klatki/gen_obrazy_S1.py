#!/usr/bin/env python3
"""Klatki startowe poprawki sceny z Karolina i Michalem (przytulenie, ECHO-146), Seedream 5.5 (edycja).
Uzycie (z katalogu media/scena1): ARK_API_KEY=proxy-injected python3 -I klatki/gen_obrazy_S1.py ID [ID...]"""
import base64, json, os, sys, urllib.request, urllib.error
BASE = 'https://ark.ap-southeast.bytepluses.com/api/v3/images/generations'
MODEL = 'dola-seedream-5-5-261028'
P = '../referencje/postacie/'
ANIME = ('Modern Japanese anime style, clean line art, soft cel shading, detailed hand-painted anime background, same style '
         'as the first input image. Warm golden morning light. No text, letters or logos. ')
HUG = ('Michal (LEFT, the same young man as in the Michal input image, same face, the same light yellow cable-knit sweater with '
       'the green cartoon dinosaur wearing glasses on the chest) puts his LEFT arm around Karolina\'s shoulders and holds her '
       'close. Karolina (RIGHT, the same young woman as in the Karolina input image, same face, long dark brown hair, the same '
       'olive-green jacket over a white top, light trousers) is snuggled against him: her body leans into his side, her head '
       'rests lightly against his shoulder, and her RIGHT hand lies flat on his chest NEXT TO the dinosaur patch, so the whole '
       'dinosaur stays clearly visible. They sit close together on the low stone wall, relaxed and natural, warm soft smiles, '
       'looking at each other. EXACTLY TWO people, each once, both hands of each visible and anatomically correct. ')
REF = [P + 'MICHAL_22_glowny.jpg', P + 'KAROLINA_19_glowny.jpg']
J = {
 'S1-K02_start_v2': (['klatki/S1-K02_klatka0_stara.jpg'] + REF, '1708x960',
   'Edit the first image: keep EXACTLY the same street, buildings, light, camera, lens and framing (medium two-shot, static, '
   'the low stone wall in the foreground). The ONLY change is their pose: ' + HUG + ANIME),
 'S1-K04_start_v2': (['klatki/S1-K04_klatka0_stara.jpg'] + REF, '1708x960',
   'Edit the first image: keep EXACTLY the same background (the light building wall with windows), light, camera, lens and '
   'framing (medium two-shot, static, both seen from the knees up on the stone wall). The ONLY change is their pose: ' + HUG +
   'Karolina looks down at his sweater with a curious, teasing little smile. ' + ANIME),

 'S1-K03_start_v2': (['klatki/S1-K03_klatka0_stara.jpg', 'klatki/S1-K04_start_v2.jpg', P + 'KAROLINA_19_glowny.jpg'], '1708x960',
   'Close-up insert, the same camera distance, light, soft blurred street background and style as the first image: Michal\'s chest '
   'in the pale yellow cable-knit sweater with the green cartoon dinosaur wearing round glasses, his chin at the top edge, face '
   'out of frame. BUT now they sit in the same warm hug as in the second image: Karolina is snuggled against his chest from the '
   'RIGHT side of the frame - her long dark brown hair and the side of her head rest against his chest and shoulder at the '
   'upper RIGHT of the frame, her olive-green jacket sleeve visible; Michal\'s arm around her. Karolina\'s LEFT hand (green '
   'jacket cuff) rests close to the dinosaur, her fingers about to gently pinch the knitted sweater right next to the dinosaur, '
   'the whole dinosaur clearly visible, not covered. NOT an arm reaching in from far away: she is right there, leaning on him. '
   'EXACTLY TWO people, only these parts visible, one hand of Karolina in frame, anatomically correct. ' + ANIME),

 'S1-K03_start_v3': (['klatki/S1-K03_start_v2.jpg'], '1708x960',
   'Edit the image: keep EXACTLY the same close-up, camera, light, background, sweater, dinosaur, Karolina\'s hair, jacket and '
   'Michal\'s arm. The ONLY change is Karolina\'s hand: she no longer pinches or grabs the sweater. Her LEFT hand now rests '
   'softly and flat on the knitted sweater right next to the dinosaur, the fingertips gently touching the knit, relaxed, as if '
   'tenderly stroking it with her fingers; the fabric is smooth, NOT pulled or gathered. The whole dinosaur stays clearly '
   'visible, not covered. One hand of Karolina in frame, five fingers, anatomically correct. ' + ANIME),
}
def gen(i):
    ins, size, prompt = J[i]
    imgs = ['data:image/jpeg;base64,' + base64.b64encode(open(p, 'rb').read()).decode() for p in ins]
    body = {'model': MODEL, 'prompt': prompt, 'size': size, 'response_format': 'b64_json', 'watermark': False, 'image': imgs}
    req = urllib.request.Request(BASE, data=json.dumps(body).encode(), headers={'Content-Type': 'application/json',
          'Authorization': 'Bearer ' + os.environ.get('ARK_API_KEY', 'proxy-injected')})
    try:
        r = json.loads(urllib.request.urlopen(req, timeout=300).read())
    except urllib.error.HTTPError as e:
        print(i, 'HTTP', e.code, e.read().decode()[:400]); return
    out = 'klatki/' + i
    open(out + '.jpg', 'wb').write(base64.b64decode(r['data'][0]['b64_json']))
    json.dump({'prompt': prompt, 'size': size, 'inputs': ins, 'usage': r.get('usage')}, open(out + '.meta.json', 'w'), indent=1)
    print(i, 'OK', r.get('usage'))
if __name__ == '__main__':
    for i in sys.argv[1:]: gen(i)
