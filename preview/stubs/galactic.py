"""PC stand-in for Pimoroni's galactic module (preview only, never on the board).

update() keeps each finished frame in FRAMES; it stops the run once there are
Limit.frames of them by raising Stop.
"""

FRAMES = []


class Limit:
    frames = 1


class Stop(Exception):
    pass


class GalacticUnicorn:
    WIDTH = 53
    HEIGHT = 11
    SWITCH_BRIGHTNESS_UP = 21
    SWITCH_BRIGHTNESS_DOWN = 26

    def set_brightness(self, b):
        pass

    def adjust_brightness(self, d):
        pass

    def is_pressed(self, s):
        return False

    def update(self, g):
        FRAMES.append(g.snapshot())
        if len(FRAMES) >= Limit.frames:
            raise Stop()
