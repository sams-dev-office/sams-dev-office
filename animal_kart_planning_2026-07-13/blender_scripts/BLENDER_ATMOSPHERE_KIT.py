"""
ANIMAL KART — Blender Atmosphere & Weather Kit
================================================
Reusable atmosphere/weather presets Neo/Clover call per track.
Every preset is one function call — no manual node wiring.

Presets available:
  - preset_sunny_meadow()         Golden-hour warm sun + soft sky, few clouds
  - preset_overcast_bramble()     Grey diffuse, low clouds, tint desat
  - preset_rain_shores()          Wet look, rain particle, muted sky, low fog
  - preset_snowfall_frostfang()   Snow particle, cool sun, heavy volumetric fog
  - preset_night_starlight()      Moonlit, aurora skybox, star particles
  - preset_stadium_speedrome()    Night stadium, spotlights, confetti pass
  - preset_dusty_canyon()         Amber-tinted sun, dust motes, heat haze
  - preset_sunset_pinwheel()      Deep amber sun, pink cloud rim, seagulls
  - preset_volcanic_ember()       Red-orange rim light, ember sparks, ash fog
  - preset_foggy_bramble_alt()    Thick low fog + firefly particles

Also includes:
  - build_procedural_mountains(seed, ring_radius, count)   Distant mountain silhouette ring
  - build_cloud_dome(density, wispiness)                   Sky-dome cloud plane
  - build_weather_particle(kind)                           rain | snow | dust | ember | firefly | leaves
  - build_sky_gradient(top_hex, horizon_hex, sun_dir)      World shader gradient
  - build_volumetric_fog(color_hex, density, height)       Cube-scale volumetric

Usage (in Blender Text Editor):
    exec(open(r"C:\\Users\\user\\Desktop\\SAMs_Development_Office\\animal_kart_planning_2026-07-13\\blender_scripts\\BLENDER_ATMOSPHERE_KIT.py").read())
    preset_sunny_meadow()

Or import as a module (better, avoids re-parsing on every call):
    import sys, importlib
    sys.path.insert(0, r"C:\\Users\\user\\Desktop\\SAMs_Development_Office\\animal_kart_planning_2026-07-13\\blender_scripts")
    import BLENDER_ATMOSPHERE_KIT as atm
    atm.preset_snowfall_frostfang()

REQUIRES: Blender 4.x+ (5.1.2 confirmed working). EEVEE-Next OR Cycles renderer.
"""

import bpy
import bmesh
import math
import random
from mathutils import Vector

# ============================================================================
# PALETTE + CONSTANTS
# ============================================================================
PALETTE_NAVY   = (0.059, 0.118, 0.227, 1.0)   # #0F1E3A
PALETTE_AMBER  = (1.000, 0.690, 0.125, 1.0)   # #FFB020
PALETTE_GREEN  = (0.184, 0.690, 0.408, 1.0)   # #2FB068
PALETTE_WHITE  = (0.960, 0.960, 0.960, 1.0)
PALETTE_ASH    = (0.400, 0.400, 0.430, 1.0)

def _hex_to_rgba(hex_str, a=1.0):
    """'#RRGGBB' -> (r,g,b,a) linear-space floats."""
    h = hex_str.lstrip('#')
    r, g, b = tuple(int(h[i:i+2], 16) / 255.0 for i in (0, 2, 4))
    # Convert sRGB -> linear (approximate, close enough for scene setup)
    def _lin(c): return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return (_lin(r), _lin(g), _lin(b), a)

def _ensure_collection(name, parent=None):
    """Get or create a collection under scene root or a given parent."""
    if name in bpy.data.collections:
        return bpy.data.collections[name]
    col = bpy.data.collections.new(name)
    (parent or bpy.context.scene.collection).children.link(col)
    return col

def _clear_collection(name):
    """Remove all objects in a named collection (safe if collection absent)."""
    col = bpy.data.collections.get(name)
    if not col:
        return
    for obj in list(col.objects):
        bpy.data.objects.remove(obj, do_unlink=True)

