# 앱용 스킬 배포: 실행 계획

- **Status:** In Progress — 2026-12-11 사용자 동의
- **Spec:** [02-SPEC.md](./02-SPEC.md)
- **Global task:** [T-099](../../02-TODO.md)
- **Baseline:** T-102를 병합한 `main` `b7d3970`
- **Integration target:** GitLab `main`, MR !44(branch `codex/t102-t099-skills`). T-102는 MR !51로 먼저 병합됐다. branch 구현·통합·실제 앱 지원·release 공개를 별도로 판단한다.

## 순서

- [x] W-001: T-102 source와 현재 플랫폼 문서·실제 등록 manifest 및 plugin 식별자 재확인. 실험 ZIP은 원본으로 신뢰하지 않고 필요한 공통 asset의 출처와 라이선스 확인.
- [x] W-002: 공통 source에서 앱별 변환과 결정적 내부·외부 ZIP 생성. 입력·출력 inventory, front matter 보존 및 실패 경로 테스트.
- [x] W-003: schema 3, checksums, installer의 현재·기존 base 검증 및 candidate/published 검사 확장. schema 1·2 호환과 악성·누락 입력의 assertion red-green.
- [x] W-004: EN·KO 사용·위험 안내, 개별 등록과 앱별 제한 기록. 로컬 설치 계약 변경 여부 확인.
- [ ] W-005: 전체 테스트, source 및 locale 검사, 재현성·24개 내부 ZIP 검사, Linux·Windows candidate/published 검증. 실제 실행 불가한 OS는 미검증으로 기록.
- [ ] W-006: 권한 있는 비공개 앱 계정에서 생성 산출물 업로드·reference·개별 등록/제거·명시/일반 호출 실험. 실제 외부 게시·merge 없이 수행하고 결과를 기록. 앱별 제한으로 완료 불가하면 지원 주장에 반영.
- [x] W-007: 통합 후 별도 release 절차와 사용자 승인에 따라 공개하고 원격 asset 상태를 검증한다.

## 2026-12-30 release 공개

- `v8.0.0`을 exact source `8b467fd8d3ac50c7fb2ecab938d2e1ceba5f4b76`로 공개했습니다(T-124). 앱 묶음 네 개에 기본 skill ZIP 여섯 개와 선택 skill ZIP 두 개(`visual-design`, `game-quality`)가 들어가고, asset 수는 9개 그대로입니다.
- 검증: candidate(`--base-version 7.0.0`)와 로컬 clean clone, Buildkite Linux Build #445·Windows Build #465의 published 검증이 통과했습니다. 앱 등록·대화에서의 동작은 확인하지 않았고 W-006이 남아 있습니다.
- 선택 skill ZIP은 저장소 artifact와 installer의 `--skills` 대상이 아닙니다. 앱에서 `change-design`을 등록한 사용자는 `design-docs`를 새로 추가하고 이전 것을 제거해야 합니다.

## 2026-12-27 release 공개

- `v7.0.0`을 exact source `9aea4a5b1ff9fb76bd9f9473619118c35a88099e`로 공개했다(T-111). asset 9개에 앱 묶음 네 개가 있다.
- 검증: candidate(`--base-version 6.0.0`)는 Linux에서 통과했고, 그 source gate가 전체 테스트·문서 검사·locale 검사를 같은 commit에서 실행했으며 package를 두 번 만들어 byte가 같은지 확인했다. published 검증은 로컬 Linux와 Buildkite Linux #355·Windows #374에서 통과했다. candidate는 Windows에서 실행하지 않았다. 실행할 수 없었던 것이 아니라 하지 않은 것이며, candidate 검증은 draft release를 대상으로 해 공개 뒤에는 이 판으로 실행할 수 없다. 그래서 W-005는 완료로 표시하지 않는다.
- Claude 앱 등록의 식별자: 2026-12-24에 등록한 시험본 `change-design.zip`의 sha256은 `75aa6fe5f8506c86dedfdbe961ea325912d64c00f1dab1f193edafcdd9135e4d`다. 그 등록이 Claude Code에 동기화된 `coding-agent-change-design-ko`의 `SKILL.md`·`references/fallback.md`·`LICENSE`는 `v7.0.0` ZIP과 byte 단위로 같고, `.claude-plugin/plugin.json`은 `version`만 다르다(`6.0.0`과 `7.0.0`). 2026-12-27에 이 컴퓨터의 동기화 폴더(`~/.claude/plugins/synced/*/coding-agent-change-design-ko`)의 파일을, `coding-agent-skills-claude-ko-v7.0.0.zip`(sha256 `7925e2157d7d96158e7470c4d40f768ca2637a1eb94548c10549339367d6db63`) 안의 `change-design.zip`(sha256 `ca359e9bf4a162be5541f69d3071f1327adb68fac657e09e1b9994f91a47fbd8`) 구성 파일과 Python `zipfile`로 읽어 byte 비교했다. `v7.0.0` ZIP 자체는 앱에 등록하지 않았다.
- 남은 것은 W-005의 Windows candidate와 W-006(앱 대화의 reference 로딩, 호출, 개별 토글)이다.

## 2026-12-24 결과

