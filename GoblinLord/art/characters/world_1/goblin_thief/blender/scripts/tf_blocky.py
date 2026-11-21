"""GoblinThief v2 — BLOCKY + STYLIZED + HAND-PAINTED + CARTOONISH (Sovaq Studios definitive look).

Same character, same parts, same collections and pipeline as v1 (tf_model.py), rebuilt with chunky rounded-square
shapes: rounded boxes (bevelled, softened) fused by a voxel remesh into one clean body surface, a soft-cube head
with blocky nose, cheeks and chin, a narrowed annoyed scowl with a crooked smirk, triangular-prism ears and a few
smooth, slightly blocky hair clumps. Clothes still hug the body (shells), so they inherit the blocky forms.
The pouch stays on the character's RIGHT hip (-X), as decided with the concept.
Units: studs, stands on z = 0, faces -Y, its left is +X. Final size is set in Studio (1.3 x player height).
"""
import math

import bmesh
import bpy
from mathutils import Euler, Matrix, Vector

import cuhkit as k
from tf_common import about, attr, shell, surface, transform

HEAD_C = Vector((0.0, -0.05, 4.95))
HAIR_SUBDIV = 2          # v3 (Roblox) sets 1 for blockier clumps
SHOULDER = Vector((0.7, 0.0, 3.6))
ELBOW = Vector((1.07, 0.0, 2.92))
WRIST = Vector((1.38, -0.02, 2.26))
HIP = Vector((0.29, 0.0, 2.2))
KNEE = Vector((0.31, 0.0, 1.28))
ANKLE = Vector((0.32, 0.02, 0.55))


def mx(v, s):
    return Vector((v.x * s, v.y, v.z))


def rbox(name, coll, center, dims, mat, bevel=0.1, quat=None, euler=(0, 0, 0), sub=1):
    """Rounded box: flat faces, softened bevelled corners."""
    o = k.box(name, coll, Vector(center), dims, mat, bevel=bevel, rot=euler, sub=sub)
    if quat is not None:
        o.rotation_mode = "QUATERNION"
        o.rotation_quaternion = quat
    return o


def seg(name, coll, p0, p1, w, d, mat, bevel=0.08, extra=0.1):
    p0, p1 = Vector(p0), Vector(p1)
    v = p1 - p0
    return rbox(name, coll, (p0 + p1) / 2, (w, d, v.length + extra), mat, bevel,
                quat=v.normalized().to_track_quat("Z", "Y"))


def fuse(objs, name, voxel):
    """Apply modifiers, join, voxel-remesh into one clean manifold surface."""
    bpy.context.view_layer.update()
    for o in objs:
        k.apply_modifiers(o)
        o.data.transform(o.matrix_world)
        o.matrix_world = Matrix.Identity(4)
    keep = objs[0]
    with bpy.context.temp_override(active_object=keep, object=keep, selected_objects=objs,
                                   selected_editable_objects=objs):
        bpy.ops.object.join()
    keep.name = keep.data.name = name
    r = keep.modifiers.new("Remesh", "REMESH")
    r.mode = "VOXEL"
    r.voxel_size = voxel
    k.apply_modifiers(keep)
    return k.smooth(keep)


# ------------------------------------------------------------------ body

def body(coll, M):
    sk = M["skin"]
    parts = [
        rbox("b_pelvis", coll, (0, 0.0, 2.35), (1.0, 0.62, 0.62), sk, 0.18),
        rbox("b_belly", coll, (0, -0.02, 2.86), (0.96, 0.62, 0.72), sk, 0.2),
        rbox("b_chest", coll, (0, 0.0, 3.38), (1.18, 0.66, 0.86), sk, 0.22),
        rbox("b_neck", coll, (0, 0.02, 3.98), (0.46, 0.44, 0.5), sk, 0.12),
    ]
    for s in (-1, 1):
        parts += [
            rbox(f"b_sh{s}", coll, mx(SHOULDER, s) + Vector((s * 0.02, 0, 0.02)), (0.38, 0.4, 0.36), sk, 0.14),
            seg(f"b_ua{s}", coll, mx(SHOULDER, s), mx(ELBOW, s), 0.3, 0.32, sk),
            seg(f"b_fa{s}", coll, mx(ELBOW, s), mx(WRIST, s), 0.28, 0.3, sk),
            seg(f"b_th{s}", coll, mx(HIP, s), mx(KNEE, s), 0.42, 0.44, sk, 0.1),
            seg(f"b_sh_{s}", coll, mx(KNEE, s), mx(ANKLE, s), 0.32, 0.34, sk, 0.08),
        ]
    return fuse(parts, "TF_Body", 0.028)


