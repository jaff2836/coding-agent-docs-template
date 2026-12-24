# 앱용 스킬 배포: Spec

- **Status:** Accepted — 2026-12-11 사용자 동의, §2의 Claude ZIP 계약은 2026-12-24 변경(§5)
- **Intent:** [01-INTENT.md](./01-INTENT.md)
- **Plan:** [03-PLAN.md](./03-PLAN.md)
- **기준:** T-102 branch `claude/t102-skill-references`의 skill·reference

## 1. 결정 제안과 대안

**제안:** locale별·앱별 묶음 ZIP 4개를 release asset으로 만든다. 각 묶음은 여섯 개의 *개별 업로드 ZIP*과 안내 파일을 포함한다. 사용자가 압축을 풀고 필요한 스킬만 등록한다. 앱 내 개별 스킬 토글이나 한 번의 업로드로 여섯 스킬이 설치됨을 약속하지 않는다. 이미 확인한 `tmp/`의 ChatGPT 등록 형식과 Claude의 개별 스킬 ZIP을 각 플랫폼의 출발점으로 쓰되 최신 source와 reference로 다시 생성한다.

| 대안 | 이점 | 문제와 판단 |
|---|---|---|
| 앱별 하나의 6-skill plugin | 설치 횟수 감소 | 사용자 관찰상 Claude의 다중 SKILL ZIP은 하나만 읽힌 사례가 있고, 양 앱의 plugin 내부 개별 활성화는 미확인. 1차 보장 범위에서 제외 |
| 스킬별 ZIP 24개를 release 최상위에 게시 | 각각 직접 다운로드 가능 | asset 수가 많아 locale·앱 선택과 inventory가 복잡. 묶음 네 개를 우선 제안 |
| release 바깥에 수동 생성 | 기존 manifest 변경 없음 | exact source·재현성·무결성 검증과 배포가 분리됨. release의 검증 대상에 포함 |

