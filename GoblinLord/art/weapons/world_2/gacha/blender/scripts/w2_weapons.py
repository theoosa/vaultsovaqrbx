"""SOVAQ STUDIOS — World 2 gacha weapons (fantasia medieval / RPG). Same pipeline and visual language as World 1
(w1_weapons.py): softened prisms and blocks, hand-painted materials (tf_mats), ink outline added at export.
Concept: reference/World02_Gacha_Weapons_Concept.webp (Gemini sheet approved by Théo).

Conventions (same as World 1): studs, blade/shaft along +Z, flat face toward -Y, each weapon is an Empty at the GRIP
point (top of the grip, just under the guard; middle of the shaft for spears) parenting its pieces, in its own
collection under WORLD_02_GACHA_WEAPONS. Lengths follow the World 1 sizes per class, because the run and attack
animations were tuned with them (spear ~7.5, greatsword ~6.7, sword ~4.6, dagger ~3.1, dual ~4.3).
"""
import math

import bmesh
import bpy
from mathutils import Euler, Vector

import cuhkit as k
import tf_mats
import w1_weapons as w1
from tf_roblox import blk, prism

ROOT = "WORLD_02_GACHA_WEAPONS"
coll, mirror, finish, combo = w1.coll, w1.mirror, w1.finish, w1.combo


# ------------------------------------------------------------------ materials (painted, one palette per weapon)

def materials():
    tf_mats.HEIGHT = 5.5
    M = {}

    def p(key, base, shadow, light, line=0.7, edge=0.35, rough=0.6, ink="#15121c"):
        t = tf_mats.T(f"W2_{key}")
        M[key] = t.out(t.painted(base, shadow, light, ink=ink, line=line, edge=edge, strokes=0.02), rough, base)
    # 01 Lança do Patrulheiro: matte silver, blue-grey, ivory, aged gold
    p("msilver", "#c2c9d1", "#56616f", "#f0f4f8", edge=0.5, rough=0.55)
    p("wsilver", "#e2e7ed", "#7d8896", "#ffffff", edge=0.5, rough=0.5)
    p("bluegrey", "#60778c", "#232f3c", "#a8bccd", rough=0.7)
    p("ivory", "#ebdfc0", "#8c7955", "#fffaf0", edge=0.4, rough=0.7)
    p("agold", "#c99f48", "#634813", "#f6dd8c", edge=0.6, rough=0.4)
    # 02 Espada do Juramento: light silver, deep royal blue, pale gold, pearl white
    p("lsilver", "#dce2e9", "#75818e", "#ffffff", edge=0.6, rough=0.35)
    p("royal", "#2347ae", "#0a194a", "#7196f2", rough=0.65)
    p("pgold", "#e9cf7c", "#7a6227", "#fff5c8", edge=0.6, rough=0.4)
    # 03 Presa de Dracovórnio: ivory bone, obsidian, dark amethyst, deep wine, amber
    p("bone", "#e9d9b4", "#86714c", "#fffaf0", edge=0.45, rough=0.6)
    p("obsidian", "#2b2437", "#0a0810", "#605676", edge=0.5, rough=0.25)
    p("amethyst", "#7f42cc", "#2b0b56", "#d3abff", line=0.25, edge=0.3, rough=0.2)
    p("wine", "#6b1330", "#27040f", "#b4496a", rough=0.75)
    p("amber", "#f1a321", "#7a4500", "#ffe28c", edge=0.5, rough=0.35)
    # 04 Quebra-Escamas: charcoal, blue-grey steel, dark bronze, ivory, burnt red, red-brown leather
    p("charcoal", "#30333a", "#0f1013", "#6b717f", edge=0.45, rough=0.55)
    p("bsteel", "#6e849a", "#293441", "#c3d1df", edge=0.55, rough=0.4)
    p("bronze", "#8b5b2d", "#361f09", "#d39b5b", edge=0.55, rough=0.45)
    p("burnt", "#b23b1b", "#460e05", "#ee7b51", rough=0.6)
    p("rbrown", "#76321f", "#2c0d06", "#bd6847", rough=0.8)
    # 05 Gêmeas da Aurora Arcana: deep violet, night blue, turquoise, teal, pearl silver, rose gold, pink pearl
    p("violet", "#4c2b9d", "#18093f", "#9b7be8", edge=0.4, rough=0.35)
    p("night", "#1b2869", "#070d2b", "#5a6fc1", rough=0.65)
    p("turq", "#2ad2c3", "#096662", "#b9fff6", edge=0.4, rough=0.35)
    p("teal", "#1e8c87", "#093634", "#6fcfc7", rough=0.75)
    p("psilver", "#e4e6ee", "#858a9e", "#ffffff", edge=0.6, rough=0.3)
    p("rosegold", "#e7a179", "#85472f", "#ffd9c1", edge=0.6, rough=0.35)
    p("pinkpearl", "#f3bbd3", "#995a78", "#fff2f8", line=0.3, edge=0.3, rough=0.3)
    # 06 Lança do Dragão Celeste: celestial silver, deep blue, sky blue, pearl white, luminous gold
    p("csilver", "#dce6f1", "#76869f", "#ffffff", edge=0.6, rough=0.3)
    p("dblue", "#1b3b8d", "#06143f", "#5987e1", rough=0.6)
    p("sky", "#61c5ff", "#1a5e9b", "#d3f1ff", line=0.3, edge=0.35, rough=0.3)
    p("wpearl", "#f6f7fa", "#a8acb7", "#ffffff", edge=0.45, rough=0.3)
    p("lgold", "#ffcb36", "#875600", "#fff3a3", edge=0.65, rough=0.3)
    # shared: polished cutting edge + cutter
    p("edge", "#f5f7fa", "#8e96a2", "#ffffff", line=0.3, edge=0.8, rough=0.2)
    p("hole", "#110d15", "#000000", "#29213a", line=0.0, edge=0.0, rough=0.9)
    return M


