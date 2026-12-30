"""번역 검사. 사용: python -X utf8 tools/qa.py <묶음 번호>   원본 work/src/chunkN.tsv, 번역 work/raw/koN_*.tsv (번호<TAB>JSON 번역)"""
import glob, json, os, re, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VAR = re.compile(r'%(?:%|-?\d*l?[dsuicx])')
KEEP = re.compile(r"^(%?[A-Z]{0,3}[\d\W]*|F\d+|[A-Z]{2,4}|EWAXX.*|RFS-81.*|.*N\.?A\.?S.*)$")

def ok_char(c):
    if '\uac00' <= c <= '\ud7a3':
        try: return len(c.encode('euc-kr')) == 2
        except UnicodeEncodeError: return False
    return c in '\n\t\r' or ' ' <= c <= '~'

def check(n):
    src = {}
    for l in open(os.path.join(R, 'work', 'src', 'chunk%s.tsv' % n), encoding='utf-8'):
        i, w, j = l.rstrip('\n').split('\t'); src[int(i)] = (w, json.loads(j))
    ko = {}; err = []
    for f in sorted(glob.glob(os.path.join(R, 'work', 'raw', 'ko%s_*.tsv' % n))):
        for ln, l in enumerate(open(f, encoding='utf-8'), 1):
            if not l.strip(): continue
            try:
                i, j = l.rstrip('\n').split('\t', 1); i = int(i); t = json.loads(j); assert isinstance(t, str)
            except Exception as e: err.append('%s:%d 형식 오류 %s' % (os.path.basename(f), ln, e)); continue
            if i not in src: err.append('%d 원본에 없는 번호' % i); continue
            if i in ko: err.append('%d 중복' % i)
            ko[i] = t
    miss = [i for i in src if i not in ko]
    for i, t in ko.items():
        if i not in src: continue
        w, s = src[i]
        if not t.strip(): err.append('%d 빈 번역' % i)
        if VAR.findall(s) != VAR.findall(t): err.append('%d 변수 다름 %s -> %s' % (i, VAR.findall(s), VAR.findall(t)))
        bad = sorted({c for c in t if not ok_char(c)})
        if bad: err.append('%d 쓸 수 없는 글자 %s' % (i, bad))
        if s.count('\n') != t.count('\n'): err.append('%d 줄바꿈 수 다름' % i)
        if 'ITEMS.DBS' in w and len(t) > 29: err.append('%d 아이템 이름 %d자(29자 이내)' % (i, len(t)))
        if 'MONSTERS.DBS' in w:
            if len(t) > 23: err.append('%d 몬스터 이름 %d자(23자 이내)' % (i, len(t)))
            if s.partition('#')[1:] != t.partition('#')[1:]: err.append('%d # 꼬리표 다름' % i)
        if 'LEVELS.DBS' in w and len(t) > 29: err.append('%d 지역 이름이 김' % i)
        if s == t and re.search('[a-z]{3}', s) and not KEEP.match(s): err.append('%d 번역 안 됨: %s' % (i, s[:50]))
        if len(s) > 40 and len(t) < len(s) * 0.22: err.append('%d 너무 짧음(누락 의심)' % i)
    return src, ko, miss, err

if __name__ == '__main__':
    src, ko, miss, err = check(sys.argv[1])
    print('원본 %d, 번역 %d, 누락 %d, 오류 %d' % (len(src), len(ko), len(miss), len(err)))
    if miss: print('누락:', miss[:40])
    for e in err[:60]: print(e)
