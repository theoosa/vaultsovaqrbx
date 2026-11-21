"""SOVAQ STUDIOS — World 1 gacha weapons (Reino Goblin). Same language as the approved characters:
ROBLOXIAN BLOCKY + STYLIZED + HAND-PAINTED + CARTOONISH (softened prisms/blocks, painted shading, ink outline).

Conventions: units are studs (player ≈ 5.46 tall), blade/shaft along +Z, flat face toward -Y (camera),
each weapon is an Empty at the GRIP point (origin = where the hand holds it) parenting its pieces, inside its own
collection under WORLD_01_GACHA_WEAPONS. Concept: reference/World01_Gacha_Weapons_Concept.png.
"""
import math

import bpy
from mathutils import Vector

import tf_mats
from tf_roblox import blk, prism

ROOT = "WORLD_01_GACHA_WEAPONS"


# ------------------------------------------------------------------ materials (painted, one palette per weapon)

def materials():
    tf_mats.HEIGHT = 5.5
    T = tf_mats.T
    M = {}

    def p(key, base, shadow, light, line=0.7, edge=0.35, rough=0.6, ink="#1c140e"):
        t = T(f"W1_{key}")
        c = t.painted(base, shadow, light, ink=ink, line=line, edge=edge, strokes=0.02)
        M[key] = t.out(c, rough, base)
    # 01 Sucateiro: oxidised green / turquoise / copper / rust / scrap steel / petrol grip / ochre wraps
    p("oxid", "#25b59a", "#0e4d43", "#8ff5dc", edge=0.45)
    p("copper", "#e27a2c", "#6a2c0a", "#ffbe7a", edge=0.5)
    p("rust", "#ff6e1a", "#8a2a06", "#ffc07a", edge=0.45)
    p("scrap", "#8f9ca3", "#3e464b", "#e3eaee", edge=0.55)
    p("petrol", "#1f4c55", "#0b2226", "#4f8a94", rough=0.8)
    p("ochre", "#c9962f", "#6a4610", "#f2cf6e", rough=0.8)
    # 02 Presa do Covil: wine / dark red / ivory / yellow-green / dark green grip
    p("wine", "#8e1430", "#33040f", "#e0506c", edge=0.4)
    p("ivory", "#ebdcb4", "#8f7c55", "#fffaf0", edge=0.45)
    p("ygreen", "#d8ff1e", "#6a9a00", "#faffb0", line=0.3, edge=0.2, rough=0.3)
    p("dgreen", "#2d4a2a", "#101d0f", "#5d8a52", rough=0.8)
    # 03 Lança do Vigia: painted dark-green wood / ivory metal / amber / banner cream + green eye
    p("sgreen", "#2a7044", "#0c2a16", "#6cc48a", rough=0.8)
    p("ivorym", "#e4d8b8", "#8a7b58", "#ffffff", edge=0.55, rough=0.45)
    p("amber", "#ffac12", "#8a4a00", "#ffe08a", edge=0.4, rough=0.35)
    p("cloth", "#e8dcc0", "#9a8a6a", "#fffaf0", line=0.6, rough=0.9)
    p("eyeg", "#2f6e4c", "#123222", "#5aa678", line=0.3, rough=0.9)
    # 04 Gêmeas da Pilhagem: dark blue + turquoise marks (A) / copper + red-orange (B) / shared teal wrap
    p("navy", "#2452b0", "#0a1a44", "#7eaaff", edge=0.55, rough=0.45)
    p("turq", "#1ff5ea", "#00948c", "#c8fffb", line=0.3, edge=0.2, rough=0.4)
    p("redor", "#ff4a1e", "#7a1404", "#ffa080", edge=0.4)
    p("wrap", "#2a6b6a", "#0e2a2a", "#6ab8b4", rough=0.8)
    # 05 Quebra-Portões: charcoal / deep purple / aged gold / warm orange
    p("charcoal", "#3c3d45", "#15161b", "#8a8c99", edge=0.5, rough=0.5)
    p("purple", "#7428c0", "#280a4a", "#b880ff", rough=0.6)
    p("agold", "#eab02a", "#6a4400", "#fff0a0", edge=0.6, rough=0.4)
    p("horange", "#ff7a0a", "#b03a00", "#ffe08a", line=0.2, edge=0.2, rough=0.3)
    # 06 Juramento da Horda: light silver/ivory blade / aged gold / deep violet / intense emerald
    p("silver", "#dcdcd2", "#7f8078", "#ffffff", edge=0.6, rough=0.35)
    p("violet", "#4a2470", "#1a0830", "#8a5ab8", rough=0.75)
    p("emerald", "#08e872", "#005a2a", "#b8ffd8", line=0.2, edge=0.3, rough=0.15)
    p("edge", "#f5f7f2", "#8c949b", "#ffffff", line=0.3, edge=0.8, rough=0.2)
    p("hole", "#140d0a", "#000000", "#2a1c14", line=0.0, edge=0.0, rough=0.9)
    return M


