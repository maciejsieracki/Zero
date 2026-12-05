"""seedream_client.py - klient REST BytePlus ModelArk dla obrazow (Seedream 5.5) - ZERO-INTEG-002.

Tylko biblioteka standardowa (Python 3.10+). Uzywa warstwy HTTP z seedance_client.py
(ponowienia z wykladniczym opoznieniem, brak przekierowan, scrub kluczy).

Zrodla (odczyt 2026-12-05, tylko oficjalna dokumentacja BytePlus + dzialajacy wzor):
  [G1] media/test_styl_anime/gen.py - dzialajacy wzor wywolania (odczyt lokalny):
       POST {base}/images/generations, cialo {model, prompt, size, response_format:"b64_json",
       watermark:false [, image]}, odpowiedz data[0].b64_json i usage.output_tokens.
       Uwaga: adresy URL z odpowiedzi sa na hoscie blokowanym przez proxy, wiec b64_json jest
       obowiazkowe i skrypt NIGDY nie pobiera adresow URL.
  [I1] https://docs.byteplus.com/en/docs/modelark/image-generation-api  (odczyt 2026-12-05)
       - image: tekst base64 w formacie data:image/<format>;base64,<dane> albo adres URL;
         Seedream 5.5 / 5.0-pro / 5.0-flash: do 10 obrazow referencyjnych (pojedynczy obraz:
         jpeg/png/webp/bmp/tiff/gif/heic/heif, do 30 MB, lacznie pikseli [196, 6000x6000]);
       - output_format: png albo jpeg; dla Dola-Seedream-5.5 DOMYSLNIE png (!), dlatego skrypt
         wysyla output_format="jpeg" (pliki <id>.jpg maja byc prawdziwymi plikami JPEG);
       - response_format: url (domyslnie, wazny 24 h) albo b64_json; watermark domyslnie true;
       - usage: output_tokens (liczba tokenow zuzytych na obraz), generated_images, input_images;
       - obrazy niewygenerowane (np. moderacja) nie sa rozliczane (cennik, sekcja Image generation).
  [I2] https://docs.byteplus.com/en/docs/modelark/seedream-5-5  (odczyt 2026-12-05)
       - rozmiar: preset 1K / 1.5K / 2K albo szerokoscxwysokosc, lacznie pikseli
         [1280x720 = 921600, 2880x2880 = 8294400]; rozmiar nie moze laczyc obu metod;
       - generowanie sekwencyjne, wyszukiwanie w sieci i streaming: nieobslugiwane dla 5.5
         (skrypt ich nie uzywa).
  [I3] https://docs.byteplus.com/en/docs/modelark/error-codes  (odczyt 2026-12-05)
       - ModelNotOpen: HTTP 404, "konto nie aktywowalo modelu" (aktywacja w konsoli ModelArk);
       - AuthenticationError (401), ModelAccountIpmRateLimitExceeded i inne RateLimitExceeded
         (429), *SensitiveContentDetected (400), InternalServerError / ServerOverloaded (5xx).
Elementy NIEPOTWIERDZONE w dokumentacji: ceny jednostkowe obrazow (patrz budget_guard.py),
limit rozmiaru CIALA zapytania przy wielu obrazach wejsciowych, dokladny zakres proporcji
rozmiaru, zachowanie przy dopasowaniu kolejnosci wielu obrazow wejsciowych do opisu w prompcie.

Klucz jest wysylany bez zmian (poza obcieciem bialych znakow); nigdy nie jest logowany ani
drukowany. Adres bazowy: ten sam co Seedance (ARK_BASE_URL), sciezka /images/generations.
"""

from __future__ import annotations

import base64
import binascii
import json
import re
import time

import seedance_client as sc

DEFAULT_SEEDREAM_MODEL = "dola-seedream-5-5-261028"   # wzor [G1]; nadpisywalny --model / konfiguracja
IMAGES_PATH = "/images/generations"
OUTPUT_FORMAT = "jpeg"                                # [I1]: domyslnie png, wiec jawnie jpeg
DOC_URLS = {"images": "https://docs.byteplus.com/en/docs/modelark/image-generation-api",
            "seedream55": "https://docs.byteplus.com/en/docs/modelark/seedream-5-5",
            "errors": "https://docs.byteplus.com/en/docs/modelark/error-codes"}
