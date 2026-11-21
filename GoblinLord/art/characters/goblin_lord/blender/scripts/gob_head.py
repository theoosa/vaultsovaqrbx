"""GoblinLord head: skull, face, eyes, ears, tusks, beard, hair, eyebrows and the horned warlord crown.
Head parts are built in head-local space (origin HEAD_C) and moved into place at the end."""
import math

import bpy
from mathutils import Euler, Matrix, Vector

import cuhkit as k
from gob_body import HEAD_C


def _place(objs, rot=(0, 0, 0)):
    bpy.context.view_layer.update()
    T = Matrix.Translation(HEAD_C) @ Euler([math.radians(a) for a in rot]).to_matrix().to_4x4()
    for o in objs:
        if o.parent is None:
            o.matrix_world = T @ o.matrix_world


def skull(name, coll, center, scale, mat, facing=(0, -1, 0), tilt=0.0):
    """A cartoon-realistic horned-goblin skull (used on the crown and the right pauldron)."""
    S = scale
    E = [
        dict(co=(0, 0.06 * S, 0.1 * S), size=(0.5 * S, 0.55 * S, 0.46 * S)),
        dict(co=(0, -0.3 * S, -0.14 * S), size=(0.38 * S, 0.3 * S, 0.3 * S)),
        dict(co=(0, -0.3 * S, -0.42 * S), size=(0.3 * S, 0.24 * S, 0.12 * S)),
    ]
    for s in (-1, 1):
        E += [dict(co=(s * 0.3 * S, -0.3 * S, -0.1 * S), size=(0.14 * S, 0.16 * S, 0.12 * S)),
              dict(type="BALL", co=(s * 0.17 * S, -0.48 * S, -0.04 * S), r=0.12 * S, neg=True)]
    E.append(dict(type="BALL", co=(0, -0.56 * S, -0.22 * S), r=0.07 * S, neg=True))
    ob = k.blob(name, coll, E, mat, resolution=0.012 * max(S, 0.4) / 0.4)
    k.groove(ob, lambda x: -0.32 * S, (-0.22 * S, 0.22 * S), width=0.03 * S, depth=0.03 * S, front_y=-0.35 * S)
    for i in range(-3, 4):
        k.push(ob, (i * 0.06 * S, -0.52 * S, -0.32 * S), 0.025 * S, -0.012 * S)   # tooth gaps
    ob.rotation_mode = "QUATERNION"
    ob.rotation_quaternion = Vector(facing).to_track_quat("-Y", "Z") @ Euler((math.radians(tilt), 0, 0)).to_quaternion()
    ob.location = center
    return ob


def mouth_z(x):
    return -0.335 - 0.05 * (x / 0.26) ** 2      # a scowl: corners pulled down


def head(coll, M):
    E = [
        dict(co=(0, 0.1, 0.2), size=(0.5, 0.55, 0.46)),
        dict(co=(0, 0.26, 0.02), size=(0.44, 0.38, 0.4)),
        dict(co=(0, -0.24, 0.0), size=(0.44, 0.34, 0.42)),
        k.capsule((-0.3, -0.48, 0.19), (0.3, -0.48, 0.19), 0.09),
        k.capsule((0, -0.56, 0.13), (0, -0.74, -0.08), 0.08),          # nose bridge
        dict(type="BALL", co=(0, -0.78, -0.11), r=0.105),               # bulbous tip
        dict(co=(0, -0.55, -0.26), size=(0.27, 0.16, 0.1)),             # upper lip / muzzle
        dict(co=(0, -0.2, -0.42), size=(0.47, 0.38, 0.22)),             # heavy jaw
        dict(co=(0, -0.55, -0.41), size=(0.29, 0.15, 0.1)),             # underbite lower lip
        dict(co=(0, -0.48, -0.55), size=(0.21, 0.15, 0.12)),            # chin
        k.capsule((0, 0.12, -0.3), (0, 0.18, -0.8), 0.3),               # neck
    ]
    for s in (-1, 1):
        E += [
            dict(co=(s * 0.2, -0.53, 0.22), size=(0.18, 0.1, 0.08), rot=(0, -s * 16, 0)),   # angry brow
            dict(co=(s * 0.3, -0.38, -0.03), size=(0.17, 0.14, 0.11)),                     # cheekbones
            dict(co=(s * 0.3, -0.3, -0.3), size=(0.2, 0.2, 0.18)),                         # jowls
            dict(co=(s * 0.36, -0.05, -0.32), size=(0.14, 0.2, 0.18)),                     # jaw corner
            dict(type="BALL", co=(s * 0.1, -0.68, -0.15), r=0.075),                        # nostril wings
            dict(type="BALL", co=(s * 0.19, -0.5, 0.06), r=0.07, neg=True),                # eye socket
            dict(co=(s * 0.45, 0.02, 0.04), size=(0.08, 0.12, 0.12)),                      # ear root
        ]
    ob = k.blob("GL_Head", coll, E, M["skin"], resolution=0.016)
    k.groove(ob, mouth_z, (-0.26, 0.26), width=0.03, depth=0.035, front_y=-0.42, lip=0.008)
    for s in (-1, 1):
        k.push(ob, (s * 0.11, -0.72, -0.2), 0.04, -0.03)                 # nostrils
        k.push(ob, (s * 0.2, -0.6, -0.2), 0.09, -0.018)                  # nasolabial fold
        k.push(ob, (s * 0.2, -0.56, -0.05), 0.08, 0.014)                 # under-eye bags
        k.push(ob, (s * 0.05, -0.6, 0.27), 0.05, -0.015)                 # frown furrow
    k.push(ob, (0, -0.62, 0.3), 0.06, -0.01)
    for z0, amp in ((0.33, 0.012), (0.39, 0.016), (0.45, 0.012)):        # forehead furrows
        k.groove(ob, lambda x, z0=z0, amp=amp: z0 + amp * math.cos(x * 9), (-0.3, 0.3), width=0.022, depth=0.009,
                 front_y=-0.3)
    for s in (-1, 1):                                                      # crow's feet
        for i, dz in enumerate((-0.03, 0.0, 0.03)):
            k.push(ob, (s * 0.33, -0.44, 0.05 + dz), 0.03, -0.007)
    return ob


