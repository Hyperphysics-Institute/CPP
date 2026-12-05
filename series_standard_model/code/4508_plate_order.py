#!/usr/bin/env python3
"""Patch 4508 illustration script: the 90-degree rotator in Bob's arm, before or after Alice measures (standard quantum mechanics).
Pair psi- = (HV - VH)/sqrt2. Shows: (1) Alice's own pass rate at several angles, with and without the plate: unchanged;
(2) Bob's photon after Alice passes at angle a, in the two time orders: plate first (pair changed, then Alice measures),
or Alice first (Bob's photon oriented at a+90, then turned by the plate): both leave Bob's photon at a, parallel;
(the two orders give the same joint results, since the plate and Alice's measurement act on different photons)."""
import numpy as np
H, V = np.array([1, 0], complex), np.array([0, 1], complex)
I2 = np.eye(2)
def rot(t):
    c, s = np.cos(np.radians(t)), np.sin(np.radians(t)); return np.array([[c, -s], [s, c]], complex)
def vec(a): return np.array([np.cos(np.radians(a)), np.sin(np.radians(a))], complex)
def angle(b):
    b = b / np.linalg.norm(b); b = b * np.exp(-1j * np.angle(b[np.argmax(abs(b))])); return np.degrees(np.arctan2(np.real(b[1]), np.real(b[0]))) % 180
psi = (np.kron(H, V) - np.kron(V, H)) / np.sqrt(2)
plate = np.kron(I2, rot(90))
ok = True
print("PLATE AND ORDER (Patch 4508)")
print("(1) Alice's own pass rate:")
for a in (0, 30, 45):
    P = np.kron(np.outer(vec(a), vec(a).conj()), I2)
    p0 = np.real(psi.conj() @ P @ psi); p1 = np.real((plate @ psi).conj() @ P @ (plate @ psi))
    ok &= abs(p0 - 0.5) < 1e-12 and abs(p1 - 0.5) < 1e-12
    print("    at %2d deg: without plate %.3f   with plate %.3f" % (a, p0, p1))
print("(2) Bob's photon after Alice passes at angle a:")
for a in (0, 30, 45):
    first = angle(np.kron(vec(a).conj(), I2) @ (plate @ psi))            # plate first, then Alice measures
    after = angle(rot(90) @ (np.kron(vec(a).conj(), I2) @ psi))          # Alice first, then the plate turns Bob's photon
    d = lambda x: min(abs(x - a % 180), 180 - abs(x - a % 180))
    ok &= d(first) < 1e-6 and d(after) < 1e-6
    first, after = (first + 1e-9) % 180, (after + 1e-9) % 180
    print("    a = %2d deg: plate first -> Bob at %5.1f deg   Alice first -> Bob at %5.1f deg" % (a, first, after))
print("PASS" if ok else "FAIL", "- the plate leaves Alice's own rates unchanged; in either order Bob's photon ends parallel to Alice's result")
raise SystemExit(0 if ok else 1)
