<p align="center">
  <img src="docs/cover.png" alt="SCENARIO MAKER — 아이디어 한 줄에서 이야기의 마지막 장면까지" width="100%">
</p>

<h1 align="center">SCENARIO MAKER</h1>

<p align="center">
  <strong>아이디어 한 줄을, 읽히는 이야기와 촬영할 수 있는 대본으로.</strong><br>
  단편영화 · 홍보영상 · 숏폼을 위한 콘텐츠리움의 한국어 시나리오 작성 스킬
</p>

<p align="center">
  <a href="https://github.com/contentriumkorea/scenario-maker/releases/latest"><img src="https://img.shields.io/github/v/release/contentriumkorea/scenario-maker?label=Release&amp;color=173D35" alt="최신 릴리스"></a>
  <a href="docs/installation.md"><img src="https://img.shields.io/badge/Format-Agent_Skill-173D35" alt="Agent Skill 형식"></a>
  <a href="references/korean-style.md"><img src="https://img.shields.io/badge/Writing-Korean-D5A758" alt="한국어 시나리오"></a>
</p>

<p align="center">
  <a href="#빠르게-시작하기">설치하기</a> ·
  <a href="https://github.com/contentriumkorea/scenario-maker/releases/latest">다운로드</a> ·
  <a href="#사용-모습">사용 모습</a> ·
  <a href="docs/installation.md">상세 안내</a>
</p>

---

## 빠르게 시작하기

아이디어나 떠오른 장면 하나면 시작할 수 있습니다. 설치 파일을 내려받아 사용 중인 AI 도구에 등록하세요.

<p align="center"><a href="https://github.com/contentriumkorea/scenario-maker/releases/latest"><img src="docs/download.png" alt="최신 스킬 다운로드" width="310" height="55"></a></p>

Node.js가 있다면 아래 커뮤니티 설치 도구로 설치 대상을 선택할 수도 있습니다.

```sh
npx skills@1.7.0 add contentriumkorea/scenario-maker --skill scenario-maker
```

[AI 도구별 설치 및 업데이트 안내 →](docs/installation.md)

## 이야기가 막힐 때, 다음 장면까지

| 01 · 방향을 제안합니다 | 02 · 장면으로 발전시킵니다 | 03 · 읽히는 대본으로 다듬습니다 |
| :--- | :--- | :--- |
| **무엇을 쓸지 함께 고르기** | **인물의 선택이 이야기를 움직이게** | **자연스러운 지문과 대사** |
| 서로 다른 전개 2–3개와 추천 이유를 먼저 제시합니다. | 목적·갈등·행동·결말을 연결하고 실제 장면을 작성합니다. | 사례 기반 작법으로 퇴고하고 편집 가능한 문서로 정리합니다. |

기획서를 빈칸부터 채울 필요는 없습니다. 소재·감정·메시지·장면 중 떠오른 것을 말하세요. 이미 방향이 정해졌다면 “질문 없이 바로 써줘”라고 요청할 수 있습니다.

## 사용 모습

<p align="center"><img src="docs/workflow.png" alt="편의점과 우산이라는 소재를 방향 제안, 장면 설계, 대사 작성으로 발전시키는 작업 흐름 도식" width="100%"></p>

**아이디어 → 방향 선택 → 장면 설계 → 지문과 대사 → 퇴고**

위 이미지는 자체 창작 예문을 사용한 작업 흐름 도식입니다. 실제 앱 화면이나 문서의 탭 간격을 재현한 이미지는 아닙니다. [편집 가능한 DOCX 견본 보기](assets/screenplay-template.docx)

<details>
<summary><strong>대사 작성 예시와 서식 보기</strong></summary>

> 민서: 오백 원만 깎아주시면 안 돼요?<br>
> 준호: 우산 한쪽이 비어도 괜찮으세요?<br>
> 민서: 어차피 한쪽은 젖어요. 애랑 같이 써야 해서.<br>
> 준호: 그럼 오늘은 가져가세요. 오백 원은 내일 받고요.

위 인용은 읽기용 예시입니다. 실제 문서는 이름 뒤에 기본 탭 두 개를 사용하고, 긴 이름 때문에 대사 시작이 밀리면 한 개를 사용합니다. 연속 대사 사이에 빈 줄을 넣지 않으며 대화 묶음 위아래만 한 줄씩 띄웁니다. 필요한 곳에만 `(한숨을 쉬며 말한다)안녕…`처럼 짧은 행동 지시를 붙입니다.

