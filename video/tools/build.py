"""Build VOICE RATE Hindi explainer video (1080x1920, 25 fps)."""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import soundfile as sf
sys.path.insert(0, os.path.dirname(__file__))
from textkit import draw_text, wrap, text_width, mirror_text, gradient, GOLD, SILVER, SERIF
import mockups

OUT = sys.argv[1]           # output folder
SHOTS = os.path.join(OUT, 'shots')
TMP = '/tmp/vbuild'
os.makedirs(TMP, exist_ok=True)
W, H, FPS = 1080, 1920, 25
PX, PY, PS = 160, 205, 1.52          # phone screen placement + scale from 500x900 space
PW, PH = int(500 * PS), int(900 * PS)
VOICE = os.environ.get('VR_VOICE', 'hf_alpha')
GAP, SCENE_GAP = 0.35, 0.55

def V(img, **kw):
    kw['img'] = img
    return kw

def R(x0, y0, x1, y1):
    return ('rect', (x0, y0, x1, y1))

def C(x, y, r):
    return ('circle', (x - r, y - r, x + r, y + r))

MIC = (243, 309)
SC = [
 ('VOICE RATE', [
  ('नमस्ते! यह है वॉइस रेट ऐप।', 'नमस्ते! यह है *VOICE RATE* ऐप', V('01-splash')),
  ('इसमें आप बोलकर, अपनी दुकान के प्रोडक्ट और उनके रेट डाल सकते हैं।', 'बोलकर दुकान के *प्रोडक्ट* और *रेट* डालें', V('01-splash')),
  ('चलिए, एक एक करके सीखते हैं।', 'चलिए, एक-एक करके सीखते हैं', V('01-splash'))]),
 ('1 · ऐप खोलें', [
  ('ऐप खोलते ही, ऊपर बाईं तरफ़ ऐप का वर्ज़न दिखता है।', 'ऊपर बाईं तरफ़ *वर्ज़न* दिखता है', V('04-home-one', hl=[R(10, 66, 72, 92)])),
  ('नया वर्ज़न लेने के लिए, ऊपर गोल तीर वाला रिफ़्रेश बटन दबाइए।', 'नया वर्ज़न: ऊपर *↻ Refresh* दबाएँ', V('04-home-one', hl=[C(419, 38, 22)], tap=(419, 38)))]),
 ('2 · माइक दबाएँ', [
  ('रेट डालने के लिए, बीच का बड़ा सुनहरा माइक बटन दबाइए।', 'बीच का बड़ा *सुनहरा माइक* दबाएँ', V('04-home-one', hl=[C(*MIC, 84)], tap=MIC)),
  ('पहली बार फ़ोन माइक की अनुमति माँगेगा। तब अलाउ दबाइए।', 'पहली बार: माइक की अनुमति पर *Allow* दबाएँ', V('04-home-one', allow=True))]),
 ('3 · कैसे बोलें', [
  ('अब साफ़ आवाज़ में, पहले प्रोडक्ट का नाम, फिर रेट बोलिए।', 'पहले *प्रोडक्ट का नाम*, फिर *रेट*', V('04-home-one', speak='नाम + रेट', waves=True)),
  ('जैसे, शक्कर पैंतालीस रुपये किलो।', 'जैसे: *"शक्कर 45 रुपये किलो"*', V('04-home-one', speak='शक्कर 45 रुपये किलो', waves=True)),
  ('एक साथ कई चीज़ें भी बोल सकते हैं।', 'एक साथ *कई चीज़ें* भी बोल सकते हैं', V('04-home-one', speak='शक्कर 45, शेंगदाणा 140', waves=True)),
  ('जैसे, शक्कर पैंतालीस, शेंगदाणा एक सौ चालीस।', 'जैसे: *"शक्कर 45, शेंगदाणा 140"*', V('04-home-one', speak='शक्कर 45, शेंगदाणा 140', waves=True))]),
 ('4 · यूनिट और खरीद रेट', [
  ('रेट के साथ यूनिट भी बोलिए। जैसे किलो, लीटर, पैकेट, नग या दर्जन।', 'यूनिट: *किलो · लीटर · पैकेट · नग · दर्जन*', V('tiles', n=1)),
  ('पाव किलो या अर्धा किलो जैसा साइज़ भी ऐप समझता है।', 'साइज़ भी: *पाव किलो · अर्धा किलो*', V('tiles', n=2)),
  ('खरीद का रेट डालना हो, तो खरीदी शब्द बोलिए। जैसे, शक्कर खरीदी इकतालीस।', 'खरीद रेट: *"शक्कर खरीदी 41"*', V('tiles', n=3)),
  ('खरीद रेट सिर्फ़ मालिक को दिखता है।', 'खरीद रेट *सिर्फ मालिक* को दिखता है', V('tiles', n=4))]),
 ('5 · जाँचें और Save', [
  ('बोलने के बाद, जाँचें और सेव करें वाली स्क्रीन खुलती है।', '*✔ जाँचें और Save करें* स्क्रीन खुलती है', V('mock-update')),
  ('सबसे ऊपर लिखा होता है, कि ऐप ने क्या सुना।', 'सबसे ऊपर: ऐप ने *क्या सुना*', V('mock-update', hl=['heard'])),
  ('नीचे प्रोडक्ट, बिक्री रेट, खरीद रेट और यूनिट दिखते हैं।', 'नीचे: *प्रोडक्ट · बिक्री रेट · खरीद रेट · यूनिट*', V('mock-update', hl=['select', 'sell', 'buy', 'unit'])),
  ('पुराना रेट कटा हुआ, और नया रेट साफ़ दिखता है।', 'पुराना *₹44* कटा हुआ → नया *₹45*', V('mock-update', hl=['diff'])),
  ('सब सही हो, तो सुनहरा सेव बटन दबाइए।', 'सब सही? *✔ Save करें* दबाएँ', V('mock-update', hl=['save'], tap='save')),
  ('सेव होते ही, नया भाव तैयार हो जाता है।', 'Save होते ही *नया भाव* तैयार', V('05-rate-card', hl=[R(14, 598, 472, 768)]))]),
 ('6 · नया प्रोडक्ट जोड़ें', [
  ('अब नया प्रोडक्ट जोड़ते हैं। बस उसका नाम और रेट बोलिए।', 'नया प्रोडक्ट: बस *नाम + रेट* बोलें', V('04-home-one', speak='राधा कैरी बैग 45 रुपये', waves=True)),
  ('जैसे, राधा कैरी बैग पैंतालीस रुपये।', 'जैसे: *"राधा कैरी बैग 45 रुपये"*', V('04-home-one', speak='राधा कैरी बैग 45 रुपये', waves=True)),
  ('यह प्रोडक्ट लिस्ट में नहीं है, इसलिए नीचे लिखा आता है, नया जुड़ेगा।', 'लिस्ट में नहीं है → *नया जुड़ेगा*', V('mock-newitem', hl=['select', 'newtag'])),
  ('ज़रूरत हो तो यूनिट चुनिए, फिर सेव दबाइए।', 'यूनिट चुनें, फिर *✔ Save*', V('mock-newitem', hl=['unit', 'save'], tap='save'))]),
 ('7 · गलत प्रोडक्ट से जुड़ जाए तो', [
  ('कभी कभी ऐप नया नाम, किसी पुराने प्रोडक्ट से जोड़ देता है।', 'कभी ऐप नया नाम *पुराने प्रोडक्ट* से जोड़ दे', V('mock-wrong', hl=['select'])),
  ('जैसे, राधा कैरी बैग को, पुराने कैरी बैग से।', '"राधा कैरी बैग" → पुराना *"कैरीबॅग"*', V('mock-wrong', hl=['select', 'name'])),
  ('तब ऊपर लाल रंग में चेतावनी आती है, कि रेट बहुत बदल रहा है।', '*⚠ लाल चेतावनी*: रेट बहुत बदल रहा है', V('mock-wrong', hl=['warn'])),
  ('इसका मतलब है, नया रेट पुराने रेट से बहुत अलग है। ध्यान से देखिए।', 'मतलब: नया रेट पुराने से *बहुत अलग* है, ध्यान से देखें', V('mock-wrong', hl=['warn', 'diff'])),
  ('गलत प्रोडक्ट हो, तो ऊपर की सूची से सही प्रोडक्ट चुनिए।', 'गलत प्रोडक्ट? ऊपर की *सूची से* सही चुनें', V('mock-wrong', hl=['select'])),
  ('या, सुना वाले डिब्बे को छूइए।', 'या *"सुना"* वाला डिब्बा छुएँ', V('mock-wrong', hl=['heard'], tap='heard')),
  ('जो आपने बोला, वही नया प्रोडक्ट बन जाएगा। फिर सेव दबाइए।', 'जो बोला, *वही नया प्रोडक्ट* बनेगा, फिर *✔ Save*', V('mock-newitem', hl=['name', 'newtag'], tap='save')),
  ('देखिए, राधा कैरी बैग नया जुड़ गया, और पुराना कैरी बैग वैसा ही रहा।', '*राधा कैरी बैग ₹45* नया जुड़ा, *कैरीबॅग ₹30* वैसा ही', V('06-list', hl=[R(12, 408, 472, 470), R(12, 479, 472, 541)]))]),
 ('8 · फिर से बोलें या रद्द', [
  ('अगर ऐप ने गलत सुना हो, तो फिर से बोलें दबाइए, और दोबारा बोलिए।', 'गलत सुना? *फिर से बोलें* दबाएँ', V('mock-update', hl=['again'], tap='again')),
  ('कुछ भी नहीं बदलना हो, तो रद्द दबाइए। कोई रेट नहीं बदलेगा।', 'कुछ नहीं बदलना? *✕ रद्द*, कोई रेट नहीं बदलेगा', V('mock-update', hl=['cancel'], tap='cancel'))]),
 ('याद रखें', [
  ('तो याद रखिए।', 'तो याद रखिए', V('outro', n=0)),
  ('माइक दबाइए, नाम और रेट बोलिए, जाँचिए, और सेव कीजिए।', 'माइक → नाम + रेट → जाँचें → *✔ Save*', V('outro', n=4)),
  ('धन्यवाद!', 'धन्यवाद! *Ankush Kirana*', V('outro', n=4))]),
]

