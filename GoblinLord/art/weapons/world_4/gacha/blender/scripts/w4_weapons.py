"""SOVAQ STUDIOS — World 4 gacha weapons (The Everfrost Frontier). Original designs from the Gemini board
(reference/World04_Gacha_Weapons_Concept.webp), same pipeline and look as Worlds 2-3: softened prisms, blocks and
lathed parts, hand-painted materials (tf_mats), 0.02 ink hull added at export.

World 4 rule: snow and frost are GEOMETRY, not colour. Snow drifts ride edges/ledges with real thickness (thicker than
the part they sit on, so they wrap over both faces), snow patches sit on blade flats, snow rings sit on ledges of round
parts, and frost shards grow out of corners. Cutting edges and grips stay clear.

Conventions (Worlds 1-3): studs, blade/shaft along +Z, flat face toward -Y, each weapon an Empty at the grip, one
collection per weapon under WORLD_04_GACHA_WEAPONS. Lengths per class as World 1 (spear ~7.6, greatsword ~6.8,
sword ~4.6, dagger ~3.1, dual ~4.4).
"""
import math

import bpy

import cuhkit as k
import tf_mats
import w1_weapons as w1
import w2_weapons as w2
import w3_weapons as w3
from tf_roblox import blk, prism

ROOT = "WORLD_04_GACHA_WEAPONS"
coll, mirror, finish = w1.coll, w1.mirror, w1.finish
ring, cut, star, leaf, rot2, flip = w2.ring, w2.cut, w2.star, w2.leaf, w2.rot2, w2.flip
lathe, wrap_profile, helix = w3.lathe, w3.wrap_profile, w3.helix


# ------------------------------------------------------------------ materials

def materials():
    tf_mats.HEIGHT = 5.5
    M = {}

    def p(key, base, shadow, light, line=0.7, edge=0.35, rough=0.6, ink="#121216"):
        dark = max(int(base[i:i + 2], 16) for i in (1, 3, 5)) < 0x40
        t = tf_mats.T(f"W4_{key}")
        M[key] = t.out(t.painted(base, shadow, light, ink=ink, line=line, edge=edge, strokes=0.005 if dark else 0.02),
                       rough, base)
    # shared winter
    # snow: matte, cool contact shadow in every crease (ink), weak edge highlight — unlike glossy ice or bright metal
    p("snow", "#eef3f8", "#9fb3c9", "#ffffff", line=0.65, edge=0.1, rough=0.97, ink="#5d7391")
    p("frost", "#a9c7d9", "#6f93ad", "#cfe3ee", line=0.1, edge=0.15, rough=0.45)   # low-contrast film, never white
    p("ice", "#8fd0ee", "#3d7ea6", "#e2f6ff", edge=0.5, rough=0.2)
    # edges are pale BLUE (ice) or grey metal, never snow-white, so a bevel never reads as a snow strip
    p("iceedge", "#bfe5f7", "#5f9dc0", "#eaf8ff", line=0.3, edge=0.6, rough=0.15)
    p("steeledge", "#c2ccd8", "#69768a", "#eef2f6", line=0.3, edge=0.6, rough=0.25)
    p("silver", "#8a99ad", "#3f4a5b", "#d5dee8", edge=0.6, rough=0.3)
    # 01 Rimefang
    p("dsteel", "#3b4352", "#141821", "#808ba0", edge=0.5, rough=0.45)
    p("leather", "#2e2423", "#0e0a0a", "#5e4c48", rough=0.85)
    p("redwrap", "#8c2025", "#36070a", "#d0575a", rough=0.8)
    # 02 Everfrost Saber / 03 Aurora Pike
    p("navy", "#1f2e5e", "#0a1231", "#4d67aa", rough=0.7)
    p("pine", "#2e6a4a", "#0f2c1d", "#6bb084", rough=0.75)
    p("aurora", "#4fe6cc", "#11786a", "#d6fff6", line=0.3, edge=0.4, rough=0.15)
    # 04 Solstice (hearth blade)
    p("crimson", "#a52529", "#430709", "#ea6a62", edge=0.45, rough=0.35)
    p("ember", "#ff8f3a", "#a1400a", "#ffd8a8", line=0.3, edge=0.4, rough=0.3)
    p("copper", "#c56c30", "#5e2a0b", "#f3b07a", edge=0.55, rough=0.4)
    p("dedge", "#4a5160", "#1a1d24", "#9aa3b4", line=0.3, edge=0.6, rough=0.3)
    # 05 Glacier Bell
    p("glacier", "#a4d8ef", "#3f81a6", "#e8f9ff", edge=0.5, rough=0.2)
    p("facet", "#d2efff", "#6fa6c6", "#ffffff", edge=0.6, rough=0.15)
    # 06 Northstar Oath
    p("midnight", "#18225c", "#070b28", "#4555a3", rough=0.4)
    p("teal", "#2f9e8c", "#0e403a", "#7fdccb", rough=0.75)
    p("tealgem", "#3fdcc0", "#0e6b5c", "#d5fff6", line=0.3, edge=0.4, rough=0.1)
    return M


# ------------------------------------------------------------------ snow & frost helpers (all real geometry)

def _resample(line, step=0.12):
    """Even points along a polyline (so a drift's outline is one smooth curve, not a few straight facets)."""
    out = [line[0]]
    for (ax, az), (bx, bz) in zip(line, line[1:]):
        n = max(1, int(math.hypot(bx - ax, bz - az) / step))
        out += [(ax + (bx - ax) * j / n, az + (bz - az) * j / n) for j in range(1, n + 1)]
    return out


