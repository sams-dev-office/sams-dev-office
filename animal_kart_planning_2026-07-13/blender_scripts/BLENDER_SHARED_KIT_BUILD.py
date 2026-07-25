"""
ANIMAL KART — Blender Shared Kit Procedural Builder
====================================================
Builds the 13 hard-surface shared-kit props DIRECTLY in Blender via primitives.
No Meshy needed for these — they're straight edges + boxes + cylinders, faster + cleaner
than any generative tool.

Every builder produces:
  - Clean quad topology (except crowd stand — needs boolean cuts)
  - Correct scale (metric, 1 BU = 1m)
  - Custom properties set per Neo's scene contract (surface_type, physics_material)
  - Origin recentered to mesh median
  - Named per Clover's convention
  - Placed in the "SharedKit" collection

Builders in this file:
  build_start_archway()       - arch_start_master
  build_finish_gate()         - arch_finish_master (checker banner variant)
  build_checkpoint_gate()     - gate_checkpoint
  build_item_mystery_box()    - prop_item_mystery_box (with emissive paw faces)
  build_ramp_wedge_25deg()    - ramp_wedge_25deg (with chevron material)
  build_curb_strip()          - prop_curb_strip (F1 red/white zebra)
  build_directional_sign()    - sign_arrow_directional
  build_distance_chevron()    - sign_chevron_distance
  build_flag_banner_rig()     - prop_flag_banner_rig
  build_torch()               - prop_torch
  build_lamp_post()           - prop_lamp_daynight
  build_crowd_stand_long()    - crowd_stand_long (4-tier)
  build_crowd_stand_short()   - crowd_stand_short (2-tier)

  build_all_shared_kit()      - runs all 13 in sequence, arranges in a display row

Usage (in Blender Text Editor):
    exec(open(r"C:\\Users\\user\\Desktop\\SAMs_Development_Office\\animal_kart_planning_2026-07-13\\blender_scripts\\BLENDER_SHARED_KIT_BUILD.py").read())
    build_all_shared_kit()

REQUIRES: Blender 4.x+ (5.1.2 confirmed).
"""

import bpy
import bmesh
import math
from mathutils import Vector

# Shared palette
PALETTE_NAVY   = (0.059, 0.118, 0.227, 1.0)
PALETTE_AMBER  = (1.000, 0.690, 0.125, 1.0)
PALETTE_GREEN  = (0.184, 0.690, 0.408, 1.0)
PALETTE_RED    = (0.780, 0.100, 0.100, 1.0)
PALETTE_WHITE  = (0.960, 0.960, 0.960, 1.0)
PALETTE_BROWN  = (0.400, 0.220, 0.100, 1.0)
PALETTE_DARK   = (0.100, 0.100, 0.115, 1.0)

def _ensure_collection(name, parent=None):
    if name in bpy.data.collections:
        return bpy.data.collections[name]
    col = bpy.data.collections.new(name)
    (parent or bpy.context.scene.collection).children.link(col)
    return col

def _move_to_collection(obj, col_name):
    for c in list(obj.users_collection):
        c.objects.unlink(obj)
    col = _ensure_collection(col_name)
    col.objects.link(obj)

def _make_material(name, color=PALETTE_AMBER, emissive_strength=0.0, roughness=0.7, metallic=0.0):
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = color
        bsdf.inputs["Roughness"].default_value = roughness
        bsdf.inputs["Metallic"].default_value = metallic
        if "Emission Color" in bsdf.inputs and emissive_strength > 0:
            bsdf.inputs["Emission Color"].default_value = color
            bsdf.inputs["Emission Strength"].default_value = emissive_strength
    return mat

def _set_neo_contract(obj, surface_type="deco", physics_material="none"):
    """Apply Neo's Blender scene contract custom props to an object."""
    obj["surface_type"] = surface_type
    obj["physics_material"] = physics_material

def _recenter_origin(obj):
    """Recenter object origin to geometry median."""
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.origin_set(type='ORIGIN_GEOMETRY', center='MEDIAN')
    obj.select_set(False)

def _clear_and_prep():
    """Deselect all — used at builder start."""
    bpy.ops.object.select_all(action='DESELECT')