# ------------------------------------------------------------------ helpers

def coll(name, parent):
    c = bpy.data.collections.get(name)
    if c:
        for o in list(c.all_objects):
            bpy.data.objects.remove(o, do_unlink=True)
    else:
        c = bpy.data.collections.new(name)
    if c.name not in parent.children:
        parent.children.link(c)
    return c


def mirror(half):
    """Right half (x >= 0) from top to bottom -> full symmetric outline."""
    return half + [(-x, z) for x, z in reversed(half) if x != 0]


def rivets(c, name, pts, y, mat, s=0.07):
    return [blk(f"{name}{i}", c, (x, y, z), (s, 0.05, s), mat, 0.02) for i, (x, z) in enumerate(pts)]


def finish(c, name, parts, at):
    """Empty at the grip; parts were built with the grip at the origin."""
    e = bpy.data.objects.new(name, None)
    e.empty_display_type = "ARROWS"
    e.empty_display_size = 0.4
    c.objects.link(e)
    for p in parts:
        p.parent = e
    e.location = at
    return e


# ------------------------------------------------------------------ 01 Lâmina do Sucateiro (common sword)

def sucateiro(c, M):
    P = [
        # patched blade: oxidised base, asymmetric, angular notch near the tip
        prism("Sucateiro_Blade", c, [(-0.27, 0.05), (0.31, 0.05), (0.36, 0.9), (0.41, 1.7), (0.43, 2.28), (0.25, 2.42),
                                     (0.35, 2.56), (0.02, 2.88), (-0.31, 2.62), (-0.33, 1.6), (-0.29, 0.8)],
              0.0, 0.17, M["oxid"], 0.035),
        # salvaged plates riveted on: copper, scrap steel, rust
        prism("Sucateiro_PatchCopper", c, [(-0.2, 0.28), (0.27, 0.24), (0.31, 0.86), (-0.17, 0.82)], -0.02, 0.17,
              M["copper"], 0.025),
        prism("Sucateiro_PatchSteel", c, [(-0.32, 1.04), (0.1, 1.0), (0.13, 1.52), (-0.33, 1.58)], -0.03, 0.17,
              M["scrap"], 0.025),
        prism("Sucateiro_PatchRust", c, [(0.02, 1.72), (0.42, 1.76), (0.43, 2.2), (0.06, 2.16)], -0.02, 0.17,
              M["rust"], 0.025),
        # mismatched guard: teal angled plate + copper bent block + scrap bolt
        prism("Sucateiro_GuardTeal", c, [(-0.56, 0.12), (-0.02, 0.0), (0.0, 0.16), (-0.46, 0.3)], 0.0, 0.26,
              M["oxid"], 0.03),
        blk("Sucateiro_GuardCopper", c, (0.3, 0, 0.06), (0.46, 0.28, 0.18), M["copper"], 0.05, rot=(0, -14, 0)),
        blk("Sucateiro_GuardBolt", c, (0.02, -0.16, 0.08), (0.1, 0.08, 0.1), M["scrap"], 0.025),
        # petrol grip with ochre wraps, diamond pommel
        blk("Sucateiro_Grip", c, (0, 0, -0.42), (0.17, 0.17, 0.8), M["petrol"], 0.05),
        prism("Sucateiro_Pommel", c, [(0, -0.82), (0.16, -0.96), (0, -1.1), (-0.16, -0.96)], 0.0, 0.18,
              M["oxid"], 0.03),
    ]
    for i, z in enumerate((-0.18, -0.42, -0.66)):
        P.append(blk(f"Sucateiro_Wrap{i}", c, (0, 0, z), (0.2, 0.2, 0.07), M["ochre"], 0.02, rot=(0, 8 - 8 * i, 0)))
    P += rivets(c, "Sucateiro_Rivet", [(-0.13, 0.33), (0.22, 0.32), (-0.25, 1.1), (0.04, 1.47), (0.36, 1.82),
                                       (0.1, 2.1)], -0.12, M["scrap"])
    return P


# ------------------------------------------------------------------ 02 Presa do Covil (uncommon dagger)

