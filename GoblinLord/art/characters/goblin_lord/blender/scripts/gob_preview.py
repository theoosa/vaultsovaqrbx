"""Neutral studio for GoblinLord look-dev: ground, 3-point area lights, grey world, 3/4 camera, Cycles."""
import math

import bpy
from mathutils import Vector


def setup(view="three_quarter"):
    sc = bpy.context.scene
    try:
        sc.render.engine = "CYCLES"
    except TypeError:
        pass
    sc.cycles.samples = 64
    sc.cycles.use_denoising = True
    sc.render.resolution_x, sc.render.resolution_y = 900, 1200
    sc.view_settings.view_transform = "AgX"
    world = sc.world or bpy.data.worlds.new("World")
    sc.world = world
    world.use_nodes = True
    bg = next(n for n in world.node_tree.nodes if n.type == "BACKGROUND")
    bg.inputs["Color"].default_value = (0.32, 0.33, 0.35, 1)
    bg.inputs["Strength"].default_value = 0.35
    coll = bpy.data.collections.get("GL_Studio") or bpy.data.collections.new("GL_Studio")
    if coll.name not in sc.collection.children:
        sc.collection.children.link(coll)
    for o in list(coll.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    for name in ("Light", "Camera"):
        o = bpy.data.objects.get(name)
        if o:
            bpy.data.objects.remove(o, do_unlink=True)
    target = Vector((0, 0, 3.4))

    def light(name, loc, energy, size, color=(1, 1, 1)):
        ld = bpy.data.lights.new(name, "AREA")
        ld.energy, ld.size, ld.color = energy, size, color
        o = bpy.data.objects.new(name, ld)
        coll.objects.link(o)
        o.location = loc
        o.rotation_euler = (target - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    light("GL_Key", (-6, -8, 9), 2200, 5, (1.0, 0.95, 0.88))
    light("GL_Fill", (8, -6, 4), 500, 7, (0.85, 0.9, 1.0))
    light("GL_Rim", (3, 9, 8), 2000, 4)
    me = bpy.data.meshes.new("GL_Ground")
    import bmesh
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=20)
    bm.to_mesh(me)
    bm.free()
    g = bpy.data.objects.new("GL_Ground", me)
    coll.objects.link(g)
    gm = bpy.data.materials.get("GL_GroundMat") or bpy.data.materials.new("GL_GroundMat")
    gm.use_nodes = True
    next(n for n in gm.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs["Base Color"].default_value = (0.18, 0.18, 0.18, 1)
    me.materials.append(gm)
    cd = bpy.data.cameras.new("GL_Cam")
    cd.lens = 60
    cam = bpy.data.objects.new("GL_Cam", cd)
    coll.objects.link(cam)
    dirs = {"three_quarter": (-0.45, -1, 0.12), "front": (0, -1, 0.08), "back": (0.35, 1, 0.12),
            "side": (-1, 0, 0.08), "face": (-0.3, -1, 0.05)}
    d = Vector(dirs[view]).normalized()
    if view == "face":
        tgt, dist = Vector((0, -0.2, 5.8)), 4.0
    else:
        tgt, dist = target, 17.5
    cam.location = tgt + d * dist
    cam.rotation_euler = (tgt - cam.location).to_track_quat("-Z", "Y").to_euler()
    sc.camera = cam
    return cam
