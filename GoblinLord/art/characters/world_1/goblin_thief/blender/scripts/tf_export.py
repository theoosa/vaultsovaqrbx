"""Bakes the GoblinThief to two game meshes (GoblinThief_Body, GoblinThief_Head) with hand-painted maps and an
inverted-hull ink outline, then exports FBX (Roblox axes) + GLB.

Per group:
  HIGH  all parts with modifiers applied, joined (hidden in the .blend for re-bakes)
  LOW   decimated to the budget, smart-UV unwrapped, islands kept inside [0, 0.97]^2
  Maps  BaseColor (the painted shading, emission bake), Roughness (emission bake), Normal (selected-to-active),
        1024 x 1024. The top-right corner [0.98, 1]^2 is painted pure ink-black.
  INK   a copy of LOW pushed out along the normals by OUTLINE studs, faces reversed (back-face culled in Roblox,
        so only the rim shows), all UVs in the black corner. Joined into LOW so it deforms with the rig.
"""
import json
import math
import os

import bmesh
import bpy

ROOT = globals().get("ROOT") or os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TEX = os.path.join(ROOT, "textures")
EXP = os.path.join(ROOT, "exports")
GROUPS = globals().get("GROUPS") or {"Body": (9000, 0.028), "Head": (9000, 0.022)}
SIZE = 1024
PACK = 0.97
PREFIX = "GoblinThief"     # asset name used for bake materials and texture files (set per character)
INK = (0.016, 0.012, 0.01)


def tris(me):
    return sum(len(p.vertices) - 2 for p in me.polygons)


def select_only(objs, active):
    for o in bpy.context.view_layer.objects.selected:
        o.select_set(False)
    for o in objs:
        o.hide_set(False)
        o.select_set(True)
    bpy.context.view_layer.objects.active = active


def join(objs, name):
    keep = objs[0]
    with bpy.context.temp_override(active_object=keep, object=keep, selected_objects=objs,
                                   selected_editable_objects=objs):
        bpy.ops.object.join()
    keep.name = name
    keep.data.name = name
    return keep


def apply_mod(o, mod):
    with bpy.context.temp_override(object=o, active_object=o, selected_objects=[o]):
        bpy.ops.object.modifier_apply(modifier=mod.name)


def high_low(group, budget, work):
    coll = bpy.data.collections[f"TF_{group}"]
    dg = bpy.context.evaluated_depsgraph_get()
    highs = []
    for obj in coll.all_objects:
        if obj.type not in ("MESH", "CURVE") or obj.hide_render:
            continue
        me = bpy.data.meshes.new_from_object(obj.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg)
        me.transform(obj.matrix_world)
        if not me.polygons:
            bpy.data.meshes.remove(me)
            continue
        o = bpy.data.objects.new(f"GoblinThief_{group}_HP{len(highs)}", me)
        work.objects.link(o)
        highs.append(o)
    total = sum(tris(o.data) for o in highs)
    ratio = min(1.0, budget / max(total, 1))
    lows = []
    for h in highs:
        lo = h.copy()
        lo.data = h.data.copy()
        work.objects.link(lo)
        n = tris(lo.data)
        r = min(1.0, max(ratio, 48 / max(n, 1)))
        if r < 1.0:
            d = lo.modifiers.new("Decimate", "DECIMATE")
            d.ratio = r
            d.use_collapse_triangulate = True
            apply_mod(lo, d)
        lows.append(lo)
    high = join(highs, f"GoblinThief_{group}_High")
    low = join(lows, f"GoblinThief_{group}")
    if tris(low.data) > budget:
        d = low.modifiers.new("Decimate", "DECIMATE")
        d.ratio = budget / tris(low.data) * 0.98
        apply_mod(low, d)
    for p in low.data.polygons:
        p.use_smooth = True
    for a in list(low.data.attributes):
        if a.name in ("blush", "ink", "seam", "trim"):
            low.data.attributes.remove(a)
    return high, low, total