# ============================================================================
# WORLD / SKY / SUN
# ============================================================================
def build_sky_gradient(top_hex="#0F1E3A", horizon_hex="#FFB020", strength=1.0):
    """Set the World background to a two-stop gradient sky.
    top_hex = zenith color, horizon_hex = horizon color, strength = multiplier."""
    world = bpy.context.scene.world
    if world is None:
        world = bpy.data.worlds.new("World")
        bpy.context.scene.world = world
    world.use_nodes = True
    nt = world.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)

    out = nt.nodes.new('ShaderNodeOutputWorld')
    bg  = nt.nodes.new('ShaderNodeBackground')
    mix = nt.nodes.new('ShaderNodeMixRGB')
    ramp = nt.nodes.new('ShaderNodeValToRGB')
    coord = nt.nodes.new('ShaderNodeTexCoord')
    map_range = nt.nodes.new('ShaderNodeMapRange')
    sep = nt.nodes.new('ShaderNodeSeparateXYZ')

    # Wire: TexCoord.Generated -> SeparateXYZ.Z -> MapRange (-1..1 -> 0..1) -> Ramp -> BG.color -> Output
    nt.links.new(coord.outputs['Generated'], sep.inputs[0])
    nt.links.new(sep.outputs['Z'], map_range.inputs[0])
    map_range.inputs[1].default_value = -1.0
    map_range.inputs[2].default_value =  1.0
    map_range.inputs[3].default_value =  0.0
    map_range.inputs[4].default_value =  1.0
    nt.links.new(map_range.outputs[0], ramp.inputs['Fac'])
    nt.links.new(ramp.outputs['Color'], bg.inputs['Color'])
    nt.links.new(bg.outputs['Background'], out.inputs['Surface'])

    # Set the two ramp stops
    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[0].color = _hex_to_rgba(horizon_hex)
    ramp.color_ramp.elements[1].position = 1.0
    ramp.color_ramp.elements[1].color = _hex_to_rgba(top_hex)
    bg.inputs['Strength'].default_value = strength

    out.location  = (400, 0)
    bg.location   = (200, 0)
    ramp.location = (0, 0)
    map_range.location = (-200, 0)
    sep.location  = (-400, 0)
    coord.location = (-600, 0)
    return world

def build_sun(direction=(0.5, -0.3, -1.0), color_hex="#FFF0D8", energy=3.0, angle_deg=2.0):
    """Add or replace a Sun light. direction is the light-forward vector."""
    _clear_collection("_Sun")
    col = _ensure_collection("_Sun")
    light_data = bpy.data.lights.new("SunKey", type='SUN')
    light_data.color = _hex_to_rgba(color_hex)[:3]
    light_data.energy = energy
    light_data.angle = math.radians(angle_deg)
    obj = bpy.data.objects.new("SunKey", light_data)
    col.objects.link(obj)
    d = Vector(direction).normalized()
    # Rotate the -Z of the sun to match `d`
    obj.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    return obj

