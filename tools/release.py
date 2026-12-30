"""build/의 exe로 배포 zip을 만들고 README.md의 해시를 채운다. python -X utf8 tools/release.py"""
import hashlib,os,re,zipfile
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
Z='Wizardry8_Korean_Patch_v1.0.zip';E='build/Wizardry8_Korean_Patch.exe'
with zipfile.ZipFile(Z,'w',zipfile.ZIP_DEFLATED) as z:
    for f in(E,'README.txt','NOTO_LICENSE.txt'):
        i=zipfile.ZipInfo('Wizardry8_Korean_Patch_v1.0/'+os.path.basename(f),(2026,12,30,0,0,0));i.compress_type=zipfile.ZIP_DEFLATED
        z.writestr(i,open(f,'rb').read())
t=open('README.md',encoding='utf-8').read()
for n,f in(('zip',Z),('exe',E),('payload','work/payload.bin')):
    b=open(f,'rb').read()
    for k in('md5','sha256'):
        t,c=re.subn(rf'(<!--{n}:{k}-->).*?(<!--/-->)',lambda m:f'{m[1]}`{hashlib.new(k,b).hexdigest()}`{m[2]}',t);assert c==1
    print(f,hashlib.sha256(b).hexdigest())
open('README.md','w',encoding='utf-8',newline='\n').write(t)
