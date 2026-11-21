"""GoblinHunter — second World 1 boss (Sovaq Studios). Same language as GoblinThief v3:
ROBLOXIAN BLOCKY + STYLIZED + HAND-PAINTED + CARTOONISH, rigid R15 blocks, block hands, per-part ink outline.

Own identity:
  * SIGNATURE: the RIGHT ear (character's right, -X) is much bigger and its tip hooks DOWN; the left ear is normal.
  * SIGNATURE: a bold hand-painted orange hunting mark slashing across the LEFT eye (+X).
  * Focused, observant, suspicious face: narrowed eyes, slightly lowered brows, firm straight mouth (no smirk).
  * Short dark-brown chunky hair; slim, agile body; forest-green sleeveless vest over a warm-white shirt;
    brown trousers and boots; modest belt with an iron buckle; one hunting satchel on the right hip with a strap
    across the chest; quiver and a simplified bow on the back (decorative props).
Objects are named "<R15Part>__<piece>". Units: studs, stands on z = 0, faces -Y, its left is +X.
Final size is set in Studio: 1.5 x the player's height.
"""
import math

from mathutils import Euler, Matrix, Vector

import tf_mats
from tf_common import transform
from tf_roblox import blk, prism

HEIGHT = 5.4
HEAD_C = Vector((0.0, 0.0, 4.42))
HEAD_DIMS = (1.8, 1.55, 1.6)


def materials():
    tf_mats.HEIGHT = HEIGHT
    M = tf_mats.build_all()
    T = tf_mats.T

    def painted(name, base, shadow, light, ink="#24180f", line=0.7, edge=0.3, rough=0.75):
        t = T(name)
        c = t.painted(base, shadow, light, ink=ink, line=line, edge=edge, strokes=0.02)
        return t.out(c, rough, base)
    M.update(
        vest=painted("GH_Vest", "#4b7c3f", "#1e3a1b", "#93c47a", rough=0.85),
        hairb=painted("GH_Hair", "#5c3b22", "#24140a", "#a0703f", ink="#140a04", line=0.75, rough=0.6),
        browb=painted("GH_Brow", "#3d2615", "#1a0e06", "#6e4626", rough=0.6),
        mark=painted("GH_Mark", "#ee7b22", "#a5400c", "#ffb466", line=0.2, edge=0.0, rough=0.8),
        iron=painted("GH_Iron", "#8d9299", "#40444a", "#e6ebef", line=0.7, edge=0.6, rough=0.45),
        wood=painted("GH_Wood", "#a8703a", "#4e2e12", "#e8b578", line=0.7, edge=0.45, rough=0.7),
        fletch=painted("GH_Fletch", "#e9ddc2", "#9a8a6a", "#ffffff", rough=0.8),
        string=tf_mats.flat("GH_String", "#3a2a1a", 0.7),
    )
    return M


def name(part, piece):
    return f"{part}__{piece}"


# ------------------------------------------------------------------ body (slim, agile R15 blocks)

