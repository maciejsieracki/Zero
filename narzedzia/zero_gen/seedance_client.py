"""seedance_client.py - klient REST BytePlus ModelArk (Seedance) + wspolna warstwa HTTP.

Tylko biblioteka standardowa (Python 3.10+).

Zrodla (odczyt 2026-12-05; zgodne z ZERO-RESEARCH-003 seedance.md sek. 8(b), odczyt 2026-11-27):
  [S1] https://docs.byteplus.com/en/docs/modelark/create-video-generation-task-api
  [S2] https://docs.byteplus.com/en/docs/modelark/get-video-generation-task-api
  [S3] https://docs.byteplus.com/en/docs/modelark/cancel-or-delete-video-generation-tasks-api
  [S4] https://docs.byteplus.com/en/docs/modelark/seedance-2-5
Adres bazowy: https://ark.ap-southeast.bytepluses.com/api/v3  (nadpisywalny ARK_BASE_URL).
Uwierzytelnianie: naglowek  Authorization: Bearer <ARK_API_KEY>  [S1].
Klucz jest wysylany bez zmian (poza obcieciem bialych znakow na koncach); nigdy nie jest
logowany ani drukowany. Do adresow pobierania wynikow (video_url) klucz NIE jest wysylany.
"""

from __future__ import annotations

import base64
import hashlib
import http.client
import json
import math
import os
import random
import socket
import time
import urllib.error
import urllib.parse
import urllib.request

from budget_guard import SEEDANCE_REF_LIMITS, SEEDANCE_RESOLUTIONS

DEFAULT_ARK_BASE_URL = "https://ark.ap-southeast.bytepluses.com/api/v3"
DEFAULT_SEEDANCE_MODEL = "dreamina-seedance-2-5-260628"  # RESEARCH-003 (2026-11-27); sprawdz `modele`
LOOPBACK_HOSTS = ("127.0.0.1", "localhost", "::1")

STYLES = ("REALISTYCZNY", "ANIME")  # ECHO-059
QUALITIES = ("draft", "final")
VALID_RATIOS = ("16:9", "4:3", "1:1", "3:4", "9:16", "21:9", "adaptive")
DURATION_RANGE = {"2.5": (4, 30), "2.0": (4, 15)}  # [S1]
IMAGE_EXT = {".png": "png", ".jpg": "jpeg", ".jpeg": "jpeg", ".webp": "webp", ".bmp": "bmp",
             ".tif": "tiff", ".tiff": "tiff", ".gif": "gif", ".heic": "heic", ".heif": "heif"}
AUDIO_EXT = {".mp3": "mp3", ".wav": "wav"}
MAX_IMAGE_BYTES = 30 * 1024 * 1024   # [S1] pojedynczy obraz < 30 MB
MAX_AUDIO_BYTES = 15 * 1024 * 1024   # [S1] pojedynczy plik audio <= 15 MB
MAX_BODY_BYTES = 64 * 1024 * 1024    # [S1] cialo zapytania <= 64 MB


# ---------------------------------------------------------------------------
# Warstwa HTTP: ponowienia z wykladniczym opoznieniem, bez przekierowan z kluczem
# ---------------------------------------------------------------------------

class ApiError(Exception):
    def __init__(self, message, status=None, attempts=1, ambiguous=False):
        super().__init__(message)
        self.status = status
        self.attempts = attempts
        self.ambiguous = ambiguous


class HttpResponse:
    def __init__(self, status, headers, body):
        self.status = status
        self.headers = headers
        self.body = body

    def json(self):
        return json.loads(self.body.decode("utf-8"))


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):  # noqa: D401
        return None


def validate_base_url(url: str, what: str) -> str:
    """https obowiazkowe; http dozwolone tylko dla petli zwrotnej (lokalny serwer testowy)."""
    u = urllib.parse.urlsplit(url)
    host = (u.hostname or "").lower()
    if u.scheme == "https" and host:
        return url.rstrip("/")
    if u.scheme == "http" and host in LOOPBACK_HOSTS:
        return url.rstrip("/")
    raise ValueError(f"{what}: adres {url!r} niedozwolony - wymagany https "
                     "(http tylko dla 127.0.0.1/localhost)")


