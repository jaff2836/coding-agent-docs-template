# Bugfix·품질 분석 보고서

- **작성일:** 2026-12-30
- **모드:** `mode=report-only` — 코드와 다른 문서는 고치지 않았고 commit하지 않았습니다.
- **ID:** `B-nn`은 버그(고치면 동작이 바뀜), `Q-nn`은 품질 개선(동작 보존)입니다. 전역 작업 ID(`T-`)와 별개입니다.

## 1. 현재 상태

P0·P1은 없고 P2 8건, P3 19건입니다(버그 24건, 품질 3건). 가장 중요한 것은 적용 저장소의 문서 검사 게이트가 정상적인 구성에서 거짓 실패하는 세 경우(B-01~B-03)와, 읽기 전용이어야 하는 `adopt`가 같은 디렉터리의 다른 경로를 통해 대상 저장소에 쓰는 것(B-04)입니다. B-06은 재현하지 못한 추론입니다.

### 분석 기준

- **경로:** `/root/.paseo/worktrees/1201en36/round-falcon`
- **기준 종류:** 현재 작업 트리
- **ref·commit:** `claude/t116-handoff-record`, `70a4ac64a23ada55c3438fbdbd2ae9057b62db51`(`origin/main` `02dd6e2`보다 1 commit 앞)
- **미커밋 변경:** 분석 시작 시 없음
- **fetch:** 하지 않음

### 검사 결과

Python 3.13.5, `PYTHONDONTWRITEBYTECODE=1`에서 위 commit을 대상으로 실행했습니다.

| 검사 | 명령 | 결과 |
|---|---|---|
| 문서 | `python3 scripts/check-docs.py` | exit 0, `All checks passed` |
| locale source | `python3 scripts/check-locales.py --require-stable` | exit 0, 통과 |
| 테스트 | `python3 -m unittest discover -s tests` | 374건 `OK (skipped=3)`, 428초 |
| 린트·타입 검사 | 없음 | 미설정(`N/A`) |
| build·package·release | `AGENTS.md`의 `{{...}}` 명령 | 미설정이라 실행하지 않음 |

커버리지는 측정하지 않았습니다.

### 인계 항목 대조

`docs/changes/2026-12-28-design-skills/03-PLAN.md`의 인계 절(전역 T-118 포함)입니다.

| 인계 항목 | 이 보고서 |
|---|---|
| `4598458639/1` LFS 판단 기준 ref(`docs/02-TODO.md` T-118 행) | B-06 |
| 리뷰 밖 확인: `game-quality`의 이전 LFS 절차 | B-07 |
| `4598458639/2` 일부만 열어도 인용 제한이 풀림 | B-08 |
| `4598335879/2` 소개만 확인한 행이 `primary`(판단 보류) | §4 질문 1 |
| `4598267756/2` WCAG와 ARIA APG가 한 `표준` 행 | Q-01 |
| T-116 방향·진단 절차의 행동 시험 | 결함이 아니라 남은 검증입니다. 이번에도 하지 않았습니다 |
| 공개 뒤 `adopt --base-version` 재확인 | 아래 참고 |
| root README는 새 release 공개 뒤 변경 | 의도한 상태라 finding이 아닙니다 |

`adopt --base-version`은 하위 에이전트가 임시 clone의 가짜 `8.0.0` 판으로 미리 돌려 봤습니다(본 세션 미재현). `verify-release.py candidate --base-version 7.0.0`이 exit 0이었고, `v7.0.0` ko 설치본의 report는 `template-only` 26건, `unchanged` 47건이었으며 `change-design` 파일 4개와 `docs/template/DESIGN.md`를 삭제 경로로 표시했습니다. 실제 공개 뒤의 확인은 여전히 필요합니다.

### 구조 요약

- `template/common/`, `locales/{en,ko}/`: 배포 payload source
- `optional-skills/{en,ko}/`: 앱용 ZIP으로만 배포하는 선택 skill
- `scripts/`: installer, exporter, packager, release verifier, locale 검사기, root 문서 검사 wrapper
- `template/common/scripts/check-docs.py`: 적용 저장소의 문서 게이트(가장 큰 검사기)
- `tests/`: root 테스트. `template/common/tests`의 검사기 테스트를 다시 불러 실행
- `.buildkite/`: CI, `schemas/`: manifest schema
- root `docs/`: 저장소 유지관리 문서(ko locale 자기 적용, artifact 제외)

