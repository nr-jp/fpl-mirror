# LOG APPEND (merge into 04_SEASON_LOG.md; the Project file is read-only from chat sessions, so this file is the live log since 21 Nov)

## CURRENT STATE (1 Dec 2026, ~07:50 UTC by GitHub's clock, GW12 POST-MORTEM + GW13 DEADLINE in live chat, manager's "Run")

| Field | Value |
|---|---|
| OR | **1,164,782** after GW12 (prev 1,186,818). GW12 rank 3,668,180 |
| Total | **728**. GW12 52 (average 46, highest 115) |
| Top-10k cutoff | 825 after GW12. Gap **97** (83 after GW10, 93 after GW11). Rank 100k is 791. No.1 910 |
| Value / ITB | 101.5 incl. bank, ITB 0.4 (0.5 after the GW13 move) |
| FTs | 1 for GW13, used in the adopted branch, so 1 for GW14. Derive again from history.json |
| Chips | 5 left: FH1 (dies at the GW19 deadline, 2 Jan 2027), WC2, FH2, BB2, TC2. Stepped FH threshold goes into caesar.py at the GW16 run (10 -> 6 at GW17 -> 3 at GW18 -> 0 at GW19) |
| Next deadline | **GW13 Tue 1 Dec 18:30 UTC** (midweek). GW14 Sat 5 Dec 11:00 UTC. GW15 Sat 12 Dec |
| Squad (GW13, after the adopted move) | Trafford (LEE) 5.1, Leno (FUL) 4.5; Gabriel (ARS) 8.1, Calafiori (ARS) 5.8, Silva (BOU) 5.1, Diop (IPS) 3.8, Davis (IPS) 4.0; Tavernier (BOU) 6.9, Wirtz (LIV) 7.7, Groß (BHA) 6.4, Gomez (BHA) 5.1, Mbeumo (MUN) 7.7; Haaland (MCI) 15.7, Isak (LIV) 9.5, Barry (EVE) 5.7 |
| Pending instruction | GW13: Vuskovic (BHA) out, Silva (BOU) in, 1 FT, no hit, ITB 0.5. Haaland (C), Isak (VC). In `state/executed.json`, not yet confirmed |
| Overrides in force | 504 Vuskovic .40 / .85 (ankle); 427 Mbeumo .50 / .55 (benched GW12); 8 Calafiori .65 / .85 (hooked at half-time GW12); 12 Saka out to GW17; 31 Konsa .70 / .50; 173 Thomas .60 / .70; 391 Gvardiol .60 / .60. Removed: 426 B.Fernandes (sold) |
| Open work | Backtest GW5-12 still not done (failures 24, 25, now a month late). Upside term and captain leverage rule still not in the engine or 07. GW12 pool-wide check not run (no pool file saved on 27 Nov). Mbeumo (MUN) is the GW14 sale candidate: Gibbs-White (NFO) +3.4 or Ødegaard (ARS) +3.2 for him today |

## GW12 POST-MORTEM (Tue 1 Dec, scored a day late, in the deadline session)

Mirror 05:00 UTC at clone (2h35m old), forced with `trigger/ping` (commit 8ad600c), fresh pull 07:35:36 UTC. bonus_added true on all three GW12 days, data_checked true, leagues Updated. FINAL.

```
GW12 POST-MORTEM (locked: yes)
Score 52 | GW rank 3,668,180 | OR 1,164,782 (prev 1,186,818) | GW average 46 | highest 115 | 10k cutoff 825 (gap 97)
```

Executed as adopted, 27 Nov 16:30 UTC: Wirtz (LIV) 7.5 and Isak (LIV) 9.4 in for B.Fernandes (MUN) 11.6 and McBurnie (HUL) 5.5, 2 FTs, no hit, no chip. Tavernier (C), Haaland (VC). XI as set.

