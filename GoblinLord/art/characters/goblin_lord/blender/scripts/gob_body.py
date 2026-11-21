"""GoblinLord anatomy: body, hands, feet. Units are studs, the model stands on z = 0 and faces -Y.
Its left side is +X. Total height is about 7 studs (a boss next to a ~5 stud player)."""
import math

import bpy
from mathutils import Matrix, Vector

import cuhkit as k

# skeleton landmarks (left side, mirrored with s = +-1)
SHOULDER = Vector((1.0, 0.02, 4.72))
ELBOW = Vector((1.42, 0.1, 3.86))
WRIST = Vector((1.74, -0.02, 3.02))
HIP = Vector((0.46, 0.02, 2.86))
KNEE = Vector((0.6, -0.1, 1.58))
ANKLE = Vector((0.64, 0.04, 0.36))
HEAD_C = Vector((0.0, -0.16, 5.78))


def m(v, s):
    return Vector((v.x * s, v.y, v.z))


def body(coll, mat):
    E = []
    cap = k.capsule
    # torso: heavy chest, pot belly, broad back
    E += [
        dict(co=(0, 0.02, 4.32), size=(0.8, 0.52, 0.58)),
        dict(co=(0, 0.16, 4.62), size=(0.78, 0.46, 0.42)),
        dict(co=(0, -0.12, 3.6), size=(0.72, 0.6, 0.56)),
        dict(co=(0, 0.0, 3.05), size=(0.68, 0.48, 0.42)),
        cap((0, 0.1, 4.85), (0, -0.04, 5.42), 0.33),
    ]
    for s in (-1, 1):
        E += [
            dict(co=(s * 0.4, -0.38, 4.42), size=(0.4, 0.2, 0.3), rot=(0, s * 12, 0)),     # pecs
            dict(co=(s * 0.42, 0.1, 4.98), size=(0.38, 0.28, 0.2), rot=(0, s * -22, 0)),   # traps
            dict(co=(s * 0.55, 0.3, 4.25), size=(0.3, 0.26, 0.5)),                        # lats
            dict(co=(s * 0.34, 0.36, 2.92), size=(0.34, 0.26, 0.34)),                     # glutes
            dict(co=(s * 0.62, -0.1, 3.4), size=(0.26, 0.4, 0.42)),                       # love handles
            # shoulder + arm
            dict(co=tuple(m(SHOULDER, s) + Vector((s * 0.05, 0, 0.04))), size=(0.4, 0.38, 0.38)),
            cap(m(SHOULDER, s), m(ELBOW, s), 0.25),
            dict(co=tuple(m(SHOULDER.lerp(ELBOW, 0.5), s) + Vector((0, -0.14, 0))), size=(0.24, 0.22, 0.36),
                 rot=(0, s * -25, 0)),                                                     # biceps
            dict(co=tuple(m(SHOULDER.lerp(ELBOW, 0.45), s) + Vector((0, 0.14, 0))), size=(0.24, 0.22, 0.38),
                 rot=(0, s * -25, 0)),                                                     # triceps
            cap(m(ELBOW, s), m(WRIST, s), 0.2),
            dict(co=tuple(m(ELBOW.lerp(WRIST, 0.3), s)), size=(0.27, 0.26, 0.34), rot=(0, s * -20, 0), stiff=3.0),
            dict(type="BALL", co=tuple(m(WRIST, s)), r=0.15),
            # leg
            cap(m(HIP, s), m(KNEE, s), 0.4),
            dict(co=tuple(m(HIP.lerp(KNEE, 0.45), s) + Vector((0, -0.16, 0))), size=(0.38, 0.32, 0.54), stiff=3.0),
            dict(co=tuple(m(KNEE, s) + Vector((0, -0.12, 0))), size=(0.22, 0.17, 0.2), stiff=3.0),
            cap(m(KNEE, s), m(ANKLE, s), 0.24),
            dict(co=tuple(m(KNEE.lerp(ANKLE, 0.3), s) + Vector((0, 0.18, 0))), size=(0.3, 0.3, 0.44), stiff=3.0),
            dict(type="BALL", co=tuple(m(ANKLE, s)), r=0.15),
        ]
    ob = k.blob("GL_Body", coll, E, mat, resolution=0.04)
    for s in (-1, 1):
        k.push(ob, (0, -0.72, 3.85), 0.35, -0.03)                 # navel line softness
        k.push(ob, (s * 0.22, -0.66, 3.75), 0.28, 0.025)          # abdominal mass
        k.push(ob, (s * 0.42, -0.56, 4.24), 0.22, -0.03)          # under-pec crease
    k.push(ob, (0, -0.8, 3.62), 0.06, -0.04)                      # navel
    return ob


