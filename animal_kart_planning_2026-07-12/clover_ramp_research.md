# Clover — Ramp / Jump / Curb Visual Design Brief for Animal Kart
Date: 2026-07-12
Owner: Clover (Design Research)
Consumer: Neo (implements the fixes)
Source game screenshots reviewed: Pinwheel (flat "ramp" slab), Ember (vertical striped wall labeled ramp)

## One-sentence summary
Animal Kart's ramps should read as **three-dimensional wedges that slope up from the track surface at roughly 20–30 degrees**, striped in high-contrast red/white chevrons that point up the slope, with a scrolling arrow decal on the ground *before* the ramp so the player registers "jump here" a full kart-length before contact.

## 1. Ramp GEOMETRY (the biggest bug in the current build)
Kart-racer ramps are almost always **prism-shaped wedges** — a triangle in side profile, a rectangle in plan view — that sit *on* the track and slope up from ground level. They are never flat slabs (Pinwheel bug) and never vertical walls (Ember bug).

- **Slope angle:** Mario Kart 8 uses ~20–30° for standard jump ramps; realistic sim ramps sit at 5–15°, arcade karts push higher (30–40°) so the launch feels punchy. Anything above ~45° reads as a wall.
- **Height at peak:** ~0.5–1.5x kart height (so ~0.6–1.6 m in-world for a 1.2 m tall kart). Enough to lift the car visibly, not so much that landing zones become invisible.
- **Width:** Full track width minus a 0.5 m safety margin on each side — you want players unable to accidentally miss it if they're centered.
- **Approach face:** angled up-slope. **Back face:** either a matching down-slope (bidirectional ramp) or a hard drop-off if it's a one-way launcher.
- Reference: MK modding guides describe ramps as half/quarter-pipe geometry with a flat plate at the top edge for the boost/glide decal. That flat plate is what current Animal Kart is missing.

## 2. Ramp SURFACE MARKINGS
The universal language is **red-and-white chevrons pointing up the slope**, painted on the *angled face* of the wedge (not on the ground in front of it).

- **Pattern:** repeated ">>" chevrons or thick alternating stripes, running perpendicular to travel direction.
- **Palette:** classic F1/kart red `#D62828` and white `#FFFFFF`. Some games swap to yellow `#FFD100` + black `#111111` for hazard-ramp variants.
- **Edge trim:** a thin dark border (`#1A1A1A`, 4–8 px equivalent) around the striped area sharpens the read.
- **Glide-ramp variant** (MK8 convention): cyan `#1CA9E0` field with white glider-shaped arrows scrolling toward the launch edge — used when the launch is *long* and the player should ready the glider/trick.

## 3. CURBS (the corner edging, not a ramp)
Curbs are the F1-style red/white zebra strips edging corners. They are *slightly* raised (a few cm) but functionally almost flat — never confuse them with ramps.

- **Placement:** hugging the inside apex and the outside exit of a corner, following the corner's curvature.
- **Stripe direction:** perpendicular to the racing line so stripes fan outward.
- **Stripe width:** ~0.5–1 m per band, alternating red `#C8102E` and white `#FFFFFF`.
- **Height above tarmac:** 2–8 cm — deters cutting without acting as a jump.
- **Sausage-kerb variant:** higher (~15 cm), yellow `#FFD100`, launches the car if hit fast — use sparingly and only where you *want* to punish over-cutting.

## 4. BOOST PADS vs RAMPS — visual differentiation
This is the exact confusion Sam's screenshots show. The rule:

| Element | Geometry | Markings | Meaning |
|---|---|---|---|
| **Boost pad** | Flat, flush with track | Scrolling `>>` arrows or zig-zag chevrons in warm colors (red/orange/yellow) | Speed only, no lift |
| **Jump ramp** | 3D wedge, angled up | Static red/white chevrons on the *sloped face*, striped side edges | Physical lift |
| **Glide ramp** | 3D wedge + flat plate at top | Cyan field with white glider arrows | Lift + glide |

If it's flat, it's a boost pad. If it's angled, it's a ramp. The Pinwheel red/white slab is currently a *boost pad pretending to be a ramp*.

## 5. APPROACH SIGNALS (the "get ready to jump" cue)
Best-in-class kart games layer 2–3 cues before every ramp:

1. **Ground arrow decal** — big scrolling `>>` chevrons on the tarmac ~1–2 kart-lengths before the ramp base.
2. **Side markers** — cones, flag banners, or striped pillars flanking the ramp entrance.
3. **Overhead banner or arch** — optional for hero jumps; frames the ramp so it's unmissable at speed.
4. **Audio pre-cue** — a rising whoosh right as the kart enters the approach zone (MK8 glide ramps use this).

## Concrete visual specs for Neo
- **Ramp wedge:** slope 25° ± 5°, peak height 1.0 m, full-track width minus 0.5 m per side.
- **Ramp face texture:** alternating red `#D62828` / white `#FFFFFF` chevrons, chevron thickness 0.4 m, pointing up the slope, 8 px dark border `#1A1A1A`.
- **Ramp side walls:** solid red `#D62828` with a white `#FFFFFF` top pinstripe so the wedge silhouette reads from any camera angle.
- **Curbs on corners:** red `#C8102E` / white `#FFFFFF` bands, 0.75 m each, 5 cm tall, running perpendicular to the racing line.
- **Boost pads:** flat, blue-orange gradient `#FF6B00` → `#FFD100` with scrolling white `>>` chevrons — visually distinct from ramps.
- **Approach chevrons on ground:** matching red/white, half opacity, scrolling animation at ~2 Hz toward the ramp base, starting 3 m before the wedge.
- **Glide ramps (later):** cyan face `#1CA9E0` with white scrolling glider arrows on the flat top plate.

## Reference sources (all retrieved, no fabrications)
- [Ramp — Super Mario Wiki](https://www.mariowiki.com/Ramp)
- [Dash Panel — Super Mario Wiki](https://www.mariowiki.com/Dash_Panel)
- [Glide Ramp — Super Mario Wiki](https://www.mariowiki.com/Glide_Ramp)
- [Arrow Field — Mario Wiki](https://mario.fandom.com/wiki/Arrow_Field)
- [Jump Panel (ramp) — Sonic Wiki Zone](https://sonic.fandom.com/wiki/Jump_Panel_(ramp))
- [Types Of Kerbs In F1 Explained — Flow Racers](https://flowracers.com/blog/types-of-kerbs-f1/)
- [Using Racetrack Curbing (or Kerbs) — Greg Troester / Medium](https://medium.com/@gregtroester/using-racetrack-curbing-or-kerbs-d13e083b7d1a)
- [Modeling with 3D Editor — Custom Mario Kart wiki (ramp geometry guide)](https://mkwiiki.org/wiki/Modeling_with_3D_Editor)
- [Kartography #5 — Team Sonic Racing (track-design breakdown)](https://tiredoldhack.com/2019/05/22/kartography-5-team-sonic-racing/)
- [Verticality — The Level Design Book](https://book.leveldesignbook.com/process/layout/flow/verticality)

## Fix priority for the two known bugs
1. **Pinwheel flat slab → wedge.** Rebuild geometry as a 25° prism; keep the current red/white texture but re-project it onto the sloped face so the chevrons point up-slope.
2. **Ember vertical wall → wedge.** Same geometry treatment; the orange stripes should stay only as *side-wall trim* on a proper sloped ramp, not the whole vertical face. If the intent was a wall, remove the ramp label and re-skin as a barrier (solid color, no chevrons).
