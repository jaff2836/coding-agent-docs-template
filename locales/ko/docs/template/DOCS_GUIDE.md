# 문서 운영 안내

## Metadata

- **Status:** Active
- **Template version:** 7.0.0
- **Review cadence:** 문서 체계 변경 시

적용 저장소의 프로젝트 사용법은 루트 [README.md](../../README.md)입니다. locale artifact가 이미 적용 프로젝트용 README 양식을 이 경로에 배치합니다. 최초 적용·기존 구조 이관은 `docs/template/TEMPLATE_GUIDE.md`를 따릅니다. 이 문서는 공통 템플릿의 문서 소유권과 사용 규칙을 정의합니다.

## 문서 지도

| 문서 | 책임 | 읽는 시점 |
|---|---|---|
| [00-PROJECT.md](../00-PROJECT.md) | 제품 개요·현재 구조·기본 설계·결정과 설계 인덱스 | 제품 맥락·구조·계약 판단 시 관련 절 |
| [DESIGN_DOCS_GUIDE.md](./DESIGN_DOCS_GUIDE.md) | 의도 확인·명세·실행 계획·사용자 합의 절차 | 새 제품 설계, 설계 대상 변경 또는 명시 호출 |
| [02-TODO.md](../02-TODO.md) | 프로젝트 전체의 변경·우선순위·의존성·통합 결과 | 관련 작업의 선택·시작·인계 시 |
| [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md) | 적용한 템플릿 원본·revision·release 구분과 적용 내역 | 템플릿을 적용하거나 업그레이드할 때 |
| `docs/designs/<이름>.md` 또는 기존 설계 문서 (선택) | 여러 변경이 공유하는 장기 설계(확장·구조 전환)의 계약·단계 의존성·완료 조건. 양식은 [LONG-TERM-DESIGN.md](./LONG-TERM-DESIGN.md) | 장기 설계가 있는 프로젝트의 해당 작업 |
| 변경별 `01-CHANGE.md` (합본형) | 한 파일에 담은 Intent·Spec | 일반적인 설계 변경의 검토·구현 |
| 변경별 `01-INTENT.md` | 요청 출처·문제·기대 결과·범위·제약 | 의도 확인·명세 검토 |
| 변경별 `02-SPEC.md` | 요구사항·시나리오·설계·대안·호환성 | 구현·변경 리뷰 |
| 변경별 `03-PLAN.md` (선택) | 구현 순서·상세 작업·검증 상태 | 해당 변경의 실행·인계 |
| [REVIEW.md](../REVIEW.md) | 리뷰 판단 기준과 신뢰 경계 | PR·diff·commit 리뷰 |
| [REVIEW_ROUND.md](../REVIEW_ROUND.md) | 요청된 리뷰 라운드의 수정·통합 절차 | 사용자가 라운드를 시작할 때. 이전 인계 반영은 §9만 |
| [`project-analysis`](../../.agents/skills/project-analysis/SKILL.md) | 근거 기반 전체 프로젝트 분석과 도입 판단 | 명시적인 전체 분석 요청 |
| [`bugfix`](../../.agents/skills/bugfix/SKILL.md) | 버그와 품질 개선 지점을 찾아 보고서 하나로 보고 | 사용자의 명시 호출 |
| [`refactor`](../../.agents/skills/refactor/SKILL.md) | 구조적 문제 진단과 리팩터링 설계 제안서 초안 | 사용자의 명시 호출 |
| [`pr-review`](../../.agents/skills/pr-review/SKILL.md) | 지정한 PR의 정적 리뷰와 리뷰 게시 | 사용자의 명시 호출 |
| [CI.md](../CI.md) | 러너 불문의 품질 게이트 순서·연결 확인 | CI를 붙이거나 로컬 게이트와 맞출 때 |
| [CHANGELOG_GUIDE.md](./CHANGELOG_GUIDE.md) | 선택형 프로젝트 릴리스 노트의 경계와 관리 규칙 | 프로젝트 changelog를 도입하거나 갱신할 때 |
| [tools/BUGBOT.md](./tools/BUGBOT.md)·[tools/WATCHDOG.md](./tools/WATCHDOG.md) (선택) | Bugbot(Grok Build PR 리뷰)용 `.cursor/BUGBOT.md`와 OMP advisor용 `.omp/WATCHDOG.md`의 복사용 양식 | 그 도구를 붙일 때 |