def presa(c, M):
    P = [
        prism("Presa_Blade", c, [(-0.14, 0.28), (0.16, 0.28), (0.3, 0.62), (0.34, 1.0), (0.26, 1.38), (0.1, 1.68),
                                 (-0.07, 1.92), (-0.06, 1.6), (-0.05, 1.32), (-0.19, 1.13), (-0.38, 1.24),
                                 (-0.22, 0.98), (-0.16, 0.7)], 0.0, 0.15, M["wine"], 0.03),
        # ivory fang edge along the convex cutting side
        prism("Presa_Edge", c, [(0.17, 0.33), (0.27, 0.62), (0.31, 1.0), (0.23, 1.37), (0.08, 1.67), (-0.05, 1.88),
                                (0.0, 1.62), (0.15, 1.33), (0.22, 0.98), (0.19, 0.63), (0.1, 0.38)], -0.01, 0.17,
              M["ivory"], 0.02),
        # jaw guard: wine skull-jaw block, two big ivory fangs, yellow-green eyes
        blk("Presa_Jaw", c, (0, 0, 0.16), (0.6, 0.24, 0.26), M["wine"], 0.07),
        prism("Presa_FangUp", c, [(0.2, 0.22), (0.34, 0.2), (0.5, 0.62), (0.36, 0.36)], 0.0, 0.16, M["ivory"], 0.02),
        prism("Presa_FangDown", c, [(-0.2, 0.08), (-0.34, 0.12), (-0.5, -0.32), (-0.34, -0.06)], 0.0, 0.16,
              M["ivory"], 0.02),
        blk("Presa_EyeL", c, (0.12, -0.13, 0.2), (0.1, 0.03, 0.07), M["ygreen"], 0.015, rot=(0, -18, 0)),
        blk("Presa_EyeR", c, (-0.12, -0.13, 0.2), (0.1, 0.03, 0.07), M["ygreen"], 0.015, rot=(0, 18, 0)),
        # dark green wrapped grip, ivory claw pommel curling back
        blk("Presa_Grip", c, (0, 0, -0.3), (0.16, 0.16, 0.56), M["dgreen"], 0.05),
        prism("Presa_Claw", c, [(-0.1, -0.56), (0.1, -0.56), (0.14, -0.72), (0.02, -0.9), (-0.22, -0.98),
                                (-0.06, -0.82), (-0.08, -0.68)], 0.0, 0.16, M["ivory"], 0.02),
    ]
    for i, z in enumerate((-0.12, -0.3, -0.46)):
        P.append(blk(f"Presa_Wrap{i}", c, (0, 0, z), (0.19, 0.19, 0.06), M["wine"], 0.02, rot=(0, 12, 0)))
    return P


# ------------------------------------------------------------------ 03 Lança do Vigia (rare spear)

def vigia(c, M):
    head = mirror([(0, 4.82), (0.24, 4.36), (0.37, 4.0), (0.2, 4.03), (0.31, 3.74), (0.09, 3.87), (0.08, 3.7)])
    P = [
        blk("Vigia_Shaft", c, (0, 0, 0.7), (0.15, 0.15, 6.0), M["sgreen"], 0.05),
        prism("Vigia_Head", c, head, 0.0, 0.16, M["ivorym"], 0.03),
        prism("Vigia_HeadGem", c, [(0, 4.32), (0.09, 4.17), (0, 4.02), (-0.09, 4.17)], -0.09, 0.05, M["amber"], 0.015),
        blk("Vigia_Socket", c, (0, 0, 3.6), (0.24, 0.24, 0.2), M["amber"], 0.05),
        blk("Vigia_Bind0", c, (0, 0, 3.38), (0.2, 0.2, 0.07), M["amber"], 0.02),
        blk("Vigia_Bind1", c, (0, 0, 0.35), (0.2, 0.2, 0.07), M["amber"], 0.02),
        blk("Vigia_Bind2", c, (0, 0, -0.35), (0.2, 0.2, 0.07), M["amber"], 0.02),
        prism("Vigia_Butt", c, [(0.09, -2.28), (-0.09, -2.28), (0, -2.62)], 0.0, 0.14, M["ivorym"], 0.02),
        # SIGNATURE: split banner (two strips) with a goblin eye painted across both
        blk("Vigia_BannerBar", c, (0.36, 0, 3.47), (0.62, 0.08, 0.06), M["amber"], 0.02),
        prism("Vigia_BannerA", c, [(0.1, 3.44), (0.34, 3.44), (0.34, 2.46), (0.22, 2.6), (0.1, 2.42)], 0.0, 0.035,
              M["cloth"], 0.008),
        prism("Vigia_BannerB", c, [(0.38, 3.44), (0.64, 3.44), (0.64, 2.62), (0.51, 2.74), (0.38, 2.56)], 0.0, 0.035,
              M["cloth"], 0.008),
        blk("Vigia_BannerTrim", c, (0.37, 0, 3.39), (0.56, 0.045, 0.06), M["eyeg"], 0.01),
    ]
    # the eye: an almond shape spanning the split, pupil on top
    eye = [(0.2, 3.02), (0.3, 3.12), (0.37, 3.15), (0.44, 3.12), (0.54, 3.02), (0.44, 2.92), (0.37, 2.89), (0.3, 2.92)]
    P.append(prism("Vigia_EyeA", c, [p for p in eye if p[0] <= 0.34] + [(0.34, 2.9), (0.34, 3.14)], -0.022, 0.012,
                   M["eyeg"], 0.003))
    P.append(prism("Vigia_EyeB", c, [(0.38, 3.15), (0.44, 3.12), (0.54, 3.02), (0.44, 2.92), (0.38, 2.89)], -0.022,
                   0.012, M["eyeg"], 0.003))
    P.append(blk("Vigia_EyePupil", c, (0.355, -0.03, 3.02), (0.1, 0.012, 0.12), M["hole"], 0.01))
    return P


