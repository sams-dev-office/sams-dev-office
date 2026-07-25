# NEO COMMAND — Connect the "Driving" animation to Vex (fox) + lock hands & fingers on the wheel

*Scope: **fox (Vex) only**. Written for Neo. The "Current state" section below was verified against the repo on 2026-07-16 — it is checked fact, not assumption, but re-verify anything before you ship on top of it.*

---

## 0. Objective (one line)
Retarget the downloaded Mixamo **Driving** clip onto the fox rig and ship it as the fox GLB's single looping drive animation, so **Vex sits naturally and drives**, with the **curled hand + fingers seated precisely on the steering-wheel rim**.

**Read this carefully:** the driving *motion* is baked into the GLB as a clip; the *hands* are **NOT** baked — they stay pinned to the wheel by the runtime `ArmIKModifier` every frame (see §3). Do not bake a grip pose. Fox only — do not touch penguin / koala / hamster.

---

## 1. Read before you touch anything (non-negotiable)
- `animal-kart/docs/GODOT_MOVEMENT_KNOWLEDGE.md` — the whole file. Especially §1 (bake-pose-as-rest), §2 (animation architecture / occlusion), §3 (hands-on-wheel IK), §6 (retargeting + weight-truth), and the **g54 / g55 / g57 / g59 / g60** post-mortems. Standing rule (Sam): read it before ANY movement work, and write new lessons back into it when you finish.
- Memories: `animal-kart-driving-clip-g60`, `animal-kart-hands-on-wheel-ik`, `animal-kart-rigged-racer-pipeline`, `animal-kart-verify-dont-trust`.

State in your report that you've read these.

---

## 2. Current state — verified for you (don't re-derive; DO re-confirm before overwriting)
- **Downloaded clip:** `animation_library/mixamo/Driving.fbx` (office root). That folder is **NOT readable by Blender's Sam-Dev user** (permissions — g54). It is already staged to the readable, `.gdignore`'d copy Blender reads from: **`animal-kart/tools/mocap/Driving.fbx`** — use that one.
- **Fox model:** `animal-kart/assets/models/racer_fox_v3_seated.glb` — 67-bone UniRig skeleton, floor origin, seated pose baked as rest. It currently holds **exactly 1 clip named `"Animation"` with 4 channels.** First job: parse it and read WHICH bones those 4 channels target, to decide whether it is already the Driving retarget (spine + chest + 2 clavicles ≈ 4 channels) or the stale synthesized idle from g54/g55. Do not blindly overwrite.
- **Godot wiring already exists (g60):** `scripts/kart/racer_rig.gd::_setup_skeletal` auto-plays the GLB's first clip on `LOOP_LINEAR` and expects a **torso-only** Driving retarget. `ArmIKModifier` (installed by `attach_wheel_grips`) re-pins the hands AFTER every `AnimationMixer` tick — that is exactly why torso motion is safe again (the g57 hazard was reverted). So once the fox GLB carries the right single clip, it plays and pins automatically.
- **Manifest (fox):** `scripts/core/manifest.gd` — `scale 1.02, y −0.40, z_off −0.10, head_bone "Bone_024"`, `arms` L `["Bone_028","Bone_027","Bone_026"]` R `["Bone_033","Bone_032","Bone_031"]`, `hand_len 0.10`. Consts in `racer_rig.gd`: `GRIP_ANGLE 0.7` rad ("10 and 2"), `WHEEL_RIM_R 0.22`.
- **Fingers:** the fox rig has **NO finger bones** — arms are shoulder/elbow/wrist only. The fingers are a **curl sculpted into the hand mesh**; the IK wrist rides along keeping that baked curl (`arm_ik_modifier.gd:96`). Sam's decision: get "fingers precisely holding" by **improving the mesh curl + wrist seating**, NOT by adding finger bones.

---

## 3. Why the hands are NOT part of the bake (read before you "fix" them)
g59 forensics: a baked grip pose is a contract nothing enforces — the 14:46 re-export shipped fox palms ~15 cm off the rim with zero errors. The fix is runtime two-bone IK: grips are NODES on the wheel `Spin`, and `ArmIKModifier` re-solves shoulder/elbow each frame so the palm meets the rim at any steering angle. Consequences for this task:
- The Driving clip's **arm** tracks are overridden by the IK every frame — intended. Don't fight it; strip them from the retarget.
- The Driving clip's **head/neck** tracks are cancelled (head bone is runtime-pinned by `_apply_head_bone`). Strip them too.
- Therefore the ONLY part of the clip that READS in gameplay is the **torso between the seatback top and the neck** (g55: the seatback occludes the lower torso from the chase cam). Keep the retarget to weight-verified spine / chest / clavicle bones.

---

## 4. The plan

