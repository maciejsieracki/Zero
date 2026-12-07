#!/usr/bin/env python3
"""ZERO-E01-MONTAZ-012 v3 (ECHO-197, ECHO-199, ECHO-200; poprawka po ocenie v2): jak v2, ale klatki ustawione wg PTS zrodla.
Luki w znacznikach czasu zrodla (sc. 3 v2: klatka pts 15,065 s wyswietlana 2 klatki) -> fps=24 powtarza klatke jak odtwarzacz.
Wersja v2: E01 ADAM w dwoch czesciach, podzial po wstawce T-10.
Pelna jakosc: obraz CRF 8 preset slow (SPS/PPS scen niezgodne -> stream copy niemozliwy), audio AAC 256 kb/s 48 kHz, bez limitera.

Kazda scena: kazda klatka obrazu dokladnie raz (setpts=N/24/TB, bez fps-dup/drop), audio przeliczone na 48 kHz,
wyrownane do czasu pierwszej klatki obrazu (start_time wideo - start_time audio w pliku zrodlowym,
czyli synchronizacja jak w zrodle) i przyciete / dopelnione cisza do dokladnie klatki*2000 probek
(dlugosc obrazu). Proste ciecie, bez przerw. Pliki zrodlowe tylko czytane.
Uzycie: python3 zloz_czesci_v1.py   (z katalogu glownego repo)
"""
import json, subprocess, sys, os

FPS = 24
SR = 48000
SPF = SR // FPS  # 2000 probek na klatke
CRF = "8"  # wideo: test sc. 6 -> SSIM 0,99903 (CRF 12: 0,99785)
# sceny, ktore przy CRF 8 mialy SSIM < 0,999 (sc. 2: 0,99874; sc. 3: 0,99846) -> strefa x264 crf=5 (test: 0,99927 / 0,99912)
CRF_SCENY = {"2": "5", "3": "5"}
A_KBPS = "256k"  # audio AAC
F = "media/E01_ADAM_sceny_finalne/"
P = "media/muzyka/E01/podglad/"
OUT = "media/E01_ADAM_odcinki/"

CZESC1 = [
    ("0", "Czolowka", F + "E01_SCENA00_ADAM_Czolowka.mp4"),
    ("1", "Oslo, BSL-4", F + "E01_SCENA01_ADAM_Oslo_BSL4_v2.mp4"),
    ("2", "Nowy Swiat, Michal i Karolina", F + "E01_SCENA02_ADAM_Nowy_Swiat_Michal_i_Karolina_v2.mp4"),
    ("3", "Centrum PSE, Normalna sroda", F + "E01_SCENA03_ADAM_Centrum_PSE_Normalna_sroda_v2.mp4"),
    ("T-10", "wstawka T-10, serwis TV", F + "E01_WSTAWKA_T10_ADAM_serwis_TV_v8.mp4"),
]
CZESC2 = [
    ("4", "Szpital, Aga", F + "E01_SCENA04_ADAM_Szpital_Aga_v2.mp4"),
    ("5", "UW, Vera i Dabrowski", P + "E01_SCENA05_z_muzyka_podglad_v8.mp4"),
    ("6", "PSE popoludnie, Marta i Karolina", F + "E01_SCENA06_ADAM_PSE_Marta_i_Karolina_v5.mp4"),
]


def luki_pts(path):
    """liczba klatek wg PTS (pierwsza..ostatnia + 1) i lista luk [indeks, pts_s, ile_klatek]"""
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "packet=pts,duration",
                          "-show_entries", "stream=time_base", "-of", "json", path], capture_output=True, text=True, check=True).stdout
    j = json.loads(out)
    tb = j["streams"][0]["time_base"].split("/"); tb = int(tb[0]) / int(tb[1])
    pts = sorted(int(p["pts"]) for p in j["packets"]); d = round(1 / FPS / tb)
    luki = [[i, round(pts[i] * tb, 4), round((pts[i + 1] - pts[i]) / d)] for i in range(len(pts) - 1)
            if round((pts[i + 1] - pts[i]) / d) != 1]
    return round((pts[-1] - pts[0]) / d) + 1, luki


