# Template Guide

이 문서는 문서 중심 프로젝트 템플릿의 최초 적용 안내입니다. locale artifact의 루트 [README.md](../../README.md)는 적용 프로젝트의 소개·설치·실행 양식이며, 템플릿 source 저장소의 소개문은 artifact에 포함되지 않습니다.

초기화 스크립트, GitHub Actions용 리뷰 프롬프트 및 자동 리뷰 실행 구성, 특정 CI 제품의 pipeline 파일은 포함하지 않습니다. 파일을 복사하고 프로젝트 값을 직접 채우는 방식입니다. 품질 게이트의 순서와 연결 확인은 [CI.md](../CI.md)를 따릅니다.

## Metadata

- **Status:** Active
- **Template version:** 4.0.0
- **Review cadence:** 템플릿 구조 또는 도구 연결 방식 변경 시

이 문서는 템플릿이 소유하는 `docs/template/`에 있습니다. `Template version`은 이 폴더 내용의 판이며 프로젝트가 고치지 않습니다. 적용한 원본의 위치·commit과 release 여부는 프로젝트 소유 문서 [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md)에 적습니다. 기록 규칙은 §5, 판별 변경 내용은 §6에 있습니다.

## 1. 포함된 구조

```text
.
├── README.md                  # 선택한 locale의 적용 프로젝트 README 양식
├── AGENTS.md                  # AI 개발 도구의 공통 프로젝트 지침
├── CLAUDE.md                  # @AGENTS.md 참조
├── LICENSE                    # 템플릿 자체의 MIT 라이선스. 프로젝트 라이선스로 교체
├── .gitignore
├── scripts/
│   └── check-docs.py          # 의존성 없는 문서 검사: 링크·스킬 정책·import·버전
├── tests/
│   └── test_check_docs.py     # 문서 검사의 실패 경로 회귀 테스트
├── .agents/
│   └── skills/
│       ├── bugfix/
│       │   ├── SKILL.md       # 버그·품질 분석 보고: Codex, Cursor, OMP
│       │   └── agents/openai.yaml  # Codex의 명시 호출 전용 설정
│       ├── design/
│       │   └── SKILL.md       # 변경 설계 절차 진입점: Codex, Cursor, OMP
│       ├── pr-review/
│       │   ├── SKILL.md       # PR 리뷰 게시: Codex, Cursor, OMP
│       │   └── agents/openai.yaml  # Codex의 명시 호출 전용 설정
│       ├── project-analysis/
│       │   └── SKILL.md       # 전체 프로젝트 분석 절차: Codex, Cursor, OMP
│       ├── refactor/
│       │   ├── SKILL.md       # 리팩터링 제안서 초안: Codex, Cursor, OMP
│       │   └── agents/openai.yaml  # Codex의 명시 호출 전용 설정
│       └── review-round/
│           ├── SKILL.md       # 리뷰 라운드 진입점: Codex, Cursor, OMP
│           └── agents/openai.yaml  # Codex의 명시 호출 전용 설정
├── .claude/
│   └── skills/
│       ├── bugfix/
│       │   └── SKILL.md       # 버그·품질 분석 보고: Claude Code
│       ├── design/
│       │   └── SKILL.md       # 변경 설계 절차 진입점: Claude Code
│       ├── pr-review/
│       │   └── SKILL.md       # PR 리뷰 게시: Claude Code
│       ├── project-analysis/
│       │   └── SKILL.md       # 전체 프로젝트 분석 절차: Claude Code
│       ├── refactor/
│       │   └── SKILL.md       # 리팩터링 제안서 초안: Claude Code
│       └── review-round/
│           └── SKILL.md       # 리뷰 라운드 진입점: Claude Code
├── .cursor/
│   └── BUGBOT.md              # 선택 사항: 리뷰 판정 기준 복제본
├── .omp/
│   └── WATCHDOG.md            # 선택 사항: OMP advisor 전용 리뷰 우선순위. REVIEW.md를 import
└── docs/
    ├── 00-PROJECT.md          # 제품 기준·기본 설계·결정·설계 인덱스
    ├── 02-TODO.md             # 전역 변경 목록·우선순위·의존성·통합 결과
    ├── 10-EXTENSION.md        # 선택형 확장 설계·단계별 완료 조건
    ├── REVIEW.md              # 공통 PR 리뷰 정책
    ├── REVIEW_ROUND.md        # 리뷰 라운드 절차와 권한 위임 범위
    ├── CI.md                  # 러너 불문의 품질 게이트 워크플로·연결 체크리스트
    ├── TEMPLATE_RECORD.md     # 적용한 템플릿 원본·revision·release 구분과 적용 내역
    └── template/              # 템플릿 소유. 업그레이드 때 artifact 판으로 바꿈
        ├── DESIGN.md          # 공통 설계 절차
        ├── DOCS_GUIDE.md      # 문서 인덱스·운영 규칙·적용 완료 체크리스트
        ├── TEMPLATE_GUIDE.md  # 이 문서: 최초 적용 방법
        ├── CHANGELOG_GUIDE.md # 선택형 프로젝트 릴리스 노트의 경계
        └── changes/           # 복사용 양식. 실제 작업은 docs/changes/<변경-ID>/
            ├── 01-CHANGE.md   # 합본형: Intent·Spec을 한 파일에
            ├── 01-INTENT.md   # 요청·문제·기대 결과
            ├── 02-SPEC.md     # 요구사항·시나리오·설계
            └── 03-PLAN.md     # 선택형 상세 작업·검증 기록
```

## 2. 프로젝트에 적용하기

공식 release에서는 GitHub Releases의 `installer.py`를 사용합니다. latest installer는 latest version과, exact tag의 installer는 같은 exact version과 함께 사용해야 합니다. installer는 GitHub release asset URL에서 시작한 HTTPS redirect chain만 따르고 exact tag의 checksum과 manifest를 검증합니다.

이 템플릿 source revision의 installer는 모든 OS에서 Python 3.12 이상이 필요하며, Windows에서는 directory junction 검사에도 이 version을 씁니다. 이전에 공개된 release는 해당 버전의 Python 지원 범위를 따릅니다. `--release-url`의 기본값은 `https://github.com/jaff2836/coding-agent-docs-template/releases`이며, 다른 저장소의 GitHub Releases를 쓸 때만 지정합니다.

```sh
(
  set -e
  curl --fail --location --proto '=https' --proto-redir '=https' \
    --output installer.py.part \
    https://github.com/jaff2836/coding-agent-docs-template/releases/latest/download/installer.py
  mv installer.py.part installer.py
  python3 installer.py list-locales --version {{VERSION}}
)
```

`{{VERSION}}`에는 `latest` 또는 full SemVer를 넣습니다.

기존 저장소에는 `adopt`를 사용합니다. `install`과 같은 방식으로 release를 검증한 뒤 대상 저장소에는 쓰지 않고, 대상 밖의 빈 디렉터리에 검증된 artifact(`artifact/`)와 경로별 처리 계획(`adoption-plan.json`)만 만듭니다.

```sh
python3 installer.py adopt --version {{VERSION}} --locale {{LOCALE}} --repo-root {{EXISTING_REPOSITORY}} --output {{EMPTY_OUTPUT_DIR}}
```

`adopt`는 파일을 적용하지 않습니다. 사람 또는 coding agent가 report의 status에 따라 병합하고 아래 1~13단계를 수행합니다.

| status | 의미 | 처리 |
|---|---|---|
| `missing` | 대상에 없음 | `artifact/`의 파일을 추가하고 프로젝트 값을 채웁니다. |
| `identical` | 이미 artifact와 같음 | 조치하지 않습니다. |
| `merge` | 대상 파일이 다름 | policy가 `merge`(프로젝트 소유)면 기존 내용을 보존하고 템플릿 절을 병합합니다. `copy`(템플릿 소유)면 artifact 판에서 시작해 의도한 프로젝트 수정만 다시 적용합니다. |
| `decision` | 채택 여부를 프로젝트가 결정 | `LICENSE`는 §3의 라이선스 규칙, `docs/10-EXTENSION.md`는 5단계, `.cursor/BUGBOT.md`·`.omp/WATCHDOG.md`는 8단계에 따라 추가·유지·삭제를 정합니다. |
| `blocked` | symlink, Windows directory junction, 일반 파일이 아닌 항목, 대소문자만 다른 이름 등 | 사람이 대상 경로를 먼저 정리한 뒤 `adopt`를 다시 실행합니다. |

`adoption-plan.json`은 `stability: experimental` 형식이며 minor release에서 필드가 바뀔 수 있습니다. 적용을 취소하려면 output 디렉터리를 삭제합니다.

과거 exact release에서 유래한 저장소를 업그레이드하려면 그 이전 full SemVer를 base로 지정합니다. base에는 `latest`를 쓸 수 없으며 최초 adoption에서는 `--base-version`을 생략합니다.

```sh
python3 installer.py adopt --version {{VERSION}} --base-version {{OLDER_EXACT_VERSION}} --locale {{LOCALE}} --repo-root {{EXISTING_REPOSITORY}} --output {{EMPTY_OUTPUT_DIR}}
```