`docs/template/changes/`의 [CHANGE](./changes/01-CHANGE.md)·[INTENT](./changes/01-INTENT.md)·[SPEC](./changes/02-SPEC.md)·[PLAN](./changes/03-PLAN.md)은 하나의 복사용 양식 묶음입니다. 템플릿을 프로젝트에 적용할 때는 네 파일을 모두 유지합니다. 실제 변경은 별도 변경-ID 폴더에서 관리하며, 그때는 변경 규모에 맞는 형식만 복사합니다. 양식 자체를 승인된 설계나 미완료 작업으로 집계하지 않습니다. 장기 설계 양식 [LONG-TERM-DESIGN.md](./LONG-TERM-DESIGN.md)도 같으며, 쓸 때 `docs/designs/<이름>.md`로 복사합니다.

## 템플릿 소유 폴더

`docs/template/`의 안내 문서(이 문서, [DESIGN_DOCS_GUIDE.md](./DESIGN_DOCS_GUIDE.md), `TEMPLATE_GUIDE.md`, [CHANGELOG_GUIDE.md](./CHANGELOG_GUIDE.md))와 변경 양식, 장기 설계 양식, 도구 파일 양식(`tools/`)은 템플릿이 소유합니다(`copy`). 그 밖의 문서는 프로젝트가 소유합니다.

- 이 폴더는 artifact와 byte 단위로 같게 둡니다. 업그레이드는 이 폴더의 파일을 새 artifact 판으로 바꾸는 것이며, 프로젝트 파일을 이 폴더에 두지 않습니다.
- 허용하는 차이는 두 가지입니다. `TEMPLATE_GUIDE.md`를 지우는 것과, [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md)의 「템플릿 소유 파일의 수정」에 적은 수정입니다. 수정한 파일은 업그레이드 때 artifact 판에서 시작해 그 수정을 다시 적용합니다.
- 이 폴더의 문서는 지울 수 있는 파일(`LICENSE`, `TEMPLATE_GUIDE.md`)과 양식을 복사해야 생기는 도구 파일(`.cursor/BUGBOT.md`, `.omp/WATCHDOG.md`)을 링크하지 않고, 그 경로나 파일명 뒤에 절 번호를 붙이지도 않습니다. 그 파일을 지울 때는 프로젝트 소유 문서의 링크만 정리합니다.
- 프로젝트가 채우는 값(템플릿 원본·revision·release 구분과 적용 내역)은 [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md)에 둡니다. 이 폴더의 `Template version`은 폴더 내용의 판이며 프로젝트가 고치지 않습니다.

## 번호와 파일 수

- `00-PROJECT.md` → `02-TODO.md`는 공통 탐색 순서입니다. 모든 작업에서 두 문서 전체를 읽으라는 뜻이 아닙니다. 설계 절차는 `docs/template/DESIGN_DOCS_GUIDE.md`로 옮겨 `01`이 비어 있으며, 번호를 당기지 않습니다.
- 변경 폴더 안에서는 `01-INTENT.md` → `02-SPEC.md` → 선택형 `03-PLAN.md`로 정렬합니다. 선택 파일을 생략해도 번호를 당기지 않습니다.
- 새 공통 산출물은 대문자 이름과 하이픈을 사용합니다. 번호는 정렬용이며 결정 ID·승인·우선순위·버전이 아닙니다.
- 언어를 하나로 운영하면 언어 접미사를 생략합니다. 기존 번역본이 있으면 언어 관계와 링크를 보존합니다.
- 지침 진입점·고정 정책 경로(`AGENTS.md`, `CLAUDE.md`, `SKILL.md`, `docs/REVIEW.md` 등)는 번호를 붙이지 않습니다. 코드·도구·테스트가 경로를 사용하는지 먼저 확인합니다.
- 작은 작업에는 TODO 항목만 사용합니다. 일반 설계 변경은 `01-CHANGE.md`에 Intent·Spec 절을 합칠 수 있습니다. 분리 기준과 형식은 [DESIGN_DOCS_GUIDE.md](./DESIGN_DOCS_GUIDE.md) §2·§4를 따릅니다.
- 승인된 상위 설계의 단계 구현은 그 절을 연결하고 필요한 PLAN만 작성할 수 있습니다. 파일 형식을 맞추기 위해 의도·명세를 재작성하지 않습니다.
- 장기 설계 문서는 번호 없이 `docs/designs/<이름>.md`에 둡니다. 문서 사이의 순서와 관계는 PROJECT의 설계 문서 인덱스와 각 문서의 `Parent`에 적습니다. 기존 설계 문서가 같은 역할을 하면 그 문서를 연결하고 같은 내용의 새 파일을 만들지 않습니다.

