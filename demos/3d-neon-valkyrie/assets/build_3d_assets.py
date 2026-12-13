import bpy, math, os
from mathutils import Vector, Euler

OUT = os.environ["OUT_DIR"]

def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)

def make_mat(name, base_color, metallic=0.85, roughness=0.22, emit_color=None, emit_strength=0.0):
    m = bpy.data.materials.new(name=name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*base_color, 1.0)
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = roughness
    if emit_color and emit_strength > 0:
        bsdf.inputs["Emission Color"].default_value = (*emit_color, 1.0)
        bsdf.inputs["Emission Strength"].default_value = emit_strength
    return m

def add_bevel(obj, width=0.025, segments=2):
    mod = obj.modifiers.new(name="Bevel", type="BEVEL")
    mod.width = width
    mod.segments = segments
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.modifier_apply(modifier="Bevel")

def add_box(name, loc, scale, rot=(0,0,0), mat=None, bevel=0.02):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = scale
    bpy.ops.object.transform_apply(scale=True)
    if bevel > 0:
        add_bevel(obj, width=bevel, segments=2)
    if mat:
        obj.data.materials.append(mat)
    return obj

def add_cyl(name, r, depth, loc, rot=(0,0,0), verts=24, mat=None):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=depth, location=loc, rotation=rot)
    obj = bpy.context.active_object
    obj.name = name
    if mat:
        obj.data.materials.append(mat)
    return obj

def add_cone(name, r1, r2, depth, loc, rot=(0,0,0), verts=16, mat=None):
    bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r1, radius2=r2, depth=depth, location=loc, rotation=rot)
    obj = bpy.context.active_object
    obj.name = name
    if mat:
        obj.data.materials.append(mat)
    return obj

# ==========================================
# MODEL 1: VALKYRIE CYBER STARFIGHTER (.glb)
# ==========================================
clear_scene()
m_hull = make_mat("HullTitanium", (0.14, 0.19, 0.28), metallic=0.92, roughness=0.22)
m_accent = make_mat("HullPearl", (0.86, 0.91, 0.98), metallic=0.65, roughness=0.18)
m_glass = make_mat("CanopyGlass", (0.04, 0.09, 0.16), metallic=0.1, roughness=0.05, emit_color=(0.05, 0.78, 1.0), emit_strength=0.45)
m_cyan = make_mat("NeonCyan", (0.05, 0.95, 1.0), metallic=0.1, roughness=0.1, emit_color=(0.05, 0.95, 1.0), emit_strength=5.5)
m_mag = make_mat("NeonMagenta", (1.0, 0.12, 0.55), metallic=0.1, roughness=0.1, emit_color=(1.0, 0.12, 0.55), emit_strength=4.5)
m_dark = make_mat("DarkFrame", (0.05, 0.07, 0.11), metallic=0.95, roughness=0.32)

# Nose cone pointing -Z (forward in Three.js)
add_cone("Nose", 0.36, 0.03, 1.65, (0, 0, -1.55), rot=(math.radians(-90), 0, 0), verts=6, mat=m_accent)
# Main fuselage spine
add_box("FuselageMain", (0, 0, -0.15), (0.72, 0.36, 1.75), mat=m_hull, bevel=0.05)
add_box("FuselageTopPlate", (0, 0.16, -0.25), (0.48, 0.12, 1.45), mat=m_accent, bevel=0.03)
# Glowing cockpit canopy
bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=12, radius=0.26, location=(0, 0.22, -0.58))
canopy = bpy.context.active_object
canopy.scale = (0.82, 0.58, 2.25)
bpy.ops.object.transform_apply(scale=True)
canopy.data.materials.append(m_glass)