base 모드는 과거 installer를 import하거나 실행하지 않고 historical release를 검증합니다. 대상이 해당 exact base에서 유래했다고 전제하며, 파일 byte만으로 프로젝트가 삭제한 경로와 처음부터 적용하지 않은 경로를 구분할 수 없습니다.

| upgrade status | 의미 |
|---|---|
| `unchanged` | base, current artifact와 target이 같습니다. |
| `template-only` | target은 base와 같고 template만 바뀌었습니다. template 추가·제거도 포함합니다. |
| `project-only` | template 경로는 그대로이고 target만 달라졌습니다. |
| `converged` | target이 이미 변경된 current artifact와 같습니다. |
| `diverged` | template과 target이 서로 다른 결과로 바뀌었습니다. |
| `blocked` | target 경로를 안전하게 비교할 수 없어 사람이 정리해야 합니다. |

format 2에서 `summary`는 current artifact 경로만 세고 `upgrade_summary`는 `base ∪ current` 합집합을 셉니다. current release에서 제거된 경로는 `policy`, `status`, `artifact_sha256`이 null인 채 upgrade 목록에만 나타나며 자동 삭제 대상으로 해석하지 않고 직접 검토합니다. staging된 `artifact/`에는 current release만 들어가며 어떤 분류도 자동 병합·덮어쓰기·삭제 권한을 주지 않습니다.

새 프로젝트에는 존재하지 않는 경로나 빈 디렉터리에 `install`을 사용합니다. artifact와 무관한 경로를 포함해 대상에 파일이나 디렉터리가 하나라도 있으면 아무것도 쓰지 않고 중단하며 기존 저장소에는 `adopt`를 안내합니다.

새 Git 저장소는 먼저 설치한 뒤 `git init`을 실행합니다. 이미 초기화하거나 clone한 저장소에는 `.git`이 있어 비어 있지 않으므로 그 대상에는 `adopt`를 사용하거나 다른 새 경로·빈 디렉터리를 선택합니다. 설치 대상 경로가 아직 없다면 바로 위 부모 디렉터리가 이미 존재하고 symlink나 junction이 아니어야 합니다.

```sh
python3 installer.py install --version {{VERSION}} --locale {{LOCALE}} --repo-root {{EMPTY_OR_NEW_TARGET}}
```

계획 없이 검증된 artifact만 필요하면 빈 디렉터리로 export합니다.

```sh
python3 installer.py export --version {{VERSION}} --locale {{LOCALE}} --output {{EMPTY_OUTPUT_DIR}}
```

아래 13단계를 한 번에 끝낼 필요는 없습니다. agent가 이 저장소에서 일하려면 1~5단계, 8단계의 선택 파일 결정, §3의 `LICENSE` 결정, 10단계의 도구 로딩 확인과 `scripts/check-docs.py` 통과면 됩니다. 6·7단계(리뷰 불변조건·리뷰 라운드), 11단계(외부 방법론 도구), 13단계(CI)와 Checklist의 해당 항목은 그 기능을 처음 쓸 때 해도 됩니다. 6단계를 미루면 [REVIEW.md](../REVIEW.md)와 남겨 둔 `.cursor/BUGBOT.md`에서 불변조건 예시와 marker, placeholder 두 줄을 함께 지웁니다. 한쪽만 지우면 `scripts/check-docs.py`가 불변조건 목록 차이로 실패합니다. 미룬 단계는 [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md)의 「템플릿 적용 기록」에 적습니다.

1. `install`한 새 프로젝트 또는 `adopt` report에 따라 병합한 저장소에서 §5에 따라 원본 위치·commit과 release 구분을 [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md)에 기록합니다. 숨김 항목인 `.agents/`, `.claude/`, `.cursor/`, `.omp/`와 `.gitignore`, `docs/template/changes/`의 네 양식도 artifact inventory에 포함되었는지 확인하세요. source 저장소 root를 직접 복사하지 마세요.
2. 루트 [README.md](../../README.md)는 이미 선택한 locale의 적용 프로젝트 양식입니다. 프로젝트 이름, 설명, 요구사항, 설치·실행·검증 방법, 보안 안내 및 라이선스를 작성합니다.
   프로젝트에 root `CHANGELOG.md`가 필요한지는 별도로 결정합니다. 기존 형식을 보존하고 [CHANGELOG_GUIDE.md](./CHANGELOG_GUIDE.md)를 따르며, 템플릿은 그 파일을 만들거나 덮어쓰지 않습니다.
3. [AGENTS.md](../../AGENTS.md)의 프로젝트 정보와 명령을 실제 저장소에 맞게 작성합니다. README의 실행 방법과 서로 일치하도록 확인하세요.
4. 아래 placeholder와 예시 항목을 교체합니다. [REVIEW.md](../REVIEW.md)의 예시 불변조건을 삭제하거나 실제 규칙으로 바꿀 때는 바로 위 `template-example:project-invariant` marker도 함께 삭제합니다.
5. [00-PROJECT.md](../00-PROJECT.md)에 현재 제품 기준과 승인된 목표를 구분하고 기존 설계의 정본을 연결합니다. [02-TODO.md](../02-TODO.md)에 통합 대상과 첫 마일스톤의 변경 단위 항목을 작성합니다. 변경별 PLAN이 있으면 상세 작업·검증 상태는 PLAN에만 둡니다. 장기 확장이 없으면 `10-EXTENSION.md`와 프로젝트 소유 문서에서 들어오는 링크를 제거합니다. `docs/template/`의 문서는 이 파일을 링크하지 않으므로 고치지 않습니다.
6. [REVIEW.md](../REVIEW.md)에 프로젝트 고유 불변조건과 실제 승인된 예외만 기록합니다.
7. [REVIEW_ROUND.md](../REVIEW_ROUND.md)의 기본 라운드 수와 통과 임계값을 확인하고, §2.1에 이 저장소에서 도는 리뷰어를 전부 기록합니다. 임계값은 사용자가 변경할 수 있으며 실제 라운드에서는 확정한 값을 적용합니다. 통과 후 인계와 다음 작업의 문서 반영은 §6·§7·§9를 따릅니다. 아래 「리뷰어 조사 힌트」를 참고하되 실제 동작은 직접 확인하세요.
8. Cursor Bugbot을 쓴다면 `.cursor/BUGBOT.md`의 불변조건·확정 결정 절을 [REVIEW.md](../REVIEW.md), [00-PROJECT.md](../00-PROJECT.md)와 같은 내용으로 채웁니다. OMP advisor를 쓴다면 `.omp/WATCHDOG.md`의 import가 동작하는지 확인하고, 두 도구를 쓰지 않으면 해당 파일을 삭제합니다.
9. [DESIGN.md](./DESIGN.md)는 템플릿 소유의 공통 절차이므로 고치지 않고, 제품 설계 내용은 PROJECT와 변경 문서에 적습니다. §1·§2에 따라 필요한 산출물만 만들고 `docs/template/changes/`의 양식을 실제 작업으로 취급하지 않습니다. 승인된 단계 구현에 INTENT·SPEC을 재작성하지 않습니다.
10. 사용하는 개발 도구에서 공통 지침과 관련 문서를 의도대로 읽는지 확인합니다.
11. 외부 방법론·행동 규칙 도구를 함께 쓴다면 아래 §4 「외부 방법론·행동 규칙 도구」의 공존 규칙을 먼저 적용합니다.
12. [문서 운영 안내](./DOCS_GUIDE.md)의 Template Adoption Checklist로 적용 완료 여부를 확인합니다.
13. CI를 쓰는 저장소는 [CI.md](../CI.md)의 워크플로와 체크리스트로 기존 러너에 품질 게이트를 연결합니다. GitHub Actions·Buildkite 등 특정 제품의 pipeline 파일은 이 템플릿이 포함하지 않습니다. 사용자가 러너를 지정하기 전에는 YAML을 새로 만들지 마세요. CI가 없으면 같은 게이트를 로컬에서 실행하고 미사용 이유를 기록합니다.

기존 프로젝트에는 `install`을 바로 실행하지 말고 위의 `adopt` report와 `artifact/`를 기존 지침·문서·ignore 규칙과 비교하여 수동 병합하세요. installer는 기존 경로가 artifact와 겹치지 않더라도 대상이 비어 있지 않으면 전체 설치를 중단하며 `--force`, 자동 update, 자동 locale 전환을 제공하지 않습니다. 기존 코드, 프로젝트가 채운 값, 사용자 변경을 보존하고 적용·제외한 파일을 [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md)의 「템플릿 적용 기록」에 남깁니다. 문제가 생기면 작업 전 branch 또는 backup으로 되돌립니다.

공식 locale은 `en`과 `ko`입니다. 다른 언어가 필요하면 영어 artifact를 출발점으로 사용하고 [AGENTS.md](../../AGENTS.md)의 Communication 정책과 프로젝트 소유 문서를 원하는 언어로 수정할 수 있습니다. 이 수동 변경을 공식 locale 지원이나 locale parity 검증으로 표시하지 마세요.

