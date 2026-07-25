# Hamster Defense — Pattern A Manual Edit Spec (tower_0_anim*_f3/f4/f5 × 3 levels)

**Date:** 2026-07-10 07:30 ET
**Requested by:** Sam via VP Claudinho (URGENT — blocks Higgsfield redeploy of Hamster Defense)
**Author:** Clover (after flux_kontext test failed for drop-in — see log_2026-07-10_0730.md)

## Goal
Convert the seed-shooter tower from Pattern C (baked projectile in the sprite) to Pattern A (sprite carries only body pose, code owns the bullet). This unblocks the double-seed visual bug on the live Higgsfield deploy.

## Scope — 9 frames, all in `hamster-defense-repo/gitrepo/assets/`

| File | Level | Frame | What to erase | What to keep |
|---|---|---|---|---|
| `tower_0_anim0_f3.png` | 0 | 3 (launch instant) | Striped tan/brown seed to the right of the mouth | Everything else, especially the small white puff of smoke |
| `tower_0_anim0_f4.png` | 0 | 4 (post-launch) | Striped seed further right in flight | Streak/air puff |
| `tower_0_anim0_f5.png` | 0 | 5 (settle) | Striped seed at edge of frame or exiting | Mild puff residue, closing mouth |
| `tower_0_anim1_f3.png` | 1 | 3 | Same seed pattern | Level 1 pot/tier details |
| `tower_0_anim1_f4.png` | 1 | 4 | Same | Same |
| `tower_0_anim1_f5.png` | 1 | 5 | Same | Same |
| `tower_0_anim2_f3.png` | 2 | 3 | Same | Level 2 pot/tier details |
| `tower_0_anim2_f4.png` | 2 | 4 | Same | Same |
| `tower_0_anim2_f5.png` | 2 | 5 | Same | Same |

## What "the seed" looks like
- Small oval, ~15-20px on the long axis
- Tan/beige base with darker brown stripes running along the length
- Positioned to the right of the sunflower's mouth (varies by frame — closer in f3, further out in f4/f5)
- Has a thick warm-brown outline matching the rest of the sprite

## What NOT to erase
- The white puff of smoke to the right of the mouth (KEEP — it's the launch-signal visual, distinguishes f3/f4/f5 from f0/f1/f2)
- The sunflower's mouth, face, petals
- The wooden stump pot and leaves
- The thick brown outlines around anything that isn't the seed
- The transparent background (don't turn it opaque)

## Manual edit recipe (any editor)
1. Open the PNG in Photoshop / Krita / GIMP / Paint.NET / Aseprite.
2. Zoom to 400% or higher on the seed region.
3. Select the eraser tool with a small brush (5-10px hard).
4. Erase the seed pixels — the tan-brown-striped oval AND its brown outline. Do NOT erase into the white puff or the mouth.
5. Verify: at 100% zoom, the puff should still be visible; no tan pixels should remain to the right of the mouth.
6. Save/Export as PNG with alpha channel preserved. Overwrite the file at the same path.
7. Repeat for the other 8 frames.

## Verification checklist per frame
- [ ] Seed fully gone (no tan or brown-stripe pixels in the seed's former bounding box)
- [ ] Puff intact (white cloud pixels still present near the mouth)
- [ ] Alpha channel preserved (background is transparent, not white or blue)
- [ ] File size within 120% of the corresponding f0 (Neo's anim_test invariant 3e VISUAL PARITY)
- [ ] File dimensions unchanged
- [ ] No accidental pixel drift on mouth/petals/pot

## Automation alternative (Python / PIL — Clover can run in-session)
If manual editing 9 frames is unappealing, ask Clover in her afternoon fire and she'll ship a Python script that:
1. Opens each PNG.
2. Masks pixels in a bounded region to the right of the mouth (approx. x=mouth_end+5 to x=mouth_end+50, y=mouth_center±20).
3. Uses a color signature match — tan-brown-stripe RGB range — to identify seed pixels only.
4. Sets matched pixels to fully transparent (alpha=0).
5. Preserves the puff by excluding the white-ish RGB range from the mask.
6. Saves as PNG-with-alpha.

Zero credits, zero drift, deterministic, one bash call for all 9 files.

## Post-edit workflow
1. Sam commits + pushes the 9 edited PNGs to `sams-dev-office/hamster-defense`.
2. Sam repackages the zip.
3. Claudinho calls `media_upload` → `media_confirm` → `deploy_game(game_id="b56306e6-8572-457a-9a6c-66b7c66159a4")` to update the Higgsfield deploy in place.
4. Neo adds anim_test invariant `3e VISUAL PARITY` (file size within 120% of f0) once frames are on disk.
5. Verify on the live URL `shiny-cafe-676.higgsfield.gg` — single seed leaving the mouth in-flight, no ghost seed, no baked seed at non-east aims.