def body(coll, M):
    sk, sh, tr, bo, be, le = M["skin"], M["shirt"], M["trousers"], M["shoe"], M["belt"], M["leather"]
    U, L = "UpperTorso", "LowerTorso"
    P = [
        blk(name(U, "Shirt"), coll, (0, 0, 3.0), (1.26, 0.66, 1.18), sh, 0.1),
        blk(name(U, "Vest"), coll, (0, 0, 3.06), (1.34, 0.74, 1.02), M["vest"], 0.09),
        prism(name(U, "ShirtV"), coll, [(-0.2, 3.57), (0.2, 3.57), (0.0, 2.98)], -0.375, 0.012, sh, 0.004),
        prism(name(U, "NeckV"), coll, [(-0.12, 3.6), (0.12, 3.6), (0.0, 3.32)], -0.384, 0.01, sk, 0.003),
        blk(name(U, "Collar"), coll, (0, 0.04, 3.62), (0.74, 0.6, 0.12), sh, 0.04),
        blk(name(U, "Neck"), coll, (0, 0.0, 3.68), (0.5, 0.46, 0.18), sk, 0.05),
        # satchel strap: from the left shoulder across the chest to the right hip
        blk(name(U, "Strap"), coll, (-0.02, -0.39, 3.05), (0.13, 0.04, 1.45), le, 0.02, rot=(0, -40, 0)),
        blk(name(U, "StrapBack"), coll, (-0.02, 0.39, 3.05), (0.13, 0.04, 1.45), le, 0.02, rot=(0, 40, 0)),
        # quiver on the back, tilted so the arrows rise over the right shoulder
        blk(name(U, "Quiver"), coll, (-0.36, 0.5, 3.22), (0.36, 0.28, 1.15), le, 0.07, rot=(0, -38, 0)),
        blk(name(U, "QuiverBand"), coll, (-0.55, 0.5, 3.47), (0.42, 0.32, 0.1), M["belt"], 0.03, rot=(0, -38, 0)),
    ]
    for i, (dx, dz) in enumerate(((-0.08, 0.0), (0.04, 0.06), (0.14, -0.02))):
        base = Vector((-0.74 + dx, 0.5 + 0.02 * i, 3.66 + dz))
        d = Vector((-math.sin(math.radians(38)), 0, math.cos(math.radians(38))))
        P.append(blk(name(U, f"Arrow{i}"), coll, base + d * 0.18, (0.05, 0.05, 0.46), M["wood"], 0.01,
                     rot=(0, -38, 0)))
        tip = base + d * 0.44
        P.append(blk(name(U, f"Fletch{i}"), coll, tip + d * 0.05, (0.2, 0.05, 0.28), M["fletch"], 0.02, rot=(0, -38, 0)))
    # simplified bow across the back, opposite diagonal to the quiver, string on the body side
    ends = (Vector((0.62, 0.66, 3.75)), Vector((-0.42, 0.66, 2.25)))
    mid = (ends[0] + ends[1]) / 2 + Vector((0.28, 0.12, 0.18))
    pts = [ends[0], ends[0].lerp(mid, 0.55) + Vector((0.05, 0.02, 0.02)), mid,
           mid.lerp(ends[1], 0.45) + Vector((0.05, 0.02, 0.02)), ends[1]]
    for i in range(4):
        a, b = pts[i], pts[i + 1]
        v = b - a
        o = blk(name(U, f"Bow{i}"), coll, (a + b) / 2, (0.15, 0.13, v.length + 0.08), M["wood"], 0.04)
        o.rotation_mode = "QUATERNION"
        o.rotation_quaternion = v.normalized().to_track_quat("Z", "Y")
        P.append(o)
    P.append(blk(name(U, "BowGrip"), coll, mid, (0.15, 0.15, 0.22), le, 0.03))
    v = ends[1] - ends[0]
    s_ = blk(name(U, "BowString"), coll, (ends[0] + ends[1]) / 2 + Vector((0, -0.03, 0)), (0.025, 0.025, v.length),
             M["string"], 0.005)
    s_.rotation_mode = "QUATERNION"
    s_.rotation_quaternion = v.normalized().to_track_quat("Z", "Y")
    P.append(s_)
    # waist
    P += [
        blk(name(L, "Trousers"), coll, (0, 0, 2.2), (1.22, 0.64, 0.56), tr, 0.09),
        blk(name(L, "Belt"), coll, (0, 0, 2.47), (1.3, 0.72, 0.15), be, 0.045),
        blk(name(L, "Buckle"), coll, (0, -0.375, 2.47), (0.22, 0.05, 0.18), M["iron"], 0.03),
        blk(name(L, "BuckleHole"), coll, (0, -0.4, 2.47), (0.1, 0.03, 0.08), be, 0.015),
        # hunting satchel on the character's RIGHT hip, front
        blk(name(L, "Satchel"), coll, (-0.48, -0.5, 2.18), (0.42, 0.24, 0.36), le, 0.08),
        blk(name(L, "SatchelFlap"), coll, (-0.48, -0.53, 2.32), (0.45, 0.24, 0.15), M["belt"], 0.05),
        blk(name(L, "SatchelStud"), coll, (-0.48, -0.65, 2.27), (0.07, 0.03, 0.07), M["iron"], 0.015),
    ]
    for s in (-1, 1):
        side = "Left" if s > 0 else "Right"
        x, lx = s * 0.93, s * 0.33
        P += [
            blk(name(side + "UpperArm", "Sleeve"), coll, (x, 0, 3.2), (0.46, 0.5, 0.76), sh, 0.08),
            blk(name(side + "UpperArm", "Cuff"), coll, (x, 0, 2.84), (0.54, 0.58, 0.15), sh, 0.05),
            blk(name(side + "LowerArm", "Skin"), coll, (x, 0, 2.5), (0.4, 0.44, 0.62), sk, 0.07),
            blk(name(side + "Hand", "Hand"), coll, (x, -0.02, 1.99), (0.5, 0.5, 0.46), sk, 0.1),
            blk(name(side + "UpperLeg", "Trousers"), coll, (lx, 0, 1.57), (0.6, 0.6, 0.86), tr, 0.08),
            blk(name(side + "LowerLeg", "Trousers"), coll, (lx, 0, 0.98), (0.56, 0.56, 0.42), tr, 0.07),
            blk(name(side + "LowerLeg", "Cuff"), coll, (lx, 0, 0.74), (0.64, 0.64, 0.14), tr, 0.05),
            blk(name(side + "LowerLeg", "Shin"), coll, (lx, 0, 0.55), (0.44, 0.44, 0.24), sk, 0.05),
            blk(name(side + "Foot", "Boot"), coll, (lx, -0.08, 0.2), (0.62, 0.92, 0.4), bo, 0.11),
            blk(name(side + "Foot", "BootCuff"), coll, (lx, 0, 0.43), (0.56, 0.56, 0.12), bo, 0.04),
            blk(name(side + "Foot", "Sole"), coll, (lx, -0.08, 0.035), (0.64, 0.94, 0.07), be, 0.025),
        ]
    # archer's arm guard on the left forearm
    P.append(blk(name("LeftLowerArm", "ArmGuard"), coll, (0.93, 0, 2.48), (0.47, 0.51, 0.34), le, 0.05))
    P.append(blk(name("LeftLowerArm", "ArmGuardStrap"), coll, (0.93, 0, 2.48), (0.5, 0.54, 0.06), M["belt"], 0.02))
    return P


