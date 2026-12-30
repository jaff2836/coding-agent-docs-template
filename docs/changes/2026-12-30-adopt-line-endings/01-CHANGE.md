# 변경: `adopt`의 줄 끝 처리와 템플릿 파일의 LF 고정

## Metadata

- **Change ID:** `2026-12-30-adopt-line-endings`
- **Status:** Accepted
- **Originator:** Chae Sangwon
- **Source:** 2026-12-30 bugfix 분석과 같은 날 대화. "C로 가고 싶고, 전부 LF로 변환하고 싶어." 이어서 범위를 "나, 템플릿만."으로 정했습니다
- **Parent:** [제품 기준](../../00-PROJECT.md)의 D-006([adoption SPEC](../2026-09-18-existing-repository-adoption/02-SPEC.md))과 D-008([base-aware 분류](../2026-09-20-adopt-upgrade-classification/01-CHANGE.md))
- **Decision:** PROJECT §8의 D-046
- **Approval:** Chae Sangwon, 2026-12-30 대화. 초안과 질문 두 개(세 파일을 뺄지, 이 설계대로 구현할지)에 "1. 빼자. 2. 시작해 줘."
- **Execution:** [전역 TODO](../../02-TODO.md)의 T-123

## 1. Intent

### 1.1 문제

`adopt`는 release 파일(LF)과 적용 프로젝트의 파일을 byte 단위로 비교합니다. `core.autocrlf=true`(Git for Windows 설치 기본값)로 checkout하면 파일이 CRLF가 되어, 손대지 않은 파일까지 다르게 분류됩니다.

`v7.0.0` ko 적용본을 고치지 않고 commit한 저장소를 2026-12-30 작업 트리의 artifact와 비교한 재현(Linux, `core.autocrlf=true`):

| 분류 | LF checkout | CRLF checkout |
|---|---|---|
| 3-way `unchanged` | 47 | 0 |
| 3-way `template-only` | 26 | 5 |
| 3-way `project-only` | 0 | 47 |
| 3-way `diverged` | 0 | 21 |
| base 없는 `identical` | 46 | 0 |
| base 없는 `merge` | 16 | 62 |

`adopt`는 읽기 전용이라 파일이 손상되지는 않습니다. 사용자는 고치지 않은 파일을 "프로젝트가 바꿨다"고 읽고, 덮어쓰면 되는 파일을 손으로 합치게 됩니다.

### 1.2 기대 결과

- 줄 끝만 다른 파일은 내용이 같은 것으로 분류합니다.
- 템플릿이 배포한 파일은 이후 checkout에서 LF로 받습니다. 프로젝트의 다른 파일은 그대로입니다.

### 1.3 범위와 비범위

- 범위: `scripts/installer.py`의 `adopt` 비교, `scripts/verify_release.py`의 report 분류 확인, `template/common/.gitattributes` 추가, `locales/manifest.json`의 inventory·adoption policy, en·ko 적용 가이드, 관련 테스트
- 비범위: 대상 저장소의 파일을 다시 쓰는 기능, 프로젝트 전체를 LF로 바꾸는 규칙, 배포 검사기 변경, `.gitattributes`가 없는 이전 release의 수정

### 1.4 제약

- `adopt`는 대상 저장소에 파일을 만들거나 고치거나 지우지 않습니다(`docs/REVIEW.md §6`).
- 표준 라이브러리만 씁니다.
- LF checkout에서 report와 stdout은 지금과 byte가 같아야 합니다.

### 1.5 미해결 질문

없음. `.gitattributes`에서 root의 `README.md`·`LICENSE`·`.gitignore`는 뺍니다(2026-12-30 사용자 결정). 기존 저장소에서는 템플릿을 적용하기 전부터 프로젝트가 갖고 있던 파일입니다. `AGENTS.md`·`docs/00-PROJECT.md`처럼 템플릿에서 와서 프로젝트가 채우는 파일은 넣습니다.

## 2. Spec

### 2.1 요구사항과 시나리오

