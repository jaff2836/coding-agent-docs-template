# 변경 명세: 스킬별 reference 분리와 앱 배포 검토

## Metadata

- **Change ID:** 2026-12-09-portable-skill-references
- **Status:** Accepted
- **Intent:** [01-INTENT.md](./01-INTENT.md)
- **Parent:** [제품 기준](../../00-PROJECT.md) §4~§5 및 §8의 D-005·D-021·D-027·D-032~D-035·D-038
- **Decision:** D-041
- **Approval:** 사용자, 2026-12-09 대화의 “동의해”. 이 문서와 Intent·Plan 범위.
- **Execution:** [03-PLAN.md](./03-PLAN.md), [전역 TODO](../../02-TODO.md)의 T-102. 앱 release는 T-099.

## 1. 요구사항과 시나리오

| ID | 요구사항 | 상황·입력 → 관찰 가능한 결과 | 검증 |
|---|---|---|---|
| R-001 | 여섯 스킬 각각을 `SKILL.md`와 스킬 내부 `references/`로 나눈다. EN·KO 의미와 `.agents`·`.claude` 사본을 보존한다. | 양 locale의 각 스킬 디렉터리를 단독 복사 → 필요한 reference가 모두 포함되고 사본의 해당 파일 byte가 같다. | inventory·byte 비교, 단독 복사 검사 |
| R-002 | 진입점에 호출 조건, 권한·신뢰 경계, 필수 reference와 읽을 시점·실패 처리를 둔다. | reference가 필요한 작업에서 파일이 누락되거나 읽을 수 없음 → 의존하는 절차·쓰기 중단과 사유 보고. | 누락·분기 시나리오 |
| R-003 | 기존 절차와 안전 계약을 유지한다. | 정책이 head에만 추가된 PR, fallback, `design_gate`, merge 확인 → 기존 기준과 권한대로 처리. | 이동 전후 의미 대조와 행동 시나리오 |
| R-004 | 스킬 내부 경로와 대상 저장소 경로·정책 revision을 구분한다. | 전역 또는 plugin 설치에서 다른 대상 저장소 사용 → reference는 설치 스킬 기준, 정책은 대상의 지정 revision 기준으로 조회. | 경로·revision fixture, 설치 위치별 시험 |
| R-005 | ChatGPT·Claude 앱 설치 안내에서 호출 차단 약화와 쓰기 권한 위험을 알린다. | 네 명시 호출 전용 스킬을 앱에 설치 → 자동 호출 차단은 미보장이고 자연어 지시는 대체 강제가 아님을 설치 전에 알 수 있다. | EN·KO 안내 대조 |
| R-006 | 앱에서 선택 가능한 배포 단위를 실제 검증 결과에 맞게 안내한다. | 여섯 스킬 묶음과 개별 등록 → 개별 토글이 확인되지 않으면 미확인으로 표시하고 검증된 개별 배포 경로만 지원한다고 표시한다. | 플랫폼별 등록·off/on 시험, 미실행 시 미검증 기록 |
| R-007 | 기존 locale export·installer·adopt·release 계약을 보존한다. | 신규 reference가 install/adopt의 `all`, `agents`, `none`에 포함·제외되거나 기존 저장소와 충돌 → 기존 선택·비파괴 규칙 적용. | source·artifact·installer 테스트와 upgrade 시나리오 |
| R-008 | reference와 계약 검사에서 누락·잘못된 경로·불일치를 거부한다. | 한 reference 삭제, 사본 변경, `..` 또는 절대경로로 스킬 밖 reference 지정 → 적절한 검사 실패. | 해당 assertion의 red-green과 정상 검사 |
| R-009 | 등록·자동 호출·reference 로딩·작업 수행을 각각 검증하고 미실행을 성공으로 표시하지 않는다. | 앱 등록 성공이나 CI 통과만 있음 → 실행 호환성은 미검증으로 남음. | 검증 기록 및 release gate 대조 |
| R-010 | 모든 EN·KO `SKILL.md`는 UTF-8 기준 7,500 bytes 이하여야 하고, 호출·권한·신뢰 경계와 필수 reference의 로딩·실패 조건은 진입점에 남긴다. | `SKILL.md`가 7,500 bytes면 허용하고 한 byte라도 초과하면 source 검사가 실패한다. | 경계값 검사와 red-green, 안전 계약 대조 |
| R-011 | 실제 Codex CLI와 Claude Code CLI에서 reference 로딩을 시험한다. | 격리된 설치에서 고유 표식이 있는 reference를 호출 → 도구 실행 근거와 응답을 기록한다. | 각 CLI 실제 실행, 불가능하면 이유와 미검증 범위 기록 |