# ------------------------------------------------------------------ 04 Gêmeas da Pilhagem (epic dual swords)

def gemeas_a(c, M):
    """Crescent sabre: dark blue metal, turquoise marks, LEFT half of the shared goblin sigil."""
    blade = [(-0.13, 0.12), (0.17, 0.12), (0.3, 0.6), (0.44, 1.2), (0.46, 1.8), (0.34, 2.4), (0.06, 2.95),
             (-0.24, 3.18), (-0.06, 2.7), (0.06, 2.2), (0.1, 1.7), (0.06, 1.2), (-0.06, 0.7)]
    P = [
        prism("GemeasA_Blade", c, blade, 0.0, 0.14, M["navy"], 0.03),
        prism("GemeasA_Mark1", c, [(0.14, 0.9), (0.3, 1.0), (0.32, 1.16), (0.18, 1.06)], -0.075, 0.012, M["turq"], 0.004),
        prism("GemeasA_Mark2", c, [(0.2, 1.5), (0.38, 1.62), (0.36, 1.78), (0.22, 1.66)], -0.075, 0.012, M["turq"], 0.004),
        prism("GemeasA_Mark3", c, [(0.12, 2.1), (0.3, 2.22), (0.24, 2.36), (0.1, 2.24)], -0.075, 0.012, M["turq"], 0.004),
        # sigil: left half of a diamond with a fang notch
        prism("GemeasA_Sigil", c, [(0.17, 0.78), (0.17, 0.3), (-0.06, 0.54), (0.06, 0.54), (0.06, 0.62)], -0.075, 0.014,
              M["turq"], 0.004),
        blk("GemeasA_Guard", c, (0, 0, 0.06), (0.5, 0.24, 0.14), M["copper"], 0.06, rot=(0, 8, 0)),
        blk("GemeasA_Grip", c, (0, 0, -0.36), (0.16, 0.16, 0.7), M["wrap"], 0.05),
        prism("GemeasA_Pommel", c, [(-0.08, -0.7), (0.08, -0.7), (0.06, -0.86), (-0.12, -1.02), (-0.26, -0.9),
                                    (-0.12, -0.92), (-0.06, -0.8)], 0.0, 0.15, M["navy"], 0.02),
    ]
    for i, z in enumerate((-0.14, -0.36, -0.58)):
        P.append(blk(f"GemeasA_Wrap{i}", c, (0, 0, z), (0.19, 0.19, 0.06), M["copper"], 0.02))
    return P


def gemeas_b(c, M):
    """Short cleaver: scrap steel blade with copper + red-orange, RIGHT half of the sigil."""
    blade = [(-0.16, 0.12), (0.2, 0.12), (0.28, 1.1), (0.42, 2.05), (-0.1, 2.32), (-0.26, 2.0), (-0.24, 1.2)]
    P = [
        prism("GemeasB_Blade", c, blade, 0.0, 0.16, M["scrap"], 0.03),
        prism("GemeasB_Spine", c, [(-0.26, 1.1), (-0.14, 1.1), (-0.12, 2.02), (-0.27, 2.0)], -0.01, 0.17,
              M["redor"], 0.02),
        blk("GemeasB_Hole", c, (0.14, -0.08, 1.82), (0.13, 0.02, 0.13), M["hole"], 0.03, rot=(0, 45, 0)),
        prism("GemeasB_Sigil", c, [(-0.04, 0.78), (0.19, 0.54), (-0.04, 0.3), (-0.04, 0.46), (0.07, 0.46)], -0.085,
              0.014, M["redor"], 0.004),
        prism("GemeasB_Guard", c, [(-0.34, 0.16), (0.34, 0.16), (0.24, -0.02), (0.0, 0.06), (-0.24, -0.02)], 0.0,
              0.24, M["copper"], 0.03),
        blk("GemeasB_Grip", c, (0, 0, -0.32), (0.16, 0.16, 0.62), M["wrap"], 0.05),
        prism("GemeasB_Pommel", c, [(0, -0.62), (0.14, -0.74), (0, -0.88), (-0.14, -0.74)], 0.0, 0.17, M["copper"], 0.02),
    ]
    for i, z in enumerate((-0.12, -0.32, -0.52)):
        P.append(blk(f"GemeasB_Wrap{i}", c, (0, 0, z), (0.19, 0.19, 0.06), M["redor"], 0.02))
    return P