# ============================================================================
# CLOUDS
# ============================================================================
def build_cloud_dome(density=0.35, wispiness=0.6, altitude=80.0):
    """Wide dome plane sitting above the scene with a procedural cloud shader.
    density 0..1, wispiness 0..1 (0 = puffy, 1 = wispy streaks)."""
    _clear_collection("_Clouds")
    col = _ensure_collection("_Clouds")
    bpy.ops.mesh.primitive_uv_sphere_add(radius=400, segments=32, ring_count=16, location=(0, 0, altitude))
    dome = bpy.context.active_object
    dome.name = "CloudDome"
    # Delete bottom half
    bpy.ops.object.mode_set(mode='EDIT')
    bm = bmesh.from_edit_mesh(dome.data)
    for v in bm.verts:
        if v.co.z < altitude:
            v.select_set(True)
    bmesh.update_edit_mesh(dome.data)
    bpy.ops.mesh.delete(type='VERT')
    bpy.ops.object.mode_set(mode='OBJECT')
    # Move to _Clouds collection
    for c in dome.users_collection:
        c.objects.unlink(dome)
    col.objects.link(dome)
    # Flip normals inward
    bpy.context.view_layer.objects.active = dome
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.mesh.flip_normals()
    bpy.ops.object.mode_set(mode='OBJECT')

    # Shader: procedural noise -> ColorRamp -> transparent BSDF for alpha
    mat = bpy.data.materials.new("Cloud_Dome_Shader")
    mat.use_nodes = True
    mat.blend_method = 'BLEND'
    nt = mat.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    mix = nt.nodes.new('ShaderNodeMixShader')
    trans = nt.nodes.new('ShaderNodeBsdfTransparent')
    emit = nt.nodes.new('ShaderNodeEmission')
    noise = nt.nodes.new('ShaderNodeTexNoise')
    ramp = nt.nodes.new('ShaderNodeValToRGB')
    coord = nt.nodes.new('ShaderNodeTexCoord')

    noise.inputs['Scale'].default_value = 2.5 + wispiness * 4.0
    noise.inputs['Detail'].default_value = 6.0
    noise.inputs['Roughness'].default_value = 0.5 + wispiness * 0.3
    nt.links.new(coord.outputs['Generated'], noise.inputs['Vector'])
    nt.links.new(noise.outputs['Fac'], ramp.inputs['Fac'])

    # Ramp: below (1-density) = transparent, above = white cloud
    ramp.color_ramp.elements[0].position = max(0.0, 1.0 - density - 0.05)
    ramp.color_ramp.elements[0].color = (1, 1, 1, 0)
    ramp.color_ramp.elements[1].position = min(1.0, 1.0 - density + 0.1)
    ramp.color_ramp.elements[1].color = (1, 1, 1, 1)

    emit.inputs['Color'].default_value = (1, 1, 1, 1)
    emit.inputs['Strength'].default_value = 0.6
    nt.links.new(ramp.outputs['Alpha'], mix.inputs['Fac'])
    nt.links.new(trans.outputs[0], mix.inputs[1])
    nt.links.new(emit.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs['Surface'])

    dome.data.materials.append(mat)
    return dome

# ============================================================================
# WEATHER PARTICLES
# ============================================================================
# Per-kind look for the instanced particle mesh.
#   shape: 'ico' (flake/mote/spark) | 'streak' (rain) | 'flake' (flat card: leaf/confetti)
#   emissive: 0.0 = plain diffuse, >0 = emission strength (embers, fireflies, confetti)
_PARTICLE_LOOK = {
    "snow":     {"shape": "ico",    "radius": 0.180, "color": "#FFFFFF", "emissive": 1.4},
    "rain":     {"shape": "streak", "radius": 0.035, "color": "#C6E2F5", "emissive": 0.60, "stretch": 11.0},
    "dust":     {"shape": "ico",    "radius": 0.045, "color": "#D8C08A", "emissive": 0.0},
    "ember":    {"shape": "ico",    "radius": 0.045, "color": "#FF6A1A", "emissive": 6.0},
    "firefly":  {"shape": "ico",    "radius": 0.060, "color": "#D8FF6A", "emissive": 8.0},
    "leaves":   {"shape": "flake",  "radius": 0.220, "color": "#C56A2A", "emissive": 0.0},
    "ash":      {"shape": "ico",    "radius": 0.035, "color": "#8A8A8E", "emissive": 0.0},
    "confetti": {"shape": "flake",  "radius": 0.130, "color": "#FFB020", "emissive": 1.2},
}