### 미검토 영역

- `published` release 검증, 실제 GitHub·`gh`·네트워크 경로
- Windows·macOS 실기, `.buildkite/t017-junction-probe.py`
- 검사와 쓰기 사이의 경쟁(TOCTOU), `SIGKILL`, 디스크 가득 참
- skill 행동 시험(Claude 앱, Codex, Grok Build, OMP)
- payload 절차 문서(`review-round`, `pr-review`, `design-docs`, `project-analysis`, `DOCS_GUIDE.md`, `TEMPLATE_GUIDE.md`)의 prose 전수 검토
- en 선택 skill과 ko의 의미 일치 전수 검토
- 외부 링크와 WCAG·APG 원문(외부 호출을 하지 않았습니다)

## 2. 발견 사항

재현은 모두 저장소 밖 임시 디렉터리에서 했습니다. "하위 에이전트 재현"은 본 세션에서 다시 실행하지 않은 것입니다. `검사기`는 따로 적지 않으면 `template/common/scripts/check-docs.py`입니다.

### 2.1 버그 — P2

#### B-01 · 버그 · P2 · 확인됨 — 내부 디렉터리 symlink가 있으면 문서 검사가 실패

- **위치:** `template/common/scripts/check-docs.py:227-235`
- **문제:** 저장소 안을 가리키는 디렉터리 symlink도 `Markdown directory symlinks are not supported`로 실패합니다. venv `env/lib64 -> lib`와 asset symlink `web/assets`로 재현했습니다. `.venv/lib64`는 `SKIP_DIR_NAMES`(`:31-47`) 안이라 통과합니다. 제외 옵션이 없어 적용 저장소가 우회할 수 없습니다.
- **수정:** 대상이 저장소 안인 symlink는 따라가지 않고 건너뜁니다(파일은 실제 경로에서 검사됨). 계약 경로(`docs/`, `.agents/`, `.claude/`) 안의 symlink는 지금처럼 오류로 둡니다. 저장소 밖을 가리키는 것도 계속 거부합니다(질문 2).
- **검증·위험:** `env/lib64 -> lib` fixture가 수정 전 rc=1, 수정 후 rc=0. `template/common/tests/test_check_docs.py:362`의 외부 symlink 거부는 계속 통과해야 합니다. 위험 낮음.

#### B-02 · 버그 · P2 · 확인됨 — 중첩 checkout과 생성 디렉터리의 Markdown까지 검사

- **위치:** `template/common/scripts/check-docs.py:213-260`
- **문제:** `.claude/worktrees/feat/README.md`의 `[draft](./not-yet.md)`가 저장소 게이트를 실패시킵니다. 그 안의 이름 참조는 root `docs/`로 해석됩니다. `Pods/`, `.terraform/`, `deps/`도 검사합니다(하위 에이전트 재현).
- **수정:** `.git` 항목이 있는 하위 디렉터리를 건너뛰고, 이미 있는 `run_checks`의 `excluded_top_level`을 `--exclude`로 공개합니다.
- **검증·위험:** `.git` 파일이 든 하위 디렉터리에 깨진 링크를 둔 fixture가 수정 전 rc=1, 후 rc=0. submodule 문서를 이 게이트로 검사하던 저장소는 범위가 줄어듭니다.

#### B-03 · 버그 · P2 · 확인됨 — `--skills none` 저장소에 같은 이름의 자체 skill이 있으면 대량 실패

