"""3D-сцена обложки «Новогодние скидки»: открытая чёрная коробка, из неё выходит оранжевый знак %.
Запуск: /home/user/bpy-venv/bin/python scripts/render_cover_gift.py <выход.png> [ширина=640] [samples=48]
Вторая сцена (будильник и закрытый подарок, для дожима): SCENE=clock перед командой.
Установка Blender — в начале scripts/render3d.py. Надписи сверху кладёт scripts/cover_gift.py."""
import math, os, random, sys
from pathlib import Path
import bpy
from mathutils import Vector

ROOT = Path(__file__).resolve().parent.parent
out = str(Path(sys.argv[1]).resolve()); W = int(sys.argv[2]) if len(sys.argv) > 2 else 640
S = int(sys.argv[3]) if len(sys.argv) > 3 else 48
CLOCK = os.environ.get('SCENE') == 'clock'
random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = S; sc.cycles.use_denoising = True
sc.render.resolution_x = W; sc.render.resolution_y = W * 9 // 16
sc.view_settings.view_transform = 'Khronos PBR Neutral'; sc.view_settings.exposure = -.25
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (.006, .004, .003, 1)


def mat(name, col, rough=.3, metal=0, coat=0, emit=0, ecol=None, sheen=0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF'].inputs
    b['Base Color'].default_value = (*col, 1); b['Roughness'].default_value = rough; b['Metallic'].default_value = metal
    b['Coat Weight'].default_value = coat; b['Coat Roughness'].default_value = .08; b['Sheen Weight'].default_value = sheen
    b['Emission Color'].default_value = (*(ecol or col), 1); b['Emission Strength'].default_value = emit
    return m


BLACK = mat('black', (.012, .011, .011), .33, 0, .7)
SATIN = mat('satin', (.95, .20, .012), .3, .35, .15, sheen=.4)
ORANGE = mat('orange', (1, .23, .01), .2, .1, 1, .12, (1, .16, .003))
INNER = mat('inner', (1, .45, .1), .6, emit=5, ecol=(1, .36, .05))
FLOOR = mat('floor', (.008, .007, .007), .16, 0, .3)
BALL_B = mat('ballb', (.015, .013, .012), .08, .6, 1)
BALL_O = mat('ballo', (1, .22, .01), .16, .75, 1)
METAL = mat('metal', (.9, .6, .3), .25, 1)
SNOW = mat('snow', (1, .93, .85), .6, emit=1.2)
BOKEH = mat('bokeh', (1, .4, .08), .5, emit=5, ecol=(1, .33, .04))


def empty(loc=(0, 0, 0), rot=(0, 0, 0), parent=None):
    e = bpy.data.objects.new('e', None); sc.collection.objects.link(e); e.location = loc; e.rotation_euler = rot; e.parent = parent
    return e


def box(size, loc, m, parent=None, bev=.03):
    bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object
    o.scale = size; bpy.ops.object.transform_apply(scale=True, location=False, rotation=False)
    b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = 4
    for p in o.data.polygons: p.use_smooth = True
    o.data.materials.append(m); o.parent = parent; o.location = loc
    return o


def ball(r, loc, m, parent=None, cap=False):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=64, ring_count=32); o = bpy.context.object
    bpy.ops.object.shade_smooth(); o.data.materials.append(m); o.parent = parent; o.location = loc
    return o


def bauble(r, loc, m, tilt):
    e = empty((loc[0], loc[1], r), tilt); ball(r, (0, 0, 0), m, e)
    bpy.ops.mesh.primitive_cylinder_add(radius=r * .2, depth=r * .24, vertices=48); c = bpy.context.object
    c.parent = e; c.location = (0, 0, r * 1.06); c.data.materials.append(METAL)
    bpy.ops.mesh.primitive_torus_add(major_radius=r * .12, minor_radius=r * .022); t = bpy.context.object
    t.parent = e; t.location = (0, 0, r * 1.28); t.rotation_euler = (math.pi / 2, 0, 0); t.data.materials.append(METAL)


