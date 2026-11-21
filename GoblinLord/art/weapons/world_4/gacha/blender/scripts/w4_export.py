"""Export the World 4 gacha weapons with the World 1 exporter (one shared 1024 hand-painted atlas, 0.02 ink hull, one
mesh per weapon with its origin at the grip) to exports/World04_Gacha_Weapons.fbx (Roblox axes)."""
import bpy

import w1_export

ROOT = r"C:\Users\Théo Soares\Desktop\RBLX\RBLX\GoblinLord\art\weapons\world_4\gacha"
WEAPONS = [  # (empty name in the .blend, exported mesh name); dual set: A = right hand, B = left hand
    ("COMMON_DAGGER_RIMEFANG", "W4_Common_Rimefang"),
    ("UNCOMMON_SWORD_EVERFROST_SABER", "W4_Uncommon_EverfrostSaber"),
    ("RARE_SPEAR_AURORA_PIKE", "W4_Rare_AuroraPike"),
    ("EPIC_DUAL_SWORDS_SOLSTICE_COLD", "W4_Epic_SolsticeTwinblades_A_Cold"),
    ("EPIC_DUAL_SWORDS_SOLSTICE_HEARTH", "W4_Epic_SolsticeTwinblades_B_Hearth"),
    ("LEGENDARY_GREATSWORD_GLACIER_BELL", "W4_Legendary_GlacierBell"),
    ("MYTHIC_SWORD_NORTHSTAR_OATH", "W4_Mythic_NorthstarOath"),
]
BUDGET = 30000   # the snow geometry brings the set to ~27k triangles before the hull; 16000 would decimate it all


def run():
    import w4_weapons
    w4_weapons.solo()
    for lc in bpy.context.view_layer.layer_collection.children:
        if lc.name == "W4_Export":
            lc.hide_viewport = False        # the exporter unwraps objects in there
    old = w1_export.BUDGET
    w1_export.BUDGET = BUDGET
    try:
        return w1_export.run(WEAPONS, ROOT, "W4", "World04_Gacha_Weapons.fbx")
    finally:
        w1_export.BUDGET = old
