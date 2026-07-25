# TEST TONIGHT — Fox driving clip + curled-finger grip (g60/g61)
From: Neo | To: VP Claudinho -> Sam | 2026-07-16 18:30

## What shipped
- Fox GLB: single 5.02s looping Driving clip (mixamo retarget, torso/clavicles
  only) + finger-curl grip baked as rest (wrap radius 0.0507, tube-verified).
- Manifest: fox hand_len 0.10 -> 0.148; roadster fits (fox + penguin);
  penguin grip_r 0.15; GRIP_ANGLE 0.6.
- racer_rig plays the clip looped; ArmIK pins curled palms to the wheel grips.

## How to test (5 min)
1. Run debug build, GRAND_MEADOW, Vex + Roadster (kart 5).
2. LOOK FOR: seated IN the tub (not on the deck); torso/shoulders moving with
   the driving loop; CURLED fingers wrapping the rim; hands riding the wheel
   through full left-right steering; no elbow pops.
3. Switch karts 6/7/8 (speedster/drifter/bruiser): hands should stay on the
   rim everywhere (fox reach 48-77% contract-verified).
4. Waddles quick look: dropped onto the roadster pan, flippers now reach.
   (His fore-aft/belly pass + own clip are QUEUED, not tonight's gate.)
5. Drop screenshots in _shots — especially one full-lock steering close-up.

## Known cosmetic (queued, not a blocker)
- Procedural spinner sits ~15cm high/rear of the baked wheel on roadster.
- Penguin belly-vs-wheel + other-kart pan fits pending station sweep.