Player lines (`live/gw12.json`): Trafford (LEE) 7 (90, CS in LEE 3-0 COV, bps 32). Calafiori (ARS) 0 (45, yellow, off at half-time, ARS 2-2 MCI). Gabriel (ARS) 1 (90, 2 conceded). Vuskovic (BHA) 1 (43, off injured, ankle). Mbeumo (MUN) 1 (45 as a sub, benched, MUN 0-4 BRE). Groß (BHA) 2 (90). Wirtz (LIV) 7 (88, assist, 2 bonus). Tavernier (BOU) (C) 10 x2 = 20 (90, goal, 3 bonus, bps 38). Gomez (BHA) 2 (66). Haaland (MCI) (VC) 9 (90, goal, 3 bonus). Isak (LIV) 2 (90). Bench: Leno (FUL) 2, Barry (EVE) 2, Diop (IPS) 1, Davis (IPS) 9 (goal). Bench 14.

Reconciliation: 52 == picks entry_history; 728 == 676 + 52. PASS.

Captain: Tavernier 20 vs best owned Tavernier 20 vs template Haaland 18. +2 on the field's captain. First use of the leverage rule, and it paid, by 2.

The transfers: in-legs Wirtz 7 + Isak 2 = 9; out-legs B.Fernandes 4 (90) + McBurnie 12 (83) = 16. -7 on the week. McBurnie has now scored 12, 13, 12 in three of his last four. Six-GW call, one week in; stays open.

Model check (registered 27 Nov, actual minus predicted): Trafford +1.9, Leno -1.0; Vuskovic -3.5, Gabriel -2.9, Calafiori -3.2, Diop -2.0, Davis +6.1; Tavernier +4.5, Groß -3.1, Gomez -2.4, Wirtz +2.7, Mbeumo -3.1; Haaland +3.3, Isak -3.0, Barry -2.1. Position means: GK +0.45, DEF -1.1, MID -0.3, FWD -0.6. XI with C predicted 56.5, actual 52. Three of the misses are minutes (Calafiori 45, Vuskovic 43, Mbeumo benched). Pool-wide check NOT run: the 27 Nov session saved no pool file (lesson 27 broken). No parameter change.

Field (event 12): 128,733 WC, 218,874 FH, 63,490 TC, 162,089 BB. Most captained Haaland. Top scorer Longstaff (LEE) 19.

**Process failure 26 (found 1 Dec): 265 of 578 element summaries carried stale GW12 rows** (0 minutes for players who played 90: B.Fernandes, Konsa, Gvardiol, Raya). Cause: `mirror.py` only does the full pull when a run lands in the 04:xx UTC hour, and GitHub's scheduler skipped that hour on 29 Nov, 30 Nov and 1 Dec. The engine's minutes layer reads those rows, so every unowned player looked benched last week. **Fixed in the workflow (commit 91ca30a):** full pull whenever the last one is over 20 hours old, or when `trigger/ping` contains the word FULL. Full pull landed 07:38:13 UTC (mirror commit 78c39ad), 0 of 578 disagree with `live/gw12.json`. All GW13 numbers below are from that pull. Whether earlier runs (21 Nov, 27 Nov) carried stale rows is not known.

**Process failure 27 (27 Nov to 1 Dec): no session between the GW12 deadline and 11 hours before the GW13 deadline.** Post-mortem, run and presser scan in one session for the third gameweek running. The backtest has not started.

## GW13 DEADLINE (Tue 1 Dec, ~07:35 to 07:50 UTC, carries the mid-GW run)

News (mirror news_log since 27 Nov + web, Mon 30 Nov and Tue 1 Dec). **Vuskovic (BHA): ankle, off 43 min v NEW. Hürzeler: "It doesn't look great". FPL 75%.** Predicted XIs at BOU split (Sports Mole in; Premier League News Now out, Struijk and Svoboda). Dunk a doubt, Boscagli banned, Wieffer ankle. Override .40 / .85. **Mbeumo (MUN): benched v BRE by Pochettino as a tactical call (Dorgu and Amad wide), on at half-time.** Second signal in two league games under him (21 minutes at LIV). FourFourTwo: sell. Override .50 / .55. **Calafiori (ARS): booked, off at half-time v MCI, Hincapie on.** Predicted XIs at BRE 5 to 3 for Calafiori. Override .65 / .85. Gabriel starts in every XI. Rice (ARS) dead leg, 75%. Arteta banned from the touchline. Haaland (MCI) starts v LEE in every XI; Cherki dropped from the squad v ARS; Semenyo not yet back. Isak and Wirtz (LIV) start v SUN in every XI; Gakpo, Ekitike out. Tavernier (BOU) starts; Kluivert banned. Groß and Gomez (BHA) start in every XI. Trafford (LEE) starts at MCI. E.Le Fée (SUN) out to 13 Dec. No flag on Barry, Leno, Diop, Davis.

