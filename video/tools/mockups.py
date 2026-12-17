"""Mockups of VOICE RATE's '✔ जाँचें और Save करें' sheet, copied from drawConfirm()/rowDiff() in index.html v2.4.8.
Drawn at 2x of the 500x900 screenshot space. Returns (image 1000x1800, rects in 500x900 coords)."""
from PIL import Image, ImageDraw, ImageEnhance
from textkit import draw_text, wrap, gradient, GOLD, SILVER, mirror_text

F = 2
BG = (22, 22, 24)
FIELD = (30, 30, 33)
BORDER = (70, 70, 76)
MUTED = (160, 160, 168)
WHITE = (238, 238, 240)
GOLD1 = (240, 200, 90)
RED = (255, 155, 155)


def S(v):
    return int(round(v * F))


def rr(d, box, r, fill=None, outline=None, width=1):
    d.rounded_rectangle([S(box[0]), S(box[1]), S(box[2]), S(box[3])], radius=S(r), fill=fill, outline=outline, width=S(width))


def t(d, x, y, text, size, fill, bold=False, center=False, strike=False):
    return draw_text(d, (S(x), S(y)), text, S(size), fill, bold, anchor_center=center, strike=strike) / F


def gold_button(img, d, box, label, size=15, silver=False):
    g = gradient(S(box[2] - box[0]), S(box[3] - box[1]), SILVER if silver else GOLD)
    m = Image.new('L', g.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, g.size[0] - 1, g.size[1] - 1], radius=S(12), fill=255)
    img.paste(g, (S(box[0]), S(box[1])), m)
    t(d, (box[0] + box[2]) / 2, (box[1] + box[3]) / 2 - size * 0.75, label, size, (20, 16, 6), True, center=True)


def base(bg_path):
    bg = Image.open(bg_path).convert('RGB').resize((S(500), S(900)), Image.LANCZOS)
    bg = ImageEnhance.Brightness(bg).enhance(0.28)
    return bg