### 식별자 범위

| ID | 범위 | 발급 시점·위치 | 다른 문서에서 가리킬 때 |
|---|---|---|---|
| 변경-ID | 저장소 전역. 병렬 브랜치에서도 중복하지 않음 | 변경 폴더를 만들 때. `<UTC 날짜>-<고유 slug>` 또는 기존 이슈 ID | 변경-ID 자체 |
| `D-nnn` | PROJECT §8 전역 | PROJECT §8에 등재할 때. 기존 ID를 재번호하지 않음 | `D-nnn` |
| `T-nnn` | 전역 TODO | [02-TODO.md](../02-TODO.md)에 항목을 둘 때 | `T-nnn` |
| `R-nnn`, `W-nnn` 등 | 해당 변경 폴더 | 그 변경의 SPEC·PLAN | `<변경-ID>/R-001` |

- 전역 `D-`/`T-` 번호는 통합 대상의 현재 표를 보고 다음 번호를 씁니다. 병렬 브랜치에서 같은 번호를 쓰면 병합 시 이미 통합된 쪽을 유지하고, 아직 통합되지 않은 쪽만 새 번호를 부여합니다. 변경-ID는 재번호하지 않습니다.
- PROJECT에 아직 없는 결정은 `D-nnn`을 미리 쓰지 말고 변경-ID(필요하면 변경 내부 ID)로 가리킵니다. 등재 후에만 `D-nnn`을 씁니다.
- 변경 양식과 전역 TODO의 `D-001`, `T-001`은 자리 표시이며 실제 발급 기록이 아닙니다.

## 정보의 정본

| 정보 | 정본 | 다른 문서의 표현 |
|---|---|---|
| 제품 목표·현재 구조·검증된 지원 범위 | PROJECT 또는 PROJECT가 지정한 기존 제품 설계 | 링크·요약 |
| 결정 상태·정본 위치 | PROJECT §8 | 결정 ID·링크 |
| 상세 결정 이유·계약·완료 조건 | 결정이 가리키는 제품·장기 설계 또는 변경 SPEC | 본문 복제 없이 참조 |
| 최초 요청·요구 변화 | 변경 INTENT 또는 합본형 문서의 Intent 절 | 출처·링크 |
| 변경 단위 우선순위·선행조건·통합 결과 | 전역 TODO | 관련 변경-ID |
| 상세 작업·검증 상태 | 변경별 PLAN이 있으면 PLAN, 없으면 전역 TODO 항목 | 같은 체크박스·로그 복제 금지 |
| 릴리스 완료 이력 | 기존 CHANGELOG가 있으면 CHANGELOG. [CHANGELOG_GUIDE.md](./CHANGELOG_GUIDE.md)를 따름 | TODO Completed는 근거 연결 |
| 리뷰 판단·예외 | REVIEW | 도구별 필요한 복제본만 유지 |
| 실행 명령 문자열 | AGENTS.md와 적용 프로젝트 README | CI 잡에만 있는 명령을 두지 않음 |
| 품질 게이트 순서·연결 확인 | [CI.md](../CI.md) | 러너 YAML은 적용 프로젝트가 소유. 이 템플릿은 제공하지 않음 |
| 라운드 판정·통과 후 인계 | REVIEW_ROUND §7의 세션 기록과 원 리뷰 결과 | §9에 따라 다음 관련 작업에서 반영 |
| 취소·보류 변경 | 전역 TODO Cancelled/Blocked와 해당 Intent/Spec 상태 | 변경 폴더는 유지하고 현재 작업으로 집계하지 않음 |

프로젝트의 설계·계약·완료 조건을 절차 문서에 쓰지 않습니다. 절차 문서는 정보의 위치와 처리 방법만 정합니다.

제품 설계는 현재 기준을 유지하는 문서이고, 변경 INTENT·SPEC은 특정 변경의 요구와 합의를 보존합니다. 장기 설계가 대체하는 범위는 상위 결정 ID·절로 특정합니다. 문서 전체를 무조건 우선하지 않습니다. 기존 설계를 PROJECT에 통합하는 경우에도 결정 근거와 승인된 계약을 보존합니다.

## 실행과 인계

