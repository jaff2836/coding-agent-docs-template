# 변경 실행 계획: 설계 문서 스킬 개편과 선택 스킬

## Metadata

- **Change ID:** 2026-12-28-design-skills
- **Spec:** [02-SPEC.md](./02-SPEC.md) (Accepted)
- **Global task:** [02-TODO.md](../../02-TODO.md)의 T-112, T-113, T-114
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
  - 결과·근거: §3. 통합은 확인 전
- [x] **W-003 새 설계 절차** (T-112)
  - 범위·변경 파일: 절차 문서 §1~§3, `design-docs` 본문과 대체 절차, PROJECT 양식의 Target Architecture 절, `AGENTS.md`, fixture와 정본 hash
  - 대응 요구사항·상위 완료 조건: R-002, R-003, R-004
  - 선행조건: W-002
  - 검증 방법: fixture red-green, 새 설계·변경·승인된 구현 세 상황의 행동 시험
  - 결과·근거: §3. 통합은 확인 전
- [x] **W-004 선택 스킬 배포와 `visual-design`** (T-113)
  - 범위·변경 파일: `optional-skills/`, `scripts/check_locales.py`, `scripts/check-docs.py`, `scripts/package_release.py`, 테스트, README와 MAINTAINER
  - 대응 요구사항·상위 완료 조건: R-006~R-010. R-006~R-008은 이 단계에 있는 `visual-design`만 확인
  - 선행조건: W-002
  - 검증 방법: 검사 규칙 red-green, 재현 가능한 packaging, `claude plugin validate`, 방향·진단·기록 행동 시험
  - 결과·근거: §3. 통합은 확인 전
- [ ] **W-005 `game-quality` 편입** (T-114)
  - 범위·변경 파일: `optional-skills/<locale>/game-quality/`, fixture, 묶음 README
  - 대응 요구사항·상위 완료 조건: R-011과, 두 선택 스킬을 함께 넣은 상태의 R-006~R-008
  - 선행조건: W-004
  - 검증 방법: installer·package 테스트에서 두 스킬 확인, 등록된 판과 절차 대조, 레퍼런스 출처 재확인, 행동 시험
  - 결과·근거:
- [ ] **W-006 업그레이드 확인**
  - 범위·변경 파일: `v7.0.0` 적용 저장소의 시험 사본, `TEMPLATE_GUIDE.md`의 업그레이드 절차
  - 대응 요구사항·상위 완료 조건: SPEC §5
  - 선행조건: W-002, W-003
  - 검증 방법: SPEC §5의 순서를 수행한 뒤 문서 검사
  - 결과·근거:

## 3. 검증 기록

