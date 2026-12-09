"""3D-объекты для обложек в стиле Forge Media: чёрный глянец + оранжевые акценты, прозрачный фон.

Запуск (Blender как модуль Python, отдельное окружение):
  uv venv -p 3.13 /home/user/bpy-venv && uv pip install -p /home/user/bpy-venv/bin/python bpy==5.2.5
  /home/user/bpy-venv/bin/python scripts/render3d.py snowflake question play hourglass

Результат: assets/cover/objects/<имя>.png (800×800, прозрачный фон), дальше — scripts/cover.py --obj <имя>:...
Новый объект = новая функция build_<имя>() ниже.
"""
import math
import sys
from pathlib import Path

import bpy  # noqa: E402  (bpy первым: он подключает bmesh и mathutils)
import bmesh
from mathutils import Euler, Vector

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'assets/cover/objects'
ORANGE = (1.0, 0.33, 0.02, 1)


# ---------- сцена ----------
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'
    sc.cycles.device = 'CPU'
    sc.cycles.samples = 96
    sc.cycles.use_denoising = True
    sc.render.film_transparent = True
    sc.render.resolution_x = sc.render.resolution_y = 800
    sc.view_settings.view_transform = 'AgX'
    sc.view_settings.look = 'AgX - Medium High Contrast'
    w = bpy.data.worlds.new('w'); sc.world = w
    w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = (0.004, 0.003, 0.003, 1)
    w.node_tree.nodes['Background'].inputs[1].default_value = 1.0
    return sc


