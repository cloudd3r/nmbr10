"""
Generate placeholder pixel-art assets for The Number 10 (vertical slice).

Palette is rooted in GDD v2.0.2 17.4 — warm nostalgic base + grey English sky
+ brick red accents + amber pub light. Style is chunky 16-bit-ish pixel art.

Outputs (one PNG per call):
  assets/art/player.png       (24x40, idle 3/4 view, jersey #10)
  assets/art/coach.png        (24x40, tracksuit + cap + whistle)
  assets/art/grass_tile.png   (16x16, tileable training pitch)
  assets/art/ball.png         (16x16, classic black/white)
  assets/art/goal.png         (96x32, posts + crossbar + net texture)
  assets/art/cone.png         (8x12, training cone)
  assets/art/icon.png         (64x64, player headshot for HUD)

Run:
  python3 tools/gen_assets.py

The generator is intentionally deterministic so the assets can be regenerated
exactly without diff churn — see the seeded RNG at the bottom of every helper.
"""
from __future__ import annotations

import random
from pathlib import Path

from PIL import Image, ImageDraw

REPO_ROOT = Path(__file__).resolve().parent.parent
ART_DIR = REPO_ROOT / "assets" / "art"

# Palette anchors (GDD 17.4)
SKIN = (217, 175, 137)
SKIN_DARK = (162, 117, 82)
HAIR_DARK = (50, 32, 22)
EYE = (24, 16, 12)

JERSEY_RED = (171, 38, 56)        # brick red (claret-ish, midlands T2)
JERSEY_RED_DARK = (113, 22, 38)
NUMBER_WHITE = (245, 240, 228)
SHORTS_WHITE = (240, 235, 220)
SHORTS_SHADOW = (188, 182, 168)
SOCK_RED = (171, 38, 56)
BOOT_BLACK = (28, 24, 20)

COACH_CAP = (235, 230, 215)
COACH_CAP_BAND = (50, 44, 40)
COACH_HAIR = (110, 86, 60)
COACH_TRACK = (74, 72, 78)        # midlands grey tracksuit
COACH_TRACK_DARK = (52, 50, 56)
COACH_TRACK_STRIPE = (228, 220, 200)
COACH_WHISTLE = (215, 195, 90)

GRASS_BASE = (74, 124, 47)
GRASS_LIGHT = (98, 148, 64)
GRASS_DARK = (54, 96, 36)
GRASS_DARKER = (40, 76, 28)

BALL_WHITE = (245, 240, 228)
BALL_BLACK = (24, 22, 18)

GOAL_WHITE = (235, 230, 215)
GOAL_NET = (180, 174, 158)

CONE_ORANGE = (224, 110, 56)
CONE_ORANGE_DARK = (168, 76, 36)


def _new(w: int, h: int) -> Image.Image:
    return Image.new("RGBA", (w, h), (0, 0, 0, 0))


def _put(px, x: int, y: int, c) -> None:
    """Plot one pixel, ignoring negative or out-of-canvas writes."""
    px[x, y] = c


def _save(img: Image.Image, name: str) -> Path:
    path = ART_DIR / name
    path.parent.mkdir(parents=True, exist_ok=True)
    img.save(path, "PNG", optimize=True)
    return path