def drift(name, c, line, inside, out, depth, thick, mat, y=0.0, lump=0.18, seed=0.0):
    """One connected snow cap riding an edge polyline: swells `out` beyond the edge, reaches `depth` into the part,
    tapers softly at both ends. Swell = two incommensurate slow waves, so it varies without repeating like beads.
    `inside` is any point inside the host part; `thick` > host thickness so the cap wraps both faces."""
    line = _resample(line)
    n = len(line)
    span = sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(line, line[1:])) or 1.0
    outer, inner, s = [], [], 0.0
    for i, (x, z) in enumerate(line):
        if i:
            s += math.hypot(x - line[i - 1][0], z - line[i - 1][1])
        ax, az = line[max(i - 1, 0)]
        bx, bz = line[min(i + 1, n - 1)]
        L = math.hypot(bx - ax, bz - az) or 1.0
        nx, nz = -(bz - az) / L, (bx - ax) / L
        if (inside[0] - x) * nx + (inside[1] - z) * nz < 0:
            nx, nz = -nx, -nz                                   # (nx, nz) now points into the part
        t = s / span
        taper = 0.15 + 0.85 * max(0.0, math.sin(math.pi * t)) ** 0.7
        wave = 0.6 * math.sin(2 * math.pi * (1.3 * t) + seed) + 0.4 * math.sin(2 * math.pi * (2.7 * t) + 1.7 * seed)
        o = out * taper * (1 + lump * wave)
        d = depth * taper * (1 + 0.5 * lump * wave)
        outer.append((x - nx * o, z - nz * o))
        inner.append((x + nx * d, z + nz * d))
    o = prism(name, c, outer + inner[::-1], y, thick, mat, min(0.035, thick * 0.3))
    o.modifiers["Bevel"].segments = 2                           # soft rounded rim, reads as snow not plate
    return o


def cap(name, c, line, inside, width, host_thick, mat, seed=0.0):
    """Snow settled ON a face along its upper edge: hugs the edge (tiny overhang, so the bevel stays visible), spreads
    `width` across the face and ends in an irregular lower border; a little thicker than the host so it sits on both
    faces with a contact crease. Reads as a layer of snow, not as a second blade edge or trim."""
    return drift(name, c, line, inside, 0.015, width, host_thick + 0.05, mat, lump=0.4, seed=seed)


def patch(name, c, ctr, rx, rz, ang, y, thick, mat, seed=0.0, n=10):
    """Lumpy pillow of snow (or frost) lying on a flat face at depth y."""
    pts = [(rx * (1 + 0.18 * math.sin(3 * a + seed)) * math.cos(a), rz * (1 + 0.18 * math.sin(3 * a + seed)) * math.sin(a))
           for a in (2 * math.pi * i / n for i in range(n))]
    return prism(name, c, [(ctr[0] + x, ctr[1] + z) for x, z in rot2(pts, ang)], y, thick, mat, thick * 0.45)


def patches(name, c, spots, host_thick, mat, thick=0.035):
    """The same patches on both faces of a part of thickness host_thick (slightly sunk in so they touch)."""
    P = []
    for i, (ctr, rx, rz, ang) in enumerate(spots):
        for side in (-1, 1):
            y = side * (host_thick / 2 + thick / 2 - 0.008)
            P.append(patch(f"{name}{i}{'F' if side < 0 else 'B'}", c, ctr, rx, rz, ang, y, thick, mat, seed=i * 1.7))
    return P


def shard(name, c, base, L, w, ang, mat, y=0.0, thick=0.07):
    """Frost crystal: a pointed diamond growing from base along ang (degrees, 0 = +X, 90 = +Z)."""
    pts = rot2([(-0.02, 0.0), (L * 0.3, w / 2), (L, 0.0), (L * 0.3, -w / 2)], ang)
    return prism(name, c, [(base[0] + x, base[1] + z) for x, z in pts], y, thick, mat, 0.008)


def snow_ring(name, c, z, r_in, r_out, h, mat, seg=12):
    """Snow resting on the top ledge (at z) of a round part: a soft lumpless torus-like mound."""
    return lathe(name, c, [(r_in, z - 0.01), (r_out, z - 0.01), (r_out + 0.008, z + h * 0.45),
                           ((r_in + r_out) / 2, z + h), (r_in, z + h * 0.65)], mat, seg)


def band(name, c, z, r, h, mat, seg=10):
    return lathe(name, c, [(0.0, z - h / 2), (r - 0.01, z - h / 2), (r, z - h / 2 + 0.01), (r, z + h / 2 - 0.01),
                           (r - 0.01, z + h / 2), (0.0, z + h / 2)], mat, seg)


EDGE2 = {}    # blade name -> (bevel width, edge material, pinch)


# ------------------------------------------------------------------ 01 Rimefang (common dagger)

RIME_BLADE = [(-0.2, 0.2), (-0.24, 1.0), (-0.2, 1.6), (-0.12, 2.0), (-0.04, 2.26), (0.0, 1.98), (0.15, 2.14),
              (0.27, 1.76), (0.34, 1.45), (0.25, 1.32), (0.36, 1.05), (0.26, 0.9), (0.32, 0.6), (0.22, 0.2)]
RIME_SHOULDER = [(-0.34, 0.0), (0.34, 0.0), (0.4, 0.12), (0.26, 0.2), (0.3, 0.32), (0.12, 0.24), (0.0, 0.3),
                 (-0.12, 0.24), (-0.3, 0.32), (-0.26, 0.2), (-0.4, 0.12)]


def rimefang(c, M):
    """Forward-weighted broken icicle with a split tip; dark-steel shoulders; leather grip with red wraps."""
    blade = prism("Rimefang_Blade", c, RIME_BLADE, 0.0, 0.12, M["ice"], 0.02)
    EDGE2[blade.name] = (0.03, M["iceedge"], 0.25)
    P = [
        blade,
        prism("Rimefang_Shoulders", c, RIME_SHOULDER, 0.0, 0.22, M["dsteel"], 0.025),
        lathe("Rimefang_Grip", c, wrap_profile(0.02, -0.62, 0.085, 0.095, 0.12), M["leather"], 10),
        blk("Rimefang_WrapA", c, (0, 0, -0.2), (0.21, 0.21, 0.06), M["redwrap"], 0.015, rot=(0, 14, 0)),
        blk("Rimefang_WrapB", c, (0, 0, -0.44), (0.21, 0.21, 0.06), M["redwrap"], 0.015, rot=(0, -14, 0)),
        prism("Rimefang_Pommel", c, [(-0.1, -0.6), (0.1, -0.6), (0.07, -0.74), (0, -0.92), (-0.07, -0.74)], 0.0, 0.17,
              M["dsteel"], 0.02),
        # SNOW: packed along the whole upper spine, a plug in the split, caps on both shoulders
    ]
    return P


