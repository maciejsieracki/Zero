"""Testy polecen `obraz` i `podglad` (ZERO-INTEG-002) na LOKALNYM serwerze HTTP udajacym
`/images/generations` (BytePlus ModelArk, Seedream 5.5).

Zadnych realnych polaczen, kont ani kluczy: klucz w testach to znacznik testowy (ARK_KEY), a serwer
nasluchuje wylacznie na 127.0.0.1. Testy `podglad` uzywaja syntetycznych obrazow z ffmpeg i sa
pomijane z komunikatem, gdy ffmpeg nie jest dostepny.

Uruchomienie (z katalogu narzedzia/zero_gen), razem ze starymi testami INTEG-001:
    python3 -I -m unittest discover -s tests -v
albo tylko ten plik:
    python3 -I tests/test_obraz.py -v
"""

import base64
import contextlib
import hashlib
import io
import json
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
REPO = os.path.dirname(os.path.dirname(ROOT))
if ROOT not in sys.path:  # tryb -I nie dodaje katalogu do sys.path
    sys.path.insert(0, ROOT)

import budget_guard as bg  # noqa: E402
import seedance_client as sc  # noqa: E402
import seedream_client as sd  # noqa: E402
import zero_gen as zg  # noqa: E402

ARK_KEY = "ark-test-SENTINEL-77c1d2e9"
MODEL = "dola-seedream-5-5-261028"
FFMPEG = shutil.which("ffmpeg")
FFPROBE = shutil.which("ffprobe")
HAVE_FF = bool(FFMPEG and FFPROBE)
R01 = os.path.join(REPO, "docs", "produkcja", "referencje", "R01_postacie_E01_anime_spec.json")
R02 = os.path.join(REPO, "docs", "produkcja", "referencje", "R02_miejsca_E01_sc1-10_anime_spec.json")


class FakeClock:
    def __init__(self):
        self.t = time.time()
        self.sleeps = []

    def now(self):
        return self.t

    def sleep(self, s):
        self.sleeps.append(s)
        self.t += s


# ---------------------------------------------------------------------------
# Serwer udajacy POST /api/v3/images/generations
# ---------------------------------------------------------------------------

class MockState:
    def __init__(self):
        self.lock = threading.Lock()
        self.reset()

    def reset(self):
        self.requests = []       # dict: path, method, headers, body, prompt, inputs (bajty obrazow wejsciowych)
        self.script = []         # kolejno zuzywane akcje: "ok", "401", "429", "500", ...
        self.rule = None         # funkcja(req) -> akcja (gdy script pusty)
        self.counter = 0
        self.outputs = []        # bajty zwroconych obrazow w kolejnosci
        self.tokens = 16384
        self.extra_requests = 0  # zadania inne niz POST /images/generations (np. pobieranie URL)


STATE = MockState()
SERVER = None
BASE = ""


def jpeg_bytes(seed):
    """Syntetyczny plik z sygnatura JPEG (FF D8 FF E0 ... FF D9); zawartosc zalezy od seed."""
    return b"\xff\xd8\xff\xe0" + hashlib.sha256(seed.encode()).digest() * 8 + b"\xff\xd9"


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.0"

    def log_message(self, *a):
        pass

    def _send(self, code, body, extra=None):
        if isinstance(body, (dict, list)):
            body = json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        with STATE.lock:
            STATE.extra_requests += 1
        self._send(200, b"x")

    def do_POST(self):
        n = int(self.headers.get("Content-Length") or 0)
        raw = self.rfile.read(n) if n else b""
        try:
            body = json.loads(raw.decode("utf-8"))
        except ValueError:
            body = {}
        imgs = body.get("image")
        imgs = [] if imgs is None else ([imgs] if isinstance(imgs, str) else list(imgs))
        inputs = []
        for im in imgs:
            try:
                head, b64 = im.split(",", 1)
                inputs.append(base64.b64decode(b64))
            except Exception:  # noqa: BLE001
                inputs.append(b"")
        req = {"path": self.path, "method": "POST", "headers": {k.lower(): v for k, v in self.headers.items()},
               "body": body, "prompt": body.get("prompt"), "inputs": inputs, "raw_len": len(raw)}
        with STATE.lock:
            STATE.requests.append(req)
            STATE.counter += 1
            counter = STATE.counter
            action = STATE.script.pop(0) if STATE.script else (STATE.rule(req) if STATE.rule else "ok")
        if self.path != "/api/v3/images/generations":
            return self._send(404, {"error": {"code": "NotFound", "message": "zla sciezka"}})
        auth = self.headers.get("Authorization")
        if auth != f"Bearer {ARK_KEY}" or action == "401":
            return self._send(401, {"error": {"code": "AuthenticationError",
                                              "message": f"The API key in the request is wrong: {auth}",
                                              "type": "Unauthorized"}})
        if action == "429":
            return self._send(429, {"error": {"code": "ModelAccountIpmRateLimitExceeded",
                                              "message": "IPM limit", "type": "TooManyRequests"}})
        if action == "500":
            return self._send(500, {"error": {"code": "InternalServerError", "message": "boom",
                                              "type": "InternalServerError"}})
        if action == "modelnotopen":
            return self._send(404, {"error": {"code": "ModelNotOpen", "type": "NotFound",
                                              "message": f"Your account has not activated the model {body.get('model')}."}})
        if action == "sensitive":
            return self._send(400, {"error": {"code": "OutputImageSensitiveContentDetected", "type": "BadRequest",
                                              "message": "The request failed because the output image may contain sensitive information."}})
        if action == "invalid":
            return self._send(400, {"error": {"code": "InvalidParameter", "type": "BadRequest",
                                              "message": "size is invalid"}})
        if action == "drop":
            self.connection.shutdown(socket.SHUT_RDWR)
            return None
        ok_body = {"model": body.get("model"), "created": 1767571200,
                   "usage": {"generated_images": 1, "output_tokens": STATE.tokens, "total_tokens": STATE.tokens,
                             "input_images": len(imgs)}}
        if action == "badb64":
            ok_body["data"] = [{"b64_json": "!!!nie-base64!!!", "size": body.get("size")}]
            return self._send(200, ok_body)
        if action == "emptyb64":
            ok_body["data"] = [{"b64_json": "", "size": body.get("size")}]
            return self._send(200, ok_body)
        if action == "nob64":
            ok_body["data"] = [{"url": BASE + "/files/x.jpg", "size": body.get("size")}]
            return self._send(200, ok_body)
        if action == "itemerror":
            ok_body["data"] = [{"error": {"code": "OutputImageSensitiveContentDetected", "message": "x"}}]
            return self._send(200, ok_body)
        if action == "notjson":
            return self._send(200, b"<html>nie json</html>")
        data = jpeg_bytes(f"{body.get('prompt')}|{counter}|" + "|".join(hashlib.sha256(i).hexdigest() for i in inputs))
        if action == "png":
            data = b"\x89PNG\r\n\x1a\n" + b"\x00" * 64
        with STATE.lock:
            STATE.outputs.append(data)
        ok_body["data"] = [{"b64_json": base64.b64encode(data).decode(), "size": body.get("size")}]
        return self._send(200, ok_body)


def setUpModule():
    global SERVER, BASE
    SERVER = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    SERVER.daemon_threads = True
    BASE = f"http://127.0.0.1:{SERVER.server_address[1]}"
    threading.Thread(target=SERVER.serve_forever, daemon=True).start()


def tearDownModule():
    SERVER.shutdown()
    SERVER.server_close()


# ---------------------------------------------------------------------------
# Pomocnicy
# ---------------------------------------------------------------------------

_DEFAULT = object()


def task(tid, prompt, refs=(), path=_DEFAULT, size="1728x2304", **extra):
    d = {"id": tid, "prompt_en": prompt, "size": size, "reference_ids": list(refs),
         "out_path": f"media/referencje/postacie/{tid}.jpg" if path is _DEFAULT else path}
    d.update(extra)
    return d


