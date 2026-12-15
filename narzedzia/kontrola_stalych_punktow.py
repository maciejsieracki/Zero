"""Pomiar nieruchomych obszarów w pojedynczym planie. Wymaga opencv-python."""
import argparse
import json
import cv2 as cv

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("film")
parser.add_argument("start", type=int)
parser.add_argument("stop", type=int, help="pierwsza klatka poza zakresem")
parser.add_argument("obszary", nargs="+", help="nazwa:x:y:szerokosc:wysokosc")
parser.add_argument("--prog", type=float, default=2)
args = parser.parse_args()
cap = cv.VideoCapture(args.film)
if not cap.isOpened() or not 0 <= args.start < args.stop <= cap.get(cv.CAP_PROP_FRAME_COUNT):
    parser.error("WAIT — brak filmu lub niepełny zakres")
cap.set(cv.CAP_PROP_POS_FRAMES, args.start)
items = {}
for spec in args.obszary:
    label, *coords = spec.split(":")
    x, y, w, h = map(int, coords)
    if label in items or min(x, y) < 0 or min(w, h) < 4:
        parser.error("Błędny obszar " + spec)
    items[label] = dict(box=(x,y,w,h), max_px=0, frame=args.start, min_score=1)
for i in range(args.start, args.stop):
    ok, frame = cap.read()
    if not ok:
        parser.error("WAIT — błąd odczytu klatki " + str(i))
    for label, item in items.items():
        x,y,w,h = item["box"]
        if i == args.start:
            patch = frame[y:y+h, x:x+w].copy()
            if patch.shape[:2] != (h,w) or max(cv.meanStdDev(patch)[1].ravel()) < 4:
                parser.error("WAIT — brak czytelnego wzorca " + label)
            item["pattern"] = patch
        left, top = max(x-48,0), max(y-48,0)
        area = frame[top:y+h+48,left:x+w+48]
        scores = cv.matchTemplate(area,item["pattern"],cv.TM_CCOEFF_NORMED)
        _,score,_,(u,v) = cv.minMaxLoc(scores)
        dist = round(((left+u-x)**2+(top+v-y)**2)**0.5,2)
        if dist > item["max_px"]:
            item.update(max_px=dist, frame=i)
        item["min_score"] = min(item["min_score"],round(score,4))
cap.release()
code = 0
for item in items.values():
    del item["pattern"]
    if item["min_score"] < 0.85:
        item["result"] = "WAIT"
        code = max(code,1)
    elif item["max_px"] > args.prog:
        item["result"] = "FAIL"
        code = 2
    else:
        item["result"] = "PASS"
print(json.dumps(dict(input=vars(args),results=items),ensure_ascii=False))
raise SystemExit(code)
