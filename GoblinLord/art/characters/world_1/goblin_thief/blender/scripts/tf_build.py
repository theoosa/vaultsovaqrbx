"""Builds the GoblinThief in the open Blender scene (run with exec from Blender, SCRIPTS set to this folder).

Collections:  GoblinThief / TF_Body  (skin body + hands + shirt + trousers + belt + pouch + shoes)
                          / TF_Head  (head, ears, eyes, brows, hair)
Each becomes one Roblox MeshPart with its own 1024 hand-painted BaseColor (+ Normal, Roughness).
"""
import importlib
import os
import sys

import bpy

HERE = SCRIPTS  # noqa: F821  (provided by the caller)
if HERE not in sys.path:
    sys.path.insert(0, HERE)
# the GoblinLord scripts folder also has a cuhkit; make sure this folder's copy wins
sys.path.remove(HERE)
sys.path.insert(0, HERE)
for name in ("cuhkit", "tf_common", "tf_mats", "tf_model", "tf_blocky", "tf_roblox"):
    if name in sys.modules:
        mod = sys.modules[name]
        if not getattr(mod, "__file__", "").startswith(HERE):
            del sys.modules[name]
import cuhkit  # noqa: E402
import tf_common  # noqa: E402
import tf_mats  # noqa: E402
import tf_model  # noqa: E402  (v1, organic)
import tf_blocky  # noqa: E402  (v2, rounded blocky)
import tf_roblox  # noqa: E402  (v3, true Roblox-style blocks — current)

for mod in (cuhkit, tf_common, tf_mats, tf_model, tf_blocky, tf_roblox):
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


root = bpy.data.collections.get("GoblinThief")
if root is None:
    root = bpy.data.collections.new("GoblinThief")
    bpy.context.scene.collection.children.link(root)
M = tf_mats.build_all()
colls = {"body": fresh("TF_Body", root), "head": fresh("TF_Head", root)}
{1: tf_model, 2: tf_blocky}.get(globals().get("VERSION"), tf_roblox).build(colls, M)
print("BUILD_OK", {k: len(v.objects) for k, v in colls.items()})
