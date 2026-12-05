#!/usr/bin/env python3
"""zero_gen.py - sterowanie generowaniem ZERO: Seedance 2.5 i Seedream 5.5 (REST BytePlus
ModelArk) oraz ElevenLabs (tekst na mowe) z plikow specyfikacji JSON.

Tylko biblioteka standardowa (Python 3.10+). ffmpeg/ffprobe opcjonalnie (`zloz`, `podglad`).

Polecenia: tts, klip, obraz, podglad, status, pobierz, anuluj, kosztorys, modele, zloz.
DOMYSLNIE DRY-RUN: bez --execute nie ma zadnego polaczenia sieciowego ani zapisu wynikow.
Realne generowanie (tts, klip, obraz) wymaga jednoczesnie --execute i --budget-usd N.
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
import seedream_client as sd  # noqa: E402

TOOL_VERSION = "1.1.0"
EXIT_OK, EXIT_ERR, EXIT_SAFETY, EXIT_BUDGET, EXIT_EXPIRED, EXIT_FAILED, EXIT_TIMEOUT = 0, 1, 2, 3, 4, 5, 6
TERMINAL = ("succeeded", "failed", "expired", "cancelled")
URL_TTL_S = 24 * 3600  # video_url wazny 24 h [S2]

DEFAULT_CONFIG = {
    "ark_base_url": sc.DEFAULT_ARK_BASE_URL,
    "elevenlabs_base_url": ec.DEFAULT_ELEVEN_BASE_URL,
    "seedance_model": sc.DEFAULT_SEEDANCE_MODEL,
    "seedream_model": sd.DEFAULT_SEEDREAM_MODEL,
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
               "ZERO_GEN_SEEDREAM_MODEL": "seedream_model",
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
# Polecenie: obraz (Seedream 5.5) - ZERO-INTEG-002
# ---------------------------------------------------------------------------
# Lista zadan JSON (R01 postacie, R02 miejsca): graf referencji (reference_ids), kolejnosc
# topologiczna, obraz wejsciowy = plik wyniku wczesniejszego zadania (data URL JPEG).
# Parametry API i limity: seedream_client.py (zrodla z adresem i data odczytu).

REPO_OUT_ALLOWED = ("media", "referencje")   # JEDYNY katalog repozytorium dozwolony jawnie (stala)
SPEC_OUT_PREFIX = REPO_OUT_ALLOWED           # przedrostek out_path w specyfikacjach R01/R02
PREVIEW_DIR = "podglad"                      # zarezerwowany katalog podgladow w --out-root
RESERVED_NAMES = {"zero_gen.log.jsonl"}
MAX_CONSECUTIVE_FAILURES = 3                 # tyle bledow z rzedu przerywa przebieg
MAX_SPEC_ERRORS_SHOWN = 25
MODEL_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}\Z")

# akcje decyzji o zadaniu
A_GEN, A_SKIP, A_NOMETA, A_NOSEL, A_OPT, A_BLOCK, A_REFFAIL, A_REFSKIP, A_REFMISSING, A_LIMIT = (
    "GEN", "SKIP", "NOMETA", "NOSEL", "OPT", "BLOCK", "REFFAIL", "REFSKIP", "REFMISSING", "LIMIT")
ACTION_TEXT = {
    A_GEN: "do wygenerowania", A_SKIP: "POMINIETO (ten sam hash; --force wymusza)",
    A_NOMETA: "POMINIETO (plik istnieje bez .meta.json; --force nadpisze, kopia .prev)",
    A_NOSEL: "poza --only", A_OPT: "POMINIETO (opcjonalne, --bez-opcjonalnych)",
    A_BLOCK: "ZABLOKOWANE", A_REFFAIL: "POMINIETO (blad referencji)",
    A_REFSKIP: "POMINIETO (referencja pominieta)", A_REFMISSING: "BRAK REFERENCJI",
    A_LIMIT: "poza --limit"}


def split_out_path(value):
    """out_path ze specyfikacji -> lista segmentow wzgledem --out-root. ValueError z polskim
    komunikatem. Przedrostek media/referencje/ jest zdejmowany (wynik laduje w <out-root>/...).
    Odrzuca: sciezki bezwzgledne (rowniez C:\\), '..', '.', puste segmenty, ukosnik odwrotny, NUL,
    segmenty spoza SAFE_ID, rozszerzenie inne niz .jpg, zarezerwowany katalog podglad/."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError("out_path jest wymagany (tekst, np. media/referencje/postacie/X.jpg)")
    if "\x00" in value or "\\" in value:
        raise ValueError("out_path: niedozwolony znak (NUL albo ukosnik odwrotny); uzywaj '/'")
    if value.startswith("/") or os.path.isabs(value) or re.match(r"[A-Za-z]:", value):
        raise ValueError("out_path: sciezka bezwzgledna niedozwolona (podaj sciezke wzgledna, "
                         "np. media/referencje/postacie/X.jpg)")
    parts = value.split("/")
    if any(p in ("", ".", "..") for p in parts):
        raise ValueError("out_path: puste segmenty, '.' i '..' sa niedozwolone")
    for p in parts:
        if not ec.SAFE_ID.fullmatch(p):
            raise ValueError(f"out_path: segment {p!r} niedozwolony - tylko litery, cyfry, '.', '_' i "
                             "'-' (pierwszy znak: litera lub cyfra; bez spacji)")
    if tuple(parts[:len(SPEC_OUT_PREFIX)]) == SPEC_OUT_PREFIX and len(parts) > len(SPEC_OUT_PREFIX):
        parts = parts[len(SPEC_OUT_PREFIX):]
    last = parts[-1]
    if not last.lower().endswith(".jpg") or len(last) <= 4:
        raise ValueError("out_path musi konczyc sie nazwa pliku .jpg (wyniki to pliki JPEG)")
    if len(parts) > 1 and parts[0].lower() == PREVIEW_DIR:
        raise ValueError(f"out_path: katalog {PREVIEW_DIR}/ jest zarezerwowany dla polecenia podglad")
    if len(parts) == 1 and last.lower() in RESERVED_NAMES:
        raise ValueError(f"out_path: nazwa {last} jest zarezerwowana")
    return parts


