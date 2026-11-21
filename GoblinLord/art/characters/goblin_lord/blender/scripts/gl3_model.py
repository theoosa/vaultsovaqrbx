"""GoblinLord v3 — Sovaq Studios definitive look: BLOCKY + STYLIZED + HAND-PAINTED + CARTOONISH, true Roblox R15 blocks.

Remake of the first Goblin Lord in the GoblinThief v3 language (same tools: tf_mats painted shading, tf_roblox
softened blocks / prisms, per-part ink outline at export, R15BlockRig in Studio).
Identity kept from the concept sheet: horned bone crown with a skull, white beard, tusks, long ears, layered bronze
pauldrons (skull on the RIGHT one), bronze chest plate with crossed leather straps and a fang necklace, crimson waist
wrap and loincloth with fang charms, leather bracers, dark fur mantle and cape, bare feet, a separate cleaver.
Every object is named "<R15Part>__<piece>" so the exporter can split the 15 rigid R15 parts.
Units: studs; stands on z = 0, faces -Y, its left is +X. Final size is set in Studio (2 x player height).
"""
import math

import bpy
from mathutils import Euler, Matrix, Vector

import tf_blocky as v2
import tf_mats
from tf_common import transform
from tf_roblox import blk, prism

HEIGHT = 6.2
HEAD_C = Vector((0.0, -0.05, 4.62))
HEAD_DIMS = (2.0, 1.76, 1.7)


# ------------------------------------------------------------------ painted materials for the Lord

def materials():
    tf_mats.HEIGHT = HEIGHT
    M = tf_mats.build_all()
    T = tf_mats.T

    def painted(name, base, shadow, light, ink="#24180f", line=0.7, edge=0.3, rough=0.75):
        t = T(name)
        c = t.painted(base, shadow, light, ink=ink, line=line, edge=edge, strokes=0.02)
        return t.out(c, rough, base)
    M.update(
        skin=painted("GL3_Skin", "#6f8040", "#34431f", "#bccb7c", ink="#222c14", line=0.6),
        bronze=painted("GL3_Bronze", "#a3773a", "#3a250c", "#ffdc8e", line=0.8, edge=0.7, rough=0.4),
        crimson=painted("GL3_Crimson", "#a02f37", "#4c1019", "#e06a72", rough=0.85),
        crimson_dark=painted("GL3_CrimsonTrim", "#5e1620", "#2a0810", "#9a3a40", rough=0.85),
        fur=painted("GL3_Fur", "#55432f", "#21170f", "#8a7257", line=0.6, rough=0.9),
        bone=painted("GL3_Bone", "#e4d8b6", "#8e7e5a", "#fffaf0", line=0.65, edge=0.4, rough=0.55),
        iron=painted("GL3_Iron", "#9ba1a8", "#474c53", "#eef3f6", line=0.7, edge=0.6, rough=0.4),
        hole=tf_mats.flat("GL3_Hole", "#140c08", 0.8),
    )
    return M


def name(part, piece):
    return f"{part}__{piece}"


# ------------------------------------------------------------------ body

