"""번역문과 글꼴로 바뀐 게임 파일을 만들어 build/game 에 저장. 사용: python -X utf8 tools/build.py"""
import glob, hashlib, json, pickle, os, re, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import exe, extract as X, mkfont, mkui
ROOT = X.ROOT; SRC = X.SRC; OUT = os.path.join(ROOT, 'build', 'game')

h16 = lambda s: hashlib.sha1(s.encode()).hexdigest()[:16]      # 번역문은 영어 원문의 해시로만 연결

def table(name):
    return {k: json.loads(v) for k, v in (l.rstrip('\n').split('\t', 1) for l in open(os.path.join(ROOT, 'work', name), encoding='utf-8'))}

def load():
    """work/src(split.py 가 만든 영어 원문)와 work/raw(번역 작업 파일)에서 원문 -> 번역. merge.py 와 검수용"""
    en = {}; tr = {}
    for f in glob.glob(os.path.join(ROOT, 'work', 'src', 'chunk*.tsv')):
        for l in open(f, encoding='utf-8'):
            i, _, j = l.rstrip('\n').split('\t'); en[int(i)] = json.loads(j)
    for f in sorted(glob.glob(os.path.join(ROOT, 'work', 'raw', 'ko*_*.tsv'))):
        for l in open(f, encoding='utf-8'):
            if l.strip():
                i, j = l.rstrip('\n').split('\t', 1)
                if int(i) in en: tr[en[int(i)]] = json.loads(j)
    rules = json.load(open(os.path.join(ROOT, 'work', 'fix.json'), encoding='utf-8'))
    for k in tr:
        for a, b in rules: tr[k] = tr[k].replace(a, b)
    return en, tr

class Tr:
    def __init__(s, tr): s.tr = tr; s.miss = set()
    def __call__(s, t):
        k = t.strip(); h = h16(k)
        if h not in s.tr:
            if k: s.miss.add(k)
            return t
        i = t.index(k); return t[:i] + s.tr[h] + t[i + len(k):]

def enc(s, ciph): return struct.pack('<%dH' % len(s), *((0x9696 - ord(c)) & 0xffff if ciph else ord(c) for c in s))

def strdata(b, T):
    o = bytearray(b[:4])
    for _, s in X.strdata(b): e = enc(T(s) + '\0', True); o += struct.pack('<I', len(e)) + e
    return bytes(o)

def msg(b, T):
    c = b[4] == 1; n, pos = struct.unpack('<II', b[-8:]); off = struct.unpack_from('<%dI' % n, b, len(b) - 8 - 4 * n)
    o = bytearray(b[:5]); new = []
    for q in off:
        l, = struct.unpack_from('<I', b, q + 8); raw = X.dec(b[q + 12:q + 12 + l * 2], c); s = raw.rstrip('\0'); t = T(s) + raw[len(s):]
        new.append(len(o)); o += b[q:q + 8] + struct.pack('<I', len(t)) + enc(t, c)
    if pos: tab = len(o); o += b[pos:pos + 4]
    return bytes(o) + struct.pack('<%dI' % n, *new) + struct.pack('<II', n, tab if pos else 0)

def nsf(b, T):
    o = bytearray(); p = 0
    for a, g, z in X.nsf_groups(b):
        o += b[p:a + 1]
        for _, s in g: t = T(s); o += struct.pack('<H', len(t)) + enc(t, False)
        p = z
    return bytes(o + b[p:])

def fixed(b, size, fields, T):
    o = bytearray(b)
    for i in range(struct.unpack_from('<I', b)[0]):
        for off, ch in fields:
            q = 4 + i * size + off; s = X.dec(b[q:q + ch * 2], False).split('\0')[0]; t = T(s)
            if t != s: e = enc(t[:ch - 1], False); o[q:q + ch * 2] = e.ljust(ch * 2, b'\0')
    return bytes(o)

def wide(b, pos, room, table):
    """정해진 칸의 UTF-16 글을 table 대로 바꿈"""
    o = bytearray(b)
    for q in pos:
        s = X.dec(b[q:q + room], False).split('\0')[0]
        if s and h16(s) in table:
            e = enc(table[h16(s)] + '\0', False); assert len(e) <= room, s
            o[q:q + max(len(e), len(s) * 2 + 2)] = e.ljust(len(s) * 2 + 2, b'\0')
    return bytes(o)

