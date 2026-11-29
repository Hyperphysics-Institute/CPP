# Reorientation Without a Signal: the Founder Answers 4500 §4 Through SPDC — a Supraluminal Reorientation of the Distant Photon That Produces No Net Momentum — and Asks Whether That Is the Standard Account. Mostly Yes, With Three Corrections: Orthogonal Polarizations Are 90° Apart at the Polarizers (180° Only on the Poincaré Sphere); Matched-Angle Opposition Alone Does Not Rule Out Pre-Set Polarizations — the Angle Dependence Across Settings (Bell's Inequality) Does; and Each Side Alone Sees a Fixed 50%, So the Reorientation, if Real, Never Shows Locally. His Proposal Is a Third Reading Between 4500's Transfer and Ledger: an Instant Influence That Leaves the Distant Side's Own Statistics Unchanged. Nothing Registered

**Patch:** 4501. **Date:** 28 November 2026. **Session:** 244 (foundations with QM).
**Answers:** 4500 §4 in part (his reply: `founders_voice/4501_spdc_supraluminal_reorientation.md`, verbatim). Bears on TODO-4500-a, -e; TODO-4497-d;
TODO-4364-PREFFRAME.
**Reads against:** 4500 §3; R-A4-JOBS (4490); THEO-QM-5 (`theorem-registry.md`: "P(A=+1) = 1/2 regardless of Bob's axis. The Nexus is a global
constraint, not a signal."); 4497 (TODO-4497-d: signals by the relay at no more than c, correlations through the Nexus at once, bounded below at about
10⁴ c); the earlier website reading of SPDC pairs as one quantum group (`rm_website_archive/conscious-point-physics-version-1-1-part-2c.md`, line 1560);
the superdeterminism series (`series_foundations/series_superdeterminism/`).
**Script:** `series_standard_model/code/4501_spdc_pair_statistics.py` (PASS; standard quantum mechanics, not a test of CPP).
**Status:** reading only. Nothing registered.

## 1. His answer

"Take, for example, an SPDC UV photon split into two IR photons." One photon's polarization "is measured at a distance too far and in a time too short to
communicate at the speed of light, but the measurements of the two are shown to be correlated by 180 degrees at a statistical significance that is outside
of chance. This suggests that the distant photon's movement (its orientation) is influenced by the orientation of the E and B fields on the distant photon as
detected/forced by the measurement." "So this correlation doesn't seem accidental, suggesting a causal force. But no net momentum was produced because the
field orientation of one is canceled out by the orientation of the other, so the universe's bookkeeping is kept straight by this supraluminal
reorientation." "If it is not supraluminal, then how does the correlation get produced, or is this the big open question in physics?" "Is that your
understanding of the SPDC production and testing of the split photons to show correlation?"

## 2. His question: is that the standard account? (standard physics)

Mostly yes. The pieces:
- **Production.** A pump photon (often ultraviolet or violet) splits in a nonlinear crystal into two lower-energy photons. In the common type-II
  arrangement the two leave with orthogonal polarizations, and where their cones cross, neither photon's polarization is set: the pair is in one joint
  state, (H₁V₂ − V₁H₂)/√2 or a relative of it.
- **"180 degrees."** Orthogonal polarizations are 90° apart at the polarizers. With both polarizers at the same angle, the two never both pass; set 90°
  apart, they always pass or block together (script, part 2). 180° is the separation on the Poincaré sphere, where orthogonal polarizations sit at opposite
  points.
- **What the test shows.** Opposite results at matched angles are not by themselves beyond a pre-set explanation: pairs born with fixed orthogonal
  polarizations would show that too. What rules out pre-set polarizations is how the agreement changes with the angle between the two polarizers, as the
  square of the sine of that angle (script, part 2). Over four settings, Bell's inequality (in its CHSH form) bounds any pre-set account at |S| ≤ 2;
  quantum mechanics gives 2√2 ≈ 2.83 (script, part 3). Weihs et al. (Phys. Rev. Lett. 81, 5039 (1998)) switched the settings at random while the photons
  were in flight, with the two stations about 400 m apart, and measured S = 2.73 ± 0.02, 30 standard deviations beyond the bound. In 2015 Giustina et al.
  and Shalm et al. (Phys. Rev. Lett. 115, 250401 and 250402) closed the detection and locality loopholes together with SPDC photons; Shalm et al. report
  p-values as small as 5.9 × 10⁻⁹ (2.3 × 10⁻⁷ after adjusting for setting predictability). Neither closes freedom of choice in full; superdeterminism
  stays open.
- **What each side sees alone.** Each station alone gets half its photons through, whatever the other station does — measures at any angle, or does not
  measure (script, part 1). The correlation shows only when the two lists are brought together, and bringing them together travels at light speed or less.
  This is THEO-QM-5.
