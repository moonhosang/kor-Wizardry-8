"""Wiz8.exe: 글자표를 만드는 함수(0x407EC0, 2,048바이트)를 '원래 252자 + 완성형 한글 2,350자'로 바꿈"""
import re, struct
VA, OFF, ROOM = 0x407EC0, 0x7EC0, 0x800
HANGUL = [c for c in range(0xAC00, 0xD7A4) if len(chr(c).encode('euc-kr', 'ignore')) == 2]
assert len(HANGUL) == 2350

def table(exe):
    """원래 함수가 넣는 252자를 차례대로 읽음"""
    b = exe[OFF:OFF + ROOM]; out = []
    for m in re.finditer(rb'\x66\xc7(?:\x00(..)|\x40\x02(..))', b[0x1d:], re.S):
        out.append(struct.unpack('<H', m.group(1) or m.group(2))[0])
    assert len(out) == 252 and out[0] == 65, (len(out), out[:3])
    return out

def patch(exe):
    lat = table(exe); n = len(lat) + len(HANGUL)
    bits = bytearray((11172 + 7) // 8)
    for c in HANGUL: bits[(c - 0xAC00) >> 3] |= 1 << ((c - 0xAC00) & 7)
    head = bytes.fromhex('5657 8b3da0b15e00 6a08 ffd7 8bf0'.replace(' ', ''))  # push esi, edi; mov edi,[malloc]; push 8; call; mov esi,eax
    assert exe[OFF:OFF + 8] == head[:8]
    code = head + b'\x68' + struct.pack('<I', n * 2) + b'\x66\xc7\x06' + struct.pack('<H', n) + b'\xff\xd7'
    code += bytes.fromhex('83c408 894604 8bf8 56 e800000000'.replace(' ', ''))
    here = len(code)
    tail = b'\xb9' + struct.pack('<I', len(lat)) + bytes.fromhex('66f3a5 33d2'.replace(' ', ''))
    loop = bytes.fromhex('0fa316 7308 8d8200ac0000 66ab 42 81faa42b0000'.replace(' ', ''))
    loop += b'\x72' + struct.pack('b', -(len(loop) + 2))
    end = bytes.fromhex('5e 8bc6 5f 5e c3'.replace(' ', ''))
    rest = 7 + len(tail) + len(loop) + len(end)      # pop esi; add esi,imm32 부터 데이터까지
    code += b'\x5e\x81\xc6' + struct.pack('<I', rest) + tail + loop + end
    assert len(code) == here + rest
    blob = code + struct.pack('<252H', *lat) + bytes(bits)
    assert len(blob) <= ROOM, len(blob)
    return exe[:OFF] + blob.ljust(ROOM, b'\x90') + exe[OFF + ROOM:]
