"""SOVAQ STUDIOS — World 3 gacha weapons (anime). Same pipeline and visual language as Worlds 1-2 (w1_weapons.py,
w2_weapons.py): softened prisms, blocks and lathed parts, hand-painted materials (tf_mats), ink outline at export.
Unlike Worlds 1-2 these are named weapons from existing anime, so every shape follows the canonical design (official
art + the series wikis, listed in documentation/World03_Gacha_Weapons_Notes.md). Where the Gemini board disagrees
with canon, canon wins.

Conventions (same as Worlds 1-2): studs, blade/shaft along +Z, flat face toward -Y, single cutting edges toward +X,
each weapon is an Empty at the GRIP point (top of the grip, just under the guard; on the spear, where the hand holds)
parenting its pieces, in its own collection under WORLD_03_GACHA_WEAPONS. Lengths follow the World 1 sizes per class
(spear ~7.6, greatsword ~6.7, sword ~4.6, dagger ~3.1, dual ~4.4) because the animations were tuned with them. The
True Shikai is the exception: canon makes the two blades clearly different sizes (large 5.1, small 3.2).
"""
import math

import bmesh
import bpy
from mathutils import Vector

import cuhkit as k
import tf_mats
import w1_weapons as w1
import w2_weapons as w2
from tf_roblox import blk, prism

ROOT = "WORLD_03_GACHA_WEAPONS"
coll, mirror, finish = w1.coll, w1.mirror, w1.finish
ring, orb, cut = w2.ring, w2.orb, w2.cut


# ------------------------------------------------------------------ materials (painted, canonical colours)

def materials():
    tf_mats.HEIGHT = 5.5
    M = {}

    def p(key, base, shadow, light, line=0.7, edge=0.35, rough=0.6, ink="#121216"):
        dark = max(int(base[i:i + 2], 16) for i in (1, 3, 5)) < 0x40
        t = tf_mats.T(f"W3_{key}")
        # brush dabs add ±strokes in linear: subtle on World 2's mid tones, grey speckle on near-black, so scale down
        M[key] = t.out(t.painted(base, shadow, light, ink=ink, line=line, edge=edge, strokes=0.005 if dark else 0.02),
                       rough, base)
        if dark:                                  # a 4% sky reflection greys black out in the preview
            t.bsdf.inputs["Specular IOR Level"].default_value = 0.15     # (preview only — the bake is the colour)
    # 01 Nichirin (Tanjiro): obsidian-black blade, pale cutting edge, silver habaki, black spoked tsuba,
    #    black ito wrap showing red diamonds
    # black blades: anime-style cool blue-grey light on the edges, faces stay black
    p("nblade", "#202126", "#08080a", "#5a6578", edge=0.3, rough=0.5)
    p("nedge", "#b9bfc8", "#5e646d", "#ffffff", line=0.3, edge=0.8, rough=0.2)
    p("nhabaki", "#8f959d", "#43484f", "#dfe3e8", edge=0.5, rough=0.3)
    p("niron", "#222327", "#08080a", "#4a4d55", edge=0.25, rough=0.55)
    p("nito", "#1c1c20", "#060607", "#4b4b54", rough=0.85)
    p("nred", "#a31c24", "#43060a", "#e4555d", line=0.4, rough=0.6)
    # 02 White Light Chakra Sabre: bright steel blade, plain dark-grey handle, darker tsuba and cap
    p("ssteel", "#d3d8df", "#6a717b", "#ffffff", edge=0.6, rough=0.3)
    p("sedge", "#f2f5f8", "#9aa3ad", "#ffffff", line=0.3, edge=0.8, rough=0.2)
    p("shabaki", "#8f959d", "#3f444a", "#d9dde2", edge=0.55, rough=0.35)
    p("sgray", "#474a50", "#18191c", "#80848c", rough=0.8)
    p("sdark", "#2f3136", "#0e0f11", "#6a6e76", edge=0.5, rough=0.5)
    # 03 Gae Bolg: crimson all over; brighter scarlet head and vine cords
    p("crimson", "#860a12", "#2e0104", "#c8323a", edge=0.35, rough=0.3)
    p("scarlet", "#a8121b", "#420206", "#e2484c", edge=0.4, rough=0.25)
    p("gedge", "#e8454a", "#8a0d14", "#ffb3ae", line=0.3, edge=0.6, rough=0.2)
    # 04 Elucidator: pitch black with light-grey trim / Dark Repulser: aqua crystal, teal fuller, aquamarine gem,
    #    dark grip
    p("eblack", "#17181c", "#050506", "#566174", edge=0.3, rough=0.5)
    p("egray", "#b6bcc5", "#5c6269", "#f4f6f9", line=0.3, edge=0.7, rough=0.25)
    p("aqua", "#5bdccb", "#137a73", "#dcfffa", line=0.4, edge=0.5, rough=0.15)
    p("aedge", "#ecfffc", "#93dcd3", "#ffffff", line=0.3, edge=0.8, rough=0.1)
    p("teal", "#1d9d94", "#08433f", "#72e2d8", line=0.3, rough=0.2)
    p("gem", "#3fc4dc", "#0d5d73", "#d0f8ff", line=0.3, edge=0.4, rough=0.1)
    p("dslate", "#1f3541", "#0a141a", "#527886", rough=0.75)
    # 05 Dragon Slayer: raw iron slab with lighter ground edges, dark iron fittings, bandage-wrapped grip, rag
    p("riron", "#666a71", "#2a2d32", "#a3a8ae", edge=0.45, rough=0.75)
    p("riedge", "#9a9fa6", "#50555b", "#dfe2e6", line=0.4, edge=0.6, rough=0.55)
    p("diron", "#4b4f55", "#1a1c20", "#8c9199", edge=0.5, rough=0.65)
    p("cloth", "#7d7264", "#352d24", "#bbae9b", rough=0.95)
    p("rag", "#a3998b", "#554c41", "#dcd2c3", rough=0.95)
    # 06 True Shikai: both blades purely black, dark-steel cutting edge, black cloth on the hilts
    p("zblack", "#151518", "#040405", "#525c6e", edge=0.3, rough=0.5)
    p("zedge", "#6e747e", "#2b2e33", "#b9bec6", line=0.3, edge=0.6, rough=0.25)
    p("zcloth", "#2b2b31", "#0b0b0d", "#5d5d67", rough=0.9)
    return M


