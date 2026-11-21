"""GoblinLord procedural PBR materials (Sovaq Studios).

Every material is a Principled BSDF driven by procedural textures in Object space, plus ambient-occlusion
cavity darkening and pointiness edge wear (Cycles). They are baked to 1024 maps for Roblox by gob_export.py.
"""
import bpy


def _lin(h):
    h = h.lstrip("#")
    s = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in s) + (1.0,)


class T:
    """Tiny node-tree builder."""

    def __init__(self, name):
        self.m = bpy.data.materials.get(name) or bpy.data.materials.new(name)   # reuse: keeps mesh links
        self.m.use_nodes = True
        self.nt = self.m.node_tree
        self.nt.nodes.clear()
        self.bsdf = self.nt.nodes.new("ShaderNodeBsdfPrincipled")
        out = self.nt.nodes.new("ShaderNodeOutputMaterial")
        self.nt.links.new(self.bsdf.outputs[0], out.inputs["Surface"])
        self.coord = self.n("ShaderNodeTexCoord").outputs["Object"]

    def n(self, kind, **props):
        node = self.nt.nodes.new(kind)
        for k, v in props.items():
            setattr(node, k, v)
        return node

    def link(self, a, b):
        self.nt.links.new(a, b)

    def noise(self, scale, detail=6.0, rough=0.55, stretch=None, distort=0.0):
        vec = self.coord
        if stretch:
            mp = self.n("ShaderNodeMapping")
            mp.inputs["Scale"].default_value = stretch
            self.link(vec, mp.inputs["Vector"])
            vec = mp.outputs["Vector"]
        t = self.n("ShaderNodeTexNoise")
        t.inputs["Scale"].default_value = scale
        t.inputs["Detail"].default_value = detail
        t.inputs["Roughness"].default_value = rough
        t.inputs["Distortion"].default_value = distort
        self.link(vec, t.inputs["Vector"])
        return t.outputs["Fac"]

    def voronoi(self, scale, feature="F1", out="Distance"):
        t = self.n("ShaderNodeTexVoronoi")
        t.feature = feature
        t.inputs["Scale"].default_value = scale
        self.link(self.coord, t.inputs["Vector"])
        return t.outputs[out]

    def ramp(self, fac, a, b, lo=0.3, hi=0.7):
        """Map fac in [lo, hi] onto colour a -> b."""
        mr = self.n("ShaderNodeMapRange")
        mr.clamp = True
        mr.inputs["From Min"].default_value = lo
        mr.inputs["From Max"].default_value = hi
        self.link(fac, mr.inputs["Value"])
        mix = self.n("ShaderNodeMix", data_type="RGBA")
        self.link(mr.outputs["Result"], mix.inputs["Factor"])
        self._ab(mix, a, b)
        return mix.outputs[2]

    def _ab(self, mix, a, b):
        ins = [s for s in mix.inputs if s.type == "RGBA"]
        for sock, v in zip(ins, (a, b)):
            if isinstance(v, str):
                sock.default_value = _lin(v)
            else:
                self.link(v, sock)

    def mixc(self, fac, a, b, blend="MIX"):
        mix = self.n("ShaderNodeMix", data_type="RGBA", blend_type=blend)
        if isinstance(fac, (int, float)):
            mix.inputs["Factor"].default_value = fac
        else:
            self.link(fac, mix.inputs["Factor"])
        self._ab(mix, a, b)
        return mix.outputs[2]

    def math(self, op, a, b=0.0, clamp=False):
        m = self.n("ShaderNodeMath", operation=op, use_clamp=clamp)
        for i, v in enumerate((a, b)):
            if isinstance(v, (int, float)):
                m.inputs[i].default_value = v
            else:
                self.link(v, m.inputs[i])
        return m.outputs[0]

    def maprange(self, v, lo, hi, a=0.0, b=1.0):
        mr = self.n("ShaderNodeMapRange")
        mr.clamp = True
        mr.inputs["From Min"].default_value = lo
        mr.inputs["From Max"].default_value = hi
        mr.inputs["To Min"].default_value = a
        mr.inputs["To Max"].default_value = b
        self.link(v, mr.inputs["Value"])
        return mr.outputs["Result"]

    def ao(self, dist=0.25):
        a = self.n("ShaderNodeAmbientOcclusion", samples=16, only_local=True)
        a.inputs["Distance"].default_value = dist
        return a.outputs["AO"]

    def pointy(self):
        return self.n("ShaderNodeNewGeometry").outputs["Pointiness"]

    def bump(self, height, strength=0.3, distance=0.02):
        b = self.n("ShaderNodeBump")
        b.inputs["Strength"].default_value = strength
        b.inputs["Distance"].default_value = distance
        self.link(height, b.inputs["Height"])
        self.link(b.outputs["Normal"], self.bsdf.inputs["Normal"])

    def out(self, color, rough, metal=0.0, sss=0.0, sheen=0.0, coat=0.0, viewport="#808080"):
        self.link(color, self.bsdf.inputs["Base Color"])
        if isinstance(rough, (int, float)):
            self.bsdf.inputs["Roughness"].default_value = rough
        else:
            self.link(rough, self.bsdf.inputs["Roughness"])
        if isinstance(metal, (int, float)):
            self.bsdf.inputs["Metallic"].default_value = metal
        else:
            self.link(metal, self.bsdf.inputs["Metallic"])
        if sss:
            self.bsdf.inputs["Subsurface Weight"].default_value = sss
            self.bsdf.inputs["Subsurface Radius"].default_value = (0.9, 0.6, 0.25)
            self.bsdf.inputs["Subsurface Scale"].default_value = 0.06
        self.bsdf.inputs["Sheen Weight"].default_value = sheen
        self.bsdf.inputs["Coat Weight"].default_value = coat
        self.m.diffuse_color = _lin(viewport)
        return self.m