def ear(coll, s, M):
    base = Vector((s * 0.42, 0.06, 0.06))
    direction = Vector((s * 1.0, 0.32, 0.42))
    o = k.leaf(f"GL_Ear{s}", coll, base, direction, 1.15, 0.17, M["skin"], curl=0.06, fold=0.45,
               up=(0, -1, 0.3))
    o.modifiers["Solidify"].thickness = 0.05
    inner = k.leaf(f"GL_EarIn{s}", coll, base + Vector((s * 0.08, -0.04, 0.02)), direction, 0.8, 0.1,
                   M["skin"], curl=0.06, fold=0.3, up=(0, -1, 0.3))
    inner.modifiers["Solidify"].thickness = 0.02
    return [o, inner]


def eyes(coll, M):
    parts = []
    for s in (-1, 1):
        parts += k.eye("GL", coll, (s * 0.19, -0.515, 0.055), 0.062, look=(s * 0.03, -1, 0.04),
                       iris="#c88a1c", iris_size=0.66, pupil_size=0.42, white="#c9b98a", lid=M["skin"],
                       lid_close=0.42, lid_tilt=-14, lower_lid=0.2, side=s, highlight=False)
    return parts


def tusks(coll, M):
    parts = []
    for s in (-1, 1):
        parts.append(k.tube(f"GL_Tusk{s}", coll,
                            [(s * 0.16, -0.56, -0.42), (s * 0.19, -0.64, -0.3), (s * 0.23, -0.68, -0.16),
                             (s * 0.28, -0.66, -0.04)], [0.048, 0.04, 0.022, 0.003], M["bone"], res=8))
        for i, x in enumerate((0.05, 0.1)):
            parts.append(k.tube(f"GL_Tooth{s}_{i}", coll,
                                [(s * x, -0.6, -0.39), (s * x, -0.63, -0.33), (s * x, -0.635, -0.3)],
                                [0.022, 0.014, 0.002], M["bone"], res=6))
    return parts


