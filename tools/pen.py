"""Small drawing helpers shared by the texture scripts."""
import math
from PIL import Image, ImageChops, ImageDraw, ImageFilter



class Pen:
    """Pillow drawing in cell pixels on a supersampled canvas."""

    ss = 4  # supersampling

    def __init__(self, w, h):
        self.w, self.h = w, h
        self.img = Image.new('RGBA', (w * self.ss, h * self.ss), (0, 0, 0, 0))

    def _paint(self, draw, color=None):
        if color is not None and (len(color) == 3 or color[3] == 255):
            draw(ImageDraw.Draw(self.img))
            return
        layer = Image.new('RGBA', self.img.size, (0, 0, 0, 0))
        draw(ImageDraw.Draw(layer))
        self.img.alpha_composite(layer)

    def poly(self, points, color):
        self._paint(lambda d: d.polygon([(x * self.ss, y * self.ss) for x, y in points], fill=color), color)

    def oval(self, x, y, rx, ry, color):
        self._paint(lambda d: d.ellipse([(x - rx) * self.ss, (y - ry) * self.ss, (x + rx) * self.ss, (y + ry) * self.ss], fill=color), color)

    def dot(self, x, y, r, color):
        self.oval(x, y, r, r, color)

    def rect(self, x0, y0, x1, y1, color, r=0):
        self._paint(lambda d: d.rounded_rectangle([x0 * self.ss, y0 * self.ss, x1 * self.ss - 1, y1 * self.ss - 1], r * self.ss, fill=color), color)

    def frame(self, inset, color, width, r=0):
        self._paint(lambda d: d.rounded_rectangle(
            [inset * self.ss, inset * self.ss, (self.w - inset) * self.ss - 1, (self.h - inset) * self.ss - 1],
            r * self.ss, outline=color, width=round(width * self.ss)), color)

    def line(self, points, color, width):
        self._paint(lambda d: d.line([(x * self.ss, y * self.ss) for x, y in points], fill=color,
                                     width=round(width * self.ss), joint='curve'), color)

    def arc(self, x, y, rx, ry, a0, a1, color, width):
        self._paint(lambda d: d.arc([(x - rx) * self.ss, (y - ry) * self.ss, (x + rx) * self.ss, (y + ry) * self.ss],
                                    a0, a1, fill=color, width=round(width * self.ss)), color)

    def glow(self, radius, strength):
        """Adds a blurred copy of everything drawn so far underneath it."""
        alpha = self.img.getchannel('A').filter(ImageFilter.GaussianBlur(radius * self.ss)).point(
            lambda a: min(255, int(a * strength)))
        under = Image.new('RGBA', self.img.size, (255, 255, 255, 0))
        under.putalpha(alpha)
        under.alpha_composite(self.img)
        self.img = under

    def clip(self, mask):
        self.img.putalpha(ImageChops.multiply(self.img.getchannel('A'), mask))

    def done(self):
        return self.img.resize((self.w, self.h), Image.LANCZOS)


class PixelPen(Pen):
    """The same drawing on a coarse grid without smoothing: one pixel is half a HUD unit."""
    ss = 0.5

    def __init__(self, w, h):
        self.w, self.h = w, h
        self.img = Image.new('RGBA', (int(w * self.ss), int(h * self.ss)), (0, 0, 0, 0))

    def rect(self, x0, y0, x1, y1, color, r=0):
        a, b = int(x0 * self.ss), int(y0 * self.ss)
        box = [a, b, max(a, int(x1 * self.ss) - 1), max(b, int(y1 * self.ss) - 1)]
        self._paint(lambda d: d.rectangle(box, fill=color), color)

    def line(self, points, color, width):
        self._paint(lambda d: d.line([(int(x * self.ss), int(y * self.ss)) for x, y in points], fill=color,
                                     width=max(1, round(width * self.ss))), color)

    def arc(self, x, y, rx, ry, a0, a1, color, width):
        if rx < 1 or ry < 1:
            return
        box = [int(v * self.ss) for v in (x - rx, y - ry, x + rx, y + ry)]
        self._paint(lambda d: d.arc(box, a0, a1, fill=color, width=max(1, round(width * self.ss))), color)

    def frame(self, inset, color, width, r=0):
        pass  # keys drawn with this pen get a wooden style frame instead, see frames.py

    def glow(self, radius, strength):
        pass

    def done(self):
        return self.img


WHITE = (255, 255, 255, 255)


def spin(x, y, points, angle, scale=1.0):
    c, s = math.cos(angle) * scale, math.sin(angle) * scale
    return [(x + px * c - py * s, y + px * s + py * c) for px, py in points]


def sparkle(p, x, y, r, color):
    k = r * 0.2
    p.poly([(x, y - r), (x + k, y - k), (x + r, y), (x + k, y + k),
            (x, y + r), (x - k, y + k), (x - r, y), (x - k, y - k)], color)