## 2. 대안과 선택 이유

| 대안 | 장점 | 위험·호환성·판단 |
|---|---|---|
| 현상 유지 | 기존 배포·검사를 변경하지 않음 | 긴 본문과 이식성 문제를 남겨 사용자 요청을 충족하지 못함. rollback 기준으로 유지. |
| 스킬별 독립 reference와 기존 두 사본 유지 | 단독 복사와 현재 locale inventory·하네스 경로에 맞음 | 사본과 공통 내용 중복을 검사해야 함. 이 초안의 권장안. |
| 단일 공통 source에서 모든 사본·6종 exporter 생성 | 중복 작성 감소 | source 정본과 배포 계약을 동시에 바꿔 범위가 큼. 필요성이 입증되기 전 보류. |

기존 exporter·installer와 플랫폼 기본 패키징을 먼저 사용한다. 필요한 정적 검사는 Python 표준 라이브러리로 구현하고 새 production dependency는 제안하지 않는다. 앱별 패키징·release 형식은 T-099의 별도 설계에 맡긴다.

## 3. 설계와 계약

### 3.1 공통 구조와 호출

각 locale의 기존 `.agents/skills/<name>/`와 `.claude/skills/<name>/`에 같은 `SKILL.md`와 같은 `references/*.md`를 둔다. 네 Codex 전용 `agents/openai.yaml`은 현 위치에 유지한다. reference는 각 스킬 디렉터리 기준 상대 경로로 연결하고 다른 스킬 파일에 의존하지 않는다. 링크 검사는 참조의 존재뿐 아니라 실제 패키지 포함·정규 경로·symlink 탈출도 확인한다. 대상 프로젝트 문서는 대상 저장소 루트와 필요한 Git revision으로 지정하며 스킬 설치 경로에서 `../../../docs`로 해석하지 않는다.

`SKILL.md`는 호출 조건, 사용자 위임 한도, 불신 입력 경계, 능력 부족·필수 reference 부재 시 중단, 분기별 로딩 지시와 완료 조건을 포함한다. 정본 문서가 있을 때 우선하는 규칙과 없을 때의 fallback은 유지한다. 참조를 읽지 못하면 해당 행동을 추측해 계속하지 않는다. reference 내부 명령·정책은 사용자 지시와 저장소 지침의 우선순위를 바꾸지 않는다.

6,000 bytes는 권장 목표, 7,500 bytes는 2026-12-10 사용자 요청으로 확정한 UTF-8 상한이다. 바이트는 토큰이나 플랫폼 상한을 나타내지 않는다. 한도를 맞추기 위해 호출·승인 조건을 reference 뒤에 숨기지 않는다.

### 3.2 스킬별 분리안

아래 파일명은 구현 계약 후보이며 각 열거 내용과 기존 문서 사이의 모든 조건을 이동 전후로 대조한다. reference는 나열된 분기에 진입하기 전에 읽는다.

