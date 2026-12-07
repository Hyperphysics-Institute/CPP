# Turn, Not Measure: the Founder Asks Whether the Quartz Is a Kind of Measurement That Orients Bob's Photon, After Which Alice and Bob Get the Expected Orthogonal Polarization, the Question Being Where the Information Is Stored. Yes to the Last; Partly to the First Two: the Quartz Acts on Bob's Photon by Turning Whatever Polarization Arrives, Picking None — the "Non-Measuring Action" He Named at 4508 — and the Pair Keeps Its Full Matching at Every Angle (CHSH 2.83); a Measurement Would Keep It Only Along One Axis and Lose It at 45° From That Axis (Script). With the Quartz the Results Come Out Parallel. Nothing Registered

**Patch:** 4509. **Date:** 7 December 2026. **Session:** 244 (foundations with QM).
**Answers:** 4508 §5, as his question back (his message: `founders_voice/4509_quartz_as_measurement.md`, verbatim). Bears on TODO-4508-a.
**Reads against:** 4508 §4 (Bob's photon alone has no plane before Alice measures; the plate changes the pair) and his 4508 words ("non-measuring action";
"of the same polarization, rather than being opposite"); 4507 §2 (the rotator turns neither hand into the other; a half-wave plate differs); 4503 §3 (a
polarizer passes whole or absorbs whole); 4501 §2 (CHSH); 4506 §3 (Kwiat et al. 1995).
**Script:** `series_standard_model/code/4509_turn_not_measure.py` (PASS; standard quantum mechanics, not a test of CPP).
**Status:** reading only. Nothing registered.

## 1. His question

"Is this what is happening?" "Bob's photon goes through the quartz, which is essentially a type of measurement." "Bob's photon is oriented however the quartz
orients it." "Alice measures it, and then Bob measures it, and they both come out with the expected orthogonal polarization." "You are asking where the
information for this transaction is being stored." At 4508 he had called the plate a "non-measuring action" and said the two photons came out "of the same
polarization, rather than being opposite".

## 2. The answer (standard physics; script)

- **Where the information is stored: yes, that is the question** (4508 §5; TODO-4508-a).
- **The quartz is not a measurement in the sense of having outcomes.** (At 4508 he called the plate a "non-measuring action" and said the results come out
  the same, not opposite; "a type of measurement" here is read as "an interaction that acts on and orients the photon", and "orthogonal" as either the
  no-quartz case or a slip.) A measurement has outcomes: a polarizer passes a photon whole or absorbs it whole (4503 §3), and which one happened is left on
  record. The quartz has no outcomes. Every photon passes, whatever its polarization, and each is turned by the same 90°; nothing is picked and nothing is
  recorded.
- **The quartz orients Bob's photon only in the sense of turning it.** It turns whatever arrives by 90° and does not set it to a plane. Bob's photon, taken
  by itself, is unpolarized before the quartz and after it (4508 §4).
- **The test that tells them apart.** If the quartz set Bob's photon to a definite plane (as a measurement would) and then turned it, the pair would still
  match along that one axis, but the match at 45° from that axis would vanish, and the pair would fall to or below Bell's bound, whatever axis was measured.
  The record need not be read: any interaction that leaves which-plane information anywhere does this. With the quartz turning without picking, the pair
  keeps full matching at every matched angle and its CHSH value stays at 2.83 (script). Entangled-photon sources use wave plates (like the rotator, they act
  on every photon and pick no outcome) to set which pair state they send, and the pairs still exceed Bell's bound by over 100 standard deviations (Kwiat et
  al., Phys. Rev. Lett. 75, 4337 (1995)).
- **The results.** Without the quartz, at matched angles, the two come out at right angles (orthogonal). With the quartz in Bob's path, they come out
  parallel, at every matched angle (4506 §3; 4507 §3; script).

```
TURN OR MEASURE (Patch 4509)
    (T) quartz turns Bob's photon      E matched 0/22.5/45: +1.000 +1.000 +1.000   CHSH |S| 2.828   Alice alone at 45: 0.500
    (M) quartz measures, then turns    E matched 0/22.5/45: +1.000 +0.500 +0.000   CHSH |S| 1.414   Alice alone at 45: 0.500
PASS - a turn keeps the pair's full matching (S = 2.83); a measurement would lose it at 45/45 (S <= 2)
```

