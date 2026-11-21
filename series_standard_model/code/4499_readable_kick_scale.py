#!/usr/bin/env python3
"""Patch 4499 illustration script: could the empty arm's arcs ever give a gas atom a noticeable kick?

4481 section 2's readability condition: a kick is readable when it exceeds the receiver's own spread of momentum. Here the
receiver is a gas atom (helium) at room temperature and at 1 microkelvin, and the kick is a fraction f of the share of
momentum the empty arm's arcs carry (4497: about half of the passing atom's momentum, for an even split). The passing atom is
sodium at 1000 m/s. A trapped ion cooled to its motional ground state is added as a receiver: its momentum spread is
sqrt(hbar m omega / 2), here for a calcium-40 ion with omega = 2 pi x 1 MHz.

Rows print the fraction f of the arcs' share that would equal the receiver's spread; any transfer larger than that is
readable. Pure Python. Illustration of standard numbers, not a test of CPP. Exit 0 if every check holds.
"""
import math

amu, kB, hbar = 1.66054e-27, 1.380649e-23, 1.054572e-34
m_Na, v_Na = 23 * amu, 1000.0
share = 0.5 * m_Na * v_Na                       # momentum carried by the empty arm's arcs (even split)
rows = []
for name, m, T in (("He gas, 300 K", 4 * amu, 300.0), ("He gas, 1 microkelvin", 4 * amu, 1e-6)):
    sp = math.sqrt(m * kB * T)                  # one-axis thermal momentum spread
    rows.append((name, sp, sp / share))
m_Ca, w = 40 * amu, 2 * math.pi * 1e6
sp = math.sqrt(hbar * m_Ca * w / 2)
rows.append(("Ca+ ion, motional ground state", sp, sp / share))

print("READABLE-KICK TABLE (Patch 4499)  arcs' share = 0.5 x m_Na x 1000 m/s = %.3e kg m/s" % share)
print(f"{'receiver':34s} {'momentum spread':>16s} {'fraction f of share':>20s}")
for name, sp, f in rows:
    print(f"{name:34s} {sp:16.3e} {f:20.3e}")
ok = rows[0][2] < 1 and rows[1][2] < rows[0][2] and rows[2][2] < 1
print("PASS" if ok else "FAIL", "- every receiver can be kicked readably by less than the arcs' full share, cold receivers by a very small fraction")
raise SystemExit(0 if ok else 1)