| 대상 작업·요구사항 | 확인한 revision 또는 작업 트리 범위 | 실행한 검사 | 결과·남은 한계 |
|---|---|---|---|
| SPEC §5 호환성 표 | `49853ea`의 ko artifact 임시 사본 | 문서 이름을 바꾼 뒤 artifact 검사기 실행 | 표와 같음. 스킬 폴더 이름 변경은 시험하지 않음 |
| W-001 | 2026-12-28 작업 트리 | 링크 30개 HTTP 요청 | 26개 200. Dribbble(202), Design Spells·designmd.supply·TypeUI(429)는 자동 요청이 제한돼 이 검사로 확인하지 못함. 내용 확인의 한계는 레퍼런스 문서 §6 |
| W-002 | `f671d47` 위의 이름 변경에 리뷰 지적 수정까지 합친 작업 트리 | `python3 -m unittest`로 `tests/` 전체를 모듈별로 나눠 실행, `python3 scripts/check-docs.py`, `python3 scripts/check-locales.py --require-stable`. 옛 문서 경로와 옛 스킬 폴더의 부재 검사는 `f671d47` source에서 각각 실패 | 367개 통과(skip 3), 검사 통과. 이 실행 뒤 바뀐 것은 이 표뿐임. 이후 리뷰 지적(새 경로 충돌, 옮길 파일의 범위, 앵커, 앱 안내)을 고칠 때마다 같은 검사를 다시 실행해 같은 결과를 확인했고, 앱 안내 검사는 옛 안내문에서 실패함. 적용 저장소 업그레이드는 W-006에서 확인 |
| W-003 | `7c651df`를 합치고 리뷰 지적까지 고친 작업 트리 | 전체 테스트, `python3 scripts/check-docs.py`, `python3 scripts/check-locales.py --require-stable`. 이 작업 트리에서 export한 en·ko artifact로 `claude -p` 행동 시험 여덟 건. 초안 예외 fixture와 YAML 스칼라 검사는 규칙을 되돌리면 실패 | 369개 통과(skip 3), 검사 통과. 새 제품(en·ko): PROJECT만 `Draft`·`Proposed`·미합의 표시로 작성. 초안 이어 쓰기(en·ko): 새 문서를 만들지 않고 그 초안을 고쳤으며 문서 상태는 `Draft` 유지. 기존 설계 변경(en·ko): 변경 폴더에 `Draft`, 결정은 `Proposed`, 코드 변경 없음. 승인된 구현(en·ko): 새 설계 문서와 재승인 요구 없이 구현. 시험 세션은 Python 실행 권한이 없어 검사를 돌리지 못했다고 보고함. 그 뒤 리뷰 지적에 따라 미합의 표시를 처음 쓸 때 두고 개별 선택도 `Proposed`로 두게 고침. 의도만 쓴 세션 뒤에 이어 쓰는 시험(en·ko 두 세션씩)에서 표시가 첫 세션부터 있고 고른 체크인 방식은 둘 다 `Proposed`였으며, 전체 테스트와 검사를 다시 통과함. 나머지 여덟 건은 이 수정 뒤 반복하지 않음. 이어서 새 제품의 적용 조건을 "합의한 설계가 없음"으로 고치고 `refactor`가 미합의 목표 구조를 합의로 읽지 않게 함. 이 수정 뒤 전체 테스트와 검사를 통과했고, 도입 절차만 마친 저장소의 새 제품 요청(en·ko)은 PROJECT에만 초안을 썼으며 미합의 초안이 있는 저장소의 `refactor`(ko)는 초안을 합의된 구조로 보지 않음. 마지막으로 이미 구현된 제품을 새 제품에서 빼고 전체 테스트와 검사를 다시 통과함. 구조를 적지 않은 기존 제품(en·ko)은 변경 폴더에 설계를 쓰고, 구현이 없는 저장소(ko)는 PROJECT에만 초안을 씀. Codex·Grok Build·OMP는 시험하지 않음 |
| W-004 (R-006~R-010) | W-003 branch(`6545788`)를 합치고 리뷰 지적까지 고친 작업 트리 | 전체 테스트, 문서·locale 검사, en·ko `visual-design` ZIP의 `claude plugin validate`, `claude -p` 행동 시험 열 건(en·ko 각각 진단, 기록, 방향, 시스템 설계용 `DESIGN.md`가 있는 기록과 진단). 검사 호출, 묶음 추가, 문서 검사 제외, 크기 한도, 태그 검증을 각각 빼거나 artifact에 선택 스킬을 섞으면 해당 테스트가 실패 | 374개 통과(skip 3), 문서·locale·plugin 형식 검사 통과. 그 뒤 대체 경로의 보존 규칙, 등록 안내, 점검표의 WCAG 예외와 조건(W3C 원문과 대조)을 고치고 `9ff84ce`에서 전체 테스트와 검사를 다시 통과함(행동 시험은 반복하지 않음). 진단은 보고서 하나만 쓰고, 시스템 설계용 `DESIGN.md`는 기준에서 뺌. 기록은 `DESIGN.md`만 씀. 방향은 안 세 개를 제안하고 파일을 쓰지 않았으며 화면 복제 요청을 원리만 쓰는 것으로 바꿈. 기록할 때 시스템 설계용 `DESIGN.md`가 있으면 그대로 두고 다른 경로를 물음. ko의 진단, 기록, 방향과 `DESIGN.md`가 있는 기록은 진단 점검표를 고치기 전(`1736ff8`)에 시험함. 브라우저가 없어 모두 코드만 확인함. 앱 등록, 개인 스킬 경로 설치, Codex·Grok Build·OMP, 공식 `lint`는 시험하지 않음 |

## 4. 변경·재검증 기록

- 2026-12-28: 초안 작성.

## 5. 인계

- 다음 작업은 W-005입니다.
- root `README.md`·`README.ko.md`는 공개된 `latest`를 설명하므로 새 이름이 든 release를 공개한 뒤에 바꿉니다.