def chain_spec():
    """Lancuch trzech poziomow (A -> B -> C), zadanie wielo-referencyjne D i niezalezne E;
    celowo w pomieszanej kolejnosci pliku (C przed A)."""
    return [
        task("C_3", "prompt C", ["B_2"], osoba="Osoba Jeden"),
        task("A_1", "prompt A", [], osoba="Osoba Jeden"),
        task("B_2", "prompt B", ["A_1"], osoba="Osoba Jeden"),
        task("D_multi", "prompt D", ["B_2", "A_1"], osoba="Osoba Jeden"),
        task("E_alone", "prompt E", [], path="media/referencje/miejsca/E_alone.jpg", size="2560x1440",
             miejsce="Miejsce X"),
    ]


class Base(unittest.TestCase):
    def setUp(self):
        STATE.reset()
        self.clock = FakeClock()
        self.tmp = tempfile.mkdtemp(prefix="zero_gen_obraz_")
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        self.out = os.path.join(self.tmp, "ref")
        self.spec_path = self.write_spec(chain_spec())

    def write_spec(self, spec, name="obrazy.json"):
        p = os.path.join(self.tmp, name)
        with open(p, "w", encoding="utf-8") as fh:
            json.dump(spec, fh)
        return p

    def env(self, **extra):
        e = {"PATH": os.environ.get("PATH", ""), "ARK_BASE_URL": BASE + "/api/v3", "ARK_API_KEY": ARK_KEY}
        e.update(extra)
        return {k: v for k, v in e.items() if v is not None}

    def cli(self, *args, env=None, out_root=True, spec=True):
        argv = list(args)
        if spec and "--spec" not in argv and argv[0] in ("obraz", "podglad"):
            argv += ["--spec", self.spec_path]
        if out_root and "--out-root" not in argv:
            argv += ["--out-root", self.out]
        o, e = io.StringIO(), io.StringIO()
        code = zg.main(argv, env=env if env is not None else self.env(), out=o, err=e,
                       sleep=self.clock.sleep, now=self.clock.now)
        return code, o.getvalue(), e.getvalue()

    def run_exec(self, *extra, budget="5", **kw):
        return self.cli("obraz", "--execute", "--budget-usd", budget, *extra, **kw)

    def res(self, tid, folder="postacie", root=None):
        return os.path.join(root or self.out, folder, tid + ".jpg")

    def meta(self, tid, folder="postacie"):
        with open(self.res(tid, folder)[:-4] + ".meta.json", encoding="utf-8") as fh:
            return json.load(fh)

    def read(self, path):
        with open(path, "rb") as fh:
            return fh.read()

    def log_records(self):
        with open(os.path.join(self.out, "zero_gen.log.jsonl"), encoding="utf-8") as fh:
            return [json.loads(l) for l in fh if l.strip()]

    def all_bytes(self, path):
        chunks = []
        for dp, _, fns in os.walk(path):
            for fn in fns:
                chunks.append(self.read(os.path.join(dp, fn)))
        return b"\n".join(chunks)

    def prompts(self):
        return [r["prompt"] for r in STATE.requests]

    def assertNoSecrets(self, *blobs):
        for b in blobs:
            data = b if isinstance(b, bytes) else str(b).encode()
            self.assertNotIn(ARK_KEY.encode(), data, "wyciek sekretu")


# ---------------------------------------------------------------------------
# S-I8: polecenie, graf, kolejnosc topologiczna, bledy specyfikacji (kod 2, bez polaczenia)
# ---------------------------------------------------------------------------

class TestGraph(Base):
    def test_topological_order_and_input_is_previous_result(self):
        code, out, err = self.run_exec()
        self.assertEqual(code, 0, out + err)
        self.assertEqual(self.prompts(), ["prompt A", "prompt B", "prompt C", "prompt D", "prompt E"])
        by_prompt = {r["prompt"]: r for r in STATE.requests}
        out_a, out_b = self.read(self.res("A_1")), self.read(self.res("B_2"))
        self.assertEqual(by_prompt["prompt A"]["inputs"], [])
        self.assertEqual(by_prompt["prompt B"]["inputs"], [out_a])
        self.assertEqual(by_prompt["prompt C"]["inputs"], [out_b])  # lancuch trzech poziomow
        self.assertTrue(by_prompt["prompt A"]["body"].get("image") is None)

    def test_multi_reference_keeps_reference_ids_order(self):
        self.run_exec()
        d = {r["prompt"]: r for r in STATE.requests}["prompt D"]
        self.assertEqual(d["inputs"], [self.read(self.res("B_2")), self.read(self.res("A_1"))])
        self.assertIsInstance(d["body"]["image"], list)
        self.assertEqual(len(d["body"]["image"]), 2)

    def test_single_reference_is_string_and_data_url_jpeg(self):
        self.run_exec()
        b = {r["prompt"]: r for r in STATE.requests}["prompt B"]["body"]
        self.assertIsInstance(b["image"], str)
        self.assertTrue(b["image"].startswith("data:image/jpeg;base64,"))

    def test_dryrun_shows_same_order(self):
        code, out, _ = self.cli("obraz")
        self.assertEqual(code, 0)
        pos = [out.index(x) for x in ["A_1  1728x2304", "B_2  1728x2304", "C_3  1728x2304",
                                      "D_multi  1728x2304", "E_alone  2560x1440"]]
        self.assertEqual(pos, sorted(pos))

    def assert_spec_rejected(self, spec, needle=None):
        p = self.write_spec(spec, "zla.json")
        code, out, err = self.cli("obraz", "--execute", "--budget-usd", "5", "--spec", p)
        self.assertEqual(code, 2, out + err)
        self.assertEqual(STATE.requests, [], "przed polaczeniem nie wolno nic wyslac")
        self.assertFalse(os.path.exists(self.out), "nic nie moze byc zapisane")
        if needle:
            self.assertIn(needle, err)
        self.assertNoSecrets(out, err)
        return err

    def test_cycle_exit2_polish_message(self):
        spec = [task("X1", "p", ["X3"]), task("X2", "p", ["X1"]), task("X3", "p", ["X2"])]
        err = self.assert_spec_rejected(spec, "cykl w grafie referencji")
        self.assertIn("->", err)

    def test_self_reference_is_cycle(self):
        self.assert_spec_rejected([task("X1", "p", ["X1"])], "odwoluje sie samo do siebie")

    def test_missing_reference_id_exit2(self):
        self.assert_spec_rejected([task("X1", "p", ["NIE_MA"])], "brakujace reference_id")

    def test_duplicate_id_exit2(self):
        self.assert_spec_rejected([task("X1", "p", path="a/X1.jpg"), task("X1", "q", path="a/X2.jpg")],
                                  "zdublowane id")

    def test_duplicate_out_path_case_insensitive(self):
        self.assert_spec_rejected([task("X1", "p", path="a/Img.jpg"), task("X2", "q", path="a/img.JPG")],
                                  "zdublowany")

    def test_bad_ids_exit2(self):
        for bad in ("a/b", "..", "a b", "../x", "-x", "", None, 5, "a\\b", ".x"):
            with self.subTest(id=bad):
                spec = [task("OK1", "p"), {"id": bad, "prompt_en": "p", "size": "1728x2304",
                                           "reference_ids": [], "out_path": "x/y.jpg"}]
                self.assert_spec_rejected(spec, "id")

    def test_bad_reference_id_syntax_exit2(self):
        self.assert_spec_rejected([task("X1", "p"), task("X2", "q", ["../X1"])])

    def test_missing_fields_exit2(self):
        for spec in ([{"id": "X1", "size": "1728x2304", "out_path": "a/X1.jpg"}],
                     [{"id": "X1", "prompt_en": "p", "out_path": "a/X1.jpg"}],
                     [{"id": "X1", "prompt_en": "p", "size": "1728x2304"}],
                     [{"id": "X1", "prompt_en": "  ", "size": "1728x2304", "out_path": "a/X1.jpg"}],
                     [{"id": "X1", "prompt_en": "p", "size": "duzy", "out_path": "a/X1.jpg"}]):
            with self.subTest(spec=spec):
                self.assert_spec_rejected(spec)

    def test_bad_container_shapes_exit2(self):
        for spec in ([], {}, {"zadania": []}, "tekst", 5, [1, 2]):
            with self.subTest(spec=spec):
                self.assert_spec_rejected(spec)

    def test_unreadable_spec_exit1_and_invalid_json(self):
        code, _, err = self.cli("obraz", "--spec", os.path.join(self.tmp, "brak.json"))
        self.assertEqual(code, 1)
        bad = os.path.join(self.tmp, "bad.json")
        with open(bad, "w") as fh:
            fh.write("{nie json")
        code, _, err = self.cli("obraz", "--spec", bad)
        self.assertEqual(code, 1)
        self.assertIn("niepoprawny JSON", err)

    def test_object_with_zadania_and_extra_fields_ok(self):
        spec = {"spec_id": "X", "inne": {"a": 1}, "zadania": [dict(t, status_zrodla="x", etap=1, nowe_pole=[1])
                                                               for t in chain_spec()]}
        p = self.write_spec(spec, "obj.json")
        code, out, err = self.cli("obraz", "--spec", p)
        self.assertEqual(code, 0, err)
        self.assertIn("do wygenerowania: 5 z 5", out)

    def test_too_many_reference_images_exit2(self):
        spec = [task(f"R{i}", f"r{i}") for i in range(11)] + [task("BIG", "b", [f"R{i}" for i in range(11)])]
        err = self.assert_spec_rejected(spec, "zbyt wiele obrazow wejsciowych")
        self.assertIn("limit 10", err)

    def test_ten_reference_images_allowed(self):
        spec = [task(f"R{i}", f"r{i}") for i in range(10)] + [task("BIG", "b", [f"R{i}" for i in range(10)])]
        p = self.write_spec(spec, "ten.json")
        code, out, err = self.cli("obraz", "--spec", p)
        self.assertEqual(code, 0, err)

    def test_topo_order_unit_prefers_file_order(self):
        tasks = zg.load_image_spec(self.spec_path)
        self.assertEqual([t["id"] for t in zg.topo_order(tasks)], ["A_1", "B_2", "C_3", "D_multi", "E_alone"])
        with self.assertRaises(ValueError):
            zg.topo_order([{"id": "a", "refs": ["b"], "idx": 0}, {"id": "b", "refs": ["a"], "idx": 1}])


