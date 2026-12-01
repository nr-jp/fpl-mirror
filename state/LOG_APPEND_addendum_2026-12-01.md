# LOG APPEND ADDENDUM, 1 Dec 2026 (merge under GW13 DEADLINE in state/LOG_APPEND.md)

## Challenge 1: "I'm burning a transfer to swap two defenders who are playing each other."

Mapped to the input it tests, Vuskovic's start probability, and re-run on the same 07:38 UTC mirror:

| Vuskovic (BHA) state | override | Silva (BOU) for Vuskovic, D over 6 | best 1-move row |
|---|---|---|---|
| Fit, starts Wed | .90 / .95 | about +3.6 (from the 2-move row less the Calafiori leg) | Silva for Calafiori +4.0 |
| Misses GW13 only | 0 / .90 | +4.1 | Silva for Vuskovic +4.1 |
| As adopted | .40 / .85 | +4.7 | Silva for Vuskovic +4.7 |
| Out to GW16 | 0, out_until_gw 16 | +9.8 | Silva for Vuskovic +9.8 |

The challenge is right about GW13: same match, and only about 1.1 of the +4.7 lands this week. The rest is GW14-18 (BOU: HUL (h), ARS (a), COV (h); BHA: NFO (a), EVE (h)). Rolling to Friday costs that 1.1 and reaches the same squad with the same two transfers. Call stands: Silva for Vuskovic.

Not priced by the engine: the branch table compares a move against never making it, not against making it next week. Known limit, add to 07.

## Challenge 2: "Mbeumo third on the bench sounds crazy."

**The manager was right and the input was wrong. Process failure 28:** override 427 was cut to .50 / .55 from the GW12 benching and one FourFourTwo line, without reading the predicted XIs for NEW v MUN. All eight start him (SI, Extra Time Talk, Ladbrokes, Khel Now, Premier League News Now, False 9, Brit Brief, Stats Zone). Corrected to **.75 / .65**.

Re-run (same mirror): Mbeumo 3.69 (was 2.65), horizon 20.9 (was 17.6). HOLD 288.6. Branch table unchanged: Silva for Vuskovic +4.7, hit row +5.5, FH +1.4. Mbeumo sale: Gibbs-White (NFO) +3.0 (was +3.4).

XI: the engine has Mbeumo 3.69 a hair under Gomez 3.77, first on the bench. Started by hand on the same auto-sub reasoning as Calafiori: a 0-minute Mbeumo is replaced by Gomez, so his slot is worth about 4.2 against Gomez's 3.8, and he has the ceiling Gomez does not.

**Revised XI 3-4-3:** Trafford (LEE) 3.8; Gabriel (ARS) 4.8, Silva (BOU) 3.9, Calafiori (ARS) 2.8; Tavernier (BOU) 5.1, Wirtz (LIV) 4.8, Groß (BHA) 4.3, Mbeumo (MUN) 3.7; Haaland (MCI) 6.5 (C), Isak (LIV) 5.4 (VC), Barry (EVE) 4.0. XI with C 55.6. **Bench: 1) Gomez (BHA) 3.8 2) Davis (IPS) 3.0 3) Diop (IPS) 2.9, GK Leno (FUL) 3.6.**

Registered GW13 prediction for Mbeumo is now 3.7 at p .75 (supersedes 2.65 at .50 in `state/pool_gw13_slim.json` and `state/run_gw13.json`, which were not re-pushed). The MUN, ARS and BHA rows of the pool file are otherwise unchanged.

Lesson 37: a minutes cut on a benching needs the next fixture's predicted XIs read before it goes into the overrides, the same check a start gets. A benching plus one pundit line is half the evidence.

Hürzeler's pre-Bournemouth presser is later on 1 Dec. No word on Vuskovic at the time of this addendum. No outcome of it flips the in-leg.