def sheet(bg_path, state):
    """state: dict(heard, heard_hint, warn, rows=[...]) row: dict(sel, name, name_disabled, sell, buy, unit, diff=[...])"""
    img = base(bg_path)
    d = ImageDraw.Draw(img)
    top = state.get('top', 120)
    rr(d, (0, top, 500, 930), 22, fill=BG, outline=(55, 55, 60), width=1)
    rects = {}
    y = top + 22
    mirror_text(img, (S(16), S(y - 4)), '✔ जाँचें और Save करें', S(20))
    y += 40
    if state.get('warn'):
        lines = wrap(state['warn'], S(13.5), True, S(440))
        h = 10 + 21 * len(lines)
        rr(d, (14, y, 486, y + h), 10, fill=(44, 24, 24), outline=(120, 60, 60))
        for i, ln in enumerate(lines):
            draw_text(d, (S(24), S(y + 5 + 21 * i)), ln, S(13.5), RED, True)
        rects['warn'] = (14, y, 486, y + h)
        y += h + 10
    if state.get('heard'):
        h = 40 + (20 if state.get('heard_hint') else 0)
        rr(d, (14, y, 486, y + h), 10, fill=(32, 30, 26), outline=(110, 92, 50))
        t(d, 26, y + 8, 'सुना: "' + state['heard'] + '"', 15, (235, 225, 200))
        if state.get('heard_hint'):
            t(d, 26, y + 34, state['heard_hint'], 11.5, MUTED)
        rects['heard'] = (14, y, 486, y + h)
        y += h + 12
    for row in state['rows']:
        ry = y
        # select + ✕
        rr(d, (26, y + 12, 430, y + 48), 9, fill=FIELD, outline=BORDER)
        t(d, 38, y + 19, row['sel'], 14.5, WHITE, True)
        t(d, 412, y + 21, '▾', 13, MUTED)
        rr(d, (438, y + 12, 474, y + 48), 9, fill=(40, 30, 30), outline=(90, 60, 60))
        t(d, 456, y + 19, '✕', 15, RED, True, center=True)
        rects['select'] = (26, y + 12, 430, y + 48)
        y += 58
        t(d, 28, y, 'प्रोडक्ट का नाम', 11.5, MUTED, True)
        rr(d, (26, y + 18, 474, y + 52), 9, fill=(26, 26, 28) if row.get('name_disabled') else FIELD, outline=BORDER)
        t(d, 38, y + 23, row['name'], 15, MUTED if row.get('name_disabled') else WHITE, True)
        rects['name'] = (26, y + 18, 474, y + 52)
        y += 62
        cols = [('बिक्री रेट ₹', row['sell']), ('खरीद रेट ₹', row['buy']), ('यूनिट', row['unit'])]
        cw = (474 - 26 - 16) / 3
        for i, (lab, val) in enumerate(cols):
            x0 = 26 + i * (cw + 8)
            t(d, x0 + 2, y, lab, 11.5, MUTED, True)
            need = (i == 0 and not val)
            rr(d, (x0, y + 18, x0 + cw, y + 52), 9, fill=FIELD, outline=(200, 80, 80) if need else BORDER, width=2 if need else 1)
            t(d, x0 + 12, y + 23, val or ('रेट' if i == 0 else '—'), 15, WHITE if val else MUTED, True)
            if i == 2:
                t(d, x0 + cw - 18, y + 25, '▾', 13, MUTED)
            rects[['sell', 'buy', 'unit'][i]] = (x0, y + 18, x0 + cw, y + 52)
        y += 64
        dy0 = y
        for part in row['diff']:
            kind = part[0]
            if kind == 'said':
                t(d, 28, y, 'आपने बोला: "' + part[1] + '"', 12.5, (200, 204, 210))
                y += 22
            elif kind == 'hnbtn':
                g = gradient(S(440), S(30), SILVER)
                m = Image.new('L', g.size, 0)
                ImageDraw.Draw(m).rounded_rectangle([0, 0, g.size[0] - 1, g.size[1] - 1], radius=S(9), fill=255)
                img.paste(g, (S(28), S(y)), m)
                t(d, 40, y + 5, 'सुना: "' + part[1] + '" — यही नया प्रोडक्ट', 12.5, (20, 20, 24), True)
                rects['hnbtn'] = (28, y, 468, y + 30)
                y += 38
            elif kind == 'change':
                x = t(d, 28, y, 'पुराना ', 14, WHITE)
                x = t(d, x, y, '₹' + part[1], 14, MUTED, strike=True)
                x = t(d, x, y, '  →  नया ', 14, WHITE)
                t(d, x, y, '₹' + part[2], 15, GOLD1, True)
                y += 26
            elif kind == 'new':
                rr(d, (28, y, 132, y + 26), 13, fill=(30, 60, 36), outline=(70, 180, 100))
                t(d, 80, y + 3, 'नया जुड़ेगा', 12.5, (150, 240, 170), True, center=True)
                rects['newtag'] = (28, y, 132, y + 26)
                y += 34
        rects['diff'] = (24, dy0 - 4, 476, y)
        rr(d, (14, ry, 486, y + 8), 14, outline=(170, 174, 182), width=1.5)
        rects['row'] = (14, ry, 486, y + 8)
        y += 22
    # buttons
    n = len(state['rows'])
    gold_button(img, d, (14, y, 486, y + 48), f'✔ Save करें ({n})', 16)
    rects['save'] = (14, y, 486, y + 48)
    y += 58
    gold_button(img, d, (14, y, 244, y + 46), 'फिर से बोलें', 15, silver=True)
    rects['again'] = (14, y, 244, y + 46)
    rr(d, (256, y, 486, y + 46), 12, fill=(28, 28, 30), outline=(90, 90, 96))
    t(d, 371, y + 11, '✕ रद्द', 15, WHITE, True, center=True)
    rects['cancel'] = (256, y, 486, y + 46)
    return img, rects


def anchored(home, state):
    _, r = sheet(home, dict(state, top=0))
    state = dict(state, top=900 - r['cancel'][3] - 18)
    return sheet(home, state)


def states(home):
    st = {}
    st['update'] = anchored(home, dict(heard='शक्कर 45 रुपये किलो', rows=[dict(
        sel='↻ शक्कर (अभी ₹44)', name='शक्कर', name_disabled=True, sell='45', buy='41', unit='किलो',
        diff=[('change', '44', '45')])]))
    st['newitem'] = anchored(home, dict(heard='राधा कैरी बैग 45 रुपये', rows=[dict(
        sel='+ नया प्रोडक्ट', name='राधा कैरी बैग', sell='45', buy='', unit='नग',
        diff=[('new',)])]))
    st['wrong'] = anchored(home, dict(
        warn='⚠ "कैरीबॅग" का रेट बहुत बदल रहा है — सही है तो ✔ दबाएं, गलत प्रोडक्ट हो तो ऊपर से बदलें',
        heard='राधा कैरी बैग 45 रुपये', heard_hint='छूकर "राधा कैरी बैग" को नया प्रोडक्ट बनाएँ',
        rows=[dict(sel='↻ कैरीबॅग (अभी ₹30)', name='कैरीबॅग', name_disabled=True, sell='45', buy='', unit='नग',
                   diff=[('said', 'राधा कैरी बैग'), ('hnbtn', 'राधा कैरी बैग'), ('change', '30', '45')])]))
    return st


if __name__ == '__main__':
    import sys
    out = sys.argv[1]
    for k, (im, r) in states(sys.argv[2]).items():
        im.save(f'{out}/mock-{k}.png')
        print(k, r)
