#!/usr/bin/env python3
"""Nakladka na miks_muzyka_pod_scene.py dla scen, w ktorych dialog jest krotszy niz okno 3 s pomiaru S-LUFS
(scena 1: jedyna kwestia = szept 33,70-34,86 s, 1,16 s). Skrypt glowny bez zmian; podmieniona tylko funkcja
pomiarowa mediana_S: gdy w oknie nie miesci sie zadne pelne okno 3 s, bierze okna 3 s, ktorych SRODEK lezy w oknie
(wynik orientacyjny - okno 3 s obejmuje tez rampy i poziomy obok). Wiazacy pomiar poziomu = wzmocnienie odczytane
regresja z gotowego pliku (pole wzmocnienie_odczytane_wzgledem_pelnej_dB), liczone dokladnie w oknie kwestii.
Argumenty jak w miks_muzyka_pod_scene.py.
"""
import importlib.util, os, sys
import numpy as np

sciezka = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'miks_muzyka_pod_scene.py')
spec = importlib.util.spec_from_file_location('miks_muzyka_pod_scene', sciezka)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
_oryginal = mod.mediana_S


def mediana_S(seria, od, do):
    med, ile = _oryginal(seria, od, do)
    if ile:
        return med, ile
    v = [s for t, s in seria if od - 1e-6 <= t - 1.5 <= do + 1e-6]
    return (round(float(np.median(v)), 1), -len(v)) if v else (None, 0)   # ujemna liczba okien = okna srodkowe


mod.mediana_S = mediana_S
if __name__ == '__main__':
    mod.main()