def hand(coll, s, M):
    """Chunky mitten-like hand: block palm, four stubby fingers, a thumb. Slightly oversized."""
    sk = M["skin"]
    w = mx(WRIST, s)
    down = (mx(WRIST, s) - mx(ELBOW, s)).normalized().lerp(Vector((0, 0, -1)), 0.5).normalized()
    q = down.to_track_quat("-Z", "Y")
    R = q.to_matrix()
    pc = w + down * 0.2
    parts = [rbox(f"TF_Palm{s}", coll, pc, (0.2, 0.38, 0.36), sk, 0.08, quat=q)]
    for i, dy in enumerate((-0.135, -0.045, 0.045, 0.135)):
        L = 0.24 if i in (1, 2) else 0.2
        base = pc + R @ Vector((0, dy, -0.18))
        tip = base + down * L + R @ Vector((-s * 0.06, 0, 0))
        parts.append(seg(f"TF_Finger{s}_{i}", coll, base, tip, 0.1, 0.085, sk, 0.035, extra=0.04))
    tb = pc + R @ Vector((-s * 0.06, -0.2, 0.02))
    parts.append(seg(f"TF_Thumb{s}", coll, tb, tb + R @ Vector((-s * 0.1, -0.12, -0.14)), 0.11, 0.1, sk, 0.04))
    return parts


def boot(coll, s, M):
    sh, so = M["shoe"], M["belt"]
    yaw = math.radians(s * 6)
    R = Matrix.Rotation(yaw, 3, "Z")
    base = mx(ANKLE, s) + Vector((0, 0.0, -0.55))

    def P(x, y, z):
        return base + R @ Vector((x * s, y, z))
    e = Euler((0, 0, yaw))
    return [
        rbox(f"TF_BootFoot{s}", coll, P(0, -0.16, 0.2), (0.46, 0.8, 0.36), sh, 0.13, euler=(0, 0, math.degrees(yaw))),
        rbox(f"TF_BootToe{s}", coll, P(0, -0.52, 0.2), (0.4, 0.26, 0.28), sh, 0.11,
             euler=(14, 0, math.degrees(yaw))),
        rbox(f"TF_BootShaft{s}", coll, P(0, 0.02, 0.48), (0.42, 0.44, 0.44), sh, 0.12),
        rbox(f"TF_BootCuff{s}", coll, P(0, 0.02, 0.72), (0.5, 0.52, 0.14), sh, 0.06),
        rbox(f"TF_Sole{s}", coll, P(0, -0.18, 0.04), (0.48, 0.88, 0.08), so, 0.03, euler=(0, 0, math.degrees(yaw))),
    ]


# ------------------------------------------------------------------ head (built in head-local space)

def smirk_z(x):
    """Crooked smirk: flat on the character's right, pulled up on its left (+X)."""
    t = x / 0.3
    return -0.47 + (0.17 * t * t if x > 0 else 0.02 * t)


def head(coll, M):
    sk = M["skin"]
    parts = [
        rbox("h_skull", coll, (0, 0.04, 0.12), (1.72, 1.48, 1.5), sk, 0.42, sub=2),
        rbox("h_jaw", coll, (0, -0.2, -0.5), (1.24, 1.0, 0.6), sk, 0.26, sub=2),
        rbox("h_chin", coll, (0.03, -0.44, -0.72), (0.62, 0.48, 0.32), sk, 0.14, sub=2),
        rbox("h_brow", coll, (0, -0.66, 0.24), (1.3, 0.3, 0.2), sk, 0.09, sub=1),
        rbox("h_nose", coll, (0, -0.9, -0.1), (0.24, 0.5, 0.24), sk, 0.09, euler=(-28, 0, 0), sub=1),
        rbox("h_nosetip", coll, (0, -1.1, -0.24), (0.26, 0.2, 0.2), sk, 0.08, sub=1),
        rbox("h_cheekL", coll, (0.47, -0.58, -0.26), (0.4, 0.3, 0.3), sk, 0.12, sub=1),   # raised smirk cheek
        rbox("h_cheekR", coll, (-0.47, -0.56, -0.32), (0.38, 0.28, 0.26), sk, 0.12, sub=1),
    ]
    ob = fuse(parts, "TF_Head", 0.022)
    # crooked smirk crease + dimple at the raised corner
    k.groove(ob, smirk_z, (-0.3, 0.32), width=0.05, depth=0.03, front_y=-0.6)
    k.push(ob, (0.34, -0.7, smirk_z(0.32) + 0.01), 0.06, -0.03)
    k.push(ob, (0.36, -0.68, smirk_z(0.32) + 0.09), 0.12, 0.03)   # cheek bunches up over the smirk
    for s in (-1, 1):
        k.push(ob, (s * 0.08, -1.18, -0.3), 0.04, -0.03)       # nostrils
    return ob


