"""work/src/all.tsv 의 중복을 빼고 묶음(work/src/chunkN.tsv: 번호<TAB>출처<TAB>JSON 영어)으로 나눔. 사용: python tools/split.py 8"""
import json, os, re, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
N = int(sys.argv[1]) if len(sys.argv) > 1 else 8
SKIP = re.compile(r'^(EMPTY|Spare\d*|Death\d\d|<.*>|[\W\d_]*|.)$')
seen = {}; rows = []
for l in open(os.path.join(R, 'work', 'src', 'all.tsv'), encoding='utf-8'):
    f, k, j = l.rstrip('\n').split('\t'); s = json.loads(j)
    key = s.strip()
    if key in seen or SKIP.match(key): continue
    seen[key] = 1; rows.append((f, k, key))
order = lambda r: (0 if 'STRINGDATA' in r[0] else 1 if 'DBS' in r[0] else 2 if r[0].startswith('MESSAGES') else 3 if r[0].startswith('NPC') else 4)
rows.sort(key=lambda r: order(r))
tot = sum(len(r[2]) + 25 for r in rows); lim = tot / N; c = 1; acc = 0; out = {}
for i, r in enumerate(rows, 1):
    if acc > lim * c and c < N and r[0] != prev: c += 1
    out.setdefault(c, []).append((i,) + r); acc += len(r[2]) + 25; prev = r[0]
for c, v in out.items():
    with open(os.path.join(R, 'work', 'src', 'chunk%d.tsv' % c), 'w', encoding='utf-8', newline='\n') as o:
        for i, f, k, s in v: o.write('%d\t%s:%s\t%s\n' % (i, f, k, json.dumps(s, ensure_ascii=False)))
    print(c, len(v), '문장', sum(len(x[3]) for x in v), '자', v[0][1], '~', v[-1][1])
