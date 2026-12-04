#!/usr/bin/env python3
"""Patch 4507 illustration script: what the 90-degree rotator does, and how the two photons' spins and polarizations relate
(standard quantum mechanics; near-collinear photons, as at 4506).
(1) A rotator by angle t shifts the left-handed circular part in phase relative to the right-handed one by 2t: a 90-degree
    rotator is a half-cycle (180-degree) shift between the two circular parts, which flips the sign between the RL and LR terms.
(2) In both pair states, psi- and phi+, the two photons' spins along the beam are opposite on every run (one right, one left).
(3) Linear polarizations at matched angles: psi- leaves the partner at right angles (orthogonal), phi+ leaves it parallel."""
import numpy as np
H, V = np.array([1, 0], complex), np.array([0, 1], complex)
Rc, Lc = (H + 1j * V) / np.sqrt(2), (H - 1j * V) / np.sqrt(2)
I2 = np.eye(2)
def rot(t):
    c, s = np.cos(np.radians(t)), np.sin(np.radians(t)); return np.array([[c, -s], [s, c]], complex)
ok = True
print("ROTATOR AND SPINS (Patch 4507)")
print("(1) rotator in the circular basis (phase of L relative to R after the plate):")
for t in (22.5, 45, 90):
    M = rot(t); aR = np.vdot(Rc, M @ Rc); aL = np.vdot(Lc, M @ Lc)
    mix = abs(np.vdot(Lc, M @ Rc)) + abs(np.vdot(Rc, M @ Lc))
    d = (np.degrees(np.angle(aL / aR)) + 360) % 360
    ok &= mix < 1e-12 and abs(d - (2 * t) % 360) < 1e-9
    print("    rotate %5.1f deg: R and L kept separate (mixing %.0e); L shifted in phase relative to R by %5.1f deg" % (t, mix, d))
psim = (np.kron(H, V) - np.kron(V, H)) / np.sqrt(2)
phip = (np.kron(H, H) + np.kron(V, V)) / np.sqrt(2)
print("(2) probability of each spin pairing (Alice, Bob) along the beam:")
for name, psi in (("psi-", psim), ("phi+", phip)):
    p = {a + b: abs(np.vdot(np.kron(x, y), psi)) ** 2 for a, x in (("R", Rc), ("L", Lc)) for b, y in (("R", Rc), ("L", Lc))}
    ok &= abs(p["RR"]) < 1e-12 and abs(p["LL"]) < 1e-12
    print("    %s: RR %.2f  RL %.2f  LR %.2f  LL %.2f" % (name, p["RR"], p["RL"], p["LR"], p["LL"]))
print("(3) Bob's photon after Alice passes at angle a (its linear angle):")
for name, psi in (("psi-", psim), ("phi+", phip)):
    for a in (0, 30, 45):
        va = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))], complex)
        b = np.kron(va.conj(), I2) @ psi; b /= np.linalg.norm(b); b *= np.exp(-1j * np.angle(b[np.argmax(abs(b))]))
        ang = np.degrees(np.arctan2(np.real(b[1]), np.real(b[0]))) % 180
        want = (a + (90 if name == "psi-" else 0)) % 180
        ok &= min(abs(ang - want), 180 - abs(ang - want)) < 1e-6
        print("    %s, Alice passes at %2d deg: Bob's photon linear at %5.1f deg" % (name, a, ang))
print("PASS" if ok else "FAIL", "- 90-deg rotator = half-cycle shift between circular parts; spins opposite in both states; psi- orthogonal, phi+ parallel")
raise SystemExit(0 if ok else 1)
