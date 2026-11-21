"""Builds GoblinLord v3 (Roblox-style blocks) in the open Blender scene.
Run from Blender with SCRIPTS = this folder. Shared tools come from the GoblinThief scripts folder (THIEF)."""
import importlib
import os
import sys

import bpy

HERE = SCRIPTS  # noqa: F821
THIEF = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(HERE))), "world_1", "goblin_thief", "blender",
                     "scripts")
for p in (HERE, THIEF):
    if p in sys.path:
        sys.path.remove(p)
sys.path.insert(0, HERE)
sys.path.insert(0, THIEF)          # the thief folder's cuhkit / tf_* win
for n in ("cuhkit", "tf_common", "tf_mats", "tf_blocky", "tf_roblox", "gl3_model"):
    mod = sys.modules.get(n)
    if mod and not getattr(mod, "__file__", "").startswith((THIEF, HERE)):
        del sys.modules[n]
import cuhkit, tf_common, tf_mats, tf_blocky, tf_roblox, gl3_model  # noqa: E401,E402

for mod in (cuhkit, tf_common, tf_mats, tf_blocky, tf_roblox, gl3_model):
    importlib.reload(mod)


def fresh(name, parent):
    c = bpy.data.collections.get(name)
    if c:
        for o in list(c.all_objects):
            bpy.data.objects.remove(o, do_unlink=True)
    else:
        c = bpy.data.collections.new(name)
    if c.name not in parent.children:
        parent.children.link(c)
    return c


root = bpy.data.collections.get("GoblinLordV3") or bpy.data.collections.new("GoblinLordV3")
if root.name not in bpy.context.scene.collection.children:
    bpy.context.scene.collection.children.link(root)
colls = {"body": fresh("GL3_Body", root), "head": fresh("GL3_Head", root), "weapon": fresh("GL3_Weapon", root)}
gl3_model.build(colls)
print("BUILD_OK", {k: len(v.objects) for k, v in colls.items()})