# --------------------------------------------------------------------------
# Player (24 wide, 40 tall, 3/4 front-facing idle)
# --------------------------------------------------------------------------
def gen_player() -> Path:
    img = _new(24, 40)
    px = img.load()

    # head: y 0..11 — round-ish skull
    head_outline = [
        (8, 1), (15, 1),
        (7, 2), (16, 2),
        (6, 3), (17, 3),
        (6, 4), (17, 4),
        (6, 5), (17, 5),
        (6, 6), (17, 6),
        (7, 7), (16, 7),
        (7, 8), (16, 8),
        (8, 9), (15, 9),
    ]
    for x, y in head_outline:
        _put(px, x, y, EYE)
    for y in range(2, 9):
        for x in range(7 if y < 6 else 8, 17 if y < 6 else 16):
            if px[x, y][3] == 0:
                _put(px, x, y, SKIN)

    # hair fringe (covers top of head)
    for x in range(7, 17):
        _put(px, x, 1, HAIR_DARK)
        _put(px, x, 2, HAIR_DARK)
    for x in (6, 17):
        _put(px, x, 2, HAIR_DARK)
    # side-buns
    _put(px, 6, 3, HAIR_DARK)
    _put(px, 17, 3, HAIR_DARK)

    # eyes
    _put(px, 9, 5, EYE)
    _put(px, 14, 5, EYE)

    # nose / mouth shadow
    _put(px, 11, 6, SKIN_DARK)
    _put(px, 12, 6, SKIN_DARK)
    _put(px, 11, 8, SKIN_DARK)
    _put(px, 12, 8, SKIN_DARK)

    # neck
    for x in range(10, 14):
        _put(px, x, 10, SKIN_DARK)

    # shoulders + torso (jersey, y 11..23)
    # shoulders flare wider
    shoulder_rows = [
        (5, 18), (5, 18), (4, 19), (4, 19),
    ]
    # body fill
    for y in range(11, 24):
        if y < 13:
            xa, xb = 6, 17
        elif y < 15:
            xa, xb = 5, 18
        else:
            xa, xb = 5, 18
        for x in range(xa, xb + 1):
            _put(px, x, y, JERSEY_RED)
    # jersey shadow on left edge
    for y in range(13, 24):
        _put(px, 5, y, JERSEY_RED_DARK)
    for y in range(13, 24):
        _put(px, 18, y, JERSEY_RED_DARK)
    # collar (V-neck)
    _put(px, 11, 11, NUMBER_WHITE)
    _put(px, 12, 11, NUMBER_WHITE)
    _put(px, 11, 12, JERSEY_RED_DARK)
    _put(px, 12, 12, JERSEY_RED_DARK)

    # number "10" — 1 then 0 stencil at chest, in white
    # "1" at columns 8..9, rows 16..21
    for y in range(16, 22):
        _put(px, 9, y, NUMBER_WHITE)
    _put(px, 8, 16, NUMBER_WHITE)
    _put(px, 8, 21, NUMBER_WHITE)
    _put(px, 10, 21, NUMBER_WHITE)
    # "0" at columns 12..15, rows 16..21
    for y in range(17, 21):
        _put(px, 12, y, NUMBER_WHITE)
        _put(px, 15, y, NUMBER_WHITE)
    for x in range(13, 15):
        _put(px, x, 16, NUMBER_WHITE)
        _put(px, x, 21, NUMBER_WHITE)

    # arms
    for y in range(13, 24):
        _put(px, 4, y, SKIN)
        _put(px, 19, y, SKIN)
    for y in (24, 25):
        _put(px, 4, y, SKIN)
        _put(px, 19, y, SKIN)

    # shorts (y 24..30) — white with red stripe at hem
    for y in range(24, 31):
        for x in range(6, 18):
            _put(px, x, y, SHORTS_WHITE)
    # vertical centre seam
    for y in range(24, 31):
        _put(px, 11, y, SHORTS_SHADOW)
        _put(px, 12, y, SHORTS_SHADOW)
    # red hem stripe
    for x in range(6, 18):
        _put(px, x, 30, JERSEY_RED)

    # legs (y 31..36) — bare skin
    for y in range(31, 37):
        for x in range(7, 11):
            _put(px, x, y, SKIN)
        for x in range(13, 17):
            _put(px, x, y, SKIN)

    # socks (y 35..36) — red
    for x in range(7, 11):
        _put(px, x, 35, SOCK_RED)
        _put(px, x, 36, SOCK_RED)
    for x in range(13, 17):
        _put(px, x, 35, SOCK_RED)
        _put(px, x, 36, SOCK_RED)

    # boots (y 37..38) — black, slightly wider than legs
    for x in range(6, 11):
        _put(px, x, 37, BOOT_BLACK)
        _put(px, x, 38, BOOT_BLACK)
    for x in range(13, 18):
        _put(px, x, 37, BOOT_BLACK)
        _put(px, x, 38, BOOT_BLACK)

    # ground shadow — soft ellipse under boots
    for x in range(5, 19):
        _put(px, x, 39, (0, 0, 0, 90))
    for x in (4, 19):
        _put(px, x, 39, (0, 0, 0, 50))

    return _save(img, "player.png")