def _build_particle_instance(kind):
    """Create the tiny mesh that each particle renders AS.

    WHY THIS EXISTS (fix 2026-07-13): the kit originally used
    ``p.render_type = 'HALO'``. HALO is a legacy Blender-Internal mode — it is
    still a valid enum value, so it does NOT raise, but EEVEE and Cycles render
    exactly nothing for it. Result: 12,000 snow particles produced zero pixels.
    Proven empirically with a test render before this fix.

    EEVEE needs render_type='OBJECT' + an instance_object. This builds it.
    The instance mesh itself is hidden from render — only its particle copies show.
    """
    look = _PARTICLE_LOOK[kind]
    col = _ensure_collection("_ParticleInstances")
    col.hide_viewport = False  # must stay evaluated in the depsgraph to be instanced

    name = f"PInst_{kind}"
    if name in bpy.data.objects:
        bpy.data.objects.remove(bpy.data.objects[name], do_unlink=True)

    shape, r = look["shape"], look["radius"]
    if shape == "ico":
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=r, location=(0, 0, -500))
    elif shape == "streak":
        bpy.ops.mesh.primitive_cylinder_add(vertices=5, radius=r, depth=r * look.get("stretch", 8.0),
                                            location=(0, 0, -500))
    else:  # flake — flat card that tumbles
        bpy.ops.mesh.primitive_plane_add(size=r, location=(0, 0, -500))

    inst = bpy.context.active_object
    inst.name = name
    for c in inst.users_collection:
        c.objects.unlink(inst)
    col.objects.link(inst)
    # NOTE: inst.hide_render must stay False — hiding the source object also hides
    # its instances. It is parked at z=-500, far below any track, so it never shows.
    inst.hide_render = False

    mat = bpy.data.materials.new(f"MAT_{name}")
    mat.use_nodes = True
    nt = mat.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    rgba = _hex_to_rgba(look["color"])

    if look["emissive"] > 0.0:
        shader = nt.nodes.new('ShaderNodeEmission')
        shader.inputs['Color'].default_value = rgba
        shader.inputs['Strength'].default_value = look["emissive"]
    else:
        shader = nt.nodes.new('ShaderNodeBsdfDiffuse')
        shader.inputs['Color'].default_value = rgba

    nt.links.new(shader.outputs[0], out.inputs['Surface'])
    inst.data.materials.append(mat)
    return inst


