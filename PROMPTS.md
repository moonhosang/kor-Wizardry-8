# 이 패치를 만든 방법

Claude Code(Claude Opus 5.6)로 만들었습니다.

## A. 번역문으로 다시 만들기
1. Python 3.12에서 `pip install -r requirements.txt`
2. `NotoSansKR-VF.ttf`, `NotoSerifKR-VF.ttf`가 `C:\Windows\Fonts`에 있어야 합니다.
3. `python -X utf8 tools/slf.py <게임 폴더> backup/Data` 로 영어 원본을 꺼내고, 원본 `Wiz8.exe`를 `backup/`에 복사합니다. 메뉴 그림도 `backup/Data/OPTIONS/`에 필요합니다.
4. `tools/build.py` 로 한국어 파일을 `build/game`에 만들고, `tools/pack.py` 로 원본과의 차이만 `work/payload.bin`에 담습니다.
5. `compile.bat` 으로 exe를 만듭니다.

## B. 처음부터 번역하기
1. `tools/extract.py`와 `tools/split.py`가 영어 텍스트에서 중복을 뺀 문장을 8개 묶음(`work/src/`)으로 나눕니다.
2. 먼저 종족, 직업, 능력치, 기술, 주문, 지명, 인물 이름을 뽑아 `GLOSSARY.md`를 만듭니다. 정통 던전 RPG 말투에 맞추고, 인물마다 말투를 정합니다.
3. 묶음마다 작업자 하나씩, 8개를 동시에 번역합니다. 지시 내용:
   > GLOSSARY.md를 먼저 끝까지 읽고 반드시 따른다. 모든 줄을 직접, 빠짐없이 자연스러운 한국어로 번역한다. 요약, 문장 누락, 기계 번역, 스크립트 치환은 금지. ID와 앞뒤 줄을 문맥으로 쓴다. 결과는 `번호<TAB>번역`으로 `work/raw/`에 쓰고, `tools/qa.py`가 누락 0, 오류 0이 될 때까지 고친다.
4. 묶음끼리 갈린 표기를 `work/fix.json`에 적습니다.
5. `tools/qa.py`로 누락, 변수, 길이, 쓸 수 없는 글자를 검사하고 `tools/merge.py`로 `work/ko.tsv`를 만듭니다.

## 기술 메모
- `Data/DATA.SLF`는 압축 없는 묶음 파일이고, `Data` 폴더에 같은 이름의 파일이 있으면 그쪽이 우선합니다.
- 화면 글자는 UTF-16이지만, `Wiz8.exe`가 만드는 "문자 코드 → 글꼴 그림 번호" 표에 라틴 문자만 있어 한글은 나오지 않습니다. 이 표를 만드는 함수를 같은 크기 안에서 다시 써서 KS X 1001 한글 2,350자를 원래 252자 뒤에 이어 붙였습니다. 다른 부분은 건드리지 않습니다.
- 글꼴(STI, 8비트 색표와 투명 압축) 21개에 한글 그림을 더했습니다. 글꼴마다 원래 색과 그림자를 맞췄습니다.
- `STRINGDATA.DAT`의 글은 위치마다 다른 값으로 가려져 있습니다. 자세한 형식은 `tools/extract.py`에 있습니다.
- 대화 파일(NSF)의 질문 단어는 ASCII 대문자로 비교하므로 바꾸지 않았습니다.
