"""The scene file for "En este pueblo, todos beben agua del grifo" (WAPA Pro promo, in Spanish).
New look: a Catalan village square on a warm morning (ochre and terracotta facades, green shutters, balconies with
senyeres, a stone fountain, plane trees), a bright kitchen with the WAPA Pro on the counter, and a giant WAPA Pro
with the phone board for the end card. Kidney stones are grey lumps that pop up over people's heads."""
import math, random
import rt_engine as E
from rt_engine import M, Mesher, Static, part, picture, lerp, lerp3, ease, ease_out, ramp, pop, wig, clamp
from rt_cast import glasses, scarf, chef_hat, person

E.MOODS["vila_morning"] = ((255, 224, 196), (84, 150, 236), 1.08, (240, 228, 214), 0.52, 4.8, (255, 230, 190), (30, 140), 0.30, (205, 218, 255))
E.MOODS["vila_room"] = ((255, 224, 196), (84, 150, 236), 1.0, (250, 242, 232), 0.48, 2.6, (255, 236, 210), (50, 200), 0.5, (250, 244, 236))

F = (0.0, 4.0)            # fountain centre
KO = (0.0, 400.0, 0.0)    # kitchen room origin


class Ctx: pass


def yaw_to(dx, dy): return math.degrees(math.atan2(dx, -dy))


# ------------------------------------------------------------------ the WAPA Pro (13.2 x 35.6 x 44.3 cm -> 1 unit ~ 31 cm)
WW, WD, WH = 0.43, 1.15, 1.43


def wapa_model(name, coll):
    root = E.empty(name, coll)
    part(name + "_body", M("wapa_black", (14, 14, 16), rough=0.14, spec=0.8), coll, (WW, WD, WH), parent=root, inner=(0, 0, WH / 2), bevel=0.03)
    picture(name + "_front", "wapa_front", coll, WW * 0.97, WH * 0.97, (0, -WD / 2 - 0.004, WH / 2), emit=0.9, parent=root, thick=0)
    for sx in (-1, 1):
        picture(f"{name}_side{sx}", "wapa_side", coll, WD * 0.97, WH * 0.97, (sx * (WW / 2 + 0.004), 0, WH / 2), yaw=90 * sx, parent=root, thick=0)
    return root


def faucet(name, coll):
    """Chrome swan-neck tap; the spout ends 0.6 in front (-Y) of the column, at z ~1.3."""
    root = E.empty(name, coll); ch = M("chrome", (232, 234, 238), rough=0.06, spec=1.0); ms = Mesher()
    ms.cyl(0.12, 0.1, (0, 0, 0.05)); ms.cyl(0.065, 1.35, (0, 0, 0.72))
    pts = [(0, -0.3 + 0.3 * math.cos(a), 1.4 + 0.3 * math.sin(a)) for a in [math.pi * i / 7 for i in range(8)]]
    for p0, p1 in zip(pts, pts[1:]):
        dy, dz = p1[1] - p0[1], p1[2] - p0[2]; ln = math.hypot(dy, dz)
        ms.cyl(0.055, ln + 0.03, ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2, (p0[2] + p1[2]) / 2), rot=(math.degrees(math.atan2(-dy, dz)), 0, 0), n=12)
    ms.cyl(0.06, 0.16, (0, -0.6, 1.33), n=12)
    for sx in (-1, 1): ms.cyl(0.04, 0.32, (sx * 0.16, 0, 0.85), rot=(0, 90 * sx, 0), n=10); ms.box((0.08, 0.3, 0.06), (sx * 0.3, -0.12, 0.85), bevel=0.02)
    ms.make(name + "_m", ch, coll, True, root)
    return root


def stone(name, coll, seed, r=0.42):
    rnd = random.Random(seed); ms = Mesher()
    ms.blob(r, (0, 0, 0), (1.0 + rnd.uniform(0, 0.3), 0.85 + rnd.uniform(0, 0.2), 0.75 + rnd.uniform(0, 0.2)), sub=1, rot=(rnd.uniform(0, 40), rnd.uniform(0, 40), rnd.uniform(0, 90)))
    ms.blob(r * 0.55, (r * 0.6, 0, r * 0.3), sub=1); ms.blob(r * 0.45, (-r * 0.5, r * 0.3, r * 0.25), sub=1)
    return ms.make(name, M("kstone", (156, 136, 112), rough=0.95, tex="noise", ts=6.0, amt=0.35), coll, False)


def glass_mat(name="glassw", rgb=(200, 236, 255)):
    m = M(name, rgb, rough=0.04, spec=0.9)
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Alpha"].default_value = 0.28
    return m


