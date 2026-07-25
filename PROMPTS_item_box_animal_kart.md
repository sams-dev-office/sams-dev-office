# PROMPTS — Animal Kart ITEM BOX (on-track pickup)

> Goal: an item pickup with its own Animal Kart identity — instantly readable at racing speed, clearly NOT Nintendo's rainbow "?" cube. Art direction rule: cartoon gameplay object that pops against the realistic environments.
> Pipeline: pick winners here → generate concept image (Higgsfield) → optional image→3D GLB → Godot (spin/bob done in-engine, procedural — never baked).

## Shared technical suffix (append to every prompt)
```
single object centered, 3/4 view, floating slightly above ground, plain neutral grey studio background, soft even lighting, bold silhouette, clean stylized 3D cartoon render, vibrant saturated colors, subtle emissive glow accents, game asset concept art, no text, no watermark
```

---

## 1) PAWPRINT BUBBLE CUBE  ⭐ CHOSEN — v3 (glassy + paw centered on every face)
Identity: the paw is Animal Kart's mark; a soap-bubble cube is readable like MK's box but legally and visually its own thing.
Sam's directions: paw on EVERY side, centered (v2) + bring back the GLASSY look v2 lost (v3). Why v2 went opaque: "embossed/stamped into the surface" reads as solid plastic to image models — v3 words the paws as frosted-glass etching on a see-through cube instead.
```
crystal-clear transparent glass bubble cube pickup, see-through like a soap bubble, background faintly visible through the cube, light refracting through it, thin iridescent rainbow film shimmering on the edges only, one glowing golden paw print perfectly centered on each face like a frosted glass etching, identical paw on every face, the paws glow softly on the transparent surface, glossy specular highlights, slow-spin pose, soft cyan rim light
```
Alt emphasis (if paws go missing on faces): swap the paw clause for `each of the six transparent faces carries one large centered holographic golden paw print, like a dice with the same paw symbol on every side, cube stays fully see-through`.
In-game: slow Y-spin + sine bob; burst = bubble pop + paw-shaped flash. All-face paws read from ANY approach angle.
3D note: transparent shell + emissive paw decals = one mesh; in Godot use a transmission/alpha material, paws on an emissive layer.

## 2) GIFT BOX, ANIMAL WRAP
Identity: "present = pickup" reads instantly for casual players; animal-pattern wrapping paper makes it ours.
```
cartoon gift box pickup, wrapping paper with playful leopard and zebra pattern in bright orange and cream, big glossy red ribbon bow, slightly rounded puffy edges, tiny sparkle particles
```
In-game: lid pops with confetti on collect.

## 3) GOLDEN EGG  (wildcard — most "animal" of all)
Identity: eggs = animals hatching surprises; unique silhouette among kart games, gorgeous against realistic tracks.
```
oversized glossy golden egg pickup, subtle animal spots embossed on shell, warm inner glow pulsing through thin cracks, floating and slowly rotating, tiny light sparkles orbiting
```
In-game: crack-hatch burst reveals the item icon.

## 4) ACORN SUPPLY CRATE
Identity: nature/forest theme matches the realistic environments; wooden crate keeps a box silhouette for instant "item box" recognition.
```
small stylized wooden crate pickup, cartoon proportions, carved paw logo branded on each side, one oversized glowing amber acorn bursting through the open lid, moss on corners
```
In-game: plank-burst on collect; fits grand_meadow/forest tracks natively.

## 5) PET TREAT TIN
Identity: cheeky pet-shop humor — the racers are pets grabbing treats; strong color-block branding reads at distance.
```
round cartoon pet treat tin pickup, bright teal lid and cream body, big bone and fish icon on the label, lid slightly ajar with golden glow leaking out, floating with a gentle tilt
```
In-game: lid spins off, kibble-star particles.

## 6) MYSTERY BALLOON CUBE
Identity: inflated vinyl balloon cube — bouncy, comedic, matches the chunky MK8-style wheel language already in the karts.
```
inflated glossy vinyl balloon cube pickup, puffy rounded faces in alternating candy red and white panels, embossed paw print on each face, seams like an inflatable pool toy, squishy look
```
In-game: deflate-squeak pop on collect.

---

## Ranking (readability at speed / brand identity / legal distance / 3D-conversion friendliness)
1. **Pawprint Bubble Cube v2** — CHOSEN. All-face centered paws: reads from any angle, single-mesh + decal texture = clean image→3D.
2. **Golden Egg** — wildcard backup; cleanest organic mesh for image→3D.
3. **Acorn Crate** — easiest 3D conversion (boxy), weakest wow.
4. **Gift Box** — safe and readable, least original.
5. **Balloon Cube** — fun, but closest cousin to MK's cube; keep as backup skin.
6. **Treat Tin** — most humorous, weakest silhouette at 100m draw distance.

Next step: fire v2 (plus the alt-emphasis variant if needed) through generate_image, judge results, then decide on the image→3D GLB test.
