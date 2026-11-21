"""GoblinThief model: stylized goblin anatomy, face, ears, messy white hair, peasant clothes, belt and ONE stolen-loot
pouch on the character's RIGHT hip (as in the concept sheet). Units: studs. Stands on z = 0, faces -Y, its left is +X.
Height ~7.1 studs = 1.3 x the 5.46-stud player reference in the place."""
import math
import random

import bmesh
import bpy
from mathutils import Euler, Matrix, Vector

import cuhkit as k
from tf_common import about, attr, displace, shell, slab, surface, transform

SHOULDER = Vector((0.74, 0.04, 3.78))
ELBOW = Vector((1.2, 0.1, 3.0))
WRIST = Vector((1.56, 0.0, 2.32))
HIP = Vector((0.3, 0.0, 2.32))
KNEE = Vector((0.36, -0.06, 1.3))
ANKLE = Vector((0.4, 0.04, 0.42))
HEAD_C = Vector((0.0, -0.12, 5.12))
HEAD_SCALE = 1.25


def mx(v, s):
    return Vector((v.x * s, v.y, v.z))


# ------------------------------------------------------------------ body

def body(coll, M):
    cap = k.capsule
    E = [
        dict(co=(0, 0.02, 3.42), size=(0.6, 0.38, 0.46)),
        dict(co=(0, 0.06, 3.7), size=(0.56, 0.34, 0.28)),
        dict(co=(0, -0.02, 2.92), size=(0.48, 0.34, 0.42)),
        dict(co=(0, 0.0, 2.48), size=(0.52, 0.36, 0.34)),
        cap((0, 0.06, 3.8), (0, -0.02, 4.42), 0.19),
    ]
    for s in (-1, 1):
        E += [
            dict(co=tuple(mx(SHOULDER, s)), size=(0.22, 0.22, 0.2)),
            cap(mx(SHOULDER, s), mx(ELBOW, s), 0.14),
            dict(co=tuple(mx(SHOULDER.lerp(ELBOW, 0.45), s)), size=(0.17, 0.16, 0.26), rot=(0, s * -30, 0)),
            cap(mx(ELBOW, s), mx(WRIST, s), 0.12),
            dict(co=tuple(mx(ELBOW.lerp(WRIST, 0.28), s)), size=(0.16, 0.15, 0.24), rot=(0, s * -28, 0), stiff=3.0),
            dict(type="BALL", co=tuple(mx(WRIST, s)), r=0.1),
            cap(mx(HIP, s), mx(KNEE, s), 0.21),
            dict(co=tuple(mx(HIP.lerp(KNEE, 0.4), s) + Vector((0, -0.06, 0))), size=(0.22, 0.2, 0.4), stiff=3.0),
            dict(co=tuple(mx(KNEE, s)), size=(0.16, 0.15, 0.15)),
            cap(mx(KNEE, s), mx(ANKLE, s), 0.14),
            dict(co=tuple(mx(KNEE.lerp(ANKLE, 0.3), s) + Vector((0, 0.08, 0))), size=(0.17, 0.17, 0.3), stiff=3.0),
            dict(type="BALL", co=tuple(mx(ANKLE, s)), r=0.11),
        ]
    ob = k.blob("TF_Body", coll, E, M["skin"], resolution=0.03)
    return ob


