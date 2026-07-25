# PROMPT — g89: Golden Acorn + Rear Launcher, 5 implementation steps + cleanup sweep

> **STATUS 2026-07-19: Steps 1-5 SHIPPED** (3bd0916 assets · f082e0a debug auto-acorn ·
> 4b78514 launcher+acorn+ricochet+warning; fox-v3 manifest strays hitchhiked into 4b78514).
> **Sam's gate:** open the Godot editor ONCE (imports acorn/launcher GLBs + the 9 g87 track
> GLBs) then drive — auto-acorn is in your slot every race. Without the editor open the
> mechanics still run with gold-sphere placeholders. **Step 6 (cleanup sweep incl.
> G89_DEBUG_AUTO_ACORN removal) runs after Sam's test.**

> **The locked design (Sam, 2026-07-19):** firing the acorn item pops a chunky wooden
> launcher out of the BACK of the kart (invisible at all other times), which lobs a shiny
> golden acorn forward over the driver's head. The acorn rides the ROAD PATH hunting the
> closest rival AHEAD of the shooter, ricochets through **3 victims total** (first hit + 2
> bounces, never the same kart twice, never the shooter), and gives each locked victim a
> **2-second warning**: fast-blinking red target + alert sound. A sharp last-moment
> swerve/hop dodges it; a shield eats it. Fired in 1st with nobody ahead: it cruises the
> road ~6 s, then pops.
>
> **Assets (already in `animal-kart/assets/meshy_drop/shared_kit/`):** `acorn_gold.glb`
> (22.9 MB) + `acorn_launcher.glb` (30.4 MB). Design record: `PROMPTS_acorn_projectile_animal_kart.md`.
>
> **Rules of the road:** run steps IN ORDER, one commit per step (surgical `git add` of
> exactly the touched files — NEVER broad adds in this repo). Steps 2, 3 and 5 end at a
> Sam-test gate — STOP and let Sam drive before continuing. Edit repo files via atomic
> Python read-modify-write in bash and verify the tail survived (the Edit tool corrupts
> files on this mount). Re-read `docs/GODOT_MOVEMENT_KNOWLEDGE.md` §7 before ANY
> Blender work (anti-guessing rule).

---

## STEP 1 — Get the two GLBs game-ready (Blender slim-down + move into the project)

**Context.** Meshy exports are far too heavy for a projectile that can exist 4× at once in a
100-kart race: 22.9/30.4 MB, likely 100k+ tris each with 2-4k textures. Game budget: acorn
≤ 15k tris / 1024 textures, launcher ≤ 25k / 1024.

**Do.**
1. Open each GLB in Blender (headless script under `tools/blender/`, follow the existing
   script conventions). Inspect: tri count, texture sizes, orientation, real-world size.
2. Decimate to budget (Decimate modifier, collapse — preserve the cap's diamond pattern and
   the brass bands; if the pattern lives in normal maps, decimation is safe). Resize
   textures to 1024 if larger.