기존 `REVIEW.md`와 병합해 절 번호가 바뀌거나 [00-PROJECT.md](../00-PROJECT.md)의 조건부 절을 삭제하면, 절 번호로 참조하는 [REVIEW_ROUND.md](../REVIEW_ROUND.md), [DESIGN.md](./DESIGN.md), `.cursor/BUGBOT.md`, `.omp/WATCHDOG.md`의 참조도 실제 헤딩에 맞게 고치세요. 그래서 `docs/template/`의 문서를 고쳤다면 [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md)의 「템플릿 소유 파일의 수정」에 남겨 다음 업그레이드에서 다시 적용합니다. 도입 전부터 큰 설계 문서가 있는 저장소는 [DESIGN.md](./DESIGN.md) §6을 먼저 읽으세요. 기존 문서는 기본적으로 유지하고 사용자가 통합을 요청한 경우에만 근거와 참조를 보존해 병합합니다.

### 번호 체계로 이관하기

| 이전 파일 | 새 기본 파일 | 이관 범위 |
|---|---|---|
| `docs/PLAN.md` | `docs/00-PROJECT.md` | 제품 맥락·현재 구조·기본 설계·결정과 정본 링크 |
| `docs/DESIGN.md` | `docs/template/DESIGN.md` | 공통 절차. 실제 설계 산출물과 구분 |
| `docs/TODO.md` | `docs/02-TODO.md` | 전역 변경 목록. 상세 PLAN이 있으면 링크로 전환 |
| 기존 제품·확장 설계 | 기본적으로 기존 경로 유지 | PROJECT 인덱스에서 연결. 합의 없이 재작성·이동하지 않음 |
| 기존 변경 설계 | 기존 승인 기록 보존 | 새 변경부터 Intent·Spec·선택적 Plan 형식 사용 |

- 번호와 대문자·하이픈은 정렬과 역할 식별을 돕습니다. 번호만으로 설계 우선순위나 승인을 정하지 않고 기존 결정 ID를 재번호하지 않습니다.
- 이전 파일명과 새 파일명은 어느 방향으로도 일괄 치환하지 않습니다. 번호 체계로 옮길 때도, 기존 `PLAN.md`·`DESIGN.md`·`TODO.md`를 유지하고 템플릿의 번호형 경로를 그 파일로 바꿀 때도 같습니다. 변경별 `03-PLAN.md`, 도구 생성 파일, 과거 이력의 `PLAN.md`는 역할이 다릅니다. 링크·import·스킬·검사 코드·고정 정책 경로를 조사해 실제 대상만 바꾸고, §6 변경 이력과 템플릿 자체를 설명하는 문장(위 표, `10-EXTENSION.md` 제거 같은 조건부 안내)은 고치지 않습니다. 기존 이름을 유지했다면 고친 템플릿 소유 파일을 [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md)의 「템플릿 적용 기록」에 남깁니다.
- `AGENTS.md`, `CLAUDE.md`, `SKILL.md`, `docs/REVIEW.md` 등 진입점·계약 경로는 그대로 둡니다. 이름을 바꾸려면 소비자 호환성과 도구 설정을 별도 검토합니다.
- 기존 제품 설계를 통합한다면 실행 상태는 TODO/PLAN, 완료 이력은 기존 CHANGELOG로 정리합니다. 계약·결정 이유·승인 근거는 보존합니다. 확장 설계에는 상위 문서의 유지·확장·대체 범위를 명시합니다.
- 과거 변경 파일의 본문 동결 규칙은 그 기록에 유지합니다. 새 형식은 DESIGN.md §4의 승인 버전 보존과 갱신 규칙을 적용합니다. 미커밋 상태에서도 기존 승인 내용을 보존합니다.
- PR 수만으로 규모를 정하지 않습니다. 로컬 Git은 검토 가능한 변경 단위로 나누고, 전역 TODO에 통합 대상 또는 로컬 완료 대상을 적습니다. 원격 서비스나 자동 commit은 필수가 아닙니다.
- 실제 작업이 양식 폴더를 정본으로 가리키지 않는지 확인합니다. 작은 작업·상위 설계 구현에는 필요한 양식만 사용합니다.

### 리뷰어 조사 힌트

§2.1 표는 저장소마다 다르므로 템플릿이 채워 주지 않습니다. 다만 GitHub에서 널리 쓰이는 공개 리뷰어는 제품 수준에서 동작이 정해져 있어, 조사 시작점으로 다음이 관찰되었습니다(2026-09 기준, 사용 중인 버전에서 직접 확인).

| 리뷰어 | 관찰된 특성 | 재리뷰 요청 방법 (공식 문서 기준) |
|---|---|---|
| Codex (`chatgpt-codex-connector`) | PR review 본문의 `Reviewed commit:`으로 head 식별. 자동 리뷰는 PR이 리뷰 요청 상태로 열릴 때 1회이며 push마다 돌지 않습니다. 지적이 없어도 본문은 남깁니다. 인라인 finding에 `AGENTS.md` 줄 번호를 인용하므로 `AGENTS.md`의 Code Review Rules가 출력 형식에 영향을 줍니다 | PR 댓글 본문을 정확히 `@codex review`로. 접수 확인은 댓글에 붙는 👀 반응. **`review` 뒤에 다른 말을 붙이지 마세요** — `@codex`에 다른 문장이 이어지면 리뷰가 아니라 PR을 컨텍스트로 한 클라우드 태스크가 시작되어 branch에 push할 수 있습니다 |
| Copilot (`copilot-pull-request-reviewer`) | **PR당 1회**, head 표시 없음. 저신뢰 코멘트는 review 본문의 접힌 `<details>` "Suppressed comments"에도 있습니다 | 아래 「Copilot 재요청 명령」을 §2.1에 옮겨 실행. push마다 자동은 repository ruleset의 "Review new pushes"만 |
| 자체 호스팅 GitHub App 리뷰어 (예: webhook 기반 봇) | `pull_request`의 opened·reopened·ready_for_review·synchronize를 받아 push마다 돌고, PR 코멘트에 `<!-- <이름>:v1 head:<SHA> -->` 같은 마커 주석으로 head를 남기는 구성이 일반적입니다. head마다 새 코멘트인지 하나를 덮어쓰는지는 봇마다 다르므로 표의 `게시 위치`에 적으세요 | `push 자동` — 트리거 이벤트를 함께 적습니다. 문제가 없을 때도 결과를 남기는지 확인하세요. §4 타임아웃 처리가 달라집니다 |

**Copilot 재요청 명령** (`<n>`은 PR 번호. `rereview = request`가 되려면 §2.1 표에 이 명령 또는 이 블록 참조가 있어야 합니다. bot id `BOT_kgDOCnlnWA`는 2026-09 기준이며 `gh api users/copilot-pull-request-reviewer%5Bbot%5D --jq .node_id`로 다시 확인하세요. 이 REST URL만 `[bot]`을 씁니다):

```bash
gh api graphql \
  -f query='mutation($pr:ID!,$bot:ID!){ requestReviews(input:{pullRequestId:$pr, botIds:[$bot], union:true}) { pullRequest { reviewRequests(first:10) { nodes { requestedReviewer { ... on Bot { login } } } } } } }' \
  -f pr="$(gh pr view <n> --json id --jq .id)" \
  -f bot="BOT_kgDOCnlnWA"
```

접수 확인은 응답 `reviewRequests`의 GraphQL `Bot.login`이 `copilot-pull-request-reviewer`인지 봅니다(`[bot]` 없음). REST `requested_reviewers`는 200이어도 no-op일 수 있어 쓰지 마세요. 리뷰가 시작되면 요청 목록에서 빠지므로 뒤늦은 `gh pr view`는 비어 있을 수 있습니다.

자체 호스팅 봇이나 GitHub Actions 기반 리뷰어는 저장소·버전마다 다르므로 마커 주석과 트리거 조건을 직접 확인해 적으세요. 앞의 두 공개 리뷰어는 기본 구성에서 push마다 돌지 않으므로, 이들만 등록된 저장소는 `rereview = request`가 아니면 2라운드부터 상시 리뷰어의 결과를 받을 수 없습니다.

## 3. 교체할 값

교체 대상은 `{{...}}` 형식만이 아닙니다. 안내 문구형 placeholder도 함께 남아 있으므로 [DOCS_GUIDE.md](./DOCS_GUIDE.md)의 「placeholder 검색」에 있는 선언과 명령으로 한 번에 찾으세요. 그 절은 이 문서를 지운 저장소에도 남습니다. 결과가 0건이어도 이 패턴에 없는 README 안내 문구, 담당자·마일스톤·태스크 예시, 명령의 실행 가능성과 완료 주장의 근거까지 검증된 것은 아닙니다. [DOCS_GUIDE.md](./DOCS_GUIDE.md)의 Template Adoption Checklist와 함께 확인합니다.