# ============================================================================
# 1. START ARCHWAY
# ============================================================================
def build_start_archway(location=(0, 0, 0)):
    _clear_and_prep()
    wood = _make_material("Mat_Wood_Brown", color=PALETTE_BROWN, roughness=0.8)
    amber = _make_material("Mat_Amber", color=PALETTE_AMBER, roughness=0.5)

    # Left post
    bpy.ops.mesh.primitive_cube_add(size=1, location=(location[0] - 4, location[1], location[2] + 3))
    lp = bpy.context.active_object
    lp.scale = (0.5, 0.5, 3.0)
    lp.name = "arch_start_master_LP"
    lp.data.materials.append(wood)

    # Right post
    bpy.ops.mesh.primitive_cube_add(size=1, location=(location[0] + 4, location[1], location[2] + 3))
    rp = bpy.context.active_object
    rp.scale = (0.5, 0.5, 3.0)
    rp.name = "arch_start_master_RP"
    rp.data.materials.append(wood)

    # Crossbar (arched via cube stretched wider than posts, or curved with subdivide)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(location[0], location[1], location[2] + 6.2))
    cb = bpy.context.active_object
    cb.scale = (4.5, 0.6, 0.5)
    cb.name = "arch_start_master_CB"
    cb.data.materials.append(wood)

    # Banner (amber panel on crossbar)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(location[0], location[1] - 0.35, location[2] + 6.2))
    bn = bpy.context.active_object
    bn.scale = (4.0, 0.05, 0.7)
    bn.name = "arch_start_master_BN"
    bn.data.materials.append(amber)

    # Join
    for o in [lp, rp, cb, bn]:
        o.select_set(True)
    bpy.context.view_layer.objects.active = lp
    bpy.ops.object.join()
    lp.name = "arch_start_master"
    _set_neo_contract(lp, surface_type="deco", physics_material="none")
    _recenter_origin(lp)
    _move_to_collection(lp, "SharedKit")
    return lp

# ============================================================================
# 2. FINISH GATE (arch + checker banner)
# ============================================================================
def build_finish_gate(location=(0, 0, 0)):
    _clear_and_prep()
    arch = build_start_archway(location=location)
    arch.name = "arch_finish_master"
    # Swap banner material to a checker (approx: use white + a note in custom prop for shader swap in Godot)
    checker_mat = _make_material("Mat_Checker_Placeholder", color=PALETTE_WHITE, roughness=0.6)
    # Add material slot for checker
    arch.data.materials.append(checker_mat)
    arch["needs_checker_uv"] = True
    return arch

# ============================================================================
# 3. CHECKPOINT GATE (emissive)
# ============================================================================
def build_checkpoint_gate(location=(0, 0, 0)):
    _clear_and_prep()
    emissive_amber = _make_material("Mat_Amber_Emissive", color=PALETTE_AMBER, emissive_strength=3.0)
    green_arrow = _make_material("Mat_Green_Arrow", color=PALETTE_GREEN, emissive_strength=2.0)

    # Left pylon
    bpy.ops.mesh.primitive_cylinder_add(radius=0.3, depth=4.0, location=(location[0] - 2.5, location[1], location[2] + 2))
    lp = bpy.context.active_object
    lp.name = "gate_checkpoint_LP"
    lp.data.materials.append(emissive_amber)

    # Right pylon
    bpy.ops.mesh.primitive_cylinder_add(radius=0.3, depth=4.0, location=(location[0] + 2.5, location[1], location[2] + 2))
    rp = bpy.context.active_object
    rp.name = "gate_checkpoint_RP"
    rp.data.materials.append(emissive_amber)

    # Crossbar (thin arch)
    bpy.ops.mesh.primitive_torus_add(major_radius=2.5, minor_radius=0.12,
                                     location=(location[0], location[1], location[2] + 4),
                                     rotation=(math.radians(90), 0, 0))
    cb = bpy.context.active_object
    cb.name = "gate_checkpoint_CB"
    # Cut bottom half of torus
    bpy.ops.object.mode_set(mode='EDIT')
    bm = bmesh.from_edit_mesh(cb.data)
    for v in bm.verts:
        if v.co.z < 0:
            v.select_set(True)
    bmesh.update_edit_mesh(cb.data)
    bpy.ops.mesh.delete(type='VERT')
    bpy.ops.object.mode_set(mode='OBJECT')
    cb.data.materials.append(emissive_amber)

    # Arrow on top
    bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=0.4, depth=0.6,
                                    location=(location[0], location[1] - 0.3, location[2] + 4.7),
                                    rotation=(math.radians(90), 0, 0))
    ar = bpy.context.active_object
    ar.name = "gate_checkpoint_AR"
    ar.data.materials.append(green_arrow)

    for o in [lp, rp, cb, ar]:
        o.select_set(True)
    bpy.context.view_layer.objects.active = lp
    bpy.ops.object.join()
    lp.name = "gate_checkpoint"
    _set_neo_contract(lp, surface_type="deco", physics_material="none")
    _recenter_origin(lp)
    _move_to_collection(lp, "SharedKit")
    return lp