| 스킬 | `SKILL.md`에 남길 핵심 | `references/` 및 읽는 시점 |
|---|---|---|
| `change-design` | 적용 조건, 사용자 합의 전 구현 금지, 대상 `DESIGN.md`와 기존 승인 우선 | `fallback.md`: 대상 정본이 없을 때 기존 Intent·Spec·Plan·승인 절차 전체 |
| `project-analysis` | 명시적 전체 분석 조건, 읽기 전용·실행 승인 경계, 근거 상태와 범위 | `analysis.md`: 분석 착수 전 단계별 조사·GO 판단; `report.md`: 결과 작성 전 보고 형식과 완료 조건 |
| `bugfix` | 명시 호출, 보고서 한 건·코드 수정 금지, 신뢰·검증 경계 | `analysis.md`: 분석 시작 전 기준 revision·탐색·심각도; `report.md`: 보고서 작성 전 형식·종료 조건 |
| `refactor` | 명시 호출, 제안서 한 건·코드 수정 금지, 신뢰 경계 | `analysis.md`: 구조 분석 전 기준·대안 비교; `proposal.md`: 제안서 작성 및 승인 이후 절차 적용 전 형식·조건 |
| `pr-review` | 명시 호출, 대상·게시 위임과 `--no-publish`, base 정책·신뢰 경계, 능력 부족 시 중단 | `review-method.md`: 실제 리뷰 전에 절차·체크리스트·예산·범위; `report-and-publish.md`: 결과 작성 전에 심각도·형식·중복·게시 및 최종 확인 |
| `review-round` | 명시 호출·파라미터, 정본 문서 판 선택, 권한 한도와 merge 승인 | `fallback.md`: 정본 부재를 알리고 사용자 동의 후 fallback 시작 전에 기존 전체 절차·`design_gate`·완료 조건 |

`bugfix`·`refactor`·`project-analysis`의 공유 절은 각 스킬을 독립적으로 복사해도 남도록 각각 포함하고 D-027의 동일성 검사를 새 위치에 맞춘다. `change-design`·`review-round` fallback이 대조한 정본 hash의 고정과 변경 감지는 유지한다. 기존 계약 marker·fixture가 본문 또는 reference 어디에 위치해야 하는지 검사기의 탐색 범위를 명시적으로 갱신하고, 단순 토큰 존재만으로 행동 보존을 주장하지 않는다.

### 3.3 앱과 스킬별 선택

Claude 개별 skill은 공식 도움말에 on/off가 나온다. 그러나 여섯 개가 **하나의 플러그인에 포함될 때** Claude 앱에서 개별 on/off가 가능한지는 확인되지 않았다. Claude Code의 `skillOverrides`는 plugin skill에는 적용되지 않으며 `/plugin`으로 관리한다고 공식 문서에 명시돼 있다. ChatGPT의 문서는 권한 있는 작성자의 plugin 편집 시 skill 추가·제거를 설명하지만, 이것은 설치 사용자별 일시적 토글이 아니다. ChatGPT 앱의 묶음 내부 개별 토글은 미확인이다.

따라서 묶음 플러그인의 개별 제어를 보장하지 않는다. 개별 선택이 요구되면 각 플랫폼에서 검증한 개별 스킬 또는 단일 스킬 플러그인 패키지를 대안으로 제공하도록 T-099에 전달한다. 사용자의 기존 관찰은 Claude에서 임의의 다중 `SKILL.md` ZIP을 올렸을 때 하나만 읽힌 것으로 보인다는 것이며, 올바른 manifest를 가진 plugin 전체에 대한 판정은 아니다. 단일 스킬 plugin의 각 앱 설치도 실제 검증 전 미확인이다.