# ---------------------------------------------------------------------------
# S-I9: DRY-RUN, budzet, klucze, sciezki
# ---------------------------------------------------------------------------

class TestSafety(Base):
    def test_dryrun_default_no_network_no_files_no_key_needed(self):
        env = self.env(ARK_API_KEY=None, ARK_BASE_URL="http://127.0.0.1:1/api/v3")  # port zamkniety
        code, out, err = self.cli("obraz", env=env)
        self.assertEqual(code, 0, err)
        self.assertEqual(STATE.requests, [])
        self.assertFalse(os.path.exists(self.out))
        for needle in ("DRY-RUN", "NIEPOTWIERDZONE", "wejsc: 1", "wejsc: 2", "dola-seedream-5-5-261028",
                       "kolejnosc wykonania", "szacunek kosztu"):
            self.assertIn(needle, out)
        self.assertIn("Bearer ***", out)
        self.assertNoSecrets(out, err)

    def test_dryrun_prompt_in_preview_is_shortened_and_no_base64(self):
        spec = chain_spec()
        spec[1]["prompt_en"] = "x" * 3000
        p = self.write_spec(spec, "long.json")
        code, out, _ = self.cli("obraz", "--spec", p)
        self.assertEqual(code, 0)
        self.assertLess(len(out), 12000)

    def test_dryrun_cost_estimate_value(self):
        code, out, _ = self.cli("obraz")
        # 5 obrazow wyjsciowych (0,02-0,035) + 4 wejsciowe (A->B, B->C, B+A->D = 4) po 0,008
        self.assertIn("5 obrazow wyjsciowych + 4 obrazow wejsciowych", out)
        self.assertIn("0.1320-0.2070 USD", out)

    def test_execute_requires_budget(self):
        code, out, err = self.cli("obraz", "--execute")
        self.assertEqual(code, 2)
        self.assertIn("--budget-usd", err)
        self.assertEqual(STATE.requests, [])
        self.assertFalse(os.path.exists(self.out))

    def test_invalid_budget_exit2(self):
        for b in ("0", "-1", "abc", "nan", "inf"):
            with self.subTest(b=b):
                code, _, err = self.cli("obraz", "--budget-usd", b)
                self.assertEqual(code, 2)
        self.assertEqual(STATE.requests, [])

    def test_execute_requires_key(self):
        code, out, err = self.run_exec(env=self.env(ARK_API_KEY=None))
        self.assertEqual(code, 2)
        self.assertIn("ARK_API_KEY", err)
        self.assertEqual(STATE.requests, [])

    def test_budget_preflight_refuses_everything_before_any_request(self):
        code, out, err = self.run_exec(budget="0.05")
        self.assertEqual(code, 3, out + err)
        self.assertEqual(STATE.requests, [])
        self.assertIn("PRZERWANO", out)
        self.assertFalse(os.path.exists(os.path.join(self.out, "postacie")))

    def test_budget_checked_before_each_task_stops_run(self):
        # A 0,035 + B 0,043 = 0,078 miesci sie w 0,10; C (0,043) juz nie
        code, out, err = self.run_exec("--czesciowo", budget="0.10")
        self.assertEqual(code, 3, out + err)
        self.assertEqual(self.prompts(), ["prompt A", "prompt B"])
        self.assertTrue(os.path.isfile(self.res("B_2")))
        self.assertFalse(os.path.exists(self.res("C_3")))
        self.assertIn("przekracza limit", out)

    def test_budget_exactly_enough(self):
        code, out, err = self.run_exec(budget="0.207")
        self.assertEqual(code, 0, out + err)

    def test_keys_never_in_output_log_meta_or_errors(self):
        STATE.script = ["401"]  # serwer w tresci bledu odsyla naglowek Authorization z kluczem
        code, out, err = self.run_exec()
        self.assertEqual(code, 1)
        self.assertNoSecrets(out, err, self.all_bytes(self.out) if os.path.exists(self.out) else b"")
        STATE.reset()
        code, out, err = self.run_exec()
        self.assertEqual(code, 0)
        self.assertNoSecrets(out, err, self.all_bytes(self.out))

    def test_key_is_taken_only_from_env(self):
        self.run_exec()
        self.assertTrue(all(r["headers"].get("authorization") == f"Bearer {ARK_KEY}" for r in STATE.requests))
        with open(os.path.join(ROOT, "seedream_client.py"), encoding="utf-8") as fh:
            src = fh.read()
        self.assertNotIn("ark-test-SENTINEL", src)

    def bad_path_spec(self, path):
        return [task("OK1", "p", path="a/OK1.jpg"), task("BAD", "q", path=path)]

    def test_out_path_attacks_exit2(self):
        for bad in ("/etc/passwd.jpg", "C:/Windows/x.jpg", "c:x.jpg", "../x.jpg", "a/../../x.jpg", "a/./b.jpg",
                    "a//b.jpg", "a\\b.jpg", "media/referencje/../../x.jpg", "x\x00.jpg", ".jpg", "x.png", "x",
                    "podglad/x.jpg", "a/.hidden/x.jpg", "a/ b/x.jpg", "~/x.jpg", "/", "", None, 5, ["a"]):
            with self.subTest(out_path=bad):
                p = self.write_spec(self.bad_path_spec(bad), "atak.json")
                code, out, err = self.run_exec("--spec", p)
                self.assertEqual(code, 2, f"{bad!r}: {out}{err}")
                self.assertEqual(STATE.requests, [])
                self.assertFalse(os.path.exists(self.out))

    def test_out_root_attacks_exit2(self):
        for bad in ("../x", "a/../b", "a\\..\\b", "", "  ", "x\x00y"):
            with self.subTest(out_root=bad):
                code, out, err = self.cli("obraz", "--out-root", bad, out_root=False)
                self.assertEqual(code, 2, f"{bad!r}: {out}{err}")
        self.assertEqual(STATE.requests, [])

    def test_symlinked_subdirectory_to_outside_exit2(self):
        outside = os.path.join(self.tmp, "poza")
        os.makedirs(outside)
        os.makedirs(self.out)
        try:
            os.symlink(outside, os.path.join(self.out, "postacie"))
        except (OSError, NotImplementedError):
            self.skipTest("brak dowiazan symbolicznych")
        code, out, err = self.run_exec()
        self.assertEqual(code, 2, out + err)
        self.assertEqual(STATE.requests, [])
        self.assertEqual(os.listdir(outside), [])

    def test_symlinked_result_file_to_outside_exit2(self):
        outside = os.path.join(self.tmp, "poza.jpg")
        os.makedirs(os.path.join(self.out, "postacie"))
        try:
            os.symlink(outside, self.res("A_1"))
        except (OSError, NotImplementedError):
            self.skipTest("brak dowiazan symbolicznych")
        code, out, err = self.run_exec()
        self.assertEqual(code, 2, out + err)
        self.assertEqual(STATE.requests, [])
        self.assertFalse(os.path.exists(outside))

    def test_symlink_created_between_plan_and_write_is_caught(self):
        """Dowiazanie podstawione PO planowaniu (tuz przed zapisem) nie przechodzi inside_out."""
        outside = os.path.join(self.tmp, "poza2")
        os.makedirs(outside)
        os.makedirs(self.out)
        real_gen = sd.SeedreamClient.generate

        def evil(client, body):
            raw, usage = real_gen(client, body)
            if body["prompt"] == "prompt A":
                try:
                    os.symlink(outside, os.path.join(self.out, "postacie"))
                except (OSError, NotImplementedError):
                    raise unittest.SkipTest("brak dowiazan symbolicznych")
            return raw, usage

        sd.SeedreamClient.generate = evil
        try:
            code, out, err = self.run_exec()
        finally:
            sd.SeedreamClient.generate = real_gen
        self.assertEqual(code, 2, out + err)
        self.assertEqual(os.listdir(outside), [])

    def test_prefix_media_referencje_is_stripped(self):
        self.run_exec()
        self.assertTrue(os.path.isfile(self.res("A_1")))
        self.assertTrue(os.path.isfile(self.res("E_alone", "miejsca")))
        self.assertFalse(os.path.exists(os.path.join(self.out, "media")))

    def test_in_repo_out_root_needs_explicit_permission(self):
        repo = os.path.join(self.tmp, "repo")
        os.makedirs(os.path.join(repo, ".git"))
        other = os.path.join(repo, "inne_wyniki")
        env = self.env(ZERO_GEN_REPO_ROOT=repo)
        code, out, err = self.run_exec("--out-root", other, env=env, out_root=False)
        self.assertEqual(code, 2, out + err)
        self.assertIn("--allow-repo-out", err)
        self.assertEqual(STATE.requests, [])
        # dry-run w repo: bez bledu, z adnotacja
        code, out, _ = self.cli("obraz", "--out-root", other, env=env, out_root=False)
        self.assertEqual(code, 0)
        self.assertIn("wymaga --allow-repo-out", out)
        # flaga jawna
        code, out, err = self.run_exec("--out-root", other, "--allow-repo-out", env=env, out_root=False)
        self.assertEqual(code, 0, out + err)
        self.assertTrue(os.path.isfile(os.path.join(other, "postacie", "A_1.jpg")))

    def test_default_out_root_media_referencje_allowed_explicitly(self):
        repo = os.path.join(self.tmp, "repo2")
        os.makedirs(os.path.join(repo, ".git"))
        env = self.env(ZERO_GEN_REPO_ROOT=repo)
        code, out, err = self.cli("obraz", env=env, out_root=False)
        self.assertEqual(code, 0, err)
        self.assertIn(os.path.join(repo, "media", "referencje"), out)
        self.assertIn("dozwolony jawnie", out)
        code, out, err = self.run_exec(env=env, out_root=False)
        self.assertEqual(code, 0, out + err)
        self.assertTrue(os.path.isfile(os.path.join(repo, "media", "referencje", "postacie", "A_1.jpg")))
        # podkatalog media/referencje tez jawnie dozwolony; sasiedni media/inne - nie
        code, _, err = self.run_exec("--out-root", os.path.join(repo, "media", "inne"), env=env, out_root=False)
        self.assertEqual(code, 2)

    def test_out_root_symlink_into_repo_is_treated_as_repo(self):
        repo = os.path.join(self.tmp, "repo3")
        os.makedirs(os.path.join(repo, ".git"))
        os.makedirs(os.path.join(repo, "dane"))
        link = os.path.join(self.tmp, "link_do_repo")
        try:
            os.symlink(os.path.join(repo, "dane"), link)
        except (OSError, NotImplementedError):
            self.skipTest("brak dowiazan symbolicznych")
        code, out, err = self.run_exec("--out-root", link, env=self.env(ZERO_GEN_REPO_ROOT=repo), out_root=False)
        self.assertEqual(code, 2, out + err)
        self.assertEqual(STATE.requests, [])

    def test_only_and_unknown_ids(self):
        code, _, err = self.run_exec("--only", "NIE_MA")
        self.assertEqual(code, 2)
        self.assertIn("brak w specyfikacji", err)
        code, _, err = self.run_exec("--only", " , ")
        self.assertEqual(code, 2)
        code, _, err = self.run_exec("--odblokuj", "NIE_MA")
        self.assertEqual(code, 2)
        self.assertEqual(STATE.requests, [])

    def test_only_derived_without_parent_exit2(self):
        code, out, err = self.run_exec("--only", "B_2")
        self.assertEqual(code, 2, out + err)
        self.assertIn("A_1", err)
        self.assertEqual(STATE.requests, [])

    def test_only_derived_with_existing_parent_ok(self):
        self.run_exec("--only", "A_1")
        STATE.requests.clear()
        code, out, err = self.run_exec("--only", "B_2")
        self.assertEqual(code, 0, out + err)
        self.assertEqual(self.prompts(), ["prompt B"])

    def test_limit(self):
        code, out, err = self.run_exec("--limit", "2")
        self.assertEqual(code, 0, out + err)
        self.assertEqual(self.prompts(), ["prompt A", "prompt B"])
        self.assertIn("poza --limit", out)
        STATE.requests.clear()
        code, out, err = self.run_exec("--limit", "2")  # kolejne 2: B i A pominiete z hasha
        self.assertEqual(self.prompts(), ["prompt C", "prompt D"])
        for bad in ("0", "-3"):
            code, _, err = self.cli("obraz", "--limit", bad)
            self.assertEqual(code, 2)

    def test_model_default_flag_env_and_config(self):
        self.run_exec("--only", "A_1")
        self.assertEqual(STATE.requests[0]["body"]["model"], MODEL)
        STATE.reset()
        self.run_exec("--only", "A_1", "--model", "inny-model-1", "--force")
        self.assertEqual(STATE.requests[0]["body"]["model"], "inny-model-1")
        STATE.reset()
        self.run_exec("--only", "A_1", "--force", env=self.env(ZERO_GEN_SEEDREAM_MODEL="model-z-env"))
        self.assertEqual(STATE.requests[0]["body"]["model"], "model-z-env")
        cfg = os.path.join(self.tmp, "cfg.json")
        with open(cfg, "w") as fh:
            json.dump({"seedream_model": "model-z-cfg"}, fh)
        STATE.reset()
        self.run_exec("--only", "A_1", "--force", "--config", cfg)
        self.assertEqual(STATE.requests[0]["body"]["model"], "model-z-cfg")
        code, _, err = self.cli("obraz", "--model", "zly model!")
        self.assertEqual(code, 2)

    def test_blocked_tasks_and_unlock(self):
        spec = chain_spec()
        spec[1]["blokada"] = "Q-10: nie generowac przed zgoda"          # A_1 zablokowane
        p = self.write_spec(spec, "blok.json")
        code, out, err = self.run_exec("--spec", p)
        self.assertEqual(code, 0, out + err)
        self.assertEqual(self.prompts(), ["prompt E"])  # A zablokowane, B, C, D zalezne od A pominiete
        self.assertIn("ZABLOKOWANE", out)
        STATE.reset()
        code, out, err = self.run_exec("--spec", p, "--odblokuj", "A_1")
        self.assertEqual(code, 0, out + err)
        self.assertEqual(self.prompts(), ["prompt A", "prompt B", "prompt C", "prompt D"])

    def test_optional_tasks_can_be_skipped(self):
        spec = chain_spec()
        spec[2]["opcjonalne"] = True                                    # B_2
        p = self.write_spec(spec, "opt.json")
        code, out, err = self.run_exec("--spec", p, "--bez-opcjonalnych")
        self.assertEqual(code, 0, out + err)
        self.assertEqual(self.prompts(), ["prompt A", "prompt E"])


