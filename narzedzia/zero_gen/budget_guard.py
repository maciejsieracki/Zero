"""budget_guard.py - szacowanie kosztu i straznik limitu (ZERO-INTEG-001).

Tylko biblioteka standardowa (Python 3.10+). Zadnych polaczen sieciowych.

Zrodla cen i parametrow (odczyt 2026-12-05, tylko dokumentacja dostawcow):
  [P1] BytePlus ModelArk, cennik wideo:
       https://docs.byteplus.com/en/docs/modelark/model-pricing
       Stawki za 1 mln tokenow (inferencja online), wzor tokenow:
       (czas wideo wejsciowego + czas wyjsciowego) x szer. x wys. x 24 / 1024.
       Zgodne z ZERO-RESEARCH-001 seedance.md (odczyt 2026-11-27).
  [P2] BytePlus, tabela wymiarow pikseli:
       https://docs.byteplus.com/en/docs/modelark/create-video-generation-task-api
  [P3] ElevenLabs, cennik API (tekst na mowe, USD za 1000 znakow):
       https://elevenlabs.io/pricing/api
       To ceny katalogowe API; plany abonamentowe odliczaja kredyty wg wlasnego
       przelicznika (nie jest to tu modelowane).
  [P4] BytePlus ModelArk, sekcja "Image generation models" (ZERO-INTEG-002, odczyt 2026-12-05):
       https://docs.byteplus.com/en/docs/modelark/model-pricing
       Potwierdzony jest TYLKO wzor rozliczenia: koszt zadania = suma (kazdy obraz wejsciowy x
       cena obrazu wejsciowego) + suma (kazdy obraz wyjsciowy x cena obrazu wyjsciowego we
       wlasciwym progu), a obrazy niewygenerowane (np. odrzucone przez moderacje) nie sa
       rozliczane. Ceny jednostkowe NIE zostaly odczytane z dokumentacji (tabela cen nie
       jest dostepna w tekscie strony): stale ponizej to zalozenie z ECHO-075 pkt 5
       (zrodla zewnetrzne), NIEPOTWIERDZONE.
Wszystko, czego nie ma w tych zrodlach, jest oznaczone confirmed=False
(NIEPOTWIERDZONE) i liczone zachowawczo (w gore).
"""

from __future__ import annotations

import math

PRICE_SOURCE_DATE = "2026-12-05"
SEEDANCE_PRICE_URL = "https://docs.byteplus.com/en/docs/modelark/model-pricing"
ELEVEN_PRICE_URL = "https://elevenlabs.io/pricing/api"
FPS = 24  # model-list: 24 fps dla Seedance 2.x (ZERO-RESEARCH-001 seedance.md)

# --- Seedance: stawki USD za 1 mln tokenow, inferencja online [P1] ---------
# "no_video" = wejscie bez wideo, "with_video" = wejscie z wideo referencyjnym.
# Rozdzielczosci, ktorych model nie obsluguje, nie wystepuja w slowniku.
SEEDANCE_PRICES = {
    "dreamina-seedance-2-5-260628": {
        "series": "2.5",
        "no_video": {"480p": 10.70, "720p": 10.70, "1080p": 11.70, "4k": 4.70},
        "with_video": {"480p": 6.40, "720p": 6.40, "1080p": 7.00, "4k": 2.90},
    },
    "dreamina-seedance-2-5-flash-261115": {
        "series": "2.5",
        "no_video": {"480p": 7.00, "720p": 7.00},
        "with_video": {"480p": 4.30, "720p": 4.30},
    },
    "dreamina-seedance-2-0-260128": {
        "series": "2.0",
        "no_video": {"480p": 7.00, "720p": 7.00, "1080p": 7.70, "4k": 4.00},
        "with_video": {"480p": 4.30, "720p": 4.30, "1080p": 4.70, "4k": 2.40},
    },
    "dreamina-seedance-2-0-fast-260128": {
        "series": "2.0",
        "no_video": {"480p": 5.60, "720p": 5.60},
        "with_video": {"480p": 3.30, "720p": 3.30},
    },
    "dreamina-seedance-2-0-mini-260615": {
        "series": "2.0",
        "no_video": {"480p": 3.50, "720p": 3.50},
        "with_video": {"480p": 2.10, "720p": 2.10},
    },
}