# Swept forward-delta main wings (Left & Right)
for side in (-1, 1):
    # Inner wing strut
    add_box(f"WingInner_{side}", (side*0.78, -0.02, 0.08), (1.15, 0.10, 0.92), rot=(0, side*math.radians(-8), side*math.radians(24)), mat=m_hull, bevel=0.02)
    # Outer sleek blade wing
    add_box(f"WingOuter_{side}", (side*1.58, 0.05, 0.32), (1.25, 0.07, 0.56), rot=(0, side*math.radians(10), side*math.radians(32)), mat=m_accent, bevel=0.015)
    # Glowing cyan leading edge light strip
    add_box(f"WingNeon_{side}", (side*1.32, 0.02, 0.02), (1.45, 0.05, 0.07), rot=(0, side*math.radians(5), side*math.radians(29)), mat=m_cyan, bevel=0.005)
    # Wingtip twin laser cannon pods
    add_cyl(f"CannonBody_{side}", 0.075, 1.05, (side*2.05, 0.02, -0.05), rot=(math.radians(90), 0, 0), verts=12, mat=m_dark)
    add_cyl(f"CannonTip_{side}", 0.045, 0.38, (side*2.05, 0.02, -0.68), rot=(math.radians(90), 0, 0), verts=12, mat=m_cyan)
    # Vertical twin canted tail fins
    add_box(f"TailFin_{side}", (side*0.48, 0.34, 0.56), (0.06, 0.58, 0.68), rot=(math.radians(22), 0, side*math.radians(-18)), mat=m_hull, bevel=0.01)
    add_box(f"TailTrim_{side}", (side*0.50, 0.42, 0.64), (0.04, 0.44, 0.07), rot=(math.radians(22), 0, side*math.radians(-18)), mat=m_mag, bevel=0.005)
    # Twin thruster nacelles + glowing plasma core
    add_cyl(f"ThrusterHousing_{side}", 0.22, 0.72, (side*0.34, -0.04, 0.78), rot=(math.radians(90), 0, 0), verts=16, mat=m_dark)
    add_cyl(f"ThrusterCore_{side}", 0.16, 0.12, (side*0.34, -0.04, 1.12), rot=(math.radians(90), 0, 0), verts=16, mat=m_cyan)

bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, "valkyrie_ship.glb"), export_format="GLB")
print("Exported valkyrie_ship.glb")

# ==========================================
# MODEL 2: CRIMSON INTERCEPTOR DRONE (.glb)
# ==========================================
clear_scene()
m_d_hull = make_mat("DroneObsidian", (0.08, 0.08, 0.13), metallic=0.92, roughness=0.25)
m_d_red = make_mat("DroneCrimson", (1.0, 0.12, 0.32), metallic=0.1, roughness=0.12, emit_color=(1.0, 0.12, 0.32), emit_strength=5.0)
m_d_amber = make_mat("DroneAmber", (1.0, 0.62, 0.08), metallic=0.2, roughness=0.18, emit_color=(1.0, 0.58, 0.08), emit_strength=4.0)

# Octahedral spiked armored chassis
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=0.45, location=(0,0,0))
core = bpy.context.active_object
core.scale = (1.1, 0.62, 1.4)
bpy.ops.object.transform_apply(scale=True)
core.data.materials.append(m_d_hull)

# Glowing crimson sensor eye
bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=0.20, location=(0, 0.02, 0.45))
eye = bpy.context.active_object
eye.data.materials.append(m_d_red)

# Forward scythe blades
for side in (-1, 1):
    add_box(f"Scythe_{side}", (side*0.72, 0, 0.25), (0.85, 0.09, 0.38), rot=(0, 0, side*math.radians(-35)), mat=m_d_hull, bevel=0.015)
    add_box(f"ScytheEdge_{side}", (side*0.82, 0, 0.42), (0.72, 0.05, 0.07), rot=(0, 0, side*math.radians(-35)), mat=m_d_red, bevel=0.005)
    add_cyl(f"DroneCoreGlow_{side}", 0.09, 0.35, (side*0.38, 0.18, -0.25), rot=(math.radians(90), 0, 0), verts=10, mat=m_d_amber)

bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, "drone_enemy.glb"), export_format="GLB")
print("Exported drone_enemy.glb")
