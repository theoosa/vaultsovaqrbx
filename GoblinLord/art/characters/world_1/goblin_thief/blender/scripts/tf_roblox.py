"""GoblinThief v3 — TRUE ROBLOX-STYLE: blocky, stylized, hand-painted, cartoonish (Sovaq Studios).

Built like a Robloxian R15 body: separate softened blocks for head, upper/lower torso, upper/lower arms, BLOCK
hands, upper/lower legs and block feet, with clean colour blocking (white shirt blocks, brown trouser blocks, green
skin blocks) instead of sculpted clothing. The face is a few flat blocks: narrowed eyes under heavy lids, low angry
brows, a block nose, a crooked smirk line and one little fang. The hair is a handful of chunky white pieces.
Reuses from v2: materials (tf_mats), prism ears, hair clumps, rounded boxes, the outline pipeline.
The pouch stays on the character's RIGHT hip (-X), as decided with the concept.
Units: studs, stands on z = 0, faces -Y, its left is +X. Final size is set in Studio (1.3 x player height).
"""
import math

import bmesh
import bpy
from mathutils import Euler, Matrix, Vector

import cuhkit as k
import tf_blocky as v2
from tf_common import transform

BEV = 0.07                       # softened block edges
HEAD_C = Vector((0.0, 0.0, 4.33))
HEAD_DIMS = (1.9, 1.62, 1.62)


def blk(name, coll, center, dims, mat, bevel=BEV, rot=(0, 0, 0)):
    """A softened block: flat faces, small rounded bevel, no subdivision (stays clearly geometric)."""
    o = k.box(name, coll, Vector(center), dims, mat, bevel=bevel, rot=rot, sub=0)
    o.modifiers["Bevel"].segments = 3
    return o


