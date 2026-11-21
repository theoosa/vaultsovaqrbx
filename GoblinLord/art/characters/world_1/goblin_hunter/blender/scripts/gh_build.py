"""Builds GoblinHunter in the open Blender scene. Run from Blender with SCRIPTS = this folder.
Shared tools (blocks, prisms, painted materials, exporter) come from the GoblinThief scripts folder."""
import importlib
import os
import sys

import bpy

HERE = SCRIPTS  # noqa: F821
THIEF = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(HERE))), "goblin_thief", "blender", "scripts")
for p in (HERE, THIEF):
    if p in sys.path:
        sys.path.remove(p)
sys.path.insert(0, HERE)
sys.path.insert(0, THIEF)
for n in ("cuhkit", "tf_common", "tf_mats", "tf_blocky", "tf_roblox", "gh_model"):
    mod = sys.modules.get(n)
    if mod and not getattr(mod, "__file__", "").startswith((THIEF, HERE)):
        del sys.modules[n]
import cuhkit, tf_common, tf_mats, tf_blocky, tf_roblox, gh_model  # noqa: E401,E402

for mod in (cuhkit, tf_common, tf_mats, tf_blocky, tf_roblox, gh_model):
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


root = bpy.data.collections.get("GoblinHunter") or bpy.data.collections.new("GoblinHunter")
if root.name not in bpy.context.scene.collection.children:
    bpy.context.scene.collection.children.link(root)
colls = {"body": fresh("GH_Body", root), "head": fresh("GH_Head", root)}
gh_model.build(colls)
print("BUILD_OK", {k: len(v.objects) for k, v in colls.items()})
