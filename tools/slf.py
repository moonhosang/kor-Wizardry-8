"""Wizardry 8 SLF 보관 파일 읽기. 사용: python slf.py <게임 폴더> <출력 폴더>  (게임 폴더는 읽기만 함)"""
import os, struct, sys

class Slf:
    def __init__(self, path):
        self.h = open(path, 'rb')
        head = self.h.read(532)
        n = struct.unpack('<i', head[512:516])[0]
        self.h.seek(-n * 280, 2)
        t = self.h.read()
        self.e = {}
        for i in range(n):
            r = t[i * 280:(i + 1) * 280]
            self.e[r[:256].split(b'\0')[0].decode('cp1252').upper()] = struct.unpack('<II', r[256:264])

    def read(self, name):
        o, l = self.e[name.upper()]
        self.h.seek(o)
        return self.h.read(l)

EXT = ('.MSG', '.DBS', '.NSF', '.TXT', '.DAT', '.INI')

if __name__ == '__main__':
    game, out = sys.argv[1:3]
    s = Slf(os.path.join(game, 'Data', 'DATA.SLF'))
    n = 0
    for k in s.e:
        if k.endswith(EXT) or k.startswith('FONTS\\') or 'FONT' in os.path.basename(k):
            p = os.path.normpath(os.path.join(out, k.replace('\\', '/')))
            if not p.startswith(os.path.normpath(out)): raise SystemExit('bad path ' + k)
            os.makedirs(os.path.dirname(p), exist_ok=True)
            open(p, 'wb').write(s.read(k)); n += 1
    print(n, 'files')
