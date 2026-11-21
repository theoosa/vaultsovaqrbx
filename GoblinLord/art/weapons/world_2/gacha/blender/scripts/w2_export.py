"""Export the World 2 gacha weapons with the World 1 exporter (one shared 1024 hand-painted atlas, ink outline, one
mesh per weapon with its origin at the grip) to exports/World02_Gacha_Weapons.fbx (Roblox axes)."""
import w1_export

ROOT = r"C:\Users\Théo Soares\Desktop\RBLX\RBLX\GoblinLord\art\weapons\world_2\gacha"
WEAPONS = [  # (empty name in the .blend, exported mesh name)
    ("COMMON_SPEAR_LANCA_DO_PATRULHEIRO", "W2_Common_LancaDoPatrulheiro"),
    ("UNCOMMON_SWORD_ESPADA_DO_JURAMENTO", "W2_Uncommon_EspadaDoJuramento"),
    ("RARE_DAGGER_PRESA_DE_DRACOVORNIO", "W2_Rare_PresaDeDracovornio"),
    ("EPIC_GREATSWORD_QUEBRA_ESCAMAS", "W2_Epic_QuebraEscamas"),
    ("LEGENDARY_DUAL_SWORDS_GEMEAS_SWORD_A", "W2_Legendary_GemeasDaAuroraArcana_A"),
    ("LEGENDARY_DUAL_SWORDS_GEMEAS_SWORD_B", "W2_Legendary_GemeasDaAuroraArcana_B"),
    ("MYTHIC_SPEAR_LANCA_DO_DRAGAO_CELESTE", "W2_Mythic_LancaDoDragaoCeleste"),
]


def run():
    return w1_export.run(WEAPONS, ROOT, "W2", "World02_Gacha_Weapons.fbx")
