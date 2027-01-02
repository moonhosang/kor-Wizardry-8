# (kor) Wizardry 8

Wizardry 8(위저드리 8, Steam) 비공식 한국어 패치입니다. 메뉴, 캐릭터 만들기, 대화, 일지, 아이템, 주문, 몬스터를 번역했습니다(고유 문장 13,970개와 일지 333줄).

**[패치 내려받기 (v1.0)](Wizardry8_Korean_Patch_v1.0.zip)** (열린 화면에서 "Download raw file"을 누르세요)

![한국어 메인 메뉴](images/main_menu.jpg)
![게임 화면](images/ingame.jpg)

## 설치
1. 게임을 종료합니다.
2. Steam 라이브러리에서 게임 우클릭 > 관리 > "로컬 파일 탐색"으로 게임 폴더를 열고, 그곳에 압축을 풉니다.
3. `Wizardry8_Korean_Patch.exe`를 실행하고 "한국어 패치 설치"를 누릅니다.

   ![한국어 패치 설치 프로그램](images/installer.png)

   "Windows의 PC 보호" 창이 뜨면 "추가 정보 > 실행"을 누릅니다. 서명이 없는 프로그램이라 나오는 경고입니다.
4. Steam에서 게임을 실행하면 바로 한국어로 나옵니다.

## 대화창에는 영어로 입력하세요
게임에 한글 입력 기능이 없어서, NPC에게 직접 묻는 말과 수수께끼의 답은 **영어**로 써야 합니다. 쓸 수 있는 말과 뜻을 [`KEYWORDS.md`](KEYWORDS.md)에 정리했습니다. 수수께끼 답은 접어 두었습니다. 캐릭터 이름도 영어로만 지을 수 있습니다.

## 백신이 자꾸 막을 때
일부 백신이 서명 없는 설치기를 오진해 막거나 지울 수 있습니다. 먼저 백신의 **보호 기록에서 이 파일을 "허용" 또는 "복원"**한 뒤 다시 실행해 보세요. 그래도 자꾸 막으면, 내려받은 **`Wizardry8_Korean_Patch.exe` 파일 하나만** 예외로 둘 수 있습니다(**마지막 방법**). 백신 전체를 끄지는 마세요.

1. 검색에 **"Windows 보안"**을 쳐서 엽니다.
2. **"바이러스 및 위협 방지"**를 누르고, "바이러스 및 위협 방지 설정" 아래의 **"설정 관리"**를 누릅니다.
3. 맨 아래 **"제외"**에서 **"제외 추가 또는 제거"**를 누릅니다. "예"가 뜨면 누릅니다.
4. **"제외 추가 > 파일"**을 누르고, 내려받은 **`Wizardry8_Korean_Patch.exe`**를 고릅니다.

설치기는 한 번만 실행하므로, 설치가 끝나면 이 예외는 지워도 됩니다. 설치기가 하는 일은 공개된 소스 [`tools/Installer.cs`](tools/Installer.cs)에 모두 적혀 있습니다.

> 예외로 둔 파일은 백신이 검사하지 않습니다. 백신 전체를 끄지는 마세요.

## exe가 걱정된다면
소스는 [`tools/Installer.cs`](tools/Installer.cs) 파일 하나이고, 배포한 exe가 그 소스에서 나왔는지 직접 확인할 수 있습니다.

| 코드 | 하는 일 |
|---|---|
| `Find()` | 압축을 푼 위치와 Steam 라이브러리에서 게임 폴더를 찾음 (레지스트리는 Steam 설치 경로를 **읽기만** 함) |
| `Install()` | 게임의 영어 데이터를 읽어 한국어 파일을 `Data` 폴더에 만들고, `Wiz8.exe`에 한글 문자표를 넣음 |
| `Restore()` | 설치하기 전 상태로 되돌림 |

- 고치는 원본은 `Wiz8.exe`뿐입니다. 글자 코드를 글꼴 순서로 바꾸는 표(2,048바이트)를 한글까지 담은 표로 바꿉니다. 나머지는 `Data` 폴더에 새 파일로 놓이며 `DATA.SLF`는 건드리지 않습니다.
- 파일마다 SHA-1을 확인하고, 맞지 않으면 아무것도 바꾸지 않습니다. 되돌리는 데 필요한 내용은 게임 폴더의 `KoreanPatch_undo.bin`에 적어 둡니다.
- 인터넷 접속, 레지스트리 쓰기, 시작 프로그램 등록, 관리자 권한 요구가 없습니다.
- 게임 폴더에만 씁니다. 예외로, 명령줄(`/install`, `/restore`)로 실행해 실패하면 임시 폴더에 `wiz8ko_error.txt`를 남깁니다.

### 받은 파일 확인하기
| 파일 | MD5 | SHA-256 |
|---|---|---|
| `Wizardry8_Korean_Patch_v1.0.zip` | <!--zip:md5-->`6d41202ea6c248437298f86aad47be6e`<!--/--> | <!--zip:sha256-->`d50dfc58bd1f8258df91d23f7c55a250dddf1e97d3b041540a23c580ee48d7b7`<!--/--> |
| `Wizardry8_Korean_Patch.exe` | <!--exe:md5-->`1adae9121f7fc3a2bfaa60cf872772bd`<!--/--> | <!--exe:sha256-->`e1f229d7a9f022b9a1c95b7a12f6100b149e8f6a821a76efd84ca9ce294bd361`<!--/--> |
| `work/payload.bin` | <!--payload:md5-->`21a81453fc51a2b700d1f40f30c7b1cd`<!--/--> | <!--payload:sha256-->`0a97267275e9aba65580dd11d9cbdeffff2aeeec503bf227544484028b0ab475`<!--/--> |