3. Normalize scale + orientation: acorn ≈ **0.6 m** tall, tip forward = **-Y in Blender**
   (glTF export flips to Godot -Z forward); launcher barrel ≈ **0.5 m**, muzzle facing -Y,
   mounting block at origin (it's the hinge pivot).
4. Export to `animal-kart/assets/items/acorn_gold.glb` and `assets/items/acorn_launcher.glb`
   (new folder — game items, NOT track assets; the meshy_drop originals stay as masters).
5. **Verify (don't trust):** re-open both exports, assert tri counts within budget, assert
   materials carry base color + metallic/roughness textures (a Meshy GLB with vertex-color-
   only gold would silently render grey in Godot), assert bounding-box sizes match step 3.

**Gate:** Sam opens the Godot editor once so the two new GLBs import. Commit: the two GLBs
in `assets/items/` + the Blender script.

## STEP 2 — Rear pop-up launcher (visual sequence only, no gameplay change)

**Context.** Kart visuals assemble in `KartAssembly.build` (used for the player AND every
puppet — see `race_director.gd _spawn_ai` / `_spawn_net_field`). Procedural motion is the
house style (hop, drift lean, wheel spin — no baked animation). The chase camera sits
behind the kart, so the rear mount is fully on-screen.

**Do.**
1. Attach a hidden `Launcher` Node3D at the kart's rear (inside KartAssembly so player +
   puppets all get one). Child = the launcher GLB mesh, pivot at the mounting block.
2. Fire sequence (a small state machine or tween chain on the node, ~0.25 s pop):
   rotate up from the hatch → show a static golden acorn in the bell mouth → muzzle flash
   (brief OmniLight + quad) + smoke ring (GPUParticles one-shot) → recoil: kart visual root
   pitches ≈ 2° nose-up and shoves back ~10 cm over 0.15 s (VISUAL root only — do not touch
   physics velocity) → fold down, hide, clear the mouth-acorn.
3. Hook: when `useItem` consumes an "acorn", play the sequence on the shooter's kart before
   the projectile spawns (spawn at the muzzle at the lob moment, step 3 wires this).
4. MP: replicate as a puppet event exactly like EV_HOP (g66 pattern in `net_protocol.gd` +
   `race_director.gd _on_net_event`): new `EV_LAUNCHER`, host relays, puppets play the same
   sequence. Remember: remote karts are PUPPETS — visuals must be event-driven, never local.
5. **Verify:** SP fire on grand_meadow (F-key debug give-item if needed) — sequence plays,
   nothing leaks (launcher hidden after). Then 2-instance: fire on one screen, watch the
   puppet's launcher pop on the other.

**Gate: Sam drives + fires.** Commit ~60-100 lines.

## STEP 3 — Teleguided road-following acorn (replaces the straight shot)

**Context.** Projectiles live in `race_director.gd` (`projectiles` array; useItem region
~line 424, host-authoritative spawn for remote humans ~line 1030). The old acorn is a
straight shot. TrackPath gives you everything for road-following: `point(t)`,
`world_point(t, lat)`, `surface_y(t, lat)`, `nearest_t(x, z, hint)` — the AI already
advance along the path with (s, lat) state; the acorn does the same, faster.

**Do.**
1. Projectile state: `{s, lat, v, target (ai ref or "player"), hits: [], born_ms, owner}`.
   Spawn: 0.6 s visual ballistic arc from the muzzle to the road ~8 m ahead (pure visual
   lerp+parabola), then switch to path mode at the landing (s, lat).
2. Targeting: closest rival AHEAD of the shooter along the lap (wrap-aware s-distance,
   exclude shooter). No target → cruise mode: hold lat 0, fly the road at cruise speed,
   pop after 6 s (it may acquire someone who overtakes into its path — re-scan each 0.5 s).
3. Path chase: advance `s += v*dt` with `v ≈ 1.35 × top kart speed`; lerp `lat` toward the
   target's current lat (rate-limited so it visibly swings on corners, not teleports).
   Position/height via `world_point` + `surface_y` (works on hills/bridges — heights are
   the BAKED line, g49). Mesh: spin the acorn around its forward axis; smoke-ribbon trail
   (GPUParticles), gold glint sparkles.
4. Rebalance `Manifest.ITEMS.acorn.weights` — front-heavy `[30,30,25,20,15,10,8,5]` is dead
   with ahead-only targeting; flip to the seeker-style mid/back curve, e.g.
   `[0,15,25,25,25,20,15,10]` (then retune seeker's own curve down slightly so the two
   don't crowd the same columns — propose numbers in the commit message, Sam gates).
5. MP: host-authoritative like the existing projectile flow; clients render from relayed
   state. Hit application reuses `_hit_ai` / the player-hit path (spin + slow).
6. **Verify:** SP — fire mid-pack, watch it swing corners and nail the kart ahead; fire in
   1st — cruises 6 s, pops clean.

**Gate: Sam drives.** Commit. (Old straight-shot code goes DEAD here but is NOT deleted
yet — that's Step 6's sweep, so this diff stays reviewable.)

## STEP 4 — Ricochet chain ×3, dodge window, shield

**Context.** Impact handling exists (`_hit_ai`, shield checks at ~line 813/927). The chain
and the dodge are new.

**Do.**
1. On impact: apply the hit, push victim onto `hits[]`, then scan for the next victim
   within **25 m** of the impact (any direction now — the chain is local), excluding
   `hits[]` and the owner. Found → re-target, small hop-arc visual to the new chase, +10%
   speed per bounce, hard "toc" + gold glint burst. Chain ends at **3 victims total**, or
   when nobody is in range → pop (husk-flake puff).
2. Dodge rule (the 2-s warning exists to be outplayed): the acorn aims at the target's
   PREDICTED (s, lat). In the final **0.5 s**, if the target's lat has moved > **1.5 m**
   from the locked prediction OR the target is mid-hop at impact time, the acorn overshoots
   → pops at the predicted point, chain over. Tune so a lazy straight line always gets hit.
3. Shield: eats the acorn AND ends the whole chain (one Hamster Ball saves the karts
   behind you — a small heroic moment; flag to Sam if it should bounce onward instead).
4. MP: every bounce/pop is host-adjudicated; victims get the existing EV_SPIN flow.
5. **Verify:** SP with AI packed (speedrome): one shot chains 3 spins; shield test ends it.

Commit ~80-120 lines. No Sam gate (step 5 gates together).

## STEP 5 — The 2-second warning: red blink + alert sound + hot acorn

**Context.** HUD pattern to copy: g88's `RaceHud.show_count` (big center label, pulse anim)
and `_sine_beep` (synthesized AudioStreamWAV — zero asset files). The victim is USUALLY
looking forward while death approaches from behind — the warning must not be subtle.

**Do.**
1. ETA: `remaining_s_distance / closing_speed` each tick for the CURRENT lock. At ≤ 2.0 s:
   - Victim's HUD: red ring-target overlay center-bottom, blinking **~6 Hz**, "!" glyph.
   - In-world: small red marker above the victim's kart (others see who's doomed —
     schadenfreude is content).
   - Sound on the victim's client: alert beep — placeholder `_sine_beep(1175.0, 0.09, 0.6)`
     repeated on each blink. **Sam will research/generate the real alert sound later** —
     isolate the stream behind one `const ALERT_SOUND` hook so the swap is one line.
   - The acorn itself: emissive gold → fast red pulse, smoke ribbon tints red (material
     state only, same mesh — the shader-state approach from the design sheet).
2. Warning follows the LOCK: on ricochet re-target, the old victim's warning clears
   instantly, the new victim's starts (their 2 s may be shorter if the bounce is close —
   that's fine, bounces should feel dangerous).
3. MP: victim's client shows the warning from the relayed projectile target state (or a
   targeted event) — never trust another client to render your warning.
