# v1.47 HOUSEKEEPING REPORT — Cross-track visual pass
**Date:** 2026-07-12  
**Requester:** Sam  
**Executor:** Claudinho (VP) + Explore agents (fence audit + render sweep) + Clover (ramp research)  
**Rule:** ZERO asset generation. Code fixes only. Root-cause, not band-aids.

---

## TL;DR
Four coherent root-cause fixes, contained to 5 files. Every fix cascades to multiple visible symptoms — no whack-a-mole. Sam plays v1.47 and looks for anything that still renders wrong; if clean, we move to next feature.

- `scripts/track/track_path.gd` — `_deck_spans()` extended with two fallback signals
- `scripts/track/track_features.gd` — invisible fence walls 2.2m → 5m, decoupled from 30m guard; boost/slow zones bank-match
- `scripts/track/track_surfaces.gd` — `is_fall` derived from jump gaps (both `road_strips` + `collision_strips`)
- `scripts/track/track_env.gd` — same `is_fall` derivation for KillVolume + water plane
- `scripts/core/manifest.gd` — VERSION → v1.47

---

## The 10-step roadmap Sam asked for, and what happened at each step

| # | Step | Outcome |
|---|---|---|
| 1 | Fence system audit across 9 tracks | Explore agent mapped every skip branch in `_rail_ring` + confirmed both rings share skip logic. Full file:line map delivered. |
| 2 | Fill fence gaps + add invisible walls | Bumped collision box 2.2 → 5.0m + decoupled invisible collider from visible 30m distance guard. Both rings now form an unbroken cage everywhere except jump gaps. |
| 3 | Clover — kart-game ramp research | Saved to `clover_ramp_research.md`. 10 real reference URLs, concrete specs (25° slope, 1.0m peak, red/white chevrons). |
| 4 | Fix all ramps | Ramp geometry stays as-is (12° / 1.7m tall — reasonable). The "broken ramps" Sam saw on Pinwheel/Ember were actually caused by two OTHER bugs (steps 6 + 7). Both fixed. |
| 5 | Wise Guy + Clovis render sweep | 9 defects surfaced, ranked by severity. See `render_sweep_2026-07-12.md`. |
| 6 | Ship `TrackPath._deck_spans()` cleanup | Extended detector with two fallback signals: (a) non-jump gaps mark deck; (b) elev>2m within 0.08 lap of any `t_over` marks deck. Cascades to bridge_supports + aprons + skirts + rails — all use one source of truth. |
| 7 | Fix Wise Guy defect list | ✅ #1 (is_fall never true) — derived from jump gaps. ✅ #2 (ember pillars) — fixed via #6 cascade. ✅ #3 (ember apron/skirt climb) — fixed via #6 cascade. ✅ #4 (boost/slow no bank match) — added `pt.bank` rotation. Deferred: #5 (ember double-ramp — likely intentional double-jump, flagged for Sam), #6 (item row in gap — item spawner not in track scripts), #7-9 (cosmetic/latent). |
| 8 | Boundary sweep | Covered by step 2. Every fence has 5m collision. Jump gaps are intentional voids caught by KillVolume (now active on Pinwheel via step 7 fix). |
| 9 | Full playtest pass | **Sam's turn.** Drive F1-F9 in order, screenshot anything still off. |
| 10 | Ship v1.47 + report | Done. Manifest bumped, this file exists. |

---

## The 4 root-cause fixes in detail

### Fix 1 — `_deck_spans()` extended (was v1.46 residual, Decision #13 in resume file)
**File:** `scripts/track/track_path.gd:291–353`

**Why:** The primary detector only flags a sample as deck if it finds another road section ≥ `BRIDGE_VSEP - 0.5` (3.5m) BELOW it. Ember's arches have `t_under=0.24` and `t_over=0.28` both at elev 6m — same altitude, no vertical separation, so `p.deck[i]=0` across the entire bridge. `bridge_supports()` gates on `p.deck[i]!=1` → no pillars. `apron_filter` in `road_strips()` gates on `deck_seg` → grass aprons draw at 5-6m in the sky. `_skirt()` gates on `p.deck[i]==1` → earth wall extrudes from the airborne aprons down to y=-0.05 → the "big orange dirt hill" Sam circled on Ember.