- **위치:** `template/common/scripts/check-docs.py:347-356`
- **문제:** `bundled_skills_omitted`가 경로 존재만 봅니다. 프로젝트가 만든 `.claude/skills/design-docs/SKILL.md` 하나로 "생략 설치"가 아니게 되어 `AGENTS.md`·`DOCS_GUIDE.md`의 생략 skill 링크가 깨진 것으로, 나머지가 `Skill files are missing`으로 나옵니다. 적용 가이드(`locales/ko/docs/template/TEMPLATE_GUIDE.md:351`)는 프로젝트가 만든 skill을 지우지 말라고 합니다. 모두 생략한 대조군은 rc=0입니다.
- **수정:** `SKILL.md`에 템플릿 marker(`template-skill-contract`)가 있는 skill만 설치된 배포 skill로 셉니다.
- **검증·위험:** 생략 설치 + 자체 skill fixture가 수정 전 실패, 후 통과. 배포 skill 일부만 지운 경우는 계속 실패해야 합니다. marker를 잃은 배포 skill 사본을 놓치지 않는지도 함께 검사합니다.

#### B-04 · 보안 · P2 · 확인됨 — `adopt`의 대상 저장소 읽기 전용 불변조건 우회

- **위치:** `scripts/installer.py:1259-1269`, `scripts/export_template.py:86-93`
- **문제:** `_require_separate_trees`가 `resolve()`한 경로 문자열의 포함 관계만 비교합니다. 같은 디렉터리를 다른 경로로 지정하면(bind mount, 하위 에이전트 재현; macOS 대소문자 변형은 추론) `--output`이 대상 저장소 안이어도 통과해 그 안에 씁니다. 기존 파일은 덮어쓰지 않습니다. `docs/REVIEW.md §6`의 `adopt` 읽기 전용 불변조건과 어긋납니다.
- **수정:** output의 존재하는 조상들과 root를 `os.path.samefile`로 양방향 비교합니다. 이 비교는 저장소 root의 별칭만 찾습니다. root가 아닌 하위 디렉터리만 밖에서 별칭으로 보이는 경우(bind mount)는 찾지 못하므로, T-120에서 output의 조상을 저장소 하위 디렉터리와도 비교할지 정하고 하지 않으면 이 한계를 남깁니다.
- **검증·위험:** symlink 조상을 거친 output에 `Path.resolve`를 identity로 patch해 alias를 흉내 냅니다. 수정 전에는 쓰고, 후에는 거부하며 대상 snapshot이 불변이어야 합니다. 위험 낮음.

#### B-05 · 버그 · P2 · 확인됨 — 게시한 output 디렉터리의 권한이 `0700`

- **위치:** `scripts/installer.py:1160`·`:1171-1175`, `scripts/export_template.py:144-159`·`:188`, `scripts/package_release.py:557`
- **문제:** `mkdtemp`가 만든 stage(`0700`)를 `os.replace`로 그대로 게시합니다. 재현: 기존 output `2775` → `700`(하위 `docs/`는 `755`), 새 output → `700`. `install`의 새 root는 `0755`입니다(하위 에이전트 관찰). 다른 사용자·group이 접근할 수 없고 setgid가 사라집니다. 결과를 복사할 때 권한이 번지는지와 Windows ACL 영향은 추론입니다. packager 쪽은 단독이면 P3 수준입니다.
- **수정:** 게시 전에 stage를 기존 output의 mode(새 경로면 umask를 적용한 `0755`)로 `chmod`합니다.
- **검증·위험:** POSIX에서 `0750` 기존 output과 새 output의 mode를 assert합니다. 수정 전 `0700`으로 실패해야 합니다. 위험 낮음.
- **관련:** T-109(오류 처리)와 별개입니다.

#### B-06 · 버그 · P2 · 추론 — `bugfix`·`refactor`의 LFS 판단 기준 ref가 없음

- **위치:** `locales/ko/.agents/skills/bugfix/references/workflow.md:44`, `locales/ko/.agents/skills/refactor/references/workflow.md:52`, `locales/en/.agents/skills/bugfix/references/workflow.md:44`, `locales/en/.agents/skills/refactor/references/workflow.md:52`와 각 `.claude` 사본
- **문제:** "저장소가 Git LFS를 쓰면 ... `GIT_LFS_SKIP_SMUDGE=1`"에서 어느 ref의 상태로 판단하는지 적지 않았습니다. 현재 checkout에는 LFS가 없고 분석 대상 ref에만 있으면, 변수를 빠뜨려 `git worktree add`가 객체를 내려받을 수 있습니다. 재현은 auto mode가 `git lfs` 설정 명령을 막아 하지 않았습니다.
- **수정:** 변수를 항상 줍니다(LFS가 없는 저장소에는 영향이 없음). `git lfs checkout`의 실행 조건은 만든 worktree의 내용으로 판단합니다.
- **검증·위험:** LFS를 한 branch에만 둔 임시 bare 저장소에서 새 절차 뒤 내려받은 객체가 없는지 확인합니다. `check-locales`로 `.agents`·`.claude` 일치를 확인합니다. 위험 낮음.
- **관련:** T-118.

