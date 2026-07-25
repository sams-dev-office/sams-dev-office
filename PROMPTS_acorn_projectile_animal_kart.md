# PROMPTS — Animal Kart ACORN SHOT projectile (g89 teleguided ricochet)

> **What this asset is:** the in-world PROJECTILE for the reworked Acorn Shot — rides the road
> path hunting the closest rival ahead, ricochets through 3 victims, pulses a red warning in
> its last 2 seconds. The model must read three things at racing speed: **smart** (it's
> hunting), **hard** (it bounces, never breaks), **state** (amber cruise → fast red pulse).
> Art rule: cartoon gameplay object that pops against the realistic environments; gold-glow
> accents = the item family signature (matches the Pawprint Bubble Cube).
>
> Pipeline: pick winner(s) → Higgsfield concept image → image→3D GLB → Godot.
> Spin, road-following, trail and the red warning pulse are ALL in-engine (procedural /
> shader state — never baked). One mesh, emissive parts on their own material.

## Shared technical suffix (append to every prompt)
```
single object centered, 3/4 view, floating, plain neutral grey studio background, soft even
lighting, bold silhouette, clean stylized 3D cartoon render, vibrant saturated colors, subtle
emissive glow accents, game asset concept art, no text, no watermark
```

## Shared negatives
```
photorealistic, blurry, cluttered background, multiple objects, scene, hands, text, watermark,
particle effects baked into mesh, motion blur
```

---

## 0) GOLDEN ACORN ⭐ CHOSEN (Sam, 2026-07-19) — shining gold + smoke trail
Identity: solid gold = the item-family signature made literal. It gleams while it hunts,
leaves a smoke ribbon down the road, and its shine turns red-hot for the 2-second warning.

**Prompt A v2 — Meshy text-to-3D input (matched to Sam's reference image 2026-07-19: smooth
glossy shell + quilted diamond cap + stem; pushed CUTE + SUPER SHINY. Clean: no smoke/trail —
effects fuse into the mesh):**
```
A single chubby cartoon acorn made of gleaming polished gold, super shiny mirror finish.
Smooth glossy golden shell shaped like a plump rounded teardrop with a tiny pointed tip at
the bottom. Large darker antique-gold cap with a quilted diamond scale pattern and tiny gold
studs at the pattern intersections. Short thick curved golden stem on top of the cap. Cute
plump proportions, stylized game asset, clean PBR materials, one solid connected object. No
base, no pedestal, no smoke, no text.
```
Reference caution: Sam's ref PNG is watermarked (pngtree) — do NOT feed it to image→3D, the
watermark bakes into the texture. Text-to-3D above, or regenerate a clean concept first.
Candidate reject rule addition: stem too thin/long (snaps the silhouette, fuses in 3D) —
we want short and stubby.

**Prompt B — beauty shot / reference / icon (smoke allowed here only):**
```
gleaming solid gold acorn streaking down a racetrack at speed, brilliant star glints on the
polished shell, trailing a long curling ribbon of silvery-white smoke behind it, faint golden
light wake, low angle, shallow depth of field, dynamic speed shot
```

**In-game (all engine-side, never baked):**
- Material: Godot metallic ~0.9, roughness ~0.12, warm gold albedo + soft emissive rim so it
  reads in shade and at night (starlight/speedrome).
- Smoke trail: GPUParticles ribbon — grey-white puffs, ~0.8 s life, spawn from the tail,
  slight rise + fade; sparkle glints ping off the shell every few meters.
