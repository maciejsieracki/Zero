#!/usr/bin/env python3
"""zero_gen.py - sterowanie generowaniem ZERO: Seedance 2.5 (REST BytePlus ModelArk) i
ElevenLabs (tekst na mowe) z jednego pliku specyfikacji JSON.

Tylko biblioteka standardowa (Python 3.10+). ffmpeg/ffprobe opcjonalnie (polecenie `zloz`).

Polecenia: tts, klip, status, pobierz, anuluj, kosztorys, modele, zloz.
DOMYSLNIE DRY-RUN: bez --execute nie ma zadnego polaczenia sieciowego ani zapisu wynikow.
Realne generowanie (tts, klip) wymaga jednoczesnie --execute i --budget-usd N.
Klucze tylko ze zmiennych srodowiskowych ARK_API_KEY i ELEVENLABS_API_KEY.
Szczegoly: README.md, spec_schema.md, docs/produkcja/integracja/RUNBOOK_wlasciciel.md
"""

from __future__ import annotations

import argparse
import datetime
import glob
import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import sys
import time
import traceback

_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:  # dziala tez z `python3 -I zero_gen.py` (tryb izolowany)
    sys.path.insert(0, _HERE)

import budget_guard as bg  # noqa: E402
import elevenlabs_client as ec  # noqa: E402
import seedance_client as sc  # noqa: E402

TOOL_VERSION = "1.0.0"
EXIT_OK, EXIT_ERR, EXIT_SAFETY, EXIT_BUDGET, EXIT_EXPIRED, EXIT_FAILED, EXIT_TIMEOUT = 0, 1, 2, 3, 4, 5, 6
TERMINAL = ("succeeded", "failed", "expired", "cancelled")
URL_TTL_S = 24 * 3600  # video_url wazny 24 h [S2]

DEFAULT_CONFIG = {
    "ark_base_url": sc.DEFAULT_ARK_BASE_URL,
    "elevenlabs_base_url": ec.DEFAULT_ELEVEN_BASE_URL,
    "seedance_model": sc.DEFAULT_SEEDANCE_MODEL,
    "elevenlabs_model": ec.DEFAULT_ELEVEN_MODEL,
    "poll_interval_s": 10.0,
    "timeout_s": 3600.0,
    "http_timeout_s": 60.0,
    "max_retries": 4,
    "backoff_base_s": 1.0,
    "default_resolution": "720p",
    "default_ratio": "16:9",
    "price_override": {},
    "char_limits": {},
}
CLIP_KEYS = {"id", "scene", "prompt_en", "duration_s", "ratio", "resolution", "references",
             "first_frame", "last_frame", "generate_audio", "style", "seed", "model",
             "output_format", "omni_reference_task_type", "return_last_frame", "watermark",
             "execution_expires_after", "comment"}
LINE_KEYS = {"id", "scene", "voice_id", "text", "model", "settings", "output_file",
             "language_code", "seed", "previous_text", "next_text", "apply_text_normalization",
             "output_format", "comment"}
COMPOSE_KEYS = {"id", "clips", "lines", "clip_audio", "output_file", "size", "fps", "comment"}
DEFAULT_KEYS = CLIP_KEYS | LINE_KEYS | {"references"}
SECRET_KEY_RE = re.compile(r"(api[-_]?key|token|secret|authorization|password|xi-api-key)", re.I)


# ---------------------------------------------------------------------------
# Srodowisko uruchomieniowe, redakcja sekretow, log JSONL
# ---------------------------------------------------------------------------

class Redactor:
    def __init__(self, secrets=()):
        self.secrets = [s for s in secrets if s and len(s) >= 4]

    def text(self, s):
        if not isinstance(s, str):
            return s
        for sec in self.secrets:
            s = s.replace(sec, "***")
        return s

    def obj(self, o, _key=None):
        if isinstance(o, dict):
            return {k: ("***" if (SECRET_KEY_RE.search(str(k)) and isinstance(v, str)) else self.obj(v, k))
                    for k, v in o.items()}
        if isinstance(o, list):
            return [self.obj(v) for v in o]
        if isinstance(o, str):
            if o.startswith("data:") and len(o) > 200:
                return o[:60] + f"...<{len(o)} znakow>"
            return self.text(o)
        return o


