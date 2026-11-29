# The Turn and the Coin: the Founder Answers 4501 §4 — Bob's Photon Itself Turns, Since a Record Outside Reality Would Be Invisible to Reality — and Takes Up Why No Code Can Be Sent: the Local Result Is Random. Right, With Two Additions: the Choice of Axis Does Not Show Either, Because Bob's Photon Averaged Over Alice's Random Result Is the Same for Every Axis (Script); and the Nexus Record of R-A4-JOBS Acts, So by His Own Argument It Is Part of Reality, and "the Photon Turns" and "the Record Changes" Are One Event Described Two Ways. Nothing Registered

**Patch:** 4502. **Date:** 28 November 2026. **Session:** 244 (foundations with QM).
**Answers:** 4501 §4 (his reply: `founders_voice/4502_something_actually_changes.md`, verbatim). Bears on TODO-4501-a, -b; TODO-4500-a, -e.
**Reads against:** 4501 §2–§3 (and the 4501 critic's change 4: Bob's conditional polarization becomes linear at right angles to Alice's result); R-A4-JOBS
(4490: the Nexus synchronizes the Moment and updates the shared vector); THEO-QM-5 (`theorem-registry.md`).
**Script:** `series_standard_model/code/4502_why_no_code.py` (PASS; standard quantum mechanics, not a test of CPP).
**Status:** reading only. Nothing registered.

## 1. His answer

"Yes, this is exactly what I was getting at. I think something actually does change. A record in a register that does not reflect reality is invisible to
reality, almost as a tautology - Things that affect reality show up in reality, things that are stored in places outside of reality do not show up in
reality." On the code to a distant ship: "I thought you could just set your polarizer locally to the x or y axis and have a code set up to measure a stored
entangled photon". "I think your point is that you really don't know what the code is going to be -x or +x when you do the polarization of your local
laboratory photon".

## 2. Why no code (standard physics)

Right. Alice chooses her polarizer's axis; she does not choose whether her photon passes or is blocked. That comes out half and half at random (script,
part 1, "prob 0.50"). Bob's photon, at the Moment of her result, becomes a definite linear polarization at right angles to it (script, part 1, purity 1.00)
— the turn he proposes. But Bob cannot tell which of the two it turned to: one measurement of one photon cannot find its polarization, and Alice's
result reaches him no faster than light. She could not choose it, so no code rides on it.

His own case, choosing the x or the y axis as the code, fails at once: a polarizer along x and one along y make the same measurement with pass and blocked
swapped, so Bob's photon ends along x or y, half each, either way.

Two additions and a note on notation:
- **The axis does not show either.** One could hope to signal by the choice of axis rather than the result: Alice measures along 0° for "yes", along 45°
  for "no". That fails too. Averaged over her random result, Bob's photon is the same unpolarized mixture whichever axis she picks, and the same as if she
  does not measure (script, part 2: the four matrices are identical). The two members of any axis average to the same thing. No measurement Bob can make on
  his photon alone separates "turned to 0° or 90°, half each" from "turned to 45° or 135°, half each", and he cannot copy his single photon to try several
  measurements (the no-cloning theorem).
- **What a chosen result would do.** If Alice could force her result, Bob's pass rate would follow her choice — all or none at a polarizer matched to her
  axis (script, part 3) — and the code would work. So no-signalling rests on the randomness of her result, together with the averaging in the first point.
- **Notation.** In the notation of THEO-QM-5 the two results are +1 (pass) and −1 (blocked); his "+x or −x" is read that way. For a polarizer, the −1
  result means the photon left polarized along y.

```
WHY NO CODE (Patch 4502), state |psi->
(1) Bob's photon after Alice's result:
    Alice axis  0 deg, result pass  (prob 0.50): Bob's photon linear at  90.0 deg, purity 1.00
    Alice axis  0 deg, result block (prob 0.50): Bob's photon linear at   0.0 deg, purity 1.00
    Alice axis 45 deg, result pass  (prob 0.50): Bob's photon linear at 135.0 deg, purity 1.00
    Alice axis 45 deg, result block (prob 0.50): Bob's photon linear at  45.0 deg, purity 1.00
(2) Bob's photon averaged over Alice's random result (density matrix):
    Alice does not measure:  [[0.5, 0.0], [0.0, 0.5]]
    Alice axis  0 deg:        [[0.5, 0.0], [0.0, 0.5]]
    Alice axis 45 deg:        [[0.5, 0.0], [0.0, 0.5]]
    Alice axis 30 deg:        [[0.5, 0.0], [0.0, 0.5]]
(3) If Alice could choose her result (axis 0 deg), Bob's pass rate at 0 deg and at 90 deg:
    Alice forces pass : Bob passes 0.00 at 0 deg, 1.00 at 90 deg
    Alice forces block: Bob passes 1.00 at 0 deg, 0.00 at 90 deg
PASS - Bob's photon turns with Alice's result, but averaged over her random result it is the same for every axis; a chosen result would signal
```