def _opener(url: str, follow_redirects: bool):
    host = (urllib.parse.urlsplit(url).hostname or "").lower()
    handlers = []
    if host in LOOPBACK_HOSTS:
        handlers.append(urllib.request.ProxyHandler({}))  # lokalny serwer: bez proxy
    if not follow_redirects:
        handlers.append(_NoRedirect())
    return urllib.request.build_opener(*handlers)


def scrub(text: str, secrets=()) -> str:
    for s in secrets:
        if s and len(s) >= 4:
            text = text.replace(s, "***")
    return text


def _retry_delay(attempt, backoff_base, backoff_max, retry_after):
    delay = min(backoff_max, backoff_base * (2 ** attempt))
    delay += random.uniform(0, delay * 0.25)
    if retry_after is not None:
        delay = max(delay, min(float(retry_after), backoff_max))
    return delay


def http_request(method, url, *, headers=None, json_body=None, data=None, timeout=60.0,
                 retries=4, backoff_base=1.0, backoff_max=60.0, sleep=time.sleep,
                 secrets=(), retry_ambiguous=True, follow_redirects=False,
                 dest_path=None, on_retry=None) -> HttpResponse:
    """Jedno zadanie HTTP z ponowieniami.

    Ponawiane: 429, kazde 5xx, a przy retry_ambiguous=True takze bledy sieci/limit czasu.
    Dla POST tworzacych zadanie platne (retry_ambiguous=False) bledy sieci PO wyslaniu
    zapytania nie sa ponawiane (stan nieznany; ponowienie moglo by zdublowac platne
    zadanie) - zglaszany jest ApiError(ambiguous=True).
    Inne kody 4xx: natychmiastowy ApiError. dest_path: zapis ciala do pliku (.part -> rename).
    """
    hdrs = dict(headers or {})
    if json_body is not None:
        data = json.dumps(json_body, ensure_ascii=False).encode("utf-8")
        hdrs.setdefault("Content-Type", "application/json")
    last_err = "brak odpowiedzi"
    last_status = None
    for attempt in range(retries + 1):
        req = urllib.request.Request(url, data=data, headers=hdrs, method=method)
        try:
            with _opener(url, follow_redirects).open(req, timeout=timeout) as resp:
                status = resp.status
                rheaders = dict(resp.headers.items())
                if dest_path is not None:
                    part = dest_path + ".part"
                    with open(part, "wb") as fh:
                        while True:
                            chunk = resp.read(1 << 20)
                            if not chunk:
                                break
                            fh.write(chunk)
                    os.replace(part, dest_path)
                    body = b""
                else:
                    body = resp.read()
            return HttpResponse(status, rheaders, body)
        except urllib.error.HTTPError as e:
            status = e.code
            try:
                raw = e.read().decode("utf-8", "replace")
            except Exception:  # noqa: BLE001
                raw = ""
            last_status = status
            last_err = f"HTTP {status}: {scrub(raw, secrets)[:500]}"
            retryable = status == 429 or status >= 500
            if not retryable or attempt >= retries:
                raise ApiError(last_err, status=status, attempts=attempt + 1) from None
            retry_after = None
            ra = e.headers.get("Retry-After") if e.headers else None
            if ra and ra.strip().isdigit():
                retry_after = int(ra.strip())
            delay = _retry_delay(attempt, backoff_base, backoff_max, retry_after)
        except (urllib.error.URLError, socket.timeout, TimeoutError, ConnectionError,
                http.client.HTTPException, OSError) as e:
            reason = scrub(str(getattr(e, "reason", e)), secrets)
            last_err = f"blad sieci: {type(e).__name__}: {reason}"
            if not retry_ambiguous:
                raise ApiError(last_err + " (stan zadania nieznany - nie ponawiam; "
                               "sprawdz w konsoli dostawcy zanim wyslesz ponownie)",
                               attempts=attempt + 1, ambiguous=True) from None
            if attempt >= retries:
                raise ApiError(last_err, attempts=attempt + 1) from None
            delay = _retry_delay(attempt, backoff_base, backoff_max, None)
        if on_retry:
            on_retry({"attempt": attempt + 1, "status": last_status, "error": last_err,
                      "delay_s": round(delay, 3)})
        sleep(delay)
    raise ApiError(last_err, status=last_status, attempts=retries + 1)  # nieosiagalne


