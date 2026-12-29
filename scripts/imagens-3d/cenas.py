"""Imagens 3D em azul da identidade da Ganica (Blender/Cycles).
Uso: python cenas.py <cena|todas> <pasta de saída> [amostras] [escala %]
Requer o pacote bpy (Python 3.13). Cada cena reserva o alto do quadro para o título em HTML.
"""
import bpy, math, re, sys, pathlib
from mathutils import Vector

RAIZ = pathlib.Path(__file__).resolve().parents[2]
CENA, SAIDA = sys.argv[1], pathlib.Path(sys.argv[2])
AMOSTRAS = int(sys.argv[3]) if len(sys.argv) > 3 else 96
ESCALA = int(sys.argv[4]) if len(sys.argv) > 4 else 100

def cor(h):
    c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c) + (1,)

def mat(nome, h, rug=.38, verniz=.25, trans=0, brilho=0):
    if nome in bpy.data.materials: return bpy.data.materials[nome]
    m = bpy.data.materials.new(nome); m.use_nodes = True
    p = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    p.inputs['Base Color'].default_value = cor(h)
    p.inputs['Roughness'].default_value = rug
    if nome.startswith('fundo'): p.inputs['Specular IOR Level'].default_value = 0
    p.inputs['Coat Weight'].default_value = verniz
    p.inputs['Coat Roughness'].default_value = .18
    p.inputs['Transmission Weight'].default_value = trans
    p.inputs['Emission Color'].default_value = cor(h); p.inputs['Emission Strength'].default_value = brilho
    if trans: p.inputs['IOR'].default_value = 1.32
    return m

M = {}
def materiais():
    M.update(fundo=mat('fundo', '0A35D2', .8, 0), azul=mat('azul', '0F45F5'), fundo2=mat('fundo2', '0A24B0', .6, 0),
             claro=mat('claro', '7E9BFF'), branco=mat('branco', 'F4F6FF', .4), ambar=mat('ambar', 'FFB020', .34, .25, 0, .28),
             ambar2=mat('ambar2', 'E89400', .34, .25, 0, .12), menta=mat('menta', '07E4BB', .34, .25, 0, .22), vidro=mat('vidro', 'DCE6FF', .02, 0, 1))

def fim(o, m, chanfro=0, seg=5, suave=True):
    o.data.materials.append(M[m])
    if chanfro:
        b = o.modifiers.new('b', 'BEVEL'); b.width = chanfro; b.segments = seg; b.limit_method = 'ANGLE'
    if suave:
        for p in getattr(o.data, 'polygons', []): p.use_smooth = True
        if chanfro:
            w = o.modifiers.new('w', 'WEIGHTED_NORMAL'); w.keep_sharp = False
    return o

