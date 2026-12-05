"""elevenlabs_client.py - klient REST ElevenLabs (tekst na mowe) + pomiar dlugosci audio.

Tylko biblioteka standardowa (Python 3.10+); ffprobe opcjonalnie.

Zrodla (oficjalna dokumentacja ElevenLabs, odczyt 2026-12-05):
  [E1] https://elevenlabs.io/docs/api-reference/text-to-speech/convert
       POST https://api.elevenlabs.io/v1/text-to-speech/{voice_id}; naglowek xi-api-key;
       cialo: text, model_id, language_code, voice_settings, seed, previous_text, next_text,
       apply_text_normalization; zapytanie: output_format (domyslnie mp3_44100_128).
  [E2] https://elevenlabs.io/docs/overview/models
       Najnowszy model wielojezyczny z jezykiem polskim (pl): `eleven_v4` ("most emotionally
       rich, expressive", 90+ jezykow, Polish (pl) na liscie). Starsze: eleven_v3 (70+),
       eleven_multilingual_v2 (29 jezykow, pl), eleven_flash_v2_5 (32 jezyki, pl).
  [E3] https://elevenlabs.io/docs/overview/capabilities/text-to-speech/eleven-v4
       v4: tylko ustawienia Stability i Similarity (Style i Speed niedostepne), brak SSML,
       znaczniki audio np. [whispering]; wariant eleven_v4_turbo do czasu rzeczywistego.
  [E4] https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices
       przyklad cURL z "model_id": "eleven_v4" na endpoincie text-to-speech (potwierdza,
       ze v4 jest przyjmowany przez ten endpoint).
  [E5] https://elevenlabs.io/docs/api-reference/models/list   GET /v1/models
  [E6] https://elevenlabs.io/docs/api-reference/authentication  (xi-api-key)
Adres bazowy: https://api.elevenlabs.io (nadpisywalny ELEVENLABS_BASE_URL).
Klucz wysylany bez zmian (poza obcieciem bialych znakow na koncach); nigdy logowany.
"""

from __future__ import annotations

import os
import re
import shutil
import struct
import subprocess
import time
import urllib.parse
import wave

from budget_guard import ELEVEN_CHAR_LIMITS
from seedance_client import ApiError, http_request, validate_base_url  # wspolna warstwa HTTP

DEFAULT_ELEVEN_BASE_URL = "https://api.elevenlabs.io"
DEFAULT_ELEVEN_MODEL = "eleven_v4"
DEFAULT_OUTPUT_FORMAT = "mp3_44100_128"
V4_MODELS = ("eleven_v4", "eleven_v4_turbo")
V4_ALLOWED_SETTINGS = ("stability", "similarity_boost", "clone_strength")
ALL_SETTINGS = ("stability", "similarity_boost", "style", "speed", "use_speaker_boost",
                "clone_strength")
SAFE_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*\Z")  # \Z: bez konczacego "\n"
SAFE_VOICE = re.compile(r"^[A-Za-z0-9_-]+$")
OUTPUT_FORMAT_RE = re.compile(r"^(mp3|opus|pcm|wav|ulaw|alaw)_\d+(_\d+)?$")
EST_CHARS_PER_S = 14.0  # WYLICZENIE robocze (dry-run bez MP3), NIEPOTWIERDZONE


def estimate_audio_seconds(text: str, chars_per_s: float = EST_CHARS_PER_S) -> float:
    """Gruby szacunek dlugosci mowy z liczby znakow - tylko do dry-run/kosztorysu, gdy
    nie ma jeszcze pliku audio. NIEPOTWIERDZONE (wlasna heurystyka, nie z dokumentacji)."""
    return max(0.5, len(text) / chars_per_s)


def extension_for(output_format: str) -> str:
    fam = output_format.split("_", 1)[0]
    return {"mp3": ".mp3", "wav": ".wav", "pcm": ".pcm", "opus": ".opus",
            "ulaw": ".ulaw", "alaw": ".alaw"}.get(fam, ".bin")