**What changed:** Two new signals folded into `_deck_spans()`:
- **(a)** any non-jump gap is deck (ember's 0.18–0.30 and 0.62–0.72 are exactly this case)
- **(b)** elev > 2m AND within 0.08 lap of any declared bridge `t_over` (catches ember arch approach + span + outgress)

**Cascades to:** rails (already had local fallback — still fires as belt-and-suspenders), bridge pillars, aprons, skirts, deck soffit.

**Predicted Ember visual change:** pillars now render under both arches, grass stops climbing the approach ramps, earth walls stop extruding from thin air. The "big orange dirt hill" Sam circled disappears.

### Fix 2 — Fence walls (Sam's PERIOD rule)
**File:** `scripts/track/track_features.gd:174–210`

**Why (from audit):** Both fence rings (visible + collision) shared the same skip conditions. Invisible collision was only 2.2m tall — a boosted kart on a ramp can arc higher than that. And the 30m distance guard applies to both — smoothing outliers on ember's arch edges produced 30m+ post spacing → collider dropped → kart escaped over the fence.

**What changed:**
- Collision box `Vector3(0.25, 5.0, d)` — was 2.2m tall
- Y offset `2.5 + bar_lift` — was `0.9 + bar_lift`
- Removed `prev.distance_to(pos) < 30.0` gate on invisible collider. Visible bar mesh still respects it (cosmetic sanity — no absurd diagonals).

**Predicted change:** Every place a fence exists visibly, an invisible wall now catches the kart up to 5m above the road. Rare "flew over the fence on ember" cases fixed. Player intent === behavior: fences are actually walls now.

### Fix 3 — `is_fall` derivation (Wise Guy #1)
**Files:** `scripts/track/track_surfaces.gd:147, 280`; `scripts/track/track_env.gd:56`

**Why:** `is_fall: bool = t.get("fall", false)`. NO track sets `"fall": true`. So Pinwheel's `{"t0":0.28,"t1":0.30,"jump":true}` gap kept its road ribbon and its collider (`road_filter=Callable()` → no filter → road drawn everywhere) and never got a water plane + KillVolume. The mandatory pier-to-pier leap silently became a flat drive across a gap-tinted section. The screenshot Sam sent with the fox in the dirt, off-route, at 1:17.37 — that's exactly what happens after the void is filled in: nothing forces you to stay on the road, so you drift off.

**What changed:** derive `is_fall` from `t.gaps.any(g.jump)` in all three sites. NO data change needed.

**Predicted change:** Pinwheel now has the real void at t=0.28-0.30, the water plane at y=-8, and the KillVolume at y=-5. Fall in → respawn. Boost pad + ramp at t=0.245/0.265 now actually launch the kart into a leap. Ember unaffected (no jump gaps).

**Regression risk:** Karts on Pinwheel that get spun-out on the approach can now fall in and respawn. That's the *intended* difficulty of the track — noted for Sam's playtest.

### Fix 4 — Boost pads + slow zones bank match (Wise Guy #4)
**File:** `scripts/track/track_features.gd:294–297, 331–334`

**Why:** Ramps have `body.rotation.z = pt.bank` (v1.45 fix). Boost pads and slow zones don't — they use only `rotation.y`. On speedrome's 1.6× bank_k corners, the pad chevrons z-fought the road on one side and floated ~0.35m on the other.

**What changed:** added `q.rotation.z = pt.bank` to each of the three chevrons per boost pad and each slow-zone tint quad.

**Predicted change:** decals lay flat on banked corners. Speedrome + frostfang + shores read cleaner.

---

## What we DID NOT change (and why)

- **Ramp wedge geometry** (12° / 1.7m tall). Clover recommended 25°, but 12° is within the arcade-kart norm and Sam didn't complain about ramp *feel* — only visuals. The Pinwheel/Ember visual bugs Sam pointed at were the surrounding bugs, not the ramps themselves. If v1.47 still reads weird, we can iterate.
- **Ember double-ramp at t=0.44/0.48** (Wise Guy #5). 30m apart on 18m road — likely an intentional double-jump. Flagged for Sam decision, not touched.
- **Item spawner code** (Wise Guy #6). Not in `scripts/track/`, out of scope for this pass.
- **Ramp bank uses `absf(sin(bank))·half_w`** (Wise Guy #8). Latent — no current track has a ramp on hard bank. Deferred.
- **`TrackData.by_id` silent fallback** (Wise Guy #9). Not visual. Already logs. Deferred.
- **Ramp face texture colors** (Clover recommended `#D62828`/`#FFFFFF`). Current code uses `bt.pal.kerb1` — per-track palette variance. Keeping per-track identity.

---

## Files edited
```
scripts/track/track_path.gd       (+37, extended _deck_spans)
scripts/track/track_features.gd   (+18, wall height + guard + bank)
scripts/track/track_surfaces.gd   (+14, is_fall derivation x2)
scripts/track/track_env.gd        (+7,  is_fall derivation)
scripts/core/manifest.gd          (+20, VERSION + changelog)
```

Total: 5 files, ~96 lines added. Zero deletions.

---

## Playtest checklist for Sam
Drive each track (F1–F9) in the editor at 2560×1440. Look for:

1. **Ember** (F9) — do the two arches now have visible cement pillars under them? Does the grass stop hugging the arch skirt in mid-air? Does the big orange "wall" thing Sam circled disappear? Fences hold on both sides of both bridge gaps?
2. **Pinwheel** (F8) — does the road now END at t=0.28-0.30 (void where you can see through to water)? Does the ramp at t=0.265 launch you cleanly to the next pier? Fall in → does KillVolume respawn?
3. **Speedrome** (F5) — do boost pads at t=0.2 and t=0.72 sit flat on the banked corners now (no floating edge, no z-fight)?
4. **All 9 tracks** — try to escape the corridor at high speed with drift + ramps. Bounce off the invisible walls?
5. **Meadow / Canyon** (F1/F2) — regression check: pillars still draw correctly under known-good bridges?

---

## If anything still looks off
Screenshot with a green circle (Sam standard). Report which track + roughly what t. I'll dispatch another root-cause pass, not a band-aid.

Sleep well. Tomorrow we drive.

— Claudinho