| 요구사항 ID | 요구사항 | 상황·입력 | 관찰 가능한 결과 | 검증 방법 |
|---|---|---|---|---|
| R-001 | 줄 끝(CRLF·LF) 차이는 분류를 바꾸지 않습니다 | 대상 파일만 CRLF인 저장소에 `adopt`(base 있음·없음) | `status`와 `upgrade_status`가 LF 대상과 같습니다 | 같은 fixture의 LF·CRLF 대상 비교. 수정 전 실패 |
| R-002 | 그 밖의 차이는 그대로 다름으로 봅니다 | 홀로 있는 CR, BOM, 마지막 줄바꿈 유무, 글자 차이 | `identical`·`unchanged`가 아닙니다 | 항목별 fixture |
| R-003 | 읽는 크기에 따라 결과가 달라지지 않습니다 | CR과 LF가 64 KiB 읽기 경계에 걸친 파일 | R-001과 같습니다 | 경계 fixture |
| R-004 | 줄 끝만 달라 같다고 본 것을 report가 알립니다 | R-001의 CRLF 대상 | `target_sha256`은 실제 byte의 hash이고, `identical` 항목의 `reason`이 줄 끝만 다르다고 적습니다 | report assert |
| R-005 | LF 대상의 출력은 바뀌지 않습니다 | 기존 fixture | plan byte와 stdout이 같습니다 | 기존 회귀 |
| R-006 | 템플릿 파일은 LF로 checkout됩니다 | `install`한 저장소를 commit하고 `core.autocrlf=true`로 clone | 목록의 파일은 LF, `README.md`·`LICENSE`·`.gitignore`와 프로젝트가 따로 만든 파일은 CRLF | 임시 git 저장소 테스트 |
| R-007 | `.gitattributes`의 목록은 inventory와 같습니다 | inventory에 경로를 더하거나 뺌 | 목록을 맞추지 않으면 검사가 실패합니다 | 목록 대조 테스트 |
| R-008 | 가이드가 기존 저장소의 적용 방법을 알립니다 | en·ko 적용 가이드 | §2.5의 네 경우를 적습니다 | 문서·locale 검사와 대조 |

### 2.2 대안과 선택 이유

| 대안 | 판단 |
|---|---|
| 변경하지 않음 | 기각. Windows 기본 설정에서 report를 믿을 수 없습니다 |
| 가이드에만 적음 | 기각(사용자). 읽지 않으면 모릅니다 |
| 분류는 두고 "줄 끝만 다름"을 알림 | 기각(사용자). 분류가 여전히 틀립니다 |
| 비교할 때만 LF로 맞춤 | 분류 문제는 해결됩니다. 사용자는 이에 더해 파일의 LF 고정을 골랐습니다 |
| **비교할 때 맞추고 `.gitattributes`로 템플릿 파일을 고정** | **선택(사용자)** |
| `adopt`나 새 명령이 대상 파일을 다시 씀 | 기각. `adopt`의 읽기 전용 불변조건과 어긋나고 새 쓰기 명령이 필요합니다 |
| `* text=auto eol=lf` | 기각. 프로젝트의 모든 파일이 바뀝니다 |
| `docs/**` 같은 glob | 기각. 프로젝트가 만든 문서까지 잡습니다 |

### 2.3 설계와 계약

**비교(`scripts/installer.py`)**

- base·current artifact와 대상 파일의 비교 값은 `CRLF`를 `LF`로 바꾼 byte의 SHA-256입니다. 바꾼 결과는 메모리에서만 쓰고 파일에 쓰지 않습니다.
- 대상은 지금처럼 나눠 읽으면서 원본 hash와 비교용 hash를 함께 계산합니다. 조각 끝의 `CR`은 다음 조각과 이어서 판단합니다.
- report의 `target_sha256`·`artifact_sha256`·`base_sha256`은 원본 byte의 hash를 유지합니다. 그래서 `identical`인데 hash가 다를 수 있고, 그때 `reason`에 줄 끝만 다르다고 적습니다. 새 field와 `format_version` 변경은 없습니다.
- artifact 파일은 모두 텍스트라 binary 판별은 두지 않습니다(2026-12-30 inventory 69개: `md`·`yaml`·`py`·`.gitignore`·`.gitattributes`·`LICENSE`).

**`template/common/.gitattributes`**

- artifact 경로마다 `/<경로> text eol=lf` 한 줄이며 경로순입니다. `.gitattributes` 자신은 넣고 §1.5의 세 파일은 넣지 않습니다(66줄).
- `--skills`로 뺀 skill의 줄은 남습니다. 없는 파일의 줄은 영향이 없지만 그 경로에 프로젝트 자체 파일이 있으면 적용되므로, 가이드와 파일 머리말은 뺀 skill의 줄을 옮기지 않거나 지우라고 안내합니다.
- `locales/manifest.json`의 `common_paths`에 더하고 adoption policy는 `merge`입니다.

### 2.4 상위 설계에 미치는 영향

