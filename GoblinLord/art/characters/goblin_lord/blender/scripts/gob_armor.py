"""GoblinLord armour: layered cuirass, pauldrons (skull on the right one), bracers, leather harness, belts,
pouches and fang charms. Most pieces are 'shells': a copy of the body surface cut by planes (clean edges),
pushed out along the normals and given thickness, so they hug the anatomy."""
import math

import bmesh
import bpy
from mathutils import Matrix, Vector

import cuhkit as k
from gob_body import ELBOW, SHOULDER, WRIST, m
from gob_head import skull


def body_obj():
    return bpy.data.objects["GL_Body"]


def surface(origin, direction, obj=None):
    """First hit on the body from origin along direction (world space), or None."""
    obj = obj or body_obj()
    inv = obj.matrix_world.inverted()
    o = inv @ Vector(origin)
    d = (inv.to_3x3() @ Vector(direction)).normalized()
    hit, loc, nrm, _ = obj.ray_cast(o - d * 3.0, d)
    if not hit:
        return None, None
    return obj.matrix_world @ loc, (obj.matrix_world.to_3x3() @ nrm).normalized()


def shell(name, coll, planes, offset, thickness, material, src=None, keep_largest=True, rim=True, bevel=True):
    """planes: list of (point, normal); the side each normal points to is cut away."""
    src = src or body_obj()
    me = src.data.copy()
    me.transform(src.matrix_world)
    ob = bpy.data.objects.new(name, me)
    coll.objects.link(ob)
    for co, no in planes:
        k.trim(ob, tuple(co), tuple(Vector(no).normalized()))
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    if keep_largest and bm.verts:
        islands, seen = [], set()
        for v in bm.verts:
            if v.index in seen:
                continue
            stack, isl = [v], []
            seen.add(v.index)
            while stack:
                x = stack.pop()
                isl.append(x)
                for e in x.link_edges:
                    y = e.other_vert(x)
                    if y.index not in seen:
                        seen.add(y.index)
                        stack.append(y)
            islands.append(isl)
        islands.sort(key=len, reverse=True)
        for isl in islands[1:]:
            bmesh.ops.delete(bm, geom=isl, context="VERTS")
    bmesh.ops.dissolve_degenerate(bm, dist=0.004, edges=bm.edges[:])
    loose = [v for v in bm.verts if not v.link_faces]
    if loose:
        bmesh.ops.delete(bm, geom=loose, context="VERTS")
    bm.normal_update()
    for v in bm.verts:
        v.co += v.normal * offset
    bm.to_mesh(ob.data)
    bm.free()
    ob.data.materials.clear()
    ob.data.materials.append(material)
    sol = ob.modifiers.new("Solidify", "SOLIDIFY")
    sol.thickness = thickness
    sol.offset = 1.0
    sol.use_rim = rim
    sol.use_even_offset = False
    if bevel:
        bv = ob.modifiers.new("Bevel", "BEVEL")
        bv.width = min(0.012, thickness * 0.3)
        bv.segments = 2
        bv.limit_method = "ANGLE"
    return k.smooth(ob)


def slab(center, normal, half):
    """Two planes that keep a band of +-half around center across normal."""
    n = Vector(normal).normalized()
    c = Vector(center)
    return [(c + n * half, n), (c - n * half, -n)]


def rivets(name, coll, pts, r, mat):
    objs = []
    for i, (p, n) in enumerate(pts):
        if p is None:
            continue
        o = k.sphere(f"{name}{i}", coll, p + n * (r * 0.2), r, mat, scale=(1, 1, 1), segs=12, rings=8)
        objs.append(o)
    return objs


def ring_points(z, offset, angles, y_bias=0.0):
    pts = []
    for a in angles:
        r = math.radians(a)
        d = Vector((math.sin(r), -math.cos(r), 0))
        p, n = surface(Vector((0, y_bias, z)) + d * 2.0, -d)
        if p is not None:
            pts.append((p + n * offset, n))
    return pts


def cuirass(coll, M):
    parts = []
    side = [(Vector((0.98, 0, 0)), Vector((1, 0, 0))), (Vector((-0.98, 0, 0)), Vector((-1, 0, 0)))]
    main = shell("GL_Cuirass", coll, [(Vector((0, 0, 5.02)), Vector((0, 0, 1))),
                                      (Vector((0, 0, 3.98)), Vector((0, 0, -1)))] + side,
                 0.06, 0.05, M["bronze"])
    parts.append(main)
    for s in (-1, 1):   # overlapping breast plates, the 'layered' look
        plate = shell(f"GL_BreastPlate{s}", coll,
                      [(Vector((0, 0, 4.88)), Vector((0, 0, 1))), (Vector((0, 0, 4.12)), Vector((0, 0, -1))),
                       (Vector((0, 0.05, 0)), Vector((0, 1, 0))), (Vector((s * 0.06, 0, 0)), Vector((-s, 0, 0))),
                       (Vector((s * 0.88, 0, 0)), Vector((s, 0, 0)))],
                      0.115, 0.04, M["bronze"])
        parts.append(plate)
    for i, (z0, z1, off) in enumerate(((3.9, 4.06, 0.085), (3.76, 3.93, 0.08), (3.62, 3.79, 0.075))):
        lame = shell(f"GL_Lame{i}", coll, [(Vector((0, 0, z1)), Vector((0, 0, 1))),
                                           (Vector((0, 0, z0)), Vector((0, 0, -1))),
                                           (Vector((0, 0.15, 0)), Vector((0, 1, 0)))],
                     off, 0.035, M["bronze"])
        parts.append(lame)
    # rivets along the breast plates and the lames
    pts = ring_points(4.18, 0.155, range(-70, 71, 20)) + ring_points(4.8, 0.155, (-60, -40, 40, 60))
    pts += ring_points(3.98, 0.115, range(-60, 61, 30))
    parts += rivets("GL_Rivet", coll, pts, 0.028, M["bronze"])
    return parts


