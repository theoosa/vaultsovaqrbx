"""GoblinThief v3 export: 15 rigid R15 body parts, ready for a classic Roblox R15 rig (Motor6D, no skinning).

  * Atlas "Body": every body block baked into ONE 1024 hand-painted atlas (BaseColor / Roughness / Normal).
  * Atlas "Head": head, ears, face blocks and hair in a second 1024 atlas (the face gets the texels).
  * Each part gets its own inverted-hull ink outline (clear dark separation between body parts).
  * The joined, baked mesh is split back into objects named exactly like R15 parts
    (Head, UpperTorso, LowerTorso, Left/Right UpperArm, LowerArm, Hand, UpperLeg, LowerLeg, Foot),
    each with its origin at its bounding-box centre. Character's left = +X in Blender.
Writes exports/GoblinThief.fbx (Roblox axes) + .glb and exports/export.json.
"""
import json
import os

import bmesh
import bpy
from mathutils import Vector

import tf_export as X

ROOT = X.ROOT
OUTLINE = {"Body": 0.03, "Head": 0.026}
BUDGET = {"Body": 9000, "Head": 9000}   # triangles before the outline (x2 after)

PARTS = ["Head", "UpperTorso", "LowerTorso", "LeftUpperArm", "LeftLowerArm", "LeftHand", "RightUpperArm",
         "RightLowerArm", "RightHand", "LeftUpperLeg", "LeftLowerLeg", "LeftFoot", "RightUpperLeg",
         "RightLowerLeg", "RightFoot"]


def part_of(name):
    """Blender object name -> R15 part. Suffix 1 = character's left (+X), -1 = right."""
    side = "Left" if name.endswith("1") and not name.endswith("-1") else "Right"
    table = [
        (("TF_UpperTorso", "TF_VNeck", "TF_CollarFlap", "TF_CollarBand", "TF_Neck"), "UpperTorso"),
        (("TF_LowerTorso", "TF_Belt", "TF_Buckle", "TF_Pouch", "TF_Coin"), "LowerTorso"),
        (("TF_UpperArm", "TF_SleeveCuff"), side + "UpperArm"),
        (("TF_LowerArm",), side + "LowerArm"),
        (("TF_Hand",), side + "Hand"),
        (("TF_UpperLeg",), side + "UpperLeg"),
        (("TF_LowerLeg", "TF_TrouserCuff", "TF_Shin"), side + "LowerLeg"),
        (("TF_Boot", "TF_Sole"), side + "Foot"),
    ]
    for prefixes, part in table:
        if name.startswith(prefixes):
            return part
    raise ValueError(f"no R15 part for {name}")


def gather(atlas, coll_name, work):
    dg = bpy.context.evaluated_depsgraph_get()
    objs = []
    for obj in bpy.data.collections[coll_name].all_objects:
        if obj.type not in ("MESH", "CURVE") or obj.hide_render:
            continue
        ev = obj.evaluated_get(dg)
        me = bpy.data.meshes.new_from_object(ev, preserve_all_data_layers=True, depsgraph=dg)
        me.transform(obj.matrix_world)
        if not me.polygons:
            bpy.data.meshes.remove(me)
            continue
        part = "Head" if atlas == "Head" else part_of(obj.name)
        a = me.attributes.new("r15", "INT", "FACE")
        a.data.foreach_set("value", [PARTS.index(part)] * len(me.polygons))
        o = bpy.data.objects.new(f"GoblinThief_{atlas}_P{len(objs)}", me)
        work.objects.link(o)
        objs.append(o)
    # drop the preview-only outline material slot if it slipped in
    high = X.join(objs, f"GoblinThief_{atlas}_High")
    low = high.copy()
    low.data = high.data.copy()
    low.name = f"GoblinThief_{atlas}"
    work.objects.link(low)
    for p in low.data.polygons:
        p.use_smooth = True
    for nm in ("blush", "ink", "seam", "trim"):
        at = low.data.attributes.get(nm)
        if at:
            low.data.attributes.remove(at)
    return high, low


def split_parts(low, work):
    bm = bmesh.new()
    bm.from_mesh(low.data)
    layer = bm.faces.layers.int.get("r15")
    out = []
    for idx, part in enumerate(PARTS):
        faces = [f for f in bm.faces if f[layer] == idx]
        if not faces:
            continue
        sub = bmesh.new()
        uv_src = bm.loops.layers.uv.active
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
            for l_src, l_dst in zip(f.loops, nf.loops):
                l_dst[uv_dst].uv = l_src[uv_src].uv
        me = bpy.data.meshes.new(part)
        sub.to_mesh(me)
        sub.free()
        me.materials.append(low.data.materials[0])
        o = bpy.data.objects.new(part, me)
        work.objects.link(o)
        c = sum((Vector(v.co) for v in me.vertices), Vector()) / len(me.vertices)
        xs, ys, zs = zip(*[tuple(v.co) for v in me.vertices])
        c = Vector(((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, (min(zs) + max(zs)) / 2))
        me.transform(__import__("mathutils").Matrix.Translation(-c))
        o.location = c
        out.append(o)
    bm.free()
    return out


def run():
    os.makedirs(X.TEX, exist_ok=True)
    os.makedirs(X.EXP, exist_ok=True)
    sc = bpy.context.scene
    work = bpy.data.collections.get("TF_Export") or bpy.data.collections.new("TF_Export")
    if work.name not in sc.collection.children:
        sc.collection.children.link(work)
    lc = bpy.context.view_layer.layer_collection.children.get("TF_Export")
    if lc:
        lc.exclude = False
    for o in list(work.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    for me in list(bpy.data.meshes):
        if me.users == 0:
            bpy.data.meshes.remove(me)
    # the preview outline must not be baked
    for o in bpy.data.objects:
        m = o.modifiers.get("InkPreview")
        if m:
            m.show_viewport = m.show_render = False
    stats, parts = {}, []
    for atlas, coll in (("Body", "TF_Body"), ("Head", "TF_Head")):
        high, low = gather(atlas, coll, work)
        budget = BUDGET[atlas]
        if X.tris(low.data) > budget:          # the outline doubles the count: keep mesh + outline < 20k
            d = low.modifiers.new("Decimate", "DECIMATE")
            d.ratio = budget / X.tris(low.data)
            X.apply_mod(low, d)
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
    stats["parts"] = {o.name: dict(tris=X.tris(o.data), center=list(o.location),
                                   size=list(o.dimensions)) for o in parts}
    X.export_fbx(parts, os.path.join(X.EXP, "GoblinThief.fbx"))
    X.select_only(parts, parts[0])
    with bpy.context.temp_override(active_object=parts[0], object=parts[0], selected_objects=parts):
        bpy.ops.export_scene.gltf(filepath=os.path.join(X.EXP, "GoblinThief.glb"), use_selection=True,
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
    print("EXPORT_OK", STATS["Body"], STATS["Head"], len(STATS["parts"]), "parts")
