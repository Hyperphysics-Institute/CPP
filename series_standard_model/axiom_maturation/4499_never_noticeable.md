# Never Noticeable: the Founder Answers 4498 §5 — No Bump Can Be Noticed, Because Where the Atom Would Have Landed Without It Is Unknown and a Single Dot Tells Nothing; Right About the Atom's Landing Spot, Which Is Not Where the Record Sits — the Record of a Kick Is the Gas Atom's Own Recoil; Taken as the Gentler Reading of 4498, It Keeps CPP in Line With Quantum Mechanics Only if the Empty Arm's Arcs Never Give Any Receiver a Kick Larger Than That Receiver's Own Momentum Spread, Which Ultracold Gas or a Ground-State Trapped Ion Would Make a Very Tight Limit (Script). Nothing Registered

**Patch:** 4499. **Date:** 21 November 2026. **Session:** 244 (foundations with QM).
**Answers:** 4498 §5 (his reply: `founders_voice/4499_never_noticeable.md`, verbatim). Bears on TODO-4498-b, -c, -d, -e.
**Reads against:** 4498 §3; 4497 §2–§3; 4481 §2 (readability: a kick larger than the receiver's own momentum spread); 4479 §3; 4445 (Englert).
**Script:** `series_standard_model/code/4499_readable_kick_scale.py` (PASS; standard numbers, not a test of CPP).
**Status:** reading only. Nothing registered.

## 1. His answer

"No, it is never possible for the gas to bump the atom hard enough to notice, because we don't know what the path would have been if the DP-arc had not
bumped the gas." The arcs' interaction with the gas "affects the atomic core, but where the atom would have landed without the interaction is unknown, so
you can't tell which slit the atom went through by looking at where it landed on the screen with any single atomic core passage." "An atomic core can land
anywhere on the screen, at any time; you can't tell which arm had the gas in it by looking at a single dot on the screen."

## 2. What it settles

- **His answer is "no."** His reason concerns the passing atom's landing spot, not the gas atom's recoil, so it does not by itself pick a branch of 4498's
  fork. Read as the gentler reading (Claude's reading; the convenient branch, PD-008), it means no readable kick from the arm without the core; on that
  reading CPP agrees with quantum mechanics here (4498 §3). Against it stands his 4498 "its trajectory would change", if "its" is the gas atom. §4 asks.
  TODO-4498-e answered.
- **He is right about the atom's landing spot.** One dot on the screen tells nothing about which slit the atom passed, with or without the gas; that holds in
  quantum mechanics too, where only many dots show the pattern.

## 3. Where the record sits (Claude's statement)

His reason is about the atom: where it would have landed without the bump is unknown. The question of 4498 §5 did not say where the kick would be noticed,
and his answer reads it as noticed in the atom's landing spot, a fair reading. The record Claude meant sits in the gas atom: whether the gas atom struck
could show, by its own recoil, that it was struck. In 4481 §2's terms, a
kick is noticeable when it is larger than the receiver's own spread of momentum; then the receiver, watched closely enough, carries a record that something
passed its arm. So his "no" holds, as physics, only if the arcs in the arm without the core never give a receiver a kick larger than that receiver's own
momentum spread.

How tight that is (script; standard numbers):

```
READABLE-KICK TABLE (Patch 4499)  arcs' share = 0.5 x m_Na x 1000 m/s = 1.910e-23 kg m/s
receiver                            momentum spread  fraction f of share
He gas, 300 K                             5.245e-24            2.747e-01
He gas, 1 microkelvin                     3.028e-28            1.586e-05
Ca+ ion, motional ground state            4.691e-27            2.457e-04
PASS - every receiver can be kicked readably by less than the arcs' full share, cold receivers by a very small fraction
```

(The passing atom is sodium at 1000 m/s, and the empty arm's arcs carry half its momentum for an even split (4497 §2). The fraction is how much of that
share a receiver would have to take for the kick to stand out from its own jiggle.) Room-temperature helium would notice a kick of about a quarter of the
share; helium cooled to a microkelvin, about one part in 60,000; a single trapped ion cooled to its lowest motional state, about one part in 4,000. His
4498 statement that the arcs "will cause an absolute loss or gain of momentum" when they meet gas rules out a transfer of exactly zero. So, for his "no" to
hold against a cold enough receiver, whatever the arcs of the arm without the core hand over must stay below the receiver's own spread — for every receiver,
however cold. (Claude's statement.) Since a receiver's spread can be made as small as one likes, a fixed nonzero transfer would sooner or later be readable.
The condition can hold for every receiver only if the empty arm's transfer shrinks with the receiver's spread, or if readable kicks come only from the core's
arm (below).

**The cleanest form of the condition** (Claude's reading). Quantum mechanics meets it this way: a receiver in arm B is kicked readably with a probability
equal to arm B's weight times the single-path chance of a scatter, and when it is, the atom, detected right after the arms, is found in B (in the far field
it shows arm B's single-slit pattern) (4498 §3). In his picture the core is in one arm; if a readable kick in B can happen only when
the core is in B, his "no" for the arm without the core holds exactly, for any receiver. That is the 4498 gentler reading stated as a rule: **the arm without
the core never makes a readable kick; only the core's arm does.** The arcs of the empty arm may still exchange momentum below every receiver's spread. That
leaves no reliable record in any single receiver. It still lowers the fringe visibility slightly, by the overlap of the receiver's kicked and unkicked states,
and over many receivers the losses multiply. Whether CPP's empty-arm exchanges reproduce quantum mechanics' visibility is a further quantitative condition,
not checked here (TODO-4499-d). (The momentum-spread test is the per-receiver criterion; for a thermal receiver the visibility effect also depends on its
position spread, so the table understates sensitivity.)

## 4. Question to the founder (physical picture)

**Replace the gas in the arm without the core by a single ion held in a trap and cooled until it barely jiggles, so that even a very small push would set it
visibly moving. When the arcs of that arm pass it, does the ion ever start moving? If it does, which arm does the atom come out of, the ion's arm or the
other one?**

## 5. What stays open

Answered here:
- **TODO-4498-e** answered: no noticeable kick from the empty arm (§2).

New (4499):
- **TODO-4499-a** the no-readable-kick rule: the arcs of the arm without the core never give any receiver a kick larger than that receiver's own momentum
  spread, however cold the receiver; only the core's arm makes readable kicks (§3).
- **TODO-4499-b** the test: a cold, narrow-spread receiver (ultracold gas, or a ground-state trapped ion) in one arm, watched for recoil in coincidence with
  the exit arm (§3–§4); joins TODO-4498-d.
- **TODO-4499-c** founder question 4499 §4.
- **TODO-4499-d** the visibility condition: sub-spread exchanges in the empty arm still lower fringe visibility by the overlap of kicked and unkicked
  receiver states, multiplied over receivers; CPP's empty-arm exchanges must reproduce quantum mechanics' visibility (§3).

Re-scoped:
- **TODO-4498-b** stays open: his "no" is read (Claude's reading, convenient branch) toward the gentler side, conditional on TODO-4499-a and on his answer
  to 4499 §4.
- **TODO-4498-c** (the rate condition) now reads: readable bumps in arm B happen only when the core is in B, at arm B's weight times the single-path rate.
- **TODO-4498-d** (the test and search) gains the cold-receiver form (TODO-4499-b).

Carried unchanged: TODO-4498-a; TODO-4496-c (as re-scoped at 4498); TODO-4497-a, -d; TODO-4496-b, -d; TODO-4495-b, -c, -e; TODO-4494-a, -b, -c, -f; TODO-4493-a, -b, -d, -f; TODO-4492-b; 4492 (a), (c),
(d), (e), (g); 4491 (b), (c), (d), (e), (f); 4490 (c), (e); 4489 §8 (b), (c), (e), (g); 4488 §7 as carried at 4489 §8; 4481 (a), (c), (e); 4478 (a) and the 4478
§6 placement ruling; 4477 (g); 4464 (d); the 4478 §4 citation correction (todolist 4488, critic change 6). Bearings carried: 4419 item 4 and 4420 §5's "charge
in front, discharge in back."

## 6. Reply to the founder

Your "no" keeps CPP in line with quantum mechanics here, provided one condition holds, and you're right that a single dot on the screen tells nothing.

One clarification, though: the record I meant isn't in where the atom lands. It's in the gas atom that got bumped. If the bump is bigger than that gas atom's
own jiggle, the gas atom itself shows it was hit, whatever happens to the passing atom. So "never noticeable" needs this: the arcs in the arm without the core
must never push any gas atom harder than its own jiggle. With room-temperature gas that's easy, a quarter of the arcs' share. But a gas cooled to a millionth
of a degree, or a single trapped ion cooled until it barely jiggles, would notice a push thousands to tens of thousands of times smaller than the arcs'
share. The cleanest way to say your rule is: only
the core's arm ever makes a noticeable kick.

My question for you is in §4.

## 7. PD-008

- **Agreed:** no noticeable kick from the empty arm; a single dot tells nothing.
- **Marked:** the record sits in the receiver, not the landing spot (Claude's statement); the cold-receiver numbers (standard; script); the no-readable-kick
  rule as the cleanest form (Claude's reading). The branch convenient to Claude is reading his "no" as the gentler reading of 4498, which keeps CPP in line
  with quantum mechanics; his reason does not by itself establish it, and §4 tests it. §2 and §5 therefore keep TODO-4498-b open.
- **Not claimed:** novelty for the thermal or ground-state momentum spreads, or the readability condition; all are standard or on file.
- Nothing registered.
