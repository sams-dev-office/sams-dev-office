"""
ANIMAL KART — Grand Meadow Phase 1 Session Script
==================================================
Sets up the Grand Meadow track .blend from scratch per Neo's scene contract.

What this script DOES:
  1. Wipes the default Cube/Camera/Light
  2. Creates the Track_grand_meadow collection hierarchy (per Neo's contract)
  3. Adds the 12 checkpoint empties, 8 grid empties, start line empty, racing-line chain
  4. Adds a placeholder road curve (loop shape ~1.5km) — Sam refines by hand later
  5. Adds a placeholder terrain skirt (flat green plane) as ground reference
  6. Applies preset_sunny_meadow() atmosphere via BLENDER_ATMOSPHERE_KIT
  7. Positions the default camera for a hero screenshot
  8. Saves as track_grand_meadow.blend (Sam confirms path first)

What this script DOES NOT DO:
  - Model the actual road/kerbs/rails (Sam does this by hand in Blender GUI, guided by
    the racing line reference)
  - Import Meshy .glbs (comes later — Sam generates them first)
  - Export to GLB (comes at end of phase 1 after Sam is happy)

USAGE (once Sam is back at Blender):
    exec(open(r"C:\\Users\\user\\Desktop\\SAMs_Development_Office\\animal_kart_planning_2026-07-13\\blender_scripts\\BLENDER_GRAND_MEADOW_SESSION_01.py").read())

Then review the scene. Save-as into
    C:\\Users\\user\\Desktop\\SAMs_Development_Office\\animal-kart\\assets\\tracks\\track_grand_meadow.blend

DEPENDS ON: BLENDER_ATMOSPHERE_KIT.py in the same folder.
"""

import bpy
import bmesh
import math
import sys
import os
from mathutils import Vector

# ============================================================================
# BOOTSTRAP: import atmosphere kit (assumes same-folder)
# ============================================================================
_HERE = r"C:\Users\user\Desktop\SAMs_Development_Office\animal_kart_planning_2026-07-13\blender_scripts"
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

# Try import; if it fails, atmosphere calls will be no-ops but scene structure still built
try:
    import BLENDER_ATMOSPHERE_KIT as atm
    ATMOS_AVAILABLE = True
except Exception as e:
    print(f"[grand_meadow] Atmosphere kit not importable ({e}). Skipping atmosphere step.")
    ATMOS_AVAILABLE = False

# ============================================================================
# CONSTANTS — Neo's contract
# ============================================================================
TRACK_ID = "grand_meadow"
CHECKPOINT_COUNT = 12
GRID_COUNT = 8
RACING_LINE_NODES = 64
TRACK_RADIUS = 120.0   # rough loop radius in metres, ~750m circumference
LOOP_ELONGATE = 1.2    # X vs Y aspect (>1 = wider than tall)

# ============================================================================
# HELPERS
# ============================================================================
def _wipe_default_scene():
    """Remove default Cube, Camera, Light. Keep the scene otherwise."""
    for name in ["Cube", "Light"]:
        obj = bpy.data.objects.get(name)
        if obj:
            bpy.data.objects.remove(obj, do_unlink=True)
    # Keep the default Camera but reposition it
    cam = bpy.data.objects.get("Camera")
    if cam:
        cam.location = (60, -180, 45)
        cam.rotation_euler = (math.radians(72), 0, math.radians(20))

def _ensure_collection(name, parent=None):
    if name in bpy.data.collections:
        return bpy.data.collections[name]
    col = bpy.data.collections.new(name)
    (parent or bpy.context.scene.collection).children.link(col)
    return col

def _add_empty(name, location, kind='PLAIN_AXES', size=1.0, parent_col=None):
    """Create an Empty at location, add to a collection."""
    bpy.ops.object.empty_add(type=kind, location=location, radius=size)
    obj = bpy.context.active_object
    obj.name = name
    if parent_col:
        for c in list(obj.users_collection):
            c.objects.unlink(obj)
        parent_col.objects.link(obj)
    return obj