- **No net momentum.** Right, and it can be sharpened: with linear polarizers, the distant photon's mean spin is zero before and after the near photon is
  measured, whichever result the near side got (script, part 4). Its conditional polarization becomes linear, at right angles to the near result, but its
  mean spin stays zero; averaged over the near results, nothing about it changes. Polarization measurement exchanges no momentum with the distant photon in
  standard quantum mechanics, so no cancellation is needed.
- **The open question.** Yes. Bell's theorem and the experiments exclude any account in which each photon carries pre-set answers and nothing passes
  between the stations, given settings chosen freely. What remains is which of the assumptions gives. The main answers on the table: an instant influence
  that cannot be used to signal (Bohm's pilot wave, which needs a preferred "now"); influences running backward in time (retrocausal accounts); settings and
  outcomes correlated from the start (superdeterminism, on file in the CPP foundations series); or measurements without single outcomes (many worlds). If
  the influence travels at a finite speed, experiments put it above about 10⁴ c in frames in which Earth moves slower than 10⁻³ c (Salart et al. 2008; Yin
  et al. 2013), and any finite speed, for correlations among three or more particles, would allow signals (Bancal et al., Nat. Phys. 8, 867 (2012), four parties;
  Barnea et al., Phys. Rev. A 88, 022123 (2013), three parties) — so an influence account needs it at once in some frame
  (TODO-4497-d; TODO-4364-PREFFRAME).

```
SPDC PAIR STATISTICS (Patch 4501), state |psi->
(1) Bob's pass rate alone, Bob's polarizer at 0 deg:
    Alice does not measure:            0.5000
    Alice measures at   0.0 deg:        0.5000
    Alice measures at  22.5 deg:        0.5000
    Alice measures at  45.0 deg:        0.5000
    Alice measures at  90.0 deg:        0.5000
(2) joint rate, both photons pass:
    angle between polarizers   0.0 deg: 0.0000  (sin^2/2 = 0.0000)
    angle between polarizers  22.5 deg: 0.0732  (sin^2/2 = 0.0732)
    angle between polarizers  45.0 deg: 0.2500  (sin^2/2 = 0.2500)
    angle between polarizers  67.5 deg: 0.4268  (sin^2/2 = 0.4268)
    angle between polarizers  90.0 deg: 0.5000  (sin^2/2 = 0.5000)
(3) CHSH |S| at 0/45 (Alice), 22.5/67.5 (Bob): 2.8284   local bound 2, quantum maximum 2*sqrt2 = 2.8284
(4) Bob's mean helicity (hbar) after each Alice outcome, Alice at 30 deg:
    Alice pass : +0.0000
    Alice block: +0.0000
PASS - Bob alone always sees 1/2; S = 2 sqrt2 > 2; linear settings leave Bob's mean spin at zero
```

## 3. What it says about 4500 §4 (Claude's reading)

He answers through photons rather than the colliding pair. Mapped onto 4500 §4:
- **Does particle 2 change its motion at that Moment?** His answer: yes, a "supraluminal reorientation" — the near measurement "detected/forced" the
  distant photon's field orientation (his "on the distant photon" read as the near photon's fields; §4 does not depend on which).
- **Where does the momentum come from?** His answer: none is needed: "no net momentum was produced because the field orientation of one is canceled out by
  the orientation of the other."
- **Could someone watching only particle 2 tell?** He does not say; the experiments say no (§2; script, part 1).

