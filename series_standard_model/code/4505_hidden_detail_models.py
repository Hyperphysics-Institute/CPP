#!/usr/bin/env python3
"""Patch 4505 illustration script: can 'fine detail decides' reproduce the photon statistics? (standard physics, not a test of CPP)
(A) Single photon at angle theta to the pass axis, hidden detail lam uniform in [0,1), rule: pass iff lam < cos^2(theta).
    Deterministic, local, and gives Malus's law exactly.
(B) Entangled pair, both photons carrying the same hidden polarization angle phi (set at the source, uniform), each photon
    passing its polarizer iff its own angle is within 45 deg of the pass axis (the 'nearest axis' rule), Bob's photon at phi+90.
    This local model gets the matched-angle results right but its CHSH S reaches only 2, against the measured 2.73 and quantum 2.83.
(C) Any local rule: |S| <= 2 (Bell). Checked here by brute force over all deterministic outcome tables for the four settings."""
import numpy as np, itertools
rng = np.random.default_rng(4505)
N = 400000
ok = True
print("HIDDEN-DETAIL MODELS (Patch 4505)")
print("(A) single photon, pass iff lam < cos^2(theta):")
lam = rng.random(N)
for th in (0, 30, 45, 60, 90):
    f = np.mean(lam < np.cos(np.radians(th)) ** 2)
    ok &= abs(f - np.cos(np.radians(th)) ** 2) < 0.005
    print("    theta %2d deg: pass fraction %.4f   cos^2 %.4f" % (th, f, np.cos(np.radians(th)) ** 2))
def passes(pol, axis):
    d = (pol - axis) % 180.0; d = np.minimum(d, 180.0 - d); return d < 45.0
phi = rng.random(N) * 180.0
def E_local(a, b):
    A = np.where(passes(phi, a), 1, -1); B = np.where(passes(phi + 90.0, b), 1, -1); return np.mean(A * B)
def E_qm(a, b): return -np.cos(2 * np.radians(a - b))
a1, a2, b1, b2 = 0.0, 45.0, 22.5, 67.5
print("(B) entangled pair, shared hidden angle, nearest-axis rule:")
for (a, b) in ((0, 0), (0, 22.5), (0, 45), (0, 67.5), (0, 90)):
    print("    polarizers %4.1f / %4.1f deg: E local %+.3f   E quantum %+.3f" % (a, b, E_local(a, b), E_qm(a, b)))
S_loc = E_local(a1, b1) - E_local(a1, b2) + E_local(a2, b1) + E_local(a2, b2)
S_qm = E_qm(a1, b1) - E_qm(a1, b2) + E_qm(a2, b1) + E_qm(a2, b2)
print("    CHSH |S|: local model %.3f   quantum %.3f   measured (Weihs 1998) 2.73" % (abs(S_loc), abs(S_qm)))
best = max(abs(A1 * B1 - A1 * B2 + A2 * B1 + A2 * B2) for A1, A2, B1, B2 in itertools.product((1, -1), repeat=4))
print("(C) largest |S| over all 16 deterministic local outcome tables: %d" % best)
ok &= best == 2 and abs(S_loc) <= 2.01 and abs(abs(S_qm) - 2 * np.sqrt(2)) < 1e-9
print("PASS" if ok else "FAIL", "- fine detail can give Malus's law for one photon; for entangled pairs, local fine detail alone stops at S = 2")
raise SystemExit(0 if ok else 1)
