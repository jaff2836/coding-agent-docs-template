# Coding Agent Docs Template

AI 코딩 에이전트와 사람이 **같은 문서 체계, 설계 절차, 리뷰 기준**으로 협업하기 위한 템플릿입니다. 앱 프레임워크가 아니라 프로젝트 문서와 에이전트 지침을 제공합니다.

Claude, Codex, Grok Build(옛 Cursor)와 [Oh My Pi](https://github.com/can1357/oh-my-pi)를 지원합니다.

[English](./README.md)

## 설치하기

### 사전 요구사항

- Python 3.12 이상
- `curl` (Windows는 `curl.exe`)
- GitHub 네트워크 접근
- 선택: 2단계의 attestation 확인에 쓰는 GitHub CLI(`gh`)

### 1. installer 다운로드

Linux 또는 macOS:

```sh
curl -fL --proto-redir '=https' -o installer.py.part \
  https://github.com/jaff2836/coding-agent-docs-template/releases/latest/download/installer.py &&
mv installer.py.part installer.py
```

Windows PowerShell:

```powershell
curl.exe -fL --proto-redir "=https" -o installer.py.part `
  https://github.com/jaff2836/coding-agent-docs-template/releases/latest/download/installer.py
if ($LASTEXITCODE -ne 0) { throw "installer.py 다운로드 실패" }
Move-Item -Force -ErrorAction Stop installer.py.part installer.py
```

다운로드가 성공한 경우에만 다음 단계로 진행하세요. Windows에서는 아래 명령의 `python3` 대신 `python`과 Windows 경로를 사용합니다.

### 2. 확인 (선택)

attestation을 확인하려면 installer를 처음 실행하기 전에 하세요. 실행한 뒤의 확인으로는 변조된 파일이 이미 한 일을 되돌릴 수 없습니다.

```sh
gh release verify-asset installer.py --repo jaff2836/coding-agent-docs-template
```

`gh release verify-asset`은 installer를 GitHub가 latest release에 서명한 attestation과 대조합니다. 특정 release와 대조하려면 파일 이름 앞에 `v2.5.0` 같은 tag를 넣으세요. attestation은 게시 계정이 탈취된 경우를 막지 못합니다.

현재 release의 locale:

| Locale | 언어 | 상태 |
| --- | --- | --- |
| `en` | 영어 | complete |
| `ko` | 한국어 | complete |

```sh
python3 installer.py list-locales --version latest
```

`list-locales`는 release의 locale을 보여 줍니다.

### 3. 템플릿 적용

다음 중 하나를 고르고 `--locale`에 지원 locale을 지정합니다.

#### 선택 A: 기존 프로젝트 (`adopt`)

```sh
python3 installer.py adopt --version latest --locale ko --repo-root /path/to/existing-project --output /path/to/empty-directory
```

| 옵션 | 값 | 설명 |
| --- | --- | --- |
| `--version` | `latest` 또는 `8.0.0` 같은 정확한 SemVer | 적용할 release |
| `--locale` | `en`, `ko` | artifact의 locale. release의 locale은 `list-locales`로 확인 |
| `--repo-root` | 기존 프로젝트 경로 | 비교할 프로젝트. 고치지 않음 |
| `--output` | 빈 디렉터리 경로 | `artifact/`와 `adoption-plan.json`을 쓸 곳. 프로젝트 밖이어야 함 |
| `--base-version` | `5.0.0` 같은 정확한 SemVer | 선택. 프로젝트에 적용했던 이전 release. report에 업그레이드 분류를 더함 |
| `--skills` | `all`(기본값), `agents`, `none` | 선택. `agents`는 `.claude/skills/`를, `none`은 두 skill 경로를 plan에서 뺌. `artifact/`에는 언제나 skill 전체가 들어감 |
| `--release-url` | GitHub Releases root | 선택. 기본값 `https://github.com/jaff2836/coding-agent-docs-template/releases` |

`adopt`는 프로젝트에 아무것도 쓰지 않습니다. 프로젝트 밖의 output 디렉터리에 검증된 파일을 담은 `artifact/`와, 각 경로를 `missing`, `identical`, `merge`, `decision`, `blocked`로 분류한 `adoption-plan.json`을 만듭니다. 병합은 `artifact/docs/template/TEMPLATE_GUIDE.md`의 절차를 따릅니다. 이전 exact release에서 적용한 프로젝트를 올릴 때는 `--base-version <older-exact-semver>`를 더하면, report가 경로를 `unchanged`, `template-only`, `project-only`, `converged`, `diverged`, `blocked`로 분류합니다. plan 형식은 실험적입니다.

#### 선택 B: 새 프로젝트 (`install`)

```sh
python3 installer.py install --version latest --locale ko --repo-root /path/to/new-project
```

| 옵션 | 값 | 설명 |
| --- | --- | --- |
| `--version` | `latest` 또는 `8.0.0` 같은 정확한 SemVer | 설치할 release |
| `--locale` | `en`, `ko` | 설치할 locale. release의 locale은 `list-locales`로 확인 |
| `--repo-root` | 새 경로 또는 빈 디렉터리 | 파일을 쓸 곳 |
| `--skills` | `all`(기본값), `agents`, `none` | 선택. `agents`는 `.claude/skills/`를, `none`은 두 skill 경로를 모두 설치하지 않음 |
| `--release-url` | GitHub Releases root | 선택. 기본값 `https://github.com/jaff2836/coding-agent-docs-template/releases` |

설치 대상은 존재하지 않는 경로이거나 빈 디렉터리여야 합니다. 대상이 아직 없다면 바로 위 부모가 이미 존재하는 디렉터리이고 symlink나 junction이 아니어야 합니다. `git init`은 설치한 뒤에 실행합니다. `.git`이 있는 디렉터리는 비어 있지 않으므로 선택 A를 사용합니다.

대상과 그 부모 디렉터리는 설치하는 사용자만 바꿀 수 있어야 합니다. installer는 경로를 검사한 뒤 파일을 쓰므로, 그 사이에 다른 사용자가 대상 안의 디렉터리를 symlink 등으로 바꾸면 대상 밖에 파일이 생길 수 있습니다. 관리자 권한으로 설치할 때는 특히 이 조건을 확인하세요.

#### 선택 C: 파일만 (`export`)

```sh
python3 installer.py export --version latest --locale ko --output /path/to/empty-directory
```

| 옵션 | 값 | 설명 |
| --- | --- | --- |
| `--version` | `latest` 또는 `8.0.0` 같은 정확한 SemVer | 내보낼 release |
| `--locale` | `en`, `ko` | 내보낼 locale. release의 locale은 `list-locales`로 확인 |
| `--output` | 빈 디렉터리 경로 | 파일을 쓸 곳 |
| `--release-url` | GitHub Releases root | 선택. 기본값 `https://github.com/jaff2836/coding-agent-docs-template/releases` |

`export`는 계획 없이 검증된 파일만 빈 디렉터리에 씁니다.

installer는 쓰기 전에 release manifest, checksum과 자기 자신의 byte를 검증하며 기존 파일을 덮어쓰지 않습니다. `--force`, 자동 update, locale 전환은 제공하지 않습니다. 다른 언어가 필요하면 영어 artifact를 현지화할 수 있지만 공식 검증 대상은 아닙니다.

## 설치 후 사용하기

1. `README.md`와 `AGENTS.md`의 placeholder, 프로젝트 정보와 명령을 실제 값으로 바꿉니다.
2. 제품 기준은 `docs/00-PROJECT.md`, 진행 상태는 `docs/02-TODO.md`에 기록합니다.
3. 새 제품 설계 초안과 구조·공개 계약을 바꾸는 작업은 `design-docs` 절차를 사용합니다.
4. PR 리뷰는 `docs/REVIEW.md`를 따르고, 반복 수정·재리뷰가 필요할 때만 `review-round`를 명시적으로 호출합니다.

각 도구는 `AGENTS.md`, `CLAUDE.md`, `.agents/skills/`, `.claude/skills/`의 고정 경로를 통해 같은 계약을 읽습니다. Bugbot(Grok Build PR 리뷰)과 OMP advisor는 `.cursor/BUGBOT.md`와 `.omp/WATCHDOG.md`를 읽으며, 그 도구를 쓸 때 `docs/template/tools/`의 양식을 복사해 만듭니다.

## 템플릿 검사하기

저장소 개발과 release 도구는 Python 3 표준 라이브러리만 사용합니다.

```text
python3 scripts/check-docs.py
python3 scripts/check-locales.py --require-stable
python3 -m unittest discover -s tests -v
python3 scripts/export-template.py --locale ko --output /path/to/empty-directory
```

- `check-docs.py`: 링크, import, 스킬 사본, 불변조건과 문서 판 번호
- `check-locales.py`: locale inventory, placeholder, marker와 skill 계약
- `export-template.py`: source checkout에서 locale artifact를 빈 디렉터리에 씀
- 테스트: exporter, deterministic packager, installer의 `install`·`export`·읽기 전용 `adopt`의 성공·실패 경로

maintainer는 clean exact-source checkout에서 사람이 준비한 draft를 게시 전에, immutable Latest를 게시 후에 검사합니다. 두 명령 모두 remote를 바꾸지 않으며 `git`과 `gh`가 필요합니다.

```text
python3 scripts/verify-release.py candidate --version {{VERSION}} --source-commit {{EXACT_COMMIT}} --repository {{OWNER/NAME}}
python3 scripts/verify-release.py published --version {{VERSION}} --source-commit {{EXACT_COMMIT}} --repository {{OWNER/NAME}} --release-url https://github.com/{{OWNER/NAME}}/releases
```

## 포함된 것

- **공통 지침:** `AGENTS.md`, `CLAUDE.md`와 도구별 연결 파일
- **문서 체계:** 프로젝트 기준, 설계, TODO, 리뷰 및 CI 가이드
- **스킬:** `design-docs`, `project-analysis`, `review-round`, `bugfix`, `refactor`, `pr-review`
- **다국어 배포:** `template/common/`, `locales/en/`, `locales/ko/`, manifest와 schema
- **도구:** 문서·locale 검사, export, release package·검증, installer

구조와 적용 체크리스트: [한국어 Template Guide](./locales/ko/docs/template/TEMPLATE_GUIDE.md)·[Documentation Guide](./locales/ko/docs/template/DOCS_GUIDE.md), [영문 Template Guide](./locales/en/docs/template/TEMPLATE_GUIDE.md)·[Documentation Guide](./locales/en/docs/template/DOCS_GUIDE.md). 이 링크는 저장소의 최신 원본이라 아직 공개하지 않은 변경이 들어 있을 수 있습니다. 설치한 판의 구조는 설치된 `docs/template/TEMPLATE_GUIDE.md`에서 확인하세요. 이 저장소는 한국어 템플릿을 프로젝트 범위 skill 없이 자기 자신에 적용하며, maintainer 규칙은 [Maintainer 안내](./docs/MAINTAINER.md)에 있습니다. 템플릿 artifact에는 애플리케이션 코드나 특정 CI 제품의 pipeline이 없습니다. 이 저장소 자체의 품질 게이트는 Buildkite(`.buildkite/`)에서 실행합니다([CI 가이드](./docs/CI.md)).

## 번들 스킬

- **`design-docs`:** 새 제품의 기본 설계 초안을 다루고 구조나 공개 계약을 바꾸기 전에 필요한 최소 Intent·Spec·실행 계획과 사용자 합의를 정리합니다.
- **`project-analysis`:** 명시적으로 요청된 프로젝트 전체를 기본 읽기 전용으로 근거 중심 분석하고 GO·조건부 GO·NO-GO·근거 부족 중 하나로 판단합니다.
- **`review-round`:** 명시적으로 시작한 PR 리뷰·수정 라운드를 exact head 기준으로 진행하고, 설정한 gate 통과와 사용자 확인 후에만 merge합니다.
- **`bugfix`:** 명시적으로 호출하면 저장소의 버그와 품질 개선 지점을 찾아 보고서 파일 하나로 남깁니다. 코드는 고치지 않습니다.
- **`refactor`:** 명시적으로 호출하면 구조적 문제를 진단하고 리팩터링 설계 제안서 초안 파일 하나를 씁니다. 코드는 바꾸지 않습니다.
- **`pr-review`:** 명시적으로 호출하면 지정한 PR을 정적으로 리뷰하고 그 PR에 리뷰를 게시합니다.

Codex·OMP·Grok Build Agents Window는 `.agents/skills/`, Claude Code는 byte-identical한 `.claude/skills/` 복제본을 읽습니다. Grok Build Terminal UI(`grok`)는 프로젝트 `.agents/skills/`를 읽지 않습니다. 같은 skill을 도구(앱, plugin, 개인 skill 폴더)에 등록해 쓰면 `install`에 `--skills agents`를 줘 `.claude/skills/`를 빼거나 `--skills none`으로 두 경로를 모두 뺍니다. 기본값 `all`은 둘 다 둡니다. `adopt`에 같은 값을 주면 그 경로가 `adoption-plan.json`의 `excluded`로 옮겨집니다. 다만 `artifact/`에는 언제나 전체 skill이 들어 있고 설치기는 프로젝트에 이미 있는 skill 파일을 지우지 않으므로, 병합할 때 그 경로를 빼고 옮깁니다. 고른 값은 `docs/TEMPLATE_RECORD.md`에 적고 업그레이드에서 다시 줍니다.

## 앱에 스킬 등록 (선택)

`v7.0.0`부터 [GitHub Releases](https://github.com/jaff2836/coding-agent-docs-template/releases)에 ChatGPT·Claude 앱에 스킬을 하나씩 등록할 수 있는 ZIP 묶음이 앱과 locale별로 있습니다(`coding-agent-skills-<앱>-<locale>-v<버전>.zip`, `<앱>`은 `chatgpt` 또는 `claude`). `v8.0.0`부터 묶음에 선택 스킬 `visual-design`과 `game-quality` ZIP도 함께 들어갑니다. 선택 스킬은 저장소에 설치하지 않습니다. 받은 묶음 안의 `README.md`를 따르세요. 저장소에 설치하는 파일이 아닙니다. 앱에서 확인한 것은 등록뿐이며 대화에서의 동작과 자동 호출 제한은 확인하지 않았습니다. 등록한 스킬은 새 release로 자동 갱신되지 않습니다. 등록한 `change-design`은 이름이 자동으로 바뀌지 않으므로 `v8.0.0` 묶음에서 `design-docs`를 추가하고, 쓰는 저장소를 모두 `v8.0.0`으로 올린 뒤 `change-design`을 제거합니다.

## 릴리스 노트

버전별 변경 사항은 [릴리스 노트](./CHANGELOG.ko.md)([영문](./CHANGELOG.md))에 있습니다.

## License

이 템플릿은 [MIT License](./LICENSE)로 배포됩니다. 적용 프로젝트에서는 해당 프로젝트의 라이선스와 보안 신고 방법을 별도로 정하세요.