def harness(coll, M):
    parts = []
    for s in (-1, 1):   # X straps across the chest, over the plates
        n = Vector((s * 1.0, 0, 1.0)).normalized()
        strap = shell(f"GL_ChestStrap{s}", coll,
                      slab(Vector((0, 0, 4.25)), n, 0.075)
                      + [(Vector((0, 0, 5.05)), Vector((0, 0, 1))), (Vector((0, 0, 3.55)), Vector((0, 0, -1))),
                         (Vector((0.95, 0, 0)), Vector((1, 0, 0))), (Vector((-0.95, 0, 0)), Vector((-1, 0, 0)))],
                      0.17, 0.03, M["strap"], keep_largest=False)
        parts.append(strap)
    p, nrm = surface((0, 0, 4.25), (0, -1, 0))
    if p is not None:
        ring = k.torus("GL_HarnessRing", coll, p + nrm * 0.2, 0.1, 0.026, M["bronze"])
        ring.rotation_euler = (math.radians(90), 0, 0)
        parts.append(ring)
    # fang necklace at the collar
    for i, a in enumerate(range(-50, 51, 20)):
        r = math.radians(a)
        d = Vector((math.sin(r), -math.cos(r), 0))
        p, nrm = surface(Vector((0, 0, 4.86)) + d * 2, -d)
        if p is None:
            continue
        top = p + nrm * 0.2
        L = 0.26 - abs(a) * 0.002
        parts.append(k.tube(f"GL_NeckFang{i}", coll, [top, top + Vector((0, -0.04, -L * 0.5)),
                                                      top + Vector((0, -0.02, -L))],
                            [0.04, 0.03, 0.003], M["bone"], res=6))
    cord = k.torus("GL_NeckCord", coll, (0, -0.06, 4.93), (0.55, 0.62), 0.018, M["strap"], rot=(-12, 0, 0))
    parts.append(cord)
    return parts


def belts(coll, M):
    parts = []
    belt = shell("GL_Belt", coll, [(Vector((0, 0, 3.46)), Vector((0, 0, 1))),
                                   (Vector((0, 0, 3.26)), Vector((0, 0, -1)))], 0.14, 0.04, M["leather"])
    parts.append(belt)
    n = Vector((0.18, 0, 1)).normalized()
    belt2 = shell("GL_Belt2", coll, slab(Vector((0, 0, 3.12)), n, 0.045), 0.15, 0.035, M["strap"])
    parts.append(belt2)
    p, nrm = surface((0, 0, 3.36), (0, -1, 0))
    if p is not None:
        b = k.box("GL_Buckle", coll, p + nrm * 0.2, (0.26, 0.05, 0.22), M["bronze"], bevel=0.03, sub=1)
        parts.append(b)
        r = k.torus("GL_BuckleRing", coll, p + nrm * 0.24, (0.08, 0.07), 0.02, M["iron"], rot=(90, 0, 0))
        parts.append(r)
    # pouches on both hips
    for s, a in ((1, 52), (-1, -52), (1, 105)):
        r = math.radians(a)
        d = Vector((math.sin(r), -math.cos(r), 0))
        p, nrm = surface(Vector((0, 0, 3.2)) + d * 2, -d)
        if p is None:
            continue
        c = p + nrm * 0.26 + Vector((0, 0, -0.1))
        yaw = math.degrees(math.atan2(nrm.x, -nrm.y))
        pouch = k.box(f"GL_Pouch{a}", coll, c, (0.3, 0.2, 0.34), M["leather"], bevel=0.07, rot=(0, 0, yaw), sub=2)
        flap = k.box(f"GL_PouchFlap{a}", coll, c + nrm * 0.03 + Vector((0, 0, 0.1)), (0.32, 0.2, 0.17),
                     M["strap"], bevel=0.05, rot=(8, 0, yaw), sub=2)
        stud = k.sphere(f"GL_PouchStud{a}", coll, c + nrm * 0.13 + Vector((0, 0, 0.04)), 0.035, M["bronze"],
                        segs=12, rings=8)
        parts += [pouch, flap, stud]
    # fang charms hanging from the belt over the loincloth
    for i, x in enumerate((-0.3, -0.16, 0.0, 0.16, 0.3)):
        p, nrm = surface((x, 0, 3.24), (0, -1, 0))
        if p is None:
            continue
        top = p + nrm * 0.22
        L = 0.42 if i == 2 else (0.36 if i in (1, 3) else 0.3)
        parts.append(k.tube(f"GL_BeltFang{i}", coll,
                            [top, top + Vector((0, -0.05, -L * 0.45)), top + Vector((x * 0.1, -0.02, -L))],
                            [0.055, 0.045, 0.004], M["bone"], res=8))
        parts.append(k.torus(f"GL_FangBand{i}", coll, top + Vector((0, 0, -0.03)), 0.055, 0.014, M["strap"]))
    return parts


