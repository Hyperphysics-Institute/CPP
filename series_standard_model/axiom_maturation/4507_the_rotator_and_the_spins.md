# The Rotator and the Spins: the Founder Asks Two Questions Before Answering 4506 §4 — Which Crystal, and How the Two Photons' Polarizations and Spins Relate. The Plate Must Be Handed (Chiral), Not Merely Regular: Crystalline Quartz Cut Along Its Optic Axis, Whose Atoms Spiral; Glass on Its Own Does Nothing, Yet a Sugar Solution, Which Is Not a Crystal, Also Turns Polarization, and So Does Glass in a Magnetic Field. It Works Because the Crests of Right- and Left-Handed Light Travel at Slightly Different Speeds, So a 90° Turn Is a Half-Cycle Shift Between Them. In Both Pair States the Two Photons' Spins Along the Beam Are Opposite on Every Run; the Linear Polarizations Are at Right Angles in One State and Parallel in the Other (Script). Nothing Registered

**Patch:** 4507. **Date:** 3 December 2026. **Session:** 244 (foundations with QM).
**Answers:** his two questions on 4506 §4 (his message: `founders_voice/4507_which_crystal_which_spins.md`, verbatim). Bears on TODO-4506-a.
**Reads against:** 4506 §3 (the two states, (HV − VH)/√2 and (HH + VV)/√2, near-collinear photons; the 90° rotator); 4502 §2.
**Script:** `series_standard_model/code/4507_rotator_and_spins.py` (PASS; standard physics, not a test of CPP).
**Status:** reading only. Nothing registered.

## 1. His questions

"What is the property of the crystal? Amorphous crystal, like glass, or regular like diamond?" "What is the relationship between the photon polarization
angle and the particle's spin direction between the Alice and Bob detectors? Are you saying that they are the same, not reversed or orthogonal?"

## 2. The crystal (standard physics)

- **Handed, not merely regular.** What turns polarization is handedness (chirality): a structure that differs from its mirror image. Crystalline quartz,
  cut so the light travels along its optic axis, has its atoms arranged in spirals, right-handed in some crystals and left-handed in others; it turns the
  polarization one way or the other in proportion to its thickness. Diamond, regular but with no handedness, does not. Glass, amorphous and unhanded, does
  not, unless a magnetic field is applied along the beam, which gives it a handedness (the Faraday effect). Quartz melted into glass (fused quartz) loses the
  effect: the handedness is in the crystal's arrangement, not in the SiO₂ units. Yet a sugar solution, which is not a crystal, does turn polarization,
  because each sugar molecule is handed. So the property is handedness (in liquids and in most crystals), at the scale of the lattice or of the molecule, or
  imposed by a magnetic field.
- **How it works.** Linear polarization is an equal mix of right-handed and left-handed circular polarization. In the handed material the crests of the two
  travel at slightly different speeds, so one falls behind the other in phase. Turning the polarization by an angle t is the same as shifting the two circular parts
  by 2t relative to each other; a 90° turn is a half-cycle (180°) shift (script, part 1). The plate never turns a right-handed part into a left-handed one,
  so it exchanges no spin with the photon (4506 §3). The two circular parts come out in the same proportions as they went in (with no unequal absorption of the
  two hands); only their timing relative to each other is changed. That no-spin property belongs to the rotator; a half-wave plate, by contrast, turns one
  hand into the other and passes spin to the plate (Beth, 1936).

## 3. The spins and the polarizations (standard physics; script)

In 4506, "the same" compared the two kinds of pair with each other, not Alice's photon with Bob's. On how polarization angle relates to spin: a photon's
spin points along its direction of travel, right- or left-handed; it does not point along the polarization angle. A linearly polarized photon has no
definite spin: it is half right-handed and half left-handed.

With the photons travelling in nearly the same direction (as at 4506 §3):
- **Spins: reversed, in both states.** On every run, if Alice's photon is right-handed, Bob's is left-handed, and the other way round; never both the same
  (script, part 2). This holds for (HV − VH)/√2 and for (HH + VV)/√2 alike. That is the "same balance" of 4506: the two spins along the beam cancel on every
  run in both states.
- **Linear polarizations: orthogonal in one, parallel in the other.** When Alice's photon passes her polarizer at an angle, Bob's photon is left linear at
  right angles to it for (HV − VH)/√2, and parallel to it for (HH + VV)/√2, at every angle (script, part 3). So in the first state the two always disagree at
  matched settings, and in the second they always agree.
- **What the plate does to the pair.** The pair is a mix of "Alice right, Bob left" and "Alice left, Bob right". The plate in Bob's arm shifts Bob's
  left-handed part against his right-handed part by half a cycle, which flips the sign between those two terms. The spins stay reversed; the linear
  correlation changes from orthogonal to parallel. That sign is the phase of 4506 §3.