def skin(name="GL_Skin"):
    t = T(name)
    blotch = t.noise(2.2, 8, 0.6)
    base = t.ramp(blotch, "#2c361a", "#55602f", 0.35, 0.68)
    warm = t.noise(6.0, 4, 0.5)
    base = t.mixc(t.maprange(warm, 0.55, 0.75, 0.0, 0.4), base, "#5a4a2c")       # olive-brown patches
    freck = t.voronoi(55.0, "F1")
    base = t.mixc(t.maprange(freck, 0.0, 0.12, 0.35, 0.0), base, "#2c331a")       # dark speckles
    ao = t.ao(0.5)
    base = t.mixc(t.maprange(ao, 0.25, 0.95, 0.95, 0.0), base, "#1c2408", "MULTIPLY")  # cavities
    pores = t.voronoi(260.0, "F1")
    wrink = t.noise(38.0, 10, 0.7, stretch=(1.0, 1.0, 2.6))
    h = t.math("ADD", t.math("MULTIPLY", pores, 0.35), t.math("MULTIPLY", wrink, 0.65))
    t.bump(h, 0.42, 0.012)
    rough = t.maprange(t.noise(9.0, 3), 0.3, 0.7, 0.48, 0.66)
    return t.out(base, rough, sss=0.12, sheen=0.05, viewport="#6b7a3e")


def bronze(name="GL_Bronze"):
    t = T(name)
    grime = t.noise(4.0, 8, 0.65)
    base = t.ramp(grime, "#2b2216", "#5c4a30", 0.32, 0.72)
    patina = t.noise(11.0, 6, 0.6)
    base = t.mixc(t.maprange(patina, 0.6, 0.78, 0.0, 0.5), base, "#3e4a36")        # verdigris
    edge = t.maprange(t.pointy(), 0.5, 0.56, 0.0, 1.0)
    base = t.mixc(t.math("MULTIPLY", edge, 0.7), base, "#9c8560")                                             # polished edges
    ao = t.ao(0.2)
    base = t.mixc(t.maprange(ao, 0.2, 0.9, 0.85, 0.0), base, "#15100a", "MULTIPLY")
    dents = t.voronoi(28.0, "SMOOTH_F1")
    scratch = t.noise(90.0, 2, 0.5, stretch=(1.0, 14.0, 1.0))
    t.bump(t.math("ADD", t.math("MULTIPLY", dents, 0.6), t.math("MULTIPLY", scratch, 0.25)), 0.25, 0.02)
    rough = t.maprange(grime, 0.3, 0.75, 0.62, 0.32)
    metal = t.maprange(grime, 0.3, 0.7, 0.55, 0.92)
    return t.out(base, rough, metal=metal, viewport="#6e5a3f")