# ---------------------------------------------------------------------------
# S-I10: zgodnosc zapytania z API
# ---------------------------------------------------------------------------

class TestApiShape(Base):
    def test_request_body_matches_sample_and_docs(self):
        code, out, err = self.run_exec("--only", "A_1,E_alone")
        self.assertEqual(code, 0, out + err)
        for r in STATE.requests:
            self.assertEqual(r["path"], "/api/v3/images/generations")
            b = r["body"]
            self.assertEqual(set(b), {"model", "prompt", "size", "response_format", "watermark", "output_format"})
            self.assertEqual(b["model"], "dola-seedream-5-5-261028")
            self.assertEqual(b["response_format"], "b64_json")
            self.assertIs(b["watermark"], False)
            self.assertEqual(b["output_format"], "jpeg")
            self.assertEqual(r["headers"]["content-type"], "application/json")
        self.assertEqual({r["body"]["size"] for r in STATE.requests}, {"1728x2304", "2560x1440"})

    def test_usage_output_tokens_saved_in_meta(self):
        STATE.tokens = 4321
        self.run_exec()
        m = self.meta("A_1")
        self.assertEqual(m["usage_output_tokens"], 4321)
        self.assertEqual(m["usage"]["output_tokens"], 4321)
        self.assertEqual(m["usage"]["input_images"], 0)
        self.assertEqual(self.meta("D_multi")["usage"]["input_images"], 2)

    def test_meta_contents(self):
        self.run_exec()
        m = self.meta("B_2")
        self.assertEqual(m["model"], MODEL)
        self.assertEqual(m["size"], "1728x2304")
        self.assertEqual(m["prompt_sha256"], hashlib.sha256(b"prompt B").hexdigest())
        self.assertEqual(m["reference_ids"], ["A_1"])
        self.assertEqual(m["references"][0]["sha256"], hashlib.sha256(self.read(self.res("A_1"))).hexdigest())
        self.assertEqual(m["sha256"], hashlib.sha256(self.read(self.res("B_2"))).hexdigest())
        self.assertEqual(m["bytes"], len(self.read(self.res("B_2"))))
        self.assertEqual(m["output_format"], "jpeg")
        for k in ("spec_hash", "elapsed_s", "created_at", "estimated_usd_max", "tool_version", "kind"):
            self.assertIn(k, m)
        self.assertIsNone(m["actual_usd"])
        self.assertIn("NIEPOTWIERDZONA", m["actual_usd_note"])

    def test_urls_in_response_are_never_downloaded(self):
        STATE.script = ["nob64"]
        code, out, err = self.run_exec("--only", "A_1")
        self.assertEqual(code, 1)
        self.assertIn("b64_json", out)
        self.assertEqual(STATE.extra_requests, 0)
        self.assertFalse(os.path.exists(self.res("A_1")))

    def test_documented_limits_are_stated(self):
        code, out, _ = self.cli("obraz")
        self.assertIn("limit obrazow wejsciowych: 10", out)
        self.assertIn("odczyt 2026-12-05", out)
        code, out, _ = self.cli("obraz", "--model", "inny-model")
        self.assertIn("NIEPOTWIERDZONE dla tego modelu", out)

    def test_unit_build_request(self):
        b = sd.build_request("m", "p", "2K")
        self.assertNotIn("image", b)
        b = sd.build_request("m", "p", "2K", ["data:image/jpeg;base64,AAAA"])
        self.assertEqual(b["image"], "data:image/jpeg;base64,AAAA")
        b = sd.build_request("m", "p", "2K", ["u1", "u2"])
        self.assertEqual(b["image"], ["u1", "u2"])

    def test_unit_data_url_and_magic(self):
        self.assertTrue(sd.is_jpeg(b"\xff\xd8\xff\xe0abc"))
        for bad in (b"", b"\xff\xd8", b"\x89PNG\r\n\x1a\n", b"GIF89a....", None, "str"):
            self.assertFalse(sd.is_jpeg(bad))
        self.assertTrue(sd.data_url_jpeg(b"\xff\xd8\xff\xe0abc").startswith("data:image/jpeg;base64,"))
        with self.assertRaises(ValueError):
            sd.data_url_jpeg(b"\x89PNG....")

    def test_unit_size_parsing(self):
        self.assertIsNone(sd.parse_size("2K"))
        self.assertEqual(sd.parse_size("1728x2304"), (1728, 2304))
        for bad in ("", "10", "axb", "0x5", "1728*2304", None, 5):
            with self.assertRaises(ValueError):
                sd.parse_size(bad)
        self.assertIsNotNone(sd.size_warning("100x100"))
        self.assertIsNone(sd.size_warning("1728x2304"))

    def test_unit_parse_response(self):
        good = base64.b64encode(b"\xff\xd8\xff\xe0xyz").decode()
        raw, usage = sd.parse_response({"data": [{"b64_json": good}], "usage": {"output_tokens": 7}})
        self.assertEqual((raw, usage["output_tokens"]), (b"\xff\xd8\xff\xe0xyz", 7))
        for bad in ({}, {"data": []}, {"data": [{}]}, {"data": [{"b64_json": ""}]},
                    {"data": [{"b64_json": "@@@"}]}, {"data": [{"b64_json": base64.b64encode(b"PNG!").decode()}]},
                    {"error": {"code": "X", "message": "m"}}, {"data": [{"error": {"code": "Y"}}]}, [], "x"):
            with self.assertRaises(sd.SeedreamError, msg=repr(bad)):
                sd.parse_response(bad)

    def test_unit_estimate_seedream(self):
        e = bg.estimate_seedream(0)
        self.assertEqual((e["usd_min"], e["usd_max"], e["usd"], e["confirmed"]), (0.02, 0.035, 0.035, False))
        e = bg.estimate_seedream(2)
        self.assertAlmostEqual(e["usd_max"], 0.051)
        self.assertAlmostEqual(e["usd_min"], 0.036)
        self.assertIn("NIEPOTWIERDZONE", " ".join(e["notes"]))
        e = bg.estimate_seedream(1, {"usd_per_output_image_max": 0.05, "usd_per_input_image": 0.01})
        self.assertAlmostEqual(e["usd_max"], 0.06)
        for bad in ({"usd_per_input_image": -1}, {"usd_per_output_image_max": "x"}, {"usd_per_input_image": True}):
            with self.assertRaises(ValueError):
                bg.estimate_seedream(1, bad)

    def test_price_override_from_config_changes_estimate(self):
        cfg = os.path.join(self.tmp, "cfg.json")
        with open(cfg, "w") as fh:
            json.dump({"price_override": {"seedream": {"usd_per_output_image_max": 1.0,
                                                       "usd_per_output_image_min": 0.5}}}, fh)
        code, out, _ = self.cli("obraz", "--config", cfg)
        self.assertEqual(code, 0)
        self.assertIn("z konfiguracji", out)
        code, out, _ = self.run_exec("--config", cfg, budget="2")
        self.assertEqual(code, 3)  # 5 x ~1 USD > 2 USD

    def test_config_rejects_secret_like_field(self):
        cfg = os.path.join(self.tmp, "cfg2.json")
        with open(cfg, "w") as fh:
            json.dump({"api_key": "x"}, fh)
        code, _, err = self.cli("obraz", "--config", cfg)
        self.assertEqual(code, 1)
        self.assertIn("sekret", err)