def _fold_name(text):
    """Nazwa grupy -> SAFE_ID (bez polskich znakow, spacje na '_')."""
    import unicodedata
    t = str(text).replace("\u0142", "l").replace("\u0141", "L")
    t = unicodedata.normalize("NFKD", t)
    t = "".join(c for c in t if not unicodedata.combining(c))
    t = re.sub(r"[^A-Za-z0-9._-]+", "_", t).strip("._-")
    return t or "grupa"


def load_image_spec(path):
    """Wczytuje i waliduje liste zadan obrazowych. Zwraca liste zadan (dict) w kolejnosci pliku.
    Bledy tresci -> UserError(EXIT_SAFETY=2) PRZED jakimkolwiek polaczeniem; nieczytelny plik -> 1.
    Format: tablica zadan albo obiekt z polem zadania/tasks (R01: tablica, R02: obiekt); dodatkowe
    pola (osoba, miejsce, rola, status_zrodla, ...) sa dozwolone i ignorowane."""
    try:
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
    except OSError as exc:
        raise UserError(f"specyfikacja {path}: {exc}") from None
    except ValueError as exc:
        raise UserError(f"specyfikacja {path}: niepoprawny JSON: {exc}") from None
    items = data
    if isinstance(data, dict):
        items = data.get("zadania", data.get("tasks"))
    if not isinstance(items, list) or not items:
        raise UserError("specyfikacja obrazow musi byc niepusta lista zadan (tablica JSON) albo obiektem "
                        "z polem \"zadania\" (patrz spec_schema.md, sekcja obraz)", EXIT_SAFETY)
    errs, tasks, seen_id, seen_path = [], [], {}, {}
    for i, it in enumerate(items):
        if not isinstance(it, dict):
            errs.append(f"zadanie[{i}] musi byc obiektem")
            continue
        tid = it.get("id")
        label = f"zadanie[{i}] ({tid})"
        ok_id = isinstance(tid, str) and ec.SAFE_ID.fullmatch(tid) is not None
        if not ok_id:
            errs.append(f"{label}: id jest wymagane i moze zawierac tylko litery, cyfry, '.', '_' i '-' "
                        "(pierwszy znak: litera lub cyfra; bez ukosnikow, spacji i '..')")
        elif tid in seen_id:
            errs.append(f"{label}: zdublowane id (juz w zadanie[{seen_id[tid]}])")
        else:
            seen_id[tid] = i
        prompt = it.get("prompt_en")
        if not isinstance(prompt, str) or not prompt.strip():
            errs.append(f"{label}: prompt_en jest wymagany (niepusty tekst)")
        size = it.get("size")
        warn = None
        try:
            sd.parse_size(size)
            warn = sd.size_warning(size)
        except ValueError as exc:
            errs.append(f"{label}: {exc}")
        refs = it.get("reference_ids", [])
        if refs is None:
            refs = []
        if not isinstance(refs, list) or not all(isinstance(r, str) for r in refs):
            errs.append(f"{label}: reference_ids musi byc lista id (tekstow)")
            refs = []
        else:
            for r in refs:
                if not ec.SAFE_ID.fullmatch(r):
                    errs.append(f"{label}: reference_ids: {r!r} nie jest poprawnym id")
            if len(set(refs)) != len(refs):
                errs.append(f"{label}: reference_ids zawiera powtorzone id")
            if ok_id and tid in refs:
                errs.append(f"{label}: zadanie odwoluje sie samo do siebie (cykl)")
        parts = None
        try:
            parts = split_out_path(it.get("out_path"))
        except ValueError as exc:
            errs.append(f"{label}: {exc}")
        if parts is not None:
            key = "/".join(parts).lower()  # bez rozrozniania wielkosci liter (Windows, macOS)
            if key in seen_path:
                errs.append(f"{label}: out_path {'/'.join(parts)!r} zdublowany (juz w zadanie[{seen_path[key]}])")
            else:
                seen_path[key] = i
        group = next((str(it[k]) for k in ("osoba", "miejsce", "grupa")
                      if isinstance(it.get(k), str) and it[k].strip()), None)
        if group is None and parts is not None and len(parts) > 1:
            group = parts[0]
        tasks.append({"id": tid, "idx": i, "prompt": prompt if isinstance(prompt, str) else "",
                      "size": size, "refs": list(refs), "parts": parts, "group": group or "wszystko",
                      "blokada": it.get("blokada"), "opcjonalne": bool(it.get("opcjonalne")),
                      "rola": it.get("rola"), "size_warning": warn})
    ids = set(seen_id)
    for t in tasks:
        for r in t["refs"]:
            if r not in ids and ec.SAFE_ID.fullmatch(r):
                errs.append(f"zadanie {t['id']}: brakujace reference_id {r!r} (nie ma takiego zadania "
                            "w specyfikacji)")
    if not errs:
        try:
            topo_order(tasks)
        except ValueError as exc:
            errs.append(str(exc))
    if errs:
        shown = errs[:MAX_SPEC_ERRORS_SHOWN]
        more = f"\n  - ... i {len(errs) - len(shown)} kolejnych" if len(errs) > len(shown) else ""
        raise UserError("specyfikacja obrazow niepoprawna (nic nie wyslano, brak polaczenia):\n  - "
                        + "\n  - ".join(shown) + more, EXIT_SAFETY)
    return tasks


def topo_order(tasks):
    """Kolejnosc topologiczna (algorytm Kahna; przy rownych szansach kolejnosc z pliku, wiec obraz
    glowny idzie przed pochodnymi). ValueError z opisem cyklu."""
    import heapq
    by_id = {t["id"]: t for t in tasks}
    indeg = {t["id"]: len(t["refs"]) for t in tasks}
    children = {t["id"]: [] for t in tasks}
    for t in tasks:
        for r in t["refs"]:
            children[r].append(t["id"])
    heap = [(by_id[i]["idx"], i) for i, d in indeg.items() if d == 0]
    heapq.heapify(heap)
    order = []
    while heap:
        _, i = heapq.heappop(heap)
        order.append(by_id[i])
        for c in children[i]:
            indeg[c] -= 1
            if indeg[c] == 0:
                heapq.heappush(heap, (by_id[c]["idx"], c))
    if len(order) != len(tasks):
        left = {i for i, d in indeg.items() if d > 0}
        cur = min(left, key=lambda i: by_id[i]["idx"])
        trail = []
        while cur not in trail:
            trail.append(cur)
            cur = next(r for r in by_id[cur]["refs"] if r in left)
        cyc = trail[trail.index(cur):] + [cur]
        raise ValueError("cykl w grafie referencji (reference_ids): " + " -> ".join(cyc))
    return order