def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-show_entries",
                          "stream=codec_type,width,height,r_frame_rate,pix_fmt,sample_rate,channels,start_time,nb_read_packets",
                          "-of", "json", path], capture_output=True, text=True, check=True).stdout
    st = json.loads(out)["streams"]
    v = next(s for s in st if s["codec_type"] == "video")
    a = next(s for s in st if s["codec_type"] == "audio")
    # liczba probek audio po zdekodowaniu (natywna czestotliwosc)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-map", "0:a:0", "-ac", "1", "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    return {
        "klatki": int(v["nb_read_packets"]), "szer": v["width"], "wys": v["height"],
        "fps": v["r_frame_rate"], "pix_fmt": v["pix_fmt"],
        "audio_Hz": int(a["sample_rate"]), "audio_kanaly": a["channels"],
        "audio_probki_natywne": len(raw) // 2,
        "v_start_s": float(v.get("start_time", 0)), "a_start_s": float(a.get("start_time", 0)),
    }


def zloz(sceny, wyj):
    info, wej, filtr, start, strefy = [], [], [], 0, []
    for i, (nr, tresc, path) in enumerate(sceny):
        p = probe(path)
        assert (p["szer"], p["wys"], p["fps"], p["pix_fmt"]) == (854, 480, "24/1", "yuv420p"), (path, p)
        kl_pts, luki = luki_pts(path)
        p["klatki_pakiety"], p["klatki"], p["luki_pts"] = p["klatki"], kl_pts, luki
        n = p["klatki"] * SPF
        przes = max(0.0, p["v_start_s"] - p["a_start_s"])  # audio przed pierwsza klatka obrazu
        wej += ["-i", path]
        if luki:  # klatki wg PTS zrodla, luka wypelniona powtorzeniem poprzedniej klatki
            filtr.append(f"[{i}:v:0]setpts=PTS-STARTPTS,fps={FPS}:round=near,trim=end_frame={kl_pts},setpts=N/{FPS}/TB,format=yuv420p[v{i}]")
        else:
            filtr.append(f"[{i}:v:0]setpts=N/{FPS}/TB,format=yuv420p[v{i}]")
        filtr.append(f"[{i}:a:0]aformat=channel_layouts=stereo,aresample={SR},"
                     f"atrim=start={przes:.6f},asetpts=PTS-STARTPTS,"
                     f"atrim=end_sample={n},apad=whole_len={n},asetpts=PTS-STARTPTS[a{i}]")
        dl_a_48 = p["audio_probki_natywne"] / p["audio_Hz"] - przes
        info.append({"nr": nr, "tresc": tresc, "plik": path, **p,
                     "audio_przesuniecie_glowy_s": round(przes, 6),
                     "dlugosc_obrazu_s": round(p["klatki"] / FPS, 6),
                     "audio_ponad_obraz_s": round(dl_a_48 - p["klatki"] / FPS, 6),
                     "start_klatka": start, "start_s": round(start / FPS, 6)})
        if nr in CRF_SCENY:
            strefy.append(f"{start},{start + p['klatki'] - 1},crf={CRF_SCENY[nr]}")
        start += p["klatki"]
    k = len(sceny)
    filtr.append("".join(f"[v{i}][a{i}]" for i in range(k)) + f"concat=n={k}:v=1:a=1[v][a]")
    # ECHO-200: pelna jakosc; jeden przebieg CRF (bez limitu rozmiaru, limit repo 90 MB)
    cmd = ["ffmpeg", "-y", "-v", "error", *wej, "-filter_complex", ";".join(filtr),
           "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "slow", "-crf", CRF, *(["-x264-params", "zones=" + "/".join(strefy)] if strefy else []), "-profile:v", "high",
           "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "aac", "-b:a", A_KBPS, "-ar", str(SR), "-ac", "2",
           "-movflags", "+faststart", wyj]
    subprocess.run(cmd, check=True)
    for x in info:
        x["crf"] = CRF_SCENY.get(x["nr"], CRF)
    return info, start


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    wynik = {}
    czesci = sys.argv[2].split(",") if len(sys.argv) > 2 else ["czesc1", "czesc2"]
    for nazwa, sceny in (("czesc1", CZESC1), ("czesc2", CZESC2)):
        if nazwa not in czesci:
            continue
        wyj = OUT + f"E01_ADAM_{nazwa}_v3.mp4"
        info, kl = zloz(sceny, wyj)
        wynik[nazwa] = {"plik": wyj, "klatki_suma_scen": kl, "dlugosc_suma_scen_s": round(kl / FPS, 6), "sceny": info}
        print(nazwa, kl, kl / FPS, "MB", round(os.path.getsize(wyj) / 1e6, 2))
    json.dump(wynik, open(sys.argv[1] if len(sys.argv) > 1 else "/dev/stdout", "w"), ensure_ascii=False, indent=1)