def ribbon(pts, wd, parent, rotz=0, pinch=True, fork=False):
    """Лента: сглаженная кривая pts (x,z) шириной wd по y, сужается к узлу."""
    from mathutils.geometry import interpolate_bezier
    P = [Vector((x, 0, z)) for x, z in pts]; path = []
    for i in range(len(P) - 1):                       # Катмулл-Ром
        p0 = P[max(i - 1, 0)]; p1 = P[i]; p2 = P[i + 1]; p3 = P[min(i + 2, len(P) - 1)]
        for k in range(14):
            t = k / 14
            path.append(.5 * ((2 * p1) + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3))
    path.append(P[-1]); n = len(path); vs, fs = [], []
    for i, p in enumerate(path):
        u = i / (n - 1)
        k = .32 + .68 * math.sin(math.pi * u) ** .55 if pinch else .32 + .68 * min(1, u * 2.2) ** .7
        for j in range(9):
            q = j / 4 - 1
            vs.append((p.x + (.10 * abs(q) * (1 if fork and i == n - 1 else 0)), q * wd / 2 * k, p.z + .03 * (1 - q * q) + .012 * math.sin(q * 7) * (1 - k)))
    for i in range(n - 1):
        for j in range(8):
            a = i * 9 + j; fs.append((a, a + 1, a + 10, a + 9))
    me = bpy.data.meshes.new('r'); me.from_pydata(vs, [], fs); o = bpy.data.objects.new('r', me); sc.collection.objects.link(o)
    for p in me.polygons: p.use_smooth = True
    me.materials.append(SATIN); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .018
    ss = o.modifiers.new('ss', 'SUBSURF'); ss.levels = ss.render_levels = 1
    o.parent = parent; o.rotation_euler = (0, 0, rotz)
    return o


def cyl(r, d, loc, m, parent, rot=(math.pi / 2, 0, 0), bev=.03, v=128):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d, vertices=v); o = bpy.context.object
    b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = 5; b.limit_method = 'ANGLE'
    bpy.ops.object.shade_auto_smooth(); o.data.materials.append(m); o.parent = parent; o.location = loc; o.rotation_euler = rot
    return o


