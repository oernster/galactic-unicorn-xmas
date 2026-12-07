"""PC stand-in for Pimoroni's picographics module (preview only).

Keeps a 53 x 11 buffer of RGB values; dump() prints it with one symbol per
colour. Any colour missing from SYMBOLS prints as L (the tree lights).
"""

DISPLAY_GALACTIC_UNICORN = 1
W, H = 53, 11
SYMBOLS = {
    (0, 0, 0): " ", (200, 0, 0): "R", (255, 255, 255): "W", (255, 140, 90): "S",
    (70, 35, 10): "K", (255, 170, 0): "Y", (0, 110, 0): "G", (90, 40, 0): "T",
    (255, 220, 0): "*", (120, 60, 10): "N", (190, 130, 70): "A", (255, 0, 0): "r",
    (255, 0, 140): "P", (140, 90, 0): "-", (50, 50, 70): "_", (170, 170, 200): "o", (230, 0, 0): "@", (0, 190, 0): "%",
}


class PicoGraphics:
    def __init__(self, display):
        self.pens = []
        self.pen = 0
        self.buf = [[(0, 0, 0)] * W for _ in range(H)]

    def create_pen(self, r, g, b):
        self.pens.append((r, g, b))
        return len(self.pens) - 1

    def set_pen(self, p):
        self.pen = p

    def clear(self):
        self.buf = [[self.pens[self.pen]] * W for _ in range(H)]

    def pixel(self, x, y):
        assert 0 <= x < W and 0 <= y < H, (x, y)
        self.buf[y][x] = self.pens[self.pen]

    def line(self, x0, y0, x1, y1):
        for x in range(x0, min(x1, W)):
            self.pixel(x, y0)

    def dump(self):
        print("+" + "-" * W + "+")
        for row in self.buf:
            print("|" + "".join(SYMBOLS.get(c, "L") for c in row) + "|")
        print("+" + "-" * W + "+")