# ------------------------------------------------------------------ 02 Everfrost Saber (uncommon sword)

def everfrost(c, M):
    """One-handed silver saber with an ice fuller; guard = two evergreen branches, snow resting on them."""
    blade = prism("Everfrost_Blade", c, mirror([(0, 3.6), (0.12, 3.3), (0.2, 2.95), (0.21, 0.22)]), 0.0, 0.13,
                  M["silver"], 0.02)
    EDGE2[blade.name] = (0.04, M["steeledge"], 0.2)
    P = [
        blade,
        prism("Everfrost_Fuller", c, [(0, 3.0), (0.04, 2.8), (0.045, 0.4), (-0.045, 0.4), (-0.04, 2.8)], 0.0, 0.145,
              M["ice"], 0.006),
        prism("Everfrost_GuardCore", c, [(-0.16, 0.0), (0.16, 0.0), (0.2, 0.14), (0.0, 0.25), (-0.2, 0.14)], 0.0, 0.22,
              M["silver"], 0.02),
        lathe("Everfrost_Grip", c, wrap_profile(0.02, -0.74, 0.082, 0.092, 0.12), M["navy"], 10),
        blk("Everfrost_Collar", c, (0, 0, -0.77), (0.19, 0.19, 0.07), M["silver"], 0.02),
        lathe("Everfrost_Pommel", c, [(0.0, -1.02), (0.09, -0.88), (0.0, -0.76)], M["ice"], seg=6),
    ]
    # SIGNATURE: evergreen branch guard — a stem with needle clusters, snow caps resting on each cluster
    for side in (1, -1):
        s = "R" if side > 0 else "L"
        stem = [(0.12, 0.08), (0.36, 0.17), (0.64, 0.32), (0.62, 0.38), (0.34, 0.24), (0.12, 0.16)]
        P.append(prism(f"Everfrost_Stem{s}", c, [(side * x, z) for x, z in stem], 0.0, 0.09, M["pine"], 0.015))
        for j, (rx, rz) in enumerate(((0.26, 0.17), (0.42, 0.24), (0.56, 0.3))):
            L = 0.25 - 0.04 * j
            for a in (75, 35, -12):
                ang = a if side > 0 else 180 - a
                P.append(prism(f"Everfrost_Needle{s}{j}_{a}", c, leaf((side * rx, rz), L, 0.075, ang), 0.0, 0.07,
                               M["pine"], 0.01))
        P.append(prism(f"Everfrost_NeedleTip{s}", c, leaf((side * 0.62, 0.35), 0.18, 0.07, 22 if side > 0 else 158),
                       0.0, 0.07, M["pine"], 0.01))
    for o in P:                                 # 24 needles: one bevel segment is enough at this size
        if "Needle" in o.name:
            o.modifiers.remove(o.modifiers["Bevel"])
    return P


# ------------------------------------------------------------------ 03 Aurora Pike (rare spear)

PIKE_CAGE = [(0, 4.62), (0.32, 4.0), (0, 3.36), (0, 3.54), (0.19, 4.0), (0, 4.44)]   # right half of the diamond cage


def aurora_pike(c, M):
    """Navy spear; ice crystal tip; a silver diamond cage holding an ice crystal with an aurora core."""
    tip = prism("Pike_Tip", c, mirror([(0, 5.25), (0.1, 5.0), (0.15, 4.75), (0.08, 4.52)]), 0.0, 0.1, M["ice"], 0.015)
    EDGE2[tip.name] = (0.025, M["iceedge"], 0.3)
    P = [
        tip,
        prism("Pike_CageR", c, PIKE_CAGE, 0.0, 0.12, M["silver"], 0.015),
        prism("Pike_CageL", c, flip(PIKE_CAGE), 0.0, 0.12, M["silver"], 0.015),
        prism("Pike_Crystal", c, [(0, 4.46), (0.2, 4.0), (0, 3.52), (-0.2, 4.0)], 0.0, 0.17, M["ice"], 0.015),
        prism("Pike_AuroraCore", c, [(0, 4.18), (0.08, 4.0), (0, 3.82), (-0.08, 4.0)], 0.0, 0.22, M["aurora"], 0.01),
        lathe("Pike_Socket", c, [(0.0, 2.85), (0.08, 2.85), (0.1, 3.1), (0.12, 3.3), (0.14, 3.38), (0.0, 3.4)],
              M["silver"]),
        lathe("Pike_Shaft", c, [(0.0, -2.42), (0.072, -2.42), (0.072, 2.95), (0.0, 2.95)], M["navy"], seg=10),
        lathe("Pike_Grip", c, wrap_profile(0.55, -0.55, 0.078, 0.088, 0.12), M["leather"], seg=10),
        lathe("Pike_Butt", c, [(0.0, -2.75), (0.035, -2.62), (0.07, -2.5), (0.085, -2.42), (0.08, -2.36), (0.0, -2.35)],
              M["silver"], seg=10),
        helix("Pike_AuroraInlay", c, 0.072, 0.016, 0.8, 2.8, 3.0, 0.0, M["aurora"], sides=4, per_turn=10),
        # SNOW: on the cage's upper shoulders, on the ledges under the crystal, on the socket and shaft bands
    ]
    for i, z in enumerate((2.5, 1.6, -1.6, 0.62, -0.62)):     # bands stay bare: snow only up at the head
        P.append(band(f"Pike_Band{i}", c, z, 0.092, 0.08, M["dsteel"]))     # hardware, reads as metal
    return P


# ------------------------------------------------------------------ 04 Solstice Twinblades (epic dual)