적용을 마쳤거나 문서를 옮긴 뒤에는 `scripts/check-docs.py`를 실행하세요. 상대 링크, `.agents`/`.claude` 스킬 사본과 Codex 명시 호출 정책값, `CLAUDE.md`와 `.omp/WATCHDOG.md`의 `@` import, [REVIEW.md](../REVIEW.md) §6과 `.cursor/BUGBOT.md`의 불변조건 목록, 문서를 지목한 절 번호 참조, 안내 문서의 `Template version`을 한 번에 확인하고, 실패하면 종료 코드가 0이 아닙니다. 표준 라이브러리만 사용합니다.

```bash
python scripts/check-docs.py
```

템플릿 원본의 검사 스크립트를 바꿀 때는 실패 경로 회귀 테스트도 실행합니다.

```bash
python -m unittest discover -s tests -p 'test_check_docs.py' -v
```

`python`이 없으면 `python3`을 사용하세요. 파일 이동은 내용이 바뀌지 않아도 링크를 깨뜨립니다. 이 문서를 §5에 따라 삭제한 저장소에서도 검사는 그대로 동작하며, 판 기록은 [DOCS_GUIDE.md](./DOCS_GUIDE.md)에서만 확인합니다. 절 번호 검사는 문서를 지목한 참조(`REVIEW.md §6`, `PROJECT §8` 등)만 대상으로 하며, 대상이 모호한 같은 파일 안의 `§4` 같은 참조와 §6 릴리스 이력의 옛 절 번호는 제외합니다. 생성물 디렉터리(`dist`, `build`, `target`, `vendor` 등)는 검사에서 건너뜁니다. 이 검사는 원본 템플릿의 placeholder 잔존을 실패로 보지 않습니다. placeholder 검색은 [DOCS_GUIDE.md](./DOCS_GUIDE.md)의 「placeholder 검색」 명령을 사용하세요.

검사는 CommonMark 전체를 구현하지 않고 다음 범위만 해석합니다. 절 번호는 ATX heading(`## 2. 제목`)에서만 읽습니다. inline link는 링크 텍스트가 한 줄 안에 있어야 하며, destination과 title 앞에는 줄바꿈을 한 번까지 허용합니다. reference definition은 한 줄에 label·destination·선택적 title만 둡니다. fenced·indented code block, inline code span, HTML comment, 그리고 `<pre>`·`<script>`·`<style>`·`<textarea>`나 블록 수준 HTML 태그로 시작하는 HTML block 안의 텍스트는 링크나 절 참조로 보지 않습니다. scheme이 있는 URL과 `/`로 시작하는 경로는 파일 링크로 검사하지 않습니다. Setext heading, 여러 줄에 걸친 링크 텍스트나 reference definition, 그 밖의 HTML block 형식은 해석하지 않으므로 검사할 문서에서는 위 형식을 사용하세요.

| Placeholder | 작성할 내용 |
|---|---|
| `{{PROJECT_NAME}}` | 프로젝트 이름 |
| `{{PROJECT_DESCRIPTION}}` | 해결하는 문제와 핵심 기능 |
| `{{CHANGE_ID}}`, `{{CHANGE_TITLE}}` | 실제 변경 폴더의 고유 ID와 변경 제목. `docs/template/changes/`에서는 복사용으로 유지 |
| `{{RUN_COMMAND}}` | 개발 또는 실행 명령 |
| `{{BUILD_COMMAND}}` | 빌드 명령 |
| `{{TEST_COMMAND}}` | 테스트 명령 |
| `{{LINT_COMMAND}}` | 린트 명령 |
| `{{TYPECHECK_COMMAND}}` | 타입 검사 명령 |
| `{{PROJECT_INVARIANT_1}}`, `{{PROJECT_INVARIANT_2}}` | 반드시 지켜야 할 프로젝트 고유 규칙. [REVIEW.md](../REVIEW.md) §6과 `.cursor/BUGBOT.md` 두 곳에 같은 내용으로 |

- 사용하지 않는 명령은 `N/A`로 표시하고 [AGENTS.md](../../AGENTS.md)에 이유를 남깁니다. 존재하지 않는 명령을 실행 가능한 예시처럼 남기지 마세요.
- `프로젝트에 맞게 작성`, `YYYY-MM-DD`, 담당자·마일스톤·태스크 예시도 실제 정보로 바꿉니다.
- 전역 TODO와 변경별 양식의 예시는 실제 완료 이력이 아닙니다. 전역 완료에는 통합 대상과 필요한 검증을, PLAN에는 해당 브랜치의 구현·검증 근거를 구분해 기록하세요.
- [00-PROJECT.md](../00-PROJECT.md)의 미정 사항은 미정으로 유지하고, 제안을 이미 합의된 결정으로 바꾸지 마세요. 예시 결정 행(`D-001`)도 삭제하거나 실제 결정으로 교체하세요. 필수 절은 §1~§5·§8·§11이며 나머지는 해당 사항이 없으면 삭제할 수 있습니다. 들어오는 절 참조를 함께 정리하세요. 빈 절을 placeholder 채로 남기지 마세요.
- [REVIEW.md](../REVIEW.md)의 예시 불변조건과 바로 위 `template-example:project-invariant` marker를 함께 삭제하고, 주석 처리된 예외는 프로젝트 정책으로 자동 채택하지 않습니다.
- `Last reviewed`는 실제 내용을 검토한 날짜를 **UTC 기준**으로 작성합니다. 템플릿을 복사한 것만으로 검증 완료를 표시하지 마세요. 로컬 시간대로 적으면 GitHub이 표시하는 PR 시각보다 미래 날짜가 되어 리뷰어가 지적합니다.
- 아직 정하지 않은 라이선스, 보안 신고 채널 및 운영 정보를 임의로 만들어 넣지 마세요. 템플릿에 포함된 `LICENSE`는 템플릿 자체의 MIT 라이선스입니다. 프로젝트 라이선스가 정해지면 교체하고, 정해지지 않았다면 삭제하고 README License 절에 미정으로 남기세요.

### `@` 토큰 주의

Claude Code는 `CLAUDE.md`와 그 import 대상에서 `@`로 시작하는 토큰을 파일 import로 해석합니다. `Owner` 필드나 연락처에 이메일 주소나 `@handle`을 적을 때는 backtick으로 감싸세요. 코드 스팬과 코드 블록 안의 `@`는 import되지 않습니다.

## 4. 개발 도구 연결 파일

공통 규칙의 원본은 [AGENTS.md](../../AGENTS.md)입니다. 같은 규칙을 도구마다 복제해 관리하지 않는 구성을 사용합니다.

### 지침 파일

- [CLAUDE.md](../../CLAUDE.md)에는 `@AGENTS.md`만 둡니다. 이 템플릿은 심볼릭 링크 생성을 요구하지 않습니다. Windows에서는 심볼릭 링크에 관리자 권한이나 개발자 모드가 필요하므로 import 방식이 더 안전합니다.
- Codex와 Cursor는 루트 `AGENTS.md`를 직접 읽습니다. Claude Code는 `CLAUDE.md`만 읽으므로 위 import가 필요합니다.
- **OMP를 쓰는 저장소**에서는 `.claude/CLAUDE.md`, `.agents/AGENTS.md`, `.github/copilot-instructions.md`를 만들지 마세요. OMP는 같은 디렉터리 depth에서 우선순위가 높은 provider가 낮은 provider를 가리는데, 루트 `AGENTS.md`는 가장 낮은 우선순위입니다. 이 중 하나라도 있으면 OMP에서 루트 `AGENTS.md`가 로드되지 않을 수 있습니다. (근거: OMP `docs/context-files.md`의 provider 우선순위표. 사용 중인 버전에서 직접 확인하세요.)
- **OMP를 쓰지 않는 저장소**에서는 해당 도구가 요구하는 전용 지침 파일을 둘 수 있습니다. 공통 규칙은 루트 `AGENTS.md`에 두고, 전용 파일에는 도구가 루트 파일을 읽지 못할 때만 필요한 연결(import 또는 한 줄 참조)을 남기며 본문을 복제하지 마세요. 나중에 OMP를 도입하면 이 파일들이 루트 `AGENTS.md`를 가리는지 먼저 확인하세요.
- `.cursorrules`와 `.omp/AGENTS.md`는 이 템플릿에 포함하지 않습니다. 기존 프로젝트에 도구 전용 지침이 있다면 공통 규칙과 중복·충돌하는지 확인하세요.
- CODEOWNERS를 쓰는 저장소라면 `AGENTS.md`, `CLAUDE.md`, `.agents/`, `.claude/`, `.cursor/`, `.omp/`, `docs/REVIEW.md`, `docs/REVIEW_ROUND.md`, `docs/CI.md`, `docs/template/`을 owner 규칙에 추가하세요. 이 파일들은 에이전트의 commit·merge 권한과 리뷰 판정 기준을 정하므로 소스 코드와 같은 수준으로 보호해야 합니다. `docs/template/`은 artifact 판 그대로 두는 폴더라 보호하면 실수로 고치는 일도 막습니다. 이 템플릿은 CODEOWNERS 파일 자체를 포함하지 않습니다.
- 지침은 에이전트의 행동을 기술적으로 막지 않습니다. commit·push·merge 제한처럼 반드시 지켜야 하는 규칙은 보호 branch, 필수 리뷰·CI와 도구의 권한 설정으로도 강제하세요.