def download_file(url, dest_path, *, timeout=300.0, retries=3, backoff_base=1.0,
                  sleep=time.sleep, secrets=(), on_retry=None) -> None:
    """Pobiera wynik (video_url / last_frame_url). BEZ naglowka Authorization."""
    http_request("GET", url, headers={}, timeout=timeout, retries=retries,
                 backoff_base=backoff_base, sleep=sleep, secrets=secrets,
                 follow_redirects=True, dest_path=dest_path, on_retry=on_retry)


# ---------------------------------------------------------------------------
# Klient Seedance (BytePlus ModelArk)
# ---------------------------------------------------------------------------

class SeedanceClient:
    def __init__(self, base_url, api_key, *, timeout=60.0, retries=4, backoff_base=1.0,
                 sleep=time.sleep, on_retry=None):
        self.base_url = validate_base_url(base_url, "ARK_BASE_URL")
        self._api_key = (api_key or "").strip()
        self._kw = dict(timeout=timeout, retries=retries, backoff_base=backoff_base,
                        sleep=sleep, on_retry=on_retry)

    def _headers(self):
        return {"Authorization": f"Bearer {self._api_key}", "Accept": "application/json"}

    def _call(self, method, path, **kw):
        merged = dict(self._kw)
        merged.update(kw)
        return http_request(method, self.base_url + path, headers=self._headers(),
                            secrets=(self._api_key,), **merged)

    def create_task(self, body: dict) -> dict:
        """POST /contents/generations/tasks [S1]; zwraca {'id': ...}. Bez ponowien po bledzie
        sieci (zadanie platne)."""
        r = self._call("POST", "/contents/generations/tasks", json_body=body,
                       retry_ambiguous=False)
        return r.json()

    def get_task(self, task_id: str) -> dict:
        """GET /contents/generations/tasks/{id} [S2]."""
        q = urllib.parse.quote(task_id, safe="")
        return self._call("GET", f"/contents/generations/tasks/{q}").json()

    def delete_task(self, task_id: str) -> None:
        """DELETE /contents/generations/tasks/{id} [S3]: queued -> cancelled; zakonczone ->
        usuniecie rekordu; running nie mozna anulowac."""
        q = urllib.parse.quote(task_id, safe="")
        self._call("DELETE", f"/contents/generations/tasks/{q}")

    def list_models(self) -> dict:
        """GET {base}/models - NIEPOTWIERDZONE: dokumentacja BytePlus z 2026-12-05 opisuje
        liste modeli tylko jako ListFoundationModels (klucz Access Key, podpis), nie dla
        klucza API. To wywolanie jest proba zgodna z konwencja OpenAI; blad 404/401 oznacza,
        ze nalezy sprawdzic identyfikator modelu na stronie model-list."""
        return self._call("GET", "/models").json()


# ---------------------------------------------------------------------------
# Budowanie zapytania (czysta funkcja, bez sieci)
# ---------------------------------------------------------------------------

def model_series(model: str) -> str | None:
    m = (model or "").lower()
    if "seedance-2-5" in m:
        return "2.5"
    if "seedance-2-0" in m:
        return "2.0"
    return None


def _ref_value(item):
    if isinstance(item, str):
        return item, {}
    if isinstance(item, dict):
        v = item.get("url") or item.get("path")
        if not isinstance(v, str) or not v:
            raise ValueError("referencja jako obiekt wymaga pola 'url' lub 'path'")
        return v, item
    raise ValueError("referencja musi byc tekstem albo obiektem {url|path, ...}")


def _is_remote(v: str) -> bool:
    return v.startswith(("http://", "https://", "asset://", "data:"))


