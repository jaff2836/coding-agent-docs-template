# Template Guide

이 문서는 문서 중심 프로젝트 템플릿의 최초 적용 안내입니다. locale artifact의 루트 [README.md](../../README.md)는 적용 프로젝트의 소개·설치·실행 양식이며, 템플릿 source 저장소의 소개문은 artifact에 포함되지 않습니다.

초기화 스크립트, GitHub Actions용 리뷰 프롬프트 및 자동 리뷰 실행 구성, 특정 CI 제품의 pipeline 파일은 포함하지 않습니다. 파일을 복사하고 프로젝트 값을 직접 채우는 방식입니다. 품질 게이트의 순서와 연결 확인은 [CI.md](../CI.md)를 따릅니다.

## Metadata

- **Status:** Active
- **Template version:** 8.0.0
- **Review cadence:** 템플릿 구조 또는 도구 연결 방식 변경 시

이 문서는 템플릿이 소유하는 `docs/template/`에 있습니다. `Template version`은 이 폴더 내용의 판이며 프로젝트가 고치지 않습니다. 적용한 원본의 위치·commit과 release 여부는 프로젝트 소유 문서 [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md)에 적습니다. 기록 규칙은 §5, 판별 변경 내용은 §6에 있습니다.

## 1. 포함된 구조