# ------------------------------------------------------------------ shape helpers (XZ plane, flat face toward -Y)

def rot2(pts, deg, piv=(0.0, 0.0)):
    """Rotate (x, z) points counter-clockwise by deg around piv."""
    a = math.radians(deg)
    ca, sa = math.cos(a), math.sin(a)
    px, pz = piv
    return [(px + (x - px) * ca - (z - pz) * sa, pz + (x - px) * sa + (z - pz) * ca) for x, z in pts]


def leaf(root, length, width, deg):
    """Leaf / feather outline from root, pointing along deg (0 = +X, 90 = +Z)."""
    L, W = length, width
    pts = [(0.0, 0.3 * W), (0.3 * L, 0.5 * W), (0.72 * L, 0.33 * W), (L, 0.0), (0.66 * L, -0.4 * W),
           (0.25 * L, -0.45 * W), (0.0, -0.3 * W)]
    return [(root[0] + x, root[1] + z) for x, z in rot2(pts, deg)]


def circle(center, r, n=16, a0=0.0):
    return [(center[0] + r * math.cos(math.radians(a0 + 360.0 * i / n)),
             center[1] + r * math.sin(math.radians(a0 + 360.0 * i / n))) for i in range(n)]


def star(center, radii, a0=90.0):
    """Star outline: radii cycle around the centre (e.g. (long, inner, short, inner) for a compass star)."""
    n = len(radii)
    return [(center[0] + r * math.cos(math.radians(a0 + 360.0 * i / n)),
             center[1] + r * math.sin(math.radians(a0 + 360.0 * i / n))) for i, r in enumerate(radii)]


