# 변경: root의 ko 템플릿 자기 적용(`--skills none`)

## Metadata

- **Change ID:** `2026-12-09-root-self-adoption`
- **Status:** Accepted
- **Originator:** Chae Sangwon
- **Source:** 2026-12-09 대화. 사용자 요청 "현재 프로젝트에 프로젝트 템플릿을 재귀적으로 설치하되 기존에 존재하는 스킬들을 삭제하고 템플릿 설치 시 스킬을 설치하지 않게(none) 해 줘. 문서 위치를 현재 프로젝트 템플릿에 맞게 위치를 옮겨 줘."
- **Parent:** [제품 기준](../../00-PROJECT.md) §5의 root maintenance plane과 source 문서 검사, D-009(root maintainer addendum), D-019(root 리뷰 사본 대조), D-021·D-024(root skill 사본), D-023(템플릿 소유 폴더), D-034(`--skills`)
- **Decision:** PROJECT §8의 D-039
- **Approval:** Chae Sangwon, 2026-12-09 대화. 위 요청으로 자기 적용, root skill 삭제, `--skills none`을 정했고, 두 선택 질문에 maintainer 보충 안내 위치는 "docs/MAINTAINER.md 하나", 적용 기준은 "ko source HEAD"(무인자 검사기가 root skill 대조 대신 root `docs/template/`↔ko source 대조를 한다는 설명 포함)를 골랐습니다. 이어서 ".claude, .cursor, .omp 프로젝트 root에서 제거해 줘."로 root의 도구 전용 파일도 지우기로 했습니다.
- **Execution:** [전역 TODO](../../02-TODO.md)의 T-096

## 1. Intent

### 1.1 문제

- root는 템플릿 적용 결과가 아니라고 정해 두었습니다(D-023의 root 설명). 그래서 skill 여섯 개의 `.agents`·`.claude` 사본 12개를 ko payload와 byte 단위로 맞추고(D-021, D-024), `docs/template/`에는 ko 사본(`DESIGN.md`, 변경 양식, 장기 설계 양식)과 maintainer 보충 안내(`DOCS_GUIDE.md`, `TEMPLATE_GUIDE.md`)를 섞어 두었습니다. `CHANGELOG_GUIDE.md`, `tools/`, `docs/TEMPLATE_RECORD.md`는 없었습니다.
- 같은 skill을 Claude Code plugin으로도 등록해 쓰므로 root 사본은 중복입니다(D-034 §1.1의 관찰과 같습니다).
- 적용 저장소와 같은 경로의 `docs/template/` 문서가 root에서는 다른 문서여서, 같은 이름을 읽어도 내용이 달랐습니다.

### 1.2 기대 결과

- root가 ko locale을 `--skills none`으로 적용한 저장소가 됩니다. 번들 skill 사본이 없고, `docs/template/`이 ko artifact와 같고, 적용 기록이 있습니다.
- maintainer 보충 규칙은 템플릿 소유 폴더 밖의 한 문서에 있습니다.
- artifact와 release는 바뀌지 않습니다.

### 1.3 범위와 비범위

- 범위: root skill 16개와 도구 전용 파일(`.cursor/BUGBOT.md`, `.omp/WATCHDOG.md`) 삭제, root `docs/template/`과 `docs/TEMPLATE_RECORD.md`, `docs/MAINTAINER.md`, 무인자 `scripts/check-docs.py`의 대조 대상, `scripts/check_locales.py`의 root 검색 안내 경로, 테스트 fixture, 옛 root 보충 안내를 가리키던 참조, PROJECT·TODO 기록.
- 비범위: `locales/`·`template/` payload, manifest, installer, release 형식, root `merge` 정책 문서(`AGENTS.md`, `docs/REVIEW.md` 등)의 내용 병합, 사용자 도구의 skill 등록.

### 1.4 제약

- `adopt`는 대상 저장소를 고치지 않으므로 plan을 보고 손으로 병합합니다. 2026-12-09 `adopt --version latest --locale ko --skills none`의 plan은 `missing` 4개, `identical` 8개, `merge` 11개, `decision` 1개, 걸러낸 skill 16개였고, `v6.0.0` ko artifact는 `main` `2b1857c`의 ko export와 byte 단위로 같았습니다.
- `scripts/check-docs.py`와 `tests/test_check_docs.py`는 artifact에서 `copy` 정책이지만 root 판은 maintainer wrapper와 그 테스트라 artifact 판으로 바꾸지 않습니다.

### 1.5 미해결 질문

없음.

## 2. Spec

### 2.1 요구사항과 시나리오

