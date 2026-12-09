# -*- coding: utf-8 -*-
"""Buduje paczke referencji do briefu grafiki E01 sc. 7-8.

Uruchomienie z katalogu glownego repozytorium:
    python3 media/grafika_brief/zbuduj_paczke.py
Wynik: media/grafika_brief/E01_sc7_sc8_referencje.zip
Wymaga ffmpeg. Klatki STYL wybrane po obejrzeniu (bez napisow, przejsc, czarnych klatek, rozmycia).
"""
import os, re, shutil, subprocess, tempfile, zipfile

BRIEF = "docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc7_sc8.md"
OUT = "media/grafika_brief/E01_sc7_sc8_referencje.zip"
SC5 = "media/E01_ADAM_sceny_finalne/E01_SCENA05_ADAM_UW_Vera_i_Dabrowski_v7.mp4"   # ECHO-184: scena 5 zaakceptowana (v7)
SC6 = "media/E01_ADAM_sceny_finalne/E01_SCENA06_ADAM_PSE_Marta_i_Karolina_v5.mp4"  # v4 zaakceptowana (ECHO-193/196), v5 = ten sam obraz, miks mowy ECHO-199

STYL = [  # (plik, czas [s], opis EN)
    (SC5, 10.5, "scene 5 (Warsaw, about 40 years ago): Vera at 24 (blond, backpack, map) and a student in a sunny university corridor; medium two-shot"),
    (SC5, 40.0, "scene 5: Vera (24) and Dabrowski (30) at his office door; wide shot, door geometry, warm daylight"),
    (SC5, 50.0, "scene 5: Dabrowski (30) medium shot in his office with a blackboard and bookshelves, mouth closed"),
    (SC5, 76.0, "scene 5: Dabrowski (30) close-up; drawing style of a close-up (not his face or age for scene 7)"),
    (SC5, 84.0, "scene 5: wide shot of the office, Vera standing, Dabrowski seated at the desk; blackboard, warm light"),
    (SC5, 100.0, "scene 5: wide shot of the office, Vera and Dabrowski at the desk"),
    (SC6, 1.5, "scene 6 (present-day dispatch room, afternoon): wide shot of the full room, ONE wall screen with the green map of Poland, windows"),
    (SC6, 6.0, "scene 6: Marta (38) at her desk with headset, medium shot; desk layout, full room behind"),
    (SC6, 12.0, "scene 6: Marta (38) closer medium shot at her desk"),
    (SC6, 40.0, "scene 6: Marta (38) on the phone at her desk, phone at the ear far from the camera, mouth visible"),
    (SC6, 57.0, "scene 6: Marta (38) medium close shot, calm face, room and map behind"),
    (SC6, 69.0, "scene 6: Marta (38) seated at her desk, wider shot, chair and desk continuity"),
]
EXTRA_REFS = [  # wymienione w kartach postaci briefu (sek. 3), nie tylko w blokach
    "media/referencje/postacie/VERA_P2_35_profil_prawo.jpg",
    "media/referencje/postacie/DABROWSKI_P2_41_profil_lewo.jpg",
    "media/referencje/postacie/MARTA_38_profil_prawo.jpg",
    "media/referencje/postacie/DYZURNA_30_sylwetka.jpg",
    "media/referencje/postacie/AGA_dzis34_glowny.jpg",
]
M10_ORIG = "M10_KUCHNIA_VERA_MAREK_glowny.jpg"  # r7: tylko źródło M10_mirrored.png (paczka 01 §0.6), nigdy załącznik
SZAFA_SRC, SZAFA_T, SZAFA_OUT = "media/scena2/wideo/S2-H.mp4", 3.5, "media/scena2/wideo/S2-H_klatka_3.5s.png"

OPIS = {
    "M09_UW_LABORATORIUM_TABLICA_glowny.jpg": "university laboratory with the green blackboard (scene 7, lab); base for block B1",
    "M10_KUCHNIA_VERA_MAREK_glowny.jpg": "family kitchen (scene 7), ORIGINAL, not mirrored (stove at the frame-right): only the source for M10_mirrored.png (INSTRUKCJA_DLA_CZATU.md step 4 item 3 = fix package 01 section 0.6); never attach this original",
    "M02_PSE_SALA_PL_popoludnie_v6.jpg": "full dispatch room, afternoon (scene 8); scene 8 room base together with REF_sala_pelna_FINAL_do_akceptacji.jpg (ECHO-225); room exactly as in scenes 3 and 6, no wall telephone (ECHO-224)",
    "REF_sala_pelna_FINAL_do_akceptacji.jpg": "full dispatch room board, accepted as the scene 8 room base (ECHO-225)",
    "UJ7-01_start_v5.jpg": "accepted scene 6 frame: empty desk directly to Marta's LEFT with the desk telephone (ECHO-224)",
    "M02_PSE_SALA_PL_glowny_v6.jpg": "dispatch room main view; shows the grey two-door cabinet (UJ9-16)",
    "M02_PSE_SALA_PL_widok_S_v5.jpg": "dispatch room back wall (duty officer background, UJ9-02); do not show the glass doors",
    "S6-stanowisko_ref_v6.jpg": "Marta's desk, canon from scene 6",
    "UJ7-11_start_v5.jpg": "accepted scene 6 frame; canon of the room background",
    "S2-H_klatka_3.5s.png": "frame from scene 3: the same grey two-door cabinet, closed (UJ9-16)",
}

def run(cmd):
    subprocess.run(cmd, check=True)