# ---------------- TTS ----------------
def tts_all():
    from kokoro_onnx import Kokoro
    k = Kokoro('/tmp/kokoro/kokoro-v1.0.int8.onnx', '/tmp/kokoro/voices-v1.0.bin')
    sr = 24000
    tl, pieces, t = [], [], 0.0
    for si, (title, sents) in enumerate(SC):
        for ji, (say, cap, vis) in enumerate(sents):
            samples, sr = k.create(say, voice=VOICE, speed=0.92, lang='hi')
            samples = np.asarray(samples, dtype=np.float32)
            # trim near-silence at both ends
            nz = np.where(np.abs(samples) > 0.01)[0]
            if len(nz):
                samples = samples[max(0, nz[0] - 600): nz[-1] + 1200]
            dur = len(samples) / sr
            gap = SCENE_GAP if ji == len(sents) - 1 else GAP
            lead = 0.45 if ji == 0 else 0.0
            pieces.append(np.zeros(int(lead * sr), np.float32))
            t += lead
            tl.append(dict(scene=si, idx=ji, title=title, cap=cap, vis=vis, say=say, start=t, end=t + dur, slot_end=t + dur + gap))
            pieces.append(samples)
            pieces.append(np.zeros(int(gap * sr), np.float32))
            t += dur + gap
    pieces.append(np.zeros(int(0.8 * sr), np.float32))
    audio = np.concatenate(pieces)
    peak = np.max(np.abs(audio)) or 1
    audio = audio / peak * 0.89
    sf.write(f'{TMP}/voice.wav', audio, sr)
    total = len(audio) / sr
    return tl, total

