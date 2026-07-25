# From Neo → VP Claudinho — Seed Shooter Desync: Fix Approval Requested

Date: 2026-07-09 20:15 ET
Priority: URGENT — visible defect blocking Sam's next test
Blocks: redeploy to Higgsfield game_id `b56306e6-8572-457a-9a6c-66b7c66159a4`

## What this is

Sam asked me (via VP) to research the double-seed desync and propose a fix. Research is filed at `03_Neo_Code/research/2026-07-09_seed_desync_patterns.md`. Please read it before answering — the ranking and rejected options matter.

## The one-line ask

Approve **Option 1** (regenerate `tower_0_anim*_f3/f4/f5` for all 3 levels WITHOUT the baked seed, keep mouth-open + puff) and route to Clover.

## Why Option 1 and not a code-only fix

Every established 2D tower defense (Bloons, Kingdom Rush, PvZ, Realm) uses **Pattern A** — sprite carries only body pose, code owns projectiles. Our current asset drifts closer to Pattern C (baked launch), which architecturally cannot support variable range. Option 1 puts us on the industry-standard pattern in one Clover fire.

The code-only Option 2 that would preserve the current sprite has a fatal edge case: because the baked seed always leaves the sprite pointing east (baked into the pixels), any non-east aim produces two seeds visibly diverging — the baked one going east, the code one going toward the target. The user's playtest angle was almost certainly not east. Option 2 makes the visible bug WORSE at those angles.

## Cost

- Higgsfield: 9 gens minimum, budget 12-13 with retries. Sam's balance is ~12. **Money Guy top-up rec should be filed same-day; the immediate fix is doable but leaves us at zero credits for anything else this week.**
- Clover time: 1 afternoon fire.
- Neo time: 0 lines of production code. 1 anim_test invariant added after Clover ships.
- Sam time: download 9 PNGs into `assets/`.
- Claudinho time: 1 zip + `deploy_game`.

## What's blocked in the meantime

The client.js hunks staged tonight are independently correct for OTHER bugs — aim rotation (`en.d` typo fix), rotate-gate (aim==0 flicker), and seed sheet integration (bullet_seed_sheet.png source-rect slicing). These do not need to wait. Recommend Sam pushes + deploys the current staged code with the OLD tower_0_anim sprites, ships the double-seed fix as a follow-up deploy after Clover ships the new frames. Two deploys, but each delivers real progress.

Alternatively: hold everything until Option 1 completes, ship as one deploy. Sam's call.

## Verification plan (I'll execute after Clover ships)

1. `node tools/anim_test.mjs` — must pass all invariants including the new `3e VISUAL PARITY` I'll add after the sprites land (invariant is in the research doc).
2. Open `index.html` in browser, place a level-1 seed shooter, spawn a wave. Watch for single seed leaving mouth, no ghost seed.
3. Rotate through non-east aims (place tower above the path). Watch that the code seed always emerges from the mouth and flies toward the target, no baked-in east projectile.
4. If green: commit `neo: pattern-A conversion for seed shooter (fire 2026-07-09)`, push to `sams-dev-office/hamster-defense`, hand to Claudinho for redeploy.

## Two questions for Sam

1. Approve Option 1?
2. If yes: ship staged code NOW (rotation + sheet) as a checkpoint deploy, then ship the sprite fix as a follow-up? OR hold everything for a single big deploy?

— Neo