# ------------------------------------------------------------------ the village square
FACADE = [(234, 196, 136), (222, 148, 106), (242, 228, 204), (216, 172, 168), (226, 210, 160), (238, 182, 120)]
ROWS = {  # origin of the facade line, direction along it, outward normal (towards the square)
    "n": ((0, 22), (1, 0), (0, -1), range(-26, 27, 8)),
    "s": ((0, -30), (1, 0), (0, 1), range(-26, 27, 8)),
    "w": ((-22, 0), (0, 1), (1, 0), range(-26, 19, 8)),
    "e": ((22, 0), (0, -1), (-1, 0), range(-18, 27, 8)),
}
YAW = {"n": 0, "s": 180, "w": 90, "e": -90}


def wpos(row, u, n, z):
    (ox, oy), (ax, ay), (nx, ny), _ = ROWS[row]
    return (ox + ax * u + nx * n, oy + ay * u + ny * n, z)


def wsize(row, su, sn, sz):
    return (su, sn, sz) if ROWS[row][1][0] else (sn, su, sz)


def build_square(C):
    c = E.coll("plaza"); st = Static(c); rnd = random.Random(11)
    st.box(M("plaza_stone", (206, 190, 164), rough=0.85, tex="tiles", ts=1.6), (150, 150, 0.4), (0, 0, -0.2), bevel=0)
    wall_mats = [M(f"fac{i}", col, rough=0.9, tex="noise", ts=0.8, amt=0.16) for i, col in enumerate(FACADE)]
    dark = M("winglass", (40, 52, 66), rough=0.15, spec=0.7); shut = M("shutter", (46, 112, 84), rough=0.7, tex="planks", ts=0.3)
    stoneM = M("sill", (226, 214, 190), rough=0.8, tex="noise"); iron = M("iron", (34, 34, 38), rough=0.5)
    roof = M("roof", (178, 84, 52), rough=0.85, tex="shingle", ts=0.5); door = M("door", (110, 64, 40), rough=0.6, tex="planks", ts=0.4)
    C.balconies = []
    for row, (o, a, nrm, us) in ROWS.items():
        for k, u in enumerate(us):
            h = rnd.choice((11.0, 12.5, 14.0, 15.5)); wm = wall_mats[(k * 2 + len(row) * 3 + (1 if row in "ew" else 0)) % len(wall_mats)]
            st.box(wm, wsize(row, 8.0, 8.0, h), wpos(row, u, -4.0, h / 2), bevel=0.05)
            st.box(stoneM, wsize(row, 8.1, 0.5, 1.0), wpos(row, u, 0.1, 0.5), bevel=0.05)          # stone plinth
            st.box(door, wsize(row, 1.9, 0.3, 3.2), wpos(row, u - 1.8, 0.05, 1.6), bevel=0.04)
            st.box(dark, wsize(row, 2.6, 0.3, 2.0), wpos(row, u + 1.6, 0.05, 2.4), bevel=0.04)
            st.box(stoneM, wsize(row, 8.2, 0.9, 0.5), wpos(row, u, 0.3, h + 0.1), bevel=0.06)        # cornice
            st.box(roof, wsize(row, 8.4, 8.8, 0.5), wpos(row, u, -4.0, h + 0.5), bevel=0.05)
            for fz in [z for z in (6.4, 10.2) if z + 2.4 < h]:
                for du in (-1.9, 1.9):
                    st.box(dark, wsize(row, 1.4, 0.3, 2.3), wpos(row, u + du, 0.02, fz), bevel=0.03)
                    for s in (-1, 1): st.box(shut, wsize(row, 0.72, 0.16, 2.4), wpos(row, u + du + s * 1.1, 0.12, fz), bevel=0.03)
                    st.box(stoneM, wsize(row, 2.0, 0.6, 0.2), wpos(row, u + du, 0.3, fz - 1.25), bevel=0.03)
                st.box(stoneM, wsize(row, 6.6, 1.3, 0.22), wpos(row, u, 0.65, fz - 1.4), bevel=0.04)  # balcony slab
                st.box(iron, wsize(row, 6.6, 0.08, 0.08), wpos(row, u, 1.25, fz - 0.3), bevel=0.0)
                for b in range(12): st.box(iron, wsize(row, 0.06, 0.06, 1.0), wpos(row, u - 3.2 + b * 0.58, 1.25, fz - 0.8), bevel=0.0)
                C.balconies.append((row, u, fz))
    # the fountain
    fs = M("fountain_stone", (214, 204, 184), rough=0.8, tex="noise", ts=2.0)
    st.cyl(fs, 3.3, 1.1, (F[0], F[1], 0.55), n=32, bevel=0.08); st.cyl(fs, 0.55, 3.6, (F[0], F[1], 2.0), n=16); st.cyl(fs, 1.3, 0.35, (F[0], F[1], 3.7), n=24, r2=0.9)
    st.cyl(fs, 0.35, 0.7, (F[0], F[1], 4.2), n=12)
    for i in range(4):
        a = math.pi / 2 * i + math.pi / 4; st.cyl(iron, 0.08, 0.9, (F[0] + math.cos(a) * 0.9, F[1] + math.sin(a) * 0.9, 2.6), rot=(0, 90, math.degrees(a)), n=8)
    water = M("fountain_water", (90, 170, 220), rough=0.05, spec=0.9, emit=(130, 200, 240), emit_k=0.3)
    st.cyl(water, 3.05, 0.1, (F[0], F[1], 1.02), n=32)
    for i in range(4):
        a = math.pi / 2 * i + math.pi / 4; st.cyl(water, 0.07, 1.6, (F[0] + math.cos(a) * 1.45, F[1] + math.sin(a) * 1.45, 1.85), rot=(0, -18, math.degrees(a)), n=8)
    # plane trees, benches, lamps
    tr = M("plane_bark", (156, 142, 116), rough=0.9, tex="noise", ts=2.0); lf = M("plane_leaf", (96, 150, 64), rough=0.9, tex="grass", ts=0.6)
    for x, y in ((-15, -6), (15, -6), (-15, 14), (15, 14), (-15, -20), (15, -20)):
        st.box(tr, (1.0, 1.0, 8.0), (x, y, 4.0), bevel=0.2); st.blob(lf, 3.6, (x, y, 9.5), (1.2, 1.2, 0.8)); st.blob(lf, 2.6, (x + 1.6, y - 0.8, 11.0))
    wood = M("bench_wood", (150, 96, 56), rough=0.6, tex="planks", ts=0.3)
    for x, y in ((-11, -6), (11, -6)):
        st.box(wood, (4.0, 1.2, 0.25), (x, y, 1.5), bevel=0.05); st.box(wood, (4.0, 0.2, 1.0), (x, y + 0.6, 2.2), bevel=0.05)
        for s in (-1.6, 1.6): st.box(iron, (0.2, 1.2, 1.4), (x + s, y, 0.7), bevel=0.02)
    for x, y in ((-8, -12), (8, -12), (-8, 16), (8, 16)):
        st.cyl(iron, 0.15, 7.0, (x, y, 3.5), n=10); st.box(iron, (0.9, 0.9, 1.2), (x, y, 7.4), bevel=0.1)
        st.box(M("lamp_glass", (255, 236, 190), emit=(255, 226, 170), emit_k=0.6), (0.7, 0.7, 0.9), (x, y, 7.4), bevel=0.05)
    st.done("plaza")
    # signs and banners
    sc = E.coll("plaza_signs")
    picture("forn", "forn", sc, 5.0, 1.5, wpos("n", -10, 0.25, 4.6), yaw=YAW["n"], emit=0.4, thick=0.2)
    picture("farmacia", "farmacia", sc, 4.0, 1.2, wpos("e", -2, 0.25, 4.6), yaw=YAW["e"], emit=1.2, thick=0.2)
    picture("placa", "placa", sc, 3.4, 1.0, wpos("w", 14, 0.2, 4.9), yaw=YAW["w"], emit=0.2, thick=0.1)
    for j, (row, u, fz) in enumerate(C.balconies):
        if j % 3 == 1 and row in "nwe":
            picture(f"senyera{j}", "senyera", sc, 1.8, 3.0, wpos(row, u + (1.2 if j % 2 else -1.2), 1.3, fz - 1.8), yaw=YAW[row], thick=0.02)


