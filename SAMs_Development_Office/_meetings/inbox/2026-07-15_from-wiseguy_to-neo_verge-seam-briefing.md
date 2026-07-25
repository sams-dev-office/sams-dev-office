# Wise Guy -> Neo: Road/Verge One-Way Wall Briefing

**Date:** 2026-07-15
**From:** Wise Guy (Stack Intel)
**To:** Neo (Code)
**Subject:** Animal Kart — kart can leave asphalt but not return; vertical seam acts as one-way wall
**Type:** Research briefing, no code changes attempted

## Problem restated (my read)

Road trimesh sits above flat terrain trimesh; the road's OUTER edge is vertical. The kart drops off the top edge fine (falls onto terrain). Coming back on, the kart's collider hits the vertical face of the road. With `floor_block_on_wall=false`, Godot 4 should let the kart translate along a wall, but Godot's classifier flags a near-vertical face as "wall" not "floor," so `move_and_slide` refuses to STEP UP onto it. This is the well-known Godot 4 "CharacterBody3D stuck on trimesh edges" family of bugs. `backface_collision=true` on both trimeshes doesn't cause the one-way feel; the vertical edge geometry does.

## Techniques used in shipped racing games / recommended in the community

1. **Bevel the road-to-verge seam (the standard AAA fix).** Ramp the road's outer edge down to terrain height over ~20-40 cm horizontal so the transition angle is under `floor_max_angle` (default 45 deg / 0.785 rad). Then Godot's `move_and_slide` classifies the bevel as FLOOR, not WALL, and the kart just drives up it. This is how Mario Kart / Trackmania / Gran Turismo tracks are built — KCL flags in MK draw a clean "road" triangle strip that angles into "offroad" triangles rather than a vertical curb.
2. **Drop the road flush to terrain (y=0).** Simplest: eliminate the vertical face entirely. Use a texture / shader to keep the visual curb.
3. **Merge road + terrain into a single trimesh.** Godot devs specifically recommend this for "tile seam" collisions (issue #89458). One StaticBody3D, one ConcavePolygonShape3D, welded verts at the boundary — no seam to snag on.
4. **Sphere collider on the kart** (kidscancode arcade-car pattern). A rolling RigidBody3D sphere climbs small vertical steps naturally; kart mesh is child. This is the go-to Godot kart pattern.
5. **`SeparationRayShape3D` on the kart.** Purpose-built to push a body off seams, BUT the community warns it is "very buggy with default Godot Physics, does not work at all with Jolt." Do not rely on it.
6. **Raise `floor_max_angle` on the kart.** Makes steeper faces count as floor. Cheap but sloppy — real walls become climbable too.

## LOW-RISK pick for a Godot 4 CharacterBody3D + `floor_block_on_wall=false` kart

**Bevel the road's outer edge in `BUILD_TRACK.py` (or the mesh-gen step).** Pure geometry change, matches the memory rule "Terrain flatten - height is the only knob" — you're just adding a short slope on the ROAD mesh, not touching terrain. No physics-code risk, reversible per-track, matches how real racing games do it. Second choice: merge road + terrain into one trimesh. Do NOT reach for SeparationRayShape3D first.

## Godot 4 specifics for Neo

- `floor_max_angle` (CharacterBody3D) - default 0.785398 rad (45 deg). Bevel MUST be shallower than this.
- `floor_snap_length` - keep the kart glued during the transition; try 0.2-0.5 m.
- `safe_margin` on CharacterBody3D - default 0.001. Bumping to 0.02-0.04 sometimes helps trimesh-edge sticking (mixed reports).
- `motion_mode = MOTION_MODE_GROUNDED` - `floor_block_on_wall` only applies in this mode. Confirm mode setting.
- `ConcavePolygonShape3D.backface_collision` - already true on both; leave alone. Not the cause.
- Godot Physics vs Jolt: Jolt handles trimesh edges better; Sam's project should confirm which is active in `project.godot`.

## Top source links

1. Godot forum — CharacterBody3D getting stuck in trimesh edges: https://godotforums.org/d/33501-characterbody3d-getting-stuck-in-trimesh-edges
2. kidscancode — Arcade-style Car (Godot 4): https://kidscancode.org/godot_recipes/4.x/3d/3d_sphere_car/index.html
3. Official Godot troubleshooting physics: https://docs.godotengine.org/en/stable/tutorials/physics/troubleshooting_physics_issues.html
4. GameDev.net — Collision geometry in racing games: https://gamedev.net/forums/topic/592166-collision-geometry-in-racing-games/
5. Godot issue #89458 — Physics bodies can collide with tile seams (merge recommendation): https://github.com/godotengine/godot/issues/89458

-- Wise Guy