```text
.
├── README.md                  # 선택한 locale의 적용 프로젝트 README 양식
├── AGENTS.md                  # AI 개발 도구의 공통 프로젝트 지침
├── CLAUDE.md                  # @AGENTS.md 참조
├── LICENSE                    # 템플릿 자체의 MIT 라이선스. 프로젝트 라이선스로 교체하거나 삭제
├── .gitattributes             # 템플릿이 배포한 파일만 LF로 checkout
├── .gitignore
├── scripts/
│   └── check-docs.py          # 의존성 없는 문서 검사: 링크·스킬 정책·import·버전
├── tests/
│   └── test_check_docs.py     # 문서 검사의 실패 경로 회귀 테스트
├── .agents/
│   └── skills/
│       ├── bugfix/
│       │   ├── SKILL.md       # 버그·품질 분석 보고: Codex, Grok Build Agents Window, OMP
│       │   ├── references/       # SKILL.md가 읽는 상세 절차
│       │   └── agents/openai.yaml  # Codex의 명시 호출 전용 설정
│       ├── design-docs/
│       │   ├── SKILL.md       # 설계 절차 진입점: Codex, Grok Build Agents Window, OMP
│       │   └── references/       # SKILL.md가 읽는 상세 절차
│       ├── pr-review/
│       │   ├── SKILL.md       # PR 리뷰 게시: Codex, Grok Build Agents Window, OMP
│       │   ├── references/       # SKILL.md가 읽는 상세 절차
│       │   └── agents/openai.yaml  # Codex의 명시 호출 전용 설정
│       ├── project-analysis/
│       │   ├── SKILL.md       # 전체 프로젝트 분석 절차: Codex, Grok Build Agents Window, OMP
│       │   └── references/       # SKILL.md가 읽는 상세 절차
│       ├── refactor/
│       │   ├── SKILL.md       # 리팩터링 제안서 초안: Codex, Grok Build Agents Window, OMP
│       │   ├── references/       # SKILL.md가 읽는 상세 절차
│       │   └── agents/openai.yaml  # Codex의 명시 호출 전용 설정
│       └── review-round/
│           ├── SKILL.md       # 리뷰 라운드 진입점: Codex, Grok Build Agents Window, OMP
│           ├── references/       # SKILL.md가 읽는 상세 절차
│           └── agents/openai.yaml  # Codex의 명시 호출 전용 설정
├── .claude/
│   └── skills/
│       ├── bugfix/
│       │   ├── SKILL.md       # 버그·품질 분석 보고: Claude Code
│       │   └── references/       # SKILL.md가 읽는 상세 절차
│       ├── design-docs/
│       │   ├── SKILL.md       # 설계 절차 진입점: Claude Code
│       │   └── references/       # SKILL.md가 읽는 상세 절차
│       ├── pr-review/
│       │   ├── SKILL.md       # PR 리뷰 게시: Claude Code
│       │   └── references/       # SKILL.md가 읽는 상세 절차
│       ├── project-analysis/
│       │   ├── SKILL.md       # 전체 프로젝트 분석 절차: Claude Code
│       │   └── references/       # SKILL.md가 읽는 상세 절차
│       ├── refactor/
│       │   ├── SKILL.md       # 리팩터링 제안서 초안: Claude Code
│       │   └── references/       # SKILL.md가 읽는 상세 절차
│       └── review-round/
│           ├── SKILL.md       # 리뷰 라운드 진입점: Claude Code
│           └── references/       # SKILL.md가 읽는 상세 절차
└── docs/
    ├── 00-PROJECT.md          # 제품 기준·기본 설계·결정·설계 인덱스
    ├── 02-TODO.md             # 전역 변경 목록·우선순위·의존성·통합 결과
    ├── REVIEW.md              # 공통 PR 리뷰 정책
    ├── REVIEW_ROUND.md        # 리뷰 라운드 절차와 권한 위임 범위
    ├── CI.md                  # 러너 불문의 품질 게이트 워크플로·연결 체크리스트
    ├── TEMPLATE_RECORD.md     # 적용한 템플릿 원본·revision·release 구분과 적용 내역
    └── template/              # 템플릿 소유. 업그레이드 때 artifact 판으로 바꿈
        ├── DESIGN_DOCS_GUIDE.md # 공통 설계 절차
        ├── DOCS_GUIDE.md      # 문서 인덱스·운영 규칙·적용 완료 체크리스트
        ├── LONG-TERM-DESIGN.md # 장기 설계(확장·구조 전환) 복사용 양식. docs/designs/<이름>.md로 복사
        ├── TEMPLATE_GUIDE.md  # 이 문서: 최초 적용 방법
        ├── CHANGELOG_GUIDE.md # 선택형 프로젝트 릴리스 노트의 경계
        ├── changes/           # 복사용 양식. 실제 작업은 docs/changes/<변경-ID>/
        │   ├── 01-CHANGE.md   # 합본형: Intent·Spec을 한 파일에
        │   ├── 01-INTENT.md   # 요청·문제·기대 결과
        │   ├── 02-SPEC.md     # 요구사항·시나리오·설계
        │   └── 03-PLAN.md     # 선택형 상세 작업·검증 기록
        └── tools/             # 선택 도구 파일의 복사용 양식. 도구를 쓸 때 도구 경로로 복사
            ├── BUGBOT.md      # Bugbot(Grok Build PR 리뷰): .cursor/BUGBOT.md로 복사. 리뷰 판정 기준 복제본
            └── WATCHDOG.md    # OMP advisor: .omp/WATCHDOG.md로 복사. REVIEW.md를 import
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
| `missing` | 대상에 없음 | `artifact/`의 파일을 추가하고 프로젝트 값을 채웁니다. `docs/template/`의 복사용 양식(변경 양식, 장기 설계 양식, 도구 파일 양식)은 그대로 추가하고, 값은 양식을 복사한 문서에서 채웁니다. |
| `identical` | 이미 artifact와 같음 | 조치하지 않습니다. |
| `merge` | 대상 파일이 다름 | policy가 `merge`(프로젝트 소유)면 기존 내용을 보존하고 템플릿 절을 병합합니다. `copy`(템플릿 소유)면 artifact 판에서 시작해 의도한 프로젝트 수정만 다시 적용합니다. |
| `decision` | 채택 여부를 프로젝트가 결정 | `LICENSE`는 §3의 라이선스 규칙에 따라 추가·유지·삭제를 정합니다. |
| `blocked` | symlink, Windows directory junction, 일반 파일이 아닌 항목, 대소문자만 다른 이름 등 | 사람이 대상 경로를 먼저 정리한 뒤 `adopt`를 다시 실행합니다. |

`adoption-plan.json`은 `stability: experimental` 형식이며 minor release에서 필드가 바뀔 수 있습니다. 적용을 취소하려면 output 디렉터리를 삭제합니다.

`adopt`는 CRLF와 LF의 차이를 같은 내용으로 봅니다. 그래서 `core.autocrlf=true`(Git for Windows 설치 기본값)로 checkout한 저장소에서도 줄 끝 때문에 다르게 분류하지 않습니다. report의 `*_sha256`은 실제 파일의 hash라, 줄 끝만 다른 `identical` 항목은 hash가 서로 다르고 `reason`에 그 사실이 적힙니다. 홀로 있는 CR, BOM, 마지막 줄바꿈의 유무는 차이로 봅니다.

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

`install`과 `adopt`는 `--skills`로 프로젝트에 둘 skill 파일을 고릅니다. 기본값 `all`은 `.agents/skills/`와 `.claude/skills/`에 모두 두고, `agents`는 `.claude/skills/`를, `none`은 두 경로를 모두 뺍니다. 같은 skill을 도구(앱, plugin, 개인 skill 폴더)에 등록해 쓸 때 고르며, 도구별 차이는 §4의 스킬 항목에 있습니다. 등록할 skill은 같은 release의 `export` 출력이나 `adopt`의 `artifact/`에서 `agents/openai.yaml`까지 skill 폴더를 통째로 가져갑니다. 이 두 출력에는 언제나 전체 skill이 들어 있습니다. `adopt`에서 `agents`나 `none`을 고르면 `adoption-plan.json`에 `skills`와 `excluded`가 생기고, 뺀 경로는 `paths`, `summary`, `upgrade_summary`에서 빠집니다. `excluded`의 `reason`은 대상에 그 파일이 이미 있는지에 따라 다르며, 설치기는 대상의 skill 파일을 지우지 않습니다. 고른 값은 [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md)의 「보존·제외」에 적고 업그레이드에서 같은 값을 다시 줍니다. 값을 빠뜨리면 뺐던 skill이 `missing`으로 나타납니다.

아래 13단계를 한 번에 끝낼 필요는 없습니다. agent가 이 저장소에서 일하려면 1~5단계, 8단계의 선택 파일 결정, §3의 `LICENSE` 결정, 10단계의 도구 로딩 확인과 `scripts/check-docs.py` 통과면 됩니다. 6·7단계(리뷰 불변조건·리뷰 라운드), 11단계(외부 방법론 도구), 13단계(CI)와 Checklist의 해당 항목은 그 기능을 처음 쓸 때 해도 됩니다. 6단계를 미루면 [REVIEW.md](../REVIEW.md)와, 복사해 둔 `.cursor/BUGBOT.md`가 있으면 그 파일에서도 불변조건 예시와 marker, placeholder 두 줄을 함께 지웁니다. 한쪽만 지우면 `scripts/check-docs.py`가 불변조건 목록 차이로 실패합니다. 미룬 단계는 [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md)의 「템플릿 적용 기록」에 적습니다.

1. `install`한 새 프로젝트 또는 `adopt` report에 따라 병합한 저장소에서 §5에 따라 원본 위치·commit과 release 구분을 [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md)에 기록합니다. 숨김 항목인 `.agents/`, `.claude/`, `.gitattributes`와 `.gitignore`, `docs/template/changes/`의 네 양식과 `docs/template/tools/`의 두 양식도 artifact inventory에 포함되었는지 확인하세요. source 저장소 root를 직접 복사하지 마세요.
2. 루트 [README.md](../../README.md)는 이미 선택한 locale의 적용 프로젝트 양식입니다. 프로젝트 이름, 설명, 요구사항, 설치·실행·검증 방법, 보안 안내 및 라이선스를 작성합니다.
   프로젝트에 root `CHANGELOG.md`가 필요한지는 별도로 결정합니다. 기존 형식을 보존하고 [CHANGELOG_GUIDE.md](./CHANGELOG_GUIDE.md)를 따르며, 템플릿은 그 파일을 만들거나 덮어쓰지 않습니다.
3. [AGENTS.md](../../AGENTS.md)의 프로젝트 정보와 명령을 실제 저장소에 맞게 작성합니다. README의 실행 방법과 서로 일치하도록 확인하세요.
4. 아래 placeholder와 예시 항목을 교체합니다. [REVIEW.md](../REVIEW.md)의 예시 불변조건을 삭제하거나 실제 규칙으로 바꿀 때는 바로 위 `template-example:project-invariant` marker도 함께 삭제합니다.
5. [00-PROJECT.md](../00-PROJECT.md)에 현재 제품 기준과 승인된 목표를 구분하고 기존 설계의 정본을 연결합니다. [02-TODO.md](../02-TODO.md)에 통합 대상과 첫 마일스톤의 변경 단위 항목을 작성합니다. 변경별 PLAN이 있으면 상세 작업·검증 상태는 PLAN에만 둡니다. 여러 변경이 계약과 단계별 완료 조건을 공유하는 장기 설계가 있으면, 같은 역할의 기존 문서(채워 쓰던 `docs/10-EXTENSION.md` 포함)는 그대로 PROJECT의 설계 문서 인덱스에 연결합니다. 그런 문서가 없을 때만 [LONG-TERM-DESIGN.md](./LONG-TERM-DESIGN.md)를 `docs/designs/<이름>.md`로 복사해 채우고 인덱스에 연결합니다. 장기 설계가 없으면 인덱스의 장기 설계 행을 지웁니다.
6. [REVIEW.md](../REVIEW.md)에 프로젝트 고유 불변조건과 실제 승인된 예외만 기록합니다.
7. [REVIEW_ROUND.md](../REVIEW_ROUND.md)의 기본 라운드 수와 통과 임계값을 확인하고, §2.1에 이 저장소에서 도는 리뷰어를 전부 기록합니다. 임계값은 사용자가 변경할 수 있으며 실제 라운드에서는 확정한 값을 적용합니다. 통과 후 인계와 다음 작업의 문서 반영은 §6·§7·§9를 따릅니다. 아래 「리뷰어 조사 힌트」를 참고하되 실제 동작은 직접 확인하세요.
8. Bugbot(Grok Build의 PR 리뷰)을 쓴다면 [tools/BUGBOT.md](./tools/BUGBOT.md)를 `.cursor/BUGBOT.md`로 복사하고, 불변조건·확정 결정 절을 [REVIEW.md](../REVIEW.md), [00-PROJECT.md](../00-PROJECT.md)와 같은 내용으로 채웁니다. OMP advisor를 쓴다면 [tools/WATCHDOG.md](./tools/WATCHDOG.md)를 `.omp/WATCHDOG.md`로 복사하고 import가 동작하는지 확인합니다. 쓰지 않는 도구의 양식은 복사하지 않습니다.
9. [DESIGN_DOCS_GUIDE.md](./DESIGN_DOCS_GUIDE.md)는 템플릿 소유의 공통 절차이므로 고치지 않고, 제품 설계 내용은 PROJECT와 변경 문서에 적습니다. §1·§2에 따라 필요한 산출물만 만들고 `docs/template/changes/`의 양식을 실제 작업으로 취급하지 않습니다. 승인된 단계 구현에 INTENT·SPEC을 재작성하지 않습니다.
10. 사용하는 개발 도구에서 공통 지침과 관련 문서를 의도대로 읽는지 확인합니다.
11. 외부 방법론·행동 규칙 도구를 함께 쓴다면 아래 §4 「외부 방법론·행동 규칙 도구」의 공존 규칙을 먼저 적용합니다.
12. [문서 운영 안내](./DOCS_GUIDE.md)의 Template Adoption Checklist로 적용 완료 여부를 확인합니다.
13. CI를 쓰는 저장소는 [CI.md](../CI.md)의 워크플로와 체크리스트로 기존 러너에 품질 게이트를 연결합니다. GitHub Actions·Buildkite 등 특정 제품의 pipeline 파일은 이 템플릿이 포함하지 않습니다. 사용자가 러너를 지정하기 전에는 YAML을 새로 만들지 마세요. CI가 없으면 같은 게이트를 로컬에서 실행하고 미사용 이유를 기록합니다.

기존 프로젝트에는 `install`을 바로 실행하지 말고 위의 `adopt` report와 `artifact/`를 기존 지침·문서·ignore 규칙과 비교하여 수동 병합하세요. installer는 기존 경로가 artifact와 겹치지 않더라도 대상이 비어 있지 않으면 전체 설치를 중단하며 `--force`, 자동 update, 자동 locale 전환을 제공하지 않습니다. 기존 코드, 프로젝트가 채운 값, 사용자 변경을 보존하고 적용·제외한 파일을 [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md)의 「템플릿 적용 기록」에 남깁니다. 문제가 생기면 작업 전 branch 또는 backup으로 되돌립니다.

공식 locale은 `en`과 `ko`입니다. 다른 언어가 필요하면 영어 artifact를 출발점으로 사용하고 [AGENTS.md](../../AGENTS.md)의 Communication 정책과 프로젝트 소유 문서를 원하는 언어로 수정할 수 있습니다. 이 수동 변경을 공식 locale 지원이나 locale parity 검증으로 표시하지 마세요.

기존 `REVIEW.md`와 병합해 절 번호가 바뀌거나 [00-PROJECT.md](../00-PROJECT.md)의 조건부 절을 삭제하면, 절 번호로 참조하는 [REVIEW_ROUND.md](../REVIEW_ROUND.md), [DESIGN_DOCS_GUIDE.md](./DESIGN_DOCS_GUIDE.md), 복사해 둔 `.cursor/BUGBOT.md`, `.omp/WATCHDOG.md`의 참조도 실제 헤딩에 맞게 고치세요. 그래서 `docs/template/`의 문서를 고쳤다면 [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md)의 「템플릿 소유 파일의 수정」에 남겨 다음 업그레이드에서 다시 적용합니다. 도입 전부터 큰 설계 문서가 있는 저장소는 [DESIGN_DOCS_GUIDE.md](./DESIGN_DOCS_GUIDE.md) §6을 먼저 읽으세요. 기존 문서는 기본적으로 유지하고 사용자가 통합을 요청한 경우에만 근거와 참조를 보존해 병합합니다.

### 줄 끝과 `.gitattributes`

artifact의 `.gitattributes`는 템플릿이 배포한 파일을 하나씩 `text eol=lf`로 지정합니다. 이 파일들은 `core.autocrlf` 설정과 상관없이 LF로 checkout되고, 프로젝트의 다른 파일은 그대로입니다. 프로젝트가 원래 갖고 있던 `README.md`·`LICENSE`·`.gitignore`는 목록에 없습니다. 목록에는 `--skills`로 뺀 skill의 줄도 들어 있습니다. 그 경로에 프로젝트 자체 파일이 있으면 규칙이 그 파일에도 적용되므로, 뺀 skill의 줄은 옮기지 않거나 지웁니다.

기존 저장소에 적용할 때는 다음을 확인합니다.

- 프로젝트에 `.gitattributes`가 이미 있으면 템플릿 줄을 **파일 끝에** 붙입니다. 뒤에 있는 규칙이 이기므로, `* text eol=crlf` 같은 규칙보다 앞에 두면 적용되지 않습니다.
- `docs/.gitattributes`처럼 하위 폴더에 있는 `.gitattributes`는 루트 파일보다 우선합니다. 병합한 뒤 `git check-attr text eol -- <파일>`로 실제 적용값을 확인하고, `text: set`과 `eol: lf`가 함께 나오지 않으면 하위 파일의 규칙을 고칩니다. `text: unset`(하위 파일의 `-text`나 `binary`)이면 `eol: lf`가 보여도 변환하지 않습니다. 하위 파일에서 원인을 찾지 못하면 `git rev-parse --git-path info/attributes`가 가리키는 파일을 확인합니다. 이 clone에만 적용되는 이 파일은 모든 `.gitattributes`보다 우선하며, 의도해서 둔 규칙이면 그대로 둡니다.
- 이미 CRLF인 작업 파일은 `.gitattributes`를 더해도, `git checkout -- <파일>`을 실행해도 바뀌지 않습니다. `adopt` 분류에는 영향이 없으므로 그대로 둬도 됩니다. LF로 바꾸려면 먼저 commit하고, 바꿀 파일을 지우지 말고 저장소 밖으로 옮긴 뒤 `git checkout -- <파일>`을 실행합니다. `git diff --no-ext-diff --no-textconv --no-index --ignore-cr-at-eol -- <옮긴 파일> <파일>`이 종료 코드 0으로 끝날 때만 옮긴 파일을 지웁니다(bash는 `echo $?`, PowerShell은 `$LASTEXITCODE`로 확인합니다). 파일이 되살아나지 않았거나 종료 코드가 0이 아니면, 내용이 다르거나 비교하지 못한 것이므로 옮긴 파일을 제자리에 되돌립니다. Git이 추적하지 않는 파일(ignore 등)이나, `assume-unchanged`·`skip-worktree`로 표시해 `git status`에 변경이 보이지 않는 파일에서 이런 일이 생길 수 있습니다. CRLF나 혼합 줄 끝으로 commit한 파일은 아래 항목을 먼저 합니다.
- 저장소에 CRLF나 혼합 줄 끝으로 commit한 파일(`git ls-files --eol`의 `i/crlf`, `i/mixed`)은 규칙을 더하면 수정된 것으로 나타납니다. `git add --renormalize <파일>`로 줄 끝만 바꾸는 commit을 따로 만듭니다. 그 파일에 commit하지 않은 변경이 있으면 함께 stage되므로 먼저 commit합니다. `git add --renormalize`는 그 경로의 clean filter(LFS 등)도 다시 적용하므로, `git diff --cached --no-ext-diff --no-textconv --ignore-cr-at-eol --exit-code`가 종료 코드 0일 때만 commit합니다. 0이 아니면 줄 끝 외의 변경이 stage됐거나 확인하지 못한 것이므로, diff에 나온 파일을 `git reset -- <파일>`로 stage에서 뺍니다. `git add --renormalize`는 index만 바꾸므로 작업 파일도 LF로 바꾸려면 commit한 뒤 위 항목처럼 파일을 옮기고 checkout해 비교합니다.

### 번호 체계로 이관하기

| 이전 파일 | 새 기본 파일 | 이관 범위 |
|---|---|---|
| `docs/PLAN.md` | `docs/00-PROJECT.md` | 제품 맥락·현재 구조·기본 설계·결정과 정본 링크 |
| `docs/DESIGN.md` | `docs/template/DESIGN_DOCS_GUIDE.md` | 공통 절차. 실제 설계 산출물과 구분 |
| `docs/TODO.md` | `docs/02-TODO.md` | 전역 변경 목록. 상세 PLAN이 있으면 링크로 전환 |
| 기존 제품·장기 설계 | 기본적으로 기존 경로 유지 | PROJECT 인덱스에서 연결. 합의 없이 재작성·이동하지 않음 |
| 기존 변경 설계 | 기존 승인 기록 보존 | 새 변경부터 Intent·Spec·선택적 Plan 형식 사용 |

- 번호와 대문자·하이픈은 정렬과 역할 식별을 돕습니다. 번호만으로 설계 우선순위나 승인을 정하지 않고 기존 결정 ID를 재번호하지 않습니다.
- 이전 파일명과 새 파일명은 어느 방향으로도 일괄 치환하지 않습니다. 번호 체계로 옮길 때도, 기존 `PLAN.md`·`DESIGN.md`·`TODO.md`를 유지하고 템플릿의 번호형 경로를 그 파일로 바꿀 때도 같습니다. 변경별 `03-PLAN.md`, 도구 생성 파일, 과거 이력의 `PLAN.md`는 역할이 다릅니다. 링크·import·스킬·검사 코드·고정 정책 경로를 조사해 실제 대상만 바꾸고, §6 변경 이력과 템플릿 자체를 설명하는 문장(위 표, 장기 설계 양식의 복사 같은 조건부 안내)은 고치지 않습니다. 기존 이름을 유지했다면 고친 템플릿 소유 파일을 [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md)의 「템플릿 적용 기록」에 남깁니다.
- `AGENTS.md`, `CLAUDE.md`, `SKILL.md`, `docs/REVIEW.md` 등 진입점·계약 경로는 그대로 둡니다. 이름을 바꾸려면 소비자 호환성과 도구 설정을 별도 검토합니다.
- 기존 제품 설계를 통합한다면 실행 상태는 TODO/PLAN, 완료 이력은 기존 CHANGELOG로 정리합니다. 계약·결정 이유·승인 근거는 보존합니다. 장기 설계에는 상위 문서의 유지·확장·대체 범위를 명시합니다.
- 과거 변경 파일의 본문 동결 규칙은 그 기록에 유지합니다. 새 형식은 DESIGN_DOCS_GUIDE.md §4의 승인 버전 보존과 갱신 규칙을 적용합니다. 미커밋 상태에서도 기존 승인 내용을 보존합니다.
- PR 수만으로 규모를 정하지 않습니다. 로컬 Git은 검토 가능한 변경 단위로 나누고, 전역 TODO에 통합 대상 또는 로컬 완료 대상을 적습니다. 원격 서비스나 자동 commit은 필수가 아닙니다.
- 실제 작업이 양식 폴더를 정본으로 가리키지 않는지 확인합니다. 작은 작업·상위 설계 구현에는 필요한 양식만 사용합니다.

### 리뷰어 조사 힌트

[REVIEW_ROUND.md](../REVIEW_ROUND.md) §2.1 표는 저장소마다 다르므로 템플릿이 채워 주지 않습니다. 그 절이 설명하는 칸(게시 위치, head 식별 방법, 도착 주기, 문제가 없을 때, 재리뷰 요청 방법)을 리뷰어마다 직접 확인해 적으세요.

- GitHub의 공개 리뷰어인 Codex와 Copilot은 기본 구성에서 push마다 돌지 않습니다. 이들만 등록된 저장소는 `rereview = request`가 아니면 2라운드부터 상시 리뷰어의 결과를 받을 수 없습니다.
- 재리뷰를 요청하는 댓글은 등록한 문구만 씁니다. 예를 들어 Codex는 `@codex` 뒤에 다른 문장이 이어지면 리뷰 대신 branch에 push할 수 있는 클라우드 태스크를 시작합니다(2026-09 관찰).
- Codex·Copilot·자체 호스팅 봇에서 관찰한 동작과 Copilot 재요청 명령은 템플릿 저장소의 [리뷰어 관찰 기록](https://github.com/jaff2836/coding-agent-docs-template/blob/main/REVIEWER_NOTES.ko.md)에 있습니다. 제품 동작은 바뀌므로 그 기록은 release와 따로 고치며, 적힌 내용도 사용 중인 버전에서 직접 확인하세요.

## 3. 교체할 값

교체 대상은 `{{...}}` 형식만이 아닙니다. 안내 문구형 placeholder도 함께 남아 있으므로 [DOCS_GUIDE.md](./DOCS_GUIDE.md)의 「placeholder 검색」에 있는 선언과 명령으로 한 번에 찾으세요. 그 절은 이 문서를 지운 저장소에도 남습니다. 결과가 0건이어도 이 패턴에 없는 README 안내 문구, 담당자·마일스톤·태스크 예시, 명령의 실행 가능성과 완료 주장의 근거까지 검증된 것은 아닙니다. [DOCS_GUIDE.md](./DOCS_GUIDE.md)의 Template Adoption Checklist와 함께 확인합니다.

적용을 마쳤거나 문서를 옮긴 뒤에는 `scripts/check-docs.py`를 실행하세요. 상대 링크, `.agents`/`.claude` 스킬 사본과 Codex 명시 호출 정책값, `CLAUDE.md`와, 있으면 `.omp/WATCHDOG.md`의 `@` import, [REVIEW.md](../REVIEW.md) §6과, 있으면 `.cursor/BUGBOT.md`의 불변조건 목록(글머리표와 번호 목록), 문서를 지목한 절 번호 참조, 안내 문서의 `Template version`을 한 번에 확인하고, 실패하면 종료 코드가 0이 아닙니다. 번들 skill의 `SKILL.md`와 reference 파일이 두 경로 어디에도 없으면(`--skills none`) skill 사본 검사와 그 skill 폴더로 가는 링크 검사를 건너뛰고 note로 알립니다. 이때 `SKILL.md`에 `template-skill-contract` 주석이 없는 skill은 이름이 같아도 프로젝트 자체 skill로 보고, 그 skill의 사본과 Codex 설정은 검사하지 않되 그 폴더로 가는 깨진 링크와 그 skill 안에 쓴 깨진 링크는 보고합니다. `docs/template/` 문서가 배포 파일을 가리키는 링크만 생략으로 봅니다. `.claude` 사본만 없으면(`--skills agents`) note로 알리고 통과하며, `.agents` 원본이 없거나 설치된 `.claude` skill의 reference가 없으면 실패합니다. 표준 라이브러리만 사용합니다.

```bash
python scripts/check-docs.py
```

템플릿 원본의 검사 스크립트를 바꿀 때는 실패 경로 회귀 테스트도 실행합니다.

```bash
python -m unittest discover -s tests -p 'test_check_docs.py' -v
```

`python`이 없으면 `python3`을 사용하세요. 파일 이동은 내용이 바뀌지 않아도 링크를 깨뜨립니다. 이 문서를 §5에 따라 삭제한 저장소에서도 검사는 그대로 동작하며, 판 기록은 [DOCS_GUIDE.md](./DOCS_GUIDE.md)에서만 확인합니다. 절 번호 검사는 문서를 지목한 참조(`REVIEW.md §6`, `PROJECT §8` 등)만 대상으로 하며, 대상이 모호한 같은 파일 안의 `§4` 같은 참조와 §6 릴리스 이력의 옛 절 번호는 제외합니다. 생성물 디렉터리(`dist`, `build`, `target`, `vendor` 등)는 검사에서 건너뜁니다. Markdown을 찾을 때는 `.git`이 있는 하위 디렉터리(submodule, 다른 worktree)와, 저장소 안을 가리키는 디렉터리 symlink도 건너뜁니다. 다만 `docs/`·`.agents/`·`.claude/` 폴더 자체는 `.git`이 있어도 검사하고, 이 세 폴더와 그 안의 symlink 및 저장소 밖을 가리키는 symlink는 실패합니다. 그 밖에 빼야 할 폴더나 Markdown 파일은 `--exclude ios/Pods`처럼 저장소 루트 기준 경로로 지정하며 여러 번 쓸 수 있습니다. 지정한 경로는 위에서 실패한다고 한 symlink여도 이 검색에서 실패로 보지 않습니다. 건너뛴 symlink·중첩 checkout·`--exclude` 경로는 note로 알립니다. 이 검사는 원본 템플릿의 placeholder 잔존을 실패로 보지 않습니다. placeholder 검색은 [DOCS_GUIDE.md](./DOCS_GUIDE.md)의 「placeholder 검색」 명령을 사용하세요.

검사는 CommonMark 전체를 구현하지 않고 다음 범위만 해석합니다. 절 번호는 ATX heading(`## 2. 제목`)에서만 읽습니다. 절 참조는 문서 이름이나 그 문서로 가는 링크 바로 뒤의 `§N`(하위 절은 `§N.M`)입니다. 여러 절은 `·`, 쉼표, `and`, `to`나 범위 대시로 이을 수 있고(`§2·§4`, `§2, §4`, `§2 and §4`, `§1–§4`) 모든 항목에 `§`를 반복합니다. 범위 대시는 `–`(en dash)와 `-`(하이픈)만 인식하고, `—`(em dash)나 `−`(minus)로 이은 뒤의 절은 검사하지 않습니다. `and`·`to`는 앞뒤에 공백 한 칸, 쉼표는 뒤에만 한 칸(앞에는 없음), `·`과 범위 대시는 앞뒤에 한 칸까지 둘 수 있습니다. 범위는 양 끝만 확인합니다. inline link는 링크 텍스트가 한 줄 안에 있어야 하며, destination과 title 앞에는 줄바꿈을 한 번까지 허용합니다. reference definition은 한 줄에 label·destination·선택적 title만 둡니다. `[^1]:` 같은 GFM 각주는 reference definition으로 읽지 않습니다. GFM 표에서 inline code span은 한 cell을 넘지 않습니다. fenced·indented code block, inline code span, HTML comment, 그리고 `<pre>`·`<script>`·`<style>`·`<textarea>`나 블록 수준 HTML 태그로 시작하는 HTML block 안의 텍스트는 링크나 절 참조로 보지 않습니다. 줄 시작의 주석은 `-->`가 있는 줄까지가 HTML block이라 그 줄에서 `-->` 뒤의 글도 읽지 않습니다. `-->` 없이 인용문이나 목록 항목이 끝나면 그 주석도 거기서 끝나 그 뒤는 검사하며(인용문과 목록 밖의 닫히지 않은 주석은 문서 끝까지 이어집니다), 문단 중간의 `<!--`는 문단이 끝나기 전에 `-->`로 닫힐 때만 주석으로 봅니다. 문단 글 바로 다음 줄의 reference definition은 정의가 아니라 글로 읽으므로 앞에 빈 줄을 두고, 줄 시작의 fence·heading·HTML block·주석은 문단을 끝내므로 inline code span이 그 줄을 건너지 않습니다. `===`·`---` setext 밑줄도 문단을 끝내 code span이 건너지 않습니다. scheme이 있는 URL과 `/`로 시작하는 경로는 파일 링크로 검사하지 않습니다. Setext heading, 여러 줄에 걸친 링크 텍스트나 reference definition, 그 밖의 HTML block 형식은 해석하지 않으므로 검사할 문서에서는 위 형식을 사용하세요.