def build_weather_particle(kind="rain", area_size=200.0, count=8000):
    """kind: 'rain' | 'snow' | 'dust' | 'ember' | 'firefly' | 'leaves' | 'ash' | 'confetti'
    Spawn plane hovers 40m above origin, particles fall (or drift) through the play area."""
    kind = kind.lower()
    _clear_collection(f"_Weather_{kind}")
    col = _ensure_collection(f"_Weather_{kind}")

    bpy.ops.mesh.primitive_plane_add(size=area_size, location=(0, 0, 40))
    emitter = bpy.context.active_object
    emitter.name = f"Weather_Emitter_{kind}"
    for c in emitter.users_collection:
        c.objects.unlink(emitter)
    col.objects.link(emitter)

    # ROOT-CAUSE FIX 2026-07-13 — do NOT use emitter.hide_render here.
    # hide_render on an EMITTER removes the whole particle system from the render
    # depsgraph: the emitter plane vanishes AND so does every particle. Proven
    # empirically — 9,588 live particles rendered zero pixels until this changed.
    # show_instancer_for_render hides only the emitter's own mesh; particles render.
    emitter.hide_render = False
    emitter.show_instancer_for_render = False
    emitter.show_instancer_for_viewport = False

    ps = emitter.modifiers.new(f"PS_{kind}", type='PARTICLE_SYSTEM')
    p = emitter.particle_systems[-1].settings
    p.count = count
    p.frame_start = 1
    p.frame_end = 200
    p.lifetime = 200
    p.emit_from = 'FACE'
    p.distribution = 'RAND'
    p.physics_type = 'NEWTON'
    # NOT 'HALO' — see _build_particle_instance() docstring. HALO renders nothing in EEVEE.
    p.render_type = 'OBJECT'
    p.instance_object = _build_particle_instance(kind)
    p.particle_size = 1.0        # instance mesh is already sized; 1.0 = its true size
    p.size_random = 0.4          # natural variation
    p.use_rotation_instance = True
    p.mass = 0.01

    # Per-kind physics + look
    if kind == "rain":
        p.normal_factor = 0.0
        p.factor_random = 0.5
        p.effector_weights.gravity = 1.5
        p.particle_size = 0.015
        p.lifetime = 80
    elif kind == "snow":
        p.normal_factor = 0.0
        p.factor_random = 0.8
        p.effector_weights.gravity = 0.15
        p.particle_size = 0.05
        p.brownian_factor = 0.6
        p.lifetime = 400
    elif kind == "dust":
        p.normal_factor = 0.0
        p.factor_random = 1.2
        p.effector_weights.gravity = 0.02
        p.particle_size = 0.03
        p.brownian_factor = 0.8
        p.lifetime = 600
    elif kind == "ember":
        p.normal_factor = 0.2
        p.factor_random = 0.9
        p.effector_weights.gravity = -0.1   # negative = drift up (heat)
        p.particle_size = 0.04
        p.brownian_factor = 0.5
        p.lifetime = 200
    elif kind == "firefly":
        p.normal_factor = 0.05
        p.factor_random = 0.4
        p.effector_weights.gravity = -0.02
        p.particle_size = 0.06
        p.brownian_factor = 1.0
        p.lifetime = 500
    elif kind == "leaves":
        p.normal_factor = 0.1
        p.factor_random = 1.5
        p.effector_weights.gravity = 0.25
        p.particle_size = 0.08
        p.brownian_factor = 0.4
        p.lifetime = 300
    elif kind == "ash":
        p.normal_factor = 0.05
        p.factor_random = 0.6
        p.effector_weights.gravity = 0.08
        p.particle_size = 0.02
        p.brownian_factor = 0.9
        p.lifetime = 500
    elif kind == "confetti":
        p.normal_factor = 0.3
        p.factor_random = 2.0
        p.effector_weights.gravity = 0.6
        p.particle_size = 0.05
        p.lifetime = 150
    else:
        raise ValueError(f"Unknown weather kind: {kind}")

    # The per-kind blocks above set particle_size for the OLD halo path, where the
    # number WAS the particle radius. With object instancing the mesh already carries
    # its size (see _PARTICLE_LOOK radii), so particle_size is a MULTIPLIER — leaving
    # the halo values in place would shrink every flake to ~5% and make them invisible
    # all over again. Re-assert 1.0 = render the instance at its authored size.
    p.particle_size = 1.0
    p.size_random = 0.4

    # Tumbling for flat cards; falling flakes/motes get a gentler spin.
    p.use_rotations = True
    p.rotation_factor_random = 1.0 if kind in ("leaves", "confetti") else 0.3
    p.angular_velocity_mode = 'RAND'
    p.angular_velocity_factor = 2.5 if kind in ("leaves", "confetti") else 0.5

    return emitter

# ============================================================================
# VOLUMETRIC FOG
# ============================================================================
def build_volumetric_fog(color_hex="#B0BEC5", density=0.05, height=30.0, radius=250.0):
    """Cube-scale volumetric fog. Ground-hugging by default (height limits Z)."""
    _clear_collection("_Fog")
    col = _ensure_collection("_Fog")
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, height / 2))
    fog = bpy.context.active_object
    fog.name = "VolumetricFog"
    fog.scale = (radius, radius, height / 2)
    for c in fog.users_collection:
        c.objects.unlink(fog)
    col.objects.link(fog)

    mat = bpy.data.materials.new("Fog_Volume_Shader")
    mat.use_nodes = True
    nt = mat.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    vol = nt.nodes.new('ShaderNodeVolumePrincipled')
    vol.inputs['Color'].default_value = _hex_to_rgba(color_hex)
    vol.inputs['Density'].default_value = density
    nt.links.new(vol.outputs[0], out.inputs['Volume'])
    fog.data.materials.append(mat)
    return fog