This answers TODO-4501-a in standard quantum mechanics (Claude's statement; he takes up the randomness half): the turn changes which of Bob's photons pass, run by run, in step with Alice's results; it cannot change
how many, because her results are random and the two members of any axis average alike. In CPP the condition is met only if the Nexus update reproduces the conditional state with results random in the Born-rule proportion,
which TODO-4502-a asks.

## 3. The tautology (Claude's statement)

His reason for "something actually does change" is that a record "stored in places outside of reality" would not "show up in reality". That holds for a
record with no effects. The record of R-A4-JOBS is not of that kind: the Nexus updates the shared vector and returns it each Moment as each CP's input
(R-A4-JOBS; 4489), so it enters what Bob's photon does at his polarizer. So the "record only" reading of 4501 §4 was never a record outside reality; it shows up in reality exactly where the
"turn" reading does — in the comparison of Alice's and Bob's lists — and nowhere else. The two make the same predictions (4501 §3). Carried through, his
argument says the same: a record that acts is part of reality, so in CPP the record changing and Bob's photon turning are one event, described two ways.
An experiment would separate them only if Bob's photon held a state apart from the shared vector that could be read before it met the polarizer; no
experiment does. The "turn" description matches the conditional state of standard quantum mechanics (§2).

## 4. Question to the founder (physical picture)

**Alice's photon reaches her polarizer and is either passed or blocked, half the time each, and that randomness is what keeps the code from working. On a
single run, in your picture, what decides whether her photon passes or is blocked?**

## 5. What stays open

Answered here:
- **TODO-4501-b** answered: Bob's photon itself turns (his statement), described as the conditional state becoming definite (§2–§3).
- **TODO-4501-a** answered in part (standard quantum mechanics, §2; for CPP it rests on TODO-4502-a).

New (4502):
- **TODO-4502-a** the source of the randomness: no-signalling in standard quantum mechanics rests on Alice's result being random, half and half,
  independent of anything Bob can see, and on the two members of any axis averaging alike; whether CPP's Nexus update gives Alice's result that randomness,
  and what decides a single run (§4); bears on the superdeterminism series and
  on whether CPP's update is deterministic.
- **TODO-4502-b** founder question 4502 §4.

Re-scoped:
- **TODO-4500-a** (three readings): his choice of the instant turn is now stated (4502 §1), as a description, the bare-ledger reading predicting alike
  (§3); its 4500 costs carried as at 4501.
- **TODO-4500-e** stays open for the colliding pair's momentum; the photon case answered by TODO-4501-a (in part) and -b; TODO-4501-a's momentum analogue
  for the colliding pair carried here, open.

Carried unchanged: TODO-4500-b, -c, -d, -f; TODO-4499-a, -b, -d; TODO-4498-a, -b, -c, -d; TODO-4497-a; TODO-4497-d (as re-scoped at 4501); TODO-4496-b, -c (as re-scoped at 4498), -d;
TODO-4495-b, -c, -e; TODO-4494-a, -b, -c, -f; TODO-4493-a, -b, -d, -f; TODO-4492-b; TODO-4364-PREFFRAME (as re-scoped at 4501); 4492 (a), (c), (d), (e), (g);
4491 (b), (c), (d), (e), (f); 4490 (c), (e); 4489 §8 (b), (c), (e), (g); 4488 §7 as carried at 4489 §8; 4481 (a), (c), (e); 4478 (a) and the 4478 §6 placement
ruling; 4477 (g); 4464 (d); the 4478 §4 citation correction (todolist 4488, critic change 6). Bearings carried: 4419 item 4 and 4420 §5's "charge in front,
discharge in back."

## 6. Reply to the founder

Yes. Alice chooses her polarizer's axis but not her result; whether her photon passes comes out half and half at random. Bob's photon turns at that
Moment to the polarization at right angles to her result, but he cannot tell which without her result, and she could not choose it. Your own code, x axis
or y axis, fails at once: those are the same measurement with pass and blocked swapped.

Two things to add. Choosing the axis doesn't work as a code either: averaged over Alice's random result, Bob's photon looks the same whichever axis she
uses, and the same as if she does nothing, and he can't copy his one photon to test it several ways. And if Alice could force her result, the code would
work; the randomness of her result is what stops it. I read your "+x or −x" as the two results, pass and blocked.

On "something actually changes": I agree that's a fair way to describe it, and it matches the standard account of what happens to Bob's photon. But the
Nexus's record isn't outside reality, since it decides what Bob's photon does at his polarizer. By your own argument, a record that acts is part of reality,
so "the photon turns" and "the record changes" are one event described two ways; both show up in the comparison of the two lists, and no experiment
separates them.

My question for you is in §4.

## 7. PD-008

- **Agreed:** why no code: the local result is random (Claude's 4501 statement, which he takes up; standard).
- **Marked:** the axis-averaging point and the chosen-result case (standard; script); the reading of his tautology (Claude's statement).
  The branch convenient to Claude is treating "the photon turns" and "the record changes" as one prediction, which keeps CPP in line with quantum
  mechanics; his "something actually does change" may intend a difference an experiment could find, and §4 moves to where it could: the source of the
  randomness.
- **Not claimed:** novelty for no-signalling, the no-cloning theorem, or the conditional state; all are standard.
- Nothing registered.
