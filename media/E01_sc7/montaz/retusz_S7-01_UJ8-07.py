#!/usr/bin/env python3
"""S7-01 (v10, 0 USD): UJ8-07 (34,9-39,9 s) wraca do UJ8-07_lokalny_v1 (retusz ECHO-342: bez mebla przy drzwiach; kanon P13=A - przy drzwiach NIE MA biurka).
Wycofany UJ8-07_lokalny_v2 (wklejone biurko). Skrypt nie tworzy wideo (klip lokalny_v1 istnieje od v7); mapowanie w mapowanie_klipow_lokalnych_v10.json,
a ten skrypt zapisuje tylko podglad przed (lokalny_v2 z v9) / po (lokalny_v1). Uzycie: python3 -I media/E01_sc7/montaz/retusz_S7-01_UJ8-07.py"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import retusz_v10_lib as L
W = 'media/E01_sc7/wideo/'
a = L.read(W + 'UJ8-07_lokalny_v2.mp4'); b = L.read(W + 'UJ8-07_lokalny_v1.mp4')
L.prepost('S7-01', a, b, [0, 60, 119], 'UJ8-07')