def body(coll, M):
    sk, br, cr, le, fu, bo = M["skin"], M["bronze"], M["crimson"], M["belt"], M["fur"], M["bone"]
    U, L = "UpperTorso", "LowerTorso"
    P = [
        # torso: green belly below a bronze chest plate with a layered lower lame
        blk(name(U, "Skin"), coll, (0, 0, 2.875), (1.95, 1.05, 1.45), sk, 0.12),
        blk(name(U, "ChestPlate"), coll, (0, 0, 3.14), (2.07, 1.14, 0.92), br, 0.12),
        blk(name(U, "ChestLame"), coll, (0, 0, 2.62), (1.99, 1.1, 0.2), br, 0.06),
        blk(name(U, "Neck"), coll, (0, 0, 3.7), (0.8, 0.7, 0.3), sk, 0.06),
        # crossed leather straps + bronze ring
        blk(name(U, "StrapA"), coll, (0, -0.6, 3.08), (0.2, 0.06, 1.5), le, 0.03, rot=(0, 38, 0)),
        blk(name(U, "StrapB"), coll, (0, -0.605, 3.08), (0.2, 0.06, 1.5), le, 0.03, rot=(0, -38, 0)),
        blk(name(U, "StrapRing"), coll, (0, -0.65, 3.08), (0.24, 0.06, 0.24), br, 0.04),
        # fang necklace on a cord
        blk(name(U, "NeckCord"), coll, (0, -0.6, 3.55), (1.3, 0.06, 0.06), le, 0.02),
        # dark fur mantle around the neck and a rigid fur cape with a ragged hem
        blk(name(U, "FurCollar"), coll, (0, 0.05, 3.66), (2.2, 1.32, 0.38), fu, 0.12),
        prism(name(U, "Cape"), coll, [(-1.05, 3.6), (1.05, 3.6), (1.15, 1.55), (0.86, 1.36), (0.6, 1.55), (0.3, 1.3),
                                      (0.0, 1.5), (-0.3, 1.3), (-0.6, 1.55), (-0.86, 1.36), (-1.15, 1.55)],
              0.63, 0.16, fu, 0.04),
        # waist: crimson wrap, belt, buckle, front/back loincloth with a dark trim
        blk(name(L, "Wrap"), coll, (0, 0, 1.86), (1.9, 1.0, 0.62), cr, 0.1),
        blk(name(L, "Belt"), coll, (0, 0, 2.12), (1.98, 1.08, 0.18), le, 0.05),
        blk(name(L, "Buckle"), coll, (0, -0.56, 2.12), (0.32, 0.06, 0.24), br, 0.03),
        blk(name(L, "LoinFront"), coll, (0, -0.56, 1.56), (0.74, 0.08, 0.96), cr, 0.03),
        blk(name(L, "LoinFrontTrim"), coll, (0, -0.565, 1.14), (0.76, 0.09, 0.13), M["crimson_dark"], 0.02),
        blk(name(L, "LoinBack"), coll, (0, 0.56, 1.6), (0.82, 0.08, 0.86), cr, 0.03),
        blk(name(L, "LoinBackTrim"), coll, (0, 0.565, 1.22), (0.84, 0.09, 0.12), M["crimson_dark"], 0.02),
    ]
    for i, x in enumerate((-0.5, -0.25, 0.0, 0.25, 0.5)):        # fangs hanging from the necklace
        L_ = 0.32 if i == 2 else 0.24
        P.append(prism(name(U, f"NeckFang{i}"), coll, [(x - 0.06, 3.55), (x + 0.06, 3.55), (x, 3.55 - L_)],
                       -0.64, 0.07, bo, 0.012))
    for i, x in enumerate((-0.24, 0.0, 0.24)):                   # fang charms on the belt
        P.append(prism(name(L, f"BeltFang{i}"), coll, [(x - 0.07, 2.04), (x + 0.07, 2.04), (x, 1.66)],
                       -0.63, 0.08, bo, 0.012))
    for s in (-1, 1):
        side = "Left" if s > 0 else "Right"
        ax = s * 1.39
        UA, LA, H = side + "UpperArm", side + "LowerArm", side + "Hand"
        UL, LL, F = side + "UpperLeg", side + "LowerLeg", side + "Foot"
        P += [
            blk(name(UA, "Skin"), coll, (ax, 0, 3.16), (0.72, 0.76, 0.88), sk, 0.09),
            blk(name(UA, "Pauldron1"), coll, (s * 1.43, 0, 3.66), (1.04, 1.06, 0.34), br, 0.1, rot=(0, s * 12, 0)),
            blk(name(UA, "Pauldron2"), coll, (s * 1.5, 0, 3.4), (0.98, 1.0, 0.24), br, 0.08, rot=(0, s * 16, 0)),
            blk(name(LA, "Bracer"), coll, (ax, 0, 2.4), (0.72, 0.76, 0.66), le, 0.08),
            blk(name(LA, "BracerPlate"), coll, (s * 1.76, 0, 2.4), (0.07, 0.6, 0.5), br, 0.025),
            blk(name(LA, "BracerBand"), coll, (ax, 0, 2.66), (0.78, 0.82, 0.1), M["leather"], 0.03),
            blk(name(H, "Hand"), coll, (ax, -0.02, 1.72), (0.82, 0.82, 0.7), sk, 0.12),
            blk(name(UL, "Skin"), coll, (s * 0.47, 0, 1.28), (0.82, 0.82, 0.66), sk, 0.09),
            blk(name(LL, "Skin"), coll, (s * 0.47, 0, 0.67), (0.74, 0.74, 0.66), sk, 0.09),
            blk(name(LL, "AnkleWrap"), coll, (s * 0.47, 0, 0.44), (0.8, 0.8, 0.14), M["leather"], 0.04),
            blk(name(F, "Foot"), coll, (s * 0.47, -0.12, 0.18), (0.82, 1.08, 0.36), sk, 0.12),
        ]
        for j, dx in enumerate((-0.26, 0.0, 0.26)):               # chunky bare toes
            P.append(blk(name(F, f"Toe{j}"), coll, (s * 0.47 + dx, -0.7, 0.1), (0.22, 0.18, 0.2), sk, 0.06))
    # skull on the character's RIGHT pauldron
    c = Vector((-1.45, -0.1, 4.02))
    P += [
        blk(name("RightUpperArm", "Skull"), coll, c, (0.52, 0.48, 0.44), bo, 0.12),
        blk(name("RightUpperArm", "SkullJaw"), coll, c + Vector((0, -0.08, -0.26)), (0.36, 0.34, 0.14), bo, 0.04),
        blk(name("RightUpperArm", "SkullEyeL"), coll, c + Vector((0.11, -0.245, 0.03)), (0.12, 0.03, 0.11), M["hole"], 0.02),
        blk(name("RightUpperArm", "SkullEyeR"), coll, c + Vector((-0.11, -0.245, 0.03)), (0.12, 0.03, 0.11), M["hole"], 0.02),
        blk(name("RightUpperArm", "SkullNose"), coll, c + Vector((0, -0.245, -0.09)), (0.06, 0.03, 0.07), M["hole"], 0.01),
    ]
    return P