| Placeholder | 작성할 내용 |
|---|---|
| `{{PROJECT_NAME}}` | 프로젝트 이름 |
| `{{PROJECT_DESCRIPTION}}` | 해결하는 문제와 핵심 기능 |
| `{{CHANGE_ID}}`, `{{CHANGE_TITLE}}` | 실제 변경 폴더의 고유 ID와 변경 제목. `docs/template/changes/`에서는 복사용으로 유지 |
| `{{DESIGN_TITLE}}` | 장기 설계 문서의 제목. `docs/template/LONG-TERM-DESIGN.md`에서는 복사용으로 유지 |
| `{{RUN_COMMAND}}` | 개발 또는 실행 명령 |
| `{{BUILD_COMMAND}}` | 빌드 명령 |
| `{{TEST_COMMAND}}` | 테스트 명령 |
| `{{LINT_COMMAND}}` | 린트 명령 |
| `{{TYPECHECK_COMMAND}}` | 타입 검사 명령 |
| `{{PROJECT_INVARIANT_1}}`, `{{PROJECT_INVARIANT_2}}` | 반드시 지켜야 할 프로젝트 고유 규칙. [REVIEW.md](../REVIEW.md) §6에, Bugbot을 쓰면 `.cursor/BUGBOT.md`에도 같은 내용으로. `docs/template/tools/BUGBOT.md`에서는 복사용으로 유지 |