def hand(coll, s, M, scale=1.32):
    """Oversized nimble hand hanging down, palm toward the thigh, fingers a little curled."""
    parts = []
    w = mx(WRIST, s)
    fwd, inward = Vector((0, -1, 0)), Vector((-s, 0, 0))
    down = (mx(WRIST, s) - mx(ELBOW, s)).normalized().lerp(Vector((0, 0, -1)), 0.45).normalized()
    pc = w + down * 0.2
    parts.append(k.blob(f"TF_Palm{s}", coll, [
        dict(co=tuple(pc), size=(0.1, 0.17, 0.17)),
        dict(co=tuple(pc + down * 0.07), size=(0.09, 0.18, 0.11)),
        dict(co=tuple(pc + fwd * 0.13 + inward * 0.05), size=(0.08, 0.07, 0.1)),
    ], M["skin"], resolution=0.015))
    kn = pc + down * 0.15
    for i, (dy, L, r) in enumerate([(-0.11, 0.3, 0.05), (-0.035, 0.34, 0.052), (0.04, 0.32, 0.05), (0.11, 0.25, 0.044)]):
        b = kn + Vector((0, dy, 0))
        p1 = b + down * L * 0.42 + inward * 0.02
        p2 = p1 + down * L * 0.33 + inward * 0.05
        p3 = p2 + down * L * 0.22 + inward * 0.07
        parts.append(k.tube(f"TF_Finger{s}_{i}", coll, [b, p1, p2, p3], [r, r * 0.9, r * 0.78, r * 0.45], M["skin"],
                            res=6))
    tb = pc + fwd * 0.15 + inward * 0.05
    t1 = tb + fwd * 0.1 + down * 0.1 + inward * 0.03
    t2 = t1 + fwd * 0.04 + down * 0.1 + inward * 0.06
    parts.append(k.tube(f"TF_Thumb{s}", coll, [tb, t1, t2], [0.06, 0.05, 0.03], M["skin"], res=6))
    S = about(w, Matrix.Scale(scale, 3))
    transform(parts, S)
    return parts


# ------------------------------------------------------------------ head

def mouth_z(x):
    t = x / 0.3
    return -0.42 + 0.035 * t + 0.07 * t * t       # a lopsided smirk: the character's left corner rides higher


def head(coll, M):
    E = [
        dict(co=(0, 0.1, 0.15), size=(0.8, 0.78, 0.76)),
        dict(co=(0, -0.3, -0.18), size=(0.6, 0.5, 0.52)),
        dict(co=(0, -0.42, -0.56), size=(0.34, 0.3, 0.24)),
        dict(co=(0, -0.56, -0.72), size=(0.15, 0.13, 0.12)),             # pointed chin
        dict(co=(0, -0.68, -0.4), size=(0.34, 0.17, 0.12)),             # muzzle / lips
        k.capsule((0, -0.74, 0.04), (0, -1.02, -0.24), 0.075),           # long nose
        dict(type="BALL", co=(0, -1.04, -0.27), r=0.085),
        k.capsule((0, 0.05, -0.4), (0, 0.08, -0.85), 0.2),               # neck
    ]
    for s in (-1, 1):
        E += [
            dict(co=(s * 0.27, -0.72, 0.24), size=(0.22, 0.1, 0.075), rot=(0, -s * 14, 0)),   # brow ridge
            dict(co=(s * 0.42, -0.48, -0.08), size=(0.22, 0.2, 0.17)),                        # cheekbones
            dict(type="BALL", co=(s * 0.075, -0.93, -0.26), r=0.05),                         # nostril wings
            dict(type="BALL", co=(s * 0.3, -0.73, 0.06), r=0.1, neg=True),                   # eye sockets
            dict(co=(s * 0.74, 0.04, 0.02), size=(0.1, 0.14, 0.14)),                          # ear root
        ]
    ob = k.blob("TF_Head", coll, E, M["skin"], resolution=0.016)
    k.groove(ob, mouth_z, (-0.3, 0.3), width=0.055, depth=0.035, front_y=-0.5)
    k.push(ob, (0.3, -0.62, mouth_z(0.3) + 0.04), 0.07, 0.02)          # smirk cheek bunch
    k.push(ob, (0.32, -0.66, mouth_z(0.32)), 0.035, -0.02)             # dimple at the raised corner
    for s in (-1, 1):
        k.push(ob, (s * 0.1, -0.92, -0.29), 0.035, -0.025)             # nostrils
        k.push(ob, (s * 0.22, -0.74, -0.22), 0.09, -0.015)             # nasolabial fold
    k.push(ob, (0, -0.8, 0.3), 0.06, -0.012)                           # frown dent between brows

    def blush(p):
        q = p - HEAD_C
        nose = 0.16 - (q - Vector((0, -1.0, -0.24))).length
        cheeks = max(0.16 - (Vector((abs(q.x), q.y, q.z)) - Vector((0.42, -0.62, -0.2))).length, -1)
        return max(nose, cheeks * 0.6)
    return ob, blush


