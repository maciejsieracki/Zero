import sys, os, json
sys.path.insert(0, '/home/user/Zero/narzedzia/zero_gen')
import seedream_client as sd, seedance_client as sc
R = '/home/user/Zero/media/referencje/postacie/MARTA_38_glowny.jpg'
P = ("Edit Image 1. Keep EXACTLY the same camera position, framing, room, desks, chairs, monitors, wall screen with the green map of Poland, "
     "windows, ceiling, glass door on the right edge, light and anime style of Image 1; every desk and chair stays exactly where it is. "
     "Change ONLY the woman: remove the seated woman. CHAIRS: at the right end of the front desk row there are TWO office chairs exactly as in Image 1, "
     "at exactly the same positions: the LEFT one (the chair the woman sits on in Image 1) is now EMPTY and pushed in under the desk, nothing on it; "
     "the RIGHT one keeps the black backpack hanging on it, unchanged. Keep the same number of chairs as in Image 1. Marta (the woman from Image 2: about 38, dark brown hair "
     "loosely tied back, dark charcoal zip-up jacket, dark top, dark trousers) now STANDS on the empty floor in the lower right part of the frame, "
     "just inside the glass door on the right, about three meters in front of her empty chair, with nothing between her and the chair, "
     "full body visible, feet on the floor, holding a few printed report pages in her right hand, her body turned toward her desk. "
     "Nobody else is added, nothing else changes. No text, no logos.")
body = sd.build_request(sd.DEFAULT_SEEDREAM_MODEL, P, '1708x960',
                        [sd.data_url_jpeg(open('koniec_1708.jpg','rb').read()), sd.data_url_jpeg(open(R,'rb').read())])
c = sd.SeedreamClient(os.environ.get('ARK_BASE_URL', sc.DEFAULT_ARK_BASE_URL), os.environ['ARK_API_KEY'], model=sd.DEFAULT_SEEDREAM_MODEL)
raw, usage = c.generate(body)
open(sys.argv[1], 'wb').write(raw); print(json.dumps(usage))