# ------------------------------------------------------------------ head (head-local, centre HEAD_C)

def ear(coll, M, s):
    H = "Head"
    if s > 0:   # LEFT ear: normal size
        outer = [(0.72, 0.42), (1.25, 0.54), (1.78, 0.74), (1.28, 0.08), (0.72, -0.18)]
        inner = [(0.86, 0.32), (1.25, 0.42), (1.6, 0.6), (1.26, 0.14), (0.86, -0.06)]
    else:       # RIGHT ear: much bigger, tip hooking down
        outer = [(-0.72, 0.52), (-1.38, 0.74), (-2.08, 0.94), (-2.46, 0.72), (-2.5, 0.3), (-2.32, 0.18),
                 (-2.3, 0.48), (-1.98, 0.52), (-1.42, 0.12), (-0.72, -0.28)]
        inner = [(-0.86, 0.4), (-1.4, 0.6), (-1.98, 0.76), (-1.44, 0.2), (-0.86, -0.12)]
    o = prism(name(H, f"Ear{s}"), coll, outer, 0.05, 0.15, M["skin"], 0.035)
    i = prism(name(H, f"EarInner{s}"), coll, inner, -0.035, 0.03, M["ear_inner"], 0.01)
    return [o, i]


def head(coll, M):
    sk, fy, H = M["skin"], -HEAD_DIMS[1] / 2, "Head"
    P = [blk(name(H, "Head"), coll, (0, 0, 0), HEAD_DIMS, sk, 0.26)]
    P[0].modifiers["Bevel"].segments = 4
    for s in (-1, 1):
        tilt = -s * 6                                    # level, focused; only slightly lowered at the inner corner
        P += [
            blk(name(H, f"Eye{s}"), coll, (s * 0.38, fy - 0.01, 0.05), (0.48, 0.05, 0.25), M["eye_white"], 0.03,
                rot=(0, tilt, 0)),
            blk(name(H, f"Iris{s}"), coll, (s * 0.37, fy - 0.035, 0.03), (0.21, 0.04, 0.2), M["iris"], 0.04),
            blk(name(H, f"Pupil{s}"), coll, (s * 0.365, fy - 0.055, 0.03), (0.09, 0.03, 0.14), M["pupil"], 0.015),
            blk(name(H, f"Glint{s}"), coll, (s * 0.34, fy - 0.07, 0.08), (0.045, 0.02, 0.045), M["glint"], 0.01),
            blk(name(H, f"Lid{s}"), coll, (s * 0.38, fy - 0.05, 0.18), (0.56, 0.11, 0.15), sk, 0.04, rot=(0, tilt, 0)),
            blk(name(H, f"LowLid{s}"), coll, (s * 0.38, fy - 0.035, -0.09), (0.5, 0.08, 0.07), sk, 0.02),
            blk(name(H, f"Brow{s}"), coll, (s * 0.4, fy - 0.08, 0.33), (0.52, 0.13, 0.12), M["browb"], 0.035,
                rot=(0, -s * 10, 0)),
        ]
    P += [
        blk(name(H, "Nose"), coll, (0, fy - 0.13, -0.14), (0.26, 0.36, 0.28), sk, 0.08, rot=(-18, 0, 0)),
        blk(name(H, "NoseTip"), coll, (0, fy - 0.27, -0.24), (0.28, 0.16, 0.2), sk, 0.07),
        # firm, straight mouth with the corners barely turned down: focused, not smirking
        blk(name(H, "Mouth"), coll, (0, fy - 0.012, -0.46), (0.34, 0.03, 0.05), M["mouth"], 0.012),
        blk(name(H, "MouthL"), coll, (0.19, fy - 0.012, -0.475), (0.07, 0.03, 0.045), M["mouth"], 0.01,
            rot=(0, 30, 0)),
        blk(name(H, "MouthR"), coll, (-0.19, fy - 0.012, -0.475), (0.07, 0.03, 0.045), M["mouth"], 0.01,
            rot=(0, -30, 0)),
        # SIGNATURE: bold orange hunting mark slashing across the LEFT eye (+X), from brow to cheek.
        # Painted on the skin (forehead + cheek) and continued over the eyelid so it reads as one stroke.
        prism(name(H, "MarkForehead"), coll, [(0.16, 0.66), (0.42, 0.7), (0.5, 0.26), (0.26, 0.24)], fy - 0.006, 0.012,
              M["mark"], 0.004),
        prism(name(H, "MarkLid"), coll, [(0.28, 0.27), (0.52, 0.29), (0.56, 0.11), (0.33, 0.09)], fy - 0.112, 0.012,
              M["mark"], 0.004),
        prism(name(H, "MarkCheek"), coll, [(0.38, -0.12), (0.64, -0.1), (0.74, -0.56), (0.52, -0.58)], fy - 0.006, 0.012,
              M["mark"], 0.004),
        prism(name(H, "MarkCheek2"), coll, [(0.7, -0.06), (0.8, -0.05), (0.84, -0.32), (0.74, -0.33)], fy - 0.006, 0.012,
              M["mark"], 0.004),
    ]
    for s in (-1, 1):
        P += ear(coll, M, s)
    # short dark-brown chunky hair, slightly irregular but organized
    hb = M["hairb"]
    P += [
        blk(name(H, "HairTop"), coll, (0, 0.04, 0.86), (1.94, 1.7, 0.34), hb, 0.13, rot=(0, 2, 0)),
        blk(name(H, "HairBack"), coll, (0, 0.82, 0.32), (1.86, 0.22, 1.02), hb, 0.1),
        prism(name(H, "HairNapeTips"), coll, [(-0.9, -0.18), (0.9, -0.18), (0.78, -0.3), (0.52, -0.46), (0.3, -0.3),
                                              (0.04, -0.52), (-0.22, -0.32), (-0.5, -0.48), (-0.76, -0.3)],
              0.86, 0.22, hb, 0.05),
        blk(name(H, "HairSideL"), coll, (0.92, 0.22, 0.56), (0.2, 1.02, 0.58), hb, 0.07),
        blk(name(H, "HairSideR"), coll, (-0.92, 0.22, 0.6), (0.2, 1.02, 0.52), hb, 0.07),
        blk(name(H, "HairCrown0"), coll, (-0.22, 0.2, 1.06), (0.5, 0.42, 0.22), hb, 0.07, rot=(12, -14, 18)),
        blk(name(H, "HairCrown1"), coll, (0.34, -0.12, 1.04), (0.44, 0.4, 0.2), hb, 0.07, rot=(-10, 12, -16)),
    ]
    # fringe: uneven chunks swept to the character's right, the longest one dipping toward the marked eye
    for i, (x, w, h, ry) in enumerate(((-0.66, 0.4, 0.4, -18), (-0.28, 0.46, 0.3, 6), (0.12, 0.42, 0.46, -12),
                                       (0.52, 0.5, 0.36, 20))):
        P.append(blk(name(H, f"Fringe{i}"), coll, (x, fy - 0.03, 0.84 - h / 2 + 0.06), (w, 0.2, h), hb, 0.07,
                     rot=(-10, ry, 0)))
    return P


def build(colls):
    M = materials()
    body(colls["body"], M)
    hp = head(colls["head"], M)
    transform(hp, Matrix.Translation(HEAD_C) @ Euler((math.radians(-2), 0, 0)).to_matrix().to_4x4())
    return M
