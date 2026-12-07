#!/usr/bin/env python3
"""Patch 4509 illustration script: is the quartz a measurement? (standard quantum mechanics)
Pair psi- = (HV - VH)/sqrt2. Compares two things the quartz could do to Bob's photon:
 (T) turn it by 90 degrees (a rotator: every photon passes, whatever its polarization; nothing is picked);
 (M) measure it, i.e. set it to a definite plane (H or V, by the odds), then turn that plane by 90 degrees.
For each: the correlation E at matched settings 0/0, 22.5/22.5, 45/45, and the CHSH |S| at the standard angles.
(T) keeps full matching at every angle and S = 2.83; (M) keeps it only at 0/0, loses it at 45/45, and S falls to 2 or below."""
import numpy as np
H, V = np.array([1, 0], complex), np.array([0, 1], complex)
I2 = np.eye(2)
def rot(t):
    c, s = np.cos(np.radians(t)), np.sin(np.radians(t)); return np.array([[c, -s], [s, c]], complex)
def proj(t):
    v = np.array([np.cos(np.radians(t)), np.sin(np.radians(t))], complex); return np.outer(v, v.conj())
psi = (np.kron(H, V) - np.kron(V, H)) / np.sqrt(2)
rho0 = np.outer(psi, psi.conj())
U = np.kron(I2, rot(90))
rhoT = U @ rho0 @ U.conj().T
rhoM = sum(U @ (np.kron(I2, P) @ rho0 @ np.kron(I2, P)) @ U.conj().T for P in (proj(0), proj(90)))
def E(rho, a, b):
    A = 2 * proj(a) - I2; B = 2 * proj(b) - I2; return np.real(np.trace(rho @ np.kron(A, B)))
def S(rho):
    return abs(E(rho, 0, 22.5) - E(rho, 0, 67.5) + E(rho, 45, 22.5) + E(rho, 45, 67.5))
ok = True
print("TURN OR MEASURE (Patch 4509)")
for name, rho in (("(T) quartz turns Bob's photon", rhoT), ("(M) quartz measures, then turns", rhoM)):
    Es = [E(rho, a, a) for a in (0, 22.5, 45)]
    pa = np.real(np.trace(rho @ np.kron(proj(45), I2)))
    print("    %-34s E matched 0/22.5/45: %+.3f %+.3f %+.3f   CHSH |S| %.3f   Alice alone at 45: %.3f" % (name, *Es, S(rho), pa))
ok &= abs(E(rhoT, 45, 45) - 1) < 1e-12 and abs(S(rhoT) - 2 * np.sqrt(2)) < 1e-9
ok &= abs(E(rhoM, 0, 0) - 1) < 1e-12 and abs(E(rhoM, 45, 45)) < 1e-12 and S(rhoM) <= 2 + 1e-9
print("PASS" if ok else "FAIL", "- a turn keeps the pair's full matching (S = 2.83); a measurement would lose it at 45/45 (S <= 2)")
raise SystemExit(0 if ok else 1)