# Limity wejsc referencyjnych dla serii 2.5 [P2] (obrazy, wideo, audio).
SEEDANCE_REF_LIMITS = {
    "dreamina-seedance-2-5-260628": {"images": 30, "video": 10, "audio": 10},
    "dreamina-seedance-2-5-flash-261115": {"images": 10, "video": 5, "audio": 5},
}

# Rozdzielczosci obslugiwane przez model (tryb "final"/"draft" korzysta z tego).
SEEDANCE_RESOLUTIONS = {m: tuple(v["no_video"].keys()) for m, v in SEEDANCE_PRICES.items()}

# --- Wymiary pikseli [P2] (seria 2.5); seria 2.0 rozni sie tylko w 480p ------
RATIOS = ("16:9", "4:3", "1:1", "3:4", "9:16", "21:9")
DIMS_25 = {
    "480p": {"16:9": (854, 480), "4:3": (752, 560), "1:1": (640, 640),
             "3:4": (560, 752), "9:16": (480, 854), "21:9": (992, 432)},
    "720p": {"16:9": (1280, 720), "4:3": (1112, 834), "1:1": (960, 960),
             "3:4": (834, 1112), "9:16": (720, 1280), "21:9": (1470, 630)},
    "1080p": {"16:9": (1920, 1080), "4:3": (1664, 1248), "1:1": (1440, 1440),
              "3:4": (1248, 1664), "9:16": (1080, 1920), "21:9": (2206, 946)},
    "4k": {"16:9": (3840, 2160), "4:3": (3326, 2494), "1:1": (2880, 2880),
           "3:4": (2494, 3326), "9:16": (2160, 3840), "21:9": (4398, 1886)},
}
DIMS_20_OVERRIDES = {("480p", "16:9"): (864, 496), ("480p", "9:16"): (496, 864)}

# --- ElevenLabs: USD za 1000 znakow [P3] -----------------------------------
ELEVEN_TTS_PRICE_PER_1K = {
    "eleven_v4": 0.08,
    "eleven_v4_turbo": 0.04,
    "eleven_v3": 0.08,
    "eleven_v3_conversational": 0.04,
    "eleven_multilingual_v2": 0.08,
    "eleven_flash_v2_5": 0.04,
    "eleven_flash_v2": 0.04,
}
ELEVEN_FALLBACK_PRICE_PER_1K = 0.08  # najwyzsza znana stawka - dla modeli spoza tabeli

# --- Seedream (obrazy): ZALOZENIE z ECHO-075 pkt 5, NIEPOTWIERDZONE [P4] ----
# Konfigurowalne: price_override.seedream = {"usd_per_output_image_min": ...,
# "usd_per_output_image_max": ..., "usd_per_input_image": ...}.
SEEDREAM_PRICE_URL = "https://docs.byteplus.com/en/docs/modelark/model-pricing"
SEEDREAM_USD_PER_OUTPUT_MIN = 0.02    # NIEPOTWIERDZONE
SEEDREAM_USD_PER_OUTPUT_MAX = 0.035   # NIEPOTWIERDZONE (limit budzetu liczy wartosc GORNA)
SEEDREAM_USD_PER_INPUT = 0.008        # NIEPOTWIERDZONE
SEEDREAM_PRICE_NOTE = ("ceny obrazow NIEPOTWIERDZONE (zalozenie ECHO-075: 0,02-0,035 USD za obraz "
                       "wyjsciowy + 0,008 USD za obraz wejsciowy; zrodla zewnetrzne); limit "
                       "--budget-usd liczy wartosc gorna")

# Maks. liczba znakow na zadanie. Dla eleven_v4 dokumentacja jest sprzeczna:
# strona modeli 100 000, FAQ cennika 10 000. Przyjeto nizsza (bezpieczna) wartosc.
ELEVEN_CHAR_LIMITS = {
    "eleven_v4": 10000,
    "eleven_v3": 5000,
    "eleven_multilingual_v2": 10000,
    "eleven_flash_v2_5": 40000,
    "eleven_flash_v2": 30000,
}