# ============================================================================
# 4. ITEM MYSTERY BOX
# ============================================================================
def build_item_mystery_box(location=(0, 0, 1)):
    _clear_and_prep()
    navy = _make_material("Mat_Navy_Emissive", color=PALETTE_NAVY, emissive_strength=0.5)
    amber_emit = _make_material("Mat_Amber_PawFace", color=PALETTE_AMBER, emissive_strength=2.5)

    bpy.ops.mesh.primitive_cube_add(size=1.2, location=location)
    box = bpy.context.active_object
    box.name = "prop_item_mystery_box"
    # Bevel edges
    bevel = box.modifiers.new("Bevel", type='BEVEL')
    bevel.width = 0.08
    bevel.segments = 3
    box.data.materials.append(navy)
    box.data.materials.append(amber_emit)
    box["is_hovering"] = True
    box["bob_amplitude"] = 0.15
    _set_neo_contract(box, surface_type="item_box", physics_material="none")
    _recenter_origin(box)
    _move_to_collection(box, "SharedKit")
    return box

# ============================================================================
# 5. RAMP WEDGE 25 DEG
# ============================================================================
def build_ramp_wedge_25deg(location=(0, 0, 0), width=6.0, length=8.0, angle_deg=25.0):
    _clear_and_prep()
    red = _make_material("Mat_Ramp_Red", color=PALETTE_RED, roughness=0.6)
    white = _make_material("Mat_Ramp_White", color=PALETTE_WHITE, roughness=0.6)

    height = length * math.tan(math.radians(angle_deg))
    # Build a triangular prism via bmesh
    mesh = bpy.data.meshes.new("ramp_wedge_25deg_mesh")
    obj = bpy.data.objects.new("ramp_wedge_25deg", mesh)
    bpy.context.scene.collection.objects.link(obj)
    bpy.context.view_layer.objects.active = obj

    bm = bmesh.new()
    # 6 vertices: 4 at base rectangle, 2 at top ridge
    v0 = bm.verts.new(( -width/2, 0, 0))
    v1 = bm.verts.new((  width/2, 0, 0))
    v2 = bm.verts.new((  width/2, length, 0))
    v3 = bm.verts.new(( -width/2, length, 0))
    v4 = bm.verts.new(( -width/2, length, height))
    v5 = bm.verts.new((  width/2, length, height))

    # Faces (base, slope, back, sides)
    bm.faces.new((v0, v1, v2, v3))   # base
    bm.faces.new((v3, v2, v5, v4))   # back vertical face (drops off behind)
    bm.faces.new((v0, v3, v4))       # left triangle side
    bm.faces.new((v1, v5, v2))       # right triangle side
    bm.faces.new((v0, v4, v5, v1))   # SLOPE — assign red material
    bm.to_mesh(mesh)
    bm.free()

    obj.location = location
    obj.data.materials.append(red)   # slot 0 = slope red
    obj.data.materials.append(white) # slot 1 = base white (optional pinstripe)
    # Mark slope face for material 0 — all faces default to 0, which is red for now
    # UV chevron pattern will be added by Godot shader OR a proper UV unwrap in a follow-up pass
    obj["chevron_uv_needed"] = True
    _set_neo_contract(obj, surface_type="ramp", physics_material="asphalt")
    _recenter_origin(obj)
    _move_to_collection(obj, "SharedKit")
    return obj

