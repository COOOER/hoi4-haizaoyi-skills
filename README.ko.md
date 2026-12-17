<p align="right">
<a href="README.md">简体中文</a> | <a href="README.en.md">English</a> | <a href="README.ja.md">日本語</a> | <strong>한국어</strong>
</p>

# hoi4-haizaoyi-skills · 해조이의 HOI4 모딩 스킬 컬렉션

`SKILL.md` 스킬 메커니즘을 지원하는 AI 코딩 어시스턴트(더우바오, Claude Code 등)를 위한 『Hearts of Iron IV』 모드 개발 스킬 팩으로, **해조이(海藻怡/Haizaoyi)**가 정리하고 유지 관리합니다.
세 개의 스킬은 각각 독립적이며 개별로 사용하거나 컬렉션 전체로 설치할 수 있습니다.

## 스킬 목록

| 스킬 폴더 | 용도 | 규모 |
|---|---|---|
| [`hoi4-haizaoyi-formulas/`](./hoi4-haizaoyi-formulas/) | 중국어 퀵 레퍼런스: Defines 상수와 공식, Modifier / Effect / Trigger의 중국어 의미, 장비와 대대 편제 코드, AI 전략, 진영 시스템, On_Actions 훅, 괴뢰국 자치 레벨, 국경 전쟁 템플릿, 그리고 부품 필드 맵 `field-maps`와 제작 튜토리얼 `cookbook` | 112파일 / 약 3.3 MB |
| [`hoi4-haizaoy-localisation/`](./hoi4-haizaoy-localisation/) | 바닐라 중국어 localization key ↔ 텍스트 상호 조회(국책 / 이벤트 / 국가 정신 / 기술 / 건물 / 지휘관 / 특성 / 진영 / 결의), 453개 바닐라 `.gui` 빈 템플릿의 파일명과 디렉터리 구조 목록 포함 | 456파일 / 약 21 MB |
| [`hoi4-haizaoyi-doc/`](./hoi4-haizaoyi-doc/) | HOI4DOC 공식 스크립트 문법 라이브러리(영어 원문 2774개 항목 + 지원 스코프/타겟/바로 복사 가능한 코드 예제), 순수 Python 표준 라이브러리 쿼리 스크립트 포함. 코드 작성 전 스코프를 확인하여 Invalid Scope / Malformed token 방지 | 14파일 / 약 2.3 MB |

> 참고: `hoi4-haizaoy-localisation` 폴더명의 `haizaoy`는 역사적 철자 오류로 `i`가 하나 빠져 있습니다. 스킬 내부의 `name` 필드는 폴더와 일치시켜 두었습니다. 이후 버전에서 `hoi4-haizaoyi-localisation`으로 통일할 수 있습니다.

## 설치

### 방법 1: 컬렉션 전체 클론

```bash
git clone https://github.com/COOOER/hoi4-haizaoyi-skills.git
```

필요한 하위 폴더를 AI 어시스턴트의 사용자 스킬 디렉터리로 복사(또는 심볼릭 링크)합니다. 더우바오 예시:

```bash
mkdir -p ~/.doubao/agent_mode/workspace/.user_skills
cp -r hoi4-haizaoyi-skills/hoi4-haizaoyi-formulas      ~/.doubao/agent_mode/workspace/.user_skills/
cp -r hoi4-haizaoyi-skills/hoi4-haizaoy-localisation  ~/.doubao/agent_mode/workspace/.user_skills/
cp -r hoi4-haizaoyi-skills/hoi4-haizaoyi-doc           ~/.doubao/agent_mode/workspace/.user_skills/
```

### 방법 2: 단일 스킬만 설치

```bash
git clone --depth 1 https://github.com/COOOER/hoi4-haizaoyi-skills.git /tmp/haizaoyi-skills
cp -r /tmp/haizaoyi-skills/hoi4-haizaoyi-doc ~/.doubao/agent_mode/workspace/.user_skills/
```

설치 후 새 세션을 시작하면 스킬이 인식됩니다. 각 스킬의 자세한 사용법, 쿼리 명령, 유지 관리 설명은 각 폴더의 `SKILL.md`를 참고하세요.

## 디렉터리 구조

```text
hoi4-haizaoyi-skills/
├── README.md                      # 이 파일(중국어, 기본)
├── README.en.md                   # 영어 README
├── README.ja.md                   # 일본어 README
├── README.ko.md                   # 한국어 README
├── NOTICE.md                      # 서드파티 출처와 저작권 고지(사용 전 필독)
├── LICENSE                        # MIT License(스크립트 / 코드)
├── LICENSE-CC-BY-SA-4.0.txt       # CC BY-SA 4.0 법적 텍스트(오리지널 데이터 / 문서)
├── hoi4-haizaoyi-formulas/        # 중국어 퀵 레퍼런스 스킬
│   ├── SKILL.md
│   ├── scripts/
│   ├── references/
│   └── NOTICE.md
├── hoi4-haizaoy-localisation/     # localization 조회 스킬
│   ├── SKILL.md
│   ├── scripts/
│   ├── references/
│   └── NOTICE.md
└── hoi4-haizaoyi-doc/             # HOI4DOC 문법 템플릿 스킬
    ├── SKILL.md
    ├── scripts/
    ├── references/
    └── NOTICE.md
```

## 라이선스

- **스크립트와 코드**(각 스킬의 `scripts/` 아래 Python 등): [MIT License](./LICENSE)
- **해조이가 직접 정리한 데이터, 튜토리얼, 문서**(`SKILL.md`, 퀵 레퍼런스 표, 템플릿, 튜토리얼 등): [CC BY-SA 4.0](./LICENSE-CC-BY-SA-4.0.txt), 저작자 표시 "海藻怡"; 파생 저작물은 동일한 조건으로 공유해야 합니다.
- **서드파티 출처 콘텐츠**(hoi4doc.dev에서 수집한 데이터, hagane.works / 钢之工坊의 튜토리얼과 전사 표, Paradox 게임 파일 발췌, 즈후 및 다른 저자들의 글 등): **본 저장소 라이선스로 허가되지 않습니다**. 저작권은 원래 권리자에게 있으며, 자세한 내용은 [NOTICE.md](./NOTICE.md)를 참고하세요.

## 면책 조항

『Hearts of Iron IV』 및 관련 이름, 로고, 게임 텍스트, 스크립트, 소재의 저작권과 상표는 모두 **Paradox Interactive**에 귀속됩니다. 본 저장소는 커뮤니티가 만든 모딩 참고 자료이며 **비공식 작품으로, Paradox Interactive와 제휴, 보증, 연관 관계가 없습니다**.

## 작성자 및 피드백

해조이(海藻怡/Haizaoyi) · QQ: 1297517540 · GitHub: [@COOOER](https://github.com/COOOER)

항목 추가, 정정, 버전 업데이트를 위한 Issue / PR을 환영합니다.
