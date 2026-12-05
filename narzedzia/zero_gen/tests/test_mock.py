"""Testy zero_gen na LOKALNYM serwerze HTTP udajacym oba API (BytePlus ModelArk i ElevenLabs).

Zadnych realnych polaczen, kont ani kluczy: klucze w testach to znaczniki testowe
(ARK_KEY / ELEVEN_KEY), a serwer nasluchuje wylacznie na 127.0.0.1.

Uruchomienie (z katalogu narzedzia/zero_gen):
    python3 -I -m unittest discover -s tests -v
albo bezposrednio:
    python3 -I tests/test_mock.py -v
Testy z ffmpeg/ffprobe sa pomijane z komunikatem, gdy ffmpeg nie jest dostepny.
"""

import contextlib
import io
import json
import os
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import threading
import time
import unittest
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
if ROOT not in sys.path:  # tryb -I nie dodaje katalogu do sys.path
    sys.path.insert(0, ROOT)

import budget_guard as bg  # noqa: E402
import elevenlabs_client as ec  # noqa: E402
import seedance_client as sc  # noqa: E402
import zero_gen as zg  # noqa: E402

ARK_KEY = "ark-test-SENTINEL-4f9a1c7e"
ELEVEN_KEY = "xi-test-SENTINEL-b82d03aa"
FFMPEG = shutil.which("ffmpeg")
FFPROBE = shutil.which("ffprobe")
HAVE_FF = bool(FFMPEG and FFPROBE)
VIDEO_BYTES = b"MOCKVIDEO" + bytes(range(64))
FRAME_BYTES = b"\xff\xd8\xff\xe0MOCKFRAME"
TOKENS_480P_4S = 38430  # 854*480*24*4/1024