Prices since 27 Nov (owned): Wirtz 7.5 -> 7.7, Isak 9.4 -> 9.5, Tavernier 6.8 -> 6.9, Groß 6.4, Vuskovic 5.4 (rises); Calafiori 5.8, Mbeumo 7.7, Diop 3.8 (falls).

```
GW13 DEADLINE: 10h 40m to Tue 1 Dec 18:30 GMT
OR 1,164,782 | 10k cutoff gap 97 (728 v 825) | Value 101.5 | ITB 0.4 | FTs 1 | Chips left FH1, WC2, FH2, BB2, TC2
Pool: full, 578 element summaries (all fresh), 675 projected

HOLD value over 6: 288.1 (GW+0 55.9). p_start: Vuskovic .40, Mbeumo .50, Calafiori .65, Isak .98, rest 1.00.

BRANCH TABLE (caesar.py, 07:38 UTC mirror, horizon 6, 1 FT, bank 0.4)
chip  mv hit bank      D   GW0  moves
NONE   2   4    1   +5.5  57.9  IN Hill (BOU), Silva (BOU) | OUT Calafiori (ARS), Vuskovic (BHA) | ITB 0.4
NONE   1   0    1   +4.7  57.0  IN Silva (BOU) | OUT Vuskovic (BHA) | ITB 0.5
NONE   0   0    2   +0.0  55.9  HOLD
FREE HIT: +1.5 v 10.0 -> hold.  TC / BB: set 1 spent.
CHIP WINDOW GW13-19 captain / bench (current squad): 13:6.5/12.1 14:7.0/11.5 15:7.0/12.6 16:7.3/9.5 17:7.1/11.0 18:6.8/11.8 19:6.3/10.0
```

**ADOPT: Silva (BOU) 5.1 for Vuskovic (BHA) sell 5.2. 1 FT, no hit, ITB 0.5. No chip.**
Why: Vuskovic is a .40 start with an ankle his manager says does not look great, and Silva (52 pts, 90 minutes every week, BHA (h), HUL (h), ARS (a), COV (h) next) is the best defender under 5.5 over 6. The in-leg does not rest on the ankle: with Vuskovic at .90 the engine still buys Silva, for Calafiori, at +4.0. The hit row is 0.8 higher, inside noise. No hit.
CLOSE CALL: De Cuyper (BHA) for Vuskovic was second at +4.5 (ITB 0.0). Went Silva: higher on the table and leaves 0.5 for the Mbeumo sale.

Forced probes. Mbeumo out: Gibbs-White (NFO) +3.4; Ødegaard (ARS) +3.2; Ødegaard + Silva for Diop + Mbeumo with a hit +5.8. All below the Vuskovic row on one FT, so Mbeumo is the GW14 question. His slot is priced near zero either way (HOLD 287.7 at p .30, 292.3 at p .90, same top row both times) because he is on the bench. Calafiori out: Silva +4.0. Vuskovic at .90: Silva for Calafiori +4.0.

**CAPTAIN: Haaland (MCI) v LEE (h) Wed 19:30, 6.5 (76% own). VC Isak (LIV) v SUN (h) Wed 19:30, 5.4 (30% own).** Leverage rule (differential inside 1.0 of Haaland): Isak trails by 1.1, Tavernier by 1.4. Does not fire. Haaland.

XI 3-4-3: Trafford (LEE) 3.8; Gabriel (ARS) 4.8, Silva (BOU) 3.9, Calafiori (ARS) 2.8; Tavernier (BOU) 5.1, Wirtz (LIV) 4.8, Groß (BHA) 4.3, Gomez (BHA) 3.8; Haaland (MCI) 6.5 (C), Isak (LIV) 5.4, Barry (EVE) 4.0. XI with C 55.7.
Bench: 1) Davis (IPS) 3.0 2) Diop (IPS) 2.9 3) Mbeumo (MUN) 2.6, GK Leno (FUL) 3.6.
XI note: the engine's XI has Davis (3.0) for Calafiori (2.8). Started Calafiori by hand: he is worth about 4.3 when he starts and a 0-minute Calafiori auto-subs to Davis, which the engine does not model. About +0.5.

