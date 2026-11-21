"""Bakes every GoblinLord group to a light, game-ready mesh with its own 1024 PBR maps and exports it.

For each collection GL_<Group>:
  HIGH = all parts with modifiers applied, joined (kept hidden in the .blend for re-bakes)
  LOW  = each part decimated to its share of the group's triangle budget, joined, smart-UV unwrapped
  Maps = BaseColor / Roughness / Metallic baked as emission from the procedural shaders (so metal keeps its
         colour), Normal baked selected-to-active (captures sculpt + bump detail). 1024 x 1024 PNG.
Writes exports/GoblinLord_<Group>.fbx (Roblox axes), exports/GoblinLord.glb, textures/*.png, export.json.
"""
import json
import math
import os

import bpy

ROOT = globals().get("ROOT") or r"C:\Users\Théo Soares\Desktop\RBLX\RBLX\GoblinLord\art\characters\goblin_lord"
TEX = os.path.join(ROOT, "textures")
EXP = os.path.join(ROOT, "exports")
GROUPS = globals().get("GROUPS") or {"Body": 16000, "Head": 16000, "Armor": 18000, "Cloth": 10000, "Weapon": 4000}
SIZE = 1024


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


def build_high_low(group, budget, work):
    coll = bpy.data.collections[f"GL_{group}"]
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
        o = bpy.data.objects.new(f"GL_{group}_HP{len(highs)}", me)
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
        r = min(1.0, max(ratio, 60 / max(n, 1)))
        if r < 1.0:
            d = lo.modifiers.new("Decimate", "DECIMATE")
            d.ratio = r
            d.use_collapse_triangulate = True
            with bpy.context.temp_override(object=lo, active_object=lo, selected_objects=[lo]):
                bpy.ops.object.modifier_apply(modifier=d.name)
        lows.append(lo)
    high = join(highs, f"GoblinLord_{group}_High")
    low = join(lows, f"GoblinLord_{group}")
    for p in low.data.polygons:
        p.use_smooth = True
    # trim the low mesh a bit further if decimation floors pushed it over budget
    if tris(low.data) > budget:
        d = low.modifiers.new("Decimate", "DECIMATE")
        d.ratio = budget / tris(low.data) * 0.98
        with bpy.context.temp_override(object=low, active_object=low, selected_objects=[low]):
            bpy.ops.object.modifier_apply(modifier=d.name)
    return high, low, total


def unwrap(low):
    select_only([low], low)
    with bpy.context.temp_override(active_object=low, object=low, selected_objects=[low]):
        bpy.ops.object.mode_set(mode="EDIT")
        bpy.ops.mesh.select_all(action="SELECT")
        bpy.ops.uv.smart_project(angle_limit=math.radians(55), island_margin=0.004, area_weight=0.0,
                                 correct_aspect=True, scale_to_bounds=False)
        bpy.ops.uv.pack_islands(margin=0.004, rotate=True)
        bpy.ops.object.mode_set(mode="OBJECT")