def leather(name="GL_Leather", dark="#2c1d13", light="#5e412a"):
    t = T(name)
    n = t.noise(7.0, 8, 0.6)
    base = t.ramp(n, dark, light, 0.3, 0.72)
    edge = t.maprange(t.pointy(), 0.5, 0.56, 0.0, 0.7)
    base = t.mixc(edge, base, "#7c5a3c")
    ao = t.ao(0.15)
    base = t.mixc(t.maprange(ao, 0.2, 0.9, 0.8, 0.0), base, "#0d0805", "MULTIPLY")
    cracks = t.voronoi(70.0, "DISTANCE_TO_EDGE")
    grain = t.noise(160.0, 4)
    t.bump(t.math("ADD", t.maprange(cracks, 0.0, 0.06, 0.0, 1.0), t.math("MULTIPLY", grain, 0.4)), 0.3, 0.01)
    return t.out(base, t.maprange(n, 0.3, 0.7, 0.75, 0.55), viewport=light)


def crimson(name="GL_Crimson"):
    t = T(name)
    n = t.noise(5.0, 8, 0.6)
    base = t.ramp(n, "#3c0e14", "#7c2430", 0.3, 0.72)
    # woven border bands (Object space Z) with a darker diamond trim feel
    sep = t.n("ShaderNodeSeparateXYZ")
    t.link(t.coord, sep.inputs[0])
    dirt = t.maprange(sep.outputs["Z"], 1.0, 2.6, 0.55, 0.0)                         # dirtier toward the hem
    base = t.mixc(dirt, base, "#2a1a12")
    # woven border (attribute 'trim' > 0 on the loincloth panels): dark wine with a diamond motif
    attr = t.n("ShaderNodeAttribute", attribute_type="GEOMETRY", attribute_name="trim")
    tm = t.maprange(attr.outputs["Fac"], 0.0, 0.006)
    dia = t.n("ShaderNodeTexWave", wave_type="BANDS", bands_direction="DIAGONAL", wave_profile="TRI")
    dia.inputs["Scale"].default_value = 18.0
    t.link(t.coord, dia.inputs["Vector"])
    motif = t.ramp(dia.outputs["Fac"], "#2e0a0e", "#8e3a2c", 0.45, 0.55)
    base = t.mixc(tm, base, motif)
    ao = t.ao(0.2)
    base = t.mixc(t.maprange(ao, 0.2, 0.9, 0.8, 0.0), base, "#120406", "MULTIPLY")
    w1 = t.n("ShaderNodeTexWave", wave_type="BANDS", bands_direction="X")
    w1.inputs["Scale"].default_value = 140.0
    t.link(t.coord, w1.inputs["Vector"])
    w2 = t.n("ShaderNodeTexWave", wave_type="BANDS", bands_direction="Z")
    w2.inputs["Scale"].default_value = 140.0
    t.link(t.coord, w2.inputs["Vector"])
    weave = t.math("MULTIPLY", w1.outputs["Fac"], w2.outputs["Fac"])
    folds = t.noise(3.0, 2, 0.4, stretch=(1.0, 1.0, 0.25))
    t.bump(t.math("ADD", t.math("MULTIPLY", weave, 0.3), folds), 0.25, 0.02)
    return t.out(base, 0.86, sheen=0.35, viewport="#6b1d25")


