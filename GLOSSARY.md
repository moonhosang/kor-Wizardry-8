# Wizardry 8 한국어 용어집과 지침 (모든 번역의 기준)

## 문체
- 정통 파티 던전 RPG입니다. 판타지와 SF(우주선, 안드로이드, 블래스터)가 섞인 세계이니 중세풍으로만 몰지 않습니다.
- 직역투와 번역투, 기계 번역, 스크립트 치환 금지. 앞뒤 대사를 읽고 한 줄씩 직접, 빠짐없이 옮깁니다. 요약 금지.
- 설명과 도움말: 합니다체. 메뉴, 능력치, 아이템, 주문, 몬스터 이름: 명사형(마침표 없음). 확인 질문: "~하시겠습니까?"
- 전투 기록은 짧은 해라체: "공격이 빗나갔다!", "독에 걸렸다!"
- 하우스 규칙: 던전 RPG 이용자에게 익숙한 말은 외래어를 쓰고(파이터, 힐, 롱소드), 뜻이 필요한 상태와 능력치는 우리말로 씁니다(중독, 마비, 활력).
- "당신"은 되도록 생략합니다.

## 형식 (어기면 게임이 깨짐)
- `%s`, `%d`, `%ld`, `%%` 등 변수는 개수와 **순서**를 그대로 둡니다.
- 원문 앞뒤 공백, 줄바꿈, 앞에 붙은 기호를 유지합니다. 이어 붙는 조각 문장(" at %s", "is defending...")은 앞에 이름이 온다고 보고 옮깁니다.
- 이름 뒤 조사는 받침에 따라 달라지므로 피합니다. "%s casts %s" -> "%s: %s 시전". 꼭 필요하면 "이(가)", "을(를)".
- 몬스터 이름의 `#` 뒤(예: `Saxx# NPC 3`)는 개발용 꼬리표이니 그대로 둡니다.
- 아이템 이름은 한글 29자, 몬스터 이름은 `#` 꼬리표를 합쳐 23자 이내입니다.
- 글자는 완성형 한글 2,350자, ASCII, 원문에 있던 라틴 글자만 씁니다. 전각 기호와 한자 금지, 말줄임표는 `...`.
- 대화 열쇳말(NPC에게 묻는 낱말)은 이 용어집 표기와 **글자까지 같아야** 합니다.