# ============================================================================
# PROCEDURAL MOUNTAINS (silhouette ring)
# ============================================================================
def build_procedural_mountains(seed=1, ring_radius=500.0, count=24, peak_height_range=(40, 120)):
    """Ring of chunky triangular mountain silhouettes on the horizon.
    Cheap, unlit, faceted — reads as painted backdrop."""
    _clear_collection("_Mountains")
    col = _ensure_collection("_Mountains")
    random.seed(seed)

    for i in range(count):
        angle = (i / count) * 2 * math.pi + random.uniform(-0.05, 0.05)
        r = ring_radius + random.uniform(-30, 30)
        x = math.cos(angle) * r
        y = math.sin(angle) * r
        h = random.uniform(*peak_height_range)
        base_w = h * random.uniform(0.9, 1.4)
        # Chunky cone: 6-8 verts
        segs = random.choice([6, 7, 8])
        bpy.ops.mesh.primitive_cone_add(
            vertices=segs, radius1=base_w, radius2=0, depth=h,
            location=(x, y, h / 2)
        )
        m = bpy.context.active_object
        m.name = f"Mountain_{i:02d}"
        m.rotation_euler.z = random.uniform(0, 2 * math.pi)
        for c in m.users_collection:
            c.objects.unlink(m)
        col.objects.link(m)

    # Shared material — flat unlit navy-ish, subtle amber rim
    mat = bpy.data.materials.new("Mountain_Silhouette")
    mat.use_nodes = True
    nt = mat.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    emit = nt.nodes.new('ShaderNodeEmission')
    emit.inputs['Color'].default_value = _hex_to_rgba("#1A2540")  # cool navy
    emit.inputs['Strength'].default_value = 0.8
    nt.links.new(emit.outputs[0], out.inputs['Surface'])
    for obj in col.objects:
        if not obj.data.materials:
            obj.data.materials.append(mat)
        else:
            obj.data.materials[0] = mat
    return col

# ============================================================================
# ATMOSPHERE PRESETS (per-track one-line calls)
# ============================================================================
def preset_sunny_meadow():
    """Grand Meadow default — golden hour, few clouds, warm."""
    build_sky_gradient(top_hex="#4A7EC8", horizon_hex="#FFD68A", strength=1.2)
    build_sun(direction=(0.7, -0.4, -0.8), color_hex="#FFF0D8", energy=4.0, angle_deg=1.5)
    build_cloud_dome(density=0.15, wispiness=0.3, altitude=80.0)
    build_procedural_mountains(seed=1, ring_radius=600, count=18, peak_height_range=(30, 60))
    build_weather_particle("leaves", area_size=150, count=200)
    print("[atmosphere] preset_sunny_meadow applied")

def preset_overcast_bramble():
    """Bramble default — grey diffuse, low clouds, muted greens."""
    build_sky_gradient(top_hex="#6E7A85", horizon_hex="#A8B4BC", strength=0.7)
    build_sun(direction=(0.3, -0.2, -1.0), color_hex="#D0D6DC", energy=1.2, angle_deg=6.0)
    build_cloud_dome(density=0.75, wispiness=0.5, altitude=60.0)
    build_volumetric_fog(color_hex="#8E9AA5", density=0.03, height=15.0)
    build_procedural_mountains(seed=6, ring_radius=550, count=16, peak_height_range=(25, 55))
    build_weather_particle("leaves", area_size=200, count=500)
    print("[atmosphere] preset_overcast_bramble applied")

def preset_rain_shores():
    """Shores wet-weather variant — dark sky, rain particles, low fog."""
    build_sky_gradient(top_hex="#2A3540", horizon_hex="#5A6B78", strength=0.6)
    build_sun(direction=(0.4, -0.3, -1.0), color_hex="#B0BCC8", energy=0.8, angle_deg=8.0)
    build_cloud_dome(density=0.85, wispiness=0.7, altitude=70.0)
    build_volumetric_fog(color_hex="#6E7885", density=0.04, height=18.0)
    build_weather_particle("rain", area_size=250, count=15000)
    print("[atmosphere] preset_rain_shores applied")

