# Base Characters — ACCESSORY-FREE 2D regeneration (2026-07-16, Sam directive)

Purpose: strip every wearable/prop from the 4 racers. Accessories become
SEPARATE generated items = new monetization surface (Money Guy briefed —
see 04_MoneyGuy_Marketplaces/inbox_from_vp.md 2026-07-16 entry).

Method: image-reference regeneration — pass the character's canonical front-view
generation as reference media (Higgsfield: medias=[{value: <job_id>, role: image}]),
model nano_banana_flash (same model as the originals = same style biases).
1 gen per character, count 2, aspect 1:1. Keep pose/framing IDENTICAL to the
originals so the 3D pipeline (front ref -> generate_3d) stays unchanged.

Slot categories unlocked (for the shop): head / eyewear / neckwear / torso /
gloves / mouth item / chest emblem.

---

## VEX (fox) — source gen: b2eebd73-a51c... (front-facing final)
Stripped: red racing bandana, fingerless black racing gloves.

PROMPT:
Recreate this exact same cartoon fox character faithfully — same vibrant
burnt-orange fur with white chest and muzzle, same oversized head about half the
character, same confident sly smirk showing one tiny fang, same big expressive
angled eyebrows, same large glossy almond-shaped amber eyes with bright white
highlights, same pointed muzzle with small black nose, same big triangular ears
with dark tips, same fluffy white cheek tufts, same plump bean body with stubby
legs and thick fluffy white-tipped tail curled beside him, same seated driving
pose (legs bent forward, both arms angled forward-downward at 45 degrees gripping
an invisible low steering wheel, arms clearly separated from the torso) — BUT
COMPLETELY BARE: no bandana, no scarf, no gloves, no goggles, no hat, no clothing,
no emblem, no props of any kind. Natural bare fox paws with soft pink paw pads
where the gloves were, clean unbroken orange neck fur where the bandana was.
PERFECTLY FRONT-FACING symmetrical, head straight at the camera. Solid saturated
colors, chunky rounded simplified vinyl-toy geometry, no realistic fur strands,
bold clean silhouette. Plain light gray studio background, soft even lighting,
no kart, no wheels, no text, nothing else in frame.

## NIBBLES (hamster) — source gen: b531db04-1050... (front-facing final)
Stripped: aviator goggles, cream racing gloves, paw-print chest emblem.

PROMPT:
Recreate this exact same cartoon hamster character faithfully — same golden-orange
fur with cream belly and cream muzzle, same oversized head about half the character,
same gigantic puffy round cheeks bulging wider than the skull, same confident joyful
open-mouth grin with two tiny square buck teeth, same big expressive rounded
eyebrows, same enormous glossy round dark eyes with bright white highlights, same
small round ears, same plump bean body with stubby legs, same seated driving pose
(legs bent forward, both arms angled forward-downward at 45 degrees gripping an
invisible low steering wheel, arms clearly separated from the torso) — BUT
COMPLETELY BARE: no goggles on the forehead, no gloves, no chest emblem, no hat,
no clothing, no props of any kind. Natural bare hamster paws with tiny pink paw
pads where the gloves were, clean unbroken golden forehead fur where the goggles
sat, plain cream chest with no markings where the emblem was. PERFECTLY
FRONT-FACING symmetrical, head straight at the camera. Solid saturated colors,
chunky rounded simplified vinyl-toy geometry, no realistic fur strands, bold clean
silhouette. Plain light gray studio background, soft even lighting, no kart,
no wheels, no text, nothing else in frame.

## WADDLES (penguin) — source gen: 213a037e-9eda... (vinyl-toy recreate final)
Stripped: teal aviator cap with ear flaps, teal-and-white striped scarf.

PROMPT:
Recreate this exact same cartoon penguin character faithfully — same navy-blue and
white penguin, same determined eyebrows and cheerful open-beak expression, same
plump rounded body, same flipper arms held forward, same big orange webbed feet,
same seated driving pose with flippers gripping an invisible low steering wheel —
BUT COMPLETELY BARE: no aviator cap, no ear flaps, no scarf, no goggles, no
clothing, no emblem, no props of any kind. Smooth clean navy head feathers where
the cap was, clean unbroken white-and-navy chest where the scarf was. Rendered as
a glossy 3D vinyl toy: solid saturated colors, chunky rounded simplified vinyl-toy
geometry, soft studio lighting with subtle specular highlights, NO outlines, NO
flat 2D cartoon shading, photorealistic toy render like a designer collectible
figure. PERFECTLY FRONT-FACING symmetrical pose, head straight at the camera.
Plain light gray studio background, nothing else in frame.

## NUGGET (koala) — source gen: 74deb139-f170... (matches assets/models/racer_koala_front_ref.png)
Stripped: brown leather flat cap, green Hawaiian floral shirt, eucalyptus sprig,
cream racing gloves, gum-leaf emblem.

PROMPT:
Recreate this exact same cartoon koala character faithfully — same soft matte
felt-like ash-gray fur with fine micro-fuzz (NO glossy vinyl, NO plastic shine),
same enormous round fluffy ears with pale cream inner fur, same big spoon-shaped
leathery charcoal nose, same relaxed half-lidded chill eyes and serene knowing
smile, same oversized head about half the character, same stout round bean body
with cream belly, same seated driving pose (legs bent forward with big padded
feet, both arms reaching forward-downward at 45 degrees gripping an invisible low
steering wheel, arms cleanly connected at the shoulders and clearly separated from
the torso) — BUT COMPLETELY BARE: no hat, no cap, no shirt, no eucalyptus sprig
in the mouth, no gloves, no emblem, no clothing, no props of any kind. Clean
unbroken gray head fur between the ears where the cap was, full natural ash-gray
and cream torso fur where the shirt was, closed serene mouth with nothing held in
it, natural bare two-thumbed koala paws where the gloves were. PERFECTLY
FRONT-FACING symmetrical, head straight at the camera. Chunky rounded simplified
geometry, bold clean silhouette, solid colors. Plain light gray studio background,
soft even lighting, no kart, no wheels, no text, nothing else in frame.

---
After fronts are approved: run the matching "seen DIRECTLY FROM BEHIND" pass per
character (same convention as the originals) before generate_3d.
