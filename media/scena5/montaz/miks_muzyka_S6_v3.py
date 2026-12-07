#!/usr/bin/env python3
"""Muzyka sceny 6 v3 (ECHO-185): jak v2 (poziomy wzorca sceny 5: -18,84 / -23,19 / -18,73 dB), ale rampa wejscia 0,5 s
zaczyna sie na faktycznym poczatku dzwieku w pliku muzyki (zmierzone RMS 1 ms: -60 dBFS przy 0,867 s, -40 dBFS przy 0,881 s),
a nie od 0 s sceny (wczesniej 0,5 s fade-in nakladal sie na cisze w pliku). Rampa: 0,87 -> 1,37 s sceny.
Nakladka na media/muzyka/E01/podglad/miks_muzyka_pod_scene.py (podmienia obwiednia(); --fade-in 1.37 ustawia tylko
poczatek okna pomiaru 'przed_pierwsza'). Uruchamiac z katalogu repozytorium."""
import sys
import numpy as np
sys.path.insert(0, 'media/muzyka/E01/podglad')
import miks_muzyka_pod_scene as M
START_DZWIEKU = 0.87; RAMPA_WEJSCIA = 0.5
_ob = M.obwiednia

def obwiednia(n, sr, pierwsza, ostatnia, pelna_db, rampa, fade_in, fade_out, przed_db=-6.0, srodek_db=-10.5, po_db=-6.0):
    g = _ob(n, sr, pierwsza, ostatnia, pelna_db, rampa, 1e-9, fade_out, przed_db, srodek_db, po_db)  # bez fade-in od 0 s
    t = np.arange(n) / sr
    return g * np.clip((t - START_DZWIEKU) / RAMPA_WEJSCIA, 0, 1)

M.obwiednia = obwiednia
if __name__ == '__main__':
    M.main()