def find_repo_root(rt):
    """Korzen repozytorium ZERO: ZERO_GEN_REPO_ROOT (testy) albo katalog z .git powyzej skryptu."""
    forced = rt.env.get("ZERO_GEN_REPO_ROOT")
    if forced:
        return os.path.abspath(forced)
    p = _HERE
    while True:
        if os.path.exists(os.path.join(p, ".git")):
            return p
        parent = os.path.dirname(p)
        if parent == p:
            return None
        p = parent


def resolve_out_root(args, rt):
    """--out-root: domyslnie <repo>/media/referencje. Zwraca (sciezka, opis_polozenia, dozwolony_zapis).
    Odrzuca '..', NUL, pusta wartosc (kod 2). rt.out_root = katalog, wzgledem ktorego kazdy zapis
    przechodzi obrone realpath (inside_out)."""
    raw = args.out_root
    repo = find_repo_root(rt)
    if raw is None:
        path = os.path.join(repo or os.getcwd(), *REPO_OUT_ALLOWED)
    else:
        if not isinstance(raw, str) or not raw.strip() or "\x00" in raw:
            raise UserError("--out-root: pusta lub niepoprawna wartosc", EXIT_SAFETY)
        if ".." in re.split(r"[\\/]+", raw):
            raise UserError("--out-root: segment '..' jest niedozwolony (podaj sciezke jawna, bez '..')",
                            EXIT_SAFETY)
        path = os.path.abspath(raw)
    real = os.path.realpath(path)
    rt.out_root = path
    if not in_git_repo(real):
        return path, "poza repozytorium git", True
    allowed = False
    if repo:
        base = os.path.realpath(os.path.join(repo, *REPO_OUT_ALLOWED))
        try:
            allowed = os.path.commonpath([base, real]) == base
        except ValueError:
            allowed = False
    if allowed:
        return path, f"w repozytorium, dozwolony jawnie ({'/'.join(REPO_OUT_ALLOWED)})", True
    if getattr(args, "allow_repo_out", False):
        return path, "w repozytorium, dozwolony flaga --allow-repo-out", True
    return path, "w repozytorium: zapis wymaga --allow-repo-out", False


def task_paths(out_root, t):
    res = os.path.join(out_root, *t["parts"])
    stem = os.path.splitext(res)[0]
    return {"res": ensure_inside(out_root, res, f"obraz {t['id']}"),
            "meta": ensure_inside(out_root, stem + ".meta.json", f"metadane {t['id']}")}


def jpeg_file_ok(path):
    try:
        if os.path.getsize(path) <= 3:
            return False
        with open(path, "rb") as fh:
            return sd.is_jpeg(fh.read(8) + b"\x00")
    except OSError:
        return False


class ImgCtx:
    """Stan planowania/wykonania. changed = zadania wygenerowane w tym przebiegu (w dry-run:
    symulowane) - ich pochodne musza powstac od nowa."""

    def __init__(self, order, out_root, model, selected, force, unlock, limit, skip_optional):
        self.by_id = {t["id"]: t for t in order}
        self.out_root, self.model = out_root, model
        self.selected, self.force, self.unlock = selected, force, unlock
        self.limit, self.skip_optional = limit, skip_optional
        self.changed, self.failed, self.skipped = set(), {}, {}
        self.gen_count = 0
        self._sha = {}

    def paths(self, tid):
        return task_paths(self.out_root, self.by_id[tid])

    def file_ok(self, tid):
        return jpeg_file_ok(self.paths(tid)["res"])

    def file_sha(self, tid):
        p = self.paths(tid)["res"]
        try:
            key = (p, os.path.getmtime(p), os.path.getsize(p))
        except OSError:
            return None
        if key not in self._sha:
            self._sha[key] = sha256_file(p)
        return self._sha[key]


def image_task_hash(model, t, ref_sha):
    """Hash idempotencji: prompt + size + model + format + hashe TRESCI plikow referencji (w kolejnosci
    reference_ids). Zmiana referencji (nowy plik) zmienia hash pochodnych."""
    return spec_hash({"v": 1, "model": model, "prompt": t["prompt"], "size": t["size"],
                      "output_format": sd.OUTPUT_FORMAT, "refs": list(ref_sha)})


def decide(t, ctx):
    """Decyzja o jednym zadaniu (bez efektow ubocznych). Zwraca dict(action, reason, hash, ref_sha)."""
    def out(action, reason="", h=None, ref_sha=None):
        return {"action": action, "reason": reason, "hash": h, "ref_sha": ref_sha}
    if t["id"] not in ctx.selected:
        return out(A_NOSEL)
    if ctx.skip_optional and t["opcjonalne"]:
        ctx.skipped[t["id"]] = "opcjonalne"
        return out(A_OPT)
    if t["blokada"] and t["id"] not in ctx.unlock:
        ctx.skipped[t["id"]] = "zablokowane"
        return out(A_BLOCK, f"blokada: {t['blokada']}")
    for r in t["refs"]:
        if r in ctx.failed:
            return out(A_REFFAIL, f"referencja {r}: {ctx.failed[r]}")
        if r in ctx.changed or ctx.file_ok(r):
            continue
        if r in ctx.skipped:
            ctx.skipped[t["id"]] = f"zalezy od {r}"
            return out(A_REFSKIP, f"referencja {r} pominieta ({ctx.skipped[r]}) i nie ma jej pliku")
        return out(A_REFMISSING, f"referencja {r} nie istnieje (brak pliku) i nie jest w tym przebiegu "
                                 "(dodaj ja do --only albo wygeneruj najpierw)")
    ref_sha = []
    for r in t["refs"]:
        ref_sha.append(ctx.file_sha(r) if ctx.file_ok(r) else None)
    pending = [r for r in t["refs"] if r in ctx.changed]
    h = image_task_hash(ctx.model, t, ref_sha) if None not in ref_sha else None
    p = ctx.paths(t["id"])
    exists = jpeg_file_ok(p["res"])
    if pending:
        action, why = A_GEN, f"referencja {', '.join(pending)} zmieniona w tym przebiegu"
    elif ctx.force:
        action, why = A_GEN, "--force"
    elif exists:
        meta = read_json(p["meta"])
        if not isinstance(meta, dict):
            return out(A_NOMETA, "istnieje plik bez metadanych", h, ref_sha)
        if meta.get("spec_hash") == h:
            return out(A_SKIP, "ten sam hash", h, ref_sha)
        action, why = A_GEN, "zmieniony hash (prompt, referencje, size lub model)"
    elif os.path.exists(p["res"]):
        action, why = A_GEN, "wynik uszkodzony (nie JPEG lub pusty)"
    else:
        action, why = A_GEN, "brak wyniku"
    if ctx.limit is not None and ctx.gen_count >= ctx.limit:
        ctx.skipped[t["id"]] = "poza --limit"
        return out(A_LIMIT, f"limit {ctx.limit} zadan osiagniety")
    return out(action, why, h, ref_sha)