class Runtime:
    def __init__(self, env=None, out=None, err=None, sleep=None, now=None):
        self.env = dict(os.environ if env is None else env)
        self._out = out or sys.stdout
        self._err = err or sys.stderr
        self.sleep = sleep or time.sleep
        self.now = now or time.time
        self.red = Redactor([self.env.get("ARK_API_KEY", ""), self.env.get("ELEVENLABS_API_KEY", "")])
        self.log = None
        self.out_root = None  # ustawiane przez out_dir(); korzen obrony realpath dla KAZDEGO zapisu

    @staticmethod
    def _write(stream, text):
        try:
            stream.write(text + "\n")
        except UnicodeEncodeError:  # konsola bez UTF-8 (np. stara konsola Windows)
            enc = getattr(stream, "encoding", None) or "ascii"
            stream.write(text.encode(enc, "replace").decode(enc) + "\n")

    def say(self, text=""):
        self._write(self._out, self.red.text(str(text)))

    def warn(self, text):
        self._write(self._err, self.red.text(str(text)))

    def iso(self, ts=None):
        return datetime.datetime.fromtimestamp(self.now() if ts is None else ts,
                                               datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


class JsonlLog:
    def __init__(self, path, rt, command):
        self.path = path
        self.rt = rt
        self.command = command
        inside_out(rt, path, "log JSONL")  # obrona realpath przed utworzeniem czegokolwiek
        os.makedirs(os.path.dirname(path), exist_ok=True)

    def write(self, event, **fields):
        rec = {"ts": self.rt.iso(), "polecenie": self.command, "zdarzenie": event}
        rec.update(fields)
        line = json.dumps(self.rt.red.obj(rec), ensure_ascii=False, sort_keys=False)
        inside_out(self.rt, self.path, "log JSONL")  # ponownie: dowiazanie moglo powstac w trakcie pracy
        with open(self.path, "a", encoding="utf-8") as fh:
            fh.write(line + "\n")


# ---------------------------------------------------------------------------
# Konfiguracja i specyfikacja
# ---------------------------------------------------------------------------

class UserError(Exception):
    def __init__(self, message, code=EXIT_ERR):
        super().__init__(message)
        self.code = code


def load_config(rt, path=None):
    cfg = json.loads(json.dumps(DEFAULT_CONFIG))
    path = path or rt.env.get("ZERO_GEN_CONFIG")
    if path:
        try:
            with open(path, encoding="utf-8") as fh:
                data = json.load(fh)
        except (OSError, ValueError) as exc:
            raise UserError(f"konfiguracja {path}: {exc}") from None
        if not isinstance(data, dict):
            raise UserError("konfiguracja musi byc obiektem JSON")
        for k, v in data.items():
            if SECRET_KEY_RE.search(k):
                raise UserError(f"konfiguracja: pole {k!r} wyglada na sekret - klucze tylko ze "
                                "zmiennych srodowiskowych (ARK_API_KEY, ELEVENLABS_API_KEY)")
            if k not in DEFAULT_CONFIG:
                raise UserError(f"konfiguracja: nieznane pole {k!r}")
            cfg[k] = v
    env_map = {"ARK_BASE_URL": "ark_base_url", "ELEVENLABS_BASE_URL": "elevenlabs_base_url",
               "ZERO_GEN_SEEDANCE_MODEL": "seedance_model",
               "ZERO_GEN_ELEVENLABS_MODEL": "elevenlabs_model"}
    for ev, ck in env_map.items():
        if rt.env.get(ev):
            cfg[ck] = rt.env[ev]
    try:
        cfg["ark_base_url"] = sc.validate_base_url(cfg["ark_base_url"], "ark_base_url")
        cfg["elevenlabs_base_url"] = sc.validate_base_url(cfg["elevenlabs_base_url"],
                                                          "elevenlabs_base_url")
    except ValueError as exc:
        raise UserError(str(exc), EXIT_SAFETY) from None
    return cfg


def load_spec(path):
    try:
        with open(path, encoding="utf-8") as fh:
            spec = json.load(fh)
    except OSError as exc:
        raise UserError(f"specyfikacja {path}: {exc}") from None
    except ValueError as exc:
        raise UserError(f"specyfikacja {path}: niepoprawny JSON: {exc}") from None
    if not isinstance(spec, dict):
        raise UserError("specyfikacja musi byc obiektem JSON (patrz spec_schema.md)")
    errs = []
    top_allowed = {"version", "project", "defaults", "clips", "lines", "compose", "comment"}
    for k in spec:
        if k not in top_allowed and not k.startswith("_"):
            errs.append(f"nieznane pole najwyzszego poziomu: {k!r}")
    if spec.get("version", 1) != 1:
        errs.append("version: obslugiwana wersja 1")
    defaults = spec.get("defaults", {})
    if not isinstance(defaults, dict):
        errs.append("defaults musi byc obiektem")
        defaults = {}
    for k in defaults:
        if k not in DEFAULT_KEYS and not k.startswith("_"):
            errs.append(f"defaults: nieznane pole {k!r}")
    for section, allowed in (("clips", CLIP_KEYS), ("lines", LINE_KEYS), ("compose", COMPOSE_KEYS)):
        items = spec.get(section, [])
        if not isinstance(items, list):
            errs.append(f"{section} musi byc lista")
            continue
        seen = set()
        for i, it in enumerate(items):
            if not isinstance(it, dict):
                errs.append(f"{section}[{i}] musi byc obiektem")
                continue
            iid = it.get("id")
            label = f"{section}[{i}] ({iid})"
            if not isinstance(iid, str) or not ec.SAFE_ID.match(iid):
                errs.append(f"{label}: pole id jest wymagane i moze zawierac tylko litery, cyfry, "
                            "kropke, podkreslenie i myslnik (pierwszy znak: litera lub cyfra; "
                            "bez ukosnikow i spacji) - id tworzy nazwy plikow wynikow")
            for k in it:
                if k not in allowed and not k.startswith("_"):
                    errs.append(f"{label}: nieznane pole {k!r} (dozwolone: {', '.join(sorted(allowed))})")
            if iid in seen:
                errs.append(f"{label}: powtorzone id")
            if isinstance(iid, str):
                seen.add(iid)
            if section == "compose":
                errs.extend(validate_compose_item(it, label))
    if errs:
        raise UserError("specyfikacja niepoprawna:\n  - " + "\n  - ".join(errs))
    spec.setdefault("clips", [])
    spec.setdefault("lines", [])
    spec.setdefault("compose", [])
    spec["_dir"] = os.path.dirname(os.path.abspath(path))
    return spec


def _is_num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def validate_compose_item(it, label):
    """Typy i wartosci pol montazu (compose[]): zle pole to czytelny blad, nie traceback.
    output_file to sama nazwa pliku .mp4 (bez katalogow): wynik zawsze laduje w <out>/montaz/."""
    errs = []
    of = it.get("output_file")
    if of is not None:
        if (not isinstance(of, str) or not ec.SAFE_ID.match(of)
                or not of.lower().endswith(".mp4") or len(of) <= 4):
            errs.append(f"{label}: output_file musi byc sama nazwa pliku .mp4 (litery, cyfry, '.', "
                        "'_', '-'; bez ukosnikow, '..' i sciezek bezwzglednych) - wynik trafia do "
                        "<out>/montaz/")
    clips = it.get("clips")
    if clips is not None and (not isinstance(clips, list) or not all(isinstance(c, str) for c in clips)):
        errs.append(f"{label}: clips musi byc lista id klipow (tekstow)")
    elif clips is not None:
        for c in clips:
            if not ec.SAFE_ID.fullmatch(c):
                errs.append(f"{label}: clips: {c!r} nie jest poprawnym id klipu (litery, cyfry, '.', "
                            "'_', '-'; bez ukosnikow i '..') - id wskazuje plik w <out>/klip/")
    lines = it.get("lines")
    if lines is not None:
        if not isinstance(lines, list):
            errs.append(f"{label}: lines musi byc lista obiektow {{\"line\": ..., ...}}")
        else:
            for j, pl in enumerate(lines):
                where = f"{label}.lines[{j}]"
                if not isinstance(pl, dict):
                    errs.append(f"{where}: musi byc obiektem {{\"line\": \"ID\", \"start_s\": ...}}")
                    continue
                if not isinstance(pl.get("line"), str):
                    errs.append(f"{where}: pole line (id kwestii) jest wymagane i musi byc tekstem")
                if "clip" in pl and not isinstance(pl["clip"], str):
                    errs.append(f"{where}: clip musi byc tekstem (id klipu)")
                for k in ("start_s", "offset_s", "volume"):
                    if k in pl and (not _is_num(pl[k]) or (k == "volume" and pl[k] < 0)):
                        errs.append(f"{where}: {k} musi byc liczba" + (" >= 0" if k == "volume" else ""))
    ca = it.get("clip_audio")
    if ca is not None and ca not in ("mute", "keep"):
        errs.append(f"{label}: clip_audio: mute albo keep")
    size = it.get("size")
    if size is not None and (not isinstance(size, str)
                             or not re.fullmatch(r"\d{2,5}[xX]\d{2,5}", size.strip())):
        errs.append(f"{label}: size w formacie SZEROKOSCxWYSOKOSC, np. 1280x720")
    fps = it.get("fps")
    if fps is not None and (isinstance(fps, bool) or not isinstance(fps, int) or not 1 <= fps <= 240):
        errs.append(f"{label}: fps musi byc liczba calkowita 1-240")
    return errs


def select(items, ids, take_all, what):
    """Filtr --id (powtarzalny, lista po przecinku); bez --id wszystkie."""
    if not ids:
        return list(items)
    wanted = []
    for part in ids:
        wanted.extend([p.strip() for p in part.split(",") if p.strip()])
    by_id = {it.get("id"): it for it in items}
    missing = [w for w in wanted if w not in by_id]
    if missing:
        raise UserError(f"{what}: brak w specyfikacji: {', '.join(missing)}")
    return [by_id[w] for w in wanted]


def spec_hash(material) -> str:
    raw = json.dumps(material, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def sha256_file(path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def in_git_repo(path) -> bool:
    p = os.path.abspath(path)
    while True:
        if os.path.exists(os.path.join(p, ".git")):
            return True
        parent = os.path.dirname(p)
        if parent == p:
            return False
        p = parent


def fmt_usd(v):
    return "?" if v is None else f"{v:.4f} USD"


def read_json(path):
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return None


def write_json(path, data, rt):
    tmp = path + ".tmp"
    inside_out(rt, path, "plik metadanych")
    inside_out(rt, tmp, "plik tymczasowy metadanych")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(rt.red.obj(data), fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    os.replace(tmp, path)


# ---------------------------------------------------------------------------
# Wspolne: bezpieczenstwo wykonania, sciezki, klienci
# ---------------------------------------------------------------------------

def out_dir(args, rt):
    out = os.path.abspath(args.out or rt.env.get("ZERO_GEN_OUT") or "zero_gen_out")
    rt.out_root = out
    return out


def warn_overrun(guard, budget, rt, item_id):
    """Kontrola limitu PO wyniku: koszt faktyczny moze przekroczyc limit (szacunek byl
    sprawdzony przed wyslaniem). Zwraca True, gdy przekroczono (wtedy kod wyjscia 3)."""
    if not guard.overrun():
        return False
    rt.say(f"  [UWAGA] {item_id}: po wyniku koszt faktyczny sesji {fmt_usd(guard.spent)} PRZEKRACZA "
           f"limit {budget:.4f} USD (szacunek przed wyslaniem miescil sie w limicie; dostawca "
           "rozlicza wg faktycznego zuzycia). Wynik zachowano, dalsze pozycje wstrzymane, kod 3.")
    if rt.log is not None:
        rt.log.write("budzet_przekroczony_po_wyniku", id=item_id, wydano_usd=round(guard.spent, 6),
                     limit_usd=budget)
    return True


def require_safe_name(value, what):
    """Kazda nazwa, ktora staje sie elementem sciezki zapisu (--name, --task-id, id klipu, id kwestii,
    output_file), musi byc sama nazwa pliku wg ec.SAFE_ID. Inaczej kod wyjscia 2 (bez zapisu)."""
    if not isinstance(value, str) or not ec.SAFE_ID.fullmatch(value):
        raise UserError(f"{what}: niedozwolona nazwa {value!r} - dozwolone tylko litery, cyfry, '.', "
                        "'_' i '-' (pierwszy znak: litera lub cyfra; bez ukosnikow, '..', sciezek "
                        "bezwzglednych i spacji); nazwa tworzy sciezke zapisu w --out", EXIT_SAFETY)
    return value


def ensure_inside(out, path, what="sciezka"):
    """Obrona realpath: po rozwiazaniu dowiazan symbolicznych sciezka musi lezec wewnatrz --out."""
    try:
        root = os.path.realpath(out)
        real = os.path.realpath(path)
        inside = real != root and os.path.commonpath([root, real]) == root
    except (OSError, RuntimeError, ValueError):
        inside = False
    if not inside:
        raise UserError(f"{what}: sciezka {os.path.basename(path)!r} wychodzi poza katalog wynikow {out} "
                        "(np. przez dowiazanie symboliczne) - zapis odrzucony", EXIT_SAFETY)
    return path


def inside_out(rt, path, what="sciezka"):
    """Kazdy zapis (log, metadane, pliki tymczasowe .tmp/.part, kopie .prev) przechodzi tu: realpath
    wzgledem --out ustawionego przez out_dir(). Brak korzenia = odmowa (kod 2), nie zapis."""
    if rt.out_root is None:
        raise UserError(f"{what}: brak katalogu wynikow --out - zapis odrzucony", EXIT_SAFETY)
    return ensure_inside(rt.out_root, path, what)


def paths_for_line(out, req):
    require_safe_name(req.get("out_name"), "plik kwestii")
    res = ensure_inside(out, os.path.join(out, "tts", req["out_name"]), "plik kwestii")
    stem = os.path.splitext(res)[0]
    return res, ensure_inside(out, stem + ".meta.json", "metadane kwestii")


def paths_for_clip(out, cid, ext=".mp4"):
    require_safe_name(cid, "id klipu")
    d = os.path.join(out, "klip", cid)
    res = {"dir": d, "video": os.path.join(d, cid + ext), "last": os.path.join(d, cid + "_last.jpg"),
           "meta": os.path.join(d, cid + ".meta.json")}
    for key, val in res.items():
        ensure_inside(out, val, f"klip {cid} ({key})")
    return res


def existing_clip_video(out, cid):
    require_safe_name(cid, "id klipu")
    d = os.path.join(out, "klip", cid)
    for ext in (".mp4", ".mov"):
        p = ensure_inside(out, os.path.join(d, cid + ext), f"klip {cid}")
        if os.path.isfile(p):
            return p
    return None


def safety_gate(args, rt, *, needs_budget, key_vars, out, writes=True):
    """Wspolna kontrola trybu wykonania. Zwraca BudgetGuard|None (None = dry-run).
    Rzuca UserError(EXIT_SAFETY) gdy brakuje warunkow."""
    budget = None
    if args.budget_usd is not None:
        try:
            budget = bg.parse_limit(args.budget_usd)
        except ValueError as exc:
            raise UserError(str(exc), EXIT_SAFETY) from None
    if not args.execute:
        return None, budget
    if needs_budget and budget is None:
        raise UserError("Realne wywolanie wymaga jednoczesnie --execute i --budget-usd N "
                        "(limit kosztu w USD). Bez --budget-usd nic nie wyslano.", EXIT_SAFETY)
    missing = [v for v in key_vars if not rt.env.get(v)]
    if missing:
        raise UserError("Brak zmiennej srodowiskowej z kluczem: " + ", ".join(missing) +
                        ". Klucz ustaw tylko w zmiennej (nigdy w pliku ani w czacie); patrz "
                        "RUNBOOK_wlasciciel.md.", EXIT_SAFETY)
    if writes and in_git_repo(out) and not args.allow_in_repo:
        raise UserError(f"Katalog wynikow {out} lezy w repozytorium git. Wyniki (wideo, audio) maja "
                        "trafiac poza repozytorium: podaj --out poza repo (ECHO-069) albo "
                        "--allow-in-repo.", EXIT_SAFETY)
    if not args.all and not args.id and needs_budget:
        raise UserError("Przy --execute podaj --id <id> (powtarzalne/po przecinku) albo --all, "
                        "zeby nie wygenerowac calej specyfikacji przez przypadek.", EXIT_SAFETY)
    return (bg.BudgetGuard(budget) if budget is not None else None), budget


def retry_logger(rt, command, item_id):
    def cb(info):
        rt.warn(f"[ponowienie] {item_id}: proba {info['attempt']} -> {info['error']} "
                f"(czekam {info['delay_s']} s)")
        if rt.log:
            rt.log.write("ponowienie", id=item_id, **info)
    return cb


def make_seedance(cfg, rt, command, item_id):
    return sc.SeedanceClient(cfg["ark_base_url"], rt.env["ARK_API_KEY"],
                             timeout=cfg["http_timeout_s"], retries=cfg["max_retries"],
                             backoff_base=cfg["backoff_base_s"], sleep=rt.sleep,
                             on_retry=retry_logger(rt, command, item_id))


def make_eleven(cfg, rt, command, item_id):
    return ec.ElevenLabsClient(cfg["elevenlabs_base_url"], rt.env["ELEVENLABS_API_KEY"],
                               timeout=max(cfg["http_timeout_s"], 120.0), retries=cfg["max_retries"],
                               backoff_base=cfg["backoff_base_s"], sleep=rt.sleep,
                               on_retry=retry_logger(rt, command, item_id))


def build_lines(spec, cfg, selected, model_override=None):
    reqs = []
    for line in selected:
        r = ec.build_tts_request(line, cfg=cfg, defaults=spec.get("defaults", {}),
                                 model_override=model_override)
        reqs.append(r)
    return reqs


def line_audio_info(spec, cfg, out, rt):
    """{id_kwestii: (sekundy, zrodlo)} z istniejacych plikow (pomiar) lub szacunku znakow."""
    info = {}
    for line in spec["lines"]:
        r = ec.build_tts_request(line, cfg=cfg, defaults=spec.get("defaults", {}))
        res, _ = paths_for_line(out, r)
        sec = None
        if os.path.isfile(res):
            try:
                sec = (ec.audio_duration(res), "pomiar")
            except ec.AudioDurationError as exc:
                rt.warn(f"[uwaga] kwestia {r['id']}: {exc}; uzyto szacunku z liczby znakow")
        if sec is None:
            text = line.get("text") or spec.get("defaults", {}).get("text") or ""
            sec = (ec.estimate_audio_seconds(text), "WYLICZENIE")
        info[r["id"]] = sec
    return info


def last_frames_map(out, spec):
    m = {}
    for clip in spec["clips"]:
        p = paths_for_clip(out, clip["id"])["last"]
        if os.path.isfile(p):
            m[clip["id"]] = p
    return m


def build_clips(spec, cfg, selected, *, quality, style, out, rt, embed, omit_seed):
    audio = line_audio_info(spec, cfg, out, rt)
    lastf = last_frames_map(out, spec)
    cfg2 = dict(cfg)
    cfg2["_spec_defaults"] = spec.get("defaults", {})
    results = []
    for clip in selected:
        r = sc.build_clip_request(clip, cfg=cfg2, quality=quality, style=style,
                                  audio_durations=audio, base_dir=spec["_dir"], embed=embed,
                                  clip_last_frames=lastf, audio_len_fn=safe_audio_len,
                                  omit_seed=omit_seed)
        r["id"] = clip.get("id")
        r["audio_sources"] = audio
        d = clip.get("duration_s", spec.get("defaults", {}).get("duration_s"))
        r["from_lines"] = d.get("from_lines") if isinstance(d, dict) else None
        est = bg.estimate_seedance(r["model"], r["resolution"], r["ratio"], r["duration"],
                                   input_video_s=r["input_video_s"],
                                   overrides=cfg.get("price_override", {}).get("seedance"))
        r["estimate"] = est
        results.append(r)
    return results


def safe_audio_len(path):
    return ec.audio_duration(path)


def preview(rt, obj):
    rt.say(json.dumps(rt.red.obj(obj), ensure_ascii=False, indent=2))


def print_messages(rt, req, label):
    for e in req["errors"]:
        rt.say(f"  [BLAD] {label}: {e}")
    for w in req["warnings"]:
        rt.say(f"  [UWAGA] {label}: {w}")
    for n in req["notes"]:
        rt.say(f"  [NOTA] {label}: {n}")


# ---------------------------------------------------------------------------
# Polecenie: tts
# ---------------------------------------------------------------------------

def cmd_tts(args, rt):
    cfg = load_config(rt, args.config)
    spec = load_spec(args.spec)
    out = out_dir(args, rt)
    selected = select(spec["lines"], args.id, args.all, "kwestie")
    if not selected:
        raise UserError("specyfikacja nie ma kwestii audio (lines)")
    reqs = build_lines(spec, cfg, selected, args.model_id)
    bad = False
    for r in reqs:
        print_messages(rt, r, r["id"])
        bad = bad or bool(r["errors"])
    if bad:
        return EXIT_ERR
    over = cfg.get("price_override", {}).get("elevenlabs")
    for r in reqs:
        r["estimate"] = bg.estimate_tts(r["model"], r["chars"], over)
        r["spec_hash"] = spec_hash(r["hash_material"])
        res, meta_path = paths_for_line(out, r)
        r["res"], r["meta_path"] = res, meta_path
        meta = read_json(meta_path)
        r["skip"] = bool(meta and meta.get("spec_hash") == r["spec_hash"] and os.path.isfile(res)
                         and not args.force)
    todo = [r for r in reqs if not r["skip"]]
    total = sum(r["estimate"]["usd"] for r in todo)
    guard, budget = safety_gate(args, rt, needs_budget=True, key_vars=["ELEVENLABS_API_KEY"], out=out)
    mode = "EXECUTE" if args.execute else "DRY-RUN (bez polaczenia sieciowego i bez zapisu)"
    rt.say(f"tts [{mode}]  kwestie: {len(reqs)}, do wygenerowania: {len(todo)}, "
           f"szacowany koszt: {fmt_usd(total)}")
    rt.say(f"  cennik: {bg.ELEVEN_PRICE_URL} (odczyt {bg.PRICE_SOURCE_DATE}); ceny katalogowe API, "
           "nie rozliczenie planu abonamentowego")
    for r in reqs:
        st = "POMINIETO (ten sam hash specyfikacji; --force wymusza)" if r["skip"] else "do wygenerowania"
        rt.say(f"  - {r['id']}: glos {r['voice_id']}, model {r['model']}, {r['chars']} znakow, "
               f"{fmt_usd(r['estimate']['usd'])} -> {os.path.relpath(r['res'])}  [{st}]")
        for n in r["estimate"]["notes"]:
            rt.say(f"      [NOTA] {n}")
    if budget is not None:
        verdict = "miesci sie w limicie" if total <= budget + 1e-9 else "PRZEKRACZA LIMIT"
        rt.say(f"  limit --budget-usd {budget:.4f} USD: szacunek {verdict}")
    if not args.execute:
        for r in todo:
            rt.say(f"\n  Zapytanie (podglad) dla {r['id']}:")
            rt.say(f"  POST {cfg['elevenlabs_base_url']}/v1/text-to-speech/{r['voice_id']}"
                   f"?output_format={r['query']['output_format']}")
            rt.say("  Naglowki: xi-api-key: ***, Content-Type: application/json")
            preview(rt, r["body"])
        rt.say("\nDRY-RUN: nic nie wyslano. Aby wykonac: dodaj --execute --budget-usd N.")
        return EXIT_OK
    try:
        guard.preflight([(r["id"], r["estimate"]["usd"]) for r in todo])
    except bg.BudgetExceeded as exc:
        rt.say(f"PRZERWANO: {exc}")
        return EXIT_BUDGET
    rt.log = JsonlLog(os.path.join(out, "zero_gen.log.jsonl"), rt, "tts")
    failures = 0
    overrun = False
    for r in todo:
        try:
            guard.before_item(r["id"], r["estimate"]["usd"])
        except bg.BudgetExceeded as exc:
            rt.say(f"PRZERWANO: {exc}")
            return EXIT_BUDGET
        client = make_eleven(cfg, rt, "tts", r["id"])
        rt.log.write("tts_start", id=r["id"], model=r["model"], voice_id=r["voice_id"],
                     chars=r["chars"], params=r["body"], koszt_szacowany_usd=r["estimate"]["usd"])
        try:
            audio, headers = client.tts(r["voice_id"], r["body"], r["query"]["output_format"])
        except sc.ApiError as exc:
            failures += 1
            rt.say(f"  [BLAD] {r['id']}: {exc}")
            rt.log.write("tts_blad", id=r["id"], blad=str(exc), status=exc.status,
                         niejednoznaczny=exc.ambiguous)
            continue
        if not audio:
            failures += 1
            rt.say(f"  [BLAD] {r['id']}: pusta odpowiedz audio")
            continue
        prev = [p for p in (r["res"], r["meta_path"]) if os.path.exists(p)]
        for p in prev:
            inside_out(rt, p + ".prev", "kopia .prev")
            os.replace(p, p + ".prev")
        inside_out(rt, r["res"], "plik kwestii")
        os.makedirs(os.path.dirname(r["res"]), exist_ok=True)
        with open(r["res"], "wb") as fh:
            fh.write(audio)
        dur = None
        try:
            dur = round(ec.audio_duration(r["res"]), 3)
        except ec.AudioDurationError as exc:
            rt.say(f"  [UWAGA] {r['id']}: {exc}")
        actual = r["estimate"]["usd"]  # koszt zalezy wylacznie od liczby znakow
        guard.record(actual)
        req_id = next((v for k, v in headers.items() if k.lower() in ("request-id", "x-request-id")), None)
        write_json(r["meta_path"], {
            "id": r["id"], "kind": "tts", "tool_version": TOOL_VERSION, "model": r["model"],
            "voice_id": r["voice_id"], "chars": r["chars"], "output_format": r["query"]["output_format"],
            "params": r["body"], "spec_hash": r["spec_hash"], "duration_s": dur,
            "file": os.path.basename(r["res"]), "sha256": sha256_file(r["res"]), "bytes": len(audio),
            "estimated_usd": r["estimate"]["usd"], "actual_usd": actual,
            "actual_usd_note": "znaki x cena katalogowa; nie rozliczenie planu",
            "provider_request_id": req_id, "created_at": rt.iso()}, rt)
        rt.log.write("tts_gotowe", id=r["id"], plik=r["res"], duration_s=dur,
                     koszt_szacowany_usd=r["estimate"]["usd"], koszt_faktyczny_usd=actual)
        rt.say(f"  [OK] {r['id']} -> {os.path.relpath(r['res'])} ({dur} s)")
        if warn_overrun(guard, budget, rt, r["id"]):
            overrun = True
            break
    rt.say(f"Razem faktyczny koszt tej sesji: {fmt_usd(guard.spent)} (limit {budget:.4f} USD)")
    if overrun:
        return EXIT_BUDGET
    return EXIT_ERR if failures else EXIT_OK


# ---------------------------------------------------------------------------
# Polecenie: klip (Seedance) i pomocnicze: pobieranie, status, anulowanie
# ---------------------------------------------------------------------------

def finalize_task(task, meta, paths, cfg, rt):
    """Pobiera video_url i last_frame_url zakonczonego zadania; wylicza koszt faktyczny.
    Zwraca (kod_wyjscia, komunikat)."""
    content = task.get("content") or {}
    vurl = content.get("video_url")
    if not vurl:
        return EXIT_FAILED, "zadanie succeeded, ale brak content.video_url"
    updated = task.get("updated_at") or task.get("created_at")
    if isinstance(updated, (int, float)) and rt.now() > updated + URL_TTL_S:
        return EXIT_EXPIRED, ("adres video_url wygasl (24 h od zakonczenia, dokumentacja [S2]); "
                              "wynik nie jest juz dostepny - wygeneruj klip ponownie (--force)")
    ext = ".mov" if (task.get("output_format") or meta.get("output_format")) == "mov" else ".mp4"
    video = os.path.splitext(paths["video"])[0] + ext  # z zwalidowanych paths, nie z meta["id"]
    inside_out(rt, video, "plik wideo klipu")  # .mov to inna sciezka niz sprawdzona w paths_for_clip
    inside_out(rt, video + ".part", "plik czesciowy wideo")
    inside_out(rt, paths["last"] + ".part", "plik czesciowy ostatniej klatki")
    inside_out(rt, paths["meta"] + ".tmp", "plik tymczasowy metadanych")  # przed pobraniem, nie po
    os.makedirs(paths["dir"], exist_ok=True)
    cb = retry_logger(rt, "pobierz", meta["id"])
    try:
        sc.download_file(vurl, video, retries=cfg["max_retries"], backoff_base=cfg["backoff_base_s"],
                         sleep=rt.sleep, secrets=tuple(rt.red.secrets), on_retry=cb)
    except sc.ApiError as exc:
        if exc.status in (401, 403, 404, 410):
            return EXIT_EXPIRED, (f"pobranie odrzucone (HTTP {exc.status}) - adres najpewniej "
                                  "wygasl (24 h) albo przekroczono limit pobran (100) [S2]")
        return EXIT_ERR, f"pobranie nieudane: {exc}"
    meta["video_file"] = os.path.basename(video)
    meta["video_sha256"] = sha256_file(video)
    lurl = content.get("last_frame_url")
    if lurl:
        try:
            sc.download_file(lurl, paths["last"], retries=cfg["max_retries"],
                             backoff_base=cfg["backoff_base_s"], sleep=rt.sleep,
                             secrets=tuple(rt.red.secrets), on_retry=cb)
            meta["last_frame_file"] = os.path.basename(paths["last"])
        except sc.ApiError as exc:
            meta["last_frame_error"] = str(exc)
    usage = task.get("usage") or {}
    tokens = usage.get("completion_tokens")
    has_video = bool(meta.get("input_video_s"))
    actual = bg.seedance_actual_cost(meta.get("model", ""), meta.get("resolution", ""), has_video,
                                     tokens, cfg.get("price_override", {}).get("seedance"))
    meta["completion_tokens"] = tokens
    meta["actual_usd"] = actual
    meta["actual_usd_note"] = ("completion_tokens x stawka; wejscie wideo: minimalne zuzycie "
                               "tokenow moze byc doliczone przez dostawce (NIEPOTWIERDZONE)"
                               if has_video else "completion_tokens x stawka cennika")
    meta["status"] = "succeeded"
    meta["finished_at"] = rt.iso()
    return EXIT_OK, "ok"


def apply_task_to_meta(meta, task):
    for k_api, k_meta in (("status", "status"), ("created_at", "api_created_at"),
                          ("updated_at", "api_updated_at"), ("seed", "api_seed"),
                          ("duration", "api_duration"), ("framespersecond", "api_fps")):
        if task.get(k_api) is not None:
            meta[k_meta] = task[k_api]
    if task.get("error"):
        meta["error"] = task["error"]


def poll_task(client, task_id, meta, meta_path, args, cfg, rt, item_id):
    """Odpytuje zadanie az do stanu koncowego lub limitu czasu. Zwraca (task|None, powod)."""
    interval = float(args.poll_interval if args.poll_interval is not None else cfg["poll_interval_s"])
    timeout = float(args.timeout if args.timeout is not None else cfg["timeout_s"])
    start = rt.now()
    last = None
    while True:
        task = client.get_task(task_id)
        st = task.get("status")
        if st != last:
            rt.say(f"  {item_id}: status {st}")
            rt.log.write("status", id=item_id, task_id=task_id, status=st)
            last = st
        meta["status"] = st
        write_json(meta_path, meta, rt)
        if st in TERMINAL:
            return task, "terminal"
        if rt.now() - start >= timeout:
            return None, "timeout"
        rt.sleep(interval)


def cmd_klip(args, rt):
    cfg = load_config(rt, args.config)
    spec = load_spec(args.spec)
    out = out_dir(args, rt)
    quality = args.jakosc
    selected = select(spec["clips"], args.id, args.all, "klipy")
    if not selected:
        raise UserError("specyfikacja nie ma klipow (clips)")
    guard, budget = safety_gate(args, rt, needs_budget=True, key_vars=["ARK_API_KEY"], out=out)
    reqs = build_clips(spec, cfg, selected, quality=quality, style=args.styl, out=out, rt=rt,
                       embed=args.execute, omit_seed=args.bez_seed)
    bad = False
    for r in reqs:
        print_messages(rt, r, r["id"])
        if r["errors"]:
            bad = True
        if args.execute:
            for lid in (r.get("from_lines") or []):
                if r["audio_sources"].get(lid, (0, ""))[1] != "pomiar":
                    rt.say(f"  [BLAD] {r['id']}: kwestia {lid} nie ma jeszcze pliku audio - "
                           "najpierw uruchom tts (czas klipu wymaga pomiaru, nie szacunku)")
                    bad = True
            for m in r["missing_files"]:
                rt.say(f"  [BLAD] {r['id']}: brak pliku referencyjnego {m}")
                bad = True
    if bad:
        return EXIT_ERR
    for r in reqs:
        r["spec_hash"] = spec_hash(r["hash_material"])
        r["paths"] = paths_for_clip(out, r["id"], ".mov" if r["body"].get("output_format") == "mov" else ".mp4")
        meta = read_json(r["paths"]["meta"])
        r["old_meta"] = meta
        r["action"] = "new"
        if meta and meta.get("spec_hash") == r["spec_hash"] and not args.force:
            video = existing_clip_video(out, r["id"])
            if meta.get("status") == "succeeded" and video:
                r["action"] = "skip"
            elif meta.get("status") == "succeeded" and meta.get("task_id"):
                # zadanie oplacone i zakonczone, ale pobranie wideo sie nie udalo: pobieramy wynik
                # TEGO zadania (bez nowego platnego POST); --force swiadomie tworzy nowe
                r["action"] = "resume"
                r["resume_download"] = True
            elif meta.get("status") in ("queued", "running", "submitting") and meta.get("task_id"):
                r["action"] = "resume"
            elif meta.get("status") == "submitting":
                r["action"] = "orphan"
    todo = [r for r in reqs if r["action"] in ("new",)]
    est_total = sum((r["estimate"]["usd"] or 0.0) for r in todo)
    mode = "EXECUTE" if args.execute else "DRY-RUN (bez polaczenia sieciowego i bez zapisu)"
    rt.say(f"klip [{mode}]  jakosc: {quality}, klipy: {len(reqs)}, nowe zadania: {len(todo)}, "
           f"szacowany koszt: {fmt_usd(est_total)}")
    rt.say(f"  cennik: {bg.SEEDANCE_PRICE_URL} (odczyt {bg.PRICE_SOURCE_DATE}); model z konfiguracji: "
           f"{cfg['seedance_model']} (sprawdz poleceniem `modele`)")
    for r in reqs:
        e = r["estimate"]
        label = {"new": "do wygenerowania", "skip": "POMINIETO (ten sam hash; --force wymusza)",
                 "resume": ("POBRANIE (zadanie juz zakonczone i oplacone; pobierze jego wynik, "
                            "bez nowego POST)" if r.get("resume_download")
                            else "WZNOWIENIE (zadanie juz wyslane, bez nowego POST)"),
                 "orphan": "BLOKADA (poprzednie wyslanie bez zapisanego task_id; sprawdz konsole "
                           "BytePlus, potem --force)"}[r["action"]]
        rt.say(f"  - {r['id']}: tryb {r['mode']}, {r['resolution']}, ratio {r['ratio']}, czas "
               f"{r['duration']} s, model {r['model']}, styl {r['style'] or '-'}, "
               f"{fmt_usd(e['usd'])}  [{label}]")
        for n in e["notes"]:
            rt.say(f"      [NOTA] {n}")
        if r["missing_files"]:
            for m in r["missing_files"]:
                rt.say(f"      [BRAK PLIKU] {m} (blad dopiero przy --execute)")
    if budget is not None:
        verdict = "miesci sie w limicie" if est_total <= budget + 1e-9 else "PRZEKRACZA LIMIT"
        rt.say(f"  limit --budget-usd {budget:.4f} USD: szacunek {verdict}")
    if not args.execute:
        for r in reqs:
            rt.say(f"\n  Zapytanie (podglad) dla {r['id']}:")
            rt.say(f"  POST {cfg['ark_base_url']}/contents/generations/tasks")
            rt.say("  Naglowki: Authorization: Bearer ***, Content-Type: application/json")
            preview(rt, r["body"])
        rt.say("\nDRY-RUN: nic nie wyslano. Aby wykonac: dodaj --execute --budget-usd N.")
        return EXIT_OK
    for r in reqs:
        if r["action"] == "orphan":
            rt.say(f"PRZERWANO: {r['id']}: wczesniejsze wyslanie bez task_id (mozliwe zadanie "
                   "sierota/platne). Sprawdz w konsoli BytePlus; --force pozwoli wyslac ponownie.")
            return EXIT_ERR
    try:
        guard.preflight([(r["id"], r["estimate"]["usd"]) for r in todo])
    except bg.BudgetExceeded as exc:
        rt.say(f"PRZERWANO: {exc}")
        return EXIT_BUDGET
    rt.log = JsonlLog(os.path.join(out, "zero_gen.log.jsonl"), rt, "klip")
    final_code = EXIT_OK
    for r in reqs:
        if r["action"] == "skip":
            rt.say(f"  {r['id']}: pominieto (gotowe)")
            continue
        client = make_seedance(cfg, rt, "klip", r["id"])
        meta = r["old_meta"] if r["action"] == "resume" else None
        try:
            if meta is None:
                try:
                    guard.before_item(r["id"], r["estimate"]["usd"])
                except bg.BudgetExceeded as exc:
                    rt.say(f"PRZERWANO: {exc}")
                    return EXIT_BUDGET
                for p in (r["paths"]["meta"], r["paths"]["video"], r["paths"]["last"]):
                    if os.path.exists(p):
                        inside_out(rt, p + ".prev", "kopia .prev")
                        os.replace(p, p + ".prev")
                meta = {"id": r["id"], "kind": "klip", "tool_version": TOOL_VERSION,
                        "model": r["model"], "seed": r["body"].get("seed"),
                        "resolution": r["resolution"], "ratio": r["ratio"], "duration": r["duration"],
                        "quality": quality, "style": r["style"], "mode": r["mode"],
                        "spec_hash": r["spec_hash"], "params": r["body"], "refs": r["refs"],
                        "input_video_s": r["input_video_s"], "output_format": r["body"].get("output_format"),
                        "estimated_usd": r["estimate"]["usd"], "status": "submitting",
                        "submitted_at": rt.iso()}
                write_json(r["paths"]["meta"], meta, rt)
                rt.log.write("klip_start", id=r["id"], model=r["model"], params=r["body"],
                             koszt_szacowany_usd=r["estimate"]["usd"])
                created = client.create_task(r["body"])
                task_id = created.get("id")
                if not task_id:
                    raise sc.ApiError("odpowiedz bez pola id zadania")
                meta["task_id"] = task_id
                meta["status"] = "queued"
                write_json(r["paths"]["meta"], meta, rt)
                guard.record(None, r["estimate"]["usd"] or 0.0)
                rt.log.write("klip_zadanie", id=r["id"], task_id=task_id,
                             koszt_szacowany_usd=r["estimate"]["usd"])
                rt.say(f"  {r['id']}: zadanie {task_id} utworzone")
            else:
                rt.say(f"  {r['id']}: wznawiam zadanie {meta['task_id']}"
                       + (" (zakonczone; ponawiam tylko pobranie wyniku)" if r.get("resume_download") else ""))
            if args.no_wait:
                rt.say(f"  {r['id']}: --no-wait; dalej: status/pobierz --id {r['id']}")
                continue
            task, why = poll_task(client, meta["task_id"], meta, r["paths"]["meta"], args, cfg, rt, r["id"])
            if why == "timeout":
                rt.say(f"  [LIMIT CZASU] {r['id']}: zadanie {meta['task_id']} nadal trwa; wznow: "
                       "ponow to samo polecenie klip (nie utworzy nowego zadania) albo uzyj pobierz")
                rt.log.write("klip_timeout", id=r["id"], task_id=meta["task_id"])
                final_code = max(final_code, EXIT_TIMEOUT)
                continue
            apply_task_to_meta(meta, task)
            if task.get("status") != "succeeded":
                err = task.get("error") or {}
                rt.say(f"  [BLAD] {r['id']}: zadanie {meta['task_id']} -> {task.get('status')} "
                       f"{err.get('code', '')} {err.get('message', '')}".rstrip())
                rt.log.write("klip_nieudany", id=r["id"], task_id=meta["task_id"],
                             status=task.get("status"), error=err)
                if r["action"] == "new":  # dostawca nie nalicza za nieudane generowanie [P1]
                    guard.spent -= (r["estimate"]["usd"] or 0.0)
                write_json(r["paths"]["meta"], meta, rt)
                final_code = max(final_code, EXIT_FAILED)
                continue
            code, msg = finalize_task(task, meta, r["paths"], cfg, rt)
            write_json(r["paths"]["meta"], meta, rt)
            if code != EXIT_OK:
                rt.say(f"  [BLAD] {r['id']}: {msg}")
                if code != EXIT_EXPIRED:
                    rt.say(f"      Zadanie {meta['task_id']} jest zakonczone i oplacone. Ponow to samo "
                           "polecenie (pobierze jego wynik, NIE tworzy nowego zadania) albo uzyj: "
                           f"pobierz <spec> --id {r['id']} --execute.")
                rt.log.write("klip_pobranie_blad", id=r["id"], task_id=meta["task_id"], blad=msg)
                final_code = max(final_code, code)
                continue
            if meta.get("actual_usd") is not None:
                reserved = (r["estimate"]["usd"] or 0.0) if r["action"] == "new" else 0.0
                guard.spent += meta["actual_usd"] - reserved
            rt.log.write("klip_gotowe", id=r["id"], task_id=meta["task_id"], plik=os.path.join(r["paths"]["dir"], meta["video_file"]),
                         koszt_szacowany_usd=r["estimate"]["usd"], koszt_faktyczny_usd=meta.get("actual_usd"),
                         completion_tokens=meta.get("completion_tokens"))
            rt.say(f"  [OK] {r['id']} -> {os.path.relpath(os.path.join(r['paths']['dir'], meta['video_file']))} "
                   f"(koszt faktyczny {fmt_usd(meta.get('actual_usd'))})")
            if warn_overrun(guard, budget, rt, r["id"]):
                final_code = max(final_code, EXIT_BUDGET)
                break
        except sc.ApiError as exc:
            rt.say(f"  [BLAD] {r['id']}: {exc}")
            rt.log.write("klip_blad", id=r["id"], blad=str(exc), status=exc.status,
                         niejednoznaczny=exc.ambiguous)
            if meta is not None and meta.get("status") == "submitting" and not exc.ambiguous:
                meta["status"] = "failed_submit"
                write_json(r["paths"]["meta"], meta, rt)
            final_code = max(final_code, EXIT_ERR)
    rt.say(f"Razem (szacunek+faktyczny) w tej sesji: {fmt_usd(guard.spent)} (limit {budget:.4f} USD)")
    return final_code


def resolve_task_targets(args, rt, spec_needed=True):
    """Zwraca [(id, task_id, meta_path|None)] z --task-id lub z metadanych klipow."""
    cfg = load_config(rt, args.config)
    out = out_dir(args, rt)
    targets = []
    if args.task_id:
        require_safe_name(args.task_id, "--task-id")
        if args.name is not None:
            require_safe_name(args.name, "--name")
        item = args.name if args.name is not None else args.task_id
        paths_for_clip(out, item)  # obrona realpath przed jakimkolwiek zapisem lub wywolaniem
        targets.append((item, args.task_id, None))
        return cfg, out, targets
    if not args.spec:
        raise UserError("podaj plik specyfikacji (z --id) albo --task-id")
    spec = load_spec(args.spec)
    for clip in select(spec["clips"], args.id, args.all, "klipy"):
        mp = paths_for_clip(out, clip["id"])["meta"]
        meta = read_json(mp)
        if not meta or not meta.get("task_id"):
            raise UserError(f"klip {clip['id']}: brak metadanych z task_id w {out} "
                            "(nie wysylano albo inny --out)")
        require_safe_name(meta["task_id"], f"klip {clip['id']}: task_id w metadanych")
        targets.append((clip["id"], meta["task_id"], mp))
    return cfg, out, targets


def cmd_status(args, rt):
    cfg, out, targets = resolve_task_targets(args, rt)
    guard, _ = safety_gate(args, rt, needs_budget=False, key_vars=["ARK_API_KEY"], out=out)
    for item_id, task_id, mp in targets:
        if not args.execute:
            rt.say(f"DRY-RUN status {item_id}: GET {cfg['ark_base_url']}/contents/generations/tasks/{task_id} "
                   "(nic nie wyslano; dodaj --execute)")
            continue
        try:
            task = make_seedance(cfg, rt, "status", item_id).get_task(task_id)
        except sc.ApiError as exc:
            rt.say(f"  [BLAD] {item_id}: {exc}")
            return EXIT_ERR
        usage = task.get("usage") or {}
        err = task.get("error") or {}
        rt.say(f"{item_id}: {task.get('status')}  model={task.get('model')}  "
               f"tokeny={usage.get('completion_tokens')}  blad={err.get('code', '-')}")
        if mp:
            meta = read_json(mp) or {}
            apply_task_to_meta(meta, task)
            write_json(mp, meta, rt)
    return EXIT_OK


def cmd_pobierz(args, rt):
    cfg, out, targets = resolve_task_targets(args, rt)
    guard, _ = safety_gate(args, rt, needs_budget=False, key_vars=["ARK_API_KEY"], out=out)
    code_all = EXIT_OK
    if args.execute:
        rt.log = JsonlLog(os.path.join(out, "zero_gen.log.jsonl"), rt, "pobierz")
    for item_id, task_id, mp in targets:
        if not args.execute:
            rt.say(f"DRY-RUN pobierz {item_id}: GET .../tasks/{task_id}, potem pobranie "
                   "content.video_url i last_frame_url do "
                   f"{os.path.relpath(os.path.join(out, 'klip', item_id))} (nic nie wyslano)")
            continue
        try:
            task = make_seedance(cfg, rt, "pobierz", item_id).get_task(task_id)
        except sc.ApiError as exc:
            rt.say(f"  [BLAD] {item_id}: {exc}")
            code_all = max(code_all, EXIT_ERR)
            continue
        if task.get("status") != "succeeded":
            rt.say(f"  {item_id}: status {task.get('status')} - nie ma jeszcze wyniku do pobrania")
            code_all = max(code_all, EXIT_ERR if task.get("status") in TERMINAL else EXIT_TIMEOUT)
            continue
        paths = paths_for_clip(out, item_id)
        meta = (read_json(mp) if mp else None) or {"id": item_id, "task_id": task_id,
                                                    "model": task.get("model"), "kind": "klip",
                                                    "resolution": task.get("resolution")}
        apply_task_to_meta(meta, task)
        code, msg = finalize_task(task, meta, paths, cfg, rt)
        write_json(paths["meta"], meta, rt)
        if code != EXIT_OK:
            rt.say(f"  [BLAD] {item_id}: {msg}")
            rt.log.write("pobierz_blad", id=item_id, task_id=task_id, blad=msg)
            code_all = max(code_all, code)
        else:
            rt.log.write("pobierz_gotowe", id=item_id, task_id=task_id,
                         koszt_faktyczny_usd=meta.get("actual_usd"))
            rt.say(f"  [OK] {item_id} -> {os.path.relpath(os.path.join(paths['dir'], meta['video_file']))}")
    return code_all


def cmd_anuluj(args, rt):
    cfg, out, targets = resolve_task_targets(args, rt)
    guard, _ = safety_gate(args, rt, needs_budget=False, key_vars=["ARK_API_KEY"], out=out)
    code_all = EXIT_OK
    if args.execute:
        rt.log = JsonlLog(os.path.join(out, "zero_gen.log.jsonl"), rt, "anuluj")
    for item_id, task_id, mp in targets:
        if not args.execute:
            rt.say(f"DRY-RUN anuluj {item_id}: GET stan zadania {task_id}; gdy queued -> "
                   "DELETE .../tasks/{id} (nic nie wyslano; dodaj --execute)")
            continue
        client = make_seedance(cfg, rt, "anuluj", item_id)
        try:
            st = client.get_task(task_id).get("status")
            if st == "queued":
                client.delete_task(task_id)
                rt.say(f"  [OK] {item_id}: zadanie {task_id} anulowane (queued -> cancelled)")
                new = "cancelled"
            elif st == "running":
                rt.say(f"  [ODMOWA] {item_id}: zadanie w toku (running) nie moze byc anulowane "
                       "przez API [S3]; poczekaj na wynik")
                code_all = max(code_all, EXIT_ERR)
                continue
            elif st in TERMINAL and args.usun_rekord:
                client.delete_task(task_id)
                rt.say(f"  [OK] {item_id}: rekord zadania {task_id} ({st}) usuniety")
                new = "deleted"
            else:
                rt.say(f"  {item_id}: stan {st}; anulowanie dotyczy tylko queued "
                       "(--usun-rekord usuwa rekord zakonczonego zadania)")
                continue
        except sc.ApiError as exc:
            rt.say(f"  [BLAD] {item_id}: {exc}")
            code_all = max(code_all, EXIT_ERR)
            continue
        rt.log.write("anulowanie", id=item_id, task_id=task_id, wynik=new)
        if mp:
            meta = read_json(mp) or {}
            meta["status"] = new
            write_json(mp, meta, rt)
    return code_all


# ---------------------------------------------------------------------------
# Polecenia: kosztorys, modele
# ---------------------------------------------------------------------------

def cmd_kosztorys(args, rt):
    cfg = load_config(rt, args.config)
    spec = load_spec(args.spec)
    out = out_dir(args, rt)
    rt.say("kosztorys (offline; bez polaczenia sieciowego)")
    over_e = cfg.get("price_override", {}).get("elevenlabs")
    total_tts = 0.0
    bad = False
    lines = select(spec["lines"], args.id, args.all, "kwestie")
    if lines:
        rt.say(f"\nKwestie ElevenLabs ({bg.ELEVEN_PRICE_URL}, odczyt {bg.PRICE_SOURCE_DATE}):")
    for r in build_lines(spec, cfg, lines, args.model_id):
        print_messages(rt, r, r["id"])
        bad = bad or bool(r["errors"])
        if r["errors"]:
            continue
        e = bg.estimate_tts(r["model"], r["chars"], over_e)
        total_tts += e["usd"]
        rt.say(f"  {r['id']:<28} {r['model']:<18} {r['chars']:>6} zn.  {fmt_usd(e['usd'])}"
               + ("" if e["confirmed"] else "  [NIEPOTWIERDZONE]"))
    total = {"draft": 0.0, "final": 0.0}
    unknown = False
    clips = select(spec["clips"], args.id, args.all, "klipy")
    if clips:
        rt.say(f"\nKlipy Seedance ({bg.SEEDANCE_PRICE_URL}, odczyt {bg.PRICE_SOURCE_DATE}; "
               f"model {cfg['seedance_model']}):")
    for clip in clips:
        row = {}
        for q in ("draft", "final"):
            r = build_clips(spec, cfg, [clip], quality=q, style=args.styl, out=out, rt=rt,
                            embed=False, omit_seed=args.bez_seed)[0]
            if q == "draft":
                for e in r["errors"]:
                    rt.say(f"  [BLAD] {r['id']}: {e}")
                for n in r["notes"]:
                    rt.say(f"  [NOTA] {r['id']}: {n}")
            bad = bad or bool(r["errors"])
            row[q] = r
        d, f = row["draft"], row["final"]
        for q, rr in (("draft", d), ("final", f)):
            usd = rr["estimate"]["usd"]
            if usd is None:
                unknown = True
            else:
                total[q] += usd
        rt.say(f"  {d['id']:<28} {d['duration']:>3} s  draft {d['resolution']}: "
               f"{fmt_usd(d['estimate']['usd'])}   final {f['resolution']}: {fmt_usd(f['estimate']['usd'])}"
               + ("" if f["estimate"]["confirmed"] else "  [NIEPOTWIERDZONE: " +
                  "; ".join(f["estimate"]["notes"]) + "]"))
    rt.say("\nRAZEM:")
    rt.say(f"  tts (ElevenLabs):          {fmt_usd(total_tts)}")
    rt.say(f"  klipy w trybie draft:      {fmt_usd(total['draft'])}{' + pozycje bez stawki' if unknown else ''}")
    rt.say(f"  klipy w trybie final:      {fmt_usd(total['final'])}{' + pozycje bez stawki' if unknown else ''}")
    rt.say("  Uwaga: to szacunek wg cennika katalogowego; faktyczny koszt klipu = "
           "usage.completion_tokens x stawka (zapisywany w metadanych po pobraniu).")
    if args.budget_usd is not None:
        try:
            lim = bg.parse_limit(args.budget_usd)
        except ValueError as exc:
            raise UserError(str(exc), EXIT_SAFETY) from None
        for label, v in (("tts + draft", total_tts + total["draft"]), ("tts + final", total_tts + total["final"])):
            rt.say(f"  limit {lim:.4f} USD vs {label}: {fmt_usd(v)} -> "
                   + ("OK" if v <= lim + 1e-9 and not unknown else "PRZEKRACZA/NIEPEWNE"))
    return EXIT_ERR if bad else EXIT_OK


def cmd_modele(args, rt):
    cfg = load_config(rt, args.config)
    guard, _ = safety_gate(args, rt, needs_budget=False, key_vars=[], out=out_dir(args, rt), writes=False)
    rt.say("modele - konfiguracja (identyfikatory NIE sa na stale w kodzie: konfiguracja/zmienne):")
    rt.say(f"  Seedance:   {cfg['seedance_model']}   [ZERO-RESEARCH-003, odczyt 2026-11-27; "
           "ZERO_GEN_SEEDANCE_MODEL lub pole seedance_model w konfiguracji]")
    rt.say(f"  ElevenLabs: {cfg['elevenlabs_model']}   [docs/overview/models, odczyt 2026-12-05; "
           "ZERO_GEN_ELEVENLABS_MODEL lub pole elevenlabs_model]")
    rt.say("  Modele Seedance z cennika w skrypcie: " + ", ".join(sorted(bg.SEEDANCE_PRICES)))
    if not args.execute:
        rt.say("DRY-RUN: nie pytam API o liste modeli (dodaj --execute; polecenie tylko do odczytu, "
               "wymaga ARK_API_KEY i/lub ELEVENLABS_API_KEY).")
        return EXIT_OK
    code = EXIT_OK
    if rt.env.get("ELEVENLABS_API_KEY"):
        try:
            models = make_eleven(cfg, rt, "modele", "modele").list_models()
            rt.say("\nElevenLabs GET /v1/models (modele z tekstem na mowe):")
            ids = []
            for m in models:
                if m.get("can_do_text_to_speech"):
                    langs = [l.get("language_id") for l in (m.get("languages") or [])]
                    pl = "pl" in langs if langs else None
                    ids.append(m.get("model_id"))
                    rt.say(f"  {m.get('model_id'):<28} polski: {'tak' if pl else ('brak danych' if pl is None else 'nie')}")
            rt.say(f"  skonfigurowany {cfg['elevenlabs_model']}: "
                   + ("jest na liscie" if cfg["elevenlabs_model"] in ids else "NIE MA NA LISCIE"))
        except sc.ApiError as exc:
            rt.say(f"  [BLAD] ElevenLabs: {exc}")
            code = EXIT_ERR
    else:
        rt.say("\nElevenLabs: pominieto (brak ELEVENLABS_API_KEY)")
    if rt.env.get("ARK_API_KEY"):
        try:
            data = make_seedance(cfg, rt, "modele", "modele").list_models()
            items = data.get("data") if isinstance(data, dict) else data
            ids = [m.get("id") for m in (items or []) if isinstance(m, dict)]
            sd = [i for i in ids if i and "seedance" in i.lower()]
            rt.say("\nBytePlus GET /models (NIEPOTWIERDZONE w dokumentacji; wynik tylko orientacyjny):")
            for i in sd:
                rt.say(f"  {i}")
            rt.say(f"  skonfigurowany {cfg['seedance_model']}: "
                   + ("jest na liscie" if cfg["seedance_model"] in ids else "nie znaleziono na liscie"))
        except sc.ApiError as exc:
            rt.say(f"\n  [UWAGA] BytePlus GET /models: {exc}. Dokumentacja (2026-12-05) opisuje liste "
                   "modeli tylko dla klucza Access Key (ListFoundationModels); sprawdz identyfikator na "
                   "https://docs.byteplus.com/en/docs/modelark/model-list")
    else:
        rt.say("\nBytePlus: pominieto (brak ARK_API_KEY)")
    return code


# ---------------------------------------------------------------------------
# Polecenie: zloz (ffmpeg)
# ---------------------------------------------------------------------------

def ffprobe_info(path):
    exe = shutil.which("ffprobe")
    if not exe:
        raise UserError("brak ffprobe - zainstaluj ffmpeg (https://ffmpeg.org/download.html)")
    try:
        raw = subprocess.run([exe, "-v", "error", "-show_entries",
                              "format=duration:stream=codec_type,width,height", "-of", "json", path],
                             capture_output=True, text=True, timeout=120, check=True).stdout
        data = json.loads(raw)
    except (subprocess.SubprocessError, ValueError) as exc:
        raise UserError(f"ffprobe nie odczytal {path}: {exc}") from None
    streams = data.get("streams", [])
    v = next((s for s in streams if s.get("codec_type") == "video"), {})
    return {"duration": float(data.get("format", {}).get("duration", 0.0)),
            "has_audio": any(s.get("codec_type") == "audio" for s in streams),
            "width": v.get("width"), "height": v.get("height")}


def build_ffmpeg_command(ffmpeg, clip_files, clip_infos, line_files, placements, size, fps,
                         clip_audio, out_path):
    """Buduje polecenie ffmpeg (lista argumentow) - czysta funkcja.
    placements: [(indeks_pliku_kwestii, start_s, glosnosc)]."""
    W, H = size
    n = len(clip_files)
    cmd = [ffmpeg, "-hide_banner", "-y"]
    for f in clip_files + line_files:
        cmd += ["-i", f]
    parts = []
    for i in range(n):
        parts.append(f"[{i}:v]fps={fps},scale={W}:{H}:force_original_aspect_ratio=decrease,"
                     f"pad={W}:{H}:(ow-iw)/2:(oh-ih)/2,setsar=1,format=yuv420p,"
                     f"setpts=PTS-STARTPTS[v{i}]")
    parts.append("".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[vout]")
    total = sum(info["duration"] for info in clip_infos)
    if clip_audio == "keep":
        for i, info in enumerate(clip_infos):
            d = f"{info['duration']:.3f}"
            if info["has_audio"]:
                parts.append(f"[{i}:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,"
                             f"atrim=duration={d},asetpts=PTS-STARTPTS[ca{i}]")
            else:
                parts.append(f"anullsrc=r=48000:cl=stereo,atrim=duration={d},asetpts=PTS-STARTPTS[ca{i}]")
        parts.append("".join(f"[ca{i}]" for i in range(n)) + f"concat=n={n}:v=0:a=1[abase]")
    else:
        parts.append(f"anullsrc=r=48000:cl=stereo,atrim=duration={total:.3f},asetpts=PTS-STARTPTS[abase]")
    labels = ["[abase]"]
    for j, (idx, start, vol) in enumerate(placements):
        ms = int(round(start * 1000))
        parts.append(f"[{n + idx}:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,"
                     f"adelay={ms}|{ms},volume={vol}[l{j}]")
        labels.append(f"[l{j}]")
    parts.append("".join(labels) + f"amix=inputs={len(labels)}:duration=first:dropout_transition=0:"
                 "normalize=0,alimiter=limit=0.97[aout]")
    cmd += ["-filter_complex", ";".join(parts), "-map", "[vout]", "-map", "[aout]",
            "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out_path]
    return cmd


def cmd_zloz(args, rt):
    cfg = load_config(rt, args.config)
    spec = load_spec(args.spec)
    out = out_dir(args, rt)
    comps = select(spec["compose"], args.id, args.all, "montaz")
    if not comps:
        raise UserError("specyfikacja nie ma sekcji compose (montaz)")
    guard, _ = safety_gate(args, rt, needs_budget=False, key_vars=[], out=out)
    ffmpeg = shutil.which("ffmpeg")
    if args.execute and not (ffmpeg and shutil.which("ffprobe")):
        raise UserError("brak ffmpeg/ffprobe w PATH - zainstaluj ffmpeg "
                        "(https://ffmpeg.org/download.html) i ponow", EXIT_ERR)
    line_reqs = {}
    for line in spec["lines"]:
        r = ec.build_tts_request(line, cfg=cfg, defaults=spec.get("defaults", {}))
        line_reqs[r["id"]] = r
    rt.say(f"zloz [{'EXECUTE' if args.execute else 'DRY-RUN (nic nie jest uruchamiane)'}]  "
           "(operacja lokalna: bez sieci i bez kosztu API)")
    if args.execute:
        rt.log = JsonlLog(os.path.join(out, "zero_gen.log.jsonl"), rt, "zloz")
    code = EXIT_OK
    for comp in comps:
        cid = comp["id"]
        clip_ids = comp.get("clips") or []
        if not clip_ids:
            rt.say(f"  [BLAD] {cid}: clips musi byc niepusta lista id klipow")
            code = EXIT_ERR
            continue
        clip_audio = comp.get("clip_audio", "mute")
        if clip_audio not in ("mute", "keep"):
            rt.say(f"  [BLAD] {cid}: clip_audio: mute|keep")
            code = EXIT_ERR
            continue
        clip_files = []
        miss = []
        for k in clip_ids:
            p = existing_clip_video(out, k)
            if p is None:
                miss.append(f"klip {k} (brak pliku w {os.path.join(out, 'klip', k)})")
            else:
                clip_files.append(p)
        placements_spec = comp.get("lines") or []
        line_files, idx_by_line = [], {}
        for pl in placements_spec:
            lid = pl.get("line")
            r = line_reqs.get(lid)
            if r is None:
                miss.append(f"kwestia {lid} nie istnieje w specyfikacji")
                continue
            p = paths_for_line(out, r)[0]
            if not os.path.isfile(p):
                miss.append(f"kwestia {lid} (brak pliku {p}; najpierw tts)")
                continue
            if lid not in idx_by_line:
                idx_by_line[lid] = len(line_files)
                line_files.append(p)
        if miss:
            rt.say(f"  {cid}: brakuje wejsc:\n    - " + "\n    - ".join(miss))
            if args.execute:
                code = EXIT_ERR
                continue
            rt.say(f"  {cid}: (dry-run: pokazuje plan mimo brakow)")
        montaz_dir = ensure_inside(out, os.path.join(out, "montaz"), "katalog montazu")
        out_path = os.path.join(montaz_dir, comp.get("output_file") or (cid + ".mp4"))
        if os.path.commonpath([os.path.realpath(montaz_dir),
                               os.path.realpath(out_path)]) != os.path.realpath(montaz_dir):
            rt.say(f"  [BLAD] {cid}: plik wyjsciowy wychodzi poza {montaz_dir} - pomijam")
            code = EXIT_SAFETY
            continue
        ensure_inside(out, out_path, f"montaz {cid}")
        meta_path = ensure_inside(out, os.path.splitext(out_path)[0] + ".meta.json", f"metadane montazu {cid}")
        have_tools = bool(ffmpeg and shutil.which("ffprobe"))
        if not (args.execute or have_tools) or miss:
            rt.say(f"  {cid}: plan: klipy {clip_ids}, kwestie "
                   f"{[p.get('line') for p in placements_spec]}, clip_audio={clip_audio} -> "
                   f"{os.path.relpath(out_path)}")
            if not have_tools:
                rt.say("    (brak ffmpeg/ffprobe w PATH: polecenie `zloz --execute` wymaga ich)")
            continue
        infos = [ffprobe_info(f) for f in clip_files]
        starts, acc = {}, 0.0
        for k, inf in zip(clip_ids, infos):
            starts[k] = acc
            acc += inf["duration"]
        placements = []
        for pl in placements_spec:
            if "start_s" in pl:
                start = float(pl["start_s"])
            elif pl.get("clip") in starts:
                start = starts[pl["clip"]] + float(pl.get("offset_s", 0.0))
            else:
                rt.say(f"  [BLAD] {cid}: kwestia {pl.get('line')} wymaga start_s albo clip+offset_s")
                code = EXIT_ERR
                placements = None
                break
            placements.append((idx_by_line[pl["line"]], start, float(pl.get("volume", 1.0))))
            ldur = ec.audio_duration(line_files[idx_by_line[pl["line"]]])
            if start + ldur > acc + 0.05:
                rt.say(f"  [UWAGA] {cid}: kwestia {pl['line']} konczy sie po koncu montazu "
                       f"({start + ldur:.2f} s > {acc:.2f} s) - zostanie ucieta")
        if placements is None:
            continue
        size_txt = comp.get("size")
        if size_txt:
            try:
                W, H = [int(x) for x in size_txt.lower().split("x")]
            except ValueError:
                rt.say(f"  [BLAD] {cid}: size np. 1280x720")
                code = EXIT_ERR
                continue
        else:
            W, H = infos[0]["width"], infos[0]["height"]
        W -= W % 2
        H -= H % 2
        fps = int(comp.get("fps", 24))
        cmd = build_ffmpeg_command(ffmpeg or "ffmpeg", clip_files, infos, line_files, placements,
                                   (W, H), fps, clip_audio, out_path)
        material = {"clips": [sha256_file(f) for f in clip_files], "lines": [sha256_file(f) for f in line_files],
                    "placements": placements, "clip_audio": clip_audio, "size": [W, H], "fps": fps}
        h = spec_hash(material)
        old = read_json(meta_path)
        if old and old.get("spec_hash") == h and os.path.isfile(out_path) and not args.force:
            rt.say(f"  {cid}: pominieto (ten sam hash wejsc; --force wymusza)")
            continue
        rt.say(f"  {cid}: {len(clip_files)} klipow ({acc:.2f} s) + {len(placements)} kwestii -> "
               f"{os.path.relpath(out_path)}")
        if not args.execute:
            rt.say("    ffmpeg: " + " ".join(cmd[:3]) + " ... (polecenie zostanie zbudowane przy --execute)")
            continue
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode != 0:
            rt.say(f"  [BLAD] {cid}: ffmpeg zakonczyl sie kodem {res.returncode}:\n"
                   + "\n".join(res.stderr.strip().splitlines()[-8:]))
            rt.log.write("zloz_blad", id=cid, kod=res.returncode)
            code = EXIT_ERR
            continue
        final = ffprobe_info(out_path)
        write_json(meta_path, {"id": cid, "kind": "montaz", "tool_version": TOOL_VERSION,
                               "spec_hash": h, "inputs": material, "duration_s": round(final["duration"], 3),
                               "has_audio": final["has_audio"], "size": [final["width"], final["height"]],
                               "file": os.path.basename(out_path), "sha256": sha256_file(out_path),
                               "ffmpeg_args": cmd[1:], "created_at": rt.iso()}, rt)
        rt.log.write("zloz_gotowe", id=cid, plik=out_path, duration_s=round(final["duration"], 3))
        rt.say(f"  [OK] {cid} -> {os.path.relpath(out_path)} ({final['duration']:.2f} s)")
    return code


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def build_parser():
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--out", help="katalog wynikow (domyslnie $ZERO_GEN_OUT lub ./zero_gen_out); "
                                      "poza repozytorium git")
    common.add_argument("--config", help="plik konfiguracji JSON (albo $ZERO_GEN_CONFIG)")
    common.add_argument("--id", action="append", help="id pozycji (powtarzalne lub po przecinku)")
    common.add_argument("--all", action="store_true", help="wszystkie pozycje (wymagane z --execute bez --id)")
    common.add_argument("--execute", action="store_true",
                        help="wykonaj naprawde (domyslnie DRY-RUN: bez sieci i bez zapisu)")
    common.add_argument("--budget-usd", dest="budget_usd", metavar="N",
                        help="limit kosztu w USD (wymagany z --execute dla tts i klip)")
    common.add_argument("--force", action="store_true", help="generuj ponownie mimo tego samego hasha")
    common.add_argument("--allow-in-repo", dest="allow_in_repo", action="store_true",
                        help="zezwol na katalog wynikow wewnatrz repozytorium git")
    p = argparse.ArgumentParser(prog="zero_gen.py", description=__doc__.split("\n\n")[0],
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--version", action="version", version=f"zero_gen {TOOL_VERSION}")
    sub = p.add_subparsers(dest="command", required=True)

    s = sub.add_parser("tts", parents=[common], help="ElevenLabs: kwestie audio ze specyfikacji")
    s.add_argument("spec")
    s.add_argument("--model-id", dest="model_id", help="nadpisz model ElevenLabs dla wszystkich kwestii")
    s.set_defaults(func=cmd_tts)

    s = sub.add_parser("klip", parents=[common], help="Seedance: zadanie, polling, pobranie wideo i ostatniej klatki")
    s.add_argument("spec")
    s.add_argument("--jakosc", choices=sc.QUALITIES, default="draft", help="draft=480p (tanio), final>=720p")
    s.add_argument("--styl", choices=sc.STYLES, help="REALISTYCZNY lub ANIME (nadpisuje specyfikacje)")
    s.add_argument("--bez-seed", dest="bez_seed", action="store_true", help="nie wysylaj seed")
    s.add_argument("--no-wait", dest="no_wait", action="store_true", help="tylko utworz zadanie")
    s.add_argument("--poll-interval", dest="poll_interval", type=float, help="odstep odpytywania, s")
    s.add_argument("--timeout", type=float, help="maks. czas oczekiwania na zadanie, s")
    s.set_defaults(func=cmd_klip)

    for name, fn, helptxt in (("status", cmd_status, "stan zadania Seedance"),
                              ("pobierz", cmd_pobierz, "pobierz wynik zakonczonego zadania (24 h)"),
                              ("anuluj", cmd_anuluj, "anuluj zadanie w kolejce (queued)")):
        s = sub.add_parser(name, parents=[common], help=helptxt)
        s.add_argument("spec", nargs="?")
        s.add_argument("--task-id", dest="task_id", help="id zadania zamiast specyfikacji")
        s.add_argument("--name", help="nazwa wyniku przy --task-id (domyslnie id zadania)")
        if name == "anuluj":
            s.add_argument("--usun-rekord", dest="usun_rekord", action="store_true",
                           help="usun rekord zakonczonego zadania")
        s.set_defaults(func=fn)

    s = sub.add_parser("kosztorys", parents=[common], help="oszacuj koszt (zawsze offline)")
    s.add_argument("spec")
    s.add_argument("--styl", choices=sc.STYLES)
    s.add_argument("--bez-seed", dest="bez_seed", action="store_true")
    s.add_argument("--model-id", dest="model_id")
    s.set_defaults(func=cmd_kosztorys)

    s = sub.add_parser("modele", parents=[common], help="pokaz modele (konfiguracja; z --execute: lista z API)")
    s.set_defaults(func=cmd_modele)

    s = sub.add_parser("zloz", parents=[common], help="ffmpeg: polacz klipy i naloz kwestie ElevenLabs")
    s.add_argument("spec")
    s.set_defaults(func=cmd_zloz)
    return p


def main(argv=None, env=None, out=None, err=None, sleep=None, now=None):
    rt = Runtime(env=env, out=out, err=err, sleep=sleep, now=now)
    if out is None:
        try:
            sys.stdout.reconfigure(errors="replace")
        except (AttributeError, ValueError):
            pass
    try:
        args = build_parser().parse_args(argv)
    except SystemExit as exc:
        return exc.code if isinstance(exc.code, int) else EXIT_SAFETY
    try:
        return args.func(args, rt)
    except UserError as exc:
        rt.warn(f"BLAD: {exc}")
        return exc.code
    except (ValueError, TypeError, AttributeError, KeyError, IndexError, OverflowError) as exc:
        # Siatka bezpieczenstwa: zly typ pola w specyfikacji ma dac czytelny blad (kod 1),
        # nie traceback. Szczegoly (traceback): ZERO_GEN_DEBUG=1.
        if rt.env.get("ZERO_GEN_DEBUG"):
            rt.warn(traceback.format_exc())
        rt.warn(f"BLAD: niepoprawna wartosc lub typ pola w specyfikacji/konfiguracji "
                f"({type(exc).__name__}: {exc}). Sprawdz pola wg spec_schema.md; "
                "ZERO_GEN_DEBUG=1 pokaze szczegoly. Zadania Seedance juz wyslane (jesli sa) "
                "dzialaja dalej: sprawdz polecenie status.")
        return EXIT_ERR
    except KeyboardInterrupt:
        rt.warn("Przerwano (Ctrl-C). Zadania juz wyslane do Seedance dzialaja dalej: "
                "uzyj polecenia status/pobierz albo ponow klip (wznowi bez nowego POST).")
        return EXIT_ERR


if __name__ == "__main__":
    sys.exit(main())