일반 흐름은 제품·상위 설계 확인 → 필요한 의도·명세 합의 → 실행 계획 → 구현·검증입니다. 리뷰·리뷰 라운드·전체 분석·CI 연결은 각 요청의 적용 조건에 따라 실행하며 하나의 필수 순차 파이프라인으로 취급하지 않습니다.

- 승인 상태(`Draft / Accepted / Superseded / Rejected`)와 구현·통합 상태는 별개입니다.
- 변경별 PLAN의 체크 완료는 해당 브랜치에서의 구현·검증 완료입니다. 통합·릴리스·지원 검증이 필요한 작업은 각 완료 조건과 근거를 따로 확인합니다.
- 코드와 설명이 달라졌으면 승인된 계약을 바꾼 것인지 구현 오류인지 먼저 판단합니다. 명세를 결과에 맞춰 고쳐 검증을 통과시키지 않습니다.
- 문서 작성·합의·체크 완료는 commit·push·merge·배포 권한이 아닙니다.
- 리뷰 라운드 통과 후에는 PLAN을 포함한 tracked 파일을 동결합니다. 추가 기록으로 head를 바꾸지 않고, 판정·인계는 [REVIEW_ROUND.md](../REVIEW_ROUND.md) §7·§9에 따라 다음 관련 작업으로 전달합니다.

### 변경 문서의 수명

- 완료된 변경 폴더는 유지합니다. 과거 합의·승인 근거이므로 구현이 끝났다고 삭제하지 않습니다.
- 현재 제품 기준은 PROJECT(또는 PROJECT가 지정한 기존 설계)입니다. 완료된 SPEC을 현재 계약처럼 읽지 않습니다. 구현된 계약은 지정한 통합 대상에 반영되고 지원 범위가 바뀐 뒤에 PROJECT의 현재 구조·계약에 옮깁니다.
- 취소: Intent/Spec `Rejected`, 전역 TODO Cancelled에 이유와 유지 경로. 폴더는 유지하되 현재 작업으로 집계하지 않습니다.
- 보류: TODO Blocked와 재개 조건. `Draft`/`Proposed`이면 목표 구조에 올리지 않습니다.
- `Superseded`는 대체된 결정을 삭제하지 않고 새 결정에 연결합니다.

## 로컬 Git과 병렬 브랜치

원격 저장소·PR·CI는 필수가 아닙니다. 적용 프로젝트가 정한 통합 브랜치 또는 로컬 완료 대상을 전역 TODO에 적습니다.

- 통합 대상의 전역 TODO는 그 revision에 통합된 계획과 결과입니다. 작업 브랜치의 사본이나 아직 병합되지 않은 PR 전체를 실시간으로 반영하지 않습니다.
- 작업 브랜치의 TODO·PLAN은 그 브랜치의 최종 head가 통합 대상에 반영되는 시점의 상태를 적을 수 있습니다(결합 서술). 예를 들어 자기 작업 항목을 `Completed`로 옮기고 근거를 이 변경의 PR 또는 통합 commit으로 둡니다. 결합 서술이 가정할 수 있는 조건은 자기 최종 head의 통합 하나뿐이며, 통합되지 않은 브랜치의 사본을 현재 상태로 읽지 않습니다.
- 통합 뒤에 일어나는 사건(릴리스 공개, 다른 원격 동기화, 다른 PR, 외부·지원 검증)은 그 일이 끝난 뒤 해당 작업이 기록합니다. 미리 완료로 적는 것은 사용자가 명시적으로 요청한 경우에만 허용하며, 요청자·시점·범위를 PR 본문(PR이 없으면 작업 보고)에 남깁니다.
- 자기 head가 정해진 뒤에 생기는 사실(CI build, 리뷰 판정·댓글 ID, merge SHA)은 PR(PR이 없으면 작업 보고)을 원장으로 두고 문서에는 그 참조만 둡니다. 이 사실만 적는 기록 전용 commit을 만들지 않으며, 이전 version의 판정은 실제 수정이 있는 commit에서만 기록합니다.
- 각 브랜치는 자기 변경 폴더를 중심으로 갱신합니다. 새 작업은 중복되지 않는 변경-ID를 사용하며, 다른 브랜치의 상세 상태를 공통 TODO에 다시 쓰지 않습니다. 전역 `D-`/`T-` 번호 충돌은 위의 식별자 범위를 따릅니다.
- 전역 TODO는 범위·우선순위·선행조건·통합 결과 변경 때만 갱신합니다. 열린 PR·실제 branch·commit 상태는 사용하는 Git 도구에서 확인합니다.
- 작업 시작·통합 전에는 최신으로 확인한 기준과 자신의 baseline을 비교합니다. 접근할 수 없는 다른 작업의 상태는 미확인으로 남깁니다.
- 다른 변경이 먼저 통합됐으면 파일 충돌뿐 아니라 공유 계약·완료 조건·검증 전제의 변화를 확인합니다. 영향이 있는 검사만 다시 실행합니다. 자동 rebase·merge 권한을 부여하는 규칙은 아닙니다.
- 기준 문서나 공통 TODO 충돌은 양쪽 변경-ID·결정·근거를 보존해 해결합니다. 파일 전체를 한쪽 사본으로 덮어쓰지 않습니다.
- 로컬 검증은 기준 revision과 작업 트리 변경 범위를 기록할 수 있습니다. PR·merge SHA·승인자를 만들어내지 않으며, 미커밋 결과를 SHA 하나로 재현된다고 표현하지 않습니다.
- 결합 서술로 담지 못한 기록과 최종 head 리뷰에서 새로 나온 finding은 `문서 반영 대기`로 다음 관련 작업에 인계합니다. 그동안 최신 상태를 판단할 때 실제 통합 결과와 인계 보고를 함께 확인합니다.