def solstice_cold(c, M):
    """A — the cold blade: silver with an ice fuller, spiked frost guard, denser snow. Right hand."""
    blade = prism("SolsticeA_Blade", c, mirror([(0, 3.45), (0.13, 3.15), (0.2, 2.8), (0.19, 0.22)]), 0.0, 0.13,
                  M["silver"], 0.02)
    EDGE2[blade.name] = (0.04, M["steeledge"], 0.2)
    guard = [(-0.44, 0.1), (-0.22, 0.18), (0, 0.3), (0.22, 0.18), (0.44, 0.1), (0.22, 0.0), (0, -0.06), (-0.22, 0.0)]
    P = [
        blade,
        prism("SolsticeA_Fuller", c, [(0, 2.95), (0.04, 2.75), (0.045, 0.4), (-0.045, 0.4), (-0.04, 2.75)], 0.0, 0.145,
              M["ice"], 0.006),
        prism("SolsticeA_Guard", c, guard, 0.0, 0.2, M["silver"], 0.02),
        lathe("SolsticeA_Grip", c, wrap_profile(0.0, -0.7, 0.08, 0.09, 0.12), M["navy"], 10),
        prism("SolsticeA_Pommel", c, [(-0.09, -0.68), (0.09, -0.68), (0.06, -0.8), (0, -0.96), (-0.06, -0.8)], 0.0, 0.15,
              M["silver"], 0.02),
    ]
    for i, (b, a, L) in enumerate((((0.38, 0.12), 25, 0.24), ((-0.38, 0.12), 155, 0.24), ((0.2, 0.2), 62, 0.2),
                                   ((-0.2, 0.2), 118, 0.2))):
        P.append(shard(f"SolsticeA_Spike{i}", c, b, L, 0.08, a, M["frost"], thick=0.12))
    return P


def solstice_hearth(c, M):
    """B — the hearth blade: crimson with dark edges and an ember channel, copper flame-petal guard; still carries
    snow on its spine and guard so it belongs to the winter set. Left hand."""
    blade = prism("SolsticeB_Blade", c, mirror([(0, 3.5), (0.12, 3.2), (0.19, 2.9), (0.17, 1.7), (0.21, 0.7),
                                                (0.17, 0.22)]), 0.0, 0.13, M["crimson"], 0.02)
    EDGE2[blade.name] = (0.04, M["dedge"], 0.2)
    P = [
        blade,
        prism("SolsticeB_Ember", c, [(0, 3.0), (0.035, 2.8), (0.04, 0.45), (-0.04, 0.45), (-0.035, 2.8)], 0.0, 0.145,
              M["ember"], 0.006),
        prism("SolsticeB_Guard", c, [(-0.22, 0.0), (0.22, 0.0), (0.26, 0.12), (0.0, 0.22), (-0.26, 0.12)], 0.0, 0.2,
              M["copper"], 0.02),
        prism("SolsticeB_Gem", c, [(0, 0.24), (0.07, 0.12), (0, 0.0), (-0.07, 0.12)], 0.0, 0.24, M["ember"], 0.01),
        lathe("SolsticeB_Grip", c, wrap_profile(0.0, -0.7, 0.08, 0.09, 0.12), M["redwrap"], 10),
        prism("SolsticeB_Pommel", c, [(-0.09, -0.68), (0.09, -0.68), (0.06, -0.8), (0, -0.96), (-0.06, -0.8)], 0.0, 0.15,
              M["copper"], 0.02),
    ]
    for side in (1, -1):
        s = "R" if side > 0 else "L"
        for j, (root, L, w, a) in enumerate((((0.15, 0.12), 0.38, 0.14, 25), ((0.1, 0.16), 0.3, 0.12, 60))):
            ang = a if side > 0 else 180 - a
            P.append(prism(f"SolsticeB_Petal{s}{j}", c, leaf((side * root[0], root[1]), L, w, ang), 0.0, 0.12,
                           M["copper"], 0.012))
    return P


# ------------------------------------------------------------------ 05 Glacier Bell (legendary greatsword)

GLACIER_BLADE = [(-0.52, 0.55), (0.54, 0.55), (0.56, 4.3), (0.3, 4.7), (-0.2, 5.12), (-0.5, 4.75)]


def glacier_bell(c, M):
    """Broad faceted glacier blade with a dark reinforced spine; bell-shaped guard. Heaviest snow of the set."""
    blade = prism("Glacier_Blade", c, GLACIER_BLADE, 0.0, 0.22, M["glacier"], 0.03)
    EDGE2[blade.name] = (0.12, M["iceedge"], 0.35)
    P = [
        blade,
        prism("Glacier_Spine", c, [(-0.1, 0.6), (0.1, 0.6), (0.1, 4.35), (0.0, 4.55), (-0.1, 4.45)], 0.0, 0.3,
              M["dsteel"], 0.02),
        # SIGNATURE: bell guard — narrow at the blade, mouth flaring down over the hand (as on the board)
        lathe("Glacier_Bell", c, [(0.0, 0.7), (0.19, 0.7), (0.21, 0.6), (0.25, 0.47), (0.34, 0.32), (0.47, 0.18),
                                  (0.6, 0.07), (0.66, 0.02), (0.62, -0.03), (0.0, -0.03)], M["silver"], seg=16),
        lathe("Glacier_Grip", c, wrap_profile(0.0, -1.36, 0.105, 0.118, 0.12), M["leather"], seg=10),
        lathe("Glacier_Pommel", c, [(0.0, -1.62), (0.1, -1.6), (0.15, -1.52), (0.15, -1.44), (0.11, -1.37),
                                    (0.0, -1.35)], M["silver"], seg=12),
    ]
    # glacier facets (bare ice), and one connected drift banked against the bell at the blade root
    for i, tri in enumerate(([(0.15, 1.2), (0.45, 1.6), (0.2, 2.3)], [(-0.45, 2.0), (-0.15, 2.6), (-0.42, 3.1)],
                             [(0.18, 3.0), (0.48, 3.4), (0.22, 4.0)])):
        for side in (-1, 1):
            P.append(prism(f"Glacier_Facet{i}{'F' if side < 0 else 'B'}", c, tri, side * 0.118, 0.03, M["facet"], 0.008))
    return P


