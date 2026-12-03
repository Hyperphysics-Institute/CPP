# Detail and the Pair: the Founder Answers 4504 §4 — the Outcome Is Set Before the Strands, by the Slightest Difference in the Deep Complexity of the Photon's DP-Arcs and the Molecular Strands; Randomness Is an Illusion of Complexity. For a Single Photon That Works: a Hidden Detail Can Give Malus's Law Exactly (Script). For an Entangled Pair, Fine Detail Carried by Each Photon and Its Own Strands Stops at Bell's Bound (S = 2, Against 2.73 Measured); So in His Picture the Detail Must Be Read Through the Nexus's Joint State of the Pair, as in Bohm's Pilot Wave, or Be Arranged With the Settings (Superdeterminism). And the Detail Must Stay Out of Reach, or It Would Signal. Nothing Registered

**Patch:** 4505. **Date:** 3 December 2026. **Session:** 244 (foundations with QM).
**Answers:** 4504 §4 (his reply: `founders_voice/4505_complexity_decides.md`, verbatim). Bears on TODO-4504-a, -b, -c; TODO-4502-a; 4478 (j).
**Reads against:** 4504 §3; 4502 §2 (a chosen result would signal); 4501 §2 (Bell; Weihs et al. 1998, S = 2.73 ± 0.02); R-A4-JOBS; the superdeterminism
series (`series_foundations/series_superdeterminism/`); his essay draft of 1–2 December 2026 (separate chat, not filed in the repo), where his position
appears in wording Claude drafted and he approved: quantum randomness as "chance that appears only because the complexity beneath it is covered from our
sight".
**Script:** `series_standard_model/code/4505_hidden_detail_models.py` (PASS; standard physics, not a test of CPP).
**Status:** reading only. Nothing registered.

## 1. His answer

"The complexity of the photon and the molecular strands argue against a mysterious distinction that causes two identical photons having two different
responses to interaction with an identical molecular strand gate." "The randomly different interactions of the two 'identical' photons and molecular is
explained by the deep complexity of both the photon DP-arcs and the molecular strands. The slightest difference in the two 'identical' photons and strand
interactions could have cause the interactions to have been triggered as collapse on the molecular strands vs. a pass through them. The proportions of pass
vs. absorb will change as the molecular strands move progressively off the chain axis vs DP-arc plane, as the probability of a collapsing
wavefunction/quantum interaction becomes more likely."

## 2. What it settles

Of 4504 §4's two branches he takes the first ("could have cause"; tied to his "illusion of randomness"): something was already different before the
strands — a fine detail of the photon's DP-arcs, of the strands, or of how they meet. In his account the outcome is set by that detail, and the randomness
is the look of complexity we cannot see. TODO-4504-b's "before or at the update" is answered for the single photon: before. The odds he ties to how far "the
molecular strands move progressively off the chain axis vs DP-arc plane", without a formula. He did not address entangled pairs; §3's entangled analysis is
Claude's, restating 4504 §3 with a script.

## 3. Where it works and where it needs more (standard physics; script)

- **One photon: it works.** A deterministic rule fed by a hidden detail can give the measured odds exactly. Let the detail be a number λ spread evenly from 0
  to 1, and let the photon pass when λ is below cos²θ: the pass fraction is cos²θ at every angle (script, part A). Nothing in a single-photon experiment
  rules this out. His "proportions … change as the molecular strands move progressively off" the DP-arc plane is of this kind; what the DP picture must still
  supply is why the detail is spread so that the fraction is exactly cos²θ (TODO-4504-a). For this to hold through a series of polarizers, the photon that
  passes must leave turned to the pass axis and with its detail spread afresh (for instance, because part of the detail belongs to the next strands); if it
  kept its λ, a photon passed at 30° would pass a following polarizer at 45° two times in three, not one in two (TODO-4504-c).
- **An entangled pair: local detail is not enough.** Suppose each photon of a pair carries its share of the fine detail from the source, and each side's
  outcome is set by its own photon's detail and its own strands. The simplest such model — both photons carry the same hidden polarization angle, and each
  passes when its angle is within 45° of the pass axis — gets the results right at 0°, 45° and 90° apart, but at the angles between it falls short: S = 2.00, against
  2.83 in quantum mechanics and 2.73 measured (script, part B). No rule of that kind does better: over all sixteen ways of fixing the four outcomes in
  advance the largest S is 2 (script, part C), and any spread of hidden details, or any local chance, is a mixture of these sixteen, so its S is at most 2 as
  well — provided the details are independent of the angles later chosen. That is Bell's theorem, and the experiments exceed it.