- !44 리뷰 지적 세 건(Claude ZIP 진입점, Claude ZIP의 `LICENSE`, schema 3 base의 경로 충돌 판정)과 front matter 유지, skill 목록 대조를 반영했다. 현재 release와 base release의 경로 충돌 검사는 같은 함수(`casefold()`)를 쓴다.
- 새 테스트마다 수정을 되돌리면 해당 assertion에서 실패하고 복원하면 통과하는 것을 확인했다.
- `python3 -m unittest discover -s tests`: 병합 직전 문구 수정 전의 !44 작업 트리에서 366개 통과, Linux에서 Windows 전용 3개 skip. 병합 head `bd6ee17`에서는 Buildkite Linux(345)·Windows(364) build가 통과했다.
- 생성한 Claude ZIP 12개를 풀어 `claude plugin validate --strict`(CLI 2.1.354)로 검사했고 모두 통과했다. 로컬 형식 검사이며 앱 등록의 근거는 아니다.
- Claude 앱 등록(W-006의 일부): 사용자가 ko `change-design.zip`을 Claude 앱에 plugin으로 등록했고, 화면의 파일 목록이 ZIP의 네 파일(`.claude-plugin/plugin.json`, `skills/change-design/SKILL.md`, `skills/change-design/references/fallback.md`, `LICENSE`)과 같았다. 나머지 다섯 skill과 en ZIP의 등록, 대화에서의 reference 로딩, 명시·일반 호출, 제거·개별 토글, Claude Code 동기화는 미확인이다.
- 앱 묶음의 `LICENSE`는 저장소 루트가 아니라 locale artifact의 것(`template/common/LICENSE`)을 쓴다. 두 파일은 지금 같다.
- 아래 두 절은 2026-12-11 시점의 기록이다. 그때의 Claude ZIP은 구조와 front matter가 지금과 다르다. ChatGPT ZIP의 형식은 그대로다.
- 2026-12-11 기록이 남긴다고 한 W-003은 2026-12-24에 완료했다. candidate·published 검증은 packager가 다시 만든 asset 전체를 대조하므로 앱 묶음도 포함한다.

## 2026-12-11 결과

`468f608` 및 기존 T-101·T-102 미커밋 작업 트리를 기준으로 구현 중이다. ChatGPT에 비공개 시험 등록을 했으며 공개 배포는 수행하지 않았다.

- EN·KO의 4개 묶음과 24개 내부 ZIP을 source에서 생성한다. 원본 reference·본문과 Claude front matter, archive inventory를 검사한다.
- 로컬 미커밋 fixture에서 schema 3 asset 9개를 두 번 생성해 바이트 일치를 확인하고, 실제 installer의 양 locale install·export·adopt loopback 검증을 통과했다. 이는 exact clean commit의 candidate 검증이 아니다.
- schema 3의 app record와 checksum, 중첩 ZIP 중복 경로를 거부하는 검사에서 assertion red-green을 확인했다. schema 1·2 base 호환은 installer 테스트에서 확인했다.
- `python3 -m unittest discover -s tests -q`: 331개 중 실패 0개, Linux에서 Windows 관련 검사 3개 skip.
- Windows, 정식 candidate·published, 앱의 실제 reference 로딩·자동 호출·개별 토글 및 Claude Code 계정 동기화는 미검증이다. 앱 업로드의 부분 결과는 아래 기록한다. W-003·W-005·W-006·W-007은 남긴다.

## 2026-12-11 앱 검증 기록

- 기준: `468f608b11c980a36d56990053c80c1fd4443197`와 T-099를 포함한 미커밋 작업 트리. `6.0.0`은 시험 입력이며 clean exact-source release가 아니다. 생성한 ZIP 24개와 checksum은 `tmp/t099-app-verification-j3uyo4mo/`에 보관했다.
- ChatGPT 개인 계정: KO·EN 여섯 스킬씩 12개 ZIP을 Plugin Creator로 각각 `PRIVATE` 생성했다. 생성 결과와 개별 plugin 파일 목록을 직접 조회했다. 서버에서 읽은 스킬 본문, reference 및 존재하는 `agents/openai.yaml` 48개 파일은 업로드한 ZIP의 UTF-8 내용과 일치했다. 등록은 실행·설치 활성화를 입증하지 않는다.
- ChatGPT의 대화 중 reference 실제 로딩, 명시적 호출과 일반 요청에서의 동작, 개별 활성화·비활성화는 앱을 조작하거나 새 대화를 실행할 도구가 없어 미검증이다. 생성한 12개 비공개 plugin은 계정에 남아 있다.
- Claude 앱: 이 세션에는 Claude 앱 연결이나 로그인된 브라우저 제어 도구가 없다. ZIP 업로드·reference 로딩·호출 제한·개별 토글 및 계정 동기화는 미검증이다. ZIP의 로컬 구조 확인은 앱 등록 성공이 아니다.
- Linux에서 실행했으며 native Windows와 clean exact commit의 candidate·published 검증은 진행하지 못했다. W-006과 W-005는 완료로 표시하지 않는다.

## 플랫폼 조사 기록

전역 TODO의 Backlog 항목에서 옮긴 2026-12-09 기록이다.

- ChatGPT 앱은 `.codex-plugin/plugin.json`, 범용 `plugin.json`, LICENSE, 아이콘, skill 폴더가 있는 ZIP으로 등록을 확인했다(사용자).
- Claude 앱은 아카이브에 `.claude-plugin/plugin.json` 또는 최상위 `SKILL.md`가 있어야 하고, ZIP 하나에 `SKILL.md`가 여럿이면 하나만 읽는 것으로 보인다(사용자 확인).
- Grok Build는 하위 agent 조사로는 ZIP 업로드가 문서에 없다(미검증). 공개 marketplace(공개 Git 저장소를 제출해 수동 리뷰)나 팀 marketplace(Teams·Enterprise, 저장소 import)로 등록하며, Agent Plugins 표준(root `plugin.json`, `skills/<name>/SKILL.md`)이나 `.cursor-plugin/plugin.json` 형식을 받는다. 이번 범위에는 넣지 않는다.
- OMP는 웹 서비스가 없어 제외한다.