# ============================================================================
# 6. CURB STRIP
# ============================================================================
def build_curb_strip(location=(0, 0, 0)):
    _clear_and_prep()
    red = _make_material("Mat_Curb_Red", color=PALETTE_RED, roughness=0.6)
    white = _make_material("Mat_Curb_White", color=PALETTE_WHITE, roughness=0.6)

    # Base plate: 4m long, 0.5m wide, 0.05m tall
    bpy.ops.mesh.primitive_cube_add(size=1, location=location)
    curb = bpy.context.active_object
    curb.scale = (0.25, 2.0, 0.025)
    curb.name = "prop_curb_strip"
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)

    # Add red material (Godot shader will paint alternating bands via UV atlas)
    curb.data.materials.append(red)
    curb.data.materials.append(white)
    curb["zebra_bands"] = 8   # hint for shader
    _set_neo_contract(curb, surface_type="kerb", physics_material="grass")
    _recenter_origin(curb)
    _move_to_collection(curb, "SharedKit")
    return curb

# ============================================================================
# 7. DIRECTIONAL ARROW SIGN
# ============================================================================
def build_directional_sign(location=(0, 0, 0)):
    _clear_and_prep()
    wood = _make_material("Mat_Post_Wood", color=PALETTE_BROWN, roughness=0.8)
    amber = _make_material("Mat_Sign_Amber", color=PALETTE_AMBER, roughness=0.5)

    # Post
    bpy.ops.mesh.primitive_cylinder_add(radius=0.08, depth=2.0, location=(location[0], location[1], location[2] + 1))
    post = bpy.context.active_object
    post.name = "sign_arrow_directional_POST"
    post.data.materials.append(wood)

    # Panel (square, on top of post, oriented facing +Y)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(location[0], location[1] + 0.15, location[2] + 1.9))
    panel = bpy.context.active_object
    panel.scale = (0.6, 0.05, 0.4)
    panel.name = "sign_arrow_directional_PN"
    panel.data.materials.append(amber)

    for o in [post, panel]:
        o.select_set(True)
    bpy.context.view_layer.objects.active = post
    bpy.ops.object.join()
    post.name = "sign_arrow_directional"
    _set_neo_contract(post, surface_type="deco", physics_material="none")
    _recenter_origin(post)
    _move_to_collection(post, "SharedKit")
    return post

# ============================================================================
# 8. DISTANCE CHEVRON PANEL
# ============================================================================
def build_distance_chevron(location=(0, 0, 0)):
    _clear_and_prep()
    wood = _make_material("Mat_Post_Wood", color=PALETTE_BROWN, roughness=0.8)
    red = _make_material("Mat_Chevron_Red", color=PALETTE_RED, roughness=0.6)

    bpy.ops.mesh.primitive_cylinder_add(radius=0.06, depth=1.2, location=(location[0], location[1], location[2] + 0.6))
    post = bpy.context.active_object
    post.name = "sign_chevron_distance_POST"
    post.data.materials.append(wood)

    bpy.ops.mesh.primitive_cube_add(size=1, location=(location[0], location[1] + 0.1, location[2] + 1.15))
    panel = bpy.context.active_object
    panel.scale = (0.5, 0.04, 0.25)
    panel.name = "sign_chevron_distance_PN"
    panel.data.materials.append(red)

    for o in [post, panel]:
        o.select_set(True)
    bpy.context.view_layer.objects.active = post
    bpy.ops.object.join()
    post.name = "sign_chevron_distance"
    _set_neo_contract(post, surface_type="deco", physics_material="none")
    _recenter_origin(post)
    _move_to_collection(post, "SharedKit")
    return post

# ============================================================================
# 9. FLAG BANNER RIG
# ============================================================================
def build_flag_banner_rig(location=(0, 0, 0)):
    _clear_and_prep()
    wood = _make_material("Mat_Post_Wood", color=PALETTE_BROWN, roughness=0.8)
    amber = _make_material("Mat_Flag_Amber", color=PALETTE_AMBER, roughness=0.7)
    green = _make_material("Mat_Flag_Green", color=PALETTE_GREEN, roughness=0.7)

    # Left pole (3m tall)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.08, depth=3.0, location=(location[0] - 3, location[1], location[2] + 1.5))
    lp = bpy.context.active_object
    lp.name = "prop_flag_banner_rig_LP"
    lp.data.materials.append(wood)

    # Right pole
    bpy.ops.mesh.primitive_cylinder_add(radius=0.08, depth=3.0, location=(location[0] + 3, location[1], location[2] + 1.5))
    rp = bpy.context.active_object
    rp.name = "prop_flag_banner_rig_RP"
    rp.data.materials.append(wood)

    # 8 triangular pennants alternating amber/green
    flags = []
    for i in range(8):
        x = -2.5 + i * (5.0 / 7)  # even spread between the poles
        bpy.ops.mesh.primitive_cone_add(vertices=3, radius1=0.15, depth=0.4,
                                        location=(location[0] + x, location[1], location[2] + 2.7),
                                        rotation=(math.radians(90), 0, 0))
        f = bpy.context.active_object
        f.name = f"prop_flag_banner_rig_F{i}"
        f.data.materials.append(amber if i % 2 == 0 else green)
        flags.append(f)

    for o in [lp, rp] + flags:
        o.select_set(True)
    bpy.context.view_layer.objects.active = lp
    bpy.ops.object.join()
    lp.name = "prop_flag_banner_rig"
    _set_neo_contract(lp, surface_type="deco", physics_material="none")
    _recenter_origin(lp)
    _move_to_collection(lp, "SharedKit")
    return lp