4. **Verify:** get targeted by an AI... AI never fire acorns? If AI item use covers acorn
   (check `_ai_use_item`), test by idling mid-pack; else add the debug key: spawn an acorn
   locked onto the PLAYER. Blink + beep + red acorn in the mirror-less chase cam = pass.

**Gate: Sam drives — this is the feel step (blink rate, beep pitch, dodge fairness).**
Commit. Update `PROMPTS_acorn_projectile_animal_kart.md` status header + knowledge file g89
entry + memory.

## STEP 6 — FINAL: cleanup sweep of code orphaned by g89

**Context.** The rework leaves corpses: the old straight-shot acorn branch, its placeholder
projectile visual (whatever primitive the old acorn drew), possibly an unused seeker-vs-
acorn shared helper, debug keys added during steps 2-5, plus `.bak`/`.tmp` files from the
bash edit loops. Dead code in this repo has been rare (2026-07-17 audit: zero dead .gd) —
keep it that way.

**Do.**
1. `grep` the full old-acorn surface: every branch keyed on `"acorn"` in
   `race_director.gd`, `net_client.gd`, `kart_server.gd`, `net_protocol.gd`, plus any
   straight-shot math now unreachable. Delete the dead paths; keep shared code the seeker
   still uses (prove it with a grep per helper before deleting).
2. Remove step-2..5 debug keys/give-item shortcuts unless Sam wants them kept (ask in the
   report, default: keep ONE gated behind a debug flag).
3. Delete stray `.bak`/`.tmp`/`__pycache__` created during g89 in `scripts/` and
   `tools/blender/` (the office's recurring litter — 796 MB of .baks removed once already).
4. Re-run a full race SP on grand_meadow + speedrome and a 2-instance smoke test — the
   sweep must change ZERO behavior.
5. Report: lines deleted, files touched, greps proving no `"acorn"` orphan remains outside
   the new system. Surgical commit: `g89.6: post-acorn cleanup sweep`.

---

**Done =** all 6 committed, Sam has driven steps 2/3/5, knowledge file + memory updated,
design sheet marked SHIPPED.