# ------------------------------------------------------------------ 05 Quebra-Portões (legendary greatsword)

def quebra(c, M):
    blade = prism("Quebra_Blade", c, [(-0.56, 0.3), (0.56, 0.3), (0.6, 3.6), (0.56, 4.7), (0.2, 5.1), (-0.56, 4.9),
                                      (-0.6, 3.6)], 0.0, 0.24, M["charcoal"], 0.05)
    cutter = blk("Quebra_HoleCutter", c, (0.2, 0, 4.18), (0.3, 1.0, 0.56), M["hole"], 0.001, rot=(0, -12, 0))
    for mod in list(cutter.modifiers):          # a bevelled cutter breaks the boolean
        cutter.modifiers.remove(mod)
    cutter.hide_render = True
    cutter.hide_set(True)
    cutter.display_type = "WIRE"
    b = blade.modifiers.new("GateHole", "BOOLEAN")
    b.operation = "DIFFERENCE"
    b.object = cutter
    b.solver = "EXACT"
    blade.modifiers.move(len(blade.modifiers) - 1, 0)
    P = [
        blade, cutter,
        prism("Quebra_Fuller", c, [(-0.16, 0.6), (0.16, 0.6), (0.14, 3.4), (0.0, 3.62), (-0.14, 3.4)], -0.07, 0.12,
              M["purple"], 0.02),
        prism("Quebra_EdgeL", c, [(-0.6, 0.6), (-0.46, 0.6), (-0.48, 3.5), (-0.62, 3.55)], -0.04, 0.2, M["charcoal"], 0.02),
        # gate-jaw guard: aged gold with portcullis teeth top and bottom, warm orange core
        prism("Quebra_GuardTop", c, [(-0.86, 0.52), (-0.66, 0.66), (-0.5, 0.48), (-0.32, 0.64), (-0.16, 0.46), (0.0, 0.62),
                                     (0.16, 0.46), (0.32, 0.64), (0.5, 0.48), (0.66, 0.66), (0.86, 0.52), (0.82, 0.2),
                                     (-0.82, 0.2)], 0.0, 0.36, M["agold"], 0.04),
        prism("Quebra_GuardJaw", c, [(-0.82, 0.22), (0.82, 0.22), (0.7, -0.06), (0.5, 0.06), (0.34, -0.12), (0.16, 0.02),
                                     (0.0, -0.16), (-0.16, 0.02), (-0.34, -0.12), (-0.5, 0.06), (-0.7, -0.06)], 0.0, 0.3,
              M["purple"], 0.04),
        prism("Quebra_Core", c, [(0, 0.5), (0.13, 0.32), (0, 0.14), (-0.13, 0.32)], -0.2, 0.06, M["horange"], 0.02),
        blk("Quebra_Grip", c, (0, 0, -0.68), (0.2, 0.2, 1.28), M["purple"], 0.06),
        blk("Quebra_Pommel", c, (0, 0, -1.42), (0.36, 0.3, 0.26), M["agold"], 0.07),
        prism("Quebra_PommelGem", c, [(0, -1.32), (0.07, -1.42), (0, -1.52), (-0.07, -1.42)], -0.16, 0.04,
              M["horange"], 0.01),
    ]
    for i, z in enumerate((-0.22, -0.68, -1.14)):
        P.append(blk(f"Quebra_Band{i}", c, (0, 0, z), (0.24, 0.24, 0.08), M["agold"], 0.02))
    return P


# ------------------------------------------------------------------ 06 Juramento da Horda (mythic sword)