- T-2 s warning: emissive gold → fast red pulse (~6 Hz, synced to the victim's HUD blink),
  smoke tint shifts red, +5% scale throb.
- Ricochet: hard "toc" + a burst of gold glints per bounce (3 victims total).

Concepts below kept as alternates / detail donors (cap fins from 1, groove idea from 3).

## 0b) ACORN LAUNCHER ⭐ CHOSEN (Sam, 2026-07-19) — chunky wooden pop-up mortar
Identity: kart-mounted pop-up weapon (NOT character-held — racer rigs stay untouched, arms
stay on the wheel). A short fat blunderbuss barrel in wood + brass; the wide bell mouth is
sized so the golden acorn visibly sits in it before firing. Brass echoes the acorn's gold.

**Meshy text-to-3D prompt:**
```
A single chunky cartoon blunderbuss cannon barrel, a short fat wooden mortar tube with a wide
flared bell mouth. Polished warm brown wood with visible grain, three gleaming brass bands
wrapping the barrel, a bright brass rim around the bell mouth opening. A small round gold paw
print emblem stamped on the side of the barrel. Short sturdy rounded wooden mounting block
under the barrel. Cute plump stubby proportions, barrel tilted slightly upward. Stylized game
asset, clean PBR materials, one solid connected object. No trigger, no handle, no stand, no
wheels, no smoke, no text.
```
Candidate reject rules: barrel long/thin (reads rifle, not mortar) · grew a trigger/handle ·
bell mouth fused shut (must be an open hollow) · mounting block detached/floating.
Download: PBR ON, medium poly, tex 1024. Rename `acorn_launcher.glb` → `assets/meshy_drop/shared_kit/`.

**In-game (g89 build, all procedural — Sam confirmed 2026-07-19):** REAR-mounted, fully
hidden until the player fires the acorn (chase cam sits behind the kart = player sees the
whole show). Fire sequence: rear hatch → launcher pops up on its hinge (~0.25 s tween),
golden acorn visible in the bell mouth → lobs the acorn FORWARD in an arc over the driver's
head, muzzle flash + smoke ring, kart recoil kick (≈2° nose-up + small pushback) → acorn
lands on the road ahead and begins its road-following hunt → launcher folds away, invisible
between shots. MP: replicated as an event on the puppet (EV_HOP pattern). Scale ≈ 0.5 m barrel.

## 1) CONKER MISSILE — the straightforward hero (alternate)
Identity: a conker polished like a billiard ball wearing a brass helmet — instantly an acorn,
instantly ordnance. The emissive ring is the state light (amber → red pulse), so the 2-second
warning is the SAME mesh glowing angrier.
```
oversized glossy chestnut-brown acorn projectile, shell polished like lacquered wood with
subtle grain, brass helmet cap with a riveted band, three short brass tail fins integrated
into the cap rim, one thin amber emissive ring glowing where shell meets cap, slight forward
lean like a missile in flight
```
3D note: ring + fins emissive on a second material slot → Godot swaps emissive color/energy
for the lock-warning pulse. Scale ~0.6 m long.

## 2) SEEKER EYE — the teleguidance read
Identity: "it sees you." One big cartoon eye on the shell front under a low-pulled cap makes
the homing behavior legible even in a screenshot. Eye iris = the state light.
```
oversized cartoon acorn missile with its brass cap pulled low like a helmet visor, one large
glowing amber eye centered on the shell front beneath the cap, determined squint, smooth
chestnut shell, tiny swept fins at the rear, the eye projects a faint light cone forward
```
3D note: iris emissive material → amber cruise, red fast-blink at T-2 s. Risk: reads as a
CHARACTER, not ammo — test against concept 1 side by side.

## 3) RIFLED ROCKET NUT — the speed read
Identity: the drill. Spiral grooves make the (procedural) spin visible even on a still frame;
sharpened cap = nose cone. Most aggressive silhouette of the set.
```
acorn shaped like a small rocket, shell carved with deep spiral rifling grooves, brass cap
sharpened into a smooth nose cone, three stubby carved wooden fins at the base, one ember-
orange emissive line tracing each spiral groove, poised mid-flight with a slight roll
```
3D note: groove emissive lines double as the warning light (all grooves flip red). Spin the
mesh opposite the groove direction for a fast drill illusion.

## 4) ARMORED HARDNUT — the ricochet read
Identity: bounces off everything, dents nothing. Hex-plated shell like a conker in tournament
armor; gold seams glow between plates — family signature front and center.
```
oversized acorn projectile armored in glossy hexagonal shell plates, dark chestnut plates
with warm gold emissive seams glowing between them, sturdy riveted brass dome cap, compact
heavy silhouette like a cannonball with a point, faint scuff marks that show bounces without
damage
```
3D note: seams on the emissive slot → gold cruise, red pulse. Heaviest read — pairs well if
the ricochet SFX is a hard "toc".

## 5) SQUIRREL-TECH — the critter-contraption flavor
Identity: the squirrels built it. A plain giant acorn upgraded with strapped-on gear — twine,
carved fins, a gold wax paw seal. Funniest option, most "Animal Kart" story.
```
giant ordinary acorn converted into a homemade missile, carved wooden tail fins lashed on
with twine straps, small leaf stabilizers, a round gold wax seal stamped with a paw print on
the shell, cap slightly crooked like a helmet, charming handmade cartoon contraption
```
3D note: paw seal = emissive gold decal → the red warning blinks THROUGH the paw (on-brand).
Most parts = highest image→3D failure risk; simplify straps if the mesh comes back fused.

---

## 0c) ANGRY STRAWBERRY ⭐ CHOSEN (Sam, 2026-07-19) — g90 anti-leader missile
Identity: furious little assassin aimed at 1st place (ref: `animal-kart/_shots/use this as
inspiration for the strawberry powerup.webp` — angry scowl, glossy red, gold seeds, spiky
crown). In-game it WOBBLES (never barrel-rolls) so the scowl stays locked on its victim;
tumbles everyone it clips en route; Hamster Ball saves the leader. Watermarked stock ref —
text-to-3D only, never image→3D.

**Meshy text-to-3D prompt (v2 — Sam: punch arms, right up / left down):**
```
A single plump round cartoon strawberry character with an angry face and two short chunky
cartoon arms, glossy candy-red skin with super shiny mirror finish, small gold-yellow seeds
studding the surface, a spiky crown of green leaves swept back like fins on top. The front
has a furious sculpted cartoon face: thick furrowed V-shaped brows, two big scowling white
eyes with dark pupils, a gritted-teeth grimace. Its right arm is raised high above its head
throwing a punch with a clenched fist, its left arm is held straight down at its side with a
clenched fist, smooth green arms matching the leaf crown, rounded boxing-glove-like fists.
Cute chubby proportions, stylized game asset, clean PBR materials, one solid connected
object. No legs, no feet, no base, no pedestal, no text.
```
Reject: face fused/blank · face migrated to the top · arms fused into the body or missing a
fist · both arms up or both down (pose must read: right up punching, left down) · grew
legs/feet · crown flattened · eyes closed. Download: PBR ON, medium poly, tex 1024.
Rename **`berry_seeker.glb`** → `animal-kart/assets/items/` (hot-swaps in after one editor
import; red-sphere fallback until then).

## 0d) SOAP BUBBLE SHIELD (Sam, 2026-07-19 — replaces the Hamster Ball concept)
Identity: iridescent soap bubble (ref: `_shots/soap bubbles.jpg` — clear center, rainbow
film rim, star glints). Pipeline: 2D concept FIRST (below), then image→3D for pickup/HUD
only. **In-game kart-wrap = engine fresnel shader sphere** (transparency does not survive
image→3D — generators return an opaque ball).

**v3 (Sam: rainbow film too hard to generate — PURPLE transparent bubble instead):**
```
one single glossy purple bubble power-up, a perfect translucent sphere of vivid violet
glass, see-through with a soft lavender inner glow, deeper purple tones concentrated around
the rim, two soft white glossy highlight sweeps curving along the upper-left and lower-right
surface, tiny white star glints on the surface, floating centered on a plain neutral grey
studio background, soft even lighting, clean stylized 3D cartoon render, vibrant saturated
colors, game asset concept art, no text, no watermark
```
(When the look is locked: retint the in-game shield FX + shield-save burst from pale blue
0x8ECAE6 to the matching lavender so blocks read in the new color.)

**2D concept prompt (v2 — superseded, kept for reference):**
```
one single perfect soap bubble power-up, a large transparent sphere with a crystal-clear
center, the background faintly visible through it, thin iridescent soap film shimmering with
swirling pink, cyan, gold and violet hues concentrated around the rim, two soft white glossy
highlight sweeps curving along the upper-left and lower-right inner surface, tiny white star
glints scattered across the film, floating centered on a plain neutral grey studio
background, soft even lighting, dreamy clean stylized 3D cartoon render, vibrant but
delicate colors, game asset concept art, no text, no watermark
```
Family-tie variant (echoes the Pawprint Bubble Cube item box): append
`, one faint golden paw print glowing softly on the bubble film like a reflection`

## Warning state (all concepts — engine work, not a prompt)
At T-2 s to impact: emissive slot amber → red, pulse ~6 Hz (sync with the victim's HUD
target blink), slight scale throb +5%. Same mesh, shader-state only. Trail: engine ribbon,
amber → red with the state.

## Higgsfield settings recommendation
Concept stills: default image model, square, the shared suffix above does the style lifting.
Then image→3D on the winner; if fins/straps fuse, re-run 3D from a cleaner 3/4 angle crop.
Style ref to attach: your chosen Pawprint Bubble Cube v3 concept (same lighting + glow language).