That is a third reading, between 4500 §3's two. Not a transfer that shows locally — that would signal. Not a bare ledger in which nothing happens to the
distant photon — he proposes that something happens, at once. It is **an instant influence that leaves the distant side's own statistics unchanged**: the
Nexus updating the shared state of the pair (R-A4-JOBS's second job), which THEO-QM-5 already calls "a global constraint, not a signal." It is the
pilot-wave family's answer, and it carries that family's cost: a "now" in which the update is at once (TODO-4364-PREFFRAME) — with one difference: Bohm's
pilot wave keeps momentum only on average, not run by run, so his "bookkeeping kept straight" at each reorientation is more than the pilot wave gives. The
bare ledger and the instant influence with no local signature make the same predictions for every experiment, so they differ in interpretation, not in
what can be measured.

The condition it adds (Claude's statement): whatever the reorientation does to the distant photon, it must never change the rate at which that photon
passes any polarizer the distant side may choose. The distant side's pass rate is half, before and after, for every near setting and for no near
measurement. The reorientation can change which photons pass, run by run, in step with the near results, but never how many. The momentum analogue for 4500
§4's colliding pair: if particle 1's collision updates particle 2 at once, the update must leave every distribution a watcher of particle 2 alone could
measure unchanged.

The earlier website reading, of SPDC photons as one quantum group rather than two entities (archive, line 1560), fits this: the update is to one shared
state, not a push sent from one photon to another.

## 4. Question to the founder (physical picture)

**Bob keeps his polarizer fixed and counts how many photons pass. Whatever Alice does — measures at any angle, or does not measure — half of Bob's photons
pass. At the Moment Alice measures, does Bob's photon itself turn, or does only the record the Nexus keeps of the pair change, with Bob's photon left as it
was until it meets his polarizer? If it turns, what about that turning keeps it from ever changing how many of Bob's photons get through?**

## 5. What stays open

Answered here:
- **His question** (is this the standard account) answered, with three corrections (§2).
- **TODO-4500-e** answered in part: in photon terms, an instant reorientation producing no net momentum; the "could a watcher tell" part answered by
  experiment (no).

New (4501):
- **TODO-4501-a** the no-signalling condition on the reorientation: the Nexus's instant update must never change the distant side's own pass rates for any
  setting, near setting, or absence of a near measurement; it may change which photons pass, run by run, not how many; the momentum analogue for 4500 §4's
  pair (§3).
- **TODO-4501-b** founder question 4501 §4.

Re-scoped:
- **TODO-4500-a** (ledger or transfer) becomes three readings: transfer (excluded, signals), bare ledger, and his instant influence without a local
  signature (§3); his proposal is the third, under TODO-4501-a; the 4500 costs of the bare-ledger reading (pair's own sum changes;
  record, not enforcer; DP-Sea disturbance in transit to carry momentum) carried.
- **TODO-4497-d** (the two influences) gains his "supraluminal reorientation" as the Nexus's instant correlation, and its preferred-"now" cost
  (TODO-4364-PREFFRAME).
- **TODO-4500-e** stays open for the colliding pair's momentum (his answer was given for photon polarization); joined by TODO-4501-b and TODO-4501-a's
  momentum analogue.
- **TODO-4364-PREFFRAME** gains 4501's instant reorientation as a further reason a preferred "now" is needed (§3).

Carried unchanged: TODO-4500-b, -c, -d, -f; TODO-4499-a, -b, -d; TODO-4498-a, -b, -c, -d; TODO-4496-c (as re-scoped at 4498); TODO-4497-a; TODO-4496-b, -d;
TODO-4495-b, -c, -e; TODO-4494-a, -b, -c, -f; TODO-4493-a, -b, -d, -f; TODO-4492-b; 4492 (a), (c), (d), (e), (g); 4491 (b), (c), (d), (e), (f); 4490 (c), (e);
4489 §8 (b), (c), (e), (g); 4488 §7 as carried at 4489 §8; 4481 (a), (c), (e); 4478 (a) and the 4478 §6 placement ruling; 4477 (g); 4464 (d); the 4478 §4
citation correction (todolist 4488, critic change 6). Bearings carried: 4419 item 4 and 4420 §5's "charge in front, discharge in back."

## 6. Reply to the founder

Yes, that is largely the standard account, with three corrections. The two photons' polarizations are at right angles, 90° apart at the polarizers; 180° is
how far apart they sit on the sphere physicists use to map polarizations. Opposite results at matched angles would not by themselves rule out pairs born
with fixed polarizations; what rules them out is how the agreement changes as the two polarizers are turned relative to each other, which breaks Bell's
limit — measured at 30 standard deviations in 1998, and with the detection and locality loopholes closed together in 2015. And each side alone always sees half its photons pass,
whatever the other side does; the pattern appears only when the two lists are compared.

You're right that no net momentum is produced — though in the standard account nothing is exchanged with the distant photon, so there is nothing to
cancel — and right that how the correlation arises is the open question. Your "supraluminal reorientation" is one of
the answers on the table, the one Bohm's pilot wave gives, and it needs a universal "now"; the pilot wave, though, keeps momentum only on average, not on each run, so your
balance at every reorientation asks more of it. It works only if the turning never shows at Bob's end by itself.

My question for you is in §4.

## 7. PD-008

- **Agreed:** no net momentum; the correlation's origin is open (his statements; standard).
- **Marked:** the three corrections and the experiment summary (standard; cited); the third reading and the no-signalling condition (Claude's reading and
  statement). The branch convenient to Claude is mapping his "supraluminal reorientation" onto THEO-QM-5's "global constraint, not a signal", which keeps
  CPP in line with quantum mechanics; his "causal force" and "detected/forced" could also mean a push that shows locally, and §4 asks.
- **Not claimed:** novelty for SPDC, Bell's inequality, no-signalling, or the interpretations listed; all are standard.
- Nothing registered.