def juramento(c, M):
    P = [
        prism("Juramento_Blade", c, [(-0.25, 0.32), (0.25, 0.32), (0.29, 2.1), (0.23, 3.1), (0.0, 3.62), (-0.23, 3.1),
                                     (-0.29, 2.1)], 0.0, 0.15, M["silver"], 0.03),
        # strong central ridge
        prism("Juramento_Ridge", c, [(-0.05, 0.38), (0.05, 0.38), (0.05, 2.96), (0.0, 3.4), (-0.05, 2.96)], -0.07, 0.05,
              M["ivory"], 0.012),
        # asymmetric royal guard: long curled left arm, short angular right arm, three gold prongs around the emerald
        prism("Juramento_GuardL", c, [(-0.12, 0.34), (-0.12, 0.08), (-0.5, 0.04), (-0.74, 0.2), (-0.7, 0.44),
                                      (-0.56, 0.3), (-0.42, 0.38)], 0.0, 0.24, M["agold"], 0.03),
        prism("Juramento_GuardR", c, [(0.12, 0.34), (0.12, 0.08), (0.42, 0.02), (0.56, 0.2), (0.38, 0.3)], 0.0, 0.24,
              M["agold"], 0.03),
        prism("Juramento_ProngTop", c, [(-0.08, 0.42), (0.08, 0.42), (0.05, 0.6), (0.0, 0.66), (-0.05, 0.6)], -0.09,
              0.1, M["agold"], 0.015),
        prism("Juramento_ProngL", c, [(-0.2, 0.3), (-0.12, 0.18), (-0.24, 0.06), (-0.32, 0.18)], -0.09, 0.1, M["agold"], 0.015),
        prism("Juramento_ProngR", c, [(0.2, 0.3), (0.12, 0.18), (0.24, 0.06), (0.32, 0.18)], -0.09, 0.1, M["agold"], 0.015),
        prism("Juramento_Emerald", c, [(0, 0.4), (0.11, 0.33), (0.13, 0.18), (0.08, 0.06), (0, 0.02), (-0.08, 0.06),
                                       (-0.13, 0.18), (-0.11, 0.33)], -0.12, 0.12, M["emerald"], 0.025),
        blk("Juramento_Grip", c, (0, 0, -0.38), (0.17, 0.17, 0.72), M["violet"], 0.05),
        prism("Juramento_Pommel", c, [(-0.15, -0.74), (0.15, -0.74), (0.2, -0.86), (0.1, -0.92), (0.0, -1.06),
                                      (-0.1, -0.92), (-0.2, -0.86)], 0.0, 0.2, M["agold"], 0.03),
        prism("Juramento_PommelGem", c, [(0, -0.82), (0.05, -0.88), (0, -0.94), (-0.05, -0.88)], -0.11, 0.03,
              M["emerald"], 0.01),
    ]
    for i, z in enumerate((-0.12, -0.38, -0.64)):
        P.append(blk(f"Juramento_Ring{i}", c, (0, 0, z), (0.2, 0.2, 0.06), M["agold"], 0.02))
    return P


# ------------------------------------------------------------------ extra detail + auras (v2, after review)

def glow(key, color, strength=3.0, alpha=0.75):
    """Stylized emissive aura material: solid painted colour that glows, slightly see-through."""
    name = f"W1_Aura_{key}"
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    o = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(b.outputs[0], o.inputs["Surface"])
    c = tf_mats.lin(color)
    b.inputs["Base Color"].default_value = c
    b.inputs["Emission Color"].default_value = c
    b.inputs["Emission Strength"].default_value = strength
    b.inputs["Alpha"].default_value = alpha
    b.inputs["Roughness"].default_value = 0.8
    m.diffuse_color = c
    try:
        m.surface_render_method = "BLENDED"
    except AttributeError:
        pass
    return m


def flame(name, c, base_x, base_z, h, w, lean, y, mat):
    """One blocky flame tongue: a pointed, slightly leaning prism."""
    pts = [(base_x - w / 2, base_z), (base_x + w / 2, base_z), (base_x + w * 0.42 + lean * 0.5, base_z + h * 0.55),
           (base_x + lean, base_z + h), (base_x - w * 0.32 + lean * 0.4, base_z + h * 0.5)]
    return prism(name, c, pts, y, 0.05, mat, 0.012)


def sucateiro_extra(c, M):
    P = [prism(f"Sucateiro_Scratch{i}", c, [(x0, z0), (x0 + 0.03, z0), (x0 + 0.13, z0 + 0.3), (x0 + 0.1, z0 + 0.3)], -0.09,
               0.01, M["hole"], 0.002) for i, (x0, z0) in enumerate(((0.12, 1.9), (-0.22, 0.55), (0.18, 0.95)))]
    P.append(blk("Sucateiro_Nail", c, (-0.38, -0.02, 1.35), (0.16, 0.06, 0.05), M["scrap"], 0.015, rot=(0, 25, 0)))
    P.append(blk("Sucateiro_Rope", c, (0, 0, 0.22), (0.26, 0.24, 0.08), M["ochre"], 0.025, rot=(0, -10, 0)))
    return P


def presa_extra(c, M):
    # serrated teeth along the hooked spine + a trophy tooth on a cord
    P = [prism(f"Presa_Serr{i}", c, [(x, z), (x - 0.08, z + 0.04), (x - 0.02, z + 0.1)], 0.0, 0.1, M["ivory"], 0.01)
         for i, (x, z) in enumerate(((-0.16, 0.52), (-0.18, 0.72), (-0.2, 0.9)))]
    P.append(blk("Presa_Cord", c, (0.12, -0.1, -0.18), (0.03, 0.03, 0.3), M["dgreen"], 0.008, rot=(0, -20, 0)))
    P.append(prism("Presa_TrophyTooth", c, [(0.16, -0.32), (0.26, -0.32), (0.2, -0.54)], -0.1, 0.06, M["ivory"], 0.01))
    return P


