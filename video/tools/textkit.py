"""Text helpers: mixed Devanagari / Latin / symbol runs, gold + silver mirror gradients."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import functools

FD = {False: '/usr/share/fonts/truetype/noto/NotoSansDevanagari-Regular.ttf',
      True: '/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf'}
FL = {False: '/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf',
      True: '/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf'}
FS = {False: '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
      True: '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'}
SERIF = '/usr/share/fonts/truetype/noto/NotoSerifDisplay-Bold.ttf'


@functools.lru_cache(maxsize=None)
def font(path, size):
    return ImageFont.truetype(path, size, layout_engine=ImageFont.Layout.RAQM)


def _kind(ch):
    o = ord(ch)
    if 0x0900 <= o <= 0x097F or ch in '₹' or ch.isdigit() or ch in ' .,:;!?()"\'-–—/%|':
        return 'D'
    if ch.isascii() and ch.isalpha():
        return 'L'
    return 'S'


def runs(text):
    out = []
    for ch in text:
        k = _kind(ch)
        if ch == ' ' and out:
            k = out[-1][0]
        if out and out[-1][0] == k:
            out[-1][1] += ch
        else:
            out.append([k, ch])
    return out


def _f(kind, size, bold):
    return font({'D': FD, 'L': FL, 'S': FS}[kind][bold], size)


def text_width(text, size, bold=False):
    return sum(_f(k, size, bold).getlength(t) for k, t in runs(text))


def draw_text(draw, xy, text, size, fill, bold=False, anchor_center=False, strike=False):
    x, y = xy
    if anchor_center:
        x -= text_width(text, size, bold) / 2
    x0 = x
    base = y + _f('D', size, bold).getmetrics()[0]
    for k, t in runs(text):
        f = _f(k, size, bold)
        draw.text((x, base), t, font=f, fill=fill, anchor='ls')
        x += f.getlength(t)
    if strike:
        my = y + size * 0.72
        draw.line([(x0, my), (x, my)], fill=fill, width=max(2, size // 12))
    return x


def wrap(text, size, bold, maxw):
    words = text.split(' ')
    lines, cur = [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if text_width(t, size, bold) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def gradient(w, h, stops):
    """vertical gradient image from list of (pos, (r,g,b))"""
    g = Image.new('RGB', (1, h))
    px = g.load()
    for yy in range(h):
        p = yy / max(1, h - 1)
        for i in range(len(stops) - 1):
            a, ca = stops[i]
            b, cb = stops[i + 1]
            if a <= p <= b:
                t = (p - a) / (b - a) if b > a else 0
                px[0, yy] = tuple(int(ca[j] + (cb[j] - ca[j]) * t) for j in range(3))
                break
    return g.resize((w, h))


GOLD = [(0, (255, 243, 196)), (0.35, (240, 200, 90)), (0.55, (184, 134, 11)), (0.75, (232, 190, 80)), (1, (255, 236, 160))]
SILVER = [(0, (255, 255, 255)), (0.45, (200, 204, 210)), (0.6, (140, 146, 156)), (1, (236, 238, 242))]


def mirror_text(img, xy, text, size, stops=GOLD, bold=True, center=False, path=None, shadow=True):
    """Draw gradient-filled (mirror finish) text onto img (RGB)."""
    if path:
        f = font(path, size)
        w = int(f.getlength(text)) + 8
    else:
        w = int(text_width(text, size, bold)) + 8
    h = int(size * 1.6)
    mask = Image.new('L', (w, h), 0)
    md = ImageDraw.Draw(mask)
    if path:
        md.text((4, 0), text, font=font(path, size), fill=255)
    else:
        draw_text(md, (4, 0), text, size, 255, bold)
    x, y = xy
    if center:
        x -= w // 2
    if shadow:
        sh = Image.new('RGB', (w, h), (0, 0, 0))
        smask = mask.filter(ImageFilter.GaussianBlur(4))
        img.paste(sh, (int(x) + 2, int(y) + 3), smask)
    img.paste(gradient(w, h, stops), (int(x), int(y)), mask)
    return w
