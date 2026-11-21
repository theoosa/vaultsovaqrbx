"""GoblinThief hand-painted materials (Sovaq Studios art direction: stylized + hand-painted, subtle ink lines).

Every material paints, into its colour, what a texture artist paints by hand:
  * stylized key light from the upper front-left: cool shadow colour -> base -> warm light, soft terminator
  * vertical gradient (darker feet, lighter head) so the figure reads top-down
  * soft occlusion and thin dark "ink" lines in creases (short-distance AO), warm-tinted, not black
  * light edge strokes on convex edges
  * low-contrast brush-dab variation (no pores, no realistic grain)
The colour is baked to BaseColor (emission bake), so it looks the same in Roblox under simple lighting.
"""
import bpy

LIGHT = (-0.45, -0.65, 0.62)        # direction towards the painted key light (front-left-top)
HEIGHT = 7.1                         # character height in studs, for the vertical gradient


def lin(h):
    h = h.lstrip("#")
    s = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in s) + (1.0,)


class T:
    def __init__(self, name):
        self.m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
        self.m.use_nodes = True
        self.nt = self.m.node_tree
        self.nt.nodes.clear()
        self.bsdf = self.nt.nodes.new("ShaderNodeBsdfPrincipled")
        out = self.nt.nodes.new("ShaderNodeOutputMaterial")
        self.nt.links.new(self.bsdf.outputs[0], out.inputs["Surface"])
        self.geo = self.nt.nodes.new("ShaderNodeNewGeometry")
        self.obj = self.n("ShaderNodeTexCoord").outputs["Object"]

    def n(self, kind, **kw):
        node = self.nt.nodes.new(kind)
        for k, v in kw.items():
            setattr(node, k, v)
        return node

    def link(self, a, b):
        self.nt.links.new(a, b)

    def val(self, v):
        if isinstance(v, (int, float)):
            node = self.n("ShaderNodeValue")
            node.outputs[0].default_value = v
            return node.outputs[0]
        return v

    def math(self, op, a, b=0.0, clamp=False):
        m = self.n("ShaderNodeMath", operation=op, use_clamp=clamp)
        for i, v in enumerate((a, b)):
            if isinstance(v, (int, float)):
                m.inputs[i].default_value = v
            else:
                self.link(v, m.inputs[i])
        return m.outputs[0]

    def mr(self, v, lo, hi, a=0.0, b=1.0, smooth=False):
        node = self.n("ShaderNodeMapRange", clamp=True, interpolation_type="SMOOTHSTEP" if smooth else "LINEAR")
        node.inputs["From Min"].default_value = lo
        node.inputs["From Max"].default_value = hi
        node.inputs["To Min"].default_value = a
        node.inputs["To Max"].default_value = b
        self.link(v, node.inputs["Value"])
        return node.outputs["Result"]

    def mix(self, fac, a, b, blend="MIX"):
        node = self.n("ShaderNodeMix", data_type="RGBA", blend_type=blend)
        if isinstance(fac, (int, float)):
            node.inputs["Factor"].default_value = fac
        else:
            self.link(fac, node.inputs["Factor"])
        socks = [s for s in node.inputs if s.type == "RGBA"]
        for s, v in zip(socks, (a, b)):
            if isinstance(v, str):
                s.default_value = lin(v)
            elif isinstance(v, tuple):
                s.default_value = v
            else:
                self.link(v, s)
        return node.outputs[2]

    def noise(self, scale, detail=2.0, rough=0.5, distort=0.0, stretch=None, coord=None):
        vec = coord or self.obj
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

    def ao(self, dist):
        a = self.n("ShaderNodeAmbientOcclusion", samples=16, only_local=True)
        a.inputs["Distance"].default_value = dist
        return a.outputs["AO"]

    def painted(self, color, shadow, light, ink="#2b1d16", line=0.72, edge=0.22, strokes=0.018, soft_ao=0.4):
        """color: a hex string or a colour socket (e.g. a painted pattern)."""
        # stylized key light, wrapped and smoothstepped
        dot = self.n("ShaderNodeVectorMath", operation="DOT_PRODUCT")
        self.link(self.geo.outputs["Normal"], dot.inputs[0])
        dot.inputs[1].default_value = LIGHT
        wrap = self.math("MULTIPLY_ADD", dot.outputs["Value"], 0.5)
        wrap.node.inputs[2].default_value = 0.5
        shade = self.mr(wrap, 0.28, 0.62, 0.0, 1.0, smooth=True)
        hi = self.mr(wrap, 0.78, 0.98, 0.0, 1.0, smooth=True)
        c = self.mix(shade, shadow, color)
        c = self.mix(self.math("MULTIPLY", hi, 0.55), c, light)
        # vertical gradient
        sep = self.n("ShaderNodeSeparateXYZ")
        self.link(self.geo.outputs["Position"], sep.inputs[0])
        g = self.mr(sep.outputs["Z"], 0.0, HEIGHT, 0.82, 1.06)
        c = self.mix(1.0, c, self.n_rgb_from(g), "MULTIPLY")
        # soft occlusion, cool-warm
        c = self.mix(self.mr(self.ao(0.5), 0.3, 1.0, soft_ao, 0.0), c, shadow, "MULTIPLY")
        # ink lines in creases
        c = self.mix(self.mr(self.ao(0.06), 0.5, 0.94, line, 0.0, smooth=True), c, ink)
        # edge strokes
        c = self.mix(self.mr(self.geo.outputs["Pointiness"], 0.52, 0.6, 0.0, edge), c, light)
        # brush dabs: low-frequency, stretched, slightly distorted noise lightens / darkens a touch
        dab = self.noise(11.0, 1.0, 0.3, distort=0.35, stretch=(1.0, 1.0, 2.2))
        c = self.mix(self.mr(dab, 0.35, 0.65, -strokes, strokes), c, (1, 1, 1, 1), "LINEAR_LIGHT")
        return c

    def n_rgb_from(self, value):
        comb = self.n("ShaderNodeCombineColor")
        for i in range(3):
            self.link(value, comb.inputs[i])
        return comb.outputs[0]

    def out(self, color, rough=0.75, viewport="#808080"):
        self.link(color, self.bsdf.inputs["Base Color"])
        self.bsdf.inputs["Roughness"].default_value = rough
        self.bsdf.inputs["Metallic"].default_value = 0.0
        self.m.diffuse_color = lin(viewport)
        return self.m