def ring(name, c, center, r_out, r_in, y, thick, mat, seg=20, rot=(0, 0, 0), a0=0.0, bevel=0.015):
    """Flat ring (annulus) in the XZ plane around center (x, z), extruded along Y and rotated about its own centre
    (degrees, XYZ). seg=4 gives a diamond frame (a0=0) or a square frame (a0=45)."""
    R = Euler([math.radians(a) for a in rot]).to_matrix()
    ctr = Vector((center[0], y, center[1]))
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()

    def v(r, a, dy):
        return bm.verts.new(ctr + R @ Vector((r * math.cos(a), dy, r * math.sin(a))))
    angs = [math.radians(a0) + 2 * math.pi * i / seg for i in range(seg)]
    of, ob = [v(r_out, a, -thick / 2) for a in angs], [v(r_out, a, thick / 2) for a in angs]
    nf, nb = [v(r_in, a, -thick / 2) for a in angs], [v(r_in, a, thick / 2) for a in angs]
    for i in range(seg):
        j = (i + 1) % seg
        bm.faces.new((of[i], of[j], nf[j], nf[i]))
        bm.faces.new((ob[i], nb[i], nb[j], ob[j]))
        bm.faces.new((of[i], ob[i], ob[j], of[j]))
        bm.faces.new((nf[i], nf[j], nb[j], nb[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(name, me)
    c.objects.link(o)
    me.materials.append(mat)
    bv = o.modifiers.new("Bevel", "BEVEL")
    bv.width = bevel
    bv.segments = 2
    return k.smooth(o)


def orb(name, c, center, r, mat):
    o = k.sphere(name, c, Vector(center), r, mat, segs=12, rings=8)
    return o


def cut(target, cutter):
    """Through-hole: hidden, unbevelled cutter subtracted from target (as the World 1 greatsword hole)."""
    for mod in list(cutter.modifiers):
        cutter.modifiers.remove(mod)
    cutter.hide_render = True
    cutter.hide_set(True)
    cutter.display_type = "WIRE"
    b = target.modifiers.new(f"Cut_{cutter.name}", "BOOLEAN")
    b.operation = "DIFFERENCE"
    b.object = cutter
    b.solver = "EXACT"
    target.modifiers.move(len(target.modifiers) - 1, 0)
    return cutter


def flip(pts):
    return [(-x, z) for x, z in pts]


# ------------------------------------------------------------------ 01 Lança do Patrulheiro (common spear)

def patrulheiro(c, M):
    blade = mirror([(0, 5.0), (0.11, 4.76), (0.23, 4.38), (0.33, 3.86), (0.36, 3.52), (0.3, 3.26), (0.16, 3.08),
                    (0.08, 3.02)])
    P = [
        blk("Patrulheiro_Shaft", c, (0, 0, 0.35), (0.15, 0.15, 5.3), M["ivory"], 0.05),
        prism("Patrulheiro_Blade", c, blade, 0.0, 0.15, M["msilver"], 0.03),
        prism("Patrulheiro_Ridge", c, [(0, 4.8), (0.05, 4.25), (0.06, 3.35), (0, 3.15), (-0.06, 3.35), (-0.05, 4.25)],
              0.0, 0.18, M["bluegrey"], 0.01),
        # SIGNATURE: gold ring around the socket with two silver feather wings sweeping back
        ring("Patrulheiro_Ring", c, (0, 2.95), 0.36, 0.25, 0.0, 0.13, M["agold"], seg=20),
        blk("Patrulheiro_Socket", c, (0, 0, 2.72), (0.22, 0.22, 0.3), M["bluegrey"], 0.05),
        blk("Patrulheiro_Grip", c, (0, 0, 0.0), (0.18, 0.18, 1.1), M["bluegrey"], 0.05),
        prism("Patrulheiro_Butt", c, [(0.08, -2.32), (0.12, -2.44), (0, -2.62), (-0.12, -2.44), (-0.08, -2.32)], 0.0,
              0.15, M["msilver"], 0.02),
    ]
    for side in (1, -1):
        for i, (deg, L) in enumerate(((-12, 0.84), (-32, 0.76), (-52, 0.64), (-70, 0.5))):
            a = deg if side > 0 else 180 - deg
            P.append(prism(f"Patrulheiro_Wing{'R' if side > 0 else 'L'}{i}", c,
                           leaf((side * 0.3, 2.9 - 0.05 * i), L, 0.17, a), 0.02 + 0.015 * i, 0.06,
                           M["wsilver" if i % 2 == 0 else "msilver"], 0.012))
    for i, z in enumerate((2.5, 1.7, 0.6, -0.6, -1.6, -2.3)):
        P.append(blk(f"Patrulheiro_Band{i}", c, (0, 0, z), (0.21, 0.21, 0.08), M["agold"], 0.02))
    return P


# ------------------------------------------------------------------ 02 Espada do Juramento (uncommon sword)

def juramento(c, M):
    blade = prism("Juramento_Blade", c, mirror([(0, 3.6), (0.36, 2.95), (0.36, 0.82), (0.43, 0.64), (0.29, 0.6),
                                                (0.22, 0.36)]), 0.0, 0.15, M["lsilver"], 0.03)
    slot = prism("Juramento_SlotCutter", c, [(0, 2.78), (0.075, 2.62), (0.075, 1.0), (0, 0.9), (-0.075, 1.0),
                                             (-0.075, 2.62)], 0.0, 1.0, M["hole"], 0.001)
    P = [blade, cut(blade, slot)]
    # SIGNATURE: two interlaced rings (silver with a royal-blue band); one leans its top forward, the other back,
    # so they pass through each other like linked rings
    for side, tilt in ((-1, 18), (1, -18)):
        ctr = (side * 0.19, 0.2)
        P.append(ring(f"Juramento_Ring{side}", c, ctr, 0.27, 0.15, 0.0, 0.11, M["lsilver"], seg=20, rot=(tilt, 0, 0)))
        P.append(ring(f"Juramento_RingBand{side}", c, ctr, 0.235, 0.185, 0.0, 0.13, M["royal"], seg=20,
                      rot=(tilt, 0, 0), bevel=0.008))
    P += [
        blk("Juramento_Grip", c, (0, 0, -0.33), (0.17, 0.17, 0.62), M["royal"], 0.05),
        blk("Juramento_Ferrule", c, (0, 0, -0.03), (0.21, 0.21, 0.08), M["pgold"], 0.02),
        blk("Juramento_FerruleLow", c, (0, 0, -0.63), (0.21, 0.21, 0.08), M["pgold"], 0.02),
        ring("Juramento_Pommel", c, (0, -0.86), 0.2, 0.09, 0.0, 0.16, M["pgold"], seg=4),
    ]
    for i, z in enumerate((-0.22, -0.44)):
        P.append(blk(f"Juramento_Wrap{i}", c, (0, 0, z), (0.19, 0.19, 0.05), M["lsilver"], 0.015, rot=(0, 14, 0)))
    return P


# ------------------------------------------------------------------ 03 Presa de Dracovórnio (rare dagger)

DRACO_BLADE = [(0.18, 0.32), (0.33, 0.6), (0.42, 0.98), (0.41, 1.36), (0.3, 1.7), (0.12, 2.0), (-0.12, 2.2),
               (-0.4, 2.32), (-0.26, 2.1), (-0.16, 1.86), (-0.12, 1.56), (-0.15, 1.24), (-0.22, 0.92), (-0.24, 0.6),
               (-0.18, 0.32)]


def draco(c, M):
    P = [
        # fang blade: ivory, convex cutting edge on +X, tip curling to -X
        prism("Draco_Blade", c, DRACO_BLADE, 0.0, 0.14, M["bone"], 0.03),
        # wide obsidian spine along the concave back (carries the bone plates and the crystals)
        prism("Draco_Spine", c, [(-0.18, 0.32), (-0.24, 0.6), (-0.22, 0.92), (-0.15, 1.24), (-0.12, 1.56),
                                 (-0.16, 1.86), (-0.26, 2.1), (-0.36, 2.27), (-0.18, 2.06), (-0.02, 1.8), (0.03, 1.52),
                                 (0.01, 1.22), (-0.05, 0.9), (-0.06, 0.58), (-0.02, 0.32)], 0.0, 0.17,
              M["obsidian"], 0.02),
        # guard: obsidian block, amber hook curving up along the edge side, small obsidian spur
        blk("Draco_Guard", c, (0, 0, 0.2), (0.46, 0.22, 0.16), M["obsidian"], 0.04),
        prism("Draco_Hook", c, [(0.16, 0.16), (0.32, 0.18), (0.46, 0.38), (0.5, 0.62), (0.4, 0.48), (0.28, 0.32)],
              0.0, 0.12, M["amber"], 0.02),
        prism("Draco_Spur", c, [(-0.2, 0.14), (-0.33, 0.12), (-0.44, 0.0), (-0.3, 0.24)], 0.0, 0.12, M["obsidian"],
              0.02),
        blk("Draco_Ferrule", c, (0, 0, 0.05), (0.2, 0.2, 0.16), M["amber"], 0.025),
        blk("Draco_Grip", c, (0, 0, -0.3), (0.16, 0.16, 0.56), M["wine"], 0.05),
        # SIGNATURE pommel: big curled obsidian horn with an amber tip
        prism("Draco_Horn", c, [(-0.13, -0.55), (0.0, -0.78), (0.2, -0.94), (0.44, -0.96), (0.62, -0.82),
                                (0.69, -0.56), (0.64, -0.3), (0.57, -0.46), (0.53, -0.66), (0.41, -0.79),
                                (0.2, -0.77), (0.07, -0.64), (0.05, -0.55)], 0.0, 0.16, M["obsidian"], 0.02),
        prism("Draco_HornTip", c, [(0.58, -0.42), (0.69, -0.46), (0.66, -0.22), (0.6, -0.18)], 0.0, 0.17, M["amber"],
              0.015),
    ]
    # bone plates layered along the spine like armour scales pointing back to the hilt (show on both faces)
    for i, (x, z, s) in enumerate(((-0.1, 0.64, 1.0), (-0.07, 0.98, 0.95), (-0.05, 1.31, 0.85), (-0.08, 1.62, 0.7))):
        pts = [(x - 0.15 * s, z + 0.12 * s), (x + 0.15 * s, z + 0.14 * s), (x + 0.13 * s, z - 0.02 * s),
               (x, z - 0.14 * s), (x - 0.13 * s, z - 0.04 * s)]
        P.append(prism(f"Draco_Plate{i}", c, pts, 0.0, 0.22, M["bone"], 0.015))
    # amethyst crystal clusters growing out of the back
    for i, (x, z, s, a) in enumerate(((-0.24, 0.72, 1.2, 0), (-0.2, 0.86, 0.6, 25), (-0.18, 1.12, 1.0, 0),
                                      (-0.15, 1.5, 0.8, 0), (-0.14, 1.62, 0.45, 30))):
        pts = rot2([(x + 0.04 * s, z - 0.08 * s), (x + 0.06 * s, z + 0.08 * s), (x - 0.3 * s, z + 0.3 * s),
                    (x - 0.14 * s, z - 0.02 * s)], a, (x, z))
        P.append(prism(f"Draco_Crystal{i}", c, pts, 0.0, 0.13 * s, M["amethyst"], 0.015))
    for i, z in enumerate((-0.14, -0.3, -0.46)):
        P.append(blk(f"Draco_Wrap{i}", c, (0, 0, z), (0.19, 0.19, 0.05), M["obsidian"], 0.015, rot=(0, -12, 0)))
    return P


# ------------------------------------------------------------------ 04 Quebra-Escamas (epic greatsword)

def escamas(c, M):
    P = [
        # broad steel blade, big diagonal chisel tip
        prism("Escamas_Blade", c, [(-0.58, 0.42), (0.58, 0.42), (0.56, 4.85), (0.42, 5.05), (-0.56, 4.3)], 0.0, 0.24,
              M["bsteel"], 0.05),
        # SIGNATURE: architectural blade — big charcoal field following the chisel tip, a steel arrow inside it
        prism("Escamas_Field", c, [(-0.34, 0.5), (0.34, 0.5), (0.34, 4.6), (-0.34, 4.08)], 0.0, 0.28,
              M["charcoal"], 0.03),
        prism("Escamas_Arrow", c, [(-0.24, 1.3), (-0.13, 1.3), (0.0, 3.3), (0.13, 1.3), (0.24, 1.3), (0.0, 3.7)], 0.0,
              0.32, M["bsteel"], 0.02),
        # burnt-red chevron stripes over the blade base
        prism("Escamas_Stripe0", c, [(-0.28, 0.62), (0.0, 0.84), (0.28, 0.62), (0.28, 0.74), (0.0, 0.96),
                                     (-0.28, 0.74)], 0.0, 0.36, M["burnt"], 0.012),
        prism("Escamas_Stripe1", c, [(-0.28, 0.86), (0.0, 1.08), (0.28, 0.86), (0.28, 0.98), (0.0, 1.2),
                                     (-0.28, 0.98)], 0.0, 0.36, M["burnt"], 0.012),
        # heavy bronze bracket guard: crossbar + upturned ends hugging the blade, charcoal inset, red bars
        blk("Escamas_Guard", c, (0, 0, 0.28), (1.44, 0.4, 0.26), M["bronze"], 0.06),
        prism("Escamas_GuardEndR", c, [(0.56, 0.18), (0.76, 0.18), (0.8, 0.62), (0.7, 0.9), (0.58, 0.72)], 0.0,
              0.38, M["bronze"], 0.03),
        blk("Escamas_GuardInset", c, (0, 0, 0.28), (0.72, 0.44, 0.14), M["charcoal"], 0.02),
        blk("Escamas_GuardBarL", c, (-0.5, 0, 0.28), (0.2, 0.44, 0.16), M["burnt"], 0.02),
        blk("Escamas_GuardBarR", c, (0.5, 0, 0.28), (0.2, 0.44, 0.16), M["burnt"], 0.02),
        blk("Escamas_Grip", c, (0, 0, -0.57), (0.21, 0.21, 1.52), M["rbrown"], 0.06),   # top tucked into the guard
        blk("Escamas_Pommel", c, (0, 0, -1.42), (0.32, 0.3, 0.16), M["bronze"], 0.05),
        prism("Escamas_PommelSpike", c, [(0.12, -1.48), (0.0, -1.74), (-0.12, -1.48)], 0.0, 0.22, M["bronze"], 0.02),
    ]
    P.append(prism("Escamas_GuardEndL", c, flip([(0.56, 0.18), (0.76, 0.18), (0.8, 0.62), (0.7, 0.9), (0.58, 0.72)]),
                   0.0, 0.38, M["bronze"], 0.03))
    for i, z in enumerate((-0.06, -0.68, -1.3)):
        P.append(blk(f"Escamas_Band{i}", c, (0, 0, z), (0.25, 0.25, 0.08), M["bronze"], 0.02))
    for i, z in enumerate((-0.37, -0.99)):
        P.append(blk(f"Escamas_Wrap{i}", c, (0, 0, z), (0.23, 0.23, 0.05), M["charcoal"], 0.015, rot=(0, 12, 0)))
    return P


# ------------------------------------------------------------------ 05 Gêmeas da Aurora Arcana (legendary dual)

AURORA_A_BLADE = [(0.16, 0.3), (0.25, 0.55), (0.24, 0.8), (0.2, 1.0), (0.26, 1.25), (0.31, 1.5), (0.27, 1.75),
                  (0.24, 1.98), (0.29, 2.22), (0.27, 2.48), (0.18, 2.72), (0.04, 2.98), (-0.14, 3.2), (-0.26, 3.32),
                  (-0.14, 3.02), (-0.06, 2.75), (-0.08, 2.5), (-0.16, 2.28), (-0.13, 2.02), (-0.06, 1.8),
                  (-0.1, 1.56), (-0.2, 1.32), (-0.18, 1.06), (-0.1, 0.86), (-0.14, 0.62), (-0.21, 0.45), (-0.16, 0.3)]
AURORA_A_HEART = [(0.05, 0.48), (0.13, 0.8), (0.12, 1.05), (0.17, 1.35), (0.2, 1.6), (0.15, 1.9), (0.17, 2.2),
                  (0.12, 2.5), (0.0, 2.78), (-0.1, 2.95), (-0.06, 2.7), (-0.04, 2.45), (-0.07, 2.2), (-0.01, 1.9),
                  (-0.01, 1.65), (-0.08, 1.4), (-0.08, 1.15), (-0.02, 0.9), (-0.04, 0.65), (-0.06, 0.48)]


def aurora_a(c, M):
    """Sun sword: wavy turquoise blade with a pink-pearl heart, rose-gold sunburst guard."""
    P = [
        prism("AuroraA_Blade", c, AURORA_A_BLADE, 0.0, 0.13, M["turq"], 0.03),
        prism("AuroraA_Heart", c, AURORA_A_HEART, 0.0, 0.17, M["pinkpearl"], 0.015),
        # SIGNATURE (A): sunburst guard
        prism("AuroraA_SunRays", c, star((0, 0.16), [0.38, 0.22] * 10), 0.0, 0.12, M["rosegold"], 0.015),
        prism("AuroraA_SunDisc", c, circle((0, 0.16), 0.2, 16), 0.0, 0.17, M["rosegold"], 0.02),
        prism("AuroraA_SunGem", c, circle((0, 0.16), 0.09, 8, 22.5), 0.0, 0.22, M["turq"], 0.015),
        blk("AuroraA_Grip", c, (0, 0, -0.34), (0.16, 0.16, 0.62), M["teal"], 0.05),
        blk("AuroraA_Ferrule", c, (0, 0, -0.06), (0.2, 0.2, 0.08), M["rosegold"], 0.02),
        blk("AuroraA_FerruleLow", c, (0, 0, -0.64), (0.2, 0.2, 0.08), M["rosegold"], 0.02),
        prism("AuroraA_Pommel", c, [(0, -0.66), (0.12, -0.81), (0, -0.97), (-0.12, -0.81)], 0.0, 0.16, M["rosegold"],
              0.02),
        prism("AuroraA_PommelGem", c, [(0, -0.74), (0.05, -0.81), (0, -0.88), (-0.05, -0.81)], 0.0, 0.2, M["turq"],
              0.01),
    ]
    for i, z in enumerate((-0.24, -0.44)):
        P.append(blk(f"AuroraA_Wrap{i}", c, (0, 0, z), (0.18, 0.18, 0.05), M["rosegold"], 0.015, rot=(0, 14, 0)))
    return P


def aurora_b(c, M):
    """Arcane night sword: straight violet blade with a night-blue ridge, orbit-ring guard around a violet orb."""
    P = [
        prism("AuroraB_Blade", c, mirror([(0, 3.42), (0.13, 3.0), (0.22, 2.45), (0.21, 1.4), (0.16, 0.4),
                                          (0.13, 0.3)]), 0.0, 0.13, M["violet"], 0.03),
        prism("AuroraB_Ridge", c, [(0, 3.2), (0.045, 2.8), (0.045, 0.45), (-0.045, 0.45), (-0.045, 2.8)], 0.0, 0.17,
              M["night"], 0.012),
        # SIGNATURE (B): orbit rings around a violet orb (an armillary, the night to the other sword's sun)
        orb("AuroraB_Orb", c, (0, 0, 0.16), 0.13, M["violet"]),
        ring("AuroraB_OrbitA", c, (0, 0.16), 0.31, 0.25, 0.0, 0.06, M["psilver"], seg=20),
        ring("AuroraB_OrbitB", c, (0, 0.16), 0.27, 0.22, 0.0, 0.05, M["psilver"], seg=20, rot=(0, 35, 65)),
        blk("AuroraB_Grip", c, (0, 0, -0.34), (0.16, 0.16, 0.62), M["night"], 0.05),
        blk("AuroraB_Ferrule", c, (0, 0, -0.02), (0.2, 0.2, 0.12), M["psilver"], 0.02),   # reaches the orb
        blk("AuroraB_FerruleLow", c, (0, 0, -0.64), (0.2, 0.2, 0.08), M["psilver"], 0.02),
        prism("AuroraB_Pommel", c, [(0, -0.66), (0.12, -0.81), (0, -0.97), (-0.12, -0.81)], 0.0, 0.16, M["psilver"],
              0.02),
        prism("AuroraB_PommelGem", c, [(0, -0.74), (0.05, -0.81), (0, -0.88), (-0.05, -0.81)], 0.0, 0.2, M["violet"],
              0.01),
    ]
    for i, z in enumerate((-0.24, -0.44)):
        P.append(blk(f"AuroraB_Wrap{i}", c, (0, 0, z), (0.18, 0.18, 0.05), M["psilver"], 0.015, rot=(0, -14, 0)))
    return P


# ------------------------------------------------------------------ 06 Lança do Dragão Celeste (mythic spear)

CELESTE_HORN = [(0.12, 3.15), (0.34, 3.17), (0.56, 3.3), (0.72, 3.55), (0.79, 3.9), (0.74, 4.25), (0.6, 4.55),
                (0.62, 4.2), (0.6, 3.92), (0.5, 3.68), (0.36, 3.5), (0.2, 3.4)]
CELESTE_HORN_IN = [(0.34, 3.3), (0.54, 3.42), (0.66, 3.62), (0.7, 3.9), (0.66, 4.16), (0.6, 3.95), (0.54, 3.72),
                   (0.42, 3.54), (0.3, 3.46)]
CELESTE_WING = [(0.16, 3.13), (0.42, 3.02), (0.74, 2.78), (0.62, 3.02), (0.46, 3.18), (0.22, 3.24)]


def celeste(c, M):
    P = [
        blk("Celeste_Shaft", c, (0, 0, 0.3), (0.16, 0.16, 5.2), M["dblue"], 0.05),
        # gold crown collar under the head
        blk("Celeste_Collar", c, (0, 0, 2.85), (0.24, 0.24, 0.3), M["lgold"], 0.05),
        prism("Celeste_Crown", c, [(0.18, 2.95), (0.3, 3.05), (0.16, 3.13), (-0.16, 3.13), (-0.3, 3.05),
                                   (-0.18, 2.95)], 0.0, 0.2, M["lgold"], 0.02),
        # central blade
        prism("Celeste_Blade", c, mirror([(0, 5.0), (0.08, 4.75), (0.13, 4.15), (0.14, 3.55), (0.11, 3.2)]), 0.0,
              0.13, M["csilver"], 0.03),
        prism("Celeste_BladeLine", c, [(0, 4.7), (0.03, 4.1), (0.03, 3.4), (-0.03, 3.4), (-0.03, 4.1)], 0.0, 0.16,
              M["sky"], 0.008),
        # SIGNATURE: draconic head — two swept horns (pearl, sky inner) and lower wings, gold compass star at the core
        prism("Celeste_HornR", c, CELESTE_HORN, 0.0, 0.12, M["wpearl"], 0.025),
        prism("Celeste_HornL", c, flip(CELESTE_HORN), 0.0, 0.12, M["wpearl"], 0.025),
        prism("Celeste_HornInR", c, CELESTE_HORN_IN, 0.0, 0.15, M["sky"], 0.012),
        prism("Celeste_HornInL", c, flip(CELESTE_HORN_IN), 0.0, 0.15, M["sky"], 0.012),
        prism("Celeste_WingR", c, CELESTE_WING, 0.0, 0.1, M["wpearl"], 0.015),
        prism("Celeste_WingL", c, flip(CELESTE_WING), 0.0, 0.1, M["wpearl"], 0.015),
        prism("Celeste_Star", c, star((0, 3.27), [0.3, 0.07, 0.17, 0.07] * 4), -0.02, 0.14, M["lgold"], 0.015),
        prism("Celeste_StarGem", c, circle((0, 3.27), 0.055, 8, 22.5), -0.02, 0.2, M["sky"], 0.01),
        blk("Celeste_Grip", c, (0, 0, 0.0), (0.19, 0.19, 1.1), M["night"], 0.05),
        blk("Celeste_ButtCap", c, (0, 0, -2.35), (0.21, 0.21, 0.12), M["lgold"], 0.03),
        prism("Celeste_ButtSpike", c, [(0.1, -2.4), (0.0, -2.66), (-0.1, -2.4)], 0.0, 0.16, M["lgold"], 0.015),
    ]
    for i, z in enumerate((2.6, 2.42, 1.5, 0.6, -0.6, -1.5)):
        P.append(blk(f"Celeste_Band{i}", c, (0, 0, z), (0.22, 0.22, 0.07), M["lgold"], 0.02))
    return P


# ------------------------------------------------------------------ build

BLADES = {  # object -> sharpen edge width
    "Patrulheiro_Blade": 0.07, "Juramento_Blade": 0.08, "Draco_Blade": 0.07, "Escamas_Blade": 0.13,
    "AuroraA_Blade": 0.06, "AuroraB_Blade": 0.06, "Celeste_Blade": 0.05,
}

SLOTS = [  # (collection / empty name, builder, x, grip height)
    ("COMMON_SPEAR_LANCA_DO_PATRULHEIRO", patrulheiro, 0.0, 2.65),
    ("UNCOMMON_SWORD_ESPADA_DO_JURAMENTO", juramento, 2.0, 1.1),
    ("RARE_DAGGER_PRESA_DE_DRACOVORNIO", draco, 3.6, 0.95),
    ("EPIC_GREATSWORD_QUEBRA_ESCAMAS", escamas, 5.6, 1.8),
    ("MYTHIC_SPEAR_LANCA_DO_DRAGAO_CELESTE", celeste, 10.4, 2.7),
]
DUAL = "LEGENDARY_DUAL_SWORDS_GEMEAS_DA_AURORA_ARCANA"


def build():
    M = materials()
    w1.EDGE_MAT["edge"] = M["edge"]
    root = bpy.data.collections.get(ROOT) or bpy.data.collections.new(ROOT)
    if root.name not in bpy.context.scene.collection.children:
        bpy.context.scene.collection.children.link(root)
    made = {}
    for name, fn, x, z in SLOTS:
        c = coll(name, root)
        made[name] = finish(c, name, fn(c, M), (x, 0, z))
    dual = coll(DUAL, root)
    ca, cb = coll("SWORD_A", dual), coll("SWORD_B", dual)
    made["SWORD_A"] = finish(ca, "LEGENDARY_DUAL_SWORDS_GEMEAS_SWORD_A", aurora_a(ca, M), (7.5, 0, 1.05))
    made["SWORD_B"] = finish(cb, "LEGENDARY_DUAL_SWORDS_GEMEAS_SWORD_B", aurora_b(cb, M), (8.5, 0, 1.05))
    for n, e in BLADES.items():
        w1.sharpen(bpy.data.objects[n], edge=e)
    return made


def check(tol=0.005):
    """Self-check after build(): every part of a weapon touches the rest (bounding boxes), so nothing floats.
    Returns {weapon empty: [loose part names]} — empty dict means all weapons are one connected piece."""
    dg = bpy.context.evaluated_depsgraph_get()
    bad = {}
    for e in [o for o in bpy.data.objects if o.type == "EMPTY" and o.users_collection[0].name in
              {s[0] for s in SLOTS} | {"SWORD_A", "SWORD_B"}]:
        B = []
        for ob in e.children_recursive:
            if ob.type != "MESH" or ob.hide_render:
                continue
            ev = ob.evaluated_get(dg)
            pts = [ob.matrix_world @ v.co for v in ev.to_mesh().vertices]
            ev.to_mesh_clear()
            B.append((ob.name, [min(p[i] for p in pts) for i in range(3)], [max(p[i] for p in pts) for i in range(3)]))
        seen, todo = {0}, [0]
        while todo:
            a = B[todo.pop()]
            for j, b in enumerate(B):
                if j not in seen and all(a[1][i] <= b[2][i] + tol and b[1][i] <= a[2][i] + tol for i in range(3)):
                    seen.add(j)
                    todo.append(j)
        loose = [B[j][0] for j in range(len(B)) if j not in seen]
        if loose:
            bad[e.name] = loose
    return bad