def estimate_seedream(n_inputs: int, overrides: dict | None = None) -> dict:
    """Szacunek kosztu jednego obrazu Seedream: 1 obraz wyjsciowy + n_inputs obrazow wejsciowych.

    Zwraca dict: usd (wartosc GORNA, uzywana przez limit), usd_min, usd_max, confirmed (zawsze
    False: ceny jednostkowe sa NIEPOTWIERDZONE [P4]), notes[]. Nie laczy sie z siecia."""
    overrides = overrides or {}
    notes = [SEEDREAM_PRICE_NOTE]

    def _num(key, default):
        v = overrides.get(key)
        if v is None:
            return default
        if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) or v < 0:
            raise ValueError(f"price_override.seedream.{key} musi byc liczba >= 0")
        notes.append(f"{key} z konfiguracji (price_override), NIEPOTWIERDZONE")
        return float(v)

    out_min = _num("usd_per_output_image_min", SEEDREAM_USD_PER_OUTPUT_MIN)
    out_max = _num("usd_per_output_image_max", SEEDREAM_USD_PER_OUTPUT_MAX)
    per_in = _num("usd_per_input_image", SEEDREAM_USD_PER_INPUT)
    if out_max < out_min:
        out_min = out_max
    usd_min = out_min + n_inputs * per_in
    usd_max = out_max + n_inputs * per_in
    return {"usd": round(usd_max, 6), "usd_min": round(usd_min, 6), "usd_max": round(usd_max, 6),
            "inputs": n_inputs, "confirmed": False, "notes": notes}


class BudgetExceeded(Exception):
    """Szacunek lub faktyczny koszt przekracza limit --budget-usd."""


def parse_limit(value) -> float:
    """Zamienia wartosc --budget-usd na liczbe > 0; w przeciwnym razie ValueError."""
    try:
        v = float(str(value).replace(",", "."))
    except (TypeError, ValueError):
        raise ValueError("--budget-usd musi byc liczba, np. 5 lub 2.50") from None
    if not math.isfinite(v) or v <= 0:
        raise ValueError("--budget-usd musi byc liczba wieksza od zera")
    return v


def dims_for(model: str, resolution: str, ratio: str) -> tuple[int, int]:
    """Wymiary pikseli. Dla ratio 'adaptive' (lub nieznanego) bierze najwiekszy
    wariant z danej rozdzielczosci (szacunek zachowawczy)."""
    series = SEEDANCE_PRICES.get(model, {}).get("series", "2.5")
    table = DIMS_25.get(resolution)
    if table is None:
        raise ValueError(f"nieznana rozdzielczosc: {resolution}")
    if ratio in table:
        key = (resolution, ratio)
        if series == "2.0" and key in DIMS_20_OVERRIDES:
            return DIMS_20_OVERRIDES[key]
        return table[ratio]
    return max(table.values(), key=lambda wh: wh[0] * wh[1])


def estimate_seedance(model: str, resolution: str, ratio: str, duration_s: float,
                      input_video_s: float = 0.0, overrides: dict | None = None) -> dict:
    """Szacunek kosztu jednego zadania wideo.

    duration_s = -1 (auto) liczone jako 30 s (najgorszy przypadek).
    Zwraca dict: usd, tokens, rate_usd_per_mtok, confirmed, notes[].
    Gdy modelu/rozdzielczosci nie ma w cenniku [P1]: confirmed=False i usd=None,
    chyba ze overrides['usd_per_mtok'] podaje stawke.
    """
    notes: list[str] = []
    overrides = overrides or {}
    dur = 30.0 if duration_s is None or duration_s < 0 else float(duration_s)
    if duration_s is None or duration_s < 0:
        notes.append("czas auto (-1): liczono 30 s (najgorszy przypadek)")
    has_video = input_video_s > 0
    w, h = dims_for(model, resolution, ratio)
    tokens = (input_video_s + dur) * w * h * FPS / 1024.0
    rate = overrides.get("usd_per_mtok")
    confirmed = False
    if rate is None:
        row = SEEDANCE_PRICES.get(model)
        if row is not None:
            rate = row["with_video" if has_video else "no_video"].get(resolution)
        if rate is not None:
            confirmed = True
    else:
        notes.append("stawka z konfiguracji (price_override), NIEPOTWIERDZONE")
    if rate is None:
        notes.append(f"brak stawki w cenniku dla {model} @{resolution}: NIEPOTWIERDZONE")
        return {"usd": None, "tokens": int(round(tokens)), "rate_usd_per_mtok": None,
                "confirmed": False, "notes": notes, "width": w, "height": h}
    if has_video:
        notes.append("wejscie wideo: minimalne zuzycie tokenow z cennika moze podniesc koszt "
                     "(tabela minimow nie jest w repozytorium): NIEPOTWIERDZONE")
        confirmed = False
    usd = tokens * rate / 1_000_000.0
    return {"usd": round(usd, 6), "tokens": int(round(tokens)), "rate_usd_per_mtok": rate,
            "confirmed": confirmed, "notes": notes, "width": w, "height": h}