def torus(R_, r_, loc, m, parent, rot=(math.pi / 2, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R_, minor_radius=r_, major_segments=128, minor_segments=32); o = bpy.context.object
    bpy.ops.object.shade_smooth(); o.data.materials.append(m); o.parent = parent; o.location = loc; o.rotation_euler = rot


def scene_clock():
    FACE = mat('face', (.02, .018, .017), .45, 0, .2)
    HAND = mat('hand', (1, .9, .78), .3, emit=.5)
    TICK = mat('tick', (1, .24, .01), .3, emit=.7, ecol=(1, .2, .005))
    # будильник
    C = empty((-.72, -.7, 1.53), (0, 0, math.radians(-13)))
    cyl(1.36, .78, (0, 0, 0), BLACK, C, bev=.1); torus(1.3, .11, (0, -.38, 0), ORANGE, C); cyl(1.24, .02, (0, -.395, 0), FACE, C, bev=.002)
    for k in range(12):
        a = math.radians(30 * k); big = k % 3 == 0; h = .24 if big else .13
        o = box((.085 if big else .05, .03, h), (math.sin(a) * (1.07 - h / 2), -.415, math.cos(a) * (1.07 - h / 2)), TICK if big else HAND, C, .008); o.rotation_euler = (0, a, 0)
    for deg, ln, wd, y, m in ((-2.5, .60, .105, -.435, HAND), (-30, .88, .075, -.465, HAND)):   # 11:55
        a = math.radians(deg); o = box((wd, .025, ln + .14), (math.sin(a) * (ln - .14) / 2, y, math.cos(a) * (ln - .14) / 2), m, C, .012); o.rotation_euler = (0, a, 0)
    cyl(.1, .12, (0, -.46, 0), ORANGE, C, bev=.02)
    for s in (-1, 1):
        e = empty((s * .78, 0, 1.36), (0, math.radians(s * 32), 0), C)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.46, segments=64, ring_count=32); o = bpy.context.object; o.scale = (1, 1, .74)
        import bmesh
        bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=(0, 0, -1), clear_outer=True); bm.to_mesh(o.data); bm.free()
        bpy.ops.object.shade_smooth(); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .035; o.data.materials.append(ORANGE); o.parent = e; o.location = (0, 0, .08)
        cyl(.045, .3, (0, 0, 0), METAL, e, (0, 0, 0), .005, 32); ball(.07, (0, 0, .45), METAL, e)
        f = empty((s * .82, 0, -1.28), (0, math.radians(-s * 32), 0), C); cyl(.09, .52, (0, 0, 0), ORANGE, f, (0, 0, 0), .03, 48)
    cyl(.035, .34, (0, 0, 1.5), METAL, C, (0, 0, 0), .005, 32); cyl(.12, .2, (0, 0, 1.72), METAL, C, (0, math.pi / 2, 0), .03, 48)
    # закрытый подарок сзади справа
    G = empty((1.45, .75, 0), (0, 0, math.radians(28))); G.scale = (.86,) * 3
    box((2.2, 2.2, 1.5), (0, 0, .75), BLACK, G); box((2.34, 2.34, .42), (0, 0, 1.6), BLACK, G)
    for a, b in ((.34, 1), (1, .34)):
        box((.34 if a < 1 else 2.215, 2.215 if a < 1 else .34, 1.5), (0, 0, .752), SATIN, G, .01)
        box((.34 if a < 1 else 2.36, 2.36 if a < 1 else .34, .432), (0, 0, 1.6), SATIN, G, .012)
    K = empty((0, 0, 1.84), (0, 0, math.radians(-30)), G)
    for a in (8, 188): ribbon([(0, .03), (.36, .40), (.82, .66), (1.04, .42), (.7, .12), (0, .02)], .5, K, math.radians(a))
    for a in (95, 275): ribbon([(0, .05), (.28, .5), (.62, .78), (.80, .5), (.5, .16), (0, .04)], .44, K, math.radians(a))
    ball(.17, (0, 0, .14), SATIN, K).scale = (1.15, 1, .85)
    bauble(.40, (1.72, -1.5), BALL_B, (math.radians(38), math.radians(28), 0))
    bauble(.27, (.98, -2.0), BALL_O, (math.radians(50), math.radians(-35), 0))


if CLOCK:
    scene_clock()
else:
    # ---------- коробка ----------
    B = empty((0, 0, 0), (0, 0, math.radians(32)))
    L, H, T = 2.2, 1.55, .07
    for sx, sy, lx, ly in ((0, -1, L, T), (0, 1, L, T), (-1, 0, T, L), (1, 0, T, L)):
        box((lx, ly, H), (sx * (L - T) / 2, sy * (L - T) / 2, H / 2), BLACK, B, .018)
    box((L - .1, L - .1, .05), (0, 0, .75), INNER, B, .001)
    R = .34
    for sx, sy in ((0, -1), (0, 1), (-1, 0), (1, 0)):
        o = box((R if sy else .03, .03 if sy else R, H + .012), (sx * (L / 2 + .003), sy * (L / 2 + .003), H / 2), SATIN, B, .008)
    # ---------- крышка, прислонена слева ----------
    LL = L + .14
    Ld = empty((-1.95, -.95, 1.02), (0, 0, 0)); Ld.rotation_euler = (math.radians(64), math.radians(0), math.radians(-24))
    box((LL, LL, .42), (0, 0, 0), BLACK, Ld, .03)
    box((R, LL + .02, .432), (0, 0, 0), SATIN, Ld, .012); box((LL + .02, R, .432), (0, 0, 0), SATIN, Ld, .012)
    K = empty((0, 0, .24), (0, 0, math.radians(20)), Ld)
    for a in (0, 180):
        ribbon([(0, .03), (.36, .36), (.82, .56), (1.04, .34), (.7, .1), (0, .02)], .46, K, math.radians(a + 8))
    for a in (78, 262):
        ribbon([(0, .05), (.28, .42), (.62, .62), (.80, .40), (.5, .14), (0, .04)], .40, K, math.radians(a))
    for a in (48, 128):
        pass
    for a in (-42, 222):
        ribbon([(0, .04), (.4, .12), (.85, .05), (1.2, .1)], .34, K, math.radians(a), False, True)
    ball(.17, (0, 0, .13), SATIN, K).scale = (1.15, 1, .85)
    # ---------- знак % ----------
    cu = bpy.data.curves.new('pc', 'FONT'); cu.body = '%'; cu.font = bpy.data.fonts.load(str(ROOT / 'assets/fonts/Montserrat_800ExtraBold_full.ttf'))
    cu.size = 2.45; cu.extrude = .2; cu.bevel_depth = .03; cu.bevel_resolution = 8; cu.resolution_u = 24; cu.align_x = 'CENTER'
    t = bpy.data.objects.new('pc', cu); sc.collection.objects.link(t); cu.materials.append(ORANGE)
    t.location = (.12, -.05, 1.5); t.rotation_euler = (math.radians(84), math.radians(-9), math.radians(10))
    # ---------- шары ----------
    bauble(.42, (1.78, -1.2), BALL_B, (math.radians(38), math.radians(28), 0))
    bauble(.28, (1.02, -1.95), BALL_O, (math.radians(50), math.radians(-35), 0))