이름과 발화는 굵게, 괄호 속 행동은 보통 굵기로 구분합니다. 별도로 지정한 양식이 있다면 사용자 기준이 우선합니다. [상세 서식 지침](references/screenplay-layout.md)

</details>

## 내 AI 도구에 맞는 설치 방식

| 사용 환경 | 제공 방식 |
| :--- | :--- |
| Codex · Claude Code · Cursor · Gemini CLI · Copilot · Windsurf · OpenCode | 공통 스킬 폴더와 도구별 설치 안내 |
| Claude 웹의 커스텀 스킬 기능 | 설치용 ZIP 업로드 |
| ChatGPT 프로젝트 · Gemini Gems 등 | Web Instructions를 지침에, Knowledge를 참고 파일에 등록 |

웹용 지침 등록과 스킬 설치는 서로 다른 방식입니다. 기능 제공 여부는 서비스·계정에 따라 달라질 수 있습니다. 기존 설치가 있다면 같은 위치에서 업데이트하세요. 선택창이 없는 환경에서는 번호로 방향을 고릅니다.

## 이렇게 사용하세요

| 단편영화 · 5–10분 | 홍보영상 · 30초–2분 | 숏폼 · 30초–1분 |
| :--- | :--- | :--- |
| 인물의 목적·선택·관계 변화 | 제품·서비스의 역할과 사용자 경험 | 첫 5초의 관심을 결말까지 이어가는 구성 |

```text
SCENARIO MAKER로 비 오는 밤 편의점을 배경으로 한 7분 단편을 만들고 싶어.
두 배우와 한 장소로 촬영할 수 있는 이야기 3개와 추천안을 먼저 제안해줘.
```

```text
마을 도서관의 따뜻한 60초 홍보 시나리오를 써줘.
배우는 1명, 내레이션 없이 작은 행동으로 공간의 역할이 드러났으면 해.
질문 없이 추천 방향으로 작성해줘.
```

```text
이 아이디어를 45초 숏폼으로 발전시켜줘.
첫 5초 안에 시선을 붙잡는 장면을 보여주고 화면 자막은 두 번만 사용해줘.
```

## 적용 범위와 제한

- 실제 각본과 영상 사례에서 정리한 작법을 담고 있습니다. 일반 집필 때마다 조사할 필요는 없으며, 새로운 사실이나 최신 정보는 별도 확인합니다.
- 이야기를 쓰고 다듬는 스킬입니다. 영상 생성·촬영·편집을 대신하지 않으며, 흥행이나 조회수를 보장하지 않습니다.
- 일반 집필에는 Python이나 Word가 필요하지 않습니다. DOCX 내보내기에는 별도 의존성이 필요하며, 글꼴·편집기에 따라 줄바꿈과 쪽 수가 달라질 수 있습니다.
- 모든 AI 서비스의 응답 품질과 문서 편집기의 화면을 동일하게 보장하지 않습니다. 납품 전 실제 사용 환경에서 확인하세요.

<details>
<summary><strong>상세 안내와 검증 범위</strong></summary>

스킬 형식, 패키지 구성, 대사 구조와 문서 생성 테스트를 수행했습니다. 설치본·배포 파일의 일치 여부와 공개 다운로드를 확인했습니다. 이러한 검사는 이야기의 완성도나 모든 편집기의 시각적 동일성을 보증하지 않습니다.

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


</details>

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


<details>
<summary><strong>개발·검증 명령</strong></summary>

```sh
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python tools/build_release.py --output-dir dist
```

배포 파일은 설치 ZIP, 웹용 지침·지식 파일, 체크섬으로 구성됩니다.

</details>

<details>
<summary><strong>English overview</strong></summary>

SCENARIO MAKER helps develop a simple idea into a Korean screenplay for short films, promotional videos and short-form content. It offers story options, scene development, dialogue revision and editable DOCX output. Installation guides and web instruction files are included. Features and document rendering vary by host application.

</details>

---

<p align="center"><strong>Made by 콘텐츠리움 · Contentrium</strong><br><a href="https://github.com/contentriumkorea/scenario-maker/releases/latest">Latest release</a> · <a href="references/sources.md">참고 자료와 출처</a></p>

<sub>원본 영화 시나리오 PDF, 영상 및 글꼴 파일은 배포하지 않습니다. 별도 라이선스 파일이 없으므로 오픈소스 라이선스 배지를 표시하지 않습니다.</sub>

<p align="center"><a href="https://contentrium.com/"><img src="docs/homepage.png" alt="콘텐츠리움 홈페이지 바로가기" width="310" height="55"></a></p>