#### B-07 · 버그 · P2 · 확인됨(원문) — `game-quality`의 LFS 절차가 이전 판

- **위치:** `optional-skills/ko/game-quality/references/workflow.md:47-51`, `optional-skills/en/game-quality/references/workflow.md:47-51`
- **문제:** `bugfix`·`refactor`와 달리 `git lfs checkout`(로컬 객체 복원)이 없고, pointer 파일 때문에 실패·통과한 검사를 `미확인`으로 두는 규칙이 없으며, `git worktree add` 실패 시 멈추는 규칙도 없습니다. LFS 에셋이 흔한 게임 저장소에서 pointer를 결함으로 진단할 수 있습니다(행동 영향은 추론).
- **수정:** `bugfix`의 §4.2 step 2·3·5 문장을 en·ko에 맞춰 넣고 B-06의 변경을 함께 적용합니다.
- **검증·위험:** 문서 변경이라 en·ko 대조와 `check-locales` 통과로 확인합니다. 행동 시험은 별도입니다.
- **관련:** T-118. 선택 skill은 아직 release로 공개하지 않았습니다.

#### B-08 · 버그 · P2 · 확인됨(원문) — 원문을 일부만 열어도 인용 제한이 풀림

- **위치:** `optional-skills/{ko,en}/game-quality/references/analysis.md:151`, `optional-skills/{ko,en}/game-quality/references/cases.md:6`
- **문제:** 작성 주체를 확인하지 못한 소개·초록의 제한이 "원문을 열지 못했고"(ko `analysis.md`)를 조건으로 합니다. 주장과 무관한 첫 문단만 열어도 조건이 거짓이 되어 소개문을 개발 의도의 근거로 쓸 수 있습니다.
- **수정:** "해당 주장을 뒷받침하는 구간을 확인했는가"를 기준으로 en·ko 네 곳을 고칩니다.
- **검증·위험:** 문서 변경이라 en·ko 대조로 확인합니다. 위험 낮음.
- **관련:** T-118.

### 2.2 버그 — P3

#### B-09 · 버그 · P3 · 확인됨 — `--output .`이 성공하지만 shell에서는 비어 보임

- **위치:** `scripts/installer.py:1171-1175`, `scripts/export_template.py:144-159`
- **문제:** 현재 디렉터리를 지우고 새 디렉터리로 바꿉니다. exit 0인데 같은 shell의 `ls -A`는 0개이고 절대 경로로는 10개입니다. 빈 변수를 넘긴 `--output "$OUT"`도 같습니다. 데이터 손실은 없습니다.
- **수정:** output이 현재 디렉터리와 같은 파일이면 거부합니다.
- **검증·위험:** `--output .`이 수정 전 exit 0, 후 오류. cwd를 일부러 output으로 쓰던 호출은 실패하게 됩니다.

#### B-10 · 버그 · P3 · 확인됨 — 형식이 틀린 `--release-url`이 traceback

- **위치:** `scripts/installer.py:262`·`:364-368`
- **문제:** `https://[github.com/o/n/releases`는 `ValueError: Invalid IPv6 URL`, 숫자가 아닌 port는 `http.client.InvalidURL`, 공백이 든 path도 `InvalidURL` traceback입니다. `main`은 `InstallerError`만 처리합니다.
- **수정:** `ValueError`와 `http.client.HTTPException`을 `InstallerError`로 바꿉니다.
- **검증·위험:** 세 URL이 traceback 없이 오류 한 줄로 끝나는지 검사합니다. 위험 낮음.
- **관련:** T-109(깨진 응답)와 입력이 다르지만 함께 고칠 수 있습니다.

