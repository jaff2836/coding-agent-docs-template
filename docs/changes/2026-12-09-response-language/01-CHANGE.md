# 변경: 긴 세션의 응답 언어 유지

## Metadata

- **Change ID:** `2026-12-09-response-language`
- **Status:** Accepted — `AGENTS.md` 문구(R-001)만 구현합니다. 도구별 재주입 양식(R-002~R-005)은 고려 단계로 보류합니다
- **Originator:** Chae Sangwon
- **Source:** 2026-12-09 대화. 사용자 관찰 "한국어로 Claude와 일할 때 세션이 많이 길어지면 어느 순간부터 영어로 답변하더라고", "대화 요약 한 번은 괜찮은 데 여러 번 하면 어느 순간부터 섞이더라". 지원 도구 전체(Claude Code, Codex, Grok Build(옛 Cursor), OMP)에 통하는 방안을 선호합니다.
- **Parent:** [제품 기준](../../00-PROJECT.md) §5의 템플릿 소유 폴더와 선택 파일(D-023, D-037), en·ko `AGENTS.md` Communication, `docs/template/TEMPLATE_GUIDE.md` §4
- **Decision:** PROJECT §8의 D-040
- **Approval:** Chae Sangwon, 2026-12-09 대화. 후보 넷(`AGENTS.md` 문구 강화, 도구별 설정 파일 배포, 복사용 양식 제공, 개인 설정) 가운데 "1과 2-b를 준비하자"로 문구 강화와 복사용 양식을 골랐고, Draft를 본 뒤 "일단 AGENTS.md에 넣는 건 확정으로 하고, 위의 2-b 옵션은 일단 고려만"이라고 정했습니다. §1.5 질문에는 "(a), 동의, 갱신, 안내 한 줄만"으로 답했습니다.
- **Execution:** [전역 TODO](../../02-TODO.md)의 T-097

## 1. Intent

### 1.1 문제

- 응답 언어 규칙은 ko `AGENTS.md` 149줄 가운데 14번째 줄(Communication 첫 항목)과 110번째 줄(보고 단계)에 이미 있습니다. 그래도 긴 세션에서 대화 요약이 여러 번 쌓이면 영어가 섞입니다. 한 번 요약한 뒤에는 괜찮았습니다(사용자 관찰). 이 drift는 Claude Code에서만 보고됐습니다.
- 지침 파일이 사라져서 생기는 문제는 아닙니다. 하위 agent 조사로는 Claude Code와 Codex가 요약 뒤 `AGENTS.md`를 다시 넣고(Codex는 소스로만 확인), OMP는 매 요청 system prompt에 싣습니다. Grok Build는 확인하지 못했습니다.
- 원인은 추론입니다. 요약문이 쌓일수록 대화 앞쪽의 규칙보다 최근 context(영어 tool 출력, 코드, 요약문)가 더 크게 작용하는 것으로 봅니다. OMP의 기본 요약 prompt는 영어이고 언어를 유지하라는 지시가 없습니다. 다른 도구의 요약 prompt는 확인하지 못했습니다.
- 사용자 설정 `~/.claude/settings.json`에는 이미 `"language": "Korean"`이 있고, 이 값은 system prompt에 들어갑니다(2026-12-09 세션에서 확인).

### 1.2 기대 결과

- 네 도구가 공통으로 읽는 `AGENTS.md`가 적용 범위(다른 언어의 tool 출력·코드·인용 문서, 여러 번의 요약)와 요약문의 언어까지 정합니다.
- 보류: 요약 때나 매 턴 언어 규칙을 다시 넣고 싶은 저장소와 사용자는, 템플릿이 제공하는 도구별 설정을 골라 복사할 수 있습니다.

### 1.3 범위와 비범위

- 범위: en·ko payload와 root의 `AGENTS.md` Communication 첫 항목.
- 보류(고려만): `docs/template/tools/`의 새 양식, 그 양식을 소개하는 `TEMPLATE_GUIDE.md`·`DOCS_GUIDE.md` 변경, manifest inventory.
- 비범위: 실행되는 설정 파일(`.claude/settings.json`, `.codex/`, `.cursor/hooks.json`, `.omp/` 등)을 artifact에 직접 넣는 것, 사용자 범위 설정을 바꾸는 것, 언어별 자동 감지.

### 1.4 제약

