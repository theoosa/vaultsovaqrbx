"""GoblinLord_Cleaver: a crude, notched iron cleaver-sword with a spiked guard and a leather-wrapped grip.
Separate asset. Its origin is the grip centre (blade along +Z) so it can be welded to RightGripAttachment."""
import math

import bmesh
import bpy
from mathutils import Vector

import cuhkit as k

PROFILE = [(-0.09, 0.0), (-0.11, 0.9), (-0.13, 1.9), (-0.1, 2.35), (0.02, 2.62), (0.2, 2.72), (0.42, 2.58),
           (0.45, 2.42), (0.38, 2.3), (0.43, 2.18), (0.36, 1.98), (0.4, 1.86), (0.3, 1.6), (0.33, 1.5),
           (0.26, 1.36), (0.24, 1.0), (0.17, 0.95), (0.19, 0.82), (0.13, 0.4), (0.11, 0.0)]


def blade(coll, mat):
    me = bpy.data.meshes.new("GL_CleaverBlade")
    bm = bmesh.new()
    T = 0.075
    front = [bm.verts.new((x, -T / 2 * (0.25 if x > 0.12 else 1.0), z)) for x, z in PROFILE]
    back = [bm.verts.new((x, T / 2 * (0.25 if x > 0.12 else 1.0), z)) for x, z in PROFILE]
    n = len(PROFILE)
    bm.faces.new(front)
    bm.faces.new(list(reversed(back)))
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((front[i], front[j], back[j], back[i]))
    bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4])
    bm.normal_update()
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new("GL_CleaverBlade", me)
    coll.objects.link(ob)
    me.materials.append(mat)
    bv = ob.modifiers.new("Bevel", "BEVEL")
    bv.width = 0.012
    bv.segments = 2
    rm = ob.modifiers.new("Remesh", "REMESH")
    rm.mode = "SHARP"
    rm.octree_depth = 7
    rm.use_smooth_shade = True
    return ob


def build(coll, M):
    parts = [blade(coll, M["iron"])]
    for i, z in enumerate((0.35, 1.2, 2.0)):           # crude rivets / holes
        parts.append(k.sphere(f"GL_CleaverRivet{i}", coll, (0.0, 0.0, z), 0.04, M["bronze"], scale=(1, 1.3, 1),
                              segs=12, rings=8))
    parts.append(k.box("GL_CleaverGuard", coll, (0.02, 0, -0.06), (0.62, 0.16, 0.12), M["iron"], bevel=0.03, sub=1))
    for s in (-1, 1):
        parts.append(k.tube(f"GL_GuardSpike{s}", coll, [(s * 0.3, 0, -0.06), (s * 0.42, 0, 0.0), (s * 0.48, 0, 0.1)],
                            [0.05, 0.03, 0.003], M["iron"], res=6))
    parts.append(k.tube("GL_CleaverGrip", coll, [(0, 0, -0.1), (0, 0, -0.5), (0, 0, -0.85)], [0.065, 0.06, 0.065],
                        M["leather"], res=8))
    for i in range(7):
        parts.append(k.torus(f"GL_GripWrap{i}", coll, (0, 0, -0.16 - i * 0.1), 0.066, 0.014, M["strap"],
                             rot=(8, 0, 0)))
    parts.append(k.sphere("GL_CleaverPommel", coll, (0, 0, -0.93), 0.1, M["bronze"], segs=24, rings=16))
    parts.append(k.tube("GL_PommelSpike", coll, [(0, 0, -1.0), (0, 0, -1.12)], [0.05, 0.004], M["iron"], res=6))
    pivot = bpy.data.objects.new("GL_Cleaver", None)
    coll.objects.link(pivot)
    for p in parts:
        p.parent = pivot
    pivot.location = (2.9, 0.2, 1.18)    # preview: standing on its pommel beside the boss
    return parts