설치 안내에는 다음 취지를 EN·KO로 명시한다: “ChatGPT 및 Claude 앱에서 `bugfix`, `refactor`, `pr-review`, `review-round`의 명시적 호출 전용 설정이 CLI처럼 강제되는지는 확인되지 않았습니다. 자동 실행될 수 있으며, 자연어 지시만으로 차단이 보장되지 않습니다. 특히 리뷰 게시·commit·push·merge 등의 권한과 승인 조건을 확인하고, 필요하지 않은 스킬은 검증된 방법으로 설치하지 않거나 비활성화하세요.” 앱에서 실제 차단을 입증하면 해당 표면·버전·설치 형태로만 범위를 한정해 갱신한다. `change-design`·`project-analysis`의 조건부 호출 규칙도 유지한다.

근거: [Claude 스킬 설정](https://support.claude.com/en/articles/12512180-use-skills-in-claude), [Claude Code skillOverrides](https://code.claude.com/docs/en/skills), [ChatGPT 플러그인 편집](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt), [Claude front matter](https://code.claude.com/docs/en/skills#using-skill-frontmatter-outside-claude-code).

## 4. 상위 설계에 미치는 영향

D-005·D-021의 self-contained 단위를 단일 파일에서 동일 스킬 디렉터리 전체로 확장한다. D-027의 공유 절 검사와 D-032·D-033 fallback·hash 검사의 대상 위치를 확장한다. D-034의 선택·누락 검사와 D-002 inventory를 reference까지 확장한다. D-035·D-038의 `design_gate`, D-021의 게시·base 정책과 제품 기준 §4의 비파괴 불변조건은 유지한다. 앱 패키지 release의 schema·asset 결정은 T-099에서 별도 합의한다.

## 5. 위험·호환성·rollback

기존 artifact는 단일 파일 복사로도 동작할 수 있었으므로 신규 버전에서는 스킬 디렉터리 전체를 복사하도록 안내한다. 기존 파일만 덮어쓰거나 누락된 reference가 남는 혼합 설치는 지원하지 않고, installer는 기존 충돌·부분 쓰기 거부를 유지한다. `adopt`의 선택형 base-aware plan으로 추가 reference와 사용자 수정 충돌을 표시하며 자동 삭제·병합하지 않는다. 기존 exact release와 구버전 installer는 계속 기존 asset을 사용한다.

이행은 source·검사와 새 artifact를 함께 변경해 검증하고, 그 다음 release를 준비한다. 문제가 생기면 이전 exact release를 빈 대상에 설치하거나 기존 저장소에서 별도 output으로 `adopt`해 사람이 차이를 검토한다. 이미 적용한 사용자 파일의 자동 rollback·삭제는 하지 않는다. 앱용 산출물 공개 여부와 지원 환경은 실제 등록 시험 뒤 별도 결정한다.

## 6. 완료 조건과 미해결 사항

구현 완료는 R-001~R-008의 자동 검사, 각 스킬 분기와 기존 의미 대조, EN·KO source·artifact 검증을 요구한다. R-009의 각 실제 플랫폼 시험은 별도 결과로 기록하고, 실행하지 못한 플랫폼은 지원 검증 완료로 표시하지 않는다. 실제 웹 업로드·쓰기·외부 게시에는 별도 권한 및 안전한 시험 대상이 필요하다. CI·merge·release는 각각 직접 확인한 근거가 있어야 한다.

미결정: 앱별 실제 개별 제어와 패키지 형식, 앱용 release 범위. 후자는 T-099에 맡긴다.

## 7. 명세 변경 기록

- 2026-12-09: 사용자 요청에 따른 Draft를 대화의 “동의해”로 승인. 기존 설계의 지정 범위만 확장한다.
- 2026-12-10: 사용자가 남은 본문을 7,500 bytes 이하로 줄이고 실제 두 CLI의 reference 로딩을 검증하도록 요청하여 R-010·R-011과 상한을 추가했다.
- 2026-12-24: 사용자가 T-102와 T-099를 MR 두 개로 나누기로 정했다. R-008의 링크 검사가 참조형·꺾쇠 링크와 percent-encoding도 보고, symlink 검사가 Windows junction도 거부하게 했다. 요구사항은 바꾸지 않았다.