def caixa(loc, dim, m='azul', ch=.08, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object
    o.scale = dim; bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return fim(o, m, ch)
def esfera(loc, r, m='ambar'):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=96, ring_count=48); return fim(bpy.context.object, m)
def cil(loc, r, h, m='azul', ch=.06, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=loc, rotation=rot, vertices=128); return fim(bpy.context.object, m, ch)
def anel(loc, R, r, m='azul', rot=(math.pi/2, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, location=loc, rotation=rot, major_segments=128, minor_segments=40); return fim(bpy.context.object, m)
def tubo(pts, r, m='azul', fechado=False):
    c = bpy.data.curves.new('t', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 10; c.use_fill_caps = True
    s = c.splines.new('POLY'); s.points.add(len(pts) - 1); s.use_cyclic_u = fechado
    for p, q in zip(s.points, pts): p.co = (*q, 1)
    o = bpy.data.objects.new('t', c); bpy.context.collection.objects.link(o); c.materials.append(M[m])
    for q in pts: esfera(q, r, m)
    return o
def chapa(polis, m, esp, ch=.03, loc=(0, 0, 0), rot=(math.pi/2, 0, 0), borda=None):
    c = bpy.data.curves.new('p', 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'; c.extrude = esp / 2; c.bevel_depth = ch; c.bevel_resolution = 5
    c.offset = -ch if borda is None else borda
    for pts in polis:
        s = c.splines.new('POLY'); s.points.add(len(pts) - 1); s.use_cyclic_u = True
        for p, q in zip(s.points, pts): p.co = (q[0], q[1], 0, 1)
    o = bpy.data.objects.new('p', c); bpy.context.collection.objects.link(o); c.materials.append(M[m]); o.location = loc; o.rotation_euler = rot
    return o

def caminho(d, passos=6):
    """Lê o traçado da logo (M, L, C, Z absolutos) como polígonos."""
    t = re.findall(r'[MLCHVZ]|-?\d+(?:\.\d+)?', d); i = 0; polis = []; p = []; c = None
    while i < len(t):
        if t[i].isalpha(): c = t[i]; i += 1
        if c == 'Z':
            if len(p) > 2: polis.append(p)
            p = []; continue
        n = {'M': 2, 'L': 2, 'C': 6, 'H': 1, 'V': 1}[c]; v = [float(x) for x in t[i:i+n]]; i += n
        if c == 'M': p = [tuple(v)]; c = 'L'
        elif c == 'L': p.append(tuple(v))
        elif c == 'H': p.append((v[0], p[-1][1]))
        elif c == 'V': p.append((p[-1][0], v[0]))
        else:
            a = p[-1]
            for k in range(1, passos + 1):
                u = k / passos; w = 1 - u
                p.append(tuple(w**3*a[j] + 3*w*w*u*v[j] + 3*w*u*u*v[2+j] + u**3*v[4+j] for j in (0, 1)))
    if len(p) > 2: polis.append(p)
    return polis

def simplifica(p, tol):
    """Douglas-Peucker: tira o tremor do traçado para a borda 3D sair limpa."""
    if len(p) < 3: return p
    a, b = Vector(p[0]), Vector(p[-1]); ab = b - a; L = ab.length or 1
    ds = [abs(ab.x*(q[1]-a.y) - ab.y*(q[0]-a.x)) / L if ab.length > 1e-6 else (Vector(q)-a).length for q in p]
    k = max(range(len(p)), key=lambda i: ds[i])
    if ds[k] < tol: return [p[0], p[-1]]
    return simplifica(p[:k+1], tol)[:-1] + simplifica(p[k:], tol)

def no_da_logo(centro, tam, giro=(0, 0, 0)):
    svg = (RAIZ / 'src/assets/img/logo-ganica.svg').read_text()
    pai = bpy.data.objects.new('no', None); bpy.context.collection.objects.link(pai)
    mapa = {'FAB32B': ('ambar', .34, 0), 'F0A312': ('ambar2', .37, 0), '1A8BA3': ('azul', .34, 0), '107088': ('fundo2', .37, 0), '127188': ('fundo2', .37, 0)}
    for h, d in re.findall(r'<path fill="#([^"]+)" d="([^"]*)"', svg):
        if h not in mapa: continue
        m, esp, prof = mapa[h]; e = tam / 220
        polis = [[((x - 115) * e, (106 - y) * e) for x, y in simplifica(p, 1.1)] for p in caminho(d)]
        polis = [p for p in polis if len(p) > 3]
        o = chapa(polis, m, esp * tam / 3.2, .022 * tam / 3.2, (0, -prof * tam / 3.2, 0)); o.parent = pai
    pai.location = centro; pai.rotation_euler = giro

def estudio(res, cam, alvo, lente, forca=1):
    s = bpy.context.scene
    s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.cycles.samples = AMOSTRAS; s.cycles.use_denoising = True
    s.cycles.caustics_refractive = False; s.cycles.caustics_reflective = False; s.cycles.max_bounces = 8
    s.render.resolution_x, s.render.resolution_y = res; s.render.resolution_percentage = ESCALA
    s.view_settings.view_transform = 'Standard'; s.view_settings.look = 'None'
    # Fundo infinito
    perfil = [(-30, 0), (5, 0)] + [(5 + 5*math.sin(a*math.pi/40), 5 - 5*math.cos(a*math.pi/40)) for a in range(1, 21)] + [(10, 40)]
    v = [(x, y, z) for y, z in perfil for x in (-60, 60)]
    me = bpy.data.meshes.new('f'); me.from_pydata(v, [], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(perfil)-1)])
    f = bpy.data.objects.new('f', me); bpy.context.collection.objects.link(f); fim(f, 'fundo')
    w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True
    bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = cor('DDE4FF'); bg.inputs[1].default_value = .42 * forca
    def luz(loc, alvo, tam, pot, c='FFFFFF'):
        d = bpy.data.lights.new('l', 'AREA'); d.size = tam; d.energy = pot * forca; d.color = cor(c)[:3]
        o = bpy.data.objects.new('l', d); bpy.context.collection.objects.link(o); o.location = loc
        o.rotation_euler = (Vector(alvo) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    luz((-6, -6, 9), (0, 0, 1), 3, 860)
    luz((7, -3, 5), (0, 0, 1.2), 3, 260, 'C9D6FF')
    luz((0, 3, 9), (0, 9, 3), 5, 240, 'DDE4FF')
    c = bpy.data.cameras.new('c'); c.lens = lente; c.sensor_fit = 'VERTICAL'; c.sensor_height = 24
    o = bpy.data.objects.new('c', c); bpy.context.collection.objects.link(o); o.location = cam
    o.rotation_euler = (Vector(alvo) - Vector(cam)).to_track_quat('-Z', 'Y').to_euler(); s.camera = o

def lupa(cx, cy, cz, R, m='azul', ang=-45, cabo=1.2):
    anel((cx, cy, cz), R, R*.13, m)
    a = math.radians(ang); d = Vector((math.cos(a), 0, math.sin(a)))
    c = Vector((cx, cy, cz)); p, q = c + d*R*1.1, c + d*(R*1.1 + cabo)
    tubo([tuple(p), tuple(q)], R*.17, m)

def cartao(): estudio((840, 1050), (0, -15, 3.4), (0, 0, 2.3), 60)

def diagnostico():
    cartao()
    for i, h in enumerate((1.15, 1.75, 1.35, 1.95, .95)):
        cil((-1.7 + i*.85, 1.1, h/2), .3, h, 'ambar' if i == 2 else 'azul', .1)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.92, location=(0, -.9, 1.22), segments=96, ring_count=48)
    o = bpy.context.object; o.scale = (1, .16, 1); fim(o, 'vidro')
    anel((0, -.9, 1.22), .95, .13, 'branco')
    a = math.radians(-38); d = Vector((math.cos(a), 0, math.sin(a))); c = Vector((0, -.9, 1.22))
    tubo([tuple(c + d*1.08), tuple(c + d*1.75)], .15, 'branco')
def priorizacao():
    cartao()
    for i, h in enumerate((1.7, 1.2, .75, .38)):
        caixa((-1.5 + i*1.0, 0, h/2), (.92, .92, h), 'azul', .09)
    esfera((-1.5, 0, 2.1), .4)
def execucao():
    cartao()
    for x in range(3):
        for z in range(3):
            if (x, z) == (2, 2): continue
            caixa((-1.0 + x*.86, 0, .42 + z*.86), (.82, .82, .82), 'azul', .1)
    caixa((1.08, -.75, 2.42), (.82, .82, .82), 'ambar', .1, (0, math.radians(12), math.radians(-14)))
def validacao():
    cartao()
    cil((0, .1, .22), 1.75, .44, 'azul', .1); cil((0, .1, .58), 1.3, .3, 'azul', .09)
    e = .92
    p = [(-1.05, .1), (-.38, -.6), (1.1, .9), (.76, 1.24), (-.38, .1), (-.71, .43)]
    chapa([[(x*e, y*e) for x, y in p]], 'menta', .42, .06, (0, 0, 1.33), (math.pi/2, 0, math.radians(-14)))
def carrinho():
    cartao(); r = .055; y0, y1 = -.55, .55
    def P(x, y, z): return (x - .25, y, z)
    for y in (y0, y1):
        for k in range(4):
            u = k/3; tubo([P(-1.05 + .25*u, y, 1.95 - .95*u), P(1.15 - .2*u, y, 1.85 - .85*u)], r, 'branco')
        for k in range(6):
            u = k/5; tubo([P(-1.05 + 2.2*u, y, 1.95 - .1*u), P(-.8 + 1.75*u, y, 1.0)], r*.8, 'branco')
        tubo([P(-1.45, y, 2.3), P(-1.05, y, 1.95), P(-.8, y, 1.0), P(-.7, y, .5), P(1.0, y, .5)], r*1.25, 'branco')
        for x in (-.55, .85): cil(P(x, y, .2), .2, .14, 'claro', .04, (math.pi/2, 0, 0))
    tubo([P(-1.45, y0, 2.3), P(-1.45, y1, 2.3)], .09, 'ambar')
    for k in range(4):
        u = k/3
        for a in (P(1.15 - .2*u, 0, 1.85 - .85*u), P(-1.05 + .25*u, 0, 1.95 - .95*u)): tubo([(a[0], y0, a[2]), (a[0], y1, a[2])], r, 'branco')
    caixa((1.5, -1.1, .36), (.72, .72, .72), 'ambar', .06, (0, 0, math.radians(24)))
def busca():
    cartao()
    caixa((0, 0, 1.25), (3.5, .5, 1.05), 'branco', .24)
    lupa(-1.2, -.34, 1.31, .21, 'azul', -45, .16)
    for i, w in enumerate((.95, .5)): caixa((-.25 + i*.95, -.27, 1.25), (w, .1, .14), 'claro', .045)
    caixa((0, .1, .36), (2.5, 1.0, .72), 'azul', .1)
    for x, r, m in ((-1.75, .3, 'azul'), (1.62, .38, 'ambar')): esfera((x, -1.0, r), r, m)
def descricao():
    cartao()
    caixa((-.35, .3, 1.35), (1.9, .55, 2.7), 'azul', .12, (0, 0, math.radians(14)))
    g = math.radians(-10)
    caixa((.45, -.75, 1.0), (1.6, .14, 2.0), 'branco', .06, (0, 0, g))
    for i, w in enumerate((.85, 1.15, 1.15, .6)):
        dx = -(1.15 - w)/2
        caixa((.45 + dx*math.cos(g) + math.sin(g)*.1, -.86 + dx*math.sin(g), 1.55 - i*.33), (w, .05, .13), 'azul' if i == 0 else 'claro', .024, (0, 0, g))
    pts = []
    for k in range(48):
        a = k*math.tau/48
        c, s = math.cos(a), math.sin(a); pts.append((.5*math.copysign(abs(c)**2.4, c), .5*math.copysign(abs(s)**2.4, s)))
    chapa([pts], 'ambar', .16, .03, (1.35, -1.15, 2.2), borda=0)
def balao(cx, y, cz, w, h, m, ch, ponta):
    caixa((cx, y, cz), (w, .34, h), m, ch)
    chapa([[(-.2, .1), (.2, .1), (ponta*.28, -.42)]], m, .26, .03, (cx + ponta*w*.28, y, cz - h/2 + .05))
def estrela(cx, y, cz, r, m):
    chapa([[((r if k % 2 == 0 else r*.5)*math.sin(k*math.pi/5), (r if k % 2 == 0 else r*.5)*math.cos(k*math.pi/5)) for k in range(10)]], m, .1, .02, (cx, y, cz))
def prova_social():
    cartao()
    balao(.55, .55, 2.2, 2.0, 1.15, 'azul', .22, 1)
    balao(-.2, -.45, 1.15, 2.9, 1.15, 'branco', .24, -1)
    for i in range(5): estrela(-1.2 + i*.5, -.7, 1.17, .21, 'ambar')
def navegador():
    cartao()
    caixa((0, .1, 1.35), (3.3, .3, 2.3), 'branco', .14)
    caixa((0, -.1, 1.12), (3.0, .1, 1.55), 'azul', .04)
    for i in range(3): esfera((-1.38 + i*.22, -.07, 2.24), .065, 'claro')
    caixa((.35, -.08, 2.24), (1.9, .06, .17), 'claro', .029)
    for i, (w, m) in enumerate(((1.3, 'branco'), (1.0, 'claro'), (.7, 'claro'))): caixa((-1.28 + w/2, -.18, 1.6 - i*.33), (w, .06, .15), m, .029)
    chapa([[(0, 0), (0, -1.15), (.29, -.89), (.5, -1.32), (.7, -1.22), (.5, -.8), (.87, -.78)]], 'ambar', .2, .035, (.55, -.75, 1.75), (math.pi/2, 0, math.radians(-8)))
def hero_celular():
    estudio((960, 888), (0, -15, 3.0), (0, 0, 2.15), 62); no_da_logo((0, 0, 2.05), 3.5, (math.radians(-6), 0, math.radians(-24)))
def hero_desktop():
    estudio((2000, 1042), (0, -15, 2.9), (0, 0, 2.3), 62); no_da_logo((3.05, 0, 2.2), 3.9, (math.radians(-6), 0, math.radians(-30)))

CENAS = [diagnostico, priorizacao, execucao, validacao, carrinho, busca, descricao, prova_social, navegador, hero_celular, hero_desktop]
for f in CENAS:
    if CENA not in ('todas', f.__name__): continue
    bpy.ops.wm.read_factory_settings(use_empty=True); M.clear(); materiais(); f()
    bpy.context.scene.render.filepath = str(SAIDA / f'{f.__name__}.png'); bpy.ops.render.render(write_still=True)
