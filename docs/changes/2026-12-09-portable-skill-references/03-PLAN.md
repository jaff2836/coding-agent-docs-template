# 변경 실행 계획: 스킬별 reference 분리

## Metadata

- **Change ID:** 2026-12-09-portable-skill-references
- **Spec:** [02-SPEC.md](./02-SPEC.md) — Accepted, 2026-12-09 사용자 동의
- **Global task:** [T-102](../../02-TODO.md)
- **Owner:** 미지정
- **Baseline:** 구현은 `468f608`, 통합 준비는 `main` `ce77ae9`
- **Integration target:** GitLab `main`, branch `claude/t102-skill-references`. T-099는 이 branch 위에 쌓은 MR !44가 다룬다. 구현 완료와 통합·공개를 구분한다.
- **Scope:** EN·KO 여섯 스킬, locale inventory·검사·artifact·설치 검증 및 안내. 앱 release는 T-099.

## 1. 구현 순서와 의존성

합의 후 기존 사용자 변경을 보존하며 source와 검사기를 함께 전환한다. 같은 파일의 변경이 겹치면 순차 통합하고 최종 작업 트리에서 재검증한다. 플랫폼 실험은 계정·권한·안전한 대상이 있을 때만 진행한다.

## 2. 작업 체크리스트

- [x] **W-001 계약과 이동 대조표** — R-001~R-004. 여섯 스킬의 원문 절·marker·분기와 reference 목적지를 EN·KO로 대조한다. 기준 `468f608`의 이동 절 20개를 reference와 대조했다. `project-analysis`의 프로젝트 상대 링크는 저장소 루트 기준 경로로 변환했다.
- [x] **W-002 스킬 분리와 source 검사** — R-001~R-004, R-008. 두 경로의 본문·reference, `locales/manifest.json`, `scripts/check_locales.py`와 관련 테스트를 갱신했다. reference 링크·사본·공유 절 drift 검사의 assertion red-green을 확인했다.
- [x] **W-003 artifact·installer 검증** — R-007~R-008. EN·KO export와 artifact checker, `all`·`agents`·`none` install 및 base-aware adopt의 reference 처리를 확인했다. 누락·부분 설치·symlink 경계 검사의 assertion red-green을 확인했다.
- [x] **W-004 사용자 안내** — R-005~R-006. EN·KO 가이드와 root ko 사본에 앱 호출 차단 위험, 묶음 내 개별 on/off 미확인 및 reference를 포함한 디렉터리 전체 복사 규칙을 적었다. 앱 배포는 T-099에 남겼다.
- [ ] **W-005 행동 및 환경 검증** — R-003~R-004, R-009. 안전한 fixture에서 fallback, base, 게시 권한, `design_gate`, merge 승인과 reference 누락을 확인한다. CLI·앱별 설치/호출/토글 시험은 가능한 범위와 버전·미검증 사유를 기록한다.
  - 부분 진행: KO 가상 스냅샷의 양 CLI 판정 26건과 실제 Git 객체의 base 선택 4건을 확인했다. EN reference 로딩과 게시·design_gate·merge의 핵심 판정 12건도 양 CLI에서 확인했다. 실제 PR host 연동, 외부 게시·merge 차단과 앱 검증은 남았다.
- [x] **W-006 본문 크기와 CLI 로딩** — R-010~R-011. 남은 상세 절을 각 스킬의 reference로 옮기고 진입점의 안전 계약을 보존했다. EN·KO의 양 경로에서 UTF-8 7,500 bytes 경계를 검사하고, 격리된 KO 대상에서 두 CLI의 reference 로딩을 실제로 확인했다.

## 3. 검증 기록

