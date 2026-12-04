#!/usr/bin/env python3
"""Patch 4506 illustration script: conservation bookkeeping does not fix the pair's correlations (standard quantum mechanics).
Two polarization-entangled states: psi- = (HV - VH)/sqrt2 and phi+ = (HH + VV)/sqrt2, photons travelling in nearly the same
direction (collinear or near-collinear source), so the summed helicity is the pair's spin along the beam.
A 90-degree polarization rotator in Bob's arm (optically active crystal, Jones matrix [[0,-1],[1,0]]) turns psi- into phi+;
it commutes with helicity, so it exchanges no spin with the photon on any run, and no energy.
Prints: (1) summed helicity mean and variance for each state (both 0: same spin on every run);
(2) each photon's own pass rate; (3) correlations at matched settings 0/0, 22.5/22.5, 45/45: opposite for psi-, same for phi+;
(4) in the circular basis the two states hold the same two terms (RL and LR) and differ only in the sign between them."""
import numpy as np
H, V = np.array([1, 0], complex), np.array([0, 1], complex)
I2 = np.eye(2)
s3 = np.array([[0, -1j], [1j, 0]])           # helicity (circular polarization) operator in the H/V basis
R = np.array([[0, -1], [1, 0]], complex)     # 90-degree rotator
Rc, Lc = (H + 1j * V) / np.sqrt(2), (H - 1j * V) / np.sqrt(2)
def proj(t):
    v = np.array([np.cos(np.radians(t)), np.sin(np.radians(t))], complex); return np.outer(v, v.conj())
def E(psi, a, b):
    A = 2 * proj(a) - I2; B = 2 * proj(b) - I2; return np.real(psi.conj() @ np.kron(A, B) @ psi)
psim = (np.kron(H, V) - np.kron(V, H)) / np.sqrt(2)
phip = (np.kron(H, H) + np.kron(V, V)) / np.sqrt(2)
Stot = np.kron(s3, I2) + np.kron(I2, s3)
ok = True
print("PHASE, NOT BALANCE (Patch 4506)")
ov = abs(np.vdot(phip, np.kron(I2, R) @ psim)); comm = np.allclose(R @ s3, s3 @ R)
ok &= abs(ov - 1) < 1e-12 and comm
print("    rotator in Bob's arm turns psi- into phi+ (overlap %.3f); rotator commutes with helicity: %s" % (ov, comm))
for name, psi in (("psi-", psim), ("phi+", phip)):
    m = np.real(psi.conj() @ Stot @ psi); var = np.real(psi.conj() @ Stot @ Stot @ psi) - m ** 2
    pa = np.real(psi.conj() @ np.kron(proj(45), I2) @ psi)
    Es = [E(psi, a, a) for a in (0, 22.5, 45)]
    ok &= abs(m) < 1e-12 and abs(var) < 1e-12 and abs(pa - 0.5) < 1e-12
    print("    %s: summed spin mean %+.3f variance %.3f   Alice's pass rate at 45 deg %.3f   E matched 0/22.5/45: %+.3f %+.3f %+.3f"
          % (name, m, var, pa, *Es))
ok &= all(abs(E(psim, a, a) + 1) < 1e-12 and abs(E(phip, a, a) - 1) < 1e-12 for a in (0, 22.5, 45))
cRL = lambda psi: np.vdot(np.kron(Rc, Lc), psi); cLR = lambda psi: np.vdot(np.kron(Lc, Rc), psi)
for name, psi in (("psi-", psim), ("phi+", phip)):
    a, b = cRL(psi), cLR(psi)
    print("    %s in circular terms: |RL| %.3f  |LR| %.3f  phase of LR relative to RL %+.0f deg" % (name, abs(a), abs(b), np.degrees(np.angle(b / a))))
print("PASS" if ok else "FAIL", "- same spin on every run, same single-side rates, opposite correlations at every matched angle: the phase, not the balance, sets them")
raise SystemExit(0 if ok else 1)