DOC_DATE = "2026-12-05"

# Limit liczby obrazow wejsciowych [I1]; dla modeli spoza tabeli: wartosc zachowawcza + NIEPOTWIERDZONE.
MODEL_REF_LIMITS = {"dola-seedream-5-5-261028": 10}
DEFAULT_REF_LIMIT = 10
MAX_REF_IMAGE_BYTES = 30 * 1024 * 1024               # [I1] pojedynczy obraz do 30 MB
SIZE_PRESETS = ("1K", "1.5K", "2K")                  # [I2]
SIZE_MIN_PIXELS = 1280 * 720                         # [I2]
SIZE_MAX_PIXELS = 2880 * 2880                        # [I2]
SIZE_RE = re.compile(r"(\d{2,5})[xX](\d{2,5})\Z")
JPEG_MAGIC = b"\xff\xd8\xff"


def ref_limit(model):
    """(limit, potwierdzony) liczby obrazow wejsciowych dla modelu."""
    if model in MODEL_REF_LIMITS:
        return MODEL_REF_LIMITS[model], True
    return DEFAULT_REF_LIMIT, False


def parse_size(size):
    """'1728x2304' -> (1728, 2304); preset (1K/1.5K/2K) -> None; inaczej ValueError."""
    if isinstance(size, str) and size in SIZE_PRESETS:
        return None
    m = SIZE_RE.match(size) if isinstance(size, str) else None
    if not m:
        raise ValueError("size musi byc presetem 1K / 1.5K / 2K albo SZEROKOSCxWYSOKOSC, np. 1728x2304")
    w, h = int(m.group(1)), int(m.group(2))
    if w <= 0 or h <= 0:
        raise ValueError("size: wymiary musza byc dodatnie")
    return w, h


def size_warning(size):
    """Tekst ostrzezenia, gdy rozmiar wychodzi poza zakres z dokumentacji [I2]; inaczej None."""
    wh = parse_size(size)
    if wh is None:
        return None
    px = wh[0] * wh[1]
    if px < SIZE_MIN_PIXELS or px > SIZE_MAX_PIXELS:
        return (f"size {size} ({px} px) poza zakresem z dokumentacji Seedream 5.5 "
                f"[{SIZE_MIN_PIXELS}, {SIZE_MAX_PIXELS}] px (odczyt {DOC_DATE}); API moze odrzucic "
                "zadanie (odrzucone zadanie nie jest rozliczane)")
    return None


def is_jpeg(data):
    """Kontrola magic bytes JPEG (FF D8 FF) i niezerowego rozmiaru."""
    return isinstance(data, (bytes, bytearray)) and len(data) > len(JPEG_MAGIC) and bytes(data[:3]) == JPEG_MAGIC


def data_url_jpeg(data):
    """Plik JPEG -> data URL (data:image/jpeg;base64,...) [I1]. ValueError, gdy to nie JPEG."""
    if not is_jpeg(data):
        raise ValueError("obraz wejsciowy nie jest plikiem JPEG (brak sygnatury FF D8 FF) albo jest pusty")
    if len(data) > MAX_REF_IMAGE_BYTES:
        raise ValueError(f"obraz wejsciowy {len(data)} B przekracza limit 30 MB z dokumentacji [I1]")
    return "data:image/jpeg;base64," + base64.b64encode(data).decode("ascii")


def build_request(model, prompt, size, image_data_urls=(), output_format=OUTPUT_FORMAT):
    """Cialo POST /images/generations (czysta funkcja, bez sieci). Zgodne ze wzorem [G1]:
    {model, prompt, size, response_format:"b64_json", watermark:false} + image.
    image: jeden obraz = tekst (jak w dokumentacji dla pojedynczego obrazu), kilka = lista w
    kolejnosci podanej w reference_ids; brak obrazow = pole pomijane."""
    body = {"model": model, "prompt": prompt, "size": size, "response_format": "b64_json",
            "watermark": False, "output_format": output_format}
    imgs = list(image_data_urls)
    if len(imgs) == 1:
        body["image"] = imgs[0]
    elif len(imgs) > 1:
        body["image"] = imgs
    return body