- 템플릿 원칙: 공통 규칙의 정본은 `AGENTS.md`이고 도구마다 복제하지 않습니다(`docs/template/TEMPLATE_GUIDE.md` §4).
- `docs/template/DESIGN.md`·`docs/REVIEW_ROUND.md`·`docs/REVIEW.md`는 D-033이 hash를 고정했으므로 이 변경에서 고치지 않습니다.

### 1.5 결정한 질문

2026-12-09 사용자 답입니다. 2~5번은 보류한 양식을 다시 진행할 때 적용합니다.

1. 양식의 모양: (a) Markdown 하나(`docs/template/tools/RESPONSE_LANGUAGE.md`)에 도구별 설정 조각과 설명을 둡니다.
2. 주입 시점: 요약 직후 한 번, 매 턴, 요약문 자체를 그 언어로 쓰게 하는 설정 가운데 무엇을 기본으로 둘지는 사용자 개인 설정으로 먼저 시험한 뒤 정합니다. 하위 agent 보고로는 Claude Code와 Codex가 요약 뒤 `AGENTS.md`를 이미 다시 넣으므로, 요약 직후 주입은 그 단계를 되풀이하는 데 그칠 수 있습니다. 요약문 언어 지정에는 Codex `compact_prompt`, OMP extension의 `session.compacting`, `/compact <지시>`(OMP, Grok CLI)가 있습니다. Claude Code에서 요약 지시를 주는 방법은 조사하지 않았습니다.
3. Grok Build 절은 Grok Build 사실 정리 변경(T-098)에 맞춰 씁니다.
4. OMP는 `AGENTS.md`가 매 요청 system prompt에 있으므로 안내 한 줄만 둡니다.
5. 양식을 도구별 파일로 나누지 않으므로, 설치할 하네스를 고르는 installer `--harness`(T-100)가 거를 양식 파일은 없습니다.

## 2. Spec

### 2.1 요구사항과 시나리오

| 요구사항 ID | 요구사항 | 상황·입력 | 관찰 가능한 결과 | 검증 방법 |
|---|---|---|---|---|
| R-001 | `AGENTS.md` 언어 규칙이 적용 범위와 요약문의 언어를 정한다 | en·ko payload와 root `AGENTS.md`의 Communication 첫 항목 | 다른 언어의 tool 출력·코드·인용 문서, 여러 번의 요약 뒤에도 같다는 것과, 요약문도 그 언어로 쓰고 규칙을 남긴다는 것이 있다 | 대조, `python3 scripts/check-locales.py --require-stable` |
| R-002 | (보류) 도구별 재주입 양식을 제공한다 | `docs/template/tools/` | 도구마다 요약 직후 주입, 매 턴 주입, 요약문 언어 지정, 설정 위치(프로젝트·개인), trust 조건, 확인한 도구 버전이 있다 | 대조, 도구별 수동 확인 기록 |
| R-003 | (보류) 양식은 복사할 때만 쓰인다 | `install`·`adopt` | 실행되는 설정 파일은 설치되지 않는다. 양식은 `copy` 정책으로 `docs/template/tools/`에만 있다 | manifest, `tests/test_export_template.py` |
| R-004 | (보류) 안내 문서가 양식을 가리킨다 | `docs/template/TEMPLATE_GUIDE.md` §1·§4, `DOCS_GUIDE.md` 지도 | 언제 복사하는지, 개인 설정과 프로젝트 설정의 차이, Windows 주의가 있다 | 대조, `check-docs.py` |
| R-005 | (보류) en·ko parity를 유지한다 | 새 양식과 바뀐 절 | 같은 구조와 같은 설정 조각(언어 값만 다름) | `check-locales.py --require-stable` |

### 2.2 대안과 선택 이유

| 대안 | 판단 |
|---|---|
| `AGENTS.md` 문구 강화 | 선택. 네 도구에 모두 적용되고 비용이 없습니다. 다만 규칙이 이미 있으므로 이것만으로는 효과가 작을 수 있습니다 |
| 실행되는 설정 파일을 artifact에 넣음 | 기각. trust 검토(Codex는 hook hash마다, 템플릿 업그레이드로 바뀌면 다시), 적용 저장소의 기존 설정과의 병합, Windows 실행 차이, 도구 간 중복 주입 가능성(Grok Build가 `.claude/settings.json`의 hook도 읽는다는 보고)이 있습니다 |
| 복사용 양식 제공(D-037 방식) | 고려만. 쓰는 사람만 복사하고 기존 설정을 덮어쓰지 않습니다. 개인 설정 시험 결과를 본 뒤 다시 정합니다 |
| 개인 설정만 안내 | 양식을 진행하면 그 안의 "개인 설정" 항목으로 함께 다룹니다 |
| 규칙을 반복하거나 강조어를 더함 | 기각. 템플릿 자체 규칙(빈 강조어와 같은 내용의 반복을 지운다)과 충돌하고 효과의 근거가 없습니다 |