| 요구사항 ID | 요구사항 | 상황·입력 | 관찰 가능한 결과 | 검증 방법 |
|---|---|---|---|---|
| R-001 | root에 번들 skill 파일이 없다 | root `.agents/skills/`, `.claude/skills/` | 추적 파일 0개. 무인자 검사가 `Bundled skills omitted (allowed): 6 skills`를 출력하고 skill 폴더로 가는 링크를 note로만 센다 | `git ls-files .agents .claude`, `python3 scripts/check-docs.py` |
| R-002 | root `docs/template/`은 같은 commit의 `locales/ko/docs/template/`과 파일 목록·byte가 같다 | 한쪽 파일 수정, 한쪽에만 파일 추가, 폴더 없음·symlink, 읽기 실패, 저장소 밖 symlink | 무인자 검사가 경로를 밝혀 실패한다 | `tests/test_check_docs.py`의 `MaintainerCheckDocsTests`, 검사를 잠시 끈 red-green |
| R-003 | maintainer 보충 안내는 `docs/MAINTAINER.md` 하나다 | 옛 root `docs/template/TEMPLATE_GUIDE.md` §1~§6과 `DOCS_GUIDE.md` | 옛 TEMPLATE_GUIDE의 절 번호를 그대로 두고, 옛 DOCS_GUIDE의 지도는 §1, 식별자는 §7, 실행·통합은 §8, 체크리스트는 §9에 둔다. placeholder 검색은 §3에서 locale 가이드로 위임한다 | `python3 scripts/check-locales.py --require-stable`, `tests/test_check_locales.py` |
| R-004 | 적용 기록이 있다 | `docs/TEMPLATE_RECORD.md` | 처음 적용한 기준(`v6.0.0`, `9aca2c4`), source를 따르는 규칙, `--skills none`, 유지한 프로젝트 판이 적혀 있다 | 대조 |
| R-005 | 옛 root 보충 안내를 가리키던 참조가 뜻대로 새 위치를 가리킨다 | README·AGENTS·CI·TODO·보관 기록의 링크와 절 번호 | 링크와 절 번호 참조가 모두 맞는다. 과거 기록은 당시 이름을 두고 현 위치를 덧붙인다 | `python3 scripts/check-docs.py` |
| R-006 | artifact와 release는 바뀌지 않는다 | 구현 diff | `locales/`·`template/`에 diff가 없다 | `git diff origin/main -- locales template`, 전체 테스트 |
| R-007 | root 도구 전용 폴더에 추적 파일이 없다 | root `.claude/`, `.cursor/`, `.omp/` | 세 폴더에 추적 파일이 없고, 무인자 검사의 root 리뷰 사본 대조는 `docs/REVIEW.md`·`docs/REVIEW_ROUND.md`만 본다 | `git ls-files .claude .cursor .omp`, `MaintainerCheckDocsTests` |

### 2.2 대안과 선택 이유

| 대안 | 판단 |
|---|---|
| 보충 안내를 `docs/maintainer/`에 두 파일로 | 링크 깊이가 같아 수정이 적지만 사용자가 한 문서를 골랐습니다 |
| 보충 안내를 `docs/MAINTAINER.md` 하나로 | 선택. 옛 TEMPLATE_GUIDE의 절 번호를 유지해 참조 변경을 줄입니다 |
| 보충 안내를 PROJECT·AGENTS로 나눠 흡수 | 기각. 재작성 범위가 가장 큽니다 |
| root가 공개 release를 따름 | 기각. 공개 전 절차 변경이 root에 늦게 반영되고, HEAD 기준인 D-019 대조와 기준이 갈립니다 |
| root가 ko source HEAD를 따름 | 선택. 지금까지 root 사본을 통합 즉시 맞춘 방식과 같습니다 |
| 보충 안내를 `docs/template/`에 그대로 둠 | 기각. 템플릿 소유 폴더는 artifact와 같아야 합니다(D-023) |

### 2.3 설계와 계약

- 무인자 `scripts/check-docs.py`는 root skill 사본 대조(D-024)를 빼고 root `docs/template/`과 `locales/ko/docs/template/`을 대조합니다. 한쪽에만 있는 파일, 내용 차이, 읽기 실패, 저장소 밖 경로, symlink인 폴더는 실패입니다. root 리뷰 사본 대조(D-019)는 root에 `.cursor/BUGBOT.md`가 없으므로 `docs/REVIEW.md`·`docs/REVIEW_ROUND.md`만 봅니다. README locale 표 검사는 그대로입니다.
- `scripts/check_locales.py`의 root 검색 안내 검사는 `docs/MAINTAINER.md` §3을 읽고 `../locales/<tag>/docs/template/DOCS_GUIDE.md`로의 위임을 확인합니다.
- ko `docs/template/`을 고치는 MR은 root `docs/template/`도 같은 commit에서 맞춥니다. root에는 skill 사본이 없으므로 ko skill 변경은 root에 옮길 것이 없습니다.
- locale 안 `.agents`↔`.claude` 사본 일치는 `scripts/check_locales.py`가 계속 검사합니다.

### 2.4 상위 설계에 미치는 영향

- D-024: 대체합니다.
- D-021: root 사본 규칙만 대체합니다. 번들 구성과 self-contained skill 계약은 그대로입니다.
- D-023: root도 같은 경로를 쓴다는 규칙은 그대로이고, root `docs/template/`이 이제 ko 판 그대로입니다.
- D-009: root maintainer addendum은 유지하되 위치가 `docs/MAINTAINER.md`로 바뀝니다.
- D-019: root 리뷰 사본 대조에서 `.cursor/BUGBOT.md`가 빠집니다.
- D-034: 바뀌지 않습니다.

### 2.5 위험·호환성·rollback

- root에서 Codex·Cursor·OMP는 프로젝트 skill을 읽지 못합니다. 쓰려면 각 도구에 등록합니다. 2026-12-09 Claude Code에는 여섯 skill 모두 plugin으로 등록돼 있었습니다.
- 적용 저장소와 release에는 영향이 없습니다.
- rollback: 이 변경의 MR을 되돌립니다.

### 2.6 완료 조건

- 구현 완료: R-001~R-007의 검사가 통과하고, R-002는 검사를 잠시 끄면 실패하는 것을 확인합니다. `python3 -m unittest discover -s tests -v`, `python3 scripts/check-docs.py`, `python3 scripts/check-locales.py --require-stable`을 마지막 변경 뒤에 실행합니다.
- 통합 완료: GitLab `main`에 MR이 merge되고 GitHub `main`에 fast-forward됩니다.

## 3. 변경 기록

- 2026-12-09: 사용자 요청과 두 선택으로 작성하고 구현했습니다.
- 2026-12-09: 사용자 요청으로 root 도구 전용 파일을 지우고 R-007을 더했습니다.