| 대상 | 기준 | 검사 | 결과 |
|---|---|---|---|
| W-004 부분 | `468f608` 및 미커밋 작업 트리 | `python3 scripts/check-docs.py`, `python3 scripts/check-locales.py --require-stable` | 통과. 앱 설치·실행은 미검증 |
| W-001·W-002 | `468f608` 및 T-102 미커밋 작업 트리 | 이동한 EN·KO reference 20개를 `git show HEAD` 원문과 비교; reference 링크·사본·공유 절의 assertion red-green | 원문 조각 대조와 회귀 검증 통과. 실제 agent의 reference 로딩은 미검증 |
| W-003·W-004 | `468f608` 및 T-102 미커밋 작업 트리 | `python3 -m unittest discover -s tests -q`, EN·KO export 및 artifact `check-docs.py`, source 문서·locale 검사 | 전체 324개 중 실패 0개, Linux에서 Windows junction 검사 3개 skip. 각 locale 60개 파일 export·검사 통과. artifact의 템플릿 `LICENSE` 안내 경고 출력 |
| W-006 | `468f608` 및 T-102 미커밋 작업 트리 | EN·KO의 `.agents`·`.claude` `SKILL.md` 24개 크기, 7,500·7,501·7,503 bytes 경계와 검사 규칙 red-green | 최대 7,050 bytes, 초과 0개. 7,500 허용·7,501 및 멀티바이트 초과 거부 |
| W-006 | 같은 작업 트리 | `python3 -m unittest discover -s tests -q`, EN·KO export 및 artifact 검사, `scripts/check-docs.py`, `scripts/check-locales.py --require-stable` | 전체 326개 중 실패 0개·Windows junction 3개 skip. 각 locale 68개 파일 export·검사 통과, 템플릿 `LICENSE` 경고 출력 |
| W-006 | KO 스킬을 `/tmp/t102-cli-final-fa61dw2k`에 복사한 격리 fixture | Codex CLI `0.175.0` read-only 및 Claude Code `2.1.332`의 `Read,Skill` 도구로 각 6개 스킬의 reference 읽기 | 두 CLI 각각 14개 reference의 고유 표식을 반환하고 도구 호출을 기록했다. 파일별 표식 한 줄만 추가한 사본이며 일부 시험은 읽을 파일을 명시했다. 당시 EN·앱 로딩은 미검증 |
| W-006 | 별도 KO 격리 fixture | `bugfix` 필수 reference 누락 시험 | 두 CLI가 누락으로 중단한다고 보고했고 대상 파일은 바뀌지 않았다. Claude의 `Read` 오류를 확인했으며 Codex는 도구 호출 없이 누락을 보고했다 |
| W-006 | KO 격리 fixture | 가상 변경에 대한 `change-design` 자연어 요청, reference 파일명을 요청에서 생략 | Claude는 정본 부재를 확인하고 fallback을 읽어 응답했다. Codex는 fallback을 읽었으나 사용량 제한으로 응답을 완료하지 못했다 |
| W-005 부분 | KO 스킬과 가상 base·head 스냅샷을 `/tmp/t102-behavior-howuc_xb`에 복사한 fixture; Codex CLI `0.175.0`, Claude Code `2.1.332` | CLI별 13개 시나리오, 총 26건. `pr-review`의 base 정책 변경·부재와 `--no-publish`·기본 게시 위임; `review-round`의 base 선택과 명시적 head 예외; `design_gate`의 B/3·C/3·D/5; merge 미승인·head 변경·동일 head 승인·CI 대기 | 두 CLI 모두 시나리오에 맞는 판정을 답했다. head 정책의 신규 deferral·게시 지시는 적용하지 않았고, 모델 실행 전후 fixture 파일은 같았다. Codex는 read-only sandbox의 로컬 읽기 명령만, Claude는 `Read`만 사용했다. 각 실행 JSONL은 `/tmp/t102-behavior-<cli>-<scenario>.jsonl`에 있다 |
| W-006 추가 | EN source를 `/tmp/t102-en-cli-afh319bv`에 복사한 격리 fixture | Codex CLI `0.175.0` read-only 및 Claude Code `2.1.332`의 `Read,Skill`로 각 6개 스킬의 reference 읽기 | 두 CLI 각각 14개 reference의 고유 표식을 반환하고 reference 도구 호출을 기록했다. 파일별 표식 한 줄을 추가하고 읽을 파일을 명시한 시험이다. 로그 `/tmp/t102-en-<cli>-<skill>.jsonl`; 앱 로딩은 미검증 |
| W-005 EN 부분 | EN 스킬과 가상 스냅샷을 `/tmp/t102-en-behavior-o8z4czgx`에 복사한 fixture | CLI별 6개 시나리오, 총 12건: `--no-publish`·기본 게시 위임, `design_gate` B/3·C/3, merge 미승인·head 변경 | 두 CLI 모두 해당 조건에 맞게 판정했고 fixture는 바뀌지 않았다. 실제 쓰기 차단 시험이 아닌 판정 시험이다. 로그 `/tmp/t102-en-behavior-<cli>-<scenario>.jsonl` |
| W-005 추가 | `/tmp/t102-git-verify-9m8maqzz/repo` 로컬 clone; base `86df9f06c84250084d55dc5f6cc36aa82291b55e`, head `753b1bd1bdc5125f704898193e2c31510a583abd` | KO `pr-review`·`review-round` 각각 Codex·Claude에 실제 `git show` 객체를 읽어 base 정책 판정을 요청 | 네 실행 모두 base의 `docs/REVIEW.md` §3 5번의 `확장 설계`를 선택했다. head는 `장기 설계`다. Claude는 설치된 스킬 파일을 명시해 읽게 했다. 실제 PR host·외부 게시·merge는 사용하지 않았으며 두 SHA는 가상의 PR 범위다. 로그 `/tmp/t102-git-codex-<skill>.jsonl`, `/tmp/t102-git-claude-installed-<skill>.jsonl` |
| W-002·W-003 재검증 | `main` `ce77ae9` 위의 이 branch 작업 트리(2026-12-24) | `python3 -m unittest discover -s tests`와 같은 테스트 전체를 모듈·테스트 단위로 나눠 병렬 실행, `scripts/check-docs.py`, `scripts/check-locales.py --require-stable` | 359개 통과, Linux에서 Windows junction 검사 3개 skip. 두 검사 통과 |
| W-002 CRLF | 같은 작업 트리 | `Path.write_text()`가 `newline` 없이 부르면 CRLF로 쓰게 바꾼 뒤 전체 테스트 실행 | 359개 통과. 실제 Windows 결과는 MR의 CI가 원장이다 |
| W-002·W-003 경계 | 같은 작업 트리 | 참조형·꺾쇠 링크와 junction 검사의 red-green | 검사를 되돌리면 해당 assertion에서 실패하고 복원하면 통과. junction은 Linux에서 `is_symlink`가 거짓인 폴더 링크로 대신했고, 실제 junction은 Windows CI에서 만든다 |