# ------------------------------------------------------------------ 06 Northstar Oath (mythic sword)

STAR_C = (0.0, 0.5)


def northstar(c, M):
    """Slim silver blade with a midnight-blue channel; guard = an open north-star frame with a teal crystal at its
    heart (the star-shaped negative space stays open); teal grip."""
    blade = prism("Northstar_Blade", c, mirror([(0, 3.8), (0.09, 3.5), (0.15, 3.1), (0.155, 0.88)]), 0.0, 0.12,
                  M["silver"], 0.02)
    EDGE2[blade.name] = (0.035, M["steeledge"], 0.2)
    outer = star(STAR_C, [0.5, 0.2, 0.32, 0.2] * 4)
    inner = star(STAR_C, [0.3, 0.09, 0.17, 0.09] * 4)
    frame = prism("Northstar_Star", c, outer, 0.0, 0.13, M["silver"], 0.008)
    hole = prism("Northstar_StarCutter", c, inner, 0.0, 1.0, M["silver"], 0.001)
    P = [
        blade, frame, cut(frame, hole),
        prism("Northstar_Channel", c, [(0, 3.35), (0.045, 3.1), (0.05, 1.0), (-0.05, 1.0), (-0.045, 3.1)], 0.0, 0.135,
              M["midnight"], 0.006),
        blk("Northstar_Core", c, (0, 0, 0.5), (0.05, 0.09, 0.92), M["silver"], 0.012),
        prism("Northstar_Gem", c, [(0, 0.62), (0.085, 0.5), (0, 0.38), (-0.085, 0.5)], 0.0, 0.17, M["tealgem"], 0.01),
        lathe("Northstar_Grip", c, wrap_profile(0.06, -0.76, 0.08, 0.09, 0.12), M["teal"], 10),
        prism("Northstar_Pommel", c, [(-0.09, -0.74), (0.09, -0.74), (0.06, -0.86), (0, -1.02), (-0.06, -0.86)], 0.0,
              0.15, M["silver"], 0.02),
    ]
    return P


# ------------------------------------------------------------------ snow, placed for the CARRY pose

# World "up" in each weapon's Blender axes while the player idles with it, measured in Play (20/11/2026) on the World 2
# Tool of the same class (same grip contract). Snow caps only go on surfaces whose normal points along this vector;
# side-facing surfaces get a thin frost film at most.
CARRY_UP = {"sword": (0.86, -0.06, -0.50), "dagger": (0.69, -0.56, -0.45), "spear": (0.07, -0.13, 0.99),
            "greatsword": (-0.29, 0.0, 0.96), "dual_main": (0.95, -0.02, -0.30), "dual_off": (0.0, 0.94, 0.33)}


def frost(name, c, ctr, rx, rz, ang, host_thick, M):
    """Thin frost film on both faces of a vertical surface (no silhouette, low contrast)."""
    P = [patch(f"{name}{s}", c, ctr, rx, rz, ang, sg * (host_thick / 2 + 0.002), 0.008, M["frost"], seed=sg)
         for s, sg in (("F", -1), ("B", 1))]
    for o in P:
        o.modifiers.remove(o.modifiers["Bevel"])  # a film this thin needs no rounding
    return P


def snow_rimefang(c, M):            # up = +X, front face (-Y) and pommel side: the right shoulder and its front
    return [drift("Rimefang_SnowShoulder", c, [(0.29, 0.0), (0.37, 0.05), (0.4, 0.12), (0.33, 0.18)], (0.2, 0.1),
                  0.09, 0.07, 0.32, M["snow"]),
            patch("Rimefang_SnowGuardFront", c, (0.14, 0.16), 0.24, 0.1, -8, -0.13, 0.065, M["snow"], seed=0.6)] + \
        frost("Rimefang_Frost", c, (0.05, 1.15), 0.12, 0.4, -4, 0.12, M)


def snow_everfrost(c, M):           # up = +X and toward the pommel: the right branch's underside and the guard's right end
    return [drift("Everfrost_SnowBranch", c, [(0.1, 0.0), (0.18, 0.04), (0.36, 0.15), (0.62, 0.3)], (0.32, 0.21),
                  0.1, 0.07, 0.22, M["snow"]),
            drift("Everfrost_SnowGuardEnd", c, [(0.12, -0.0), (0.18, 0.06), (0.2, 0.14)], (0.0, 0.1), 0.06, 0.05, 0.28,
                  M["snow"], seed=1.4)] + frost("Everfrost_Frost", c, (0.09, 1.5), 0.06, 0.45, 0, 0.13, M)


def snow_pike(c, M):                # up = +Z: the spearhead cage's two upper shoulders
    return [drift("Pike_SnowShoulderR", c, [(0.32, 4.0), (0.2, 4.24), (0.07, 4.5)], (0.2, 4.0), 0.06, 0.05, 0.18,
                  M["snow"]),
            drift("Pike_SnowShoulderL", c, flip([(0.3, 4.04), (0.21, 4.22)]), (-0.2, 4.0), 0.05, 0.04, 0.18, M["snow"],
                  seed=2)]


def snow_solstice_cold(c, M):       # up = +X: the guard's lower right arm
    return [drift("SolsticeA_SnowGuard", c, [(0.44, 0.1), (0.33, 0.05), (0.22, 0.0), (0.08, -0.04)], (0.15, 0.12),
                  0.09, 0.07, 0.3, M["snow"])] + frost("SolsticeA_Frost", c, (0.1, 1.6), 0.06, 0.45, 0, 0.13, M)


def snow_solstice_hearth(c, M):     # up = +Y (left hand, back face up): low caps on the back of the guard and blade root
    return [patch("SolsticeB_SnowGuardBack", c, (0.02, 0.11), 0.24, 0.11, 4, 0.13, 0.065, M["snow"], seed=1.1),
            patch("SolsticeB_SnowBladeBack", c, (-0.03, 0.62), 0.13, 0.3, 3, 0.09, 0.055, M["snow"], seed=2.3)]


