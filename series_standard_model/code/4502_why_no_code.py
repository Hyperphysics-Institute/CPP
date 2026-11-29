#!/usr/bin/env python3
"""Patch 4502 illustration script: why Alice cannot send Bob a code with an entangled pair (standard quantum mechanics).
State |psi-> = (|H>|V> - |V>|H>)/sqrt2. Alice chooses an axis; nature picks her result (pass/block) at random.
Shows: (1) Bob's photon after Alice measures is a definite linear polarization at right angles to her result (it 'turns');
(2) averaged over her random result, Bob's photon is the same for every axis Alice picks, and the same as if she does not measure;
(3) if Alice could choose her result, Bob's pass rate would follow her choice, and a code would work."""
import numpy as np
H, V = np.array([1, 0], complex), np.array([0, 1], complex)
psi = (np.kron(H, V) - np.kron(V, H)) / np.sqrt(2); rho = np.outer(psi, psi.conj())
I2, d = np.eye(2), np.pi / 180
def proj(t):
    v = np.array([np.cos(t), np.sin(t)], complex); return np.outer(v, v.conj())
def bob_after(Pa):
    M = np.kron(Pa, I2); post = M @ rho @ M; p = np.real(np.trace(post))
    rb = np.trace((post / p).reshape(2, 2, 2, 2), axis1=0, axis2=2); return p, rb
def angle(rb):
    w, v = np.linalg.eigh(rb); u = v[:, np.argmax(w)]; u = u * np.exp(-1j * np.angle(u[np.argmax(abs(u))]))
    return (np.degrees(np.arctan2(np.real(u[1]), np.real(u[0]))) % 180), max(w)
ok = True
print("WHY NO CODE (Patch 4502), state |psi->")
print("(1) Bob's photon after Alice's result:")
for a in (0, 45):
    for name, Pa in (("pass", proj(a * d)), ("block", I2 - proj(a * d))):
        p, rb = bob_after(Pa); ang, pur = angle(rb)
        want = (a + (90 if name == "pass" else 0)) % 180
        ok &= abs(p - 0.5) < 1e-12 and abs(pur - 1) < 1e-9 and min(abs(ang - want), 180 - abs(ang - want)) < 1e-6
        print("    Alice axis %2d deg, result %-5s (prob %.2f): Bob's photon linear at %5.1f deg, purity %.2f" % (a, name, p, ang, pur))
print("(2) Bob's photon averaged over Alice's random result (density matrix):")
rB0 = np.trace(rho.reshape(2, 2, 2, 2), axis1=0, axis2=2)
print("    Alice does not measure: ", np.round(np.real(rB0), 4).tolist())
for a in (0, 45, 30):
    avg = sum(p * rb for p, rb in (bob_after(proj(a * d)), bob_after(I2 - proj(a * d))))
    ok &= np.allclose(avg, rB0)
    print("    Alice axis %2d deg:       " % a, np.round(np.real(avg), 4).tolist())
print("(3) If Alice could choose her result (axis 0 deg), Bob's pass rate at 0 deg and at 90 deg:")
for name, Pa in (("pass", proj(0)), ("block", I2 - proj(0))):
    _, rb = bob_after(Pa)
    r0, r90 = np.real(np.trace(rb @ proj(0))), np.real(np.trace(rb @ proj(90 * d)))
    print("    Alice forces %-5s: Bob passes %.2f at 0 deg, %.2f at 90 deg" % (name, r0, r90))
    ok &= abs(r0 - (0 if name == "pass" else 1)) < 1e-12 and abs(r90 - (1 if name == "pass" else 0)) < 1e-12
print("PASS" if ok else "FAIL", "- Bob's photon turns with Alice's result, but averaged over her random result it is the same for every axis; a chosen result would signal")
raise SystemExit(0 if ok else 1)