def vigia_extra(c, M):
    # amber tassel under the head + a second banner trim stripe
    return [blk("Vigia_Tassel", c, (-0.14, 0, 3.4), (0.06, 0.06, 0.34), M["amber"], 0.015, rot=(0, 10, 0)),
            blk("Vigia_TasselKnot", c, (-0.1, 0, 3.56), (0.12, 0.12, 0.08), M["amber"], 0.02),
            blk("Vigia_BannerTrimLow", c, (0.37, 0, 2.86), (0.56, 0.045, 0.04), M["eyeg"], 0.01)]


def gemeas_a_extra(c, M):
    return [prism("GemeasA_SpineInlay", c, [(-0.04, 0.8), (0.0, 0.8), (0.12, 1.9), (0.0, 2.6), (-0.06, 2.55), (0.06, 1.9)],
                  -0.075, 0.012, M["turq"], 0.004)]


def gemeas_b_extra(c, M):
    return [prism(f"GemeasB_Notch{i}", c, [(0.29 + 0.012 * i * 4, z), (0.38, z + 0.06), (0.3, z + 0.12)], 0.0, 0.17,
                  M["redor"], 0.01) for i, z in enumerate((1.25, 1.55))]


def quebra_extra(c, M):
    aura = glow("Legendary", "#ff5a08", 1.4)
    aura2 = glow("LegendaryCore", "#a63cff", 1.2, 0.7)
    P = []
    # glowing cracks in the charcoal blade
    for i, pts in enumerate(([(-0.36, 1.2), (-0.3, 1.2), (-0.18, 1.7), (-0.26, 2.1), (-0.32, 2.1), (-0.24, 1.72)],
                             [(0.3, 2.4), (0.36, 2.4), (0.42, 2.9), (0.3, 3.3), (0.25, 3.28), (0.35, 2.9)])):
        P.append(prism(f"Quebra_Crack{i}", c, pts, -0.125, 0.012, M["horange"], 0.003))
    for i, (x, z) in enumerate(((-0.42, 0.9), (0.42, 0.9), (-0.44, 2.6), (0.44, 2.6), (-0.42, 4.2))):
        P.append(blk(f"Quebra_Stud{i}", c, (x, -0.13, z), (0.1, 0.05, 0.1), M["agold"], 0.02))
    if not AURA:
        return P
    # AURA: blocky flame tongues licking up both edges of the blade (orange outside, purple inner layer)
    rnd = [0.15, -0.1, 0.2, -0.15, 0.1, -0.05, 0.18]
    for i in range(7):
        z = 0.7 + i * 0.62
        P.append(flame(f"Quebra_AuraL{i}", c, -0.66, z, 0.62 + 0.1 * (i % 2), 0.26, -0.12 + rnd[i] * 0.4, 0.06, aura))
        P.append(flame(f"Quebra_AuraR{i}", c, 0.66, z + 0.25, 0.58 + 0.1 * ((i + 1) % 2), 0.24, 0.12 + rnd[i] * 0.4, 0.06, aura))
    for i in range(4):
        z = 1.2 + i * 1.0
        P.append(flame(f"Quebra_AuraInL{i}", c, -0.62, z, 0.42, 0.16, -0.06, 0.08, aura2))
        P.append(flame(f"Quebra_AuraInR{i}", c, 0.62, z + 0.4, 0.42, 0.16, 0.06, 0.08, aura2))
    P.append(flame("Quebra_AuraTip", c, 0.15, 5.0, 0.7, 0.4, 0.05, 0.06, aura))
    return P


