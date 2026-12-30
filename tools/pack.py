"""build/game 의 결과물을 '게임 원본과의 차이'로 바꿔 work/payload.bin 에 담음. 원본 파일의 내용은 들어가지 않음"""
import hashlib, os, struct, sys, zlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build
ROOT = build.ROOT; B = 12

def delta(a, b):
    """b 를 (a 의 어디서 몇 바이트 복사, 새 바이트) 의 나열로 바꿈"""
    idx = {}
    for i in range(0, len(a) - B + 1): idx.setdefault(a[i:i + B], i)
    ops = []; lit = bytearray(); i = 0; near = 0
    while i < len(b):
        k = b[i:i + B]; j = near + i if 0 <= near + i <= len(a) - B and a[near + i:near + i + B] == k and len(k) == B else idx.get(k)
        if j is None: lit.append(b[i]); i += 1; continue
        n = B
        while i + n < len(b) and j + n < len(a) and a[j + n] == b[i + n]: n += 1
        ops.append((bytes(lit), j, n)); lit.clear(); near = j - i; i += n
    ops.append((bytes(lit), 0, 0))
    return struct.pack('<I', len(ops)) + b''.join(struct.pack('<III', len(l), j, n) for l, j, n in ops) + b''.join(l for l, _, _ in ops)

def apply(a, d):
    n, = struct.unpack_from('<I', d); q = 4 + n * 12; o = bytearray()
    for i in range(n):
        l, j, c = struct.unpack_from('<III', d, 4 + i * 12); o += d[q:q + l]; q += l; o += a[j:j + c]
    return bytes(o)

if __name__ == '__main__':
    out = []; lits = 0
    for r, _, fs in os.walk(build.OUT):
        for f in fs:
            p = os.path.join(r, f); rel = os.path.relpath(p, build.OUT).replace('\\', '/')
            a = open(os.path.join(ROOT, 'backup', rel), 'rb').read(); b = open(p, 'rb').read(); d = delta(a, b); assert apply(a, d) == b
            out.append((rel, hashlib.sha1(a).digest(), hashlib.sha1(b).digest(), d))
    out.sort(); raw = struct.pack('<I', len(out))
    for rel, x, y, d in out: e = rel.encode(); raw += struct.pack('<I', len(e)) + e + x + y + struct.pack('<I', len(d)) + d
    z = zlib.compressobj(9, zlib.DEFLATED, -15); z = z.compress(raw) + z.flush()
    open(os.path.join(ROOT, 'work', 'payload.bin'), 'wb').write(z); print('파일', len(out), ' payload', len(z) // 1024, 'KB')