def beard(coll, M):
    E = [
        dict(co=(0, -0.5, -0.66), size=(0.3, 0.2, 0.2)),
        dict(co=(0, -0.44, -0.92), size=(0.3, 0.2, 0.24)),
        dict(co=(0, -0.38, -1.16), size=(0.21, 0.15, 0.2)),
        dict(co=(0, -0.34, -1.34), size=(0.11, 0.09, 0.12)),
        dict(co=(0, -0.2, -0.75), size=(0.36, 0.25, 0.3)),                     # under-jaw fill
    ]
    for s in (-1, 1):
        E += [
            dict(co=(s * 0.47, -0.08, -0.18), size=(0.09, 0.2, 0.3)),           # mutton chops along the jaw
            dict(co=(s * 0.45, -0.25, -0.42), size=(0.13, 0.22, 0.26)),
            dict(co=(s * 0.3, -0.44, -0.62), size=(0.18, 0.18, 0.28)),
            # moustache: grows from under the nose, sweeps past the mouth corners into the beard
            dict(co=(s * 0.1, -0.71, -0.25), size=(0.12, 0.07, 0.05), rot=(0, -s * 18, 0)),
            dict(co=(s * 0.2, -0.67, -0.31), size=(0.08, 0.07, 0.07), rot=(0, -s * 30, 0)),
            dict(co=(s * 0.28, -0.6, -0.42), size=(0.07, 0.07, 0.1), rot=(0, -s * 20, 0)),
            dict(co=(s * 0.31, -0.55, -0.55), size=(0.07, 0.07, 0.1)),
        ]
    b = k.blob("GL_Beard", coll, E, M["hair"], resolution=0.02)
    parts = [b]
    for s in (-1, 1):   # bushy eyebrows that flare up and out (scowl)
        brow = k.blob(f"GL_Brow{s}", coll, [
            dict(co=(s * 0.1, -0.645, 0.2), size=(0.065, 0.045, 0.03), rot=(0, -s * 10, 0)),
            dict(co=(s * 0.2, -0.635, 0.23), size=(0.075, 0.05, 0.035), rot=(0, -s * 20, 0)),
            dict(co=(s * 0.3, -0.575, 0.27), size=(0.065, 0.045, 0.032), rot=(0, -s * 32, 0)),
            dict(co=(s * 0.38, -0.5, 0.32), size=(0.045, 0.035, 0.025), rot=(0, -s * 45, 0)),
        ], M["hair"], resolution=0.01)
        parts.append(brow)
    hair = k.blob("GL_Hair", coll, [
        dict(co=(0, 0.28, 0.12), size=(0.48, 0.38, 0.42)),
        dict(co=(0, 0.42, -0.25), size=(0.42, 0.22, 0.4)),
        dict(co=(0, 0.46, -0.62), size=(0.36, 0.18, 0.3)),
        dict(co=(-0.3, 0.32, -0.3), size=(0.18, 0.2, 0.32)),
        dict(co=(0.3, 0.32, -0.3), size=(0.18, 0.2, 0.32)),
    ], M["hair"], resolution=0.024)
    k.trim(hair, (0, 0.0, 0.0), Vector((0, -1, 0.15)).normalized())
    parts.append(hair)
    for o in (b, hair):
        tex = bpy.data.textures.get("GL_Strands") or bpy.data.textures.new("GL_Strands", "CLOUDS")
        tex.noise_scale = 0.05
        tex.noise_depth = 3
        d = o.modifiers.new("Strands", "DISPLACE")
        d.texture = tex
        d.strength = 0.03
        d.mid_level = 0.5
    return parts


def crown(coll, M):
    parts = []
    band = k.torus("GL_CrownBand", coll, (0, 0.04, 0.4), (0.47, 0.52), 0.055, M["bronze"], rot=(-8, 0, 0),
                   scale=(1, 1, 1.6))
    parts.append(band)
    rim = k.torus("GL_CrownRim", coll, (0, 0.035, 0.32), (0.49, 0.54), 0.03, M["bronze"], rot=(-8, 0, 0))
    parts.append(rim)
    spikes = [(-72, 0.36), (-52, 0.46), (-26, 0.34), (0, 0.6), (26, 0.34), (52, 0.46), (72, 0.36),
              (115, 0.22), (150, 0.2), (180, 0.22), (-150, 0.2), (-115, 0.22)]
    for i, (ang, h) in enumerate(spikes):
        a = math.radians(ang)
        d = Vector((math.sin(a), -math.cos(a), 0))
        base = Vector((0, 0.04, 0.46)) + Vector((d.x * 0.5, d.y * 0.55, 0)) + Vector((0, 0, -d.y * 0.05))
        out = d * 0.06
        pts = [base, base + Vector((0, 0, h * 0.4)) + out, base + Vector((0, 0, h * 0.75)) + out * 1.6,
               base + Vector((0, 0, h)) + out * 2.6 + Vector((0, -0.02, 0))]
        r = 0.075 if h > 0.3 else 0.055
        parts.append(k.tube(f"GL_CrownHorn{i}", coll, pts, [r, r * 0.75, r * 0.4, 0.004], M["bone"], res=8))
        parts.append(k.sphere(f"GL_CrownStud{i}", coll, base + d * 0.03, r * 1.1, M["bronze"], scale=(1, 1, 0.6),
                              segs=16, rings=10))
    parts.append(skull("GL_CrownSkull", coll, Vector((0, -0.6, 0.42)), 0.2, M["bone"], tilt=-8))
    return parts


def build(coll, M):
    parts = [head(coll, M)]
    for s in (-1, 1):
        parts += ear(coll, s, M)
    parts += eyes(coll, M) + tusks(coll, M) + beard(coll, M) + crown(coll, M)
    _place(parts, rot=(-4, 0, 0))
    return parts
