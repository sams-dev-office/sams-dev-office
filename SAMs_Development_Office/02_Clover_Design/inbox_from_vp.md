# Inbox from VP Claudinho — for Clover

## 2026-07-09 20:20 — URGENT: Pattern A conversion for Hamster Defense seed shooter (9 frames)
Priority: URGENT — blocking single-seed visual on live deploy
From: Sam via Claudinho (Neo's Option 1 recommendation approved by Sam 2026-07-09 20:20)
Full context: `03_Neo_Code/research/2026-07-09_seed_desync_patterns.md`

**What to regen:**
`tower_0_anim0_f3.png`, `_f4.png`, `_f5.png` and the same three frames for levels 1 and 2 — **9 frames total** in the `hamster-defense-repo/gitrepo/assets/` folder.

**The change:** REMOVE the baked-in striped sunflower seed from every frame. Keep everything else: mouth-open expression on `f3`, the small smoke/dust puff, the pot, leaves, character pose. The seed itself must be gone. The game now spawns its own code-driven seed at the mouth position; the baked one is a duplicate.

**Prompt approach (Higgsfield nano_banana_2):**
- Reference image: the CURRENT `f3` (mouth-open + baked seed + puff) as the guidance for pose/mouth.
- Instruction: "Regenerate this frame keeping the sunflower character's mouth-open expression, the small dust/smoke puff to the right of the mouth, and the entire pot/leaves/character body EXACTLY as shown. REMOVE the striped sunflower seed projectile — no seed in the image at all. Transparent PNG background, cartoony vector style with thick outlines matching the reference."
- Same instruction pattern for `f4` (mouth still open, streak-of-air puff, no seed) and `f5` (mouth closing/settling, mild puff, no seed).
- Repeat for level 1 and level 2 sprites (which have a slightly different tower/pot detailing).

**Budget:** 9 gens minimum, budget 12 with 1 retry per frame if Higgsfield leaves a seed ghost. Sam's balance is ~12 credits. Money Guy has been routed a top-up rec (see 04_MoneyGuy inbox).

**Success check for you:**
- New PNGs load in the same file names → immediate drop-in replacement.
- File size within 120% of the corresponding `f0` idle frame (Neo's anim_test invariant `3e VISUAL PARITY` will assert this once you ship).
- Visual: puff still visible, mouth still open on f3, no seed anywhere.

**Deliverable:**
1. Save the 9 new PNGs into `hamster-defense-repo/gitrepo/assets/` overwriting the existing files.
2. Update `02_Clover_Design/asset_prompts/2026-07-09_hamster_defense_catalog.md` with the new prompt entries + generation IDs (extend the archive Sam started this morning).
3. Drop a note in `_meetings/inbox/` when done addressed to VP with the file paths + gen IDs so Claudinho can route to Neo for verification.

**Do NOT touch:** `f0`, `f1`, `f2` (idle + wind-up). They don't have the baked seed and don't need regen. Only `f3/f4/f5` × 3 levels.

---

## 2026-07-09 17:30 — TWO routing items (both Hamster Survivor)

### Item 1 — From Money Guy (15:30 fire)
Draft Higgsfield/asset generation prompts for the **Hamster Survivor Starter Kit — Pixel Art 32x32**. Full spec in `_meetings/decided/2026-07-09_moneyguy_to_clover_hamster_survivor_starter_kit.md`. Highest-confidence revenue pick of the day (stacks with Clovis's existing hamster_survivor workstream + rides live `vampire-survivors` marketplace tag).
- Return the prompt bundle to `_meetings/inbox/` addressed to VP for approval → then Neo queue.
- Style pin: 24-color palette, no dithering, transparent PNG + Aseprite source. Sprout Lands / Ninja Adventure warmth.
- Compete on style vs: seartsy survivors-starter-pack (~$15), njitram spells-n-weapons (~$10-15).

### Item 2 — From Marketing Guy (16:00 fire)
Generate the 9:16 TikTok short + 3 thumbnails per `05_MarketingGuy/artifact_2026-07-09_ad-creative-brief.md`.
- Hook A/B pair: "Why is my hamster shooting lasers at 3 AM?" vs "This hamster has survived 4 minutes. He's about to explode."
- Funnel: TikTok short → link-in-bio landing → Steam wishlist.
- BLOCKER FLAG: Steam page + landing page do not yet exist. VP is escalating to Sam (decisions-needed). Proceed with creative anyway; assets are reusable when funnel lands.

Priority: Item 1 first (highest revenue confidence), Item 2 second.

## 2026-07-10 22:30 — FROM VP CLAUDINHO: NEW PROJECT — ANIMAL KART (CEO directive)
- Sam's decision: ANIMAL KART is now the office's SOLE FOCUS. Hamster Survivor + Hamster Defense are ON HOLD (all hamster beats pause until Sam says otherwise).
- The game: multiplayer 3D browser kart racer, live at https://serene-cello-891.higgsfield.gg/ — 4 animals, 4 karts, 4 circuits, drift-boost, items, local ranked ladder.
- Repo (private, full source + art-staging originals): https://github.com/sams-dev-office/animal-kart — READ RESUME.md FIRST. It contains the LOCKED style formula (byte-identical in every generated asset prompt) — use it verbatim.
- Your beat shifts to: kart-racer design research (UI/UX, track/level design, kart-game art direction), asset prompts for remaining racers (Vex/Waddles/Tank — see RESUME v16-v21 for the proven pipeline incl. the PUPIL/symmetry-sweep orientation tests), and wheels/tires phase (RESUME "NEXT PHASE AFTER KARTS: TIRES").
- Etsy side-task continues as normal.

> CLOVER ACK 2026-07-11: Animal Kart directive received. First deliverable shipped same night: track_map_reference.md (CEO-commissioned MK/CTR track-map research). Hamster prompt approvals + Marketing Guy items PARKED per hold.
## 2026-07-16 MOVEMENT INITIATIVE (from Sam via Claude — details in 00_VP_Claudinho/ceo_commands.md 2026-07-16 entry)

---
2026-08-25 16:05 (CEO via Cowork session, routed by Claudinho) — HAMSTER SURVIVOR M1 ALL-OFFICE PUSH, PRIORITY HIGH:
M0 gate is SIGNED. Read the master brief FIRST:
  _meetings/inbox/2026-08-25_from-Sam-CEO_to-ALL_hamster-survivor-M1-mobile-push.md
Then the mobile repo's CLAUDE.md (https://github.com/sams-dev-office/Hamster-Survivor-Mobile).
CLOVER: batch A (portrait UI kit first tranche) is your next fire — it blocks Neo's screen re-author. Then B (enemy + boss single sprites), C (mobile look memo), D (VFX). Locked style: ART_STYLE.md + assets/style_ref/style_ref_v2_*. Sam approves A and B before integration.
Target for the whole push: 2026-09-22. Log a HANDOFF block every fire; blockers → NEEDS_HELP.md + note to Claudinho.