def parse_id_list(values, tasks, what):
    """--only / --odblokuj: id po przecinku (powtarzalne); nieznane id -> kod 2. Pusta lista -> kod 2."""
    ids = {t["id"] for t in tasks}
    wanted = []
    for part in values:
        wanted.extend(p.strip() for p in part.split(",") if p.strip())
    if not wanted:
        raise UserError(f"{what}: pusta lista id", EXIT_SAFETY)
    missing = [w for w in wanted if w not in ids]
    if missing:
        raise UserError(f"{what}: brak w specyfikacji: {', '.join(missing)}", EXIT_SAFETY)
    return set(wanted)


def make_seedream(cfg, rt, model, item_id):
    return sd.SeedreamClient(cfg["ark_base_url"], rt.env["ARK_API_KEY"], model=model,
                             timeout=max(cfg["http_timeout_s"], 180.0), retries=cfg["max_retries"],
                             backoff_base=cfg["backoff_base_s"], sleep=rt.sleep,
                             on_retry=retry_logger(rt, "obraz", item_id))


def obraz_gate(args, rt, budget, writable, where):
    """Warunki realnego przebiegu: --execute + --budget-usd + ARK_API_KEY + dozwolony katalog wynikow."""
    if not args.execute:
        return None
    if budget is None:
        raise UserError("Realne wywolanie wymaga jednoczesnie --execute i --budget-usd N (limit kosztu "
                        "w USD). Bez --budget-usd nic nie wyslano.", EXIT_SAFETY)
    if not rt.env.get("ARK_API_KEY"):
        raise UserError("Brak zmiennej srodowiskowej z kluczem: ARK_API_KEY. Klucz ustaw tylko w "
                        "zmiennej (nigdy w pliku ani w czacie); patrz RUNBOOK_wlasciciel.md.", EXIT_SAFETY)
    if not writable:
        raise UserError(f"Katalog wynikow {rt.out_root} lezy w repozytorium git ({where}). Inne polecenia "
                        "odrzucaja katalogi w repozytorium (wideo i audio sa duze); dla obrazow "
                        "referencyjnych dozwolony jest jawnie tylko media/referencje albo flaga "
                        "--allow-repo-out.", EXIT_SAFETY)
    return bg.BudgetGuard(budget)


def fmt_rel(out_root, path):
    try:
        return os.path.relpath(path, out_root)
    except ValueError:
        return path