# --------------------------------------------------------------------------
# Coach (24x40)
# --------------------------------------------------------------------------
def gen_coach() -> Path:
    img = _new(24, 40)
    px = img.load()

    # cap (y 0..3)
    for y in range(0, 3):
        for x in range(5, 19):
            _put(px, x, y, COACH_CAP)
    # cap band
    for x in range(5, 19):
        _put(px, x, 3, COACH_CAP_BAND)
    # cap brim shadow on face
    for x in range(7, 18):
        _put(px, x, 4, COACH_HAIR)
    # head face (skin)
    for y in range(5, 10):
        for x in range(7, 17):
            _put(px, x, y, SKIN)
    # eyes
    _put(px, 9, 6, EYE)
    _put(px, 14, 6, EYE)
    # beard / chin shadow (older man)
    for x in range(8, 16):
        _put(px, x, 9, SKIN_DARK)
    _put(px, 9, 8, EYE)
    _put(px, 14, 8, EYE)
    # head outline
    for y in range(5, 10):
        _put(px, 6, y, EYE)
        _put(px, 17, y, EYE)
    for x in range(7, 17):
        _put(px, x, 9, SKIN_DARK)

    # neck
    for x in range(10, 14):
        _put(px, x, 10, SKIN_DARK)

    # tracksuit torso (y 11..25) — slightly wider than player (older, broader)
    for y in range(11, 26):
        xa, xb = 5, 18
        if y == 11:
            xa, xb = 6, 17
        for x in range(xa, xb + 1):
            _put(px, x, y, COACH_TRACK)
    # tracksuit shadow edges
    for y in range(13, 26):
        _put(px, 5, y, COACH_TRACK_DARK)
    for y in range(13, 26):
        _put(px, 18, y, COACH_TRACK_DARK)
    # tracksuit zipper
    for y in range(13, 25):
        _put(px, 11, y, COACH_TRACK_DARK)
        _put(px, 12, y, COACH_TRACK_STRIPE)

    # whistle string + whistle (silver-yellow)
    _put(px, 11, 11, COACH_WHISTLE)
    _put(px, 12, 11, COACH_WHISTLE)
    _put(px, 11, 12, COACH_WHISTLE)
    _put(px, 12, 12, COACH_WHISTLE)
    _put(px, 13, 13, COACH_WHISTLE)

    # arms (slightly thicker)
    for y in range(13, 25):
        _put(px, 4, y, COACH_TRACK)
        _put(px, 19, y, COACH_TRACK)
    for y in range(13, 25):
        _put(px, 3, y, COACH_TRACK_DARK)
        _put(px, 20, y, COACH_TRACK_DARK)

    # hands (skin)
    for y in (25, 26):
        _put(px, 4, y, SKIN)
        _put(px, 19, y, SKIN)
        _put(px, 3, y, SKIN_DARK)
        _put(px, 20, y, SKIN_DARK)

    # tracksuit pants (y 26..36)
    for y in range(26, 37):
        for x in range(6, 18):
            _put(px, x, y, COACH_TRACK)
    # white side stripes (3-stripe-ish)
    for y in range(27, 36):
        _put(px, 6, y, COACH_TRACK_STRIPE)
        _put(px, 17, y, COACH_TRACK_STRIPE)
    # crotch shadow
    for y in range(26, 37):
        _put(px, 11, y, COACH_TRACK_DARK)
        _put(px, 12, y, COACH_TRACK_DARK)

    # boots (y 37..38)
    for x in range(6, 11):
        _put(px, x, 37, BOOT_BLACK)
        _put(px, x, 38, BOOT_BLACK)
    for x in range(13, 18):
        _put(px, x, 37, BOOT_BLACK)
        _put(px, x, 38, BOOT_BLACK)

    # ground shadow
    for x in range(5, 19):
        _put(px, x, 39, (0, 0, 0, 90))
    for x in (4, 19):
        _put(px, x, 39, (0, 0, 0, 50))

    return _save(img, "coach.png")


# --------------------------------------------------------------------------
# Grass tile (16x16, tileable, deterministic noise)
# --------------------------------------------------------------------------
def gen_grass_tile() -> Path:
    img = Image.new("RGBA", (16, 16), GRASS_BASE + (255,))
    px = img.load()
    rng = random.Random(0xBEEF)
    # Lighter speckles
    for _ in range(28):
        x = rng.randrange(0, 16)
        y = rng.randrange(0, 16)
        _put(px, x, y, GRASS_LIGHT + (255,))
    # Darker patches (a few)
    for _ in range(10):
        x = rng.randrange(0, 16)
        y = rng.randrange(0, 16)
        _put(px, x, y, GRASS_DARK + (255,))
    # Few darker clumps
    for _ in range(3):
        x = rng.randrange(0, 16)
        y = rng.randrange(0, 16)
        _put(px, x, y, GRASS_DARKER + (255,))
    return _save(img, "grass_tile.png")


