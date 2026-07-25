# NEO COMMAND — Blender DRIVING CINEMATIC (baked + rendered): Fox + Penguin × all 4 karts

*Full restart. Written for Neo. Prepared by Claude after reading the repo AND Sam's failure shots/video (2026-07-16). This is a NEW, parallel deliverable — it does not replace or touch the g59 game rig.*

---

## 0. What this is, and why we restarted
Sam reviewed the g60/g61 in-game result and rejected it. `_shots/hands are completly off.mp4` and `movement didnt sync with fox model.png` show the Driving animation playing on a **separate, orphaned armature floating beside the kart**, while the fox **mesh sits frozen in the seat with its hands off the wheel**.

Decision (Sam, 2026-07-16):
- **Deliverable = a reliable Blender-rendered driving CINEMATIC (a video).** Everything is baked and rendered in Blender. Nothing depends on Godot runtime IK or physics.
- **Full restart** — rebuild from clean source, re-do the retarget from scratch.
- **Scope = Fox (Vex) AND Penguin (Waddles), each in all four karts** (roadster, speedster, drifter, bruiser).
- The g59 runtime-IK **game rig stays untouched on its own branch.** This cinematic is a separate artifact (marketing / visual target).

## 1. The bug that sank the last attempt — do NOT repeat
The video is diagnostic: there were **TWO armatures**. The Driving action was left on the Mixamo/source rig (or a duplicate) that animated in empty space, while the mesh stayed bound to a different, static seated armature → "didn't sync" + "hands completely off."

**IRON RULE: one armature only — the racer's own UniRig skeleton.** Retarget the Driving motion ONTO that bound skeleton, bake it to keyframes on its deform bones, then **DELETE the Mixamo source armature** before you preview or render. At playback the **mesh must deform**. If you ever see a lone skeleton moving next to a frozen mesh, STOP — the orphan-rig bug is back.