def snow_glacier(c, M):             # up = +Z (a little -X): bell shoulders, the blade's upper-left shoulder, the spine top
    return [lathe("Glacier_SnowMantle", c, [(0.2, 0.75), (0.25, 0.64), (0.29, 0.5), (0.38, 0.36), (0.5, 0.23),
                                            (0.56, 0.17), (0.45, 0.2), (0.34, 0.3), (0.26, 0.44), (0.2, 0.58),
                                            (0.17, 0.68)], M["snow"], seg=12),
            drift("Glacier_SnowShoulder", c, [(-0.5, 4.72), (-0.36, 4.9), (-0.2, 5.1)], (-0.3, 4.6), 0.07, 0.1, 0.3,
                  M["snow"], seed=2),
            drift("Glacier_SnowSpineTop", c, [(-0.1, 4.44), (0.0, 4.55), (0.1, 4.36)], (0.0, 4.2), 0.04, 0.05, 0.34,
                  M["snow"], seed=1)] + frost("Glacier_Frost", c, (0.3, 2.6), 0.16, 0.7, 6, 0.22, M)


def snow_northstar(c, M):           # up = +X, toward the pommel: lower edge of the right star arm + one inner recess
    outer = star(STAR_C, [0.5, 0.2, 0.32, 0.2] * 4)
    inner = star(STAR_C, [0.3, 0.09, 0.17, 0.09] * 4)
    u = (0.86, -0.5)
    a, b = outer[11], outer[12]
    P = [drift("Northstar_SnowArm", c, [a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), b], (0.3, 0.5), 0.07, 0.04, 0.21,
               M["snow"])]
    best = None                     # the inner edge whose opening-facing normal points most upward in the carry pose
    for i in range(len(inner)):
        p, q = inner[i], inner[(i + 1) % len(inner)]
        mx, mz = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        L = math.hypot(q[0] - p[0], q[1] - p[1])
        nx, nz = -(q[1] - p[1]) / L, (q[0] - p[0]) / L
        if (STAR_C[0] - mx) * nx + (STAR_C[1] - mz) * nz < 0:
            nx, nz = -nx, -nz
        score = (nx * u[0] + nz * u[1]) * L
        if best is None or score > best[0]:
            best = (score, p, (mx, mz), q, (mx - nx * 0.04, mz - nz * 0.04))
    P.append(drift("Northstar_SnowRecess", c, [best[1], best[2], best[3]], best[4], 0.045, 0.03, 0.19, M["snow"]))
    return P + frost("Northstar_Frost", c, (0.09, 2.0), 0.05, 0.45, 0, 0.12, M)


SNOW = {"COMMON_DAGGER_RIMEFANG": snow_rimefang, "UNCOMMON_SWORD_EVERFROST_SABER": snow_everfrost,
        "RARE_SPEAR_AURORA_PIKE": snow_pike, "LEGENDARY_GREATSWORD_GLACIER_BELL": snow_glacier,
        "MYTHIC_SWORD_NORTHSTAR_OATH": snow_northstar, "EPIC_DUAL_SWORDS_SOLSTICE_COLD": snow_solstice_cold,
        "EPIC_DUAL_SWORDS_SOLSTICE_HEARTH": snow_solstice_hearth}


# ------------------------------------------------------------------ build

SLOTS = [  # (collection / empty name, builder, x, grip height)
    ("COMMON_DAGGER_RIMEFANG", rimefang, 0.0, 0.95),
    ("UNCOMMON_SWORD_EVERFROST_SABER", everfrost, 2.0, 1.06),
    ("RARE_SPEAR_AURORA_PIKE", aurora_pike, 4.2, 2.78),
    ("LEGENDARY_GREATSWORD_GLACIER_BELL", glacier_bell, 9.8, 1.66),
    ("MYTHIC_SWORD_NORTHSTAR_OATH", northstar, 12.0, 1.06),
]
DUALS = [
    ("EPIC_DUAL_SWORDS_SOLSTICE_TWINBLADES", [("EPIC_DUAL_SWORDS_SOLSTICE_COLD", solstice_cold, 6.3, 1.0),
                                              ("EPIC_DUAL_SWORDS_SOLSTICE_HEARTH", solstice_hearth, 7.4, 1.0)]),
]


def build():
    M = materials()
    root = bpy.data.collections.get(ROOT) or bpy.data.collections.new(ROOT)
    if root.name not in bpy.context.scene.collection.children:
        bpy.context.scene.collection.children.link(root)
    w3.solo(root=ROOT)
    EDGE2.clear()
    made = {}
    for name, fn, x, z in SLOTS:
        cl = coll(name, root)
        made[name] = finish(cl, name, fn(cl, M) + SNOW[name](cl, M), (x, 0, z))
    for set_name, swords in DUALS:
        s = coll(set_name, root)
        for name, fn, x, z in swords:
            cl = coll(name, s)
            made[name] = finish(cl, name, fn(cl, M) + SNOW[name](cl, M), (x, 0, z))
    for n, (width, mat, thin) in EDGE2.items():
        w1.EDGE_MAT["edge"] = mat
        w1.sharpen(bpy.data.objects[n], edge=width, thin=thin)
    for o in root.all_objects:                  # hard parts: a one-segment chamfer is enough at weapon scale
        bv = o.modifiers.get("Bevel") if o.type == "MESH" else None
        if bv and "Snow" not in o.name:
            bv.segments = 1
    return made


def check():
    return w3.check(root=ROOT)


def stats():
    return w3.stats(root=ROOT)


def solo(name=None):
    w3.solo(name, root=ROOT)


