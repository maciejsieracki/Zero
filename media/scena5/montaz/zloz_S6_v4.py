#!/usr/bin/env python3
"""Scena 6 v4 (ZERO-E01-S6-WIDEO-007 runda 4; ECHO-188 "Obniz dzwiek klawiatury jeszcze o polowe"). Koszt 0.
Jak v3 (zloz_S6_v3.py), ale klawiatura -6 dB wzgledem v3 (-12 dB wzgledem v2):
 - osobne efekty klawiatury ('Marta pisze na klawiaturze (notatka)', 'klawisze - powrot do pracy'): cel -53 -> -59 LUFS;
 - tlo sali (A.bed(), plik S2_tlo_biuro_bez_buczenia: wg STT same klawiatury, nie da sie ich oddzielic) -6 dB wzgledem v3.
Dialog, radio, efekty zdarzen, napis bez zmian. Obraz: strumien wideo skopiowany bez przekodowania z SCENA6_v3_bez_muzyki.mp4.
Uruchamiac z katalogu repozytorium: python3 media/scena5/montaz/zloz_S6_v4.py"""
import json, sys
sys.path.insert(0, 'media/scena5/montaz')
import zloz_S6_v3 as V3
V2 = V3.V2; A = V3.A; V1 = V3.V1
V3.TLO_DB = -12.0   # wzgledem v2 (v3: -6)
WIDEO_V3 = 'media/scena5/montaz/SCENA6_v3_bez_muzyki.mp4'
OUTV = 'media/scena5/montaz/SCENA6_v4_bez_muzyki.mp4'
OUTJ = 'media/scena5/montaz/S6_os_v4.json'

def main():
    A.EF[:] = V3.ef_klawisze(A.EF); A.EF_V2[:] = V3.ef_klawisze(A.EF_V2)
    A.Z.build = V3.build_tlo
    a, tl = V2.dzwiek()
    V1.run(['ffmpeg', '-v', 'error', '-y', '-i', WIDEO_V3, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k',
            '-ar', '48000', '-t', str(V2.TOTAL), '-movflags', '+faststart', OUTV])
    j = json.load(open('media/scena5/montaz/S6_os_v3.json'))
    j.update(opis='Scena 6 v4: os montazu, ZERO-E01-S6-WIDEO-007 runda 4 (ECHO-188); obraz = v3 (kopia strumienia)',
             zmiany_wzgledem_v2=dict(tlo_sali_dB=V3.TLO_DB, klawisze_dB=V3.TLO_DB, klawisze=list(V3.KLAWISZE),
                                     uwaga='klawiatura wpleciona w petle tla -> cale tlo -6 dB wzgledem v3'),
             zdarzenia=sorted(tl, key=lambda e: e['start_s']))
    json.dump(j, open(OUTJ, 'w'), ensure_ascii=False, indent=1)
    print('OK', OUTV)

if __name__ == '__main__':
    main()