#### B-11 · 버그 · P3 · 확인됨 — 검색 도구가 없으면 회귀 검사를 skip하고도 candidate 통과

- **위치:** `scripts/verify_release.py:121-139`, `tests/test_check_locales.py:653-660`
- **문제:** gate는 returncode만 봅니다. `rg`나 GNU `grep`이 없으면 검색 회귀 검사가 skip되어도 통과합니다. CI는 `.buildkite/linux.yml:10-11`에서 먼저 확인합니다.
- **수정:** gate 시작에서 두 도구를 확인하고 없으면 `VerificationError`를 냅니다.
- **검증·위험:** `shutil.which`를 patch해 도구가 없을 때 실패하는지 검사합니다. 도구 없는 환경에서는 검증을 못 하게 됩니다.

#### B-12 · 버그 · P3 · 확인됨 — 새 locale이 든 판은 `--base-version` 검증이 항상 실패

- **위치:** `scripts/verify_release.py:781-851`, `scripts/installer.py:846`
- **문제:** 현재 판의 모든 locale로 base adopt를 해서, base manifest에 없는 locale에서 실패합니다. 실패하는 쪽이라 잘못 통과하지는 않습니다. community locale(T-043)이 보류라 지금은 발생하지 않습니다.
- **수정:** base에 있는 locale만 base-aware adopt하고 건너뛴 locale을 출력합니다. 교집합이 0이면 실패합니다.
- **검증·위험:** base에 없는 locale을 둔 fixture가 수정 전 실패, 후 통과.

#### B-13 · 버그 · P3 · 확인됨 — UTF-8 BOM이 있으면 거짓 실패

- **위치:** `template/common/scripts/check-docs.py:284`·`:542`
- **문제:** BOM이 있는 `CLAUDE.md`가 `CLAUDE.md import is not @AGENTS.md: '\ufeff@AGENTS.md'`로 실패합니다. `WATCHDOG`와 `openai.yaml`의 BOM도 실패합니다(하위 에이전트 재현, `openai.yaml`의 원인은 추론).
- **수정:** `utf-8-sig`로 읽습니다.
- **검증·위험:** BOM `CLAUDE.md` fixture로 red-green. 인코딩 오류의 byte 위치 보고가 3만큼 달라지지 않는지 함께 확인합니다.

#### B-14 · 버그 · P3 · 확인됨 — 번호 목록 불변조건은 달라도 통과

- **위치:** `template/common/scripts/check-docs.py:1719`
- **문제:** `[-+*]` bullet만 셉니다. `docs/REVIEW.md §6`과 `BUGBOT.md`가 번호 목록이면 내용이 달라도 `Invariant lists match: 0 items`입니다(하위 에이전트 재현).
- **수정:** 번호 marker도 인식하거나, 절에 글이 있는데 0건이면 실패시킵니다.
- **검증·위험:** 서로 다른 번호 목록 fixture가 수정 전 통과, 후 실패. 지금 통과하던 저장소가 실패할 수 있습니다.

#### B-15 · 버그 · P3 · 확인됨 — GFM 각주를 reference definition으로 읽음

- **위치:** `template/common/scripts/check-docs.py:99-101`
- **문제:** `[^1]: 참고.`가 `Broken relative links: README.md: 참고.`로 실패합니다. 한 단어 각주만 해당합니다.
- **수정:** `^`로 시작하는 label을 제외합니다.
- **검증·위험:** 각주 fixture로 red-green. 위험 낮음.

#### B-16 · 버그 · P3 · 확인됨 — 표의 짝 없는 backtick이 다음 행의 깨진 링크를 가림

- **위치:** `template/common/scripts/check-docs.py:1137-1151`
- **문제:** 표 행이 문단을 끊지 않아 code span이 다음 행까지 이어집니다. 깨진 링크 두 개 중 `missing-b.md`만 보고하고 `missing-a.md`는 놓칩니다.
- **수정:** 표 안에서는 code span을 셀 단위로 닫습니다.
- **검증·위험:** 두 링크가 모두 보고되는 fixture로 red-green. 표 판정이 틀리면 지금 가려지던 다른 링크 결과도 달라지므로 기존 검사기 테스트를 모두 돌립니다.
- **관련:** T-110의 (1)~(7)에는 없는 항목입니다.