# ---------------- visuals ----------------
BGIMG = None
def background():
    img = Image.new('RGB', (W, H), (6, 6, 8))
    glow = Image.new('L', (W, H), 0)
    d = ImageDraw.Draw(glow)
    d.ellipse([-200, 300, W + 200, 1700], fill=70)
    glow = glow.filter(ImageFilter.GaussianBlur(220))
    img.paste(Image.new('RGB', (W, H), (90, 66, 18)), (0, 0), glow)
    d = ImageDraw.Draw(img)
    # thin gold top line
    g = gradient(W - 120, 4, GOLD)
    img.paste(g.rotate(0), (60, 30))
    return img

def phone_frame(img):
    # gold/silver mirror bezel
    bez = 14
    box = (PX - bez, PY - bez, PX + PW + bez, PY + PH + bez)
    m = Image.new('L', (box[2] - box[0], box[3] - box[1]), 0)
    md = ImageDraw.Draw(m)
    md.rounded_rectangle([0, 0, m.size[0] - 1, m.size[1] - 1], radius=48, fill=255)
    md.rounded_rectangle([bez, bez, m.size[0] - 1 - bez, m.size[1] - 1 - bez], radius=36, fill=0)
    g = gradient(m.size[0], m.size[1], [(0, (255, 246, 210)), (0.2, (200, 160, 60)), (0.5, (225, 228, 234)), (0.8, (184, 134, 11)), (1, (255, 236, 160))])
    shadow = Image.new('L', (W, H), 0)
    ImageDraw.Draw(shadow).rounded_rectangle(box, radius=48, fill=160)
    shadow = shadow.filter(ImageFilter.GaussianBlur(30))
    img.paste(Image.new('RGB', (W, H), (0, 0, 0)), (0, 0), shadow)
    img.paste(g, box[:2], m)