def _sha256_file(path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def resolve_duration(dur_spec, model, audio_durations):
    """Zwraca (sekundy lub -1, notatka, blad). Zasady dopasowania opisane w spec_schema.md.

    dur_spec: liczba calkowita (4..30 dla 2.5; 4..15 dla 2.0) | -1 (auto) |
              {"from_lines": [id,...], "gap_s": 0.4, "pad_s": 0.5}
    audio_durations: {id_kwestii: (sekundy, zrodlo)} gdzie zrodlo 'pomiar' | 'WYLICZENIE'.
    """
    lo, hi = DURATION_RANGE.get(model_series(model) or "", (4, 30))
    if dur_spec is None:
        return -1, "czas nieokreslony: -1 (auto, model wybiera)", None
    if isinstance(dur_spec, bool):
        return None, None, "duration_s: niepoprawna wartosc"
    if isinstance(dur_spec, (int, float)) and not isinstance(dur_spec, bool):
        if dur_spec == -1:
            return -1, "czas auto (-1)", None
        if float(dur_spec) != int(dur_spec) or not (lo <= int(dur_spec) <= hi):
            return None, None, f"duration_s={dur_spec}: dozwolone calkowite {lo}-{hi} lub -1"
        return int(dur_spec), None, None
    if isinstance(dur_spec, dict):
        lines = dur_spec.get("from_lines")
        if not isinstance(lines, list) or not lines:
            return None, None, "duration_s.from_lines musi byc niepusta lista id kwestii"
        try:
            gap = float(dur_spec.get("gap_s", 0.4))
            pad = float(dur_spec.get("pad_s", 0.5))
        except (TypeError, ValueError):
            return None, None, "duration_s.gap_s i pad_s musza byc liczbami (sekundy)"
        if not (math.isfinite(gap) and math.isfinite(pad)) or gap < 0 or pad < 0:
            return None, None, "duration_s.gap_s i pad_s musza byc skonczonymi liczbami >= 0"
        if not all(isinstance(x, str) for x in lines):
            return None, None, "duration_s.from_lines: kazde id kwestii musi byc tekstem"
        total = 0.0
        src = set()
        for lid in lines:
            if lid not in audio_durations:
                return None, None, f"duration_s.from_lines: brak dlugosci audio kwestii {lid}"
            sec, source = audio_durations[lid]
            total += sec
            src.add(source)
        total += gap * (len(lines) - 1) + pad
        d = math.ceil(total - 1e-9)
        note = (f"dopasowanie do audio: suma {total:.2f} s (kwestie + przerwy {gap} s + zapas "
                f"{pad} s) -> {d} s [{'/'.join(sorted(src))}]")
        if d > hi:
            return None, None, (f"audio wymaga {total:.2f} s > maks. klip {hi} s: podziel "
                                "kwestie na kilka klipow (skrypt nie dzieli sam)")
        if d < lo:
            note += f"; krotsze niz minimum {lo} s -> klip {lo} s, reszta bez mowy"
            d = lo
        return d, note, None
    return None, None, "duration_s: oczekiwano liczby, -1 albo obiektu from_lines"


def build_clip_request(clip: dict, *, cfg: dict, quality: str, style: str | None,
                       audio_durations: dict, base_dir: str, embed: bool,
                       clip_last_frames: dict | None = None, audio_len_fn=None,
                       omit_seed: bool = False) -> dict:
    """Buduje cialo POST /contents/generations/tasks dla jednego klipu.

    Zwraca dict: body, hash_material, mode, resolution, duration, notes[], warnings[],
    errors[], missing_files[], refs[]. embed=False: pliki lokalne zastapione
    znacznikiem <base64 N B> (podglad), body nie jest wysylane.
    """
    notes: list[str] = []
    warnings: list[str] = []
    errors: list[str] = []
    missing: list[str] = []
    refs_meta: list[dict] = []
    clip_last_frames = clip_last_frames or {}
    defaults = cfg.get("_spec_defaults", {})

    def get(key, default=None):
        if key in clip:
            return clip[key]
        return defaults.get(key, default)

    model = clip.get("model") or defaults.get("model") or cfg["seedance_model"]
    if not isinstance(model, str):
        errors.append("model: oczekiwano tekstu (identyfikator modelu Seedance)")
        model = str(cfg["seedance_model"])
    series = model_series(model)
    if quality not in QUALITIES:
        errors.append(f"quality: dozwolone {QUALITIES}")
    st = style or get("style")
    if st is not None and st not in STYLES:
        errors.append(f"style: dozwolone {STYLES}, podano {st!r}")

    # --- prompt (wariant stylu wg ECHO-059; skrypt niczego nie dopisuje) ---
    prompt = clip.get("prompt_en")
    if isinstance(prompt, dict):
        if st is None:
            errors.append("prompt_en jest obiektem wariantow stylu: podaj style w specyfikacji "
                          "lub --styl")
        elif not isinstance(prompt.get(st), str) or not prompt[st].strip():
            errors.append(f"prompt_en nie ma wariantu {st}")
            prompt = None
        else:
            prompt = prompt[st]
    if not isinstance(prompt, str) or not prompt.strip():
        if not errors or all("prompt_en" not in e for e in errors):
            errors.append("prompt_en: wymagany niepusty tekst (angielski)")
        prompt = ""
    if len(prompt.split()) > 1000:
        warnings.append("prompt dluzszy niz 1000 slow: dokumentacja zaleca krotszy [S1]")

    # --- tryby i referencje ---
    refs = get("references") or {}
    if not isinstance(refs, dict):
        errors.append("references musi byc obiektem {images, audio, video}")
        refs = {}

    def ref_list(key):
        val = refs.get(key)
        if val is None or val == []:
            return []
        if not isinstance(val, list):
            errors.append(f"references.{key} musi byc lista (np. [\"plik.png\"]), podano "
                          f"{type(val).__name__}")
            return []
        return list(val)

    images = ref_list("images")
    audios = ref_list("audio")
    videos = ref_list("video")
    first = get("first_frame")
    last = get("last_frame")
    if last and not first:
        errors.append("last_frame wymaga first_frame [S1]")
    has_refs = bool(images or audios or videos)
    if (first or last) and has_refs:
        errors.append("klatka startowa/koncowa i referencje (obrazy/audio/wideo) wykluczaja sie "
                      "w jednym zadaniu [S1]")
    if first and last:
        mode = "first_last_frame"
    elif first:
        mode = "first_frame"
    elif has_refs:
        mode = "reference"
    else:
        mode = "text"
    if mode == "reference" and series == "2.0" and not (images or videos):
        errors.append("Seedance 2.0: samo audio nie jest obslugiwane - dodaj obraz lub wideo [S1]")
    limits = SEEDANCE_REF_LIMITS.get(model)
    if limits and mode == "reference":
        for key, items in (("images", images), ("video", videos), ("audio", audios)):
            if len(items) > limits[key]:
                errors.append(f"za duzo referencji {key}: {len(items)} > {limits[key]} dla {model}")

    content: list[dict] = []
    hash_content: list[dict] = []
    if prompt:
        content.append({"type": "text", "text": prompt})
        hash_content.append({"type": "text", "text": prompt})

    def add_image(value, role, label):
        if value.startswith("@clip:"):
            mapped = clip_last_frames.get(value[6:])
            if not mapped:
                if embed:
                    errors.append(f"{label}: nie znaleziono ostatniej klatki klipu {value[6:]} "
                                  "(najpierw wygeneruj i pobierz ten klip)")
                else:  # dry-run: plan lancucha klipow jeszcze nie wygenerowanych
                    missing.append(value)
                    refs_meta.append({"role": role, "ref": value, "missing": True})
                    ph = {"type": "image_url", "image_url": {"url": "<OSTATNIA KLATKA POPRZEDNIEGO KLIPU>"}, "role": role}
                    content.append(ph)
                    hash_content.append(ph)
                return
            value = mapped
        if _is_remote(value):
            content.append({"type": "image_url", "image_url": {"url": value}, "role": role})
            hash_content.append({"type": "image_url", "image_url": {"url": value}, "role": role})
            refs_meta.append({"role": role, "ref": value if not value.startswith("data:") else "data:..."})
            return
        path = value if os.path.isabs(value) else os.path.join(base_dir, value)
        ext = os.path.splitext(path)[1].lower()
        if ext not in IMAGE_EXT:
            errors.append(f"{label}: nieobslugiwany format obrazu {ext or '(brak)'} [S1]")
            return
        if not os.path.isfile(path):
            missing.append(path)
            refs_meta.append({"role": role, "path": path, "missing": True})
            url = "<BRAK PLIKU>"
            content.append({"type": "image_url", "image_url": {"url": url}, "role": role})
            hash_content.append({"type": "image_url", "image_url": {"url": url}, "role": role})
            return
        size = os.path.getsize(path)
        if size >= MAX_IMAGE_BYTES:
            errors.append(f"{label}: obraz {size} B >= 30 MB [S1]")
            return
        digest = _sha256_file(path)
        if embed:
            with open(path, "rb") as fh:
                b64 = base64.b64encode(fh.read()).decode("ascii")
            url = f"data:image/{IMAGE_EXT[ext]};base64,{b64}"
        else:
            url = f"data:image/{IMAGE_EXT[ext]};base64,<base64 {size} B>"
        content.append({"type": "image_url", "image_url": {"url": url}, "role": role})
        hash_content.append({"type": "image_url", "image_url": {"url": f"sha256:{digest}"}, "role": role})
        refs_meta.append({"role": role, "path": path, "sha256": digest, "bytes": size})

    def add_audio(item, label):
        value, extra = _ref_value(item)
        if _is_remote(value):
            content.append({"type": "audio_url", "audio_url": {"url": value}, "role": "reference_audio"})
            hash_content.append({"type": "audio_url", "audio_url": {"url": value}, "role": "reference_audio"})
            refs_meta.append({"role": "reference_audio", "ref": value if not value.startswith("data:") else "data:..."})
            return 0.0
        path = value if os.path.isabs(value) else os.path.join(base_dir, value)
        ext = os.path.splitext(path)[1].lower()
        if ext not in AUDIO_EXT:
            errors.append(f"{label}: audio referencyjne tylko wav/mp3 [S1]")
            return 0.0
        if not os.path.isfile(path):
            missing.append(path)
            refs_meta.append({"role": "reference_audio", "path": path, "missing": True})
            content.append({"type": "audio_url", "audio_url": {"url": "<BRAK PLIKU>"}, "role": "reference_audio"})
            hash_content.append({"type": "audio_url", "audio_url": {"url": "<BRAK PLIKU>"}, "role": "reference_audio"})
            return 0.0
        size = os.path.getsize(path)
        if size > MAX_AUDIO_BYTES:
            errors.append(f"{label}: plik audio {size} B > 15 MB [S1]")
            return 0.0
        dur = 0.0
        if audio_len_fn is not None:
            try:
                dur = float(audio_len_fn(path))
            except Exception as exc:  # noqa: BLE001
                warnings.append(f"{label}: nie zmierzono dlugosci audio ({exc})")
            else:
                if dur < 2.0 or dur > 30.0:
                    errors.append(f"{label}: audio referencyjne musi miec 2-30 s, ma {dur:.2f} s [S1]")
        digest = _sha256_file(path)
        if embed:
            with open(path, "rb") as fh:
                b64 = base64.b64encode(fh.read()).decode("ascii")
            url = f"data:audio/{AUDIO_EXT[ext]};base64,{b64}"
        else:
            url = f"data:audio/{AUDIO_EXT[ext]};base64,<base64 {size} B>"
        content.append({"type": "audio_url", "audio_url": {"url": url}, "role": "reference_audio"})
        hash_content.append({"type": "audio_url", "audio_url": {"url": f"sha256:{digest}"}, "role": "reference_audio"})
        refs_meta.append({"role": "reference_audio", "path": path, "sha256": digest, "bytes": size})
        return dur

    video_in_s = 0.0
    for role, item in (("first_frame", first), ("last_frame", last)):
        if item:
            try:
                v, _ = _ref_value(item)
            except ValueError as exc:
                errors.append(f"{role}: {exc}")
                continue
            add_image(v, role, role)
    for i, it in enumerate(images):
        try:
            v, _ = _ref_value(it)
        except ValueError as exc:
            errors.append(f"references.images[{i}]: {exc}")
            continue
        add_image(v, "reference_image", f"references.images[{i}]")
    for i, it in enumerate(videos):
        try:
            v, extra = _ref_value(it)
        except ValueError as exc:
            errors.append(f"references.video[{i}]: {exc}")
            continue
        if not _is_remote(v) or v.startswith("data:"):
            errors.append(f"references.video[{i}]: wideo referencyjne tylko jako URL http(s) "
                          "albo asset:// (brak wejscia z pliku lokalnego) [S1]")
            continue
        vd = extra.get("duration_s")
        if not isinstance(vd, (int, float)) or vd <= 0:
            vd = 30.0
            warnings.append(f"references.video[{i}]: brak duration_s - do kosztu liczono 30 s")
        elif not (2 <= vd <= 30):
            errors.append(f"references.video[{i}]: wideo referencyjne musi miec 2-30 s [S1]")
        video_in_s += float(vd)
        content.append({"type": "video_url", "video_url": {"url": v}, "role": "reference_video"})
        hash_content.append({"type": "video_url", "video_url": {"url": v}, "role": "reference_video"})
        refs_meta.append({"role": "reference_video", "ref": v, "duration_s": vd})
    if video_in_s > 30.0 + 1e-9:
        errors.append("laczny czas wideo referencyjnych > 30 s [S1]")
    audio_total = 0.0
    for i, it in enumerate(audios):
        try:
            audio_total += add_audio(it, f"references.audio[{i}]")
        except ValueError as exc:
            errors.append(f"references.audio[{i}]: {exc}")
    if audio_total > 30.0 + 1e-9:
        errors.append("laczny czas audio referencyjnych > 30 s [S1]")

    # --- rozdzielczosc wg trybu jakosci ---
    spec_res = get("resolution", cfg.get("default_resolution", "720p"))
    allowed = SEEDANCE_RESOLUTIONS.get(model) or ("480p", "720p", "1080p", "4k")
    if quality == "draft":
        resolution = "480p"
        if spec_res != "480p":
            notes.append(f"jakosc draft: rozdzielczosc 480p (specyfikacja: {spec_res})")
    else:
        resolution = spec_res if spec_res in ("720p", "1080p", "4k") else "720p"
        if resolution != spec_res:
            notes.append(f"jakosc final: rozdzielczosc 720p (specyfikacja: {spec_res}, "
                         "final wymaga co najmniej 720p)")
    if resolution not in allowed:
        errors.append(f"model {model} nie obsluguje {resolution} (dozwolone: {', '.join(allowed)}) [S1]")

    # --- proporcje ---
    ratio = get("ratio", cfg.get("default_ratio", "16:9"))
    if ratio not in VALID_RATIOS:
        errors.append(f"ratio: dozwolone {VALID_RATIOS}")
        ratio = "16:9"
    if mode in ("first_frame", "first_last_frame") and series == "2.5" and ratio != "adaptive":
        notes.append(f"tryb klatek dla Seedance 2.5: ratio musi byc adaptive [S4] (specyfikacja: {ratio})")
        ratio = "adaptive"

    # --- czas ---
    duration, dnote, derr = resolve_duration(get("duration_s"), model, audio_durations)
    if derr:
        errors.append(derr)
        duration = -1
    if dnote:
        notes.append(dnote)

    body: dict = {"model": model, "content": content, "resolution": resolution,
                  "ratio": ratio, "duration": duration}
    ga = get("generate_audio")
    if ga is not None:
        if not isinstance(ga, bool):
            errors.append("generate_audio: oczekiwano true/false")
        else:
            body["generate_audio"] = ga
    elif isinstance(get("duration_s"), dict):
        warnings.append("klip dopasowany do audio ElevenLabs, a generate_audio nie ustawione "
                        "(domyslnie true): Seedance wygeneruje wlasna mowe obok sciezki "
                        "ElevenLabs; ustaw generate_audio=false albo uzyj clip_audio=mute w zloz")
    seed = get("seed")
    if seed is not None:
        if isinstance(seed, bool) or not isinstance(seed, int) or not (-1 <= seed <= 2147483647):
            errors.append("seed: calkowita -1..2147483647 [S1]")
        elif omit_seed:
            notes.append("seed pominiety (--bez-seed)")
        else:
            body["seed"] = seed
            warnings.append("seed: ZERO-RESEARCH-003 (2026-11-27) uznaje seed za obslugiwany, ale "
                            "strona create-task z 2026-12-05 wymienia go tylko dla Seedance-1.0-pro; "
                            "gdy API odrzuci - uzyj --bez-seed (NIEPOTWIERDZONE)")
    if get("return_last_frame", True):
        body["return_last_frame"] = True
    for key in ("watermark", "output_format", "omni_reference_task_type",
                "execution_expires_after"):
        val = get(key, cfg.get(key) if key == "execution_expires_after" else None)
        if val is not None:
            body[key] = val
    if body.get("output_format") not in (None, "mp4", "mov"):
        errors.append("output_format: mp4 albo mov [S1]")

    hash_body = {k: v for k, v in body.items() if k != "content"}
    hash_body["content"] = hash_content
    hash_body["_style"] = st
    hash_body["_quality"] = quality
    if embed:
        total = len(json.dumps(body).encode("utf-8"))
        if total > MAX_BODY_BYTES:
            errors.append(f"cialo zapytania {total} B > 64 MB [S1]")
    return {"body": body, "hash_material": hash_body, "mode": mode, "resolution": resolution,
            "duration": duration, "ratio": ratio, "style": st, "model": model, "notes": notes,
            "warnings": warnings, "errors": errors, "missing_files": missing,
            "refs": refs_meta, "input_video_s": video_in_s}