# ---------- пол, снег, боке ----------
bpy.ops.mesh.primitive_plane_add(size=80); fl = bpy.context.object; fl.data.materials.append(FLOOR)
for _ in range(70):
    x = random.uniform(-8, 4); y = random.uniform(-6, 5); z = random.uniform(.1, 5)
    if x > -3.4: y = random.uniform(2, 5)   # перед коробкой снега нет
    ball(random.uniform(.010, .024), (x, y, z), SNOW)
for _ in range(34):
    ball(random.uniform(.10, .22), (random.uniform(-15, 11), random.uniform(18, 30), random.uniform(.6, 7.5)), BOKEH)


def area(loc, tgt, size, power, col):
    l = bpy.data.lights.new('a', 'AREA'); l.size = size; l.energy = power; l.color = col
    o = bpy.data.objects.new('a', l); sc.collection.objects.link(o); o.location = loc
    o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False
    return o


area((-5, -6, 6), (0, 0, 1), 3.5, 520, (1, .9, .8))        # мягкий основной
area((5.5, 2.5, 3.6), (0, 0, 1.2), 2.5, 900, (1, .42, .1))  # оранжевый контур справа
area((-5.5, 4, 3.5), (-.6, 0, 1), 2.5, 620, (1, .5, .18)).visible_glossy = True   # контур слева
area((1.5, -6, 4.5), (.3, 0, 2), 1.2, 160, (1, .95, .9))    # блик на %
# контур слева не должен давать белое пятно на полу
col = bpy.data.collections.new('lit'); sc.collection.children.link(col)
for o in sc.objects:
    if o.type in ('MESH', 'FONT') and o is not fl: col.objects.link(o)
rim = [o for o in sc.objects if o.type == 'LIGHT'][2]; rim.light_linking.receiver_collection = col
p = bpy.data.lights.new('in', 'POINT'); p.energy = 0 if CLOCK else 130; p.color = (1, .42, .08); p.shadow_soft_size = .4
po = bpy.data.objects.new('in', p); sc.collection.objects.link(po); po.location = (0, 0, 1.15)
c = bpy.data.cameras.new('c'); c.lens = 54; c.shift_x = -.24; co = bpy.data.objects.new('c', c); sc.collection.objects.link(co); sc.camera = co
co.location = (-.5, -15.6, 3.6); co.rotation_euler = (Vector((-.35, 0, 1.75)) - co.location).to_track_quat('-Z', 'Y').to_euler()
c.dof.use_dof = True; c.dof.focus_distance = 14.8; c.dof.aperture_fstop = .35
sc.render.filepath = out; bpy.ops.render.render(write_still=True)
