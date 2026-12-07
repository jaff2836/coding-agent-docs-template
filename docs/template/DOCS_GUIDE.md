# Maintainer 문서 운영 보충 안내

> 적용 프로젝트의 일반 문서 운영 정본은 locale별
> [영문](../../locales/en/docs/template/DOCS_GUIDE.md)·[한국어](../../locales/ko/docs/template/DOCS_GUIDE.md)
> 가이드입니다. 이 문서는 source 저장소 maintainer에게만 필요한 경계를
> 기록합니다.

## Metadata

- **Status:** Active
- **Template version:** 5.0.0
- **Template source:** https://github.com/jaff2836/coding-agent-docs-template
- **Template revision:** release 검증 시 exact source commit으로 확정
- **Owner:** Chae Sangwon
- **Last reviewed:** 2026-11-30
- **Review cadence:** maintainer 문서 체계 또는 source·artifact 소유권 변경 시

## 1. Maintainer 문서 지도

| 문서 | 책임 |
| ---- | ---- |
| [00-PROJECT.md](../00-PROJECT.md) | 현재 제품 기준, 결정과 상세 설계 인덱스 |
| [DESIGN.md](./DESIGN.md) | 구조·공개 계약 변경의 합의 절차 |
| [02-TODO.md](../02-TODO.md) | 전역 변경·마일스톤·통합 상태 |
| [TODO_ARCHIVE.md](../TODO_ARCHIVE.md) | TODO에서 옮긴 완료 작업의 상세 기록 보관 |
| `docs/changes/<change-ID>/` | 변경별 Intent·Spec과 필요한 PLAN |
| [REVIEW.md](../REVIEW.md) | PR 리뷰 판단 기준 |
| [REVIEW_ROUND.md](../REVIEW_ROUND.md) | 명시적으로 시작한 리뷰 라운드 절차 |
| [CI.md](../CI.md) | runner 불문의 품질 게이트와 연결 확인 |
| [TEMPLATE_GUIDE.md](./TEMPLATE_GUIDE.md) | source·artifact·배포 유지관리 보충 규칙 |
| [CHANGELOG.md](../../CHANGELOG.md) | 공개 완료된 영문 릴리스 이력 |
| [CHANGELOG.ko.md](../../CHANGELOG.ko.md) | 공개 완료된 한국어 릴리스 이력 |
| [REVIEWER_NOTES.md](../../REVIEWER_NOTES.md) | 외부 리뷰어의 관찰 기록과 재요청 명령(영문). artifact 밖에서 release와 따로 고침 |
| [REVIEWER_NOTES.ko.md](../../REVIEWER_NOTES.ko.md) | 같은 기록의 한국어판 |

locale source의 가이드는 artifact 정본입니다. root maintainer 가이드는 locale
본문을 번역·복제하지 않습니다.

root `docs/template/`은 이 저장소가 템플릿을 적용한 결과가 아닙니다. root
skill 사본이 ko payload와 byte 단위로 같아야 해서(D-021, D-024) 같은 경로를 쓰며,
[DESIGN.md](./DESIGN.md), `changes/`의 변경 양식과
[LONG-TERM-DESIGN.md](./LONG-TERM-DESIGN.md)는 ko payload의 사본,
이 문서와 [TEMPLATE_GUIDE.md](./TEMPLATE_GUIDE.md)는 maintainer 보충 문서입니다
(D-023). 그래서 root에는 `CHANGELOG_GUIDE.md`와 `docs/TEMPLATE_RECORD.md`가 없고,
이 두 문서의 Metadata는 maintainer가 채웁니다.

## 2. 식별자와 정보의 정본

- 전역 결정은 PROJECT §8의 `D-nnn`, 전역 작업은 TODO의 `T-nnn`, 변경 내부
  요구·작업은 해당 변경 폴더의 `R-nnn`·`W-nnn` 등으로 구분합니다.
- 병렬 branch가 같은 전역 번호를 사용하면 먼저 통합된 번호를 유지하고 다른
  branch만 재번호합니다. 변경-ID는 재번호하지 않습니다.
- 제품 현재 기준과 결정 위치는 PROJECT, 변경 요청·계약은 변경 문서, 상세
  실행 상태는 PLAN(없으면 TODO 항목), 공개 이력은 CHANGELOG가 소유합니다.
- README는 현재 사용법, TODO·PLAN은 미래 작업을 소유합니다. 같은 체크리스트나
  릴리스 이력을 여러 문서에 복제하지 않습니다.