class SeedreamError(Exception):
    """Blad generowania z czytelnym komunikatem po polsku. fatal=True: dalsze zadania nie maja sensu
    (zly klucz, model nieaktywny, konto zalegle) - przebieg jest przerywany."""

    def __init__(self, message, *, code=None, status=None, fatal=False, billed=False):
        super().__init__(message)
        self.code = code
        self.status = status
        self.fatal = fatal
        self.billed = billed  # True: obraz mogl zostac wygenerowany i rozliczony mimo bledu


def _error_code(message):
    """Wyciaga kod bledu API z komunikatu ApiError ('HTTP 404: {json}')."""
    i = message.find("{")
    if i >= 0:
        try:
            obj = json.loads(message[i:])
            err = obj.get("error") if isinstance(obj, dict) else None
            if isinstance(err, dict):
                return err.get("code"), err.get("message")
        except ValueError:
            pass
    m = re.search(r'"code"\s*:\s*"([^"]+)"', message)
    mm = re.search(r'"message"\s*:\s*"([^"]*)', message)
    return (m.group(1) if m else None), (mm.group(1) if mm else None)


def explain_api_error(exc, model):
    """ApiError -> SeedreamError z komunikatem po polsku (bez kluczy: http_request juz je czysci)."""
    status = exc.status
    code, api_msg = _error_code(str(exc))
    code = code or ""
    tail = f" Odpowiedz API: {str(api_msg)[:240]}" if api_msg else ""
    low = code.lower()
    if status == 401 or code == "AuthenticationError":
        return SeedreamError(
            "Klucz API odrzucony (HTTP 401, AuthenticationError). Sprawdz zmienna srodowiskowa "
            "ARK_API_KEY: klucz BytePlus ModelArk, bez spacji i cudzyslowow (klucza nie wypisujemy)."
            + tail, code=code or "AuthenticationError", status=status, fatal=True)
    if code == "ModelNotOpen" or low.startswith("operationdenied.servicenotopen"):
        return SeedreamError(
            f"Model {model} nie jest aktywowany na tym koncie BytePlus (ModelNotOpen, HTTP {status}). "
            "Wlacz model w konsoli ModelArk (Activation Management) i ponow; nic nie zostalo "
            "wygenerowane ani rozliczone." + tail, code=code, status=status, fatal=True)
    if "overdue" in low or code in ("AccountOverdueError", "QuotaExceeded", "InvalidAccountStatus"):
        return SeedreamError(
            f"Konto BytePlus ma zalegla platnosc albo wyczerpany limit ({code}, HTTP {status}). "
            "Uzupelnij saldo w konsoli BytePlus; dalsze zadania wstrzymane." + tail,
            code=code, status=status, fatal=True)
    if status == 403:
        return SeedreamError(f"Dostep zabroniony (HTTP 403{', ' + code if code else ''}): klucz nie ma "
                             "uprawnien do tego modelu lub regionu." + tail,
                             code=code, status=status, fatal=True)
    if "sensitivecontent" in low:
        return SeedreamError(
            f"Filtr tresci odrzucil zadanie ({code}, HTTP {status}); zadanie nie jest rozliczane. "
            "Zmien opis albo obraz wejsciowy i ponow dla tego id." + tail, code=code, status=status)
    if status == 429:
        return SeedreamError(
            f"Przekroczony limit zapytan (HTTP 429{', ' + code if code else ''}) mimo ponowien z "
            "opoznieniem. Odczekaj chwile i uruchom polecenie ponownie (gotowe obrazy zostana "
            "pominiete)." + tail, code=code, status=status)
    if status is not None and status >= 500:
        return SeedreamError(
            f"Blad po stronie dostawcy (HTTP {status}{', ' + code if code else ''}) mimo ponowien. "
            "Uruchom polecenie ponownie pozniej." + tail, code=code, status=status)
    if exc.ambiguous:
        return SeedreamError(
            f"Blad sieci po wyslaniu zadania ({exc}). Stan zadania nieznany: obraz mogl zostac "
            "wygenerowany i rozliczony; sprawdz konsole BytePlus przed ponowieniem.",
            code="siec", status=None, billed=True)
    if status is None:
        return SeedreamError(f"Blad sieci: {exc}", code="siec")
    return SeedreamError(f"Zadanie odrzucone (HTTP {status}{', ' + code if code else ''})." + tail,
                         code=code, status=status)


