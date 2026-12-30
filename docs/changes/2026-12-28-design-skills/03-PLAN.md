# 변경 실행 계획: 설계 문서 스킬 개편과 선택 스킬

## Metadata

- **Change ID:** 2026-12-28-design-skills
- **Spec:** [02-SPEC.md](./02-SPEC.md) (Accepted)
- **Global task:** [02-TODO.md](../../02-TODO.md)의 T-112, T-113, T-114, T-115, T-116
- **Owner:** Chae Sangwon
- **Baseline:** `main` `49853ea`
- **Integration target:** GitLab `main`
- **Scope:** 스킬 payload, `docs/template/`, `optional-skills/`, 검사기, packager와 관련 테스트

## 1. 구현 순서와 의존성

W-002(이름 변경)와 W-003(내용 확장)을 나눠, 기계적인 변경과 행동 변경을 따로 리뷰합니다. W-005는 W-004가 만든 선택 스킬 검사와 packaging을 씁니다. 공개 release는 모두 통합한 뒤 별도 작업으로 등록합니다.

## 2. 작업 체크리스트

- [x] **W-001 레퍼런스 링크 모음**
  - 범위·변경 파일: `docs/VISUAL_REFERENCES.md`
  - 대응 요구사항·상위 완료 조건: SPEC §3.4
  - 선행조건: 없음
  - 검증 방법: 문서 검사, 링크 응답 확인
  - 결과·근거: §3
- [x] **W-002 이름 변경** (T-112)
  - 범위·변경 파일: en·ko 스킬 폴더, 절차 문서, 이를 가리키는 payload·root 문서, manifest, 두 검사기, packager, 테스트
  - 대응 요구사항·상위 완료 조건: R-001, R-003, R-005
  - 선행조건: SPEC 승인
  - 검증 방법: 전체 테스트, locale·문서 검사, artifact 안의 옛 이름 검색
  - 결과·근거: §3. 통합: MR !58
- [x] **W-003 새 설계 절차** (T-112)
  - 범위·변경 파일: 절차 문서 §1~§3, `design-docs` 본문과 대체 절차, PROJECT 양식의 Target Architecture 절, `AGENTS.md`, fixture와 정본 hash
  - 대응 요구사항·상위 완료 조건: R-002, R-003, R-004
  - 선행조건: W-002
  - 검증 방법: fixture red-green, 새 설계·변경·승인된 구현 세 상황의 행동 시험
  - 결과·근거: §3. 통합: MR !59
- [x] **W-004 선택 스킬 배포와 `visual-design`** (T-113)
  - 범위·변경 파일: `optional-skills/`, `scripts/check_locales.py`, `scripts/check-docs.py`, `scripts/package_release.py`, 테스트, README와 MAINTAINER
  - 대응 요구사항·상위 완료 조건: R-006~R-010. R-006~R-008은 이 단계에 있는 `visual-design`만 확인
  - 선행조건: W-002
  - 검증 방법: 검사 규칙 red-green, 재현 가능한 packaging, `claude plugin validate`, 방향·진단·기록 행동 시험
  - 결과·근거: §3. 통합: MR !60
- [x] **W-005 `game-quality` 편입** (T-114)
  - 범위·변경 파일: `optional-skills/<locale>/game-quality/`, fixture, 묶음 README
  - 대응 요구사항·상위 완료 조건: R-011과, 두 선택 스킬을 함께 넣은 상태의 R-006~R-008
  - 선행조건: W-004
  - 검증 방법: installer·package 테스트에서 두 스킬 확인, 등록된 판과 절차 대조, 레퍼런스 출처 재확인, 행동 시험
  - 결과·근거: §3. 통합: MR !61
- [x] **W-006 업그레이드 확인**
  - 범위·변경 파일: `v7.0.0` 적용 저장소의 시험 사본, `TEMPLATE_GUIDE.md`의 업그레이드 절차
  - 대응 요구사항·상위 완료 조건: SPEC §5
  - 선행조건: W-002, W-003
  - 검증 방법: SPEC §5의 순서를 수행한 뒤 문서 검사
  - 결과·근거: §3. 통합: MR !61
