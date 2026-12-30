"""STCI(.sti) 8비트 ETRLE 글꼴 읽기와 쓰기"""
import struct

def read(b):
    assert b[:4] == b'STCI'
    osz, ssz, tr, fl, h, w = struct.unpack_from('<IIIIHH', b, 4)
    pal, ns = struct.unpack_from('<IH', b, 24); assert fl & 8 and pal == 256
    colors = [tuple(b[64 + i * 3:67 + i * 3]) for i in range(256)]
    p = 64 + 768; data = p + ns * 16; G = []
    for i in range(ns):
        o, l, ox, oy, gh, gw = struct.unpack_from('<IIhhHH', b, p + i * 16)
        G.append((ox, oy, gw, gh, unrle(b[data + o:data + o + l], gw, gh)))
    return dict(head=b[:64], colors=colors, glyphs=G, tail=b[data + ssz:], ssz=ssz)

def unrle(r, w, h):
    rows = []; row = bytearray()
    for_i = iter(r)
    for c in for_i:
        if c == 0: rows.append(bytes(row.ljust(w, b'\0'))); row = bytearray()
        elif c & 0x80: row += b'\0' * (c & 0x7f)
        else: row += bytes(next(for_i) for _ in range(c))
    assert len(rows) == h, (len(rows), h)
    return rows

def rle(rows):
    out = bytearray()
    for r in rows:
        i = 0
        while i < len(r):
            j = i; z = r[i] == 0
            while j < len(r) and (r[j] == 0) == z and j - i < 127: j += 1
            out.append((0x80 | (j - i)) if z else (j - i))
            if not z: out += r[i:j]
            i = j
        out.append(0)
    return bytes(out)

def write(f):
    data = bytearray(); subs = bytearray()
    for ox, oy, w, h, rows in f['glyphs']:
        r = rle(rows); subs += struct.pack('<IIhhHH', len(data), len(r), ox, oy, h, w); data += r
    hd = bytearray(f['head']); struct.pack_into('<I', hd, 8, len(data)); struct.pack_into('<H', hd, 28, len(f['glyphs']))
    return bytes(hd) + b''.join(bytes(c) for c in f['colors']) + bytes(subs) + bytes(data) + f['tail']