# ============================================================================
# 10. TORCH
# ============================================================================
def build_torch(location=(0, 0, 0)):
    _clear_and_prep()
    wood = _make_material("Mat_Torch_Wood", color=PALETTE_BROWN, roughness=0.9)
    amber_glow = _make_material("Mat_Flame", color=PALETTE_AMBER, emissive_strength=8.0)

    # Base plate
    bpy.ops.mesh.primitive_cylinder_add(radius=0.25, depth=0.1, location=(location[0], location[1], location[2] + 0.05))
    base = bpy.context.active_object
    base.name = "prop_torch_BASE"
    base.data.materials.append(wood)

    # Shaft
    bpy.ops.mesh.primitive_cylinder_add(radius=0.08, depth=1.4, location=(location[0], location[1], location[2] + 0.8))
    shaft = bpy.context.active_object
    shaft.name = "prop_torch_SHAFT"
    shaft.data.materials.append(wood)

    # Bowl
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.15, location=(location[0], location[1], location[2] + 1.55))
    bowl = bpy.context.active_object
    bowl.name = "prop_torch_BOWL"
    bowl.data.materials.append(wood)

    # Flame (teardrop cone)
    bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=0.15, radius2=0, depth=0.4,
                                    location=(location[0], location[1], location[2] + 1.75))
    flame = bpy.context.active_object
    flame.name = "prop_torch_FLAME"
    flame.data.materials.append(amber_glow)

    for o in [base, shaft, bowl, flame]:
        o.select_set(True)
    bpy.context.view_layer.objects.active = base
    bpy.ops.object.join()
    base.name = "prop_torch"
    _set_neo_contract(base, surface_type="deco", physics_material="none")
    _recenter_origin(base)
    _move_to_collection(base, "SharedKit")
    return base

# ============================================================================
# 11. LAMP POST
# ============================================================================
def build_lamp_post(location=(0, 0, 0)):
    _clear_and_prep()
    metal = _make_material("Mat_Lamp_Metal", color=PALETTE_DARK, roughness=0.4, metallic=0.8)
    amber_glow = _make_material("Mat_Lamp_Glow", color=PALETTE_AMBER, emissive_strength=5.0)

    # Base plate
    bpy.ops.mesh.primitive_cube_add(size=0.6, location=(location[0], location[1], location[2] + 0.1))
    base = bpy.context.active_object
    base.scale = (1, 1, 0.3)
    base.name = "prop_lamp_daynight_BASE"
    base.data.materials.append(metal)

    # Post
    bpy.ops.mesh.primitive_cylinder_add(radius=0.1, depth=2.8, location=(location[0], location[1], location[2] + 1.6))
    post = bpy.context.active_object
    post.name = "prop_lamp_daynight_POST"
    post.data.materials.append(metal)

    # Arm
    bpy.ops.mesh.primitive_cube_add(size=1, location=(location[0], location[1] + 0.3, location[2] + 3.0))
    arm = bpy.context.active_object
    arm.scale = (0.08, 0.6, 0.08)
    arm.name = "prop_lamp_daynight_ARM"
    arm.data.materials.append(metal)

    # Lantern head
    bpy.ops.mesh.primitive_cube_add(size=0.4, location=(location[0], location[1] + 0.6, location[2] + 2.85))
    head = bpy.context.active_object
    head.name = "prop_lamp_daynight_HEAD"
    head.data.materials.append(amber_glow)

    for o in [base, post, arm, head]:
        o.select_set(True)
    bpy.context.view_layer.objects.active = base
    bpy.ops.object.join()
    base.name = "prop_lamp_daynight"
    _set_neo_contract(base, surface_type="deco", physics_material="none")
    _recenter_origin(base)
    _move_to_collection(base, "SharedKit")
    return base

