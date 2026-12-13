# 변경: 문서 검사기의 미탐 수정과 보류한 CommonMark 차이 해소

## Metadata

- **Change ID:** `2026-12-13-checker-scope`
- **Status:** Accepted
- **Originator:** Chae Sangwon
- **Source:** 2026-12-09 bugfix 분석(분석 기준 `main` `468f608`) 결과와 2026-12-13 사용자 지시 "MR 올리고, 다음 수정 진행해 봐. 현재 올라간 MR 참고해 봐. 3 - 보류 목록도 고치고, en 지원, loc-3도 일단 고쳐 봐."
- **Parent:** [제품 기준](../../00-PROJECT.md) §12의 보류 항목과 D-020(적용 저장소 역제안 변경 §2.3.1 「남은 한계」), D-039(root 자기 적용). 배포 검사기의 지원 범위는 en·ko `docs/template/TEMPLATE_GUIDE.md` §3 마지막 문단과 root `docs/REVIEW.md` §9의 DFR-001이 정합니다
- **Decision:** PROJECT §8의 D-043
- **Approval:** Chae Sangwon, 2026-12-13 대화. 위 지시가 승인입니다. 2026-12-09 보고서의 결정 질문 세 개("보류 목록까지 함께 다시 정할까요?", "en 형식도 지원할까요?", "LOC-3은 지금 고칠까요?")에 모두 "고쳐 봐"로 답했습니다. 작업이 처음 제안한 MR 하나를 넘어 다섯 개로 나뉘는 것은 구현 때 정했고 이 문서 §3에 적었습니다
- **Execution:** [전역 TODO](../../02-TODO.md)의 T-103~T-107

## 1. Intent

### 1.1 문제

- 모든 적용 저장소가 쓰는 `template/common/scripts/check-docs.py`가 깨진 링크와 절 참조를 **놓치는** 경우가 있습니다. 2026-12-09 bugfix 분석이 확인한 것은 다음입니다.
  - `§2·§99`처럼 둘째 이후 절 번호를 검사하지 않거나 `§2·§4.1.7`을 `§4.1`로 자릅니다. ko payload가 쓰는 형식입니다. en payload의 `§2 and §4`, `§6, §7`, `§1–§4`는 처음부터 첫 번호만 검사합니다.
  - 닫히지 않은 괄호 링크 하나가 파일 나머지의 링크 검사를 끕니다. 문단 안의 닫히지 않은 `<!--`도 그렇습니다.
  - 들여쓴 코드 판정이 lazy continuation 줄 뒤에서 어긋납니다.
- D-020은 이 가운데 일부(닫히지 않은 `<!--`, container 안의 reference definition, setext 밑줄, 주석으로 시작하는 줄의 나머지, fence 닫는 줄 뒤 들여쓴 줄, `2.` 목록 marker)를 비용 대비 효과가 작다며 보류했습니다(PROJECT §12). 사용자가 이번에 이 보류도 풀기로 했습니다.
- maintainer 검사기 `scripts/check_locales.py`에는 두 가지 미탐이 있습니다. 인용 블록(`> ```)안의 코드 블록이 MAINTAINER §3의 검색 금지 검사를 피하고(LOC-1), 검색 선언 검사가 en·ko만 돌아 manifest에 locale을 더해도 그 locale은 검사하지 않습니다(LOC-3).

### 1.2 기대 결과

- 위 입력을 CommonMark가 읽는 대로 판정합니다. 깨진 링크와 틀린 절 참조는 보고하고, 코드 예시 안의 링크는 보지 않습니다.
- en·ko 문서가 실제로 쓰는 절 번호 형식을 모두 검사합니다.
- 기존 문서 검사 결과가 달라지는 곳은 모두 사실에 맞는 쪽입니다(새로 보고되는 오류는 실제로 틀린 참조입니다).

### 1.3 범위와 비범위

- 범위: `template/common/scripts/check-docs.py`와 그 테스트, `scripts/check_locales.py`와 그 테스트, en·ko `docs/template/TEMPLATE_GUIDE.md`의 §3 지원 범위 문단과 root `docs/template/` 사본, PROJECT §12·§13, root `docs/REVIEW.md`의 DFR-001.
- 비범위: 기준 parser와의 차분 검사를 CI에 넣는 것(PROJECT §12가 같이 보류한 항목이며 새 dependency입니다), setext heading 자체를 heading으로 해석하는 것(DFR-001이 문서화한 비지원 범위), Markdown을 CommonMark 전체로 구현하는 것, installer·release 형식.

### 1.4 제약

