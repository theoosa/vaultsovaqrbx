"""GoblinHunter export: 15 rigid R15 parts, two hand-painted 1024 atlases (Body, Head), per-part ink outline.
Objects are named "<R15Part>__<piece>" by gh_model. Reuses the GoblinThief exporter library (tf_export).
Writes exports/GoblinHunter.fbx (+ .glb, export.json) and textures/GoblinHunter_{Body,Head}_*.png.
"""
import json
import os

import bmesh
import bpy
from mathutils import Matrix, Vector

import tf_export as X

ROOT = r"C:\Users\Théo Soares\Desktop\RBLX\RBLX\GoblinLord\art\characters\world_1\goblin_hunter"
X.TEX = os.path.join(ROOT, "textures")
X.EXP = os.path.join(ROOT, "exports")
X.PREFIX = "GoblinHunter"
OUTLINE = {"Body": 0.03, "Head": 0.026}
BUDGET = {"Body": 9500, "Head": 9500}
COLLS = {"Body": "GH_Body", "Head": "GH_Head"}
PARTS = ["Head", "UpperTorso", "LowerTorso", "LeftUpperArm", "LeftLowerArm", "LeftHand", "RightUpperArm",
         "RightLowerArm", "RightHand", "LeftUpperLeg", "LeftLowerLeg", "LeftFoot", "RightUpperLeg",
         "RightLowerLeg", "RightFoot"]


def gather(atlas, work):
    dg = bpy.context.evaluated_depsgraph_get()
    objs = []
    for obj in bpy.data.collections[COLLS[atlas]].all_objects:
        if obj.type != "MESH" or obj.hide_render:
            continue
        me = bpy.data.meshes.new_from_object(obj.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg)
        me.transform(obj.matrix_world)
        if not me.polygons:
            bpy.data.meshes.remove(me)
            continue
        part = obj.name.split("__")[0]
        assert part in PARTS, obj.name
        a = me.attributes.new("r15", "INT", "FACE")
        a.data.foreach_set("value", [PARTS.index(part)] * len(me.polygons))
        o = bpy.data.objects.new(f"{X.PREFIX}_{atlas}_P{len(objs)}", me)
        work.objects.link(o)
        objs.append(o)
    high = X.join(objs, f"{X.PREFIX}_{atlas}_High")
    low = high.copy()
    low.data = high.data.copy()
    low.name = f"{X.PREFIX}_{atlas}"
    work.objects.link(low)
    for p in low.data.polygons:
        p.use_smooth = True
    if X.tris(low.data) > BUDGET[atlas]:
        d = low.modifiers.new("Decimate", "DECIMATE")
        d.ratio = BUDGET[atlas] / X.tris(low.data)
        X.apply_mod(low, d)
    return high, low


def split_parts(low, work):
    bm = bmesh.new()
    bm.from_mesh(low.data)
    layer = bm.faces.layers.int.get("r15")
    uv_src = bm.loops.layers.uv.active
    out = []
    for idx, part in enumerate(PARTS):
        faces = [f for f in bm.faces if f[layer] == idx]
        if not faces:
            continue
        sub = bmesh.new()
        uv_dst = sub.loops.layers.uv.new("UVMap")
        vmap = {}
        for f in faces:
            vs = []
            for v in f.verts:
                if v not in vmap:
                    vmap[v] = sub.verts.new(v.co)
                vs.append(vmap[v])
            nf = sub.faces.new(vs)
            nf.smooth = True
            for ls, ld in zip(f.loops, nf.loops):
                ld[uv_dst].uv = ls[uv_src].uv
        me = bpy.data.meshes.new(part)
        sub.to_mesh(me)
        sub.free()
        me.materials.append(low.data.materials[0])
        o = bpy.data.objects.new(part, me)
        work.objects.link(o)
        xs, ys, zs = zip(*[tuple(v.co) for v in me.vertices])
        c = Vector(((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, (min(zs) + max(zs)) / 2))
        me.transform(Matrix.Translation(-c))
        o.location = c
        out.append(o)
    bm.free()
    return out


def run():
    os.makedirs(X.TEX, exist_ok=True)
    os.makedirs(X.EXP, exist_ok=True)
    sc = bpy.context.scene
    work = bpy.data.collections.get("GH_Export") or bpy.data.collections.new("GH_Export")
    if work.name not in sc.collection.children:
        sc.collection.children.link(work)
    lc = bpy.context.view_layer.layer_collection.children.get("GH_Export")
    if lc:
        lc.exclude = False
    for o in list(work.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    for me in list(bpy.data.meshes):
        if me.users == 0:
            bpy.data.meshes.remove(me)
    for o in bpy.data.objects:
        m = o.modifiers.get("InkPreview")
        if m:
            m.show_viewport = m.show_render = False
    stats, parts = {}, []
    for atlas in ("Body", "Head"):
        high, low = gather(atlas, work)
        X.unwrap(low)
        X.bake(atlas, high, low)
        mesh_tris = X.tris(low.data)
        X.add_outline(low, OUTLINE[atlas])
        high.hide_render = True
        high.hide_set(True)
        stats[atlas] = dict(mesh_tris=mesh_tris, with_outline_tris=X.tris(low.data), outline=OUTLINE[atlas])
        parts += split_parts(low, work)
        low.hide_render = True
        low.hide_set(True)
    stats["parts"] = {o.name: dict(tris=X.tris(o.data), center=list(o.location), size=list(o.dimensions))
                      for o in parts}
    X.export_fbx(parts, os.path.join(X.EXP, "GoblinHunter.fbx"))
    X.select_only(parts, parts[0])
    with bpy.context.temp_override(active_object=parts[0], object=parts[0], selected_objects=parts):
        bpy.ops.export_scene.gltf(filepath=os.path.join(X.EXP, "GoblinHunter.glb"), use_selection=True,
                                  export_format="GLB", export_yup=True)
    with open(os.path.join(X.EXP, "export.json"), "w", encoding="utf-8") as f:
        json.dump(stats, f, indent=1)
    for o in bpy.data.objects:
        m = o.modifiers.get("InkPreview")
        if m:
            m.show_viewport = m.show_render = True
    return stats


if __name__ == "__main__":
    STATS = run()
    print("EXPORT_OK", {k: v for k, v in STATS.items() if k != "parts"})
    print({k: v["tris"] for k, v in STATS["parts"].items()})