- 리뷰 finding ID는 `C<PR>-<슬롯>-<nnn>` 형식이며(예: `C57-A-001`), 슬롯은
  [REVIEW_ROUND.md](../REVIEW_ROUND.md) §2.1에 등록된 것만 씁니다. Cursor `A`와 Codex `B`는
  2026-10-01부터 쓰다가 2026-10-29에 중단했고, 같은 날부터 pr-reviewer가 `C`였습니다.
  2026-11-25부터는 pr-reviewer를 대체하는 prview가 같은 역할로 `C`를 이어 씁니다. 중단한
  라벨은 다른 리뷰어에게 다시 주지 않고, 이미 발급한 ID도 고치지 않습니다. 등록되지 않은
  리뷰어의 finding은 `<플랫폼 게시 식별자>/<항목 번호>`로 가리킵니다(D-014). 등록된
  리뷰어라도 게시물에 슬롯 ID를 붙이지 않으면 같은 형식을 쓰고, 덮어쓰는 게시물이면
  `<플랫폼 게시 식별자>@<head 12자리>/<항목 번호>`로 씁니다([REVIEW_ROUND.md](../REVIEW_ROUND.md) §7). pr-reviewer는
  슬롯 ID를 붙이지 않고 head마다 note를 따로 남겼으므로 `<GitLab note id>/<항목 번호>`로 씁니다.
  prview도 슬롯 ID를 붙이지 않습니다. MR !11까지는 요약 note 하나를 덮어써 요약의 지적을
  `<GitLab note id>@<head 12자리>/<항목 번호>`로 썼고, MR !12부터는 head마다 요약 note를
  따로 남기므로 `<GitLab note id>/<항목 번호>`로 씁니다. 이미 발급한
  `@<head 12자리>` ID는 고치지 않습니다.

## 3. 실행·통합·인계

- 설계 승인, branch 구현·검증, PR 통합, release 공개와 consumer 지원 검증을
  별도 상태로 기록합니다.
- PLAN 완료는 해당 branch의 구현·검증 완료입니다. 전역 TODO 완료는 지정한
  integration target에 실제 반영됐는지도 확인합니다.
- 문서 작성이나 check 완료는 commit·push·merge·배포 권한을 만들지 않습니다.
- 다른 branch가 먼저 통합됐으면 파일 충돌뿐 아니라 공유 계약과 검증 전제를
  대조합니다. 관련 없는 사용자 변경을 덮어쓰지 않습니다.
- 리뷰 라운드 통과 후 tracked head는 동결하고, 후속 기록은 다음 관련 작업의
  인계 절차에 따라 반영합니다.
- 기록 시점은 locale `DOCS_GUIDE.md`의 로컬 Git과 병렬 브랜치 절을 따릅니다(D-013).
  이 저장소의 통합 대상은 GitLab `main`입니다([TEMPLATE_GUIDE.md](./TEMPLATE_GUIDE.md) §5).
  GitHub `main` 동기화와 release 공개는 통합 뒤 사건이므로, 끝난 뒤 해당 작업이
  기록합니다.
- MR의 CI build·리뷰 판정·merge SHA는 GitLab MR을 원장으로 두고, TODO에는 MR
  참조(`MR !N`)만 둡니다. 2026-10-28 전 기록의 `PR #N`은 Origin PR입니다.

## 4. Root와 locale 가이드 소유권

- locale `TEMPLATE_GUIDE.md`와 `DOCS_GUIDE.md`는 적용 프로젝트가 읽는 정본이며
  en·ko 의미 parity를 유지합니다.
- locale `CHANGELOG_GUIDE.md`는 적용 프로젝트의 선택형 release note 규칙을
  소유합니다. 실제 changelog는 프로젝트 소유이므로 artifact inventory에
  포함하지 않습니다.
- root의 두 guide는 maintainer 전용 addendum입니다. locale의 적용 절차,
  checklist 또는 version history를 root에 수동 복제하지 않습니다.
- `Template version`은 두 root guide와 각 locale의 두 guide에서 release 대상
  version을 맞춥니다. exact source revision은 release gate에서 검증합니다.
- 문서 Metadata는 그 문서의 상태·책임만 나타냅니다. 독립적으로 배포되는
  runtime skill에는 프로젝트별 Owner·검토일 placeholder를 넣지 않습니다.

## 5. Maintainer 체크리스트

- [ ] 사용자 승인 범위와 관련 change 문서·TODO만 갱신했다.
- [ ] manifest inventory와 adoption policy가 모든 locale에 닫혀 있다.
- [ ] en·ko 가이드 의미와 skill 사본 byte identity를 확인했다.
- [ ] 무인자 source 문서 검사로 root↔ko `project-analysis`·`bugfix`·`refactor`·
  `pr-review`의 사본 네 개씩, root 리뷰 사본 세 개, README locale 표를 확인했다.
- [ ] root maintainer 문서가 locale 적용 안내를 복제하지 않는다.
- [ ] README·CHANGELOG·TODO/PLAN의 현재·과거·미래 경계를 유지했다.
- [ ] `python3 scripts/check-docs.py`와 checker 회귀 테스트를 통과했다.
- [ ] `python3 scripts/check-locales.py --require-stable`을 통과했다.
- [ ] en·ko artifact를 export하고 artifact 자체 checker·tests를 실행했다.
- [ ] release라면 clean exact commit의 candidate·published gate와 asset
  provenance를 각각 확인했다.

문서 이동·이름 변경 시 들어오는 링크와 코드·테스트·도구 참조를 함께
갱신합니다. source revision 비교와 비파괴 이관은
[TEMPLATE_GUIDE.md](./TEMPLATE_GUIDE.md) §5를 따릅니다.
source CLI·LF 범위와 공개 준비 entry의 예외는 같은 안내의 §3·§6을 따릅니다.