# ------------------------------------------------------------------ shape helpers

def lathe(name, c, prof, mat, seg=12):
    """Round part: revolve a (radius, z) profile around the local Z axis; radius 0 closes the end with a pole.
    End the profile with a small chamfer ring so smooth shading stays crisp at the rims."""
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    rings = []
    for r, z in prof:
        if r <= 1e-6:
            rings.append([bm.verts.new((0.0, 0.0, z))])
        else:
            rings.append([bm.verts.new((r * math.cos(2 * math.pi * i / seg), r * math.sin(2 * math.pi * i / seg), z))
                          for i in range(seg)])
    for a, b in zip(rings, rings[1:]):
        for i in range(seg):
            j = (i + 1) % seg
            if len(a) == 1:
                bm.faces.new((a[0], b[i], b[j]))
            elif len(b) == 1:
                bm.faces.new((a[i], a[j], b[0]))
            else:
                bm.faces.new((a[i], a[j], b[j], b[i]))
    for end in (rings[0], rings[-1]):
        if len(end) > 1:
            bm.faces.new(end)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(name, me)
    c.objects.link(o)
    me.materials.append(mat)
    return k.smooth(o)


def wrap_profile(z_top, z_bot, r_lo, r_hi, step):
    """Lathe profile of a cloth/bandage-wrapped grip: radius alternates between bands."""
    n = max(2, int(round((z_top - z_bot) / step)))
    prof = [(0.0, z_top)]
    for i in range(n + 1):
        prof.append((r_hi if i % 2 else r_lo, z_top - (z_top - z_bot) * i / n))
    return prof + [(0.0, z_bot)]


def helix(name, c, r_helix, r_tube, z0, z1, turns, phase, mat, sides=5, per_turn=10):
    """A cord spiralling round the Z axis (vine wrap), tapered at both ends so it grows out of the shaft."""
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    n = max(2, int(turns * per_turn) + 1)
    rise = (z1 - z0) / turns                                  # height gained per turn
    rings = []
    for i in range(n):
        t = i / (n - 1)
        a = phase + 2 * math.pi * turns * t
        ctr = Vector((r_helix * math.cos(a), r_helix * math.sin(a), z0 + (z1 - z0) * t))
        rad = Vector((math.cos(a), math.sin(a), 0.0))         # outward from the shaft
        tng = (Vector((-math.sin(a), math.cos(a), 0.0)) * 2 * math.pi * r_helix + Vector((0, 0, rise))).normalized()
        bin_ = tng.cross(rad).normalized()                    # cross-section = plane of rad and bin_
        rr = r_tube * min(1.0, 0.35 + 0.65 * min(t, 1 - t) * 8)
        rings.append([bm.verts.new(ctr + rr * (math.cos(2 * math.pi * j / sides) * rad +
                                               math.sin(2 * math.pi * j / sides) * bin_)) for j in range(sides)])
    for a, b in zip(rings, rings[1:]):
        for j in range(sides):
            bm.faces.new((a[j], a[(j + 1) % sides], b[(j + 1) % sides], b[j]))
    bm.faces.new(rings[0])
    bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(name, me)
    c.objects.link(o)
    me.materials.append(mat)
    return k.smooth(o)


