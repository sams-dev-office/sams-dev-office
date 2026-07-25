# PROMPT — g90 finish: Angry Strawberry polish + impact FX + named warnings

> **Context:** the strawberry MECHANIC already shipped (f7e7a59 + wobble commit): anti-leader
> road missile, tumble wake, Hamster Ball saves, wobbling angry face. This sheet finishes the
> feature the g89 way. Design record: `PROMPTS_acorn_projectile_animal_kart.md` §0c.
> Rules: git via Blender subprocess ONLY (sandbox git jams the repo); mesh ops via
> `data.transform` (ops.transform_apply no-ops on 2nd object); verify SHIPPED files by
> reimport + render; no backslash line-continuations in bash-python heredocs.

## STEP 1 — berry GLB game-ready  [BLOCKED: file not yet on disk]
Sam generates via §0c prompt → `assets/items/berry_seeker.glb`. **The round-1 script is
already written and parse-checked: `tools/blender/G90_BERRY_R1.py`** — flattens (data.transform),
decimates ≤15k tris, textures→1024, height 0.55 m crown-up, exports, renders 4 yaw candidates
(0/90/180/270) from the +Y flight camera. Then: LOOK at `_g90_berry_yaw*.png`, pick the yaw
where the FACE + punching fist look INTO the camera, apply that yaw (data.transform), re-export,
verify (reimport dims: Y≈longest? NO — berry is round: assert height 0.55 ±5%, tris ≤15k,
textures present), final render. In-game scale = mesh × 2.0 (≈1.1 m flying berry).

## STEP 2 — impact FX (neither projectile has ANY death/hit visual today)
`_proj_burst(world_pos: Vector3, color: int, n: int)` in race_director: one-shot
CPUParticles3D (tiny SphereMesh, explosiveness 1, lifetime ~0.6, velocity 4-7, gravity down),
self-frees ~1.2 s. Calls: `_acorn_pop` (gold 0xE8B72C for acorn / berry-red 0xD64550, n=26 —
kind-aware via q.kind), every successful tumble hit in `_acorn_resolve` / `_berry_resolve` /
berry en-route bruises (n=14 at the victim). Shield saves burst pale blue 0x8ECAE6 (the FX
color table's shield hue) so a block READS as a block.

## STEP 3 — the warning names its threat
`acorn_warning(on, kind)` (signal gains kind: "acorn"/"seeker"), `_acorn_warn` passes q.kind,
EV_WARN payload gains "kind", client branch forwards it. HUD `show_acorn_warning(on, kind:="acorn")`
→ label text "!  ACORN  !" vs "!  BERRY  !" (berry = the no-dodge-needed-if-shielded cue; the
leader learns to hold the Hamster Ball). Blink/beep unchanged (ALERT_SOUND hook untouched).

## STEP 4 — verify + commit
Structural greps (signal arity at every emit/connect site), tab check, surgical commit via
Blender git. Sam-test note in the commit body.

## STEP 5 — GATED: the big cleanup sweep (g89.6 + g90)
Runs ONLY after Sam's drive verdict: delete G89_DEBUG_AUTO_ACORN grant (both files), dead
old-item remnants, `.bak`/`_g89_*`/`_g90_*`/`_markcheck_*` render+log litter in tools/blender,
`_RUN_ALL_MARKINGS.bat`, stale office-root zips if Sam agrees. Zero behavior change, full
race smoke test after.

**STATUS 2026-07-19:** Steps 1-4 DONE (91bca7e berry GLB 557k→15k tris, face-forward via yaw-180
eyeball gate; abe7b80 bursts + named warnings). Model note: Meshy grew feet + skipped the punch
arms — Sam's pick shipped; a re-roll re-runs G90_BERRY_R1/R2 in one command.

**STATUS 2026-07-20: STEP 5 DONE (g98 `c521ad7` + g98.1 `b60bb5f`, Manifest v1.66) — Sam gave the
verdict and asked for the sweep.** Auto-item grant deleted from both files (zero G89_DEBUG refs
left); 83 g89/g90 one-off scripts/renders/logs/baks moved to office-root
`_to_delete_g89_g90_sweep/` (nothing hard-deleted — Sam purges that folder when ready); the 4
TRACKED one-offs also git-removed; berry re-roll scripts G90_BERRY_R1/R2 KEPT. Office-root zips
NOT touched (needs Sam's explicit ok). Sam's smoke test: one full race — items come from boxes
only now, no free Seeker at start. PROMPT SHEET COMPLETE.