def ear(coll, s, M):
    base = Vector((s * 0.72, 0.06, 0.06))
    d = Vector((s * 1.0, 0.16, 0.5))
    o = k.leaf(f"TF_Ear{s}", coll, base, d, 1.5, 0.42, M["skin"], curl=0.05, fold=0.4, up=(0, -1, 0.2))
    o.modifiers["Solidify"].thickness = 0.06
    inner = k.leaf(f"TF_EarInner{s}", coll, base + Vector((s * 0.1, -0.05, 0.01)), d, 1.05, 0.26, M["ear_inner"],
                   curl=0.05, fold=0.3, up=(0, -1, 0.2))
    inner.modifiers["Solidify"].thickness = 0.02
    return [o, inner]


def eyes(coll, M):
    parts = []
    for s in (-1, 1):
        c = Vector((s * 0.3, -0.745, 0.06))
        look = Vector((-s * 0.05, -1, 0.02)).normalized()
        rot = look.to_track_quat("-Y", "Z")
        ball = k.sphere(f"TF_Eye{s}", coll, c, 0.13, M["eye_white"])
        ir = k.sphere(f"TF_Iris{s}", coll, c + look * 0.105, 0.092, M["iris"], scale=(1, 0.35, 1))
        pu = k.sphere(f"TF_Pupil{s}", coll, c + look * 0.125, 0.04, M["pupil"], scale=(1, 0.3, 1.15))
        gl = k.sphere(f"TF_Glint{s}", coll, c + look * 0.13 + Vector((-0.03, 0, 0.04)), 0.018, M["glint"],
                      scale=(1, 0.4, 1))
        for o in (ball, ir, pu, gl):
            o.rotation_mode = "QUATERNION"
            o.rotation_quaternion = rot
        lid = k._lid(f"TF_Lid{s}", coll, c, 0.142, rot, M["skin"], 0.33, -17 * s)
        low = k._lid(f"TF_LowLid{s}", coll, c, 0.138, rot, M["skin"], 0.16, 6 * s, lower=True)
        parts += [ball, ir, pu, gl, lid, low]
    return parts


def brows(coll, M):
    parts = []
    for s in (-1, 1):
        E = []
        for i, t in enumerate((0.0, 0.33, 0.66, 1.0)):
            x = s * (0.1 + 0.32 * t)
            z = 0.26 + 0.12 * t - (0.02 if s > 0 else 0.0) * (1 - t)
            E.append(dict(co=(x, -0.79 + 0.12 * t * t, z), size=(0.085, 0.05, 0.045 - 0.012 * t),
                          rot=(0, -s * (18 + 14 * t), 0)))
        parts.append(k.blob(f"TF_Brow{s}", coll, E, M["brow"], resolution=0.012))
    return parts