# ------------------------------------------------------------------ the kitchen
def build_kitchen(C):
    C.room = r = E.Room("cocina", KO, wall=(244, 244, 238), floor=(196, 168, 140)); c = r.c; st = Static(c, KO)
    white = M("cab_white", (240, 240, 236), rough=0.5, tex="noise", ts=2.0, amt=0.06); top = M("worktop", (236, 228, 214), rough=0.35, tex="noise", ts=3.0, amt=0.12)
    tile = M("kit_tile", (150, 214, 204), rough=0.3, tex="tiles", ts=0.5); steel = M("sink_steel", (196, 200, 206), rough=0.22, spec=0.9)
    st.box(white, (15.4, 2.4, 2.9), (0, 5.75, 1.45), bevel=0.05)
    for i in range(7): st.box(M("cab_line", (200, 200, 196), rough=0.5), (0.06, 0.05, 2.5), (-6.6 + i * 2.2, 4.52, 1.55), bevel=0.0)
    st.box(top, (15.8, 2.8, 0.25), (0, 5.7, 3.0), bevel=0.04)
    for sx in (-1, 1): st.box(tile, (4.6, 0.12, 3.0), (sx * 5.6, 6.92, 4.6), bevel=0.0)
    for sx in (-1, 1): st.box(white, (4.5, 1.4, 2.4), (sx * 5.6, 6.3, 7.4), bevel=0.05)
    st.box(steel, (2.8, 1.8, 0.06), (0, 5.55, 3.14), bevel=0.02); st.box(M("sink_in", (110, 116, 124), rough=0.3), (2.4, 1.4, 0.04), (0, 5.55, 3.16), bevel=0.0)
    st.cyl(M("pot", (210, 120, 80), rough=0.7), 0.4, 0.6, (-5.5, 5.8, 3.42), r2=0.5); st.blob(M("leaf", (64, 170, 72)), 0.7, (-5.5, 5.8, 4.2), (1, 1, 1.3))
    st.done("kitchen_bits")
    C.wapa = wapa_model("wapa", c); E.put(C.wapa, r.P(1.9, 5.9, 3.125))
    C.tap = faucet("tap", c); E.put(C.tap, r.P(0, 6.55, 3.125))
    C.stream = part("tap_stream", M("stream", (150, 215, 255), rough=0.02, emit=(170, 225, 255), emit_k=1.2), c, cyl=(0.045, 1.0), loc=r.P(0, 5.95, 3.7))