### 직접 컴파일해서 비교하기
저장소를 내려받아 `compile.bat`을 실행하면 Windows에 들어 있는 C# 컴파일러로 `build\Wizardry8_Korean_Patch.exe`를 만들고 해시를 보여 줍니다. 빌드 시각과 모듈 ID를 고정하므로 같은 컴파일러라면 값이 같습니다. 컴파일러 버전이 다르면 값은 다를 수 있지만 기능은 같습니다.

## 제거
설치기에서 "원본으로 복원"을 누릅니다. 패치를 설치하기 직전 상태로 돌아갑니다.

## 알아두기
- Steam판 1.2.4에서 만들었습니다. 다른 버전의 `Wiz8.exe`에는 설치되지 않습니다.
- 다른 한국어 패치가 깔려 있어도 그대로 설치할 수 있고, 복원하면 그 패치가 있던 상태로 돌아갑니다.
- 설치, 재설치, 복원은 파일 단위로 검증했습니다. 게임에서는 메인 메뉴, 설정, 캐릭터 만들기, 첫 지역, 소지품, 일지까지 확인했습니다. **전투와 NPC 대화, 중반 이후 지역은 아직 직접 확인하지 못했습니다.** 잘리거나 어색한 글자는 Issues에 스크린샷으로 알려 주세요.
- 동영상과 음성은 영어이고 동영상 자막은 없습니다. 제작진 화면과 실행 파일 안의 몇몇 짧은 문구도 영어입니다.
- 번역은 Claude로 했으며 사람이 전체를 감수하지는 않았습니다.

## 저장소 구성
- `GLOSSARY.md`: 용어집과 번역 지침
- `KEYWORDS.md`: 영어로 입력해야 하는 말
- `work/`: 번역문(`ko.tsv`, `journal.tsv`, 이름표 `spells.json`, `npc.json`), 용어 통일 규칙(`fix.json`), exe에 넣는 데이터(`payload.bin`). 영어 원문은 올리지 않으며, 번역문은 원문의 해시로만 연결됩니다.
- `tools/`: 추출, 빌드, 검수 도구와 설치기 소스
- `compile.bat`: exe를 직접 컴파일
- [`PROMPTS.md`](PROMPTS.md): 만든 방법과 다시 만드는 방법

## 글꼴과 권리
글꼴은 Noto Sans KR과 Noto Serif KR의 일부 글자를 그림으로 바꾼 것입니다([SIL Open Font License 1.1](NOTO_LICENSE.txt)). 게임 원본 파일은 들어 있지 않으며 정품 게임이 필요합니다. Wizardry는 소유자의 상표이며 이 패치와 관련이 없습니다.

## 한국어 패치 목록
| 게임 | 한글 이름 | 공개한 날 | 최근 수정 |
|---|---|---|---|
| [Super Mega Baseball 4](https://github.com/moonhosang/kor-Super-Mega-Baseball-4) | 슈퍼 메가 베이스볼 4 | 2026-12-29 |  |
| [Field of Glory II](https://github.com/moonhosang/kor-Field-of-Glory-2) | 필드 오브 글로리 2 | 2026-12-30 |  |
| [Field of Glory II: Medieval](https://github.com/moonhosang/kor-Field-of-Glory-2-Medieval) | 필드 오브 글로리 2: 미디블 | 2026-12-30 |  |
| [Sengoku Jidai](https://github.com/moonhosang/kor-Sengoku-Jidai) | 전국시대 - 필드 오브 글로리 | 2026-12-30 |  |
| [Sonic Adventure DX](https://github.com/moonhosang/kor-Sonic-Adventure-DX) | 소닉 어드벤처 DX | 2026-12-30 |  |
| [Wizardry 8](https://github.com/moonhosang/kor-Wizardry-8) | 위저드리 8 | 2026-12-31 |  |
| [Stranger of Sword City](https://github.com/moonhosang/kor-Stranger-of-Sword-City) | 스트레인저 오브 소드 시티 | 2026-12-31 |  |
| [Mordheim: City of the Damned](https://github.com/moonhosang/kor-Mordheim) | 모드하임: 저주받은 자들의 도시 | 2026-12-31 |  |
| [METAL GEAR SOLID V: THE PHANTOM PAIN](https://github.com/moonhosang/kor-Metal-Gear-Solid-V) | 메탈기어 솔리드 V: 더 팬텀 페인 | 2026-12-31 | 2027-01-01 (v1.1) |
| [Warhammer: Vermintide 2](https://github.com/moonhosang/kor-Warhammer-Vermintide-2) | 워해머: 버민타이드 2 | 2026-12-31 | 2027-01-02 (v1.2.12) |
| [Heroes of Might & Magic III - HD Edition](https://github.com/moonhosang/kor-Heroes-3-HD) | 히어로즈 오브 마이트 앤 매직 3 HD | 2027-01-01 |  |
| [Mary Skelter Finale](https://github.com/moonhosang/kor-Mary-Skelter-Finale) | 신옥탑 메리스켈터 Finale | 2027-01-02 |  |
| [XenoShyft](https://github.com/moonhosang/kor-XenoShyft) | 제노쉬프트 | 2027-01-02 |  |
| [Heroes of Might and Magic III](https://github.com/moonhosang/kor-Heroes-of-Might-and-Magic-III) | 히어로즈 오브 마이트 앤 매직 III | 2027-01-02 |  |
| [Fell Seal: Arbiter's Mark](https://github.com/moonhosang/kor-Fell-Seal-Arbiters-Mark) | 펠 씰: 아비터의 표식 | 2027-01-03 |  |
| [The Witcher Adventure Game](https://github.com/moonhosang/kor-The-Witcher-Adventure-Game) | 위쳐 어드벤처 게임 | 2027-01-03 |  |
