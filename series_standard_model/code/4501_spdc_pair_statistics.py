#!/usr/bin/env python3
"""Patch 4501 illustration script: what an SPDC polarization-entangled pair shows, by standard quantum mechanics.
State |psi-> = (|H>|V> - |V>|H>)/sqrt2 (type-II SPDC, orthogonal polarizations).
Prints: (1) Bob's pass rate alone, for several Alice settings and for 'Alice does not measure' -> always 1/2 (no-signalling);
(2) the joint pass-pass rate P(a,b) = sin^2(a-b)/2 (same angle: never both pass; 90 degrees apart: always together);
(3) CHSH S at the standard angles vs the local bound 2;
(4) mean spin angular momentum (photon helicity, units of hbar) of Bob's photon given each of Alice's outcomes -> 0 for linear settings."""
import numpy as np
H, V = np.array([1, 0], complex), np.array([0, 1], complex)
psi = (np.kron(H, V) - np.kron(V, H)) / np.sqrt(2)
rho = np.outer(psi, psi.conj())
def proj(t):
    v = np.array([np.cos(t), np.sin(t)], complex); return np.outer(v, v.conj())
I2 = np.eye(2)
d = np.pi / 180
print("SPDC PAIR STATISTICS (Patch 4501), state |psi->")
print("(1) Bob's pass rate alone, Bob's polarizer at 0 deg:")
rhoB = np.trace(rho.reshape(2, 2, 2, 2), axis1=0, axis2=2)
print("    Alice does not measure:            %.4f" % np.real(np.trace(rhoB @ proj(0))))
ok = True
for a in (0, 22.5, 45, 90):
    pB = 0
    for Pa in (proj(a * d), I2 - proj(a * d)):
        M = np.kron(Pa, I2); post = M @ rho @ M
        pB += np.real(np.trace(post @ np.kron(I2, proj(0))))
    ok &= abs(pB - 0.5) < 1e-12
    print("    Alice measures at %5.1f deg:        %.4f" % (a, pB))
print("(2) joint rate, both photons pass:")
for dif in (0, 22.5, 45, 67.5, 90):
    p = np.real(np.trace(rho @ np.kron(proj(dif * d), proj(0))))
    ok &= abs(p - np.sin(dif * d) ** 2 / 2) < 1e-12
    print("    angle between polarizers %5.1f deg: %.4f  (sin^2/2 = %.4f)" % (dif, p, np.sin(dif * d) ** 2 / 2))
def E(a, b):
    A = 2 * proj(a) - I2; B = 2 * proj(b) - I2
    return np.real(np.trace(rho @ np.kron(A, B)))
a1, a2, b1, b2 = 0, 45 * d, 22.5 * d, 67.5 * d
S = E(a1, b1) - E(a1, b2) + E(a2, b1) + E(a2, b2)
print("(3) CHSH |S| at 0/45 (Alice), 22.5/67.5 (Bob): %.4f   local bound 2, quantum maximum 2*sqrt2 = %.4f" % (abs(S), 2 * np.sqrt(2)))
s3 = np.array([[0, -1j], [1j, 0]])   # sigma_y in the H/V basis: circular polarization (Stokes S3), photon helicity
print("(4) Bob's mean helicity (hbar) after each Alice outcome, Alice at 30 deg:")
for name, Pa in (("pass", proj(30 * d)), ("block", I2 - proj(30 * d))):
    M = np.kron(Pa, I2); post = M @ rho @ M; post /= np.trace(post)
    h = np.real(np.trace(post @ np.kron(I2, s3))); ok &= abs(h) < 1e-12
    print("    Alice %-5s: %+.4f" % (name, h))
ok &= abs(abs(S) - 2 * np.sqrt(2)) < 1e-9
print("PASS" if ok else "FAIL", "- Bob alone always sees 1/2; S = 2 sqrt2 > 2; linear settings leave Bob's mean spin at zero")
raise SystemExit(0 if ok else 1)