def parse_response(payload):
    """Odpowiedz JSON (dict) -> (bytes_jpeg, usage_dict). SeedreamError, gdy brak obrazu, blad
    pojedynczego obrazu albo uszkodzony base64 / to nie JPEG. Obraz uszkodzony = billed=True (API
    zwrocilo wynik, wiec mogl byc rozliczony); nie ponawiamy automatycznie."""
    if not isinstance(payload, dict):
        raise SeedreamError("Odpowiedz API nie jest obiektem JSON.", code="odpowiedz")
    usage = payload.get("usage") if isinstance(payload.get("usage"), dict) else {}
    err = payload.get("error")
    if isinstance(err, dict) and err.get("code"):
        raise SeedreamError(f"API zwrocilo blad {err.get('code')}: {str(err.get('message', ''))[:240]}",
                            code=str(err.get("code")))
    data = payload.get("data")
    if not isinstance(data, list) or not data or not isinstance(data[0], dict):
        raise SeedreamError("Odpowiedz API bez data[0]: brak obrazu.", code="odpowiedz")
    item = data[0]
    ierr = item.get("error")
    if isinstance(ierr, dict) and ierr.get("code"):
        raise SeedreamError(f"Obraz nie zostal wygenerowany ({ierr.get('code')}: "
                            f"{str(ierr.get('message', ''))[:240]}); zadanie nie jest rozliczane.",
                            code=str(ierr.get("code")))
    b64 = item.get("b64_json")
    if not isinstance(b64, str) or not b64:
        raise SeedreamError("Odpowiedz API bez pola b64_json (skrypt nie pobiera adresow URL: host "
                            "z adresami bywa blokowany).", code="odpowiedz")
    try:
        raw = base64.b64decode(b64, validate=True)
    except (binascii.Error, ValueError):
        raise SeedreamError("Uszkodzony base64 w odpowiedzi API (b64_json); obraz nie zostal zapisany. "
                            "Zadanie mogl zostac rozliczone: ponow tylko to id z --force.",
                            code="base64", billed=True) from None
    if not raw:
        raise SeedreamError("Pusty obraz w odpowiedzi API (0 bajtow); nie zapisano.", code="pusty",
                            billed=True)
    if not is_jpeg(raw):
        kind = "PNG" if raw[:4] == b"\x89PNG" else "nieznany format"
        raise SeedreamError(
            f"Odpowiedz API zawiera {kind}, a nie JPEG (brak sygnatury FF D8 FF); nie zapisano jako "
            ".jpg. Zadanie mogl zostac rozliczone: ponow tylko to id z --force.",
            code="format", billed=True)
    return raw, usage


class SeedreamClient:
    def __init__(self, base_url, api_key, *, model, timeout=180.0, retries=4, backoff_base=1.0,
                 sleep=time.sleep, on_retry=None):
        self.base_url = sc.validate_base_url(base_url, "ARK_BASE_URL")
        self.model = model
        self._api_key = (api_key or "").strip()
        self._kw = dict(timeout=timeout, retries=retries, backoff_base=backoff_base,
                        sleep=sleep, on_retry=on_retry)

    def generate(self, body):
        """POST /images/generations. 429 i 5xx sa ponawiane z opoznieniem; bledy sieci PO wyslaniu
        nie sa ponawiane (zadanie platne, stan nieznany). Zwraca (bytes_jpeg, usage, nr_prob)."""
        headers = {"Authorization": f"Bearer {self._api_key}", "Accept": "application/json"}
        try:
            resp = sc.http_request("POST", self.base_url + IMAGES_PATH, headers=headers, json_body=body,
                                   secrets=(self._api_key,), retry_ambiguous=False, **self._kw)
        except sc.ApiError as exc:
            raise explain_api_error(exc, self.model) from None
        try:
            payload = resp.json()
        except ValueError:
            raise SeedreamError("Odpowiedz API nie jest poprawnym JSON.", code="odpowiedz",
                                billed=True) from None
        raw, usage = parse_response(payload)
        return raw, usage
