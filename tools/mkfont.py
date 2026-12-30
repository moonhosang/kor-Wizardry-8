"""원본 글꼴에 한글 2,350자를 더함. 라틴 글자는 원본 그대로 둠"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sti
from exe import HANGUL
from PIL import Image, ImageDraw, ImageFont
F = 'C:/Windows/Fonts/'
SANS, SERIF = 'NotoSansKR-VF.ttf', 'NotoSerifKR-VF.ttf'
# 파일: (글꼴, 굵기, 크기, 방식)  ramp=단계 음영(1~4 본색, 5 그림자)  mono=본색/그림자 두 색  own=그 글꼴의 색표에서 가장 가까운 색  ink=밝은 종이 위의 짙은 글씨
CFG = {
 'FONTS/WIZ_TEXT_FONT': (SANS, 500, 11, 'ramp'), 'FONTS/WIZ_TEXT_FONT_BOLD': (SANS, 700, 11, 'ramp'),
 'FONTS/WIZ_TEXT_FONT_MONOPALETTE': (SANS, 500, 11, 'mono', 4, 5), 'FONTS/FONT12POINT1': (SANS, 500, 11, 'mono', 209, 1),
 'FONTS/FONT10ARIAL': (SANS, 500, 11, 'mono', 254, 1), 'FONTS/FONT10ARIALBOLD': (SANS, 700, 11, 'mono', 254, 1),
 'FONTS/DIALOG_FONT': (SANS, 500, 14, 'own', (247, 247, 222)), 'FONTS/OPT_DETAIL_FONT': (SANS, 500, 13, 'opt'),
 'FONTS/OPT_TITLE_FONT': (SERIF, 700, 16, 'own', (226, 222, 196)), 'FONTS/PROFESSION': (SANS, 600, 12, 'own', (238, 238, 213)),
 'FONTS/EMBOSSED': (SERIF, 700, 20, 'own', (255, 247, 231)), 'FONTS/ENGRAVED': (SERIF, 700, 20, 'own', (206, 198, 156)),
 'FONTS/BUTTONFONT': (SANS, 600, 11, 'mono', 1, 5), 'FONTS/SMFNT': (SANS, 500, 9, 'mono', 2, 0),
 'FONTS/TINYMONOFONT': (SANS, 500, 9, 'mono', 1, 0), 'FONTS/CALLIGRAPHYFONT': (SANS, 500, 10, 'mono', 3, 0),
 'FONTS/CALLIGRAPHYFONTFULLSHADOW': (SANS, 500, 10, 'mono', 3, 5), 'FONTS/SMALLFONT': (SERIF, 600, 13, 'own', (239, 156, 0)),
 'FONTS/LARGEFONT': (SERIF, 600, 14, 'own', (236, 152, 0)), 'JOURNAL/JOURNAL_FONT': (SERIF, 800, 15, 'ink', (30, 22, 12), (195, 160, 105)),
 'LEVEL LOAD/LEVELLOAD_FONT': (SERIF, 700, 18, 'own', (255, 255, 215)),
}

def near(cols, c, cache):
    if c not in cache: cache[c] = min(range(1, 255), key=lambda i: sum((a - b) ** 2 for a, b in zip(cols[i], c)))
    return cache[c]

def build(name, raw):
    f = sti.read(raw); face, wt, size, mode, *a = CFG[name]; cols = f['colors']; G = f['glyphs']
    font = ImageFont.truetype(F + face, size); font.set_variation_by_axes([wt])
    H = max(g[3] for g in G); H = max(H, size + 1)
    if mode == 'ramp' and name.endswith('BOLD'):      # 본색 4번 -> 1번 (4번은 옅은 음영으로 씀)
        t = bytes(1 if i == 4 else i for i in range(256)); G = [g[:4] + ([r.translate(t) for r in g[4]],) for g in G]
    blank = (0, 0, 2, 1, [b'\0\0'])
    G = G[:252] + [blank] * (252 - len(G)); cache = {}
    top = min(font.getbbox(chr(c))[1] for c in HANGUL[::7]); bot = max(font.getbbox(chr(c))[3] for c in HANGUL[::7])
    base = max(0, min((H - (bot - top) + 1) // 2, H - (bot - top) - 1)) - top
    shadow = not (mode == 'ink' or mode == 'mono' and a[1] == 0)
    for c in HANGUL:
        ch = chr(c); adv = max(1, round(font.getlength(ch))); w = adv + (1 if shadow else 0)
        m = Image.new('L', (w, H), 0); d = ImageDraw.Draw(m); d.fontmode = '1' if mode == 'mono' else 'L'
        d.text((0, base), ch, 255, font=font); px = m.load(); rows = []
        for y in range(H):
            r = bytearray(w)
            for x in range(w):
                v = px[x, y]; s = px[x - 1, y - 1] if x and y else 0
                if mode == 'mono': r[x] = a[0] if v else (a[1] if s else 0)
                elif mode in ('ramp', 'opt'):
                    k = 0 if v < 40 else 1 if v < 95 else 2 if v < 150 else 3 if v < 205 else 4
                    if mode == 'ramp': r[x] = (5 - k) if k else (5 if s > 110 else 0)
                    else: r[x] = k or (1 if s > 110 else 0)
                elif mode == 'ink':
                    if v >= 40: r[x] = near(cols, tuple(int(q * v / 255 + p * (1 - v / 255)) for q, p in zip(*a)), cache)
                elif v >= 32 or s > 90:
                    t = v / 255; r[x] = near(cols, tuple(int(q * t + 8 * (1 - t)) for q in a[0]), cache)
            rows.append(bytes(r))
        G.append((0, 0, w, H, rows))
    f['glyphs'] = G
    if name == 'FONTS/WIZ_TEXT_FONT' or name == 'FONTS/WIZ_TEXT_FONT_BOLD': ramp(f['colors'])
    return sti.write(f)

def ramp(cols):
    b, s = cols[1] if cols[1] != (0, 54, 0) else cols[4], cols[5]
    for i, t in ((1, 1), (2, .8), (3, .58), (4, .36)): cols[i] = tuple(round(x * t + y * (1 - t)) for x, y in zip(b, s))

PALS = 'RED GREEN PURPLE BLUE ORANGE YELLOW PINK BROWN WHITE RUST BRONZE GRAY BEIGE'.split()
def palette(raw):
    f = sti.read(raw); assert len({f['colors'][i] for i in (1, 2, 3, 4)}) == 1; ramp(f['colors']); return sti.write(f)

def all_fonts(src):
    out = {}
    for n in CFG: out[n + '.STI'] = build(n, open(os.path.join(src, n + '.STI'), 'rb').read())
    for p in PALS: out['FONTS/PALETTE%s.STI' % p] = palette(open(os.path.join(src, 'FONTS/PALETTE%s.STI' % p), 'rb').read())
    return out