- [x] **W-007 `game-quality` 보강** (T-115)
  - 범위·변경 파일: `optional-skills/<locale>/game-quality/`, `scripts/check_locales.py`의 reference 목록
  - 대응 요구사항·상위 완료 조건: R-011, SPEC §3.5
  - 선행조건: W-005. 기준은 `main` `e6a679b`
  - 검증 방법: 전체 테스트, 문서·locale 검사, `claude plugin validate`, 레퍼런스와 사례의 출처 대조, 보드게임과 액션 게임 행동 시험
  - 결과·근거: §3. 통합: MR !62
- [ ] **W-008 `visual-design` 보강** (T-116)
  - 범위·변경 파일: `optional-skills/<locale>/visual-design/`, `scripts/check_locales.py`의 reference 목록, `docs/VISUAL_REFERENCES.md`
  - 대응 요구사항·상위 완료 조건: SPEC §3.4. 범위, 작업 세 가지, 쓰는 파일, fixture는 유지
  - 선행조건: W-004. 기준은 `main` `559eb90`
  - 검증 방법: 전체 테스트, 문서·locale 검사, 바뀐 방향·진단 절차의 행동 시험
  - 결과·근거: §3. 정적 검사는 통과했고 행동 시험이 남아 있음. 통합: MR !64

## 3. 검증 기록

