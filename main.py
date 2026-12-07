# Dancing Santa, twinkling Christmas trees, a flying sleigh
# and a scrolling Merry Christmas message
# for the Pimoroni Galactic Unicorn (53 x 11 LEDs), MicroPython.
# Brightness: the LUX + and LUX - buttons on the back.

import time
import random
from galactic import GalacticUnicorn
from picographics import PicoGraphics, DISPLAY_GALACTIC_UNICORN

gu = GalacticUnicorn()
graphics = PicoGraphics(display=DISPLAY_GALACTIC_UNICORN)
WIDTH = GalacticUnicorn.WIDTH
HEIGHT = GalacticUnicorn.HEIGHT

# ---- Timing (one frame is FRAME_MS milliseconds) ----
FRAME_MS = 60
SANTA_POSE_FRAMES = 5       # frames per dance pose
SLEIGH_STEP_FRAMES = 2      # frames per one-pixel sleigh move
SLEIGH_GALLOP_FRAMES = 3    # frames per reindeer leg change
TWINKLE_FRAMES = 8          # frames between tree light changes
SNOW_STEP_FRAMES = 4        # frames per snowflake fall step
TEXT_STEP_FRAMES = 1        # frames per one-pixel message move
TEXT_FLASH_FRAMES = 6       # frames between letter colour swaps

# ---- Look ----
MESSAGE = "MERRY CHRISTMAS!"
LETTER_GAP = 1              # blank columns between letters
LIGHT_CHANCE = 0.25         # share of tree needles lit at any moment
SNOWFLAKES = 6
START_BRIGHTNESS = 0.5
BRIGHTNESS_STEP = 0.01

# One character per LED; "." is transparent.
COLOURS = {
    "R": (200, 0, 0),       # Santa suit; sleigh body
    "W": (255, 255, 255),   # fur trim; beard; pompom
    "S": (255, 140, 90),    # skin
    "K": (70, 35, 10),      # belt; boots
    "Y": (255, 170, 0),     # buckle; sleigh runners
    "G": (0, 110, 0),       # tree needles; green present
    "T": (90, 40, 0),       # tree trunk
    "*": (255, 220, 0),     # tree-top star
    "N": (120, 60, 10),     # reindeer
    "A": (190, 130, 70),    # antlers
    "r": (255, 0, 0),       # Rudolph's nose
    "P": (255, 0, 140),     # pink present
    "-": (140, 90, 0),      # reins
}
GROUND_RGB = (50, 50, 70)
SNOW_RGB = (170, 170, 200)
LIGHT_RGBS = [(255, 0, 0), (0, 80, 255), (255, 200, 0), (255, 0, 255), (0, 255, 200)]
TEXT_RGBS = [(230, 0, 0), (0, 190, 0)]   # letters take these in turn

TREE = [
    "...*...",
    "...G...",
    "..GGG..",
    ".GGGGG.",
    "..GGG..",
    ".GGGGG.",
    "GGGGGGG",
    "...T...",
]

SANTA_ARMS_DOWN = [
    ".RWWWR.",
    "R.RRR.R",
    "S.KYK.S",
    "..R.R..",
    "..K.K..",
]
SANTA_DOWN_LEFT = ["..W....", "..RRR..", "..SSS.."] + SANTA_ARMS_DOWN
SANTA_DOWN_RIGHT = ["....W..", "..RRR..", "..SSS.."] + SANTA_ARMS_DOWN
SANTA_JUMP = [
    "...W...",
    "S.RRR.S",
    "R.SSS.R",
    ".RWWWR.",
    "..RRR..",
    "..KYK..",
    ".R...R.",
    ".K...K.",
]

# Sleigh with presents, reins, a reindeer and Rudolph, heading right.
SLEIGH_TOP = ".GPY.........A....A."
SLEIGH_MID = "RRRRR-----NNNN-NNNNr"
SLEIGH_LEGS = ["YYYY......N.N..N.N..", "YYYY.......N.N..N.N."]
SLEIGH_FRAMES = [[SLEIGH_TOP, SLEIGH_MID, legs] for legs in SLEIGH_LEGS]