def prism(name, coll, pts_xz, y, thick, mat, bevel=0.02):
    """Flat polygon (x, z) extruded along Y — for the V-neck opening and the collar flaps."""
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    f = [bm.verts.new((x, y - thick / 2, z)) for x, z in pts_xz]
    b = [bm.verts.new((x, y + thick / 2, z)) for x, z in pts_xz]
    bm.faces.new(f)
    bm.faces.new(b[::-1])
    n = len(f)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((f[i], b[i], b[j], f[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(name, me)
    coll.objects.link(o)
    me.materials.append(mat)
    bv = o.modifiers.new("Bevel", "BEVEL")
    bv.width = bevel
    bv.segments = 2
    return k.smooth(o)


# ------------------------------------------------------------------ body (R15-like blocks)

def body(coll, M):
    sk, sh, tr, bo, be = M["skin"], M["shirt"], M["trousers"], M["shoe"], M["belt"]
    P = []
    # torso
    P.append(blk("TF_UpperTorso", coll, (0, 0, 3.03), (1.5, 0.76, 1.16), sh, 0.1))
    P.append(blk("TF_LowerTorso", coll, (0, 0, 2.17), (1.44, 0.72, 0.6), tr, 0.09))
    P.append(blk("TF_Belt", coll, (0, 0, 2.47), (1.52, 0.8, 0.17), be, 0.05))
    P.append(blk("TF_Buckle", coll, (0, -0.42, 2.47), (0.26, 0.05, 0.21), M["gold"], 0.03))
    P.append(blk("TF_BuckleHole", coll, (0, -0.445, 2.47), (0.12, 0.03, 0.1), be, 0.015))
    # open shirt: skin V, collar flaps, collar band
    P.append(prism("TF_VNeck", coll, [(-0.27, 3.61), (0.27, 3.61), (0.0, 3.06)], -0.384, 0.012, sk, 0.004))
    for s in (-1, 1):
        P.append(prism(f"TF_CollarFlap{s}", coll, [(s * 0.05, 3.62), (s * 0.42, 3.62), (s * 0.12, 3.18)],
                       -0.405, 0.035, sh, 0.01))
    P.append(blk("TF_CollarBand", coll, (0, 0.06, 3.65), (0.86, 0.66, 0.12), sh, 0.04))
    P.append(blk("TF_Neck", coll, (0, 0.0, 3.7), (0.56, 0.5, 0.2), sk, 0.05))
    for s in (-1, 1):
        x = s * 1.065
        # arm: white sleeve block, rolled cuff, green forearm, BLOCK hand
        P.append(blk(f"TF_UpperArm{s}", coll, (x, 0, 3.22), (0.56, 0.6, 0.78), sh, 0.08))
        P.append(blk(f"TF_SleeveCuff{s}", coll, (x, 0, 2.86), (0.64, 0.68, 0.17), sh, 0.06))
        P.append(blk(f"TF_LowerArm{s}", coll, (x, 0, 2.53), (0.46, 0.5, 0.62), sk, 0.07))
        P.append(blk(f"TF_Hand{s}", coll, (x, -0.02, 2.0), (0.58, 0.58, 0.52), sk, 0.1))
        # leg: trouser blocks, rolled cuff, a strip of green shin, block boot
        lx = s * 0.37
        P.append(blk(f"TF_UpperLeg{s}", coll, (lx, 0, 1.55), (0.7, 0.7, 0.72), tr, 0.08))
        P.append(blk(f"TF_LowerLeg{s}", coll, (lx, 0, 0.95), (0.66, 0.66, 0.56), tr, 0.08))
        P.append(blk(f"TF_TrouserCuff{s}", coll, (lx, 0, 0.66), (0.74, 0.74, 0.16), tr, 0.06))
        P.append(blk(f"TF_Shin{s}", coll, (lx, 0, 0.47), (0.5, 0.5, 0.26), sk, 0.05))
        P.append(blk(f"TF_Boot{s}", coll, (lx, -0.1, 0.19), (0.72, 1.0, 0.38), bo, 0.12))
        P.append(blk(f"TF_BootCuff{s}", coll, (lx, 0, 0.4), (0.62, 0.62, 0.12), bo, 0.05))
        P.append(blk(f"TF_Sole{s}", coll, (lx, -0.1, 0.035), (0.74, 1.02, 0.07), be, 0.025))
    return P


def pouch(coll, M):
    """The one stolen-loot pouch, hanging from the belt on the character's RIGHT hip (-X)."""
    pm = M["pouch"]
    c = Vector((-0.5, -0.6, 2.02))
    P = [
        blk("TF_Pouch", coll, c, (0.48, 0.44, 0.46), pm, 0.13),
        blk("TF_PouchNeck", coll, c + Vector((0, 0, 0.25)), (0.24, 0.2, 0.12), pm, 0.04),
        blk("TF_PouchLip", coll, c + Vector((0, 0, 0.33)), (0.32, 0.28, 0.07), pm, 0.025),
        blk("TF_PouchTie", coll, c + Vector((0, 0, 0.25)), (0.28, 0.24, 0.06), M["belt"], 0.02),
        blk("TF_PouchStrap", coll, c + Vector((0.12, 0.12, 0.38)), (0.07, 0.08, 0.26), M["belt"], 0.015),
        blk("TF_Coin0", coll, c + Vector((-0.06, 0.0, 0.38)), (0.13, 0.13, 0.03), M["gold"], 0.012, rot=(18, 10, 0)),
        blk("TF_Coin1", coll, c + Vector((0.06, -0.03, 0.39)), (0.13, 0.13, 0.03), M["gold"], 0.012, rot=(-22, 0, 20)),
    ]
    return P


# ------------------------------------------------------------------ head (head-local, centre HEAD_C)

def head(coll, M):
    sk = M["skin"]
    h = blk("TF_Head", coll, (0, 0, 0), HEAD_DIMS, sk, 0.26)
    h.modifiers["Bevel"].segments = 4
    k.apply_modifiers(h)
    return h


def face(coll, M):
    """Flat block features on the head's front (y = -0.81): cheeky, scheming, a little annoyed."""
    sk, fy = M["skin"], -HEAD_DIMS[1] / 2
    P = []
    for s in (-1, 1):
        tilt = -s * 14                                   # inner corners lower
        P.append(blk(f"TF_Eye{s}", coll, (s * 0.41, fy - 0.01, 0.05), (0.58, 0.05, 0.34), M["eye_white"], 0.035,
                     rot=(0, tilt, 0)))
        P.append(blk(f"TF_Iris{s}", coll, (s * 0.36, fy - 0.035, 0.02), (0.25, 0.04, 0.25), M["iris"], 0.04))
        P.append(blk(f"TF_Pupil{s}", coll, (s * 0.355, fy - 0.055, 0.02), (0.1, 0.03, 0.16), M["pupil"], 0.018))
        P.append(blk(f"TF_Glint{s}", coll, (s * 0.32, fy - 0.07, 0.08), (0.05, 0.02, 0.05), M["glint"], 0.01))
        P.append(blk(f"TF_Lid{s}", coll, (s * 0.41, fy - 0.05, 0.21), (0.66, 0.12, 0.2), sk, 0.045, rot=(0, tilt, 0)))
        P.append(blk(f"TF_LowLid{s}", coll, (s * 0.41, fy - 0.03, -0.12), (0.56, 0.08, 0.06), sk, 0.02,
                     rot=(0, -tilt * 0.4, 0)))
        P.append(blk(f"TF_Brow{s}", coll, (s * 0.42, fy - 0.08, 0.4), (0.62, 0.16, 0.15), M["brow"], 0.04,
                     rot=(0, -s * 22, 0)))
    # block nose: bridge + bulb
    P.append(blk("TF_Nose", coll, (0, fy - 0.17, -0.1), (0.3, 0.42, 0.3), sk, 0.08, rot=(-22, 0, 0)))
    P.append(blk("TF_NoseTip", coll, (0, fy - 0.34, -0.22), (0.34, 0.2, 0.24), sk, 0.08))
    # crooked smirk: a flat dark line that kicks up on the character's left, a raised cheek, one fang
    mouth = M["mouth"]
    P.append(blk("TF_MouthA", coll, (-0.1, fy - 0.012, -0.45), (0.42, 0.03, 0.055), mouth, 0.012))
    P.append(blk("TF_MouthB", coll, (0.21, fy - 0.012, -0.405), (0.26, 0.03, 0.055), mouth, 0.012,
                 rot=(0, -24, 0)))
    P.append(prism("TF_Fang", coll, [(0.1, -0.44), (0.2, -0.44), (0.15, -0.53)], fy - 0.016, 0.03, M["teeth"], 0.008))
    return P


# ------------------------------------------------------------------ assembly

def build(colls, M):
    cb, ch = colls["body"], colls["head"]
    body(cb, M)
    pouch(cb, M)
    hd = head(ch, M)
    parts = [hd]
    for s in (-1, 1):
        parts += v2.ear(ch, s, M)
    parts += face(ch, M)
    v2.HAIR_SUBDIV = 1
    parts += v2.hair(ch, hd, M)
    HM = Matrix.Translation(HEAD_C) @ Euler((math.radians(-3), 0, math.radians(3))).to_matrix().to_4x4()
    transform(parts, HM)
    return hd
