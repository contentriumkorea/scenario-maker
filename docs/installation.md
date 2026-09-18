# AI 프로그램별 설치와 사용

SCENARIO MAKER는 콘텐츠리움(Contentrium)이 만든 **Agent Skills 형식의 공통 스킬**입니다. 지원 프로그램에는 같은 스킬 폴더를 설치하고, 웹 채팅에는 전체 지식 파일과 짧은 실행 지침을 사용할 수 있습니다. 프로그램에 따라 이름을 부르는 방식, 선택창, 파일 실행 기능은 다릅니다.

공식 문서 확인일: **2026-09-18**. 아래는 확인한 설치 규격과 제공 경로입니다. 모든 프로그램·계정에서 실제 대화와 문서 렌더링을 시험했다는 뜻은 아닙니다.

## 1. 네이티브 스킬: 폴더 설치

[최신 배포](https://github.com/contentriumkorea/scenario-maker/releases/latest)에서 `SCENARIO MAKER.zip`으로 끝나는 파일을 받아 압축을 풉니다. 안의 **`scenario-maker` 폴더 전체**를 아래 경로 중 사용하는 도구의 한 위치에 복사합니다. `SKILL.md`만 복사하면 사례·작법·서식 자료가 빠집니다.

`~`는 사용자 홈 폴더입니다. Windows에서는 보통 `%USERPROFILE%`에 해당합니다. 프로젝트 설치 경로는 해당 작업 폴더 기준입니다.

| 프로그램 | 개인 설치 경로 | 프로젝트 설치 경로 | 공식 근거 |
|---|---|---|---|
| Codex | `~/.agents/skills/scenario-maker/` | `.agents/skills/scenario-maker/` | [OpenAI](https://learn.chatgpt.com/docs/build-skills) |
| Claude Code | `~/.claude/skills/scenario-maker/` | `.claude/skills/scenario-maker/` | [Claude Code](https://code.claude.com/docs/en/skills) |
| Cursor | `~/.cursor/skills/scenario-maker/` | `.cursor/skills/scenario-maker/` | [Cursor](https://cursor.com/docs/skills) |
| Gemini CLI | `~/.gemini/skills/scenario-maker/` | `.gemini/skills/scenario-maker/` | [Gemini CLI](https://geminicli.com/docs/cli/skills/) |
| GitHub Copilot | `~/.copilot/skills/scenario-maker/` | `.github/skills/scenario-maker/` | [GitHub](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| Windsurf / Cascade | `~/.codeium/windsurf/skills/scenario-maker/` | `.windsurf/skills/scenario-maker/` | [Cascade](https://docs.devin.ai/desktop/cascade/skills) |
| OpenCode | `~/.config/opencode/skills/scenario-maker/` | `.opencode/skills/scenario-maker/` | [OpenCode](https://opencode.ai/docs/skills/) |

이미 설치되어 있으면 같은 경로를 업데이트하고 다른 경로에 중복 설치하지 않습니다. 기존 사용자 수정이 있으면 스킬 탐색 경로 밖에 보관한 뒤 교체합니다. 이 프로젝트의 기존 Codex 설치가 `~/.codex/skills/scenario-maker`에 있다면 현재 감지되는 설치본을 유지해 업데이트할 수 있습니다. 최신 공식 안내의 공통 경로는 `.agents/skills`입니다.

설치 후 스킬 목록/선택 메뉴에서 확인합니다. Claude Code는 `/scenario-maker`, Codex CLI는 `$scenario-maker`로 호출할 수 있습니다. 다른 도구에서는 해당 도구의 스킬 선택 메뉴 또는 “SCENARIO MAKER로 작성해줘”라는 자연어 요청을 사용합니다. 로컬 스킬을 복사한 것만으로 별도의 클라우드 세션까지 동기화되었다고 가정하지 않습니다.

### 선택: 여러 도구를 선택하는 CLI

Node.js가 있다면 커뮤니티 [Skills CLI](https://github.com/vercel-labs/skills)를 이용할 수 있습니다. 각 AI 회사의 공식 설치 프로그램은 아니며 필수 의존성도 아닙니다.

```shell
npx skills@1.7.0 add contentriumkorea/scenario-maker --skill scenario-maker
```

설치 대상과 범위는 CLI에서 선택합니다. 수동 폴더 설치도 같은 내용을 사용합니다. 이 저장소는 CLI를 통한 발견과 복사를 별도 임시 프로젝트에서 검증하며 사용자의 다른 AI 프로그램에 자동 설치하지 않습니다.

Gemini CLI 자체 설치 명령도 사용할 수 있습니다.

```shell
gemini skills install https://github.com/contentriumkorea/scenario-maker.git
gemini skills list
```

## 2. Claude 웹: ZIP 업로드

1. 최신 배포에서 설치용 ZIP을 받습니다. GitHub의 `Source code.zip` 대신 `scenario-maker/`가 최상위에 있는 배포 ZIP을 사용합니다.
2. 계정에서 제공되는 **Customize → Skills**의 업로드 기능으로 ZIP을 올립니다.
3. 해당 스킬을 활성화한 뒤 이야기 아이디어를 입력합니다.

ZIP의 첫 폴더는 `scenario-maker`, 그 안에 `SKILL.md`와 참고 자료가 있습니다. 설명은 웹 업로드 기준인 200자 이하입니다. 계정·조직 정책에 따라 스킬 업로드와 코드 실행의 이용 가능 여부가 달라질 수 있습니다. 메뉴가 제공되지 않으면 아래의 지침+자료 경로를 사용합니다. [Claude 공식 안내](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)

## 3. ChatGPT 프로젝트·Gemini Gems·일반 웹 AI

최신 배포에 다음 파일을 따로 제공합니다.

- **SCENARIO MAKER Web Instructions.md**: 지침 칸에 넣을 짧은 실행 지침.
- **SCENARIO MAKER Knowledge.md**: 스토리 발전, 각본 사례, 한국어 문장, 세 가지 콘텐츠 작법, 서식 및 생성기 소스를 포함한 전체 지식 파일.

ChatGPT 프로젝트에서는 Knowledge 파일을 프로젝트 자료로 올리고 Web Instructions의 본문을 프로젝트 지침에 넣습니다. 해당 계정에서 스킬/플러그인 기능을 이용할 수 있더라도 이 자료 기반 경로를 선택할 수 있습니다. 로컬 폴더는 자동 연결되지 않으므로 자료를 실제로 첨부해야 합니다. [ChatGPT 프로젝트 공식 안내](https://learn.chatgpt.com/docs/projects)

Gemini Gems에서는 Web Instructions의 본문을 Gem 지침에 넣고 Knowledge 파일을 **Knowledge → Add files**에 올립니다. [Gemini 공식 안내](https://support.google.com/gemini/answer/15235603?hl=en)

다른 AI 프로그램도 지침과 파일 첨부를 지원하면 같은 방식으로 사용할 수 있습니다. 지속 지침이 없으면 현재 대화에 두 파일을 제공하고 적용을 요청합니다. Markdown 업로드를 받지 않는 환경에서는 Knowledge 파일의 UTF-8 내용을 그대로 `.txt`로 저장해 첨부할 수 있습니다. 확장자만 바꾸더라도 내용을 요약·삭제하지 않습니다.

이 방식은 **지침과 지식 자료를 적용하는 것**이며 해당 서비스에 네이티브 스킬이 설치되는 것은 아닙니다. 파일을 읽지 못하거나 문맥 한도가 부족하면 동등한 결과를 보장할 수 없습니다. 코드 실행이 없는 환경에서도 이야기와 대본을 작성할 수 있지만 DOCX/PDF 생성·서식 검증까지 실행했다고 말할 수는 없습니다.

## 4. 기능별 지원 범위

| 기능 | 필요한 조건 |
|---|---|
| 아이디어 제안·브레인스토밍·전체 대본·퇴고 | 텍스트 생성과 번들 자료 읽기 |
| 선택창 | 해당 호스트의 선택 질문 도구. 없으면 번호 선택지 |
| 숏폼 첫 5초 이내 자극적인 훅 | 모든 사용 경로에 포함된 공통 작성 규칙 |
| 편집 가능한 DOCX | Python 3.10 이상, `python-docx`; 파일 생성 권한 |
| 원본형 PDF·페이지 검수 | 지정 글꼴과 실제 문서 렌더러 |
| 제공 PowerShell PDF 변환기 | Windows와 설치된 Microsoft Word |

브랜드·제작자는 어느 경로에서든 **SCENARIO MAKER / 콘텐츠리움(Contentrium)**으로 유지됩니다. 포맷의 공통 기반은 [Agent Skills 명세](https://agentskills.io/specification)입니다. 설치 규격 준수와 각 서비스에서의 실제 창작 품질은 구분합니다.
