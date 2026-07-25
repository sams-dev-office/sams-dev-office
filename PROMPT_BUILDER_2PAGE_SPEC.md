# BUILDER 2-PAGE SPEC — "SimCity, the nowadays type" (St.6.5)
**Sam's 7am design, 2026-07-22 + freehand rework 2026-07-21.** Demo-critical:
the builder is the Next Fest hook — AND Sam's own track-building tool
(Trackmania dogfooding).

## Page 1 — DRAW
~~Grid painting~~ **FREEHAND since g106** (Sam: "100% freedom to draw"): hold
and drag to draw the loop; the 24x24 grid stays on screen as a VISUAL GUIDE
only. RAISE / ITEMS / BOOST click ON the line. CURVE picker, track name.
**g107: SMOOTH FIX brush** (Sam: "like photoshop") — circle cursor, press/drag
reprocesses the circled road area (neighbour-relax with edge falloff; hold to
iron harder). UNDO = snapshots (reverses any last action, incl. CLEAR ALL).
Obscene drawings: unrestricted privately; moderation at the St.7 share gate.

## Page 2 — DECORATE (g105)
The REAL track builds in 3D (same TrackBuilder.build the race uses — dict seam
g102) inside a SubViewport with an orbit camera (drag = rotate, wheel = zoom).
Pickers here: WORLD LOOK (9 palettes/rigs — "type of asphalt and stuff"),
ROAD WIDTH, next: DECO ZONE brushes → TREES / ROCKS / LAMPS / **BUILDINGS**
(Sam 2026-07-21: use the bldg_* GLBs we already have in assets/meshy_drop;
he'll generate more with Meshy or buy high-res packs later — beta doesn't need
insane graphics), auto-scattered by the existing scenery pipeline
(corridor-safe). Brush list is data-driven so new assets slot in without
rework. SAVE / TEST DRIVE / BACK bar persists across both pages. ESC on
page 2 = back to page 1, not exit.

## Implementation steps
- **STEP 1 (g105): the two pages + live 3D preview.** DONE `aa1aee0`.
- **STEP 1.5 (g106): FREEHAND draw** replaces grid painting. DONE `5618a3b`,
  Sam gate PASSED.
- **STEP 1.6 (g107): SMOOTH FIX brush + snapshot UNDO.** DONE `ecbef95` (+ g107.1
  `de1f315` strict-typing fix).
- **STEP 1.7 (g107.2): SMOOTH FIX on DECORATE.** DONE `cc5e0da` — Sam's call:
  toggle in the DECORATE column; click the REAL 3D road (ray -> ground plane,
  godot->web sign flip) to smooth that area, live rebuild; orbit = middle-drag
  while ON; UNDO button on page 2 too.
- **STEP 1.9 (g108): MID-RUN SMOOTH OUT.** DONE `80349b6` — pause a user-track
  test drive -> SMOOTH OUT -> overhead cam + ring, click to iron, UNDO, DONE
  resumes EXACTLY mid-run (kart + AI + clock restored across the rebuild).
  Smoothing math now lives in UserTrack statics (one math, builder + race).
- **STEP 2 (g109): decorations.** DONE `92dea58` — Sam picked 3D-view painting
  + building picker + "both" floors (ground patches now, road variants later).
  Tool row ORBIT/SMOOTH/TREES/BUILDING/FLOOR/ERASE; click the ground at the
  ring. "deco" JSON -> TrackDeco.scatter (corridor-safe, deterministic) in
  preview AND race. Buildings: per-look curated GLB registry
  (TrackDeco.BUILDINGS — the extension seam for Meshy-8K / bought packs).
- **STEP 2.1 (LATER, Sam-approved): road-surface texture variants** (per-area
  asphalt looks). Also LATER: fine-placement item editor (decoration placement,
  NOT structure repair — g108 decision).
- **STEP 1.8 (g107.3): 3D brush ring.** DONE `d0b699d` — white ring follows the
  mouse on the ground while SMOOTH FIX is ON (Sam: circle never appeared).
- **LAST BUILDER STAGE (Sam-confirmed 2026-07-21): dev EXPORT + smooth the
  OFFICIAL maps.** Sam: builder tracks are "1000 times smoother than the Grand
  Prix" ones — he wants the smooth system on the official maps. Official tracks
  are BLENDER-BAKED meshes, so no live reshaping; the flow is: load an official
  track's line into the builder (debug), smooth/edit it there, dev-only EXPORT
  writes the new pts back + triggers the Blender rebuild pipeline. Also:
  fine-placement mode, higher-res building packs.

## Why this is safe
One math, N consumers: page 2 renders the same build the race runs, so WYSIWYG
is structural, not simulated. Zone scatter reuses corridor limits (safe_l/r) so
decorations can never block the road. The smooth brush edits the SAME stroke
array the exporter reads — no second representation to drift.