def _emission_swap(materials, socket_name, as_value):
    """Route a Principled input (its link, or its default) into an Emission shader on the output."""
    undo = []
    for m in materials:
        if not m or not m.use_nodes:
            continue
        nt = m.node_tree
        bsdf = next((n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"), None)
        out = next((n for n in nt.nodes if n.type == "OUTPUT_MATERIAL" and n.is_active_output), None) or \
            next((n for n in nt.nodes if n.type == "OUTPUT_MATERIAL"), None)
        if not bsdf or not out:
            continue
        sock = bsdf.inputs[socket_name]
        em = nt.nodes.new("ShaderNodeEmission")
        em.inputs["Strength"].default_value = 1.0
        if sock.links:
            nt.links.new(sock.links[0].from_socket, em.inputs["Color"])
        else:
            v = sock.default_value
            em.inputs["Color"].default_value = (v, v, v, 1.0) if as_value else tuple(v)
        prev = out.inputs["Surface"].links[0].from_socket if out.inputs["Surface"].links else None
        nt.links.new(em.outputs["Emission"], out.inputs["Surface"])
        undo.append((nt, em, prev, out))
    return undo


def _emission_restore(undo):
    for nt, em, prev, out in undo:
        nt.nodes.remove(em)
        if prev:
            nt.links.new(prev, out.inputs["Surface"])


def bake(group, high, low):
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.samples = 16
    sc.cycles.use_denoising = False
    imgs, nodes = {}, {}
    mat = bpy.data.materials.get(f"GoblinLord_{group}_Mat") or bpy.data.materials.new(f"GoblinLord_{group}_Mat")
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(bsdf.outputs[0], out.inputs["Surface"])
    for kind, space in (("BaseColor", "sRGB"), ("Normal", "Non-Color"), ("Roughness", "Non-Color"),
                        ("Metallic", "Non-Color")):
        name = f"GoblinLord_{group}_{kind}"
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
    common = dict(use_selected_to_active=True, cage_extrusion=0.04, max_ray_distance=0.12, margin=8)
    passes = (("BaseColor", "EMIT", "Base Color", False), ("Roughness", "EMIT", "Roughness", True),
              ("Metallic", "EMIT", "Metallic", True), ("Normal", "NORMAL", None, False))
    for kind, btype, sock, as_value in passes:
        for n in nt.nodes:
            n.select = False
        nodes[kind].select = True
        nt.nodes.active = nodes[kind]
        undo = _emission_swap(high.data.materials, sock, as_value) if sock else []
        try:
            with bpy.context.temp_override(active_object=low, object=low, selected_objects=[high, low],
                                           selected_editable_objects=[high, low]):
                if btype == "NORMAL":
                    bpy.ops.object.bake(type="NORMAL", normal_space="TANGENT", **common)
                else:
                    bpy.ops.object.bake(type="EMIT", **common)
        finally:
            _emission_restore(undo)
        path = os.path.join(TEX, f"GoblinLord_{group}_{kind}.png")
        imgs[kind].filepath_raw = path
        imgs[kind].file_format = "PNG"
        imgs[kind].save()
        imgs[kind].filepath = path
    nt.links.new(nodes["BaseColor"].outputs["Color"], bsdf.inputs["Base Color"])
    nt.links.new(nodes["Roughness"].outputs["Color"], bsdf.inputs["Roughness"])
    nt.links.new(nodes["Metallic"].outputs["Color"], bsdf.inputs["Metallic"])
    nm = nt.nodes.new("ShaderNodeNormalMap")
    nt.links.new(nodes["Normal"].outputs["Color"], nm.inputs["Color"])
    nt.links.new(nm.outputs["Normal"], bsdf.inputs["Normal"])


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
    work = bpy.data.collections.get("GL_Export") or bpy.data.collections.new("GL_Export")
    if work.name not in sc.collection.children:
        sc.collection.children.link(work)
    for o in list(work.objects):
        if any(o.name.startswith(f"GoblinLord_{g}") for g in GROUPS):
            bpy.data.objects.remove(o, do_unlink=True)
    for me in list(bpy.data.meshes):
        if me.users == 0:
            bpy.data.meshes.remove(me)
    stats, lows = {}, []
    path = os.path.join(EXP, "export.json")
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            stats.update(json.load(f))
    for group, budget in GROUPS.items():
        high, low, total = build_high_low(group, budget, work)
        unwrap(low)
        bake(group, high, low)
        high.hide_render = True
        high.hide_set(True)
        if group == "Weapon":    # weapon origin = grip centre
            piv = bpy.data.objects["GL_Cleaver"].matrix_world.translation.copy()
            low.data.transform(__import__("mathutils").Matrix.Translation(-piv))
            low.location = piv
        export_fbx([low], os.path.join(EXP, f"GoblinLord_{group}.fbx"))
        xs, ys, zs = zip(*[tuple(low.matrix_world @ v.co) for v in low.data.vertices])
        stats[group] = dict(high_tris=total, low_tris=tris(low.data), bbox_min=[min(xs), min(ys), min(zs)],
                            bbox_max=[max(xs), max(ys), max(zs)])
        lows.append(low)
        print(group, stats[group])
    lows = [o for o in work.objects if o.type == "MESH" and not o.name.endswith("_High")]
    char = [o for o in lows if o.name != "GoblinLord_Weapon"]
    export_fbx(char, os.path.join(EXP, "GoblinLord.fbx"))
    select_only(lows, lows[0])
    with bpy.context.temp_override(active_object=lows[0], object=lows[0], selected_objects=lows):
        bpy.ops.export_scene.gltf(filepath=os.path.join(EXP, "GoblinLord.glb"), use_selection=True,
                                  export_format="GLB", export_yup=True)
    with open(os.path.join(EXP, "export.json"), "w", encoding="utf-8") as f:
        json.dump(stats, f, indent=1)
    return stats


STATS = run()
print("EXPORT_OK", {g: s["low_tris"] for g, s in STATS.items()})