| 대상 작업·요구사항 | 확인한 revision 또는 작업 트리 범위 | 실행한 검사 | 결과·남은 한계 |
|---|---|---|---|
| SPEC §5 호환성 표 | `49853ea`의 ko artifact 임시 사본 | 문서 이름을 바꾼 뒤 artifact 검사기 실행 | 표와 같음. 스킬 폴더 이름 변경은 시험하지 않음 |
| W-001 | 2026-12-28 작업 트리 | 링크 30개 HTTP 요청 | 26개 200. Dribbble(202), Design Spells·designmd.supply·TypeUI(429)는 자동 요청이 제한돼 이 검사로 확인하지 못함. 내용 확인의 한계는 레퍼런스 문서의 「확인 한계와 제외」 절 |
| W-002 | `f671d47` 위의 이름 변경에 리뷰 지적 수정까지 합친 작업 트리 | `python3 -m unittest`로 `tests/` 전체를 모듈별로 나눠 실행, `python3 scripts/check-docs.py`, `python3 scripts/check-locales.py --require-stable`. 옛 문서 경로와 옛 스킬 폴더의 부재 검사는 `f671d47` source에서 각각 실패 | 367개 통과(skip 3), 검사 통과. 이 실행 뒤 바뀐 것은 이 표뿐임. 이후 리뷰 지적(새 경로 충돌, 옮길 파일의 범위, 앵커, 앱 안내)을 고칠 때마다 같은 검사를 다시 실행해 같은 결과를 확인했고, 앱 안내 검사는 옛 안내문에서 실패함. 적용 저장소 업그레이드는 W-006에서 확인 |
| W-003 | `7c651df`를 합치고 리뷰 지적까지 고친 작업 트리 | 전체 테스트, `python3 scripts/check-docs.py`, `python3 scripts/check-locales.py --require-stable`. 이 작업 트리에서 export한 en·ko artifact로 `claude -p` 행동 시험 여덟 건. 초안 예외 fixture와 YAML 스칼라 검사는 규칙을 되돌리면 실패 | 369개 통과(skip 3), 검사 통과. 새 제품(en·ko): PROJECT만 `Draft`·`Proposed`·미합의 표시로 작성. 초안 이어 쓰기(en·ko): 새 문서를 만들지 않고 그 초안을 고쳤으며 문서 상태는 `Draft` 유지. 기존 설계 변경(en·ko): 변경 폴더에 `Draft`, 결정은 `Proposed`, 코드 변경 없음. 승인된 구현(en·ko): 새 설계 문서와 재승인 요구 없이 구현. 시험 세션은 Python 실행 권한이 없어 검사를 돌리지 못했다고 보고함. 그 뒤 리뷰 지적에 따라 미합의 표시를 처음 쓸 때 두고 개별 선택도 `Proposed`로 두게 고침. 의도만 쓴 세션 뒤에 이어 쓰는 시험(en·ko 두 세션씩)에서 표시가 첫 세션부터 있고 고른 체크인 방식은 둘 다 `Proposed`였으며, 전체 테스트와 검사를 다시 통과함. 나머지 여덟 건은 이 수정 뒤 반복하지 않음. 이어서 새 제품의 적용 조건을 "합의한 설계가 없음"으로 고치고 `refactor`가 미합의 목표 구조를 합의로 읽지 않게 함. 이 수정 뒤 전체 테스트와 검사를 통과했고, 도입 절차만 마친 저장소의 새 제품 요청(en·ko)은 PROJECT에만 초안을 썼으며 미합의 초안이 있는 저장소의 `refactor`(ko)는 초안을 합의된 구조로 보지 않음. 마지막으로 이미 구현된 제품을 새 제품에서 빼고 전체 테스트와 검사를 다시 통과함. 구조를 적지 않은 기존 제품(en·ko)은 변경 폴더에 설계를 쓰고, 구현이 없는 저장소(ko)는 PROJECT에만 초안을 씀. Codex·Grok Build·OMP는 시험하지 않음 |
| W-004 (R-006~R-010) | W-003 branch(`6545788`)를 합치고 리뷰 지적까지 고친 작업 트리 | 전체 테스트, 문서·locale 검사, en·ko `visual-design` ZIP의 `claude plugin validate`, `claude -p` 행동 시험 열 건(en·ko 각각 진단, 기록, 방향, 시스템 설계용 `DESIGN.md`가 있는 기록과 진단). 검사 호출, 묶음 추가, 문서 검사 제외, 크기 한도, 태그 검증을 각각 빼거나 artifact에 선택 스킬을 섞으면 해당 테스트가 실패 | 374개 통과(skip 3), 문서·locale·plugin 형식 검사 통과. 그 뒤 대체 경로의 보존 규칙, 등록 안내, 점검표의 WCAG 예외와 조건(W3C 원문과 대조)을 고치고 `9ff84ce`에서 전체 테스트와 검사를 다시 통과함(행동 시험은 반복하지 않음). 진단은 보고서 하나만 쓰고, 시스템 설계용 `DESIGN.md`는 기준에서 뺌. 기록은 `DESIGN.md`만 씀. 방향은 안 세 개를 제안하고 파일을 쓰지 않았으며 화면 복제 요청을 원리만 쓰는 것으로 바꿈. 기록할 때 시스템 설계용 `DESIGN.md`가 있으면 그대로 두고 다른 경로를 물음. ko의 진단, 기록, 방향과 `DESIGN.md`가 있는 기록은 진단 점검표를 고치기 전(`1736ff8`)에 시험함. 브라우저가 없어 모두 코드만 확인함. 앱 등록, 개인 스킬 경로 설치, Codex·Grok Build·OMP, 공식 `lint`는 시험하지 않음 |
| W-005 (R-006~R-008, R-011) | 검사는 `be4577c`(본문을 바꾼 마지막 commit, W-004 branch의 `7833cbf` 포함). 행동 시험은 그보다 앞선 본문 | 전체 테스트, 문서·locale 검사, en·ko 선택 스킬 ZIP의 `claude plugin validate`, 레퍼런스 링크와 서술 대조, 등록된 판과 줄 단위 대조, `claude -p` 행동 시험 다섯 건. reference를 지우거나 링크를 빼면 locale 검사가 실패 | `be4577c`에서 374개 통과(skip 3), 문서·locale·plugin 형식 검사 통과. 이 commit 뒤에는 이 문서만 바뀜. 행동 시험 1~3(ko 코드, 기존 제안서가 있는 en 코드, ko 기획 단계): 제안서 하나만 새로 쓰고 코드를 바꾸지 않았으며, 현재 방향 유지안과 난이도 곡선이 들어가고 이름이 겹친 기존 제안서는 보존됨. 게임 실행 권한이 없어 수치는 손계산. 행동 시험 4~5(분석 기준의 판정 순서를 고친 본문): 기획서만 있는 Git 저장소(ko)는 기획 단계로 판정함. tag를 지정한 요청(en)은 그 commit을 기준으로 분석했으나, 세션이 분석용 worktree에 접근할 권한이 없어 제안서를 원래 폴더에 쓰고 그 사실을 알림. 행동 시험을 하지 않은 수정: Git LFS 내려받기 방지(git-lfs 문서로만 확인), 필러 필터, 미합의 표시의 형식, 계획 출처, 장기 설계 문서의 정의, 앱 README 문구. 등록된 판과 비교해 다섯 assertion은 같음. 의도해서 바꾼 행동은 설계 절차와 장기 설계의 새 경로, 이름이 다시 겹친 제안서의 번호, Status에 따른 설계 문서 구분, 지정한 ref의 분석 방법, 기획 단계의 판정 순서, 기준을 받는 `git fetch` 허용과 위의 수정들임. 앱 등록과 Codex·Grok Build·OMP는 시험하지 않음 |
| W-006 (SPEC §5) | `v7.0.0` tag에서 만든 en·ko artifact에 프로젝트 문서, 고친 스킬, 추가한 reference, 루트 `DESIGN.md`(ko)를 넣은 임시 사본. 새 payload는 `9d48a73` | `TEMPLATE_GUIDE.md`의 업그레이드 순서를 수행한 뒤 artifact의 문서 검사와 테스트 | 두 언어 모두 통과하고 프로젝트 파일과 고친 내용이 남음. 옛 이름은 업그레이드 안내·이력·검사기 주석에만 남음. 새 release가 없어 `adopt --base-version` report와 `--skills` 일부 제외 상태는 확인하지 못함 |
| W-007 (R-011, SPEC §3.5) | `e6a679b` 위의 T-115 작업 트리. 행동 시험은 `해당 없음`의 정의와 `difficulty.md`의 문단 순서를 고치기 전 본문 | 전체 테스트, 문서·locale 검사, en·ko `game-quality` ZIP의 `claude plugin validate`, 레퍼런스와 사례의 출처 대조, `claude -p` 행동 시험 두 건. 새 reference를 등록하지 않은 상태에서 locale 검사가 실패 | 374개 통과(skip 3), 문서·locale·plugin 형식 검사 통과. 실제 보드게임 저장소의 사본(ko)과 액션 게임 시험 코드(en) 모두 제안서 하나만 쓰고 코드를 바꾸지 않음. 장르별 기준과 여덟 축을 적용하고 실행하지 않은 축은 `미검증`으로 두었으며, 보드게임은 없는 스테이지 대신 판 수를 축으로 씀. 보드게임 시험이 아직 만들지 않은 소리를 `해당 없음`으로 적어 `미구현` 상태를 나눴고, 리뷰 지적에 따라 장르 표의 덜 볼 것과 주의할 점을 다른 열로 나눔. 두 수정 뒤 전체 테스트와 검사를 다시 통과했고 행동 시험은 반복하지 않음. 시험 세션의 권한 제한으로 게임을 실행하지 못했고 보드게임 시험은 레퍼런스 링크도 다시 열지 못해 그 사실을 제안서에 밝힘. 일부 발표와 논문은 소개, 초록 또는 앞부분만 확인했으며 해당 행에 적음. 앱 등록과 Codex·Grok Build·OMP는 시험하지 않음 |
| W-008 (SPEC §3.4) | `559eb90` 위의 T-116·T-117 작업 트리. 이 상태를 그대로 commit한 것이 `67b6d35`(MR !64) | 전체 테스트, `python3 scripts/check-docs.py`, `python3 scripts/check-locales.py --require-stable` | 374개 통과(skip 3), 문서·locale 검사 통과. 바뀐 스킬을 호출하는 행동 시험은 하지 않았고, W-004의 행동 시험은 보강 전 본문의 결과임. 새 링크 일부는 첫 화면이나 목차만 확인했으며 범위는 레퍼런스 문서 §7에 있음. 선택 스킬 ZIP의 `claude plugin validate`는 다시 실행하지 않음 |