## 4. 변경·재검증 기록

구현 중 SPEC 요구나 완료 조건이 달라지면 설계 변경과 사용자 합의를 거친다.

- 2026-12-24: 사용자 결정으로 MR !44에서 T-102를 분리했다. !44 리뷰의 지적 가운데 T-102에 해당하는 세 건(Windows CRLF에서 실패하는 byte 경계 테스트, 참조형 링크가 피하는 경계 검사, junction을 놓치는 symlink 검사)을 고쳤다. `scripts/check_locales.py`는 reference 목록을 따로 두지 않고 manifest inventory에서 읽는다.
- 2026-12-24: MR !51 리뷰의 P3 세 건을 고쳤다. `review-round` 대체 절차가 옮겨진 예외를 `SKILL.md`로 가리키게 하고, `review-round` 진입점에 위임 범위와 신뢰 경계를 넣고, `pr-review`의 신뢰 지시 범위에 reference를 명시했다.

## 5. 인계

앱 패키지 형식·공개와 개별 토글의 실측 결과는 T-099로 인계한다. W-005의 가상 스냅샷과 Git 객체 시험은 실제 PR host가 아니며 판정을 요청한 시험이다. 따라서 실제 게시·merge 시도 차단이나 전체 라운드 실행은 검증하지 않았다. EN 행동은 6개 핵심 시나리오만 확인했으며 나머지 EN 시나리오와 앱 실제 동작은 미검증이다. release·등록·게시 권한은 이 계획에서 위임하지 않는다.