def cmd_obraz(args, rt):
    cfg = load_config(rt, args.config)
    model = args.model or cfg["seedream_model"]
    if not isinstance(model, str) or not MODEL_RE.fullmatch(model):
        raise UserError(f"--model: niepoprawny identyfikator modelu {model!r}", EXIT_SAFETY)
    budget = None
    if args.budget_usd is not None:
        try:
            budget = bg.parse_limit(args.budget_usd)
        except ValueError as exc:
            raise UserError(str(exc), EXIT_SAFETY) from None
    if args.limit is not None and args.limit < 1:
        raise UserError("--limit musi byc liczba calkowita >= 1", EXIT_SAFETY)
    tasks = load_image_spec(args.spec)            # kod 2: id, cykl, brakujace reference_id, out_path
    order = topo_order(tasks)
    rlim, rconf = sd.ref_limit(model)
    too_many = [f"{t['id']} ({len(t['refs'])})" for t in tasks if len(t["refs"]) > rlim]
    if too_many:
        raise UserError(f"zbyt wiele obrazow wejsciowych (limit {rlim} na zadanie dla {model}, "
                        f"{'dokumentacja' if rconf else 'NIEPOTWIERDZONE'}): " + ", ".join(too_many),
                        EXIT_SAFETY)
    out_root, where, writable = resolve_out_root(args, rt)
    for t in tasks:
        t.update(task_paths(out_root, t))          # realpath + dowiazania symboliczne: kod 2, przed siecia
    selected = parse_id_list(args.only, tasks, "--only") if args.only else {t["id"] for t in tasks}
    unlock = parse_id_list(args.odblokuj, tasks, "--odblokuj") if args.odblokuj else set()
    over = (cfg.get("price_override") or {}).get("seedream")
    try:
        ests = {t["id"]: bg.estimate_seedream(len(t["refs"]), over) for t in tasks}
    except ValueError as exc:
        raise UserError(f"konfiguracja: {exc}") from None
    guard = obraz_gate(args, rt, budget, writable, where) if args.execute else None

    def new_ctx():
        return ImgCtx(order, out_root, model, selected, args.force, unlock, args.limit,
                      args.bez_opcjonalnych)

    sim = new_ctx()
    plan = []
    for t in order:
        d = decide(t, sim)
        if d["action"] == A_GEN:
            sim.gen_count += 1
            sim.changed.add(t["id"])
        plan.append((t, d))
    missing = [f"{t['id']}: {d['reason']}" for t, d in plan if d["action"] == A_REFMISSING]
    if missing:
        raise UserError("brak obrazow referencyjnych (nic nie wyslano):\n  - " + "\n  - ".join(missing),
                        EXIT_SAFETY)
    todo = [(t, d) for t, d in plan if d["action"] == A_GEN]
    tot_max = sum(ests[t["id"]]["usd_max"] for t, _ in todo)
    tot_min = sum(ests[t["id"]]["usd_min"] for t, _ in todo)
    n_in = sum(len(t["refs"]) for t, _ in todo)
    mode = "EXECUTE" if args.execute else "DRY-RUN (bez polaczenia sieciowego i bez zapisu)"
    rt.say(f"obraz [{mode}]  model: {model}")
    rt.say(f"  specyfikacja: {args.spec} ({len(tasks)} zadan), katalog wynikow: {out_root} [{where}]")
    rt.say(f"  limit obrazow wejsciowych: {rlim} na zadanie ("
           + (f"Seedream 5.5, dokumentacja {sd.DOC_URLS['images']}, odczyt {sd.DOC_DATE}" if rconf
              else "NIEPOTWIERDZONE dla tego modelu, przyjeto wartosc zachowawcza") + ")")
    for t in order:
        if t["size_warning"]:
            rt.say(f"  [UWAGA] {t['id']}: {t['size_warning']}")
    n_skip_hash = sum(1 for _, d in plan if d["action"] in (A_SKIP, A_NOMETA))
    rt.say(f"  kolejnosc wykonania (graf reference_ids; obraz glowny przed pochodnymi), do "
           f"wygenerowania: {len(todo)} z {len(tasks)}:")
    for n, (t, d) in enumerate(plan, 1):
        e = ests[t["id"]]
        extra = ""
        if d["reason"] and d["action"] in (A_BLOCK, A_REFFAIL, A_REFSKIP):
            extra = f" ({d['reason'][:110]}{'...' if len(d['reason']) > 110 else ''})"
        elif d["action"] == A_GEN and d["reason"] not in ("brak wyniku",) and not d["reason"].startswith("referencja"):
            extra = f" ({d['reason']})"
        rt.say(f"  {n:>3}. {t['id']}  {t['size']}  wejsc: {len(t['refs'])}"
               + (f" [{', '.join(t['refs'])}]" if t["refs"] else "")
               + f"  {fmt_usd(e['usd_max'])} max  -> {fmt_rel(out_root, t['res'])}  "
               + f"[{ACTION_TEXT[d['action']]}]{extra}")
    for t, d in plan:
        if d["action"] == A_NOMETA:
            rt.say(f"  [UWAGA] {t['id']}: plik wyniku istnieje bez .meta.json (nie powstal w tym narzedziu): "
                   "nie nadpisuje; uzyj --force, zeby wygenerowac (poprzedni plik trafi do .prev)")
    rt.say(f"  szacunek kosztu do wygenerowania: {tot_min:.4f}-{tot_max:.4f} USD "
           f"({len(todo)} obrazow wyjsciowych + {n_in} obrazow wejsciowych); pominiete z hasha: {n_skip_hash}")
    rt.say(f"  [NOTA] {bg.SEEDREAM_PRICE_NOTE}; cennik: {bg.SEEDREAM_PRICE_URL} (odczyt {bg.PRICE_SOURCE_DATE}, "
           "tylko wzor rozliczenia)")
    for note in sorted({n for e in ests.values() for n in e["notes"]} - {bg.SEEDREAM_PRICE_NOTE}):
        rt.say(f"  [NOTA] {note}")
    if budget is not None:
        verdict = "miesci sie w limicie" if tot_max <= budget + 1e-9 else "PRZEKRACZA LIMIT"
        rt.say(f"  limit --budget-usd {budget:.4f} USD: szacunek gorny {verdict}")
    if not args.execute:
        if todo:
            t, _ = todo[0]
            imgs = [f"data:image/jpeg;base64,<obraz z wyniku {r}>" for r in t["refs"]]
            pv = sd.build_request(model, t["prompt"][:160] + f"... ({len(t['prompt'])} znakow)", t["size"], imgs)
            rt.say(f"\n  Zapytanie (podglad, pierwsze zadanie: {t['id']}; pozostale analogicznie):")
            rt.say(f"  POST {cfg['ark_base_url']}{sd.IMAGES_PATH}")
            rt.say("  Naglowki: Authorization: Bearer ***, Content-Type: application/json")
            preview(rt, pv)
        rt.say("\nDRY-RUN: nic nie wyslano i nic nie zapisano. Aby wykonac: dodaj --execute --budget-usd N "
               "(klucz w zmiennej ARK_API_KEY).")
        return EXIT_OK
    return run_obraz(args, rt, cfg, model, order, ests, new_ctx(), guard, budget, todo, out_root, tot_max)


