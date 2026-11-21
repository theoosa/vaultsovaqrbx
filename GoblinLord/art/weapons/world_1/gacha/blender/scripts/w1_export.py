"""Export the World 1 gacha weapons: one shared 1024 hand-painted atlas, per-weapon ink outline, one mesh per weapon
with its origin at the grip (the weapon Empty), exported to exports/World01_Gacha_Weapons.fbx (Roblox axes).
Reuses the GoblinThief exporter library (tf_export)."""
import json
import os

import bmesh
import bpy
from mathutils import Matrix, Vector

import tf_export as X

ROOT = r"C:\Users\Théo Soares\Desktop\RBLX\RBLX\GoblinLord\art\weapons\world_1\gacha"
OUTLINE = 0.02
BUDGET = 16000
WEAPONS = [  # (empty name, exported mesh name)
    ("COMMON_SWORD_SUCATEIRO", "W1_Common_LaminaDoSucateiro"),
    ("UNCOMMON_DAGGER_PRESA_DO_COVIL", "W1_Uncommon_PresaDoCovil"),
    ("RARE_SPEAR_VIGIA", "W1_Rare_LancaDoVigia"),
    ("EPIC_DUAL_SWORDS_GEMEAS_SWORD_A", "W1_Epic_GemeasDaPilhagem_A"),
    ("EPIC_DUAL_SWORDS_GEMEAS_SWORD_B", "W1_Epic_GemeasDaPilhagem_B"),
    ("LEGENDARY_GREATSWORD_QUEBRA_PORTOES", "W1_Legendary_QuebraPortoes"),
    ("MYTHIC_SWORD_JURAMENTO_DA_HORDA", "W1_Mythic_JuramentoDaHorda"),
]


def run(weapons=WEAPONS, root=ROOT, tag="W1", fbx="World01_Gacha_Weapons.fbx"):
    """World 2 reuses this with its own weapons/root/tag/fbx (w2_export.py); defaults = World 1."""
    WEAPONS = weapons
    X.TEX = os.path.join(root, "textures")
    X.EXP = os.path.join(root, "exports")
    X.PREFIX = f"{tag}Weapons"
    os.makedirs(X.TEX, exist_ok=True)
    os.makedirs(X.EXP, exist_ok=True)
    sc = bpy.context.scene
    work = bpy.data.collections.get(f"{tag}_Export") or bpy.data.collections.new(f"{tag}_Export")
    if work.name not in sc.collection.children:
        sc.collection.children.link(work)
    for o in list(work.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    for o in bpy.data.objects:
        m = o.modifiers.get("InkPreview")
        if m:
            m.show_viewport = m.show_render = False
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    parts, grips = [], {}
    for wi, (ename, _) in enumerate(WEAPONS):
        e = bpy.data.objects[ename]
        grips[wi] = e.matrix_world.translation.copy()
        for ob in e.children_recursive:
            if ob.type != "MESH" or ob.hide_render:
                continue
            me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg)
            me.transform(ob.matrix_world)
            if not me.polygons:
                continue
            a = me.attributes.new("weapon", "INT", "FACE")
            a.data.foreach_set("value", [wi] * len(me.polygons))
            o = bpy.data.objects.new(f"{tag}_P{len(parts)}", me)
            work.objects.link(o)
            parts.append(o)
    high = X.join(parts, f"{tag}Weapons_All_High")
    low = high.copy()
    low.data = high.data.copy()
    low.name = f"{tag}Weapons_All"
    work.objects.link(low)
    for p in low.data.polygons:
        p.use_smooth = True
    if X.tris(low.data) > BUDGET:
        d = low.modifiers.new("Decimate", "DECIMATE")
        d.ratio = BUDGET / X.tris(low.data)
        X.apply_mod(low, d)
    X.unwrap(low)
    X.bake("All", high, low)
    X.add_outline(low, OUTLINE)
    high.hide_render = True
    high.hide_set(True)
    # split per weapon, origin at the grip
    bm = bmesh.new()
    bm.from_mesh(low.data)
    layer = bm.faces.layers.int.get("weapon")
    uv_src = bm.loops.layers.uv.active
    out, stats = [], {}
    for wi, (_, mname) in enumerate(WEAPONS):
        faces = [f for f in bm.faces if f[layer] == wi]
        sub = bmesh.new()
        uv = sub.loops.layers.uv.new("UVMap")
        vmap = {}
        for f in faces:
            vs = [vmap.setdefault(v, sub.verts.new(v.co)) for v in f.verts]
            nf = sub.faces.new(vs)
            nf.smooth = True
            for ls, ld in zip(f.loops, nf.loops):
                ld[uv].uv = ls[uv_src].uv
        me = bpy.data.meshes.new(mname)
        sub.to_mesh(me)
        sub.free()
        me.materials.append(low.data.materials[0])
        me.transform(Matrix.Translation(-grips[wi]))
        o = bpy.data.objects.new(mname, me)
        work.objects.link(o)
        o.location = grips[wi]
        out.append(o)
        stats[mname] = dict(tris=X.tris(me), size=list(o.dimensions))
    bm.free()
    low.hide_render = True
    low.hide_set(True)
    X.export_fbx(out, os.path.join(X.EXP, fbx))
    with open(os.path.join(X.EXP, "export.json"), "w", encoding="utf-8") as f:
        json.dump(stats, f, indent=1)
    for o in bpy.data.objects:
        m = o.modifiers.get("InkPreview")
        if m:
            m.show_viewport = m.show_render = True
    return stats


if __name__ == "__main__":
    print("EXPORT_OK", run())