def _loop_position(t, radius=TRACK_RADIUS, elongate=LOOP_ELONGATE):
    """Return (x, y, z) on an elongated ellipse at parameter t in [0, 1].
    t=0 is start/finish line (front of loop, +Y direction)."""
    angle = t * 2 * math.pi
    x = math.sin(angle) * radius * elongate
    y = math.cos(angle) * radius
    # Small elevation ripple for Grand Meadow's "rolling hill" identity
    z = math.sin(t * 4 * math.pi) * 1.2 + math.sin(t * 6 * math.pi) * 0.4
    return (x, y, z)

def _loop_tangent(t):
    """Forward-direction unit vector along the loop at t."""
    dt = 0.001
    p0 = Vector(_loop_position(t))
    p1 = Vector(_loop_position(t + dt))
    return (p1 - p0).normalized()

# ============================================================================
# STEP 1: Collection hierarchy per Neo's contract
# ============================================================================
def build_collection_hierarchy():
    root = _ensure_collection(f"Track_{TRACK_ID}")
    for sub in ["Road", "Kerbs", "Rails", "Ramps", "BoostPads", "SlowZones",
                "Decorations", "Colliders", "Environment"]:
        _ensure_collection(sub, parent=root)
    markers = _ensure_collection("Markers", parent=root)
    for sub in ["Checkpoints", "ItemSpawns", "Grid", "StartLine", "RacingLine"]:
        _ensure_collection(sub, parent=markers)
    env = bpy.data.collections["Environment"]
    for sub in ["Sun", "Sky", "Cameras"]:
        _ensure_collection(sub, parent=env)
    print(f"[grand_meadow] Collection hierarchy built under 'Track_{TRACK_ID}'")

# ============================================================================
# STEP 2: Markers (checkpoints, grid, start-line, racing line)
# ============================================================================
def place_markers():
    ck_col = bpy.data.collections["Checkpoints"]
    for i in range(CHECKPOINT_COUNT):
        t = i / CHECKPOINT_COUNT
        pos = _loop_position(t)
        e = _add_empty(f"Checkpoint_{i:02d}", pos, kind='SINGLE_ARROW', size=3.0, parent_col=ck_col)
        e["checkpoint_index"] = i
        # Orient to loop forward
        fwd = _loop_tangent(t)
        e.rotation_euler = fwd.to_track_quat('Y', 'Z').to_euler()

    # Start line (t=0)
    sl_col = bpy.data.collections["StartLine"]
    sl_pos = _loop_position(0.0)
    sl = _add_empty("StartLine", sl_pos, kind='ARROWS', size=4.0, parent_col=sl_col)
    fwd = _loop_tangent(0.0)
    sl.rotation_euler = fwd.to_track_quat('Y', 'Z').to_euler()

    # Grid — 8 slots in 2×4 formation behind the start line
    grid_col = bpy.data.collections["Grid"]
    fwd = _loop_tangent(0.0)
    right = Vector((-fwd.y, fwd.x, 0)).normalized()  # perpendicular in XY
    for slot in range(1, GRID_COUNT + 1):
        row = (slot - 1) // 2         # 0..3
        col_side = (slot - 1) % 2     # 0=left, 1=right
        offset_forward = -6.0 - row * 4.0
        offset_side = -2.0 if col_side == 0 else 2.0
        pos = Vector(sl_pos) + fwd * offset_forward + right * offset_side
        g = _add_empty(f"Grid_{slot}", tuple(pos), kind='ARROWS', size=2.0, parent_col=grid_col)
        g["grid_slot"] = slot
        g.rotation_euler = fwd.to_track_quat('Y', 'Z').to_euler()

    # Racing line — 64 nodes for the AI
    rl_col = bpy.data.collections["RacingLine"]
    for i in range(RACING_LINE_NODES):
        t = i / RACING_LINE_NODES
        pos = _loop_position(t)
        e = _add_empty(f"RacingLine_{i:02d}", pos, kind='PLAIN_AXES', size=0.5, parent_col=rl_col)
        e["ai_racing_line_index"] = i

    # Item spawns — 4 rows around the loop at t = 0.15, 0.4, 0.65, 0.9
    is_col = bpy.data.collections["ItemSpawns"]
    for row_i, t in enumerate([0.15, 0.4, 0.65, 0.9]):
        pos = _loop_position(t)
        e = _add_empty(f"ItemSpawn_row{row_i}", pos, kind='CUBE', size=1.0, parent_col=is_col)
        e["item_row_index"] = row_i

    print(f"[grand_meadow] Placed: {CHECKPOINT_COUNT} checkpoints, {GRID_COUNT} grid, "
          f"1 startline, {RACING_LINE_NODES} racing-line nodes, 4 item rows")

