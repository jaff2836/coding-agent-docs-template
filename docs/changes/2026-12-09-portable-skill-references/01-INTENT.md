# 변경 의도: 스킬별 reference 분리와 앱 배포 검토

## Metadata

- **Change ID:** 2026-12-09-portable-skill-references
- **Status:** Accepted
- **Originator:** 사용자
- **Source:** 2026-12-09 대화의 여섯 스킬 reference 분리·앱 호출 위험 안내·개별 활성화 검토 요청
- **Parent:** [제품 기준](../../00-PROJECT.md) §4~§5, §8의 D-005·D-021·D-027·D-032~D-035·D-038
- **Approval:** 사용자, 2026-12-09 대화에서 Intent·Spec과 Plan에 동의. commit·push·배포 위임은 포함하지 않음
- **Spec:** [02-SPEC.md](./02-SPEC.md)

## 1. 문제

EN·KO 여섯 스킬의 `SKILL.md`는 각각 10,584~52,286 bytes이며 상세 절차와 안전 조건이 한 파일에 모여 있다. 필요한 상세만 읽을 수 있는 구조와 여러 하네스에서의 설치를 검토해야 한다. 현재 locale별 `.agents`·`.claude` 스킬 사본은 byte-identical이고 inventory와 검사기가 각 파일과 계약을 지정한다.

네 명시 호출 전용 스킬의 CLI 메타데이터는 ChatGPT·Claude 앱에서 같은 방식으로 적용된다고 확인되지 않았다. Claude 개별 스킬 업로드는 현재 front matter의 일부 필드를 거부한다. 앱용 변환은 호출 차단을 약화할 수 있고, 자연어 지침은 하네스 차원의 차단과 동등하지 않다.

## 2. 기대 결과

각 스킬의 진입점과 필요한 reference를 분리하되 기존 동작·신뢰 경계·승인 조건을 보존하고, 앱의 호출 위험과 개별 선택 가능성을 사용자가 알 수 있다. 플랫폼의 등록과 행동 검증을 구분한다.

## 3. 범위와 비범위

- 범위: 여섯 스킬의 EN·KO 분리 설계, source·artifact·검사 영향, 앱 설치 위험 안내, 선택 가능한 배포 단위와 검증 계획.
- 비범위: 이 설계 단계의 스킬·코드 구현, 앱 등록·공개, 기존 저장소 자동 덮어쓰기. 앱 release asset 형식은 T-099에서 별도 확정한다.

## 4. 제약

- root는 `--skills none`으로 자기 적용한다. locale별 tool 사본의 byte-identical 계약과 installer의 비파괴 계약을 유지한다.
- 사용자 호출·쓰기 위임, base revision 정책, fallback, `design_gate`, merge 승인과 검증 조건을 약화하지 않는다.
- Python 표준 라이브러리 기반이며 새 production dependency는 별도 동의가 필요하다.
- `references/`를 각 스킬에 추가하는 것이 사용자 요청이다.

## 5. 미해결 질문

앱 등록 실험의 계정·접근권과 실제 지원 대상은 실험 전 확인한다. 7,500 bytes 상한과 실제 두 CLI의 reference 로딩 시험은 2026-12-10 사용자가 요청했다. 6,000 bytes는 권장 목표다.

## 6. 변경 기록

- 2026-12-09: 사용자 요청에 따라 초안 작성 후 대화의 “동의해”로 승인.
- 2026-12-10: 사용자 요청으로 7,500 bytes 상한과 Codex CLI·Claude Code CLI 실제 로딩 검증을 추가했다.