def build_tts_request(line: dict, *, cfg: dict, defaults: dict | None = None,
                      model_override: str | None = None) -> dict:
    """Buduje zapytanie TTS dla jednej kwestii (czysta funkcja). Zwraca dict:
    id, voice_id, body, query{output_format}, model, chars, out_name, hash_material,
    notes[], warnings[], errors[]."""
    defaults = defaults or {}
    errors: list[str] = []
    warnings: list[str] = []
    notes: list[str] = []

    def get(key, default=None):
        if key in line:
            return line[key]
        return defaults.get(key, default)

    lid = line.get("id")
    if not isinstance(lid, str) or not SAFE_ID.match(lid):
        errors.append("id kwestii: wymagany tekst z liter/cyfr/._- (np. E01-S03-005)")
        lid = str(lid)
    voice_id = get("voice_id")
    if not isinstance(voice_id, str) or not SAFE_VOICE.match(voice_id or ""):
        errors.append("voice_id: wymagany identyfikator glosu (litery/cyfry/_-)")
    text = get("text")
    if not isinstance(text, str) or not text.strip():
        errors.append("text: wymagany niepusty tekst kwestii")
        text = ""
    model = model_override or get("model") or cfg["elevenlabs_model"]
    if not isinstance(model, str):
        errors.append("model: oczekiwano tekstu (identyfikator modelu ElevenLabs)")
        model = str(cfg["elevenlabs_model"])
    limit = cfg.get("char_limits", {}).get(model, ELEVEN_CHAR_LIMITS.get(model))
    if limit and len(text) > limit:
        errors.append(f"text: {len(text)} znakow > limit {limit} dla {model}")
    if model in V4_MODELS and "<break" in text:
        warnings.append("Eleven v4 nie obsluguje znacznikow SSML <break> [E3]; uzyj "
                        "wielokropkow/znacznikow audio")

    raw_settings = get("settings") or {}
    if isinstance(raw_settings, dict):
        settings = dict(raw_settings)
    else:
        errors.append("settings musi byc obiektem, np. {\"stability\": 0.5}")
        settings = {}
    voice_settings: dict = {}
    for key, val in settings.items():
        if key not in ALL_SETTINGS:
            errors.append(f"settings.{key}: nieznane ustawienie (dozwolone: {', '.join(ALL_SETTINGS)})")
            continue
        if model in V4_MODELS and key not in V4_ALLOWED_SETTINGS:
            warnings.append(f"settings.{key} pominiete: {model} ma tylko stability i "
                            "similarity_boost [E3]")
            continue
        if key == "use_speaker_boost":
            if not isinstance(val, bool):
                errors.append("settings.use_speaker_boost: true/false")
                continue
        elif isinstance(val, bool) or not isinstance(val, (int, float)):
            errors.append(f"settings.{key}: oczekiwano liczby")
            continue
        elif key == "speed":
            if val <= 0:
                errors.append("settings.speed: > 0")
                continue
        elif not (0.0 <= float(val) <= 1.0):
            errors.append(f"settings.{key}: zakres 0-1")
            continue
        voice_settings[key] = val

    body: dict = {"text": text, "model_id": model}
    lang = get("language_code")
    if lang:
        body["language_code"] = lang
    if voice_settings:
        body["voice_settings"] = voice_settings
    seed = get("seed")
    if seed is not None:
        if isinstance(seed, bool) or not isinstance(seed, int) or not (0 <= seed <= 4294967295):
            errors.append("seed: calkowita 0-4294967295 [E1]")
        else:
            body["seed"] = seed
    for key in ("previous_text", "next_text", "apply_text_normalization"):
        val = get(key)
        if val is not None:
            if key == "apply_text_normalization" and val not in ("auto", "on", "off"):
                errors.append("apply_text_normalization: auto|on|off [E1]")
            else:
                body[key] = val

    output_format = get("output_format", DEFAULT_OUTPUT_FORMAT)
    if not isinstance(output_format, str) or not OUTPUT_FORMAT_RE.match(output_format):
        errors.append("output_format: np. mp3_44100_128 [E1]")
        output_format = DEFAULT_OUTPUT_FORMAT
    out_name = line.get("output_file") or (lid + extension_for(output_format))
    if not isinstance(out_name, str) or not SAFE_ID.match(out_name):
        errors.append("output_file: sama nazwa pliku (litery, cyfry, '.', '_', '-'), bez ukosnikow "
                      "i sciezek katalogow; plik trafia do <out>/tts/")
        out_name = lid + extension_for(output_format)
    hash_material = {"voice_id": voice_id, "body": body, "output_format": output_format}
    return {"id": lid, "voice_id": voice_id, "body": body, "query": {"output_format": output_format},
            "model": model, "chars": len(text), "out_name": out_name,
            "hash_material": hash_material, "notes": notes, "warnings": warnings,
            "errors": errors}