def unwrap(low):
    select_only([low], low)
    with bpy.context.temp_override(active_object=low, object=low, selected_objects=[low]):
        bpy.ops.object.mode_set(mode="EDIT")
        bpy.ops.mesh.select_all(action="SELECT")
        bpy.ops.uv.smart_project(angle_limit=math.radians(60), island_margin=0.004, area_weight=0.0,
                                 correct_aspect=True, scale_to_bounds=False)
        bpy.ops.uv.pack_islands(margin=0.004, rotate=True)
        bpy.ops.object.mode_set(mode="OBJECT")
    uv = low.data.uv_layers.active.data
    for l in uv:   # keep the top-right corner free for the ink colour
        l.uv = (l.uv[0] * PACK, l.uv[1] * PACK)


def _swap(materials, socket, as_value):
    undo = []
    for m in materials:
        if not m or not m.use_nodes:
            continue
        nt = m.node_tree
        bsdf = next((n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"), None)
        out = next((n for n in nt.nodes if n.type == "OUTPUT_MATERIAL"), None)
        if not bsdf or not out:
            continue
        s = bsdf.inputs[socket]
        em = nt.nodes.new("ShaderNodeEmission")
        if s.links:
            nt.links.new(s.links[0].from_socket, em.inputs["Color"])
        else:
            v = s.default_value
            em.inputs["Color"].default_value = (v, v, v, 1.0) if as_value else tuple(v)
        prev = out.inputs["Surface"].links[0].from_socket if out.inputs["Surface"].links else None
        nt.links.new(em.outputs["Emission"], out.inputs["Surface"])
        undo.append((nt, em, prev, out))
    return undo


def _restore(undo):
    for nt, em, prev, out in undo:
        nt.nodes.remove(em)
        if prev:
            nt.links.new(prev, out.inputs["Surface"])


def bake(group, high, low):
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.samples = 24
    sc.cycles.use_denoising = False
    mat = bpy.data.materials.get(f"{PREFIX}_{group}_Mat") or bpy.data.materials.new(f"{PREFIX}_{group}_Mat")
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(bsdf.outputs[0], out.inputs["Surface"])
    imgs, nodes = {}, {}
    for kind, space in (("BaseColor", "sRGB"), ("Normal", "Non-Color"), ("Roughness", "Non-Color")):
        name = f"{PREFIX}_{group}_{kind}"
        old = bpy.data.images.get(name)
        if old:
            bpy.data.images.remove(old)
        img = bpy.data.images.new(name, SIZE, SIZE, alpha=False)
        img.colorspace_settings.name = space
        if kind == "Normal":
            img.generated_color = (0.5, 0.5, 1.0, 1.0)
        imgs[kind] = img
        t = nt.nodes.new("ShaderNodeTexImage")
        t.image = img
        nodes[kind] = t
    low.data.materials.clear()
    low.data.materials.append(mat)
    select_only([high, low], low)
    common = dict(use_selected_to_active=True, cage_extrusion=0.03, max_ray_distance=0.1, margin=8)
    for kind, sock, as_value in (("BaseColor", "Base Color", False), ("Roughness", "Roughness", True),
                                 ("Normal", None, False)):
        for n in nt.nodes:
            n.select = False
        nodes[kind].select = True
        nt.nodes.active = nodes[kind]
        undo = _swap(high.data.materials, sock, as_value) if sock else []
        try:
            with bpy.context.temp_override(active_object=low, object=low, selected_objects=[high, low],
                                           selected_editable_objects=[high, low]):
                if sock:
                    bpy.ops.object.bake(type="EMIT", **common)
                else:
                    bpy.ops.object.bake(type="NORMAL", normal_space="TANGENT", **common)
        finally:
            _restore(undo)
    # paint the ink corner
    corner = {"BaseColor": INK + (1.0,), "Roughness": (1.0, 1.0, 1.0, 1.0), "Normal": (0.5, 0.5, 1.0, 1.0)}
    c0 = int(SIZE * 0.98)
    for kind, img in imgs.items():
        px = list(img.pixels[:])
        col = corner[kind]
        for y in range(c0, SIZE):
            row = y * SIZE
            for x in range(c0, SIZE):
                i = (row + x) * 4
                px[i:i + 4] = col
        img.pixels[:] = px
        path = os.path.join(TEX, f"{PREFIX}_{group}_{kind}.png")
        img.filepath_raw = path
        img.file_format = "PNG"
        img.save()
        img.filepath = path
    nt.links.new(nodes["BaseColor"].outputs["Color"], bsdf.inputs["Base Color"])
    nt.links.new(nodes["Roughness"].outputs["Color"], bsdf.inputs["Roughness"])
    nm = nt.nodes.new("ShaderNodeNormalMap")
    nt.links.new(nodes["Normal"].outputs["Color"], nm.inputs["Color"])
    nt.links.new(nm.outputs["Normal"], bsdf.inputs["Normal"])


def add_outline(low, width):
    """Inverted hull joined into the low mesh."""
    bm = bmesh.new()
    bm.from_mesh(low.data)
    orig = bm.faces[:]
    ret = bmesh.ops.duplicate(bm, geom=bm.verts[:] + bm.edges[:] + orig)
    new_faces = [g for g in ret["geom"] if isinstance(g, bmesh.types.BMFace)]
    new_verts = [g for g in ret["geom"] if isinstance(g, bmesh.types.BMVert)]
    bm.normal_update()
    for v in new_verts:
        v.co += v.normal * width
    bmesh.ops.reverse_faces(bm, faces=new_faces)
    uv = bm.loops.layers.uv.active
    for f in new_faces:
        for l in f.loops:
            l[uv].uv = (0.99, 0.99)
    bm.to_mesh(low.data)
    bm.free()
    return len(new_faces)


def export_fbx(objs, path):
    select_only(objs, objs[0])
    with bpy.context.temp_override(active_object=objs[0], object=objs[0], selected_objects=objs):
        bpy.ops.export_scene.fbx(filepath=path, use_selection=True, object_types={"MESH"},
                                 apply_unit_scale=True, apply_scale_options="FBX_SCALE_ALL",
                                 axis_forward="-Z", axis_up="Y", mesh_smooth_type="FACE",
                                 path_mode="COPY", embed_textures=True, bake_space_transform=True)


def run():
    os.makedirs(TEX, exist_ok=True)
    os.makedirs(EXP, exist_ok=True)
    sc = bpy.context.scene
    work = bpy.data.collections.get("TF_Export") or bpy.data.collections.new("TF_Export")
    if work.name not in sc.collection.children:
        sc.collection.children.link(work)
    for o in list(work.objects):
        if any(o.name.startswith(f"GoblinThief_{g}") for g in GROUPS):
            bpy.data.objects.remove(o, do_unlink=True)
    for me in list(bpy.data.meshes):
        if me.users == 0:
            bpy.data.meshes.remove(me)
    stats = {}
    for group, (budget, width) in GROUPS.items():
        high, low, total = high_low(group, budget, work)
        unwrap(low)
        bake(group, high, low)
        base_tris = tris(low.data)
        add_outline(low, width)
        high.hide_render = True
        high.hide_set(True)
        xs, ys, zs = zip(*[tuple(v.co) for v in low.data.vertices])
        stats[group] = dict(high_tris=total, mesh_tris=base_tris, with_outline_tris=tris(low.data),
                            outline_width=width, bbox_min=[min(xs), min(ys), min(zs)],
                            bbox_max=[max(xs), max(ys), max(zs)])
        print(group, stats[group])
    lows = [o for o in work.objects if o.type == "MESH" and not o.name.endswith("_High")]
    export_fbx(lows, os.path.join(EXP, "GoblinThief.fbx"))
    select_only(lows, lows[0])
    with bpy.context.temp_override(active_object=lows[0], object=lows[0], selected_objects=lows):
        bpy.ops.export_scene.gltf(filepath=os.path.join(EXP, "GoblinThief.glb"), use_selection=True,
                                  export_format="GLB", export_yup=True)
    with open(os.path.join(EXP, "export.json"), "w", encoding="utf-8") as f:
        json.dump(stats, f, indent=1)
    return stats


if __name__ == "__main__":
    STATS = run()
    print("EXPORT_OK", {g: (s["mesh_tris"], s["with_outline_tris"]) for g, s in STATS.items()})
