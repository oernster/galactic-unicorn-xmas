"""Run main.py on a PC against the stand-in modules; hand back its frames."""

import os
import random
import runpy
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
MAIN = os.path.join(ROOT, "main.py")

sys.path.insert(0, os.path.join(HERE, "stubs"))

import galactic  # noqa: E402  (the stub, found through the path above)


def run_main(frame_count, seed=None):
    """The first frame_count frames, plus how long each is shown in milliseconds.

    A frame is a list of rows of RGB values. The same seed gives the same frames
    every time.
    """
    waits = []
    # MicroPython only. The clock never moves, so nothing really waits and every
    # wait asked for is one whole frame.
    time.sleep_ms = waits.append
    time.ticks_ms = lambda: 0
    time.ticks_diff = lambda later, earlier: later - earlier
    random.seed(seed)
    galactic.FRAMES.clear()
    galactic.Limit.frames = frame_count
    try:
        runpy.run_path(MAIN, run_name="__main__")
    except galactic.Stop:
        pass
    return list(galactic.FRAMES), max(waits, default=0)