# ---------------------------------------------------------------------------
# S-I11: idempotencja, niewaznosc pochodnych, kontrola wyniku, bledy API, log
# ---------------------------------------------------------------------------

class TestIdempotencyAndErrors(Base):
    def test_second_run_skips_everything(self):
        self.run_exec()
        n = len(STATE.requests)
        before = {t: self.read(self.res(t)) for t in ("A_1", "B_2", "C_3", "D_multi")}
        code, out, err = self.run_exec()
        self.assertEqual(code, 0, out + err)
        self.assertEqual(len(STATE.requests), n)
        self.assertIn("POMINIETO", out)
        self.assertEqual(before, {t: self.read(self.res(t)) for t in before})
        code, out, _ = self.cli("obraz")  # dry-run tez pokazuje pominiecie
        self.assertIn("do wygenerowania: 0 z 5", out)

    def test_force_regenerates_all_and_keeps_prev(self):
        self.run_exec()
        old_a = self.read(self.res("A_1"))
        n = len(STATE.requests)
        code, out, err = self.run_exec("--force")
        self.assertEqual(code, 0, out + err)
        self.assertEqual(len(STATE.requests), n + 5)
        self.assertEqual(self.read(self.res("A_1") + ".prev"), old_a)
        self.assertNotEqual(self.read(self.res("A_1")), old_a)
        self.assertTrue(os.path.isfile(self.res("A_1")[:-4] + ".meta.json.prev"))

    def test_changed_prompt_of_root_invalidates_all_derived(self):
        self.run_exec()
        STATE.requests.clear()
        spec = chain_spec()
        spec[1]["prompt_en"] = "prompt A ZMIENIONY"
        self.write_spec(spec)
        code, out, err = self.run_exec()
        self.assertEqual(code, 0, out + err)
        self.assertEqual(self.prompts(), ["prompt A ZMIENIONY", "prompt B", "prompt C", "prompt D"])  # E bez zmian

    def test_dryrun_predicts_invalidation_of_derived(self):
        self.run_exec()
        code, out, _ = self.cli("obraz")
        self.assertIn("do wygenerowania: 0 z 5", out)
        spec = chain_spec()
        spec[1]["prompt_en"] = "prompt A ZMIENIONY"
        self.write_spec(spec)
        n = len(STATE.requests)
        code, out, _ = self.cli("obraz")
        self.assertIn("do wygenerowania: 4 z 5", out)       # A + B, C, D (E bez zmian)
        self.assertEqual(len(STATE.requests), n)            # dry-run: zero polaczen

    def test_changed_prompt_of_leaf_regenerates_only_leaf(self):
        self.run_exec()
        STATE.requests.clear()
        spec = chain_spec()
        spec[0]["prompt_en"] = "prompt C ZMIENIONY"
        self.write_spec(spec)
        self.run_exec()
        self.assertEqual(self.prompts(), ["prompt C ZMIENIONY"])

    def test_changed_size_and_model_invalidate(self):
        self.run_exec()
        STATE.requests.clear()
        spec = chain_spec()
        spec[4]["size"] = "2K"
        self.write_spec(spec)
        self.run_exec()
        self.assertEqual(self.prompts(), ["prompt E"])
        STATE.requests.clear()
        self.run_exec("--model", "inny-model", "--only", "A_1")
        self.assertEqual(self.prompts(), ["prompt A"])

    def test_replaced_reference_file_invalidates_derived_but_not_itself(self):
        self.run_exec()
        STATE.requests.clear()
        with open(self.res("A_1"), "wb") as fh:           # wlasciciel podmienia zaakceptowany obraz
            fh.write(jpeg_bytes("reczna poprawka"))
        code, out, err = self.run_exec()
        self.assertEqual(code, 0, out + err)
        self.assertEqual(self.prompts(), ["prompt B", "prompt C", "prompt D"])
        by = {r["prompt"]: r for r in STATE.requests}
        self.assertEqual(by["prompt B"]["inputs"], [jpeg_bytes("reczna poprawka")])

    def test_regenerating_root_marks_derived_stale_with_only(self):
        self.run_exec()
        STATE.requests.clear()
        code, out, err = self.run_exec("--only", "A_1", "--force")
        self.assertEqual(code, 0)
        self.assertEqual(self.prompts(), ["prompt A"])
        self.assertIn("NIEAKTUALNE", out)
        for tid in ("B_2", "C_3", "D_multi"):
            self.assertIn(tid, out.split("NIEAKTUALNE")[1])
        STATE.requests.clear()
        code, out, err = self.run_exec()                  # bez --only: pochodne odnowione
        self.assertEqual(self.prompts(), ["prompt B", "prompt C", "prompt D"])

    def test_existing_file_without_meta_is_not_overwritten(self):
        os.makedirs(os.path.join(self.out, "postacie"))
        with open(self.res("A_1"), "wb") as fh:
            fh.write(jpeg_bytes("reczny"))
        code, out, err = self.run_exec()
        self.assertEqual(code, 0, out + err)
        self.assertEqual(self.read(self.res("A_1")), jpeg_bytes("reczny"))
        self.assertIn("bez .meta.json", out)
        self.assertNotIn("prompt A", self.prompts())
        STATE.requests.clear()
        self.run_exec("--force", "--only", "A_1")
        self.assertEqual(self.prompts(), ["prompt A"])
        self.assertEqual(self.read(self.res("A_1") + ".prev"), jpeg_bytes("reczny"))

    def test_corrupted_existing_result_is_regenerated(self):
        self.run_exec()
        STATE.requests.clear()
        with open(self.res("E_alone", "miejsca"), "wb") as fh:
            fh.write(b"")                                   # pusty plik
        with open(self.res("C_3"), "wb") as fh:
            fh.write(b"\x89PNG\r\n\x1a\n" + b"0" * 20)      # nie JPEG
        self.run_exec()
        self.assertEqual(sorted(self.prompts()), ["prompt C", "prompt E"])

    def test_png_response_rejected_and_not_saved(self):
        STATE.script = ["png"]
        code, out, err = self.run_exec("--only", "A_1")
        self.assertEqual(code, 1)
        self.assertIn("PNG", out)
        self.assertFalse(os.path.exists(self.res("A_1")))
        self.assertFalse(os.path.exists(self.res("A_1") + ".part"))

    def test_empty_and_corrupt_base64_rejected(self):
        for action, needle in (("emptyb64", "b64_json"), ("badb64", "Uszkodzony base64"), ("notjson", "JSON"),
                               ("itemerror", "nie zostal wygenerowany")):
            with self.subTest(action=action):
                STATE.reset()
                STATE.script = [action]
                code, out, err = self.run_exec("--only", "A_1")
                self.assertEqual(code, 1, out + err)
                self.assertIn(needle, out)
                self.assertFalse(os.path.exists(self.res("A_1")))
                self.assertFalse(os.path.exists(self.res("A_1")[:-4] + ".meta.json"))

    def test_corrupt_base64_is_not_retried_and_counts_as_possibly_billed(self):
        STATE.script = ["badb64"]
        code, out, _ = self.run_exec("--only", "A_1")
        self.assertEqual(len(STATE.requests), 1)
        self.assertEqual(self.clock.sleeps, [])
        recs = self.log_records()
        self.assertTrue(any(r.get("mogl_byc_rozliczony") for r in recs))

    def test_failed_root_skips_derived_and_run_continues(self):
        STATE.rule = lambda req: "sensitive" if req["prompt"] == "prompt A" else "ok"
        code, out, err = self.run_exec()
        self.assertEqual(code, 1, out + err)
        self.assertEqual(self.prompts(), ["prompt A", "prompt E"])    # B, C, D nie wyslane
        self.assertIn("Filtr tresci", out)
        self.assertIn("blad referencji", out)
        self.assertTrue(os.path.isfile(self.res("E_alone", "miejsca")))

    def test_401_is_fatal_not_retried_and_clear_polish_message(self):
        STATE.script = ["401"]
        code, out, err = self.run_exec()
        self.assertEqual(code, 1)
        self.assertEqual(len(STATE.requests), 1)
        self.assertEqual(self.clock.sleeps, [])
        self.assertIn("ARK_API_KEY", out)
        self.assertIn("401", out)
        self.assertIn("PRZERWANO", out)
        self.assertNoSecrets(out, err, self.all_bytes(self.out))

    def test_wrong_key_gets_401_from_server(self):
        code, out, err = self.run_exec(env=self.env(ARK_API_KEY="zly-klucz-0000"))
        self.assertEqual(code, 1)
        self.assertEqual(len(STATE.requests), 1)
        self.assertNotIn("zly-klucz-0000", out + err + self.all_bytes(self.out).decode("latin-1"))

    def test_model_not_open_message(self):
        STATE.script = ["modelnotopen"]
        code, out, err = self.run_exec()
        self.assertEqual(code, 1)
        self.assertEqual(len(STATE.requests), 1)
        self.assertIn("ModelNotOpen", out)
        self.assertIn("nie jest aktywowany", out)
        self.assertIn(MODEL, out)
        self.assertIn("PRZERWANO", out)

    def test_429_retried_with_exponential_delay_then_success(self):
        STATE.script = ["429", "429", "ok"]
        code, out, err = self.run_exec("--only", "A_1")
        self.assertEqual(code, 0, out + err)
        self.assertEqual(len(STATE.requests), 3)
        self.assertEqual(len(self.clock.sleeps), 2)
        self.assertGreaterEqual(self.clock.sleeps[1], self.clock.sleeps[0])
        self.assertGreaterEqual(self.clock.sleeps[0], 1.0)
        self.assertTrue(any(r["zdarzenie"] == "ponowienie" for r in self.log_records()))
        self.assertIn("[ponowienie]", err)

    def test_5xx_retried_then_success(self):
        STATE.script = ["500", "ok"]
        code, out, err = self.run_exec("--only", "A_1")
        self.assertEqual(code, 0)
        self.assertEqual(len(STATE.requests), 2)

    def test_429_exhausted_is_task_failure_and_three_in_a_row_abort(self):
        STATE.rule = lambda req: "429"
        spec = [task(f"I{i}", f"p{i}", path=f"x/I{i}.jpg") for i in range(5)]
        p = self.write_spec(spec, "niezalezne.json")
        code, out, err = self.run_exec("--spec", p)
        self.assertEqual(code, 1)
        self.assertIn("429", out)
        self.assertEqual(len(STATE.requests), 3 * 5)        # 3 zadania x (1 + 4 ponowienia), potem przerwanie
        self.assertIn("3 bledy z rzedu", out)

    def test_network_drop_after_send_is_not_retried(self):
        STATE.script = ["drop"]
        code, out, err = self.run_exec("--only", "A_1")
        self.assertEqual(code, 1)
        self.assertEqual(len(STATE.requests), 1)
        self.assertIn("nieznany", out)

    def test_invalid_parameter_message_passed_through(self):
        STATE.script = ["invalid"]
        code, out, err = self.run_exec("--only", "A_1")
        self.assertEqual(code, 1)
        self.assertIn("HTTP 400", out)
        self.assertIn("size is invalid", out)

    def test_jsonl_log_without_secrets_or_image_data(self):
        self.run_exec()
        recs = self.log_records()
        kinds = {r["zdarzenie"] for r in recs}
        self.assertTrue({"obraz_przebieg_start", "obraz_start", "obraz_gotowe", "obraz_przebieg_koniec"} <= kinds)
        for r in recs:
            self.assertIn("ts", r)
            self.assertEqual(r["polecenie"], "obraz")
        raw = self.read(os.path.join(self.out, "zero_gen.log.jsonl"))
        self.assertNoSecrets(raw)
        starts = [r for r in recs if r["zdarzenie"] == "obraz_start"]
        self.assertEqual([r["id"] for r in starts], ["A_1", "B_2", "C_3", "D_multi", "E_alone"])
        import re as _re
        self.assertIsNone(_re.search(rb"base64,[A-Za-z0-9+/=]{100,}", raw), "w logu nie ma pelnych obrazow")
        self.assertLess(len(raw), 60000)
        self.run_exec()
        self.assertTrue(any(r["zdarzenie"] == "obraz_pominiety" for r in self.log_records()))

    def test_results_pass_magic_bytes_and_nonzero(self):
        self.run_exec()
        for tid, folder in (("A_1", "postacie"), ("B_2", "postacie"), ("E_alone", "miejsca")):
            data = self.read(self.res(tid, folder))
            self.assertTrue(len(data) > 0 and data[:3] == b"\xff\xd8\xff")
        self.assertFalse([f for dp, _, fs in os.walk(self.out) for f in fs if f.endswith((".part", ".tmp"))])

    def test_interrupted_run_resumes_without_duplicates(self):
        STATE.rule = lambda req: "401" if req["prompt"] == "prompt C" else "ok"
        self.run_exec()                                     # A, B gotowe, C - blad fatalny
        STATE.reset()
        code, out, err = self.run_exec()
        self.assertEqual(code, 0, out + err)
        self.assertEqual(self.prompts(), ["prompt C", "prompt D", "prompt E"])

    def test_keyboard_interrupt_message_exists(self):
        def boom(client, body):
            raise KeyboardInterrupt
        real = sd.SeedreamClient.generate
        sd.SeedreamClient.generate = boom
        try:
            code, out, err = self.run_exec("--only", "A_1")
        finally:
            sd.SeedreamClient.generate = real
        self.assertEqual(code, 1)