## 2. Golden rules (cinematic edition)
- ONE armature (the racer's rig). Delete the Mixamo rig after retarget.
- Hands are **BAKED** onto the wheel here. (g59's "never bake grips" is a GAME rule — it exists because the game re-exports and the wheel turns at runtime. For a controlled render, baked hand constraints are correct and reliable.)
- **Wire the textures and LIGHT the scene.** The g61 renders came out pure black = materials unwired / no lights. Every racer & kart ships base_color / normal / metallic_roughness / emissive JPGs beside its GLB — connect them.
- Tires roll **in sync by construction** (roll-without-slip, ω = v/r) — §4e.
- Save the final `.blend` for this cinematic (under `tools/cine/` or `_shots/`) so re-renders are reproducible. (This departs from the game pipeline's "save nothing in the scene" — a cinematic must be re-renderable.)
- This job outputs a **VIDEO, not model changes.** Do NOT overwrite any game GLBs. The Edit tool corrupts this mount — if you touch any `.gd/.py`, use scripted python replacement + `gdparse` (you likely touch no game code here).

## 3. Source assets (verified on disk 2026-07-16)
| Thing | Path |
|---|---|
| Driving mocap | `tools/mocap/Driving.fbx` (Blender-readable staged copy; office-root `animation_library/` is NOT readable by the Sam-Dev user) |
| Fox A-pose (clean start) | `assets/models/racer_fox_v3_raw.glb` (rigged, 67 bones, textures alongside) |
| Penguin A-pose (clean start) | `assets/models/racer_penguin_v2_raw.glb` |
| Karts | `assets/models/kart_{roadster,speedster,drifter}_raw.glb`, `kart_bruiser_v2_raw.glb` (baked wheels included) |
| Cosmetic wheels (optional swap) | `assets/models/wheels/wheel_{monster,neon,paw,whitewall}_raw.glb` |

Start each racer from the **A-pose raw GLB** (clean bind, no prior baked pose to fight).

## 4. Pipeline (per racer × kart)
**a. Clean import (one armature).** Import the racer A-pose GLB → keep exactly ONE armature + its mesh; delete the junk 42-vert Icosphere if present. Import the kart GLB. No duplicate rigs anywhere in the scene.

**b. Retarget Driving.fbx onto the racer's OWN rig.** Import Driving.fbx, map `mixamorig:*` → the racer's weight-verified bones (vertex weights are the only truth — g54), bake the motion as keyframes on the racer's bones, then **delete the Mixamo armature**. Confirm the mesh deforms (§1). Trim to the hero length and make it loop cleanly (first frame == last).

**c. Seat the racer naturally.** Place it in the kart seat using the Appendix seat/offset numbers as the starting layout. Hips/feet settle into the seat, shoulders relaxed, head up, no backward tip (g54 trap).

**d. Hands + fingers on the wheel (baked).** Put empties on the steering-wheel rim at "10 and 2"; constrain each wrist to its grip empty, then:
- **Fox:** pose the finger bones to wrap the rim — curl ≈ 40/40/30/20°, thumb 25/25/20/15°, wrap radius ≈ 0.05 model units. Fox HAS full fingers (L thumb 038-chain + 042/046/050; R 054/058/062/066). Bake.
- **Penguin:** **no finger bones** (verified — flippers are a simple 3-bone paddle). Seat the flipper tips flush on the rim; no curl.
Bake the hand/finger pose so the grip holds for the whole clip. If the wheel steers slightly, parent the grip empties to the wheel so the hands follow.

**e. Tires synced (roll without slip).** Spin each wheel about its axle at **ω = v / r**, r = 0.38. Make "synced" true by construction:
- *Travelling shot (recommended):* move the whole kart+racer forward at v and roll the wheels at ω=v/r → perfectly synced. Camera tracks alongside.
- *Hero/static shot:* kart in place, wheels spin at ω=v/r, scroll a ground plane/texture at v for the sense of motion.
Pick v ≈ 6–8 m/s, enable motion blur, and eyeball for wagon-wheel strobing. Wheel centres = each kart's `wheel_pivots` (Appendix; read the exact array from `manifest.gd`).

**f. Camera, light, materials.** Wire racer + kart textures. Light with an HDRI or a 3-point rig (not the black blob from g61). Camera: slow push-in or a 3/4 tracking shot framing the driver + wheel + a front tire. Default 1920×1080 (landscape marketing); ask Sam if he wants 1080×1920 for mobile/social.

**g. 10-second render — BEFORE saving anything to the project.** Render 10 s (Eevee Next, 30 fps = 300 frames, motion blur on) to `_shots/cine_<racer>_<kart>.mp4`. This is the QA gate: Sam eyeballs it first. Only after approval is it final.

## 5. Render matrix & order
8 combos: {fox, penguin} × {roadster, speedster, drifter, bruiser}. **Render fox + roadster FIRST**, get Sam's sign-off on look / motion / tire-sync, THEN batch the remaining 7. Never mass-render before the hero shot is approved.

## 6. Verify before you report
1. Playback shows the **mesh deforming** — no orphan skeleton, no frozen mesh (§1).
2. Hands stay on the rim the whole clip; fox fingers wrapped; penguin flippers flush.
3. Tires roll synced, no strobe; kart travel and wheel spin agree.
4. Scene is lit and textured (not black); no racer clipping through seat/wheel.
5. 10 s render exists at `_shots/`, plays clean.
6. Sam clip approval = the gate. >100 lines of any script → route via Claudinho.

## 7. Appendix — exact numbers (manifest.gd, 2026-07-16)
### Racers
| Racer | A-pose model | scale | seat y | z_off | head_bone | arm chains L / R | fingers |
|---|---|---|---|---|---|---|---|
| Fox (Vex) | racer_fox_v3_raw.glb | 1.02 | −0.40 | −0.10 | Bone_024 | 028/027/026 · 033/032/031 | YES — 4 digits×4 seg/hand; curl 40/40/30/20°, thumb 25/25/20/15° |
| Penguin (Waddles) | racer_penguin_v2_raw.glb | 1.03 | −0.44 | −0.12 | Bone_034 | 027/026/025 · 032/031/030 | NONE — flipper-tip contact, no curl |

### Karts (yaw = +90°/PI·2⁻¹; wheel radius r = 0.38; wheel knob = [x,y,z,tilt_x], tilt −0.9)
| Kart | Model | scale | y | upscale | seat (x,y,z) | wheel knob | front / rear wheel_pivots* |
|---|---|---|---|---|---|---|---|
| Roadster | kart_roadster_raw.glb | 1.32 | 0.61 | 1.15 | 0, 0.85, −0.4 | 0, 1.02, 0.01, −0.9 | ±0.85 z0.8 / ±0.85 z−0.85 |
| Speedster | kart_speedster_raw.glb | 1.38 | 0.62 | 1.15 | 0, 0.58, −0.37 | 0, 0.75, 0.04, −0.9 | ±0.74 z0.41 / ±0.79 z−0.64 |
| Drifter | kart_drifter_raw.glb | 1.14 | 0.68 | 1.15 | 0, 0.66, −0.15 | 0, 0.83, 0.26, −0.9 | ±0.71 z0.64 / ±0.71 z−0.63 |
| Bruiser | kart_bruiser_v2_raw.glb | 1.36 | 0.96 | 1.0 (none!) | 0, 0.83, −0.35 | 0, 1.03, 0.12, −0.9 | ±0.73 z0.58 / ±0.71 z−0.68 |

\* Read the exact `wheel_pivots` array from `manifest.gd` before use. seat/wheel are WEB kart space (nose = −X, yaw adds 180°); for a render they're only a starting LAYOUT — pixel-exact web-space match is NOT required for a video, just make it look right.

## 8. Read before you start
`docs/GODOT_MOVEMENT_KNOWLEDGE.md` (§1 bake-pose-as-rest, §5 fitting station, g54/g61 traps) + memories `animal-kart-driving-cinematic`, `animal-kart-driving-clip-g60`, `animal-kart-rigged-racer-pipeline`, `animal-kart-verify-dont-trust`. Write new lessons back into the knowledge file.
