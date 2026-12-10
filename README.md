# SCENARIO MAKER

**아이디어 한 줄을, 읽히는 이야기와 촬영할 수 있는 대본으로.**

콘텐츠리움(Contentrium)이 만든 한국어 시나리오 작성 스킬입니다.

단편영화·홍보영상·숏폼을 만들고 싶은데 어디서 시작할지 막막할 때, 소재나 떠오른 장면 하나를 건네세요. 서로 다른 이야기 방향을 추천하고, 선택한 아이디어를 장면과 대사로 발전시키도록 돕습니다.

실제 각본과 영상 사례에서 정리한 작법을 바탕으로 브레인스토밍부터 초고, 퇴고, 편집 가능한 문서 작성까지 이어갑니다.

**[최신 스킬 다운로드](https://github.com/contentriumkorea/scenario-maker/releases/latest)** · **[내 AI 도구에 설치하기](docs/installation.md)** · **[시나리오 견본 보기](assets/screenplay-template.docx)**

## 지원하는 콘텐츠

| 콘텐츠 | 길이 | 작성의 중심 |
|---|---|---|
| 단편영화 | 5–10분 | 인물의 목적·선택·관계 변화와 결말 |
| 홍보영상 | 30초–2분 | 실제 서비스·제품의 역할과 사용자 경험 |
| 숏폼 콘텐츠 | 30초–1분 | 첫 5초의 관심을 이야기의 끝까지 이어가는 구성 |

## 막연한 아이디어도, 선택할 수 있는 이야기로

1. 사용자가 던진 소재·감정·메시지·장면에서 이야기의 출발점을 찾습니다.
2. 서로 다른 전개 2–3개를 만들고 추천 이유를 먼저 제시합니다.
3. 제안된 방향 중 마음에 드는 안을 고릅니다. 선택창을 지원하지 않는 도구에서는 번호로 답할 수 있습니다.
4. 인과관계, 인물의 목적, 장면의 변화, 결말을 설계하고 실제 지문과 대사를 작성합니다.
5. 사례 기반 작법과 한국어 문장 기준으로 퇴고한 뒤 형식·분량·서식을 확인합니다.

이미 방향이 정해졌다면 “질문 없이 바로 써줘”라고 요청하세요. 분량·출연 인원·촬영 장소 등 정해 둔 조건을 반영해 초고를 작성합니다.

## 설치와 사용

**[설치 파일 받기](https://github.com/contentriumkorea/scenario-maker/releases/latest)** · **[AI 프로그램별 설치 안내](docs/installation.md)**

| 사용 환경 | 제공하는 방식 |
|---|---|
| Codex, Claude Code, Cursor, Gemini CLI, Copilot, Windsurf, OpenCode | 공통 `scenario-maker/` 스킬 폴더 설치 |
| Claude 웹의 커스텀 스킬 기능 | 설치용 ZIP 업로드 |
| ChatGPT 프로젝트, Gemini Gems, 지침·파일을 받는 웹 AI | 짧은 Web Instructions + 전체 Knowledge 파일 |

ZIP을 내려받아 [도구별 설치 안내](docs/installation.md)에 따라 등록하세요. Node.js를 사용하는 환경이라면 아래 명령으로 설치 대상을 선택할 수도 있습니다.

```shell
npx skills@1.7.0 add contentriumkorea/scenario-maker --skill scenario-maker
```

위 명령은 선택 사항인 커뮤니티 설치 도구입니다. 기존 설치가 있다면 같은 위치에서 업데이트하세요. 웹 AI에서는 Web Instructions를 지침에, Knowledge를 참고 파일에 등록해 사용합니다. 제공되는 기능은 서비스·계정에 따라 다를 수 있습니다.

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

처음 5초 안에 시선을 붙잡는 장면이나 대사를 제안합니다. 놀라운 결과, 예상 밖의 행동, 궁금증을 남기는 상황 등 이야기와 어울리는 시작을 고르고, 뒤의 전개에서 그 기대에 답하도록 구성합니다.

“강한 훅”이라는 메모에 그치지 않고 실제 화면·대사와 등장 시점을 작성합니다. 조회수나 시청 지속 시간을 보장하는 기능은 아닙니다. [숏폼 작성 기준 보기](references/short-form.md)

## 시나리오 문서 서식

지문과 대사를 구분하기 쉽고, 작성 후 직접 고치기 편한 문서를 만듭니다. 실제 각본의 서식을 참고하되, 대사는 기본 탭과 빈 문단으로 편집하기 쉽게 구성했습니다.

- **자연스럽게 이어지는 대화:** 연속 대사 사이에는 빈 줄을 넣지 않고, 대화 묶음 위아래만 한 줄씩 띄웁니다.
- **간단한 대사 편집:** 이름 뒤 기본 탭 두 개를 사용합니다. 긴 이름 때문에 대사 위치가 밀릴 때는 한 개를 사용합니다.
- **필요한 만큼의 행동 지시:** `(한숨을 쉬며 말한다)안녕…`처럼 연기에 필요한 곳에만 짧게 붙입니다.
- **읽기 쉬운 구분:** 이름과 발화는 굵게, 괄호 속 행동은 보통 굵기로 표시합니다.
- **사용자 서식 우선:** 별도로 지정한 양식이 있다면 그 기준을 따릅니다.

[상세 서식 지침](references/screenplay-layout.md) · [편집 가능한 견본](assets/screenplay-template.docx) · [서식 프로필](assets/taxi-driver-layout.json)

표지 제목의 원래 글꼴명은 PDF에서 확인되지 않았습니다. 견본의 HY궁서B는 명시적 대체 글꼴입니다. Word에서 보정한 설정이므로 다른 렌더러에서는 재검수가 필요합니다. 채팅의 Markdown만으로 pt·mm·탭 위치를 재현했다고 주장하지 않습니다.

<details>
<summary>문서 파일로 내보내기</summary>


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

견본은 서식 확인을 위한 자체 창작 예문입니다. 상영시간을 검증한 완성 단편은 아닙니다. 글꼴과 편집기에 따라 정렬·줄바꿈·쪽 수가 달라질 수 있으므로 납품 전 실제 사용하는 프로그램에서 확인하세요.

</details>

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

## 사용 전에 확인하세요

이 스킬은 이야기를 쓰고 다듬는 도구이며, 영상을 생성하거나 촬영·편집을 대신하지 않습니다. 작품의 사실관계, 제작 가능성, 최종 표현은 사용자가 확인해야 합니다.

스킬 패키지와 설치 경로, 문서 생성 및 대사 구조를 검사했습니다. 모든 AI 서비스의 응답 품질이나 모든 문서 편집기의 화면을 동일하게 보장하지는 않습니다. [환경별 지원 범위](docs/installation.md)

<details>
<summary>개발·검증 안내</summary>

```shell
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python tools/build_release.py --output-dir dist
```

배포 패키지는 설치용 ZIP, 웹용 지침·지식 파일, 체크섬으로 구성됩니다. 원본 영화 PDF와 글꼴 파일은 포함하지 않습니다. 문서 생성 방법과 의존성은 위의 문서 내보내기 안내를 참고하세요.

</details>

<details>
<summary>English overview</summary>

SCENARIO MAKER helps develop a simple idea into a Korean screenplay for short films, promotional videos and short-form content. It offers story options, scene development, dialogue revision and editable DOCX output. Installation guides and web instruction files are included. Features and document rendering vary by host application.

</details>

---

**Made by 콘텐츠리움(Contentrium)**

[![콘텐츠리움 홈페이지](https://img.shields.io/badge/Contentrium-홈페이지_방문-181818?style=for-the-badge)](https://contentrium.com/)