- 사용하지 않는 명령은 `N/A`로 표시하고 [AGENTS.md](../../AGENTS.md)에 이유를 남깁니다. 존재하지 않는 명령을 실행 가능한 예시처럼 남기지 마세요.
- `프로젝트에 맞게 작성`, `YYYY-MM-DD`, 담당자·마일스톤·태스크 예시도 실제 정보로 바꿉니다.
- 전역 TODO와 변경별 양식의 예시는 실제 완료 이력이 아닙니다. 전역 완료에는 통합 대상과 필요한 검증을, PLAN에는 해당 브랜치의 구현·검증 근거를 구분해 기록하세요.
- [00-PROJECT.md](../00-PROJECT.md)의 미정 사항은 미정으로 유지하고, 제안을 이미 합의된 결정으로 바꾸지 마세요. 예시 결정 행(`D-001`)도 삭제하거나 실제 결정으로 교체하세요. 필수 절은 §1~§5·§8·§11이며 나머지는 해당 사항이 없으면 삭제할 수 있습니다. 들어오는 절 참조를 함께 정리하세요. 빈 절을 placeholder 채로 남기지 마세요.
- [REVIEW.md](../REVIEW.md)의 예시 불변조건과 바로 위 `template-example:project-invariant` marker를 함께 삭제하고, 주석 처리된 예외는 프로젝트 정책으로 자동 채택하지 않습니다.
- `Last reviewed`는 실제 내용을 검토한 날짜를 **UTC 기준**으로 작성합니다. 템플릿을 복사한 것만으로 검증 완료를 표시하지 마세요. 로컬 시간대로 적으면 GitHub이 표시하는 PR 시각보다 미래 날짜가 되어 리뷰어가 지적합니다.
- 아직 정하지 않은 라이선스, 보안 신고 채널 및 운영 정보를 임의로 만들어 넣지 마세요. 템플릿에 포함된 `LICENSE`는 템플릿 자체의 MIT 라이선스입니다. 프로젝트 라이선스가 정해지면 교체하고, 정해지지 않았다면 삭제하고 README License 절에 미정으로 남기세요. 그대로 두면 `scripts/check-docs.py`가 경고하고, 저장소 루트나 `docs/` 바로 아래에 다른 라이선스 파일(`LICENSE.md`, `COPYING` 등)이 함께 있으면 실패합니다.