def snow_share():
    """Rough snow+frost coverage per weapon: share of surface area that is snow or frost material."""
    dg = bpy.context.evaluated_depsgraph_get()
    out = {}
    for e in w3.weapons(ROOT):
        tot = snow = 0.0
        for ob, me in w3._parts(e, dg):
            for p in me.polygons:
                m = ob.material_slots[p.material_index].material if ob.material_slots else None
                tot += p.area
                if m and m.name in ("W4_snow", "W4_frost"):
                    snow += p.area
        out[e.name] = round(100 * snow / tot, 1)
    return out


# ------------------------------------------------------------------ presentation renders (exported meshes = Roblox look)

LABELS = [  # (name, class, rarity, x)
    ("RIMEFANG", "DAGGER", "COMMON", 0.0), ("EVERFROST SABER", "STANDARD SWORD", "UNCOMMON", 2.0),
    ("AURORA PIKE", "SPEAR", "RARE", 4.2), ("SOLSTICE\nTWINBLADES", "DUAL SWORDS", "EPIC", 6.85),
    ("GLACIER BELL", "GREATSWORD", "LEGENDARY", 9.8), ("NORTHSTAR OATH", "STANDARD SWORD", "MYTHIC", 12.0),
]


def _labels(on, ink="#151922"):
    lc = coll("W4_Labels", bpy.context.scene.collection)
    if not on:
        return
    name_mat = w3._emit("W4_LabelInk", ink)
    for i, (name, cls, rar, x) in enumerate(LABELS):
        lines = name.count("\n") + 1
        for key, text, size, z, mat in (("Name", name, 0.2, -0.32, name_mat),
                                        ("Meta", f"{cls} · {rar}", 0.13, -0.36 - 0.25 * lines,
                                         w3._emit(f"W3_Label{rar}", w3.RARITY[rar]))):
            cu = bpy.data.curves.new(f"W4_Label{key}{i}", "FONT")
            cu.body, cu.size, cu.align_x, cu.align_y = text, size, "CENTER", "TOP"
            cu.materials.append(mat)
            o = bpy.data.objects.new(f"W4_Label{key}{i}", cu)
            lc.objects.link(o)
            o.location = (x, -0.6, z)
            o.rotation_euler = (math.radians(90), 0, 0)


def _flakes(on):
    """Winter backdrop BEHIND the weapons (y = +6): night-blue gradient with snowflakes, so it cannot hide whether
    snow is built into the models."""
    fc = coll("W4_WinterBackdrop", bpy.context.scene.collection)
    if not on:
        return
    me = bpy.data.meshes.new("W4_Flakes")
    me.from_pydata([(-14, 0, -6), (26, 0, -6), (26, 0, 14), (-14, 0, 14)], [], [(0, 1, 2, 3)])
    o = bpy.data.objects.new("W4_Flakes", me)
    fc.objects.link(o)
    o.location = (0, 6, 0)
    m = bpy.data.materials.get("W4_FlakesMat") or bpy.data.materials.new("W4_FlakesMat")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    tc, vor, sep = nt.nodes.new("ShaderNodeTexCoord"), nt.nodes.new("ShaderNodeTexVoronoi"), nt.nodes.new("ShaderNodeSeparateXYZ")
    vor.inputs["Scale"].default_value = 1.6
    nt.links.new(tc.outputs["Object"], vor.inputs["Vector"])
    flake = nt.nodes.new("ShaderNodeMapRange")
    flake.inputs["From Min"].default_value, flake.inputs["From Max"].default_value = 0.07, 0.04
    nt.links.new(vor.outputs["Distance"], flake.inputs["Value"])
    nt.links.new(tc.outputs["Object"], sep.inputs[0])
    grad = nt.nodes.new("ShaderNodeMapRange")
    grad.inputs["From Min"].default_value, grad.inputs["From Max"].default_value = -6, 14
    nt.links.new(sep.outputs["Z"], grad.inputs["Value"])
    sky = nt.nodes.new("ShaderNodeMix")
    sky.data_type = "RGBA"
    sky.inputs[6].default_value, sky.inputs[7].default_value = tf_mats.lin("#3b5a86"), tf_mats.lin("#0d1630")
    nt.links.new(grad.outputs[0], sky.inputs[0])
    col = nt.nodes.new("ShaderNodeMix")
    col.data_type = "RGBA"
    nt.links.new(flake.outputs[0], col.inputs[0])
    nt.links.new(sky.outputs[2], col.inputs[6])
    col.inputs[7].default_value = (0.9, 0.95, 1.0, 1)
    em = nt.nodes.new("ShaderNodeEmission")
    nt.links.new(col.outputs[2], em.inputs["Color"])
    nt.links.new(em.outputs[0], nt.nodes.new("ShaderNodeOutputMaterial").inputs["Surface"])
    me.materials.append(m)


def scale_ref(on=True):
    """Blocky R15-sized stand-in (5.46 studs, like the Worlds 1-3 player reference) at the end of the row,
    for judging every weapon (the Glacier Bell above all) against an avatar. Review only, never exported."""
    sc_ = coll("W4_ScaleRef", bpy.context.scene.collection)
    if not on:
        return
    m = w3._emit("W4_ProxyGrey", "#b9c0ca")
    x = 14.6                                    # end of the row, clear of the weapons
    for n, ctr, dims in (("LegL", (x - 0.5, 0, 1.0), (0.95, 0.95, 2.0)), ("LegR", (x + 0.5, 0, 1.0), (0.95, 0.95, 2.0)),
                         ("Torso", (x, 0, 2.95), (2.0, 1.0, 1.9)), ("Head", (x, 0, 4.5), (1.15, 1.15, 1.15)),
                         ("ArmL", (x - 1.5, 0, 2.9), (0.95, 0.95, 2.0)), ("ArmR", (x + 1.5, 0, 2.9), (0.95, 0.95, 2.0))):
        blk(f"W4_Proxy{n}", sc_, ctr, dims, m, 0.08)


