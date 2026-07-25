# Blender Hotkeys — Windows Cheat Sheet

For Sam. The ones that actually matter, grouped by what you're doing. Blender is *very*
keyboard-driven — the mouse points, the keyboard acts. Learn the **bold** ones first; the rest
come with time.

> Golden rule: **hotkeys act on wherever your mouse is hovering**, not on a selected panel. If a
> key "does nothing," your mouse is probably over the wrong area (e.g. pressing `G` while hovering
> the Outliner instead of the 3D viewport).

---

## Viewport navigation (moving the camera around)

| Key | Does |
|---|---|
| **Middle-mouse drag** | **Orbit** around the scene (the single most-used move) |
| **Shift + Middle-mouse drag** | **Pan** (slide the view) |
| **Scroll wheel** | **Zoom** in/out |
| `Numpad .` | **Frame the selected object** (zoom to it) — lifesaver when lost |
| Home | Frame *everything* in the scene |
| Numpad 1 / 3 / 7 | Front / Side / Top view (straight-on) |
| Ctrl + Numpad 1/3/7 | Back / other-side / Bottom |
| Numpad 5 | Toggle Perspective ⟷ Orthographic |
| Numpad 0 | Look through the camera |
| \` (backtick) | Pie menu of all views (if you don't have a numpad) |

*No numpad?* Edit → Preferences → Input → tick **"Emulate Numpad"**, then the number row works.

---

## Selecting

| Key | Does |
|---|---|
| **Left-click** | **Select** an object |
| Shift + Left-click | Add/remove from selection |
| **A** | **Select all** |
| Alt + A | Deselect all |
| B | Box-select (drag a rectangle) |
| C | Circle-select (paint over things); scroll to resize; right-click to stop |
| L | Select the connected piece under the mouse (in Edit Mode) |

---

## The big three: Move, Rotate, Scale

These work in Object Mode *and* Edit Mode. This is 80% of everything.

| Key | Does |
|---|---|
| **G** | **Grab / move** — then move mouse, **left-click to confirm**, right-click/Esc to cancel |
| **R** | **Rotate** |
| **S** | **Scale** |

**Power move — lock to an axis.** After pressing G/R/S, tap:

- `X`, `Y`, or `Z` → constrain to that axis (e.g. `G` then `Z` = move straight up/down)
- `Shift + Z` → move in the plane *except* Z (i.e. along X and Y only)
- **Type a number** → exact amount. `G` `Z` `2` `Enter` = move up exactly 2 metres. `R` `Z` `45` `Enter` = spin 45°.

That "press G, then Z, then type a number" combo is the whole game once it clicks.

---

## Modes (Object vs Edit)

| Key | Does |
|---|---|
| **Tab** | **Toggle Object Mode ⟷ Edit Mode** (Edit = change the actual geometry) |
| 1 / 2 / 3 *(in Edit Mode)* | Switch between **Vertex / Edge / Face** select |
| Ctrl + Tab | Pie menu of all modes (Sculpt, Weight Paint, etc.) |

---

## Adding, duplicating, deleting

| Key | Does |
|---|---|
| **Shift + A** | **Add** menu (mesh, light, camera, empty…) |
| **Shift + D** | **Duplicate** (then move it; left-click to drop) |
| Alt + D | Linked duplicate (copies share mesh data — edit one, all change) |
| **X** or **Delete** | **Delete** (X asks what to delete in Edit Mode) |
| Ctrl + J | **Join** selected objects into one |
| P *(Edit Mode)* | Separate selection into its own object |

---

## Editing geometry (Edit Mode, Tab in)

| Key | Does |
|---|---|
| **E** | **Extrude** (pull new geometry out) |
| **I** | **Inset** a face (smaller face inside it) |
| **Ctrl + R** | **Loop cut** (add a ring of edges — scroll to add more, click to place) |
| **F** | **Fill** — make a face/edge between selected verts |
| M | Merge selected vertices (e.g. "At Center") |
| Ctrl + B | Bevel an edge (round it off) |

---

## Materials & textures (what you're here to learn)

Texturing doesn't have many *hotkeys* — it's done in panels on the right. But the two you'll use:

| Key | Does |
|---|---|
| **Z** | Pie menu of **shading modes** — pick **Material Preview** to *see* your textures, or **Rendered** for the full lit look. (Solid = grey clay, no textures.) |
| U *(Edit Mode)* | **Unwrap** menu (UV mapping — how a flat texture wraps onto the 3D shape) |

The actual texturing happens in these tabs on the right-hand **Properties** panel:

- **Material Properties** (the checkered-sphere icon) → create a material, set Base Color, plug in an image texture.
- **UV Editing** workspace (top tabs) → lay out how the texture sits on the model.
- **Shading** workspace (top tabs) → the node editor, where you wire textures into the material.

> **Two ways to texture in *this* project — pick your battle:**
> 1. **The easy project way (no Blender skill needed):** textures are chosen in
>    `tools/blender/track_env_config.json`. Each track names a `surface` (like `"fresh"` or
>    `"concrete"`), and the build applies it. Change a word, rebuild, done. This is how the road,
>    terrain and mountains get their look — *you never touch Blender for it.*
> 2. **Learning Blender proper (this sheet):** hand-assigning materials, UV-unwrapping, node
>    setups. Genuinely worth learning and fun — just know it's a *different* path from how the
>    track pipeline currently textures itself. Great for making your own props from scratch.

---

## Saving & undo

| Key | Does |
|---|---|
| **Ctrl + Z** | **Undo** |
| Ctrl + Shift + Z | Redo |
| Ctrl + S | Save the .blend file |
| F3 | **Search** every command by name — the ultimate "I forget the hotkey" escape hatch |

*(For our track pipeline you rarely save the .blend — the track is rebuilt from code each time.
But if you're modelling your own prop from scratch, save it.)*

---

## Viewing the SPEEDROME track in Godot

Your new simple track is built and exported. To look at it:

1. Open the project in Godot: `animal-kart` folder.
2. Open the scene `scenes/track/blender_track_test.tscn`.
3. Click the **track node** in the Scene panel (top-left) — the one with the BlenderTrack script.
4. In the **Inspector** (right side), find **`Track Id`** and change `grand_meadow` → `speedrome`.
5. Press **F6** (Play Scene).

That's the same click-node → Inspector → change-value move you'll use for everything in Godot,
including the view-distance slider when I add it.

---

*The fastest way to learn: pick one thing (say, moving a cube with `G` `Z` `2`) and do it ten
times until your fingers know it. Then add the next. Don't try to memorise this whole sheet —
keep it open and reach for it.*