def hand(coll, s, skin, nail):
    """Big clawed hand hanging down, palm toward the thigh, slightly curled."""
    parts = []
    w = m(WRIST, s)
    fwd = Vector((0, -1, 0))
    inward = Vector((-s, 0, 0))
    down = (m(WRIST, s) - m(ELBOW, s)).normalized().lerp(Vector((0, 0, -1)), 0.5).normalized()
    palm_c = w + down * 0.22 + inward * 0.02
    palm = k.blob(f"GL_Palm{s}", coll, [
        dict(co=tuple(palm_c), size=(0.11, 0.2, 0.2)),
        dict(co=tuple(palm_c + down * 0.08 + inward * 0.02), size=(0.1, 0.21, 0.13)),
        dict(co=tuple(palm_c + fwd * 0.15 + inward * 0.06), size=(0.09, 0.08, 0.12)),   # thumb pad
    ], skin, resolution=0.018)
    parts.append(palm)
    knuckle = palm_c + down * 0.18
    fingers = [(-0.13, 0.32, 0.058), (-0.045, 0.36, 0.06), (0.04, 0.34, 0.056), (0.12, 0.27, 0.05)]
    for i, (dy, length, r) in enumerate(fingers):
        base = knuckle + Vector((0, dy, 0))
        p1 = base + down * length * 0.42 + inward * 0.03
        p2 = p1 + down * length * 0.33 + inward * 0.06
        p3 = p2 + down * length * 0.22 + inward * 0.08
        parts.append(k.tube(f"GL_Finger{s}_{i}", coll, [base, p1, p2, p3], [r, r * 0.92, r * 0.8, r * 0.62],
                            skin, res=6))
        tip_dir = (p3 - p2).normalized()
        nail_o = k.sphere(f"GL_Nail{s}_{i}", coll, p3 + tip_dir * 0.02 - inward * r * 0.35, r * 0.62, nail,
                          scale=(0.75, 0.75, 1.6), segs=16, rings=10)
        nail_o.rotation_mode = "QUATERNION"
        nail_o.rotation_quaternion = tip_dir.to_track_quat("Z", "Y")
        parts.append(nail_o)
    tb = palm_c + fwd * 0.17 + inward * 0.06
    t1 = tb + fwd * 0.12 + down * 0.1 + inward * 0.04
    t2 = t1 + fwd * 0.05 + down * 0.12 + inward * 0.07
    parts.append(k.tube(f"GL_Thumb{s}", coll, [tb, t1, t2], [0.07, 0.06, 0.048], skin, res=6))
    tn = k.sphere(f"GL_NailT{s}", coll, t2 + (t2 - t1).normalized() * 0.02, 0.03, nail, scale=(0.8, 0.8, 1.6),
                  segs=16, rings=10)
    tn.rotation_mode = "QUATERNION"
    tn.rotation_quaternion = (t2 - t1).normalized().to_track_quat("Z", "Y")
    parts.append(tn)
    return parts


def foot(coll, s, skin, nail):
    yaw = math.radians(s * 9)
    R = Matrix.Rotation(yaw, 3, "Z")
    heel = m(ANKLE, s) + Vector((0, 0.1, -0.36))

    def P(x, y, z):
        return tuple(heel + R @ Vector((x * s, y, z)))
    E = [
        dict(co=P(0, 0.0, 0.17), size=(0.2, 0.22, 0.18)),               # heel
        dict(co=P(0.0, -0.32, 0.17), size=(0.26, 0.4, 0.17)),          # arch / instep
        dict(co=P(0.02, -0.62, 0.12), size=(0.3, 0.2, 0.12)),          # ball of the foot
        dict(co=P(0, -0.1, 0.32), size=(0.2, 0.2, 0.16)),               # ankle fill
    ]
    ft = k.blob(f"GL_Foot{s}", coll, E, skin, resolution=0.02)
    k.trim(ft, (0, 0, 0.0), (0, 0, -1), cap=True)
    parts = [ft]
    toes = [(-0.16, -0.86, 0.085, 0.2), (-0.05, -0.84, 0.068, 0.17), (0.05, -0.8, 0.062, 0.15),
            (0.13, -0.76, 0.056, 0.13), (0.2, -0.7, 0.05, 0.11)]
    for i, (x, y, r, L) in enumerate(toes):
        a = Vector(P(x, y + L * 0.6, r + 0.02))
        b = Vector(P(x * 1.05, y, r * 0.9 + 0.005))
        t = k.blob(f"GL_Toe{s}_{i}", coll, [k.capsule(a, b, r)], skin, resolution=0.012)
        parts.append(t)
        tip = Vector(P(x * 1.05, y - r * 0.6, r * 1.15))
        nl = k.sphere(f"GL_ToeNail{s}_{i}", coll, tip, r * 0.62, nail, scale=(1.0, 1.1, 0.45), segs=16, rings=10)
        nl.rotation_euler = (math.radians(-15), 0, yaw)
        parts.append(nl)
    return parts


def scale_about(objs, pivot, f):
    bpy.context.view_layer.update()
    p = Vector(pivot)
    T = Matrix.Translation(p) @ Matrix.Scale(f, 4) @ Matrix.Translation(-p)
    for o in objs:
        o.matrix_world = T @ o.matrix_world


HAND_SCALE = 1.6
FOOT_SCALE = 1.3


def build(coll, M):
    parts = [body(coll, M["skin"])]
    for s in (-1, 1):
        hp = hand(coll, s, M["skin"], M["nail"])
        scale_about(hp, m(WRIST, s), HAND_SCALE)
        fp = foot(coll, s, M["skin"], M["nail"])
        scale_about(fp, m(ANKLE, s) + Vector((0, 0.1, -0.36)), FOOT_SCALE)
        parts += hp + fp
    return parts