### a. Retarget Driving.fbx → fox spine/chest/clavicles
- Read from `tools/mocap/Driving.fbx` (Mixamo skeleton = `mixamorig:*`).
- **Do NOT do a direct rotation transfer** — g54 proved Mixamo→UniRig direct transfer yields garbage axes (a constant posture offset tipped the fox backward). Use the vetted recipe: per weight-verified target bone, sample the matching Mixamo bone's armature-space rotation delta per frame, slerp toward identity (chibi scale ~0.45), apply about the racer bone's rest head, keyframe every 3rd frame. (If Wise Guy has since vetted BoneMap / AutoRig Pro, you may use it — but verify axis correctness closed-loop regardless.)
- **Vertex weights are the ONLY truth** for which bone drives the chest/clavicles — sample the region's verts and read dominant vertex groups. Do not trust the geometric classifier (it mislabeled the penguin's flippers).
- Make it a **seamless loop**: first-frame pose == last-frame pose.

### b. Keep exactly ONE clip
- Export with `export_animation_mode='ACTIVE_ACTIONS'` so ONLY the cleaned Driving action ships. `RacerRig` plays `get_animation_list()[0]`; a stray raw-Mixamo action targeting `mixamorig:*` = silent no-op (g54). Parse the exported GLB and assert exactly 1 animation.

### c. Fingers + grip seating (the "precisely holding" ask)
- In the Blender fitting station, rebuild the EXACT in-game assembly from the SHIPPED GLBs (g53/g56): fox + roadster + procedural wheel (torus r `0.22*1.15` at `WebConvert.pos(wheel_knob)*1.15`). Save nothing in the scene.
- Sculpt/adjust the **hand-mesh finger curl** so the curled fingers wrap a rim of radius `WHEEL_RIM_R = 0.22`; then **bake-pose-as-rest** so the curl survives to Godot.
- Re-check `hand_len` (0.10) and `GRIP_ANGLE` (0.7) so the curled **palm** (not the wrist) lands on the rim at "10 and 2".
- Verify with the g59 IK numeric sim (steer −1 / 0 / +1 × sway extremes): wrist→grip error < 1e-4, no elbow inversion, reach within limit. Then eyeball in-game.

### d. Natural seating
- Confirm seat contact and posture: fox `y −0.40`, `z_off −0.10` (g57 nudged from −0.367 to kill a ~3 cm float). Shoulders should read relaxed, not hunched — the retarget must NOT introduce a posture offset (the g54 backward-tip trap). One in-game `y` nudge is allowed after the station (g57).

### e. Export (bake-pose-as-rest — the ONLY method that survives to Godot)
- Follow §1 recipe exactly: pose → `modifier_apply` the Armature modifier on the mesh → re-add the Armature modifier → `bpy.ops.pose.armature_apply(selected=False)` → export GLB. **`export_current_frame=True` does NOT bake the pose** (Godot gets the A-pose) — never use it.
- Strip the junk 42-vert `Icosphere` if present; verify the exported GLB by PARSING it (1 mesh, 1 skin, 1 anim, materials wired), not by scene state or re-import.

### f. Connect in Godot (mostly wired already — verify, don't rebuild)
- With the correct single clip in the fox GLB, `_setup_skeletal` plays it looped automatically and `attach_wheel_grips` installs the ArmIK. Run the game and confirm: (1) hands stay on the rim through a full steer sweep + idle sway (no drift, no detach); (2) the torso/shoulders show subtle driving life above the seatback; (3) head-look and steer-lean still work.
- If the clip barely reads because of occlusion, **extract its feel onto `BodyPivot`** (`racer_rig._pose_body`, g55) rather than cranking the clip amplitude.

---

## 5. Hard rules / do-nots
- **ONE** animation per racer GLB. Verify by parsing.
- **Bake-pose-as-rest** only. Never `export_current_frame=True`.
- **Never** bake the grip / never keyframe the hands onto the wheel — runtime IK owns the hands.
- **No finger bones.** Improve the mesh curl only.
- **Torso-only** retarget (strip arm / head / leg tracks) — everything else is overridden or occluded.
- **The Edit tool corrupts this mount** — make any `.gd` / `.py` change via scripted exact-match python replacement, then re-verify with gdtoolkit `gdparse`.
- **Blender scene state is disposable** — rebuild the station from shipped GLBs; ship files, save nothing in the scene.

---

## 6. Verify before you report (the g54/g59 battery)
1. Numeric loop closure (first frame == last frame).
2. Per-frame pose angles sane (no backward tip, no shoulder pop).
3. Exported-GLB parse: exactly 1 anim, expected channels/bones only (torso), materials wired, 1 mesh/skin, no Icosphere.
4. IK sim pass for the hands (§4c) + station render at motion extremes (A/B pair).
5. `gdparse` clean on every touched script.
6. **Godot run + Sam screenshot = the acceptance gate.**
7. If the change is >100 lines, route it for Sam-test approval via Claudinho before shipping (office rule).

---

## 7. Done =
- Fox GLB ships exactly one looping Driving clip on weight-verified torso bones; nothing else.
- Vex sits naturally; curled fingers/palm wrap the rim; hands stay pinned through steering and sway with zero drift; torso life reads above the seatback; head-look + steer-lean intact.
- All §6 checks pass, Sam has eyeballed it, and you've written the g60/g61 lessons back into `docs/GODOT_MOVEMENT_KNOWLEDGE.md` (record the finger-curl wrap radius you settled on).
