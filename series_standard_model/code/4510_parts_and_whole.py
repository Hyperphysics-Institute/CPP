#!/usr/bin/env python3
"""Patch 4510 illustration script: knowing every part's state is not knowing the whole (standard quantum mechanics).
(1b) Three parts: the GHZ state and the mixture of 000 and 111 agree on every single part and every pair, and differ only in the
    three-part relation, so even a table of pairwise amounts does not fix the whole.
(1) The two pair states of 4506, psi- and phi+: each photon's own state is the same in both (unpolarized, I/2),
    yet the pair states differ; the difference is in the relation, not in any part.
(2) Size of the record: for N two-state parts, listing every part's own state takes 3N real numbers;
    the joint state of N entangled parts takes 2^(N+1) - 2 real numbers (a pure state)."""
import numpy as np
H, V = np.array([1, 0], complex), np.array([0, 1], complex)
psim = (np.kron(H, V) - np.kron(V, H)) / np.sqrt(2)
phip = (np.kron(H, H) + np.kron(V, V)) / np.sqrt(2)
def parts(psi):
    r = np.outer(psi, psi.conj()).reshape(2, 2, 2, 2)
    return np.trace(r, axis1=1, axis2=3), np.trace(r, axis1=0, axis2=2)
ok = True
print("PARTS AND WHOLE (Patch 4510)")
(a1, b1), (a2, b2) = parts(psim), parts(phip)
same_parts = np.allclose(a1, a2) and np.allclose(b1, b2) and np.allclose(a1, np.eye(2) / 2)
diff_whole = abs(np.vdot(psim, phip)) < 1e-12
ok &= same_parts and diff_whole
print("(1) each photon's own state, psi- vs phi+: identical (I/2): %s;  the two pair states overlap: %.3f (orthogonal)" % (same_parts, abs(np.vdot(psim, phip))))
# (1b) three parts: GHZ vs the mixture of 000 and 111: same single parts, same pairs, different whole
g = np.zeros(8, complex); g[0] = g[7] = 1 / np.sqrt(2)
rG = np.outer(g, g.conj()); rM = np.zeros((8, 8), complex); rM[0, 0] = rM[7, 7] = 0.5
def red(r, keep):
    r = r.reshape([2] * 6); idx = list(range(3)); out = [i for i in idx if i not in keep]
    for k, i in enumerate(sorted(out, reverse=True)):
        r = np.trace(r, axis1=i, axis2=i + r.ndim // 2)
    n = len(keep); return r.reshape(2 ** n, 2 ** n)
same_singles = all(np.allclose(red(rG, [i]), red(rM, [i])) for i in range(3))
same_pairs = all(np.allclose(red(rG, list(p)), red(rM, list(p))) for p in ((0, 1), (0, 2), (1, 2)))
diff3 = not np.allclose(rG, rM)
ok &= same_singles and same_pairs and diff3
print("(1b) three parts, GHZ vs mixture of 000 and 111: same single parts %s; same pairs %s; different whole %s" % (same_singles, same_pairs, diff3))
print("(2) numbers needed to record N parts (pure joint state):")
print("       N    every part's own state    joint state")
for N in (2, 10, 50, 300):
    print("    %4d    %22d    %s" % (N, 3 * N, ("%d" % (2 ** (N + 1) - 2)) if N <= 50 else "about 10^%d" % int((N + 1) * np.log10(2))))
print("PASS" if ok else "FAIL", "- the parts' own states are the same in both pairs; the relation lives only in the joint state, which grows as 2^N")
raise SystemExit(0 if ok else 1)