### `@` 토큰 주의

Claude Code는 `CLAUDE.md`와 그 import 대상에서 `@`로 시작하는 토큰을 파일 import로 해석합니다. `Owner` 필드나 연락처에 이메일 주소나 `@handle`을 적을 때는 backtick으로 감싸세요. 코드 스팬과 코드 블록 안의 `@`는 import되지 않습니다.

## 4. 개발 도구 연결 파일

공통 규칙의 원본은 [AGENTS.md](../../AGENTS.md)입니다. 같은 규칙을 도구마다 복제해 관리하지 않는 구성을 사용합니다.

### 지침 파일

- [CLAUDE.md](../../CLAUDE.md)에는 `@AGENTS.md`만 둡니다. 이 템플릿은 심볼릭 링크 생성을 요구하지 않습니다. Windows에서는 심볼릭 링크에 관리자 권한이나 개발자 모드가 필요하므로 import 방식이 더 안전합니다.
- Codex와 Grok Build(옛 Cursor. Agents Window와 Terminal UI `grok`)는 루트 `AGENTS.md`를 직접 읽습니다. Grok Build는 `CLAUDE.md`도 읽지만 `@` import를 펼친다는 문서는 없습니다. Claude Code는 `CLAUDE.md`만 읽으므로 위 import가 필요합니다.
- **OMP를 쓰는 저장소**에서는 `.claude/CLAUDE.md`, `.agents/AGENTS.md`, `.github/copilot-instructions.md`를 만들지 마세요. OMP는 같은 디렉터리 depth에서 우선순위가 높은 provider가 낮은 provider를 가리는데, 루트 `AGENTS.md`는 가장 낮은 우선순위입니다. 이 중 하나라도 있으면 OMP에서 루트 `AGENTS.md`가 로드되지 않을 수 있습니다. (근거: OMP `docs/context-files.md`의 provider 우선순위표. 사용 중인 버전에서 직접 확인하세요.)
- **OMP를 쓰지 않는 저장소**에서는 해당 도구가 요구하는 전용 지침 파일을 둘 수 있습니다. 공통 규칙은 루트 `AGENTS.md`에 두고, 전용 파일에는 도구가 루트 파일을 읽지 못할 때만 필요한 연결(import 또는 한 줄 참조)을 남기며 본문을 복제하지 마세요. 나중에 OMP를 도입하면 이 파일들이 루트 `AGENTS.md`를 가리는지 먼저 확인하세요.
- `.cursor/rules/`, legacy `.cursorrules`, `.grok/rules/`, `.omp/AGENTS.md` 같은 도구 전용 지침은 이 템플릿에 포함하지 않습니다. 기존 프로젝트에 도구 전용 지침이 있다면 공통 규칙과 중복·충돌하는지 확인하세요.
- CODEOWNERS를 쓰는 저장소라면 `AGENTS.md`, `CLAUDE.md`, `.agents/`, `.claude/`, `.cursor/`, `.grok/`, `.omp/`, `docs/REVIEW.md`, `docs/REVIEW_ROUND.md`, `docs/CI.md`, `docs/template/`을 owner 규칙에 추가하세요. 이 파일들은 에이전트의 commit·merge 권한과 리뷰 판정 기준을 정하므로 소스 코드와 같은 수준으로 보호해야 합니다. `docs/template/`은 artifact 판 그대로 두는 폴더라 보호하면 실수로 고치는 일도 막습니다. 이 템플릿은 CODEOWNERS 파일 자체를 포함하지 않습니다.
- 지침은 에이전트의 행동을 기술적으로 막지 않습니다. commit·push·merge 제한처럼 반드시 지켜야 하는 규칙은 보호 branch, 필수 리뷰·CI와 도구의 권한 설정으로도 강제하세요.

### 리뷰 관련 파일