#### B-17 · 버그 · P3 · 확인됨 — 긴 링크 이름이나 읽을 수 없는 파일에서 traceback

- **위치:** `template/common/scripts/check-docs.py:284`·`:395`
- **문제:** 300자 링크 이름에서 `OSError: [Errno 36] File name too long`이 납니다. 읽을 수 없는 파일은 `PermissionError` traceback입니다(하위 에이전트 재현).
- **수정:** `OSError`를 파일 이름이 든 검사 오류로 바꿉니다.
- **검증·위험:** 긴 링크 fixture로 red-green. 위험 낮음.

#### B-18 · 버그 · P3 · 확인됨 — contract에 없는 skill은 사본이 달라도 통과

- **위치:** `scripts/check_locales.py:2126`·`:2178`
- **문제:** `.agents`·`.claude`의 `SKILL.md` 비교는 contract에 등록한 skill만 합니다. 등록하지 않은 skill은 두 `SKILL.md`가 달라도 `Locale source check passed.`입니다. `docs/MAINTAINER.md §1`의 byte-identical 규칙과 어긋납니다. 새 skill을 더하면 unit test가 목록·개수로 실패하지만 내용 차이는 지적하지 않습니다(하위 에이전트 관찰).
- **수정:** 모든 skill 폴더 쌍을 비교하거나 contract 등록을 요구합니다.
- **검증·위험:** 미등록 skill의 사본을 다르게 둔 fixture로 red-green.

#### B-19 · 버그 · P3 · 확인됨 — 스캔 대상 밖 reference의 공유 블록은 검사하지 않음

- **위치:** `scripts/check_locales.py:2285-2290`
- **문제:** `workflow.md`·`analysis.md`만 읽습니다. `bugfix/references/report.md`에 `<!-- template-skill-shared:severity -->`와 다른 본문을 넣어도 통과합니다.
- **수정:** reference의 모든 `.md`를 읽거나, 대상 밖 파일의 marker를 오류로 냅니다.
- **검증·위험:** 다른 본문을 둔 fixture로 red-green.

#### B-20 · 버그 · P3 · 확인됨 — README locale 표의 들여쓴 행부터 검사 중단

- **위치:** `scripts/check-docs.py:248-250`
- **문제:** 앞에 공백이 있는 행(` | fr | French | experimental |`)에서 loop가 끝나 그 행과 뒤 행이 검사되지 않고 `All checks passed`입니다.
- **수정:** `lstrip()` 뒤에 `|`를 확인합니다.
- **검증·위험:** 잘못된 값의 들여쓴 행 fixture로 red-green. 위험 낮음.

#### B-21 · 버그 · P3 · 확인됨 — 배포 검사기 파일이 없으면 `check-locales`가 traceback

- **위치:** `scripts/check_locales.py:1916-1925`
- **문제:** `template/common/scripts/check-docs.py`가 없으면 누락 진단 대신 `FileNotFoundError` traceback입니다(하위 에이전트 재현). 실패 코드는 유지됩니다.
- **수정:** 없으면 검사 오류로 보고합니다.
- **검증·위험:** 파일을 뺀 fixture로 red-green. 위험 낮음.

#### B-22 · 버그 · P3 · 확인됨 — 선택 skill의 깨진 front matter가 `check-locales`를 통과

- **위치:** `scripts/check_locales.py:2011-2023`·`:2215`
- **문제:** 따옴표 key `"disable-model-invocation": false` 추가, YAML이 아닌 줄과 중복 `description`, `description` 삭제가 통과합니다(하위 에이전트 재현). packager와 unit test가 막아 CI 전체는 뚫리지 않습니다.
- **수정:** front matter의 인식하지 못한 줄을 오류로 내고 `description`을 요구합니다.
- **검증·위험:** 세 입력의 fixture로 red-green. 지금 통과하는 여러 줄 값이 있으면 허용해야 합니다.

