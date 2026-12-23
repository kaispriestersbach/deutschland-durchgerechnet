#!/usr/bin/env python3
"""Wiederholt den längeren synthetischen Test. Nur im Projektstamm starten."""
import json
import math
import sys
from pathlib import Path
from statistics import NormalDist

sys.path.insert(0, str(Path.cwd()))
from pilot.pruefungen.lohn2015.ruecktest.simulation.vergleich import praezision

# Gedankliche Ergänzung zur Simulation. Die Verteilungen sind hier vollständig bekannt.
# Standardabweichung des gewichteten Mittels bei unabhängigen regionalen und einem
# gemeinsamen Normalfehler. Derselbe gemeinsame Fehler addiert sich mit Gewicht eins.
gewichte = [24, 30, 36] * 8
sigma_region = 40 * math.sqrt(sum(w*w for w in gewichte)) / sum(gewichte)
z = NormalDist().inv_cdf(0.9875)
out = []
for g in (0, 12):
    sd = math.hypot(sigma_region, g)
    out.append(dict(gemeinsame_streuung_euro=g,
                    standardfehler_im_kunstmodell_euro=sd,
                    halbbreite_normal_bekannte_varianz_euro=z*sd,
                    simulation=praezision(2015, 24, ziehungen=9999, gemeinsam=100*g)))
print(json.dumps(out, indent=2, sort_keys=True, ensure_ascii=False, allow_nan=False))