class ElevenLabsClient:
    def __init__(self, base_url, api_key, *, timeout=120.0, retries=4, backoff_base=1.0,
                 sleep=time.sleep, on_retry=None):
        self.base_url = validate_base_url(base_url, "ELEVENLABS_BASE_URL")
        self._api_key = (api_key or "").strip()
        self._kw = dict(timeout=timeout, retries=retries, backoff_base=backoff_base,
                        sleep=sleep, on_retry=on_retry)

    def _headers(self, accept="*/*"):
        return {"xi-api-key": self._api_key, "Accept": accept}

    def tts(self, voice_id: str, body: dict, output_format: str):
        """POST /v1/text-to-speech/{voice_id}?output_format=... [E1] -> (bytes, naglowki).
        Zapytanie platne: bledy sieci po wyslaniu nie sa ponawiane."""
        q = urllib.parse.urlencode({"output_format": output_format})
        path = f"/v1/text-to-speech/{urllib.parse.quote(voice_id, safe='')}?{q}"
        r = http_request("POST", self.base_url + path, headers=self._headers(),
                         json_body=body, secrets=(self._api_key,), retry_ambiguous=False,
                         **self._kw)
        return r.body, r.headers

    def list_models(self) -> list:
        """GET /v1/models [E5] -> lista modeli (pole can_do_text_to_speech)."""
        r = http_request("GET", self.base_url + "/v1/models",
                         headers=self._headers("application/json"),
                         secrets=(self._api_key,), **self._kw)
        data = r.json()
        return data if isinstance(data, list) else data.get("models", [])


# ---------------------------------------------------------------------------
# Dlugosc audio bez zewnetrznych bibliotek (MP3 recznie, WAV przez wave, reszta ffprobe)
# ---------------------------------------------------------------------------

class AudioDurationError(Exception):
    pass


_BR = {
    ("1", 1): [None, 32, 64, 96, 128, 160, 192, 224, 256, 288, 320, 352, 384, 416, 448],
    ("1", 2): [None, 32, 48, 56, 64, 80, 96, 112, 128, 160, 192, 224, 256, 320, 384],
    ("1", 3): [None, 32, 40, 48, 56, 64, 80, 96, 112, 128, 160, 192, 224, 256, 320],
    ("2", 1): [None, 32, 48, 56, 64, 80, 96, 112, 128, 144, 160, 176, 192, 224, 256],
    ("2", 2): [None, 8, 16, 24, 32, 40, 48, 56, 64, 80, 96, 112, 128, 144, 160],
    ("2", 3): [None, 8, 16, 24, 32, 40, 48, 56, 64, 80, 96, 112, 128, 144, 160],
}
_SR = {"1": [44100, 48000, 32000], "2": [22050, 24000, 16000], "2.5": [11025, 12000, 8000]}


