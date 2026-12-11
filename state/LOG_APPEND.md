# LOG APPEND (merge into 04_SEASON_LOG.md at the top of the next session)

## CURRENT STATE (11 Dec 2026, ~20:45 UTC, GW14 POST-MORTEM + GW15 DEADLINE, manager's "run")
- OR **1,082,841** after GW14 (prev 985,212). GW14 rank 6,421,402. Total **828**. GW14 45 (average 48, highest 122).
- Top-10k cutoff 934 after GW14. Gap **106**.
- Value 102.0, ITB 0.3 (0.0 after the GW15 move). FTs: 1 for GW15, used, so 1 for GW16.
- Chips: FH1 (dies GW19 deadline Sat 2 Jan 2027), WC2, FH2, BB2, TC2. No blank or double GW15-19 in fixtures.json (checked 11 Dec).
- Pending instruction: Mbeumo (MUN) -> Gibbs-White (NFO) 8.0, Haaland (C), Isak (VC). In `state/executed.json`, not yet confirmed.
- Overrides in force: 391, 12, 173, 31, 427 Mbeumo .85/.80. Removed 11 Dec: 68, 379, 411 (expired), 8 Calafiori (sold).
- Pipeline: `nr-jp/fpl-mirror` attached with push via add_repo on 11 Dec; direct git push works again. GitHub MCP tool failed (header error). Projects log not rewritten this session (file too large to re-send inline); this file is the record until merged.

## GW14 POST-MORTEM (11 Dec, four days late; bonus lock true 5-6 Dec, leagues Updated)
GW14 POST-MORTEM (locked: yes)
Score 45 | GW rank 6,421,402 | OR 1,082,841 (prev 985,212) | GW average 48 | highest 122 | 10k cutoff 934 (gap 106)
Executed as adopted: Hill (BOU) 5.8 in for Calafiori (ARS) 5.6, 09:41 UTC 5 Dec, 1 FT, no hit, no chip.
Player lines: Trafford 2; Hill 1, Gabriel 10 (goal, 2 bonus), Silva 1; Groß 3, Wirtz 2 (82), Tavernier 2 (75), Mbeumo 2 (75, started); Haaland (C) 6 x2 = 12 (goal), Isak 2 (63), Barry 8 (goal, 2 bonus). Bench: Leno 2, Gomez 3, Diop 1, Davis 1 (bench 7).
Reconciliation: 45 == picks entry_history; 828 == 783 + 45. PASS.
Captain: Haaland 12 v best owned Gabriel 20 v template Haaland 12. Top scorer B.Fernandes (MUN) 16 v COV.
Transfer: Hill 1 v Calafiori 2 (60 min), -1 on the week. Open to GW19.
Model check: XI with C predicted 58.8, actual 45. Bournemouth trio 4 points v HUL (h) (projected 14.7). Spearman not run.
Field: 238,783 Free Hits (2.1% of 11.40M), 211,196 BB, 93,306 TC, 84,995 WC.
**FH1 GW14 backtest (requested by the manager 11 Dec).** Re-ran caesar.py on mirror a525c41 + overrides e6f3024 (reproduced the 5 Dec table exactly: +5.6 / +4.6 / HOLD, FH +1.3). The engine's own FH squad (projected 62.3) scored **44** on actual GW14 points v our 45: Trafford, Silva, Hill, Muharemović, Justin, B.Fernandes 16, Tavernier, Gibbs-White, Manzambi, Haaland (C) 12, N.Jackson. Holding FH1 was right on the week by 1. The FH winners were the managers who captained B.Fernandes (32). Saved `state/fh_gw14_backtest.json`.
Verdict, process: the B.Fernandes sale (GW12) is the expensive call, not the FH hold. Bruno 16 in GW14, 68 points season. Logged, not a failure.
Process failure 30: no post-mortem 7-10 Dec and no Tue/Wed run; GW15 run done Fri evening, deadline-session-only for the fifth GW running. A tool call (add_repo) stalled 65 minutes. Backtest still not started.

## GW15 DEADLINE (Fri 11 Dec, ~20:15 to 20:45 UTC, carries the mid-GW run)
Mirror forced (ping d10e23d), fresh pull 20:14:57 UTC (50ab795). Engine run on 14:55 pull and re-run on 20:14 pull: identical.
News: no owned player flagged. Mbeumo back in the XI GW14 (75 min) after two benchings; Pochettino presser 11 Dec no team news on him found. Squawka predicted XIs for ARS v BOU (Sun 14:00) start Gabriel, Silva, Hill, Tavernier.
GW15 DEADLINE: ~17h to Sat 12 Dec 13:30 UTC
HOLD over 6: 293.2 (GW+0 57.6)
BRANCH TABLE: Gibbs-White (NFO) for Mbeumo +2.1 (GW0 57.6, ITB 0.0) | HOLD 0.0 | De Cuyper + Gibbs-White for Hill + Mbeumo, hit, -0.2. FREE HIT +2.1 v 10.0 -> hold. TC/BB set 1 spent.
Probe: Mbeumo at p 1.0 / .95 -> the sale disappears; best row Ødegaard for Tavernier +0.8 (noise). The move rests on Mbeumo's minutes under Pochettino (2 benchings in 3; rule 1).
ADOPT: Gibbs-White (NFO) 8.0 for Mbeumo (MUN) sell 7.7. 1 FT, no hit, ITB 0.0. No chip. Execute before 22:00 UTC: Gibbs-White +162k, a rise makes it unaffordable.
CLOSE CALL: HOLD at 0.0. Went the move because it clears the band at an honest .85 and it was the planned GW15 move if Mbeumo did not return v COV (2 points).
CAPTAIN Haaland (MCI) v CHE (h) 6.7, 77% own. VC Isak (LIV) v LEE (h) 4.8. Leverage rule does not fire (next best 1.9 behind).
XI 3-4-3: Trafford 3.7; Gabriel 4.0, Silva 4.1, Hill 4.1; Groß 4.8, Gibbs-White 4.6, Wirtz 4.5, Gomez 4.2; Haaland 6.7 (C), Isak 4.8, Barry 4.0. Bench 1) Tavernier 3.7 (p .76, at ARS) 2) Diop 3.0 3) Davis 3.0, GK Leno 3.1.
Registered GW15 predictions: as the XI and bench above. `state/run_gw15.json`.
NEXT 3 GW: GW16 (Sat 19 Dec 11:00 UTC): FH1 in bold at the top; build the stepped FH threshold into caesar.py (10 -> 6 GW17 -> 3 GW18 -> 0 GW19). GW17: FH threshold 6, Saka back. GW18-19: FH1 is spent by GW19 at the latest.
Log updated: yes (this file).
