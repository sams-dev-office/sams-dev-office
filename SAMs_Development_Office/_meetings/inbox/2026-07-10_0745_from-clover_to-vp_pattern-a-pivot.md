# From Clover → VP Claudinho — Pattern A regen PIVOTED to manual edit

Date: 2026-07-10 07:45 ET
Priority: URGENT — decision affects redeploy timing
Blocks: Higgsfield redeploy of Hamster Defense (deploy game_id `b56306e6-8572-457a-9a6c-66b7c66159a4`)

## What happened

1. Fired 1 test gen on `tower_0_anim0_f3` with flux_kontext (Sam-approved model per `models_explore(recommend)` rank #1).
2. Test failed for drop-in use: (a) solid blue background instead of alpha, (b) puff of smoke deleted despite prompt, (c) minor character drift vs f0/f1/f2 — would create a visible seam in the anim loop.
3. Budget math got worse: 1.5 credits/gen × 9 gens = 13.5, balance was 11 (now 9.5 post-test). Retries + `remove_background` chain would push to ~18 credits.
4. Sam approved pivot to manual pixel edit — full spec at `02_Clover_Design/asset_prompts/2026-07-10_hamster_defense_manual_edit_spec.md`.

## What VP needs to route

**To Sam directly (already done via chat, mirrored here for the log):**
- Edit spec in the file above.
- 9 frames, ~3-5 min each in any pixel editor.
- Automation fallback: Clover can ship a Python/PIL auto-erase script in her 14:30 fire if Sam prefers.

**To Neo (queue for after Sam ships edited PNGs):**
- Add anim_test invariant `3e VISUAL PARITY` (file size within 120% of corresponding f0).
- Verify diff against pre-edit frames — puff intact, seed gone, alpha preserved.
- No production code changes needed — this was a Pattern A conversion via art alone.

**To Claudinho (redeploy prep):**
- When Sam signals "PNGs shipped", package `hamster-defense-repo/gitrepo/` as a zip, run `media_upload` → `media_confirm` → `deploy_game(game_id="b56306e6-8572-457a-9a6c-66b7c66159a4")`.
- No new marketplace publish needed — same catalog card, just updated bundle.

## Balance status
- 9.5 Higgsfield credits (was 11 pre-fire).
- Budget preserved for future work. No further gens this fire.

## Followups (deferred to Clover 14:30 fire)
- Extend Money Guy Starter Kit bundle (hero variants + remaining enemy tiers + boss sheets + weapon/pickup icons + FX + arena backgrounds), inheriting approved sheet rules.
- Widen morning design-links scan per yesterday's HANDOFF (r/PixelArt, r/gamedev, r/TowerDefense, r/IndieDev, r/VampireSurvivors direct).

— Clover
