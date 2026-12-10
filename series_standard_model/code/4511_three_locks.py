#!/usr/bin/env python3
"""Patch 4511 illustration script: what keeps Alice's choice out of Bob's counts (standard quantum mechanics).
Pair psi- = (HV - VH)/sqrt2. Alice chooses an axis, 0 or 45 degrees; her result is random. Three locks:
 (1) Alice's result is random: she cannot choose it (if she could, Bob's rate would follow it; 4502 script part 3).
 (2) Averaged over her random result, Bob's photon is the same for either axis (4502 script part 2): one measurement by Bob
     at any angle has the same odds either way.
 (3) Bob has one photon. If he could have k identical copies of it (forbidden by no-cloning), measuring all of them at 0 degrees
     would show Alice's axis: after axis 0 the copies all agree; after axis 45 they disagree at random. Printed: the chance Bob
     guesses Alice's axis right with k copies, guessing '0' if all k agree and '45' otherwise."""
import numpy as np
ok = True
print("THREE LOCKS (Patch 4511)")
print("(3) chance of guessing Alice's axis from k copies of Bob's photon (axis 0 or 45, equally likely):")
for k in (1, 2, 5, 10, 20):
    p_agree_45 = 2 * 0.5 ** k            # after axis 45, Bob's photon is at 45 or 135; each copy passes at 0 deg with prob 1/2
    p_right = 0.5 * 1.0 + 0.5 * (1 - p_agree_45)
    print("    k = %2d copies: %.4f" % (k, p_right))
    if k == 1: ok &= abs(p_right - 0.5) < 1e-12
ok &= 0.5 * 1.0 + 0.5 * (1 - 2 * 0.5 ** 20) > 0.999
print("PASS" if ok else "FAIL", "- with one photon Bob does no better than a coin (0.5); with many copies he would read Alice's axis, which no-cloning forbids")
raise SystemExit(0 if ok else 1)