#### B-23 · 버그 · P3 · 확인됨 — 유지관리 검사기가 `*` bullet 불변조건의 차이를 놓침

- **위치:** `scripts/check_locales.py:2662`
- **문제:** `-` bullet만 인식합니다. 배포 검사기는 `[-+*]`를 모두 인식합니다. `*`로 쓴 불변조건의 drift를 놓칩니다(하위 에이전트 재현, ko는 unit test가 잡음).
- **수정:** 배포 검사기와 같은 marker 집합을 씁니다.
- **검증·위험:** `*` bullet이 다른 fixture로 red-green.

#### B-24 · 버그 · P3 · 확인됨 — root `REVIEW.md`의 자리 표시를 채우면 root 검사가 실패

- **위치:** `docs/REVIEW.md:7`·`:8`·`:14`·`:131`, `docs/REVIEW_ROUND.md:12-13`
- **문제:** root에 `{{PROJECT_NAME}}`(`:14`), `Owner: 프로젝트에 맞게 작성`, `Last reviewed: YYYY-MM-DD`가 남아 있고, §6에는 실제 불변조건 앞에 템플릿 예시("결제 승인…", `:131`)가 섞여 있습니다. 임시 사본에서 `{{PROJECT_NAME}}`을 채우면 `Root copy docs/REVIEW.md differs from locales/ko/docs/REVIEW.md outside project-owned sections at line 14`로 실패합니다. D-019 대조가 채우기를 막습니다. 리뷰어가 예시를 이 저장소의 불변조건으로 읽을 수 있습니다.
- **수정:** §6의 예시 bullet은 지웁니다(임시 사본에서 지워도 문서 검사는 rc=0). Metadata와 프로젝트 이름 줄은 wrapper가 프로젝트 소유로 허용합니다(질문 4).
- **검증·위험:** 채운 사본이 통과하고 그 밖의 줄을 바꾼 사본은 실패하는 검사를 둡니다.

### 2.3 품질 개선 — P3

#### Q-01 · 유지보수 · P3 · 확인됨 — ARIA APG가 `표준`으로 분류됨

- **위치:** `docs/VISUAL_REFERENCES.md:68`
- **문제:** WCAG 2.2(기준)와 ARIA APG(권장 패턴)가 한 `표준` 행입니다. 권장 패턴을 필수 기준으로 읽을 수 있습니다. `visual-design`의 `references/review.md`는 APG를 "권장"으로 적어 맞습니다.
- **수정:** 두 행으로 나눕니다.
- **검증·위험:** 문서 검사 통과. 위험 없음.
- **관련:** T-118 `4598267756/2`.

#### Q-02 · 유지보수 · P3 · 확인됨 — `00-PROJECT.md`의 낡은 공개 상태

- **위치:** `docs/00-PROJECT.md:284`·`:109`
- **문제:** `:284`는 D-035가 "다음 release에서 공개"라고 적지만 같은 문서 `:53`은 `v6.0.0`에서 공개했다고 적습니다. `:109`의 원격 E2E 검증 목록에는 `v6.0.0`·`v7.0.0`이 없습니다.
- **수정:** `:284`를 `v6.0.0`으로 고치고, 두 판의 E2E 기록을 확인해 목록에 더합니다.
- **검증·위험:** release 기록(T-095, T-111)과 대조합니다. 위험 없음.

#### Q-03 · 유지보수 · P3 · 확인됨 — 평문 경로의 절 참조는 검사하지 않는데 가이드에 없음

- **위치:** `locales/{ko,en}/docs/template/TEMPLATE_GUIDE.md:234`, `template/common/scripts/check-docs.py:117-119`
- **문제:** 코드 구간이나 링크가 아닌 `docs/template/DESIGN.md §2`는 대상이 없어도 rc=0입니다. 파일 이름만 쓴 `DESIGN.md §2`는 `document target does not exist`로 실패합니다. 코드 주석상 의도지만, 업그레이드 안내를 따르는 사용자는 옛 경로 참조가 남은 것을 검사로 알 수 없습니다.
- **수정:** 가이드 §3의 지원 범위에 en·ko로 적습니다(질문 3).
- **검증·위험:** 문서 검사와 `check-locales` 통과. 위험 없음.