def fur(name="GL_Fur", root="#17120e", tip="#4d4134"):
    t = T(name)
    strands = t.noise(26.0, 10, 0.75, stretch=(3.0, 3.0, 0.35), distort=0.6)
    clumps = t.noise(4.0, 4, 0.5)
    base = t.ramp(t.math("ADD", t.math("MULTIPLY", strands, 0.75), t.math("MULTIPLY", clumps, 0.35)),
                  root, tip, 0.35, 0.8)
    ao = t.ao(0.3)
    base = t.mixc(t.maprange(ao, 0.2, 0.9, 0.85, 0.0), base, "#0a0705", "MULTIPLY")
    t.bump(strands, 0.6, 0.03)
    return t.out(base, 0.9, sheen=0.15, viewport=tip)


def hair(name="GL_Hair"):
    t = T(name)
    strands = t.noise(34.0, 10, 0.75, stretch=(4.0, 4.0, 0.3), distort=0.4)
    base = t.ramp(strands, "#5f5a50", "#cdc6b8", 0.3, 0.75)
    ao = t.ao(0.25)
    base = t.mixc(t.maprange(ao, 0.2, 0.9, 0.7, 0.0), base, "#2d2a24", "MULTIPLY")
    t.bump(strands, 0.5, 0.02)
    return t.out(base, 0.7, sheen=0.5, viewport="#d4cfc4")


def bone(name="GL_Bone"):
    t = T(name)
    n = t.noise(6.0, 8, 0.6)
    base = t.ramp(n, "#6a5c3e", "#c9ba94", 0.3, 0.7)
    ao = t.ao(0.15)
    base = t.mixc(t.maprange(ao, 0.2, 0.9, 0.8, 0.0), base, "#2c2214", "MULTIPLY")
    cracks = t.voronoi(35.0, "DISTANCE_TO_EDGE")
    t.bump(t.maprange(cracks, 0.0, 0.03, 0.0, 1.0), 0.25, 0.01)
    return t.out(base, t.maprange(n, 0.3, 0.7, 0.55, 0.35), viewport="#d8cba8")


def iron(name="GL_Iron"):
    t = T(name)
    n = t.noise(5.0, 8, 0.65)
    base = t.ramp(n, "#1f1e1c", "#5e5b55", 0.3, 0.72)
    rust = t.noise(9.0, 6, 0.6)
    base = t.mixc(t.maprange(rust, 0.62, 0.8, 0.0, 0.6), base, "#4a2b17")
    edge = t.maprange(t.pointy(), 0.5, 0.55, 0.0, 1.0)
    base = t.mixc(edge, base, "#a8a59c")
    ao = t.ao(0.2)
    base = t.mixc(t.maprange(ao, 0.2, 0.9, 0.8, 0.0), base, "#080706", "MULTIPLY")
    scratch = t.noise(80.0, 2, 0.5, stretch=(16.0, 1.0, 1.0))
    t.bump(t.math("ADD", t.voronoi(18.0, "SMOOTH_F1"), t.math("MULTIPLY", scratch, 0.4)), 0.3, 0.02)
    return t.out(base, t.maprange(n, 0.3, 0.7, 0.7, 0.35), metal=t.maprange(rust, 0.62, 0.8, 0.9, 0.2),
                 viewport="#4a4844")


def simple(name, color, rough=0.5, metal=0.0, coat=0.0, sss=0.0):
    t = T(name)
    rgb = t.n("ShaderNodeRGB")
    rgb.outputs[0].default_value = _lin(color)
    return t.out(rgb.outputs[0], rough, metal=metal, coat=coat, sss=sss, viewport=color)


def build_all():
    return dict(
        skin=skin(), bronze=bronze(), leather=leather(), strap=leather("GL_Strap", "#1e140d", "#4a3220"),
        crimson=crimson(), fur=fur(), hair=hair(), bone=bone(), iron=iron(),
        nail=simple("GL_Nail", "#4e4a33", 0.45),
        eye_white=simple("GL_EyeWhite", "#c9b98a", 0.15, coat=0.6),
        iris=simple("GL_Iris", "#c88a1c", 0.2, coat=0.8),
        pupil=simple("GL_Pupil", "#050403", 0.1, coat=1.0),
        mouth=simple("GL_Mouth", "#2a0d0b", 0.5),
        wood=leather("GL_Wood", "#2a1b10", "#5a3d22"),
    )