- D-006의 "byte가 같으면 `identical`"과 D-008의 "비교 값은 file byte"를 **줄 끝에 한해** 바꿉니다. 나머지 분류 규칙, report 형식, 대상 무변경은 유지합니다.
- artifact inventory가 늘어납니다. 기존 적용 저장소의 report에는 `.gitattributes`가 새 경로로 나옵니다(없으면 `missing`·`template-only`, 새 판과 줄 끝만 빼고 같으면 `identical`·`converged`, 다르면 `merge`·`diverged`). release 검증기(`scripts/verify_release.py`)도 같은 기준으로 report의 분류를 확인하고, report의 base hash를 base release의 파일과 대조합니다.

### 2.5 위험·호환성·rollback

2026-12-30 임시 저장소(git 2.47.3)에서 확인한 git 동작과 가이드에 적을 대응입니다.

| 경우 | 확인한 동작 | 가이드 |
|---|---|---|
| 이미 CRLF인 작업 파일 | `.gitattributes`를 더하고 commit해도 CRLF입니다. `git checkout -- <파일>`로도 바뀌지 않고, 작업 파일을 없앤 뒤 checkout하면 LF가 됩니다. 지우는 방식은 `assume-unchanged` 파일의 편집을 잃고, `skip-worktree` 파일과 추적하지 않는 파일은 되살아나지 않습니다 | 그대로 둬도 `adopt` 분류에는 영향이 없습니다. 바꾸려면 먼저 commit한 뒤 파일을 저장소 밖으로 옮기고 checkout해 비교합니다. 비교가 종료 코드 0으로 끝날 때만 옮긴 파일을 지우고, 그 밖에는 되돌립니다 |
| 저장소에 CRLF나 혼합 줄 끝으로 commit된 파일 | 규칙을 더한 뒤 git이 파일을 다시 읽으면 수정으로 나타나고, `git add --renormalize`가 줄 끝만 바꾸는 변경을 만듭니다(파일에 commit하지 않은 변경이 있으면 함께 stage되고, 그 경로의 clean filter도 다시 적용됩니다). 이 명령은 index만 바꿔 작업 파일은 CRLF로 남고, commit한 뒤 작업 파일을 없애고 checkout하면 LF가 됩니다 | 다른 변경을 먼저 commit하고, stage된 차이가 줄 끝뿐인지 확인한 뒤 줄 끝만 바꾸는 commit을 따로 만듭니다. 작업 파일도 바꾸려면 위 행처럼 옮기고 checkout해 비교합니다 |
| 하위 폴더의 `.gitattributes`에 `eol=crlf`나 `-text` | 루트 파일보다 우선해 `crlf`가 되거나 변환이 꺼집니다 | `git check-attr text eol -- <파일>`에 `text: set`과 `eol: lf`가 함께 나오는지 확인합니다 |
| 프로젝트의 `.gitattributes`에 `* … eol=crlf` | 뒤에 있는 줄이 이깁니다. 템플릿 줄을 앞에 두면 `crlf`가 됩니다 | 템플릿 줄을 **파일 끝에** 붙입니다 |

- 일부러 CRLF로 둔 템플릿 파일도 같다고 분류하고, 새 checkout에서는 LF가 됩니다.
- rollback: installer 비교를 되돌리고 `.gitattributes` member를 뺍니다. 적용 저장소는 붙인 줄을 지웁니다. 저장 형식이나 데이터 변환은 없습니다.
- `installer.py`와 artifact가 바뀌므로 release가 필요합니다. 다음 release는 이미 major입니다.
- 다음 release note에는 `adopt`가 줄 끝 차이를 같은 내용으로 분류한다는 것, 새 파일 `.gitattributes`와 위 표의 네 경우를 적습니다.

### 2.6 완료 조건과 미해결 사항

- R-001~R-008의 검증과 전체 테스트, 문서·locale 검사가 통과합니다. R-001은 red-green으로 확인합니다.
- 완료는 구현과 `main` 통합까지입니다. release와 Windows 실기 확인은 별도입니다. 지금까지의 재현은 Linux뿐입니다.

## 3. 변경 기록

- 2026-12-30: 초안 작성. 같은 날 §1.5의 질문을 결정하고 승인했습니다.

## 4. 공개 기록

- 2026-12-30: T-124 `v8.0.0`(exact source `8b467fd8d3ac50c7fb2ecab938d2e1ceba5f4b76`)으로 공개했습니다. candidate(`--base-version 7.0.0`)와 로컬 clean clone, Buildkite Linux Build #445·Windows Build #465의 published 검증이 통과했습니다. 업그레이드 안내 수동 적용(en·ko × `--skills` all·agents·none)도 `abb3eed` artifact로 통과했습니다. artifact inventory는 69개이고 새 `.gitattributes`는 merge 정책으로 공개 asset에 포함됐습니다.