def juramento_extra(c, M):
    aura = glow("Mythic", "#14e05c", 1.3, 0.72)
    aura_gold = glow("MythicGold", "#ffc93a", 1.2, 0.8)
    P = []
    # gold filigree at the blade base + tiny emeralds on the guard tips
    P.append(prism("Juramento_Filigree", c, [(-0.2, 0.36), (0.2, 0.36), (0.12, 0.62), (0.0, 0.78), (-0.12, 0.62)], -0.08,
                   0.03, M["agold"], 0.008))
    P.append(prism("Juramento_GemL", c, [(-0.7, 0.36), (-0.64, 0.3), (-0.7, 0.24), (-0.76, 0.3)], -0.13, 0.04,
                   M["emerald"], 0.008))
    P.append(prism("Juramento_GemR", c, [(0.5, 0.22), (0.55, 0.17), (0.5, 0.12), (0.45, 0.17)], -0.13, 0.04,
                   M["emerald"], 0.008))
    if not AURA:
        return P
    # AURA: emerald wisps rising along the blade + floating rune shards orbiting it
    for i in range(6):
        z = 0.6 + i * 0.5
        side = -1 if i % 2 else 1
        P.append(flame(f"Juramento_Wisp{i}", c, side * (0.36 - 0.03 * i), z, 0.55, 0.16, side * 0.1, 0.05, aura))
    P.append(flame("Juramento_WispTip", c, 0.0, 3.5, 0.6, 0.26, 0.0, 0.05, aura))
    for i, (x, z, s) in enumerate(((-0.55, 1.4, 0.09), (0.58, 2.1, 0.08), (-0.5, 2.8, 0.07), (0.5, 3.3, 0.06),
                                   (0.0, 4.05, 0.07))):
        P.append(prism(f"Juramento_Shard{i}", c, [(x, z + s * 1.6), (x + s, z), (x, z - s * 1.6), (x - s, z)], -0.05,
                       0.05, aura_gold if i % 2 else aura, 0.01))
    return P


AURA = False      # v3: the solid flame auras are off; the real aura is done in Roblox (glow shell + particles)
EDGE_MAT = {}


def sharpen(obj, edge=0.09, thin=0.12):
    """Turn a flat blade prism into a real blade: keep the centre at full thickness, grind a bevel down to a thin
    cutting edge all round, and paint that ground edge as polished metal (material slot 1)."""
    import bmesh
    me = obj.data
    bm = bmesh.new()
    bm.from_mesh(me)
    caps = [f for f in bm.faces if abs(f.normal.y) > 0.9]
    outline = {v for f in caps for v in f.verts}
    res = bmesh.ops.inset_individual(bm, faces=caps, thickness=edge, depth=0.0, use_even_offset=True)
    ring = res["faces"]
    for v in outline:
        v.co.y *= thin                        # outer rim pinched almost to a knife edge
    em = EDGE_MAT["edge"]
    if em.name not in [m.name for m in me.materials if m]:
        me.materials.append(em)
    idx = [m.name if m else "" for m in me.materials].index(em.name)
    for f in ring:
        f.material_index = idx
    for f in [f for f in bm.faces if len(f.verts) == 4 and all(v in outline for v in f.verts)]:
        f.material_index = idx                # the thin rim strip itself
    bm.normal_update()
    bm.to_mesh(me)
    bm.free()
    bv = obj.modifiers.get("Bevel")
    if bv:
        bv.width = 0.008


BLADES = ("Sucateiro_Blade", "Presa_Blade", "Vigia_Head", "GemeasA_Blade", "GemeasB_Blade", "Quebra_Blade",
          "Juramento_Blade")


def combo(*fns):
    return lambda c, M: [p for fn in fns for p in fn(c, M)]


# ------------------------------------------------------------------ build

SLOTS = [
    ("COMMON_SWORD_SUCATEIRO", combo(sucateiro, sucateiro_extra), 0.0, 1.2),
    ("UNCOMMON_DAGGER_PRESA_DO_COVIL", combo(presa, presa_extra), 2.0, 1.1),
    ("RARE_SPEAR_VIGIA", combo(vigia, vigia_extra), 3.8, 2.65),
    ("LEGENDARY_GREATSWORD_QUEBRA_PORTOES", combo(quebra, quebra_extra), 8.4, 1.6),
    ("MYTHIC_SWORD_JURAMENTO_DA_HORDA", combo(juramento, juramento_extra), 10.6, 1.15),
]


def build():
    M = materials()
    EDGE_MAT["edge"] = M["edge"]
    root = bpy.data.collections.get(ROOT) or bpy.data.collections.new(ROOT)
    if root.name not in bpy.context.scene.collection.children:
        bpy.context.scene.collection.children.link(root)
    made = {}
    for name, fn, x, z in SLOTS:
        c = coll(name, root)
        made[name] = finish(c, name, fn(c, M), (x, 0, z))
    gem = coll("EPIC_DUAL_SWORDS_GEMEAS_DA_PILHAGEM", root)
    ca, cb = coll("SWORD_A", gem), coll("SWORD_B", gem)
    made["SWORD_A"] = finish(ca, "EPIC_DUAL_SWORDS_GEMEAS_SWORD_A", combo(gemeas_a, gemeas_a_extra)(ca, M), (5.55, 0, 1.15))
    made["SWORD_B"] = finish(cb, "EPIC_DUAL_SWORDS_GEMEAS_SWORD_B", combo(gemeas_b, gemeas_b_extra)(cb, M), (6.45, 0, 1.0))
    for n in BLADES:
        sharpen(bpy.data.objects[n], edge=0.14 if n == "Quebra_Blade" else 0.08)
    return made