def run_obraz(args, rt, cfg, model, order, ests, ctx, guard, budget, todo, out_root, tot_max):
    if not args.czesciowo:
        try:
            guard.preflight([(t["id"], ests[t["id"]]["usd"]) for t, _ in todo])
        except bg.BudgetExceeded as exc:
            rt.say(f"PRZERWANO: {exc}. (--czesciowo generuje kolejne zadania az do wyczerpania limitu.)")
            return EXIT_BUDGET
    rt.log = JsonlLog(os.path.join(out_root, "zero_gen.log.jsonl"), rt, "obraz")
    rt.log.write("obraz_przebieg_start", model=model, zadan=len(order), do_wygenerowania=len(todo),
                 limit_usd=budget, szacunek_gorny_usd=round(tot_max, 6))
    done = failed = skipped = consecutive = 0
    overrun = False
    for t in order:
        d = decide(t, ctx)
        a = d["action"]
        tid = t["id"]
        if a != A_GEN:
            if a != A_NOSEL:
                skipped += 1 if a in (A_SKIP, A_NOMETA) else 0
                rt.say(f"  [POMINIETO] {tid}: {ACTION_TEXT[a]}" + (f" - {d['reason']}" if d["reason"] and a != A_SKIP else ""))
                rt.log.write("obraz_pominiety", id=tid, powod=a, opis=d["reason"])
            if a == A_REFFAIL:
                ctx.failed[tid] = d["reason"]
            continue
        ctx.gen_count += 1
        est = ests[tid]
        try:
            guard.before_item(tid, est["usd"])
        except bg.BudgetExceeded as exc:
            rt.say(f"PRZERWANO: {exc}")
            rt.log.write("budzet_przerwano", id=tid, blad=str(exc), wydano_usd=round(guard.spent, 6))
            rt.say(f"Razem faktyczny koszt tej sesji (gorny szacunek): {fmt_usd(guard.spent)} (limit {budget:.4f} USD)")
            return EXIT_BUDGET
        p = ctx.paths(tid)
        for extra in (p["res"] + ".part", p["res"] + ".prev", p["meta"] + ".prev", p["meta"] + ".tmp"):
            inside_out(rt, extra, "plik pomocniczy obrazu")   # przed wyslaniem platnego zapytania
        ref_sha = d["ref_sha"] or []
        try:
            imgs = []
            for r in t["refs"]:
                with open(ctx.paths(r)["res"], "rb") as fh:
                    imgs.append(sd.data_url_jpeg(fh.read()))
        except (OSError, ValueError) as exc:
            failed += 1
            consecutive += 1
            ctx.failed[tid] = "nie mozna wczytac obrazu referencyjnego"
            rt.say(f"  [BLAD] {tid}: nie mozna wczytac obrazu referencyjnego: {exc}")
            rt.log.write("obraz_blad", id=tid, blad=f"referencja: {exc}")
            if consecutive >= MAX_CONSECUTIVE_FAILURES:
                break
            continue
        body = sd.build_request(model, t["prompt"], t["size"], imgs)
        rt.log.write("obraz_start", id=tid, model=model, size=t["size"], wejsc=len(t["refs"]),
                     reference_ids=t["refs"], powod=d["reason"], params=body,
                     koszt_szacowany_usd=est["usd"])
        t0 = rt.now()
        try:
            raw, usage = make_seedream(cfg, rt, model, tid).generate(body)
        except sd.SeedreamError as exc:
            failed += 1
            consecutive += 1
            ctx.failed[tid] = str(exc)[:120]
            if exc.billed:
                guard.record(est["usd"])
            rt.say(f"  [BLAD] {tid}: {exc}")
            rt.log.write("obraz_blad", id=tid, blad=str(exc), kod=exc.code, status=exc.status,
                         mogl_byc_rozliczony=exc.billed)
            if exc.fatal:
                rt.say("PRZERWANO: blad dotyczy calego konta/klucza/modelu, dalsze zadania pominieto.")
                break
            if consecutive >= MAX_CONSECUTIVE_FAILURES:
                rt.say(f"PRZERWANO: {MAX_CONSECUTIVE_FAILURES} bledy z rzedu; napraw przyczyne i uruchom "
                       "ponownie (gotowe obrazy zostana pominiete).")
                break
            continue
        consecutive = 0
        elapsed = round(rt.now() - t0, 3)
        inside_out(rt, p["res"], "plik wyniku obrazu")
        inside_out(rt, p["res"] + ".part", "plik czesciowy obrazu")
        os.makedirs(os.path.dirname(p["res"]), exist_ok=True)
        inside_out(rt, p["res"] + ".part", "plik czesciowy obrazu")  # ponownie po utworzeniu katalogow
        with open(p["res"] + ".part", "wb") as fh:
            fh.write(raw)
        for pth in (p["res"], p["meta"]):  # poprzedni wynik i metadane -> .prev (jedna wersja wstecz)
            inside_out(rt, pth + ".prev", "kopia .prev")
            if os.path.exists(pth):
                os.replace(pth, pth + ".prev")
        os.replace(p["res"] + ".part", p["res"])
        if not jpeg_file_ok(p["res"]):
            failed += 1
            ctx.failed[tid] = "zapisany plik nie jest poprawnym JPEG"
            rt.say(f"  [BLAD] {tid}: zapisany plik nie przeszedl kontroli JPEG")
            continue
        guard.record(est["usd"])
        tokens = usage.get("output_tokens") if isinstance(usage, dict) else None
        meta_ref = [{"id": r, "sha256": s} for r, s in zip(t["refs"], ref_sha)]
        write_json(p["meta"], {
            "id": tid, "kind": "obraz", "tool_version": TOOL_VERSION, "model": model, "size": t["size"],
            "output_format": sd.OUTPUT_FORMAT, "response_format": "b64_json", "watermark": False,
            "prompt_sha256": hashlib.sha256(t["prompt"].encode("utf-8")).hexdigest(),
            "prompt_chars": len(t["prompt"]), "reference_ids": t["refs"], "references": meta_ref,
            "spec_hash": d["hash"], "usage": usage, "usage_output_tokens": tokens,
            "file": os.path.basename(p["res"]), "bytes": len(raw), "sha256": sha256_file(p["res"]),
            "estimated_usd_min": est["usd_min"], "estimated_usd_max": est["usd_max"],
            "actual_usd": None, "actual_usd_note": "cena obrazu NIEPOTWIERDZONA; limit liczy szacunek gorny",
            "elapsed_s": elapsed, "reason": d["reason"], "created_at": rt.iso()}, rt)
        ctx.changed.add(tid)
        done += 1
        rt.log.write("obraz_gotowe", id=tid, plik=p["res"], bytes=len(raw), output_tokens=tokens,
                     czas_s=elapsed, koszt_szacowany_usd=est["usd"])
        rt.say(f"  [OK] {tid} -> {fmt_rel(out_root, p['res'])} ({len(raw)} B"
               + (f", output_tokens {tokens}" if tokens is not None else "") + ")")
        if warn_overrun(guard, budget, rt, tid):
            overrun = True
            break
    stale_set = set()
    grew = True
    while grew:  # nieaktualne sa tez wnuki: pochodne pochodnych, ktorych nie ma w --only
        grew = False
        for t in order:
            if (t["id"] not in ctx.selected and t["id"] not in stale_set
                    and any(r in ctx.changed or r in stale_set for r in t["refs"])):
                stale_set.add(t["id"])
                grew = True
    stale = [t["id"] for t in order if t["id"] in stale_set]
    if stale:
        rt.say("  [UWAGA] pochodne spoza --only sa teraz NIEAKTUALNE (ich referencja sie zmienila): "
               + ", ".join(stale) + "; uruchom ponownie bez --only albo z ich id.")
    rt.log.write("obraz_przebieg_koniec", wygenerowano=done, bledy=failed, pominieto=skipped,
                 wydano_usd=round(guard.spent, 6))
    rt.say(f"Razem: wygenerowano {done}, pominieto {skipped}, bledy {failed}; koszt sesji (gorny szacunek) "
           f"{fmt_usd(guard.spent)} (limit {budget:.4f} USD)")
    if overrun:
        return EXIT_BUDGET
    return EXIT_ERR if failed else EXIT_OK