def _ink_attr_patch(t, c, name, color):
    """Paint where a mesh attribute is > 0 (stitch lines, patches...)."""
    a = t.n("ShaderNodeAttribute", attribute_type="GEOMETRY", attribute_name=name)
    return t.mix(t.mr(a.outputs["Fac"], 0.0, 0.004), c, color)


def skin():
    t = T("TF_Skin")
    base = t.mix(t.mr(t.noise(0.9, 1, 0.3), 0.3, 0.75), "#738443", "#82924b")     # olive tonal variation
    base = t.mix(t.mr(t.noise(1.0, 1, 0.2), 0.62, 0.8, 0.0, 0.12), base, "#9a8a52")  # warm patches
    blush = t.n("ShaderNodeAttribute", attribute_type="GEOMETRY", attribute_name="blush")
    base = t.mix(t.mr(blush.outputs["Fac"], 0.0, 0.15, 0.0, 0.45), base, "#a2794d")  # nose/ear/cheek warmth
    ink = t.n("ShaderNodeAttribute", attribute_type="GEOMETRY", attribute_name="ink")
    base = t.mix(t.mr(ink.outputs["Fac"], 0.0, 0.004), base, "#2a1a12")             # painted mouth line
    c = t.painted(base, "#3b4a2a", "#c3cf86", ink="#26301a", line=0.5)
    return t.out(c, 0.72, "#7a8a45")


def ear_inner():
    t = T("TF_EarInner")
    c = t.painted("#9a7a4c", "#4e3a26", "#d4b07a", ink="#3a2618", line=0.6)
    return t.out(c, 0.72, "#9a7a4c")


def hair():
    t = T("TF_Hair")
    strands = t.noise(4.0, 1, 0.3, distort=0.3, stretch=(1.0, 1.0, 0.4))
    base = t.mix(t.mr(strands, 0.25, 0.75), "#d3d6dc", "#f1f2f4")
    c = t.painted(base, "#7a8090", "#ffffff", ink="#3c4049", line=0.7, edge=0.3, strokes=0.015)
    return t.out(c, 0.6, "#dfe1e5")


def brow():
    t = T("TF_Brow")
    c = t.painted("#d6d8dc", "#7c818c", "#ffffff", ink="#3c4049", line=0.5)
    return t.out(c, 0.6, "#d6d8dc")