def main():
    brief = open(BRIEF, encoding="utf-8").read()
    tmp = tempfile.mkdtemp()
    files = {}  # sciezka w zipie -> opis
    os.makedirs(os.path.join(tmp, "STYL"))
    for src, t, opis in STYL:
        sc = "05" if "SCENA05" in src else "06"
        name = "STYL/STYL_sc%s_t%05.1fs.png" % (sc, t)
        run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", src, "-frames:v", "1", os.path.join(tmp, name)])
        files[name] = "STYLE REFERENCE: " + opis
    refs = sorted(set(re.findall(r"`(media/[^`]+\.jpg)`", brief)) | set(EXTRA_REFS))
    for r in refs:
        os.makedirs(os.path.join(tmp, os.path.dirname(r)), exist_ok=True)
        shutil.copy(r, os.path.join(tmp, r))
        files[r] = ""
    os.makedirs(os.path.join(tmp, os.path.dirname(SZAFA_OUT)), exist_ok=True)
    run(["ffmpeg", "-v", "error", "-ss", str(SZAFA_T), "-i", SZAFA_SRC, "-frames:v", "1", os.path.join(tmp, SZAFA_OUT)])
    files[SZAFA_OUT] = ""

    # ktore bloki briefu dolaczaja dany plik
    bloki = {}
    bloki_txt = []  # (etykieta, pole Dołącz)
    for m in re.finditer(r"^#### Blok (\S+) — ([^\n]*)\n(.*?)(?=^#### Blok |\Z)", brief, re.S | re.M):
        nr, head, body = m.group(1), m.group(2), m.group(3)
        idm = re.search(r"(UJ\d+-[\d/]+)", head)
        label = "block %s%s" % (nr, " (" + idm.group(1) + ")" if idm else "")
        dol = re.search(r"\| Dołącz[^|]*\| ([^\n]*)", body) or re.search(r"\*\*Dołącz:\*\* ([^\n]*)", body)
        if not dol:
            continue
        bloki_txt.append((label, dol.group(1)))
        for f in files:
            base = os.path.basename(f)
            if base in dol.group(1) or (base == "S2-H_klatka_3.5s.png" and "S2-H.mp4" in dol.group(1)):
                bloki.setdefault(f, []).append(label)
    wklej = brief.split("## 1. WKLEJ NAJPIERW", 1)[1].split("```text", 1)[0]

    lines = ["INDEX - reference package for the E01 scenes 7-8 image brief",
             "(docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc7_sc8.md)", "",
             "Order of use: 1) attach the 12 STYL/ images first as the style reference, in two messages of 6",
             "(first the 6 STYL_sc05_* files, then the 6 STYL_sc06_* files), each with the note 'style reference, wait';",
             "2) paste the 'WKLEJ NAJPIERW' block",
             "with the files marked FIRST MESSAGE; 3) make the blocks ONLY in the order and from the list of",
             "INSTRUKCJA_DLA_CZATU.md step 4 (table A; never the rows of table B), attaching the files listed for each block",
             "(paths below are the same as in the brief). E01_SC07_BAZA_laboratorium.png (block B1) is produced by the chat;",
             "M10_mirrored.png is prepared by the rule of INSTRUKCJA step 4 item 3 (= fix package 01 section 0.6). Neither is",
             "in this package. Block B2 (E01_SC07_BAZA_kuchnia.png) is REPLACED by M10_mirrored.png and is not made.", "",
             "STYL frames are a reference ONLY for the drawing style, light and colour. They are NOT a reference for faces",
             "or age (in them Vera is 24 and Dabrowski is 30); faces and ages come only from the character references",
             "(media/referencje/postacie/). Open mouths and props seen in the STYL frames (e.g. Marta's smartphone at the",
             "ear) are not a pattern to copy.", ""]
    for f in sorted(files):
        base = os.path.basename(f)
        opis = files[f] or OPIS.get(base, "")
        if not opis:
            if "/postacie/" in f:
                opis = "character reference: " + base.rsplit(".", 1)[0]
        uzycie = []
        if base == M10_ORIG:
            lines.append("%s\n    what: %s\n    attach to: NEVER (source for M10_mirrored.png only)" % (f, opis))
            continue
        if f.startswith("STYL/"):
            uzycie.append("FIRST: style reference only (drawing style, light, colour; not faces, age, mouths or props), attach before everything else, message %s of 2" % ("1" if "sc05" in f else "2"))
        if base in wklej:
            uzycie.append("FIRST MESSAGE (WKLEJ NAJPIERW)")
        if f in bloki:
            uzycie.append(", ".join(bloki[f]))
        if not uzycie:
            uzycie.append("optional: named in sections 3-4 of the brief (characters / locations), not tied to one block")
        lines.append("%s\n    what: %s\n    attach to: %s" % (f, opis, "; ".join(uzycie)))
    m10b = [b for b, body in bloki_txt if "M10_mirrored.png" in body]
    lines.append("M10_mirrored.png (NOT in this package: you make it once by INSTRUKCJA_DLA_CZATU.md step 4 item 3 = fix package 01 section 0.6)\n"
                 "    what: M10_mirrored.png = the kitchen base of scene 7: the original M10 image flipped horizontally ONCE, no other change; stove and refrigerator\n"
                 "          at the frame-LEFT; the attached M10_mirrored image (already mirrored - use as is); replaces block B2\n"
                 "    attach to: FIRST MESSAGE (WKLEJ NAJPIERW); %s" % ", ".join(m10b))
    open(os.path.join(tmp, "INDEKS.txt"), "w", encoding="utf-8").write("\n".join(lines) + "\n")

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        for root, _, fs in os.walk(tmp):
            for fn in sorted(fs):
                p = os.path.join(root, fn)
                z.write(p, os.path.relpath(p, tmp))
    shutil.rmtree(tmp)
    with zipfile.ZipFile(OUT) as z:
        n = len(z.namelist())
    print(OUT, os.path.getsize(OUT), "bajtow,", n, "plikow")

if __name__ == "__main__":
    main()