## Metadata Convention

프로젝트 소유 문서의 `Status`, `Owner`, `Last reviewed`, `Review cadence`는 문서 자체의 상태·책임을 나타냅니다. `docs/template/`의 안내 문서는 템플릿이 정한 `Status`와 `Review cadence`만 두고 프로젝트가 고치지 않습니다. 복사용 양식(변경 양식, 장기 설계 양식, 도구 파일 양식)의 필드는 복사본에서 채웁니다. 변경 문서는 요청 출처, 상위 설계, 승인 근거, 검증 대상 revision을 역할에 맞게 추가합니다. 원본 템플릿의 안내 문구와 placeholder는 적용 시 채웁니다.

- `Template version`: `docs/template/`의 두 안내 문서에만 있는 폴더 내용의 판. 폴더를 바꾸면 함께 바뀌므로 프로젝트 기록에 다시 적지 않음.
- `Template source`, `Template revision`, `Template release`: [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md)에 적는 원본 위치, 복사한 원본 commit의 전체 SHA, release 여부. revision은 적용 프로젝트의 HEAD가 아님. 미커밋 변경을 포함하거나 확인 불가이면 revision에 `미확정`과 기준·추가 변경을, tag 이후 commit이나 tag 없는 원본이면 release에 `미릴리스 (...)`를 기록.
- 일부만 반영했다면 적용·제외 내역을 [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md)의 「템플릿 적용 기록」에 남깁니다. 프로젝트의 일반 문서 수정만으로 원본 기준을 바꾸지 않습니다.
- REVIEW의 `Policy version`은 템플릿 판과 독립적입니다.
- 날짜는 기본 UTC의 `YYYY-MM-DD`입니다. 다른 관례를 쓰면 이 문서에 명시합니다. `Last reviewed`는 실제 내용 검토 시에만 갱신합니다.
- 승인한 사람·범위·근거를 기록합니다. 파일 작성자나 Git commit 자체를 승인으로 간주하지 않습니다.

## placeholder 검색

적용 저장소에 남은 placeholder와 예시를 한 번에 찾습니다. 교체할 값의 표는 TEMPLATE_GUIDE의 「교체할 값」에 있습니다.

아래 검색 명령은 **Bash**용이며 Windows에서는 Git Bash 또는 WSL을 사용합니다. 저장소 root에서 선언을 먼저 실행하고 **같은 shell**에서 두 검색 명령 중 하나를 실행하세요. 이 선언 하나가 두 명령의 패턴 정본입니다.

```bash
template_placeholder_pattern='\{\{[^.]|\{\{$|프로젝트에 맞게 작성|간단히 작성|YYYY-MM-DD|\| 예시|예시 결정|예시 완료|\*\*예시:\*\*|template-example:project-invariant'
```

```bash
rg --hidden -n --glob '*.md' --glob '!**/.git/**' --glob '!docs/template/**' \
  "$template_placeholder_pattern" .
```

`rg`가 없으면 선언을 실행한 같은 shell에서 다음을 사용하세요.

