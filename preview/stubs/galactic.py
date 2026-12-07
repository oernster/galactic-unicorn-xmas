"""PC stand-in for Pimoroni's galactic module (preview only, never on the board).

update() prints the frames named on the command line; it stops the run
after STOP_AFTER frames by raising Stop.
"""

import sys

STOP_AFTER = int(sys.argv[1]) if len(sys.argv) > 1 else 200
DUMP = {int(f) for f in sys.argv[2:]}


class Stop(Exception):
    pass


class GalacticUnicorn:
    WIDTH = 53
    HEIGHT = 11
    SWITCH_BRIGHTNESS_UP = 21
    SWITCH_BRIGHTNESS_DOWN = 26

    def __init__(self):
        self.frames = 0

    def set_brightness(self, b):
        pass

    def adjust_brightness(self, d):
        pass

    def is_pressed(self, s):
        return False

    def update(self, g):
        if self.frames in DUMP:
            print("frame", self.frames)
            g.dump()
        self.frames += 1
        if self.frames >= STOP_AFTER:
            raise Stop()