# ---------------------------------------------------------------------------
# Polecenie: podglad (ffmpeg) - zmniejszone JPEG i plansze zbiorcze do akceptacji
# ---------------------------------------------------------------------------

PREVIEW_LONG_SIDE = 1280
SHEET_COLS = 4
SHEET_CELL_PORTRAIT = (480, 640)
SHEET_CELL_LANDSCAPE = (640, 360)
SHEET_BG = "0x202020"


def build_preview_command(ffmpeg, src, dst):
    """Zmniejszenie do dluzszego boku <= 1280 px (bez powiekszania). Czysta funkcja."""
    vf = (f"scale='min({PREVIEW_LONG_SIDE},iw)':'min({PREVIEW_LONG_SIDE},ih)':"
          "force_original_aspect_ratio=decrease")
    return [ffmpeg, "-hide_banner", "-loglevel", "error", "-y", "-pattern_type", "none", "-i", src,
            "-vf", vf, "-frames:v", "1", "-q:v", "3", "-f", "image2", dst]


def build_sheet_command(ffmpeg, files, cell, cols, dst):
    """Plansza zbiorcza: kafelki (xstack) o stalym rozmiarze komorki, od lewej do prawej i z gory
    na dol w kolejnosci `files`. Czysta funkcja."""
    cw, ch = cell
    n = len(files)
    cmd = [ffmpeg, "-hide_banner", "-loglevel", "error", "-y"]
    for f in files:
        cmd += ["-pattern_type", "none", "-i", f]
    parts = []
    for i in range(n):
        parts.append(f"[{i}:v]scale={cw - 8}:{ch - 8}:force_original_aspect_ratio=decrease,"
                     f"pad={cw}:{ch}:(ow-iw)/2:(oh-ih)/2:color={SHEET_BG},setsar=1[v{i}]")
    if n == 1:
        graph = ";".join(parts).replace("[v0]", "[out]")
    else:
        layout = "|".join(f"{(i % cols) * cw}_{(i // cols) * ch}" for i in range(n))
        graph = ";".join(parts) + ";" + "".join(f"[v{i}]" for i in range(n)) + \
            f"xstack=inputs={n}:layout={layout}[out]"
    cmd += ["-filter_complex", graph, "-map", "[out]", "-frames:v", "1", "-q:v", "3", "-f", "image2", dst]
    return cmd


def run_ffmpeg(cmd):
    try:
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
    except (OSError, subprocess.SubprocessError) as exc:
        return False, str(exc)
    if res.returncode != 0:
        return False, "\n".join(res.stderr.strip().splitlines()[-6:])
    return True, ""


