# NEO COMMAND — Fox HERO SHOT (10s): look-to-camera → (blink) → drive-by

*Written for Neo. This is the directed hero shot Sam wants first. It BUILDS ON `PROMPT_driving_cinematic_fox_penguin_all_karts.md` — use that document for all rig/asset/build rules (one-armature retarget, baked hands + fox fingers, textures + lights, tire roll = ω·v⁻¹... i.e. ω = v/r). THIS doc adds the DIRECTION: the beats, the camera, and the facial animation.*

Racer = Fox (Vex), Kart = Roadster (the approval hero from the base prompt's matrix). Output = a 10-second video.

---

## 1. The shot, in one line
The fox is driving, looks straight into the camera and (optionally) blinks, then hits the gas and drives past while the camera follows him off down the road.

## 2. Beat sheet (10 s @ 30 fps = 300 frames)
| Time | Beat | What happens |
|---|---|---|
| 0.0–2.5s | **Connect** | Fox framed front-3/4, driving idle (retargeted Driving motion), hands on the wheel. Head eases around to look **into the lens** and holds eye contact. Optional single **blink** ~1.5s. |
| 2.5–3.5s | **Anticipation** | He looks back to the road, small lean/rev, grip tightens, front wheels start to roll. |
| 3.5–7.0s | **Drive-by** | Kart accelerates and passes the camera; wheels spin **up** in sync as speed ramps; camera pans to follow him through frame. |
| 7.0–10.0s | **Away** | Camera settles behind him (rear-3/4) as he drives off down the road and recedes. Motion blur; optional dust/speed lines. |

## 3. Camera plan
One continuous move reads smoother than a cut, but either works:
- **0.0–3.5s** — near, locked or slow push-in, front-3/4 on the driver + wheel + the near front tire (so the eye-contact + hands land).
- **3.5–7.0s** — pan / gentle whip to follow as he passes.
- **7.0–10.0s** — widen to a rear-3/4 as he drives away; hold on the receding kart.
Enable motion blur. A touch of handheld noise on the camera sells "filmed."

## 4. Facial animation — what the rig CAN and CAN'T do (verified 2026-07-16)
- **Look-to-camera — YES (guaranteed).** Rotate the head chain (`Bone_024` → 023 → 022 → 021) so the muzzle aims at the active camera. Easiest reliable way: a Track/LookAt from the head bone to an empty parented near the camera, then **bake** it to keyframes. Ease in ~0.5s, hold eye contact through beat 1, release when he looks back to the road (~2.5–3.0s). Anatomy note (g53): the fox muzzle rests ~43° up by design — aim the *gaze*, don't force the head flat.
- **Blink — the rig has NO eyelid bones, NO jaw, and NO facial blendshapes** (head chain is bare; the single mesh has 0 morph targets; eyes are baked into one texture). So a real blink is **not** available as-is. Because this is a rendered cinematic (not the game), you may ADD it:
  - **Recommended:** author one `eyes_closed` shape key — sculpt the upper-lid/eye area closed on a duplicate, add it as a shape key, and keyframe value 0→1→0 over ~5–6 frames (~0.15s) for a single crisp blink at ~1.5s.
  - **Alt:** a 2–3 frame swap to a painted "closed-eye" texture/material (more setup).
  - **If not worth it:** skip the blink — the look-to-camera carries the moment on its own. (Sam scoped the blink as "if you can.")
  Do NOT fake a blink by scaling the whole head or flashing a black plane — it reads as a glitch.

## 5. Motion & tire sync (ties to the base prompt)
- Body/arms = the retargeted **Driving.fbx** motion baked onto the fox's OWN rig (base prompt §4a-b; one armature, Mixamo rig deleted). Layer the head-look ON TOP of that clip (head-look wins over the clip's head, same idea as the game's `_apply_head_bone`).
- Wheels roll at **ω = v/r**, r = 0.38. **Ramp v** from ~0 during Connect to cruising (~8–10 m/s) across Anticipation→Drive-by, so the tire spin visibly matches the acceleration — that's the "tires turning synced with the driving movement" Sam asked for. Wheel centres = roadster `wheel_pivots` (base prompt appendix / read from `manifest.gd`).

## 6. Render + gate
Eevee Next, 1920×1080 (ask Sam if he wants 1080×1920 mobile), 30 fps, 300 frames, motion blur ON, HDRI or 3-point light, all fox + roadster textures wired (base_color/normal/MR/emissive — do NOT ship the g61 black blob). Output → `_shots/cine_fox_roadster_hero.mp4`. **Sam eyeballs this before anything else is rendered.** Save the `.blend` under `tools/cine/` so it's re-renderable.

## 7. Verify before you report
1. **One armature** — the MESH deforms; no orphan skeleton floating beside the kart (the exact bug from `hands are completly off.mp4`).
2. From the CAMERA's view, the fox's gaze actually meets the lens during beat 1 (check the camera render, not the viewport).
3. If included, the blink is a single clean close-open (~0.15s), eyes fully open otherwise — not half-lidded or strobing.
4. Hands stay on the wheel (fingers wrapped) through the whole shot.
5. Tire spin matches the speed ramp; no wagon-wheel reversal during the pass.
6. Lit + textured; no clipping through seat/wheel; kart exits frame cleanly.
7. 10.0s duration. Sam clip approval = the gate. >100 lines of any script → route via Claudinho.

## 8. Read first
`PROMPT_driving_cinematic_fox_penguin_all_karts.md` (the pipeline), `docs/GODOT_MOVEMENT_KNOWLEDGE.md` (§1, §5, g54/g61), and memories `animal-kart-driving-cinematic`, `animal-kart-driving-clip-g60`. Write any new facial/cinematic lesson back into the knowledge file.