def head_attrs(ob, inv):
    def ink(p):
        q = inv @ p
        if q.y > -0.55 or not -0.31 < q.x < 0.35:
            return -1.0
        return 0.02 - abs(q.z - smirk_z(q.x)) - max(abs(q.x) - 0.28, 0) * 0.5

    def blush(p):
        q = inv @ p
        nose = 0.22 - (q - Vector((0, -1.1, -0.24))).length
        ch = max(0.2 - (Vector((abs(q.x), q.y, q.z)) - Vector((0.47, -0.7, -0.28))).length, -1) * 0.6
        return max(nose, ch)
    attr(ob, "ink", ink)
    attr(ob, "blush", blush)


def ear(coll, s, M):
    """Triangular prism ear, bevelled, sweeping out and up; flat warm inner panel."""
    def prism(name, pts, thick, mat, y_off=0.0):
        me = bpy.data.meshes.new(name)
        bm = bmesh.new()
        f = [bm.verts.new(Vector(p) + Vector((0, y_off - thick / 2, 0))) for p in pts]
        b = [bm.verts.new(Vector(p) + Vector((0, y_off + thick / 2, 0))) for p in pts]
        bm.faces.new(f[::-1])
        bm.faces.new(b)
        n = len(pts)
        for i in range(n):
            j = (i + 1) % n
            bm.faces.new((f[i], f[j], b[j], b[i]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
        bm.normal_update()
        bm.to_mesh(me)
        bm.free()
        o = bpy.data.objects.new(name, me)
        coll.objects.link(o)
        me.materials.append(mat)
        bv = o.modifiers.new("Bevel", "BEVEL")
        bv.width = min(0.035, thick * 0.4)
        bv.segments = 3
        k.subdivide(o, 1)
        return k.smooth(o)
    outer = [(s * 0.7, 0.05, 0.5), (s * 1.3, 0.1, 0.58), (s * 2.05, 0.2, 0.82), (s * 1.45, 0.12, 0.0),
             (s * 0.7, 0.05, -0.28)]
    inner = [(s * 0.86, 0.0, 0.36), (s * 1.32, 0.05, 0.44), (s * 1.82, 0.12, 0.68), (s * 1.38, 0.05, 0.08),
             (s * 0.86, 0.0, -0.14)]
    return [prism(f"TF_Ear{s}", outer, 0.16, M["skin"]), prism(f"TF_EarInner{s}", inner, 0.03, M["ear_inner"],
                                                                y_off=-0.085)]


def face(coll, ob, M):
    """Narrowed, mischievous eyes under heavy lids, low angry brows — annoyed and scheming."""
    parts = []
    for s in (-1, 1):
        p, n = surface(ob, (s * 0.36, 0, 0.03), (0, 1, 0))
        c = p + Vector((0, 0.06, 0))
        tilt = -s * 18                               # inner corners lower: scowl (+Y rotation lowers +X)
        e = Euler((0, math.radians(tilt), 0))
        white = k.sphere(f"TF_Eye{s}", coll, c, 0.24, M["eye_white"], scale=(1.0, 0.45, 0.62), segs=24, rings=16)
        white.rotation_euler = e
        iris = k.sphere(f"TF_Iris{s}", coll, c + Vector((-s * 0.035, -0.088, -0.02)), 0.12, M["iris"],
                        scale=(1, 0.3, 1), segs=20, rings=12)
        pupil = k.sphere(f"TF_Pupil{s}", coll, c + Vector((-s * 0.035, -0.115, -0.02)), 0.055, M["pupil"],
                         scale=(1, 0.3, 1.2), segs=16, rings=10)
        glint = k.sphere(f"TF_Glint{s}", coll, c + Vector((-s * 0.06, -0.125, 0.03)), 0.025, M["glint"],
                         scale=(1, 0.4, 1), segs=12, rings=8)
        lid = rbox(f"TF_Lid{s}", coll, c + Vector((0, -0.06, 0.1)), (0.56, 0.22, 0.15), M["skin"], 0.06,
                   euler=(0, tilt, 0))
        low = rbox(f"TF_LowLid{s}", coll, c + Vector((0, -0.05, -0.12)), (0.5, 0.17, 0.07), M["skin"], 0.03,
                   euler=(0, s * 6, 0))
        brow = rbox(f"TF_Brow{s}", coll, c + Vector((s * 0.03, -0.12, 0.2)), (0.58, 0.18, 0.15), M["brow"], 0.05,
                    euler=(0, -s * 24, 0))
        parts += [white, iris, pupil, glint, lid, low, brow]
    fang = rbox("TF_Fang", coll, (0.2, -0.7, smirk_z(0.2) - 0.02), (0.07, 0.06, 0.11), M["teeth"], 0.025,
                euler=(0, 0, 0))
    parts.append(fang)
    return parts


def hair(coll, ob, M):
    """A few smooth, slightly blocky clumps flowing from the crown; a thin scalp shell fills the gaps."""
    parts = []
    scalp = shell("TF_HairCap", coll, ob, [(Vector((0, 0, -0.5)), Vector((0, 0, -1))),
                                           (Vector((0, -0.45, 0.42)), Vector((0, -0.8, -0.6)))],
                  0.05, 0.05, M["hair"])
    parts.append(scalp)
    C = Vector((0, 0.04, 0.1))

    def on_head(az, el, lift):
        a, e = math.radians(az), math.radians(el)
        d = Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e)))
        p, n = surface(ob, C, d) if False else (None, None)
        hit, loc, nrm, _ = ob.ray_cast(C + d * 3.0, -d)
        if not hit:
            return C + d * 0.9, d
        return loc + nrm * lift, nrm

    def clump(name, a0, e0, a1, e1, w, th, rise=0.0, steps=6):
        me = bpy.data.meshes.new(name)
        bm = bmesh.new()
        rings, prev = [], None
        pts = []
        for i in range(steps):
            t = i / (steps - 1)
            p, nrm = on_head(a0 + (a1 - a0) * t, e0 + (e1 - e0) * t, th * 0.5 + rise * math.sin(math.pi * t))
            pts.append((p, nrm, t))
        last_p, last_n, _ = pts[-1]
        tdir = (last_p - pts[-2][0]).normalized()
        pts.append((last_p + tdir * w * 0.55 + last_n * th * 0.6, last_n, 1.08))   # flicked tip
        for i, (p, nrm, t) in enumerate(pts):
            nxt = pts[min(i + 1, len(pts) - 1)][0]
            prv = pts[max(i - 1, 0)][0]
            tang = (nxt - prv).normalized()
            side = tang.cross(nrm).normalized()
            up = side.cross(tang).normalized()
            ww = 1.35 * w * (1.0 - 0.7 * max(t - 0.62, 0) / 0.46) if t <= 1.0 else w * 0.2
            hh = th * (1.0 - 0.45 * max(t - 0.7, 0) / 0.38)
            ring = [bm.verts.new(p + side * sx * ww / 2 + up * sy * hh / 2) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            if prev:
                for j in range(4):
                    bm.faces.new((prev[j], prev[(j + 1) % 4], ring[(j + 1) % 4], ring[j]))
            rings.append(ring)
            prev = ring
        bm.faces.new(rings[0][::-1])
        bm.faces.new(rings[-1])
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
        bm.normal_update()
        bm.to_mesh(me)
        bm.free()
        o = bpy.data.objects.new(name, me)
        coll.objects.link(o)
        me.materials.append(M["hair"])
        k.subdivide(o, HAIR_SUBDIV)
        parts.append(k.smooth(o))

    # volume: the clumps ride on a fuller, slightly lifted mass so the hair reads big from every side
    # fringe sweeping to the character's right, clear of the eyes
    clump("TF_HairFringe0", 25, 86, -42, 30, 0.9, 0.24, rise=0.14)
    clump("TF_HairFringe1", 55, 82, 2, 36, 0.84, 0.24, rise=0.14)
    clump("TF_HairFringe2", 80, 78, 46, 34, 0.78, 0.23, rise=0.12)
    # sides over the ear roots
    for s in (-1, 1):
        clump(f"TF_HairSide{s}_0", s * 70, 76, s * 98, 2, 0.82, 0.24, rise=0.1)
        clump(f"TF_HairSide{s}_1", s * 124, 74, s * 132, -24, 0.86, 0.24, rise=0.1)
    # back, down to the nape
    clump("TF_HairBack0", 180, 84, 180, -42, 1.0, 0.25, rise=0.12)
    clump("TF_HairBack1", 150, 80, 152, -36, 0.9, 0.24, rise=0.1)
    clump("TF_HairBack2", 210, 80, 208, -36, 0.9, 0.24, rise=0.1)
    # messy top: two clumps lifting off the crown
    clump("TF_HairTop0", -10, 72, 150, 62, 0.8, 0.24, rise=0.34)
    clump("TF_HairTop1", -100, 68, -170, 52, 0.7, 0.23, rise=0.28)
    return parts


# ------------------------------------------------------------------ clothes & props

def shirt(coll, src, M):
    sh = M["shirt"]
    parts = []

    def vneck(p):
        if p.y > -0.05:
            return p.z > 4.02
        return p.z > 3.28 + 1.7 * abs(p.x)
    torso = shell("TF_Shirt", coll, src, [(Vector((0, 0, 4.2)), Vector((0, 0, 1))),
                                         (Vector((0, 0, 2.5)), Vector((0, 0, -1))),
                                         (Vector((0.62, 0, 0)), Vector((1, 0, 0))),
                                         (Vector((-0.62, 0, 0)), Vector((-1, 0, 0)))],
                  0.085, 0.04, sh, delete_fn=vneck, relax=8)
    parts.append(torso)
    for s in (-1, 1):
        a, b = mx(SHOULDER, s), mx(ELBOW, s)
        d = (b - a).normalized()
        end = a.lerp(b, 0.78)
        parts.append(shell(f"TF_Sleeve{s}", coll, src, [(end, d), (Vector((s * 0.5, 0, 0)), Vector((-s, 0, 0))),
                                                         (Vector((0, 0, 4.2)), Vector((0, 0, 1)))], 0.08, 0.035, sh))
        parts.append(shell(f"TF_Cuff{s}", coll, src, [(end + d * 0.02, d), (end - d * 0.13, -d),
                                                       (Vector((s * 0.5, 0, 0)), Vector((-s, 0, 0)))],
                           0.13, 0.05, sh))
        flap = rbox(f"TF_Collar{s}", coll, (s * 0.2, -0.36, 3.86), (0.24, 0.05, 0.36), sh, 0.03,
                    euler=(-12, s * -30, 0))
        parts.append(flap)
    parts.append(rbox("TF_CollarBand", coll, (0, 0.06, 4.08), (0.62, 0.48, 0.12), sh, 0.05))
    return parts


def trousers(coll, src, M):
    tr = M["trousers"]
    parts = [shell("TF_Trousers", coll, src, [(Vector((0, 0, 2.62)), Vector((0, 0, 1))),
                                              (Vector((0, 0, 0.82)), Vector((0, 0, -1)))], 0.08, 0.04, tr, relax=6)]
    attr(parts[0], "seam", lambda p: 0.012 - abs(p.y) if abs(p.x) > 0.36 and p.z < 2.4 else -1)
    for s in (-1, 1):
        parts.append(shell(f"TF_TrouserCuff{s}", coll, src,
                           [(Vector((0, 0, 1.0)), Vector((0, 0, 1))), (Vector((0, 0, 0.84)), Vector((0, 0, -1))),
                            (Vector((0, 0, 0)), Vector((-s, 0, 0)))], 0.13, 0.05, tr))
    return parts


def belt(coll, src, M):
    parts = [shell("TF_Belt", coll, src, [(Vector((0, 0, 2.66)), Vector((0, 0, 1))),
                                          (Vector((0, 0, 2.48)), Vector((0, 0, -1)))], 0.13, 0.04, M["belt"])]
    p, n = surface(src, (0, 0, 2.57), (0, 1, 0))
    if p is not None:
        parts.append(rbox("TF_Buckle", coll, p + n * 0.18, (0.22, 0.05, 0.2), M["gold"], 0.04))
        parts.append(rbox("TF_BuckleHole", coll, p + n * 0.2, (0.12, 0.05, 0.1), M["belt"], 0.02))
    return parts


def pouch(coll, src, M):
    """The one stolen-loot purse on the character's RIGHT hip, hanging from the belt."""
    a = math.radians(-72)
    d = Vector((math.sin(a), -math.cos(a), 0))
    p, n = surface(src, Vector((0, 0, 2.4)) + d * 2, -d)
    c = p + n * 0.36 + Vector((0, 0, -0.12))
    pm = M["pouch"]
    parts = [
        rbox("TF_Pouch", coll, c, (0.48, 0.42, 0.42), pm, 0.16, sub=2),
        rbox("TF_PouchNeck", coll, c + Vector((0, 0, 0.27)), (0.26, 0.22, 0.16), pm, 0.06),
        rbox("TF_PouchLip", coll, c + Vector((0, 0, 0.36)), (0.34, 0.3, 0.08), pm, 0.035),
        rbox("TF_PouchTie", coll, c + Vector((0, 0, 0.27)), (0.3, 0.26, 0.06), M["belt"], 0.025),
        seg("TF_PouchStrap", coll, p + n * 0.14 + Vector((0, 0, 0.2)), c + Vector((0, 0, 0.3)), 0.06, 0.03,
            M["belt"], 0.012),
    ]
    for i, (dx, dy, tilt) in enumerate(((-0.06, 0.0, 20), (0.06, -0.02, -25))):
        coin = bpy.data.objects.new(f"TF_Coin{i}", bpy.data.meshes.new(f"TF_Coin{i}"))
        coll.objects.link(coin)
        bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, segments=12, radius1=0.075, radius2=0.075, depth=0.03)
        bm.to_mesh(coin.data)
        bm.free()
        coin.data.materials.append(M["gold"])
        coin.location = c + Vector((dx, dy, 0.41))
        coin.rotation_euler = (math.radians(tilt), math.radians(tilt * 0.5), 0)
        bv = coin.modifiers.new("Bevel", "BEVEL")
        bv.width = 0.01
        parts.append(k.smooth(coin))
    return parts


