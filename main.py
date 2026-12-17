#!/usr/bin/env python3
"""One Image: A Friendly Robot Trying to Bake Bread.

A tiny earnest kitchen robot, dusted in flour, tiptoes on a stool to serve
a hilariously lopsided steaming croissant -- a fat laminated crescent whose
heavy right tip droops over the tray edge -- to a little breakfast table
set for someone special -- two cups, a flower vase, an empty chair waiting,
and a small hand-written tag tied to the loaf: "for you".

Pure Pillow, deterministic, no external assets. Drawn supersampled at 2x
and downscaled to exactly 1024x1024.
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFilter, ImageFont

SS = 2                 # supersample factor
W = 1024 * SS          # working canvas
OUT_SIZE = 1024

random.seed(20261217)


def s(v):
    return v * SS


def box(x0, y0, x1, y1):
    return [s(x0), s(y0), s(x1), s(y1)]


def pts(seq):
    return [(s(x), s(y)) for x, y in seq]


def font(size):
    try:
        return ImageFont.load_default(size=int(s(size)))
    except TypeError:
        return ImageFont.load_default()


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def vertical_gradient(size, top, bottom):
    img = Image.new("RGB", size, top)
    d = ImageDraw.Draw(img)
    for y in range(size[1]):
        d.line([(0, y), (size[0], y)], fill=lerp(top, bottom, y / max(1, size[1] - 1)))
    return img


def soft_ellipse(base, xy, fill, blur=18):
    """Draw a blurred translucent ellipse (shadows, glows, blush)."""
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse(box(*xy), fill=fill)
    layer = layer.filter(ImageFilter.GaussianBlur(s(blur)))
    base.alpha_composite(layer)


def soft_poly(base, seq, fill, blur=10):
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.polygon(pts(seq), fill=fill)
    layer = layer.filter(ImageFilter.GaussianBlur(s(blur)))
    base.alpha_composite(layer)


# ---------------------------------------------------------------- palette
CREAM = (255, 243, 222)
PEACH = (250, 214, 172)
WALL_LOW = (238, 183, 140)
FLOOR = (176, 116, 76)
FLOOR_D = (150, 94, 60)
WOOD = (146, 90, 54)
WOOD_L = (186, 128, 80)
TEAL = (64, 158, 158)
TEAL_D = (42, 116, 122)
TEAL_L = (128, 205, 198)
SHELL = (255, 248, 234)
SHELL_SH = (232, 214, 188)
RED = (206, 74, 64)
RED_D = (168, 52, 48)
GOLD = (222, 152, 62)
GOLD_L = (246, 190, 96)
GOLD_D = (176, 104, 38)
CRUST = (150, 80, 32)
INK = (58, 42, 38)
WHITE = (255, 255, 255)


def draw_background(img):
    d = ImageDraw.Draw(img, "RGBA")
    # warm wall gradient
    wall = vertical_gradient((W, s(780)), (255, 238, 210), WALL_LOW)
    img.paste(wall, (0, 0))
    d = ImageDraw.Draw(img, "RGBA")
    # subtle wall tiles, upper left only (keeps frame uncluttered)
    for gx in range(0, 560, 92):
        d.line([s(gx), 0, s(gx), s(470)], fill=(255, 255, 255, 18), width=s(2))
    for gy in range(40, 480, 92):
        d.line([0, s(gy), s(560), s(gy)], fill=(255, 255, 255, 18), width=s(2))
    # floor
    floor = vertical_gradient((W, W - s(780)), FLOOR, FLOOR_D)
    img.paste(floor, (0, s(780)))
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle(box(0, 772, 1024, 790), fill=(255, 240, 214, 255))
    for i, fx in enumerate(range(-200, 1200, 150)):
        d.line([s(fx), s(790), s(fx - 90), s(1024)], fill=(120, 72, 44, 90), width=s(3))
    d.line([0, s(880), s(1024), s(880)], fill=(120, 72, 44, 60), width=s(3))
    d.line([0, s(962), s(1024), s(962)], fill=(120, 72, 44, 60), width=s(3))

    # ---- window, upper right: morning light for the waiting table
    soft_ellipse(img, (600, 0, 1050, 520), (255, 214, 130, 110), blur=60)
    d = ImageDraw.Draw(img, "RGBA")
    d.rounded_rectangle(box(676, 54, 972, 430), radius=s(26), fill=(255, 252, 240, 255))
    sky = vertical_gradient((s(972 - 692), s(414 - 70)), (255, 226, 160), (255, 248, 220))
    img.paste(sky, (s(692), s(70)))
    d = ImageDraw.Draw(img, "RGBA")
    # sun + soft hills outside
    soft_ellipse(img, (838, 84, 952, 198), (255, 196, 92, 200), blur=16)
    d = ImageDraw.Draw(img, "RGBA")
    d.ellipse(box(862, 104, 930, 172), fill=(255, 205, 96, 255))
    d.pieslice(box(660, 300, 900, 470), 180, 360, fill=(196, 214, 150, 255))
    d.pieslice(box(820, 320, 1030, 480), 180, 360, fill=(170, 198, 132, 255))
    # window frame cross
    d.rectangle(box(818, 70, 834, 414), fill=(255, 252, 240, 255))
    d.rectangle(box(692, 232, 956, 248), fill=(255, 252, 240, 255))
    d.rounded_rectangle(box(676, 54, 972, 430), radius=s(26), outline=(214, 170, 128, 255), width=s(6))
    # curtains
    for cx, flip in ((676, 1), (972, -1)):
        for i in range(4):
            x = cx + flip * (6 + i * 15)
            d.rounded_rectangle(box(min(x, x + flip * 20), 54, max(x, x + flip * 20), 300 - i * 22),
                                radius=s(10), fill=(232, 120, 104, 235) if i % 2 == 0 else (216, 102, 90, 235))
    d.rectangle(box(664, 42, 984, 58), fill=WOOD + (255,))
    # sill with a tiny potted herb
    d.rounded_rectangle(box(660, 428, 988, 450), radius=s(8), fill=WOOD_L + (255,))
    d.polygon(pts([(712, 428), (756, 428), (748, 392), (720, 392)]), fill=(196, 104, 72, 255))
    for ang in (-50, -25, 0, 25, 50):
        ex = 734 + 34 * math.sin(math.radians(ang))
        ey = 392 - 40 * math.cos(math.radians(ang))
        d.line([s(734), s(394), s(ex), s(ey)], fill=(96, 160, 92, 255), width=s(5))
        d.ellipse(box(ex - 11, ey - 11, ex + 11, ey + 11), fill=(120, 186, 106, 255))

    # pale halo behind robot + loaf so the brown crust pops off the peach wall
    soft_ellipse(img, (130, 60, 760, 600), (255, 248, 226, 96), blur=52)
    d = ImageDraw.Draw(img, "RGBA")
    # light rays slanting from window toward the table / robot
    soft_poly(img, [(700, 430), (960, 430), (760, 1024), (300, 1024)], (255, 226, 160, 52), blur=26)
    soft_poly(img, [(760, 430), (900, 430), (980, 1024), (700, 1024)], (255, 232, 180, 40), blur=26)

    # oval rug under the action
    d = ImageDraw.Draw(img, "RGBA")
    d.ellipse(box(120, 856, 940, 1006), fill=(214, 120, 96, 255))
    d.ellipse(box(152, 872, 908, 992), fill=(236, 164, 128, 255))
    d.ellipse(box(196, 890, 864, 974), fill=(248, 205, 168, 255))
    for rx in range(250, 830, 72):
        d.ellipse(box(rx, 918, rx + 26, 944), outline=(214, 120, 96, 160), width=s(4))


def draw_table_and_chair(img):
    d = ImageDraw.Draw(img, "RGBA")
    # soft shadow
    soft_ellipse(img, (600, 880, 1000, 972), (90, 50, 30, 90), blur=22)
    d = ImageDraw.Draw(img, "RGBA")

    # empty chair, right side, waiting (back toward viewer-right)
    # backrest
    d.rounded_rectangle(box(898, 516, 990, 800), radius=s(30), fill=WOOD + (255,))
    d.rounded_rectangle(box(918, 542, 970, 776), radius=s(22), fill=WOOD_L + (255,))
    d.rounded_rectangle(box(932, 566, 956, 754), radius=s(12), fill=(238, 196, 150, 255))
    # heart cutout hint on chair back
    hx, hy = 944, 606
    d.ellipse(box(hx - 17, hy - 14, hx - 1, hy + 6), fill=(255, 238, 210, 255))
    d.ellipse(box(hx + 1, hy - 14, hx + 17, hy + 6), fill=(255, 238, 210, 255))
    d.polygon(pts([(hx - 16, hy), (hx + 16, hy), (hx, hy + 26)]), fill=(255, 238, 210, 255))
    # seat + legs
    d.rounded_rectangle(box(838, 782, 990, 820), radius=s(14), fill=WOOD_L + (255,))
    d.rectangle(box(856, 816, 880, 936), fill=WOOD + (255,))
    d.rectangle(box(952, 816, 976, 936), fill=WOOD + (255,))

    # table legs (behind cloth)
    d.rectangle(box(656, 730, 684, 928), fill=WOOD + (255,))
    d.rectangle(box(884, 730, 912, 928), fill=WOOD + (255,))
    # tablecloth: gingham top + scalloped skirt
    d.rounded_rectangle(box(612, 648, 958, 796), radius=s(26), fill=(255, 250, 238, 255))
    for gx in range(628, 950, 44):
        d.rectangle(box(gx, 652, gx + 20, 792), fill=(240, 150, 132, 90))
    for gy in range(664, 790, 44):
        d.rectangle(box(616, gy, 954, gy + 20), fill=(240, 150, 132, 90))
    d.rounded_rectangle(box(612, 648, 958, 796), radius=s(26), outline=(224, 160, 140, 255), width=s(4))
    for sx in range(632, 950, 52):  # scallops
        d.pieslice(box(sx - 26, 762, sx + 26, 814), 0, 180, fill=(255, 250, 238, 255))
        d.arc(box(sx - 26, 762, sx + 26, 814), 0, 180, fill=(224, 160, 140, 255), width=s(3))

    # two cups of something warm, set for two
    for cx, cy, col in ((700, 686, RED), (856, 692, TEAL)):
        d.ellipse(box(cx - 44, cy + 26, cx + 44, cy + 44), fill=(255, 255, 255, 255),
                  outline=(214, 190, 170, 255), width=s(3))          # saucer
        d.rounded_rectangle(box(cx - 34, cy - 22, cx + 34, cy + 32), radius=s(12), fill=col + (255,))
        d.ellipse(box(cx - 34, cy - 30, cx + 34, cy - 10), fill=(122, 74, 44, 255))  # coffee
        d.ellipse(box(cx - 20, cy - 26, cx + 6, cy - 16), fill=(168, 112, 70, 255))
        d.arc(box(cx + 26, cy - 14, cx + 58, cy + 22), -70, 80, fill=col + (255,), width=s(9))  # handle
        d.rounded_rectangle(box(cx - 26, cy - 8, cx - 12, cy + 24), radius=s(7), fill=(255, 255, 255, 110))
        # cup steam
        for off in (-12, 10):
            path = [(cx + off + 8 * math.sin(t / 9.0), cy - 38 - t) for t in range(0, 44, 4)]
            d.line(pts(path), fill=(255, 255, 255, 170), width=s(5), joint="curve")

    # little vase with flowers between the cups
    vx, vy = 780, 660
    d.polygon(pts([(vx - 24, vy + 58), (vx + 24, vy + 58), (vx + 14, vy), (vx - 14, vy)]),
              fill=(96, 164, 196, 255))
    d.rounded_rectangle(box(vx - 12, vy + 6, vx - 2, vy + 50), radius=s(5), fill=(255, 255, 255, 110))
    for ang, col in ((-38, (240, 120, 140)), (-14, (250, 180, 84)), (12, (240, 120, 140)), (36, (252, 240, 200))):
        ex = vx + 52 * math.sin(math.radians(ang))
        ey = vy - 56 * math.cos(math.radians(ang)) + 6
        d.line([s(vx), s(vy + 4), s(ex), s(ey)], fill=(96, 160, 92, 255), width=s(5))
        for p in range(5):
            pa = math.radians(p * 72)
            px, py = ex + 15 * math.cos(pa), ey + 15 * math.sin(pa)
            d.ellipse(box(px - 13, py - 13, px + 13, py + 13), fill=col + (255,))
        d.ellipse(box(ex - 9, ey - 9, ex + 9, ey + 9), fill=(250, 204, 92, 255))

    # empty plate waiting for the loaf, front-left of table
    d.ellipse(box(636, 724, 756, 772), fill=(255, 255, 255, 255), outline=(214, 190, 170, 255), width=s(3))
    d.ellipse(box(658, 732, 734, 764), outline=(226, 206, 188, 255), width=s(3))


def draw_stool(img):
    d = ImageDraw.Draw(img, "RGBA")
    soft_ellipse(img, (210, 920, 560, 986), (90, 50, 30, 100), blur=20)
    d = ImageDraw.Draw(img, "RGBA")
    # legs, slightly splayed, with a rung the robot is NOT using (tiptoe!)
    d.polygon(pts([(272, 848), (304, 848), (282, 958), (252, 958)]), fill=WOOD + (255,))
    d.polygon(pts([(466, 848), (498, 848), (518, 958), (488, 958)]), fill=WOOD + (255,))
    d.rounded_rectangle(box(272, 902, 500, 926), radius=s(10), fill=WOOD_L + (255,))
    # seat
    d.rounded_rectangle(box(238, 812, 532, 862), radius=s(22), fill=WOOD_L + (255,))
    d.rounded_rectangle(box(238, 812, 532, 840), radius=s(20), fill=(206, 152, 102, 255))
    for gx in range(272, 520, 62):
        d.line([s(gx), s(820), s(gx + 26), s(820)], fill=(170, 116, 72, 160), width=s(4))
    # flour footprints on the seat
    for fx, fy in ((330, 826), (428, 822)):
        d.ellipse(box(fx - 22, fy - 6, fx + 22, fy + 6), fill=(255, 255, 255, 84))


def flour_dust(d, cx, cy, spread, count, alpha=200, rmax=9, rgb=(255, 255, 255)):
    for _ in range(count):
        a = random.uniform(0, math.tau)
        r = spread * math.sqrt(random.random())
        x, y = cx + r * math.cos(a), cy + r * 0.72 * math.sin(a)
        rad = random.uniform(2.5, rmax)
        d.ellipse(box(x - rad, y - rad * 0.7, x + rad, y + rad * 0.7),
                  fill=rgb + (random.randint(alpha - 70, alpha),))


def draw_robot(img):
    d = ImageDraw.Draw(img, "RGBA")

    # ---- legs: stretched, on tiptoe on the stool
    for hip_x, foot_x in ((348, 336), (428, 440)):
        d.line([s(hip_x), s(736), s(foot_x), s(800)], fill=TEAL_D + (255,), width=s(34))
        d.line([s(hip_x - 6), s(740), s(foot_x - 6), s(796)], fill=TEAL_L + (160,), width=s(10))
        # knee joint
        d.ellipse(box((hip_x + foot_x) / 2 - 17, 756, (hip_x + foot_x) / 2 + 17, 790),
                  fill=TEAL + (255,), outline=TEAL_D + (255,), width=s(4))
        # tiptoe foot: heel up, toes gripping the seat edge
        d.polygon(pts([(foot_x - 22, 782), (foot_x + 6, 798), (foot_x + 34, 812),
                       (foot_x + 36, 826), (foot_x - 2, 826), (foot_x - 26, 802)]), fill=RED + (255,))
        d.rounded_rectangle(box(foot_x - 4, 814, foot_x + 38, 828), radius=s(7), fill=RED_D + (255,))
        d.ellipse(box(foot_x - 26, 776, foot_x - 2, 800), fill=RED_D + (255,))  # kicked-up heel

    # ---- body: rounded teal shell with gradient shading
    body = Image.new("RGBA", img.size, (0, 0, 0, 0))
    bd = ImageDraw.Draw(body)
    bd.rounded_rectangle(box(286, 548, 494, 772), radius=s(86), fill=TEAL + (255,))
    img.alpha_composite(body)
    soft_ellipse(img, (300, 556, 420, 700), (190, 240, 232, 130), blur=30)   # key light
    soft_ellipse(img, (420, 640, 510, 790), (24, 84, 92, 120), blur=30)      # shade side
    d = ImageDraw.Draw(img, "RGBA")
    d.rounded_rectangle(box(286, 548, 494, 772), radius=s(86), outline=TEAL_D + (255,), width=s(5))
    # belly panel + heart light
    d.rounded_rectangle(box(330, 640, 450, 748), radius=s(46), fill=(236, 250, 246, 235))
    hx, hy = 390, 682
    d.ellipse(box(hx - 19, hy - 16, hx - 1, hy + 8), fill=(244, 110, 110, 255))
    d.ellipse(box(hx + 1, hy - 16, hx + 19, hy + 8), fill=(244, 110, 110, 255))
    d.polygon(pts([(hx - 18, hy + 2), (hx + 18, hy + 2), (hx, hy + 30)]), fill=(244, 110, 110, 255))
    d.ellipse(box(hx - 13, hy - 12, hx - 4, hy - 4), fill=(255, 255, 255, 190))
    # rivets
    for rx, ry in ((312, 580), (468, 580), (312, 738), (468, 738)):
        d.ellipse(box(rx - 7, ry - 7, rx + 7, ry + 7), fill=TEAL_D + (255,))
        d.ellipse(box(rx - 3, ry - 4, rx + 1, ry), fill=(255, 255, 255, 200))

    # ---- apron over the body, dusted with flour
    d.polygon(pts([(330, 576), (450, 576), (470, 746), (310, 746)]), fill=(255, 252, 244, 255))
    d.polygon(pts([(330, 576), (450, 576), (458, 640), (322, 640)]), fill=(252, 240, 224, 255))
    d.line(pts([(330, 576), (310, 746)]), fill=(222, 204, 182, 255), width=s(4))
    d.line(pts([(450, 576), (470, 746)]), fill=(222, 204, 182, 255), width=s(4))
    # apron straps + bow at the side
    d.line([s(344), s(578), s(356), s(540)], fill=(255, 252, 244, 255), width=s(13))
    d.line([s(436), s(578), s(424), s(540)], fill=(255, 252, 244, 255), width=s(13))
    d.polygon(pts([(474, 640), (512, 618), (514, 652)]), fill=RED + (255,))
    d.polygon(pts([(474, 640), (510, 664), (488, 682)]), fill=RED_D + (255,))
    d.ellipse(box(464, 630, 486, 652), fill=RED_D + (255,))
    # pocket with a tiny rolling pin peeking out
    d.rounded_rectangle(box(352, 692, 428, 752), radius=s(12), fill=(252, 244, 230, 255),
                        outline=(222, 204, 182, 255), width=s(4))
    d.line(pts([(352, 712), (428, 712)]), fill=(222, 204, 182, 255), width=s(3))
    d.line([s(414), s(706), s(424), s(668)], fill=WOOD_L + (255,), width=s(9))
    d.ellipse(box(410, 640, 440, 676), fill=WOOD_L + (255,), outline=WOOD + (255,), width=s(3))
    d.ellipse(box(418, 648, 432, 668), fill=(206, 152, 102, 255))
    # little heart pin on the apron chest
    px, py = 354, 610
    d.ellipse(box(px - 15, py - 13, px + 1, py + 5), fill=RED + (255,))
    d.ellipse(box(px - 1, py - 13, px + 15, py + 5), fill=RED + (255,))
    d.polygon(pts([(px - 14, py + 1), (px + 14, py + 1), (px, py + 22)]), fill=RED + (255,))
    # flour must READ on a white apron: warm tan dust + a clear handprint
    flour_dust(d, 392, 664, 66, 30, alpha=190, rmax=7, rgb=(233, 211, 182))
    flour_dust(d, 386, 724, 54, 20, alpha=180, rmax=6, rgb=(233, 211, 182))
    flour_dust(d, 424, 596, 26, 12, alpha=200, rmax=6, rgb=(233, 211, 182))
    hx2, hy2 = 398, 648  # floury handprint slapped on the apron belly
    d.ellipse(box(hx2 - 15, hy2 - 6, hx2 + 15, hy2 + 24), fill=(238, 220, 192, 215))
    for fx2, fy2 in ((-16, -22), (-6, -28), (5, -28), (15, -20)):
        d.line([s(hx2 + fx2 * 0.6), s(hy2 - 2), s(hx2 + fx2), s(hy2 + fy2)],
               fill=(238, 220, 192, 215), width=s(9))

    # ---- arms raised high, holding the tray (drawn before tray/loaf)
    # left arm
    d.line(pts([(306, 596), (238, 486), (228, 398)]), fill=TEAL_D + (255,), width=s(36), joint="curve")
    d.line(pts([(298, 592), (234, 488), (224, 402)]), fill=TEAL_L + (150,), width=s(11), joint="curve")
    # right arm reaching toward the table
    d.line(pts([(474, 596), (556, 492), (600, 446)]), fill=TEAL_D + (255,), width=s(36), joint="curve")
    d.line(pts([(466, 592), (548, 492), (592, 450)]), fill=TEAL_L + (150,), width=s(11), joint="curve")
    for jx, jy in ((238, 486), (556, 492)):  # elbow joints
        d.ellipse(box(jx - 19, jy - 19, jx + 19, jy + 19), fill=TEAL + (255,),
                  outline=TEAL_D + (255,), width=s(4))
        d.ellipse(box(jx - 6, jy - 6, jx + 6, jy + 6), fill=TEAL_D + (255,))
    # white flour dusting that actually shows on the teal arms / body sides
    flour_dust(d, 244, 452, 30, 16, alpha=215, rmax=7)
    flour_dust(d, 548, 462, 30, 16, alpha=215, rmax=7)
    flour_dust(d, 302, 700, 24, 12, alpha=190, rmax=6)
    flour_dust(d, 482, 706, 22, 12, alpha=190, rmax=6)

    # ---- neck + head
    d.rectangle(box(362, 528, 418, 566), fill=TEAL_D + (255,))
    for ny in (538, 550):
        d.line([s(362), s(ny), s(418), s(ny)], fill=(24, 84, 92, 255), width=s(4))
    # ear caps (side dials)
    for ex in (252, 528):
        d.ellipse(box(ex - 30, 442, ex + 30, 514), fill=RED + (255,), outline=RED_D + (255,), width=s(5))
        d.ellipse(box(ex - 16, 458, ex + 16, 498), fill=(244, 140, 124, 255))
        d.ellipse(box(ex - 6, 468, ex + 6, 488), fill=RED_D + (255,))
    # head shell
    head = Image.new("RGBA", img.size, (0, 0, 0, 0))
    hd = ImageDraw.Draw(head)
    hd.rounded_rectangle(box(262, 352, 518, 556), radius=s(96), fill=SHELL + (255,))
    img.alpha_composite(head)
    soft_ellipse(img, (286, 366, 430, 480), (255, 255, 255, 170), blur=28)
    soft_ellipse(img, (430, 470, 530, 570), (216, 188, 152, 120), blur=28)
    d = ImageDraw.Draw(img, "RGBA")
    d.rounded_rectangle(box(262, 352, 518, 556), radius=s(96), outline=SHELL_SH + (255,), width=s(5))
    # face screen
    d.rounded_rectangle(box(292, 384, 488, 532), radius=s(72), fill=(52, 62, 74, 255))
    d.rounded_rectangle(box(292, 384, 488, 532), radius=s(72), outline=(36, 44, 54, 255), width=s(4))
    soft_ellipse(img, (306, 392, 430, 470), (150, 200, 220, 70), blur=22)  # screen sheen
    d = ImageDraw.Draw(img, "RGBA")

    # eyes: big, glancing up-right at the sagging side -- proud, a little anxious
    for ex in (348, 432):
        d.ellipse(box(ex - 34, 414, ex + 34, 486), fill=(255, 255, 255, 255))
        gx = ex + 8  # gaze shifted toward the drooping right lobe
        d.ellipse(box(gx - 21, 418, gx + 21, 468), fill=(84, 58, 40, 255))       # iris (gazing up)
        d.ellipse(box(gx - 21, 418, gx + 21, 446), fill=(122, 84, 52, 255))
        d.ellipse(box(gx - 12, 426, gx + 12, 458), fill=(30, 22, 20, 255))       # pupil
        d.ellipse(box(gx - 9, 424, gx + 3, 438), fill=(255, 255, 255, 255))      # main highlight
        d.ellipse(box(gx + 6, 446, gx + 13, 454), fill=(255, 255, 255, 220))     # sparkle
        d.arc(box(ex - 34, 414, ex + 34, 486), 180, 360, fill=INK + (255,), width=s(6))  # upper lid
    # asymmetric brows: right one higher -- it can SEE that side slipping
    d.arc(box(312, 398, 384, 446), 200, 330, fill=(255, 226, 180, 255), width=s(9))
    d.arc(box(396, 386, 468, 434), 210, 340, fill=(255, 226, 180, 255), width=s(10))
    # rosy cheeks on the screen
    soft_ellipse(img, (302, 478, 362, 518), (248, 130, 130, 170), blur=10)
    soft_ellipse(img, (418, 478, 478, 518), (248, 130, 130, 170), blur=10)
    d = ImageDraw.Draw(img, "RGBA")
    # small wobbly proud smile (open, holding its breath)
    d.pieslice(box(362, 478, 418, 528), 15, 165, fill=(120, 52, 48, 255))
    d.pieslice(box(374, 500, 406, 526), 0, 180, fill=(240, 128, 128, 255))  # tongue
    d.arc(box(362, 478, 418, 528), 15, 165, fill=(255, 226, 180, 255), width=s(6))
    # flour smudge across the dark face screen (reads instantly)
    flour_dust(d, 322, 504, 20, 14, alpha=200, rmax=6)
    flour_dust(d, 462, 410, 16, 10, alpha=180, rmax=5)
    # a bead of nervous sweat, plus a smaller one already flying off
    d.polygon(pts([(492, 404), (506, 432), (478, 432)]), fill=(150, 214, 240, 255))
    d.ellipse(box(478, 424, 506, 452), fill=(150, 214, 240, 255))
    d.ellipse(box(484, 428, 493, 440), fill=(255, 255, 255, 220))
    d.ellipse(box(522, 386, 540, 406), fill=(150, 214, 240, 235))
    d.line(pts([(514, 402), (500, 412)]), fill=(150, 214, 240, 180), width=s(4))

    # antenna, bent under a blob of dough + flour
    d.line(pts([(390, 356), (390, 312), (416, 292)]), fill=TEAL_D + (255,), width=s(10), joint="curve")
    d.ellipse(box(404, 272, 444, 310), fill=(250, 232, 196, 255), outline=(226, 200, 158, 255), width=s(4))
    d.ellipse(box(414, 280, 428, 292), fill=(255, 255, 255, 200))
    # chef-ish flour handprint + dust on the head shell
    flour_dust(d, 316, 384, 30, 18, alpha=220, rmax=8)
    flour_dust(d, 472, 372, 26, 14, alpha=200, rmax=7)


def draw_mitt(d, cx, cy, flip):
    """Quilted oven mitt gripping the tray edge from below."""
    # thumb on the inner side, poking up over the tray rim
    d.ellipse(box(cx + flip * 30 - 17, cy - 34, cx + flip * 30 + 17, cy + 8), fill=RED + (255,),
              outline=RED_D + (255,), width=s(4))
    # main padded body
    d.rounded_rectangle(box(cx - 37, cy - 38, cx + 37, cy + 40), radius=s(34), fill=RED + (255,))
    # quilting: two soft stitched curves, darker red
    for off in (-16, 4):
        d.arc(box(cx - 30, cy + off - 22, cx + 30, cy + off + 30), 15, 165,
              fill=(150, 44, 42, 170), width=s(4))
    d.ellipse(box(cx - 27, cy - 33, cx - 2, cy - 8), fill=(255, 255, 255, 52))  # sheen
    d.rounded_rectangle(box(cx - 37, cy - 38, cx + 37, cy + 40), radius=s(34),
                        outline=RED_D + (255,), width=s(5))
    # cream cuff band at the wrist
    d.rounded_rectangle(box(cx - 34, cy + 26, cx + 34, cy + 50), radius=s(11),
                        fill=(255, 246, 230, 255), outline=RED_D + (255,), width=s(4))
    d.line([s(cx - 34), s(cy + 38), s(cx + 34), s(cy + 38)], fill=(232, 120, 104, 255), width=s(4))
    flour_dust(d, cx, cy - 8, 26, 9, alpha=170, rmax=6)


def _croissant_spine(t):
    """Crescent spine: left tip perked up, fat middle, heavy right tip
    sagging down past the tray edge (the lopsided joke). Quadratic bezier."""
    p0, pc, p1 = (262, 306), (438, 118), (678, 372)
    x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * pc[0] + t ** 2 * p1[0]
    y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * pc[1] + t ** 2 * p1[1]
    dx = 2 * (1 - t) * (pc[0] - p0[0]) + 2 * t * (p1[0] - pc[0])
    dy = 2 * (1 - t) * (pc[1] - p0[1]) + 2 * t * (p1[1] - pc[1])
    return x, y, math.degrees(math.atan2(dy, dx))


def _croissant_radius(t):
    """Fat in the middle, tapering to pointy tips; right half baked bigger."""
    r = 16 + 86 * math.sin(math.pi * (0.06 + 0.88 * t)) ** 0.85
    if t > 0.5:
        r *= 1.0 + 0.16 * (t - 0.5) * 2
    return r


def _segment_patch(r):
    """One rolled lamination segment: a plump lobe, golden on top shading
    to deep brown underneath, with curved layer lines wrapping around it."""
    w, h = int(s(r * 1.72)), int(s(r * 2.24))
    patch = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    grad = vertical_gradient((w, h), (250, 204, 116), (146, 78, 30))
    mask = Image.new("L", (w, h), 0)
    md = ImageDraw.Draw(mask)
    md.ellipse([s(3), s(3), w - s(3), h - s(3)], fill=255)
    patch.paste(grad, (0, 0), mask)
    d = ImageDraw.Draw(patch, "RGBA")
    # lamination layers: nested arcs hugging the lobe, alternating
    # pale buttery layer / toasted layer, so the roll reads at a glance
    for i, frac in enumerate((0.86, 0.68, 0.50, 0.33)):
        inset_x = w * (1 - frac) / 2
        inset_y = h * (1 - frac) / 2
        col = (253, 230, 178, 150) if i % 2 == 0 else (168, 96, 38, 130)
        d.arc([inset_x, inset_y, w - inset_x, h - inset_y], 195, 345,
              fill=col, width=max(2, int(s(r * 0.075))))
        d.arc([inset_x, inset_y, w - inset_x, h - inset_y], 25, 155,
              fill=(132, 70, 28, 95), width=max(2, int(s(r * 0.055))))
    # glossy egg-wash highlight down the upper-left of the lobe
    hl = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    hd = ImageDraw.Draw(hl)
    hd.ellipse([w * 0.16, h * 0.06, w * 0.62, h * 0.42], fill=(255, 240, 200, 150))
    hl = hl.filter(ImageFilter.GaussianBlur(s(7)))
    patch.alpha_composite(hl)
    d = ImageDraw.Draw(patch, "RGBA")
    # flaky toasted speckles
    for _ in range(int(r * 0.55)):
        a = random.uniform(0, math.tau)
        rr = math.sqrt(random.random()) * 0.88
        x = w / 2 + rr * (w / 2 - s(5)) * math.cos(a)
        y = h / 2 + rr * (h / 2 - s(5)) * math.sin(a)
        fr = random.uniform(s(1.6), s(4.2))
        col = random.choice([(186, 110, 40, 175), (252, 216, 140, 180), (150, 82, 32, 165)])
        d.ellipse([x - fr, y - fr * 0.55, x + fr, y + fr * 0.55], fill=col)
    # dark crust rim so each segment separates from its neighbour
    d.ellipse([s(3), s(3), w - s(3), h - s(3)], outline=(122, 62, 24, 215),
              width=max(2, int(s(r * 0.06))))
    return patch


def draw_croissant(img, only=None, extras=True):
    """The lopsided croissant: nine rolled segments along a crescent spine,
    drawn tip-to-centre so the fat middle lobe overlaps its neighbours.
    The heavy right tip droops over the tray edge -- those last segments
    are drawn again in front of the tray via `only`."""
    ts = [0.02, 0.13, 0.25, 0.37, 0.49, 0.61, 0.73, 0.85, 0.97]
    order = sorted(range(len(ts)), key=lambda i: abs(ts[i] - 0.52), reverse=True)
    if only is not None:
        order = [i for i in order if i in only]
    # soft contact shadow under the whole crescent first
    if extras:
        soft_ellipse(img, (240, 300, 720, 440), (120, 66, 30, 70), blur=24)
    for i in order:
        t = ts[i]
        x, y, ang = _croissant_spine(t)
        r = _croissant_radius(t)
        patch = _segment_patch(r)
        # lobe's long axis sits across the spine; PIL rotates counter-
        # clockwise, canvas angles run clockwise, hence the sign flip
        patch = patch.rotate(-(ang + 90) + 90, resample=Image.BICUBIC, expand=True)
        img.alpha_composite(patch, (int(s(x) - patch.width / 2),
                                    int(s(y) - patch.height / 2)))
    d = ImageDraw.Draw(img, "RGBA")
    # deep crease shadows between segments (the gaps in the roll)
    creases = (0.075, 0.19, 0.31, 0.43, 0.55, 0.67, 0.79, 0.91)
    if only is not None and min(only) >= 7:
        creases = tuple(t for t in creases if t >= 0.79)
    for t in creases:
        x, y, ang = _croissant_spine(t)
        r = _croissant_radius(t)
        perp = math.radians(ang + 90)
        x0, y0 = x - r * 0.80 * math.cos(perp), y - r * 0.80 * math.sin(perp)
        x1, y1 = x + r * 0.80 * math.cos(perp), y + r * 0.80 * math.sin(perp)
        mx, my = x + r * 0.20 * math.cos(math.radians(ang)), y + r * 0.20 * math.sin(math.radians(ang))
        curve = [((1 - u) ** 2 * x0 + 2 * (1 - u) * u * mx + u ** 2 * x1,
                  (1 - u) ** 2 * y0 + 2 * (1 - u) * u * my + u ** 2 * y1)
                 for u in [i / 16 for i in range(17)]]
        d.line(pts(curve), fill=(116, 58, 22, 95), width=s(4), joint="curve")
    # pointy curled tips: little tapered tails flicking off each end
    for t, flip in ((0.0, -1), (1.0, 1)) if extras else ((1.0, 1),):
        x, y, ang = _croissant_spine(t)
        rad = math.radians(ang)
        tip_x = x + flip * 34 * math.cos(rad) + (8 if flip < 0 else 12)
        tip_y = y + flip * 34 * math.sin(rad) + (-20 if flip < 0 else 22)
        for wdt, col in ((17, GOLD_D), (11, GOLD), (5, GOLD_L)):
            d.line(pts([(x, y), ((x + tip_x) / 2, (y + tip_y) / 2 - 8), (tip_x, tip_y)]),
                   fill=col + (255,), width=s(wdt), joint="curve")
    # light flour dusting, mostly on the fat middle (it IS fresh from a
    # floury robot, after all) -- kept sparse so the lamination still reads
    if extras:
        flour_dust(d, 452, 176, 92, 20, alpha=150, rmax=7)
        flour_dust(d, 580, 240, 64, 12, alpha=130, rmax=6)


def draw_tray_and_loaf(img):
    d = ImageDraw.Draw(img, "RGBA")
    # shadow of tray+loaf cast onto robot head / wall
    soft_ellipse(img, (250, 330, 640, 430), (120, 70, 40, 60), blur=26)
    d = ImageDraw.Draw(img, "RGBA")

    # ---- the hilariously lopsided croissant, heavy tip drooping
    # (last two segments held back: they hang in FRONT of the tray edge)
    draw_croissant(img, only=set(range(7)))
    d = ImageDraw.Draw(img, "RGBA")

    # ---- tray under the loaf, tipping harder toward the heavy side
    d.polygon(pts([(202, 334), (690, 400), (656, 438), (236, 372)]), fill=(196, 204, 212, 255))
    d.polygon(pts([(202, 334), (690, 400), (678, 414), (216, 350)]), fill=(232, 238, 244, 255))
    d.line(pts([(202, 334), (690, 400)]), fill=(150, 160, 172, 255), width=s(5))
    d.line(pts([(236, 372), (656, 438)]), fill=(140, 150, 162, 255), width=s(5))
    flour_dust(d, 340, 340, 54, 12, alpha=190, rmax=6)

    # wobble arcs at both tray ends: this thing is NOT stable
    for bx, by, a0, a1 in ((168, 306, 118, 205), (158, 296, 122, 200)):
        d.arc(box(bx, by, bx + 76, by + 76), a0, a1, fill=(140, 96, 62, 130), width=s(5))

    # mitts gripping both tray ends (over tray, under nothing else)
    draw_mitt(d, 224, 356, flip=1)
    draw_mitt(d, 606, 426, flip=-1)

    # heavy right end of the croissant spilling over the tray edge, in front
    draw_croissant(img, only={7, 8}, extras=False)
    d = ImageDraw.Draw(img, "RGBA")

    # crumbs escaping off the high side, mid-fall
    for cx2, cy2, r2 in ((176, 428, 7), (158, 466, 5), (188, 492, 6), (166, 528, 4)):
        d.line(pts([(cx2, cy2 - 26), (cx2 - 3, cy2 - 12)]), fill=(170, 110, 60, 150), width=s(4))
        d.ellipse(box(cx2 - r2, cy2 - r2 * 0.75, cx2 + r2, cy2 + r2 * 0.75),
                  fill=(196, 128, 58, 255), outline=CRUST + (255,), width=s(2))

    # ---- steam curls: softer, thinner, S-curved, rooted on the crust
    for sx, sy, phase, hgt in ((352, 168, 0.0, 104), (466, 128, 1.6, 120), (584, 196, 3.1, 104)):
        for wdt, alpha in ((10, 26), (5, 52)):
            path = [(sx + 17 * math.sin(phase + t / 22.0), sy - t) for t in range(0, hgt, 5)]
            d.line(pts(path), fill=(255, 255, 255, alpha), width=s(wdt), joint="curve")

    # ---- little tag tied to the loaf: "for you"
    # string from loaf's right side
    d.line(pts([(664, 392), (682, 408), (694, 418)]), fill=(150, 104, 64, 255), width=s(4), joint="curve")
    tag = Image.new("RGBA", (s(190), s(120)), (0, 0, 0, 0))
    td = ImageDraw.Draw(tag)
    td.rounded_rectangle([s(6), s(6), s(184), s(114)], radius=s(16), fill=(255, 250, 236, 255),
                         outline=(206, 164, 116, 255), width=s(4))
    td.ellipse([s(16), s(48), s(40), s(72)], outline=(206, 164, 116, 255), width=s(4))
    td.text((s(52), s(34)), "for you", font=font(40), fill=(146, 84, 52, 255))
    # tiny heart after the words
    hx, hy = s(158), s(86)
    td.ellipse([hx - s(11), hy - s(10), hx, hy + s(4)], fill=(232, 96, 96, 255))
    td.ellipse([hx, hy - s(10), hx + s(11), hy + s(4)], fill=(232, 96, 96, 255))
    td.polygon([(hx - s(10), hy), (hx + s(10), hy), (hx, hy + s(16))], fill=(232, 96, 96, 255))
    tag = tag.rotate(14, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(tag, (s(676), s(396)))


def draw_foreground(img):
    d = ImageDraw.Draw(img, "RGBA")
    # flour puffs drifting in the morning light
    for _ in range(24):
        x = random.uniform(120, 760)
        y = random.uniform(120, 760)
        r = random.uniform(1.6, 4)
        d.ellipse(box(x - r, y - r, x + r, y + r), fill=(255, 255, 255, random.randint(36, 96)))
    # a dusting of flour on the floor + tiny footprints trailing from the left
    flour_dust(d, 330, 948, 120, 16, alpha=110, rmax=8)
    for fx, fy in ((128, 946), (176, 928), (222, 944)):
        d.ellipse(box(fx - 18, fy - 6, fx + 18, fy + 6), fill=(255, 255, 255, 70))
    # gentle vignette to keep focus on robot + loaf
    vig = Image.new("RGBA", img.size, (0, 0, 0, 0))
    vd = ImageDraw.Draw(vig)
    vd.ellipse(box(-260, -200, 1284, 1224), fill=(0, 0, 0, 0))
    # draw dark corners then blur: use inverted approach
    corners = Image.new("RGBA", img.size, (84, 44, 24, 110))
    mask = Image.new("L", img.size, 0)
    md = ImageDraw.Draw(mask)
    md.ellipse(box(-180, -140, 1204, 1164), fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(s(90)))
    img.paste(corners, (0, 0), Image.eval(mask, lambda v: 255 - v))


def render():
    img = Image.new("RGBA", (W, W), CREAM + (255,))
    draw_background(img)
    draw_table_and_chair(img)
    draw_stool(img)
    draw_robot(img)
    draw_tray_and_loaf(img)
    draw_foreground(img)
    return img.convert("RGB").resize((OUT_SIZE, OUT_SIZE), Image.LANCZOS)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    render().save(out_path, "PNG", optimize=True)
    print(out_path)


if __name__ == "__main__":
    main()