```bash
grep -rnE "$template_placeholder_pattern" \
  --include='*.md' --exclude-dir=.git --exclude-dir=node_modules --exclude-dir=.venv . \
  | grep -v '^\./docs/template/'
```

이 검사는 **복사 후 프로젝트 값을 채운 저장소**를 대상으로 합니다. 원본 템플릿에는 placeholder와 예시가 의도적으로 남아 있습니다. `--hidden`으로 `.cursor/BUGBOT.md` 같은 숨김 폴더도 검색하되 `.git` 내부는 제외합니다.

`docs/template/`은 placeholder를 설명하거나 복사용 양식으로 담고 있어 통째로 제외합니다. 이 문서도 그 안에 있으므로 위 선언이 자기 자신을 찾지 않습니다. `AGENTS.md`와 `bugfix`·`refactor` skill이 규칙 문장에 쓰는 일반형 `{{...}}`는 채운 저장소에도 남으므로 찾지 않습니다. 프로젝트가 채우는 값은 그 밖의 문서([TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md) 포함)에 있고, 실제 변경 폴더에 양식에서 복사한 값이 남았다면 교체합니다. 결과가 0건이어도 이 패턴에 없는 README 안내 문구, 담당자·마일스톤·태스크 예시, 명령의 실행 가능성과 완료 주장의 근거까지 검증된 것은 아닙니다. 아래 Template Adoption Checklist와 함께 확인합니다.

## Template Adoption Checklist