# 7-row font with just the letters the message needs; "#" is lit.
FONT = {
    "M": ["#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    "Y": ["#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."],
    "C": [".###.", "#...#", "#....", "#....", "#....", "#...#", ".###."],
    "H": ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "I": ["###", ".#.", ".#.", ".#.", ".#.", ".#.", "###"],
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "!": ["#", "#", "#", "#", "#", ".", "#"],
    " ": ["..", "..", "..", "..", "..", "..", ".."],
}
FONT_H = len(FONT["M"])

# ---- Layout ----
GROUND_Y = HEIGHT - 1
TREE_Y = GROUND_Y - len(TREE)
TREE_XS = (2, 12, 34, 44)
SANTA_W = len(SANTA_JUMP[0])
SANTA_Y = GROUND_Y - len(SANTA_JUMP)
SANTA_X = WIDTH // 2 - SANTA_W // 2 - 1
SLEIGH_W = len(SLEIGH_MID)
SLEIGH_Y = 0
TEXT_Y = (GROUND_Y - FONT_H + 1) // 2   # centred in the sky

# Dance: (sprite, x shift, y shift). Santa sways side to side; jumps in between.
DANCE = [
    (SANTA_DOWN_LEFT, 0, 0),
    (SANTA_JUMP, 1, -1),
    (SANTA_DOWN_RIGHT, 2, 0),
    (SANTA_JUMP, 1, -1),
]

PENS = {ch: graphics.create_pen(*rgb) for ch, rgb in COLOURS.items()}
BLACK = graphics.create_pen(0, 0, 0)
GROUND = graphics.create_pen(*GROUND_RGB)
SNOW = graphics.create_pen(*SNOW_RGB)
LIGHT_PENS = [graphics.create_pen(*rgb) for rgb in LIGHT_RGBS]
TEXT_PENS = [graphics.create_pen(*rgb) for rgb in TEXT_RGBS]

TREE_NEEDLES = [(dx, dy) for dy, row in enumerate(TREE)
                for dx, ch in enumerate(row) if ch == "G"]


def build_message(text):
    """Lit pixels of the message as (x, y, letter number), plus its width."""
    pixels = []
    x = 0
    for number, letter in enumerate(text):
        glyph = FONT[letter]
        for dy, row in enumerate(glyph):
            for dx, ch in enumerate(row):
                if ch == "#":
                    pixels.append((x + dx, dy, number))
        x += len(glyph[0]) + LETTER_GAP
    return pixels, x


MESSAGE_PIXELS, MESSAGE_W = build_message(MESSAGE)


def draw_sprite(rows, x, y):
    for dy, row in enumerate(rows):
        py = y + dy
        if 0 <= py < HEIGHT:
            for dx, ch in enumerate(row):
                px = x + dx
                if ch != "." and 0 <= px < WIDTH:
                    graphics.set_pen(PENS[ch])
                    graphics.pixel(px, py)


def draw_message(text_x, frame):
    flash = frame // TEXT_FLASH_FRAMES
    for dx, dy, number in MESSAGE_PIXELS:
        px = text_x + dx
        if 0 <= px < WIDTH:
            graphics.set_pen(TEXT_PENS[(number + flash) % len(TEXT_PENS)])
            graphics.pixel(px, TEXT_Y + dy)


def new_lights():
    lights = []
    for tx in TREE_XS:
        for dx, dy in TREE_NEEDLES:
            if random.random() < LIGHT_CHANCE:
                lights.append((tx + dx, TREE_Y + dy, random.choice(LIGHT_PENS)))
    return lights


def new_flake():
    return [random.randrange(WIDTH), 0]


def main():
    gu.set_brightness(START_BRIGHTNESS)
    frame = 0
    lights = new_lights()
    flakes = [[random.randrange(WIDTH), random.randrange(GROUND_Y)]
              for _ in range(SNOWFLAKES)]
    sleigh_x = -SLEIGH_W
    text_x = WIDTH
    showing_message = False

    while True:
        if gu.is_pressed(GalacticUnicorn.SWITCH_BRIGHTNESS_UP):
            gu.adjust_brightness(BRIGHTNESS_STEP)
        if gu.is_pressed(GalacticUnicorn.SWITCH_BRIGHTNESS_DOWN):
            gu.adjust_brightness(-BRIGHTNESS_STEP)

        graphics.set_pen(BLACK)
        graphics.clear()

        # Falling snow, behind everything else.
        if frame % SNOW_STEP_FRAMES == 0:
            for flake in flakes:
                flake[1] += 1
                flake[0] = (flake[0] + random.choice((-1, 0, 1))) % WIDTH
                if flake[1] >= GROUND_Y:
                    flake[0], flake[1] = new_flake()
        graphics.set_pen(SNOW)
        for fx, fy in flakes:
            graphics.pixel(fx, fy)

        # Snowy ground.
        graphics.set_pen(GROUND)
        graphics.line(0, GROUND_Y, WIDTH, GROUND_Y)

        if showing_message:
            # The message scrolls right to left; the scene returns after it.
            draw_message(text_x, frame)
            if frame % TEXT_STEP_FRAMES == 0:
                text_x -= 1
                if text_x < -MESSAGE_W:
                    showing_message = False
                    sleigh_x = -SLEIGH_W
        else:
            # Sleigh far off across the sky (behind the trees and Santa).
            legs = (frame // SLEIGH_GALLOP_FRAMES) % len(SLEIGH_FRAMES)
            draw_sprite(SLEIGH_FRAMES[legs], sleigh_x, SLEIGH_Y)
            if frame % SLEIGH_STEP_FRAMES == 0:
                sleigh_x += 1
                if sleigh_x > WIDTH:
                    showing_message = True
                    text_x = WIDTH

            # Trees with twinkling lights.
            if frame % TWINKLE_FRAMES == 0:
                lights = new_lights()
            for tx in TREE_XS:
                draw_sprite(TREE, tx, TREE_Y)
            for lx, ly, pen in lights:
                graphics.set_pen(pen)
                graphics.pixel(lx, ly)

            # Dancing Santa.
            sprite, sx, sy = DANCE[(frame // SANTA_POSE_FRAMES) % len(DANCE)]
            draw_sprite(sprite, SANTA_X + sx, SANTA_Y + sy)

        gu.update(graphics)
        frame += 1
        time.sleep_ms(FRAME_MS)


main()