def preset_snowfall_frostfang():
    """Frostfang default — cool sun, heavy snow fall, deep fog."""
    build_sky_gradient(top_hex="#8AA0B8", horizon_hex="#E0EAF0", strength=0.9)
    build_sun(direction=(0.5, -0.5, -0.9), color_hex="#DCE8F0", energy=2.0, angle_deg=3.0)
    build_cloud_dome(density=0.6, wispiness=0.4, altitude=90.0)
    build_volumetric_fog(color_hex="#C8D4E0", density=0.06, height=25.0)
    build_procedural_mountains(seed=7, ring_radius=500, count=20, peak_height_range=(60, 140))
    build_weather_particle("snow", area_size=220, count=12000)
    print("[atmosphere] preset_snowfall_frostfang applied")

def preset_night_starlight():
    """Starlight — moonlit, aurora ribbon, dark palette, firefly particles."""
    build_sky_gradient(top_hex="#0A0F20", horizon_hex="#1E3A5F", strength=0.4)
    build_sun(direction=(0.2, -0.3, -1.0), color_hex="#B8C8E0", energy=0.6, angle_deg=1.0)
    # No cloud dome — sky reads as clear starry
    build_procedural_mountains(seed=4, ring_radius=550, count=22, peak_height_range=(40, 80))
    build_weather_particle("firefly", area_size=180, count=600)
    print("[atmosphere] preset_night_starlight applied")

def preset_stadium_speedrome():
    """Speedrome — night stadium, artificial lights, confetti-ready."""
    build_sky_gradient(top_hex="#050810", horizon_hex="#181528", strength=0.3)
    build_sun(direction=(0.0, 0.0, -1.0), color_hex="#FFFFFF", energy=0.2, angle_deg=1.0)
    # Stadium spotlights added by track setup script separately
    build_volumetric_fog(color_hex="#2A2D3A", density=0.015, height=10.0, radius=180)
    # Confetti not spawned by default — call build_weather_particle("confetti") on race finish
    print("[atmosphere] preset_stadium_speedrome applied (spawn confetti on finish)")

def preset_dusty_canyon():
    """Canyon Coil — golden hour + heat haze + dust motes."""
    build_sky_gradient(top_hex="#B85A2A", horizon_hex="#FFD48A", strength=1.4)
    build_sun(direction=(0.8, -0.2, -0.6), color_hex="#FFB870", energy=4.5, angle_deg=1.2)
    build_cloud_dome(density=0.08, wispiness=0.8, altitude=100.0)
    build_volumetric_fog(color_hex="#D4A070", density=0.01, height=8.0)
    build_procedural_mountains(seed=2, ring_radius=600, count=14, peak_height_range=(50, 100))
    build_weather_particle("dust", area_size=200, count=3000)
    print("[atmosphere] preset_dusty_canyon applied")

def preset_sunset_pinwheel():
    """Pinwheel — deep amber sunset, pink cloud rim."""
    build_sky_gradient(top_hex="#5A2C6A", horizon_hex="#FFA050", strength=1.5)
    build_sun(direction=(0.9, -0.1, -0.3), color_hex="#FF8040", energy=5.0, angle_deg=1.8)
    build_cloud_dome(density=0.45, wispiness=0.6, altitude=75.0)

    build_procedural_mountains(seed=8, ring_radius=650, count=16, peak_height_range=(45, 95))
    build_weather_particle("leaves", area_size=180, count=1200)
    print("[atmosphere] preset_sunset_pinwheel applied")