- [ ] TEMPLATE_GUIDE의 이관 절차로 이전 파일명·절·코드·테스트·도구 참조를 확인했다.
- [ ] 루트 README.md의 placeholder를 실제 프로젝트 사용법으로 바꿨고, 템플릿 source 저장소의 소개문을 복사하지 않았다.
- [ ] 프로젝트에 root `CHANGELOG.md`가 필요한지 결정했고, 기존 형식이 있으면 보존했으며, [CHANGELOG_GUIDE.md](./CHANGELOG_GUIDE.md)에 따라 계획 작업을 공개 이력처럼 기록하지 않았다.
- [ ] release installer를 사용했다면 최종 asset URL·exact version·locale을 확인했고, source checkout exporter를 사용했다면 exact source revision과 미커밋 변경 포함 여부를 기록했다.
- [ ] 기존 프로젝트에는 `adopt`로 대상 밖 빈 디렉터리에 artifact와 report를 만들고 `merge`·`decision`·`blocked` 경로를 모두 처리해 수동 병합했으며, 기존 문서·명령·결정·라이선스를 자동 덮어쓰지 않았다.
- [ ] 프로젝트 정보·명령·담당자·예시를 실제 값으로 교체했다. 원본 양식은 실제 작업으로 집계하지 않는다.
- [ ] `docs/template/`을 artifact 판 그대로 두었다. 허용하는 차이는 `TEMPLATE_GUIDE.md` 삭제와 TEMPLATE_RECORD에 적은 수정뿐이다. 실제 변경 폴더에는 필요한 양식만 복사한다.
- [ ] [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md)에 Template source·revision·release를 확인해 적고 「템플릿 적용 기록」을 채웠다. 미확정은 미확정으로 표시했다.
- [ ] `en`·`ko` 외 언어를 수동 적용했다면 공식 지원 locale로 표시하지 않고, 바꾼 언어 정책과 문서 범위를 기록했다.
- [ ] `LICENSE`를 프로젝트 라이선스로 교체했거나, 아직 정하지 않았다면 삭제하고 README License 절에 미정으로 남겼다. 템플릿 자체의 MIT 고지를 프로젝트 라이선스로 두지 않았다(그대로 두면 `scripts/check-docs.py`가 경고한다).
- [ ] Run·Build·Test·Lint·Typecheck를 검증하거나 N/A·미검증 이유를 기록했다.
- [ ] PROJECT에 현재 제품 기준과 승인된 목표를 구분하고, 기존 제품·장기 설계의 정본을 연결하거나 합의된 통합을 수행했다.
- [ ] 불필요한 선택형 문서·절과 프로젝트 소유 문서의 링크를 제거했다. `docs/template/`은 고치지 않는다. 결정·작업 예시를 실제 완료·승인으로 남기지 않았다.
- [ ] 변경 단위 상태와 상세 실행 상태의 소유권을 나눴고, 전역 TODO·PLAN에 체크리스트를 복제하지 않는다.
- [ ] 통합 대상과 로컬/병렬 작업의 검증·완료 근거를 정했다.
- [ ] CI를 쓰면 [CI.md](../CI.md) 체크리스트로 기존 러너에 게이트를 연결했다. 특정 제품 YAML은 이 템플릿이 제공하지 않으며, 사용자가 러너를 지정하기 전에는 새로 만들지 않는다. CI가 없으면 같은 게이트의 로컬 실행과 미사용 이유를 기록한다.
- [ ] REVIEW에 프로젝트 불변조건과 실제 승인된 deferral만 기록했다. Bugbot 사용 시 §6·§9와 관련 확정 결정을 복제했다.
- [ ] REVIEW·PROJECT의 절 번호가 바뀌었다면 DESIGN·REVIEW_ROUND·BUGBOT·WATCHDOG의 절 참조도 대조했고, DESIGN을 고쳤다면 TEMPLATE_RECORD에 적었다. `scripts/check-docs.py`가 문서를 지목한 참조를 대조하지만, 대상이 모호한 같은 파일 안의 참조는 사람이 확인한다.
- [ ] REVIEW_ROUND의 사용자 지정 임계값, 동일 head 통과, 세션 인계와 다음 작업의 문서 반영 규칙을 유지했다.
- [ ] 외부 리뷰어 사용 시 등록 표에 게시 계정·게시 위치·head 식별·도착 주기·무finding 동작·재요청 방법·같은 head 재실행 방법을 실제 확인해 기록했다. 로컬 self 리뷰에는 등록이 필요 없다.
- [ ] 사용하는 도구에서 지침과 스킬이 로드되는지 확인했다. Markdown 링크를 자동 로딩으로 간주하지 않는다.
- [ ] `design-docs`, `project-analysis`, `review-round`, `bugfix`, `refactor`, `pr-review`의 두 경로 스킬 본문이 각각 동일하고, Codex의 [review-round 명시 호출 설정](../../.agents/skills/review-round/agents/openai.yaml)과 `bugfix`·`refactor`·`pr-review`의 같은 설정을 함께 복사했다. `policy.allow_implicit_invocation`은 boolean `false`다. `--skills agents`로 설치했다면 `.claude/skills/` 사본이 없고, `--skills none`이면 두 경로가 모두 없는 대신 같은 release의 skill을 도구에 등록했다.
- [ ] OMP 사용 시 `.omp/WATCHDOG.md`의 import를 사용 버전에서 확인했다.
- [ ] 상대 파일 링크·필요한 앵커·import 경로를 확인했다. `scripts/check-docs.py`가 실패 없이 통과했다. 깨진 링크·다른 스킬 사본·누락되거나 `false`가 아닌 Codex 명시 호출 정책·잘못된 import·불변조건 목록 불일치·절 번호 참조 불일치·버전 불일치는 실패로 끝난다.
- [ ] 전역 `D-`/`T-`와 변경 내부 ID를 구분했다. 완료·취소 변경 폴더를 삭제하지 않으며 현재 기준은 PROJECT에 둔다.
- [ ] CODEOWNERS가 있으면 공통 지침·정책·스킬과 `docs/template/`을 보호 대상으로 검토했다.
- [ ] 외부 방법론 도구 사용 시 TEMPLATE_GUIDE §4에 따라 정본과 지침 파일 소유권을 정했다.
- [ ] 프로젝트 소유 문서 가운데 실제 검토한 문서의 Owner·검토 주기·날짜를 기록했다.

## Maintenance

문서 이동·이름 변경 시 들어오는 링크와 코드·테스트·도구 참조를 함께 갱신합니다. 파일 번호 변경도 rename입니다. 결정이 많아지면 기존 ADR 체계나 상세 설계로 분리하고 PROJECT에 정본을 연결합니다. 링크·스킬 사본·Codex 명시 호출 정책값·import·불변조건 복제본·절 번호 참조·Template version은 `scripts/check-docs.py`로 확인합니다. 검사 스크립트 수정 시 `python -m unittest discover -s tests -p 'test_check_docs.py' -v`로 회귀 테스트를 실행합니다.

템플릿 개정은 TEMPLATE_GUIDE §5에 따라 원본 revision끼리 비교합니다. `docs/template/`은 새 artifact 판으로 바꾸고, 프로젝트 소유 문서는 적용 프로젝트의 의도적인 변경을 보존하며 일괄 덮어쓰지 않습니다.