def load_json(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def write_bytes(path, data):
    with open(path, "wb") as fh:
        fh.write(data)


def read_text(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def synthetic_mp3(seconds):
    """MP3 MPEG1 L3 128 kbps 44.1 kHz: ramki po 417 B, kazda 1152/44100 s."""
    frames = max(1, round(seconds * 44100 / 1152))
    return (b"\xff\xfb\x90\x00" + b"\x00" * 413) * frames, frames * 1152 / 44100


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
# Serwer udajacy oba API
# ---------------------------------------------------------------------------

class MockState:
    def __init__(self):
        self.lock = threading.Lock()
        self.reset()

    def reset(self):
        self.requests = []          # (metoda, sciezka, naglowki_lower, cialo)
        self.tasks = {}
        self.create_script = []     # np. ["429", "500", "ok", "drop", "400"]
        self.task_scenarios = []    # np. ["ok", "failed", "slow", "old", "dl403", "queued_hold"]
        self.tts_script = []
        self.counter = 0
        self.clock = None
        self.download_hits = []     # (sciezka, bylo_Authorization)
        self.completion_tokens = TOKENS_480P_4S
        self.download_status = None  # np. 500: kazde pobranie /files/* konczy sie tym kodem

    def count(self, method, prefix):
        return sum(1 for m, p, _, _ in self.requests if m == method and p.startswith(prefix))


STATE = MockState()
SERVER = None
BASE = ""


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.0"

    def log_message(self, *a):  # cisza
        pass

    def _read(self):
        n = int(self.headers.get("Content-Length") or 0)
        return self.rfile.read(n) if n else b""

    def _send(self, code, body=b"", ctype="application/json", extra=None):
        if isinstance(body, (dict, list)):
            body = json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(body)

    def _auth_ark(self):
        if self.headers.get("Authorization") != f"Bearer {ARK_KEY}":
            self._send(401, {"error": {"code": "AuthenticationError", "message": "bad key"}})
            return False
        return True

    def _auth_eleven(self):
        if self.headers.get("xi-api-key") != ELEVEN_KEY:
            self._send(401, {"detail": {"status": "invalid_api_key"}})
            return False
        return True

    def _record(self, body):
        with STATE.lock:
            STATE.requests.append((self.command, self.path, {k.lower(): v for k, v in self.headers.items()}, body))

    # ----- POST -----
    def do_POST(self):
        body = self._read()
        self._record(body)
        path = urllib.parse.urlsplit(self.path).path
        if path == "/api/v3/contents/generations/tasks":
            if not self._auth_ark():
                return
            with STATE.lock:
                beh = STATE.create_script.pop(0) if STATE.create_script else "ok"
            if beh == "429":
                return self._send(429, {"error": {"code": "TooManyRequests"}}, extra={"Retry-After": "0"})
            if beh == "500":
                return self._send(500, {"error": {"code": "InternalError"}})
            if beh == "503":
                return self._send(503, {"error": {"code": "ServiceUnavailable"}})
            if beh == "400":
                return self._send(400, {"error": {"code": "InvalidParameter", "message": "seed not supported"}})
            if beh == "drop":
                with contextlib.suppress(OSError):
                    self.request.shutdown(socket.SHUT_RDWR)
                return
            payload = json.loads(body.decode())
            with STATE.lock:
                STATE.counter += 1
                tid = f"cgt-mock-{STATE.counter:03d}"
                scen = STATE.task_scenarios.pop(0) if STATE.task_scenarios else "ok"
                seq = {"ok": ["queued", "running", "succeeded"], "failed": ["queued", "running", "failed"],
                       "slow": ["running"], "old": ["succeeded"], "dl403": ["succeeded"],
                       "queued_hold": ["queued"], "running_hold": ["running"]}[scen]
                STATE.tasks[tid] = {"seq": seq, "polls": 0, "body": payload, "scenario": scen,
                                    "deleted": False, "cancelled": False}
            return self._send(200, {"id": tid})
        m = re.match(r"^/v1/text-to-speech/([^/]+)$", path)
        if m:
            if not self._auth_eleven():
                return
            with STATE.lock:
                beh = STATE.tts_script.pop(0) if STATE.tts_script else "ok"
            if beh == "429":
                return self._send(429, {"detail": {"status": "too_many_concurrent_requests"}}, extra={"Retry-After": "0"})
            if beh == "500":
                return self._send(500, {"detail": "oops"})
            if beh == "drop":
                with contextlib.suppress(OSError):
                    self.request.shutdown(socket.SHUT_RDWR)
                return
            payload = json.loads(body.decode())
            audio, _ = synthetic_mp3(len(payload["text"]) / 10.0)
            return self._send(200, audio, "audio/mpeg", {"request-id": "mock-req-001"})
        self._send(404, {"error": "not found"})

    # ----- GET -----
    def do_GET(self):
        self._record(b"")
        path = urllib.parse.urlsplit(self.path).path
        m = re.match(r"^/api/v3/contents/generations/tasks/([^/]+)$", path)
        if m:
            if not self._auth_ark():
                return
            tid = m.group(1)
            with STATE.lock:
                t = STATE.tasks.get(tid)
                if t is None or t["deleted"]:
                    return self._send(404, {"error": {"code": "ResourceNotFound"}})
                st = "cancelled" if t["cancelled"] else t["seq"][min(t["polls"], len(t["seq"]) - 1)]
                t["polls"] += 1
                now = STATE.clock.now() if STATE.clock else time.time()
                scen = t["scenario"]
            task = {"id": tid, "model": t["body"].get("model"), "status": st, "created_at": int(now) - 5,
                    "updated_at": int(now), "resolution": t["body"].get("resolution"),
                    "ratio": t["body"].get("ratio"), "duration": t["body"].get("duration"),
                    "generate_audio": t["body"].get("generate_audio"), "error": None}
            if st == "succeeded":
                if scen == "old":
                    task["updated_at"] = int(now) - 25 * 3600
                task["content"] = {"video_url": f"{BASE}/files/{tid}.mp4",
                                   "last_frame_url": f"{BASE}/files/{tid}.jpg"}
                task["usage"] = {"completion_tokens": STATE.completion_tokens, "total_tokens": STATE.completion_tokens}
            if st == "failed":
                task["error"] = {"code": "OutputVideoSensitiveContentDetected", "message": "mock failure"}
            return self._send(200, task)
        m = re.match(r"^/files/(.+)$", path)
        if m:
            with STATE.lock:
                STATE.download_hits.append((path, "authorization" in {k.lower() for k in self.headers.keys()}))
                tid = m.group(1).rsplit(".", 1)[0]
                scen = STATE.tasks.get(tid, {}).get("scenario")
            if scen == "dl403":
                return self._send(403, b"expired", "text/plain")
            if STATE.download_status:
                return self._send(STATE.download_status, b"boom", "text/plain")
            if path.endswith(".mp4"):
                return self._send(200, VIDEO_BYTES, "video/mp4")
            return self._send(200, FRAME_BYTES, "image/jpeg")
        if path == "/api/v3/models":
            if not self._auth_ark():
                return
            return self._send(200, {"data": [{"id": "dreamina-seedance-2-5-260628"}, {"id": "other-model"}]})
        if path == "/v1/models":
            if not self._auth_eleven():
                return
            return self._send(200, [
                {"model_id": "eleven_v4", "can_do_text_to_speech": True, "languages": [{"language_id": "pl"}, {"language_id": "en"}]},
                {"model_id": "eleven_multilingual_v2", "can_do_text_to_speech": True, "languages": [{"language_id": "pl"}]},
                {"model_id": "scribe_v3", "can_do_text_to_speech": False}])
        self._send(404, {"error": "not found"})

    # ----- DELETE -----
    def do_DELETE(self):
        self._record(b"")
        path = urllib.parse.urlsplit(self.path).path
        m = re.match(r"^/api/v3/contents/generations/tasks/([^/]+)$", path)
        if not m:
            return self._send(404, {})
        if not self._auth_ark():
            return
        with STATE.lock:
            t = STATE.tasks.get(m.group(1))
            if t is None:
                return self._send(404, {})
            cur = "cancelled" if t["cancelled"] else t["seq"][min(t["polls"], len(t["seq"]) - 1)]
            if cur == "queued":
                t["cancelled"] = True
            elif cur == "running":
                return self._send(400, {"error": {"code": "InvalidParameter", "message": "running task cannot be deleted"}})
            else:
                t["deleted"] = True
        self._send(200, {})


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

SPEC = {
    "version": 1, "project": "ZERO",
    "defaults": {"ratio": "16:9", "resolution": "720p"},
    "lines": [
        {"id": "T-L1", "voice_id": "VOICEPRZYKLAD1", "text": "Kwestia pierwsza testowa.",
         "settings": {"stability": 0.5, "similarity_boost": 0.75, "style": 0.4, "speed": 1.1},
         "language_code": "pl"},
        {"id": "T-L2", "voice_id": "VOICEPRZYKLAD2", "text": "Druga kwestia testowa o innej dlugosci.",
         "model": "eleven_multilingual_v2", "settings": {"style": 0.2}},
    ],
    "clips": [
        {"id": "T-C1", "scene": "TEST", "prompt_en": "Wide static shot of an empty street at dawn.",
         "duration_s": 4, "generate_audio": False},
        {"id": "T-C2", "prompt_en": {"REALISTYCZNY": "Realistic empty corridor.", "ANIME": "Anime empty corridor."},
         "duration_s": {"from_lines": ["T-L1"], "pad_s": 0.5}, "style": "REALISTYCZNY", "generate_audio": False},
        {"id": "T-BIG", "prompt_en": "Big final shot.", "duration_s": 30, "resolution": "1080p"},
    ],
}


class Base(unittest.TestCase):
    def setUp(self):
        STATE.reset()
        self.clock = FakeClock()
        STATE.clock = self.clock
        self.tmp = tempfile.mkdtemp(prefix="zero_gen_test_")
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        self.out = os.path.join(self.tmp, "wyniki")
        self.spec_path = self.write_spec(SPEC)

    def write_spec(self, spec, name="spec.json"):
        p = os.path.join(self.tmp, name)
        with open(p, "w", encoding="utf-8") as fh:
            json.dump(spec, fh)
        return p

    def env(self, **extra):
        e = {"PATH": os.environ.get("PATH", ""), "ARK_BASE_URL": BASE + "/api/v3",
             "ELEVENLABS_BASE_URL": BASE, "ARK_API_KEY": ARK_KEY, "ELEVENLABS_API_KEY": ELEVEN_KEY}
        e.update(extra)
        return {k: v for k, v in e.items() if v is not None}

    def run_cli(self, *args, env=None, keep_out=True):
        argv = list(args)
        if keep_out and "--out" not in argv:
            argv += ["--out", self.out]
        out, err = io.StringIO(), io.StringIO()
        code = zg.main(argv, env=env if env is not None else self.env(), out=out, err=err,
                       sleep=self.clock.sleep, now=self.clock.now)
        return code, out.getvalue(), err.getvalue()

    def all_text(self, path):
        chunks = []
        for dp, _, fns in os.walk(path):
            for fn in fns:
                with open(os.path.join(dp, fn), "rb") as fh:
                    chunks.append(fh.read())
        return b"\n".join(chunks)

    def log_records(self):
        p = os.path.join(self.out, "zero_gen.log.jsonl")
        with open(p, encoding="utf-8") as fh:
            return [json.loads(l) for l in fh if l.strip()]

    def assertNoSecrets(self, *blobs):
        for b in blobs:
            data = b if isinstance(b, bytes) else str(b).encode()
            for s in (ARK_KEY, ELEVEN_KEY):
                self.assertNotIn(s.encode(), data, "wyciek sekretu")


# ---------------------------------------------------------------------------
# S-I2: dry-run, bezpieczenstwo, koszt
# ---------------------------------------------------------------------------

class TestDryRunAndSafety(Base):
    def test_dry_run_zero_network_and_no_files(self):
        calls = []

        def boom(*a, **k):
            calls.append(a)
            raise AssertionError("proba polaczenia sieciowego w DRY-RUN")

        with unittest.mock_patch_socket(boom) if False else contextlib.ExitStack() as stack:
            stack.enter_context(_patched(socket.socket, "connect", boom))
            stack.enter_context(_patched(socket, "create_connection", boom))
            for cmd in (["tts", self.spec_path], ["klip", self.spec_path], ["kosztorys", self.spec_path],
                        ["modele"], ["zloz", self.spec_path]):
                code, out, err = self.run_cli(*cmd, env=self.env(ARK_API_KEY=None, ELEVENLABS_API_KEY=None))
                if cmd[0] == "zloz":
                    self.assertEqual(code, 1, out + err)  # brak sekcji compose
                else:
                    self.assertEqual(code, 0, f"{cmd}: {out}{err}")
            code, out, err = self.run_cli("status", "--task-id", "cgt-x")
            self.assertEqual(code, 0)
            self.assertIn("DRY-RUN", out)
            code, out, err = self.run_cli("klip", self.spec_path, "--id", "T-C1")
            self.assertIn("DRY-RUN", out)
            self.assertIn("USD", out)                 # szacowany koszt
            self.assertIn("Bearer ***", out)          # klucz nie jest drukowany
        self.assertEqual(calls, [])
        self.assertEqual(STATE.requests, [])
        self.assertFalse(os.path.exists(self.out), "DRY-RUN nie moze nic zapisywac")

    def test_dry_run_prints_request_without_key_value(self):
        code, out, err = self.run_cli("tts", self.spec_path, "--id", "T-L1")
        self.assertEqual(code, 0)
        self.assertIn("xi-api-key: ***", out)
        self.assertIn('"model_id": "eleven_v4"', out)
        self.assertNotIn(ELEVEN_KEY, out + err)
        code, out, err = self.run_cli("klip", self.spec_path, "--id", "T-C1")
        self.assertIn("/contents/generations/tasks", out)
        self.assertNotIn(ARK_KEY, out + err)

    def test_execute_requires_budget(self):
        for cmd in (["tts", self.spec_path, "--id", "T-L1"], ["klip", self.spec_path, "--id", "T-C1"]):
            code, out, err = self.run_cli(*cmd, "--execute")
            self.assertEqual(code, 2, out + err)
            self.assertIn("--budget-usd", err)
        self.assertEqual(STATE.requests, [], "bez --budget-usd nie wolno nic wyslac")

    def test_budget_without_execute_is_still_dry_run(self):
        code, out, err = self.run_cli("klip", self.spec_path, "--id", "T-C1", "--budget-usd", "5")
        self.assertEqual(code, 0)
        self.assertIn("DRY-RUN", out)
        self.assertEqual(STATE.requests, [])

    def test_invalid_budget_values(self):
        for bad in ("abc", "0", "-3", "nan"):
            code, out, err = self.run_cli("klip", self.spec_path, "--id", "T-C1", "--execute",
                                          "--budget-usd", bad)
            self.assertEqual(code, 2, f"{bad}: {out}{err}")
        self.assertEqual(STATE.requests, [])

    def test_execute_requires_id_or_all(self):
        code, out, err = self.run_cli("tts", self.spec_path, "--execute", "--budget-usd", "5")
        self.assertEqual(code, 2)
        self.assertIn("--id", err)
        self.assertEqual(STATE.requests, [])

    def test_missing_key_stops_before_network(self):
        code, out, err = self.run_cli("klip", self.spec_path, "--id", "T-C1", "--execute",
                                      "--budget-usd", "5", env=self.env(ARK_API_KEY=None))
        self.assertEqual(code, 2)
        self.assertIn("ARK_API_KEY", err)
        code, out, err = self.run_cli("tts", self.spec_path, "--id", "T-L1", "--execute",
                                      "--budget-usd", "5", env=self.env(ELEVENLABS_API_KEY=None))
        self.assertEqual(code, 2)
        self.assertIn("ELEVENLABS_API_KEY", err)
        self.assertEqual(STATE.requests, [])

    def test_budget_exceeded_aborts_before_any_call(self):
        code, out, err = self.run_cli("klip", self.spec_path, "--id", "T-BIG", "--jakosc", "final",
                                      "--execute", "--budget-usd", "1")
        self.assertEqual(code, 3, out + err)
        self.assertIn("przekracza limit", out)
        self.assertEqual(STATE.requests, [])
        # drugi przypadek: suma kilku pozycji przekracza limit, mimo ze kazda z osobna miesci sie
        # T-BIG(draft 30 s) ~3.08 USD, T-C1 ~0.41 USD: osobno mieszcza sie w 3.3, razem nie
        code, out, err = self.run_cli("klip", self.spec_path, "--id", "T-C1,T-BIG", "--execute",
                                      "--budget-usd", "3.3")
        self.assertEqual(code, 3, out + err)
        self.assertEqual(STATE.requests, [])

    def test_unknown_price_blocks_execute(self):
        cfg = os.path.join(self.tmp, "cfg.json")
        with open(cfg, "w") as fh:
            json.dump({"seedance_model": "some-future-model-999"}, fh)
        code, out, err = self.run_cli("klip", self.spec_path, "--id", "T-C1", "--execute",
                                      "--budget-usd", "50", "--config", cfg)
        self.assertEqual(code, 3, out + err)
        self.assertIn("NIEPOTWIERDZONE", out)
        self.assertEqual(STATE.requests, [])

    def test_base_url_must_be_https_or_loopback(self):
        code, out, err = self.run_cli("kosztorys", self.spec_path,
                                      env=self.env(ARK_BASE_URL="http://example.com/api/v3"))
        self.assertEqual(code, 2)
        self.assertIn("https", err)

    def test_out_dir_inside_git_repo_refused(self):
        repo = os.path.join(self.tmp, "repo")
        os.makedirs(os.path.join(repo, ".git"))
        code, out, err = self.run_cli("tts", self.spec_path, "--id", "T-L1", "--execute",
                                      "--budget-usd", "5", "--out", os.path.join(repo, "w"))
        self.assertEqual(code, 2)
        self.assertIn("repozytorium", err)
        self.assertEqual(STATE.requests, [])

    def test_kosztorys_offline_totals_and_modes(self):
        code, out, err = self.run_cli("kosztorys", self.spec_path, "--budget-usd", "100")
        self.assertEqual(code, 0, out + err)
        self.assertIn("draft", out)
        self.assertIn("final", out)
        self.assertIn("RAZEM", out)
        self.assertIn("T-BIG", out)
        self.assertEqual(STATE.requests, [])


@contextlib.contextmanager
def _patched(obj, name, repl):
    orig = getattr(obj, name)
    setattr(obj, name, repl)
    try:
        yield
    finally:
        setattr(obj, name, orig)


# ---------------------------------------------------------------------------
# S-I4/S-I5: pelny przebieg klipu, statusy, ponowienia, idempotencja, anulowanie, 24 h
# ---------------------------------------------------------------------------

class TestKlip(Base):
    CLIP = ("klip", "{spec}", "--id", "T-C1", "--execute", "--budget-usd", "5")

    def klip(self, *extra, ids="T-C1"):
        return self.run_cli("klip", self.spec_path, "--id", ids, "--execute", "--budget-usd", "5", *extra)

    def test_full_clip_flow(self):
        code, out, err = self.klip()
        self.assertEqual(code, 0, out + err)
        d = os.path.join(self.out, "klip", "T-C1")
        with open(os.path.join(d, "T-C1.mp4"), "rb") as fh:
            self.assertEqual(fh.read(), VIDEO_BYTES)
        with open(os.path.join(d, "T-C1_last.jpg"), "rb") as fh:
            self.assertEqual(fh.read(), FRAME_BYTES)
        meta = load_json(os.path.join(d, "T-C1.meta.json"))
        self.assertEqual(meta["status"], "succeeded")
        self.assertEqual(meta["task_id"], "cgt-mock-001")
        self.assertEqual(meta["model"], "dreamina-seedance-2-5-260628")
        self.assertEqual(meta["resolution"], "480p")
        self.assertEqual(meta["quality"], "draft")
        self.assertEqual(len(meta["spec_hash"]), 64)
        self.assertEqual(meta["completion_tokens"], TOKENS_480P_4S)
        self.assertAlmostEqual(meta["actual_usd"], round(TOKENS_480P_4S * 10.70 / 1e6, 6), places=6)
        self.assertAlmostEqual(meta["estimated_usd"], meta["actual_usd"], places=3)
        # zapytanie wg dokumentacji create-task
        posts = [b for m, p, h, b in STATE.requests if m == "POST"]
        self.assertEqual(len(posts), 1)
        body = json.loads(posts[0].decode())
        self.assertEqual(body["model"], "dreamina-seedance-2-5-260628")
        self.assertEqual(body["content"], [{"type": "text", "text": "Wide static shot of an empty street at dawn."}])
        self.assertEqual((body["resolution"], body["ratio"], body["duration"]), ("480p", "16:9", 4))
        self.assertIs(body["generate_audio"], False)
        self.assertIs(body["return_last_frame"], True)
        req_hdr = [h for m, p, h, b in STATE.requests if m == "POST"][0]
        self.assertEqual(req_hdr["authorization"], f"Bearer {ARK_KEY}")
        # statusy: queued -> running -> succeeded (trzy odpytania)
        self.assertEqual(STATE.count("GET", "/api/v3/contents/generations/tasks/"), 3)
        self.assertTrue(self.clock.sleeps, "polling powinien czekac miedzy odpytaniami")
        # pobranie wynikow BEZ naglowka Authorization
        self.assertEqual(len(STATE.download_hits), 2)
        self.assertFalse(any(auth for _, auth in STATE.download_hits), "klucz wyslany do adresu pobierania")
        # log JSONL
        recs = self.log_records()
        done = [r for r in recs if r["zdarzenie"] == "klip_gotowe"][0]
        self.assertEqual(done["polecenie"], "klip")
        self.assertEqual(done["task_id"], "cgt-mock-001")
        self.assertIsNotNone(done["koszt_szacowany_usd"])
        self.assertIsNotNone(done["koszt_faktyczny_usd"])
        start = [r for r in recs if r["zdarzenie"] == "klip_start"][0]
        self.assertIn("params", start)
        self.assertTrue(all("ts" in r for r in recs))
        self.assertNoSecrets(out, err, self.all_text(self.out))

    def test_ids_used_for_naming(self):
        self.assertEqual(self.klip(ids="T-C1,T-BIG")[0], 0)
        self.assertEqual(STATE.count("POST", "/api/v3/contents"), 2)
        for cid in ("T-C1", "T-BIG"):
            self.assertTrue(os.path.isfile(os.path.join(self.out, "klip", cid, f"{cid}.mp4")))
            self.assertTrue(os.path.isfile(os.path.join(self.out, "klip", cid, f"{cid}.meta.json")))

    def test_idempotence_and_force(self):
        self.assertEqual(self.klip()[0], 0)
        self.assertEqual(STATE.count("POST", "/api/v3/contents"), 1)
        code, out, err = self.klip()
        self.assertEqual(code, 0)
        self.assertIn("POMINIETO", out)
        self.assertEqual(STATE.count("POST", "/api/v3/contents"), 1, "ten sam hash nie moze generowac ponownie")
        code, out, err = self.klip("--force")
        self.assertEqual(code, 0, out + err)
        self.assertEqual(STATE.count("POST", "/api/v3/contents"), 2)
        self.assertTrue(os.path.isfile(os.path.join(self.out, "klip", "T-C1", "T-C1.mp4.prev")))

    def test_changed_spec_regenerates(self):
        self.assertEqual(self.klip()[0], 0)
        spec = json.loads(json.dumps(SPEC))
        spec["clips"][0]["prompt_en"] = "A different prompt."
        self.spec_path = self.write_spec(spec)
        self.assertEqual(self.klip()[0], 0)
        self.assertEqual(STATE.count("POST", "/api/v3/contents"), 2)

    def test_no_wait_then_resume_does_not_duplicate(self):
        code, out, err = self.klip("--no-wait")
        self.assertEqual(code, 0, out + err)
        meta = load_json(os.path.join(self.out, "klip", "T-C1", "T-C1.meta.json"))
        self.assertEqual(meta["status"], "queued")
        code, out, err = self.klip()
        self.assertEqual(code, 0, out + err)
        self.assertIn("wznawiam", out)
        self.assertEqual(STATE.count("POST", "/api/v3/contents"), 1, "wznowienie nie moze tworzyc drugiego zadania")
        self.assertTrue(os.path.isfile(os.path.join(self.out, "klip", "T-C1", "T-C1.mp4")))

    def test_status_failed_returns_5(self):
        STATE.task_scenarios = ["failed"]
        code, out, err = self.klip()
        self.assertEqual(code, 5, out + err)
        self.assertIn("OutputVideoSensitiveContentDetected", out)
        meta = load_json(os.path.join(self.out, "klip", "T-C1", "T-C1.meta.json"))
        self.assertEqual(meta["status"], "failed")
        self.assertFalse(os.path.exists(os.path.join(self.out, "klip", "T-C1", "T-C1.mp4")))
        self.assertEqual(len(STATE.download_hits), 0)

    def test_timeout_leaves_task_and_resume_works(self):
        STATE.task_scenarios = ["slow"]
        code, out, err = self.klip("--timeout", "30", "--poll-interval", "10")
        self.assertEqual(code, 6, out + err)
        self.assertIn("cgt-mock-001", out)
        meta = load_json(os.path.join(self.out, "klip", "T-C1", "T-C1.meta.json"))
        self.assertEqual(meta["status"], "running")
        STATE.tasks["cgt-mock-001"]["seq"] = ["succeeded"]
        code, out, err = self.klip()
        self.assertEqual(code, 0, out + err)
        self.assertEqual(STATE.count("POST", "/api/v3/contents"), 1)

    def test_retry_429_then_ok(self):
        STATE.create_script = ["429", "429"]
        code, out, err = self.klip()
        self.assertEqual(code, 0, out + err)
        self.assertEqual(STATE.count("POST", "/api/v3/contents"), 3)
        self.assertGreaterEqual(len(self.clock.sleeps), 2)
        self.assertTrue(any(r["zdarzenie"] == "ponowienie" for r in self.log_records()))
        # wykladniczy wzrost opoznien (z niewielkim jitterem)
        d = [s for s in self.clock.sleeps[:2]]
        self.assertGreater(d[1], d[0])

    def test_retry_5xx_then_ok(self):
        STATE.create_script = ["500", "503"]
        code, out, err = self.klip()
        self.assertEqual(code, 0, out + err)
        self.assertEqual(STATE.count("POST", "/api/v3/contents"), 3)

    def test_persistent_5xx_gives_up_after_retries(self):
        STATE.create_script = ["500"] * 20
        code, out, err = self.klip()
        self.assertEqual(code, 1, out + err)
        self.assertEqual(STATE.count("POST", "/api/v3/contents"), 5)  # 1 + 4 ponowienia
        self.assertIn("HTTP 500", out)

    def test_client_error_is_not_retried(self):
        STATE.create_script = ["400"]
        code, out, err = self.klip()
        self.assertEqual(code, 1)
        self.assertEqual(STATE.count("POST", "/api/v3/contents"), 1)
        self.assertIn("InvalidParameter", out)

    def test_ambiguous_network_error_not_retried_and_blocks_duplicate(self):
        STATE.create_script = ["drop"]
        code, out, err = self.klip()
        self.assertEqual(code, 1, out + err)
        self.assertEqual(STATE.count("POST", "/api/v3/contents"), 1, "POST platny nie moze byc ponawiany po bledzie sieci")
        self.assertIn("nieznany", out)
        code, out, err = self.klip()
        self.assertEqual(code, 1)
        self.assertIn("BLOKADA", out)
        self.assertEqual(STATE.count("POST", "/api/v3/contents"), 1)
        code, out, err = self.klip("--force")
        self.assertEqual(code, 0, out + err)
        self.assertEqual(STATE.count("POST", "/api/v3/contents"), 2)

    def test_url_expired_24h_by_timestamp(self):
        STATE.task_scenarios = ["old"]
        code, out, err = self.klip()
        self.assertEqual(code, 4, out + err)
        self.assertIn("wygasl", out)
        self.assertEqual(STATE.download_hits, [], "po 24 h nie wolno nawet probowac pobierac")

    def test_url_expired_by_http_403(self):
        STATE.task_scenarios = ["dl403"]
        code, out, err = self.klip()
        self.assertEqual(code, 4, out + err)
        self.assertIn("wygasl", out)

    def test_pobierz_after_no_wait(self):
        self.assertEqual(self.klip("--no-wait")[0], 0)
        STATE.tasks["cgt-mock-001"]["seq"] = ["succeeded"]
        code, out, err = self.run_cli("pobierz", self.spec_path, "--id", "T-C1", "--execute")
        self.assertEqual(code, 0, out + err)
        self.assertTrue(os.path.isfile(os.path.join(self.out, "klip", "T-C1", "T-C1.mp4")))
        meta = load_json(os.path.join(self.out, "klip", "T-C1", "T-C1.meta.json"))
        self.assertEqual(meta["status"], "succeeded")
        self.assertEqual(meta["completion_tokens"], TOKENS_480P_4S)

    def test_pobierz_expired_returns_4(self):
        self.assertEqual(self.klip("--no-wait")[0], 0)
        STATE.tasks["cgt-mock-001"]["seq"] = ["succeeded"]
        STATE.tasks["cgt-mock-001"]["scenario"] = "old"
        code, out, err = self.run_cli("pobierz", self.spec_path, "--id", "T-C1", "--execute")
        self.assertEqual(code, 4, out + err)
        self.assertEqual(STATE.download_hits, [])

    def test_status_command(self):
        self.assertEqual(self.klip("--no-wait")[0], 0)
        code, out, err = self.run_cli("status", self.spec_path, "--id", "T-C1", "--execute")
        self.assertEqual(code, 0, out + err)
        self.assertIn("T-C1: queued", out)
        code, out, err = self.run_cli("status", "--task-id", "cgt-mock-001", "--execute")
        self.assertEqual(code, 0, out + err)

    def test_cancel_queued_task(self):
        STATE.task_scenarios = ["queued_hold"]
        self.assertEqual(self.klip("--no-wait")[0], 0)
        code, out, err = self.run_cli("anuluj", self.spec_path, "--id", "T-C1", "--execute")
        self.assertEqual(code, 0, out + err)
        self.assertIn("anulowane", out)
        self.assertEqual(STATE.count("DELETE", "/api/v3/contents/generations/tasks/cgt-mock-001"), 1)
        self.assertTrue(STATE.tasks["cgt-mock-001"]["cancelled"])
        meta = load_json(os.path.join(self.out, "klip", "T-C1", "T-C1.meta.json"))
        self.assertEqual(meta["status"], "cancelled")
        self.assertTrue(any(r["zdarzenie"] == "anulowanie" for r in self.log_records()))

    def test_cancel_running_is_refused(self):
        STATE.task_scenarios = ["running_hold"]
        self.assertEqual(self.klip("--no-wait")[0], 0)
        code, out, err = self.run_cli("anuluj", self.spec_path, "--id", "T-C1", "--execute")
        self.assertEqual(code, 1)
        self.assertIn("running", out)
        self.assertEqual(STATE.count("DELETE", "/api/"), 0)

    def test_chain_first_frame_from_previous_clip(self):
        spec = json.loads(json.dumps(SPEC))
        spec["clips"].append({"id": "T-NEXT", "prompt_en": "Continue.", "duration_s": 4,
                              "first_frame": "@clip:T-C1"})
        self.spec_path = self.write_spec(spec)
        code, out, err = self.run_cli("klip", self.spec_path, "--id", "T-NEXT")
        self.assertEqual(code, 0, out + err)  # dry-run: plan lancucha bez bledu
        code, out, err = self.klip(ids="T-NEXT")
        self.assertEqual(code, 1)
        self.assertIn("ostatniej klatki", out)
        self.assertEqual(self.klip(ids="T-C1")[0], 0)
        code, out, err = self.klip(ids="T-NEXT")
        self.assertEqual(code, 0, out + err)
        body = json.loads([b for m, p, h, b in STATE.requests if m == "POST"][-1].decode())
        item = body["content"][1]
        self.assertEqual(item["role"], "first_frame")
        self.assertTrue(item["image_url"]["url"].startswith("data:image/jpeg;base64,"))
        self.assertEqual(body["ratio"], "adaptive")

    def test_duration_from_audio_requires_real_audio_for_execute(self):
        code, out, err = self.klip(ids="T-C2")
        self.assertEqual(code, 1)
        self.assertIn("najpierw uruchom tts", out)
        self.assertEqual(STATE.requests, [])
        self.assertEqual(self.run_cli("tts", self.spec_path, "--id", "T-L1", "--execute", "--budget-usd", "1")[0], 0)
        STATE.requests.clear()
        code, out, err = self.klip(ids="T-C2")
        self.assertEqual(code, 0, out + err)
        body = json.loads([b for m, p, h, b in STATE.requests if m == "POST"][0].decode())
        self.assertEqual(body["duration"], 4)  # 2.5 s audio + 0.5 s zapasu = 3 s -> minimum klipu 4 s
        self.assertEqual(body["content"][0]["text"], "Realistic empty corridor.")

    def test_style_switch_selects_prompt_variant(self):
        code, out, err = self.run_cli("klip", self.spec_path, "--id", "T-C2", "--styl", "ANIME")
        self.assertEqual(code, 0)
        self.assertIn("Anime empty corridor.", out)
        self.assertNotIn("Realistic empty corridor.", out)
        self.assertIn("styl ANIME", out)

    def test_model_comes_from_config_not_code(self):
        code, out, err = self.run_cli("klip", self.spec_path, "--id", "T-C1",
                                      env=self.env(ZERO_GEN_SEEDANCE_MODEL="dreamina-seedance-2-5-flash-261115"))
        self.assertIn('"model": "dreamina-seedance-2-5-flash-261115"', out)

    def test_final_quality_resolutions(self):
        code, out, err = self.run_cli("klip", self.spec_path, "--id", "T-C1", "--jakosc", "final")
        self.assertIn('"resolution": "720p"', out)
        code, out, err = self.run_cli("klip", self.spec_path, "--id", "T-BIG", "--jakosc", "final")
        self.assertIn('"resolution": "1080p"', out)
        code, out, err = self.run_cli("klip", self.spec_path, "--id", "T-BIG", "--jakosc", "draft")
        self.assertIn('"resolution": "480p"', out)

    def test_flash_model_rejects_1080p_final(self):
        code, out, err = self.run_cli("klip", self.spec_path, "--id", "T-BIG", "--jakosc", "final",
                                      env=self.env(ZERO_GEN_SEEDANCE_MODEL="dreamina-seedance-2-5-flash-261115"))
        self.assertEqual(code, 1)
        self.assertIn("nie obsluguje 1080p", out)


    # ----- poprawki rundy 2 (E-1-1 .. E-1-5) -----

    def test_download_failure_after_succeeded_resumes_without_new_post(self):
        """E-1-1: zadanie succeeded (oplacone), pobranie pada (HTTP 500): kolejne uruchomienie
        pobiera wynik TEGO zadania, a nie tworzy drugiego platnego."""
        STATE.download_status = 500
        code, out, err = self.klip()
        self.assertEqual(code, 1, out + err)
        self.assertEqual(STATE.count("POST", "/api/v3/contents"), 1)
        self.assertIn("cgt-mock-001", out)
        self.assertIn("NIE tworzy nowego zadania", out)  # komunikat wskazuje wlasciwa droge
        d = os.path.join(self.out, "klip", "T-C1")
        meta = load_json(os.path.join(d, "T-C1.meta.json"))
        self.assertEqual(meta["status"], "succeeded")
        self.assertFalse(os.path.exists(os.path.join(d, "T-C1.mp4")))
        # DRY-RUN pokazuje pobranie bez kosztu nowego zadania
        code, out, err = self.run_cli("klip", self.spec_path, "--id", "T-C1")
        self.assertEqual(code, 0, out + err)
        self.assertIn("POBRANIE", out)
        self.assertIn("nowe zadania: 0", out)
        self.assertEqual(STATE.count("POST", "/api/v3/contents"), 1)
        # serwer pobierania wraca: to samo polecenie pobiera wynik cgt-mock-001
        STATE.download_status = None
        code, out, err = self.klip()
        self.assertEqual(code, 0, out + err)
        self.assertEqual(STATE.count("POST", "/api/v3/contents"), 1, "druga platna generacja za ten sam klip")
        self.assertIn("ponawiam tylko pobranie", out)
        with open(os.path.join(d, "T-C1.mp4"), "rb") as fh:
            self.assertEqual(fh.read(), VIDEO_BYTES)
        meta = load_json(os.path.join(d, "T-C1.meta.json"))
        self.assertEqual(meta["task_id"], "cgt-mock-001")
        self.assertEqual(meta["status"], "succeeded")
        self.assertIn("video_file", meta)
        # i kolejne uruchomienie jest juz POMINIETO
        code, out, err = self.klip()
        self.assertIn("POMINIETO", out)
        self.assertEqual(STATE.count("POST", "/api/v3/contents"), 1)

    def test_download_failure_then_force_still_creates_new_task(self):
        STATE.download_status = 500
        self.assertEqual(self.klip()[0], 1)
        STATE.download_status = None
        code, out, err = self.klip("--force")
        self.assertEqual(code, 0, out + err)
        self.assertEqual(STATE.count("POST", "/api/v3/contents"), 2)

    def test_actual_cost_over_limit_is_reported_after_result(self):
        """E-1-5: limit sprawdzany takze PO wyniku: koszt faktyczny ponad limit = ostrzezenie
        i kod 3; wynik zostaje zachowany, kolejne pozycje nie startuja."""
        spec = {"version": 1, "clips": [
            {"id": "T-A", "prompt_en": "Shot A.", "duration_s": 4, "generate_audio": False},
            {"id": "T-B", "prompt_en": "Shot B.", "duration_s": 4, "generate_audio": False}]}
        sp = self.write_spec(spec, "dwa.json")
        STATE.completion_tokens = 5_000_000  # 53.5 USD faktycznie przy szacunku ok. 0.41 USD
        code, out, err = self.run_cli("klip", sp, "--all", "--execute", "--budget-usd", "1")
        self.assertEqual(code, 3, out + err)
        self.assertIn("[UWAGA]", out)
        self.assertIn("PRZEKRACZA", out)
        self.assertTrue(os.path.isfile(os.path.join(self.out, "klip", "T-A", "T-A.mp4")), "wynik zachowany")
        self.assertEqual(STATE.count("POST", "/api/v3/contents"), 1, "druga pozycja nie moze startowac")
        self.assertFalse(os.path.exists(os.path.join(self.out, "klip", "T-B")))
        rec = [r for r in self.log_records() if r["zdarzenie"] == "budzet_przekroczony_po_wyniku"]
        self.assertEqual(len(rec), 1)
        self.assertGreater(rec[0]["wydano_usd"], 1.0)

    def test_runbook_step6_spec_works_literally(self):
        """E-1-2: plik specyfikacji z kroku 6 RUNBOOKA zapisany DOSLOWNIE przechodzi probe
        na sucho (kosztorys, klip, tts) z kodem 0 i napisem DRY-RUN (S-I6)."""
        rb = os.path.join(os.path.dirname(os.path.dirname(ROOT)), "docs", "produkcja", "integracja",
                          "RUNBOOK_wlasciciel.md")
        if not os.path.isfile(rb):
            self.skipTest("brak RUNBOOK_wlasciciel.md obok narzedzia (test dokumentu)")
        text = read_text(rb)
        step6 = text[text.index("## Krok 6."):text.index("## Krok 7.")]
        m = re.search(r"```json\n(.*?)```", step6, re.S)
        self.assertIsNotNone(m, "krok 6 nie zawiera bloku json")
        sp = os.path.join(self.tmp, "pierwszy_test.json")
        with open(sp, "w", encoding="utf-8") as fh:
            fh.write(m.group(1))
        env = self.env(ARK_API_KEY=None, ELEVENLABS_API_KEY=None)  # na sucho bez kluczy
        for cmd, args in (("kosztorys", ()), ("klip", ("--id", "TEST-UJ1")), ("tts", ("--id", "TEST-L1"))):
            code, out, err = self.run_cli(cmd, sp, *args, env=env)
            self.assertEqual(code, 0, f"{cmd}: {out}{err}")
            self.assertNotIn("[BLAD]", out + err)
            if cmd != "kosztorys":
                self.assertIn("DRY-RUN", out)
        self.assertEqual(len(STATE.requests), 0, "probe na sucho nie moze laczyc sie z siecia")

    def test_actual_cost_within_limit_has_no_overrun_warning(self):
        code, out, err = self.klip()
        self.assertEqual(code, 0, out + err)
        self.assertNotIn("[UWAGA]", out)

    def test_clip_id_must_be_safe_name(self):
        """E-1-3: id klipu tworzy nazwy plikow: ukosniki, '..' i brak id sa odrzucane
        przed jakimkolwiek zapisem lub wywolaniem."""
        for bad in ("../../escape", "a/b", "..", "ze spacja", ""):
            spec = {"version": 1, "clips": [{"id": bad, "prompt_en": "X.", "duration_s": 4}]}
            sp = self.write_spec(spec, "zly_id.json")
            code, out, err = self.run_cli("klip", sp, "--all", "--execute", "--budget-usd", "5")
            self.assertEqual(code, 1, f"id {bad!r}: {out}{err}")
            self.assertIn("id", out + err)
            self.assertNotIn("Traceback", out + err)
            self.assertEqual(STATE.count("POST", "/api/v3/contents"), 0)
        self.assertFalse(os.path.exists(os.path.join(self.tmp, "escape")))
        self.assertFalse(os.path.exists(self.out))

    def test_clip_without_id_is_clean_error_not_traceback(self):
        sp = self.write_spec({"version": 1, "clips": [{"prompt_en": "X.", "duration_s": 4}]}, "bez_id.json")
        for cmd in (("klip", sp, "--all"), ("kosztorys", sp, "--all"), ("tts", sp, "--all")):
            code, out, err = self.run_cli(*cmd)
            self.assertEqual(code, 1, f"{cmd[0]}: {out}{err}")
            self.assertIn("id", out + err)
            self.assertNotIn("Traceback", out + err)
            self.assertNotIn("KeyError", out + err)

    def test_clip_without_duration_documented_as_auto_not_5s(self):
        """E-1-4: brak duration_s = -1 (auto), kosztorys zaklada 30 s; dokumentacja to mowi."""
        sp = self.write_spec({"version": 1, "clips": [{"id": "T-AUTO", "prompt_en": "X.",
                                                        "generate_audio": False}]}, "auto.json")
        code, out, err = self.run_cli("klip", sp, "--id", "T-AUTO")
        self.assertEqual(code, 0, out + err)
        self.assertIn("czas -1 s", out)
        self.assertIn("liczono 30 s", out)
        self.assertIn('"duration": -1', out)
        schema = read_text(os.path.join(ROOT, "spec_schema.md"))
        row = [l for l in schema.splitlines() if l.startswith("| `duration_s`")][0]
        self.assertNotIn("Domyslnie 5", row)
        self.assertIn("-1", row)

    # ----- poprawki rundy 3 (E-2-1, E-2-2, E-2-3) -----

    def test_compose_output_file_cannot_escape_out_dir(self):
        """E-2-1: compose[].output_file to sama nazwa .mp4; '..', ukosniki, sciezki bezwzgledne
        i inne rozszerzenia sa odrzucane przy wczytaniu specyfikacji (kod 1, bez zapisu)."""
        outside = os.path.join(self.tmp, "escape.mp4")
        for bad in ("../../escape.mp4", "../escape.mp4", "sub/x.mp4", "sub\\x.mp4", outside,
                    "/tmp/x.mp4", "x.txt", ".mp4", 5, ["x.mp4"], "ze spacja.mp4"):
            spec = {"version": 1, "clips": [{"id": "A", "prompt_en": "x"}],
                    "compose": [{"id": "M", "clips": ["A"], "output_file": bad}]}
            sp = self.write_spec(spec, "montaz_zly.json")
            for extra in ((), ("--execute",)):
                code, out, err = self.run_cli("zloz", sp, "--all", *extra)
                self.assertEqual(code, 1, f"output_file={bad!r} {extra}: {out}{err}")
                self.assertIn("output_file", out + err)
                self.assertNotIn("Traceback", out + err)
        self.assertFalse(os.path.exists(outside))
        self.assertFalse(os.path.exists(os.path.join(self.tmp, "escape.mp4")))
        # poprawna nazwa przechodzi walidacje (dry-run)
        ok = {"version": 1, "clips": [{"id": "A", "prompt_en": "x"}],
              "compose": [{"id": "M", "clips": ["A"], "output_file": "moj-montaz_01.mp4"}]}
        code, out, err = self.run_cli("zloz", self.write_spec(ok, "montaz_ok.json"), "--all")
        self.assertEqual(code, 0, out + err)
        self.assertIn("moj-montaz_01.mp4", out)

    def test_line_output_file_is_plain_filename_like_documented(self):
        """E-2-1: lines[].output_file zgodnie ze spec_schema.md: bez sciezek katalogow."""
        for bad in ("podkatalog/x.mp3", "../x.mp3", "..", "a\\b.mp3", "/abs.mp3"):
            spec = {"version": 1, "lines": [{"id": "L", "voice_id": "V1", "text": "Test.",
                                             "output_file": bad}]}
            code, out, err = self.run_cli("tts", self.write_spec(spec, "kw.json"), "--all")
            self.assertEqual(code, 1, f"{bad!r}: {out}{err}")
            self.assertIn("output_file", out + err)
            self.assertNotIn("Traceback", out + err)
        good = {"version": 1, "lines": [{"id": "L", "voice_id": "V1", "text": "Test.",
                                         "output_file": "wlasna.mp3"}]}
        code, out, err = self.run_cli("tts", self.write_spec(good, "kw_ok.json"), "--all")
        self.assertEqual(code, 0, out + err)

    # ----- poprawka rundy 4 (E-3-1): --name i --task-id nie wychodza poza --out -----

    def seed_task(self, tid="t1"):
        STATE.tasks[tid] = {"seq": ["succeeded"], "polls": 0, "scenario": "ok", "deleted": False,
                            "cancelled": False,
                            "body": {"model": "dreamina-seedance-2-5-260628", "resolution": "480p",
                                     "duration": 4}}

    def files_under(self, root):
        found = []
        for dp, _, fns in os.walk(root):
            found.extend(os.path.relpath(os.path.join(dp, f), root) for f in fns)
        return sorted(found)

    def test_task_id_name_cannot_escape_out_dir(self):
        """E-3-1: dokladnie scenariusz zarzutu (--task-id t1 --name ../../../escaped
        --out <TMP>/base/a/b/out) konczy sie kodem 2, bez zapisu i bez wywolania API."""
        self.seed_task()
        base = os.path.join(self.tmp, "base")
        out = os.path.join(base, "a", "b", "out")
        before = self.files_under(self.tmp)
        code, o, e = self.run_cli("pobierz", "--task-id", "t1", "--name", "../../../escaped",
                                  "--execute", "--out", out)
        self.assertEqual(code, 2, o + e)
        self.assertIn("--name", o + e)
        self.assertNotIn("Traceback", o + e)
        self.assertEqual(self.files_under(self.tmp), before)
        self.assertFalse(os.path.exists(os.path.join(base, "a", "escaped")))
        self.assertFalse(os.path.exists(out))
        self.assertEqual(STATE.count("GET", "/api/v3/contents"), 0)
        self.assertEqual(STATE.download_hits, [])

    def test_task_id_name_rejects_all_unsafe_forms_in_every_command(self):
        """E-3-1: '..', ukosniki, sciezka bezwzgledna, odwrotny ukosnik, spacja, nowa linia,
        pusta nazwa: --name i --task-id odrzucone (kod 2) w pobierz/status/anuluj,
        w dry-run i z --execute; nic nie powstaje poza --out i nic nie idzie do API."""
        self.seed_task()
        outside = os.path.join(self.tmp, "poza")
        bad_names = ("../../../escaped", "..", ".", "../x", "a/b", "a\\b", outside, "/tmp/x",
                     "ze spacja", "x\n", "", ".ukryty", "%2e%2e")
        before = self.files_under(self.tmp)
        for cmd in ("pobierz", "status", "anuluj"):
            for extra in ((), ("--execute",)):
                for bad in bad_names:
                    code, o, e = self.run_cli(cmd, "--task-id", "t1", "--name", bad, *extra)
                    self.assertEqual(code, 2, f"{cmd} {extra} --name {bad!r}: {o}{e}")
                    self.assertIn("--name", o + e)
                    self.assertNotIn("Traceback", o + e)
                for bad in bad_names[:-1]:
                    if bad == "":
                        continue
                    code, o, e = self.run_cli(cmd, "--task-id", bad, *extra)
                    self.assertEqual(code, 2, f"{cmd} {extra} --task-id {bad!r}: {o}{e}")
                    self.assertIn("--task-id", o + e)
                    self.assertNotIn("Traceback", o + e)
        self.assertEqual(self.files_under(self.tmp), before)
        self.assertFalse(os.path.exists(outside))
        self.assertFalse(os.path.exists(self.out))
        self.assertEqual(STATE.count("GET", "/api/v3/contents"), 0)
        self.assertEqual(STATE.count("DELETE", "/api/v3/contents"), 0)

    def test_task_id_with_safe_name_still_works(self):
        self.seed_task()
        code, o, e = self.run_cli("pobierz", "--task-id", "t1", "--name", "E01-S03-005.v2",
                                  "--execute")
        self.assertEqual(code, 0, o + e)
        d = os.path.join(self.out, "klip", "E01-S03-005.v2")
        with open(os.path.join(d, "E01-S03-005.v2.mp4"), "rb") as fh:
            self.assertEqual(fh.read(), VIDEO_BYTES)
        self.assertEqual(self.files_under(self.tmp).count("spec.json"), 1)
        # bez --name nazwa = task id
        code, o, e = self.run_cli("pobierz", "--task-id", "t1", "--execute")
        self.assertEqual(code, 0, o + e)
        self.assertTrue(os.path.isfile(os.path.join(self.out, "klip", "t1", "t1.mp4")))

    def test_symlinked_output_dirs_cannot_redirect_writes(self):
        """E-3-1: obrona realpath: dowiazanie symboliczne w <out> (klip, klip/<id>, tts) nie
        przekierowuje zapisu poza --out (kod 2, nic nie zapisane w celu dowiazania)."""
        outside = os.path.join(self.tmp, "poza")
        os.makedirs(outside)
        try:
            os.makedirs(self.out)
            os.symlink(outside, os.path.join(self.out, "klip"))
        except (OSError, NotImplementedError):
            self.skipTest("dowiazania symboliczne niedostepne na tym systemie plikow")
        self.seed_task()
        code, o, e = self.run_cli("pobierz", "--task-id", "t1", "--name", "ok", "--execute")
        self.assertEqual(code, 2, o + e)
        self.assertEqual(self.files_under(outside), [])
        self.assertEqual(STATE.download_hits, [])
        # klip z pliku specyfikacji idzie tym samym kodem (paths_for_clip)
        code, o, e = self.run_cli("klip", self.spec_path, "--id", "T-C1", "--execute", "--budget-usd", "5")
        self.assertEqual(code, 2, o + e)
        self.assertEqual(self.files_under(outside), [])
        os.unlink(os.path.join(self.out, "klip"))
        # dowiazanie na poziomie katalogu klipu: <out>/klip/ok -> poza
        os.makedirs(os.path.join(self.out, "klip"))
        os.symlink(outside, os.path.join(self.out, "klip", "ok"))
        code, o, e = self.run_cli("pobierz", "--task-id", "t1", "--name", "ok", "--execute")
        self.assertEqual(code, 2, o + e)
        self.assertEqual(self.files_under(outside), [])
        # dowiazanie <out>/tts -> poza (kwestie)
        os.symlink(outside, os.path.join(self.out, "tts"))
        code, o, e = self.run_cli("tts", self.spec_path, "--id", "T-L1", "--execute", "--budget-usd", "5")
        self.assertEqual(code, 2, o + e)
        self.assertEqual(self.files_under(outside), [])
        self.assertEqual(STATE.count("POST", "/v1/text-to-speech"), 0)

    # ----- poprawka rundy 5 (E-4-1): dowiazania symboliczne dla logu, metadanych, .tmp/.part/.prev -----

    def symlink_or_skip(self, target, link):
        os.makedirs(os.path.dirname(link), exist_ok=True)
        try:
            os.symlink(target, link)
        except NotImplementedError:
            self.skipTest("dowiazania symboliczne niedostepne na tym systemie plikow")

    def outside_file(self, name="poza.txt"):
        path = os.path.join(self.tmp, name)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write("ORYGINAL")
        return path

    def assertUntouched(self, path):
        with open(path, encoding="utf-8") as fh:
            self.assertEqual(fh.read(), "ORYGINAL", f"zapis poza --out: {path}")

    def test_symlinked_log_cannot_write_outside_out(self):
        """E-4-1: <out>/zero_gen.log.jsonl jako dowiazanie do pliku poza --out: kod 2, plik poza
        --out nietkniety, zadnego wywolania sieciowego (tts, klip, pobierz, anuluj)."""
        outside = self.outside_file("log_poza.jsonl")
        self.symlink_or_skip(outside, os.path.join(self.out, "zero_gen.log.jsonl"))
        self.seed_task()
        for argv in (("tts", self.spec_path, "--id", "T-L1", "--execute", "--budget-usd", "5"),
                     ("klip", self.spec_path, "--id", "T-C1", "--execute", "--budget-usd", "5"),
                     ("pobierz", "--task-id", "t1", "--name", "ok", "--execute"),
                     ("anuluj", "--task-id", "t1", "--execute")):
            code, o, e = self.run_cli(*argv)
            self.assertEqual(code, 2, f"{argv[0]}: {o}{e}")
            self.assertIn("log JSONL", o + e)
            self.assertNotIn("Traceback", o + e)
            self.assertUntouched(outside)
        self.assertEqual(STATE.requests, [], "przy odrzuconym logu nie wolno wysylac zadan")
        self.assertEqual(STATE.download_hits, [])

    def test_symlinked_meta_tmp_and_part_cannot_write_outside_out(self):
        """E-4-1: dowiazania w miejscu plikow pomocniczych (.meta.json, .meta.json.tmp, .mp4.part,
        _last.jpg.part, .mp4.prev) nie przekierowuja zapisu poza --out (kod 2)."""
        self.seed_task()
        for suffix in ("ok.meta.json", "ok.meta.json.tmp", "ok.mp4.part", "ok_last.jpg.part", "ok.mp4"):
            outside = self.outside_file("poza_" + suffix.replace(".", "_"))
            link = os.path.join(self.out, "klip", "ok", suffix)
            self.symlink_or_skip(outside, link)
            code, o, e = self.run_cli("pobierz", "--task-id", "t1", "--name", "ok", "--execute")
            self.assertEqual(code, 2, f"{suffix}: {o}{e}")
            self.assertNotIn("Traceback", o + e)
            self.assertUntouched(outside)
            os.unlink(link)

    def test_symlinked_prev_cannot_write_outside_out(self):
        """E-4-1: <plik>.prev jako dowiazanie poza --out (kopia poprzedniej wersji) jest odrzucone."""
        outside = self.outside_file("prev_poza.txt")
        first = self.run_cli("tts", self.spec_path, "--id", "T-L1", "--execute", "--budget-usd", "5")
        self.assertEqual(first[0], 0, first[1] + first[2])
        res = [os.path.join(dp, f) for dp, _, fns in os.walk(os.path.join(self.out, "tts"))
               for f in fns if not f.endswith(".meta.json")][0]
        self.symlink_or_skip(outside, res + ".prev")
        code, o, e = self.run_cli("tts", self.spec_path, "--id", "T-L1", "--execute", "--budget-usd", "5",
                                  "--force")
        self.assertEqual(code, 2, o + e)
        self.assertUntouched(outside)

    def test_tampered_metadata_cannot_redirect_writes(self):
        """E-3-1: pole id/task_id w metadanych na dysku nie staje sie elementem sciezki zapisu."""
        self.assertEqual(self.run_cli("klip", self.spec_path, "--id", "T-C1", "--execute",
                                      "--budget-usd", "5", "--no-wait")[0], 0)
        mp = os.path.join(self.out, "klip", "T-C1", "T-C1.meta.json")
        meta = load_json(mp)
        STATE.tasks["cgt-mock-001"]["seq"] = ["succeeded"]
        meta["id"] = "../../../evil"
        with open(mp, "w", encoding="utf-8") as fh:
            json.dump(meta, fh)
        before_tmp = self.files_under(self.tmp)
        code, o, e = self.run_cli("pobierz", self.spec_path, "--id", "T-C1", "--execute")
        self.assertEqual(code, 0, o + e)
        self.assertFalse(any("evil" in f for f in self.files_under(self.tmp)), self.files_under(self.tmp))
        self.assertTrue(os.path.isfile(os.path.join(self.out, "klip", "T-C1", "T-C1.mp4")))
        self.assertGreaterEqual(len(self.files_under(self.tmp)), len(before_tmp))
        meta["id"] = "T-C1"
        meta["task_id"] = "../../x"
        with open(mp, "w", encoding="utf-8") as fh:
            json.dump(meta, fh)
        code, o, e = self.run_cli("status", self.spec_path, "--id", "T-C1", "--execute")
        self.assertEqual(code, 2, o + e)
        self.assertIn("task_id", o + e)

    def test_compose_clip_ids_and_path_helpers_reject_unsafe_names(self):
        """E-3-1: compose[].clips[] to id klipow (nie sciezki); helpery sciezek same odmawiaja."""
        for bad in ("../../etc/passwd", "a/b", "..", "ze spacja", "/abs"):
            spec = {"version": 1, "clips": [{"id": "A", "prompt_en": "x"}],
                    "compose": [{"id": "M", "clips": ["A", bad]}]}
            code, o, e = self.run_cli("zloz", self.write_spec(spec, "montaz_zly_klip.json"), "--all")
            self.assertEqual(code, 1, f"{bad!r}: {o}{e}")
            self.assertIn("clips", o + e)
            self.assertNotIn("Traceback", o + e)
        for bad in ("../x", "a/b", "..", "", None, 5, "x\n", "/abs"):
            with self.assertRaises(zg.UserError) as cm:
                zg.paths_for_clip(self.out, bad)
            self.assertEqual(cm.exception.code, 2)
            with self.assertRaises(zg.UserError):
                zg.existing_clip_video(self.out, bad)
        with self.assertRaises(zg.UserError) as cm:
            zg.paths_for_line(self.out, {"out_name": "../x.mp3"})
        self.assertEqual(cm.exception.code, 2)
        self.assertIsNone(ec.SAFE_ID.match("x\n"))
        self.assertIsNotNone(ec.SAFE_ID.match("E01-S03-005.mp3"))

    def test_wrong_field_types_give_clean_error_not_traceback(self):
        """E-2-2: zle typy pol specyfikacji to czytelny blad i kod 1 (nie traceback) w kazdym
        poleceniu, ktore buduje zapytania."""
        clip_cases = {
            "first_frame=5": {"first_frame": 5},
            "first_frame=obiekt": {"first_frame": {"a": 1}},
            "last_frame=lista": {"first_frame": "a.png", "last_frame": [1]},
            "references.images=5": {"references": {"images": 5}},
            "references.audio=tekst-ok-lista?": {"references": {"audio": 7}},
            "references.video=obiekt": {"references": {"video": {"a": 1}}},
            "references.images=[5]": {"references": {"images": [5]}},
            "gap_s=x": {"duration_s": {"from_lines": ["L1"], "gap_s": "x"}},
            "pad_s=null-lista": {"duration_s": {"from_lines": ["L1"], "pad_s": [1]}},
            "gap_s=inf": {"duration_s": {"from_lines": ["L1"], "gap_s": float("inf")}},
            "from_lines=[lista]": {"duration_s": {"from_lines": [["L1"]]}},
            "model=lista": {"model": ["x"]},
        }
        for name, extra in clip_cases.items():
            clip = {"id": "A", "prompt_en": "x", **extra}
            spec = {"version": 1, "lines": [{"id": "L1", "voice_id": "V1", "text": "Test."}],
                    "clips": [clip]}
            sp = self.write_spec(spec, "typy_klip.json")
            for cmd in ("klip", "kosztorys"):
                code, out, err = self.run_cli(cmd, sp, "--all")
                self.assertEqual(code, 1, f"{cmd} {name}: {out}{err}")
                self.assertNotIn("Traceback", out + err, f"{cmd} {name}")
                self.assertIn("BLAD", out + err, f"{cmd} {name}")
        line_cases = {"settings=lista": {"settings": [1]}, "settings=tekst": {"settings": "x"},
                      "model=lista": {"model": ["x"]}, "text=liczba": {"text": 5}}
        for name, extra in line_cases.items():
            spec = {"version": 1, "lines": [{"id": "L1", "voice_id": "V1", "text": "Test.", **extra}]}
            sp = self.write_spec(spec, "typy_tts.json")
            for cmd in ("tts", "kosztorys"):
                code, out, err = self.run_cli(cmd, sp, "--all")
                self.assertEqual(code, 1, f"{cmd} {name}: {out}{err}")
                self.assertNotIn("Traceback", out + err, f"{cmd} {name}")
        self.assertEqual(len(STATE.requests), 0)

    def test_wrong_compose_types_give_clean_error_not_traceback(self):
        """E-2-2: zle typy pol montazu (lines, fps, start_s, offset_s, volume, size, clips)."""
        bad_comps = {
            "lines=[tekst]": {"lines": ["x"]},
            "lines=tekst": {"lines": "x"},
            "fps=abc": {"fps": "abc"},
            "fps=0": {"fps": 0},
            "fps=true": {"fps": True},
            "start_s=tekst": {"lines": [{"line": "L1", "start_s": "x"}]},
            "offset_s=lista": {"lines": [{"line": "L1", "clip": "A", "offset_s": [1]}]},
            "volume=ujemny": {"lines": [{"line": "L1", "start_s": 0, "volume": -1}]},
            "line=brak": {"lines": [{"start_s": 0}]},
            "size=zly": {"size": "duzy"},
            "clips=tekst": {"clips": "A"},
            "clip_audio=zly": {"clip_audio": "glosno"},
        }
        for name, extra in bad_comps.items():
            comp = {"id": "M", "clips": ["A"], **extra}
            spec = {"version": 1, "clips": [{"id": "A", "prompt_en": "x"}],
                    "lines": [{"id": "L1", "voice_id": "V1", "text": "Test."}], "compose": [comp]}
            sp = self.write_spec(spec, "typy_montaz.json")
            for extra_args in ((), ("--execute",)):
                code, out, err = self.run_cli("zloz", sp, "--all", *extra_args)
                self.assertEqual(code, 1, f"{name} {extra_args}: {out}{err}")
                self.assertNotIn("Traceback", out + err, name)
                self.assertIn("compose", out + err, name)

    def test_unexpected_type_error_is_caught_as_clean_error(self):
        """E-2-2: siatka bezpieczenstwa w main(): niespodziewany ValueError/TypeError z glebi
        kodu daje komunikat BLAD i kod 1; ZERO_GEN_DEBUG=1 dolacza szczegoly."""
        def boom(*_a, **_k):
            raise TypeError("sztuczny blad typu")
        sp = self.write_spec(SPEC, "siatka.json")
        original = zg.cmd_kosztorys
        zg.cmd_kosztorys = boom  # build_parser czyta te nazwe przy kazdym wywolaniu main()
        try:
            e1 = io.StringIO()
            code = zg.main(["kosztorys", sp], env=self.env(), out=io.StringIO(), err=e1)
            self.assertEqual(code, 1)
            self.assertIn("BLAD", e1.getvalue())
            self.assertIn("TypeError", e1.getvalue())
            self.assertNotIn("Traceback", e1.getvalue())
            e2 = io.StringIO()
            code = zg.main(["kosztorys", sp], env=self.env(ZERO_GEN_DEBUG="1"), out=io.StringIO(), err=e2)
            self.assertEqual(code, 1)
            self.assertIn("Traceback", e2.getvalue())
        finally:
            zg.cmd_kosztorys = original

    def test_runbook_step10_expected_output_matches_real_output(self):
        """E-2-3: runbook opisuje wynik tts tak, jak skrypt go wypisuje ('[OK] <id> -> ...'),
        a nie nazwa zdarzenia z logu JSONL."""
        code, out, err = self.run_cli("tts", self.spec_path, "--id", "T-L1", "--execute",
                                      "--budget-usd", "1")
        self.assertEqual(code, 0, out + err)
        self.assertRegex(out, r"\[OK\] T-L1 -> .*T-L1\.mp3 \(")
        self.assertNotIn("tts_gotowe", out)  # to zdarzenie logu, nie wydruk
        rb = os.path.join(os.path.dirname(os.path.dirname(ROOT)), "docs", "produkcja", "integracja",
                          "RUNBOOK_wlasciciel.md")
        if not os.path.isfile(rb):
            self.skipTest("brak RUNBOOK_wlasciciel.md obok narzedzia (test dokumentu)")
        text = read_text(rb)
        step10 = text[text.index("## Krok 10."):text.index("## Krok 11.")]
        self.assertIn("[OK] TEST-L1", step10)
        self.assertNotIn("Oczekiwany wynik: `tts_gotowe`", step10)
        for para in step10.split("\n\n"):  # nazwa zdarzenia tylko w kontekscie pliku logu
            if "tts_gotowe" in para:
                self.assertIn("zero_gen.log.jsonl", para)


# ---------------------------------------------------------------------------
# tts (ElevenLabs)
# ---------------------------------------------------------------------------

class TestTts(Base):
    def tts(self, *extra, ids="T-L1"):
        return self.run_cli("tts", self.spec_path, "--id", ids, "--execute", "--budget-usd", "1", *extra)

    def test_tts_full_flow(self):
        code, out, err = self.tts()
        self.assertEqual(code, 0, out + err)
        mp3 = os.path.join(self.out, "tts", "T-L1.mp3")
        text = SPEC["lines"][0]["text"]
        expected, exp_dur = synthetic_mp3(len(text) / 10.0)
        with open(mp3, "rb") as fh:
            self.assertEqual(fh.read(), expected)
        meta = load_json(os.path.join(self.out, "tts", "T-L1.meta.json"))
        self.assertAlmostEqual(meta["duration_s"], exp_dur, delta=0.002)
        self.assertEqual(meta["chars"], len(text))
        self.assertAlmostEqual(meta["actual_usd"], len(text) * 0.08 / 1000, places=6)
        self.assertEqual(meta["model"], "eleven_v4")
        self.assertEqual(meta["provider_request_id"], "mock-req-001")
        self.assertEqual(len(meta["sha256"]), 64)
        m, path, hdr, body = [r for r in STATE.requests if r[0] == "POST"][0]
        self.assertEqual(urllib.parse.urlsplit(path).path, "/v1/text-to-speech/VOICEPRZYKLAD1")
        self.assertEqual(urllib.parse.parse_qs(urllib.parse.urlsplit(path).query), {"output_format": ["mp3_44100_128"]})
        self.assertEqual(hdr["xi-api-key"], ELEVEN_KEY)
        payload = json.loads(body.decode())
        self.assertEqual(payload["model_id"], "eleven_v4")
        self.assertEqual(payload["text"], text)
        self.assertEqual(payload["language_code"], "pl")
        # eleven_v4: tylko stability i similarity_boost (style/speed pominiete wg dokumentacji)
        self.assertEqual(payload["voice_settings"], {"stability": 0.5, "similarity_boost": 0.75})
        self.assertIn("settings.style pominiete", out)
        recs = self.log_records()
        done = [r for r in recs if r["zdarzenie"] == "tts_gotowe"][0]
        self.assertEqual(done["polecenie"], "tts")
        self.assertIsNotNone(done["koszt_faktyczny_usd"])
        self.assertNoSecrets(out, err, self.all_text(self.out))

    def test_other_model_keeps_all_settings(self):
        code, out, err = self.tts(ids="T-L2")
        self.assertEqual(code, 0, out + err)
        payload = json.loads([r for r in STATE.requests if r[0] == "POST"][0][3].decode())
        self.assertEqual(payload["model_id"], "eleven_multilingual_v2")
        self.assertEqual(payload["voice_settings"], {"style": 0.2})

    def test_idempotence(self):
        self.assertEqual(self.tts()[0], 0)
        code, out, err = self.tts()
        self.assertEqual(code, 0)
        self.assertIn("POMINIETO", out)
        self.assertEqual(STATE.count("POST", "/v1/text-to-speech"), 1)
        self.assertEqual(self.tts("--force")[0], 0)
        self.assertEqual(STATE.count("POST", "/v1/text-to-speech"), 2)

    def test_retry_429_and_5xx(self):
        STATE.tts_script = ["429", "500"]
        code, out, err = self.tts()
        self.assertEqual(code, 0, out + err)
        self.assertEqual(STATE.count("POST", "/v1/text-to-speech"), 3)

    def test_ambiguous_drop_not_retried(self):
        STATE.tts_script = ["drop"]
        code, out, err = self.tts()
        self.assertEqual(code, 1)
        self.assertEqual(STATE.count("POST", "/v1/text-to-speech"), 1)

    def test_wrong_key_reports_401_without_leak(self):
        code, out, err = self.run_cli("tts", self.spec_path, "--id", "T-L1", "--execute", "--budget-usd", "1",
                                      env=self.env(ELEVENLABS_API_KEY="zly-klucz-testowy-0001"))
        self.assertEqual(code, 1)
        self.assertIn("401", out)
        self.assertNotIn("zly-klucz-testowy-0001", out + err)

    def test_budget_stops_remaining_items(self):
        spec = json.loads(json.dumps(SPEC))
        spec["lines"][0]["text"] = "x" * 5000
        spec["lines"][1] = dict(spec["lines"][1], text="y" * 5000, model="eleven_multilingual_v2")
        self.spec_path = self.write_spec(spec)
        # kazda ~0.40 USD (5000 zn. x 0.08/1000); limit 0.5 USD: preflight odrzuca obie razem
        code, out, err = self.run_cli("tts", self.spec_path, "--all", "--execute", "--budget-usd", "0.5")
        self.assertEqual(code, 3, out + err)
        self.assertEqual(STATE.requests, [])

    def test_spec_validation_errors(self):
        spec = json.loads(json.dumps(SPEC))
        spec["lines"][0]["voice_id"] = ""
        spec["lines"][1]["text"] = ""
        self.spec_path = self.write_spec(spec)
        code, out, err = self.run_cli("tts", self.spec_path, "--all")
        self.assertEqual(code, 1)
        self.assertIn("voice_id", out)
        self.assertIn("text", out)

    def test_unknown_field_in_spec_is_error(self):
        spec = json.loads(json.dumps(SPEC))
        spec["clips"][0]["seeed"] = 1
        self.spec_path = self.write_spec(spec)
        code, out, err = self.run_cli("klip", self.spec_path, "--all")
        self.assertEqual(code, 1)
        self.assertIn("seeed", err)

    def test_modele_lists_models_via_api(self):
        code, out, err = self.run_cli("modele", "--execute")
        self.assertEqual(code, 0, out + err)
        self.assertIn("eleven_v4", out)
        self.assertIn("polski: tak", out)
        self.assertNotIn("scribe_v3", out)
        self.assertIn("dreamina-seedance-2-5-260628", out)
        self.assertNoSecrets(out, err)


# ---------------------------------------------------------------------------
# Funkcje czyste: budowa zapytan, dopasowanie czasu, koszt
# ---------------------------------------------------------------------------

def _cfg():
    return {"seedance_model": "dreamina-seedance-2-5-260628", "elevenlabs_model": "eleven_v4",
            "default_resolution": "720p", "default_ratio": "16:9"}


def _build(clip, quality="final", style=None, audio=None, embed=False, base_dir=".", **kw):
    return sc.build_clip_request(clip, cfg=_cfg(), quality=quality, style=style,
                                 audio_durations=audio or {}, base_dir=base_dir, embed=embed,
                                 audio_len_fn=kw.pop("audio_len_fn", None), **kw)


class TestBuildRequest(unittest.TestCase):
    def test_first_frame_forces_adaptive_and_roles(self):
        r = _build({"id": "a", "prompt_en": "p", "duration_s": 5, "ratio": "16:9",
                    "first_frame": "https://example.com/a.png", "last_frame": "asset://X1"})
        self.assertEqual(r["errors"], [])
        self.assertEqual(r["mode"], "first_last_frame")
        self.assertEqual(r["body"]["ratio"], "adaptive")
        roles = [c.get("role") for c in r["body"]["content"][1:]]
        self.assertEqual(roles, ["first_frame", "last_frame"])

    def test_modes_are_mutually_exclusive(self):
        r = _build({"id": "a", "prompt_en": "p", "first_frame": "https://e.com/a.png",
                    "references": {"images": ["https://e.com/b.png"]}})
        self.assertTrue(any("wykluczaja" in e for e in r["errors"]))
        r = _build({"id": "a", "prompt_en": "p", "last_frame": "https://e.com/a.png"})
        self.assertTrue(any("last_frame wymaga first_frame" in e for e in r["errors"]))

    def test_reference_roles_and_content_types(self):
        r = _build({"id": "a", "prompt_en": "p", "duration_s": 6,
                    "references": {"images": ["https://e.com/1.png", "https://e.com/2.png"],
                                   "audio": ["https://e.com/v.mp3"],
                                   "video": [{"url": "https://e.com/v.mp4", "duration_s": 6}]}})
        self.assertEqual(r["errors"], [])
        c = r["body"]["content"]
        self.assertEqual([(i["type"], i["role"]) for i in c[1:]],
                         [("image_url", "reference_image"), ("image_url", "reference_image"),
                          ("video_url", "reference_video"), ("audio_url", "reference_audio")])
        self.assertEqual(r["mode"], "reference")
        est = bg.estimate_seedance(r["model"], r["resolution"], r["ratio"], r["duration"], r["input_video_s"])
        self.assertFalse(est["confirmed"])  # wejscie wideo: minimum tokenow NIEPOTWIERDZONE

    def test_local_files_become_base64_only_when_embed(self):
        with tempfile.TemporaryDirectory() as d:
            img = os.path.join(d, "ref.PNG")
            aud = os.path.join(d, "voice.mp3")
            write_bytes(img, b"\x89PNG" + b"0" * 10)
            mp3, _ = synthetic_mp3(3.0)
            write_bytes(aud, mp3)
            clip = {"id": "a", "prompt_en": "p", "references": {"images": ["ref.PNG"], "audio": ["voice.mp3"]}}
            preview_r = _build(clip, base_dir=d, audio_len_fn=ec.audio_duration)
            self.assertEqual(preview_r["errors"], [])
            self.assertIn("<base64 14 B>", preview_r["body"]["content"][1]["image_url"]["url"])
            real = _build(clip, base_dir=d, embed=True, audio_len_fn=ec.audio_duration)
            self.assertTrue(real["body"]["content"][1]["image_url"]["url"].startswith("data:image/png;base64,"))
            self.assertTrue(real["body"]["content"][2]["audio_url"]["url"].startswith("data:audio/mp3;base64,"))
            self.assertEqual(preview_r["hash_material"], real["hash_material"])  # hash niezalezny od trybu

    def test_local_video_not_allowed_and_audio_limits(self):
        r = _build({"id": "a", "prompt_en": "p", "references": {"video": ["clip.mp4"]}})
        self.assertTrue(any("tylko jako URL" in e for e in r["errors"]))
        with tempfile.TemporaryDirectory() as d:
            short = os.path.join(d, "s.mp3")
            write_bytes(short, synthetic_mp3(1.0)[0])
            r = _build({"id": "a", "prompt_en": "p", "references": {"audio": ["s.mp3"]}}, base_dir=d,
                       audio_len_fn=ec.audio_duration)
            self.assertTrue(any("2-30 s" in e for e in r["errors"]))

    def test_resolution_by_quality(self):
        c = {"id": "a", "prompt_en": "p", "duration_s": 4, "resolution": "1080p"}
        self.assertEqual(_build(c, "draft")["resolution"], "480p")
        self.assertEqual(_build(c, "final")["resolution"], "1080p")
        c["resolution"] = "480p"
        self.assertEqual(_build(c, "final")["resolution"], "720p")

    def test_seed_and_omit_seed(self):
        c = {"id": "a", "prompt_en": "p", "duration_s": 4, "seed": 7}
        self.assertEqual(_build(c)["body"]["seed"], 7)
        self.assertNotIn("seed", _build(c, omit_seed=True)["body"])
        self.assertTrue(any("seed" in w for w in _build(c)["warnings"]))
        self.assertTrue(_build(dict(c, seed=-5))["errors"])

    def test_prompt_style_variants(self):
        c = {"id": "a", "prompt_en": {"REALISTYCZNY": "real", "ANIME": "anime"}, "duration_s": 4}
        self.assertEqual(_build(c, style="ANIME")["body"]["content"][0]["text"], "anime")
        self.assertTrue(_build(c)["errors"])
        self.assertTrue(_build(dict(c, style="XYZ"))["errors"])

    def test_duration_rules(self):
        m = "dreamina-seedance-2-5-260628"
        d = {"L1": (2.5, "pomiar"), "L2": (10.2, "pomiar"), "L3": (29.9, "pomiar"), "L4": (8.0, "pomiar")}
        self.assertEqual(sc.resolve_duration({"from_lines": ["L1"]}, m, d)[0], 4)       # 3.0 s -> minimum 4 s
        self.assertEqual(sc.resolve_duration({"from_lines": ["L2"]}, m, d)[0], 11)      # ceil(10.7)
        self.assertEqual(sc.resolve_duration({"from_lines": ["L2"], "pad_s": 0}, m, d)[0], 11)  # ceil(10.2)
        self.assertIsNotNone(sc.resolve_duration({"from_lines": ["L3"]}, m, d)[2])      # 30.4 s > 30
        self.assertEqual(sc.resolve_duration({"from_lines": ["L4", "L4"], "gap_s": 0.4, "pad_s": 0.5}, m, d)[0], 17)
        self.assertEqual(sc.resolve_duration(-1, m, {})[0], -1)
        self.assertIsNotNone(sc.resolve_duration(3, m, {})[2])
        self.assertIsNotNone(sc.resolve_duration(31, m, {})[2])
        self.assertEqual(sc.resolve_duration(30, m, {})[0], 30)
        self.assertIsNotNone(sc.resolve_duration(20, "dreamina-seedance-2-0-260128", {})[2])
        self.assertIsNotNone(sc.resolve_duration({"from_lines": ["NOPE"]}, m, d)[2])
        self.assertIn("WYLICZENIE", sc.resolve_duration({"from_lines": ["L1"]}, m, {"L1": (2.5, "WYLICZENIE")})[1])


class TestCost(unittest.TestCase):
    def test_seedance_estimates_match_documented_billing_examples(self):
        m = "dreamina-seedance-2-5-260628"
        # przyklady z cennika (5 s, 16:9, bez wideo): 480p 0.514, 720p 1.156, 1080p 2.843, 4K 4.568 USD
        for res, exp in (("480p", 0.514), ("720p", 1.156), ("1080p", 2.843), ("4k", 4.568)):
            self.assertAlmostEqual(bg.estimate_seedance(m, res, "16:9", 5)["usd"], exp, delta=0.002, msg=res)
        flash = "dreamina-seedance-2-5-flash-261115"
        self.assertAlmostEqual(bg.estimate_seedance(flash, "480p", "16:9", 5)["usd"], 0.336, delta=0.002)
        self.assertAlmostEqual(bg.estimate_seedance(flash, "720p", "16:9", 5)["usd"], 0.756, delta=0.003)
        self.assertIsNone(bg.estimate_seedance(flash, "1080p", "16:9", 5)["usd"])  # model nie obsluguje 1080p
        self.assertIsNone(bg.estimate_seedance("nieznany-model", "720p", "16:9", 5)["usd"])
        self.assertAlmostEqual(bg.estimate_seedance("nieznany-model", "720p", "16:9", 5,
                                                    overrides={"usd_per_mtok": 10.0})["usd"],
                               5 * 1280 * 720 * 24 / 1024 * 10.0 / 1e6, places=5)

    def test_auto_duration_assumes_30s(self):
        e = bg.estimate_seedance("dreamina-seedance-2-5-260628", "720p", "16:9", -1)
        self.assertAlmostEqual(e["usd"], 1.1556 * 6, delta=0.01)
        self.assertTrue(any("30 s" in n for n in e["notes"]))

    def test_tts_estimate(self):
        self.assertAlmostEqual(bg.estimate_tts("eleven_v4", 1000)["usd"], 0.08)
        self.assertAlmostEqual(bg.estimate_tts("eleven_flash_v2_5", 1000)["usd"], 0.04)
        e = bg.estimate_tts("eleven_nieznany", 1000)
        self.assertFalse(e["confirmed"])
        self.assertAlmostEqual(e["usd"], 0.08)

    def test_guard_logic(self):
        g = bg.BudgetGuard(1.0)
        self.assertAlmostEqual(g.preflight([("a", 0.4), ("b", 0.6)]), 1.0)
        with self.assertRaises(bg.BudgetExceeded):
            g.preflight([("a", 0.6), ("b", 0.6)])
        with self.assertRaises(bg.BudgetExceeded):
            g.preflight([("a", None)])
        g.record(0.7)
        with self.assertRaises(bg.BudgetExceeded):
            g.before_item("c", 0.4)
        self.assertRaises(ValueError, bg.parse_limit, "0")
        self.assertEqual(bg.parse_limit("2,5"), 2.5)


# ---------------------------------------------------------------------------
# Dlugosc audio bez bibliotek, ffprobe, montaz ffmpeg
# ---------------------------------------------------------------------------

class TestAudioDuration(unittest.TestCase):
    def test_synthetic_mp3_exact(self):
        for sec in (0.5, 2.5, 12.34):
            data, exp = synthetic_mp3(sec)
            self.assertAlmostEqual(ec.mp3_duration(data), exp, places=6)

    def test_id3_tag_and_trailing_tag_are_skipped(self):
        data, exp = synthetic_mp3(3.0)
        id3 = b"ID3\x03\x00\x00" + bytes([0, 0, 0, 20]) + b"\x00" * 20
        self.assertAlmostEqual(ec.mp3_duration(id3 + data + b"TAG" + b"\x00" * 125), exp, places=6)

    def test_garbage_raises(self):
        with self.assertRaises(ec.AudioDurationError):
            ec.mp3_duration(b"to nie jest mp3" * 50)

    @unittest.skipUnless(HAVE_FF, "ffmpeg/ffprobe niedostepny - test porownania z ffprobe pominiety")
    def test_matches_ffprobe_on_real_encoded_mp3(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "s.mp3")
            r = subprocess.run([FFMPEG, "-v", "error", "-f", "lavfi", "-i", "sine=frequency=440:duration=2.6",
                                "-c:a", "libmp3lame", "-b:a", "128k", "-y", p], capture_output=True)
            if r.returncode != 0:
                self.skipTest("ffmpeg bez libmp3lame - test pominiety")
            mine = ec.audio_duration(p)
            ref = ec.ffprobe_duration(p)
            self.assertAlmostEqual(mine, ref, delta=0.06)
            self.assertAlmostEqual(mine, 2.6, delta=0.1)

    def test_wav_duration(self):
        import wave
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "a.wav")
            with wave.open(p, "wb") as w:
                w.setnchannels(1)
                w.setsampwidth(2)
                w.setframerate(8000)
                w.writeframes(b"\x00\x00" * 12000)
            self.assertAlmostEqual(ec.audio_duration(p), 1.5, places=6)

    def test_missing_ffprobe_message(self):
        with _patched(ec.shutil, "which", lambda name: None):
            with tempfile.TemporaryDirectory() as d:
                p = os.path.join(d, "a.ogg")
                write_bytes(p, b"x")
                with self.assertRaises(ec.AudioDurationError) as cm:
                    ec.audio_duration(p)
                self.assertIn("brak ffprobe", str(cm.exception))


@unittest.skipUnless(HAVE_FF, "ffmpeg/ffprobe niedostepny - test skladania (zloz) pominiety")
class TestCompose(Base):
    def make_clip(self, cid, seconds, audio):
        d = os.path.join(self.out, "klip", cid)
        os.makedirs(d, exist_ok=True)
        cmd = [FFMPEG, "-v", "error", "-f", "lavfi", "-i", f"testsrc=size=320x180:rate=24:duration={seconds}"]
        if audio:
            cmd += ["-f", "lavfi", "-i", f"sine=frequency=330:duration={seconds}", "-c:a", "aac", "-shortest"]
        cmd += ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-y", os.path.join(d, cid + ".mp4")]
        r = subprocess.run(cmd, capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr.decode())

    def make_line_audio(self, name, seconds):
        os.makedirs(os.path.join(self.out, "tts"), exist_ok=True)
        p = os.path.join(self.out, "tts", name)
        r = subprocess.run([FFMPEG, "-v", "error", "-f", "lavfi", "-i", f"sine=frequency=880:duration={seconds}",
                            "-c:a", "libmp3lame", "-y", p], capture_output=True)
        if r.returncode != 0:
            self.skipTest("ffmpeg bez libmp3lame")

    def probe(self, path):
        raw = subprocess.run([FFPROBE, "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height",
                              "-of", "json", path], capture_output=True, text=True).stdout
        return json.loads(raw)

    def test_compose_concat_and_overlay(self):
        self.make_clip("C1", 1.5, audio=True)
        self.make_clip("C2", 1.0, audio=False)
        self.make_line_audio("T-L1.mp3", 1.2)
        spec = json.loads(json.dumps(SPEC))
        spec["compose"] = [{"id": "M1", "clips": ["C1", "C2"], "clip_audio": "keep",
                            "lines": [{"line": "T-L1", "clip": "C2", "offset_s": 0.1}]}]
        sp = self.write_spec(spec)
        code, out, err = self.run_cli("zloz", sp, "--id", "M1")
        self.assertEqual(code, 0, out + err)
        self.assertIn("DRY-RUN", out)
        self.assertFalse(os.path.exists(os.path.join(self.out, "montaz")))
        code, out, err = self.run_cli("zloz", sp, "--id", "M1", "--execute")
        self.assertEqual(code, 0, out + err)
        outp = os.path.join(self.out, "montaz", "M1.mp4")
        info = self.probe(outp)
        self.assertAlmostEqual(float(info["format"]["duration"]), 2.5, delta=0.2)
        types = [s["codec_type"] for s in info["streams"]]
        self.assertIn("video", types)
        self.assertIn("audio", types)
        vs = [s for s in info["streams"] if s["codec_type"] == "video"][0]
        self.assertEqual((vs["width"], vs["height"]), (320, 180))
        meta = load_json(os.path.join(self.out, "montaz", "M1.meta.json"))
        self.assertTrue(meta["has_audio"])
        code, out, err = self.run_cli("zloz", sp, "--id", "M1", "--execute")
        self.assertIn("pominieto", out)
        self.assertEqual(STATE.requests, [], "zloz jest lokalne - bez sieci")
        self.assertNoSecrets(self.all_text(self.out))

    # ----- poprawka rundy 5 (E-4-1): zloz nie zapisuje poza --out przez dowiazania -----

    def compose_spec(self, name="E41.json"):
        spec = {"version": 1, "clips": [{"id": "c1", "prompt_en": "x"}],
                "compose": [{"id": "m1", "clips": ["c1"], "output_file": "m1.mp4"}]}
        return self.write_spec(spec, name)

    def tree(self, root):
        found = []
        for dp, dn, fns in os.walk(root):
            found.extend(os.path.relpath(os.path.join(dp, f), root) for f in fns)
        return sorted(found)

    def test_zloz_symlinked_montaz_dir_refused(self):
        """E-4-1 (1): <out>/montaz jako dowiazanie do katalogu poza --out, klip na miejscu:
        zloz --execute konczy sie kodem 2, nic nie powstaje poza --out (ani m1.mp4, ani meta)."""
        self.make_clip("c1", 1.0, audio=False)
        outside = os.path.join(self.tmp, "poza_montaz")
        os.makedirs(outside)
        try:
            os.symlink(outside, os.path.join(self.out, "montaz"))
        except (OSError, NotImplementedError):
            self.skipTest("dowiazania symboliczne niedostepne")
        sp = self.compose_spec()
        for extra in ((), ("--execute",)):
            code, o, e = self.run_cli("zloz", sp, "--all", *extra)
            self.assertEqual(code, 2, f"{extra}: {o}{e}")
            self.assertIn("montazu", o + e)
            self.assertNotIn("Traceback", o + e)
            self.assertEqual(self.tree(outside), [])

    def test_zloz_symlinked_output_and_meta_refused(self):
        """E-4-1: <out>/montaz/m1.mp4, m1.meta.json i m1.meta.json.tmp jako dowiazania do plikow
        poza --out: kod 2, pliki poza --out nietkniete."""
        self.make_clip("c1", 1.0, audio=False)
        sp = self.compose_spec()
        os.makedirs(os.path.join(self.out, "montaz"))
        for name in ("m1.mp4", "m1.meta.json", "m1.meta.json.tmp"):
            outside = os.path.join(self.tmp, "poza_" + name)
            with open(outside, "w", encoding="utf-8") as fh:
                fh.write("ORYGINAL")
            link = os.path.join(self.out, "montaz", name)
            try:
                os.symlink(outside, link)
            except (OSError, NotImplementedError):
                self.skipTest("dowiazania symboliczne niedostepne")
            code, o, e = self.run_cli("zloz", sp, "--all", "--execute")
            self.assertEqual(code, 2, f"{name}: {o}{e}")
            self.assertNotIn("Traceback", o + e)
            with open(outside, encoding="utf-8") as fh:
                self.assertEqual(fh.read(), "ORYGINAL", name)
            os.unlink(link)

    def test_zloz_symlinked_log_refused(self):
        """E-4-1 (2): <out>/zero_gen.log.jsonl jako dowiazanie do pliku poza --out: zloz --execute
        konczy sie kodem 2, wpis zloz_gotowe nie trafia poza --out, montaz nie powstaje."""
        self.make_clip("c1", 1.0, audio=False)
        outside = os.path.join(self.tmp, "log_poza.jsonl")
        with open(outside, "w", encoding="utf-8") as fh:
            fh.write("ORYGINAL")
        try:
            os.symlink(outside, os.path.join(self.out, "zero_gen.log.jsonl"))
        except (OSError, NotImplementedError):
            self.skipTest("dowiazania symboliczne niedostepne")
        code, o, e = self.run_cli("zloz", self.compose_spec(), "--all", "--execute")
        self.assertEqual(code, 2, o + e)
        self.assertIn("log JSONL", o + e)
        with open(outside, encoding="utf-8") as fh:
            self.assertEqual(fh.read(), "ORYGINAL")
        self.assertFalse(os.path.exists(os.path.join(self.out, "montaz", "m1.mp4")))

    def test_zloz_regular_dirs_still_work(self):
        """E-4-1: obrona nie psuje zwyklego przebiegu (brak dowiazan: kod 0, wynik w --out)."""
        self.make_clip("c1", 1.0, audio=False)
        code, o, e = self.run_cli("zloz", self.compose_spec(), "--all", "--execute")
        self.assertEqual(code, 0, o + e)
        self.assertTrue(os.path.isfile(os.path.join(self.out, "montaz", "m1.mp4")))
        self.assertTrue(os.path.isfile(os.path.join(self.out, "zero_gen.log.jsonl")))

    def test_compose_reports_missing_inputs(self):
        spec = json.loads(json.dumps(SPEC))
        spec["compose"] = [{"id": "M2", "clips": ["NIE-MA"], "lines": [{"line": "T-L1", "start_s": 0}]}]
        sp = self.write_spec(spec)
        code, out, err = self.run_cli("zloz", sp, "--id", "M2", "--execute")
        self.assertEqual(code, 1)
        self.assertIn("brakuje wejsc", out)

    def test_ffmpeg_command_builder(self):
        cmd = zg.build_ffmpeg_command("ffmpeg", ["a.mp4", "b.mp4"],
                                      [{"duration": 1.0, "has_audio": True}, {"duration": 2.0, "has_audio": False}],
                                      ["l.mp3"], [(0, 1.25, 0.9)], (320, 180), 24, "keep", "o.mp4")
        joined = " ".join(cmd)
        self.assertIn("adelay=1250|1250", joined)
        self.assertIn("anullsrc", joined)          # klip bez audio dostaje cisze
        self.assertIn("normalize=0", joined)
        self.assertIn("concat=n=2:v=1:a=0", joined)


class TestMisc(unittest.TestCase):
    def test_no_diacritics_in_script_output_paths_and_no_secret_defaults(self):
        for name in ("zero_gen.py", "seedance_client.py", "elevenlabs_client.py", "budget_guard.py"):
            src = read_text(os.path.join(ROOT, name))
            self.assertFalse(re.search(r"[ąćęłńóśźżĄĆĘŁŃÓŚŹŻ]", src), f"{name}: znaki diakrytyczne w kodzie")
            self.assertNotRegex(src, r"(?i)(api[_-]?key|token)\s*=\s*[\"'][A-Za-z0-9_\-]{12,}[\"']")

    def test_repo_has_no_secret_values(self):
        """grep po plikach tematu: brak wartosci sekretow (znacznikow testowych i wzorcow kluczy)."""
        repo = os.path.dirname(os.path.dirname(ROOT))
        targets = [os.path.join(ROOT, f) for f in os.listdir(ROOT) if f.endswith((".py", ".md"))]
        runbook = os.path.join(repo, "docs", "produkcja", "integracja", "RUNBOOK_wlasciciel.md")
        if os.path.isfile(runbook):
            targets.append(runbook)
        pat = re.compile(r"(ARK_API_KEY|ELEVENLABS_API_KEY)\s*[=:]\s*[\"']?[A-Za-z0-9_\-]{16,}")
        for t in targets:
            txt = read_text(t)
            if os.path.basename(t) == "test_mock.py":
                continue
            self.assertNotIn("SENTINEL", txt, t)
            self.assertIsNone(pat.search(txt), f"{t}: wartosc wygladajaca na klucz")
            self.assertIsNone(re.search(r"\bsk_[0-9a-f]{20,}", txt), t)

    def test_script_runs_in_isolated_mode_as_subprocess(self):
        r = subprocess.run([sys.executable, "-I", os.path.join(ROOT, "zero_gen.py"), "--version"],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("zero_gen", r.stdout)
        r = subprocess.run([sys.executable, "-I", os.path.join(ROOT, "zero_gen.py"), "modele"],
                           capture_output=True, text=True, env={"PATH": os.environ.get("PATH", "")})
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("eleven_v4", r.stdout)

    def test_python_version(self):
        self.assertGreaterEqual(sys.version_info[:2], (3, 10))


if __name__ == "__main__":
    unittest.main()