```
ROTATOR AND SPINS (Patch 4507)
(1) rotator in the circular basis (phase of L relative to R after the plate):
    rotate  22.5 deg: R and L kept separate (mixing 0e+00); L shifted in phase relative to R by  45.0 deg
    rotate  45.0 deg: R and L kept separate (mixing 0e+00); L shifted in phase relative to R by  90.0 deg
    rotate  90.0 deg: R and L kept separate (mixing 0e+00); L shifted in phase relative to R by 180.0 deg
(2) probability of each spin pairing (Alice, Bob) along the beam:
    psi-: RR 0.00  RL 0.50  LR 0.50  LL 0.00
    phi+: RR 0.00  RL 0.50  LR 0.50  LL 0.00
(3) Bob's photon after Alice passes at angle a (its linear angle):
    psi-, Alice passes at  0 deg: Bob's photon linear at  90.0 deg
    psi-, Alice passes at 30 deg: Bob's photon linear at 120.0 deg
    psi-, Alice passes at 45 deg: Bob's photon linear at 135.0 deg
    phi+, Alice passes at  0 deg: Bob's photon linear at   0.0 deg
    phi+, Alice passes at 30 deg: Bob's photon linear at  30.0 deg
    phi+, Alice passes at 45 deg: Bob's photon linear at  45.0 deg
PASS - 90-deg rotator = half-cycle shift between circular parts; spins opposite in both states; psi- orthogonal, phi+ parallel
```

## 4. Question to the founder (physical picture, 4506 §4 restated with his two answers in)

**The plate is a slice of handed quartz in Bob's path. In standard physics it changes only the timing between the right- and left-handed parts of Bob's
photon: one hand's crests end up half a cycle behind the other's. It turns neither hand into the other, so the two photons' spins stay opposite. Before the
plate, at matched angles, the two photons' polarizations come out at right angles; after it, parallel. In your picture, where in Bob's photon, or in the
pair's record in the Nexus, does that timing live, and how does a change made on Bob's side alone reach the match between Alice's results and Bob's?**

## 5. What stays open

Answered here:
- **His two questions** answered: the plate is handed (quartz along its optic axis; a sugar solution also works; glass and diamond do not); spins reversed in
  both states, linear polarizations orthogonal in one and parallel in the other (§2–§3).

New (4507):
- **TODO-4507-a** founder question 4507 §4 (4506 §4 restated); TODO-4506-a's founder question folds into it.

Carried unchanged: TODO-4506-a (its founder question now 4507 §4), -b, -c; TODO-4505-b (as re-scoped at 4506); TODO-4504-a (as re-scoped at 4505), -c (as
re-scoped at 4505), -d; TODO-4502-a (as re-scoped at 4505); TODO-4501-a (in part; its momentum analogue under TODO-4500-e); TODO-4500-a (as re-scoped at
4506), -b, -c, -d, -e (as re-scoped at 4502), -f; TODO-4499-a, -b, -d; TODO-4498-a, -b, -c, -d; TODO-4497-a; TODO-4497-d (as re-scoped at 4501); TODO-4496-b,
-c (as re-scoped at 4498), -d (as re-scoped at 4506); TODO-4495-b, -c, -e; TODO-4494-a, -b, -c, -f; TODO-4493-a, -b, -d, -f; TODO-4492-b; TODO-4364-PREFFRAME
(as re-scoped at 4506); 4492 (a), (c), (d), (e), (g); 4491 (b), (c), (d), (e), (f); 4490 (c), (e); 4489 §8 (b), (c), (e), (g); 4488 §7 as carried at 4489 §8;
4481 (a), (c), (e); 4478 (a) and the 4478 §6 placement ruling; 4477 (g); 4464 (d); the 4478 §4 citation correction (todolist 4488, critic change 6). Bearings
carried: 4419 item 4 and 4420 §5's "charge in front, discharge in back."

## 6. Reply to the founder

The crystal has to be handed, not merely regular. Quartz cut along its optic axis works because its atoms are arranged in spirals, right-handed in some
crystals and left-handed in others. Diamond is regular but not handed and does nothing; glass on its own does nothing, though glass in a magnetic field along the
beam does; quartz melted into glass loses the effect; a sugar solution, which isn't a crystal, does turn polarization, because each sugar molecule is handed.
It works because the crests of right-handed and left-handed light travel at slightly different speeds. A 90° turn means the crests of one hand end up half a
cycle behind those of the other. It never turns one hand into the other, so it trades no spin with the photon.

On your second question: in 4506, "the same" compared the two kinds of pair with each other, not Alice's photon with Bob's. A photon's spin points along
its direction of travel, right- or left-handed, not along its polarization angle; a linearly polarized photon is half right-handed and half left-handed. In
both kinds of pair, the spins are reversed on every run; if Alice's photon is right-handed, Bob's is left-handed. What differs
is the linear polarization. In one kind, Bob's photon ends up at right angles to Alice's; in the other, parallel to it. The plate flips the timing between
the "Alice right, Bob left" and "Alice left, Bob right" possibilities; the spins stay reversed, and the match goes from right angles to parallel.

My question for you is in §4.

## 7. PD-008

- **Marked:** all of §2–§3 is standard physics (script). §4 states the standard account (a relative phase shift) as background and asks for his picture
  of it. The branch convenient to Claude is that the Nexus holds the pair's phase; §4 does not offer it as the answer.
- **Not claimed:** novelty for optical activity, circular birefringence, or the Bell states.
- Nothing registered.