def hair(coll, M):
    rnd = random.Random(17)
    parts = []
    cap = k.blob("TF_HairCap", coll, [dict(co=(0, 0.14, 0.3), size=(0.86, 0.86, 0.68)),
                                      dict(co=(0, 0.4, -0.2), size=(0.78, 0.56, 0.68)),
                                      dict(co=(0, 0.3, 0.45), size=(0.9, 0.8, 0.55))], M["hair"], resolution=0.03)
    k.trim(cap, (0, -0.5, 0.42), Vector((0, -0.85, -0.55)).normalized(), cap=True)
    parts.append(cap)

    C = Vector((0, 0.15, 0.3))
    RX, RY, RZ = 0.9, 0.9, 0.72

    def on_cap(az, el, lift):
        a, e = math.radians(az), math.radians(el)
        d = Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e)))
        return C + Vector((d.x * RX, d.y * RY, d.z * RZ)) + d * lift, d

    def lock(name, az0, el0, az1, el1, r, flick=0.12, n=6):
        """A clump rooted near the crown that runs over the scalp from (az0, el0) to (az1, el1), then flicks out."""
        pts, rad = [], []
        for i in range(n):
            t = i / (n - 1)
            p, d = on_cap(az0 + (az1 - az0) * t, el0 + (el1 - el0) * t, r * 0.55 + flick * t ** 3)
            pts.append(p)
            rad.append(max(r * (1 - 0.85 * t ** 2.6), 0.01))
        end, d = pts[-1], (pts[-1] - pts[-2]).normalized()
        pts.append(end + d * r * 1.6 + Vector((0, 0, -0.05)))
        rad.append(0.006)
        parts.append(k.tube(name, coll, pts, rad, M["hair"], res=8))

    # bangs: from the crown forward over the forehead, sweeping to the character's left, ends above the brows
    for i, az in enumerate((-58, -38, -18, 2, 22, 42, 60)):
        lock(f"TF_Bang{i}", az * 0.3 - 10, 78, az + 12, 14 + rnd.uniform(-4, 6), 0.22 + rnd.uniform(-0.02, 0.02),
             flick=0.1)
    # sides: over and behind the ear roots
    for s in (-1, 1):
        for j, az in enumerate((70, 92, 114, 136)):
            lock(f"TF_Side{s}_{j}", s * (az - 40), 80, s * (az + rnd.uniform(-6, 6)), -8 - j * 6 + rnd.uniform(-4, 4),
                 0.25, flick=0.14)
    # back: layered down to the nape
    for i, az in enumerate((140, 154, 168, 182, 196, 210, 224, 147, 161, 175, 189, 203, 217)):
        el1 = -40 if i < 7 else -12
        lock(f"TF_Back{i}", az * 0.5 + rnd.uniform(-10, 10), 82, az + rnd.uniform(-5, 5), el1 + rnd.uniform(-5, 5),
             0.27, flick=0.14)
    # messy crown: short clumps flicking up and out
    for i in range(9):
        az = -160 + i * 40 + rnd.uniform(-10, 10)
        lock(f"TF_Top{i}", az + 180, 70, az, rnd.uniform(52, 64), rnd.uniform(0.2, 0.24), flick=0.2)
    return parts


# ------------------------------------------------------------------ clothes & props

def shirt(coll, src, M):
    parts = []

    def vneck(p):
        if p.y > -0.05:
            return p.z > 4.12
        return p.z > 3.38 + 1.9 * abs(p.x)
    torso = shell("TF_Shirt", coll, src, [(Vector((0, 0, 4.3)), Vector((0, 0, 1))),
                                         (Vector((0, 0, 2.55)), Vector((0, 0, -1))),
                                         (Vector((0.7, 0, 0)), Vector((1, 0, 0))),
                                         (Vector((-0.7, 0, 0)), Vector((-1, 0, 0)))],
                  0.075, 0.04, M["shirt"], delete_fn=vneck)
    displace(torso, "TF_ShirtFolds", "CLOUDS", 0.6, 0.03)
    parts.append(torso)
    for s in (-1, 1):
        sh, el = mx(SHOULDER, s), mx(ELBOW, s)
        d = (el - sh).normalized()
        end = sh.lerp(el, 0.82)
        sleeve = shell(f"TF_Sleeve{s}", coll, src,
                       [(end, d), (Vector((s * 0.52, 0, 0)), Vector((-s, 0, 0))),
                        (Vector((0, 0, 4.3)), Vector((0, 0, 1)))], 0.09, 0.035, M["shirt"])
        displace(sleeve, "TF_SleeveFolds", "CLOUDS", 0.4, 0.035)
        parts.append(sleeve)
        # rolled cuff: a fat soft ring around the arm at the sleeve end
        ring = k.torus(f"TF_Cuff{s}", coll, (0, 0, 0), 0.215, 0.065, M["shirt"])
        ring.rotation_mode = "QUATERNION"
        ring.rotation_quaternion = d.to_track_quat("Z", "Y")
        ring.location = end - d * 0.02
        parts.append(ring)
        # collar flaps folded open on the chest
        flap = k.leaf(f"TF_Collar{s}", coll, (s * 0.24, -0.3, 4.06), (-s * 0.28, -0.32, -1.0), 0.52, 0.17,
                      M["shirt"], curl=-0.05, fold=0.15, up=(0, -1, 0.1))
        flap.modifiers["Solidify"].thickness = 0.025
        parts.append(flap)
    band = k.tube("TF_CollarBand", coll, [(-0.3, -0.2, 4.1), (-0.24, 0.08, 4.2), (0, 0.2, 4.24), (0.24, 0.08, 4.2),
                                         (0.3, -0.2, 4.1)], [0.05, 0.055, 0.055, 0.055, 0.05], M["shirt"], res=8)
    parts.append(band)
    return parts