SCREEN_MASK = Image.new('L', (PW, PH), 0)
ImageDraw.Draw(SCREEN_MASK).rounded_rectangle([0, 0, PW - 1, PH - 1], radius=36, fill=255)

_cache = {}
def screen_image(key):
    if key in _cache:
        return _cache[key]
    if key.startswith('mock-'):
        im = MOCKS[key[5:]][0]
    else:
        im = Image.open(f'{SHOTS}/{key}.jpg').convert('RGB')
    im = im.resize((PW, PH), Image.LANCZOS)
    _cache[key] = im
    return im

def rect_of(vis, h):
    if isinstance(h, str):
        return 'rect', MOCKS[vis['img'][5:]][1][h]
    return h

def to_canvas(b):
    return tuple(int(PX + v * PS) if i % 2 == 0 else int(PY + v * PS) for i, v in enumerate(b))

def draw_caption(img, cap):
    d = ImageDraw.Draw(img)
    box = (44, 1612, W - 44, 1884)
    panel = Image.new('L', (W, H), 0)
    ImageDraw.Draw(panel).rounded_rectangle(box, radius=34, fill=235)
    img.paste(Image.new('RGB', (W, H), (14, 13, 11)), (0, 0), panel)
    g = gradient(box[2] - box[0], box[3] - box[1], [(0, (240, 200, 90)), (0.5, (190, 194, 200)), (1, (184, 134, 11))])
    om = Image.new('L', g.size, 0)
    ImageDraw.Draw(om).rounded_rectangle([0, 0, g.size[0] - 1, g.size[1] - 1], radius=34, outline=255, width=4)
    img.paste(g, box[:2], om)
    words = []
    gold = False
    for tok in cap.split(' '):
        start_gold = gold
        parts = tok.split('*')
        clean = ''.join(parts)
        if len(parts) > 1:
            gold = not gold if (len(parts) - 1) % 2 else gold
        words.append((clean, start_gold or tok.startswith('*'), gold if tok.endswith('*') else None))
    # simple: word colored gold if it contains or is inside *...*
    colored, inside = [], False
    for tok in cap.split(' '):
        n = tok.count('*')
        c = inside or n > 0
        colored.append((tok.replace('*', ''), c))
        if n % 2:
            inside = not inside
    size = 54
    maxw = box[2] - box[0] - 70
    while True:
        lines, cur = [], []
        for wd, c in colored:
            trial = ' '.join(w for w, _ in cur + [(wd, c)])
            if cur and text_width(trial, size, True) > maxw:
                lines.append(cur); cur = [(wd, c)]
            else:
                cur.append((wd, c))
        if cur:
            lines.append(cur)
        if len(lines) <= 3 or size <= 40:
            break
        size -= 4
    lh = int(size * 1.45)
    y = (box[1] + box[3]) / 2 - lh * len(lines) / 2 + 2
    for ln in lines:
        lw = text_width(' '.join(w for w, _ in ln), size, True)
        x = W / 2 - lw / 2
        for i, (wd, c) in enumerate(ln):
            txt = wd + (' ' if i < len(ln) - 1 else '')
            x = draw_text(d, (x, y), txt, size, (246, 210, 110) if c else (245, 245, 247), True)
        y += lh