### 2.3 설계와 계약

**A. `AGENTS.md`**

ko Communication 첫 항목입니다. root `AGENTS.md`도 같은 문장입니다.

> 사용자에게 제공하는 설명, 작업 보고 및 리뷰 prose는 한국어로 작성하세요. 도구 출력·코드·인용한 문서가 다른 언어이거나 대화를 여러 번 요약한 뒤에도 같습니다. 대화를 요약할 때는 요약도 한국어로 쓰고 이 규칙을 요약에 남기세요.

en은 같은 구조로 English입니다.

> Write explanations, work reports, and review prose for the user in English. This holds even when tool output, code, or quoted documents are in another language, and after the conversation has been summarized several times. When you summarize the conversation, write the summary in English and keep this rule in it.

요약 문장이 실제 요약에 반영되는지는 도구마다 다릅니다. Codex는 요약을 서버에서 만들고, OMP는 별도의 요약 prompt를 씁니다(하위 agent 보고). 반영 여부는 확인하지 않았습니다.

**B. (보류) 양식**

`docs/template/tools/RESPONSE_LANGUAGE.md`. 하위 agent가 공식 문서와 소스로 조사한 내용이며 어느 조각도 실행해 보지 않았습니다.

| 도구 | 요약 직후 | 매 턴 | 위치와 조건 |
|---|---|---|---|
| Claude Code | `SessionStart` hook, matcher `compact`, stdout 한 줄 | `UserPromptSubmit` hook | 프로젝트 `.claude/settings.json` 또는 개인 `~/.claude/settings.json`. 개인 설정에는 `language` 키도 둡니다 |
| Codex | `SessionStart` hook, matcher `^compact$` | `UserPromptSubmit` hook | `.codex/hooks.json`(trusted 프로젝트) 또는 `~/.codex/`. hook 정의마다 trust 검토가 필요하고 바뀌면 다시 검토합니다. 개인 설정에는 `developer_instructions`를 둡니다 |
| Grok Build | 문서상 요약 직후 hook은 없습니다. 에디터는 `sessionStart`의 `additional_context`(대화당 한 번) | 에디터 `postToolUse`의 `additional_context`(tool 호출마다) | `.cursor/hooks.json`과 스크립트 파일, trusted workspace. CLI(`grok`)에는 context를 넣는 hook이 문서에 없습니다 |
| OMP | 안내 한 줄: `AGENTS.md`가 매 요청 system prompt에 있어 따로 넣지 않습니다 | 없음 | 없음 |

### 2.4 상위 설계에 미치는 영향

- en·ko `AGENTS.md` Communication 첫 항목이 길어집니다. 구조는 그대로입니다.
- 보류한 양식을 진행하면 D-037의 `docs/template/tools/`에 양식이 하나 늘고, artifact inventory와 `copy` 정책 경로가 locale마다 하나씩 늘어납니다.
- release: payload 변경이므로 다음 release에서 공개합니다. 등급은 release 때 정합니다.

### 2.5 위험·호환성·rollback

- 효과 불확실: 문구만으로 여러 번의 요약 뒤 drift가 줄어드는지는 시험하지 않았습니다. 사용자 개인 설정 시험 결과와 함께 보고, 효과가 부족하면 보류한 양식을 다시 정합니다.
- 적용 저장소: `AGENTS.md`는 `merge` 정책이므로 업그레이드 때 이 문장을 직접 병합합니다.
- rollback: 문구를 되돌립니다.

### 2.6 완료 조건

- 구현: R-001의 대조와 `python3 -m unittest discover -s tests -v`, `python3 scripts/check-docs.py`, `python3 scripts/check-locales.py --require-stable`을 마지막 변경 뒤에 실행합니다.
- 통합: GitLab `main`에 MR이 merge되고 GitHub `main`에 fast-forward됩니다. 공개는 다음 release입니다.

## 3. 변경 기록

- 2026-12-09: Draft 작성.
- 2026-12-09: 사용자가 `AGENTS.md` 문구를 확정하고 양식은 고려만 하기로 했습니다. §1.5 답을 기록하고 R-002~R-005를 보류로 바꿨습니다.
