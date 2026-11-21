"""Shared helpers: body-hugging shells cut by planes, ray hits on the body, slabs, transforms."""
import bmesh
import bpy
from mathutils import Matrix, Vector

import cuhkit as k


def surface(obj, origin, direction):
    inv = obj.matrix_world.inverted()
    o = inv @ Vector(origin)
    d = (inv.to_3x3() @ Vector(direction)).normalized()
    hit, loc, nrm, _ = obj.ray_cast(o - d * 4.0, d)
    if not hit:
        return None, None
    return obj.matrix_world @ loc, (obj.matrix_world.to_3x3() @ nrm).normalized()


def slab(center, normal, half):
    n = Vector(normal).normalized()
    c = Vector(center)
    return [(c + n * half, n), (c - n * half, -n)]


def _largest_island(bm):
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


def shell(name, coll, src, planes, offset, thickness, material, keep_largest=True, delete_fn=None, rim=True,
          relax=0):
    """Copy of src's surface, cut by planes (side each normal points to is removed), optional delete_fn(face
    centre) -> True removes a face, pushed out along normals and solidified."""
    me = src.data.copy()
    me.transform(src.matrix_world)
    ob = bpy.data.objects.new(name, me)
    coll.objects.link(ob)
    for co, no in planes:
        k.trim(ob, tuple(co), tuple(Vector(no).normalized()))
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    if delete_fn:
        bmesh.ops.delete(bm, geom=[f for f in bm.faces if delete_fn(f.calc_center_median())], context="FACES")
    bmesh.ops.dissolve_degenerate(bm, dist=0.003, edges=bm.edges[:])
    loose = [v for v in bm.verts if not v.link_faces]
    if loose:
        bmesh.ops.delete(bm, geom=loose, context="VERTS")
    bm.verts.ensure_lookup_table()
    if keep_largest and bm.verts:
        _largest_island(bm)
    if relax:   # soften creases copied from the body (fabric drapes over joints instead of following them)
        bnd = [v for v in bm.verts if v.is_boundary]
        inner = [v for v in bm.verts if not v.is_boundary]
        for _ in range(relax):
            bmesh.ops.smooth_vert(bm, verts=inner, factor=0.5, use_axis_x=True, use_axis_y=True, use_axis_z=True)
        for _ in range(4):
            bmesh.ops.smooth_vert(bm, verts=bnd, factor=0.5, use_axis_x=True, use_axis_y=True, use_axis_z=True)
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
    bv = ob.modifiers.new("Bevel", "BEVEL")
    bv.width = min(0.015, thickness * 0.35)
    bv.segments = 2
    bv.limit_method = "ANGLE"
    return k.smooth(ob)


def attr(obj, name, fn):
    """Per-vertex float attribute from fn(world position) (evaluated before modifiers)."""
    me = obj.data
    a = me.attributes.get(name) or me.attributes.new(name, "FLOAT", "POINT")
    mw = obj.matrix_world
    a.data.foreach_set("value", [fn(mw @ v.co) for v in me.vertices])


def transform(objs, M):
    bpy.context.view_layer.update()
    for o in objs:
        if o.parent is None:
            o.matrix_world = M @ o.matrix_world


def about(pivot, M3):
    p = Vector(pivot)
    return Matrix.Translation(p) @ M3.to_4x4() @ Matrix.Translation(-p)


def displace(obj, name, kind, size, strength, **props):
    tex = bpy.data.textures.get(name) or bpy.data.textures.new(name, kind)
    tex.noise_scale = size
    for kk, v in props.items():
        setattr(tex, kk, v)
    d = obj.modifiers.new(name, "DISPLACE")
    d.texture = tex
    d.strength = strength
    return d