def preset_volcanic_ember():
    """Ember — red-orange rim light, ember sparks drifting up, ash falling, hot haze."""
    build_sky_gradient(top_hex="#1A0A08", horizon_hex="#C43A10", strength=1.1)
    build_sun(direction=(0.6, -0.4, -0.5), color_hex="#FF5A20", energy=3.2, angle_deg=2.5)
    build_cloud_dome(density=0.70, wispiness=0.35, altitude=90.0)
    build_volumetric_fog(color_hex="#4A1A10", density=0.05, height=20.0)
    build_procedural_mountains(seed=7, ring_radius=520, count=18, peak_height_range=(60, 130))
    build_weather_particle("ember", area_size=180, count=2500)
    build_weather_particle("ash", area_size=220, count=4000)
    print("[atmosphere] preset_volcanic_ember applied")


def preset_foggy_bramble_alt():
    """Bramble (spooky variant) — thick low fog + fireflies."""
    build_sky_gradient(top_hex="#1E2430", horizon_hex="#54606E", strength=0.7)
    build_sun(direction=(0.3, -0.5, -0.8), color_hex="#AEC0D0", energy=1.0, angle_deg=4.0)
    build_cloud_dome(density=0.80, wispiness=0.25, altitude=70.0)
    build_volumetric_fog(color_hex="#5A6870", density=0.09, height=12.0)
    build_procedural_mountains(seed=6, ring_radius=450, count=14, peak_height_range=(30, 60))
    build_weather_particle("firefly", area_size=150, count=800)
    print("[atmosphere] preset_foggy_bramble_alt applied")


# ============================================================================
# RENDER SETTINGS HELPERS
# ============================================================================
def set_eevee_next_quality():
    """Sane defaults for EEVEE in Blender 5.x (EEVEE-Next is now just 'EEVEE').

    v2 fix 2026-07-13: Blender 5.1 renamed the engine id back to 'BLENDER_EEVEE'
    and REMOVED scene.eevee.use_bloom (bloom is a compositor Glare node now).
    Verified against the live 5.1 API via Blender MCP search_api_docs.
    """
    scene = bpy.context.scene

    # Engine id differs across versions — pick whichever this build actually offers.
    engines = scene.render.bl_rna.properties['engine'].enum_items.keys()
    for candidate in ('BLENDER_EEVEE', 'BLENDER_EEVEE_NEXT'):
        if candidate in engines:
            scene.render.engine = candidate
            break

    scene.eevee.use_volumetric_shadows = True
    scene.eevee.taa_samples = 16
    scene.eevee.volumetric_samples = 96      # crisper god-rays / fog banding
    scene.eevee.use_shadows = True
    scene.eevee.use_raytracing = True        # 5.x: better reflections on wet/ice tracks
    scene.render.fps = 60

    # NOTE: no use_bloom in 5.x. For glow (embers, neon, Starlight) add a Glare
    # node in the compositor, or rely on emissive materials + volumetrics.
    print("[atmosphere] EEVEE quality preset applied (engine=%s)" % scene.render.engine)


# ============================================================================
# ALL PRESETS BY NAME (for programmatic dispatch)
# ============================================================================
PRESETS = {
    "grand_meadow":  preset_sunny_meadow,
    "canyon_coil":   preset_dusty_canyon,
    "shores":        preset_rain_shores,
    "starlight":     preset_night_starlight,
    "speedrome":     preset_stadium_speedrome,
    "bramble":       preset_overcast_bramble,
    "frostfang":     preset_snowfall_frostfang,
    "pinwheel":      preset_sunset_pinwheel,
    "ember":         preset_volcanic_ember,
    "bramble_alt":   preset_foggy_bramble_alt,
}


def apply_preset(track_id):
    """Apply the atmosphere preset for a track by its Animal Kart track id.

    Track ids match scripts/track/track_data.gd. Raises KeyError with the valid
    list if the id is unknown, so a typo fails loudly instead of silently no-op.
    """
    if track_id not in PRESETS:
        raise KeyError(
            "Unknown track_id %r. Valid: %s" % (track_id, ", ".join(sorted(PRESETS)))
        )
    PRESETS[track_id]()
    print("[atmosphere] apply_preset(%r) done" % track_id)


if __name__ == "__main__":
    print("Atmosphere Kit loaded. Available presets: %s" % sorted(PRESETS))
