#!/usr/bin/env python3
"""desp-sprites@1 - deterministic pixel-rig generator for the
Desperado hero (the Adler heir), art Stage 1.

Draws every frame from a part rig (polygons + thick polyline
limbs) in a fixed palette, adds a 1px outline pass, and writes
individual PNG frames + gun sprites. No antialiasing anywhere:
every pixel is a palette colour or the outline colour (checked
at the end - a stray colour fails the run).

Identity authority: repo assets/portraits/heir.png + stand
master sfw-91941dbd3f9a (long straight black hair, cream rim
streak, warm tan skin, rust-brown long coat with gold trim,
cream wrap tunic, dark pants, brown boots).

Canvas contract (docs/art/STYLE.md): 64x64, facing +x, ground
line y=58, body centre x=32. Player origin maps to canvas
(32, 34) when the sprite node sits at (0, -2).
"""
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFilter

W = H = 64
GROUND = 58
CX = 32

PAL = {
    "OUTLINE": (25, 16, 8),
    "HAIR": (20, 16, 15),
    "HAIR_LT": (58, 44, 40),
    "HAIR_HI": (233, 220, 195),
    "SKIN": (224, 161, 115),
    "SKIN_SH": (196, 127, 78),
    "SKIN_LT": (242, 192, 150),
    "EYE": (184, 92, 30),
    "COAT": (105, 55, 42),
    "COAT_LT": (138, 81, 56),
    "COAT_DK": (66, 35, 26),
    "COAT_IN": (46, 26, 18),
    "TUNIC": (232, 220, 196),
    "TUNIC_SH": (201, 178, 142),
    "GOLD": (217, 158, 64),
    "GOLD_LT": (242, 192, 99),
    "PANTS": (38, 32, 43),
    "PANTS_LT": (58, 52, 66),
    "BOOT": (94, 58, 38),
    "BOOT_DK": (58, 36, 21),
    "GUN": (38, 36, 44),
    "GUN_LT": (74, 70, 84),
    "FLASH": (255, 233, 168),
    "FLASH_SIL": (255, 243, 214),
    "FLASH_CORE": (255, 255, 240),
    "VEN": (235, 92, 56),
    "TRU": (89, 184, 242),
    "FRE": (115, 224, 133),
    "SATCHEL": (122, 79, 48),
}
ALLOWED = set(PAL.values()) | {(0, 0, 0, 0)}


def rot(pt, pivot, deg):
    a = math.radians(deg)
    x, y = pt[0] - pivot[0], pt[1] - pivot[1]
    return (pivot[0] + x * math.cos(a) - y * math.sin(a),
            pivot[1] + x * math.sin(a) + y * math.cos(a))


def move(pts, dx, dy):
    return [(x + dx, y + dy) for (x, y) in pts]


def poly(draw, pts, color):
    draw.polygon(pts, fill=PAL[color] + (255,))


def limb(draw, joints, width, color):
    c = PAL[color] + (255,)
    draw.line(joints, fill=c, width=width, joint="curve")
    r = width / 2.0
    for (x, y) in joints:
        draw.ellipse([x - r, y - r, x + r, y + r], fill=c)


def boot(draw, ankle, toe_dx, color="BOOT"):
    ax, ay = ankle
    pts = [(ax - 3, ay - 4), (ax + 3, ay - 4), (ax + 3, ay - 1),
           (ax + 3 + toe_dx, ay - 1), (ax + 3 + toe_dx, ay + 1),
           (ax - 3, ay + 1)]
    poly(draw, pts, color)
    poly(draw, [(ax - 3, ay), (ax + 3 + toe_dx, ay),
                (ax + 3 + toe_dx, ay + 1), (ax - 3, ay + 1)],
         "BOOT_DK")


class Pose:
    """One frame's rig parameters. Defaults = standing idle."""

    def __init__(self, **kw):
        self.dx = 0.0          # root translate
        self.dy = 0.0
        self.rot = 0.0         # root rotation about (32, 46)
        self.squash = 1.0      # vertical squash about ground
        self.hip = (31.0, 38.0)
        self.lean = 2.0        # shoulder offset x from hip
        self.head = (34.0, 10.0)
        self.hair_stream = 0.0  # 0 hang, 1 full back-stream
        self.hair_sway = 0.0
        self.tail_flare = 0.0   # coat hem pushed back (+x is fwd)
        self.tail_lift = 0.0    # coat hem raised
        self.leg_near = ((36.0, 48.0), (37.0, 57.0))
        self.leg_far = ((28.0, 48.0), (27.0, 57.0))
        self.arm_far = ((25.0, 30.0), (28.0, 36.0))
        self.flash = False
        self.smear = 0.0        # horizontal stretch (shift smear)
        for k, v in kw.items():
            setattr(self, k, v)


