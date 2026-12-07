# 변경: installer의 skill 설치 범위 선택(`--skills`)

## Metadata

- **Change ID:** `2026-12-07-skill-install-option`
- **Status:** Accepted
- **Originator:** Chae Sangwon
- **Source:** 2026-12-07 대화. 사용자 요청 "현재 우리가 여러 스킬을 만들긴 했는데 AI 앱 자체에도 스킬을 등록할 수 있더라고. 그래서 프로젝트 범위에 스킬을 설치하는 기능을 옵션으로 두려고 하는데 플래그를 어떻게 하는 게 좋을까?"에 `install`·`adopt`의 `--skills all|agents|none`(기본값 `all`)을 제안했고, 사용자가 "세 값 모두 설계"로 `none`까지 설계 범위에 넣었습니다.
- **Parent:** [제품 기준](../../00-PROJECT.md) §5의 installer·번들 skill 구성요소와 D-002(locale skill bundle), D-006(읽기 전용 `adopt`와 adoption plan), D-008(base-aware 업그레이드 분류), D-010(`install` 대상 계약), D-030(옛 skill 폴더 검출)
- **Decision:** PROJECT §8의 D-034
- **Approval:** Chae Sangwon, 2026-12-07 대화. 설계할 값 세 개는 "세 값 모두 설계"로 정했고, 이 문서의 Draft(§1.5 확인 항목 다섯 개와 §2 설계)를 보고한 뒤 "추천안대로 승인"으로 승인했습니다. 승인 뒤에는 §3에 적은 상태 표시만 바꿨으므로, 승인한 내용은 이 문서를 처음 담은 commit의 판과 같습니다.
- **Execution:** [전역 TODO](../../02-TODO.md)의 T-087

## 1. Intent

### 1.1 문제