Claude는 조직에서 개별 provision한 스킬을 사용자가 끌 수 있다고 [공식 문서](https://support.claude.com/en/articles/13119606-provision-and-manage-skills-for-your-organization)에 설명한다. 이는 모든 개인 업로드나 6-skill plugin 내부 토글의 증거가 아니다. [ChatGPT plugin 문서](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt)에서도 이 초안이 필요한 plugin 내부 스킬별 토글을 확인하지 못했다. 개별 등록·제거 역시 대상 계정에서 실제로 검증해야 한다.

## 2. 산출물 계약

- locale `en`, `ko` 각각에 `coding-agent-skills-chatgpt-<locale>-v<version>.zip`, `coding-agent-skills-claude-<locale>-v<version>.zip`을 제안한다. version 형식과 기존 locale artifact는 기존 release와 같다.
- 각 외부 ZIP은 `README.md`와 정확히 `bugfix.zip`, `change-design.zip`, `pr-review.zip`, `project-analysis.zip`, `refactor.zip`, `review-round.zip`을 가진다. ZIP 중첩은 전달을 위한 것이며 외부 ZIP을 앱에 직접 등록하도록 안내하지 않는다.
- ChatGPT 내부 ZIP은 `tmp/codex-plugins-ko/`에서 실제 등록에 쓴 manifest·아이콘·라이선스 형식을 조사해 필요한 최소 파일을 source로 관리하고, 단일 `skills/<skill>/SKILL.md`, `references/`와 필요한 metadata를 넣는다. plugin 식별자는 locale과 skill을 포함해 서로 충돌하지 않도록 고정한다. `agents/openai.yaml`의 앱 적용 여부는 미검증이며 강제 차단이라고 주장하지 않는다. 이 구조의 새 산출물 업로드와 실제 인식 성공은 미확인이다.
- Claude 내부 ZIP은 plugin 형식이다. `.claude-plugin/plugin.json`, `skills/<skill>/SKILL.md`, 모든 `references/`, `LICENSE`를 담고 Codex 전용 `agents/openai.yaml`은 뺀다. plugin 식별자는 ChatGPT와 같은 규칙(locale과 skill 포함)을 쓴다. `SKILL.md`는 `argument-hint`와 `disable-model-invocation`을 포함해 source와 byte까지 같다. 앱이 `disable-model-invocation`을 따르는지는 미확인이다. 알려지지 않은 필드·지원하지 않는 형식은 오류로 중단한다.
- exporter가 낸 skill 집합이 앱 묶음의 skill 목록과 다르면 실패한다. 새 skill이 앱 묶음에서 조용히 빠지지 않게 한다.
- 본문과 reference는 공통 source를 정본으로 한다. 변환은 대상별 metadata에만 적용하고, 서로 다른 언어·스킬이 섞이거나 reference가 누락되면 실패한다. CLI의 `.agents`와 `.claude` 사본 정합과 동작을 바꾸지 않는다.
- locale별 안내는 앱의 명시적 호출 차단이 확인되지 않았고 자연어 계약이 강제 장치가 아니라는 점, 특히 외부 상태 변경 위험, 개별 등록·제거 방법, 도구·저장소 접근 제한, 검증된 앱·계정 범위를 밝힌다. Claude 계정의 스킬은 설정·로그인에 따라 Claude Code에도 동기화될 수 있으므로, 등록한 스킬의 호출 제한과 로컬 동명 스킬의 우선순위를 실제 검증하고 차이를 안내한다([동기화 문서](https://code.claude.com/docs/en/skills#skills-synced-from-claudeai)). 클라우드 기능이 없는 환경에서는 해당 작업을 중단하는 기존 계약을 유지한다.

## 3. release·호환성 계약

현재 installer와 이전 release를 읽는 adopt 검증은 manifest 및 `SHA256SUMS`의 허용 키·asset 집합을 엄격히 검사한다. 현재 검증기도 전체 asset 집합을 대조한다. 따라서 기존 checksum 파일에 ZIP만 추가하는 것은 호환되지 않는다.

- 제안하는 다음 manifest schema 3은 기존 키에 `app_bundles`를 추가한다. `app_bundles`는 complete locale을 키로 하고 각 값은 `chatgpt`, `claude` 두 키를 가진다. 각 record는 정확히 `asset`, `sha256`, `bytes`로 이루어지며 이름은 §2 규칙을 따른다. locale이 추가되거나 제외되면 bundle 집합도 같은 complete locale 집합을 따른다. `SHA256SUMS`는 manifest·installer·locale ZIP·앱 bundle ZIP을 포함한다. manifest 자신의 digest는 순환 참조하지 않으며 기존 checksum 방식에 따른다.
- 같은 release의 새 installer는 schema 3을 검증한다. base-aware adopt는 기존 schema 1·2 release도 기존 규칙으로 읽고 schema 3 base도 검증한다. 옛 installer가 schema 3을 읽을 수 있다고 약속하지 않는다. exact version 설치 시 해당 release의 installer 사용을 안내한다. 구버전 release 파일을 수정하지 않는다.
- candidate·published 검증은 manifest, checksum, 실제 release asset 집합과 각 ZIP 내부 inventory까지 대조한다. 기존 locale install/export/adopt는 앱 bundle을 대상 저장소에 설치하지 않는다.
- ZIP은 정렬된 경로·고정 timestamp 등으로 동일 exact source와 version에서 바이트 재현 가능해야 한다. 중복 경로, 경로 탈출, symlink, 필수 파일 부재, 예기치 않은 파일·manifest 키, digest 불일치는 실패한다. 중첩 ZIP에도 적용한다.
- 배포 순서는 schema 3 구현·과거 schema 호환 검증 → draft candidate 두 OS 검증 → 대상 앱의 비공개 등록 검증 → 사용자 승인 후 기존 release 절차에 따른 게시·published 검증이다. 문제가 있으면 이전 불변 release를 계속 사용하고 수정된 새 release를 만든다. 이미 공개된 asset을 덮어쓰지 않는다.

## 4. 검증과 지원 주장

1. 2 locale × 2 앱 × 6 스킬의 내부 ZIP 24개에 대해 source·reference·metadata·설치 단위, 경계 조건과 재현성을 검사한다. 새 검증 규칙은 assertion 수준 red-green을 남긴다.
2. schema 1·2 base와 schema 3, checksum 누락·추가·위조, candidate/published asset 누락·추가, 기존 installer 회귀를 검사한다. Linux와 Windows의 실제 검증 결과를 분리해 기록한다.
3. 각 앱에서 실제 생성물의 업로드·개별 등록·제거, reference 로딩 및 명시적 호출과 일반 요청의 행동을 계정·버전·날짜와 함께 관찰한다. 6개 묶음의 개별 토글 주장은 해당 실험이 없으면 하지 않는다. 게시·merge 테스트는 외부에 쓰지 않는 격리 대상 또는 모의 host를 사용한다.
4. 실제 앱 등록이 불가하거나 실패하면 산출물 정적 검증과 앱 지원 검증을 구분하고 미검증을 명시한다. 사용자 데이터나 타인에게 영향을 주는 실제 게시·배포는 별도 승인 없이 수행하지 않는다.

## 5. 명세 변경 기록

- 2026-12-24: Claude 내부 ZIP의 front matter 두 필드를 유지하도록 바꿨다(사용자 승인, 2026-12-24 대화 "2. 유지."). 두 필드를 지우면 `pr-review`·`review-round`처럼 외부에 쓰는 스킬이 자동으로 호출될 수 있고, 계정 동기화로 Claude Code에도 제한 없는 사본이 생긴다.
- 2026-12-24: 같은 날 !44 리뷰 지적에 따라 Claude 내부 ZIP을 plugin 형식으로 바꾸고 `LICENSE`를 넣었다. README가 안내하는 "Upload plugin"은 `.claude-plugin/plugin.json` 또는 최상위 `SKILL.md`를 요구하는데(2026-12-09 사용자 확인) 옛 구조 `<skill>/SKILL.md`에는 둘 다 없었다. 이미 등록된 스킬도 plugin 구조이고 두 필드를 유지한다. 새 ZIP의 앱 등록은 같은 날 `change-design` 하나로 확인했다(PLAN W-006).