def trousers(coll, src, M):
    parts = []
    tr = shell("TF_Trousers", coll, src, [(Vector((0, 0, 2.82)), Vector((0, 0, 1))),
                                          (Vector((0, 0, 0.86)), Vector((0, 0, -1)))],
               0.1, 0.04, M["trousers"])
    attr(tr, "seam", lambda p: 0.012 - abs(p.y - 0.02) if abs(p.x) > 0.36 and p.z < 2.6 else -1)
    displace(tr, "TF_TrouserFolds", "CLOUDS", 0.55, 0.035)
    parts.append(tr)
    for s in (-1, 1):
        a = mx(KNEE.lerp(ANKLE, 0.48), s)
        c = Vector((a.x, a.y, 0.9))
        parts.append(k.torus(f"TF_TrouserCuff{s}", coll, c, (0.235, 0.23), 0.055, M["trousers"]))
    return parts


def shoe(coll, s, M):
    yaw = math.radians(s * 8)
    R = Matrix.Rotation(yaw, 3, "Z")
    heel = mx(ANKLE, s) + Vector((0, 0.1, -0.42))

    def P(x, y, z):
        return tuple(heel + R @ Vector((x * s, y, z)))
    upper = k.blob(f"TF_Shoe{s}", coll, [
        dict(co=P(0, 0.0, 0.2), size=(0.19, 0.2, 0.2)),
        dict(co=P(0, -0.32, 0.17), size=(0.21, 0.32, 0.17)),
        dict(co=P(0, -0.62, 0.13), size=(0.17, 0.2, 0.12)),
        dict(co=P(0, -0.78, 0.15), size=(0.08, 0.1, 0.07)),        # gently pointed, upturned toe
        dict(co=P(0, -0.05, 0.4), size=(0.17, 0.17, 0.24)),        # ankle (low boot shaft)
    ], M["shoe"], resolution=0.02)
    k.trim(upper, (0, 0, 0.0), (0, 0, -1), cap=True)
    sole = k.blob(f"TF_Sole{s}", coll, [
        dict(co=P(0, -0.05, 0.05), size=(0.2, 0.22, 0.07)),
        dict(co=P(0, -0.42, 0.05), size=(0.22, 0.4, 0.07)),
    ], M["belt"], resolution=0.02)
    k.trim(sole, (0, 0, 0.0), (0, 0, -1), cap=True)
    k.trim(sole, (0, 0, 0.08), (0, 0, 1), cap=True)
    fold = k.torus(f"TF_ShoeFold{s}", coll, P(0, -0.05, 0.6), (0.165, 0.165), 0.055, M["shoe"])
    return [upper, sole, fold]


def belt(coll, src, M):
    b = shell("TF_Belt", coll, src, [(Vector((0, 0, 2.86)), Vector((0, 0, 1))),
                                     (Vector((0, 0, 2.68)), Vector((0, 0, -1)))], 0.15, 0.035, M["belt"])
    p, n = surface(src, (0, 0, 2.77), (0, 1, 0))
    parts = [b]
    if p is not None:
        parts.append(k.torus("TF_Buckle", coll, p + n * 0.2, (0.1, 0.085), 0.022, M["gold"], rot=(90, 0, 0)))
        parts.append(k.box("TF_BeltTip", coll, p + n * 0.2 + Vector((0.16, -0.01, -0.02)), (0.2, 0.04, 0.13),
                           M["belt"], bevel=0.03, rot=(0, 12, 0), sub=1))
    return parts