## 4. 변경·재검증 기록

- 2026-12-28: 초안 작성.

## 5. 인계

- T-112~T-115를 `main`에 통합했고 전역 TODO와 PROJECT를 갱신했습니다. 공개 release는 2026-12-30 T-124 `v8.0.0`으로 했습니다.
- T-116(W-008)은 MR !64로 `main`에 통합했으며 바뀐 방향·진단 절차의 행동 시험이 남아 있습니다.
- MR !64 리뷰에서 고치지 않고 넘긴 선택 스킬 항목(전역 T-118):
  - `4598458639/2`(P2·blocking, confidence 0.94, 유효): `game-quality`의 `analysis.md`와 `cases.md`는 원문을 열지 못했을 때만 작성 주체 미확인 소개문의 인용을 제한하므로, 일부만 열어도 제한이 풀립니다. 확인 범위를 적는 규칙은 있습니다. 완료 조건: en·ko가 해당 주장을 뒷받침하는 구간을 확인했는지를 기준으로 삼습니다.
  - `4598335879/2`(P2·blocking, confidence 0.94, 닫음): `cases.md`에서 영상·발표 소개만 확인한 행이 `primary`입니다. 2026-12-30 사용자가 정의 유지로 정했습니다. `primary`는 자료를 누가 냈는지를 뜻하고, 소개만 확인한 자료의 사용 제한은 별도 규칙이 맡습니다. 고칠 것은 없습니다.
  - `4598267756/2`(P3, confidence 0.97, 유효): `docs/VISUAL_REFERENCES.md`가 WCAG 2.2와 ARIA APG를 한 `표준` 행에 둡니다. 완료 조건: 기준과 권장 패턴을 다른 행으로 나눕니다.
  - 리뷰 밖에서 확인: `game-quality`의 `references/workflow.md`는 `git lfs checkout`, `미확인` 판정, 판단 기준 ref가 없는 이전 LFS 절차이며, `git worktree add`가 실패할 때 멈추는 규칙도 없습니다. 완료 조건: `bugfix`·`refactor`의 절차와 맞출지 정하고 en·ko를 함께 고칩니다.
- 이름을 바꾼 파일이 있어 major(`v8.0.0`)로 공개했습니다. 공개 기록은 아래 §6에 있습니다.
- root `README.md`·`README.ko.md`는 공개된 `latest`를 설명하므로 `v8.0.0` 공개 뒤 `design-docs`와 선택 skill ZIP 안내로 바꿨습니다.

## 6. 공개 기록

- 2026-12-30: T-124 `v8.0.0`(exact source `8b467fd8d3ac50c7fb2ecab938d2e1ceba5f4b76`)로 공개했습니다. candidate(`--base-version 7.0.0`)와 로컬 clean clone, Buildkite Linux Build #445·Windows Build #465의 published 검증, 업그레이드 안내 수동 적용(en·ko × `--skills` all·agents·none)이 통과했습니다. 앱 ZIP에는 선택 skill ZIP 두 개가 더해졌고, root README의 skill 이름과 앱 안내를 갱신했습니다. P3 릴리스 노트 정정은 MR !69에서 반영했고 `game-quality` LFS 절차는 T-118에 남겼습니다.