def cmd_podglad(args, rt):
    tasks = load_image_spec(args.spec)
    out_root, where, writable = resolve_out_root(args, rt)
    for t in tasks:
        t.update(task_paths(out_root, t))
    selected = parse_id_list(args.only, tasks, "--only") if args.only else {t["id"] for t in tasks}
    dry = bool(args.dry_run)
    ffmpeg = shutil.which("ffmpeg")
    if not dry:
        if not writable:
            raise UserError(f"Katalog wynikow {out_root} lezy w repozytorium git ({where}): dozwolony jest "
                            "jawnie tylko media/referencje albo flaga --allow-repo-out.", EXIT_SAFETY)
        if not ffmpeg:
            raise UserError("brak ffmpeg w PATH - polecenie `podglad` korzysta z ffmpeg. Zainstaluj ffmpeg "
                            "(https://ffmpeg.org/download.html), otworz nowe okno terminala i ponow "
                            "(RUNBOOK_wlasciciel.md, krok o podgladach). Same obrazy sa w katalogu wynikow "
                            "i mozna je obejrzec bez podgladu.", EXIT_ERR)
    groups, used_names = {}, {}
    for t in tasks:
        if t["id"] in selected:
            groups.setdefault(t["group"], []).append(t)
    rt.say(f"podglad [{'DRY-RUN (nic nie jest zapisywane)' if dry else 'EXECUTE'}]  (operacja lokalna: "
           "bez sieci i bez kosztu API)")
    rt.say(f"  specyfikacja: {args.spec}, katalog wynikow: {out_root} [{where}], podglady: {PREVIEW_DIR}/")
    if ffmpeg is None:
        rt.say("  [UWAGA] ffmpeg nie jest dostepny w PATH: wykonanie (bez --dry-run) zakonczy sie bledem")
    if not dry:
        rt.log = JsonlLog(os.path.join(out_root, "zero_gen.log.jsonl"), rt, "podglad")
    made = reused = missing = sheets = failed = 0
    sheet_dir = ensure_inside(out_root, os.path.join(out_root, PREVIEW_DIR, "plansze"), "katalog plansz")
    for gname, members in groups.items():
        present, previews = [], []
        for t in members:
            if not jpeg_file_ok(t["res"]):
                missing += 1
                rt.say(f"  - {t['id']}: brak obrazu (jeszcze nie wygenerowany albo to nie JPEG): pomijam")
                continue
            dst = ensure_inside(out_root, os.path.join(out_root, PREVIEW_DIR, *t["parts"]), f"podglad {t['id']}")
            present.append(t)
            previews.append(dst)
            fresh = (os.path.isfile(dst) and os.path.getmtime(dst) >= os.path.getmtime(t["res"])
                     and not args.force)
            if fresh:
                reused += 1
                continue
            rt.say(f"  - {t['id']} -> {fmt_rel(out_root, dst)} (dluzszy bok {PREVIEW_LONG_SIDE} px)")
            if dry:
                continue
            inside_out(rt, dst, "podglad")
            tmp = dst + ".part"
            inside_out(rt, tmp, "plik czesciowy podgladu")
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            inside_out(rt, tmp, "plik czesciowy podgladu")
            ok, why = run_ffmpeg(build_preview_command(ffmpeg, t["res"], tmp))
            if not ok:
                failed += 1
                rt.say(f"  [BLAD] {t['id']}: ffmpeg nie utworzyl podgladu: {why}")
                rt.log.write("podglad_blad", id=t["id"], blad=why)
                if os.path.exists(tmp):
                    os.remove(tmp)
                continue
            os.replace(tmp, dst)
            made += 1
            rt.log.write("podglad_gotowy", id=t["id"], plik=dst)
        if not present:
            continue
        base = _fold_name(gname)
        name, k = base, 2
        while name.lower() in used_names and used_names[name.lower()] != gname:
            name, k = f"{base}_{k}", k + 1
        used_names[name.lower()] = gname
        sheet = ensure_inside(out_root, os.path.join(sheet_dir, name + ".jpg"), f"plansza {gname}")
        listing = ensure_inside(out_root, os.path.join(sheet_dir, name + ".txt"), f"opis planszy {gname}")
        first = present[0]
        portrait = True
        wh = None
        try:
            wh = sd.parse_size(first["size"])
        except ValueError:
            wh = None
        if wh:
            portrait = wh[1] >= wh[0]
        cell = SHEET_CELL_PORTRAIT if portrait else SHEET_CELL_LANDSCAPE
        cols = min(SHEET_COLS, len(present))
        rows = -(-len(present) // cols)
        rt.say(f"  PLANSZA {gname}: {len(present)} kafelkow ({cols}x{rows}) -> {fmt_rel(out_root, sheet)}")
        if dry:
            continue
        text = "\n".join(f"{i + 1:>3}. rzad {i // cols + 1}, kolumna {i % cols + 1}: {t['id']}"
                         for i, t in enumerate(present)) + "\n"
        tmp = sheet + ".part"
        for pth in (sheet, listing, tmp):
            inside_out(rt, pth, "plansza")
        os.makedirs(sheet_dir, exist_ok=True)
        inside_out(rt, tmp, "plansza")
        ok, why = run_ffmpeg(build_sheet_command(ffmpeg, [t["res"] for t in present], cell, cols, tmp))
        if not ok:
            failed += 1
            rt.say(f"  [BLAD] plansza {gname}: ffmpeg: {why}")
            rt.log.write("plansza_blad", grupa=gname, blad=why)
            if os.path.exists(tmp):
                os.remove(tmp)
            continue
        os.replace(tmp, sheet)
        with open(listing, "w", encoding="utf-8") as fh:
            fh.write(f"Plansza: {gname}\nKolejnosc kafelkow (od lewej do prawej, z gory na dol):\n" + text)
        sheets += 1
        rt.log.write("plansza_gotowa", grupa=gname, plik=sheet, kafelkow=len(present))
    rt.say(f"Razem: nowe podglady {made}, aktualne {reused}, plansze {sheets}, brak obrazu {missing}, bledy {failed}")
    if dry:
        rt.say("DRY-RUN: nic nie zapisano. Uruchom bez --dry-run, aby utworzyc podglady i plansze.")
    return EXIT_ERR if failed else EXIT_OK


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

    s = sub.add_parser("obraz", help="Seedream 5.5: obrazy referencyjne z listy zadan (graf reference_ids)",
                       description="Generuje obrazy z listy zadan JSON (R01 postacie, R02 miejsca) w "
                                   "kolejnosci grafu referencji. Domyslnie DRY-RUN (bez sieci i zapisu); "
                                   "realny przebieg: --execute --budget-usd N.")
    s.add_argument("--spec", required=True, help="lista zadan JSON (id, prompt_en, size, reference_ids, out_path)")
    s.add_argument("--out-root", dest="out_root",
                   help="katalog wynikow (domyslnie <repo>/media/referencje); out_path ze specyfikacji "
                        "ladzi wzgledem niego (przedrostek media/referencje/ jest zdejmowany)")
    s.add_argument("--only", action="append", help="tylko te id (powtarzalne lub po przecinku)")
    s.add_argument("--limit", type=int, metavar="N", help="wygeneruj najwyzej N obrazow w tym przebiegu")
    s.add_argument("--model", help="identyfikator modelu (domyslnie z konfiguracji: seedream_model)")
    s.add_argument("--config", help="plik konfiguracji JSON (albo $ZERO_GEN_CONFIG)")
    s.add_argument("--execute", action="store_true",
                   help="wykonaj naprawde (domyslnie DRY-RUN: bez sieci i bez zapisu)")
    s.add_argument("--budget-usd", dest="budget_usd", metavar="N",
                   help="limit kosztu w USD (wymagany z --execute)")
    s.add_argument("--force", action="store_true", help="generuj ponownie mimo tego samego hasha (kopia .prev)")
    s.add_argument("--all", action="store_true", help="(bez efektu: bez --only generowane sa wszystkie zadania)")
    s.add_argument("--allow-repo-out", dest="allow_repo_out", action="store_true",
                   help="zezwol na --out-root w repozytorium git poza jawnie dozwolonym media/referencje")
    s.add_argument("--odblokuj", action="append",
                   help="id zadan z polem blokada, ktore swiadomie generujesz (powtarzalne lub po przecinku)")
    s.add_argument("--bez-opcjonalnych", dest="bez_opcjonalnych", action="store_true",
                   help="pomin zadania z opcjonalne=true (i ich pochodne)")
    s.add_argument("--czesciowo", action="store_true",
                   help="zamiast odmowy z gory (szacunek > limit) generuj kolejne zadania az do wyczerpania limitu")
    s.set_defaults(func=cmd_obraz)

    s = sub.add_parser("podglad", help="ffmpeg: zmniejszone JPEG (1280 px) i plansze zbiorcze obrazow",
                       description="Z gotowych obrazow tworzy podglady (dluzszy bok 1280 px) w podglad/ oraz "
                                   "jedna plansze zbiorcza na osobe/miejsce w podglad/plansze/. Lokalnie, bez "
                                   "sieci i kosztu.")
    s.add_argument("--spec", required=True, help="ta sama lista zadan JSON co dla `obraz`")
    s.add_argument("--out-root", dest="out_root", help="katalog z obrazami (domyslnie <repo>/media/referencje)")
    s.add_argument("--only", action="append", help="tylko te id (powtarzalne lub po przecinku)")
    s.add_argument("--dry-run", dest="dry_run", action="store_true", help="tylko pokaz plan, nic nie zapisuj")
    s.add_argument("--execute", action="store_true", help="(bez efektu: podglad dziala lokalnie od razu)")
    s.add_argument("--force", action="store_true", help="utworz podglady ponownie mimo aktualnych")
    s.add_argument("--allow-repo-out", dest="allow_repo_out", action="store_true",
                   help="zezwol na --out-root w repozytorium git poza jawnie dozwolonym media/referencje")
    s.set_defaults(func=cmd_podglad)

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