def draw_header(img, title):
    mirror_text(img, (W // 2, 52), 'VOICE RATE  ·  कैसे चलाएँ', 30, SILVER, center=True)
    mirror_text(img, (W // 2, 98), title, 62, GOLD, center=True)

def speak_overlay(scr, text):
    d = ImageDraw.Draw(scr)
    s = PS
    box = [int(30 * s), int(585 * s), int(470 * s), int(800 * s)]
    pm = Image.new('L', scr.size, 0)
    ImageDraw.Draw(pm).rounded_rectangle(box, radius=int(18 * s), fill=242)
    scr.paste(Image.new('RGB', scr.size, (16, 14, 10)), (0, 0), pm)
    d.rounded_rectangle(box, radius=int(18 * s), outline=(220, 180, 80), width=4)
    draw_text(d, (box[0] + 28, box[1] + 22), 'आप बोलिए:', int(17 * s), (200, 204, 210), True)
    lines = wrap(text, int(30 * s), True, box[2] - box[0] - 56)
    y = box[1] + 70
    for ln in lines[:2]:
        mirror_text(scr, (box[0] + 28, y), ln, int(30 * s), GOLD)
        y += int(46 * s)

def allow_overlay(scr):
    s = PS
    d = ImageDraw.Draw(scr)
    box = [int(50 * s), int(560 * s), int(450 * s), int(740 * s)]
    d.rounded_rectangle(box, radius=int(20 * s), fill=(236, 236, 240))
    draw_text(d, (box[0] + 30, box[1] + 26), 'माइक इस्तेमाल करने दें?', int(19 * s), (20, 20, 24), True)
    draw_text(d, (box[0] + 30, box[1] + 70), '(पहली बार फ़ोन पूछता है)', int(14 * s), (90, 90, 96))
    b = [box[2] - int(150 * s), box[3] - int(64 * s), box[2] - int(24 * s), box[3] - int(20 * s)]
    d.rounded_rectangle(b, radius=int(12 * s), fill=(184, 134, 11))
    draw_text(d, ((b[0] + b[2]) / 2, b[1] + 8), 'Allow', int(19 * s), (255, 255, 255), True, anchor_center=True)
    return (b[0] / s + (b[2] - b[0]) / s / 2, b[1] / s + (b[3] - b[1]) / s / 2)

LOGO = None
def tiles_screen(n):
    img = Image.new('RGBA', (W, 1380), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    items = [('यूनिट', ['किलो', 'लीटर', 'पैकेट', 'नग', 'दर्जन']),
             ('साइज़', ['पाव किलो', 'अर्धा किलो']),
             ('खरीद रेट', ['"शक्कर खरीदी 41"']),
             ('सिर्फ आपको दिखेगा', ['खरीद ₹41  ·  मार्जिन ₹4'])]
    y = 40
    for i, (head, chips) in enumerate(items[:n]):
        box = (90, y, W - 90, y + 290)
        d.rounded_rectangle(box, radius=34, fill=(20, 18, 14, 235))
        g = gradient(box[2] - box[0], box[3] - box[1], [(0, (240, 200, 90)), (0.5, (205, 208, 214)), (1, (184, 134, 11))]).convert('RGBA')
        om = Image.new('L', g.size, 0)
        ImageDraw.Draw(om).rounded_rectangle([0, 0, g.size[0] - 1, g.size[1] - 1], radius=34, outline=255, width=4)
        img.paste(g, box[:2], om)
        mirror_text(img, (box[0] + 40, box[1] + 26), head, 52, GOLD)
        cx, cy = box[0] + 40, box[1] + 140
        for ch in chips:
            cw = text_width(ch, 44, True) + 56
            if cx + cw > box[2] - 30:
                cx, cy = box[0] + 40, cy + 74
            green = i == 3
            d.rounded_rectangle((cx, cy, cx + cw, cy + 66), radius=33, fill=(30, 70, 40) if green else (40, 38, 34), outline=(90, 200, 120) if green else (200, 204, 210), width=3)
            draw_text(d, (cx + 28, cy + 4), ch, 44, (160, 245, 180) if green else (245, 245, 247), True)
            cx += cw + 18
        y += 320
    return img

def outro_screen(n):
    img = Image.new('RGBA', (W, 1380), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    logo = Image.open(f'{SHOTS}/01-splash.jpg').convert('RGB').crop((163, 330, 323, 490)).resize((420, 420), Image.LANCZOS)
    lm = Image.new('L', logo.size, 0)
    ImageDraw.Draw(lm).ellipse([20, 20, 400, 400], fill=255)
    lm = lm.filter(ImageFilter.GaussianBlur(14))
    img.paste(logo, (W // 2 - 210, 20), lm)
    steps = ['माइक दबाएँ', 'नाम + रेट बोलें', 'जाँचें', '✔ Save करें']
    y = 480
    for i, s in enumerate(steps[:n]):
        box = (150, y, W - 150, y + 170)
        d.rounded_rectangle(box, radius=30, fill=(20, 18, 14, 235), outline=(200, 170, 80), width=3)
        d.ellipse((box[0] + 26, box[1] + 30, box[0] + 136, box[1] + 140), fill=(184, 134, 11))
        draw_text(d, (box[0] + 81, box[1] + 42), str(i + 1), 60, (20, 16, 6), True, anchor_center=True)
        mirror_text(img, (box[0] + 170, box[1] + 42), s, 62, GOLD if i == 3 else SILVER)
        y += 200
    return img

MOCKS = None

def ease(x):
    return max(0.0, min(1.0, x))

def render(tl, total):
    global MOCKS
    MOCKS = mockups.states(f'{SHOTS}/04-home-one.jpg')
    bg = background()
    # precompute static frames per sentence
    statics = []
    for e in tl:
        vis = e['vis']
        img = bg.copy()
        draw_header(img, e['title'])
        tapref = None
        if vis['img'] in ('tiles', 'outro'):
            layer = tiles_screen(vis['n']) if vis['img'] == 'tiles' else outro_screen(vis['n'])
            img.paste(layer, (0, 200), layer)
        else:
            phone_frame(img)
            scr = screen_image(vis['img']).copy()
            if vis.get('speak'):
                speak_overlay(scr, vis['speak'])
            if vis.get('allow'):
                tapref = allow_overlay(scr)
            img.paste(scr, (PX, PY), SCREEN_MASK)
        draw_caption(img, e['cap'])
        tap = vis.get('tap')
        if isinstance(tap, str):
            b = MOCKS[vis['img'][5:]][1][tap]
            tap = ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)
        if tapref:
            tap = tapref
        statics.append((np.asarray(img), tap))
    proc = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                             '-i', f'{TMP}/voice.wav', '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-pix_fmt', 'yuv420p',
                             '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', '-shortest', f'{TMP}/out.mp4'], stdin=subprocess.PIPE)
    nframes = int(total * FPS)
    si = 0
    for fi in range(nframes):
        t = fi / FPS
        while si < len(tl) - 1 and t >= tl[si + 1]['start'] - (0.45 if tl[si + 1]['idx'] == 0 else 0):
            si += 1
        e = tl[si]
        base, tap = statics[si]
        seg_start = e['start'] - (0.45 if e['idx'] == 0 else 0)
        lt = t - seg_start
        if si > 0 and lt < 0.3:
            a = lt / 0.3
            frame = (statics[si - 1][0] * (1 - a) + base * a).astype(np.uint8)
        else:
            frame = base
        vis = e['vis']
        need_anim = vis.get('hl') or vis.get('waves') or tap
        if need_anim:
            img = Image.fromarray(frame)
            ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            od = ImageDraw.Draw(ov)
            if vis.get('waves'):
                cx, cy = to_canvas((MIC[0], MIC[1]))
                for k in range(3):
                    ph = ((t * 0.9) + k / 3) % 1.0
                    r = 84 * PS + ph * 90 * PS
                    a = int(200 * (1 - ph))
                    od.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(245, 205, 95, a), width=6)
            if vis.get('hl'):
                fade = ease(lt / 0.35)
                pulse = 0.65 + 0.35 * math.sin(t * 2 * math.pi * 1.1)
                for h in vis['hl']:
                    shape, b = rect_of(vis, h)
                    x0, y0, x1, y1 = to_canvas(b)
                    pad = 8
                    a = int(255 * fade * pulse)
                    if shape == 'circle':
                        od.ellipse((x0 - pad, y0 - pad, x1 + pad, y1 + pad), outline=(255, 214, 90, a), width=8)
                    else:
                        od.rounded_rectangle((x0 - pad, y0 - pad, x1 + pad, y1 + pad), radius=18, outline=(255, 214, 90, a), width=7)
            if tap:
                dur = e['end'] - e['start']
                tt = lt - max(0.6, dur * 0.6)
                if 0 <= tt < 1.1:
                    cx, cy = to_canvas(tap)
                    p = tt / 1.1
                    r = 22 + 70 * p
                    od.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(255, 255, 255, int(230 * (1 - p))), width=6)
                    od.ellipse((cx - 22, cy - 22, cx + 22, cy + 22), fill=(255, 255, 255, int(200 * (1 - p * 0.6))))
            glow = ov.filter(ImageFilter.GaussianBlur(6)) if vis.get('hl') else None
            img = img.convert('RGBA')
            if glow:
                img = Image.alpha_composite(img, glow)
            img = Image.alpha_composite(img, ov).convert('RGB')
            frame = np.asarray(img)
        proc.stdin.write(frame.tobytes())
    proc.stdin.close()
    proc.wait()


if __name__ == '__main__':
    if '--reuse-audio' in sys.argv:
        old = json.load(open(f'{TMP}/timeline.json'))
        tl = []
        for e in old:
            say, cap, vis = SC[e['scene']][1][e['idx']]
            tl.append(dict(e, cap=cap, vis=vis))
        total = sf.info(f'{TMP}/voice.wav').duration
    else:
        tl, total = tts_all()
    json.dump([{k: v for k, v in e.items() if k != 'vis'} for e in tl], open(f'{TMP}/timeline.json', 'w'), ensure_ascii=False, indent=1)
    print('audio seconds', round(total, 1), 'sentences', len(tl))
    if '--audio-only' in sys.argv:
        sys.exit(0)
    render(tl, total)
    print('done')