def shirt():
    t = T("TF_Shirt")
    base = t.mix(t.mr(t.noise(2.0, 2, 0.4), 0.35, 0.7), "#e4d9bf", "#f3ecd8")
    folds = t.noise(3.5, 1, 0.3, distort=0.8, stretch=(1.0, 1.0, 0.45))
    base = t.mix(t.mr(folds, 0.58, 0.75, 0.0, 0.25), base, "#cdbd9c")                # painted fold shadows
    base = t.mix(t.mr(t.noise(7.0, 1, 0.5), 0.72, 0.8, 0.0, 0.25), base, "#b9a684")  # worn smudges
    base = _ink_attr_patch(t, base, "seam", "#a89474")
    c = t.painted(base, "#9a8f86", "#fffaf0", ink="#4a3d30", line=0.55)
    return t.out(c, 0.85, "#ece3cc")


def trousers():
    t = T("TF_Trousers")
    base = t.mix(t.mr(t.noise(1.2, 1, 0.3), 0.35, 0.7), "#5e3f26", "#6e4b2d")
    folds = t.noise(3.0, 1, 0.3, distort=0.8, stretch=(1.0, 1.0, 0.5))
    base = t.mix(t.mr(folds, 0.58, 0.75, 0.0, 0.22), base, "#3f2918")
    base = t.mix(t.mr(t.noise(6.0, 1, 0.5), 0.7, 0.8, 0.0, 0.2), base, "#8a6a48")  # dusty wear
    base = _ink_attr_patch(t, base, "seam", "#3a2414")
    c = t.painted(base, "#2c1e17", "#a07a52", ink="#1f140d", line=0.6)
    return t.out(c, 0.85, "#64452a")


def leather(name="TF_Leather", dark="#4a2f1c", mid="#6e4628", light="#a8784a"):
    t = T(name)
    base = t.mix(t.mr(t.noise(3.0, 2, 0.5), 0.3, 0.7), dark, mid)
    base = t.mix(t.mr(t.geo.outputs["Pointiness"], 0.5, 0.58, 0.0, 0.6), base, light)   # worn edges
    base = _ink_attr_patch(t, base, "seam", "#2a180c")
    c = t.painted(base, "#24160f", light, ink="#170d07", line=0.6, edge=0.3)
    return t.out(c, 0.6, mid)


def gold():
    t = T("TF_Gold")
    c = t.painted("#e0a52a", "#7a4a12", "#fff0a0", ink="#4a2a08", line=0.4, edge=0.6, strokes=0.06)
    return t.out(c, 0.35, "#e0a52a")


def eye_white():
    t = T("TF_EyeWhite")
    c = t.painted("#efe6cf", "#a99a80", "#ffffff", ink="#3a2c22", line=0.4, strokes=0.03)
    return t.out(c, 0.25, "#efe6cf")


def iris():
    t = T("TF_Iris")
    # radial amber iris painted on the iris dome (object space: dome faces -Y)
    sep = t.n("ShaderNodeSeparateXYZ")
    t.link(t.obj, sep.inputs[0])
    r = t.math("SQRT", t.math("ADD", t.math("POWER", sep.outputs["X"], 2.0), t.math("POWER", sep.outputs["Z"], 2.0)))
    base = t.mix(t.mr(r, 0.0, 0.07), "#f2b63a", "#a0560e")
    c = t.painted(base, "#6a3608", "#ffd77a", ink="#3a1c04", line=0.3, edge=0.0, strokes=0.03)
    return t.out(c, 0.2, "#d08a22")


def flat(name, color, rough=0.5):
    t = T(name)
    rgb = t.n("ShaderNodeRGB")
    rgb.outputs[0].default_value = lin(color)
    return t.out(rgb.outputs[0], rough, color)


def build_all():
    return dict(skin=skin(), ear_inner=ear_inner(), hair=hair(), brow=brow(), shirt=shirt(), trousers=trousers(),
                leather=leather(), shoe=leather("TF_Shoe", "#3e2716", "#5e3c22", "#93683e"),
                belt=leather("TF_Belt", "#3a2414", "#5a381e", "#8c6038"),
                pouch=leather("TF_Pouch", "#7a4e2a", "#a0703f", "#d4a06a"),
                gold=gold(), eye_white=eye_white(), iris=iris(),
                pupil=flat("TF_Pupil", "#120b06", 0.15), glint=flat("TF_Glint", "#ffffff", 0.1),
                mouth=flat("TF_Mouth", "#3a1810", 0.6), teeth=flat("TF_Teeth", "#efe5c8", 0.4))