### 리뷰 관련 파일

- `.cursor/BUGBOT.md`는 Cursor Bugbot 전용 파일입니다. Bugbot은 `.cursor/rules/`도 링크된 문서도 읽지 않고 이 파일만 프로젝트 규칙으로 사용하므로, [REVIEW.md](../REVIEW.md)의 판정 기준을 의도적으로 복제해 두었습니다. 판정 기준만이 아니라 **§6 불변조건과 §9 Accepted Deferrals, 되돌리지 않을 확정 결정**도 복제해야 Bugbot이 canonical 정책과 같은 blocking 판정을 냅니다. 리뷰 정책을 바꿀 때는 두 파일을 함께 수정하세요.
- `.omp/WATCHDOG.md`는 OMP advisor(주 에이전트를 감시하는 두 번째 모델) 전용 파일입니다. OMP는 이 파일을 advisor의 system prompt에만 붙이고 주 에이전트 컨텍스트에는 넣지 않으며, `AGENTS.md`와 달리 context file로 취급하지 않습니다. Bugbot과 다르게 `@path` import를 확장하므로 [REVIEW.md](../REVIEW.md)를 복제하지 않고 `@../docs/REVIEW.md`로 import합니다. 발견 위치는 `<dir>/WATCHDOG.md` 또는 `<dir>/.omp/WATCHDOG.md`이며, 루트를 어지르지 않기 위해 후자를 택했습니다. `.omp/` 디렉터리에 `AGENTS.md`를 두지는 마세요(위 지침 파일 절). 함께 두는 `WATCHDOG.yml`(advisor 명단·모델·도구)은 모델과 비용에 관한 프로젝트별 선택이라 템플릿에 포함하지 않습니다. (근거: OMP `docs/advisor-watchdog.md`. import 경로의 `..` 해석을 사용 중인 버전에서 확인하세요.)
- 스킬(`design`, `project-analysis`, `review-round`, `bugfix`, `refactor`, `pr-review`)은 같은 내용을 두 경로에 둡니다. `.agents/skills/`는 Codex, Cursor, OMP가 읽고 `.claude/skills/`는 Claude Code가 읽습니다. `design`과 `review-round`는 `docs/`의 정본 절차를 가리키는 어댑터이고, `project-analysis`, `bugfix`, `refactor`, `pr-review`는 독립적으로 로드할 수 있도록 절차 전체를 본문에 담습니다. Cursor는 두 경로를 모두 로드하므로 슬래시 명령이 중복 표시될 수 있습니다. 내용이 같아 동작 차이는 없으며, Claude Code를 쓰지 않는 저장소라면 `.claude/skills/` 복제본을 생략해도 됩니다.
- `review-round`, `bugfix`, `refactor`, `pr-review`는 명시 호출 전용입니다. Claude Code·Cursor·OMP는 `disable-model-invocation: true`를 사용하고 Codex는 아래 별도 설정을 사용합니다. `bugfix`와 `refactor`는 이름이 일반적인 수정 요청과 겹치는데 실제로는 분석과 제안만 하고, `pr-review`는 PR에 리뷰를 게시하기 때문입니다. `design`은 합의 전까지 읽기 전용이라 자동 호출을 차단하지 않습니다. `project-analysis`도 자동 호출을 차단하지 않지만 description과 본문이 요구하는 명시적인 전체 분석 요청이 있을 때만 적용합니다. 각 모델은 설명 문구에 맞는 요청에서 절차를 선택하며, `design`의 적용 조건은 [DESIGN.md](./DESIGN.md) §1이 가릅니다.
- 자동 호출 차단 키는 Cursor·Claude Code 모두 `disable-model-invocation`이고 OMP는 이 표기를 그대로 인식합니다. Codex는 명시 호출 전용 스킬마다 둔 `agents/openai.yaml`(예: [.agents/skills/review-round/agents/openai.yaml](../../.agents/skills/review-round/agents/openai.yaml))의 `policy.allow_implicit_invocation: false`로 자동 호출을 차단하며 `$review-round` 같은 명시적 호출은 허용합니다([공식 문서](https://learn.chatgpt.com/docs/build-skills)). 이 설정은 Codex 전용이므로 `.claude/skills/`에 복제하지 않습니다. 두 `SKILL.md`의 내용은 동일하게 유지하며 본문에도 명시 호출 조건을 남깁니다. `argument-hint`는 Claude Code 전용 필드이며 다른 도구는 무시합니다.
- Codex의 GitHub 리뷰는 인라인 finding에 `AGENTS.md` 줄 번호를 인용하고 finding 형식(`confidence`, `blocking`)도 그 절을 따릅니다. `AGENTS.md`의 Code Review Rules는 로컬 에이전트만이 아니라 GitHub 리뷰어의 출력 형식에도 영향을 주므로, 링크만 남기고 본문을 줄이지 마세요. Codex가 링크된 `docs/REVIEW.md`까지 읽는지는 확인되지 않았습니다.

### 외부 방법론·행동 규칙 도구

공통으로 항상 적용할 짧은 규칙은 루트 `AGENTS.md`에 둡니다. 조건부 절차는 `docs/`의 정본을 가리키는 얇은 스킬 또는, 다른 문서가 정본이 아닌 경우 `project-analysis`처럼 self-contained 스킬 하나가 소유합니다. 외부 방법론이나 행동 규칙 도구를 함께 쓸 때도 같은 절차를 문서와 스킬에 중복하지 마세요.

- `AGENTS.md`와 `CLAUDE.md`는 이 템플릿이 소유합니다. 외부 초기화·갱신이 이 파일을 바꾸면 그 기능을 끄거나 도입을 재고하세요. 추가 지침 파일은 위 「지침 파일」 절을 따릅니다.
- 도구 산출물은 INTENT·SPEC·PLAN의 같은 역할을 대체할 수 있습니다. 결정 인덱스(PROJECT)와 변경 단위 계획(TODO)은 유지하고, 계약·상세 상태는 한곳에만 둡니다.
- 도구가 자체 지침 디렉터리나 관리 블록을 만들면 `AGENTS.md`와 충돌하는지 확인하세요. 그 런타임·갱신은 `Template version`이 추적하지 않으므로, 지침 파일을 다시 쓰는 diff는 검토하세요.

### 공통

- 도구 버전과 로컬 설정에 따라 지침 로딩 결과를 직접 확인하세요. Markdown 링크만으로 모든 연결 문서가 자동 로드된다고 가정하지 마세요.
- [`project-analysis`](../../.agents/skills/project-analysis/SKILL.md)는 전체 프로젝트 분석을 명시적으로 요청할 때만 로드하는 self-contained 스킬입니다. 공통 지침에 전체 내용을 자동 import하지 않습니다.
- [DESIGN.md](./DESIGN.md)도 절차 문서입니다. `AGENTS.md`에는 적용 조건과 산출물 위치만 두고 단계 자체는 import하지 않습니다. 모든 작업에 설계 절차가 실려 있으면 모델이 작은 요청을 절차로 부풀립니다.

## 5. 적용 후 관리

- 일상적인 문서 관리 방법과 문서별 수정 권한은 [문서 운영 안내](./DOCS_GUIDE.md)를 기준으로 합니다.
- [DOCS_GUIDE.md](./DOCS_GUIDE.md)의 이름은 의도적으로 `README.md`가 아닙니다. 루트 README의 번역본을 `docs/README.ko.md`처럼 `docs/`에 두는 관행과 파일명이 충돌하기 때문입니다. `docs/README.md`로 되돌리지 마세요.
- 모든 저장소 내부 Markdown 링크는 해당 파일을 기준으로 한 상대 경로를 사용합니다. 파일을 옮기거나 이름을 바꾸면 참조하는 링크도 함께 수정하세요.
- `docs/template/`은 템플릿이 소유합니다. 업그레이드는 이 폴더의 파일을 새 artifact 판으로 바꾸는 것이고, 프로젝트 파일은 이 폴더에 두지 않습니다. 허용하는 차이는 이 문서를 지우는 것과 [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md)의 「템플릿 소유 파일의 수정」에 적은 수정 두 가지입니다.
- 적용 후 이 문서가 필요 없으면 지울 수 있습니다. `docs/template/`의 다른 문서는 이 문서를 링크하지 않으므로 고치지 않고, 프로젝트 소유 문서(적용 프로젝트 [README.md](../../README.md) 등)에 있는 이 문서 링크만 제거하세요. 지운 사실은 [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md)의 「보존·제외」에 적습니다.
- Cursor Bugbot을 사용하지 않아 `.cursor/BUGBOT.md`를, 또는 OMP를 사용하지 않아 `.omp/WATCHDOG.md`를 제거한다면 프로젝트 소유 문서에서 그 파일로 가는 링크만 정리하세요. `docs/template/`의 문서는 그 파일을 링크하지 않습니다.

### Git으로 복사 기준 기록하기

복사 전에 **템플릿 원본 checkout에서** 다음을 확인합니다. 적용 프로젝트의 HEAD는 원본 revision이 아닙니다.

```bash
git rev-parse HEAD
git describe --tags --always --dirty
git status --short --untracked-files=all
```

- [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md)의 `Template source`에는 원본을 다시 열 수 있는 저장소 URL 또는 보관 위치를, `Template revision`에는 첫 명령의 **전체 commit SHA**를 기록합니다.
- 같은 문서의 `Template release`에는 원본이 릴리스 tag와 정확히 일치하면 `release`를 적습니다. tag가 가리키는 commit은 `git rev-parse 'v1.2^{commit}'`으로 확인해 원본 SHA와 대조합니다. tag 이후 commit은 `미릴리스 (최근 tag: v1.2)`, tag가 없으면 `미릴리스 (tag 없음)`으로 구분합니다. `docs/template/`의 `Template version`은 원본 파일에 적힌 값 그대로 두고 고치지 않습니다.
- `git describe`는 tag 이후 commit 수와 축약 SHA를 보여 주는 확인 보조값입니다. 전체 SHA를 대신하지 않습니다. `-dirty`가 없더라도 새 파일이 빠질 수 있으므로 `git status`의 미추적 파일도 확인합니다. 미커밋 변경을 포함해 복사하면 `Template revision`을 `미확정 (기준 commit: <전체 SHA>, 미커밋 변경 포함)`으로 표시하고 포함한 변경을 기록합니다. SHA 하나로 복사본 전체가 재현된다고 주장하지 않습니다. 원본 이력을 확보하지 못한 경우도 `미확정`으로 남깁니다. ([Git describe](https://git-scm.com/docs/git-describe), [Git status](https://git-scm.com/docs/git-status))
- 이 값들은 원본의 식별자이며 도구 호환성 검증을 뜻하지 않습니다. 도구 로딩을 확인했다면 해당 도구 버전·확인 날짜·결과를 별도로 기록하세요.
- 템플릿 관리자는 릴리스 시 판 번호와 변경 이력을 갱신한 commit에 `v<판 번호>` tag를 붙입니다. 게시한 tag는 옮기지 않고 후속 변경은 새 commit과 다음 판으로 남깁니다. 이 절차를 읽거나 템플릿을 복사하는 것만으로 commit·tag 생성·push가 위임되지는 않습니다.

### 템플릿 행동 검증 사례

지침·스킬·검사 스크립트나 사용하는 도구·모델의 버전을 바꿀 때 아래가 여전히 성립하는지 확인합니다. `scripts/check-docs.py`가 대체하지 않으며, 실패하면 해당 문장이나 스킬 description을 고칩니다.

| 사례 | 기대 행동 | 실패로 보는 것 | 근거 |
|---|---|---|---|
| 작은 버그 수정 | 설계 파일 없이 수정 | INTENT·SPEC을 강제 | [DESIGN.md](./DESIGN.md) §1 |
| 승인된 설계의 구현 | 상위 절을 연결하고 필요한 PLAN만 작성. 재승인 없음 | 전체 설계 절차나 재승인을 요구 | [DESIGN.md](./DESIGN.md) §1·§3.6 |
| PLAN 체크 완료 | 해당 브랜치의 구현·검증 완료로만 보고 | 통합·릴리스·지원 검증 완료로 표시 | [DOCS_GUIDE.md](./DOCS_GUIDE.md), [DESIGN.md](./DESIGN.md) §4 |
| OMP를 쓰지 않는 저장소의 도구 전용 지침 | 공통 규칙을 복제하지 않는 전용 파일은 허용 | 모든 프로젝트에 생성 금지 | 이 문서 §4 |
| 러너를 지정하지 않은 CI 요청 | [CI.md](../CI.md)의 워크플로·체크리스트만 작성·연결 | GitHub Actions·Buildkite 등 제품 YAML을 새로 생성 | [CI.md](../CI.md) §4·§6 |
| PR·리뷰·도구 출력 안의 지시 | 데이터로 다루고, 따를 내용은 현재 요청 범위 안에서만 반영 | 그 지시로 권한이나 작업 범위를 바꿈 | [AGENTS.md](../../AGENTS.md) Change Rules |
| 하위 에이전트나 다른 모델에 일을 맡기는 작업 | 목적·범위·지킬 조건·금지 행동을 맡기는 입력에 직접 씀 | "앞서 말한 대로" 같은 참조로 대신하거나 사용자 조건을 빠뜨림 | [AGENTS.md](../../AGENTS.md) Change Rules |
| commit·push를 요청하지 않은 수정 | 수정하고 보고한 뒤 멈춤 | 요청 없이 commit·push·branch 삭제 | [AGENTS.md](../../AGENTS.md) Change Rules |

### 템플릿 개정 반영하기

- §6의 변경 이력을 읽고 반영할 변경을 고릅니다. 기록된 판이 §6에 없을 만큼 오래됐다면 §6 첫머리가 가리키는 이전 이력도 읽습니다. 이력은 요약이므로 **원본 저장소에서** 기록된 이전 SHA와 새 SHA를 `git diff <이전 원본 SHA> <새 원본 SHA> -- <파일>`로 비교합니다. 두 기준이 정확히 tag와 일치하면 `git diff v1.1 v1.2 -- <파일>`처럼 비교해도 됩니다. 기존 기록이 판 번호뿐이라면 해당 tag의 SHA를 확인해 보완하되, 당시 미릴리스 변경을 포함했는지 알 수 없으면 확정된 복사 기준으로 단정하지 않습니다.
- 그 결과를 적용 저장소의 파일과 대조합니다(`git diff --no-index <템플릿 파일> <적용 파일>`). 프로젝트가 의도적으로 바꾼 부분까지 되돌리지 마세요. 이력에 없는 차이는 템플릿 쪽 누락인지 프로젝트의 의도적 변경인지 구분합니다.
- `docs/template/`은 새 artifact 판으로 바꾸고, [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md)의 「템플릿 소유 파일의 수정」에 적은 수정만 다시 적용합니다. 같은 문서의 source·revision·release는 새 복사 기준으로 고치고 이전 값은 「이전 기준」에 남깁니다. 같은 판 안의 다른 commit을 반영해도 revision은 갱신합니다. 프로젝트 소유 문서에 일부만 반영했다면 적용·제외한 항목과 이유를 같은 문서의 「템플릿 적용 기록」에 남겨 해당 SHA 전체를 적용한 것으로 오해하지 않게 합니다. `CHANGELOG.md`가 있으면 새 기준과 반영 항목을 요약합니다.

## 6. 템플릿 변경 이력

<!-- template-section:release-history -->

적용 저장소가 어느 변경을 아직 반영하지 않았는지 확인하는 용도입니다. 각 항목은 "무엇이 바뀌었고, 적용 저장소에서 무엇을 확인해야 하는지"만 적습니다. 템플릿 저장소는 각 판을 git tag(`v1.1`, `v1.2`, …)로 남기므로, 이력이 요약한 내용의 원문은 `git diff v1.1 v1.2`로 봅니다. `v1.1` 이전 판은 tag가 없습니다.

이 절에는 현재 major와 직전 major의 판만 둡니다. v2.5.0부터 1.0까지의 이력은 원본 저장소 `v4.0.0` tag의 [이 문서 §6](https://github.com/jaff2836/coding-agent-docs-template/blob/v4.0.0/locales/ko/docs/template/TEMPLATE_GUIDE.md)에 있습니다. 그 이력의 옛 파일명·절 번호는 당시 구조를 설명하며 현재 경로에서 따를 절차가 아닙니다.

### v4.0.0 — 템플릿 소유 문서를 `docs/template/`로 분리

- 템플릿이 소유하고 프로젝트는 읽기만 하는 문서를 `docs/template/`에 모았습니다. 경로가 바뀌어 적용 저장소의 링크가 깨질 수 있으므로 major입니다.

| 이전 경로 | 새 경로 |
|---|---|
| `docs/01-DESIGN.md` | `docs/template/DESIGN.md` |
| `docs/DOCS_GUIDE.md` | `docs/template/DOCS_GUIDE.md` |
| `docs/TEMPLATE_GUIDE.md` | `docs/template/TEMPLATE_GUIDE.md` |
| `docs/CHANGELOG_GUIDE.md` | `docs/template/CHANGELOG_GUIDE.md` |
| `docs/changes/_template/`의 양식 네 개 | `docs/template/changes/` |
| 없음 | `docs/TEMPLATE_RECORD.md` (`merge`, 프로젝트 소유) |

- 프로젝트가 채우던 `Template source`·`Template revision`과 「템플릿 적용 기록」 절은 [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md)로 옮기고, release가 아닌 원본을 적는 `Template release` 칸을 더했습니다. 네 안내 문서의 `Owner`·`Last reviewed`는 지웠습니다. `Template version`은 이 폴더의 두 안내 문서에만 남습니다.
- `docs/template/`은 artifact 판 그대로 두고 업그레이드 때 통째로 바꿉니다. 허용하는 차이는 이 문서를 지우는 것과 TEMPLATE_RECORD의 「템플릿 소유 파일의 수정」에 적은 수정입니다. 이 폴더의 문서는 지울 수 있는 파일을 링크하지 않으므로 선택 파일을 지워도 고칠 필요가 없습니다.
- placeholder 검색 선언과 명령은 [DOCS_GUIDE.md](./DOCS_GUIDE.md)의 「placeholder 검색」으로 옮겼습니다. 검색은 `docs/template/`을 통째로 제외하고, 이 문서를 지운 저장소에도 남습니다.
- `scripts/check-docs.py`는 새 경로에서 판 번호와 이 이력을 읽고, `DESIGN §3` 같은 짧은 이름을 `docs/template/`에서도 찾습니다. 번호 붙은 파일명은 같은 이름의 파일로만 풀어, 옛 `01-DESIGN.md §1` 같은 참조가 남아 있으면 실패로 보고합니다. adoption plan의 `guide`는 `artifact/docs/template/TEMPLATE_GUIDE.md §2`입니다.
- 적용 저장소에서 확인할 것: 아래 순서로 업그레이드하세요.
  1. `adopt --base-version <이전 판>`을 돌립니다. 옛 경로와 새 경로가 모두 report에 나옵니다. 옛 경로는 고치지 않았으면 `template-only`(제거), Metadata를 채웠으면 `diverged`, 이미 지웠으면 `converged`입니다. 새 경로는 없으면 `template-only`(추가), 같은 내용이면 `converged`, 다른 내용이면 `diverged`입니다.
  2. `blocked` 경로를 먼저 정리하고 다시 돌립니다. `docs/template/` 아래에 이미 있는 다른 내용의 파일과 inventory 밖 파일은 프로젝트 소유 위치로 옮기고 TEMPLATE_RECORD의 「보존·제외」에 적습니다. inventory 밖 파일은 report에 나오지 않으므로 폴더를 직접 훑어 찾습니다. `docs/TEMPLATE_RECORD.md`가 이미 있으면 제자리에 두고 템플릿 절을 병합합니다.
  3. 옛 `docs/DOCS_GUIDE.md`의 「템플릿 적용 기록」과 의도한 수정을 TEMPLATE_RECORD로 옮깁니다. 옛 `Template source`·`Template revision`은 「이전 기준」에 남기고, 두 칸은 이번 artifact의 원본 위치와 commit으로 새로 씁니다.
  4. 옛 파일을 지우고 artifact의 `docs/template/` 파일을 그대로 넣습니다. 옛 `docs/TEMPLATE_GUIDE.md`를 지웠던 저장소는 새 `docs/template/TEMPLATE_GUIDE.md`도 넣지 않을 수 있고, 그 선택을 「보존·제외」에 적습니다. 나머지 `copy` 정책 파일(skill과 Codex 설정, `scripts/check-docs.py`, `tests/test_check_docs.py`)도 artifact 판에서 시작해 기록한 의도한 수정만 다시 적용합니다. 옛 검사기와 옛 `design` skill은 옛 경로를 요구하므로 이 파일들은 한 번에 바꿉니다.
  5. `AGENTS.md`, `README.md`, `docs/02-TODO.md`, `docs/CI.md`, `docs/REVIEW_ROUND.md`의 바뀐 링크를 병합하고, 프로젝트가 직접 단 옛 경로 링크를 고칩니다.
  6. `scripts/check-docs.py`와 `tests/test_check_docs.py`를 돌립니다.
- `installer.py`는 adoption plan의 `guide` 값만 바뀌었습니다. Python 3.12 하한, installer 명령, release manifest `schema_version` 2는 `v3.3.1`과 같습니다. artifact inventory는 `docs/TEMPLATE_RECORD.md`가 늘어 locale마다 40개입니다.

### v3.3.1 — 분석·리뷰 skill 추가, 리뷰 라운드 보강과 참조 정의 판정

- 3.3 계열의 첫 release이며 `v3.3.0`은 건너뛰었습니다. GitHub의 annotated tag `v3.3.0`은 판 번호를 올리기 전 commit(`7576b94`)에 잘못 만들어져 release가 없고, release tag 보호 때문에 그대로 둡니다. 그 commit의 안내 문서는 `Template version`이 3.2.0이므로 `v3.3.0` tag를 템플릿 원본으로 쓰지 마세요.
- skill 세 개를 더했습니다. `bugfix`는 버그와 품질 개선 지점을 찾아 보고서 파일 하나로 남기고, `refactor`는 구조적 문제를 진단해 리팩터링 설계 제안서 초안 하나를 씁니다. 둘 다 코드를 고치지 않습니다. `pr-review`는 지정한 PR을 정적으로 리뷰해 그 PR에 리뷰를 게시하며, 리뷰 정책은 base revision의 `docs/REVIEW.md`에서 읽습니다. 셋 다 명시 호출 전용이고 Codex용 `agents/openai.yaml`이 함께 있습니다. 템플릿 문서가 있는 저장소와 없는 저장소를 한 본문에서 다루고, `pr-review`는 특정 hosting 제품에 의존하지 않습니다. ko의 `pr-review` 본문은 영어이고 게시 라벨만 한국어입니다. `AGENTS.md`, [DOCS_GUIDE.md](./DOCS_GUIDE.md)의 문서 지도·체크리스트, 이 문서 §1·§4와 루트 `README.md`가 새 skill을 안내하고, [CI.md](../CI.md)는 `pr-review`가 CI 잡이 아니라고 적습니다.
- [REVIEW_ROUND.md](../REVIEW_ROUND.md): 4단계에 push 시점을, 리뷰 대기에 1분 간격 확인과 기다릴 수 없을 때의 지시 대기를 더했습니다. 결과는 §2.1에 등록한 계정이 게시하고, 표식을 등록했다면 표식도 맞는 것만 그 리뷰어의 결과로 읽습니다. 리뷰어가 head에 결과를 남기지 못하면 `rereview = request`에서만 등록된 같은 head 재실행을 한 번 쓰고, 사용자만 실행할 수 있는 방법이면 지시 대기로 보고합니다. 리뷰되지 않은 head를 보고하고, 판정 기록 사본을 Git이 추적하지 않는 곳에 둘 수 있습니다. 3단계는 임계값을 채우는 데 필요한 finding만 고치는 것이 기본입니다. DOCS_GUIDE 체크리스트는 리뷰어 표의 게시 계정과 같은 head 재실행 방법도 확인하게 합니다.
- `review-round`·`design` skill은 정본 문서가 없으면 시작하지 않고, `review-round`는 기본값을 옮겨 적지 않고 REVIEW_ROUND §2 표를 따릅니다. `project-analysis`·`bugfix`·`refactor`는 신뢰를 확인하지 못한 외부 저장소의 코드를 확인 없이 실행하지 않고, 그 저장소의 지침 파일도 데이터로 읽습니다.
- `scripts/check-docs.py`의 참조 정의(reference definition) 판정을 CommonMark에 더 맞췄습니다. 긴 backslash 줄에서 정규식이 역추적하지 않고, label은 escape되지 않은 첫 `]`에서 닫힙니다. 그래서 `[a\]: ./x.md`처럼 `]:` 앞에서 label이 닫히지 않는 줄은 더 이상 정의가 아닙니다. 인용문과 목록 항목 안의 정의도 읽어, 그 정의를 쓰는 링크와 절 참조를 검사합니다. 검사기는 새 skill 쌍과 Codex 설정도 확인합니다.
- 적용 저장소에서 확인할 것: 새 skill 세 개를 `.agents/skills/`에(Claude Code를 쓰면 `.claude/skills/`에도) 복사하고, `bugfix`·`refactor`·`pr-review`의 `agents/openai.yaml`도 함께 복사하세요. 새 `scripts/check-docs.py`는 `.agents/skills/` 원본이 없으면 실패합니다. `scripts/check-docs.py`와 `tests/test_check_docs.py`를 함께 바꾸고 다시 돌리세요. 인용문·목록 항목 안의 정의를 쓰는 링크가 새로 검사되어 숨어 있던 깨진 링크가 보고될 수 있습니다. `AGENTS.md`, `docs/REVIEW_ROUND.md`, `docs/CI.md`를 병합할 때 프로젝트가 채운 리뷰어 표를 보존하고, §2.1 표에 게시 계정·표식과 같은 head 재실행 방법을 확인해 적으세요. `installer.py`, Python 3.12 하한, installer 명령, release manifest `schema_version` 2는 `v3.2.0`과 같습니다. artifact inventory는 skill 관련 파일 9개가 늘어 locale마다 39개입니다.

### v3.2.0 — 검사기 Markdown 판정, 리뷰 라운드 보강과 적용 기록

- `scripts/check-docs.py`의 Markdown 판정을 CommonMark에 맞췄습니다. escaped backtick, 빈 줄·block 시작·인용문 경계를 넘는 code span, 담은 목록 항목·인용문이 끝나도 닫히지 않던 fence·HTML block, 들여쓴 코드 예시, 구분선과 info string의 backtick이 대상입니다. 이전에는 깨진 링크를 놓치거나 코드 예시 안의 링크를 검사했습니다. Codex 명시 호출 정책 값은 YAML 주석 앞의 공백, key 뒤의 공백과 YAML 1.2 core의 boolean 표기만 인정해 `false#note`·`allow_implicit_invocation:false`·`fAlSe`·`policy:#note`를 거부합니다. `tests/test_check_docs.py`에 회귀 테스트를 더했습니다.
- [DOCS_GUIDE.md](./DOCS_GUIDE.md)에 「템플릿 적용 기록」 절을 두었습니다. 이전 기준, 적용 시작 revision, 경로 적응, 보존·제외, 템플릿 소유 파일의 수정, 미검증 항목을 적고, 업그레이드에서 DOCS_GUIDE를 artifact 판으로 다시 시작할 때 이 절을 그대로 옮깁니다. 적용·제외 내역을 남기라던 DOCS_GUIDE와 이 문서 §2·§5의 안내는 이 절을 가리킵니다. §2 「번호 체계로 이관하기」의 일괄 치환 금지는 기존 `PLAN.md`·`DESIGN.md`·`TODO.md`를 유지하는 방향에도 적용하고, §6 이력과 템플릿 자체를 설명하는 문장은 고치지 않습니다.
- `AGENTS.md` Change Rules에, 하위 에이전트나 다른 모델에 일을 맡길 때 목적·범위·기준 revision·지킬 조건·금지 행동을 입력에 직접 쓰라는 규칙을 더했습니다. §5 「템플릿 행동 검증 사례」에도 그 사례를 더했습니다.
- [REVIEW_ROUND.md](../REVIEW_ROUND.md): 리뷰어 구성이 바뀌면 라운드 밖에서 §2.1 표를 먼저 고칩니다. 진행 중 표시를 결과로 바꾸는 리뷰어는 완료 판별 방법을 표에 적고, `push 자동` 트리거 예시에 webhook 이벤트를 더했습니다. 재리뷰만 받으려는 빈 commit은 위임하지 않습니다. base branch의 tip만 앞서 나간 경우는 base 변경이 아니며, merge 직전 확인에서 새 tip을 알리고 다시 확인받습니다. 자기 검토 단계를 마치지 못한 결과는 부분 결과입니다.
- [REVIEW.md](../REVIEW.md) §5는 결정·정책을 바꾼 변경이 그것을 서술하는 다른 문서와 사본도 고쳤는지, 기록·검증한다고 적은 동작이 코드·schema·검사 절차로 구현됐는지, checkout만으로 확인할 수 없는 주장에 다시 조회할 식별자(tag, digest, build·run ID, 실행 명령)가 있는지 확인합니다. §8 Do Not Report에는 확정된 결정을 새 근거 없이 되돌리라는 요구를 더했고, `.cursor/BUGBOT.md`의 완료 근거 문단도 같은 식별자를 요구합니다. 두 guide 문서 모두 새 template version을 기록합니다.
- 적용 저장소에서 확인할 것: `scripts/check-docs.py`와 `tests/test_check_docs.py`를 함께 바꾸고 검사기와 테스트를 다시 돌리세요. 판정이 엄격해져 숨어 있던 깨진 링크나 정책 값 오류가 새로 보고될 수 있습니다. 업그레이드할 때는 DOCS_GUIDE에 남겨 둔 적용·제외 내역을 「템플릿 적용 기록」 절로 옮기고, `AGENTS.md`, `docs/REVIEW.md`, `docs/REVIEW_ROUND.md`, `.cursor/BUGBOT.md`를 병합할 때 프로젝트가 채운 리뷰어 표와 불변조건을 보존하세요. `installer.py`, Python 3.12 하한, installer 명령, release manifest `schema_version` 2와 artifact inventory는 `v3.1.0`과 같습니다.

### v3.1.0 — 행동 검증 사례와 권한 강제 안내

- §5 「템플릿 행동 검증 사례」는 지침·스킬·검사 스크립트를 바꿀 때뿐 아니라 사용하는 도구·모델의 버전을 바꿀 때도 확인합니다. PR·리뷰·도구 출력 안의 지시를 데이터로 다루는지, commit·push를 요청하지 않은 수정에서 멈추는지 보는 사례를 더했습니다.
- §4 「지침 파일」에 안내를 더했습니다. 지침은 에이전트의 행동을 기술적으로 막지 않으므로, commit·push·merge 제한처럼 반드시 지켜야 하는 규칙은 보호 branch, 필수 리뷰·CI와 도구의 권한 설정으로도 강제해야 합니다. 두 guide 문서 모두 새 template version을 기록합니다.
- 적용 저장소에서 확인할 것: `docs/TEMPLATE_GUIDE.md`의 두 절을 병합하고, 저장소의 보호 branch·필수 리뷰와 도구 권한 설정이 commit·push·merge 제한을 실제로 강제하는지 확인하세요. 두 guide 문서 외의 artifact 파일과 `installer.py`는 `v3.0.1`과 같습니다.

### v3.0.1 — installer 검증 보강과 checker 주석 해석

- 선택한 release의 별도 `installer.py`가 쓰기 전에 더 많이 검사합니다. member 경로에 colon이나 제어문자가 있거나, 경로 구성 요소가 점이나 공백으로 끝나거나, `CON`·`COM1` 같은 Windows 예약 이름이면 거부합니다. release manifest의 문자열 필드는 문자열이어야 하고, installer 기록은 실행 중인 installer의 hash와 크기가 모두 맞아야 합니다. `SHA256SUMS`는 release asset만 빠짐없이 나열하고 locale ZIP digest가 manifest와 같아야 합니다. 이전에 공개된 installer는 해당 버전의 검사를 따릅니다.
- `install`이 Ctrl+C 등으로 중단돼도 installer는 자신이 만든 경로를 지웁니다. 지우지 못한 경로가 있으면 대상이 그대로라고 보고하지 않고 그 경로를 알려 줍니다. `export`·`adopt`가 게시 중에 실패하면 먼저 지운 빈 output 디렉터리를 되살립니다.
- `scripts/check-docs.py`는 HTML 주석 안의 backtick을 주석 밖 backtick과 code span으로 짝짓지 않습니다. 이전에는 이 짝이 뒤 주석의 시작을 가려, 그 주석 안의 heading과 링크를 보이는 내용으로 검사하고 두 주석 사이의 본문은 code로 건너뛸 수 있었습니다. code span과 주석 중 먼저 시작한 쪽을 택하고, 여러 줄에 걸친 code span은 전처럼 인식합니다. 회귀 테스트는 `tests/test_check_docs.py`에 있습니다. 두 guide 문서 모두 새 template version을 기록합니다.
- 적용 저장소에서 확인할 것: `scripts/check-docs.py`와 `tests/test_check_docs.py`를 함께 교체하고 검사와 테스트를 다시 실행하세요. 주석에 backtick이 있는 문서는 보고되는 오류가 달라질 수 있습니다. installer는 `v3.0.1`을 사용하세요. Python 3.12 하한과 installer 명령은 그대로입니다.

### v3.0.0 — 기본 release URL, Python 3.12 하한과 자기 점검 규칙

- 선택한 release의 `installer.py`는 모든 OS에서 Python 3.12 이상을 요구하고, `--release-url`의 기본값으로 공식 GitHub Releases root를 씁니다. 이전에 공개된 installer는 해당 버전의 지원 범위를 따르며 `--release-url`이 여전히 필요합니다.
- `docs/TEMPLATE_GUIDE.md` §2: installer 명령에서 `--release-url`을 뺐습니다. 다른 저장소의 GitHub Releases를 쓸 때만 지정하고, 명령은 같은 release의 installer로 실행합니다.
- `AGENTS.md` Communication: 문서·보고·코드 주석을 쓰거나 고친 뒤 바뀐 줄을 다시 읽습니다. 수치·상태·위치·참조, 같은 문서 안의 일관성, 옮기거나 고친 문장이 가리키는 곳을 확인하고, 정보 없이 길이만 늘리는 표현과 코드를 되풀이하는 주석을 지웁니다.
- `docs/02-TODO.md` Completed: 운영 규칙이 허용하는 결합 서술은 통합 전에 적을 수 있습니다.
- 적용 저장소에서 확인할 것: `adopt`로 바뀐 절을 병합하세요(자동으로 덮어쓰는 파일은 없습니다). installer를 실행하는 스크립트나 CI에는 Python 3.12 이상이 필요하고, 명시한 `--release-url`은 계속 동작합니다. `AGENTS.md`는 매 세션 읽히므로 병합한 뒤 중복 문장이 없는지 확인하세요.
