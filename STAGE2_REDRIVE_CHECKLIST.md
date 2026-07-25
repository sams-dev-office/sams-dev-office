# STAGE 2 — KNOWN BUG-FIX RE-DRIVES (2026-07-23)

Five fixes are in the code but unconfirmed on the road. Report ✅/❌ per item and I'll log
them in SAM_GATE_TRACKER.md (§B/§C). Overlap tip: items 1–3 can ride along with your
Stage 1 gate drives — same session, different eyes.

**Before you start:** RERUN the project (F5 fresh) so all .gd edits are compiled, and check
the build print says **v1.94**.

## 1. Frostfang median curb (g101) — 2 min
- **F7** → drive the one-way half-lap section BOTH directions.
- ✅ = no invisible one-way curb catching you at the median; smooth both ways.

## 2. Seam seal (g93/g95) — 3 min, any GP map
- Deliberately cross grass↔dirt and asphalt↔verge boundaries at shallow angles, both directions.
- ✅ = no seam catch, no one-way invisible wall, no bump on re-entry.

## 3. Start grid + markings (g87) — 2 min + MP later
- Drive the start on a couple of tracks: grid slots + painted markings render and LINE UP
  (karts sitting inside their painted boxes).
- The 2-instance grid-agreement half waits for the multiplayer gate session (§4 of the master doc).

## 4. Bridge handling in the official-map editor (g111.1–.3) — 5 min, grand_meadow
- Press **O** (fresh dev copy) → pause → SMOOTH OUT near a bridge → resume → drive BOTH
  crossings (over and under).
- ✅ = no invisible wall on/under the bridge, deck stays at height, no grey pillars standing
  on the road, rest of the line still smooths, and O exits back to the pristine GLB.

## 5. Boost-pad neon arrows (g111) — 2 min
- Look at pads on a straight: arrows half-road wide, following the lane direction, scrolling
  FORWARD, flat sections only. Also re-check after a SMOOTH OUT — no errors in the output panel.
- ✅ = your sign-off → I'll mark g111 confirmed (it's already committed + pushed in the batch).

## Reporting
Plain words is fine ("1 good, 4 the bridge still has a wall on the under pass"). Anything
that fails gets logged to SAM_GATE_TRACKER §E with your description as the repro.