# ---------------------------------------------------------------------------
# Rzeczywiste specyfikacje REF-001 / REF-002 (tylko odczyt; pola czytane dynamicznie)
# ---------------------------------------------------------------------------

@unittest.skipUnless(os.path.isfile(R01) and os.path.isfile(R02), "brak specyfikacji R01/R02 w repozytorium")
class TestRealSpecs(Base):
    def test_dryrun_real_specs_parse_and_order(self):
        for path in (R01, R02):
            with open(path, encoding="utf-8") as fh:
                data = json.load(fh)
            items = data if isinstance(data, list) else data["zadania"]
            code, out, err = self.cli("obraz", "--spec", path)
            self.assertEqual(code, 0, err)
            self.assertIn(f"({len(items)} zadan)", out)
            self.assertEqual(STATE.requests, [])
            ids = [t["id"] for t in items]
            tasks = zg.load_image_spec(path)
            order = [t["id"] for t in zg.topo_order(tasks)]
            self.assertEqual(sorted(order), sorted(ids))
            pos = {i: n for n, i in enumerate(order)}
            for t in items:
                for r in t.get("reference_ids", []):
                    self.assertLess(pos[r], pos[t["id"]])

    def test_r01_blocked_tasks_are_not_generated_by_default(self):
        with open(R01, encoding="utf-8") as fh:
            items = json.load(fh)
        blocked = [t["id"] for t in items if t.get("blokada")]
        code, out, err = self.cli("obraz", "--spec", R01)
        self.assertEqual(code, 0, err)
        if blocked:
            self.assertIn("ZABLOKOWANE", out)
            self.assertIn(f"do wygenerowania: {len(items) - len(blocked)} z {len(items)}", out)

    def test_r02_full_run_on_mock_then_idempotent(self):
        code, out, err = self.cli("obraz", "--execute", "--budget-usd", "15", "--spec", R02)
        self.assertEqual(code, 0, out + err)
        with open(R02, encoding="utf-8") as fh:
            items = json.load(fh)["zadania"]
        self.assertEqual(len(STATE.requests), len(items))
        n_files = len([f for dp, _, fs in os.walk(self.out) for f in fs if f.endswith(".jpg")])
        self.assertEqual(n_files, len(items))
        n = len(STATE.requests)
        code, out, err = self.cli("obraz", "--execute", "--budget-usd", "15", "--spec", R02)
        self.assertEqual(code, 0)
        self.assertEqual(len(STATE.requests), n)

    def test_real_specs_do_not_touch_repo(self):
        before = subprocess.run(["git", "-C", REPO, "status", "--porcelain", "--", "media"],
                                capture_output=True, text=True).stdout
        self.cli("obraz", "--spec", R01)
        after = subprocess.run(["git", "-C", REPO, "status", "--porcelain", "--", "media"],
                               capture_output=True, text=True).stdout
        self.assertEqual(before, after)