# ------------------------------------------------------------------ cast
LOOKS = [  # shirt, pants, skin, hair, hair colour, extra
    ((238, 120, 80), (60, 70, 96), (240, 204, 176), "bob", (90, 50, 30), None),
    ((70, 130, 200), (40, 40, 48), (172, 118, 86), "buzz", (26, 26, 30), "glasses"),
    ((246, 214, 90), (90, 70, 60), (226, 182, 150), "pony", (160, 70, 40), None),
    ((120, 170, 90), (50, 50, 60), (120, 80, 58), "afro", (36, 28, 24), None),
    ((200, 80, 110), (230, 226, 216), (214, 168, 132), "curtain", (40, 32, 30), "scarf"),
    ((90, 90, 110), (30, 30, 36), (246, 210, 186), "beanie", (210, 70, 60), None),
    ((250, 170, 60), (60, 90, 140), (200, 150, 116), "capback", (40, 110, 170), None),
    ((150, 110, 200), (44, 46, 60), (232, 190, 160), "bob", (30, 26, 30), "glasses"),
]


def give_glass(ch, gm):
    grip = ch.hand_pos("R")
    part(f"{ch.name}_glass", gm, ch.c, cyl=(0.26, 0.62), parent=grip, loc=(0, -0.32, -0.05))
    return grip


def build_cast(C):
    gm = glass_mat()
    # the hero: white t-shirt with a water-blue band, navy shorts look, blue cap backwards
    C.hero = person("yo", (246, 246, 244), (36, 56, 96), (230, 186, 150), "capback", (30, 150, 230), scale=0.95)
    C.hero.extra("band", (40, 170, 235), (C.hero.TW + 0.03, C.hero.TD + 0.03, 0.34), (0, 0, 1.35), bevel=0.01, tex="fabric")
    give_glass(C.hero, gm)
    C.crowd = []
    for i, (sh, pa, sk, hs, hc, ex) in enumerate(LOOKS):
        p = person(f"v{i}", sh, pa, sk, hs, hc, scale=0.94 + 0.05 * (i % 3))
        if ex == "glasses": glasses(p)
        if ex == "scarf": scarf(p, (240, 236, 226))
        if i in (0, 2, 3, 5, 6): give_glass(p, M("tapglass", (220, 230, 236), rough=0.06, spec=0.9))
        C.crowd.append(p)
    C.baker = person("forner", (246, 246, 240), (70, 70, 80), (220, 170, 136), "buzz", (40, 30, 26), scale=1.05); chef_hat(C.baker)
    C.baker.extra("apron", (230, 220, 200), (C.baker.TW * 0.8, 0.06, C.baker.TH * 0.9), (0, -C.baker.TD / 2 - 0.02, C.baker.TH * 0.45), bevel=0.01, tex="fabric")
    C.gran = person("avia", (150, 90, 160), (70, 60, 80), (236, 196, 170), "bob", (212, 212, 218), scale=0.88); glasses(C.gran)
    C.gran.extra("cardigan", (120, 70, 130), (C.gran.TW + 0.04, C.gran.TD + 0.04, 0.3), (0, 0, 0.2), bevel=0.01, tex="fabric")