- 번들 skill 여섯 개는 locale artifact에 들어 있고, `install`은 언제나 `.agents/skills/`(Codex·Cursor·OMP)와 `.claude/skills/`(Claude Code)에 모두 씁니다. artifact 40개 경로 가운데 16개(`SKILL.md` 12개, Codex `agents/openai.yaml` 4개)입니다. `adopt`도 이 경로를 `copy` 정책으로 분류해 없으면 추가하라고 안내합니다.
- 같은 skill을 도구(앱·plugin·개인 폴더)에 등록한 사용자에게는 프로젝트 사본이 필요 없거나 중복됩니다. 2026-12-07 이 저장소의 Claude Code 세션 skill 목록에는 `change-design`과 `change-design:change-design`, `project-analysis`와 `project-analysis:project-analysis`가 함께 나왔습니다. 앞쪽이 프로젝트 사본, 뒤쪽이 plugin으로 등록한 사본입니다.
- 도구마다 같은 이름을 다르게 처리합니다(2026-12-07 공식 문서 확인).
  - Claude Code([skills](https://code.claude.com/docs/en/skills)): 개인 `~/.claude/skills/`가 프로젝트 `.claude/skills/`보다 우선합니다. plugin skill은 `/plugin-name:skill-name`으로 프로젝트 사본과 함께 로드됩니다. claude.ai 계정에서 동기화한 skill은 같은 짧은 이름의 로컬 skill이 있으면 `/anthropic-skills:<name>`으로만 실행됩니다. 문서는 `.agents/skills/`를 언급하지 않습니다.
  - Codex([Build skills](https://learn.chatgpt.com/docs/build-skills)): 저장소 `.agents/skills`와 사용자 `$HOME/.agents/skills` 등을 읽고, 이름이 같으면 합치지 않고 둘 다 보여 줍니다. 명시 호출 정책은 skill 폴더 안의 `agents/openai.yaml`에 있습니다.
  - Cursor([Agent skills](https://cursor.com/docs/context/skills), 현재 `docs.grok.com`으로 넘어감): 프로젝트와 사용자 범위의 `.agents/skills/`, `.cursor/skills/`와 호환용 `.claude/skills/`, `.codex/skills/`를 읽습니다. 같은 이름의 처리는 문서에 없습니다.
  - OMP: 하위 에이전트가 [oh-my-pi `docs/skills.md`](https://github.com/can1357/oh-my-pi/blob/main/docs/skills.md)에서 본문이 같으면 하나만 남기고 다르면 우선순위가 낮은 쪽에 namespace를 붙인다고 보고했습니다. 직접 확인하지는 않았습니다.
- 지금 빼려면 손으로 지워야 합니다. `.claude/skills/`는 TEMPLATE_GUIDE §4가 생략을 허용하고 artifact `check-docs.py`도 통과합니다. `.agents/skills/`를 지우면 `check-docs.py`가 `Skill source is missing`·`Skill files are missing`으로 실패하고, skill 폴더를 가리키는 상대 링크가 깨집니다. 링크는 locale마다 11개(`AGENTS.md` 4, `docs/template/DOCS_GUIDE.md` 5, `docs/template/TEMPLATE_GUIDE.md` 2)이고, 그 가운데 7개는 적용 저장소가 고치지 않는 템플릿 소유 폴더에 있습니다.

### 1.2 기대 결과

- `install`·`adopt`에서 프로젝트 범위 skill을 전부 쓰기, `.agents/skills/`만 쓰기, 쓰지 않기 가운데 고를 수 있습니다.
- 어느 값을 골라도 설치 직후의 artifact `check-docs.py`가 통과합니다.
- 옵션을 주지 않은 동작, release artifact와 그 검증은 지금과 같습니다.

### 1.3 범위와 비범위

- 범위: `scripts/installer.py`의 `install`·`adopt` 옵션과 adoption plan, artifact `check-docs.py`의 skill 생략 판정, en·ko payload 안내(`TEMPLATE_GUIDE.md`, `DOCS_GUIDE.md`, `TEMPLATE_RECORD.md`, `AGENTS.md`), root `AGENTS.md`, 테스트.
- 비범위: 사용자 범위나 앱에 skill을 설치·등록하는 기능, skill을 하나씩 고르는 선택, `export`·`list-locales`의 옵션, release manifest·artifact inventory·`SHA256SUMS`·`verify_release.py`, root README(공개된 `latest`를 설명하므로 D-030처럼 release 뒤에 바꿈), version·release note·release.

### 1.4 제약

- 사용자가 정한 것: 값 세 개(`all`, `agents`, `none`)를 모두 설계합니다.
- `install`은 대상 root 밖에 쓰지 않고, `adopt`는 대상 저장소를 고치지 않습니다(D-006, D-010).
- release artifact는 hash로 검증한 그대로 둡니다. 설치기는 검증한 뒤 어느 member를 쓸지만 고릅니다.
- `verify_release.py`는 과거 release의 installer가 만든 plan도 같은 규칙으로 검증합니다. 그래서 기본 동작에서는 published plan 계약(최상위 key 집합, `summary`·`upgrade_summary`의 status 집합)을 바꾸지 않습니다.
- D-033이 hash를 고정한 정본(`docs/template/DESIGN.md`, `docs/REVIEW_ROUND.md`, `docs/REVIEW.md`)은 고치지 않습니다. 고치면 두 skill의 대체 절과 다시 대조해야 합니다.
- 새 dependency는 없습니다.

### 1.5 미해결 질문

합의 때 확인할 것이었고, 2026-12-07 사용자가 다섯 항목 모두 아래 내용대로 승인했습니다.

1. 기본값은 지금 동작인 `all`입니다. 프로젝트 사본은 git으로 팀원과 CI agent에게 함께 가고, 저장소 `docs/`와 같은 판으로 유지됩니다.
2. 값 이름은 `all`, `agents`, `none`입니다. `agents`는 도구 이름이 아니라 `.agents/skills/` 디렉터리를 뜻합니다. Cursor는 두 경로를 모두 읽고 OMP도 그렇다고 보고됐습니다(§1.1). 그래서 도구 이름으로는 경로가 정해지지 않습니다.
3. 검사기는 번들 `SKILL.md` 12개가 하나도 없을 때만 생략으로 인정합니다(§2.3 C). 일부만 없으면 지금처럼 실패합니다.
4. adoption plan은 걸러낸 경로를 `paths`에서 빼고 새 `excluded` 목록에 둡니다(§2.3 B).
5. `AGENTS.md`의 「요청받은 경우에만 쓰는 스킬」에 "저장소에 skill 파일이 없으면 도구에 등록한 같은 이름의 skill을 쓴다"는 한 문장을 더합니다.

보류해도 되는 것입니다.

6. release 등급. 새 optional 옵션이라 minor 후보이며 release 때 정합니다.
7. Cursor에서 같은 이름의 skill이 두 번 보이는지와 OMP의 처리 방식. §1.1의 조사로 Claude Code와 Codex는 확인했고, 나머지는 §2.5의 중복 위험과 안내 문구에만 영향이 있습니다.

## 2. Spec

### 2.1 요구사항과 시나리오

| 요구사항 ID | 요구사항 | 상황·입력 | 관찰 가능한 결과 | 검증 방법 |
|---|---|---|---|---|
| R-001 | 옵션을 주지 않거나 `all`이면 지금과 같이 설치한다 | `install`을 `--skills` 없이, 또 `--skills all`로 실행 | artifact의 모든 파일을 쓰고 출력이 지금과 같다 | 기존 `install` 테스트와 `all` 명시 사례 |
| R-002 | `agents`는 Claude Code 사본만 쓰지 않는다 | `install --skills agents` | `.claude/skills/` 아래 6개를 쓰지 않고 `.claude/` 디렉터리도 만들지 않는다. 나머지는 모두 쓰고, 출력에 건너뛴 수가 있다 | `tests/test_install_release.py` 새 사례 |
| R-003 | `none`은 번들 skill 파일을 하나도 쓰지 않는다 | `install --skills none` | `.agents/skills/`·`.claude/skills/` 아래 16개를 쓰지 않고 두 디렉터리도 만들지 않는다 | 같은 파일 새 사례 |
| R-004 | 모르는 값은 아무것도 하기 전에 거부한다 | `install --skills claude` | 종료 코드 2, release를 받지 않고 대상에 쓰지 않는다 | 같은 파일 새 사례 |
| R-005 | `export`·`list-locales`는 옵션을 받지 않는다 | `export --skills none` | 인자 오류. `export`는 언제나 전체 artifact를 낸다 | 같은 파일 새 사례 |
| R-006 | `adopt`의 기본 plan은 지금 형식 그대로다 | `adopt`를 `--skills` 없이 실행(최초·`--base-version` 모두) | plan에 `skills`·`excluded` key가 없고 `summary`·`upgrade_summary`가 지금과 같다 | 기존 `adopt` 테스트와 key 부재 assertion, `tests/test_verify_release.py` |
| R-007 | 최초 `adopt`는 걸러낸 경로를 따로 보고한다 | `adopt --skills none`, 대상에 `.claude/skills/bugfix/SKILL.md`만 있음 | `artifact/`는 전체 artifact다. plan 최상위에 `skills: "none"`과 `excluded` 16개가 있고, 그 경로는 `paths`·`summary`에 없다. 대상에 있는 경로와 없는 경로의 `reason`이 다르다. 대상은 바뀌지 않는다 | `tests/test_install_release.py` 새 사례 |
| R-008 | 업그레이드 `adopt`는 base와 current의 합집합에 같은 규칙을 쓴다 | `adopt --base-version X --skills agents`, base에만 있는 `.claude/skills/design/SKILL.md` 포함 | 그 경로를 포함한 `.claude/skills/` 경로가 `excluded`에만 있고 `upgrade_summary`에 세지 않는다. `excluded` 항목에 `base_sha256`이 있다 | 같은 파일 새 사례 |
| R-009 | `adopt` 터미널 요약이 선택을 알린다 | R-007의 실행 | 선택값, 걸러낸 수, 대상에 이미 있는 걸러낸 경로가 출력된다 | stdout assertion |
| R-010 | 검사기는 번들 skill이 모두 없을 때 통과한다 | artifact에서 번들 `SKILL.md` 12개와 `agents/openai.yaml` 4개를 지움 | 종료 코드 0, `Bundled skills omitted (allowed)` note, 번들 skill 폴더를 가리키는 링크는 note로만 보고 | `template/common/tests/test_check_docs.py` 새 사례, red-green |
| R-011 | 번들 skill이 하나라도 있으면 지금 규칙 그대로다 | `change-design`의 두 사본만 지움 | `Skill files are missing`과 깨진 링크로 실패한다(D-030의 옛 폴더 검출 유지) | 같은 파일 새 사례와 기존 사례 |
| R-012 | 걸러낸 artifact는 바로 검사를 통과한다 | en·ko artifact를 `agents`·`none` 규칙으로 걸러냄 | 네 경우 모두 `scripts/check-docs.py`가 종료 코드 0 | `tests/test_export_template.py` 새 사례 |
| R-013 | 안내 문서가 선택과 그 결과를 설명한다 | §2.3 D의 문서 | en·ko가 같은 구조로 설명하고 root `AGENTS.md`도 같은 문장을 둔다 | `python3 scripts/check-locales.py --require-stable`, `python3 scripts/check-docs.py`, 리뷰 |
| R-014 | release 형식은 바뀌지 않는다 | 구현 diff | manifest schema, artifact inventory, `SHA256SUMS` 생성, `verify_release.py`가 그대로다 | diff 범위 확인, `tests/test_package_release.py`·`tests/test_verify_release.py` |

### 2.2 대안과 선택 이유

**옵션의 모양**

| 안 | 내용 | 판단 |
|---|---|---|
| 변경 없음 | 필요한 사람이 손으로 지움 | 기각. `.agents/skills/`를 지우면 검사기 실패와 템플릿 소유 문서의 링크 깨짐을 적용 저장소가 풀 수 없고, 업그레이드마다 반복합니다 |
| `--no-skills` | 전부 또는 없음 | 기각. Claude 쪽만 도구에 등록하고 Codex·Cursor·OMP는 프로젝트 사본을 쓰는 경우(이 세션의 중복 사례)를 다루지 못합니다 |
| `--skills all\|agents\|none` | 디렉터리 단위 선택 | 선택. `agents`는 이미 허용된 생략이라 설치기 필터만으로 되고, `none`은 검사기 예외 하나로 됩니다 |
| `.claude`만 남기는 값 | `.agents/skills/` 생략 | 넣지 않음. 검사기가 `.agents` 사본을 원본으로 요구해 규칙이 하나 더 필요하고, 요청한 경우가 없습니다 |
| skill별 선택 | `--skip-skill NAME` 등 | 기각. 수요가 없고, 검사기가 의도한 일부 생략과 실수(D-030의 옛 폴더 잔존)를 구분하지 못합니다 |
| 일반 경로 제외 | `--exclude PATH` | 기각. `AGENTS.md` 같은 핵심 파일도 뺄 수 있어 artifact의 정합이 깨집니다 |
| 사용자 범위·앱에 설치 | `~/.claude/skills` 등에 씀 | 기각. 대상 root 밖에 쓰지 않는 계약(D-010)과 맞지 않고, 앱 등록은 설치기가 다룰 파일 경로가 아닙니다. 등록할 파일은 `export` 출력에서 가져갑니다 |
| skill 없는 artifact 별도 배포 | locale마다 asset 두 개 | 기각. release asset, manifest schema와 검증이 두 배가 됩니다 |

**adoption plan의 모양**

| 안 | 판단 |
|---|---|
| `paths`에 새 status `excluded` | 기각. `verify_release.py`가 published plan의 status 집합을 고정해 검증하고 과거 release도 같은 규칙으로 검증합니다 |
| 별도 `excluded` 목록, 기본값에서는 key 없음 | 선택. 기본 plan은 그대로이고, 선택했을 때만 key가 늘어납니다(`stability: experimental`) |
| 걸러낸 경로를 plan에서 아예 뺌 | 기각. 대상에 이미 있는 skill 파일을 어떻게 할지 알려 줄 곳이 없습니다 |
| `artifact/`에서도 뺌 | 기각. `artifact/`는 `export`와 같은 검증된 artifact이고, 도구에 등록할 파일의 출처입니다 |

**검사기의 생략 판정**

| 안 | 판단 |
|---|---|
| 번들 `SKILL.md`가 모두 없을 때만 생략 인정 | 선택. 일부 누락과 옛 폴더 잔존은 지금처럼 잡습니다 |
| skill마다 두 사본이 다 없으면 인정 | 기각. D-030이 쓰는 `change-design` 누락 검출을 잃습니다 |
| 선택값을 파일에 기록하고 검사기가 읽음 | 기각. 새 계약 파일이나 prose 해석이 필요합니다 |
| payload 링크를 code span으로 바꿈 | 기각. `all`에서도 skill 경로 링크 검증을 잃습니다 |

### 2.3 설계와 계약

**A. CLI**

```sh
python3 installer.py install --version {{VERSION}} --locale {{LOCALE}} --repo-root {{EMPTY_OR_NEW_TARGET}} --skills agents
python3 installer.py adopt --version {{VERSION}} --locale {{LOCALE}} --repo-root {{EXISTING_REPOSITORY}} --output {{EMPTY_OUTPUT_DIR}} --skills none
```

- `install`과 `adopt`에만 `--skills {all,agents,none}`을 두고 기본값은 `all`입니다. 값 검사는 인자 해석 단계에서 끝나 release를 받기 전에 실패합니다.
- 걸러낼 경로는 skill 이름 목록이 아니라 경로 접두어로 정합니다. `agents`는 `.claude/skills/`, `none`은 `.agents/skills/`와 `.claude/skills/`입니다. 번들에 skill이 늘어도 규칙은 그대로입니다.
- `install`: release 검증과 빈 대상 preflight(D-010)는 그대로 하고, 걸러낸 member를 뺀 나머지만 씁니다. `all`이 아니면 출력 끝에 건너뛴 파일 수와 선택값을 붙입니다.

**B. adoption plan**

- `artifact/`는 선택과 상관없이 전체 검증 artifact입니다.
- `all`이면 plan의 byte가 지금과 같습니다.
- `agents`·`none`이면 최상위에 두 key를 더합니다. `format_version`(최초 1, 업그레이드 2)과 `stability: experimental`은 그대로입니다.
  - `skills`: 선택값
  - `excluded`: 걸러낸 경로의 목록(path 순). 항목은 `path`, `target`, `target_sha256`, `artifact_sha256`, `reason`이고 업그레이드 plan에서는 `base_sha256`도 둡니다. current release에 없는 경로의 `artifact_sha256`은 null입니다.
- 걸러낸 경로는 `paths`에 넣지 않고 `summary`·`upgrade_summary`에서 세지 않습니다. 업그레이드에서는 base와 current의 합집합에 같은 접두어 규칙을 씁니다.
- `reason`은 대상 상태에 따라 나눕니다. 대상에 없으면 도구에 등록한 skill을 쓰라는 안내, 일반 파일로 있으면 "그대로 두거나, 도구 등록본으로 바꿀 때 프로젝트 수정을 확인한 뒤 손으로 지운다", 그 밖의 상태(symlink 등)면 그 상태를 알리고 그대로 둔다는 안내입니다. 걸러낸 경로는 `blocked`로 분류하지 않습니다. 쓰지 않을 경로라 정리할 필요가 없고, 도구 등록본을 가리키는 symlink일 수 있기 때문입니다.
- 터미널 요약은 지금 출력 뒤에 선택값, 걸러낸 수, 대상에 이미 있는 걸러낸 경로를 적습니다.

**C. artifact 검사기(`template/common/scripts/check-docs.py`)**

- 번들 생략 상태: `SKILL_PAIRS`의 `SKILL.md` 12개 가운데 경로 항목이 하나도 없음(symlink 포함)입니다.
- 생략 상태이면 `check_skill_copies`는 `Bundled skills omitted (allowed)` note만 남기고, `check_relative_links`는 대상이 번들 skill 폴더(`.agents/skills/<번들 이름>/`, `.claude/skills/<번들 이름>/`) 안인 깨진 링크를 오류 대신 note로 셉니다. `check_skill_configs`는 지금도 `SKILL.md`가 없으면 건너뜁니다.
- 생략 상태가 아니면 모든 판정이 지금과 같습니다.
- root의 무인자 wrapper는 root 사본 여섯 개를 그대로 두므로 영향이 없습니다.

**D. 안내 문서(en·ko payload, 표시한 곳은 root도)**

- `docs/template/TEMPLATE_GUIDE.md` §2: `install`·`adopt` 명령 뒤에 `--skills` 설명, plan의 `skills`·`excluded`, 업그레이드 때 같은 값을 다시 주는 것, 선택을 `TEMPLATE_RECORD.md`에 적는 것을 둡니다. §4 skill 항목의 "`.claude/skills/` 복제본을 생략해도 됩니다"를 `--skills agents`로 바꾸고, `none`의 주의(팀원·CI agent에게 공유되지 않음, 도구에 등록하는 skill은 같은 release를 `export`한 skill 폴더를 `agents/openai.yaml`까지 통째로 가져가 저장소 `docs/`와 판을 맞춤)를 적습니다. `all`이어도 Claude Code의 개인 `~/.claude/skills/` 사본이 프로젝트 사본보다 우선한다는 점을 함께 적습니다.
- `docs/template/DOCS_GUIDE.md` 적용 체크리스트의 skill 항목: `--skills` 값에 따라 확인할 것을 나눕니다.
- `docs/TEMPLATE_RECORD.md` 「보존·제외」: `all`이 아닌 `--skills` 값을 적으라고 더합니다.
- `AGENTS.md`(root 포함) 「요청받은 경우에만 쓰는 스킬」: 저장소에 그 경로가 없으면 도구에 등록한 같은 이름의 skill을 쓰고, 그것도 없으면 사용자에게 알린다는 한 문장입니다.
- root `docs/00-PROJECT.md` §5는 구현이 통합된 뒤에 바꿉니다.

**E. 오류 처리**

- 걸러낸 member는 쓰기 목록에서만 빠집니다. `install` 도중 실패하면 지금처럼 만든 경로를 되돌립니다.
- `adopt`는 걸러낸 경로도 `_adoption_target`으로 읽기만 합니다. 대상은 바뀌지 않습니다.

### 2.4 상위 설계에 미치는 영향

- D-002·D-021: 번들 구성은 그대로이고, 설치할 범위만 고릅니다.
- D-006: adoption plan에 선택했을 때만 쓰는 최상위 key 두 개를 더합니다.
- D-008: 걸러낸 경로를 업그레이드 분류에서 뺍니다.
- D-010: 대상 preflight는 그대로이고 쓰는 파일 집합만 줄어듭니다.
- D-028: `AGENTS.md` skill 절에 한 문장을 더합니다.
- D-030: `.agents/skills/change-design/SKILL.md`가 없으면 실패하는 규칙에 번들 전체 생략 예외가 생깁니다. 옛 `design` 폴더 검출은 번들이 하나라도 있을 때만 동작합니다.
- TEMPLATE_GUIDE §4의 `.claude/skills/` 수동 생략 안내를 `--skills agents`로 대신합니다.

### 2.5 위험·호환성·rollback

- 호환: 기본값이 지금 동작이고 기본 plan이 같아, 과거 release를 포함한 published 검증이 그대로 통과합니다. 옵션이 없는 옛 installer에 `--skills`를 주면 인자 오류로 끝납니다. installer와 release version은 짝을 맞춰 쓰는 규칙이 이미 있습니다.
- 공유: `none`이나 `agents`로 설치하면 도구에 등록하지 않은 팀원과 CI agent는 해당 skill을 쓰지 못합니다. TEMPLATE_GUIDE에 적습니다.
- 판 어긋남: 도구 등록본은 저장소와 따로 업그레이드되므로 `docs/`의 정본과 판이 어긋날 수 있습니다. `change-design`·`review-round`는 그 정본을 가리키는 adapter입니다. 같은 release에서 export한 파일을 등록하라고 안내합니다.
- 업그레이드에서 값을 빠뜨리면 걸러냈던 skill이 `missing`으로 나타납니다. `adopt`는 대상에 쓰지 않으므로 데이터 손실은 없고, `TEMPLATE_RECORD.md`에 적은 값으로 알아차리게 합니다.
- 검사기의 전체 생략 판정은 번들 전체를 실수로 지운 경우를 잡지 못합니다. note에 생략을 출력해 보이게 합니다.
- 중복: `all`인 저장소에서 같은 skill을 도구에도 등록하면 Claude Code(plugin·계정 동기화)와 Codex에서 두 번 보입니다(§1.1). Claude Code의 개인 폴더 사본은 프로젝트 사본을 가립니다. Cursor와 OMP는 §1.5의 7번입니다.
- rollback: 설치기 옵션과 검사기 예외를 되돌리면 됩니다. release 형식이 바뀌지 않아 공개 release를 되돌릴 필요는 없습니다. 이미 `none`으로 설치한 저장소가 옛 검사기로 돌아가면 실패하므로, 검사기는 skill과 같은 판으로 유지합니다(둘 다 `copy` 정책).

### 2.6 완료 조건과 미해결 사항

- 이 문서는 설계 합의까지를 다룹니다. 구현은 프로젝트 관례대로 설계 MR과 나눈 별도 MR에서 합니다.
- 구현 완료: 구현 branch에서 R-001~R-014의 검사가 통과하고, R-010은 검사기 예외를 잠시 되돌려 실패하는 것을 확인합니다. `python3 -m unittest discover -s tests -v`, `python3 scripts/check-docs.py`, `python3 scripts/check-locales.py --require-stable`를 마지막 변경 뒤에 실행합니다.
- 통합 완료: GitLab `main`에 MR이 merge되고 GitHub `main`에 fast-forward됩니다.
- release·공개는 이 변경의 완료 조건이 아닙니다.
- 남은 질문은 §1.5입니다.

## 3. 변경 기록

- 2026-12-07: Draft 작성.
- 2026-12-07: 사용자가 "추천안대로 승인"으로 §1.5의 1~5번과 §2를 승인했습니다. Metadata의 `Status`·`Decision`·`Approval`, §1.5 머리말, 이 기록만 바꿨고 요구사항과 설계는 Draft와 같습니다. §1.5의 6·7번은 계속 보류입니다.