Registered GW13 predictions (07:38 UTC mirror, adopted branch): as the XI and bench above; Vuskovic 1.5 if held. `state/run_gw13.json` and `state/pool_gw13_slim.json` (343 players) saved in this commit.

Lesson 36: the mirror's `fetched_at` being fresh says nothing about the element summaries. Check a sample of last-GW summary rows against `live/gwN.json` before the engine runs; the daily full pull can be skipped for days.

Next: GW13 ends Thu 3 Dec (TOT v FUL 20:00). GW14 deadline Sat 5 Dec 11:00 UTC. One session Fri 4 Dec: GW13 post-mortem, then the GW14 run with 1 FT and Pochettino's Newcastle XI in hand for the Mbeumo call. The backtest needs its own message in the 5 to 12 Dec gap (lesson 35).

## 27 Nov session (GW11 POST-MORTEM + GW12 DEADLINE), condensed 1 Dec. Full text in this file's git history (commit 044b7cc)

GW11: 28 (average 35, highest 106), GW rank 8,691,325, OR 1,186,818, cutoff 769 (gap 93). HOLD executed, Haaland (C) 4, Tavernier (VC) 8, McBurnie 13 on the bench (bench 16). Model check: GK -1.6, DEF -3.3, MID -0.8, FWD +0.9; XI predicted 58.8, actual 28. Pool-wide nailed: GK +0.51, DEF -0.15, MID +0.42, FWD -0.33; Spearman 0.14 (GW9 0.19, GW10 0.27), MAE 2.54. Lesson-22 MID trigger closed, did not fire. Failure 25: no session 21 to 27 Nov, backtest not done.

GW12 run (27 Nov 16:14 UTC mirror, 2 FTs, bank 0.2): Wirtz + Isak for B.Fernandes + McBurnie +4.9 (adopted, no hit); Ødegaard + Isak + Silva for McBurnie + Davis + B.Fernandes +5.8 with a hit; Hill for Calafiori +2.1; HOLD 0.0. Bruno had a virus (override .40 / .90); the sale still cleared at .95 (+2.5). Captain Tavernier 5.5 over Haaland 5.7 on the leverage rule, by hand. Registered GW12: Trafford 5.1; Vuskovic 4.5, Gabriel 3.9, Calafiori 3.2; Tavernier 5.5 (C), Groß 5.1, Gomez 4.4, Wirtz 4.3, Mbeumo 4.1; Haaland 5.7, Isak 5.0; bench Barry 4.1, Diop 3.0, Davis 2.9, Leno 3.0. Lesson 35: model work needs its own message on a non-deadline day.

## GAMEWEEK HISTORY rows to merge

| GW | Pts | GW rank | OR | Avg | 10k cutoff | Value | Transfers | Hits | Captain | Chip |
|---|---|---|---|---|---|---|---|---|---|---|
| 11 FINAL | 28 | 8,691,325 | 1,186,818 | 35 | 769 | 101.4 | 0 (rolled to 2) | 0 | Haaland (4) | none |
| 12 FINAL | 52 | 3,668,180 | 1,164,782 | 46 | 825 | 101.5 | 2 (Wirtz, Isak for B.Fernandes, McBurnie, 27 Nov) | 0 | Tavernier (20) | none |
| 13 (adopted 1 Dec, not yet confirmed) | | | | | | | 1 (Silva for Vuskovic) | 0 | Haaland | none |

## MODEL SCORECARD rows to merge

| GW | Pred XI (C) | Actual | GK err | DEF err | MID err | FWD err | Captain: pick / best owned / Haaland |
|---|---|---|---|---|---|---|---|
| 11 | 58.8 | 28 | -1.6 | -3.3 | -0.8 | +0.9 | Haaland 4 / McBurnie 26 (bench) / Haaland 4 |
| 12 | 56.5 | 52 | +0.45 | -1.1 | -0.3 | -0.6 | Tavernier 20 / Tavernier 20 / Haaland 18 |
| 13 | 55.7 | | | | | | Haaland / / |

Log updated: yes (this file).