def build_props(C):
    pc = E.coll("props")
    C.stones = [stone(f"ks{i}", pc, i) for i in range(18)]
    wood = M("table_wood", (140, 92, 56), rough=0.6, tex="planks", ts=0.3)
    C.table = Mesher().box((3.2, 1.8, 0.2), (0, 0, 2.5), bevel=0.04).box((0.2, 0.2, 2.4), (-1.4, -0.7, 1.2)).box((0.2, 0.2, 2.4), (1.4, -0.7, 1.2)).box((0.2, 0.2, 2.4), (-1.4, 0.7, 1.2)).box((0.2, 0.2, 2.4), (1.4, 0.7, 1.2)).make("table", wood, pc, True)
    C.table2 = Mesher().box((2.4, 1.6, 0.2), (0, 0, 2.5), bevel=0.04).box((0.2, 0.2, 2.4), (-1.0, -0.6, 1.2)).box((0.2, 0.2, 2.4), (1.0, -0.6, 1.2)).box((0.2, 0.2, 2.4), (-1.0, 0.6, 1.2)).box((0.2, 0.2, 2.4), (1.0, 0.6, 1.2)).make("table2", wood, pc, True)
    bread = M("bread", (196, 130, 66), rough=0.7, tex="noise", ts=4.0)
    C.breads = [Mesher().blob(0.45, (0, 0, 0), (1.5, 0.9, 0.7), sub=2).make(f"bread{i}", bread, pc, True) for i in range(3)]
    C.jar = E.empty("jar", pc)
    part("jar_glass", glass_mat("jarglass", (230, 245, 255)), pc, cyl=(0.75, 1.9), parent=C.jar, loc=(0, 0, 0.95))
    part("jar_lid", M("jar_lid", (200, 60, 50), rough=0.5), pc, cyl=(0.8, 0.25), parent=C.jar, loc=(0, 0, 2.0))
    picture("jar_label", "jar_label", pc, 1.1, 0.45, (0, -0.79, 0.9), parent=C.jar, thick=0)
    jm = Mesher(); rnd = random.Random(4)
    for k in range(24):
        a = rnd.uniform(0, 6.28); rr = rnd.uniform(0, 0.5); jm.blob(0.17, (math.cos(a) * rr, math.sin(a) * rr, 0.15 + (k // 6) * 0.3 + rnd.uniform(0, 0.1)), sub=1)
    jm.make("jar_stones", M("kstone", (156, 136, 112)), pc, False, C.jar)
    C.bucket = E.empty("bucket", pc)
    part("bucket_m", M("bucket", (60, 140, 220), rough=0.4), pc, cyl=(0.6, 0.9), parent=C.bucket, loc=(0, 0, 0))
    part("bucket_water", M("stream", (150, 215, 255)), pc, cyl=(0.12, 1.4), parent=C.bucket, loc=(0, -0.5, -0.6), rot=(30, 0, 0))
    C.jug = part("jug", M("jug", (240, 240, 250), rough=0.2), pc, cyl=(0.4, 0.9), loc=(0, 0, -500))
    C.pedestal = Mesher().cyl(3.4, 1.2, (0, 0, 0.6), n=32, bevel=0.1).make("pedestal", M("pedestal", (240, 240, 244), rough=0.3), pc, True)
    C.giant = wapa_model("giant", pc)
    C.board = picture("phone_board", "phone_board", pc, 12.0, 10.0, (0, 0, 0), emit=1.1, thick=0.4, back=(20, 30, 60))
    L = E.coll("lights")
    C.L1 = E.point_light("L1", L, (0, 0, -100), (255, 255, 255), 0.0, radius=2.0, shadow=False)
    C.L2 = E.point_light("L2", L, (0, 0, -100), (255, 255, 255), 0.0, radius=2.0, shadow=False)


def build():
    C = Ctx()
    build_square(C); build_kitchen(C); build_cast(C); build_props(C)
    C.always = ("lights", "props")
    return C


def reset(C):
    for l in (C.L1, C.L2): l.data.energy = 0.0
    for s in C.stones: E.gone(s)
    for ob in (C.table, C.table2, C.jar, C.bucket, C.jug, C.pedestal, C.giant, C.board, *C.breads): E.gone(ob)
    C.room.show(); E.gone(C.stream)


def light(l, pos, rgb, watts):
    l.location = pos; l.data.color = E.lin(rgb)[:3]; l.data.energy = watts


def fill(C, pos, watts=2000): light(C.L1, pos, (255, 236, 214), watts)


def plaza(*names):
    E.mood("vila_morning"); E.use("plaza", "plaza_signs", *names, *C_ALWAYS)


C_ALWAYS = ("lights", "props")
ALL = [f"v{i}" for i in range(8)]

# where the villagers stand around the fountain
RING = [(F[0] + 5.6 * math.cos(math.radians(a)), F[1] + 5.6 * math.sin(math.radians(a))) for a in (200, 235, 270, 305, 340, 20, 160, 125)]


def drink(p, t, i, up=1.0):
    """Glass to the mouth, head tipped back."""
    k = up * (0.85 + 0.15 * math.sin(t * 5 + i))
    p.pose(head=(-22 * k, 0, 0), aR=(lerp(6, 150, k), lerp(6, -12, k)), aL=(4, 6))


def hunch(p, t, i):
    """Hands on the lower back, bent forward: the kidney-stone pose."""
    w = wig(t, 1.2, 3, i)
    p.pose(lean=(26 + w, 0, 0), head=(-14, 0, w), aL=(-48, 22, 0), aR=(-48, 22, 0), lL=-4, lR=6)


def stone_over(C, j, ch, t, t0, z=6.4):
    s = C.stones[j]; k = pop(t, t0, 0.22)
    if k <= 0: return
    x, y, _ = ch.root.location; sc = ch.scale
    E.put(s, (x, y, z * sc + 0.25 * math.sin(t * 4 + j)), scale=1.4 * k, rot=(0, 0, t * 60 + j * 40))


def ring(C, t, how="drink", faces=("happy",), stones=None):
    for i, (x, y) in enumerate(RING):
        p = C.crowd[i]; p.at(x, y, 0, yaw=yaw_to(F[0] - x, F[1] - y) + 180)
        p.face(faces[i % len(faces)], t + i)
        if how == "drink": drink(p, t, i)
        elif how == "hunch": hunch(p, t, i)
        else: p.pose(head=(-6, 0, wig(t, 0.5, 2, i)), aL=(4, 6), aR=(4, 6))
        if stones is not None: stone_over(C, i, p, t, stones + 0.07 * i)


# ------------------------------------------------------------------ the shots
def hook(C, t, T):
    """En este pueblo,  -- drone drop from over the roofs into the square with its fountain."""
    plaza(*ALL); ring(C, t, "drink")
    fill(C, (0, -8, 10), 2600)
    E.cam_path(t, T, [(0, (6, -34, 38), (0, 6, 0), 46), (1, (3, -13, 6.5), (0, 6, 3.2), 44)])


def rule(C, t, T):
    """todo el mundo bebe agua del grifo.  -- orbit round the fountain: everyone drinking a glass of tap water."""
    plaza(*ALL); ring(C, t, "drink", faces=("happy", "mom"))
    fill(C, (0, -4, 8), 2400)
    E.orbit(t, T, (F[0], F[1], 3.6), 21.0, 8.5, -40, 15, fov=44, look_z=3.2)


def fuente(C, t, T):
    """Del grifo, de la fuente, de donde sea.  -- three beats: straight from the spout, a jug, a whole bucket."""
    a, b = T * 0.34, T * 0.66
    if t < a:
        plaza("v1"); p = C.crowd[1]; p.at(F[0], F[1] - 3.2, 0, yaw=180); p.face("wired", t)
        p.pose(lean=(32, 0, 0), head=(-30, 0, 0), aL=(-20, 30), aR=(-20, 30))
        fill(C, (4, -2, 6), 2200)
        E.cam_path(t, a, [(0, (9.0, -5.0, 4.6), (0, 1.6, 3.4), 42), (1, (8.0, -4.2, 4.8), (0, 1.6, 3.6), 40)])
    elif t < b:
        u = t - a; plaza("v4"); p = C.crowd[4]; p.at(F[0] + 4.2, F[1] + 0.2, 0, yaw=90 + 180 - 180 - 180); p.face("happy", u)
        p.at(F[0] + 4.2, F[1] + 0.2, 0, yaw=-90); p.pose(lean=(12, 0, 0), head=(-6, 0, 0), aR=(70, 4), aL=(70, -4))
        E.put(C.jug, (F[0] + 3.0, F[1] + 0.2, 2.2))
        fill(C, (9, 0, 6), 2400)
        E.cam_path(u, b - a, [(0, (14.5, -5.5, 5.0), (F[0] + 3.4, F[1] + 0.6, 3.2), 42), (1, (13.4, -4.4, 5.2), (F[0] + 3.4, F[1] + 0.6, 3.4), 40)])
    else:
        u = t - b; plaza("v3"); p = C.crowd[3]; x, y = -8.0, -2.0; p.at(x, y, 0, yaw=20); p.face("wired", u)
        p.pose(head=(-30, 0, 0), aL=(165, -6), aR=(165, -6), lL=-6, lR=6)
        E.put(C.bucket, (x - 0.2, y - 0.4, 6.4 * p.scale), rot=(-40, 0, 20))
        fill(C, (x + 3, y - 6, 6), 2400)
        E.cam_path(u, T - b, [(0, (x + 5.0, y - 13.0, 3.4), (x, y, 4.8), 46), (1, (x + 4.0, y - 11.5, 3.0), (x, y, 5.0), 44)])


def piedras(C, t, T):
    """Y todos tienen piedras en el riñón.  -- the whole square bent double, a kidney stone pops over every head."""
    plaza(*ALL); ring(C, t, "hunch", faces=("c_tired", "scared", "shock"), stones=0.1)
    fill(C, (0, -6, 8), 2800)
    E.cam_path(t, T, [(0, (0, -17.0, 3.2), (0, 5, 5.4), 50), (1, (0, -14.5, 3.8), (0, 5, 5.6), 48)])


BAKERY = (-10.0, 19.2)


def panadero(C, t, T):
    """El panadero tiene tres.  -- the baker at his FORN DE PA table: three stones pop up between the loaves."""
    plaza("forner"); b = C.baker; b.at(BAKERY[0], BAKERY[1], 0, yaw=0)
    b.face("c_tired" if t < T * 0.7 else "smug", t)
    b.pose(lean=(8, 0, 0), head=(-4, 0, wig(t, 1, 3)), aL=(-40, 20), aR=(30 + 20 * pop(t, T * 0.15), 8))
    tx, ty = BAKERY[0], BAKERY[1] - 2.0; E.put(C.table, (tx, ty, 0))
    for i, br in enumerate(C.breads): E.put(br, (tx - 1.1 + i * 1.1, ty + 0.4, 2.85), rot=(0, 0, 10 * i))
    for i in range(3):
        k = pop(t, 0.12 + i * 0.28, 0.2)
        if k > 0: E.put(C.stones[i], (tx - 1.0 + i * 1.0, ty - 0.4, 2.95 + 0.6 * (1 - k)), scale=1.1 * k)
    fill(C, (tx + 2, ty - 6, 6), 2600)
    E.cam_path(t, T, [(0, (tx - 2.5, ty - 12.0, 4.8), (tx, ty + 1.2, 4.2), 44), (1, (tx - 1.6, ty - 10.0, 4.6), (tx, ty + 1.0, 4.2), 42)])


GRAN = (-19.2, 8.0)


def abuela(C, t, T):
    """La abuela ya tiene una colección.  -- grandma's glass jar full of stones, labelled; she drops in one more."""
    plaza("avia"); g = C.gran; gx, gy = GRAN; g.at(gx - 1.8, gy + 1.0, 0, yaw=90)
    drop = ramp(t, T * 0.25, T * 0.6)
    g.face("mom" if drop > 0.9 else "smug", t)
    g.pose(lean=(6, 0, 0), head=(-8, 0, 6), aR=(lerp(40, 95, ease(drop)), 6), aL=(4, 6))
    E.put(C.table2, (gx, gy - 0.9, 0), rot=(0, 0, 90)); E.put(C.jar, (gx, gy - 1.3, 2.6), rot=(0, 0, 90))
    sx, sy, sz = gx, gy - 1.3, lerp(5.2, 3.0, ease(ramp(t, T * 0.55, T * 0.8)))
    E.put(C.stones[0], (sx, sy, sz), scale=0.55)
    fill(C, (gx + 7, gy - 3, 6), 2600)
    E.cam_path(t, T, [(0, (gx + 11.0, gy - 4.5, 5.6), (gx - 0.6, gy, 3.8), 42), (1, (gx + 9.5, gy - 3.6, 5.4), (gx - 0.6, gy, 3.9), 40)])


def menos(C, t, T):
    """Todos, menos yo.  -- I stroll upright through the bent-over square, glass in hand."""
    plaza("yo", *ALL); ring(C, t, "hunch", faces=("c_tired", "scared"))
    for i in range(8): stone_over(C, i, C.crowd[i], t, -1)
    h = C.hero; y = lerp(-6.0, -1.0, t / T); h.at(-6.0, y, 0, yaw=0); h.face("happy", t)
    h.walk(t * 9, amp=26, arm=20, head=(0, 0, 0)); h.pose(head=(0, 0, 0), aR=(40, 6), aL=(-20 * math.sin(t * 9), 4), lL=26 * math.sin(t * 9), lR=-26 * math.sin(t * 9))
    fill(C, (-4, y - 6, 6), 3200)
    E.cam((-3.4, y - 14.0, 5.0), (-5.0, y + 2.0, 4.2), 46)


def kitchen(*names, hide=()):
    E.mood("vila_room"); E.use("cocina", *names, *C_ALWAYS); C_ROOM[0].show(hide)


C_ROOM = [None]


def K(x, y, z=0.0): return (KO[0] + x, KO[1] + y, KO[2] + z)


def wapa(C, t, T):
    """Yo bebo agua de ósmosis de la WAPA Pro.  -- orbit round the WAPA Pro while the tap pours; then I drink, star eyes."""
    C_ROOM[0] = C.room; cut = T * 0.5
    if t < cut:
        kitchen(hide=("s", "ceil")); E.put(C.stream, K(0, 5.95, 3.75), scale=(1, 1, 1.15))
        fill(C, K(1, 1, 6), 1800)
        E.orbit(t, cut, (KO[0] + 1.4, KO[1] + 5.4, 3.9), 3.8, 4.3, -38, 10, fov=40, look_z=3.85)
    else:
        u = t - cut; kitchen("yo", hide=("s", "ceil")); h = C.hero; h.at(KO[0] + 0.3, KO[1] + 3.4, 0, yaw=-10)
        h.face("wired", u); drink(h, u, 0, up=ease(ramp(u, 0.05, 0.4)))
        fill(C, K(1, -1, 6), 2200)
        E.cam_path(u, T - cut, [(0, K(2.4, -6.5, 5.0), K(0.9, 3.8, 3.9), 42), (1, K(2.0, -5.2, 4.9), K(0.9, 3.8, 4.0), 40)])


def cola(C, t, T):
    """Ahora el pueblo entero hace cola en mi cocina.  -- from above: a queue of bent-over villagers to my WAPA Pro."""
    C_ROOM[0] = C.room; kitchen("yo", *ALL, hide=("s", "e", "ceil"))
    h = C.hero; h.at(KO[0] + 1.0, KO[1] + 4.1, 0, yaw=0); h.face("happy", t); h.pose(aR=(80, 4), aL=(4, 6), head=(-6, 0, 0))
    for i in range(8):
        p = C.crowd[i]; x = KO[0] + 1.0 + (0.5 if i % 2 else -0.4); y = KO[1] + 2.2 - i * 1.2
        p.at(x, y, 0, yaw=180); p.face("c_tired" if i else "wired", t + i); hunch(p, t, i)
    fill(C, K(6, -4, 9), 2600)
    E.cam_path(t, T, [(0, K(15.0, -12.0, 18.0), K(0.8, 0.8, 2.6), 48), (1, K(13.5, -10.0, 16.0), K(0.8, 1.5, 2.8), 48)])


def cata(C, t, T):
    """¿Vives en Cataluña?  -- crane up the square: balconies with senyeres, morning sky."""
    plaza("yo", *ALL); ring(C, t, "stand", faces=("happy",))
    h = C.hero; h.at(0, -4, 0, yaw=0); h.face("happy", t); h.pose(aR=(150, -10), aL=(4, 6))
    fill(C, (0, -10, 8), 2600)
    E.cam_path(t, T, [(0, (0, -16, 3.6), (0, 2, 5.0), 46), (1, (0, -18, 17.0), (0, 14, 10.0), 50)])


def tel(C, t, T):
    """Llámame al 680 886 558.  -- the giant WAPA Pro on a pedestal, the phone board above, me pointing."""
    plaza("yo"); gx, gy = 4.6, 13.0
    E.put(C.pedestal, (gx, gy, 0)); E.put(C.giant, (gx, gy, 1.2), scale=5.0, rot=(0, 0, -22))
    E.put(C.board, (-0.5, 17.5, 11.2), rot=(0, 0, 0), scale=0.92)
    h = C.hero; h.at(-4.2, 10.0, 0, yaw=-20); h.face("happy" if t % 1.6 < 1.2 else "wired", t)
    h.pose(aR=(150, -30), aL=(4, 6), head=(-10, 0, 0))
    fill(C, (0, 0, 12), 5000); light(C.L2, (gx - 4, gy - 8, 6), (255, 240, 220), 2600)
    E.cam_path(t, T, [(0, (0.0, -12.5, 8.4), (0.0, 15, 9.6), 52), (1, (0.0, -10.0, 8.6), (0.0, 15, 9.8), 52)])


SHOTS = {f.__name__: f for f in (hook, rule, fuente, piedras, panadero, abuela, menos, wapa, cola, cata, tel)}