def pouch(coll, src, M):
    """The single stolen-loot purse, on the character's RIGHT hip (-X), hanging from the belt, toward the front."""
    a = math.radians(-68)
    d = Vector((math.sin(a), -math.cos(a), 0))
    p, n = surface(src, Vector((0, 0, 2.5)) + d * 2, -d)
    c = p + n * 0.36 + Vector((0, 0, -0.08))
    sack = k.blob("TF_Pouch", coll, [
        dict(co=tuple(c), size=(0.26, 0.22, 0.22)),
        dict(co=tuple(c + Vector((0, 0, -0.1))), size=(0.28, 0.24, 0.17)),
        dict(co=tuple(c + Vector((0, 0, 0.2))), size=(0.13, 0.11, 0.09)),      # gathered neck
        dict(co=tuple(c + Vector((0, 0, 0.29))), size=(0.17, 0.14, 0.06)),     # ruffled lip
    ], M["pouch"], resolution=0.016)
    k.push(sack, tuple(c + Vector((0, 0, 0.31))), 0.1, -0.05)                 # open mouth dip
    tie = k.torus("TF_PouchTie", coll, c + Vector((0, 0, 0.2)), (0.135, 0.115), 0.025, M["belt"])
    strap = k.tube("TF_PouchStrap", coll, [p + n * 0.17 + Vector((0, 0, 0.25)), c + Vector((0, 0, 0.3)) + n * 0.03,
                                           c + Vector((0, 0, 0.2))], [0.028, 0.028, 0.028], M["belt"], res=6)
    knot = k.tube("TF_PouchKnot", coll, [c + Vector((0.1, -0.12, 0.2)), c + Vector((0.14, -0.16, 0.06)),
                                         c + Vector((0.12, -0.17, -0.02))], [0.025, 0.022, 0.01], M["belt"], res=6)
    coins = []
    for i, (dx, dy, tilt) in enumerate(((-0.05, 0.0, 25), (0.05, -0.03, -30), (0.0, 0.05, 10))):
        cn = k.torus(f"TF_Coin{i}", coll, c + Vector((dx, dy, 0.3 + 0.02 * i)), 0.045, 0.02, M["gold"],
                     rot=(tilt, 0, i * 40), scale=(1, 1, 0.9))
        disc = k.sphere(f"TF_CoinFace{i}", coll, c + Vector((dx, dy, 0.3 + 0.02 * i)), 0.05, M["gold"],
                        scale=(1, 1, 0.22), rot=(tilt, 0, i * 40), segs=16, rings=8)
        coins += [cn, disc]
    return [sack, tie, strap, knot] + coins


# ------------------------------------------------------------------ assembly

def build(colls, M):
    """colls: dict with 'body' and 'head' collections (one Roblox MeshPart each)."""
    cb, ch = colls["body"], colls["head"]
    src = body(cb, M)
    for s in (-1, 1):
        hand(cb, s, M)
    hp, blush = head(ch, M)
    head_parts = [hp]
    for s in (-1, 1):
        head_parts += ear(ch, s, M)
    head_parts += eyes(ch, M) + brows(ch, M) + hair(ch, M)
    # place the head, then scale it up around the chin/neck: a slightly oversized stylized head
    neck = Vector((0, -0.1, 4.25))
    HM = (about(neck, Matrix.Scale(HEAD_SCALE, 3)) @ Matrix.Translation(HEAD_C)
          @ Euler((math.radians(-3), 0, math.radians(2))).to_matrix().to_4x4())
    transform(head_parts, HM)
    bpy.context.view_layer.update()
    inv = HM.inverted()
    attr(hp, "blush", lambda p: blush(HEAD_C + inv @ p))

    def mouth_line(p):
        q = inv @ p
        if abs(q.x) > 0.31 or q.y > -0.5:
            return -1
        return 0.013 - abs(q.z - mouth_z(q.x)) - max(abs(q.x) - 0.27, 0) * 0.3
    attr(hp, "ink", mouth_line)
    shirt(cb, src, M)
    trousers(cb, src, M)
    belt(cb, src, M)
    pouch(cb, src, M)
    for s in (-1, 1):
        shoe(cb, s, M)
    return src
