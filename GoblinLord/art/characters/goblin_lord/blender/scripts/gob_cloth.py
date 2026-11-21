"""GoblinLord soft goods: crimson waist wrap, front/back loincloth panels with woven border, sash tail,
fur mantle around the neck and shoulders, and the long fur cape down the back."""
import math
import random

import bmesh
import bpy
from mathutils import Vector

import cuhkit as k
from gob_armor import shell, surface


def sheet(name, coll, cols, rows, fn, material, thickness, trim_fn=None):
    """Grid sheet: fn(u, v) -> world position for u, v in [0, 1]; trim_fn(u, v) -> border attribute."""
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    grid = [[bm.verts.new(fn(i / cols, j / rows)) for i in range(cols + 1)] for j in range(rows + 1)]
    for j in range(rows):
        for i in range(cols):
            bm.faces.new((grid[j][i], grid[j][i + 1], grid[j + 1][i + 1], grid[j + 1][i]))
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(name, me)
    coll.objects.link(ob)
    if trim_fn:
        attr = me.attributes.new("trim", "FLOAT", "POINT")
        vals = [trim_fn(i / cols, j / rows) for j in range(rows + 1) for i in range(cols + 1)]
        attr.data.foreach_set("value", vals)
    me.materials.append(material)
    sol = ob.modifiers.new("Solidify", "SOLIDIFY")
    sol.thickness = thickness
    sol.offset = 0.0
    k.subdivide(ob, 1)
    return k.smooth(ob)


def loincloth(coll, M, back=False):
    rnd = random.Random(7 if back else 3)
    sgn = 1 if back else -1
    top_z, bot_z = 3.24, (2.0 if back else 1.86)
    half_w = 0.38 if not back else 0.46
    cols, rows = 28, 40
    hem = [rnd.uniform(-0.14, 0.04) for _ in range(cols + 1)]
    for i in range(0, cols + 1, 4):        # torn notches
        hem[i] -= 0.0
        if 0 < i < cols:
            hem[i] += 0.12
    ys = {}

    def yfront(z):
        if z in ys:
            return ys[z]
        best = 0.0
        for x in (-0.42, -0.25, 0.0, 0.25, 0.42):
            p, _ = surface((x, 0, z), (0, -sgn, 0))
            if p is not None:
                best = min(best, p.y) if not back else max(best, p.y)
        ys[z] = best
        return best

    rows_y = []
    prev = None
    for j in range(rows + 1):
        z = top_z + (bot_z - top_z) * j / rows
        y = yfront(z) + sgn * 0.11
        if prev is not None:
            y = min(y, prev + 0.015) if not back else max(y, prev - 0.015)
        rows_y.append(y)
        prev = y

    def fn(u, v):
        j = round(v * rows)
        i = round(u * cols)
        w = half_w * (1 + 0.18 * v)
        x = (u * 2 - 1) * w
        z = top_z + (bot_z - top_z) * v + (hem[i] if j == rows else hem[i] * (v ** 6))
        fold = 0.03 * v * math.sin(u * 19 + 1.3) + 0.012 * math.sin(u * 47)
        return Vector((x, rows_y[j] + sgn * fold, z))

    def trim(u, v):
        edge = min(u, 1 - u) * half_w * 2
        band = abs(v - 0.82) * (top_z - bot_z)
        return max(0.07 - edge, 0.05 - band, -1)
    return sheet("GL_LoinBack" if back else "GL_LoinFront", coll, cols, rows, fn, M["crimson"], 0.03, trim)


def mantle(coll, M):
    rnd = random.Random(11)
    E = []
    for i in range(22):
        a = math.radians(-110 + i * (220 / 21) + rnd.uniform(-4, 4))
        r = (0.72 + rnd.uniform(-0.04, 0.05), 0.5 + rnd.uniform(-0.03, 0.04))
        x, y = math.sin(a) * r[0], 0.06 + math.cos(a) * r[1]
        z = 5.02 + rnd.uniform(-0.05, 0.06) - 0.05 * abs(math.sin(a))
        E.append(dict(co=(x, y, z), size=(0.2 + rnd.uniform(0, 0.06), 0.2 + rnd.uniform(0, 0.06),
                                          0.16 + rnd.uniform(0, 0.05))))
    for s in (-1, 1):      # bulk riding on the shoulders behind the pauldrons
        for j in range(3):
            E.append(dict(co=(s * (0.65 + j * 0.16), 0.22 + rnd.uniform(-0.05, 0.05), 4.98 - j * 0.07),
                          size=(0.2, 0.24, 0.17)))
    ob = k.blob("GL_Mantle", coll, E, M["fur"], resolution=0.03)
    tex = bpy.data.textures.get("GL_FurClumps") or bpy.data.textures.new("GL_FurClumps", "CLOUDS")
    tex.noise_scale = 0.06
    tex.noise_depth = 4
    d = ob.modifiers.new("Clumps", "DISPLACE")
    d.texture = tex
    d.strength = 0.07
    return ob


def cape(coll, M):
    rnd = random.Random(5)
    cols, rows = 40, 48
    hem = [rnd.uniform(-0.22, 0.05) for _ in range(cols + 1)]
    for i in range(1, cols, 3):
        hem[i] += rnd.uniform(0.08, 0.2)          # ragged fur tufts

    def fn(u, v):
        a = math.radians(-82 + 164 * u)
        z = 5.0 + (1.25 - 5.0) * v
        rx = 0.9 + 0.38 * v
        ry = 0.6 + 0.32 * v ** 0.8
        i = round(u * cols)
        if round(v * rows) == rows:
            z += hem[i]
        else:
            z += hem[i] * v ** 8
        fold = 0.06 * v * math.sin(u * 23 + 0.7) + 0.02 * math.sin(u * 61)
        return Vector((math.sin(a) * rx * (1 + fold), 0.06 + math.cos(a) * ry + fold, z))
    ob = sheet("GL_Cape", coll, cols, rows, fn, M["fur"], 0.07)
    tex = bpy.data.textures.get("GL_FurClumps") or bpy.data.textures.new("GL_FurClumps", "CLOUDS")
    d = ob.modifiers.new("Clumps", "DISPLACE")
    d.texture = tex
    d.strength = 0.05
    return ob


def build(coll, M):
    wrap = shell("GL_WaistWrap", coll, [(Vector((0, 0, 3.58)), Vector((0, 0, 1))),
                                       (Vector((0, 0, 3.0)), Vector((0, 0, -1)))], 0.075, 0.04, M["crimson"])
    folds = bpy.data.textures.get("GL_Folds") or bpy.data.textures.new("GL_Folds", "WOOD")
    folds.wood_type = "BANDNOISE"
    folds.noise_scale = 0.12
    folds.turbulence = 6
    d = wrap.modifiers.new("Folds", "DISPLACE")
    d.texture = folds
    d.strength = 0.025
    wrap.modifiers.move(2, 0)
    parts = [wrap, loincloth(coll, M), loincloth(coll, M, back=True), mantle(coll, M), cape(coll, M)]
    tail = k.tube("GL_SashTail", coll, [(0.62, -0.35, 3.3), (0.7, -0.4, 3.0), (0.74, -0.36, 2.6), (0.72, -0.3, 2.3)],
                  [0.09, 0.08, 0.07, 0.05], M["crimson"], res=8)
    tail.data.bevel_resolution = 2
    parts.append(tail)
    return parts