### 2.4 finding으로 올리지 않은 것

- GitHub 저장소 상대 링크(`../../issues`) 거부: 저장소 밖 경로를 막는 의도한 동작입니다.
- 짝 없는 `]`가 매우 많은 입력의 2차 시간: 현실적인 입력이 아닙니다.
- 옛 파일을 남겨도 검사 rc=0: 가이드가 수동 삭제를 안내합니다.
- CRLF checkout(`core.autocrlf=true`)에서 손대지 않은 파일까지 다르게 분류되는 것: 설계(`docs/changes/2026-09-20-adopt-upgrade-classification/01-CHANGE.md`)가 byte 비교를 정합니다. 후속 재현(`v7.0.0` 적용본에서 현재 판)에서 base-aware 분류는 `template-only` 26·`unchanged` 47이 `diverged` 21·`project-only` 47·`template-only` 5로 바뀌었고, base 없는 `adopt`도 `identical` 46·`merge` 16이 `identical` 0·`merge` 62가 됐습니다. 안내 방법만 질문 5로 올립니다.

## 3. 우선 작업 추천

1. **B-01·B-02·B-03** — 적용 저장소의 게이트가 정상 구성에서 실패하고 우회 수단이 없습니다. 다음 major release로 업그레이드하기 전에 고치는 편이 좋습니다.
2. **B-06·B-07** — 세 skill의 LFS 절차를 한 번에 맞춥니다. B-07은 `game-quality`를 공개하기 전이 적기입니다.
3. **B-05** — 원인 하나를 고치면 export·adopt·package 결과의 권한이 함께 해결됩니다.
4. **B-04** — `docs/REVIEW.md §6`의 불변조건이고 수정 범위가 작습니다.
5. **B-08** — 선택 skill을 공개하기 전에 en·ko 문장 네 곳을 고칩니다.

## 4. 결정이 필요한 질문

2026-12-30 답: 1번은 정의 유지, 2~4번은 권장안대로, 6번은 등록(T-119~T-122)입니다. 5번은 줄 끝을 LF로 맞춰 분류하고 템플릿 파일만 `.gitattributes`로 LF를 고정하기로 해 T-123에 등록했습니다(설계는 `docs/changes/2026-12-30-adopt-line-endings/01-CHANGE.md`).

1. `cases.md`에서 영상·발표 소개만 확인한 행을 계속 `primary`로 둘까요? 권장: **유지**합니다. `analysis.md`는 `primary`를 자료를 낸 주체로 정의하고, 사용 제한은 `cases.md:6`에 이미 있습니다(제한의 조건은 B-08에서 고칩니다).
2. B-01에서 디렉터리 symlink 거부를 어디까지 좁힐까요? 권장: symlink 자체가 계약 경로 밖에 있고 대상이 저장소 안이면 건너뛰고, 나머지(계약 경로 안에 놓인 symlink, 저장소 밖을 가리키는 symlink)는 지금처럼 실패시킵니다.
3. 평문 경로의 절 참조(Q-03)를 검사할까요, 가이드에만 적을까요? 권장: **가이드에만** 적습니다. 검사를 넓히면 지금 통과하는 저장소가 실패할 수 있습니다.
4. root `REVIEW.md`의 자리 표시(B-24)를 채우도록 D-019 대조의 예외를 넓힐까요? 권장: Metadata와 프로젝트 이름 줄만 허용합니다.
5. CRLF checkout의 업그레이드 분류를 가이드에 한계로 적을까요, report의 `reason`에 "줄 끝만 다름"을 구분해 넣을까요? 권장: 우선 **가이드에 적습니다**.
6. 수정 작업을 `docs/02-TODO.md`에 등록할까요? 등록한다면 배포 검사기(B-01~B-03, B-13~B-17), installer·verifier(B-04, B-05, B-09~B-12), skill·문서(B-06~B-08, B-24, Q-01~Q-03), 유지관리 검사기(B-18~B-23)의 네 묶음을 권합니다. B-06~B-08과 Q-01은 T-118에 이미 있습니다.