## 능력치
Strength 힘(STR/Str 힘) / Intelligence 지능(지능) / Piety 신앙(신앙) / Vitality 활력(활력) / Dexterity 민첩(민첩) / Speed 속도(속도) / Senses 감각(감각)
Hit Points 생명력, HP는 그대로 / Stamina 스태미나, ST·STM은 그대로 / Spell Points 주문 점수, SP는 그대로 / Magic Power 마력 / Armor Class 방어도, AC는 그대로 / Carry Capacity 운반 한도 / Initiative 선제력 / Attack Rating 공격 수치 / Damage Absorption 피해 흡수 / Encumbrance 과적 / Fatigue 피로 / Level 레벨 / Experience Points 경험치 / To Hit 명중 / To Penetrate 관통 / Swing 휘두르기 횟수(# of Attacks 공격 횟수)

## 종족
Human 인간 / Elf 엘프 / Dwarf 드워프 / Gnome 노움 / Hobbit 호빗 / Faerie 페어리 / Lizardman 리자드맨 / Dracon 드라콘 / Felpurr 펠퍼 / Rawulf 라울프 / Mook 무크 / Trynnie 트리니 / T'Rang 트랭 / Umpani 움파니 / Rapax 라팍스 / Android 안드로이드 / Rattkin 랫킨 / Higardi 히가르디 / Rynjin 린진 / Helazoid 헬라조이드

## 직업 (약칭은 두 글자)
Fighter 파이터 / Lord 로드 / Valkyrie 발키리 / Ranger 레인저 / Samurai 사무라이 / Ninja 닌자 / Monk 몽크 / Rogue 로그 / Gadgeteer 가젯티어 / Bard 바드 / Priest 프리스트 / Alchemist 알케미스트 / Bishop 비숍 / Psionic 사이오닉 / Mage 메이지

## 기술
Sword 검 / Axe 도끼 / Polearm 장병기 / Mace & Flail 메이스와 도리깨 / Dagger 단검 / Staff & Wand 지팡이와 완드 / Shield 방패 / Modern Weapon 현대 무기 / Bow 활 / Throwing & Sling 투척과 슬링 / Martial Arts 무술 / Close Combat 근접 전투 / Ranged Combat 원거리 전투 / Dual Weapons 쌍수 무기 / Critical Strike 치명타
Locks & Traps 자물쇠와 함정 / Stealth 은신 / Music 음악 / Pickpocket 소매치기 / Scouting 정찰 / Artifacts 유물 감정 / Mythology 신화학 / Communication 화술 / Engineering 공학
Wizardry 마법학 / Divinity 신성학 / Alchemy 연금술 / Psionics 초능력 / Fire·Water·Air·Earth·Mental·Divine Magic 화염·물·바람·대지·정신·신성 마법
Power Strike 파워 스트라이크 / Power Cast 파워 캐스트 / Iron Will 강철 의지 / Iron Skin 강철 피부 / Reflextion 잔상 / Snake Speed 뱀의 속도 / Eagle Eye 매의 눈

## 전투와 상태
Berserk 광폭화 / Backstab 백스탭 / Turn Undead 언데드 퇴치 / Pray 기도 / Protect 엄호 / Defend 방어 / Breathe 브레스 / Party Formation 파티 대형 / Phased 턴 방식 / Continuous 연속 방식 / Round 라운드 / Camp 야영 / Search 탐색 / Power Level 위력 단계 / fizzle 불발 / backfire 역류 / INSTANT KILL 즉사
Drained 흡수 / Diseased 질병 / Irritated 가려움 / Nauseated 메스꺼움 / Slowed 감속 / Afraid 공포 / Poisoned 중독 / Silenced 침묵 / Hexed 저주(Hex) / Cursed(아이템) 저주받은 / Enthralled 매혹 / Insane 광기 / Blinded 실명 / Turncoat 배신 / Webbed 거미줄 / Asleep 수면 / Unconscious 기절 / Paralyzed 마비 / Dead 사망 / Missing 실종

## 주문 (이름은 어디서나 똑같이. 주문서, 두루마리도 이 이름을 씀)
Acid Splash 산성 물보라 / Bless 축복 / Charm 매료 / Frost 서리 / Energy Blast 에너지 폭발 / Heal Wounds 상처 치유 / Itching Skin 가려운 피부 / Light 빛 / Make Wounds 상처 내기 / Mind Stab 정신 찌르기 / Paralyze 마비 / Sleep 수면 / Stamina 스태미나 / Terror 공포
Blinding Flash 눈부신 섬광 / Cure Lesser Condition 가벼운 상태 치료 / Detect Secrets 비밀 감지 / Divine Trap 함정 간파 / Enchanted Blade 마법 칼날 / Guardian Angel 수호천사 / Holy Water 성수 / Identify Item 아이템 감정 / Insanity 광기 / Magic Missiles 매직 미사일 / Missile Shield 투사체 방패 / Razor Cloak 칼날 망토 / Shrill Sound 날카로운 소리 / Slow 감속 / Sonic Boom 소닉 붐 / Web 거미줄
Armorplate 철갑 / Chameleon 카멜레온 / Cure Paralysis 마비 치료 / Cure Poison 해독 / Fireball 파이어볼 / Freeze Flesh 육체 빙결 / Hypnotic Lure 최면 미끼 / Knock Knock 똑똑 / Magic Screen 마법 장막 / Mindread 독심술 / Noxious Fumes 유독 연기 / Psionic Fire 사이오닉 화염 / Rest All 전체 휴식 / Shadow Hound 그림자 사냥개 / Silence 침묵 / Whipping Rocks 돌팔매
Acid Bomb 산성 폭탄 / Armormelt 갑옷 녹이기 / Crush 압쇄 / Cure Disease 질병 치료 / Ego Whip 자아 채찍 / Element Shield 원소 방패 / Eye for an Eye 눈에는 눈 / Fire Bomb 화염 폭탄 / Haste 가속 / Iceball 아이스볼 / Remove Curse 저주 해제 / Soul Shield 영혼 방패 / Summon Elemental 정령 소환 / Superman 초인 / Ring of Fire 불의 고리 / Whirlwind 회오리바람 / X-Ray 투시
Body of Stone 돌의 육체 / Dehydrate 탈수 / Freeze All 전체 빙결 / Heal All 전체 치유 / Hex 저주 / Instant Death 즉사 / Psionic Blast 사이오닉 폭발 / Purify Air 공기 정화 / Set Portal 포털 설치 / Return to Portal 포털 귀환 / Sane Mind 온전한 정신 / Toxic Cloud 독구름
Banish 추방 / Blizzard 눈보라 / Boiling Blood 끓는 피 / Draining Cloud 흡수 구름 / Firestorm 화염 폭풍 / Lifesteal 생명 강탈 / Lightning 번개 / Might to Magic 힘을 마력으로 / Pandemonium 대혼란 / Prismic Ray 프리즘 광선 / Quicksand 유사 / Resurrection 부활 / Turncoat 배신
Asphyxiation 질식 / Cerebral Hemorrhage 뇌출혈 / Concussion 뇌진탕 / Death Cloud 죽음의 구름 / Death Wish 죽음의 소원 / Earthquake 지진 / Falling Stars 유성 낙하 / Mind Flay 정신 분쇄 / Nuclear Blast 핵폭발 / Prismic Chaos 프리즘 혼돈 / Restoration 완전 회복 / Tsunami 해일

## 세계와 이야기
Dominus 도미누스 / Dark Savant 다크 서번트 / Cosmic Lords 코스믹 로드 / Cosmic Circle 코스믹 서클 / Cosmic Forge 코스믹 포지 / Phoonzang 푼장 / Ascension Peak 승천의 봉우리 / Ascension 승천 / Destinae Dominus 데스티내 도미누스 / Astral Dominae 아스트랄 도미내 / Chaos Moliri 카오스 몰리리 / Guardia 가디아 / Helm of Serenity 평온의 투구 / Rapax Templar 라팍스 템플러 / Higardi Lunar Legion(HLL) 히가르디 루나 군단(HLL) / Imperial Umpani Federation(IUF) 움파니 제국 연방(IUF) / T'Rang Empire 트랭 제국 / United Mook Alliance 무크 연합 / Rattkin Razuka 랫킨 라주카 / Brotherhood of the Ascension 승천 형제단 / Black Box 블랙박스 / Iron Man 철인 모드
지명: Arnika 아르니카 / Trynton 트린턴 / Marten's Bluff 마튼의 절벽 / Mt. Gigas 기가스 산 / Bayjin 베이진 / Bayjin Shallows 베이진 얕은 바다 / Swamp 늪지 / Rapax Castle 라팍스 성 / Rapax Rift 라팍스 균열지 / Rapax Away Camp 라팍스 원정 야영지 / Sea Caves 바다 동굴 / Mine Tunnels 갱도 / Monastery 수도원 / Savant Tower 서번트 탑 / Mountain/Northern/South East Wilderness 산악/북부/남동부 황야

## 인물과 말투
- Vi Domina 바이 도미나: 시원시원하고 거침없는 반말 / Myles 마일스: 능글맞은 건달, 반말 / RFS-81 RFS-81: 딱딱한 기계 말투, 같은 말 반복 / Saxx 색스: 떠들썩한 음악가, 자기들끼리도 떠듦 / Madras 마드라스: 들뜬 발명가 / Tantris 탄트리스, Drazic 드라직, Sadok 사독, Z'Ant 잔트: 트랭. s를 끄는 말투는 "ㅅ"를 겹쳐 살림("그렇ㅅ다"는 쓰지 않고 "그래스스...", "다크 서번트스스")
- General Yamir 야미르 장군, Sgt. Balbrak 발브락 하사, Sgt. Rubble 러블 하사, Sgt. Glumph 글럼프 하사, Sgt. Kunar 쿠나르 하사, Pvt. Sparkle 스파클 이병, Rodan Lewarx 로단 르왁스, Urq 어크: 움파니. 군대 말투, 상관은 거친 명령조, 부하는 "~습니다!"
- Trynnie: Chief Gari 가리 족장, Shaman Das 다스 주술사, Madras, Fuzzfas 퍼즈파스: 순박하고 조심스러운 존댓말, 정신없이 빠르게
- Rattkin: Rattus Rattus 라투스 라투스, Don Barlone 돈 발로네, Milano Calzone 밀라노 칼초네: 영화 속 마피아 말투
- Rapax: King 왕, Queen 여왕, Prince 왕자, Ferro 페로, Antone 앤톤, Rafe 레이프, Sexus 섹서스, Al-Adryian 알아드리안, Al-Sedexus 알세덱서스: 고풍스럽고 거만한 하오체·하게체
- Lord Braffit 브래핏 경(점잖은 사제, 하오체), Burz 버즈(술집 주인), Anna 안나(상인, 존댓말), He'Li 헬리, Antone 앤톤, Bela 벨라(차분한 존댓말), Aletheides 알레테이데스(사이보그, 엄숙), Marten 마튼, Crock 크록(걸걸한 노인), Screg 스크레그
- Dark Savant 다크 서번트: 위압적이고 연극적인 해라체
- 플레이어 캐릭터 음성(QUOTES): 성격별로 구분. Aggressive 공격적(거침), Burly 우직(단순), Chaotic 혼돈(엉뚱), Cunning 교활(비꼼), Eccentric 괴짜, Intellectual 지적(문어체), Kindly 다정(부드러운 존댓말), Laidback 느긋, Loner 과묵(짧게)

## 아이템 이름 규칙
- +1, (U), (L), Mk 1 같은 표기는 그대로. (U) 상의, (L) 하의.
- Potion of X -> X 물약 / Scroll of X -> X 두루마리 / Book of X -> X의 책 / Powder 가루 / Bomb 폭탄 / Ring 반지 / Amulet 부적 / Helm 투구 / Cuirass 흉갑 / Gauntlets 건틀릿 / Greaves 각반 / Robes 로브 / Lt. 소형, Mod. 중형, Hv. 대형
- 무기 종류는 외래어: Long Sword 롱소드, Bastard Sword 바스타드 소드, Halberd 할버드, Bo 봉. 신화와 고유 이름은 소리대로.

## 몬스터 이름 규칙
- 크기와 상태: Lesser 하급 / Greater 상급 / Major 고위 / Vile 역겨운 / Swarming 무리 짓는 / Ravenous 굶주린
- Slime 슬라임 / Golem 골렘 / Elemental 정령 / Djinn 진 / Imp 임프 / Seeker 시커 / Swallower 삼킴이 / Hogar 호가르 / Picus 피쿠스 / Modai 모다이 / Unicorn 유니콘 / Gazer 게이저 / Rapax Warlock 라팍스 워록 / Savant Trooper 서번트 병사

## 작업 형식
- 원본 `work/src/chunkN.tsv`: `번호<TAB>출처<TAB>JSON 영어`. 번역 `work/raw/koN_01.tsv`, `koN_02.tsv` ...: `번호<TAB>JSON 한국어` (큰따옴표로 감싼 JSON 문자열, 안의 `"`는 `\"`, 줄바꿈은 `\n`).
- 출처의 파일 이름이 말하는 사람입니다(NPC_VI = 바이 도미나, RPC_는 동료일 때, VOC_는 연출 대사). 이웃한 번호는 이어지는 대사입니다.
- QUOTES의 F_/M_은 여성/남성, 뒤는 성격(AGGR, BURLY, CHAOS, CUN, ECC, INTELL, KIND, LAID, LONER)입니다.
