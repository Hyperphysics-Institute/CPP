#!/usr/bin/env python3
"""Patch 4512 illustration script: what any CPP account of a photon's action must reproduce (standard physics).
(1) Per cycle: energy x period = h for every photon, radio or gamma.
(2) In a free travelling light wave the electric (static: DP-separation) and magnetic (dynamic: DP-arc) energies are equal
    (at every instant; on average in a standing wave),
    so each carries half: h/2 per cycle each (h/2 = pi hbar, not hbar/2).
(3) Energy x a packet's duration = h x (number of cycles), hbar x the accumulated phase: a count of cycles, set by how long the
    source radiates, not a conserved 'total action' (the free field's Lagrangian action is zero; the invariant is h per cycle).
(4) The field of one photon spread over a volume V: E0 = sqrt(2 hbar omega / (eps0 V)) (the classical amplitude whose energy is hbar omega;
    the field-operator normalization sqrt(hbar omega/(2 eps0 V)) differs by a factor of 2, ratios unaffected). In the same volume the gamma ray's field
    is larger by sqrt(frequency ratio); if each packet's volume scaled as wavelength^3, by (frequency ratio)^2."""
import numpy as np
h, hbar, c, eps0, mu0, eV = 6.62607015e-34, 1.054571817e-34, 2.99792458e8, 8.8541878128e-12, 1.25663706212e-6, 1.602176634e-19
fm = 100e6
gam = 1e6 * eV / h
ok = True
print("PHOTON ACTION TARGETS (Patch 4512)")
print("(1) energy x period:")
for name, nu in (("FM radio, 100 MHz", fm), ("gamma, 1 MeV", gam)):
    E = h * nu; T = 1 / nu
    ok &= abs(E * T / h - 1) < 1e-12
    print("    %-18s nu = %.3e Hz   E = %.3e J   E x T = %.6e J s = %.4f h" % (name, nu, E, E * T, E * T / h))
print("    energy ratio gamma/FM = %.3e" % (gam / fm))
# (2) plane wave: average electric and magnetic energy densities
E0 = 1.0; B0 = E0 / c
uE = 0.25 * eps0 * E0 ** 2; uB = 0.25 * B0 ** 2 / mu0
ok &= abs(uE / uB - 1) < 1e-9
print("(2) plane wave, time-averaged: u_E / u_B = %.6f  -> DP-separation and DP-arc halves each carry h/2 = %.4f hbar per cycle" % (uE / uB, (h / 2) / hbar))
print("(3) energy x packet duration = h x cycles; Lyman-alpha (4445): about 4e6 cycles -> %.1e h; iron-57 gamma (4445): about 5e11 cycles -> %.1e h" % (4e6, 5e11))
print("(4) single-photon field amplitude E0 = sqrt(2 hbar omega / (eps0 V)):")
for label, Vf in (("same volume, 1 cm^3", lambda nu: 1e-6), ("volume = wavelength^3", lambda nu: (c / nu) ** 3)):
    a = [np.sqrt(2 * hbar * 2 * np.pi * nu / (eps0 * Vf(nu))) for nu in (fm, gam)]
    print("    %-22s FM %.3e V/m   gamma %.3e V/m   ratio %.3e" % (label, a[0], a[1], a[1] / a[0]))
ok &= abs(np.sqrt(gam / fm) - np.sqrt(2 * hbar * 2 * np.pi * gam / (eps0 * 1e-6)) / np.sqrt(2 * hbar * 2 * np.pi * fm / (eps0 * 1e-6))) < 1e-6 * np.sqrt(gam / fm)
print("PASS" if ok else "FAIL", "- h per cycle for every photon; equal static and dynamic halves; energy x duration counts a packet's cycles")
raise SystemExit(0 if ok else 1)