def wheel(name, c, z, r_out, r_rim, r_hub, thick, spokes, mat, seg=48):
    """Openwork round guard (tsuba) in the XY plane at height z: outer rim, solid hub, `spokes` radial spokes with
    open gaps. Built flat and given thickness by Solidify; Edge Split keeps the flat faces crisp without a bevel."""
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()

    def circ(r):
        return [bm.verts.new((r * math.cos(2 * math.pi * i / seg), r * math.sin(2 * math.pi * i / seg), 0.0))
                for i in range(seg)]
    O, R, H = circ(r_out), circ(r_rim), circ(r_hub)
    ctr = bm.verts.new((0.0, 0.0, 0.0))
    step = seg // spokes
    for i in range(seg):
        j = (i + 1) % seg
        bm.faces.new((O[i], O[j], R[j], R[i]))
        bm.faces.new((H[i], H[j], ctr))
        if i % step == 0:
            bm.faces.new((R[i], R[j], H[j], H[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(name, me)
    c.objects.link(o)
    o.location.z = z
    me.materials.append(mat)
    s = o.modifiers.new("Solidify", "SOLIDIFY")
    s.thickness = thick
    s.offset = 0.0
    es = o.modifiers.new("EdgeSplit", "EDGE_SPLIT")
    es.split_angle = math.radians(50)
    return k.smooth(o)


# ------------------------------------------------------------------ blade finishing

EDGE1 = {}    # single-edged blade name -> (edge-side outline indices, outline size, bevel width, edge material)
EDGE2 = {}    # double-edged blade / trimmed guard name -> (bevel width, edge material, pinch)


def sharpen_edge(obj, edge_idx, n, edge, mat, thin=0.16, back=0.6):
    """Single-edged blade: like w1.sharpen (bevel ground all round), but only the cutting side (outline points in
    edge_idx) is pinched to a knife edge and painted as polished edge; the spine keeps a blunt bevel."""
    me = obj.data
    bm = bmesh.new()
    bm.from_mesh(me)
    bm.verts.ensure_lookup_table()
    on_edge = {v: (v.index % n) in edge_idx for v in bm.verts[:2 * n]}    # prism(): front verts, then back verts
    caps = [f for f in bm.faces if abs(f.normal.y) > 0.9]
    res = bmesh.ops.inset_individual(bm, faces=caps, thickness=edge, depth=0.0, use_even_offset=True)
    for v, sharp in on_edge.items():
        v.co.y *= thin if sharp else back
    if mat.name not in [m.name for m in me.materials if m]:
        me.materials.append(mat)
    idx = [m.name if m else "" for m in me.materials].index(mat.name)
    for f in res["faces"]:
        outer = [v for v in f.verts if v in on_edge]
        if len(outer) == 2 and all(on_edge[v] for v in outer):
            f.material_index = idx
    for f in bm.faces:
        if len(f.verts) == 4 and all(on_edge.get(v, False) for v in f.verts):
            f.material_index = idx
    bm.normal_update()
    bm.to_mesh(me)
    bm.free()
    bv = obj.modifiers.get("Bevel")
    if bv:
        bv.width = 0.008


def single_edge(edge_side, spine_rev, tip=None):
    """Outline for a single-edged blade: edge points base->tip, optional tip, spine points tip->base."""
    pts = list(edge_side) + ([tip] if tip else []) + list(spine_rev)
    return pts, set(range(len(edge_side) + (1 if tip else 0)))


# ------------------------------------------------------------------ 01 Nichirin Sword — Tanjiro Kamado (common sword)

def nichirin_outline(z0=0.06, L=3.3):
    """Katana blade, edge on +X: gentle sori bending the point toward the spine (-X), slight taper, and a curved
    fukura on the kissaki that meets the spine at the point."""
    def xc(t):
        return -0.13 * t * t

    def w(t):
        return 0.175 - 0.045 * t
    ts = (0.0, 0.15, 0.3, 0.45, 0.6, 0.75, 0.9)
    edge = [(xc(t) + w(t) / 2, z0 + L * t) for t in ts]
    tip = (xc(1.0) - w(1.0) / 2, z0 + L)
    ctrl = (xc(1.0) + w(1.0) / 2 + 0.01, z0 + L - 0.06)
    fukura = [tuple((1 - s) ** 2 * a + 2 * s * (1 - s) * b + s * s * cc for a, b, cc in zip(edge[-1], ctrl, tip))
              for s in (0.3, 0.55, 0.8)]
    spine = [(xc(t) - w(t) / 2, z0 + L * t) for t in reversed(ts)]
    return single_edge(edge + fukura, spine, tip)


def nichirin(c, M):
    pts, eidx = nichirin_outline()
    blade = prism("Nichirin_Blade", c, pts, 0.0, 0.085, M["nblade"], 0.02)
    EDGE1[blade.name] = (eidx, len(pts), 0.04, M["nedge"])
    P = [
        blade,
        blk("Nichirin_Habaki", c, (0, 0, 0.13), (0.21, 0.115, 0.15), M["nhabaki"], 0.02),
        # SIGNATURE: Tanjiro's first tsuba — black wheel, rim and hub joined by 16 thin spokes (anime ep. 17)
        wheel("Nichirin_Tsuba", c, 0.03, 0.275, 0.228, 0.1, 0.065, 16, M["niron"]),
        blk("Nichirin_Fuchi", c, (0, 0, -0.04), (0.2, 0.155, 0.09), M["niron"], 0.025),
        blk("Nichirin_Tsuka", c, (0, 0, -0.6), (0.175, 0.135, 1.04), M["nito"], 0.035),
        blk("Nichirin_Kashira", c, (0, 0, -1.15), (0.2, 0.155, 0.1), M["niron"], 0.035),
    ]
    # black ito wrap shows red diamonds (hishigami) down both faces
    for i in range(6):
        z = -0.2 - 0.155 * i
        d = [(0, z + 0.066), (0.05, z), (0, z - 0.066), (-0.05, z)]
        for side, y in (("F", -0.07), ("B", 0.07)):
            P.append(prism(f"Nichirin_Hishi{side}{i}", c, d, y, 0.014, M["nred"], 0.004))
    return P


# ------------------------------------------------------------------ 02 White Light Chakra Sabre — Kakashi (uncommon dagger)

def sabre(c, M):
    """Narutopedia: 'a straight-bladed tantō with a small, circular hand-guard' (Sakumo's, passed to Kakashi)."""
    blade = prism("Sabre_Blade", c, mirror([(0, 2.2), (0.035, 2.02), (0.064, 1.7), (0.084, 1.22), (0.09, 0.62),
                                            (0.09, 0.12)]), 0.0, 0.06, M["ssteel"], 0.015)
    EDGE2[blade.name] = (0.035, M["sedge"], 0.15)
    return [
        blade,
        prism("Sabre_Ridge", c, [(0, 2.0), (0.011, 1.7), (0.012, 0.16), (-0.012, 0.16), (-0.011, 1.7)], 0.0, 0.068,
              M["sedge"], 0.004),
        blk("Sabre_Habaki", c, (0, 0, 0.1), (0.2, 0.1, 0.12), M["shabaki"], 0.02),
        ring("Sabre_Tsuba", c, (0, 0.03), 0.145, 0.025, 0.0, 0.05, M["sdark"], seg=20, rot=(90, 0, 0), bevel=0.012),
        prism("Sabre_Tsuka", c, [(-0.074, 0.02), (0.074, 0.02), (0.086, -0.8), (-0.086, -0.8)], 0.0, 0.13,
              M["sgray"], 0.03),
        blk("Sabre_Kashira", c, (0, 0, -0.84), (0.2, 0.15, 0.09), M["sdark"], 0.03),
    ]


# ------------------------------------------------------------------ 03 Gáe Bolg — Cú Chulainn / Lancer (rare spear)

GAE_HEAD = mirror([(0, 4.95), (0.055, 4.8), (0.1, 4.56), (0.125, 4.32), (0.12, 4.13),
                   (0.185, 4.01), (0.115, 4.03), (0.205, 3.89), (0.11, 3.91), (0.225, 3.77), (0.1, 3.79),
                   (0.075, 3.62)])


def gaebolg(c, M):
    """TYPE-MOON official render: all crimson; narrow head with a midrib and three back-pointing barbs per side at
    its base; rounded collar; shaft wound with red cords over most of its length; spiked butt."""
    head = prism("GaeBolg_Head", c, GAE_HEAD, 0.0, 0.07, M["scarlet"], 0.015)
    EDGE2[head.name] = (0.02, M["gedge"], 0.3)
    return [
        head,
        prism("GaeBolg_Midrib", c, [(0, 4.85), (0.022, 4.55), (0.028, 3.7), (-0.028, 3.7), (-0.022, 4.55)], 0.0,
              0.09, M["scarlet"], 0.008),
        lathe("GaeBolg_Collar", c, [(0.0, 3.36), (0.1, 3.36), (0.13, 3.4), (0.145, 3.47), (0.14, 3.54), (0.115, 3.6),
                                    (0.08, 3.64), (0.0, 3.65)], M["crimson"]),
        lathe("GaeBolg_Socket", c, [(0.0, 2.7), (0.074, 2.7), (0.08, 3.0), (0.095, 3.3), (0.1, 3.4), (0.0, 3.42)],
              M["crimson"], seg=10),
        lathe("GaeBolg_Shaft", c, [(0.0, -2.42), (0.072, -2.42), (0.072, 2.8), (0.0, 2.8)], M["crimson"], seg=10),
        lathe("GaeBolg_Butt", c, [(0.0, -2.75), (0.03, -2.66), (0.06, -2.56), (0.08, -2.48), (0.084, -2.42),
                                  (0.078, -2.36), (0.0, -2.35)], M["crimson"], seg=10),
        # SIGNATURE: two red cords winding round the shaft
        helix("GaeBolg_CordA", c, 0.08, 0.024, -1.75, 2.55, 6.5, 0.0, M["scarlet"]),
        helix("GaeBolg_CordB", c, 0.08, 0.024, -1.75, 2.55, 6.5, math.pi, M["scarlet"]),
    ]


# ------------------------------------------------------------------ 04 Elucidator + Dark Repulser — Kirito (epic dual)

ELU_GUARD = [(-0.12, -0.04), (0.12, -0.04), (0.36, -0.02), (0.5, 0.1), (0.4, 0.2), (0.3, 0.42), (0.18, 0.64),
             (0.14, 0.42), (0.13, 0.22), (-0.13, 0.22), (-0.2, 0.18), (-0.3, 0.24), (-0.37, 0.42), (-0.44, 0.22),
             (-0.34, 0.06)]


def elucidator(c, M):
    """SAO wiki: 'a pitch black sword with trims of gray', guard dropping down one side with part of the blade
    attached to it; blade outlined in light grey. Right hand."""
    blade = prism("Elucidator_Blade", c, mirror([(0, 3.42), (0.075, 3.22), (0.145, 3.0), (0.15, 1.6), (0.16, 0.12)]),
                  0.0, 0.07, M["eblack"], 0.02)
    guard = prism("Elucidator_Guard", c, ELU_GUARD, 0.0, 0.13, M["eblack"], 0.015)
    EDGE2[blade.name] = (0.035, M["egray"], 0.25)
    EDGE2[guard.name] = (0.028, M["egray"], 1.0)        # grey trim, no pinch
    return [
        blade, guard,
        ring("Elucidator_Emblem", c, (0, 0.09), 0.1, 0.072, 0.0, 0.15, M["egray"], seg=20),
        blk("Elucidator_EmblemX1", c, (0, 0, 0.09), (0.13, 0.145, 0.022), M["egray"], 0.006, rot=(0, 45, 0)),
        blk("Elucidator_EmblemX2", c, (0, 0, 0.09), (0.13, 0.145, 0.022), M["egray"], 0.006, rot=(0, -45, 0)),
        blk("Elucidator_Grip", c, (0, 0, -0.44), (0.15, 0.14, 0.82), M["eblack"], 0.035),
        lathe("Elucidator_Pommel", c, [(0.0, -1.0), (0.07, -1.0), (0.105, -0.97), (0.115, -0.92), (0.1, -0.87),
                                       (0.075, -0.84), (0.0, -0.83)], M["eblack"], seg=14),
    ]


def repulser(c, M):
    """SAO wiki: aqua crystal blade, crossguard 'like a pair of conjoined dagger blades' with a big aquamarine gem
    in the middle, straight grip darker than the blade. Left hand."""
    blade = prism("Repulser_Blade", c, mirror([(0, 3.44), (0.065, 3.26), (0.135, 3.04), (0.14, 1.5), (0.15, 0.14)]),
                  0.0, 0.07, M["aqua"], 0.02)
    EDGE2[blade.name] = (0.035, M["aedge"], 0.25)
    return [
        blade,
        prism("Repulser_Fuller", c, [(0, 3.0), (0.028, 2.84), (0.03, 0.4), (-0.03, 0.4), (-0.028, 2.84)], 0.0, 0.076,
              M["teal"], 0.006),
        prism("Repulser_Guard", c, [(0.47, 0.12), (0.24, 0.2), (0.0, 0.25), (-0.24, 0.2), (-0.47, 0.12),
                                    (-0.24, 0.04), (0.0, -0.01), (0.24, 0.04)], 0.0, 0.11, M["aqua"], 0.015),
        prism("Repulser_GuardUp", c, [(0, 0.5), (0.065, 0.3), (0, 0.18), (-0.065, 0.3)], 0.0, 0.09, M["aqua"], 0.01),
        prism("Repulser_GuardDown", c, [(0, -0.2), (0.055, -0.06), (0, 0.04), (-0.055, -0.06)], 0.0, 0.09,
              M["aqua"], 0.01),
        orb("Repulser_Gem", c, (0, 0, 0.12), 0.085, M["gem"]),
        blk("Repulser_Grip", c, (0, 0, -0.44), (0.15, 0.14, 0.82), M["dslate"], 0.035),
        blk("Repulser_Ferrule", c, (0, 0, -0.06), (0.17, 0.16, 0.05), M["aqua"], 0.012),
        blk("Repulser_FerruleLow", c, (0, 0, -0.82), (0.17, 0.16, 0.05), M["aqua"], 0.012),
        lathe("Repulser_Pommel", c, [(0.0, -1.03), (0.085, -0.93), (0.0, -0.83)], M["aqua"], seg=6),
    ]


# ------------------------------------------------------------------ 05 Dragon Slayer — Guts (legendary greatsword)

def dragonslayer(c, M):
    """Miura's colour art (Berserk wiki): plain iron slab with ground edges and a point; half-moon plate on the
    blade root carrying an eye and a hanging link; crossbar with pointed ends; bandaged grip; faceted pommel with a
    rag tied on."""
    blade = prism("DragonSlayer_Blade", c, mirror([(0, 5.1), (0.46, 4.36), (0.46, 0.15)]), 0.0, 0.2, M["riron"], 0.03)
    EDGE2[blade.name] = (0.16, M["riedge"], 0.35)
    arc = [(0.46 * math.cos(math.radians(a)), 0.2 + 0.46 * math.sin(math.radians(a))) for a in range(0, 181, 15)]
    inner = [(0.37 * math.cos(math.radians(a)), 0.2 + 0.37 * math.sin(math.radians(a))) for a in range(180, -1, -15)]
    P = [
        blade,
        prism("DragonSlayer_Plate", c, arc, 0.0, 0.25, M["diron"], 0.02),
        prism("DragonSlayer_PlateRim", c, arc + inner, 0.0, 0.3, M["diron"], 0.02),
        prism("DragonSlayer_Crossbar", c, [(-0.62, 0.0), (0.62, 0.0), (0.77, 0.1), (0.62, 0.21), (-0.62, 0.21),
                                           (-0.77, 0.1)], 0.0, 0.32, M["diron"], 0.03),
        blk("DragonSlayer_Eye", c, (0, -0.16, 0.42), (0.1, 0.07, 0.09), M["diron"], 0.02),
        ring("DragonSlayer_Link", c, (0, 0.32), 0.1, 0.058, -0.2, 0.055, M["diron"], seg=12, rot=(0, 0, 90)),
        lathe("DragonSlayer_Collar", c, [(0.0, -0.1), (0.12, -0.1), (0.135, -0.06), (0.135, 0.0), (0.0, 0.01)],
              M["diron"], seg=10),
        lathe("DragonSlayer_Grip", c, wrap_profile(-0.08, -1.32, 0.104, 0.118, 0.06), M["cloth"], seg=10),
        # faceted block pommel (octagon seen from the front), not a ball
        prism("DragonSlayer_Pommel", c, [(-0.1, -1.31), (0.1, -1.31), (0.16, -1.39), (0.16, -1.58), (0.1, -1.67),
                                         (-0.1, -1.67), (-0.16, -1.58), (-0.16, -1.39)], 0.0, 0.26, M["diron"], 0.03),
        prism("DragonSlayer_Rag", c, [(0.08, -1.33), (0.17, -1.35), (0.27, -1.72), (0.18, -1.76)], -0.08, 0.035,
              M["rag"], 0.008),
    ]
    for side, y in (("F", -1), ("B", 1)):
        P += w1.rivets(c, f"DragonSlayer_BarRivet{side}", [(-0.45, 0.1), (0.45, 0.1)], 0.17 * y, M["diron"], s=0.07)
        P += w1.rivets(c, f"DragonSlayer_PlateRivet{side}", [(-0.24, 0.32), (0.24, 0.32)], 0.135 * y, M["diron"],
                       s=0.06)
    return P


# ------------------------------------------------------------------ 06 True Shikai Zangetsu — Ichigo (mythic dual)

# widest (~0.45) around 60-75% of the blade, then a long sweep up to the point on the spine side (ch. 542 panel)
ZL_EDGE = [(0.16, 0.1), (0.22, 0.6), (0.27, 1.2), (0.31, 1.9), (0.33, 2.45), (0.31, 2.9), (0.24, 3.3), (0.12, 3.6),
           (-0.04, 3.84)]
ZL_SPINE = [(-0.19, 3.62), (-0.14, 2.9), (-0.112, 2.0), (-0.1, 1.0), (-0.1, 0.1)]     # tip -> base


def zangetsu_large(c, M):
    """Bleach wiki: 'two separate, purely black blades'. The large one is a khyber knife with the grip at the
    base of the blade and a handle extending back about a forearm's length, and 'a thin, hollowed-out portion
    running along the back edge of the blade from the base to the middle'. Hilt wrapped in cloth. Right hand."""
    pts, eidx = single_edge(ZL_EDGE, ZL_SPINE, (-0.27, 3.97))
    blade = prism("ZangetsuL_Blade", c, pts, 0.0, 0.085, M["zblack"], 0.02)
    EDGE1[blade.name] = (eidx, len(pts), 0.045, M["zedge"])
    slot = prism("ZangetsuL_SlotCutter", c, [(-0.035, 0.36), (0.035, 0.3), (0.07, 0.45), (0.075, 1.7), (0.015, 2.02),
                                              (-0.04, 1.86)], 0.0, 1.0, M["zblack"], 0.001)
    return [
        blade, cut(blade, slot),
        blk("ZangetsuL_Root", c, (0.03, 0, 0.06), (0.3, 0.12, 0.2), M["zblack"], 0.03),
        prism("ZangetsuL_Spur", c, [(0.12, 0.12), (0.3, 0.12), (0.31, 0.02), (0.22, -0.08), (0.12, -0.04)], 0.0, 0.1,
              M["zblack"], 0.02),
        lathe("ZangetsuL_Handle", c, wrap_profile(0.0, -1.06, 0.082, 0.092, 0.07), M["zcloth"], seg=10),
        lathe("ZangetsuL_Cap", c, [(0.0, -1.14), (0.08, -1.13), (0.1, -1.1), (0.1, -1.06), (0.0, -1.04)], M["zblack"],
              seg=10),
    ]


ZS_EDGE = [(0.37, 0.08), (0.4, 0.7), (0.4, 1.3), (0.35, 1.75), (0.24, 2.08), (0.06, 2.32)]
ZS_SPINE = [(-0.115, 2.1), (-0.09, 1.6), (-0.09, 0.08)]                               # tip -> base


def zangetsu_small(c, M):
    """Bleach wiki: the small one is arm-sized and 'resembles a trench knife', with 'an enclosed handle, with a
    portion acting like a hand guard'. Purely black, hilt wrapped in cloth. Left hand."""
    pts, eidx = single_edge(ZS_EDGE, ZS_SPINE, (-0.16, 2.44))
    blade = prism("ZangetsuS_Blade", c, pts, 0.0, 0.08, M["zblack"], 0.02)
    EDGE1[blade.name] = (eidx, len(pts), 0.045, M["zedge"])
    frame = prism("ZangetsuS_Frame", c, [(-0.09, -0.74), (-0.05, -0.78), (0.33, -0.78), (0.37, -0.74), (0.37, 0.1),
                                         (0.33, 0.14), (-0.05, 0.14), (-0.09, 0.1)], 0.0, 0.12, M["zblack"], 0.02)
    hole = prism("ZangetsuS_HoleCutter", c, [(0.08, -0.64), (0.25, -0.64), (0.27, -0.6), (0.27, -0.04), (0.25, 0.0),
                                             (0.08, 0.0)], 0.0, 1.0, M["zblack"], 0.001)
    P = [blade, frame, cut(frame, hole)]
    for i in range(5):
        P.append(blk(f"ZangetsuS_Wrap{i}", c, (0.0, 0, -0.08 - 0.12 * i), (0.19, 0.14, 0.05), M["zcloth"], 0.012,
                     rot=(0, 10, 0)))
    return P


# ------------------------------------------------------------------ build

SLOTS = [  # (collection / empty name, builder, x, grip height) — singles
    ("COMMON_SWORD_NICHIRIN_TANJIRO", nichirin, 0.0, 1.25),
    ("UNCOMMON_DAGGER_WHITE_LIGHT_CHAKRA_SABRE", sabre, 2.3, 0.95),
    ("RARE_SPEAR_GAE_BOLG", gaebolg, 4.5, 2.8),
    ("LEGENDARY_GREATSWORD_DRAGON_SLAYER", dragonslayer, 9.9, 1.72),
]
DUALS = [  # (set collection, [(sword collection / empty name, builder, x, grip height)]) — A = right hand
    ("EPIC_DUAL_SWORDS_ELUCIDATOR_DARK_REPULSER", [("EPIC_DUAL_SWORDS_ELUCIDATOR", elucidator, 6.6, 1.05),
                                                   ("EPIC_DUAL_SWORDS_DARK_REPULSER", repulser, 7.6, 1.08)]),
    ("MYTHIC_DUAL_SWORDS_TRUE_SHIKAI_ZANGETSU", [("MYTHIC_DUAL_SWORDS_ZANGETSU_LARGE", zangetsu_large, 12.3, 1.19),
                                                 ("MYTHIC_DUAL_SWORDS_ZANGETSU_SMALL", zangetsu_small, 13.3, 0.83)]),
]


def build():
    M = materials()
    root = bpy.data.collections.get(ROOT) or bpy.data.collections.new(ROOT)
    if root.name not in bpy.context.scene.collection.children:
        bpy.context.scene.collection.children.link(root)
    solo()                                      # cutters can only be hidden while their collection is in the view layer
    EDGE1.clear()
    EDGE2.clear()
    made = {}
    for name, fn, x, z in SLOTS:
        c = coll(name, root)
        made[name] = finish(c, name, fn(c, M), (x, 0, z))
    for set_name, swords in DUALS:
        s = coll(set_name, root)
        for name, fn, x, z in swords:
            c = coll(name, s)
            made[name] = finish(c, name, fn(c, M), (x, 0, z))
    for n, (idx, cnt, width, mat) in EDGE1.items():
        sharpen_edge(bpy.data.objects[n], idx, cnt, width, mat)
    for n, (width, mat, thin) in EDGE2.items():
        w1.EDGE_MAT["edge"] = mat
        w1.sharpen(bpy.data.objects[n], edge=width, thin=thin)
    return made


def weapons(root=ROOT):
    return [o for o in bpy.data.collections[root].all_objects if o.type == "EMPTY"]


def _parts(e, dg):
    for ob in e.children_recursive:
        if ob.type == "MESH" and not ob.hide_render:
            ev = ob.evaluated_get(dg)
            me = ev.to_mesh()
            yield ob, me
            ev.to_mesh_clear()


def check(tol=0.005, root=ROOT):
    """Self-check after build(): every part of a weapon touches the rest (bounding boxes), so nothing floats.
    Returns {weapon empty: [loose part names]} — empty dict means every weapon is one connected piece."""
    solo(root=root)                             # excluded collections are not evaluated
    dg = bpy.context.evaluated_depsgraph_get()
    bad = {}
    for e in weapons(root):
        B = []
        for ob, me in _parts(e, dg):
            pts = [ob.matrix_world @ v.co for v in me.vertices]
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


def stats(root=ROOT):
    """{weapon empty: (triangles before outline, length in studs)}."""
    solo(root=root)
    dg = bpy.context.evaluated_depsgraph_get()
    out = {}
    for e in weapons(root):
        tris, zs = 0, []
        for ob, me in _parts(e, dg):
            tris += sum(len(p.vertices) - 2 for p in me.polygons)
            zs += [(ob.matrix_world @ v.co).z for v in me.vertices]
        out[e.name] = (tris, round(max(zs) - min(zs), 2))
    return out


# ------------------------------------------------------------------ review stage + presentation renders

RARITY = {"COMMON": "#4f5864", "UNCOMMON": "#1e8a36", "RARE": "#1f5fd6", "EPIC": "#7a35d0", "LEGENDARY": "#b86a00",
          "MYTHIC": "#c8102e"}     # darkened so they read on the grey backdrop
LABELS = [  # (name, class, rarity) in board order; positioned under SLOTS / DUALS
    ("NICHIRIN SWORD\nTANJIRO KAMADO", "STANDARD SWORD", "COMMON"),
    ("WHITE LIGHT\nCHAKRA SABRE", "DAGGER", "UNCOMMON"),
    ("GÁE BOLG", "SPEAR", "RARE"),
    ("ELUCIDATOR &\nDARK REPULSER", "DUAL SWORDS", "EPIC"),
    ("DRAGON SLAYER", "GREATSWORD", "LEGENDARY"),
    ("TRUE SHIKAI\nZANGETSU", "DUAL SWORDS", "MYTHIC"),
]


def _emit(name, hexcol):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    e = nt.nodes.new("ShaderNodeEmission")
    e.inputs["Color"].default_value = tf_mats.lin(hexcol)
    nt.links.new(e.outputs[0], nt.nodes.new("ShaderNodeOutputMaterial").inputs["Surface"])
    return m


def stage():
    """Review stage: Cycles (the painted materials need Pointiness), Standard view, one sun from the front-left-top,
    a soft sky that lights the weapons and the mid-grey backdrop of the World 2 previews (black blades read on it)."""
    sc = bpy.context.scene
    try:
        sc.render.engine = "CYCLES"
    except TypeError:
        pass
    sc.cycles.samples = 64
    sc.cycles.use_denoising = True
    sc.view_settings.view_transform = "Standard"
    sc.view_settings.look = "None"
    world = sc.world or bpy.data.worlds.new("World")
    sc.world = world
    world.use_nodes = True
    nt = world.node_tree
    nt.nodes.clear()
    lp, mix = nt.nodes.new("ShaderNodeLightPath"), nt.nodes.new("ShaderNodeMixShader")
    sky, back = nt.nodes.new("ShaderNodeBackground"), nt.nodes.new("ShaderNodeBackground")
    sky.inputs["Color"].default_value = (0.62, 0.68, 0.78, 1)
    sky.inputs["Strength"].default_value = 0.55          # same sky and sun as tf_preview.setup (Worlds 1-2)
    back.inputs["Color"].default_value = tf_mats.lin("#9aa1ad")
    nt.links.new(lp.outputs["Is Camera Ray"], mix.inputs[0])
    nt.links.new(sky.outputs[0], mix.inputs[1])
    nt.links.new(back.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], nt.nodes.new("ShaderNodeOutputWorld").inputs["Surface"])
    st = coll("W3_Stage", sc.collection)
    sun = bpy.data.lights.new("W3_Sun", "SUN")
    sun.energy = 2.6
    sun.angle = 0.3
    so = bpy.data.objects.new("W3_Sun", sun)
    st.objects.link(so)
    so.rotation_euler = Vector((0.5, 0.8, -0.9)).to_track_quat("-Z", "Y").to_euler()
    return st


def labels(on=True):
    """Name + class/rarity under each weapon (rarity colour only in the label, never on the weapon)."""
    lc = coll("W3_Labels", bpy.context.scene.collection)
    if not on:
        return lc
    xs = [s[2] for s in SLOTS[:3]] + [sum(w[2] for w in DUALS[0][1]) / 2, SLOTS[3][2],
                                      sum(w[2] for w in DUALS[1][1]) / 2]
    white = _emit("W3_LabelInk", "#151922")
    for i, ((name, cls, rar), x) in enumerate(zip(LABELS, xs)):
        lines = name.count("\n") + 1
        for key, text, size, z, mat in (("Name", name, 0.2, -0.32, white),
                                        ("Meta", f"{cls} · {rar}", 0.15, -0.36 - 0.25 * lines, _emit(f"W3_Label{rar}", RARITY[rar]))):
            cu = bpy.data.curves.new(f"W3_Label{key}{i}", "FONT")
            cu.body = text
            cu.size = size
            cu.align_x = "CENTER"
            cu.align_y = "TOP"
            cu.materials.append(mat)
            o = bpy.data.objects.new(f"W3_Label{key}{i}", cu)
            lc.objects.link(o)
            o.location = (x, -0.6, z)
            o.rotation_euler = (math.radians(90), 0, 0)
    return lc


def camera(view):
    """'front' = orthographic line-up with labels, 'three_quarter' = perspective from front-left-top."""
    sc = bpy.context.scene
    st = bpy.data.collections["W3_Stage"]
    for o in [o for o in st.objects if o.type == "CAMERA"]:
        bpy.data.objects.remove(o, do_unlink=True)
    cd = bpy.data.cameras.new(f"W3_Cam_{view}")
    cam = bpy.data.objects.new(f"W3_Cam_{view}", cd)
    st.objects.link(cam)
    ctr = Vector((6.65, 0.0, 3.3))
    if view == "front":
        cd.type = "ORTHO"
        cd.ortho_scale = 16.2
        sc.render.resolution_x, sc.render.resolution_y = 2400, 1340
        cam.location = ctr + Vector((0, -30, 0))
    else:
        cd.lens = 55
        sc.render.resolution_x, sc.render.resolution_y = 2400, 1340
        cam.location = ctr + Vector((-0.38, -1, 0.24)).normalized() * 26.5
    cam.rotation_euler = (ctr - cam.location).to_track_quat("-Z", "Y").to_euler()
    sc.camera = cam
    return cam


def ink(on=True, px=2.2):
    """Preview outline with Freestyle lines on the weapons only. tf_preview's inverted hull needs backface culling,
    which Cycles ignores (and its AO then sees the hull), so it renders every weapon as a solid silhouette.
    The exported meshes still get their own 0.02 hull at export."""
    sc = bpy.context.scene
    sc.render.use_freestyle = on
    sc.render.line_thickness_mode = "ABSOLUTE"
    sc.render.line_thickness = px
    fs = bpy.context.view_layer.freestyle_settings
    ls = fs.linesets[0] if len(fs.linesets) else fs.linesets.new("Ink")
    ls.select_by_visibility = ls.select_by_edge_types = ls.select_by_collection = True
    ls.collection = bpy.data.collections[ROOT]
    for t in ("select_silhouette", "select_border", "select_external_contour", "select_contour"):
        setattr(ls, t, True)
    for t in ("select_crease", "select_material_boundary", "select_edge_mark", "select_suggestive_contour",
              "select_ridge_valley"):
        setattr(ls, t, False)
    ls.linestyle.color = (0.016, 0.012, 0.01)
    ls.linestyle.thickness = px


def render_previews(out_dir, which=("front", "three_quarter", "silhouettes"), final=True):
    """01 front line-up with labels, 02 three-quarter line-up, 03 black silhouettes on white (readability).
    final=True (after w3_export.run) renders the exported meshes — baked hand-painted atlas + the 0.02 ink hull — in
    EEVEE with backface culling, i.e. what a single-sided Roblox MeshPart shows. final=False renders the editable
    source in Cycles with Freestyle lines standing in for the hull."""
    import os
    sc = bpy.context.scene
    solo()
    stage()
    lcs = {l.name: l for l in bpy.context.view_layer.layer_collection.children}
    if final:
        lcs[ROOT].exclude = True
        bpy.data.materials["W3Weapons_All_Mat"].use_backface_culling = True
        for eng in ("BLENDER_EEVEE", "BLENDER_EEVEE_NEXT"):
            try:
                sc.render.engine = eng
                break
            except TypeError:
                pass
        sc.eevee.taa_render_samples = 64
    paths = []
    try:
        for fname, view, lab in (("01_lineup_front.png", "front", True),
                                 ("02_lineup_three_quarter.png", "three_quarter", False)):
            if view in which:
                ink(not final)
                labels(lab)
                camera(view)
                paths.append(k.render(os.path.join(out_dir, fname)))
    finally:
        if final:
            lcs[ROOT].exclude = False
            solo()                              # brings the sub-collections back and re-hides the cutters
    if "silhouettes" in which:
        ink(False)
        labels(False)
        camera("front")
        black = _emit("W3_Silhouette", "#000000")
        bg = [n for n in sc.world.node_tree.nodes if n.type == "BACKGROUND"]
        old = [tuple(n.inputs["Color"].default_value) for n in bg]
        for n in bg:
            n.inputs["Color"].default_value = (1, 1, 1, 1)
        sc.view_layers[0].material_override = black
        try:
            paths.append(k.render(os.path.join(out_dir, "03_silhouettes.png")))
        finally:
            sc.view_layers[0].material_override = None
            for n, col in zip(bg, old):
                n.inputs["Color"].default_value = col
    return paths


def solo(name=None, root=ROOT):
    """Show only one weapon set (top-level collection under ROOT) for close reviews; solo() shows them all."""
    def walk(lc, off):
        lc.exclude = off
        for sub in lc.children:                 # re-including a parent does not bring its sub-collections back
            walk(sub, off)
    lc = next(l for l in bpy.context.view_layer.layer_collection.children if l.name == root)
    for ch in lc.children:
        walk(ch, bool(name) and ch.name != name)
    vis = bpy.context.view_layer.objects
    for o in bpy.data.collections[root].all_objects:      # re-included collections come back with cutters unhidden
        if "Cutter" in o.name and o.name in vis:
            o.hide_set(True)