# ------------------------------------------------------------------ head (head-local, centre HEAD_C)

def head(coll, M):
    sk, wh, bo = M["skin"], M["hair"], M["bone"]
    fy = -HEAD_DIMS[1] / 2
    H = "Head"
    P = [blk(name(H, "Head"), coll, (0, 0, 0), HEAD_DIMS, sk, 0.26)]
    P[0].modifiers["Bevel"].segments = 4
    for s in (-1, 1):
        tilt = -s * 12                                                   # stern: inner corners lower
        P += [
            blk(name(H, f"Eye{s}"), coll, (s * 0.45, fy - 0.01, 0.1), (0.56, 0.05, 0.27), M["eye_white"], 0.03,
                rot=(0, tilt, 0)),
            blk(name(H, f"Iris{s}"), coll, (s * 0.42, fy - 0.035, 0.07), (0.23, 0.04, 0.22), M["iris"], 0.04),
            blk(name(H, f"Pupil{s}"), coll, (s * 0.415, fy - 0.055, 0.07), (0.09, 0.03, 0.15), M["pupil"], 0.015),
            blk(name(H, f"Glint{s}"), coll, (s * 0.39, fy - 0.07, 0.12), (0.05, 0.02, 0.05), M["glint"], 0.01),
            blk(name(H, f"Lid{s}"), coll, (s * 0.45, fy - 0.05, 0.26), (0.66, 0.12, 0.2), sk, 0.045, rot=(0, tilt, 0)),
            blk(name(H, f"LowLid{s}"), coll, (s * 0.45, fy - 0.03, -0.05), (0.56, 0.08, 0.06), sk, 0.02),
            blk(name(H, f"Brow{s}"), coll, (s * 0.46, fy - 0.09, 0.42), (0.74, 0.2, 0.2), M["brow"], 0.05,
                rot=(0, -s * 18, 0)),
            blk(name(H, f"Moustache{s}"), coll, (s * 0.33, fy - 0.15, -0.43), (0.66, 0.24, 0.22), wh, 0.07,
                rot=(0, s * 24, 0)),
            blk(name(H, f"BeardSide{s}"), coll, (s * 0.86, -0.3, -0.55), (0.34, 1.05, 0.78), wh, 0.1),
            prism(name(H, f"Tusk{s}"), coll, [(s * 0.5 - 0.075, -0.62), (s * 0.5 + 0.075, -0.62), (s * 0.56, -0.18)],
                  fy - 0.2, 0.13, bo, 0.02),
        ]
    # big block nose
    P.append(blk(name(H, "Nose"), coll, (0, fy - 0.2, -0.12), (0.42, 0.5, 0.42), sk, 0.1, rot=(-15, 0, 0)))
    P.append(blk(name(H, "NoseTip"), coll, (0, fy - 0.42, -0.24), (0.46, 0.24, 0.32), sk, 0.1))
    # white beard with a ragged, blocky point
    P.append(prism(name(H, "Beard"), coll, [(-0.78, -0.36), (0.78, -0.36), (0.72, -1.1), (0.42, -1.5), (0.16, -1.32),
                                           (0.0, -1.62), (-0.16, -1.32), (-0.42, -1.5), (-0.72, -1.1)],
                   fy - 0.16, 0.5, wh, 0.06))
    # hair: chunky white blocks at the back and sides, under the crown
    P += [
        blk(name(H, "HairBack"), coll, (0, 0.92, -0.05), (1.8, 0.3, 1.25), wh, 0.12, rot=(-6, 0, 0)),
        blk(name(H, "HairBackLow"), coll, (0, 0.86, -0.72), (1.4, 0.32, 0.5), wh, 0.12),
    ]
    for s in (-1, 1):
        P.append(blk(name(H, f"HairSide{s}"), coll, (s * 1.02, 0.42, 0.02), (0.28, 0.82, 0.95), wh, 0.1))
    # crown: bronze band, bone horns, skull emblem
    br = M["bronze"]
    P += [
        blk(name(H, "CrownFront"), coll, (0, fy - 0.06, 0.72), (2.12, 0.14, 0.32), br, 0.04),
        blk(name(H, "CrownBack"), coll, (0, -fy + 0.06, 0.72), (2.12, 0.14, 0.32), br, 0.04),
        blk(name(H, "CrownLeft"), coll, (1.06, 0, 0.72), (0.14, 1.9, 0.32), br, 0.04),
        blk(name(H, "CrownRight"), coll, (-1.06, 0, 0.72), (0.14, 1.9, 0.32), br, 0.04),
    ]
    horns = [(0.0, -0.95, 0.0, 0.8, 0.15), (0.6, -0.95, 0.0, 0.52, 0.12), (-0.6, -0.95, 0.0, 0.52, 0.12),
             (1.08, -0.35, 90, 0.5, 0.12), (-1.08, -0.35, 90, 0.5, 0.12), (1.08, 0.45, 90, 0.36, 0.1),
             (-1.08, 0.45, 90, 0.36, 0.1), (0.4, 0.95, 0, 0.34, 0.1), (-0.4, 0.95, 0, 0.34, 0.1)]
    for i, (x, y, rz, h, w) in enumerate(horns):
        if rz:
            o = prism(name(H, f"Horn{i}"), coll, [(-w, 0.86), (w, 0.86), (w * 0.3, 0.86 + h)], 0.0, 0.14, bo, 0.02)
            o.rotation_euler = (0, 0, math.radians(rz))
            o.location = (x, y, 0)
        else:
            o = prism(name(H, f"Horn{i}"), coll, [(x - w, 0.86), (x + w, 0.86), (x + w * 0.2, 0.86 + h)], y, 0.14, bo,
                      0.02)
        P.append(o)
    c = Vector((0, fy - 0.16, 0.72))
    P += [
        blk(name(H, "CrownSkull"), coll, c, (0.36, 0.14, 0.32), bo, 0.06),
        blk(name(H, "CrownSkullEyeL"), coll, c + Vector((0.08, -0.07, 0.03)), (0.09, 0.03, 0.08), M["hole"], 0.015),
        blk(name(H, "CrownSkullEyeR"), coll, c + Vector((-0.08, -0.07, 0.03)), (0.09, 0.03, 0.08), M["hole"], 0.015),
    ]
    for s in (-1, 1):
        P += v2.ear(coll, s, M)
    for o in P:
        if o.name.startswith("TF_Ear"):
            o.name = name(H, o.name)
    return P


