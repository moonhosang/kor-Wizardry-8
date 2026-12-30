"""work/raw 의 번역을 합쳐 work/ko.tsv(원문 해시<TAB>번역)로 저장. 표기는 work/fix.json 으로 통일"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build
en, tr = build.load(); left = [i for i, s in en.items() if s not in tr]
if left: raise SystemExit('번역이 덜 됐습니다: %d줄 %s' % (len(left), left[:20]))
with open(os.path.join(build.ROOT, 'work', 'ko.tsv'), 'w', encoding='utf-8', newline='\n') as f:
    for i in sorted(en): f.write('%s\t%s\n' % (build.h16(en[i]), json.dumps(tr[en[i]], ensure_ascii=False)))
print('번역', len(en))