def npc(b):
    """NPC.DBS 의 이름. 레코드 길이가 제각각이라 글자 자리만 찾아 원래 길이 안에서 바꿈"""
    o = bytearray(b); t = js('npc.json')
    for m in re.finditer(rb'(?:[\x20-\x7e]\0){3,}\0\0', b):
        s = m.group()[:-2].decode('utf-16le')
        if s in t and len(t[s]) <= len(s): o[m.start():m.start() + len(s) * 2] = enc(t[s], False).ljust(len(s) * 2, b'\0')
    return bytes(o)

def fonts():
    """글꼴은 mkfont.py 등이 바뀌었을 때만 다시 만듦"""
    h = hashlib.sha256()
    for n in ('mkfont.py', 'sti.py', 'exe.py'): h.update(open(os.path.join(ROOT, 'tools', n), 'rb').read())
    p = os.path.join(ROOT, 'build', 'fonts_%s.bin' % h.hexdigest()[:16])
    if not os.path.exists(p):
        os.makedirs(os.path.dirname(p), exist_ok=True); pickle.dump(mkfont.all_fonts(SRC), open(p, 'wb'))
    return pickle.load(open(p, 'rb'))

def js(n): return json.load(open(os.path.join(ROOT, 'work', n), encoding='utf-8'))

def make(T):
    out = {'Wiz8.exe': exe.patch(open(os.path.join(ROOT, 'backup', 'Wiz8.exe'), 'rb').read())}
    for r, _, fs in os.walk(SRC):
        for f in fs:
            p = os.path.join(r, f); rel = 'Data/' + os.path.relpath(p, SRC).replace('\\', '/'); b = open(p, 'rb').read()
            if f == 'STRINGDATA.DAT': n = strdata(b, T)
            elif f.endswith('.MSG') or f in ('ITEMDESC.DBS', 'SPELLDESC.DBS'): n = msg(b, T)
            elif f.endswith('.NSF'): n = nsf(b, T)
            elif f == 'ITEMS.DBS': n = fixed(b, 269, [(0, 30)], T)
            elif f == 'MONSTERS.DBS': n = fixed(b, 663, [(48, 24), (96, 24), (144, 24)], T)   # 0번 칸은 내부 이름이라 그대로
            elif f == 'FACT.DBS': n = wide(b, [8 + i * 472 + o for i in range(807) for o in (52, 252)], 200, table('journal.tsv'))
            elif f == 'SPELLTABLES.DBS': n = wide(b, [420 + i * 704 for i in range(150)], 50, {h16(k): v for k, v in js('spells.json').items()})
            elif f == 'NPC.DBS': n = npc(b)
            elif f == 'LEVELS.DBS': continue                                                 # 내부 이름. 화면 이름은 STRINGDATA
            else: continue
            if n != b: out[rel] = n
    for k, v in {**fonts(), **mkui.all_ui(SRC)}.items(): out['Data/' + k] = v
    return out

if __name__ == '__main__':
    same = Tr({})                      # 번역 없이 다시 쌓으면 원본과 같아야 함
    for r, _, fs in os.walk(SRC):
        for f in fs:
            b = open(os.path.join(r, f), 'rb').read()
            if f == 'STRINGDATA.DAT': assert strdata(b, same) == b
            elif f.endswith('.MSG') or f in ('ITEMDESC.DBS', 'SPELLDESC.DBS'): assert msg(b, same) == b, f
            elif f.endswith('.NSF'): assert nsf(b, same) == b, f
    T = Tr(table('ko.tsv')); out = make(T)
    print('번역 %d줄, 파일 %d개, %d KB, 영어로 남긴 줄(약자, 기호, 빈칸 표시 등) %d' % (len(T.tr), len(out), sum(map(len, out.values())) // 1024, len(T.miss)))
    for k, v in out.items():
        p = os.path.join(OUT, k); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'wb').write(v)