def light(name, loc, energy, color, size):
    d = bpy.data.lights.new(name, 'AREA'); d.energy = energy; d.color = color; d.size = size
    o = bpy.data.objects.new(name, d); bpy.context.scene.collection.objects.link(o)
    o.location = loc
    o.rotation_euler = (Vector((0, 0, 0)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()


def studio_rim():
    """Свет «как у микрофона»: почти без фронтального света, сильный оранжевый контур сзади-сбоку, тёмный металл."""
    light('key', (-2, -5, 3), 120, (1, 0.95, 0.9), 2.0)          # еле заметный фронт, чтобы читалась форма
    light('rimR', (3.5, 2.5, 1.2), 4200, (1, 0.42, 0.06), 1.0)   # главный оранжевый контур справа-сзади
    light('rimL', (-3.5, 2.2, 0.8), 1600, (1, 0.45, 0.08), 0.8)  # второй контур слева-сзади
    light('top', (0.5, 1.5, 4), 900, (1, 0.6, 0.25), 1.0)        # тёплый блик сверху


def studio():
    light('key', (-3, -5, 4), 900, (1, 0.97, 0.94), 1.2)        # мягкий белый сверху-слева
    light('rimR', (4, 3, 1.5), 1500, (1, 0.45, 0.08), 1.5)    # оранжевый контур справа-сзади
    light('rimL', (-4, 2.5, 0.5), 800, (1, 0.5, 0.12), 1.2)   # оранжевый контур слева-сзади
    light('fill', (2, -5, -1), 60, (1, 0.9, 0.85), 4)        # чуть подсветить низ


def mat_black():
    m = bpy.data.materials.new('black'); m.use_nodes = True
    p = m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value = (0.012, 0.012, 0.013, 1)
    p.inputs['Metallic'].default_value = 0.0
    p.inputs['Roughness'].default_value = 0.18
    p.inputs['Coat Weight'].default_value = 1.0
    p.inputs['Coat Roughness'].default_value = 0.05
    return m


def mat_orange(glow=0.35):
    m = bpy.data.materials.new('orange'); m.use_nodes = True
    p = m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value = ORANGE
    p.inputs['Metallic'].default_value = 0.3
    p.inputs['Roughness'].default_value = 0.3
    p.inputs['Emission Color'].default_value = ORANGE
    p.inputs['Emission Strength'].default_value = glow
    return m


def mat_color(rgb, rough=0.2, metal=0.0, coat=0.6, glow=0.0, name='c'):
    """Материал в естественном цвете предмета (снег — голубой, YouTube — красный, дерево — коричневое…)."""
    m = bpy.data.materials.new(name); m.use_nodes = True
    p = m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value = (*rgb, 1)
    p.inputs['Roughness'].default_value = rough
    p.inputs['Metallic'].default_value = metal
    p.inputs['Coat Weight'].default_value = coat
    p.inputs['Coat Roughness'].default_value = 0.05
    if glow:
        p.inputs['Emission Color'].default_value = (*rgb, 1)
        p.inputs['Emission Strength'].default_value = glow
    return m


ICE = (0.05, 0.32, 1.0)
ICE_LIGHT = (0.45, 0.78, 1.0)
YT_RED = (0.75, 0.01, 0.01)
WHITE = (0.92, 0.92, 0.92)
WOOD = (0.07, 0.025, 0.007)
SAND = (0.9, 0.42, 0.08)


def mat_glass():
    m = bpy.data.materials.new('glass'); m.use_nodes = True
    p = m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value = (0.9, 0.9, 0.95, 1)
    p.inputs['Roughness'].default_value = 0.02
    p.inputs['Transmission Weight'].default_value = 1.0
    p.inputs['IOR'].default_value = 1.45
    return m


def frame_and_render(objs, name, rot=(math.radians(12), math.radians(-22), 0), lens=85, light_mode='studio'):
    root = bpy.data.objects.new('root', None); bpy.context.scene.collection.objects.link(root)
    for o in objs:
        if o.parent is None:  # вложенные части (дротик в мишени и т.п.) оставляем у своего родителя
            o.parent = root
    root.rotation_euler = Euler(rot)
    bpy.context.view_layer.update()
    pts = [o.matrix_world @ Vector(c) for o in objs if o.type in ('MESH', 'FONT', 'CURVE') for c in o.bound_box]
    lo = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    hi = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    center, size = (lo + hi) / 2, max((hi - lo).x, (hi - lo).z)
    root.location -= center
    cam_d = bpy.data.cameras.new('cam'); cam_d.lens = lens
    cam = bpy.data.objects.new('cam', cam_d); bpy.context.scene.collection.objects.link(cam)
    dist = size * 1.3 * lens / 36
    cam.location = (0, -dist, 0); cam.rotation_euler = (math.radians(90), 0, 0)
    bpy.context.scene.camera = cam
    studio_rim() if light_mode == 'rim' else studio()
    OUT.mkdir(parents=True, exist_ok=True)
    bpy.context.scene.render.filepath = str(OUT / f'{name}.png')
    bpy.ops.render.render(write_still=True)
    print('Готово:', OUT / f'{name}.png')


def bevel(o, width, seg=4):
    m = o.modifiers.new('bevel', 'BEVEL'); m.width = width; m.segments = seg; m.limit_method = 'ANGLE'
    return m


# ---------- объекты ----------
def build_snowflake():
    """Снежинка: чёрный глянец, сглаженные грани, оранжевый центр."""
    bm = bmesh.new()

    def bar(length, width, angle, offset=(0, 0)):
        r = bmesh.ops.create_cube(bm, size=1.0)
        vs = r['verts']
        bmesh.ops.scale(bm, vec=(length, width, 0.16), verts=vs)
        bmesh.ops.translate(bm, vec=(length / 2, 0, 0), verts=vs)
        bmesh.ops.rotate(bm, cent=(0, 0, 0), matrix=Euler((0, 0, angle)).to_matrix(), verts=vs)
        bmesh.ops.translate(bm, vec=(offset[0], offset[1], 0), verts=vs)

    for k in range(6):
        a = k * math.pi / 3
        bar(1.0, 0.13, a)
        for t, L in ((0.45, 0.36), (0.72, 0.24)):
            px, py = t * math.cos(a), t * math.sin(a)
            bar(L, 0.1, a + math.radians(45), (px, py))
            bar(L, 0.1, a - math.radians(45), (px, py))
    me = bpy.data.meshes.new('snow'); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new('snow', me); bpy.context.scene.collection.objects.link(o)
    bevel(o, 0.035, 4)
    o.data.materials.append(mat_color(ICE, rough=0.12, coat=1.0, glow=0.12, name='ice'))
    bpy.context.view_layer.objects.active = o; o.select_set(True)
    bpy.ops.object.shade_smooth()
    bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.16, depth=0.2, location=(0, 0, 0.02))
    hub = bpy.context.active_object; bevel(hub, 0.03, 3); hub.data.materials.append(mat_color(ICE_LIGHT, rough=0.1, coat=1.0, glow=0.15, name='ice2'))
    for x in (o, hub):  # поставить лицом к камере (плоскость XZ)
        x.rotation_euler = (math.radians(90), 0, 0)
    return [o, hub], dict(rot=(math.radians(-14), 0, math.radians(-24)))


def build_question():
    """Знак вопроса: чёрный глянец, оранжевая точка (отдельный объект)."""
    bpy.ops.object.text_add(); t = bpy.context.active_object
    t.data.font = bpy.data.fonts.load(str(ROOT / 'assets/fonts/InterDisplay-Black.otf'))
    t.data.body = '?'; t.data.extrude = 0.1; t.data.bevel_depth = 0.022; t.data.bevel_resolution = 4
    t.data.align_x = 'CENTER'; t.data.align_y = 'CENTER'
    bpy.ops.object.convert(target='MESH')
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.separate(type='LOOSE'); bpy.ops.object.mode_set(mode='OBJECT')
    parts = sorted(bpy.context.selected_objects, key=lambda o: len(o.data.vertices))
    for i, o in enumerate(parts):
        o.data.materials.clear()
        o.data.materials.append(mat_orange() if i == 0 else mat_black())  # меньший островок — точка
        o.rotation_euler = (math.radians(90), 0, 0)
        bpy.context.view_layer.objects.active = o
    bpy.ops.object.shade_smooth()
    return parts, dict(rot=(math.radians(10), 0, math.radians(-38)))


def build_play():
    """Кнопка Play в стиле бренда: чёрная скруглённая плитка, оранжевый треугольник."""
    bpy.ops.mesh.primitive_cube_add(size=1); b = bpy.context.active_object
    b.scale = (1.5, 0.38, 1.05); bpy.ops.object.transform_apply(scale=True)
    bevel(b, 0.17, 10); b.data.materials.append(mat_color(YT_RED, rough=0.18, coat=1.0, name='red')); bpy.ops.object.shade_smooth()
    bpy.ops.mesh.primitive_cylinder_add(vertices=3, radius=0.34, depth=0.14, location=(0.05, -0.2, 0),
                                        rotation=(math.radians(90), math.radians(90), 0))
    tri = bpy.context.active_object; bevel(tri, 0.05, 6); tri.data.materials.append(mat_color(WHITE, rough=0.25, coat=0.5, name='white'))
    bpy.ops.object.shade_smooth()
    return [b, tri], dict(rot=(math.radians(10), 0, math.radians(-24)))


def build_hourglass():
    """Песочные часы: чёрные крышки и стойки, стекло, оранжевый «песок»."""
    objs = []
    for z in (1.0, -1.0):
        bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=0.62, depth=0.14, location=(0, 0, z))
        c = bpy.context.active_object; bevel(c, 0.04, 4); c.data.materials.append(mat_color(WOOD, rough=0.35, coat=0.8, name='wood')); objs.append(c)
    for k in range(3):
        a = k * 2 * math.pi / 3 + 0.4
        bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.04, depth=2.0, location=(0.5 * math.cos(a), 0.5 * math.sin(a), 0))
        s = bpy.context.active_object; s.data.materials.append(mat_color(WOOD, rough=0.35, coat=0.8, name='wood2')); objs.append(s)
    bm = bmesh.new()  # стекло — тело вращения
    prof = [(0.03, 0), (0.18, 0.12), (0.42, 0.45), (0.47, 0.75), (0.4, 0.93)]
    vs = [bm.verts.new((r, 0, -z)) for r, z in reversed(prof)] + [bm.verts.new((r, 0, z)) for r, z in prof[1:]]
    for a, b2 in zip(vs, vs[1:]):
        bm.edges.new((a, b2))
    bmesh.ops.spin(bm, geom=bm.verts[:] + bm.edges[:], angle=2 * math.pi, steps=64, axis=(0, 0, 1), cent=(0, 0, 0))
    me = bpy.data.meshes.new('glass'); bm.to_mesh(me); bm.free()
    g = bpy.data.objects.new('glass', me); bpy.context.scene.collection.objects.link(g)
    g.data.materials.append(mat_glass()); objs.append(g)
    bpy.context.view_layer.objects.active = g; g.select_set(True); bpy.ops.object.shade_smooth()
    bpy.ops.mesh.primitive_cone_add(vertices=64, radius1=0.4, radius2=0.03, depth=0.42, location=(0, 0, -0.68))
    sand = bpy.context.active_object; sand.data.materials.append(mat_color(SAND, rough=0.8, coat=0, name='sand')); objs.append(sand)
    bpy.ops.mesh.primitive_cone_add(vertices=64, radius1=0.03, radius2=0.3, depth=0.3, location=(0, 0, 0.32))
    top = bpy.context.active_object; top.data.materials.append(mat_color(SAND, rough=0.8, coat=0, name='sand2')); objs.append(top)
    return objs, dict(rot=(math.radians(6), 0, math.radians(15)), lens=70)