- 검사기는 표준 라이브러리만 씁니다. 새 production dependency는 없습니다.
- 더 엄격해지므로 적용 저장소에서 숨어 있던 깨진 링크와 틀린 절 참조가 새로 보고될 수 있습니다(D-020 R-001 때와 같은 성질). release note의 「적용 저장소용 상세」에 적습니다.
- `docs/template/DESIGN.md`·`docs/REVIEW_ROUND.md`·`docs/REVIEW.md`의 대체 절차 hash(D-033)는 건드리지 않습니다. root `docs/REVIEW.md`의 DFR-001만 고칩니다(root 프로젝트 소유 절).
- 같은 시기에 열린 MR !44(T-102·T-099, `codex/t102-t099-skills`)가 `check-docs.py`의 skill 복사 검사(278~400행 부근)와 `check_locales.py`의 skill 검사·fixture registry를 고칩니다. 이 변경은 링크·절·주석 파싱과 §3 검색 검사만 고쳐 겹치는 hunk가 없고, 시험은 그 MR의 시험이 쌓이는 파일 끝이 아닌 관련 시험 곁에 둡니다.

### 1.5 미해결 질문

없음. 아래 항목은 사용자가 결정했습니다.

- 목록 구분자는 en·ko payload가 실제로 쓰는 `·`, `, `, `and`, `to`와 범위 대시(`–`, `-`)로 하고, 둘째 이후 항목도 `§`를 반복하며, 범위는 양 끝만 검사합니다. ko의 `§2와 3`처럼 `§`가 없는 형식은 지원하지 않습니다.

## 2. Spec

### 2.1 요구사항과 시나리오