def pauldron(coll, s, M):
    parts = []
    c = m(SHOULDER, s) + Vector((s * 0.14, 0.02, 0.06))
    for i, (dz, r, zcut) in enumerate(((0.0, 0.47, -0.1), (-0.13, 0.5, -0.24), (-0.26, 0.52, -0.38))):
        cc = c + Vector((s * 0.04 * i, 0, dz))
        dome = k.sphere(f"GL_PauldronLame{s}_{i}", coll, (0, 0, 0), r, M["bronze"], segs=48, rings=32)
        dome.data.transform(Matrix.Diagonal((1.0, 1.1, 0.62, 1.0)))
        dome.data.transform(Matrix.Rotation(math.radians(s * 28), 4, "Y"))
        dome.data.transform(Matrix.Translation(cc))
        k.trim(dome, (0, 0, cc.z + zcut * 0.5), (0, 0, -1))
        if i:
            k.trim(dome, (0, 0, cc.z + 0.12), (0, 0, 1))
        k.trim(dome, (s * (c.x - 0.36), 0, 0), (-s, 0, 0))
        sol = dome.modifiers.new("Solidify", "SOLIDIFY")
        sol.thickness = 0.05
        sol.offset = -1.0
        bv = dome.modifiers.new("Bevel", "BEVEL")
        bv.width = 0.012
        bv.segments = 2
        bv.limit_method = "ANGLE"
        parts.append(dome)
    # rivet row on the top lame's rim
    for i, a in enumerate(range(-60, 61, 30)):
        r = math.radians(a)
        p = c + Vector((s * math.cos(r) * 0.44, math.sin(r) * 0.5, -0.12 - 0.2 * abs(math.cos(r))))
        parts.append(k.sphere(f"GL_PRivet{s}_{i}", coll, p, 0.03, M["bronze"], segs=12, rings=8))
    if s < 0:  # the skull sits on the right pauldron
        parts.append(skull("GL_PauldronSkull", coll, c + Vector((-0.16, -0.18, 0.16)), 0.66, M["bone"],
                           facing=(-0.55, -1, 0.25), tilt=-6))
    return parts


def bracer(coll, s, M):
    parts = []
    e, w = m(ELBOW, s), m(WRIST, s)
    d = (w - e).normalized()
    a, b = e.lerp(w, 0.18), e.lerp(w, 0.92)
    cut = [(a, -d), (b, d), (Vector((s * 1.12, 0, 0)), Vector((-s, 0, 0)))]
    parts.append(shell(f"GL_Bracer{s}", coll, cut, 0.04, 0.04, M["leather"]))
    outer = Vector((s, 0, 0)).cross(d).cross(d).normalized() * -1   # points away from the body
    plate_cut = [(a.lerp(b, 0.08), -d), (a.lerp(b, 0.92), d), (Vector((s * 1.12, 0, 0)), Vector((-s, 0, 0))),
                 (e.lerp(w, 0.5) - outer * 0.02, -outer)]
    parts.append(shell(f"GL_BracerPlate{s}", coll, plate_cut, 0.085, 0.035, M["bronze"]))
    for i, t in enumerate((0.25, 0.55, 0.85)):
        c = a.lerp(b, t)
        strap_cut = slab(c, d, 0.03) + [(Vector((s * 1.12, 0, 0)), Vector((-s, 0, 0)))]
        parts.append(shell(f"GL_BracerStrap{s}_{i}", coll, strap_cut, 0.11, 0.025, M["strap"]))
    # upper-arm leather band
    sh, el = m(SHOULDER, s), m(ELBOW, s)
    du = (el - sh).normalized()
    band = slab(sh.lerp(el, 0.62), du, 0.07) + [(Vector((s * 1.0, 0, 0)), Vector((-s, 0, 0)))]
    parts.append(shell(f"GL_ArmBand{s}", coll, band, 0.03, 0.03, M["strap"]))
    return parts


def build(coll, M):
    parts = cuirass(coll, M) + harness(coll, M) + belts(coll, M)
    for s in (-1, 1):
        parts += pauldron(coll, s, M) + bracer(coll, s, M)
    return parts
