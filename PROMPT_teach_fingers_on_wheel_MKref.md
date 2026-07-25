# TEACHING PROMPT — How to pose fingers/hands GRIPPING a steering wheel
### (Reference-grounded in *Mario Kart World – All Character Idle Animations*, analyzed frame-by-frame)

> Paste this into the tab doing the Blender fox-roadster grip. It tells you **exactly** how Nintendo poses hands on the kart wheel and how to reproduce that on the fox rig, in rig terms + angles. It exists because an earlier attempt failed by **splaying individual fingers** and **placing hands at the hub**. Do the opposite.

---

## 1) What the reference actually shows (verified from the video)
The compilation is mostly *idle gestures* (hands come OFF the wheel to wave), but the neutral driving grip is clear in the frames where hands are ON the wheel (best frame: the football-helmet racer, plus Bowser Jr / Shy Guy / Penguin / Koopa segments):

1. **Wheel design:** a **thin ring** (small — about one shoulder-width) on a **vertical column straight down into the dash**, with a small **hub cap** where the column meets the wheel. (This matches the fox kart's column-into-center setup — good.)
2. **Hand placement:** **LEFT hand at ~9 o'clock, RIGHT hand at ~3 o'clock** — the **horizontal sides** of the rim. Sometimes a touch lower (≈8-and-4). **Never at the top (12), never bunched at the hub.** Because the wheel is small, the two hands sit fairly **close together and close to the center**, but each is clearly out on the **rim**, not the spokes.
3. **Hand shape = a closed fist/mitten wrapping the rim as ONE unit.** The fingers curl **together** over the **far** side of the rim; the **thumb wraps the near/top** side; the rim sits in the crook between fingers and palm. Knuckles face up/forward. **Fingers are NOT spread apart** and do **not** stick out past the rim — the whole hand reads as one rounded wrap.
4. **Wrist / forearm:** the forearm comes **up and inward from below-outside**; a slight **wrist break** aligns the hand to the rim's local direction. The **back of the hand** faces up/toward the driver.
5. **Elbows:** bent (~90–110°), pointing **down and slightly out** — not flared wide, not pinned to the ribs.
6. **Symmetry:** left and right are mirror images.

**One-sentence summary:** *Two relaxed fists at 9-and-3 on the rim, fingers curled together over the far side with the thumb on the near side, elbows down-and-out, mirrored — simple and unified, never splayed.*

---

## 2) Why the last Blender attempt looked wrong (fix these)
- ❌ Hands were pinned to the **hub/center** (grips 0.24 off the rim plane). ✅ Put grips **out on the rim at 9-and-3**.
- ❌ Individual fingers were **curled separately and splayed**, poking past a thin rim. ✅ Curl the fingers **as a group, parallel, tips reaching the far/under side** — read as a fist.
- ❌ "wrist-to-grip = 0.000" was treated as success. ✅ That only means the wrist bone hit a point; **judge the hand from a rendered top/side/below crop.**

---

## 3) Rig-term recipe for the fox (uses the names in `PROMPT_fox_roadster_wheel_hands_column.md`)
Bones: L arm `029→028→027(IK)→026→025`, fingers `042/046/050` (+thumb `038`); R arm `034→033→032(IK)→031→030`, fingers `058/062/066` (+thumb `054`). IK targets `CINE_GRIP_L/R`; poles `CINE_POLE_Bone_027/032`.

1. **Grip targets → the rim SIDES.** Place `CINE_GRIP_L` at ~**9 o'clock** and `CINE_GRIP_R` at ~**3 o'clock** on the rim circle (in the wheel plane), symmetric — NOT the top, NOT the hub. Keep each within ~0.85–0.90 of arm reach (move the FOX forward if short, per the other prompt).
2. **Hand orientation.** Roll the wrist/hand (`Bone_026/031`) so the **palm faces the rim tangent** and the **back of the hand faces up/toward the driver** — the fingers must curl *across* the rim tube, not along it.
3. **Finger curl = one unit, over the FAR side.** Curl the 3 fingers **about the rim-tangent axis**, all the **same direction**, tips reaching just past the far/under side of the tube. Keep them **parallel / together** (de-splay: bring the outer fingers toward the middle first). Pick the fold sign empirically (test ±, keep the one that moves the fingertip toward the tube center).
4. **Thumb opposes.** Curl the thumb (`038/054`) over the **near/top** side so the rim is trapped between thumb and fingers.
5. **Elbows down-and-out.** Poles out to the sides and **below** the grips; sweep IK `pole_angle` {0,90,180,-90} and keep the elbow **outboard + below the shoulder** (no centerline crossing, no twist).
6. **Mirror** L and R.

---

## 4) Angles to start from (then verify by render)
| Thing | Start value | Notes |
|---|---|---|
| Left grip clock | **9 o'clock** (rim side, +x) | 8 o'clock for a lower/relaxed look |
| Right grip clock | **3 o'clock** (rim side, −x) | mirror |
| Elbow direction | **down ~35°, out ~20°** | via pole target below+outside |
| Wrist break | **~10–20°** | align back-of-hand up, palm to rim |
| Finger curl (thin rim) | base **50°**, mid **50°**, distal **40°** | wrap over as a fist |
| Finger curl (CHUNKY rim) | base **34°**, mid **38°**, distal **20°** | less curl, rim is fatter |
| Thumb curl | **~30–40°** over the near side | traps the rim |
| Finger splay | **≈0°** | fingers parallel — this is the key fix |

(If the fox wheel is the chunky/fat one, use the "chunky rim" row — a fat rim needs *less* finger curl, and the fist reads even more like Mario's mitten.)

---

## 5) Verify (mandatory, from renders — not metrics)
Render tight crops of the grip from **top, side, below, and the shot camera** (recompute the aim from the live grip midpoint — the kart travels). Confirm on each: fingers wrap the rim **as a group** (no splay, no poke-through), thumb on the near side, hands at **9-and-3**, elbows down-out, arms untwisted. It should read like the Mario Kart fist. Then show Sam before rendering the video.

---
*Reference frames saved in `animal-kart/_shots/` review set / `_mkgrip/` (key frame: `tight_284.png` — football-helmet racer, both fists at 9-and-3).*
