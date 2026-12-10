# SCENARIO MAKER

**[콘텐츠리움(Contentrium)](https://github.com/contentriumkorea)에서 만든 시나리오 작성 스킬입니다.**

간단한 아이디어를 이야기 방향, 장면, 자연스러운 한국어 시나리오로 발전시키는 공통 Agent Skills 스킬입니다. Codex·Claude Code·Cursor·Gemini CLI·GitHub Copilot·Windsurf·OpenCode의 설치 경로와 웹 AI용 지식 파일을 제공합니다. 실제 각본과 영상 사례에서 정리한 작법을 로컬 자료로 보관하므로 일반적인 집필 때마다 레퍼런스를 다시 검색할 필요가 없습니다.

## 지원하는 콘텐츠

| 콘텐츠 | 길이 | 작성의 중심 |
|---|---|---|
| 단편영화 | 5–10분 | 인물의 목적·선택·관계 변화와 결말 |
| 홍보영상 | 30초–2분 | 실제 서비스·제품의 역할과 사용자 경험 |
| 숏폼 콘텐츠 | 30초–1분 | 하나의 관심, 선명한 진행, 기대에 맞는 결과 |

## 아이디어에서 완성 대본까지

1. 사용자가 던진 소재·감정·메시지·장면에서 이야기의 출발점을 찾습니다.
2. 서로 다른 전개 2–3개를 만들고 추천 이유를 먼저 제시합니다.
3. 사용 가능한 선택창으로 방향을 고르고, 필요한 조건만 보완합니다. 자유 입력은 추가 조건을 위한 수단입니다.
4. 인과관계, 인물의 목적, 장면의 변화, 결말을 설계하고 실제 지문과 대사를 작성합니다.
5. 사례 기반 작법과 한국어 문장 기준으로 퇴고한 뒤 형식·분량·서식을 확인합니다.

이미 방향을 정했거나 “질문 없이 바로 써줘”라고 요청하면 필요한 가정을 밝히고 집필합니다. 사용자가 선택하지 않은 이야기로 임의 변경하거나 빈 기획서를 숙제로 넘기지 않습니다.

## 설치와 사용

**[설치 파일 받기](https://github.com/contentriumkorea/scenario-maker/releases/latest)** · **[AI 프로그램별 설치 안내](docs/installation.md)**

| 사용 환경 | 제공하는 방식 |
|---|---|
| Codex, Claude Code, Cursor, Gemini CLI, Copilot, Windsurf, OpenCode | 공통 `scenario-maker/` 스킬 폴더 설치 |
| Claude 웹의 커스텀 스킬 기능 | 설치용 ZIP 업로드 |
| ChatGPT 프로젝트, Gemini Gems, 지침·파일을 받는 웹 AI | 짧은 Web Instructions + 전체 Knowledge 파일 |

표시 이름은 **SCENARIO MAKER**, 표준 식별자는 `scenario-maker`입니다. [프로그램별 경로](docs/installation.md)에 폴더 전체를 넣거나, Node.js가 있다면 커뮤니티 Skills CLI에서 설치 대상을 선택할 수 있습니다.

```shell
npx skills@1.7.0 add contentriumkorea/scenario-maker --skill scenario-maker
```

위 CLI는 선택 사항이며 각 AI 회사의 공식 설치 프로그램은 아닙니다. 기존 설치가 있으면 같은 위치를 업데이트하고 중복 설치하지 마세요. 네이티브 질문 도구가 없는 환경에서는 번호 선택지를 사용합니다. 웹의 지침+자료 방식은 네이티브 스킬 설치와 구분됩니다.

사용 예시:

```text
SCENARIO MAKER로 오래된 수선집 배경의 7분 단편을 만들고 싶어.
두 배우와 한 장소로 촬영 가능한 이야기 3개와 추천안을 먼저 제안해줘.
```

```text
SCENARIO MAKER로 마을 도서관의 따뜻한 60초 홍보 시나리오를 써줘.
배우는 1명이고 내레이션 없이 작은 행동으로 공간의 역할이 드러났으면 해.
질문 없이 추천 방향으로 작성해줘.
```

```text
SCENARIO MAKER로 이 아이디어를 45초 숏폼으로 발전시켜줘.
첫 5초 안에 자극적인 훅을 보여주고, 화면 자막은 두 번만 사용해줘.
```

## 숏폼의 첫 5초

숏폼에는 **시작 후 5초 이내에 자극적인 훅**을 보여주는 필수 제작 규칙이 들어 있습니다. 놀라운 결과 선공개, 예상 깨기, 강한 궁금증, 즉각적인 긴장 등으로 첫 관심을 만듭니다. 실제 화면·발화와 노출 시각을 쓰고, 뒤의 전개에서 그 기대를 회수합니다. 이 기준은 사용자가 정한 제작 방향이며 조회수 보장을 의미하지 않습니다. [설계 예시와 검수 기준](references/short-form.md)

## 시나리오 문서 서식

사용자가 제공한 《택시운전사》 시나리오 PDF의 문자·좌표·레이아웃을 분석해 문서 규칙과 생성기를 포함했습니다.

- 지문: 함초롬바탕 10pt, 고정 줄 간격 16pt.
- 장면 제목: `1. 장소 / 낮`, 11pt 굵게·밑줄.
- 대사는 실제 `인물명 → Tab → Tab → 대사`를 같은 문단에 쓰고 들여쓰기·내어쓰기를 사용하지 않는다. 인물명·발화는 굵게, 괄호 지시는 보통 굵기. 지문과 대사 사이의 여백은 빈 문단으로 만든다. 사용자 지정 서식이 우선한다.
- 괄호 속 연기 지시: 보통 굵기. 발화와 지시문이 한 문단 안에서 구분됩니다.
- 표지, 문단 간격, 작은 장소 표제, 자막, 페이지 넘김, 쪽 번호, 끝 표기까지 별도로 규정합니다.

[상세 서식 지침](references/screenplay-layout.md) · [편집 가능한 견본](assets/screenplay-template.docx) · [서식 프로필](assets/taxi-driver-layout.json)

표지 제목의 원래 글꼴명은 PDF에서 확인되지 않았습니다. 견본의 HY궁서B는 명시적 대체 글꼴입니다. Word에서 보정한 설정이므로 다른 렌더러에서는 재검수가 필요합니다. 채팅의 Markdown만으로 pt·mm·탭 위치를 재현했다고 주장하지 않습니다.

## DOCX 생성

일반적인 대본 집필에는 Python이나 Word가 필요하지 않습니다. 정확한 문서 서식으로 내보낼 때 다음 도구를 사용합니다. 구조화 입력은 스킬이 작성하며 초보자에게 JSON 작성을 요구하지 않습니다.

```shell
python -m pip install -r requirements.txt
python scripts/build_screenplay_docx.py assets/screenplay-example.json screenplay.docx
```

Windows에 Microsoft Word가 설치되어 있다면 다음 명령으로 PDF를 만들 수 있습니다.

```powershell
pwsh -File scripts/export_word_pdf.ps1 -InputDocx screenplay.docx -OutputPdf screenplay.pdf
```

생성기는 기존 파일을 기본적으로 덮어쓰지 않습니다. 의도적으로 다시 생성할 때만 `--replace` 또는 `-Replace`를 사용합니다. 글꼴은 포함되어 있지 않으므로 상세 지침에 지정한 글꼴을 별도로 갖춰야 합니다. 다른 운영체제에서는 사용 가능한 문서 렌더러를 사용하고 모든 페이지를 시각적으로 검수하세요.

제공된 견본은 서식을 보여 주는 자체 창작 예문이며 5–10분짜리 완성 단편의 상영시간 검증 사례가 아닙니다. 개발 환경에서 3쪽 견본과 긴 대사·들여쓰기 예외 문서를 렌더링했고 28개 서식 검사를 통과했습니다. 이는 이야기의 흥행·품질을 보증한다는 뜻이 아닙니다.

## 주요 자료

| 자료 | 내용 |
|---|---|
| [SKILL.md](SKILL.md) | 스킬의 진입점과 집필 절차 |
| [스토리 발전](references/story-development.md) | 브레인스토밍, 인과관계, 장면 설계, 결말과 개선 |
| [제안과 선택](references/choice-workflow.md) | 구체적인 안을 먼저 제시하는 선택창 흐름 |
| [구조 선택](references/structures.md) | 목적에 맞는 서사 구조와 오용 방지 |
| [실제 각본 사례](references/screenplay-cases.md) | 사전 조사한 사례의 작동 방식과 적용 절차 |
| [작법 실습](references/craft-lab.md) | 자체 예문을 통한 문장·장면 개선 |
| [한국어 문장 기준](references/korean-style.md) | 지문과 대사가 자연스럽게 읽히는 기준 |
| [조사 출처](references/sources.md) | 자료 출처와 확인 범위 |

원본 영화 시나리오 PDF, 전체 추출문, 영상, 글꼴 파일은 포함하지 않습니다. 외부 사례의 원문을 복제하는 대신 자체 분석과 집필 규칙을 담았습니다. 새 연구나 최신 정보가 필요하면 사용자의 요청과 작업의 사실 확인 요구에 맞춰 별도로 확인합니다.

## 호환성과 배포 검증

기본 집필은 특정 질문 API, Codex 모드, 유료 영상 도구에 의존하지 않습니다. `agents/openai.yaml`은 선택적 Codex 표시 정보입니다. Python 생성기는 로드된 스킬 위치에서 자료를 찾고, Windows Word 변환기는 선택 기능으로 분리했습니다. 지정 글꼴이나 렌더러가 없으면 정확한 서식 검증 완료를 주장하지 않습니다.

검증 범위는 패키지 구조·참고 자료 누락·체크섬·다른 작업 폴더에서의 DOCX 생성·격리된 CLI 설치입니다. 각 서비스 계정의 실제 대화 품질과 렌더러까지 모두 검증한 것은 아닙니다. 계정·버전별 기능 차이는 [설치 안내](docs/installation.md)에서 구분합니다.

개발자는 저장소에서 다음과 같이 테스트하고 배포 파일을 만들 수 있습니다.

```shell
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python tools/build_release.py --output-dir dist
```

빌더는 설치 ZIP, 웹 실행 지침, 전체 지식 파일, SHA-256 목록을 만듭니다. 스킬 자료에서 자동 생성하므로 별도 웹 버전의 작법을 수작업으로 유지하지 않습니다. 원본 영화 PDF와 글꼴은 배포하지 않습니다.

연속된 대사는 Enter로 문단만 나누고 사이에 빈 문단을 넣지 않는다. 대화 묶음 전체의 위·아래에만 빈 문단 한 줄을 둔다. 문단 앞뒤 간격으로 대신하지 않는다. 사용자 별도 서식 지시가 우선한다.

긴 인물명 뒤에 탭 두 개를 넣으면 대사 시작이 밀리는 경우에는 탭 하나만 사용한다. DOCX 입력은 해당 대사에 `tab_count: 1`을 지정한다(기본 2). 글자 수만으로 고정 판정하지 않고 실제 배치를 확인한다. 지정 탭 위치나 들여쓰기를 추가하지 않는다.