- **What his picture then needs.** Three ways remain open for "detail decides" with entangled pairs:
  1. **The detail is read through the Nexus.** The outcome at Alice's strands is set by local detail, but how that detail maps to pass or absorb depends on the
     pair's joint state held by the Nexus, which Alice's measurement updates at once (R-A4-JOBS; 4501's instant influence). This is how Bohm's pilot wave works
     for particles: positions decide, a nonlocal guiding state reads them.
  2. **The detail is arranged with the settings.** The fine details at the source are correlated with the angles the strands will be turned to, even when
     those are chosen after the photons leave (superdeterminism; on file in the CPP foundations series).
  3. **The detail is not fixed before the strands.** The second branch of 4504 §4, which he has not taken.
- **The detail must stay out of reach.** If Alice could prepare the fine detail of her photon, she could choose her result, and 4502 §2 showed that a
  chosen result would signal to Bob; if the details could be read, Bob could tell from his outcomes which angle Alice chose. In the pilot-wave account this
  is the quantum-equilibrium condition: the hidden positions must be spread as the Born rule says, and Valentini showed that spreads other than the
  Born-rule one would in general allow signals faster than light (Phys. Lett. A 156, 5 (1991); Phys. Lett. A 297, 273 (2002)). So "randomness is an illusion
  of complexity" must come with "and the complexity cannot be controlled or seen" — in principle, if CPP holds that no signal outruns light; if only in
  practice, CPP predicts, as Valentini does, that an instrument able to read the detail could signal.

```
HIDDEN-DETAIL MODELS (Patch 4505)
(A) single photon, pass iff lam < cos^2(theta):
    theta  0 deg: pass fraction 1.0000   cos^2 1.0000
    theta 30 deg: pass fraction 0.7488   cos^2 0.7500
    theta 45 deg: pass fraction 0.4990   cos^2 0.5000
    theta 60 deg: pass fraction 0.2495   cos^2 0.2500
    theta 90 deg: pass fraction 0.0000   cos^2 0.0000
(B) entangled pair, shared hidden angle, nearest-axis rule:
    polarizers  0.0 /  0.0 deg: E local -1.000   E quantum -1.000
    polarizers  0.0 / 22.5 deg: E local -0.501   E quantum -0.707
    polarizers  0.0 / 45.0 deg: E local -0.002   E quantum -0.000
    polarizers  0.0 / 67.5 deg: E local +0.499   E quantum +0.707
    polarizers  0.0 / 90.0 deg: E local +1.000   E quantum +1.000
    CHSH |S|: local model 2.000   quantum 2.828   measured (Weihs 1998) 2.73
(C) largest |S| over all 16 deterministic local outcome tables: 2
PASS - fine detail can give Malus's law for one photon; for entangled pairs, local fine detail alone stops at S = 2
```

## 4. Question to the founder (physical picture)

**Alice and Bob each receive one photon of an entangled pair. After the photons have left the source, each of them flips a coin to choose whether to turn
the strands to 0° or to 45°. In your answer each outcome is set by fine detail of the photon and the strands. When Alice's photon is passed or absorbed,
does that change the fine detail of Bob's photon, or how his strands will read it — or were both photons' fine details arranged at the source to fit
whatever angles the coins would later choose — or does this case make you think the outcome is not set by the details after all?**

## 5. What stays open

Answered here:
- **TODO-4504-b** closed: the single-photon decider answered — before the strands, by fine detail of the photon and strands (his statement, "could have
  cause", §2), the odds tied to how far "the molecular strands move progressively off the chain axis vs DP-arc plane"; the proportions go to TODO-4504-a;
  the entangled decider, his not-yet-elaborated Nexus-tensor role in collapse, and the bearing on 4478 (j) go to TODO-4505-a.

New (4505):
- **TODO-4505-a** detail and the pair (carried from TODO-4504-b, now with script): for entangled pairs, local fine detail alone stops at S = 2 (Bell, given
  setting independence; script); his "detail decides" needs the detail read through the Nexus's joint state (pilot-wave type), or arranged with the settings
  (superdeterminism), or not fixed before the strands; his not-yet-elaborated Nexus-tensor role in collapse; bears on 4478 (j), the proposal road for the
  group entity; founder question 4505 §4.
- **TODO-4505-b** the detail out of reach: the fine detail must be uncontrollable and unreadable, spread in the Born-rule proportion, or a chosen result
  would signal (4502 §2; Valentini 1991, 2002) — in principle, or CPP accepts the Valentini prediction that an instrument able to read it could signal.

Re-scoped:
- **TODO-4504-a** (the share rule) becomes: why the fine detail is spread so the pass fraction is exactly cos²θ (a deterministic rule can give it, script
  part A; the share rule of 4504 §3 is a candidate for the spread; the detail must be re-spread after a pass, §3); for entangled photons θ must come from the
  joint state.
- **TODO-4504-c** (the passed photon) gains: the passed photon must leave with its fine detail spread afresh, or a chain of polarizers gives the wrong odds
  (§3).
- **TODO-4502-a** (the source of the randomness) gains his answer — complexity, not chance — with TODO-4505-b as its no-signalling condition.

Carried unchanged: TODO-4504-d; TODO-4501-a (in part; its momentum analogue under TODO-4500-e); TODO-4500-a (three readings, as re-scoped at 4502), -b,
-c, -d, -e (as re-scoped at 4502), -f; TODO-4499-a, -b, -d; TODO-4498-a, -b, -c, -d; TODO-4497-a; TODO-4497-d (as re-scoped at 4501); TODO-4496-b, -c (as
re-scoped at 4498), -d; TODO-4495-b, -c, -e; TODO-4494-a, -b, -c, -f; TODO-4493-a, -b, -d, -f; TODO-4492-b; TODO-4364-PREFFRAME (as re-scoped at 4501); 4492
(a), (c), (d), (e), (g); 4491 (b), (c), (d), (e), (f); 4490 (c), (e); 4489 §8 (b), (c), (e), (g); 4488 §7 as carried at 4489 §8; 4481 (a), (c), (e); 4478 (a)
and the 4478 §6 placement ruling; 4477 (g); 4464 (d); the 4478 §4 citation correction (todolist 4488, critic change 6). Bearings carried: 4419 item 4 and 4420
§5's "charge in front, discharge in back."

## 6. Reply to the founder

For a single photon, your answer works: a fine detail we can't see can decide each run and still give the measured odds exactly. My script does it with one
hidden number per photon. What your DP picture still has to supply is why the details are spread so the fraction passing is exactly the cosine-squared law.

For an entangled pair, detail carried by each photon and read only by its own strands isn't enough. Bell's theorem shows any such scheme stops at 2 on the
test the experiments use, and they measure 2.73. So in your picture the detail has to be read through the Nexus's record of the pair, the way Bohm's pilot
wave reads particle positions through a shared guiding wave, or else the details have to be arranged at the source to fit the polarizer angles chosen later
(superdeterminism). Also, a photon that passes must leave with its detail freshly scrambled; if it kept the same detail, a chain of polarizers at
different angles would give the wrong odds.

One more condition: the detail has to stay out of reach. If anyone could set it, Alice could choose her result, and that would send a signal faster than
light; if anyone could read it, the same would follow. In Bohm's theory that is the condition that the hidden positions follow the quantum odds. If CPP
holds that no signal outruns light, the detail is out of reach in principle; if only in practice, CPP predicts, as Valentini does, that a fine enough
instrument could signal.

My question for you is in §4.

## 7. PD-008

- **Agreed:** for one photon, a hidden detail can decide each run and give the measured odds (his statement; standard; script).
- **Marked:** the entangled-case limit and the three remaining ways (standard, Bell; script; Claude's statement); the out-of-reach condition (standard,
  Valentini). The branch convenient to Claude is the first way, the detail read through the Nexus's joint state, which fits R-A4-JOBS and keeps CPP in line
  with quantum mechanics; superdeterminism is also on file in CPP, and §4 offers both without leaning.
- **Not claimed:** novelty for hidden-variable models of Malus's law, Bell's theorem, the pilot wave, superdeterminism, or quantum equilibrium; all are
  standard.
- Nothing registered.