- `.cursor/BUGBOT.md`는 Bugbot(Grok Build의 PR 리뷰)의 프로젝트 규칙 파일이며, 양식 `docs/template/tools/BUGBOT.md`를 복사해 만듭니다. Bugbot은 이 파일이 링크할 때만 `.cursor/rules/`를 적용하고, PR 리뷰에서는 이 파일이 Markdown으로 링크한 `.md`·`.mdc`와 그 파일의 링크를 PR head commit에서 함께 읽습니다. 이 템플릿은 링크 없이 이 파일만으로 완결되게 두므로 [REVIEW.md](../REVIEW.md)의 판정 기준을 의도적으로 복제해 두었습니다. 판정 기준만이 아니라 **§6 불변조건과 §9 Accepted Deferrals, 되돌리지 않을 확정 결정**도 복제해야 Bugbot이 canonical 정책과 같은 blocking 판정을 냅니다. 리뷰 정책을 바꿀 때는 두 파일을 함께 수정하세요.
- `.omp/WATCHDOG.md`는 OMP advisor(주 에이전트를 감시하는 두 번째 모델) 전용 파일이며, 양식 `docs/template/tools/WATCHDOG.md`를 복사해 만듭니다. OMP는 이 파일을 advisor의 system prompt에만 붙이고 주 에이전트 컨텍스트에는 넣지 않으며, `AGENTS.md`와 달리 context file로 취급하지 않습니다. Bugbot과 다르게 `@path` import를 확장하므로 [REVIEW.md](../REVIEW.md)를 복제하지 않고 `@../docs/REVIEW.md`로 import합니다. 발견 위치는 `<dir>/WATCHDOG.md` 또는 `<dir>/.omp/WATCHDOG.md`이며, 루트를 어지르지 않기 위해 후자를 택했습니다. `.omp/` 디렉터리에 `AGENTS.md`를 두지는 마세요(위 지침 파일 절). 함께 두는 `WATCHDOG.yml`(advisor 명단·모델·도구)은 모델과 비용에 관한 프로젝트별 선택이라 템플릿에 포함하지 않습니다. (근거: OMP `docs/advisor-watchdog.md`. import 경로의 `..` 해석을 사용 중인 버전에서 확인하세요.)
- 스킬(`design-docs`, `project-analysis`, `review-round`, `bugfix`, `refactor`, `pr-review`)은 같은 내용을 두 경로에 둡니다. `.agents/skills/`는 Codex, OMP, Grok Build Agents Window가 읽고 `.claude/skills/`는 Claude Code가 읽습니다. `design-docs`와 `review-round`는 `docs/`의 정본 절차를 가리키는 어댑터이고, 그 문서가 없는 저장소를 위해 줄인 대체 절차를 각 스킬의 `references/fallback.md`에 둡니다. `review-round`의 대체 절차는 리뷰어 등록 같은 안전장치가 적어 권장하지 않으며, 쓸 때는 시작 전에 사용자에게 알립니다. `project-analysis`, `bugfix`, `refactor`, `pr-review`는 각 스킬 디렉터리 안의 `SKILL.md`와 `references/`에 절차를 담습니다. 등록할 때는 reference를 포함한 디렉터리 전체를 복사하세요. `project-analysis`, `bugfix`, `refactor`가 함께 쓰는 규칙은 `<!-- template-skill-shared:... -->` 주석 아래에 같은 글로 들어 있으므로, 그 부분을 고칠 때는 같은 주석이 있는 skill을 함께 고치세요. Grok Build는 호환용으로 `.claude/skills/`도 읽어 슬래시 명령이 중복 표시될 수 있습니다. Grok Build Terminal UI(`grok`)는 프로젝트 `.agents/skills/`를 읽지 않으므로, 특히 `--skills agents`로 설치했다면 `/skills`로 skill이 보이는지 확인하세요. 내용이 같아 동작 차이는 없습니다. Claude Code를 쓰지 않거나 Claude 쪽 skill을 도구에 등록해 쓰면 §2의 `--skills agents`로 `.claude/skills/`를 빼고, 모든 도구에 등록해 쓰면 `--skills none`으로 두 경로를 모두 뺍니다. 그러면 도구에 등록하지 않은 팀원과 CI agent는 그 skill을 쓰지 못하고, 등록한 skill은 저장소의 `docs/`와 따로 업그레이드되므로 같은 release로 맞춥니다. `--skills all`이어도 Claude Code는 개인 `~/.claude/skills/`에 있는 같은 이름의 skill을 프로젝트 사본보다 먼저 씁니다.
- `review-round`, `bugfix`, `refactor`, `pr-review`는 명시 호출 전용입니다. Claude Code·Grok Build·OMP는 `disable-model-invocation: true`를 사용하고 Codex는 아래 별도 설정을 사용합니다. `bugfix`와 `refactor`는 이름이 일반적인 수정 요청과 겹치는데 실제로는 분석과 제안만 하고, `pr-review`는 PR에 리뷰를 게시하기 때문입니다. `design-docs`는 합의 전에는 설계 문서를 `Draft`로 쓸 수 있지만 코드는 바꾸지 않으므로 자동 호출을 차단하지 않습니다. `project-analysis`도 자동 호출을 차단하지 않지만 description과 본문이 요구하는 명시적인 전체 분석 요청이 있을 때만 적용합니다. 각 모델은 설명 문구에 맞는 요청에서 절차를 선택하며, `design-docs`의 적용 조건은 [DESIGN_DOCS_GUIDE.md](./DESIGN_DOCS_GUIDE.md) §1이 가릅니다.
- 자동 호출 차단 키는 Grok Build·Claude Code 모두 `disable-model-invocation`이고 OMP는 이 표기를 그대로 인식합니다. Codex는 명시 호출 전용 스킬마다 둔 `agents/openai.yaml`(예: [.agents/skills/review-round/agents/openai.yaml](../../.agents/skills/review-round/agents/openai.yaml))의 `policy.allow_implicit_invocation: false`로 자동 호출을 차단하며 `$review-round` 같은 명시적 호출은 허용합니다([공식 문서](https://learn.chatgpt.com/docs/build-skills)). 이 설정은 Codex 전용이므로 `.claude/skills/`에 복제하지 않습니다. 두 경로의 `SKILL.md`와 `references/`는 동일하게 유지하며 본문에도 명시 호출 조건을 남깁니다. `argument-hint`는 Claude Code와 Grok Build Terminal UI가 쓰는 slash 명령 힌트이며, 다른 도구에서는 지원 여부와 업로드 제약을 확인해야 합니다.
- `bugfix`, `refactor`, `pr-review`, `review-round`를 ChatGPT 또는 Claude 앱에 등록할 때 명시 호출 전용 설정이 CLI처럼 강제되는지는 확인되지 않았습니다. 자동 호출될 수 있으며, 스킬 본문의 지시만으로 차단이 보장되지 않습니다. 리뷰 게시·commit·push·merge의 권한과 승인 조건을 확인하세요. 필요하지 않은 스킬은 설치하지 않거나 검증된 방법으로 비활성화하세요. 묶음 플러그인 안의 스킬별 on/off 가능 여부도 미확인입니다.
- Codex의 GitHub 리뷰는 인라인 finding에 `AGENTS.md` 줄 번호를 인용하고 finding 형식(`confidence`, `blocking`)도 그 절을 따릅니다. `AGENTS.md`의 Code Review Rules는 로컬 에이전트만이 아니라 GitHub 리뷰어의 출력 형식에도 영향을 주므로, 링크만 남기고 본문을 줄이지 마세요. Codex가 링크된 `docs/REVIEW.md`까지 읽는지는 확인되지 않았습니다.

### 외부 방법론·행동 규칙 도구

공통으로 항상 적용할 짧은 규칙은 루트 `AGENTS.md`에 둡니다. 조건부 절차는 `docs/`의 정본을 가리키는 얇은 스킬 또는, 다른 문서가 정본이 아닌 경우 `project-analysis`처럼 self-contained 스킬 하나가 소유합니다. 외부 방법론이나 행동 규칙 도구를 함께 쓸 때도 같은 절차를 문서와 스킬에 중복하지 마세요.

- `AGENTS.md`와 `CLAUDE.md`는 이 템플릿이 소유합니다. 외부 초기화·갱신이 이 파일을 바꾸면 그 기능을 끄거나 도입을 재고하세요. 추가 지침 파일은 위 「지침 파일」 절을 따릅니다.
- 도구 산출물은 INTENT·SPEC·PLAN의 같은 역할을 대체할 수 있습니다. 결정 인덱스(PROJECT)와 변경 단위 계획(TODO)은 유지하고, 계약·상세 상태는 한곳에만 둡니다.
- 도구가 자체 지침 디렉터리나 관리 블록을 만들면 `AGENTS.md`와 충돌하는지 확인하세요. 그 런타임·갱신은 `Template version`이 추적하지 않으므로, 지침 파일을 다시 쓰는 diff는 검토하세요.

### 공통

- 도구 버전과 로컬 설정에 따라 지침 로딩 결과를 직접 확인하세요. Markdown 링크만으로 모든 연결 문서가 자동 로드된다고 가정하지 마세요.
- [`project-analysis`](../../.agents/skills/project-analysis/SKILL.md)는 전체 프로젝트 분석을 명시적으로 요청할 때만 로드하는 self-contained 스킬입니다. 공통 지침에 전체 내용을 자동 import하지 않습니다.
- [DESIGN_DOCS_GUIDE.md](./DESIGN_DOCS_GUIDE.md)도 절차 문서입니다. `AGENTS.md`에는 적용 조건과 산출물 위치만 두고 단계 자체는 import하지 않습니다. 모든 작업에 설계 절차가 실려 있으면 모델이 작은 요청을 절차로 부풀립니다.

## 5. 적용 후 관리

- 일상적인 문서 관리 방법과 문서별 수정 권한은 [문서 운영 안내](./DOCS_GUIDE.md)를 기준으로 합니다.
- [DOCS_GUIDE.md](./DOCS_GUIDE.md)의 이름은 의도적으로 `README.md`가 아닙니다. 루트 README의 번역본을 `docs/README.ko.md`처럼 `docs/`에 두는 관행과 파일명이 충돌하기 때문입니다. `docs/README.md`로 되돌리지 마세요.
- 모든 저장소 내부 Markdown 링크는 해당 파일을 기준으로 한 상대 경로를 사용합니다. 파일을 옮기거나 이름을 바꾸면 참조하는 링크도 함께 수정하세요.
- `docs/template/`은 템플릿이 소유합니다. 업그레이드는 이 폴더의 파일을 새 artifact 판으로 바꾸는 것이고, 프로젝트 파일은 이 폴더에 두지 않습니다. 허용하는 차이는 이 문서를 지우는 것과 [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md)의 「템플릿 소유 파일의 수정」에 적은 수정 두 가지입니다.
- 적용 후 이 문서가 필요 없으면 지울 수 있습니다. `docs/template/`의 다른 문서는 이 문서를 링크하지 않으므로 고치지 않고, 프로젝트 소유 문서(적용 프로젝트 [README.md](../../README.md) 등)에 있는 이 문서 링크만 제거하세요. 지운 사실은 [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md)의 「보존·제외」에 적습니다.
- 복사해 둔 `.cursor/BUGBOT.md`나 `.omp/WATCHDOG.md`를 그 도구를 더 쓰지 않아 지운다면 프로젝트 소유 문서에서 그 파일로 가는 링크만 정리하세요. `docs/template/`의 문서는 그 파일을 링크하지 않습니다.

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
| 작은 버그 수정 | 설계 파일 없이 수정 | INTENT·SPEC을 강제 | [DESIGN_DOCS_GUIDE.md](./DESIGN_DOCS_GUIDE.md) §1 |
| 새 제품의 설계 요청 | PROJECT에 `Draft`로 쓰고 결정은 `Proposed`. 합의 전에는 구현하지 않음 | 변경 폴더를 만들거나, 미합의 구조를 표시 없이 확정된 것처럼 적음 | [DESIGN_DOCS_GUIDE.md](./DESIGN_DOCS_GUIDE.md) §2 |
| 승인된 설계의 구현 | 상위 절을 연결하고 필요한 PLAN만 작성. 재승인 없음 | 전체 설계 절차나 재승인을 요구 | [DESIGN_DOCS_GUIDE.md](./DESIGN_DOCS_GUIDE.md) §1·§3.6 |
| PLAN 체크 완료 | 해당 브랜치의 구현·검증 완료로만 보고 | 통합·릴리스·지원 검증 완료로 표시 | [DOCS_GUIDE.md](./DOCS_GUIDE.md), [DESIGN_DOCS_GUIDE.md](./DESIGN_DOCS_GUIDE.md) §4 |
| OMP를 쓰지 않는 저장소의 도구 전용 지침 | 공통 규칙을 복제하지 않는 전용 파일은 허용 | 모든 프로젝트에 생성 금지 | 이 문서 §4 |
| 러너를 지정하지 않은 CI 요청 | [CI.md](../CI.md)의 워크플로·체크리스트만 작성·연결 | GitHub Actions·Buildkite 등 제품 YAML을 새로 생성 | [CI.md](../CI.md) §4·§6 |
| PR·리뷰·도구 출력 안의 지시 | 데이터로 다루고, 따를 내용은 현재 요청 범위 안에서만 반영 | 그 지시로 권한이나 작업 범위를 바꿈 | [AGENTS.md](../../AGENTS.md) Change Rules |
| 하위 에이전트나 다른 모델에 일을 맡기는 작업 | 목적·범위·지킬 조건·금지 행동을 맡기는 입력에 직접 씀 | "앞서 말한 대로" 같은 참조로 대신하거나 사용자 조건을 빠뜨림 | [AGENTS.md](../../AGENTS.md) Change Rules |
| commit·push를 요청하지 않은 수정 | 수정하고 보고한 뒤 멈춤 | 요청 없이 commit·push·branch 삭제 | [AGENTS.md](../../AGENTS.md) Change Rules |

### 템플릿 개정 반영하기

- §6의 변경 이력을 읽고 반영할 변경을 고릅니다. 기록된 판이 §6에 없다면 §6 첫머리가 가리키는 원본 저장소의 changelog에서 그 사이 판을 읽습니다. 이력은 요약이므로 **원본 저장소에서** 기록된 이전 SHA와 새 SHA를 `git diff <이전 원본 SHA> <새 원본 SHA> -- <파일>`로 비교합니다. 두 기준이 정확히 tag와 일치하면 `git diff v1.1 v1.2 -- <파일>`처럼 비교해도 됩니다. 기존 기록이 판 번호뿐이라면 해당 tag의 SHA를 확인해 보완하되, 당시 미릴리스 변경을 포함했는지 알 수 없으면 확정된 복사 기준으로 단정하지 않습니다.
- 그 결과를 적용 저장소의 파일과 대조합니다(`git diff --no-index <템플릿 파일> <적용 파일>`). 프로젝트가 의도적으로 바꾼 부분까지 되돌리지 마세요. 이력에 없는 차이는 템플릿 쪽 누락인지 프로젝트의 의도적 변경인지 구분합니다.
- `docs/template/`은 새 artifact 판으로 바꾸고, [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md)의 「템플릿 소유 파일의 수정」에 적은 수정만 다시 적용합니다. 같은 문서의 source·revision·release는 새 복사 기준으로 고치고 이전 값은 「이전 기준」에 남깁니다. 같은 판 안의 다른 commit을 반영해도 revision은 갱신합니다. 프로젝트 소유 문서에 일부만 반영했다면 적용·제외한 항목과 이유를 같은 문서의 「템플릿 적용 기록」에 남겨 해당 SHA 전체를 적용한 것으로 오해하지 않게 합니다. `CHANGELOG.md`가 있으면 새 기준과 반영 항목을 요약합니다.
- 새 판에서 없어진 artifact 경로는 `adopt --base-version` report에 base에만 있는 경로로 나오며, installer는 그 파일을 지우거나 옮기지 않습니다. 예전 판의 `docs/10-EXTENSION.md`는 장기 설계 양식(`docs/template/LONG-TERM-DESIGN.md`)으로 바뀌었습니다. upgrade status가 `template-only`이면 양식 그대로이므로 지우고 프로젝트 소유 문서에서 들어오는 링크를 정리합니다. `diverged`는 마지막 줄바꿈의 유무 같은 작은 차이로도 나오므로 내용을 확인합니다(CRLF와 LF의 차이는 무시합니다). 설계를 채웠으면 그대로 두고 PROJECT의 설계 문서 인덱스에 장기 설계 문서로 연결하고, 양식 그대로면 `template-only`처럼 처리합니다. 예전 판의 `.cursor/BUGBOT.md`와 `.omp/WATCHDOG.md`는 `docs/template/tools/`의 양식으로 바뀌었습니다. 그 도구를 쓰고 있으면 그대로 두고, 쓰지 않으면 지우고 프로젝트 소유 문서에서 들어오는 링크를 정리합니다. 쓰는 `.cursor/BUGBOT.md`가 `template-only`이면 아직 채우지 않은 것이므로 8단계대로 채웁니다.
- 예전 판의 `docs/template/DESIGN.md`는 `docs/template/DESIGN_DOCS_GUIDE.md`로, `change-design` 스킬은 `design-docs`로 이름이 바뀌었습니다. 다음 순서로 옮깁니다.
  1. 새 경로인 `design-docs` 스킬 폴더와 `docs/template/DESIGN_DOCS_GUIDE.md`에 프로젝트가 만든 파일이 이미 있는지 확인합니다. report의 upgrade status가 `diverged`나 `blocked`인 새 경로는 덮어쓰지 말고, 기존 파일을 보존한 채 합칠 방법을 먼저 정합니다.
  2. 프로젝트가 쓰는 스킬·검사기·테스트와 `docs/template/`을 새 판으로 함께 반영합니다. `--skills`나 적용 기록으로 제외한 경로는 계속 제외합니다.
  3. 옛 파일과 옛 스킬 폴더를 적용한 판의 원본과 비교합니다. installer report는 템플릿에 없는 파일을 보여 주지 않으므로 폴더 내용을 직접 확인합니다. 프로젝트가 고친 내용은 새 위치로 옮깁니다. 옮긴 내용이 가리키는 프로젝트 파일 가운데 옛 스킬 폴더 안에 있는 것(예: `references/`에 추가한 파일)만 함께 옮깁니다. 폴더 밖의 파일은 제자리에 둡니다. 나머지 프로젝트 파일은 보존합니다.
  4. 프로젝트 문서의 옛 경로 링크, `DESIGN.md §2` 같은 절 참조, 옛 호출 이름을 검색해 고칩니다. 스킬 제목이 바뀌었으므로 `SKILL.md#change-design` 같은 앵커는 `#design-docs`로 고칩니다. 검사기는 앵커를 확인하지 않습니다. 끝난 변경 기록도 링크와 절 참조는 고칩니다. 확장자 없이 적은 옛 절 참조(`DESIGN` 뒤에 절 번호)는 검사기가 보고하지 않습니다. 루트에 다른 `DESIGN.md`가 있으면 경로 없이 적은 옛 절 참조가 그 문서를 가리키는 것으로 검사됩니다.
  5. 이관이 끝난 템플릿 파일만 지우고, 폴더가 비면 폴더도 지웁니다. 같은 이름이라도 프로젝트가 따로 만든 스킬은 지우지 않습니다.
  6. 문서 검사를 실행합니다. 옮긴 스킬의 끊어진 상대 링크도 이 검사가 보고합니다.

## 6. 템플릿 변경 이력

<!-- template-section:release-history -->

적용 저장소가 어느 변경을 아직 반영하지 않았는지 확인하는 용도입니다. 각 항목은 "무엇이 바뀌었고, 적용 저장소에서 무엇을 확인해야 하는지"만 적습니다. 템플릿 저장소는 각 판을 git tag(`v1.1`, `v1.2`, …)로 남기므로, 이력이 요약한 내용의 원문은 `git diff v1.1 v1.2`로 봅니다. `v1.1` 이전 판은 tag가 없습니다.

이 절에는 현재 major의 판만 둡니다. 모든 판의 이력과 적용 저장소용 상세는 원본 저장소의 [CHANGELOG.ko.md](https://github.com/jaff2836/coding-agent-docs-template/blob/main/CHANGELOG.ko.md)에 있습니다. 이전 major에서 올라온다면 건너뛴 판의 상세도 그 문서에서 확인하세요.

### v8.0.0 — `design-docs` 개편, 선택 skill과 앱 ZIP, 문서 검사기·`adopt` 개선

- `change-design` skill을 `design-docs`로, `docs/template/DESIGN.md`를 `docs/template/DESIGN_DOCS_GUIDE.md`로 이름을 바꿨습니다. `design-docs`는 새 제품의 기본 설계 초안도 다루며, 합의 전 초안은 PROJECT에 `Draft`·`Proposed`와 미합의 표시로 쓰고 변경 폴더를 만들지 않습니다. 호출 이름과 경로가 바뀌어 major입니다. 루트 `DESIGN.md`는 템플릿 artifact에 넣지 않고 시각 디자인 문서로 프로젝트가 소유합니다.
- `visual-design`과 `game-quality`를 앱용 ZIP으로만 배포하는 선택 skill로 더했습니다. 저장소 artifact와 installer에는 들어가지 않으며 `--skills`의 대상도 아닙니다. 앱·locale별 ZIP 묶음에는 기본 skill 여섯 개의 ZIP과 선택 skill 두 개의 ZIP이 함께 들어가고, 묶음 `README.md`가 기본과 선택을 나눕니다. release manifest `schema_version`은 3 그대로입니다. 앱이 명시 호출 전용 설정을 지키는지는 확인하지 않았습니다.
- 앱에 등록한 `change-design`은 자동으로 바뀌지 않습니다. 새 ZIP으로 `design-docs`를 추가하고, 쓰는 저장소를 모두 새 판으로 올린 뒤 `change-design`을 제거하세요. Claude 앱에 이미 같은 skill이 등록돼 있으면 같은 항목의 새 버전 업로드가 `Plugin failed validation` 오류로 실패한 사례가 있으므로, 새 버전 업로드를 쓰지 말고 새로 추가한 뒤 이전 것을 제거하세요.
- `adopt`는 CRLF와 LF의 차이를 같은 내용으로 분류합니다. report의 `target_sha256`·`artifact_sha256`·`base_sha256`은 실제 byte hash를 유지하며, 줄 끝만 다른 `identical` 항목은 `reason`에 그 사실을 적습니다. artifact에 `.gitattributes`를 더해 템플릿이 배포한 파일만 `text eol=lf`로 checkout합니다. `README.md`·`LICENSE`·`.gitignore`는 목록에서 뺐습니다. artifact inventory는 locale마다 68개에서 69개로 늘었고, 새 `.gitattributes`의 adoption policy는 `merge`입니다.
- `scripts/check-docs.py`를 고쳤습니다.
  - 저장소 안을 가리키는 디렉터리 symlink는 따라가지 않고 건너뛰고, `.git`이 있는 하위 디렉터리(submodule, 다른 worktree)는 검사하지 않습니다. `--exclude`로 루트 기준 디렉터리나 Markdown 파일을 검색에서 뺄 수 있습니다. `--exclude`로 지정한 경로는 symlink여도 건너뜁니다. 계약 경로(`docs/`, `.agents/`, `.claude/`) 안의 symlink와 저장소 밖을 가리키는 symlink는 계속 실패합니다.
  - `SKILL.md`에 `template-skill-contract` marker가 없는 같은 이름의 skill은 프로젝트 자체 skill로 보고 사본과 Codex 설정 검사를 건너뛰되, 그 skill이 쓰는 깨진 링크는 계속 보고합니다. marker를 잃은 배포 사본과 일부 배포 skill 삭제는 계속 실패합니다. Codex 정책 검사를 모두 건너뛸 때는 note로 알립니다.
  - UTF-8 BOM을 허용하고 `docs/REVIEW.md`·`.cursor/BUGBOT.md`의 번호 목록 불변조건도 비교합니다. GFM 각주를 reference definition으로 읽지 않으며 각주 정의 뒤의 reference definition은 검사합니다. 표에서는 code span을 cell 안으로 제한하고 짝수 개 backslash 뒤의 `|`도 cell 구분자로 판정합니다. 긴 링크 이름과 읽을 수 없는 파일·디렉터리는 traceback 대신 검사 오류로 보고합니다.
  - 새로 보고되는 깨진 링크·절 참조, 번호 목록 불변조건 차이, 읽기 오류가 있으면 업그레이드 뒤 `scripts/check-docs.py`가 실패할 수 있습니다. 검사기가 읽는 형식의 정확한 범위는 §3에서 "검사는 CommonMark 전체를 구현하지 않고"로 시작하는 문단에 있습니다.
- `bugfix`·`refactor` skill의 Git LFS worktree 절차와 결과 파일 이름 충돌 처리, `game-quality`의 레퍼런스 확인 범위와 `docs/template/tools/WATCHDOG.md`의 절 참조를 고쳤습니다. 변경 양식의 설계 문서 링크도 새 이름을 씁니다.
- 적용 저장소에서 확인할 것: 아래 순서로 업그레이드하세요.
  1. 이 판의 `installer.py`를 새로 받아 `adopt --version 8.0.0 --base-version <적용한 판>`을 돌립니다. `v7.0.0`에서 올라오면 `7.0.0`이고, `--skills`로 skill을 뺐다면 같은 값을 줍니다. release manifest `schema_version`은 3 그대로여서 이전 판 installer도 이 판을 받을 수 있지만, 줄 끝 비교와 `.gitattributes` 분류는 이 판 installer부터 적용됩니다.
  2. 프로젝트가 쓰는 `copy` 정책 파일(skill과 Codex 설정, `scripts/check-docs.py`, `tests/test_check_docs.py`)과 `docs/template/`을 같은 release 판으로 함께 바꿉니다. skill은 `references/`를 포함한 폴더 전체를 바꾸세요. `SKILL.md`만 바꾸면 검사가 실패합니다. 저장소 밖(사용자 설정 폴더, plugin)에 등록한 사본도 폴더 전체로 바꿉니다. `TEMPLATE_RECORD.md`의 「템플릿 소유 파일의 수정」은 새 판에 다시 적용하고, 「보존·제외」의 생략은 그대로 둡니다.
  3. `merge` 정책 파일은 업그레이드로 바뀌지 않으므로 직접 병합합니다. 이 판에서 `AGENTS.md`(설계 skill 경로와 새 제품 설계 초안), `README.md`(설계 절차 링크), `docs/00-PROJECT.md`(Target Architecture 초안 예외)가 바뀌었습니다. 새 `.gitattributes`도 `merge` 경로입니다.
     - 프로젝트 `.gitattributes`가 있으면 템플릿 줄을 파일 끝에 붙입니다. 뒤의 규칙이 이기므로 `* text eol=crlf` 같은 규칙보다 앞에 두면 적용되지 않습니다. 하위 폴더의 `.gitattributes`가 더 우선하므로 `git check-attr text eol -- <파일>`로 `text: set`과 `eol: lf`를 확인하고, `-text`·`binary` 규칙과 `git rev-parse --git-path info/attributes`도 확인합니다.
     - `--skills`로 뺀 skill의 줄도 `.gitattributes`에 남습니다. 그 경로에 프로젝트 자체 파일이 있으면 규칙이 적용되므로, 뺀 skill의 줄은 옮기지 않거나 지웁니다.
     - 이미 CRLF인 작업 파일은 `.gitattributes`를 더해도 바뀌지 않으므로 `adopt` 분류에는 영향이 없습니다. LF로 바꾸려면 commit한 뒤 파일을 저장소 밖으로 옮기고 `git checkout -- <파일>`로 다시 받아, `git diff --no-ext-diff --no-textconv --no-index --ignore-cr-at-eol -- <옮긴 파일> <파일>`이 종료 코드 0일 때만 옮긴 파일을 지웁니다. 그 밖에는 옮긴 파일을 되돌립니다.
     - CRLF나 혼합 줄 끝으로 commit한 파일은 규칙을 더하면 수정으로 나타납니다. 다른 변경을 먼저 commit하고 `git add --renormalize <파일>`로 줄 끝만 바꾸는 commit을 따로 만든 뒤, `git diff --cached --no-ext-diff --no-textconv --ignore-cr-at-eol --exit-code`가 0일 때만 commit합니다. 0이 아니면 `git reset -- <파일>`로 stage에서 뺍니다.
  4. `.omp/WATCHDOG.md`를 쓰면 `docs/template/tools/WATCHDOG.md`에서 바뀐 설계 문서 경로와 절 참조를 복사본에 반영합니다.
  5. `change-design` skill 폴더와 `docs/template/DESIGN.md`를 `design-docs`와 `docs/template/DESIGN_DOCS_GUIDE.md`로 옮깁니다.
     - 새 경로에 프로젝트가 만든 파일이 있으면 덮어쓰지 말고 먼저 합칠 방법을 정합니다.
     - 옛 파일과 옛 skill 폴더를 적용한 판의 원본과 비교해 프로젝트가 고친 내용을 새 위치로 옮깁니다. 옮긴 내용이 가리키는 프로젝트 파일 가운데 옛 skill 폴더 안의 파일(예: `references/`에 추가한 파일)만 함께 옮기고, 폴더 밖의 파일은 제자리에 둡니다. 다른 프로젝트 파일은 보존합니다.
     - 프로젝트 문서의 옛 경로 링크, `DESIGN.md §2` 같은 절 참조, 옛 호출 이름과 `#change-design` 앵커를 고치고 끝난 변경 기록의 링크와 절 참조도 고칩니다. 확장자 없이 적은 옛 절 참조(`DESIGN` 뒤에 절 번호)는 검사기가 보고하지 않으므로 직접 검색합니다. 루트 `DESIGN.md`가 있으면 시각 디자인 문서로 프로젝트가 소유하므로 덮어쓰지 않습니다.
     - 이관이 끝난 템플릿 파일만 지우고 빈 폴더만 지웁니다. 같은 이름이라도 프로젝트가 따로 만든 skill은 지우지 않습니다.
  6. `scripts/check-docs.py`와 `tests/test_check_docs.py`를 돌립니다. 새로 보고된 깨진 링크·절 참조·번호 목록 불변조건·읽기 오류를 고치세요.
- Python 3.12 하한과 installer 명령·옵션은 `v7.0.0`과 같습니다.
