"""Run main.py on a PC (no Galactic Unicorn needed) and print frames as text.

Stand-in versions of Pimoroni's galactic and picographics modules live in
stubs/; they record every pixel instead of lighting LEDs.

Usage:
    python preview/preview.py [FRAMES] [FRAME_TO_PRINT ...]

Example: run 500 frames; print frames 60, 185 and 330:
    python preview/preview.py 500 60 185 330

Key to the printed frames: R red, W white, S skin, K belt and boots,
Y gold, G tree green, T trunk, * star, N reindeer, A antlers, r Rudolph's
nose, P pink present, - reins, _ ground, o snow, @ red letter,
% green letter, L tree light.
"""

import sys

import runner

DEFAULT_FRAMES = 500
TREE_LIGHT = "L"            # any colour missing from SYMBOLS
SYMBOLS = {
    (0, 0, 0): " ", (200, 0, 0): "R", (255, 255, 255): "W", (255, 140, 90): "S",
    (70, 35, 10): "K", (255, 170, 0): "Y", (0, 110, 0): "G", (90, 40, 0): "T",
    (255, 220, 0): "*", (120, 60, 10): "N", (190, 130, 70): "A", (255, 0, 0): "r",
    (255, 0, 140): "P", (140, 90, 0): "-", (50, 50, 70): "_", (170, 170, 200): "o",
    (230, 0, 0): "@", (0, 190, 0): "%",
}


def main():
    count = int(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_FRAMES
    frames, _ = runner.run_main(count)
    edge = "+" + "-" * len(frames[0][0]) + "+"
    for number in [int(n) for n in sys.argv[2:]]:
        print("frame", number)
        print(edge)
        for row in frames[number]:
            print("|" + "".join(SYMBOLS.get(rgb, TREE_LIGHT) for rgb in row) + "|")
        print(edge)
    print("ran", len(frames), "frames without error")


main()
