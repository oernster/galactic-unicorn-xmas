"""PC stand-in for Pimoroni's picographics module (preview only).

Keeps a 53 x 11 buffer of RGB values. A pixel drawn off the display is an error
here, so a preview run catches one before the board does.
"""

DISPLAY_GALACTIC_UNICORN = 1
W, H = 53, 11
CHANNEL_MAX = 255


class PicoGraphics:
    def __init__(self, display):
        self.pens = []
        self.pen = 0
        self.buf = [[(0, 0, 0)] * W for _ in range(H)]

    def create_pen(self, r, g, b):
        for part in (r, g, b):
            assert isinstance(part, int) and 0 <= part <= CHANNEL_MAX, (r, g, b)
        self.pens.append((r, g, b))
        return len(self.pens) - 1

    def set_pen(self, p):
        self.pen = p

    def clear(self):
        self.buf = [[self.pens[self.pen]] * W for _ in range(H)]

    def pixel(self, x, y):
        assert isinstance(x, int) and isinstance(y, int), (x, y)
        assert 0 <= x < W and 0 <= y < H, (x, y)
        self.buf[y][x] = self.pens[self.pen]

    def line(self, x0, y0, x1, y1):
        assert y0 == y1, "the stand-in draws level lines only"
        for x in range(x0, min(x1, W)):
            self.pixel(x, y0)

    def snapshot(self):
        return [list(row) for row in self.buf]