# ------------------------------------------------------------------ weapon (separate asset)

def cleaver(coll, M):
    prof = [(-0.11, 0.0), (-0.13, 1.1), (-0.15, 2.2), (-0.12, 2.7), (0.03, 3.0), (0.25, 3.12), (0.5, 2.95), (0.54, 2.76),
            (0.44, 2.62), (0.5, 2.48), (0.42, 2.24), (0.47, 2.1), (0.35, 1.82), (0.39, 1.7), (0.3, 1.52), (0.28, 1.12),
            (0.2, 1.05), (0.22, 0.9), (0.15, 0.4), (0.13, 0.0)]
    P = [prism("Cleaver__Blade", coll, prof, 0.0, 0.12, M["iron"], 0.025),
         blk("Cleaver__Guard", coll, (0.01, 0, -0.08), (0.8, 0.22, 0.16), M["bronze"], 0.04),
         blk("Cleaver__Grip", coll, (0, 0, -0.55), (0.16, 0.16, 0.86), M["leather"], 0.04),
         blk("Cleaver__Pommel", coll, (0, 0, -1.04), (0.26, 0.26, 0.2), M["bronze"], 0.05)]
    for i in range(3):
        P.append(blk(f"Cleaver__Wrap{i}", coll, (0, 0, -0.3 - i * 0.22), (0.19, 0.19, 0.06), M["belt"], 0.02))
    return P


# ------------------------------------------------------------------ assembly

def build(colls):
    M = materials()
    body(colls["body"], M)
    hp = head(colls["head"], M)
    HM = Matrix.Translation(HEAD_C) @ Euler((math.radians(-2), 0, 0)).to_matrix().to_4x4()
    transform(hp, HM)
    wp = cleaver(colls["weapon"], M)
    transform(wp, Matrix.Translation((3.4, 0.3, 1.14)))     # preview: standing beside him, grip at the origin
    return M
