"""글자가 그림으로 들어 있는 메뉴와 버튼을 한글로 다시 그림. 버튼 배경은 글자가 없는 부분의 무늬로 되살림"""
import os, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sti
from PIL import Image, ImageDraw, ImageFilter, ImageFont
SERIF = 'C:/Windows/Fonts/NotoSerifKR-VF.ttf'
MENU = ['인트로', '새 게임', '불러오기', '제작진', '설정', '끝내기']
OPT = [(['일반', '오디오', '비디오', '키보드'], 0, 14, (10, 56)), (['불러오기', '저장하기', '종료', '뒤로'], 12, 18, (10, 60))]
SAVE = ['저장', '불러오기', '삭제', '취소']

def img(f, k):
    g = f['glyphs'][k]; im = Image.new('RGB', (g[2], g[3])); im.putdata([f['colors'][v] for r in g[4] for v in r]); return im

def put(f, k, im):
    g = f['glyphs'][k]; cols = f['colors']; cache = {}; w, h = im.size; px = im.load(); rows = []
    for y in range(h):
        r = bytearray(w)
        for x in range(w):
            c = px[x, y]
            if c not in cache: cache[c] = min(range(1, 256), key=lambda i: sum((a - b) ** 2 for a, b in zip(cols[i], c)))
            r[x] = cache[c]
        rows.append(bytes(r))
    f['glyphs'][k] = g[:4] + (rows,)

def mask(size, text, px, wt, dy=0, space=0):
    font = ImageFont.truetype(SERIF, px); font.set_variation_by_axes([wt])
    m = Image.new('L', size, 0); d = ImageDraw.Draw(m); W = sum(font.getlength(c) for c in text) + space * (len(text) - 1)
    b = font.getbbox('게불'); x = (size[0] - W) / 2; y = (size[1] - (b[3] - b[1])) / 2 - b[1] + dy
    for c in text: d.text((x, y), c, 255, font=font); x += font.getlength(c) + space
    return m

def grow(m, n, blur=0):
    m = m.filter(ImageFilter.MaxFilter(n)); return m.filter(ImageFilter.GaussianBlur(blur)) if blur else m

def clean(im, free):
    """가운데 글자를 왼쪽 빈 무늬(free=(시작, 끝))의 거울상 반복으로 덮음"""
    l, r = free; n = r - l; out = im.copy()
    for x in range(r, im.width - r):
        k = (x - l) % (2 * n); k = k if k < n else 2 * n - 1 - k
        out.paste(im.crop((l + k, 0, l + k + 1, im.height)), (x, 0))
    return out

def paint(bg, m, col, shadow=(0, 0, 0)):
    im = bg.copy(); im.paste(shadow, (0, 0), grow(m, 3).point(lambda v: v * 7 // 10)); im.paste(col, (0, 0), m); return im

def buttons(f, words, first, px, free):
    n = len(words)
    for st, col in enumerate(((190, 118, 84), (214, 196, 160), (226, 210, 172))):
        ids = [first + i * 3 + st for i in range(n)]; bg = clean(img(f, ids[0]), free)
        for i, w in zip(ids, words): put(f, i, paint(bg, mask(bg.size, w, px, 700, -1, 1), col))
        if st == 0: base = bg
    return base

def options(raw):
    f = sti.read(raw)
    for o in OPT: base = buttons(f, *o)
    for k, w in ((24, '저장하기'), (25, '불러오기')):
        put(f, k, paint(base, mask(base.size, w, 18, 700, -1, 1), (16, 16, 16), (44, 42, 40)))
    return sti.write(f)

def saveload(raw): f = sti.read(raw); buttons(f, SAVE, 0, 14, (9, 28)); return sti.write(f)

def bg565(raw):
    h, w = struct.unpack_from('<HH', raw, 20); im = Image.new('RGB', (w, h))
    im.putdata([((v >> 11) * 255 // 31, (v >> 5 & 63) * 255 // 63, (v & 31) * 255 // 31) for v in struct.unpack_from('<%dH' % (w * h), raw, 64)]); return im

def locate(bg, im):
    """가장자리(글자가 없는 곳)가 배경 그림의 어디와 같은지 찾음"""
    pts = [(x, y) for x in list(range(0, 12, 3)) + list(range(im.width - 12, im.width, 3)) for y in range(2, im.height, 6)]; p, q = im.load(), bg.load()
    best = min((sum(abs(a - b) for x, y in pts for a, b in zip(p[x, y], q[X + x, Y + y])), X, Y) for Y in range(bg.height - im.height + 1) for X in range(130, 165))
    assert best[0] / len(pts) < 45, best
    return best[1:]

def intro(raws, bgraw):
    bg = bg565(bgraw); out = {}; pos = None
    for st, raw in raws.items():
        f = sti.read(raw)
        if pos is None: pos = [locate(bg, img(f, k)) for k in range(6)]
        for k, w in enumerate(MENU):
            x, y = pos[k]; b = bg.crop((x, y, x + 346, y + 44)); m = mask(b.size, w, 27 if st == 'DEPRESSED' else 29, 800, -1, 3)
            if st in ('HIGHLIGHT', 'DEPRESSED'): b.paste((238, 238, 205), (0, 0), grow(m, 5, 2.2).point(lambda v: v * 8 // 10)); col = (255, 255, 255)
            else: b.paste((14, 14, 16), (0, 0), grow(m, 5, .8)); col = (255, 255, 255) if st == 'NORMAL' else (62, 62, 62)
            b.paste(col, (0, 0), m); put(f, k, b)
        out['OPTIONS/INTROTEXT_%s.STI' % st] = sti.write(f)
    return out

def all_ui(src):
    R = lambda n: open(os.path.join(src, 'OPTIONS', n + '.STI'), 'rb').read()
    out = intro({s: R('INTROTEXT_' + s) for s in ('NORMAL', 'HIGHLIGHT', 'DEPRESSED', 'UNAVAILABLE')}, R('INTRO_BG_TEXT'))
    out['OPTIONS/OPTIONS_BUTTONS.STI'] = options(R('OPTIONS_BUTTONS')); out['OPTIONS/SAVE_LOAD_BUTTONS.STI'] = saveload(R('SAVE_LOAD_BUTTONS'))
    return out
