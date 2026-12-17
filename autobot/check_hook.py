"""Local preflight for ZERO. No network, dispatch, or image generation."""
import json
import re
import sys
from pathlib import Path

def check(ok, msg):
    if not ok:
        raise ValueError(msg)

def routes(events):
    check(isinstance(events, list) and events, "Expected nonempty JSON array")
    result = {}
    for e in events:
        check(isinstance(e, dict), "Expected object")
        for field in ("id","stage","result","operator","actor","criteria","evidence"):
            check(isinstance(e.get(field), str) and e[field].strip(), field)
        key = e["id"]
        check(re.fullmatch(r"S1[2-5]-[A-Za-z0-9_-]+", key) and key not in result, key)
        n = e.get("revision")
        check(type(n) is int and 0 <= n <= 5, "revision")
        check(e.get("generation") is False, "This preflight only handles generation=false")
        notes = e.get("notes")
        check(isinstance(notes,list) and all(isinstance(x,str) and x.strip() for x in notes), "notes")
        s, r = e["stage"], e["result"]
        check(s in ("OPERATOR","OBRONA","EVAL","FC"), "stage")
        check(r in (("DONE","BLOCK") if s in ("OPERATOR","OBRONA") else ("PASS","PWN","FAIL","BLOCK")), "result")
        if s in ("OPERATOR","OBRONA"):
            check(e["actor"] == e["operator"], "Wrong operator")
        else:
            check(isinstance(e.get("evaluator"),str) and e["evaluator"].strip() and e["evaluator"] != e["operator"], "Independent evaluator required")
            if s == "EVAL":
                check(e["actor"] == e["evaluator"], "Wrong evaluator")
            else:
                check(e["actor"] not in (e["operator"],e["evaluator"]), "Independent FC required")
        if r == "BLOCK":
            dest = "BLOCK"
        elif notes or r in ("PWN","FAIL"):
            dest = "BLOCK" if n == 5 else "OBRONA"
        else:
            dest = {"OPERATOR":"EVAL","OBRONA":"EVAL","EVAL":"FC","FC":"INTEGRACJA"}[s]
        result[key] = dest
    return result

if __name__ == "__main__":
    try:
        for key,dest in routes(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))).items():
            print("ROUTE",key,dest)
    except (ValueError,IndexError,OSError) as exc:
        sys.exit("STOP: "+str(exc))
