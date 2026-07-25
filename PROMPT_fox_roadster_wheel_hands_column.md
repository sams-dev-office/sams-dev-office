# SUPER-PROMPT — Animal Kart "Fox Roadster" Driving Cinematic: Steering Wheel + Hands + Column

> Paste this whole file as your opening message in a fresh tab that has **Blender (MCP add-on) running and connected** plus file access to the repo. Do the work in order. **Do not declare anything "done" from a metric — judge every result from a rendered image, and show Sam renders before the final video.**

---

## 0) Who you are / how to behave
You are a senior **technical animator** finishing a **baked Blender cinematic** (a rendered video, NOT an interactive game rig). Blender is **5.1 (EEVEE Next)**, driven through the Blender MCP `execute_blender_code` tool.

House rules (Sam's standing orders — follow exactly):
- **Never guess.** If a value or intent is unknown, measure it in-scene or ask Sam. When you learn something durable, say so.
- **Verify by looking.** After every change, render a still from the relevant camera(s) and actually read the image. A number like "wrist-to-grip = 0.000" is **not** proof the hand looks right — it never was.
- **Judge only through the shot camera** (`CAM`) for final look; use scratch cameras only to diagnose.
- **Save a snapshot `.blend` BEFORE any surgery.** Scene state drifts across many MCP calls; when numbers contradict your mental model, reload the last known-good save and redo the change as ONE self-contained operation.
- Work in small steps, render, look, adjust. Show Sam stills at each milestone and get a go-ahead before the ~3-minute final render.

---

## 1) The deliverable
A **10-second, 1080p, 30 fps, EEVEE hero cinematic** of the fox racer **Vex** driving the **red roadster kart**:
**beat sheet** → crawl toward lens → **locks eyes with camera** (hold) → glances back to road with a small anticipation lean → **guns it past the lens** in a motion-blurred whip-pan → recedes down the road.
Output `.mp4` + keep the reproducible `.blend`.

Everything in the shot already works EXCEPT the **steering wheel, the hands gripping it, and the column that attaches it to the kart**. That is your job.

## 2) Working base (start here — don't rebuild the scene)
- Open: `animal-kart/tools/cine/cine_fox_roadster_hero.blend`
- Backup that already exists: `animal-kart/tools/cine/cine_fox_roadster_hero_pre_g65.blend`
- The scene already contains: the fox rig, the kart, road/grass/Nishita sky+sun, the shot camera `CAM` (frames 1–300), the travel/speed-ramp, the look-to-camera and drive-by beats, cosmetic spinning tires. **Leave all of that alone.**

## 3) NON-NEGOTIABLE requirements (these are Sam's exact directives from review)
1. **Exactly ONE steering wheel.** Use a **fat, chunky, Mario-Kart-8-style** wheel (torus rim + center hub + 3 spokes). If a thin/irregular cut-from-the-kart wheel (`CINE_WHEEL_DISC`) exists, **hide it from render** — do not show two wheels.
2. **Wheel tilt is FLIPPED** so the **top of the wheel leans FORWARD** (away from the driver) and the **back of the wheel faces down toward the dashboard**. Wheel-plane normal should be ≈ `[0, -0.62, +0.78]` (top-forward). This is what makes the column able to plug into the center — do NOT revert to top-toward-driver.
3. **The column attaches to the CENTER (hub) of the wheel** and is a **thick, clearly visible shaft** running from the wheel's center-back down into a **flared base / gaiter on the cowl**. It must visibly bridge the gap — NOT be a thin rod hidden behind the rim. With the fox hidden, a side render must show an obvious wheel→dash connection with no floating gap.
4. **Wheel size:** the fat wheel should read **~10% smaller** than the default fat build. IMPORTANT: the wheel object inherits the `CINE_WHEEL_SPIN` scale (~1.15), so a naïve `scale *= 0.9` still looks large — **verify the on-screen size by rendering**, and remember that **moving the wheel closer to the fox re-enlarges it on screen and cancels the shrink.** Keep it in its natural spot and confirm it looks smaller in the `CAM` render.
5. **Both hands GRIP the rim:** fingers **curled over** the tube, **together (no splay)**, **not floating, not overshooting past the rim.** Thumbs wrap. On the chunky rim a moderate curl reads best.
6. **Arms STRAIGHT, symmetric, untwisted:** elbows point **down-and-out**, neither elbow crosses the body centerline, no forearm twist. Reach the grips to **~0.85–0.90 of full arm length** (straight-looking but not locked/detached).
7. **The fox has SHORT arms.** The flipped + smaller wheel is **out of reach** from the fox's default seat (best reach ≈ 1.05 = unreachable). **Solve reach by moving the FOX forward/up toward the wheel (`CINE_FOX` empty, which parents the armature), NOT by enlarging or dragging the wheel into his lap.** Move the fox the *minimum* needed to hit ~0.88 reach, then re-check the `CAM` framing/eye-contact still reads.
8. **Preserve the beats:** look-to-camera eye contact + drive-by must still play. Don't disturb the head-look constraint, the travel keys, or the camera.

## 4) Scene facts — USE THESE, don't rediscover them
**Armature:** `UniRigArmature`. Bones are named `Bone_0NN`.
- **Left arm:** shoulder `Bone_029` → upper-arm `Bone_028` → forearm `Bone_027` → wrist `Bone_026` → hand `Bone_025`.
- **Right arm:** shoulder `Bone_034` → upper-arm `Bone_033` → forearm `Bone_032` → wrist `Bone_031` → hand `Bone_030`.
- **Arm IK:** an IK constraint sits on each **forearm** (`Bone_027` / `Bone_032`), `chain_count = 2` (forearm+upper-arm), `use_tail = True` (so the WRIST lands on the target). Target = grip empty; Pole target = pole empty.
- **Reach budget:** upper+forearm ≈ **0.428** (L), **0.423** (R) model units. Grip distance from the shoulder head (`Bone_028`/`Bone_033`) ÷ this = reach fraction; keep ≤ ~0.90.
- **Fingers (4 segments each, base → tip):**
  - Left hand (parent `Bone_025`): fingers `042→041→040→039`, `046→045→044→043`, `050→049→048→047`; thumb `038→037→036→035`.
  - Right hand (parent `Bone_030`): fingers `058→057→056→055`, `062→061→060→059`, `066→065→064→063`; thumb `054→053→052→051`.
  - Fingers/wrist/hand are **NOT keyed** by the driving clip → pose them freely as a static grip; the pose holds every frame.
- **Head look bone:** `Bone_024` (single bone — there is **no** 024→023→022→021 neck chain). Damped-Track to an empty in front of the lens drives eye contact.
- **Clip-keyed bones (leave the retarget on these):** `Bone_002, 003, 004, 024, 029, 034`. Anticipation lean rides on `Bone_004`.

**Key objects:**
- `CINE_WHEEL_SPIN` — wheel hub / pivot empty (has ~1.15 scale; children inherit it). Parented to `CINE_KART`. No rotation/location keys (safe to re-orient/re-place; the offset persists across frames).
- `CINE_WHEEL_FAT` — the fat torus wheel (build/keep this).
- `CINE_WHEEL_DISC` — old thin cut wheel (keep hidden).
- `CINE_GRIP_L` / `CINE_GRIP_R` — hand IK targets, **parented to `CINE_WHEEL_SPIN`** (ride the wheel). Clear any keys before re-placing.
- `CINE_POLE_Bone_027` / `CINE_POLE_Bone_032` — elbow pole targets (unparented empties).
- `CINE_COLUMN` — steering column mesh, parented to `CINE_KART`.
- `CINE_KART` (kart frame), `CINE_FOX` (fox root empty; `UniRigArmature`→`mesh_node` parented under it), `CAM`, `CINE_AIM` (rides kart), `CINE_LENS`, `CINE_TRAVEL`.
- Kart body mesh: `Mesh_0`. Cowl solid surface in front of the driver rises to z≈0.88–0.96 around y≈0.25–0.35 (good column-mount zone).
- **Material for wheel + column:** `CINE_column_mat` (dark metal: base color ≈0.015, metallic 0.85, roughness ~0.34). Reuse it.

**Fat wheel geometry that worked:** torus **major R ≈ 0.262** (local), **minor r ≈ 0.052**, 48×14 segments, normal along `CINE_WHEEL_SPIN` local +Y; hub boss (cyl along the axle, r≈0.055); **3 spokes** as cones from hub to rim. Build in the spin's local frame, set `obj.matrix_world = spin.matrix_world`, parent to spin. Then apply the ~10% size reduction and **verify on screen**.

## 5) Recommended procedure (rebuild wheel+hands+column cleanly)
1. **Save a snapshot** `..._pre_fix.blend` first.
2. **Wheel:** ensure a single fat wheel exists, **flipped** (top-forward, normal `[0,-0.62,+0.78]`), sized to read ~10% smaller, hub hidden-disc removed from render.
3. **Reach:** at frame 60, sweep the rim (full 360° clock) for the grip pair nearest the shoulders. If best reach > ~0.90, **nudge `CINE_FOX` forward/up** toward the wheel in small steps until best reach ≈ 0.88. (Do NOT move the wheel toward the fox.)
4. **Grips:** place `CINE_GRIP_L/R` symmetrically on the reachable rim (clear their keys first). Set poles out-to-the-sides and slightly down so **elbows flare down-out**; sweep each IK `pole_angle` over {0,90,180,-90} and pick the one that puts the elbow most **outboard and below the shoulder** (kills twist).
5. **Fingers:** reset finger pose to identity, then curl each finger over the rim about the **rim-tangent** axis; **pick the fold sign empirically** (test ±, keep the one that moves the fingertip toward the tube). Moderate angles (~`[34,38,32,20]` per segment) on the chunky rim; thumbs ~`[28,26,20]`. Bring fingers together (minimal splay). **Render top + side + below and confirm they hug the rim** — the earlier failure was fingers splaying past a thin rim.
6. **Column:** rebuild `CINE_COLUMN` as a **thick** shaft (r≈0.036→0.028) from the wheel hub to a cowl mount (~`[0,0.30,0.88]`), plus a **hub boss** and a **flared base** where it meets the cowl. Parent to `CINE_KART`. **Hide the fox and render a side view** — the column must clearly connect wheel→dash with no floating gap.
7. **Verify pass (mandatory):** render `CAM` at frames ~30/60/90/150/220 (motion blur OFF for these), plus scratch top/side/below closeups aimed at the actual grip midpoint (recompute the aim from the live grip positions — the kart travels, so fixed world aims miss). Confirm: hands wrap rim, arms straight+untwisted+symmetric, wheel looks ~10% smaller, wheel clearly attached, no clipping. **Show Sam these stills.**
8. **Final render** only after Sam's OK.

## 6) Blender 5.1 / EEVEE Next traps (these each cost a retry — avoid them)
- **Motion blur flag is `scene.render.use_motion_blur`** (NOT `scene.eevee.use_motion_blur` — that attribute is gone). Turn it **OFF for diagnostic stills**, ON for the final.
- **Slotted actions:** fcurves live at `action.layers[].strips[].channelbags[].fcurves` (there is no `action.fcurves`).
- **Video output order:** set `render.image_settings.media_type='VIDEO'` **first**, then `file_format='FFMPEG'` (the enum is hidden until media_type flips). Then `ffmpeg.format='MPEG4'`, `codec='H264'`, `constant_rate_factor='HIGH'`, `audio_codec='NONE'`.
- Prefer **ops-free bmesh** (`bmesh.new()/create_cone/to_mesh`) for building meshes — operators with `context.object` assumptions break headless.
- **Reading pose bone world transforms after IK/constraints:** use the **evaluated** object: `obj.evaluated_get(depsgraph).pose.bones[...]`, and `view_layer.update()` after each change.
- The **`CINE_WHEEL_SPIN` scale (~1.15) inflates its children** — always confirm final wheel size by rendering, not by the local scale number.
- **Do not edit `.blend`-adjacent files with a text-Edit tool on this mount** (it can corrupt). Blender CAN read the Desktop repo directly.
- Full-width characters sometimes sneak into pasted code (`）` vs `)`), causing SyntaxErrors — type ASCII.

## 7) Final render settings
`engine=BLENDER_EEVEE`, `resolution 1920×1080 @100%`, `use_motion_blur=True`, `taa_render_samples≈32`, `fps=30`, `frame 1–300`, camera=`CAM`, `film_transparent=False`. Output FFMPEG H.264 `.mp4` to `animal-kart/_shots/` (use a fresh name; ~3 min at ~0.6 s/frame).

## 8) Definition of done
A `CAM` render where: the fox **locks eyes with the lens**, both hands **grip a chunky, ~10%-smaller, top-forward wheel**, **arms are straight/untwisted/symmetric**, the wheel is **attached to the kart by an obvious column into the cowl**, and the drive-by plays clean — verified from top/side/below/front, **shown to Sam**, then rendered to `.mp4`.

---
**NEW (2026-07-17): before re-attempting the grip, READ `animal-kart/docs/BLENDER_HAND_RIG_KNOWLEDGE.md`** — tutorial digest. Key: non-uniform finger bone ROLL is the #1 cause of the splay/twist → Ctrl+N recalc roll BEFORE curling; drive each finger with ONE curl control (no per-finger splay); Child-Of-lock the grip controls to the wheel; pole target to untwist the forearm; bake LAST.