def seedance_actual_cost(model: str, resolution: str, has_video_input: bool,
                         completion_tokens: int, overrides: dict | None = None):
    """Faktyczny koszt z usage.completion_tokens odpowiedzi API; None gdy brak stawki."""
    overrides = overrides or {}
    rate = overrides.get("usd_per_mtok")
    if rate is None:
        row = SEEDANCE_PRICES.get(model)
        if row is None:
            return None
        rate = row["with_video" if has_video_input else "no_video"].get(resolution)
    if rate is None or completion_tokens is None:
        return None
    return round(completion_tokens * rate / 1_000_000.0, 6)


def estimate_tts(model: str, chars: int, overrides: dict | None = None) -> dict:
    """Szacunek kosztu jednej kwestii: znaki x cena za 1000 znakow."""
    overrides = overrides or {}
    notes: list[str] = []
    price = overrides.get("usd_per_1k_chars")
    confirmed = False
    if price is None:
        price = ELEVEN_TTS_PRICE_PER_1K.get(model)
        if price is not None:
            confirmed = True
        else:
            price = ELEVEN_FALLBACK_PRICE_PER_1K
            notes.append(f"model {model} spoza cennika: liczono najwyzsza znana stawke, "
                         "NIEPOTWIERDZONE")
    else:
        notes.append("stawka z konfiguracji (price_override), NIEPOTWIERDZONE")
    usd = chars * price / 1000.0
    return {"usd": round(usd, 6), "chars": chars, "usd_per_1k": price,
            "confirmed": confirmed, "notes": notes}


class BudgetGuard:
    """Pilnuje limitu: kontrola wstepna sumy szacunkow i biezace sumowanie kosztow."""

    def __init__(self, limit_usd: float):
        self.limit = float(limit_usd)
        self.spent = 0.0

    def preflight(self, items: list[tuple[str, float | None]]) -> float:
        """items = [(etykieta, szacunek_usd)]. Przerywa, gdy suma > limit lub szacunek
        jest nieznany (None) - nieznanego kosztu nie wolno ukrywac."""
        total = 0.0
        for label, usd in items:
            if usd is None:
                raise BudgetExceeded(
                    f"nie mozna oszacowac kosztu pozycji {label} (brak stawki, "
                    "NIEPOTWIERDZONE) - podaj price_override w konfiguracji albo wybierz "
                    "model z cennika")
            total += usd
        if total > self.limit + 1e-9:
            raise BudgetExceeded(
                f"szacowany koszt {total:.4f} USD przekracza limit {self.limit:.4f} USD "
                f"({len(items)} pozycji); nic nie zostalo wyslane")
        return round(total, 6)

    def before_item(self, label: str, estimate_usd: float) -> None:
        """Przed kazda pozycja: dotychczasowy koszt + szacunek nie moze przekroczyc limitu."""
        if self.spent + estimate_usd > self.limit + 1e-9:
            raise BudgetExceeded(
                f"pozycja {label}: dotychczas {self.spent:.4f} USD + szacunek "
                f"{estimate_usd:.4f} USD przekracza limit {self.limit:.4f} USD; przerwano")

    def record(self, usd: float | None, fallback_estimate: float = 0.0) -> None:
        self.spent += float(usd if usd is not None else fallback_estimate)

    def overrun(self) -> bool:
        """Kontrola PO wyniku: czy ksiegowany koszt (z faktycznym) przekroczyl limit.
        Dostawca rozlicza po faktycznym zuzyciu (np. tokeny), wiec koszt faktyczny moze byc
        wyzszy od szacunku sprawdzonego przed wyslaniem; skrypt nie moze tego cofnac, ale
        musi to zglosic (ostrzezenie i kod wyjscia 3)."""
        return self.spent > self.limit + 1e-9