# ---------------------------------------------------------------------------
# S-I12: podglad (ffmpeg) na obrazach syntetycznych
# ---------------------------------------------------------------------------

def make_jpeg(path, w, h, color="red"):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    subprocess.run([FFMPEG, "-hide_banner", "-loglevel", "error", "-y", "-f", "lavfi", "-i",
                    f"color=c={color}:s={w}x{h}:d=1", "-frames:v", "1", "-f", "image2", path], check=True)


def probe(path):
    raw = subprocess.run([FFPROBE, "-v", "error", "-select_streams", "v:0", "-show_entries",
                          "stream=width,height", "-of", "json", path], capture_output=True, text=True).stdout
    s = json.loads(raw)["streams"][0]
    return s["width"], s["height"]


@unittest.skipUnless(HAVE_FF, "brak ffmpeg/ffprobe: testy podgladu pominiete")
class TestPodglad(Base):
    def make_all(self, skip=()):
        colors = {"A_1": "red", "B_2": "green", "C_3": "blue", "D_multi": "yellow", "E_alone": "purple"}
        for t in chain_spec():
            if t["id"] in skip:
                continue
            w, h = (int(x) for x in t["size"].split("x"))
            folder = "miejsca" if t["id"] == "E_alone" else "postacie"
            make_jpeg(self.res(t["id"], folder), w // 2, h // 2, colors[t["id"]])  # 864x1152 i 1280x720

    def test_preview_and_sheets_created(self):
        self.make_all()
        code, out, err = self.cli("podglad")
        self.assertEqual(code, 0, out + err)
        self.assertEqual(STATE.requests, [])
        pv = os.path.join(self.out, "podglad", "postacie", "A_1.jpg")
        self.assertTrue(os.path.isfile(pv))
        self.assertEqual(max(probe(pv)), 1152)           # mniejszy niz 1280: bez powiekszania
        sheet1 = os.path.join(self.out, "podglad", "plansze", "Osoba_Jeden.jpg")
        sheet2 = os.path.join(self.out, "podglad", "plansze", "Miejsce_X.jpg")
        for s in (sheet1, sheet2):
            self.assertTrue(os.path.isfile(s), s)
            self.assertEqual(self.read(s)[:3], b"\xff\xd8\xff")
        w, h = probe(sheet1)                              # 4 kafelki 480x640 w jednym rzedzie
        self.assertEqual((w, h), (4 * 480, 640))
        txt = self.read(sheet1[:-4] + ".txt").decode()
        self.assertIn("A_1", txt)
        self.assertLess(txt.index("A_1"), txt.index("B_2"))
        self.assertEqual(probe(sheet2), (640, 360))       # jeden kafelek (miejsce, poziomy)

    def test_long_side_limited_to_1280(self):
        spec = [task("BIG1", "p", path="x/BIG1.jpg", size="2560x1440", osoba="O"),
                task("BIG2", "p", path="x/BIG2.jpg", size="1728x2304", osoba="O")]
        p = self.write_spec(spec, "big.json")
        make_jpeg(os.path.join(self.out, "x", "BIG1.jpg"), 2560, 1440)
        make_jpeg(os.path.join(self.out, "x", "BIG2.jpg"), 1728, 2304)
        code, out, err = self.cli("podglad", "--spec", p)
        self.assertEqual(code, 0, out + err)
        self.assertEqual(probe(os.path.join(self.out, "podglad", "x", "BIG1.jpg")), (1280, 720))
        self.assertEqual(probe(os.path.join(self.out, "podglad", "x", "BIG2.jpg")), (960, 1280))

    def test_second_run_reuses_and_missing_images_reported(self):
        self.make_all(skip=("C_3",))
        code, out, err = self.cli("podglad")
        self.assertEqual(code, 0, out + err)
        self.assertIn("brak obrazu", out)
        self.assertIn("C_3", out)
        code, out, err = self.cli("podglad")
        self.assertIn("nowe podglady 0", out)
        self.assertIn("aktualne 4", out)
        code, out, err = self.cli("podglad", "--force")
        self.assertIn("nowe podglady 4", out)

    def test_dry_run_writes_nothing_and_execute_flag_accepted(self):
        self.make_all()
        code, out, err = self.cli("podglad", "--dry-run")
        self.assertEqual(code, 0, err)
        self.assertFalse(os.path.exists(os.path.join(self.out, "podglad")))
        self.assertIn("DRY-RUN", out)
        code, out, err = self.cli("podglad", "--execute")
        self.assertEqual(code, 0, err)
        self.assertTrue(os.path.isdir(os.path.join(self.out, "podglad")))

    def test_only_selects_group_members(self):
        self.make_all()
        code, out, err = self.cli("podglad", "--only", "E_alone")
        self.assertEqual(code, 0, err)
        self.assertTrue(os.path.isfile(os.path.join(self.out, "podglad", "plansze", "Miejsce_X.jpg")))
        self.assertFalse(os.path.exists(os.path.join(self.out, "podglad", "plansze", "Osoba_Jeden.jpg")))

    def test_symlinked_podglad_dir_rejected(self):
        self.make_all()
        outside = os.path.join(self.tmp, "poza_podglad")
        os.makedirs(outside)
        try:
            os.symlink(outside, os.path.join(self.out, "podglad"))
        except (OSError, NotImplementedError):
            self.skipTest("brak dowiazan symbolicznych")
        code, out, err = self.cli("podglad")
        self.assertEqual(code, 2, out + err)
        self.assertEqual(os.listdir(outside), [])

    def test_in_repo_requires_permission(self):
        repo = os.path.join(self.tmp, "repoP")
        os.makedirs(os.path.join(repo, ".git"))
        other = os.path.join(repo, "cos")
        code, out, err = self.cli("podglad", "--out-root", other, env=self.env(ZERO_GEN_REPO_ROOT=repo),
                                  out_root=False)
        self.assertEqual(code, 2, out + err)

    def test_group_name_folding_and_collisions(self):
        self.assertEqual(zg._fold_name("Zofia Wolska-\u0141\u00f3d\u017a"), "Zofia_Wolska-Lodz")
        self.assertEqual(zg._fold_name("///"), "grupa")

    def test_sheet_command_layout(self):
        cmd = zg.build_sheet_command("ffmpeg", ["a.jpg", "b.jpg", "c.jpg"], (480, 640), 2, "o.jpg")
        graph = cmd[cmd.index("-filter_complex") + 1]
        self.assertIn("xstack=inputs=3:layout=0_0|480_0|0_640", graph)
        one = zg.build_sheet_command("ffmpeg", ["a.jpg"], (480, 640), 1, "o.jpg")
        self.assertNotIn("xstack", " ".join(one))


class TestPodgladWithoutFfmpeg(Base):
    def test_missing_ffmpeg_message_and_dry_run_still_works(self):
        env = self.env(PATH=os.path.join(self.tmp, "pusty"))
        real_which = shutil.which
        shutil.which = lambda name, *a, **k: None
        try:
            code, out, err = self.cli("podglad", env=env)
            self.assertEqual(code, 1)
            self.assertIn("brak ffmpeg", err)
            code, out, err = self.cli("podglad", "--dry-run", env=env)
            self.assertEqual(code, 0, err)
            self.assertIn("ffmpeg nie jest dostepny", out)
        finally:
            shutil.which = real_which


# ---------------------------------------------------------------------------
# Poprzednie polecenia dzialaja bez zmian + uruchomienie jako proces (-I)
# ---------------------------------------------------------------------------

class TestRegressionAndProcess(Base):
    def test_previous_commands_still_registered(self):
        parser = zg.build_parser()
        names = set()
        for a in parser._actions:
            if getattr(a, "choices", None):
                names |= set(a.choices)
        for cmd in ("tts", "klip", "status", "pobierz", "anuluj", "kosztorys", "modele", "zloz", "obraz", "podglad"):
            self.assertIn(cmd, names)

    def test_modele_dry_run_unchanged(self):
        code, out, err = self.cli("modele", out_root=False, spec=False)
        self.assertEqual(code, 0, err)
        self.assertIn("Seedance:", out)

    def test_subprocess_isolated_mode_dry_run_exit_codes(self):
        script = os.path.join(ROOT, "zero_gen.py")
        base = [sys.executable, "-I", script, "obraz", "--spec", self.spec_path, "--out-root", self.out]
        env = {k: v for k, v in os.environ.items() if not k.startswith("ARK_")}
        res = subprocess.run(base, capture_output=True, text=True, env=env)
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertIn("DRY-RUN", res.stdout)
        bad = self.write_spec([task("X1", "p", ["X1"])], "cykl.json")
        res = subprocess.run([sys.executable, "-I", script, "obraz", "--spec", bad], capture_output=True,
                             text=True, env=env)
        self.assertEqual(res.returncode, 2)
        self.assertIn("cykl", res.stderr)
        res = subprocess.run(base + ["--execute"], capture_output=True, text=True, env=env)
        self.assertEqual(res.returncode, 2)

    def test_no_pycache_or_stray_files_created_in_tool_dir_by_dryrun(self):
        before = set(os.listdir(ROOT))
        self.cli("obraz")
        self.assertEqual(set(os.listdir(ROOT)) - before - {"__pycache__"}, set())


if __name__ == "__main__":
    unittest.main()
