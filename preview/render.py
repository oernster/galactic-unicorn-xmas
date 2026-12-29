"""Draw main.py's frames as glowing LEDs: the pictures in the README and the site.

Needs Pillow (python -m pip install pillow). From the repository root:
    python preview/render.py

Writes three pictures into docs/: preview.gif (the animation), preview.png
(stills from it) and icon.png. They come from running main.py, so run this again
after changing it. scene.py says which frames are drawn.
"""

import os

import runner
import scene
from PIL import Image, ImageChops, ImageDraw, ImageFilter

DOCS = os.path.join(runner.ROOT, "docs")

GIF_CELL = 10               # pixels per LED
STILL_CELL = 22
ICON_CELL = 24
LED_SHARE = 0.72            # LED width as a share of its cell
GLOW_SHARE = 0.55           # glow blur radius as a share of a cell
GLOW_GAIN = 1.5
DETAIL = 3                  # drawn this many times larger, then shrunk smooth
GAMMA = 0.6                 # LEDs look brighter than the same value on a screen
GIF_COLOURS = 256           # the most a GIF can hold
PALETTE_SAMPLES = 24        # frames the glow's share of the palette is taken from

BOARD = (9, 9, 13)
UNLIT = (24, 24, 31)
CHANNEL_MAX = 255


def on_screen(rgb):
    """An LED's colour as a screen has to show it to look alike."""
    return tuple(round(CHANNEL_MAX * (part / CHANNEL_MAX) ** GAMMA) for part in rgb)


def draw_board(frame, cell):
    """One frame as a picture of the lit board."""
    big = cell * DETAIL
    size = (len(frame[0]) * big, len(frame) * big)
    inset = big * (1 - LED_SHARE) / 2
    board = Image.new("RGB", size, BOARD)
    light = Image.new("RGB", size)
    on_board = ImageDraw.Draw(board)
    on_light = ImageDraw.Draw(light)
    for y, row in enumerate(frame):
        for x, rgb in enumerate(row):
            box = (x * big + inset, y * big + inset,
                   (x + 1) * big - inset, (y + 1) * big - inset)
            if any(rgb):
                on_board.ellipse(box, fill=on_screen(rgb))
                on_light.ellipse(box, fill=on_screen(rgb))
            else:
                on_board.ellipse(box, fill=UNLIT)
    small = (size[0] // DETAIL, size[1] // DETAIL)
    board = board.resize(small, Image.LANCZOS)
    light = light.resize(small, Image.LANCZOS)
    glow = light.filter(ImageFilter.GaussianBlur(cell * GLOW_SHARE))
    glow = glow.point(lambda part: min(CHANNEL_MAX, round(part * GLOW_GAIN)))
    return ImageChops.screen(board, glow)


def stack(pictures, gap):
    """The pictures one above another, with a gap between them."""
    width, height = pictures[0].size
    sheet = Image.new("RGB", (width, (height + gap) * len(pictures) - gap), BOARD)
    for number, picture in enumerate(pictures):
        sheet.paste(picture, (0, number * (height + gap)))
    return sheet


def make_palette(frames, pictures):
    """One palette for the whole animation: every LED colour, then the glow's."""
    leds = {on_screen(rgb) for frame in frames for row in frame for rgb in row}
    colours = [part for rgb in sorted(leds) for part in rgb]
    sample = pictures[::max(1, len(pictures) // PALETTE_SAMPLES)]
    glow = stack(sample, 0).quantize(GIF_COLOURS - len(leds))
    palette = Image.new("P", (1, 1))
    palette.putpalette(colours + glow.getpalette())
    return palette


def save_animation(frames, frame_ms, path):
    pictures = [draw_board(frame, GIF_CELL) for frame in frames]
    palette = make_palette(frames, pictures)
    flat = [p.quantize(palette=palette, dither=Image.Dither.NONE) for p in pictures]
    flat[0].save(path, save_all=True, append_images=flat[1:], loop=0,
                 duration=frame_ms, optimize=True)


def save_stills(frames, path):
    sheet = stack([draw_board(frame, STILL_CELL) for frame in frames], STILL_CELL)
    sheet.save(path, optimize=True)


def save_icon(frame, path):
    square = [row[scene.ICON_X:scene.ICON_X + len(frame)] for row in frame]
    draw_board(square, ICON_CELL).save(path, optimize=True)


def main():
    frames, frame_ms = runner.run_main(scene.LAST_FRAME, scene.SEED)
    os.makedirs(DOCS, exist_ok=True)
    names = ("preview.gif", "preview.png", "icon.png")
    animation, stills, icon = [os.path.join(DOCS, name) for name in names]
    save_animation(frames[scene.FIRST_FRAME:], frame_ms, animation)
    save_stills([frames[number] for number in scene.STILLS], stills)
    save_icon(frames[scene.ICON_FRAME], icon)
    for path in (animation, stills, icon):
        print(os.path.basename(path), os.path.getsize(path), "bytes")


if __name__ == "__main__":
    main()