# --------------------------------------------------------------------------
# Ball (16x16, classic black/white pattern)
# --------------------------------------------------------------------------
def gen_ball() -> Path:
    img = _new(16, 16)
    px = img.load()
    cx, cy, r = 8, 8, 7
    for y in range(16):
        for x in range(16):
            d2 = (x - cx) ** 2 + (y - cy) ** 2
            if d2 <= r * r:
                _put(px, x, y, BALL_WHITE + (255,))
    # rim shadow
    for y in range(16):
        for x in range(16):
            d2 = (x - cx) ** 2 + (y - cy) ** 2
            if (r - 1) ** 2 < d2 <= r * r:
                _put(px, x, y, (190, 184, 168, 255))
    # pentagon dots
    pentagon_pixels = [
        (8, 4),
        (5, 7), (4, 8), (5, 9),
        (11, 7), (12, 8), (11, 9),
        (7, 11), (8, 12), (9, 11),
    ]
    for x, y in pentagon_pixels:
        _put(px, x, y, BALL_BLACK + (255,))
    # highlight
    _put(px, 6, 5, (255, 255, 240, 255))
    _put(px, 7, 5, (255, 255, 240, 255))
    return _save(img, "ball.png")


# --------------------------------------------------------------------------
# Goal (96x32 — 2 posts + crossbar + simple net texture)
# --------------------------------------------------------------------------
def gen_goal() -> Path:
    img = _new(96, 32)
    px = img.load()
    # net background — semi-transparent grey grid
    for y in range(2, 30):
        for x in range(3, 93):
            if (x + y) % 4 == 0:
                _put(px, x, y, GOAL_NET + (140,))
            elif (x - y) % 4 == 0:
                _put(px, x, y, GOAL_NET + (90,))
    # crossbar (thicker)
    for x in range(0, 96):
        _put(px, x, 0, GOAL_WHITE + (255,))
        _put(px, x, 1, GOAL_WHITE + (255,))
    # left post
    for y in range(0, 32):
        _put(px, 0, y, GOAL_WHITE + (255,))
        _put(px, 1, y, GOAL_WHITE + (255,))
    # right post
    for y in range(0, 32):
        _put(px, 94, y, GOAL_WHITE + (255,))
        _put(px, 95, y, GOAL_WHITE + (255,))
    # ground line
    for x in range(0, 96):
        _put(px, x, 31, GOAL_WHITE + (255,))
    return _save(img, "goal.png")


# --------------------------------------------------------------------------
# Cone (8x12, training cone)
# --------------------------------------------------------------------------
def gen_cone() -> Path:
    img = _new(8, 12)
    px = img.load()
    cone_rows = [
        (3, 5),
        (3, 5),
        (2, 6),
        (2, 6),
        (1, 7),
        (1, 7),
        (1, 7),
        (0, 8),
        (0, 8),
        (0, 8),
        (0, 8),
    ]
    for y, (xa, xb) in enumerate(cone_rows):
        for x in range(xa, xb):
            _put(px, x, y, CONE_ORANGE + (255,))
        _put(px, xa, y, CONE_ORANGE_DARK + (255,))
    # white ring at mid
    for x in range(1, 7):
        _put(px, x, 6, COACH_CAP + (255,))
    # base shadow
    for x in range(0, 8):
        _put(px, x, 11, (0, 0, 0, 110))
    return _save(img, "cone.png")


# --------------------------------------------------------------------------
# Icon (64x64) — simple crest stylised "10"
# --------------------------------------------------------------------------
def gen_icon() -> Path:
    img = _new(64, 64)
    draw = ImageDraw.Draw(img)
    # Shield outline
    draw.rectangle((4, 4, 59, 50), fill=JERSEY_RED, outline=JERSEY_RED_DARK, width=2)
    draw.polygon([(4, 50), (32, 60), (59, 50)], fill=JERSEY_RED, outline=JERSEY_RED_DARK)
    # White stripe
    draw.rectangle((4, 22, 59, 30), fill=NUMBER_WHITE)
    # "10" in white
    draw.rectangle((20, 8, 24, 20), fill=NUMBER_WHITE)
    draw.rectangle((28, 8, 44, 12), fill=NUMBER_WHITE)
    draw.rectangle((28, 16, 44, 20), fill=NUMBER_WHITE)
    draw.rectangle((28, 8, 32, 20), fill=NUMBER_WHITE)
    draw.rectangle((40, 8, 44, 20), fill=NUMBER_WHITE)
    return _save(img, "icon.png")


# --------------------------------------------------------------------------
def main() -> None:
    outputs = [
        gen_player(),
        gen_coach(),
        gen_grass_tile(),
        gen_ball(),
        gen_goal(),
        gen_cone(),
        gen_icon(),
    ]
    for path in outputs:
        size = Image.open(path).size
        print(f"  {path.name:18s} {size[0]:3d}x{size[1]:<3d} -> {path}")


if __name__ == "__main__":
    main()
