#!/usr/bin/env python3
"""Klatki startowe wstawki T-10 (studio informacyjne, Prezenterka), Seedream 5.5 (edycja z obrazami wejsciowymi). ECHO-145.
Uzycie (z katalogu media/wstawkaT10): ARK_API_KEY=proxy-injected python3 -I klatki/gen_obrazy_T10.py ID [ID...]
Kazdy obraz: klatki/<ID>.jpg + klatki/<ID>.meta.json (prompt, wejscia, usage)."""
import base64, json, os, sys, urllib.request, urllib.error
BASE = 'https://ark.ap-southeast.bytepluses.com/api/v3/images/generations'
MODEL = 'dola-seedream-5-5-261028'
P, M = '../referencje/postacie/', '../referencje/miejsca/'
ANIME = ('Modern Japanese anime style, clean line art, soft cel shading, detailed hand-painted anime background, same style '
         'as the input images. Present day, cool professional studio light. No text, letters, numbers, logos or captions '
         'anywhere, the background wall shows only abstract blue shapes. ')
PREZ = ('The news anchor (35-40, the same woman as in the anchor input images, same face): shoulder-length layered auburn '
        'brown hair, green-brown eyes, a dark chocolate-brown blouse, small earrings, light natural make-up, calm professional '
        'face, mouth closed. ')
STUDIO = ('The same TV news studio as in the studio input images: large blue abstract video wall behind, a white-topped '
          'navy blue anchor desk, dark studio floor, soft light from studio lamps above. ')
REF = [P + 'PREZENTERKA_35_40_glowny.jpg', P + 'PREZENTERKA_35_40_3_4_prawo.jpg']
J = {
 'T10-01_start': (REF + [M + 'M08_STUDIO_TV_INFORMACYJNE_widok_N.jpg'], '1708x960',
   'Wide static shot of a TV news studio, camera straight on at the anchor desk, eye level, like a broadcast wide shot. ' + STUDIO +
   PREZ + 'She sits behind the middle of the desk, upper body above the desk top, hands resting on a few sheets of paper on '
   'the desk, looking straight into the camera. EXACTLY ONE person. ' + ANIME),
 'T10-02_start': (REF + [M + 'M08_STUDIO_TV_INFORMACYJNE_widok_N.jpg'], '1708x960',
   'Medium shot (from the waist up) of a TV news anchor at her desk, camera straight on, eye level, static, like a broadcast '
   'news frame; she is centred in the frame with free space above her head. ' + PREZ + 'She sits behind the desk, forearms '
   'on the desk top, hands resting on a few sheets of paper, looking straight into the camera. Behind her the blue abstract '
   'video wall of the studio, slightly out of focus. ' + STUDIO + 'EXACTLY ONE person. ' + ANIME),
 'T10-03_start': (REF + [M + 'M08_STUDIO_TV_INFORMACYJNE_widok_N.jpg'], '1708x960',
   'Close-up of the face and shoulders of a TV news anchor, camera straight on, eye level, static, like a broadcast close-up. ' +
   PREZ + 'She looks straight into the camera, composed, serious but calm, concern held under control. Behind her the blue '
   'abstract video wall, out of focus. EXACTLY ONE person. ' + ANIME),
 'T10-04_start': (REF + [M + 'M08_STUDIO_TV_INFORMACYJNE_widok_W.jpg'], '1708x960',
   'Medium shot (from the waist up) of the same TV news anchor at the same desk, now seen by a SECOND studio camera placed '
   'about 40 degrees to her LEFT side: the desk runs diagonally through the frame and she is seen in three-quarter view, '
   'her body turned slightly to the camera on the RIGHT of the frame. ' + PREZ + 'Her hands lie on the sheets of paper on the '
   'desk; she looks to the RIGHT of the frame (towards the main camera, off-screen), just before turning to this camera. '
   'Behind her the blue abstract video wall. ' + STUDIO + 'EXACTLY ONE person. ' + ANIME),
}
def gen(i):
    ins, size, prompt = J[i]
    imgs = ['data:image/jpeg;base64,' + base64.b64encode(open(p, 'rb').read()).decode() for p in ins]
    body = {'model': MODEL, 'prompt': prompt, 'size': size, 'response_format': 'b64_json', 'watermark': False,
            'image': imgs[0] if len(imgs) == 1 else imgs}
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