def _parse_header(h: bytes):
    """Zwraca (dlugosc_ramki, probki_na_ramke, sample_rate) albo None."""
    if len(h) < 4 or h[0] != 0xFF or (h[1] & 0xE0) != 0xE0:
        return None
    ver_bits = (h[1] >> 3) & 3
    layer_bits = (h[1] >> 1) & 3
    if ver_bits == 1 or layer_bits == 0:
        return None
    version = {3: "1", 2: "2", 0: "2.5"}[ver_bits]
    layer = {3: 1, 2: 2, 1: 3}[layer_bits]
    br_idx = (h[2] >> 4) & 0xF
    sr_idx = (h[2] >> 2) & 3
    pad = (h[2] >> 1) & 1
    if br_idx in (0, 15) or sr_idx == 3:
        return None
    br = _BR[("1" if version == "1" else "2", layer)][br_idx] * 1000
    sr = _SR[version][sr_idx]
    if layer == 1:
        return (12 * br // sr + pad) * 4, 384, sr
    if layer == 2:
        return 144 * br // sr + pad, 1152, sr
    if version == "1":
        return 144 * br // sr + pad, 1152, sr
    return 72 * br // sr + pad, 576, sr


def mp3_duration(data: bytes) -> float:
    """Dlugosc MP3 w sekundach przez zsumowanie ramek (dokladnosc ok. +-30 ms).
    Pomija tag ID3v2 i ramke informacyjna Xing/Info."""
    pos = 0
    if data[:3] == b"ID3" and len(data) >= 10:
        size = (data[6] & 0x7F) << 21 | (data[7] & 0x7F) << 14 | (data[8] & 0x7F) << 7 | (data[9] & 0x7F)
        pos = 10 + size + (10 if data[5] & 0x10 else 0)
    total = 0.0
    frames = 0
    n = len(data)
    while pos + 4 <= n:
        parsed = _parse_header(data[pos:pos + 4])
        if parsed is None:
            pos += 1
            continue
        flen, samples, sr = parsed
        if flen < 8:
            pos += 1
            continue
        nxt = pos + flen
        # wiarygodnosc: za ramka kolejna ramka albo koniec danych/tag
        if nxt < n - 4 and _parse_header(data[nxt:nxt + 4]) is None and data[nxt:nxt + 3] != b"TAG":
            pos += 1
            continue
        if frames == 0 and (b"Xing" in data[pos:pos + 60] or b"Info" in data[pos:pos + 60]):
            pos = nxt
            frames += 0  # ramka informacyjna nie jest dzwiekiem
            continue
        total += samples / sr
        frames += 1
        pos = nxt
    if frames == 0:
        raise AudioDurationError("nie znaleziono ramek MP3")
    return total


def wav_duration(path: str) -> float:
    with wave.open(path, "rb") as w:
        return w.getnframes() / float(w.getframerate())


def ffprobe_duration(path: str) -> float:
    exe = shutil.which("ffprobe")
    if not exe:
        raise AudioDurationError("brak ffprobe (zainstaluj ffmpeg) - nie zmierzono dlugosci "
                                 f"{os.path.basename(path)}")
    try:
        out = subprocess.run([exe, "-v", "error", "-show_entries", "format=duration", "-of",
                              "default=noprint_wrappers=1:nokey=1", path],
                             capture_output=True, text=True, timeout=60, check=True).stdout.strip()
        return float(out)
    except (subprocess.SubprocessError, ValueError) as exc:
        raise AudioDurationError(f"ffprobe nie zmierzyl dlugosci: {exc}") from None


def audio_duration(path: str) -> float:
    """Dlugosc pliku audio w sekundach: MP3 i WAV wlasnymi silami, inne formaty ffprobe."""
    ext = os.path.splitext(path)[1].lower()
    if ext == ".mp3":
        with open(path, "rb") as fh:
            data = fh.read()
        try:
            return mp3_duration(data)
        except AudioDurationError:
            return ffprobe_duration(path)
    if ext == ".wav":
        try:
            return wav_duration(path)
        except (wave.Error, EOFError, struct.error):
            return ffprobe_duration(path)
    return ffprobe_duration(path)