def build_hero():
    """Фигура героя (голова + плечи куполом), чёрный глянец, оранжевая звезда на груди — «главный герой канала»."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=0.4, location=(0, 0, 0.72))
    head = bpy.context.active_object; head.data.materials.append(mat_black()); bpy.ops.object.shade_smooth()
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=96, v_segments=48, radius=1.0)
    bmesh.ops.scale(bm, vec=(0.95, 0.55, 0.75), verts=bm.verts)
    cut = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0),
                                 plane_no=(0, 0, 1), clear_inner=True)
    edges = [e for e in cut['geom_cut'] if isinstance(e, bmesh.types.BMEdge)]
    bmesh.ops.edgeloop_fill(bm, edges=edges)
    bmesh.ops.translate(bm, vec=(0, 0, -0.55), verts=bm.verts)
    me = bpy.data.meshes.new('body'); bm.to_mesh(me); bm.free()
    body = bpy.data.objects.new('body', me); bpy.context.scene.collection.objects.link(body)
    body.data.materials.append(mat_black())
    bpy.context.view_layer.objects.active = body; body.select_set(True); bpy.ops.object.shade_smooth()
    # звезда на груди
    bm = bmesh.new(); pts = []
    for k in range(10):
        r = 0.2 if k % 2 == 0 else 0.085; a2 = math.pi / 2 + k * math.pi / 5
        pts.append(bm.verts.new((r * math.cos(a2), 0, r * math.sin(a2))))
    f = bm.faces.new(pts)
    ext = bmesh.ops.extrude_face_region(bm, geom=[f])
    bmesh.ops.translate(bm, vec=(0, -0.06, 0), verts=[v for v in ext['geom'] if isinstance(v, bmesh.types.BMVert)])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bmesh.ops.translate(bm, vec=(0, -0.5, -0.12), verts=bm.verts)
    me = bpy.data.meshes.new('star'); bm.to_mesh(me); bm.free()
    star = bpy.data.objects.new('star', me); bpy.context.scene.collection.objects.link(star)
    bevel(star, 0.012, 3); star.data.materials.append(mat_orange())
    return [head, body, star], dict(rot=(math.radians(6), 0, math.radians(-20)))


def build_target():
    """Мишень с дротиком (выбор ниши, «попасть в цель»): красно-белые кольца, тёмный край, дротик."""
    objs = []
    rings = [(1.0, YT_RED), (0.8, WHITE), (0.6, YT_RED), (0.4, WHITE), (0.2, YT_RED)]
    for i, (r, col) in enumerate(rings):
        bpy.ops.mesh.primitive_cylinder_add(vertices=128, radius=r, depth=0.16 + i * 0.012, location=(0, 0, 0))
        c = bpy.context.active_object; bevel(c, 0.012, 3)
        c.data.materials.append(mat_color(col, rough=0.3, coat=0.6, name=f'ring{i}')); bpy.ops.object.shade_smooth()
        objs.append(c)
    bpy.ops.mesh.primitive_cylinder_add(vertices=128, radius=1.06, depth=0.16, location=(0, 0, -0.04))
    rim = bpy.context.active_object; bevel(rim, 0.03, 4); rim.data.materials.append(mat_black()); bpy.ops.object.shade_smooth()
    objs.append(rim)
    # дротик: стержень + наконечник + оперение, воткнут в центр под углом
    dart = []
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.035, depth=0.9, location=(0, 0, 0.55))
    shaft = bpy.context.active_object; shaft.data.materials.append(mat_black()); dart.append(shaft)
    bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=0.035, radius2=0.0, depth=0.18, location=(0, 0, 0.05), rotation=(math.pi, 0, 0))
    tip = bpy.context.active_object; tip.data.materials.append(mat_color(WHITE, rough=0.15, metal=1.0, name='steel')); dart.append(tip)
    for k in range(3):
        a = k * 2 * math.pi / 3
        bpy.ops.mesh.primitive_cube_add(size=1, location=(0.07 * math.cos(a), 0.07 * math.sin(a), 0.92))
        f = bpy.context.active_object; f.scale = (0.14, 0.01, 0.22); f.rotation_euler = (0, 0, a)
        f.data.materials.append(mat_orange()); dart.append(f)
    for o in dart:
        bpy.context.view_layer.objects.active = o; o.select_set(True)
    holder = bpy.data.objects.new('dart', None); bpy.context.scene.collection.objects.link(holder)
    for o in dart:
        o.parent = holder
    holder.location = (0.05, 0.03, 0.08); holder.rotation_euler = (math.radians(-28), math.radians(32), 0)
    group = objs + dart
    root = bpy.data.objects.new('tgt', None); bpy.context.scene.collection.objects.link(root)
    for o in objs:
        o.parent = root
    holder.parent = root
    root.rotation_euler = (math.radians(90), 0, 0)  # лицом к камере
    return group + [root], dict(rot=(math.radians(-8), 0, math.radians(-26)))



BRASS = (0.75, 0.52, 0.2)


def build_compass():
    """Компас (выбор ниши, направление): латунный корпус, светлый циферблат, красно-белая стрелка, стекло."""
    objs = []
    bpy.ops.mesh.primitive_cylinder_add(vertices=128, radius=1.0, depth=0.28, location=(0, 0, 0))
    body = bpy.context.active_object; bevel(body, 0.06, 6)
    body.data.materials.append(mat_color(BRASS, rough=0.22, metal=1.0, coat=0.3, name='brass')); objs.append(body)
    bpy.ops.mesh.primitive_cylinder_add(vertices=128, radius=0.86, depth=0.05, location=(0, 0, 0.13))
    dial = bpy.context.active_object; dial.data.materials.append(mat_color((0.9, 0.88, 0.82), rough=0.5, coat=0.2, name='dial')); objs.append(dial)
    for k in range(12):  # риски
        a = k * math.pi / 6; L = 0.16 if k % 3 == 0 else 0.08
        bpy.ops.mesh.primitive_cube_add(size=1, location=((0.78 - L / 2) * math.cos(a), (0.78 - L / 2) * math.sin(a), 0.165))
        t = bpy.context.active_object; t.scale = (L, 0.025, 0.01); t.rotation_euler = (0, 0, a)
        t.data.materials.append(mat_black()); objs.append(t)
    for sign, col in ((1, YT_RED), (-1, WHITE)):  # стрелка: красная на север, белая на юг
        bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=0.11, radius2=0.0, depth=0.62, location=(0, sign * 0.31, 0.2),
                                        rotation=(-sign * math.pi / 2, 0, 0))
        n = bpy.context.active_object; n.scale = (1, 1, 1); n.data.materials.append(mat_color(col, rough=0.25, coat=0.8, name=f'n{sign}'))
        objs.append(n)
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.06, depth=0.08, location=(0, 0, 0.22))
    pin = bpy.context.active_object; pin.data.materials.append(mat_color(BRASS, rough=0.2, metal=1.0, name='pin')); objs.append(pin)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.1, minor_radius=0.035, location=(0, 1.06, 0.0), rotation=(0, math.pi / 2, 0))
    ring = bpy.context.active_object; ring.data.materials.append(mat_color(BRASS, rough=0.22, metal=1.0, name='ring')); objs.append(ring)
    needle = bpy.data.objects.new('needle', None); bpy.context.scene.collection.objects.link(needle)
    for o in objs:
        if o.name.startswith('Cone') or o.name.startswith('Cylinder.0') and o.dimensions.x < 0.2:
            o.parent = needle
    needle.rotation_euler = (0, 0, math.radians(-38))  # стрелка наискосок — читается как компас, не часы
    root = bpy.data.objects.new('cmp', None); bpy.context.scene.collection.objects.link(root)
    needle.parent = root
    for o in objs:
        if o.parent is None:
            o.parent = root
    root.rotation_euler = (math.radians(90), 0, math.radians(-25))  # лицом к камере, стрелка наискосок
    for o in objs:
        bpy.context.view_layer.objects.active = o; o.select_set(True)
    bpy.ops.object.shade_smooth()
    return objs + [needle, root], dict(rot=(math.radians(-12), 0, math.radians(-24)))



GOLD = (1.0, 0.52, 0.1)


def build_radar_scope():
    """Экран радара в стиле сайта Forge Radar: тёмное стекло, золотые кольца и луч, точки-находки."""
    objs = []
    bpy.ops.mesh.primitive_cylinder_add(vertices=160, radius=1.12, depth=0.22, location=(0, 0, -0.06))
    bez = bpy.context.active_object; bevel(bez, 0.05, 6)
    bez.data.materials.append(mat_color((0.03, 0.025, 0.02), rough=0.25, metal=0.6, coat=1.0, name='bezel')); objs.append(bez)
    bpy.ops.mesh.primitive_torus_add(major_radius=1.08, minor_radius=0.025, location=(0, 0, 0.06))
    rim = bpy.context.active_object; rim.data.materials.append(mat_color(GOLD, rough=0.2, metal=1.0, glow=0.4, name='rim')); objs.append(rim)
    bpy.ops.mesh.primitive_cylinder_add(vertices=160, radius=1.0, depth=0.04, location=(0, 0, 0.05))
    scr = bpy.context.active_object; scr.data.materials.append(mat_color((0.012, 0.01, 0.008), rough=0.08, coat=1.0, name='screen')); objs.append(scr)
    for r in (0.3, 0.55, 0.8):  # кольца дальности
        bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=0.008, location=(0, 0, 0.075))
        t = bpy.context.active_object; t.data.materials.append(mat_color(GOLD, rough=0.4, glow=0.5, name=f'ring{r}')); objs.append(t)
    for a in (0, 90):  # перекрестие
        bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0.075))
        c = bpy.context.active_object; c.scale = (1.95, 0.008, 0.004); c.rotation_euler = (0, 0, math.radians(a))
        c.data.materials.append(mat_color(GOLD, rough=0.4, glow=0.3, name=f'x{a}')); objs.append(c)
    # луч-развёртка: сектор 70°, яркий у края, гаснет назад
    bm = bmesh.new(); n = 40; ctr = bm.verts.new((0, 0, 0.08)); arc = []
    for i in range(n + 1):
        a = math.radians(20 + 70 * i / n); arc.append(bm.verts.new((0.98 * math.cos(a), 0.98 * math.sin(a), 0.08)))
    for i in range(n):
        bm.faces.new((ctr, arc[i], arc[i + 1]))
    me = bpy.data.meshes.new('sweep'); bm.to_mesh(me); bm.free()
    sw = bpy.data.objects.new('sweep', me); bpy.context.scene.collection.objects.link(sw)
    m = bpy.data.materials.new('sweepmat'); m.use_nodes = True; nt = m.node_tree
    for n_ in list(nt.nodes):
        nt.nodes.remove(n_)
    out = nt.nodes.new('ShaderNodeOutputMaterial'); mix = nt.nodes.new('ShaderNodeMixShader')
    tr = nt.nodes.new('ShaderNodeBsdfTransparent'); em = nt.nodes.new('ShaderNodeEmission')
    em.inputs['Color'].default_value = (*GOLD, 1); em.inputs['Strength'].default_value = 2.5
    tc = nt.nodes.new('ShaderNodeTexCoord'); gr = nt.nodes.new('ShaderNodeTexGradient'); gr.gradient_type = 'RADIAL'
    ramp = nt.nodes.new('ShaderNodeValToRGB')  # радиальный градиент по углу: ярко у переднего края луча, гаснет назад
    ramp.color_ramp.elements[0].position = 0.556; ramp.color_ramp.elements[0].color = (0, 0, 0, 1)
    ramp.color_ramp.elements[1].position = 0.75; ramp.color_ramp.elements[1].color = (0.7, 0.7, 0.7, 1)
    nt.links.new(tc.outputs['Object'], gr.inputs['Vector']); nt.links.new(gr.outputs['Fac'], ramp.inputs['Fac'])
    nt.links.new(ramp.outputs['Color'], mix.inputs['Fac'])
    nt.links.new(tr.outputs[0], mix.inputs[1]); nt.links.new(em.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs['Surface'])
    sw.data.materials.append(m); objs.append(sw)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0.085))  # передний край луча — яркая линия
    edge = bpy.context.active_object; edge.scale = (0.98, 0.012, 0.006); edge.location = (0.49 * math.cos(math.radians(90)), 0.49 * math.sin(math.radians(90)), 0.085)
    edge.rotation_euler = (0, 0, math.radians(90)); edge.data.materials.append(mat_color(GOLD, glow=2.0, name='edge')); objs.append(edge)
    for x, y, sz in ((0.35, 0.62, 0.045), (-0.52, 0.28, 0.035), (0.62, -0.18, 0.04), (-0.2, -0.55, 0.03), (0.15, 0.38, 0.028)):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=sz, location=(x, y, 0.09))
        b = bpy.context.active_object; b.data.materials.append(mat_color(GOLD, glow=2.5, name='blip')); objs.append(b)
    for o in objs:
        bpy.context.view_layer.objects.active = o; o.select_set(True)
    bpy.ops.object.shade_smooth()
    root = bpy.data.objects.new('scope', None); bpy.context.scene.collection.objects.link(root)
    for o in objs:
        o.parent = root
    root.rotation_euler = (math.radians(62), 0, 0)  # наклон к камере
    return objs + [root], dict(rot=(0, 0, math.radians(-18)), lens=70)



def mat_dark_metal(name='darkmetal'):
    m = bpy.data.materials.new(name); m.use_nodes = True
    p = m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value = (0.05, 0.05, 0.055, 1)
    p.inputs['Metallic'].default_value = 0.95
    p.inputs['Roughness'].default_value = 0.32
    if 'Anisotropic' in p.inputs:
        p.inputs['Anisotropic'].default_value = 0.6  # шлифованный металл
    return m


def build_radar_dish():
    """Радарная антенна-тарелка в стиле микрофона из старых постов: тёмный металл + оранжевый контурный свет."""
    objs = []
    bm = bmesh.new()  # параболическая тарелка (тело вращения), толщина через solidify
    prof = [(0.0, 0.0)] + [(r, 0.32 * r * r) for r in [i / 24 for i in range(1, 25)]]
    vs = [bm.verts.new((r, 0, z)) for r, z in prof]
    for a, b in zip(vs, vs[1:]):
        bm.edges.new((a, b))
    bmesh.ops.spin(bm, geom=bm.verts[:] + bm.edges[:], angle=2 * math.pi, steps=96, axis=(0, 0, 1), cent=(0, 0, 0))
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    me = bpy.data.meshes.new('dish'); bm.to_mesh(me); bm.free()
    dish = bpy.data.objects.new('dish', me); bpy.context.scene.collection.objects.link(dish)
    so = dish.modifiers.new('solid', 'SOLIDIFY'); so.thickness = 0.03
    dish.data.materials.append(mat_dark_metal('dish')); objs.append(dish)
    bpy.ops.mesh.primitive_torus_add(major_radius=1.0, minor_radius=0.03, location=(0, 0, 0.32))  # кромка
    rim = bpy.context.active_object; rim.data.materials.append(mat_dark_metal('rim')); objs.append(rim)
    for k in range(3):  # растяжки к облучателю
        a = k * 2 * math.pi / 3 + 0.5
        p1 = Vector((0.95 * math.cos(a), 0.95 * math.sin(a), 0.3)); p2 = Vector((0, 0, 0.95))
        mid = (p1 + p2) / 2; d = p2 - p1
        bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.014, depth=d.length, location=mid)
        st = bpy.context.active_object; st.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
        st.data.materials.append(mat_dark_metal(f'strut{k}')); objs.append(st)
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.06, depth=0.16, location=(0, 0, 0.98))  # облучатель
    feed = bpy.context.active_object; bevel(feed, 0.01, 3); feed.data.materials.append(mat_dark_metal('feed')); objs.append(feed)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.035, location=(0, 0, 1.07))
    tip = bpy.context.active_object; tip.data.materials.append(mat_orange(3.0)); objs.append(tip)
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.12, depth=0.25, location=(0, 0, -0.1))  # крепление
    hub = bpy.context.active_object; bevel(hub, 0.02, 3); hub.data.materials.append(mat_dark_metal('hub')); objs.append(hub)
    head = bpy.data.objects.new('head', None); bpy.context.scene.collection.objects.link(head)
    for o in objs:
        o.parent = head
    head.rotation_euler = (math.radians(58), 0, math.radians(28))  # тарелка смотрит вверх-влево
    # опора и основание (не наклоняются вместе с тарелкой)
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.07, depth=1.1, location=(0, 0, -0.75))
    pole = bpy.context.active_object; pole.data.materials.append(mat_dark_metal('pole'))
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=0.45, depth=0.1, location=(0, 0, -1.3))
    base = bpy.context.active_object; bevel(base, 0.03, 4); base.data.materials.append(mat_dark_metal('base'))
    for o in objs + [pole, base]:
        bpy.context.view_layer.objects.active = o; o.select_set(True)
    bpy.ops.object.shade_smooth()
    return objs + [head, pole, base], dict(rot=(math.radians(4), 0, math.radians(-12)), lens=70, light_mode='rim')


if __name__ == '__main__':
    for name in sys.argv[1:]:
        reset()
        objs, opts = globals()[f'build_{name}']()
        frame_and_render(objs, name, **opts)