def render(p: Pose) -> Image.Image:
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    hx, hy = p.hip
    hcx, hcy = p.head
    sh = (hx + p.lean, hy - 19)          # shoulder centre
    stream = p.hair_stream

    # --- hair back mass (behind everything) ---
    hair_top = (hcx - 4, hcy - 5)
    hair_end_y = hy + 6 + stream * -6
    hair_end_x = hcx - 8 - stream * 10 + p.hair_sway
    hair_pts = [
        (hcx - 5, hcy - 4),
        (hcx + 3, hcy - 6),
        (hcx + 1, hcy + 2),
        (hair_end_x + 4, hair_end_y),
        (hair_end_x, hair_end_y + 3),
        (hair_end_x - 2, hcy + 4),
    ]
    poly(d, hair_pts, "HAIR")
    # cream rim streak: 1px along the back edge of the hair mass
    d.line([(hair_end_x + 1, hcy + 3), (hair_end_x + 3, hair_end_y)],
           fill=PAL["HAIR_HI"] + (255,), width=1)

    # --- far leg ---
    (fk, ff) = p.leg_far
    limb(d, [(hx - 2, hy), fk, ff], 5, "PANTS")
    boot(d, ff, 2, "BOOT_DK")

    # --- satchel at the back hip (skirt overlaps its base) ---
    poly(d, [(hx - 10, hy - 3), (hx - 5, hy - 3),
             (hx - 5, hy + 2), (hx - 10, hy + 2)], "SATCHEL")

    # --- coat skirt (back mass only: waist to hem, flares back).
    # The front of the coat hangs open (the masters' cut): legs and
    # the cream tunic panel show through the opening. ---
    hem_y = min(GROUND, hy + 17 - p.tail_lift)
    skirt = [
        (hx - 8, hy - 3), (hx + 2, hy - 3),
        (hx + 1, hem_y - 4), (hx - 2, hem_y),
        (hx - 6 - p.tail_flare, hem_y),
        (hx - 10 - p.tail_flare, hem_y - 5),
    ]
    poly(d, skirt, "COAT_DK")
    # lining slash at the back hem
    poly(d, [(hx - 9 - p.tail_flare, hem_y - 5),
             (hx - 6 - p.tail_flare, hem_y),
             (hx - 2 - p.tail_flare, hem_y),
             (hx - 4 - p.tail_flare, hem_y - 5)], "COAT_IN")
    # gold hem trim
    d.line([(hx - 6 - p.tail_flare, hem_y - 1), (hx - 2, hem_y - 1)],
           fill=PAL["GOLD"] + (255,), width=1)

    # --- torso (coat over wrap tunic) ---
    torso = [
        (hx - 7, hy - 1), (hx + 7, hy - 1),
        (sh[0] + 6, sh[1]), (sh[0] - 6, sh[1]),
    ]
    poly(d, torso, "COAT")
    # light on the chest/front edge
    poly(d, [(hx + 4, hy - 1), (hx + 7, hy - 1),
             (sh[0] + 6, sh[1]), (sh[0] + 3, sh[1])], "COAT_LT")
    # cream wrap tunic V at the chest
    poly(d, [(sh[0] - 3, sh[1] + 1), (sh[0] + 4, sh[1] + 1),
             (sh[0] + 1, sh[1] + 9)], "TUNIC")
    poly(d, [(sh[0] - 3, sh[1] + 1), (sh[0] + 1, sh[1] + 9),
             (sh[0] - 1, sh[1] + 9)], "TUNIC_SH")
    # diagonal strap across the chest
    d.line([(sh[0] + 4, sh[1] + 2), (hx - 4, hy - 3)],
           fill=PAL["BOOT_DK"] + (255,), width=2)
    # belt
    d.line([(hx - 7, hy - 2), (hx + 7, hy - 2)],
           fill=PAL["BOOT_DK"] + (255,), width=2)
    poly(d, [(hx + 1, hy - 3), (hx + 4, hy - 3),
             (hx + 4, hy - 1), (hx + 1, hy - 1)], "GOLD")
    # collar + gold clasp
    poly(d, [(sh[0] - 5, sh[1] - 1), (sh[0] + 5, sh[1] - 1),
             (sh[0] + 4, sh[1] + 2), (sh[0] - 4, sh[1] + 2)],
         "COAT_DK")
    poly(d, [(sh[0] + 2, sh[1]), (sh[0] + 4, sh[1]),
             (sh[0] + 4, sh[1] + 2), (sh[0] + 2, sh[1] + 2)],
         "GOLD_LT")

    # --- near leg ---
    (nk, nf) = p.leg_near
    limb(d, [(hx + 1, hy), nk, nf], 5, "PANTS_LT")
    # redraw in base pants with a light front edge
    limb(d, [(hx + 1, hy), nk, nf], 5, "PANTS")
    d.line([(hx + 2, hy), (nk[0] + 1, nk[1]), (nf[0] + 1, nf[1] - 2)],
           fill=PAL["PANTS_LT"] + (255,), width=1)
    boot(d, nf, 3)

    # --- cream tunic front panel (hangs below the coat opening,
    # the masters' signature) + the coat's front flap beside it ---
    panel_top = hy + 3
    panel_bot = min(GROUND - 4, hy + 12)
    poly(d, [(hx + 1, panel_top), (hx + 5, panel_top),
             (hx + 4, panel_bot), (hx + 2, panel_bot)], "TUNIC")
    d.line([(hx + 2, panel_bot - 1), (hx + 4, panel_bot - 1)],
           fill=PAL["GOLD"] + (255,), width=1)
    poly(d, [(hx + 6, hy - 1), (hx + 9, hy - 1),
             (hx + 8, hem_y - 6), (hx + 6, hem_y - 8)], "COAT")

    # --- far arm (tucked, behind the gun arm) ---
    (ae, ah) = p.arm_far
    limb(d, [sh, ae, ah], 4, "COAT_DK")
    d.ellipse([ah[0] - 2, ah[1] - 2, ah[0] + 2, ah[1] + 2],
              fill=PAL["SKIN_SH"] + (255,))

    # --- head (chunky: 11 wide, 13 tall) ---
    face = [(hcx - 5, hcy - 6), (hcx + 6, hcy - 6), (hcx + 6, hcy + 3),
            (hcx + 4, hcy + 7), (hcx - 2, hcy + 7), (hcx - 5, hcy + 2)]
    poly(d, face, "SKIN")
    poly(d, [(hcx + 4, hcy + 1), (hcx + 6, hcy + 1),
             (hcx + 6, hcy + 3), (hcx + 4, hcy + 7)], "SKIN_SH")
    # cheek light + jaw shadow
    poly(d, [(hcx + 1, hcy + 2), (hcx + 3, hcy + 2),
             (hcx + 3, hcy + 4), (hcx + 1, hcy + 4)], "SKIN_LT")
    d.line([(hcx - 2, hcy + 6), (hcx + 4, hcy + 6)],
           fill=PAL["SKIN_SH"] + (255,), width=1)
    # brow + amber eye (2px, forward)
    d.line([(hcx + 2, hcy - 1), (hcx + 5, hcy - 1)],
           fill=PAL["HAIR"] + (255,), width=1)
    d.point((hcx + 3, hcy + 1), fill=PAL["EYE"] + (255,))
    d.point((hcx + 4, hcy + 1), fill=PAL["EYE"] + (255,))
    # hair cap + front strand
    cap = [(hcx - 7, hcy - 2), (hcx - 7, hcy - 7), (hcx - 1, hcy - 8),
           (hcx + 6, hcy - 7), (hcx + 7, hcy - 2), (hcx + 4, hcy - 3),
           (hcx + 1, hcy - 6), (hcx - 4, hcy - 5)]
    poly(d, cap, "HAIR")
    strand = [(hcx - 6, hcy - 3), (hcx - 4, hcy - 3),
              (hcx - 4, hcy + 10), (hcx - 6, hcy + 12)]
    poly(d, strand, "HAIR")
    d.line([(hcx - 6, hcy - 2), (hcx - 6, hcy + 10)],
           fill=PAL["HAIR_HI"] + (255,), width=1)
    # top sheen
    d.line([(hcx - 3, hcy - 7), (hcx + 2, hcy - 7)],
           fill=PAL["HAIR_LT"] + (255,), width=1)

    if p.flash:
        # shift-snap flash: whole silhouette in hot gold-white
        alpha = img.split()[3]
        flash_img = Image.new("RGBA", (W, H), (255, 243, 214, 0))
        flash_img.putalpha(alpha)
        img = flash_img
        d = ImageDraw.Draw(img)

    # --- root transform: squash, rotate, translate ---
    if p.squash != 1.0:
        nh = max(1, int(H * p.squash))
        img = img.resize((W, nh), Image.NEAREST)
        canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        canvas.paste(img, (0, H - nh), img)
        img = canvas
    if p.smear > 0.0:
        nw = int(W * (1.0 + p.smear))
        img2 = img.resize((nw, H), Image.NEAREST)
        canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        canvas.paste(img2, (-int(p.smear * 20), 0), img2)
        img = canvas
    if p.rot != 0.0:
        img = img.rotate(p.rot, resample=Image.NEAREST,
                         center=(32, 46))
    if p.dx != 0.0 or p.dy != 0.0:
        canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        canvas.paste(img, (int(p.dx), int(p.dy)), img)
        img = canvas

    # --- outline pass: dilate alpha, lay outline colour beneath ---
    alpha = img.split()[3]
    dil = alpha.filter(ImageFilter.MaxFilter(3))
    base = Image.new("RGBA", (W, H), PAL["OUTLINE"] + (0,))
    base.putalpha(dil)
    out = Image.alpha_composite(base, img)
    return out


