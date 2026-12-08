# 프로젝트 작업 목록

> 프로젝트 전체의 변경·마일스톤·우선순위·의존성을 관리합니다. 제품 기준과 결정은 [00-PROJECT.md](./00-PROJECT.md), 상세 상태의 소유권은 [DOCS_GUIDE.md](./template/DOCS_GUIDE.md)를 따릅니다.
>
> 템플릿 저장소 자체의 maintainer 작업을 추적하며 locale artifact에 포함하지 않습니다. 사용자용 TODO 양식의 source는 `locales/<tag>/docs/02-TODO.md`입니다. 한국어 양식은 W-001(Origin PR #3)에서 `fb7017624ec1ac11cbc6d00df9a8e3916ace5262`의 root 양식을 옮긴 것입니다.

## Metadata

- **Status:** Active
- **Owner:** Chae Sangwon
- **Last reviewed:** 2026-12-08 (KST)
- **Review cadence:** 작업 범위·우선순위·의존성·통합 결과 변경 시
- **Integration target:** GitLab `main`(MR merge, 2026-10-28 전에는 Origin `main`의 PR merge)과 공개 저장소 `jaff2836/coding-agent-docs-template`의 `main`(같은 merge commit의 non-force fast-forward, [TEMPLATE_GUIDE §5](./template/TEMPLATE_GUIDE.md)); v1.7.1 payload 기준 `fb7017624ec1ac11cbc6d00df9a8e3916ace5262`

## Current Milestone

- **Name:** 없음
- **Status:** `v5.0.0` 공개로 미공개 payload 변경 공개 마일스톤(T-080~T-087, T-088)이 끝났습니다. 첫 번째 분석의 `SECURITY.md` 제안은 읽는 agent가 있을 때만 추가하기로 해 보류 중이고, 적용 저장소 업그레이드는 아직 등록하지 않았으며, T-043은 보류(Blocked)입니다. 다음 마일스톤은 사용자와 정합니다.

## 운영 규칙

- 변경별 PLAN이 있으면 이 문서는 링크·우선순위·선행조건과 통합 여부만 관리합니다. 상세 체크박스·검증 로그를 복제하지 않습니다.
- PLAN이 없는 작은 작업은 아래 항목 안에서 범위·구현 순서·완료 조건·검증을 관리합니다.
- `In Progress`는 프로젝트가 선택한 진행 작업입니다. 다른 브랜치나 열린 PR의 실시간 상태를 보장하지 않습니다. 작업 시작 시 실제 Git·PR 상태와 해당 변경의 PLAN을 확인합니다.
- 각 브랜치는 자기 변경의 상세 기록을 갱신합니다. 다른 브랜치 작업을 오래된 사본만 보고 완료·미완료로 되돌리지 않습니다.
- 공통 항목은 범위·의존성·통합 결과가 달라질 때만 수정합니다. 충돌은 최신 기준과 변경-ID를 대조해 해결하고, 영향받은 계약·검증 전제를 재확인합니다.
- `Completed`는 필요한 검증과 지정한 대상에의 반영을 확인한 항목, 또는 작업 브랜치에서 자기 최종 head의 통합과 동시에 완료되는 항목(결합 서술)을 담습니다. 릴리스·지원 검증처럼 통합 뒤에 일어나는 완료는 그 일이 끝난 뒤에만 기록합니다. 브랜치 구현 완료·리뷰 통과·병합·릴리스·지원 검증을 구분하고 해당 작업의 완료 조건으로 판단합니다.
- 자기 PR의 CI build·리뷰 판정·merge SHA는 PR을 원장으로 두고 이 문서에는 PR 참조만 둡니다. 상세 규칙과 사용자 요청 예외는 [DOCS_GUIDE.md](./template/DOCS_GUIDE.md)의 로컬 Git과 병렬 브랜치 절을 따릅니다.
- `T-nnn`은 이 문서의 전역 작업 ID입니다. 변경-ID·PROJECT의 `D-nnn`·변경 폴더의 `R-nnn`/`W-nnn`과 범위가 다릅니다. 발급·충돌 처리는 [DOCS_GUIDE.md](./template/DOCS_GUIDE.md)의 식별자 범위를 따릅니다.
- 취소한 변경은 Cancelled에 두고 변경 폴더는 유지합니다. 완료된 SPEC을 현재 제품 기준으로 읽지 않으며, 구현된 계약은 통합 후 PROJECT에 반영합니다.
- 원격 저장소나 PR은 필수가 아닙니다. 로컬 작업은 기준 revision과 대상 브랜치 또는 검토한 작업 트리 범위로 근거를 남깁니다. 미커밋 결과를 commit SHA로 재현된다고 표현하지 않습니다.
- 문서 갱신은 commit·push·merge 권한이 아닙니다. 리뷰 라운드 통과 후 반영은 [REVIEW_ROUND.md](./REVIEW_ROUND.md) §9를 따릅니다.

## In Progress

- [ ] **T-093 `LICENSE` 검사와 도구 파일 양식(B-2)** — D-037, [변경 문서](./changes/2026-12-07-design-gate-followup-and-long-term-design/01-CHANGE.md) R-016~R-018, R-024, 그리고 R-019·R-020의 도구 파일 두 경로. 2026-12-08 사용자가 "이후 구현 진행하자."로 시작했고, 변경 문서 §2.6대로 MR 두 개로 나눕니다.
  - MR 1(`LICENSE` 검사, GitLab MR !36, `main` `a105f47`로 통합): 배포 `check-docs.py`의 `check_license`(R-016 경고, R-024 실패)와 관리용 wrapper에서만 경고를 끄는 내부 옵션, TEMPLATE_GUIDE §3·구조도와 DOCS_GUIDE 확인 목록, T-092 MR의 인계 두 건(`docs/template/DESIGN.md` §4와 `change-design` 대체 절차의 장기 설계 `Status`, 장기 설계만 쓸 때의 기록 위치)과 D-033 hash.
  - MR 2(도구 파일, branch `claude/t093-tool-templates`): en·ko `.cursor/BUGBOT.md`·`.omp/WATCHDOG.md`를 `docs/template/tools/`의 `copy` 양식으로 옮기고(BUGBOT의 상대 링크는 코드 경로로), manifest의 경로·정책과 `project-invariants` 계약, `DELETABLE_PATHS`, root `.cursor/BUGBOT.md`의 대조 대상(D-019), TEMPLATE_GUIDE 구조도·status 표·8단계·업그레이드 안내, DOCS_GUIDE 문서 지도·「템플릿 소유 폴더」, `DESIGN.md`의 BUGBOT 갱신 조건과 D-033 hash를 맞춥니다(R-017~R-020).
  - 완료 조건: 변경 문서 §2.6 「단계별 완료 조건」.

## Next

T-093의 두 MR(`LICENSE` 검사, 도구 파일 양식)을 차례로 리뷰·필수 CI를 거쳐 통합합니다. `LICENSE`는 2026-12-08 사용자 결정대로 루트에 두고, 배포 검사기가 템플릿 고지 그대로면 경고하고 그때 저장소 루트나 `docs/` 바로 아래에 다른 라이선스 파일이 있으면 실패하게 합니다(변경 문서 §1.5의 8번, R-016·R-024). 새 작업은 사용자와 정한 뒤 MR 단위로 리뷰·필수 CI·통합을 거칩니다.

다음 release note에 적을 것: T-089의 `design_gate`(1~5, 기본값 `3`, 값이 클수록 더 자주 멈춤. 공개 전에 T-094가 방향을 정함)와 값별 처리, 「설계 영향 수정」(`design_impact`), 값 `1`과 라운드 전체 진행 지시의 적용 기간, 되돌림과 거절의 처리, 그리고 `REVIEW_ROUND.md`는 `merge` 정책이라 이미 적용한 저장소가 직접 병합해야 한다는 것입니다. T-091의 `design_gate` 보강(구판 정본에도 대체 정의 적용, 진행 지시 세 가지, 거절 범위), T-092·T-093의 선택형 파일 양식화(기본 설치 결과가 바뀌어 major 후보, 기존 `docs/10-EXTENSION.md` 처리)도 더합니다. T-092에서 payload `AGENTS.md`의 설계 절 제목과 산출물 문구, `README.md`, PROJECT 양식의 설계 인덱스가 바뀌었으므로 이 `merge` 정책 파일들은 직접 병합이 필요하다고 적습니다. T-093의 `LICENSE` 검사로, 템플릿 고지를 그대로 둔 저장소는 업그레이드 뒤 `check-docs.py`에서 경고를 받고 저장소 루트나 `docs/` 바로 아래에 다른 라이선스 파일이 함께 있으면 실패한다는 것도 적습니다.

## Blocked

- [ ] **T-043 community locale 설계 (보류)** — 2026-10-08 사용자 결정으로 보류합니다.
  - 보류 이유: 지금 계약에서는 manifest의 모든 locale이 `en`과 구조 parity를 유지해야 합니다(`check_locales.py`의 `_check_structural_parity`, `experimental` 포함). locale을 하나 추가하면 이후 payload PR마다 그 locale에도 구조 변경을 반영해야 합니다. 또 `stale`·`baseline_version`은 manifest 기준 판 `1.7.1`(v1 이관 시점)에 묶여 있어 현재 release와 번역 사이의 차이를 표현하지 못합니다.
  - 재개 조건: 실제 수요가 생기거나 사용자가 다시 정하는 경우입니다. 후보 locale은 중국어(`zh-Hans`)와 일본어(`ja`)이고, 번역 검수는 사용자 본인이 할 수 있습니다. 다시 시작하면 먼저 상태 장치를 고칠지(뒤처진 locale을 parity에서 빼고 현재 release 기준으로 `stale`을 표시) 정한 뒤 locale을 추가합니다.
  - 등록 당시 설명은 [완료 작업 보관](./TODO_ARCHIVE.md)에 있습니다.

## Backlog

아래 순서는 위험과 선행조건을 고려한 권고 PR 순서이며, Backlog 항목을 시작하는 권한은 아닙니다.
설계 결과에 따라 필요한 구현은 해당 설계 PR과 분리합니다.

통합된 순서 1~51의 기록은 [완료 작업 보관](./TODO_ARCHIVE.md)에 있습니다.

| 순서 | PR 단위 | 작업 | 선행조건·통합 경계 |
| --- | --- | --- | --- |
| 52 | payload MR | **T-090 skill 생략 검사 문장 정정** — MR !28 리뷰 라운드의 인계 항목입니다(head `cb9987e`, base `c5f0825`, 기본 임계값). prview 지적 `4412212876/1`(인라인 `4412213065`, P3, `blocking=true`, 유효·직접 확인): en·ko locale `TEMPLATE_GUIDE.md`의 검사 설명(「교체할 값」 절)과 변경 이력의 v5.0.0 항목, 두 CHANGELOG의 "번들 `SKILL.md`가 일부만 없으면 실패"가 `.claude` 사본만 없는 구성(`--skills agents`)도 실패한다고 읽힙니다. 실제 검사기는 `.claude` 사본이 없으면 note만 남기고 통과합니다(`template/common/scripts/check-docs.py`의 `check_skill_copies`). 완료 조건: 실패하는 경우(`.agents` 원본이 없거나 일부 skill이 두 경로 모두에 없음)와 허용되는 경우(`.claude` 사본만 없음, 번들 전체 없음)를 나눠 적고, locale §6과 CHANGELOG 「적용 저장소용 상세」를 같은 글로 둡니다. | 다음 payload release 전. 공개된 `v5.0.0` 항목의 CHANGELOG 상세를 고칠지 다음 판의 정정으로 둘지 함께 정합니다 |

## Cancelled

취소한 변경만 둡니다. 변경-ID, 취소 이유, Intent/Spec의 `Rejected` 근거, 유지 중인 변경 폴더 경로를 남깁니다. 완료·진행 항목과 섞지 않으며 폴더는 삭제하지 않습니다.

- **T-044 문서 필터 payload 이관** — 2026-10-08 취소. T-040 평가에서 문체 필터를 중단해 옮길 대상이 없습니다. 변경 폴더는 만들지 않았습니다.
- **T-046 `v2.6.0` release** — 2026-10-08 취소. T-044·T-045가 취소돼 공개할 payload 변경이 없습니다. 이후 payload를 바꾸는 작업이 생기면 그 작업에서 release 항목을 새로 등록합니다.
- **T-045 community locale 구현** — 2026-10-08 취소. 선행 설계 T-043을 보류해 구현할 계약이 없습니다. 변경 폴더는 만들지 않았습니다. T-043을 다시 시작하면 그 설계에서 구현 항목을 새로 등록합니다.

## Completed

실제 완료 항목만 추가합니다. 변경-ID, 통합 대상, 확인한 revision 또는 작업 트리 범위, 검증 근거의 위치를 남깁니다. 변경 폴더는 유지하고, 구현된 계약이 현재 지원 범위가 되면 PROJECT를 갱신합니다. PR이 있으면 실제 병합 결과를 확인합니다. 운영 규칙이 허용하는 결합 서술은 통합 전에 적을 수 있습니다. 로컬 작업에 가상의 PR·merge SHA를 만들지 않습니다.

상세 기록은 [완료 작업 보관](./TODO_ARCHIVE.md)에 있습니다. 새 완료 항목은 한 줄로 적고 상세 근거는 PR과 변경 문서에 둡니다.

- [x] **T-094 `design_gate` 값 방향 뒤집기** — D-038, [변경 문서](./changes/2026-12-08-design-gate-value-direction/01-CHANGE.md) R-001~R-005. en·ko payload와 root의 `docs/REVIEW_ROUND.md`·`review-round` skill에서 값별 처리 표를 뒤집어(새 값 n = 이전 값 6−n, 기본값 `3` 그대로) 값이 클수록 더 자주 멈추게 하고, 값 `5`의 규칙을 값 `1`로 옮겼습니다. 같은 MR에 T-092 완료 기록과 2026-12-08 `LICENSE` 결정의 기록(D-037 변경 문서의 R-016 변경과 R-024)을 넣었습니다. prview 지적 7건 가운데 6건을 고쳤고, 템플릿 MIT 고지가 사라질 수 있다는 1건은 사용자가 (a) 그대로 둠을 골랐습니다. 통합: GitLab MR !35(`main` `e5160c3`, GitHub `main` non-force fast-forward). 공개는 다음 release입니다.
- [x] **T-092 장기 설계 공용 양식(B-1)** — D-037, [변경 문서](./changes/2026-12-07-design-gate-followup-and-long-term-design/01-CHANGE.md) R-012~R-015, R-021~R-023, 그리고 R-019·R-020의 `docs/10-EXTENSION.md` 부분. en·ko `docs/10-EXTENSION.md`를 `docs/template/LONG-TERM-DESIGN.md`(`copy`)로 옮기고 분석·설계 skill, `DESIGN.md`, `DOCS_GUIDE.md`, `TEMPLATE_GUIDE.md`, PROJECT·`AGENTS.md`·`README.md` 양식, manifest, 검사기와 root 사본을 맞췄습니다. prview 리뷰 다섯 번의 지적 가운데 16건을 고쳤고(`refactor`의 기각·대체된 장기 설계 처리는 사용자가 고른 (a)), 마지막 2건(인라인 `4421462063`, `4421462116`)은 T-093으로 넘겼습니다. 통합: GitLab MR !34(`main` `dccff71`, GitHub `main` non-force fast-forward). 공개는 다음 release입니다.
- [x] **T-091 `design_gate` 보강** — D-036, [변경 문서](./changes/2026-12-07-design-gate-followup-and-long-term-design/01-CHANGE.md) A(R-001~R-011). en·ko payload와 root의 `docs/REVIEW_ROUND.md`·`review-round` skill·payload `AGENTS.md`에 다른 지침과의 관계, 의도의 기준, 분류에 쓰는 판, 진행 지시 세 가지, 거절·되돌림 우선, 「멈춤」 대기 중 head 변경, 값 `5`의 기간(진행 중 `rounds` 증가 포함), 구판 정본의 대체 정의 적용을 더했습니다. 사용자가 전달한 patch는 `b5edd55` 기준이라 사용자가 정한 「MR !31 최종판과 합치는 규칙」대로 합쳤고, prview 지적에 사용자가 고른 (a)로 고르지 않은 대안의 거절 범위를 답한 finding으로 좁혔습니다. 통합: 설계·기록 GitLab MR !32(`main` `bd687fc`), 구현 MR !33(`main` `404c1b0`, GitHub `main` non-force fast-forward). 공개는 다음 release입니다.
- [x] **T-089 리뷰 라운드의 수정 대안 검토와 `design_gate`** — D-035, [변경 문서](./changes/2026-12-07-review-round-fix-options/01-CHANGE.md). en·ko payload와 root의 `docs/REVIEW_ROUND.md`·`review-round` skill에 「수정 방식 검토」, `design_gate`(1~5, 기본값 `3`)와 값별 처리, 「설계 영향 수정」(`design_impact`), 계약 assertion `MUST_APPLY_DESIGN_GATE_BEFORE_DESIGN_CHANGING_FIX`와 fixture `review-round-design-change-wait`를 더했습니다. 구현 MR의 리뷰에서 대기 중 base 변경, 기록이 없는 A 수정, 되돌림 시점, 거절, 값 `5`와 라운드 전체 진행 지시의 기간을 정했습니다. 통합: 설계 GitLab MR !29(`main` `de48df1`), 구현 MR !31(`main` `1069ff6`, GitHub `main` non-force fast-forward). 공개는 다음 release입니다.
- [x] **T-088 `v5.0.0` release** — 준비는 MR !28(리뷰 라운드 5회, merge `df0152b`)로 통합됐고, 2026-12-07(KST 16:55) 사용자가 exact source `df0152b`를 immutable Latest로 공개했습니다. candidate(`--base-version 4.0.0`)와 Buildkite Linux Build #256·Windows Build #275의 published 검증(`--base-version 4.0.0`)이 모두 통과했습니다. root README의 skill 이름을 `change-design`으로 바꾸고 `--skills` 안내를 더했습니다. 리뷰 라운드 인계 F-007은 Backlog T-090으로 등록했습니다. 통합: 이 변경의 MR.
- [x] **T-087 installer의 skill 설치 범위 선택(`--skills`)** — D-034, [변경 문서](./changes/2026-12-07-skill-install-option/01-CHANGE.md). `install`·`adopt`에 `--skills all|agents|none`을 더했습니다. `adopt`는 값을 골랐을 때만 plan에 `skills`·`excluded`를 더하고, artifact `check-docs.py`는 번들 `SKILL.md`가 모두 없을 때만 skill 검사를 건너뜁니다. 옵션을 주지 않으면 설치 결과와 plan은 그대로입니다. 통합: 설계 GitLab MR !26(`main` `8083363`), 구현 MR !27(`main` `c5f0825`). 공개는 T-088입니다.
- [x] **T-086 대체 절의 정본 hash 고정과 대체 절 보강** — D-033. `scripts/check_locales.py`의 `SKILL_FALLBACK_SOURCES`가 대체 절이 대조한 locale 정본의 sha256을 고정합니다. ko 정본과 대조해 찾은 안전 규칙을 en·ko payload와 root의 두 skill에 옮겼고, 두 문서를 base 판에서 읽는 규칙을 `REVIEW_ROUND.md` §1 「적용하는 판」(en·ko·root)에 적었습니다. 통합: GitLab MR !25(`main` `24da538`). 공개는 T-088입니다.
- [x] **T-083 `design` skill 이름을 `change-design`으로 변경** — D-030. en·ko payload와 root의 skill 폴더, front matter `name`, 계약 marker·fixture id, manifest, 검사기·테스트와 현재 계약을 설명하는 문서의 이름을 바꿨습니다. 정본 `docs/template/DESIGN.md`의 이름과 행동 계약은 그대로입니다. 통합: GitLab MR !22(`main` `12dc969`). 업그레이드 요점은 T-088 준비에서 root `CHANGELOG`와 locale TEMPLATE_GUIDE §6에 옮겼고, root README의 `design` 세 곳은 공개 뒤 기록에서 바꿉니다. 공개는 T-088입니다.
- [x] **T-085 `change-design`·`review-round`의 템플릿 없는 대체 절차** — D-032. en·ko payload와 root의 두 skill에 정본 문서가 없을 때의 대체 절을 더했습니다. 통합: GitLab MR !24(`main` `4ec332a`). 하위 에이전트 리뷰의 2건은 `2dceacf`에서 고쳤고, merge 직전에 도착한 prview 지적 5건은 사용자 지시로 T-086에서 처리했습니다. 공개는 T-088입니다.
- [x] **T-084 리뷰 대기 중 다른 작업의 조건** — D-031. en·ko payload와 root `docs/REVIEW_ROUND.md` §3 1단계 끝에 「대기 중의 다른 작업」 문단을 더했습니다. 통합: GitLab MR !23(`main` `1232a2d`). prview가 리뷰 한도에 걸려 리뷰 결과 없이("리뷰되지 않음") 사용자 지시로 merge했습니다. 공개는 T-088이고, `REVIEW_ROUND.md`는 `merge` 정책이라 이미 적용한 저장소는 직접 병합해야 한다는 안내를 그 release note에 넣었습니다.
- [x] **T-082 skill 공통 절 통일과 Low 개선 두 건** — D-027·D-028·D-029. `bugfix`·`refactor`·`project-analysis`의 겹치는 절 여덟 개를 같은 글로 맞추고 `scripts/check_locales.py`의 `SKILL_SHARED_SECTIONS`로 대조하게 했고, en·ko·root `AGENTS.md`의 skill 항목 네 개를 한 줄씩으로 줄였으며, 리뷰어 관찰 기록을 root `REVIEWER_NOTES.md`·`REVIEWER_NOTES.ko.md`로 옮겼습니다. 통합: GitLab MR !21(`main` `ea331e7`). 공개는 T-088이고, 그 release note에 skill 변경(`copy`), `AGENTS.md` 재병합(`merge`), `REVIEWER_NOTES` 링크를 넣었습니다. 실제 agent로 세 skill을 실행하는 행동 검증은 하지 않았습니다. GitHub `main` 동기화는 T-088에서 합니다.
- [x] **T-081 실사용 분석의 Medium 개선 세 건** — D-026. placeholder 검색이 일반형 `{{...}}` 줄을 찾지 않게 좁혔고, 모든 판의 이력을 root `CHANGELOG.md`·`CHANGELOG.ko.md`에 적어 locale TEMPLATE_GUIDE에는 현재 major만 남겼으며(ko 92.6KB → 51.2KB), 「프로젝트에 적용하기」에 먼저 할 단계와 미뤄도 되는 단계를 나눠 적었습니다. 통합: GitLab MR !20(`main` `ba460ce`). 공개는 T-088이고 그 release note에 넣었습니다. GitHub `main` 동기화는 2026-11-29 사용자 지시로 미뤘고 T-088에서 합니다.
- [x] **T-080 payload README의 번들 skill 절 제거** — D-025. en·ko payload `README.md`에서 `## Bundled Skills`·`## 번들 스킬` 절을 지웠고 root README의 같은 절은 두었습니다. 통합: GitLab MR !20(`main` `ba460ce`). 공개는 T-088이고, README는 `merge` 정책이라 이미 적용한 저장소에서는 이 절을 직접 지워야 한다는 안내를 그 release note에 넣었습니다.
- [x] **T-079 root `design`·`review-round` skill을 ko payload와 동기화** — D-024. 2026-11-28 사용자 선택("Root skills first")입니다. root 두 skill의 `.agents`·`.claude` 사본에 ko payload의 `[template-contract:v1]` 행동 계약 블록을 넣어 ko와 byte 단위로 같게 했습니다. 무인자 `scripts/check-docs.py`는 이제 bundle의 skill 여섯 개 모두를 root·ko 네 사본으로 대조하고, `tests/test_check_docs.py`는 두 skill의 drift도 거부하는지 확인합니다. red-green 결과는 MR 본문에 있습니다. root·maintainer 변경이라 artifact와 release는 바뀌지 않습니다. 통합: 이 변경의 MR.
- [x] **T-077 `v4.0.0` release** — 준비는 MR !16으로 통합됐고, 2026-11-27(KST) 사용자가 exact source `77c62d5`를 immutable Latest로 공개했습니다. candidate(`--base-version 3.3.1`)와 Windows 로컬, Buildkite Windows Build #230·Linux Build #212의 published 검증이 모두 통과했습니다. root README의 병합 안내는 새 경로 `artifact/docs/template/TEMPLATE_GUIDE.md`로 바꿨습니다. 상세는 [완료 작업 보관](./TODO_ARCHIVE.md)에 있습니다. 공개 기록은 이 변경의 MR입니다.
- [x] **T-078 Linux Buildkite의 published 검증 step** — 2026-11-27 사용자 요청("Linux step 추가 후 검증해 줘")입니다. `.buildkite/linux.yml`에 Windows와 같은 선택형 step을 더해, `RELEASE_VERIFY_VERSION`을 준 수동 build에서만 `python3 .buildkite/verify_published_release.py`를 실행합니다. Linux agent에는 `gh`와 읽기 전용 `GH_TOKEN`을 사용자가 준비했습니다(CI.md §6). `tests/test_buildkite_release_verification.py`는 두 pipeline이 이 step을 같은 조건으로 두는지 확인합니다. 실환경 실행 결과는 MR에 있고, 검증기가 대상 판이 Latest일 때만 통과한다는 조건을 CI.md §6과 root TEMPLATE_GUIDE §5에 적었습니다. root 도구·문서만 바뀌어 release가 필요 없습니다. 통합: 이 변경의 MR.
- [x] **T-076 `v3.3.1` release (`v3.3.0` 건너뜀)** — 준비는 MR !13으로 통합됐고, 2026-11-25(KST) 사용자가 exact source `90747da`를 immutable Latest로 공개했습니다. candidate(`--base-version 3.2.0`)와 Windows 로컬·Buildkite Windows Build #220의 published 검증이 통과했고, 공개 기록은 MR !14입니다. Linux published 검증은 하지 못했습니다. T-078로 Linux pipeline에 검증 step을 더한 2026-11-27에는 `v4.0.0`이 이미 Latest라, 검증기가 "published release is not the current GitHub latest release"로 거부했습니다. 2026-11-27 사용자 결정으로 불가로 기록하고 닫았습니다. 판 번호를 올리기 전 commit에 만들어진 `v3.3.0` tag는 보호 규칙에 따라 그대로 두었습니다. 상세는 [완료 작업 보관](./TODO_ARCHIVE.md)에 있습니다.
- [x] **T-075 템플릿 소유 문서를 `docs/template/`로 분리** — D-023, 변경-ID `2026-11-25-template-owned-docs-folder`, [PLAN](./changes/2026-11-25-template-owned-docs-folder/03-PLAN.md). en·ko payload의 `copy` 문서 네 개와 변경 양식 네 개를 `docs/template/`로 옮기고, 프로젝트가 채우던 칸은 `docs/TEMPLATE_RECORD.md`로 뺐습니다. 검사기·도구는 새 경로를 읽고, locale 검사는 템플릿 소유 문서의 프로젝트 칸과 지울 수 있는 파일의 링크·절 참조를 거부합니다. root는 같은 구조이고, 이력 문서는 검사기가 따라가는 경로만 바꿨습니다. red-green과 업그레이드 E2E 결과는 PLAN §3에 있습니다. 리뷰 인계 `4329053365/2`(P3)는 T-077 준비에서 반영했습니다. 공개는 T-077입니다. 통합: MR !15.
- [x] **T-074 리뷰 라운드 절차와 기존 skill 보강** — D-022, [리뷰 라운드·skill 보강](./changes/2026-11-25-review-round-and-skill-hardening/01-CHANGE.md). en·ko payload와 root의 REVIEW_ROUND에 push 시점, 리뷰 대기(1분 간격 확인), 등록 계정·표식 대조, 같은 head 재실행(`rereview = request`에서만), 리뷰되지 않은 head의 보고, 판정 기록 사본을 더했습니다. `review-round`·`design` 어댑터는 정본 문서가 없으면 멈추고, `project-analysis`·`bugfix`·`refactor`는 신뢰를 확인하지 못한 외부 저장소의 코드를 확인 없이 실행하지 않습니다. root 리뷰어 표는 prview(슬롯 `C`)로 다시 등록했습니다. prview의 head별 요약 게시는 T-076 기록에서 리뷰어 표에 반영했고, 실패 표시는 아직 게시물로 확인하지 못했습니다. 공개는 T-076입니다. 통합: MR !11.
- [x] **T-073 `bugfix`·`refactor`·`pr-review` skill 추가** — D-021, [분석·리뷰 skill 변경](./changes/2026-11-25-bugfix-refactor-pr-review-skills/01-CHANGE.md). en·ko payload와 root에 명시 호출 전용 self-contained skill 세 개를 더하고, manifest의 skill 계약, locale 검사의 fixture, artifact 검사의 skill 쌍·Codex 설정 쌍, 무인자 source 검사의 root↔ko 대조와 안내 문서를 맞췄습니다. 회귀 테스트와 red-green 결과는 MR 본문에 있습니다. 공개는 T-076입니다. 통합: MR !11.
- [x] **T-072 `check-docs.py` 목록 항목 안 참조 정의 검사** — T-071이 남긴 D-020 보류 항목으로, 2026-11-04 사용자가 검사기 수정을 정했습니다. payload `template/common/scripts/check-docs.py`의 `markdown_reference_definitions`는 원문을 받아, 정의가 시작될 수 있는 목록 줄에서만 목록 들여쓰기를 벗긴 뒤 정의를 읽습니다. 목록 상태는 `markdown_line_context`가 쓰는 원문 훑기(`markdown_line_scan`)에서 가져오므로, marker 줄에서 열린 fence가 목록을 가리지 않습니다. 정의는 문단을 끊지 못하므로, 목록 항목 안에서 문단이 열려 있는 줄과 문단 안에서 목록을 시작하지 못하는 marker(1이 아닌 번호, 내용 없는 marker) 아래 줄은 이전처럼 읽습니다. fence·코드 판정이 함께 쓰는 공유 목록 모델도 CommonMark에 맞췄습니다. 내용 없이 시작하거나 공백 5칸 이상 뒤 코드로 시작하는 항목은 marker 폭에 한 칸을 더한 값이 내용 들여쓰기이고, 그 코드는 다음 줄로 이어집니다. 내용 들여쓰기보다 4칸 이상 깊은 marker는 목록 항목이 아니며, 내용 없이 시작한 항목은 바로 다음 빈 줄에서 끝나고, 인용문 깊이가 바뀌면 코드 줄에서도 목록이 끝납니다. 목록 밖과 인용문의 문단 이어지는 줄은 이전처럼 정의로 읽습니다. 목록 항목 안 인용문의 정의(`- > [r]: ./x.md`)는 PROJECT §12에 보류로 남고, 그 인용문이 끝난 뒤의 정의와 줄 끝에서 끝나는 marker(`-`) 다음 정의도 읽지 못합니다. 공백 5칸 이상 marker 뒤 코드의 backtick이 뒤 줄의 backtick과 code span을 이루면 그 사이 정의를 놓치고, 빈 `>` 줄에서 HTML block을 끝내는 기존 판정 때문에 그 뒤 목록 안 정의를 읽는 경우가 있습니다. MR !9 리뷰 인계 `4156028979/1`(P3)에 따라 Backlog 51행(T-071)을 [완료 작업 보관](./TODO_ARCHIVE.md)으로 옮겼습니다. 회귀 테스트는 `template/common/tests/test_check_docs.py`에 있고 red-green과 차분 결과는 MR 본문에 있습니다. 통합: MR !10.
- [x] **T-071 `check-docs.py` 참조 정의 처리 결함 수정** — 적용 저장소 RhythmGameOnWeb PR #18의 pr-reviewer 지적 `6598517309/1`(P3)과 `6599227712/2`(P2)입니다(2026-11-03 사용자 승인으로 등록). payload `template/common/scripts/check-docs.py`의 `REFERENCE_DEFINITION_RE`는 두 대안이 backslash를 함께 받지 않아, `]:`가 없는 긴 backslash 줄도 선형 시간에 끝납니다. label은 escape되지 않은 첫 `]`에서 닫힙니다. 그래서 이전에만 정의로 읽던 줄은 `[a\]: ./x.md`처럼 CommonMark에서 label이 `]:` 앞에서 닫히지 않는 줄이고, 그 밖의 정의는 같은 label로 읽습니다. 등록 범위의 「blockquote 밖 참조 정의의 기존 판정은 바꾸지 않습니다」는 겹치지 않는 대안과 함께 지킬 수 없어, 이 판정 변경은 2026-11-04 사용자가 승인했습니다. `markdown_reference_definitions`는 blockquote marker를 벗긴 뒤 정의를 읽어, 인용문 안 정의를 쓰는 링크와 절 참조도 검사합니다. D-020이 보류한 container 안 reference definition 가운데 인용문만 고쳤고, 목록 항목 안의 정의는 이어서 T-072가 고쳤습니다. 회귀 테스트는 `template/common/tests/test_check_docs.py`에 있고 전수 비교와 red-green 결과는 MR 본문에 있습니다. 통합: MR !9.
- [x] **T-070 완료 기록의 MR·PR 표기 정리** — MR !6 리뷰의 인계 `4130800512/1`(P3)을 받아 [완료 작업 보관](./TODO_ARCHIVE.md)의 T-069 설명 머리글에 pr-reviewer의 head별 게시를 더했습니다. 이 문서와 보관 문서에 남은 "이 변경의 PR"·"이 변경의 MR" 11곳(T-034·T-039·T-040·T-051·T-066·T-069)은 실제 PR·MR 번호로 바꿨습니다. root 문서만 바뀌어 release가 필요 없습니다. 통합: MR !7.
- [x] **T-066 `v3.2.0` release** — 준비는 MR !5로 통합됐습니다. 2026-10-31(KST) 사용자가 exact source `48c52a8`에 annotated tag와 draft를 만들어 immutable Latest로 공개했습니다. candidate와 Linux·native Windows(Buildkite `coding-agent-docs-template-windows-ci` Build #190)의 published 검증이 모두 `--base-version 3.1.0`으로 통과했습니다. pr-reviewer가 head별 note로 되돌아간 것도 REVIEW_ROUND §2.1과 DOCS_GUIDE §2에 반영했습니다. 공개 기록은 MR !6입니다.
- [x] **T-069 GitLab 이전 반영** — 2026-10-28 Origin(Cursor)을 비활성화하고 개발·MR·필수 CI를 GitLab으로 옮긴 상태를 root 문서와 maintainer 도구에 반영했습니다. [CI.md](./CI.md) §6은 GitLab 저장소와 push webhook 연결, 두 Buildkite commit status와 "Pipelines must succeed"를, root TEMPLATE_GUIDE §5는 GitLab MR merge 뒤 GitHub fast-forward, source branch 삭제를 끄는 merge와 tag 정책을 적습니다. DOCS_GUIDE §3의 통합 대상·원장, 이 문서의 Integration target, PROJECT §9 Phase 3의 `main` 일치 조건, `scripts/verify_release.py`의 `--origin-remote` 도움말과 오류 메시지, `.buildkite/verify_published_release.py` 설명도 고쳤습니다. 리뷰어 구성(2026-10-29 사용자 결정)은 Cursor `A`·Codex `B`를 중단하고 pr-reviewer를 상시 리뷰어 `C`로 root `docs/REVIEW_ROUND.md` §2.1에 등록했습니다. 게시 위치는 덮어쓰는 MR note이고 finding 인용은 DOCS_GUIDE §2를 따릅니다(pr-reviewer가 head별 note로 되돌아가 T-066 기록에서 두 문서를 고쳤습니다). 과거 Origin PR 기록과 `.cursor/BUGBOT.md`는 그대로 둡니다. root 문서와 도구만 바뀌어 release가 필요 없습니다. 등록 당시 설명은 [완료 작업 보관](./TODO_ARCHIVE.md)에 있습니다. 통합: GitLab MR !3(리뷰어 구성)과 MR !4.
- [x] **T-068 리뷰 라운드·적용 기록 문구** — 적용 저장소 역제안의 R-002~R-011입니다(D-020). en·ko payload와 root 사본에 [설계](./changes/2026-10-28-adopter-feedback-v3.1.0/01-CHANGE.md) §2.3의 문구를 넣었습니다. `docs/REVIEW_ROUND.md`는 리뷰어 표를 라운드 밖에서 먼저 고치고, `push 자동` 트리거 예시에 webhook 이벤트를 더했습니다. 진행 중 표시를 결과로 바꾸는 리뷰어의 완료 판별을 적게 했고, 빈 commit 재리뷰를 위임하지 않습니다(R-005 A). base branch의 tip만 앞서 나간 경우는 base 변경이 아니며 merge 직전에 새 tip으로 다시 확인받고(R-010 A), 자기 검토 단계를 마치지 못한 결과는 부분 결과입니다. `docs/REVIEW.md` §5에는 결정·정책 변경이 다른 문서와 사본까지 고쳤는지, 선언한 계약이 schema·검사 절차로도 구현됐는지, checkout만으로 확인할 수 없는 주장에 다시 조회할 식별자가 있는지를 더했고, §8에 결정 번복 요구를 더했습니다. `.cursor/BUGBOT.md`의 완료 근거 문단도 같게 넓혔습니다. `docs/DOCS_GUIDE.md`에는 업그레이드 때 옮기는 「템플릿 적용 기록」 절을 두고 기존 안내 네 곳이 그 절을 가리킵니다. `docs/TEMPLATE_GUIDE.md`의 일괄 치환 금지는 기존 이름을 유지하는 방향에도 적용합니다. root 사본 `docs/REVIEW.md`·`docs/REVIEW_ROUND.md`·`.cursor/BUGBOT.md`는 ko와 같은 문장입니다. 공개는 T-066입니다. 통합: GitLab MR !2.
- [x] **T-067 검사기 Markdown·정책 판정 수정** — 적용 저장소 역제안의 R-001·R-012입니다(D-020). payload `template/common/scripts/check-docs.py`의 판정 16건을 고칩니다. Markdown 12건은 CommonMark에 맞춥니다. escaped backtick, 빈 줄·block 시작·인용문 경계를 넘는 code span, 담은 목록 항목·인용문이 끝나도 닫히지 않던 fence·HTML block, 들여쓴 코드 예시, 구분선과 info string의 backtick이 대상입니다. 수정 전에는 깨진 링크를 놓치거나 코드 예시 안의 링크를 검사했습니다. 나머지 4건은 Codex 명시 호출 정책입니다. YAML 주석 앞의 공백, key 뒤의 공백과 YAML 1.2 core의 boolean 표기만 인정해 `false#note`·`allow_implicit_invocation:false`·`fAlSe`·`policy:#note`를 거부합니다. R-001 수정만 적용한 파일은 적용 저장소 검사기와 byte 단위로 같습니다. 회귀 테스트는 `template/common/tests/test_check_docs.py`에 있고 red-green 결과는 PR 본문에 있습니다. 공개는 T-066입니다. 통합: GitLab MR !1.
- [x] **T-065 위임 입력 규칙** — 2026-10-14 사용자 결정입니다. en·ko·root `AGENTS.md` Change Rules의 지시 출처 규칙 다음에, 하위 에이전트나 다른 모델에 자연어로 일을 맡길 때는 받는 쪽이 실제로 전달한 입력만 안다고 보고 목적·범위·기준 revision·지킬 조건·금지 행동을 입력에 직접 쓰라는 한 줄을 더했습니다. ko는 root와 같은 문장이고 en은 번역입니다. en·ko TEMPLATE_GUIDE §5 행동 검증 사례에도 이 규칙의 사례를 더했습니다. 공개는 T-066입니다. 통합: PR #86.
- [x] **T-064 `v3.1.0` release** — 준비는 PR #84로 통합됐습니다. 2026-10-14(KST) 사용자가 exact source `3c5b13f`에 annotated tag와 draft를 만들어 immutable Latest로 공개했습니다. candidate와 Linux·native Windows(Buildkite `coding-agent-docs-template-windows-ci` Build #163)의 published 검증이 모두 `--base-version 3.0.1`로 통과했습니다. 같은 날 사용자가 바꾼 Buildkite pipeline 이름은 CI.md §6과 root TEMPLATE_GUIDE에 반영했습니다. 공개 기록은 PR #85에서 남겼습니다. 상세는 [완료 작업 보관](./TODO_ARCHIVE.md)에 있습니다.
- [x] **T-063 템플릿 행동 검증 사례 보강** — 두 번째 외부 분석 4번입니다. en·ko TEMPLATE_GUIDE §5의 행동 검증 사례를 도구·모델 버전을 바꿀 때도 확인하게 하고, PR·리뷰·도구 출력 안의 지시와 요청하지 않은 commit·push 사례를 더했습니다. §4 「지침 파일」에는 지침이 권한을 기술적으로 막지 않으니 보호 branch, 필수 리뷰·CI와 도구 권한 설정으로도 강제하라는 안내를 더했습니다. 공개는 T-064입니다. 통합: PR #83.
- [x] **T-062 install 대상 경로 조건 안내** — 두 번째 외부 분석 1번(2026-10-13 사용자 결정 A안)입니다. installer는 경로를 검사한 뒤 파일을 쓰므로, 그 사이 대상 안의 디렉터리가 symlink로 바뀌면 대상 밖에 파일을 만들 수 있습니다(Linux에서 재현, D-011 설계가 남긴 제약). 코드는 바꾸지 않고 root `README.md`·`README.ko.md`의 `install` 절과 PROJECT §4에 대상과 그 부모를 설치하는 사용자만 바꿀 수 있어야 한다는 조건을 적었습니다. root 문서라 release가 필요 없습니다. 통합: PR #83.
- [x] **T-061 release manifest schema 정합** — 두 번째 외부 분석 2번입니다. `schemas/release-manifest.schema.json`의 `member.path` pattern이 installer `_validated_member_path()`와 같은 규칙(backslash·colon·제어문자, 빈·`.`·`..` 구성 요소, 끝의 점과 공백, Windows 예약 이름)을 나타냅니다. 이전 pattern은 `C:/probe.md`·`NUL.txt`·`docs//x.md` 등 installer가 거부하는 경로를 통과시켰습니다. installer 기록과 locale ZIP의 `bytes`에는 installer 검사와 같은 상한을 두고, pattern으로 나타낼 수 없는 installer 검사(asset 이름 결합, 경로 중복·대소문자·상위 경로 충돌, `SHA256SUMS` 대조)는 schema `description`에 적었습니다. 회귀 테스트는 `tests/test_install_release.py`에 있고 red-green 결과는 PR 본문에 있습니다. schema는 release asset이 아니라 release가 필요 없습니다. 통합: PR #83.
- [x] **T-059 `v3.0.1` release** — 준비는 PR #81로 통합됐습니다. 2026-10-13(KST) 사용자가 exact source `820cdc0`에 annotated tag와 draft를 만들어 immutable Latest로 공개했습니다. candidate(`--base-version 3.0.0`, T-058 loopback E2E의 첫 운영 적용)와 Linux·native Windows(Buildkite `windows-ci` Build #156)의 published(`--base-version 3.0.0`) 검증이 통과했습니다. 공개 기록은 PR #82에서 남겼습니다. 상세는 [완료 작업 보관](./TODO_ARCHIVE.md)에 있습니다.
- [x] **T-060 artifact checker의 주석 안 backtick 해석** — PR #79 리뷰의 C79-B-001과 같은 결함이 payload `template/common/scripts/check-docs.py`에도 있어, 2026-10-12 사용자 결정으로 별도로 고쳤습니다. `markdown_line_context()`와 `markdown_searchable_text()`는 새 `CommentOpenerSearch`로 주석 시작을 찾습니다. code span과 주석 중 먼저 시작한 쪽을 택하고, backtick은 마지막으로 닫힌 주석 뒤부터 짝지어 주석 안의 backtick이 주석 밖 code span을 만들지 않습니다. 탐색은 앞으로만 진행해 backtick run마다 한 번만 짝짓습니다(C80-B-001). 여러 줄에 걸친 code span은 전처럼 인식합니다. 회귀 테스트는 `template/common/tests/test_check_docs.py`에 있고 red-green 결과는 PR 본문에 있습니다. 공개는 T-059(`v3.0.1`)입니다. 통합: PR #80.
- [x] **T-057 root README 설치 안내** — 외부 분석 5번과 CI 문구입니다. root `README.md`·`README.ko.md` 2단계에서 `gh release verify-asset`을 `list-locales`(첫 installer 실행)보다 앞에 두고, 확인하려면 처음 실행하기 전에 하라고 적었습니다. "이 저장소에는 특정 CI 제품의 pipeline이 없다"는 문장은 템플릿 artifact 기준으로 고치고, 이 저장소의 품질 게이트는 Buildkite(`.buildkite/`)라고 적었습니다. root 문서라 release가 필요 없습니다. 통합: PR #79.
- [x] **T-056 maintainer 검사 보강** — 외부 분석 1·4번입니다. `package_release.verify_source_revision()`은 `git ls-files -v`로 `assume-unchanged`·`skip-worktree` 경로를 찾아, `git status`에 보이지 않는 작업 트리 변경이 있을 수 있으면 거부합니다. `check_locales`의 `_mask_html_comments()`와 `_markdown_line_context()`는 artifact checker처럼 같은 줄의 code span과 fenced code 안의 `<!--`를 주석 시작으로 읽지 않습니다. 또 주석 안의 backtick을 주석 밖 backtick과 code span으로 짝짓지 않고(C79-B-001), 주석 안의 fence 모양 줄로 fence를 열지 않습니다(C79-B-002). 같은 문서에 반복되는 줄 문맥 계산은 캐시해 검사 시간이 늘지 않게 했습니다. exporter·packager는 공유 `export_template.replace_empty_output()`로 게시에 실패하면 먼저 지운 빈 output을 되살립니다. 회귀 테스트는 `tests/test_package_release.py`·`tests/test_check_locales.py`·`tests/test_export_template.py`에 있고 red-green 결과는 PR 본문에 있습니다. maintainer 도구라 release가 필요 없습니다. 통합: PR #79.
- [x] **T-058 candidate 실제 package E2E** — 외부 분석 7번입니다. 2026-10-12 사용자가 승인한 방식대로 `verify-release.py candidate`가 draft byte 대조 뒤 그 byte를 loopback(`127.0.0.1`) release root로 제공하고, published와 같은 `_verify_published_e2e()`를 실행합니다(en·ko × `latest`·exact × `list-locales`·`install`·`export`·`adopt`, install 충돌·adopt 대상 불변, artifact checker). 선택형 `--base-version`을 주면 base가 immutable 공개 release인지 확인한 뒤 그 asset도 같은 root로 제공해 base-aware `adopt`까지 확인합니다(같은 날 사용자 결정). PR 리뷰의 C78-B-001(base 공개 상태)과 C78-B-002(proxy 환경)를 반영해 source installer는 loopback release root에 HTTP proxy를 쓰지 않습니다. 설계: [release 검증 변경](./changes/2026-09-20-release-verification/01-CHANGE.md) R-008. 회귀 테스트는 `tests/test_verify_release.py`에 있고 red-green 결과는 PR 본문에 있습니다. 첫 운영 적용은 T-059 candidate입니다. 통합: PR #78.
- [x] **T-055 installer 경로·복구·manifest 검사 보강** — 외부 분석 2·3·6번(2026-10-12 사용자 결정)입니다. source `scripts/installer.py`의 member 경로가 source 검사와 같은 규칙으로 드라이브·colon·제어문자·끝의 점과 공백·Windows 예약 이름을 거부합니다. install rollback은 취소(`KeyboardInterrupt`)에도 실행되고, 지우지 못한 경로가 있으면 대상 불변 대신 그 경로를 보고합니다. export·adopt 게시가 실패하면 먼저 지운 빈 output 디렉터리를 되살립니다. 현재 release manifest는 문자열 필드 타입, installer 크기, `SHA256SUMS`의 asset 목록과 locale ZIP digest까지 대조합니다. 회귀 테스트는 `tests/test_install_release.py`에 있고 red-green 결과는 PR 본문에 있습니다. 공개는 T-059(`v3.0.1`)입니다. 통합: PR #77.
- [x] **T-054 root 관리 문서 정리** — 2026-10-12 사용자 요청으로 root `docs/00-PROJECT.md`·`docs/02-TODO.md`의 오래된 문장과 템플릿 안내를 고쳤습니다. PROJECT §6은 남은 목표 구조가 없다고 적고 다른 절과 겹치던 설명을 뺐으며, root에서는 실제 항목인 `D-001`·`T-001`을 자리 표시라고 한 문장을 지웠습니다. TODO의 머리말·Integration target·Backlog 안내를 현재 운영에 맞추고 두 문서의 `Last reviewed`를 갱신했습니다. root 문서만 바뀌어 release가 필요 없습니다. 통합: PR #76.
- [x] **T-051 `v3.0.0` release** — 준비는 PR #74로 통합됐습니다. 2026-10-12(KST) 사용자가 exact source `2c27a4d`에 annotated tag와 draft를 만들어 immutable Latest로 공개했고, candidate 검증과 Linux·native Windows(Buildkite `windows-ci`)의 published(`--base-version 2.5.0`) 검증이 통과했습니다. root README 명령·Prerequisites와 공개 기록은 PR #75에서 고쳤습니다. 상세는 [완료 작업 보관](./TODO_ARCHIVE.md)에 있습니다.
- [x] **T-053 자기 점검 규칙 payload 반영** — T-047 평가 뒤 사용자 결정(2026-10-09)으로 root `AGENTS.md` Communication의 자기 점검 규칙과 같은 뜻의 한 줄을 en·ko payload `AGENTS.md` Communication에 넣었습니다. ko는 root와 같은 문장이고 en은 번역입니다. 공개는 T-051(`v3.0.0`)입니다. 통합: PR #73.
- [x] **T-047 자기 점검 규칙 root 시범** — 평가 완료(4 PR, 사용자 결정으로 단축). 시범 PR #69~#72에서 작성자가 고친 것은 2·1·3·0건이었습니다. 2026-10-09 사용자가 다섯 번째 PR 없이 평가를 마치고 규칙을 payload에 넣기로 정해 T-053으로 반영했습니다. 상세는 [완료 작업 보관](./TODO_ARCHIVE.md)에 있습니다. 통합: PR #73.
- [x] **T-050 installer 기본값과 Python 하한** — source `scripts/installer.py`의 `--release-url` 기본값을 `DEFAULT_RELEASE_URL`(공식 release root)로 두고, 모든 OS에서 Python 3.12 미만이면 release·대상 접근 전에 멈춥니다(D-018). en·ko 적용 가이드 §2의 Python 하한·기본 URL 문장과 installer 명령, manifest `required_commands`, root `AGENTS.md` Commands에서 `--release-url`을 뺐고 PROJECT External Boundaries를 고쳤습니다. 회귀 테스트는 `tests/test_install_release.py`에 있고 red-green 결과는 PR 본문에 있습니다. 공개는 T-051(`v3.0.0`)이며 root README 명령은 공개 뒤 기록 PR에서 바꿉니다. 설계: [installer·검사 설계](./changes/2026-10-08-installer-defaults-and-maintainer-checks/01-CHANGE.md) R-001~R-003. 통합: PR #72.
- [x] **T-052 Completed 안내문을 D-013에 맞춤** — root·en·ko `docs/02-TODO.md`의 Completed 안내문에 운영 규칙이 허용하는 결합 서술을 통합 전에 적을 수 있다는 예외를 넣었습니다. PR #69 리뷰의 무효 finding(C69-B-001)이 근거로 든 문장입니다. payload 변경은 T-051(`v3.0.0`)로 공개합니다. 통합: PR #72.
- [x] **T-049 maintainer 정합 검사** — root `scripts/check-docs.py`의 무인자 실행이 root `REVIEW.md`·`REVIEW_ROUND.md`·`.cursor/BUGBOT.md`를 ko heading으로 찾은 프로젝트 소유 절 밖에서 ko 원본과 대조하고, root README locale 표의 tag가 manifest의 `complete` locale이며 상태가 `complete`인지 확인합니다(D-019). `check_locales.read_validated_manifest()`를 추가해 `check_locales()`와 함께 씁니다. 회귀 테스트는 `tests/test_check_docs.py`에 있고 red-green 결과는 PR 본문에 있습니다. root `docs/template/TEMPLATE_GUIDE.md` §3·§5, `DOCS_GUIDE.md` 점검 목록, PROJECT 기능 표를 고쳤습니다. 통합: PR #71.
- [x] **T-048 root README 설치 절 정리** — 2026-10-08 사용자 요청으로 root `README.md`·`README.ko.md`를 더 형식적이고 짧게 고쳤습니다. 설치 절은 사전 요구사항, 다운로드, 선택 확인(지원 locale 표, `list-locales`, attestation), 적용(선택 A `adopt`, B `install`, C `export`) 순서이고, installer 명령의 Windows 블록은 `python`·Windows 경로 안내 한 줄로 합쳤습니다. root README는 artifact가 아니어서 release가 필요 없습니다. 통합: PR #69.
- [x] **T-040 문서·주석 필터 root 시범** — 2026-10-08 평가: 시범 PR 5개(#64~#68)에서 채택은 대부분 문장 다듬기였고, 정확도를 높인 것은 D1 한 건과 규칙 밖의 사실·일관성 확인이었습니다. 사용자 결정으로 문체 필터를 중단하고 `docs/DOC_FILTER.md`를 지웠습니다. 대신 root `AGENTS.md` Communication에 바뀐 줄을 다시 읽어 수치·상태·위치·참조와 문체를 점검하는 규칙 한 줄을 넣었습니다. payload는 바꾸지 않고, 규칙은 root에서 T-047로 더 시범합니다. 상세는 [완료 작업 보관](./TODO_ARCHIVE.md)에 있습니다. 통합: PR #68.
- [x] **T-042 Origin 원격 branch 정리** — 2026-10-08 사용자 승인으로, `main`을 뺀 Origin 원격 branch 66개(`claude/*`·`codex/*`·`cursor/*`)를 지웠습니다. 삭제 직전에 모든 head가 `origin/main`의 조상인지 다시 확인했고, 삭제 뒤 `git ls-remote origin`에는 `refs/heads/main`만 남았습니다. 열린 PR은 없었습니다. PR 없는 원격 작업이라 이 기록은 다음 PR(이 변경)에 담았습니다.
- [x] **T-041 native Windows published 검증** — `v2.5.0`을 사용자가 Windows 10에서 직접 검증했고(PR #66 기록), Buildkite `windows-ci`의 수동 published 검증 step(PR #66)이 실환경에서 통과했습니다. Build #112(`main` `e105412`, `v2.5.0` 변수)는 Origin check에서 success로 조회됩니다. 상세는 [완료 작업 보관](./TODO_ARCHIVE.md)과 [CI.md](./CI.md) §6에 있습니다.
- [x] **T-035 release 신뢰 루트 검토** — 2026-10-08 검토: 재검토 조건(게시 권한 구조 변경, 외부 배포 요구, 표준 라이브러리만으로 검증할 경로)은 모두 충족되지 않았습니다. `v2.0.0`~`v2.5.0`의 모든 release에 GitHub release attestation이 있어 `gh release verify`로 검증했습니다. 이 서명은 GitHub가 공개 시점에 기록한 digest를 증명할 뿐 게시 계정 탈취는 막지 못합니다. 사용자 선택에 따라 root README(영·한)에 `gh release verify-asset` 선택 검증 안내와 그 한계를 추가했습니다. maintainer 독립 서명은 게시 권한 구조가 바뀌거나 외부 배포 요구가 생기면 새 항목으로 제안합니다. 통합: PR #63.
- [x] **T-039 `v2.5.0` locale release** — 준비는 PR #61로 통합됐습니다. 2026-10-07 사용자가 exact source `6d04b97`에 annotated tag와 draft를 만들어 immutable Latest로 공개했고, candidate와 published(`--base-version 2.4.0`) 검증이 통과했습니다. 상세는 [완료 작업 보관](./TODO_ARCHIVE.md)에 있습니다.
- [x] **T-036·T-037·T-038 보고·검증 규범 구현** — D-015~D-017을 en·ko locale과 root 사본의 `AGENTS.md`(보고 형식, 기본값 명시, 지시의 출처, 완료 근거, red-green), `docs/REVIEW.md` §5, `docs/REVIEW_ROUND.md` §1·§4~§7(위임 경계, 원본 재조회, 원장 `확인` 열), `.cursor/BUGBOT.md`에 반영했습니다. PR #59의 인계 C59-B-001(Codex, P3)도 [완료 작업 보관](./TODO_ARCHIVE.md)에서 해소했습니다. 통합: PR #60. R-002의 요청 안내는 T-039 준비에서 보완했습니다(C60-B-001). 공개는 T-039입니다.
- [x] **T-036·T-037·T-038 보고·검증 규범 설계** — Accepted D-015~D-017([설계](./changes/2026-10-07-agent-reporting-and-verification/01-CHANGE.md)). 통합: PR #59. 공개는 T-039입니다.
- [x] **T-034 `v2.4.0` locale release** — 준비는 PR #58로 통합됐습니다. 2026-10-07 사용자가 exact source `4fe3f76`에 annotated tag와 draft를 만들어 immutable Latest로 공개했고, candidate와 published(`--base-version 2.3.3`) 검증이 통과했습니다. 상세는 [완료 작업 보관](./TODO_ARCHIVE.md)에 있습니다.
- [x] **T-033 TODO 완료 이력 보관** — Completed 상세와 통합된 Backlog 행을 [완료 작업 보관](./TODO_ARCHIVE.md)으로 옮기고 이 문서에는 한 줄 목록만 남겼습니다. PR #56의 인계 C56-005(P3: sticky 게시물의 짧은 인용이 head를 버림)를 en·ko·root `REVIEW.md` §7과 설계 R-006에서 해소했습니다. 통합: PR #57.
- [x] **T-030·T-014 기록 시점·리뷰 finding ID 계약 구현** — 통합: PR #56(D-013·D-014). 공개는 T-034.
- [x] **T-030·T-014 기록 시점·리뷰 finding ID 계약 설계**
- [x] **T-032 원격 운영: GitHub `main` 보호·동기화 절차·tag 정책**
- [x] **T-031 CI 검색 도구 gate**
- [x] **T-029 root 검색식 gate 보강 (C50-002·C51-001·C51-002)**
- [x] **T-013 D-009 운영 계약 회귀 방지**
- [x] **T-021 install preflight 순서 설계**
- [x] **T-022 install 대상 불변조건 등록**
- [x] **T-026 문서 상태 중복 정리**
- [x] **T-028 `v2.3.3` 공개와 published 검증**
- [x] **T-027 `v2.3.3` draft candidate 검증과 기록**
- [x] **T-025 `v2.3.3` release 후보 준비**
- [x] **T-024 installer stdout 인코딩 후속**
- [x] **T-020 install onboarding 진단·안내 평가**
- [x] **T-023 release 후보의 verifier·installer 계약 회귀**
- [x] **T-017 Windows junction 경계 검증**
- [x] **T-019 `v2.3.2` 공개 기록과 지원 검증**
- [x] **T-001 다국어 템플릿 source와 선택형 배포 도입**
- [x] **T-002 GitHub Releases 기반 v2.0.0 공개**
- [x] **T-003 프로젝트 전체 분석 skill 이관**
- [x] **T-004 기존 저장소 adoption 계약**
- [x] **T-005 artifact `check-docs.py` 강화 반영**
- [x] **T-006 consumer PR #28 마무리 (외부 저장소 `jaff2836/claude-review-e2e`)**
- [x] **T-007 이미 적용한 저장소의 업그레이드를 위한 `adopt` 분류 개선**
- [x] **T-008 release 검증 절차 스크립트화**
- [x] **T-009 checker·installer 확정 결함 수정**
- [x] **T-010 문서 소유권·skill Metadata·changelog 안내 정리**
- [x] **DFR-001 `v2.2.0` 준비 재검토**
- [x] **T-011 release verifier adoption plan 진단 강화**
- [x] **T-012 release verifier의 remote `main` 객체·history 진단**
- [x] **T-015 Windows release 도구 호환성 수정**
- [x] **T-016 새 프로젝트 `install` 대상 계약 정합화**
- [x] **T-018 `v2.3.2` release 준비**

완료 이력이 길어지면 기존 CHANGELOG 또는 마일스톤별 보관 문서로 연결하고 본문을 복제하지 않습니다.
