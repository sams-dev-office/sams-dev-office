# Seed Shooter Desync — Research + Fix Proposal
Author: Neo · Fire: 2026-07-09 (delegated from VP inbox item 20:00 ET)

## The bug in one paragraph

Frame `f3` of `tower_0_anim*` (and `f4`, `f5`) has a striped sunflower seed drawn INTO the sprite, clearly separated from the mouth and streaked in `f4`. The client code in `drawShots()` simultaneously spawns a code-driven `bullet_seed` sprite at muzzle offset +22px from the tower's tile center, timed to the same `SEED_LAUNCH_MS = 90ms` mark. Result: two seeds visible on every shot — the baked one riding out through `f3→f4→f5` (~245ms of art timeline) and the code one flying from muzzle to target (~140ms). Their sizes, colors, and angles don't match, and the eye reads it as "wrong."

Confirmed by re-reading `f3` and `f4` frames directly — the baked seed in `f4` even has a mini motion-streak drawn in.

## What established 2D tower defense games actually do

Three patterns dominate in the field, plus a fourth that's a hybrid. I searched game-dev forums, Godot/Unity documentation, and the PvZ wiki.

### Pattern A — Sprite carries NO projectile. Code-driven bullets only.

The tower's fire animation is a body-pose animation only: wind-up → shoot pose → settle. No projectile is ever baked in. All bullets are code sprites spawned at the frame-3 instant (or triggered by an animation event / callback).

**Where it's used:** Bloons TD (dart monkey, sniper, ninja). Kingdom Rush (archers, mages, riflemen). Realm Defense (archers). This is the industry default for towers with real range.

**Why it dominates:** the code-driven bullet is authoritative — server-side hit resolution, per-level tinting, motion streaks, angle-of-flight all controlled from data, not art. Art is decoupled from projectile behavior.

### Pattern B — Sprite carries only a muzzle flash / puff / mouth-open. No projectile.

The animation ends with the shooter's mouth open + a small smoke puff or muzzle flash. The projectile appears as a code sprite at the same instant, emerging from the flash. Flash sells the impulse; code bullet sells the flight.

**Where it's used:** PvZ's peashooter is close to this — from the PvZ wiki: "peas spawn extremely behind the mouths of peashooting plants" and "cheeks puff up right before shooting, making it look like he regurgitates a pea and then spits it out." The pea is animated inside the plant (baked flow through the stem into the mouth), but the flying pea is code. The mouth-open sprite + puff hides the code-pea's first ~50ms of travel.

### Pattern C — Sprite carries the ENTIRE launch and flight. No code bullet.

The whole shoot-hit sequence is baked into the sprite animation. Anim plays, target takes damage on animation-end.

**Where it's used:** melee attacks (Kingdom Rush barbarians), 1-tile-range plants (PvZ chomper), point-and-click gags. Doesn't work for real ranged towers because flight time varies with distance, and you'd need an animation per range bucket.

### Pattern D — Hybrid. Sprite carries the launch instant (~1 frame), code takes over.

The projectile is baked in for exactly one frame (the launch tick) so the character looks like it's the source of the projectile. Then the code bullet spawns at the same on-screen position and takes over — the transition is invisible because the baked seed is at the same coordinate for a single frame before the code seed appears at those coordinates and moves.

**Where it's used:** less common because it requires art-code coordination. Not seen in the top titles I searched.

## Our specific asset situation

Our `tower_0_anim0_f3/f4/f5` sprites show the seed at ~40%, ~65%, ~85% across the frame width respectively — the baked seed animates over ~245ms across three frames, and the projectile visibly grows a streak in `f4`. This is a full baked mini-flight, closer to Pattern C than Pattern B.

The code bullet spawns at t=90ms (start of `f3`) at muzzle offset 22px, and traverses to the target over 140ms. It overlaps with the baked seed's f3-f4-f5 timeline for the first ~150ms.

## Ranked options