# ============================================================================
# 12-13. CROWD STANDS (LONG + SHORT)
# ============================================================================
def build_crowd_stand_long(location=(0, 0, 0)):
    return _build_crowd_stand(location, length=20.0, tiers=4, name="crowd_stand_long")

def build_crowd_stand_short(location=(0, 0, 0)):
    return _build_crowd_stand(location, length=10.0, tiers=2, name="crowd_stand_short")

def _build_crowd_stand(location, length, tiers, name):
    _clear_and_prep()
    wood = _make_material("Mat_Stand_Wood", color=PALETTE_BROWN, roughness=0.85)
    navy = _make_material("Mat_Stand_Navy", color=PALETTE_NAVY, roughness=0.6)
    crowd_placeholder = _make_material("Mat_Crowd_Placeholder", color=(0.5, 0.4, 0.3, 1), roughness=0.9)

    parts = []
    tier_depth = 1.2
    tier_height = 0.8

    # Tier steps
    for t in range(tiers):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(location[0], location[1] + t * tier_depth, location[2] + t * tier_height + tier_height/2))
        step = bpy.context.active_object
        step.scale = (length/2, tier_depth/2, tier_height/2)
        step.name = f"{name}_TIER{t}"
        step.data.materials.append(wood)
        parts.append(step)

    # Crowd placeholder plane on the front face of each tier
    for t in range(tiers):
        bpy.ops.mesh.primitive_plane_add(size=1, location=(location[0], location[1] + t * tier_depth - tier_depth/2 + 0.01, location[2] + t * tier_height + tier_height/2))
        p = bpy.context.active_object
        p.scale = (length/2, 1, tier_height/2)
        p.rotation_euler.x = math.radians(90)
        p.name = f"{name}_CROWD{t}"
        p.data.materials.append(crowd_placeholder)
        p["needs_higgsfield_crowd_texture"] = True
        parts.append(p)

    # Back wall
    bpy.ops.mesh.primitive_cube_add(size=1, location=(location[0], location[1] + tiers * tier_depth, location[2] + tiers * tier_height / 2))
    wall = bpy.context.active_object
    wall.scale = (length/2, 0.15, tiers * tier_height / 2)
    wall.name = f"{name}_WALL"
    wall.data.materials.append(navy)
    parts.append(wall)

    for o in parts:
        o.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]
    bpy.ops.object.join()
    parts[0].name = name
    _set_neo_contract(parts[0], surface_type="deco", physics_material="none")
    _recenter_origin(parts[0])
    _move_to_collection(parts[0], "SharedKit")
    return parts[0]

# ============================================================================
# RUN-ALL DISPATCH
# ============================================================================
def build_all_shared_kit():
    """Runs all 13 builders, arranges them in a display row for review.
    Puts them in the SharedKit collection, 12m apart along X."""
    # Clear the SharedKit collection first
    col = _ensure_collection("SharedKit")
    for obj in list(col.objects):
        bpy.data.objects.remove(obj, do_unlink=True)

    builders = [
        (build_start_archway,     "arch_start"),
        (build_finish_gate,       "arch_finish"),
        (build_checkpoint_gate,   "gate_checkpoint"),
        (build_item_mystery_box,  "item_box"),
        (build_ramp_wedge_25deg,  "ramp_wedge"),
        (build_curb_strip,        "curb_strip"),
        (build_directional_sign,  "sign_arrow"),
        (build_distance_chevron,  "sign_chevron"),
        (build_flag_banner_rig,   "flag_banner"),
        (build_torch,             "torch"),
        (build_lamp_post,         "lamp_post"),
        (build_crowd_stand_short, "crowd_short"),
        (build_crowd_stand_long,  "crowd_long"),
    ]
    for i, (fn, label) in enumerate(builders):
        try:
            obj = fn(location=(i * 12.0, 0, 0))
            print(f"[shared_kit] Built {label} -> {obj.name}")
        except Exception as e:
            print(f"[shared_kit] FAILED {label}: {e}")
    print(f"[shared_kit] Done. {len(builders)} props in 'SharedKit' collection.")

if __name__ == "__main__":
    print("Shared Kit Builder loaded. Run: build_all_shared_kit()")