def render_previews(out_dir):
    """01 neutral grey line-up with labels, 02 winter presentation (3/4, backdrop behind), 03 neutral three-quarter
    with an avatar-sized stand-in, 04 gameplay-distance view (small, like on a phone). Run after w4_export.run():
    renders the exported meshes (baked atlas + ink hull) in EEVEE with backface culling, like Roblox."""
    import os
    from mathutils import Vector
    sc = bpy.context.scene
    solo()
    w3.stage()
    lcs = {l.name: l for l in bpy.context.view_layer.layer_collection.children}
    lcs[ROOT].exclude = True
    bpy.data.materials["W4Weapons_All_Mat"].use_backface_culling = True
    for eng in ("BLENDER_EEVEE", "BLENDER_EEVEE_NEXT"):
        try:
            sc.render.engine = eng
            break
        except TypeError:
            pass
    sc.eevee.taa_render_samples = 64
    sc.render.use_freestyle = False
    st = bpy.data.collections["W3_Stage"]
    ctr = Vector((6.0, 0.0, 3.2))
    paths = []
    try:
        for fname, winter, mode in (("01_lineup_neutral.png", False, "front"), ("02_lineup_winter.png", True, "3q"),
                                    ("03_three_quarter_avatar_scale.png", False, "3q"),
                                    ("04_gameplay_distance.png", False, "far")):
            _labels(mode == "front")
            _flakes(winter)
            scale_ref(fname.startswith(("03", "04")))
            for o in [o for o in st.objects if o.type == "CAMERA"]:
                bpy.data.objects.remove(o, do_unlink=True)
            cd = bpy.data.cameras.new("W4_Cam")
            cam = bpy.data.objects.new("W4_Cam", cd)
            st.objects.link(cam)
            sc.render.resolution_x, sc.render.resolution_y = (960, 540) if mode == "far" else (2400, 1340)
            c3 = ctr + Vector((1.2, 0, 0)) if fname.startswith(("03", "04")) else ctr    # include the stand-in
            if mode == "3q":
                cd.lens = 55
                cam.location = c3 + Vector((-0.35, -1, 0.22)).normalized() * (28.5 if c3 != ctr else 25.5)
            elif mode == "far":                              # roughly the third-person camera distance
                cd.lens = 50
                cam.location = c3 + Vector((0.1, -1, 0.35)).normalized() * 36.0
            else:
                cd.type, cd.ortho_scale = "ORTHO", 16.9
                cam.location = ctr + Vector((0, -30, 0.35))
            cam.rotation_euler = ((c3 if mode != "front" else ctr) - cam.location).to_track_quat("-Z", "Y").to_euler()
            sc.camera = cam
            paths.append(k.render(os.path.join(out_dir, fname)))
    finally:
        _labels(False)
        _flakes(False)
        scale_ref(False)
        lcs[ROOT].exclude = False
        solo()
    return paths


CLASS_OF = {"COMMON_DAGGER_RIMEFANG": "dagger", "UNCOMMON_SWORD_EVERFROST_SABER": "sword",
            "RARE_SPEAR_AURORA_PIKE": "spear", "LEGENDARY_GREATSWORD_GLACIER_BELL": "greatsword",
            "MYTHIC_SWORD_NORTHSTAR_OATH": "sword", "EPIC_DUAL_SWORDS_SOLSTICE_COLD": "dual_main",
            "EPIC_DUAL_SWORDS_SOLSTICE_HEARTH": "dual_off"}


def carry_pose(on=True, names=None):
    """Turn each weapon (Empty) so its measured carry-pose 'up' points to world +Z — the orientation gravity acts in
    while the player idles — for judging the snow; on=False restores the upright line-up."""
    from mathutils import Vector
    for e in [bpy.data.objects[n] for n in (names or CLASS_OF)]:
        if on:
            e.rotation_mode = "QUATERNION"
            e.rotation_quaternion = Vector(CARRY_UP[CLASS_OF[e.name]]).normalized().rotation_difference(Vector((0, 0, 1)))
        else:
            e.rotation_quaternion = (1, 0, 0, 0)


def render_carry(out_dir):
    """05: the exported meshes turned into their carry pose (measured 'up' = world +Z), spread out, seen from above
    the front like the third-person camera, neutral grey stage. Run after w4_export.run()."""
    import os
    import w4_export
    from mathutils import Vector
    sc = bpy.context.scene
    solo()
    w3.stage()
    lcs = {l.name: l for l in bpy.context.view_layer.layer_collection.children}
    lcs[ROOT].exclude = True
    objs = [(bpy.data.objects[m], CLASS_OF[e]) for e, m in w4_export.WEAPONS]
    bpy.data.materials["W4Weapons_All_Mat"].use_backface_culling = True
    sc.render.engine = "BLENDER_EEVEE"                       # Cycles ignores culling: the ink hull would cover all
    sc.eevee.taa_render_samples = 64
    saved = [(o, o.location.copy(), o.rotation_mode, o.rotation_quaternion.copy()) for o, _ in objs]
    st = bpy.data.collections["W3_Stage"]
    try:
        for i, (o, cls) in enumerate(objs):
            o.rotation_mode = "QUATERNION"
            o.rotation_quaternion = Vector(CARRY_UP[cls]).normalized().rotation_difference(Vector((0, 0, 1)))
            o.location = (i * 3.2, 0.0, 3.0)
        for c in [c for c in st.objects if c.type == "CAMERA"]:
            bpy.data.objects.remove(c, do_unlink=True)
        cam = bpy.data.objects.new("W4_CamCarry", bpy.data.cameras.new("W4_CamCarry"))
        st.objects.link(cam)
        ctr = Vector((9.6, 0.0, 3.2))
        cam.location = ctr + Vector((-0.2, -1, 0.75)).normalized() * 34.0
        cam.rotation_euler = (ctr - cam.location).to_track_quat("-Z", "Y").to_euler()
        sc.camera = cam
        sc.render.resolution_x, sc.render.resolution_y = 2400, 1100
        return k.render(os.path.join(out_dir, "05_carry_pose.png"))
    finally:
        for o, loc, mode, q in saved:
            o.location, o.rotation_mode, o.rotation_quaternion = loc, mode, q
        lcs[ROOT].exclude = False
        solo()