### Option 1 — Regenerate the sprite frames without the baked seed (Pattern A) ⭐ RECOMMENDED

**What changes:**
- Clover regenerates `tower_0_anim*_f3`, `_f4`, `_f5` for all 3 tower levels (9 frames total) with the seed REMOVED but keeping mouth-open + puff-of-smoke intact.
- Zero code change — the existing `SEED_LAUNCH_MS` + muzzle offset + new `bullet_seed_sheet.png` already produce a correctly-timed, correctly-positioned code bullet from mouth on `f3`.

**Why it wins:**
- Matches the pattern every established 2D TD uses — art becomes body-pose only, code owns projectiles. Future weapons don't need per-projectile art coordination.
- The rotation fix (already staged in `client.js`) and sheet swap (already staged) are LIVE-CORRECT immediately after the new frames land. No further code fires needed.
- The bullet_seed sprite in the sheet already has the streak baked in — we WANT that art on the code bullet, and we WANT it gone from the tower frames. Perfect division.
- Anim_test.mjs invariants are unchanged; timing math is unchanged.

**Cost:**
- Higgsfield: 9 gens × `nano_banana_2` = 9 credits (Sam has ~12).
- Clover time: 1 afternoon fire to prompt-craft and iterate. Reference: existing f0/f1/f2 (which don't have the seed) as the "keep everything but add mouth-open+puff, no seed."
- Neo time: 0 lines of code. Just verify the new PNGs load and the visual matches expectation.
- Risk: Higgsfield may not remove the seed cleanly on first try; may need 1-2 re-rolls per frame. Budget an extra ~4 credits for retries. Total worst-case: 13 credits. **This is over Sam's balance by 1 credit** — Money Guy top-up rec should be filed same-day.

**LOC:** 0 in client.js. +1 anim_test invariant (3e VISUAL PARITY: assert `f3/f4/f5` PNG file sizes are within 20% of `f0/f1/f2` — because removing the seed should shrink the file, and adding a puff should keep it larger than empty; a size wildly off means Higgsfield failed to follow instructions).

### Option 2 — Delay code-bullet visibility until after the baked seed's timeline (Pattern D, code-only)

**What changes:**
- `drawShots()` skips rendering the seed bullet for the first `SEED_LAUNCH_MS + 2×SEED_SETTLE_MS = 90 + 160 = 250ms` of its life.
- The bullet's `t0` is left at `now + SEED_LAUNCH_MS` (unchanged) but the flight `dur` is bumped or the origin is projected forward to where the baked seed would be at t=250ms.
- Timeline: baked seed rides f3→f4→f5 (visible), code seed hidden. At f5 end (~330ms), code seed appears at the baked seed's last on-screen position and continues to target.

**Why it's tempting:**
- Zero art work. Preserves Sam's current sprite investment.
- Zero Higgsfield credit spend.
- Ships in one Neo fire (this one).

**Why it's dodgy:**
- The baked seed's endpoint at `f5` is roughly 85% across a tile width in the aim direction. The code bullet has to spawn there and travel the remainder to the target. But the remainder is now ~15% of the muzzle→target distance, which happens in ~20-30ms. Way too fast; the code bullet becomes a flicker, not a projectile.
- Alternative: extend `dur` so the code bullet re-covers the full path AGAIN after appearing at the baked-seed endpoint. But now the total round-trip is ~370ms per shot vs. current 140ms — cadence changes, fire rate feels sluggish, balance touches multiplayer parity.
- The baked seed's motion path is a HORIZONTAL line (baked to point east). Once the tower rotates to aim at a non-east target, the baked seed still visibly leaves east while the code seed heads at the actual target — the two paths diverge visibly. **This makes the desync worse at non-east aims, not better.**
- Adds a second timing constant that has to be maintained alongside `SEED_LAUNCH_MS`.

**Cost:**
- Neo: ~10 lines of code, 1 anim_test invariant.
- Higgsfield: 0.
- Risk: high — the non-east-aim behavior is worse than the current bug, and cadence changes could reverberate through balance.

### Option 3 — Delete the code bullet entirely, extend anim to cover flight (Pattern C)

**What changes:**
- `drawShots()` skips the seed branch entirely (no code bullet ever drawn).
- Sprite animation for `tower_0_anim*` extends to N frames where N depends on flight distance — impossible with fixed 6-frame sheets. Would need N sprite sheets per range bucket. And per-level tint. And per-target angle.

**Why it fails:**
- Range varies. Baked animation can't cover it. **Rejected on architectural grounds.**

### Option 4 — Use a per-tower masked overlay to erase the baked seed at draw time

**What I'd have to do:**
- Every frame, run a canvas mask over the region of `f3/f4/f5` where the baked seed is drawn, painting transparent pixels to erase it. Then overlay the code bullet on top.
- Requires either offscreen canvases per tower (memory-heavy) or per-frame `globalCompositeOperation = 'destination-out'` calls (perf cost).

**Why it fails:**
- Adds real per-frame GPU cost for every seed shooter (potentially 20+ on screen).
- Fragile — any sprite retouch/re-gen would shift the mask coordinates and reintroduce the bug silently.
- **Rejected as tech debt.**

## My recommendation

**Option 1.** Route to Clover for a sprite regen, park the code at its current state, redeploy once new frames land.

## Implementation plan for Option 1

1. **Neo (me):** file a proposal to `_meetings/inbox/` addressed to VP asking Sam to green-light Option 1, referencing this doc. Once green-lit → VP routes to Clover.
2. **Clover:** prompt-craft a `nano_banana_2` request that references `tower_0_anim0_f0.png` (calm mouth-closed) and `tower_0_anim0_f3.png` (mouth-open + baked seed) as guidance images with instructions: "keep the mouth-open expression, keep the puff of smoke, REMOVE the striped sunflower seed, transparent background." Do the same for f4 and f5 (which have the seed at further positions and with streaks). Do all 3 levels. 9 gens minimum, budget 12-13.
3. **Sam:** download new PNGs into `assets/`, overwriting existing files.
4. **Neo:** verify — run `node tools/anim_test.mjs` (existing invariants pass), open browser, place a seed shooter, watch for single-seed visual. If good: commit + push.
5. **Claudinho:** zip + `deploy_game` to `game_id=b56306e6-8572-457a-9a6c-66b7c66159a4`.

Total time to fix: 1 Clover fire (~1 hour) + 1 Neo verify fire (~15 min) + 1 Claudinho deploy (~5 min).

## Anim_test invariant to add on completion

```js
// --- 3e. VISUAL PARITY: f3/f4/f5 should NOT be dramatically larger than
// f0/f1/f2 for the same level. A baked-in projectile added significant
// non-transparent pixels to f3-f5; removing it should bring file sizes
// into rough parity with the calm frames. If f3-f5 are >120% the size of
// f0-f2, the projectile is probably still in the sprite.
for (let lv = 0; lv < 3; lv++) {
  const idleSize = statSync(new URL('../assets/tower_0_anim' + lv + '_f0.png', import.meta.url)).size;
  for (const f of [3, 4, 5]) {
    const sz = statSync(new URL('../assets/tower_0_anim' + lv + '_f' + f + '.png', import.meta.url)).size;
    if (sz > idleSize * 1.2)
      throw new Error(`FAIL: tower_0_anim${lv}_f${f}.png is ${(sz/idleSize).toFixed(2)}x the idle size — baked projectile likely still present`);
  }
}
console.log('sprite parity OK: f3-f5 within 120% of idle sizes; baked projectile appears removed');
```

This invariant is included AFTER Clover ships. Don't add it before — it'll fail on the current PNGs.

## What I'm NOT recommending

**Option 2 (code-only Pattern D hybrid).** Tempting because it saves credits, but the non-east-aim path divergence makes the visible desync WORSE, not better, and Sam's actual playtest angle was almost certainly not east. Ship Option 1.