| 요구사항 ID | 요구사항 | 상황·입력 | 관찰 가능한 결과 | 검증 방법 | 구현 |
|---|---|---|---|---|---|
| R-001 | 이어 붙인 절 참조의 모든 절을 검사한다 | `[t](./T.md) §1·§99`, `§1 and §99`, `§1, §99`, `§1, §2, and §99`, `§1–§99`, `§1 to §99`, `§1·§2.1.7` | 없는 절마다 오류가 난다. 범위는 양 끝만 본다 | `template/common/tests/test_check_docs.py` red-green | T-103 |
| R-002 | 구분자는 다음 참조나 본문을 삼키지 않는다 | 링크 뒤 `§1, `에 가려진 inline code가 오고 그 뒤에 다른 문서의 절 참조가 이어지는 입력, `§1 and the rest`, `§1-based` | 오류 없음. 뒤의 참조는 그 문서에서 확인한다 | 같은 파일, 연결 공백을 풀면 실패하는 테스트 | T-103 |
| R-003 | 잘못된 inline destination 하나가 뒤의 검사를 끄지 않는다 | `[a](https://x/Foo_(bar` 뒤의 깨진 링크와 절 참조 | 뒤의 깨진 링크를 보고한다. `[x](a(b c).md)` 오탐은 사라진다 | 같은 파일 red-green, 차분 검사 | T-104 |
| R-004 | 문단 안의 닫히지 않은 `<!--`와 `<!-->`·`<!--->`는 그 뒤를 가리지 않는다 | `Write <!-- to open.` 뒤의 깨진 링크 | 보고한다. 줄 시작의 주석과 그 안의 링크는 계속 무시한다 | 같은 파일 red-green, 차분 검사 | T-105 |
| R-005 | 인용문·목록 항목 안의 닫히지 않은 `<!--`는 그 container가 끝나면 끝난다 | `> <!--` 뒤 container 밖의 깨진 링크 | 보고한다 | 같은 파일 | T-105 |
| R-006 | 주석으로 시작하는 줄의 나머지도 HTML block으로 본다 | `<!-- c --> [l](./x.md)` | 링크로 검사하지 않는다 | 같은 파일 | T-105 |
| R-007 | lazy continuation 뒤의 들여쓴 줄은 코드가 아니다 | `- item\nlazy\n\n    [x](./MISSING.md)` | 깨진 링크를 보고한다 | 같은 파일 | T-106 |
| R-008 | fence 닫는 줄·HTML block·정의 뒤의 들여쓴 줄은 다시 코드 판정을 받는다 | fence 닫는 줄 바로 뒤의 4칸 들여쓴 줄 | 문단 연속이 아니면 코드로 보고 링크 검사에서 뺀다 | 같은 파일 | T-106 |
| R-009 | 인용문·목록 항목 안의 reference definition을 검사한다 | `> [r]: ./MISSING.md` | 깨진 목적지를 보고한다. 문단 바로 다음 줄의 `[a]: ./x.md`는 정의가 아니다 | 같은 파일 | T-106 |
| R-010 | 문단을 끊지 못하는 `2.` marker와 setext 밑줄은 code span을 끊지 않는다 | `` `a\n2. b` `` | code span으로 판정한다. setext heading 자체는 해석하지 않는다(DFR-001) | 같은 파일 | T-106 |
| R-011 | MAINTAINER §3 검색 금지 검사가 인용 블록 안의 코드 블록도 본다 | `> ` 뒤의 ```` ```sh ```` 코드 블록 안의 독립 검색 명령 | 오류가 난다 | `tests/test_check_locales.py` | T-107 |
| R-012 | placeholder 검색 선언 검사와 root 위임 검사가 manifest의 모든 locale을 본다 | manifest에 세 번째 locale을 더하고 선언을 지움 | 그 locale의 오류가 난다 | 같은 파일 | T-107 |
| R-013 | 지원 범위 문서가 구현과 맞는다 | en·ko `docs/template/TEMPLATE_GUIDE.md`의 §3 마지막 문단, PROJECT §12, DFR-001 | 절 참조 형식과 풀린 보류 항목을 적고 남은 한계만 남긴다 | `check-locales.py`, 리뷰 | 각 MR |

### 2.2 대안과 선택 이유

| 대안 | 판단 |
|---|---|
| MR 하나로 전부 | 기각. 배포 검사기 diff가 크면 prview가 시간 초과(2026-11 MR !10)하고, 한 가지가 어긋나면 전체가 막힙니다. 다섯 개로 나눕니다 |
| 기준 parser(markdown-it-py)를 검사기에 넣음 | 기각. 표준 라이브러리만 쓰는 배포 검사기 계약(D-020)과 새 dependency 규칙에 어긋납니다. 차분 검사는 로컬 확인에만 씁니다 |
| 보류 항목은 문서에 한계로만 둠 | 사용자가 풀기로 했습니다 |
| 구분자 공백을 넉넉히 허용 | 기각. 가려진 inline code나 주석은 공백이 되어, `§2, ` 뒤에 가려진 inline code와 다른 문서의 절 참조가 오면 그 참조를 앞 문서의 절로 읽습니다. 구분자 양쪽은 한 칸만 허용합니다(구현 중 확인한 결함) |
| ko `§2와 3`처럼 `§` 없는 형식 지원 | 기각. 본문 속 숫자를 절 번호로 오인합니다 |

### 2.3 설계와 계약

- 절 참조 문법(R-001·R-002): `SECTION_ITEM = §\d+(\.\d+)*`, 구분자는 `·`, `–`, `-`(양쪽 공백 한 칸까지), `, `(뒤에 `and ` 가능), ` and `, ` to `이고 둘째 이후 항목도 `§`를 반복합니다. 번호는 구분자와 무관하게 `§N` 항목을 모아 각각 확인합니다.
- 나머지 요구사항의 설계는 해당 MR의 구현에서 정하고 이 문서 §3에 적습니다. 각 수정은 원인 한 곳을 겨냥하고, 회귀 테스트는 수정을 되돌리면 그 assertion에서 실패해야 합니다. 로컬 확인에는 기준 parser(markdown-it-py·cmark-gfm)로 합성 문서를 차분 비교합니다(검사기·CI에는 넣지 않음).

### 2.4 상위 설계에 미치는 영향

- D-020: 「남은 한계」 가운데 이 변경이 푼 항목을 PROJECT §12의 보류 문장에서 뺍니다. 기준 parser 차분 검사의 보류는 유지합니다.
- DFR-001(root `docs/REVIEW.md` §9): 해소한 항목을 범위 설명에서 빼고, 남은 비지원 범위(setext heading 해석, 여러 줄 링크 텍스트·reference definition, 그 밖의 HTML block 형식)는 유지합니다.
- D-039: root `docs/template/`을 ko와 같게 유지하는 규칙에 따라 가이드 문장 변경은 root 사본에도 함께 반영합니다.
- 적용 저장소: 검사가 엄격해집니다. `docs/template/TEMPLATE_GUIDE.md`는 `copy` 정책이고 `check-docs.py`도 `copy`라 업그레이드로 함께 갑니다.

### 2.5 위험·호환성·rollback

- 새로 보고되는 오류: 숨어 있던 깨진 링크와 틀린 절 참조입니다. 이 저장소의 root·en·ko artifact에서 MR마다 검사 대상 수와 오류 수를 전후로 비교합니다(T-103: root 343→406, en 59→67, ko 60→66, 오류 0).
- 새 오탐: 구분자가 본문을 삼키는 것이 가장 큰 위험이라 R-002를 시험합니다.
- rollback: MR을 되돌립니다. 검사기는 release 전이면 공개되지 않습니다.

### 2.6 완료 조건

- 구현: 요구사항마다 red-green 시험이 있고, 마지막 변경 뒤 `python3 -m unittest discover -s tests -v`, `python3 scripts/check-docs.py`, `python3 scripts/check-locales.py --require-stable`, en·ko artifact의 `scripts/check-docs.py`가 통과합니다.
- 통합: GitLab `main`에 MR이 merge되고 GitHub `main`에 fast-forward됩니다. T-103~T-106은 payload 변경이라 다음 release에서 공개하고, T-107은 maintainer 검사기라 release가 필요 없습니다.

## 3. 변경 기록

- 2026-12-13: 작성. 구현 순서와 MR 분할: T-103(R-001·R-002와 가이드 범위 문장), T-104(R-003), T-105(R-004~R-006), T-106(R-007~R-010), T-107(R-011·R-012).
- 2026-12-13: T-107 구현. R-011은 fence 파서가 인용 깊이를 기억하게 했고, R-012는 등록부에 없는 manifest locale을 오류로 보고합니다. 후자는 "세 번째 locale의 선언을 검사한다"가 아니라 "검사받으려면 sentinel을 등록해야 한다"를 강제합니다. sentinel은 locale의 검색 어휘를 독립적으로 쓴 입력이라 자동으로 만들 수 없기 때문입니다.
- 2026-12-13: T-105 구현. R-004~R-006은 판정을 `CommentOpenerSearch.comment_end`와 줄 문맥의 `comment_lines`로 모아 문맥과 마스킹이 같은 결정을 쓰게 했습니다. 줄 시작 `<!--`가 앞 줄에서 시작한 code span 안에 있으면 지금처럼 가려집니다(CommonMark에서는 HTML block 시작이 문단을 끊으므로 이것은 DFR-001의 알려진 차이이며 T-106의 문단 경계 정리에서 다룹니다). 한 줄짜리 주석 줄의 문맥 값은 `(True, True)`로 둡니다. 마커 검색이 `all(context)`를 쓰기 때문입니다.
- 2026-12-13: T-104 구현. R-003은 destination을 공백에서 끝내고 실패한 링크를 `](` 바로 뒤에서 다시 찾게 했습니다. 괄호 중첩 한도 32를 더한 것은 재개 지점을 앞으로 당기면 병적 입력이 이차 시간이 되기 때문입니다. 차분 검사의 새 오답 6건은 이 수정의 결과가 아니라 T-106의 대상(R-008)이 가려져 있다 드러난 것입니다.
- 2026-12-13: prview가 !48에서 닫히지 않은 `<!--`마다 문단을 다시 순회하는 이차 시간을 지적했습니다(차단 P2). 타당했고(2,000개 1.8초, 8,000개 27.8초) 이전 구현에는 없던 회귀였습니다. 문단 끝을 깊이별로 한 번만 구해 재사용하도록 고쳤고, R-004의 시험에 선형 시간 입력을 더했습니다.
- 2026-12-13: prview가 !47에서 꺾쇠 destination 실패 복구의 이차 시간을 지적했습니다(차단 P2). 타당했고(`[a](<` 6,000개 6.9초) 꺾쇠 destination은 이스케이프하지 않은 `<`를 갖지 못한다는 CommonMark 규칙으로 스캔을 끊어 고쳤습니다. R-003의 선형성 시험에 이 입력을 더했습니다.
- 2026-12-13: 리뷰 라운드 2에서 prview가 !46에 두 건을 더 지적했습니다(차단 P2). (1) `` `X.md` §1 and §99``처럼 더 긴 code span 안의 경로를 참조로 읽어 둘째 절까지 오탐을 넓혔습니다(타당. 이전 검사기도 첫 절은 같은 오탐이었음). 경로가 code span 전체일 때만 참조로 인정합니다. (2) 가이드가 쉼표 앞 공백을 허용하는 것처럼 읽혔습니다(타당. 문서와 구현의 불일치). 구현은 두고 가이드를 `and`·`to`는 앞뒤 한 칸, 쉼표는 뒤에만 한 칸, `·`·대시는 앞뒤 한 칸까지로 정확히 적었습니다.
- 2026-12-13: prview가 !46에서 가이드가 공백 제한을 밝히지 않아 `§1,  §99`(공백 두 칸)의 `§99`가 조용히 검사되지 않는다고 지적했습니다(차단 P2). 타당해 en·ko 가이드와 root 사본에 "구분자 앞뒤 공백은 한 칸까지"를 적었습니다.
- 2026-12-13: T-103 구현 중 구분자의 공백 폭 제한을 R-002에 더했습니다. 연결 공백을 넓게 허용하면 가려진 inline code 뒤의 다른 문서 참조를 앞 문서의 둘째 절로 읽는 오귀속이 생깁니다.

## 4. 분석에서 나온 항목

2026-12-09 `bugfix-quality-report.md`의 CD-1~CD-5, LOC-1·LOC-3이 이 변경의 대상입니다. 같은 분석의 B-1·B-2는 T-101(MR !45), PUB-1·INS-2·INS-3(installer·exporter), CD-7~CD-10, LOC-2·LOC-4·LOC-6, Q-1은 이 변경 범위 밖이라 따로 정합니다.