def hide_covered_skin(src):
    """Delete body skin that clothes and boots fully cover: saves triangles and stops skin (and its outline)
    poking through the cloth. Kept: neck, V-neck chest, forearms, hands, shins between trousers and boots."""
    bm = bmesh.new()
    bm.from_mesh(src.data)

    def covered(c):
        if 0.95 < c.z < 2.58 and abs(c.x) < 0.62:              # trousers (legs + pelvis)
            return True
        if c.z < 0.62:                                          # inside the boots
            return True
        if 2.55 < c.z < 3.95 and abs(c.x) < 0.55:               # shirt torso, except the V opening
            return not (c.y < -0.05 and c.z > 3.3 + 1.7 * abs(c.x))
        for s in (-1, 1):                                       # under the sleeves
            a, b = mx(SHOULDER, s), mx(ELBOW, s)
            d = (b - a).normalized()
            t = (c - a).dot(d)
            if s * c.x > 0.55 and -0.3 < t < (b - a).length * 0.7:
                return True
        return False
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if covered(f.calc_center_median())], context="FACES")
    bm.to_mesh(src.data)
    bm.free()


# ------------------------------------------------------------------ assembly

def build(colls, M):
    cb, ch = colls["body"], colls["head"]
    src = body(cb, M)
    for s in (-1, 1):
        hand(cb, s, M)
        boot(cb, s, M)
    shirt(cb, src, M)
    trousers(cb, src, M)
    belt(cb, src, M)
    pouch(cb, src, M)
    hide_covered_skin(src)
    hp = head(ch, M)
    parts = [hp]
    for s in (-1, 1):
        parts += ear(ch, s, M)
    parts += face(ch, hp, M) + hair(ch, hp, M)
    HM = Matrix.Translation(HEAD_C) @ Euler((math.radians(-4), 0, math.radians(3))).to_matrix().to_4x4()
    transform(parts, HM)
    bpy.context.view_layer.update()
    head_attrs(hp, HM.inverted())
    return src
