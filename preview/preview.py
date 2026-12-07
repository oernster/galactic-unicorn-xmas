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

import os
import runpy
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
MAIN = os.path.join(os.path.dirname(HERE), "main.py")

sys.path.insert(0, os.path.join(HERE, "stubs"))
time.sleep_ms = lambda ms: None   # MicroPython only; the preview runs flat out

import galactic  # noqa: E402  (the stub, found through the path above)

try:
    runpy.run_path(MAIN, run_name="__main__")
except galactic.Stop:
    print("ran", galactic.STOP_AFTER, "frames without error")
