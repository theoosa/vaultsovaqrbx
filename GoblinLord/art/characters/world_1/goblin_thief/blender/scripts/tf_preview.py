"""Roblox-like look-dev for the GoblinThief: soft sky + one sun, Standard view transform, grey ground, Cycles."""
import bmesh
import bpy
from mathutils import Vector

VIEWS = {"three_quarter": (-0.5, -1, 0.15), "front": (0, -1, 0.06), "back": (0.0, 1, 0.1),
         "side": (-1, 0, 0.06), "face": (-0.35, -1, 0.05)}


def outline(collections, widths, on=True):
    """Preview-only inverted hull (Solidify + flipped normals + back-face culling), like the exported outline."""
    ink = bpy.data.materials.get("TF_InkPreview") or bpy.data.materials.new("TF_InkPreview")
    ink.use_nodes = True
    nt = ink.node_tree
    nt.nodes.clear()
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = (0.016, 0.012, 0.01, 1)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(em.outputs[0], out.inputs["Surface"])
    ink.use_backface_culling = True
    for m in bpy.data.materials:
        m.use_backface_culling = True
    for cname, w in zip(collections, widths):
        for o in bpy.data.collections[cname].all_objects:
            if o.type != "MESH" or o.hide_render:      # skip hidden helpers (e.g. boolean cutters)
                continue
            old = o.modifiers.get("InkPreview")
            if old:
                o.modifiers.remove(old)
            if not on:
                continue
            if ink.name not in [m.name for m in o.data.materials if m]:
                o.data.materials.append(ink)
            idx = [m.name if m else "" for m in o.data.materials].index(ink.name)
            sol = o.modifiers.new("InkPreview", "SOLIDIFY")
            sol.thickness = w
            sol.offset = 1.0
            sol.use_flip_normals = True
            sol.use_rim = False
            sol.material_offset = idx
            sol.use_quality_normals = True


def setup(view="three_quarter"):
    sc = bpy.context.scene
    try:
        sc.render.engine = "CYCLES"
    except TypeError:
        pass
    sc.cycles.samples = 48
    sc.cycles.use_denoising = True
    sc.render.resolution_x, sc.render.resolution_y = 800, 1000
    sc.view_settings.view_transform = "Standard"
    world = sc.world or bpy.data.worlds.new("World")
    sc.world = world
    world.use_nodes = True
    bg = next(n for n in world.node_tree.nodes if n.type == "BACKGROUND")
    bg.inputs["Color"].default_value = (0.62, 0.68, 0.78, 1)
    bg.inputs["Strength"].default_value = 0.55
    coll = bpy.data.collections.get("TF_Studio") or bpy.data.collections.new("TF_Studio")
    if coll.name not in sc.collection.children:
        sc.collection.children.link(coll)
    for o in list(coll.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    for name in ("Light", "Camera"):
        o = bpy.data.objects.get(name)
        if o:
            bpy.data.objects.remove(o, do_unlink=True)
    sun = bpy.data.lights.new("TF_Sun", "SUN")
    sun.energy = 2.6
    sun.angle = 0.35
    so = bpy.data.objects.new("TF_Sun", sun)
    coll.objects.link(so)
    so.rotation_euler = Vector((0.5, 0.7, -1.0)).to_track_quat("Z", "Y").to_euler()
    so.rotation_euler = (-Vector((-0.5, -0.7, 1.0))).to_track_quat("-Z", "Y").to_euler()
    me = bpy.data.meshes.new("TF_Ground")
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=20)
    bm.to_mesh(me)
    bm.free()
    g = bpy.data.objects.new("TF_Ground", me)
    coll.objects.link(g)
    gm = bpy.data.materials.get("TF_GroundMat") or bpy.data.materials.new("TF_GroundMat")
    gm.use_nodes = True
    next(n for n in gm.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs["Base Color"].default_value = (0.35, 0.36, 0.38, 1)
    me.materials.append(gm)
    cd = bpy.data.cameras.new("TF_Cam")
    cd.lens = 60
    cam = bpy.data.objects.new("TF_Cam", cd)
    coll.objects.link(cam)
    d = Vector(VIEWS[view]).normalized()
    tgt, dist = (Vector((0, -0.2, 5.3)), 5.5) if view == "face" else (Vector((0, 0, 3.55)), 17.0)
    cam.location = tgt + d * dist
    cam.rotation_euler = (tgt - cam.location).to_track_quat("-Z", "Y").to_euler()
    sc.camera = cam
    return cam