So the sequence is: Bob's photon goes through the quartz and is turned, without being given a plane; then Alice and Bob measure, and at matched angles their
results come out parallel. The question stands as 4508 §5 put it: what in Bob's photon the quartz turned, given that it had no plane of its own yet, and
where that turn is kept.

## 3. Question to the founder (physical picture)

**When you wrote "a type of measurement", did you mean an interaction that turns Bob's photon without picking a plane? If so: the quartz lets every photon
through and turns each one by 90°, whatever its polarization, without picking one plane over another; after it, the pair still matches fully at every
angle. A polarizer, by contrast, passes or absorbs each photon whole. In your picture, what does the quartz do to the DP-arcs of Bob's photon that turns them
without settling them into one plane, and where is that turn kept until Alice measures?**

## 4. What stays open

Answered here:
- **His question** answered: the information question, yes; the quartz as a measurement, partly — it acts on Bob's photon and orients it only in the sense
  of turning it, picking no plane, and the pair keeps full matching (§2; script); the results with the quartz come out parallel.

New (4509):
- **TODO-4509-a** founder question 4509 §3 (whether "measurement" meant a non-picking interaction; what the quartz does to Bob's photon's DP-arcs that turns
  them without settling them into one plane, and where the turn is kept until Alice measures); joins TODO-4508-a.

Re-scoped:
- **TODO-4508-a** (where the turn is kept) gains: the quartz has no outcomes; it turns without picking, and the pair keeps full matching at every angle
  (CHSH 2.83), which a measuring quartz could not do.

Carried unchanged: TODO-4506-a (as re-scoped at 4508), -b, -c (as re-scoped at 4508); TODO-4505-b (as re-scoped at 4506); TODO-4504-a (as re-scoped at 4505),
-c (as re-scoped at 4505), -d; TODO-4502-a (as re-scoped at 4505); TODO-4501-a (in part; its momentum analogue under TODO-4500-e); TODO-4500-a (as re-scoped
at 4506), -b, -c, -d, -e (as re-scoped at 4502), -f; TODO-4499-a, -b, -d; TODO-4498-a, -b, -c, -d; TODO-4497-a; TODO-4497-d (as re-scoped at 4501);
TODO-4496-b, -c (as re-scoped at 4498), -d (as re-scoped at 4506); TODO-4495-b, -c, -e; TODO-4494-a, -b, -c, -f; TODO-4493-a, -b, -d, -f; TODO-4492-b;
TODO-4364-PREFFRAME (as re-scoped at 4506); 4492 (a), (c), (d), (e), (g); 4491 (b), (c), (d), (e), (f); 4490 (c), (e); 4489 §8 (b), (c), (e), (g); 4488 §7 as
carried at 4489 §8; 4481 (a), (c), (e); 4478 (a) and the 4478 §6 placement ruling; 4477 (g); 4464 (d); the 4478 §4 citation correction (todolist 4488, critic
change 6). Bearings carried: 4419 item 4 and 4420 §5's "charge in front, discharge in back."

## 5. Reply to the founder

Your last point is right: I'm asking where the information is stored. On the first two, a sharpening rather than a reversal: in 4508 you called the quartz a
non-measuring action, and that is right.

The quartz has no outcomes. A polarizer passes a photon or absorbs it, and which one happened is on record. The quartz lets every photon through, whatever its
polarization, and turns each by the same 90°. So it orients Bob's photon only in the sense of turning it; it doesn't give it a plane, and Bob's photon on its
own is still unpolarized afterward.

There's a test that tells the two apart. If the quartz set Bob's photon to a definite plane and then turned it, the pair would still match along that one
axis, but at 45° from that axis the match would vanish, and the pair would drop to Bell's limit or below. With a quartz that turns without picking, the pair
keeps full matching at every angle, well past Bell's limit; labs that set the pair state with wave plates on entangled sources still find the pair past
Bell's limit.

With the quartz in Bob's path, the results come out parallel at matched angles, as you said at 4508; orthogonal is what you get without it.

My question for you is in §3.

## 6. PD-008

- **Agreed:** the question is where the information is stored (his statement); the quartz is a non-measuring action (his 4508 statement).
- **Marked:** reading "a type of measurement" as an orienting interaction (Claude's reading, asked in §3); the quartz has no outcomes and gives no plane;
  the turn-or-measure test; parallel with the quartz (standard; script; cited). §3 asks what the quartz does to the DP-arcs and where the turn is kept,
  offering no mechanism.
- **Not claimed:** novelty for unitary versus projective operations, or the CHSH test; all are standard.
- Nothing registered.
