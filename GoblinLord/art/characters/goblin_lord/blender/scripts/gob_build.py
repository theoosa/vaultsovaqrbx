"""Builds the whole GoblinLord in the open Blender scene. Run from Blender:

    exec(open(r"<this file>", encoding="utf-8").read())

Collections (one per Roblox MeshPart group, each baked to its own 1024 maps):
    GL_Body   skin: torso, limbs, hands, feet
    GL_Head   head, ears, eyes, tusks, teeth, beard, hair
    GL_Armor  crown, pauldrons, skull, chest plate, bracers, harness, belt, pouches, tusk charms
    GL_Cloth  fur mantle, cape, crimson waist wrap and loincloth
    GL_Weapon the cleaver (separate asset)
"""
import importlib
import os
import sys

import bpy

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else SCRIPTS  # noqa: F821
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import cuhkit as k  # noqa: E402
import gob_mats  # noqa: E402
import gob_body  # noqa: E402

for mod in (k, gob_mats, gob_body):
    importlib.reload(mod)

STAGES = globals().get("STAGES", ("body", "head", "armor", "cloth", "weapon"))


def fresh_collection(name):
    c = bpy.data.collections.get(name)
    if c:
        for o in list(c.all_objects):
            bpy.data.objects.remove(o, do_unlink=True)
    else:
        c = bpy.data.collections.new(name)
    root = bpy.data.collections.get("GoblinLord")
    if root is None:
        root = bpy.data.collections.new("GoblinLord")
        bpy.context.scene.collection.children.link(root)
    if c.name not in root.children:
        root.children.link(c)
    return c


M = gob_mats.build_all()
if "body" in STAGES:
    gob_body.build(fresh_collection("GL_Body"), M)
if "head" in STAGES:
    import gob_head
    importlib.reload(gob_head)
    gob_head.build(fresh_collection("GL_Head"), M)
if "armor" in STAGES:
    import gob_armor
    importlib.reload(gob_armor)
    gob_armor.build(fresh_collection("GL_Armor"), M)
if "cloth" in STAGES:
    import gob_cloth
    importlib.reload(gob_cloth)
    gob_cloth.build(fresh_collection("GL_Cloth"), M)
if "weapon" in STAGES:
    import gob_weapon
    importlib.reload(gob_weapon)
    gob_weapon.build(fresh_collection("GL_Weapon"), M)
print("BUILD_OK", STAGES)
