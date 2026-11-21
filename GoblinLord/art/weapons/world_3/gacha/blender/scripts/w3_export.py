"""Export the World 3 gacha weapons with the World 1 exporter (one shared 1024 hand-painted atlas, ink outline, one
mesh per weapon with its origin at the grip) to exports/World03_Gacha_Weapons.fbx (Roblox axes)."""
import w1_export

ROOT = r"C:\Users\Théo Soares\Desktop\RBLX\RBLX\GoblinLord\art\weapons\world_3\gacha"
WEAPONS = [  # (empty name in the .blend, exported mesh name); dual sets: A = right hand, B = left hand
    ("COMMON_SWORD_NICHIRIN_TANJIRO", "W3_Common_NichirinTanjiro"),
    ("UNCOMMON_DAGGER_WHITE_LIGHT_CHAKRA_SABRE", "W3_Uncommon_WhiteLightChakraSabre"),
    ("RARE_SPEAR_GAE_BOLG", "W3_Rare_GaeBolg"),
    ("EPIC_DUAL_SWORDS_ELUCIDATOR", "W3_Epic_Elucidator_A"),
    ("EPIC_DUAL_SWORDS_DARK_REPULSER", "W3_Epic_DarkRepulser_B"),
    ("LEGENDARY_GREATSWORD_DRAGON_SLAYER", "W3_Legendary_DragonSlayer"),
    ("MYTHIC_DUAL_SWORDS_ZANGETSU_LARGE", "W3_Mythic_TrueShikai_Large_A"),
    ("MYTHIC_DUAL_SWORDS_ZANGETSU_SMALL", "W3_Mythic_TrueShikai_Small_B"),
]
BUDGET = 20000   # eight meshes come to ~17.7k triangles before the outline; World 1's 16000 would decimate them all


def run():
    import bpy
    import w3_weapons
    w3_weapons.solo()                       # every weapon must be in the view layer to be evaluated
    for lc in bpy.context.view_layer.layer_collection.children:
        if lc.name == "W3_Export":
            lc.hide_viewport = False        # the exporter unwraps objects in there; edit-mode ops fail on hidden ones
    old = w1_export.BUDGET
    w1_export.BUDGET = BUDGET
    try:
        return w1_export.run(WEAPONS, ROOT, "W3", "World03_Gacha_Weapons.fbx")
    finally:
        w1_export.BUDGET = old