def gun(form: str) -> Image.Image:
    """Gun sprite pointing +x; grip at canvas (4, 10); canvas 56x20."""
    img = Image.new("RGBA", (56, 20), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    fc = PAL[form] + (255,)
    if form == "VEN":      # twin-barrel gatling pistol, length ~26
        poly(d, [(2, 7), (12, 6), (12, 13), (3, 13)], "GUN")
        d.line([(11, 8), (27, 8)], fill=PAL["GUN_LT"] + (255,), width=3)
        d.line([(11, 11), (27, 11)], fill=PAL["GUN"] + (255,), width=3)
        d.line([(25, 7), (25, 13)], fill=fc, width=2)
    elif form == "TRU":    # long rifle, length ~38
        poly(d, [(2, 7), (13, 6), (13, 12), (3, 13)], "GUN")
        d.line([(12, 9), (41, 9)], fill=PAL["GUN"] + (255,), width=3)
        d.line([(12, 8), (41, 8)], fill=PAL["GUN_LT"] + (255,), width=1)
        poly(d, [(18, 4), (24, 4), (24, 7), (18, 7)], "GUN_LT")
        d.line([(39, 7), (39, 11)], fill=fc, width=2)
    else:                  # FRE scattergun, flared muzzle, length ~28
        poly(d, [(2, 7), (12, 6), (12, 13), (3, 13)], "GUN")
        poly(d, [(12, 8), (26, 6), (29, 7), (29, 12), (26, 13),
                 (12, 11)], "GUN")
        d.line([(12, 8), (27, 7)], fill=PAL["GUN_LT"] + (255,), width=1)
        d.line([(28, 7), (28, 12)], fill=fc, width=2)
    # hand grip hint
    poly(d, [(3, 10), (7, 10), (7, 14), (3, 14)], "SKIN_SH")
    alpha = img.split()[3]
    dil = alpha.filter(ImageFilter.MaxFilter(3))
    base = Image.new("RGBA", (56, 20), PAL["OUTLINE"] + (0,))
    base.putalpha(dil)
    return Image.alpha_composite(base, img)


def muzzle() -> Image.Image:
    img = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    star = [(8, 0), (10, 5), (16, 6), (11, 9), (14, 14), (9, 11),
            (7, 16), (5, 11), (0, 13), (4, 9), (1, 4), (6, 6)]
    poly(d, star, "FLASH")
    d.ellipse([6, 6, 10, 10], fill=PAL["FLASH_CORE"] + (255,))
    return img


# ------------------------------------------------------------------
# Pose tables. Acting notes (sprite-acting skill): primary first,
# one anticipation per action, secondary (hair/coat) lags the body,
# ambient breathe layered under everything.
# ------------------------------------------------------------------

def idle_frames():
    out = []
    for i, (dy, sway) in enumerate([(0, 0), (0, 0.5), (1, 1), (1, 0.5),
                                    (0, 0), (0, -0.5)]):
        out.append(Pose(dy=dy, hip=(31, 38 + dy), head=(34, 10 + dy),
                        hair_sway=sway, tail_flare=sway * 0.5))
    return out


def run_frames():
    # Parametric stride: feet ride an ellipse; knees lead the feet.
    out = []
    n = 10
    for i in range(n):
        ph = i / n
        bob = -abs(math.sin(ph * math.tau)) * 2.0
        hip = (31, 37 + bob)
        feet = []
        for off in (0.0, 0.5):
            a = (ph + off) * math.tau
            fx = 31 + math.cos(a) * 17
            fy = GROUND - 1 - max(0.0, math.sin(a)) * 11 + bob * 0.4
            kx = (hip[0] + fx) / 2 + 5
            ky = (hip[1] + fy) / 2 + 3
            feet.append(((kx, ky), (fx, fy)))
        # far arm swings against the near leg
        swing = math.sin(ph * math.tau) * 5
        out.append(Pose(
            hip=hip, lean=7, head=(37, 9 + bob),
            rot=math.sin(ph * math.tau) * 2.0,
            hair_stream=0.9, hair_sway=-1,
            tail_flare=6, tail_lift=3,
            leg_near=feet[0], leg_far=feet[1],
            arm_far=((27 + swing * 0.4, 29), (24 + swing, 25))))
    return out


def aim_up_frames():
    return [
        Pose(lean=-2, head=(33, 8),
             leg_near=((39, 48), (41, 57)), leg_far=((26, 48), (23, 57)),
             arm_far=((24, 29), (27, 34))),
        Pose(lean=-2, head=(33, 9),
             leg_near=((39, 48), (41, 57)), leg_far=((26, 48), (23, 57)),
             arm_far=((24, 29), (27, 34))),
    ]


def crouch_frames():
    base = dict(hip=(30, 47), lean=6, head=(35, 21),
                leg_near=((45, 51), (43, 57)),
                leg_far=((27, 52), (23, 57)),
                tail_flare=9, tail_lift=0,
                arm_far=((26, 38), (30, 44)))
    return [Pose(**base), Pose(dy=1, hip=(30, 48), head=(35, 22),
                               **{k: v for k, v in base.items()
                                  if k not in ("hip", "head")}),
            Pose(**base), Pose(dy=1, hip=(30, 48), head=(35, 22),
                               **{k: v for k, v in base.items()
                                  if k not in ("hip", "head")})]


def jump_frames():
    return [
        Pose(hip=(31, 34), lean=5, head=(35, 7),
             leg_near=((41, 43), (39, 51)), leg_far=((29, 45), (27, 50)),
             tail_lift=2, arm_far=((24, 27), (21, 22))),
        Pose(hip=(31, 33), lean=3, head=(34, 6),
             leg_near=((42, 44), (44, 50)), leg_far=((28, 46), (25, 52)),
             tail_lift=4, hair_stream=0.3,
             arm_far=((24, 27), (22, 24))),
        Pose(hip=(31, 36), lean=4, head=(34, 8),
             leg_near=((38, 47), (37, 55)), leg_far=((27, 48), (26, 53)),
             tail_lift=5, hair_stream=0.2,
             arm_far=((25, 29), (23, 26))),
    ]


def shoot_frames():
    return [Pose(dx=-1, lean=1, head=(33, 10), tail_flare=2),
            Pose()]


def shoot_up_frames():
    a = aim_up_frames()
    return [Pose(lean=-2, head=(33, 9), dy=1,
                 leg_near=((39, 48), (41, 57)),
                 leg_far=((26, 48), (23, 57)),
                 arm_far=((24, 29), (27, 34))), a[1]]


def dodge_frames():
    # One deep-tuck pose rotated about (32, 44): the silhouette
    # stays inside r~22 of the pivot, so no frame clips.
    tuck = dict(hip=(31, 42), lean=9, head=(37, 25),
                leg_near=((41, 47), (35, 51)),
                leg_far=((30, 48), (27, 51)),
                tail_flare=5, tail_lift=2,
                arm_far=((28, 40), (33, 45)))
    return [
        Pose(squash=0.92, hip=(31, 41), lean=6, head=(35, 13),
             leg_near=((39, 49), (40, 57)), leg_far=((27, 49), (25, 57))),
        Pose(rot=-52, dy=-1, **tuck),
        Pose(rot=-128, dy=-2, **tuck),
        Pose(rot=-205, dy=-2, **tuck),
        Pose(rot=-282, dy=-1, **tuck),
        Pose(rot=-345, dy=0, hip=(31, 39), lean=5, head=(35, 12),
             leg_near=((38, 48), (39, 56)), leg_far=((27, 48), (25, 56)),
             tail_flare=3),
    ]


def shift_frames():
    return [
        Pose(squash=0.92, hip=(31, 40), head=(34, 12), lean=4,
             leg_near=((38, 49), (39, 57)), leg_far=((27, 49), (25, 57))),
        Pose(lean=6, head=(35, 9), tail_flare=8, hair_stream=0.6,
             leg_near=((39, 48), (42, 57)), leg_far=((26, 48), (22, 57)),
             arm_far=((23, 28), (19, 24))),
        Pose(flash=True, lean=6, head=(35, 9), tail_flare=8,
             hair_stream=0.6,
             leg_near=((39, 48), (42, 57)), leg_far=((26, 48), (22, 57)),
             arm_far=((23, 28), (19, 24))),
        Pose(smear=0.35, lean=6, head=(35, 9), tail_flare=9,
             hair_stream=0.8,
             leg_near=((39, 48), (42, 57)), leg_far=((26, 48), (22, 57)),
             arm_far=((23, 28), (19, 24))),
        Pose(squash=1.03, lean=3, head=(34, 9)),
        Pose(),
    ]


def hurt_frames():
    return [
        Pose(dx=-2, rot=4, lean=-4, head=(31, 9), tail_flare=5,
             hair_stream=0.3,
             leg_near=((37, 48), (39, 57)), leg_far=((26, 48), (24, 57)),
             arm_far=((24, 28), (20, 25))),
        Pose(dx=-1, lean=-1, head=(33, 10), tail_flare=2),
    ]


def death_frames():
    lying = Pose(rot=-84, dx=-3, hip=(31, 38), lean=2, head=(34, 10),
                 tail_flare=3)
    return [
        Pose(rot=5, lean=-5, head=(31, 9), tail_flare=4,
             arm_far=((24, 27), (19, 21)),
             leg_near=((36, 48), (36, 57)), leg_far=((28, 48), (27, 57))),
        Pose(hip=(31, 44), head=(33, 16), lean=0, squash=0.95,
             leg_near=((38, 52), (39, 57)), leg_far=((26, 52), (24, 57)),
             tail_flare=2),
        Pose(rot=-38, dy=-1, hip=(31, 40), head=(35, 13),
             leg_near=((38, 48), (37, 53)), leg_far=((28, 48), (26, 52)),
             tail_flare=4),
        Pose(rot=-68, dy=0, hip=(31, 39), head=(35, 12),
             leg_near=((37, 47), (36, 52)), leg_far=((28, 47), (26, 51)),
             tail_flare=4),
        lying,
        Pose(rot=-84, dx=-3, hip=(31, 38), lean=2, head=(34, 10),
             tail_flare=4, hair_sway=1),
    ]


ANIMS = [
    ("idle", idle_frames(), 8, True),
    ("run", run_frames(), 16, True),
    ("aim_up", aim_up_frames(), 6, True),
    ("crouch", crouch_frames(), 6, True),
    ("jump", jump_frames(), 12, False),
    ("shoot", shoot_frames(), 24, False),
    ("shoot_up", shoot_up_frames(), 24, False),
    ("dodge", dodge_frames(), 20, False),
    ("shift", shift_frames(), 20, False),
    ("hurt", hurt_frames(), 12, False),
    ("death", death_frames(), 10, False),
]


def main(out_dir):
    frames_dir = os.path.join(out_dir, "frames")
    os.makedirs(frames_dir, exist_ok=True)
    manifest = []
    strays = set()
    for name, frames, fps, loop in ANIMS:
        for i, pose in enumerate(frames):
            img = render(pose)
            for px in img.getdata():
                if px[3] == 0:
                    continue
                rgb = px[:3] if px[3] == 255 else None
                if rgb is not None and rgb not in {c for c in
                                                   (v for v in PAL.values())}:
                    strays.add(rgb)
            path = os.path.join(frames_dir, "%s_%02d.png" % (name, i))
            img.save(path)
            manifest.append((name, i, fps, loop, path))
        print("anim %-9s %2d frames @ %dfps loop=%s"
              % (name, len(frames), fps, loop))
    for form, key in (("vengeance", "VEN"), ("truth", "TRU"),
                      ("freedom", "FRE")):
        g = gun(key)
        g.save(os.path.join(out_dir, "gun_%s.png" % form))
        print("gun", form)
    muzzle().save(os.path.join(out_dir, "muzzle.png"))
    if strays:
        print("STRAY COLOURS (not in palette):", sorted(strays)[:12],
              file=sys.stderr)
        return 1
    print("palette check: clean (%d colours max)" % len(PAL))
    print("frames written:", len(manifest))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
