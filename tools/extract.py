"""backup/Data 의 영어 원본에서 문장을 뽑아 work/src/all.tsv (파일<TAB>위치<TAB>JSON 영어) 로 저장"""
import json, os, re, struct, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'backup', 'Data')

def dec(b, ciph):
    u = struct.unpack('<%dH' % (len(b) // 2), b)
    return ''.join(chr((0x9696 - x) & 0xffff if ciph else x) for x in u)

def strdata(b):
    n, = struct.unpack_from('<I', b); p = 4
    for i in range(n):
        l, = struct.unpack_from('<I', b, p); yield i, dec(b[p + 4:p + 4 + l], True).rstrip('\0'); p += 4 + l
    assert p == len(b)

def msg(b):
    """MSG, ITEMDESC, SPELLDESC: u32 판, u8 암호 여부, 문장마다 (8바이트, u32 글자 수, 본문).
    끝: [MSG만 u32 0xffffffff], 문장 위치 u32 x n, u32 n, u32 표 위치(DESC는 0)"""
    c = b[4]; n, pos = struct.unpack('<II', b[-8:]); tab = len(b) - 8 - 4 * n
    off = struct.unpack_from('<%dI' % n, b, tab); end = pos or tab; p = 5
    for i in range(n):
        assert off[i] == p, (i, off[i], p)
        l, = struct.unpack_from('<I', b, p + 8)
        yield i, dec(b[p + 12:p + 12 + l * 2], c == 1).rstrip('\0'); p += 12 + l * 2
    assert p == end, (p, end)

OKC = set(range(32, 127)) | {9, 10, 13} | set(range(0x82, 0x9a)) | set(range(0xa1, 0x100)) | {0x2013, 0x2014, 0x2018, 0x2019, 0x201c, 0x201d, 0x2026}
def nsf_groups(b):
    """대사 묶음: u8 개수, (u16 글자 수, 본문) x 개수. (묶음 위치, [(본문 위치, 문장)], 끝) 을 돌려줌"""
    p = 0
    while p + 3 < len(b):
        c = b[p]; q = p + 1; g = []
        if 1 <= c <= 60:
            for _ in range(c):
                if q + 2 > len(b): break
                l, = struct.unpack_from('<H', b, q)
                if not 0 < l < 4000 or q + 2 + l * 2 > len(b): break
                u = struct.unpack_from('<%dH' % l, b, q + 2)
                if not all(x in OKC for x in u): break
                g.append((q, ''.join(map(chr, u)))); q += 2 + l * 2
            if len(g) == c and any(ch.isalpha() for _, t in g for ch in t):
                yield p, g, q; p = q; continue
        p += 1

def nsf(b):
    for _, g, _ in nsf_groups(b): yield from g

def fixed(b, size, fields, head=4):
    n, = struct.unpack_from('<I', b)
    assert (len(b) - head) == n * size, (len(b), n, size)
    for i in range(n):
        for off, chars in fields:
            s = dec(b[head + i * size + off:head + i * size + off + chars * 2], False).split('\0')[0]
            yield '%d.%d' % (i, off), s

def main():
    rows = []
    def add(rel, it):
        for k, s in it:
            if s.strip(): rows.append((rel, str(k), s))
    for r, _, fs in os.walk(SRC):
        for f in sorted(fs):
            p = os.path.join(r, f); rel = os.path.relpath(p, SRC).replace('\\', '/'); b = open(p, 'rb').read()
            if f == 'STRINGDATA.DAT': add(rel, strdata(b))
            elif f.endswith('.MSG') or f in ('ITEMDESC.DBS', 'SPELLDESC.DBS'): add(rel, msg(b))
            elif f.endswith('.NSF'): add(rel, nsf(b))
            elif f == 'ITEMS.DBS': add(rel, fixed(b, 269, [(0, 30)]))
            elif f == 'MONSTERS.DBS': add(rel, fixed(b, 663, [(0, 24), (48, 24), (96, 24), (144, 24)]))
            elif f == 'LEVELS.DBS': add(rel, fixed(b, 216, [(0, 30)]))
    os.makedirs(os.path.join(ROOT, 'work', 'src'), exist_ok=True)
    with open(os.path.join(ROOT, 'work', 'src', 'all.tsv'), 'w', encoding='utf-8', newline='\n') as o:
        for r in rows: o.write('%s\t%s\t%s\n' % (r[0], r[1], json.dumps(r[2], ensure_ascii=False)))
    import collections
    g = collections.defaultdict(lambda: [0, set()])
    for rel, k, s in rows:
        d = g[rel.split('/')[0] if 'DBS' not in rel else rel]; d[0] += 1; d[1].add(s)
    allu = set()
    for k, (n, u) in sorted(g.items()):
        allu |= u; print('%-26s %6d문장  중복 제외 %6d  영문 %8d자' % (k, n, len(u), sum(map(len, u))))
    print('합계 중복 제외', len(allu), '문장', sum(map(len, allu)), '자', sum(len(s.split()) for s in allu), '단어')

if __name__ == '__main__': main()