# ============================================================================
# STEP 3: Placeholder road curve (Sam refines by hand later)
# ============================================================================
def build_placeholder_road_curve():
    """Bezier loop that Sam can convert to mesh + extrude for a real road ribbon."""
    curve_data = bpy.data.curves.new("RoadCurve", type='CURVE')
    curve_data.dimensions = '3D'
    curve_data.resolution_u = 24

    spline = curve_data.splines.new('BEZIER')
    NODES = 16
    spline.bezier_points.add(NODES - 1)   # already 1 by default

    for i, pt in enumerate(spline.bezier_points):
        t = i / NODES
        pos = _loop_position(t)
        pt.co = pos
        pt.handle_left_type = 'AUTO'
        pt.handle_right_type = 'AUTO'

    spline.use_cyclic_u = True
    curve_obj = bpy.data.objects.new("Road_Placeholder_Curve", curve_data)
    _ensure_collection("Road")
    bpy.data.collections["Road"].objects.link(curve_obj)
    curve_obj["is_placeholder"] = True
    print("[grand_meadow] Placeholder road curve added (16 bezier points, cyclic).")

# ============================================================================
# STEP 4: Placeholder terrain skirt
# ============================================================================
def build_placeholder_terrain():
    """Big flat green plane as ground reference. Real hills modeled by Sam."""
    bpy.ops.mesh.primitive_plane_add(size=800, location=(0, 0, -0.5))
    plane = bpy.context.active_object
    plane.name = "Terrain_Skirt_Placeholder"
    plane["is_placeholder"] = True
    plane["surface_type"] = "offroad"
    plane["physics_material"] = "grass"

    # Grass green material
    mat = bpy.data.materials.new("Mat_Grass_Placeholder")
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (0.267, 0.522, 0.286, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.95
    plane.data.materials.append(mat)

    # Move to Decorations collection
    for c in list(plane.users_collection):
        c.objects.unlink(plane)
    bpy.data.collections["Decorations"].objects.link(plane)
    print("[grand_meadow] Placeholder terrain skirt placed (800m plane).")

# ============================================================================
# STEP 5: Atmosphere
# ============================================================================
def apply_atmosphere():
    if not ATMOS_AVAILABLE:
        print("[grand_meadow] Skipping atmosphere (kit not loaded).")
        return
    atm.preset_sunny_meadow()
    atm.set_eevee_next_quality()
    print("[grand_meadow] Atmosphere: sunny meadow preset applied.")

# ============================================================================
# STEP 6: Save (Sam confirms path — this is a soft ask, not a hard call)
# ============================================================================
def save_hint():
    print("=" * 60)
    print("SESSION READY. Recommended save path:")
    print(r"  C:\Users\user\Desktop\SAMs_Development_Office\animal-kart\assets\tracks\track_grand_meadow.blend")
    print("Use File > Save As... and confirm.")
    print("=" * 60)

# ============================================================================
# ORCHESTRATOR
# ============================================================================
def run_grand_meadow_phase1():
    _wipe_default_scene()
    build_collection_hierarchy()
    place_markers()
    build_placeholder_road_curve()
    build_placeholder_terrain()
    apply_atmosphere()
    save_hint()
    print("[grand_meadow] Phase 1 scene setup COMPLETE.")

if __name__ == "__main__":
    run_grand_meadow_phase1()
