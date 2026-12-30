# Maintainer 안내

> 이 문서는 source 저장소 maintainer가 locale artifact를 구성·검증·배포하고
> 이 저장소의 문서를 운영할 때 필요한 보충 규칙만 소유합니다. 적용 프로젝트용
> 정본은 [영문](../locales/en/docs/template/TEMPLATE_GUIDE.md)과
> [한국어](../locales/ko/docs/template/TEMPLATE_GUIDE.md) locale 가이드와 각 locale의
> `docs/template/DOCS_GUIDE.md`입니다.

## Metadata

- **Status:** Active
- **Owner:** Chae Sangwon
- **Last reviewed:** 2026-12-24
- **Review cadence:** source·artifact 경계, 배포 계약 또는 maintainer 문서 체계 변경 시

## 1. Source와 artifact 구조

- root `docs/`, `README.md`, `README.ko.md`와 maintainer 도구는 저장소 유지관리
  영역이며 artifact에서 제외합니다.
- `template/common/`은 언어 비의존 payload, `locales/<tag>/`는 BCP 47
  locale별 payload source입니다.
- `optional-skills/<tag>/<skill>/`은 앱용 ZIP으로만 배포하는 선택 skill의
  source입니다(D-045). `locales/manifest.json`에 넣지 않으며 installer가 설치하지
  않습니다.
- [manifest](../locales/manifest.json)의 닫힌 inventory만 exporter와 packager가
  합성합니다. 생성된 artifact를 직접 고치지 말고 source 또는 manifest를
  수정한 뒤 다시 export합니다.
- locale 안 `.agents`와 `.claude`의 같은 skill은 byte-identical해야 합니다.

구조·inventory·locale 상태를 바꾸면 `scripts/check-locales.py`와 exporter,
artifact 자체의 문서 검사를 함께 실행합니다.

root는 ko locale을 `--skills none`으로 자기 적용한 저장소입니다(D-039). root
`docs/template/`은 같은 commit의 `locales/ko/docs/template/`과 byte 단위로 같고,
적용 기준과 보존·제외한 경로는 [TEMPLATE_RECORD.md](./TEMPLATE_RECORD.md)에
있습니다. root는 번들 skill 사본과 도구 전용 파일(`.claude/`, `.cursor/`, `.omp/`)을
추적하지 않고, skill은 각 도구에 등록한 것을 씁니다.

| 문서 | 책임 |
| ---- | ---- |
| [00-PROJECT.md](./00-PROJECT.md) | 현재 제품 기준, 결정과 상세 설계 인덱스 |
| [02-TODO.md](./02-TODO.md) | 전역 변경·마일스톤·통합 상태 |
| [TODO_ARCHIVE.md](./TODO_ARCHIVE.md) | TODO에서 옮긴 완료 작업의 상세 기록 보관 |
| `docs/changes/<change-ID>/` | 변경별 Intent·Spec과 필요한 PLAN |
| [REVIEW.md](./REVIEW.md) | PR 리뷰 판단 기준 |
| [REVIEW_ROUND.md](./REVIEW_ROUND.md) | 명시적으로 시작한 리뷰 라운드 절차 |
| [CI.md](./CI.md) | runner 불문의 품질 게이트와 연결 확인 |
| [TEMPLATE_RECORD.md](./TEMPLATE_RECORD.md) | 자기 적용의 기준과 보존·제외 |
| `docs/template/` | ko artifact의 템플릿 소유 문서. 설계 절차는 [DESIGN_DOCS_GUIDE.md](./template/DESIGN_DOCS_GUIDE.md) |
| 이 문서 | source·artifact·배포와 maintainer 문서 운영의 보충 규칙 |
| [CHANGELOG.md](../CHANGELOG.md) | 공개 완료된 영문 릴리스 이력 |
| [CHANGELOG.ko.md](../CHANGELOG.ko.md) | 공개 완료된 한국어 릴리스 이력 |
| [REVIEWER_NOTES.md](../REVIEWER_NOTES.md) | 외부 리뷰어의 관찰 기록과 재요청 명령(영문). artifact 밖에서 release와 따로 고침 |
| [REVIEWER_NOTES.ko.md](../REVIEWER_NOTES.ko.md) | 같은 기록의 한국어판 |

## 2. 적용·배포 경계

새 프로젝트의 `install`, 기존 저장소의 읽기 전용 `adopt`, 빈 디렉터리로의
`export` 계약과 실제 병합 절차는 locale 가이드 §2가 소유합니다.

- [영문 적용 가이드](../locales/en/docs/template/TEMPLATE_GUIDE.md)
- [한국어 적용 가이드](../locales/ko/docs/template/TEMPLATE_GUIDE.md)

maintainer 문서에 status 표나 적용 절차를 복제하지 않습니다. 기존 저장소의
README, LICENSE, `.gitignore`, 지침, 결정과 프로젝트 소유 changelog는 자동
덮어쓰기 대상이 아닙니다. `adopt` report는 대상 밖에 만들고 사람이 충돌을
판단합니다.

root의 자기 적용은 release를 기다리지 않고 source를 따릅니다(D-039). ko
`docs/template/`을 고치는 MR은 root `docs/template/`도 같은 내용으로 고칩니다. root가
`merge` 정책 문서(`AGENTS.md`, `docs/REVIEW.md`, `docs/REVIEW_ROUND.md` 등)를 ko에
맞출지는 지금처럼 그 변경이 정합니다. `--skills none`이므로 ko skill을 고쳐도 root에
옮길 사본은 없습니다.

## 3. Source 검사와 placeholder 확인

source tree의 문서 계약은 다음 명령으로 검사합니다.

```sh
python3 scripts/check-docs.py
python3 -m unittest discover -s tests -p 'test_check_docs.py' -v
python3 scripts/check-locales.py --require-stable
```

`scripts/check-docs.py`의 **무인자 실행**이 maintainer source 검사입니다.
root `CHANGELOG.md`에서 현재 version 이력을 확인하고, 이 파일과 번역본
`CHANGELOG.ko.md`의 이력 안에 있는 절 번호 참조는 대조하지 않습니다. top-level `locales/`,
`template/`, `optional-skills/`는 재귀 문서 탐색에서 제외하므로, locale source와 선택
스킬은 `scripts/check-locales.py`로 확인합니다. `docs/locales/` 같은 중첩 경로는
제외하지 않습니다. 별도로 root `docs/template/`과 `locales/ko/docs/template/`의 파일
목록과 byte가 같은지 확인하며(D-039), 한쪽에만 있는 파일, 읽기 실패, 저장소 밖 경로와
내용 차이는 실패로 진단합니다. root에는 번들 skill이 없으므로 artifact 검사기는
`Bundled skills omitted (allowed)` note를 남기고 skill 폴더로 가는 링크를 note로만
셉니다.

root `docs/REVIEW.md`·`docs/REVIEW_ROUND.md`는 `locales/ko`의 같은 파일과 줄 단위로
대조합니다(D-019). 이 저장소가 채우는 부분인 REVIEW §6 전체와 §9 표의 행,
REVIEW_ROUND §2.1 리뷰어 표의 행은 ko heading으로 찾아 대조에서 뺍니다. heading이 정확히 한 번 나오지 않거나 그 밖에서 다르면 처음 다른 줄을 보고하며
실패합니다. root `README.md`·`README.ko.md`의 locale 표(첫 열 `Locale`)는 각
tag가 `locales/manifest.json`의 `complete` locale이고 상태 열이 `complete`인지
확인합니다. 표는 공개된 release를 설명하므로 공개 전 새 locale이 표에 없는
것은 허용하고, 공개 뒤 추가는 §5의 절차가 맡습니다.

`scripts/check-locales.py`는 `scripts/check_locales.py`의 `SKILL_SHARED_SECTIONS`에
등록한 절이 locale마다 등록된 skill 사이에서 같은 글인지도 대조합니다(D-027).
skill에 `<!-- template-skill-shared:<id> -->` marker를 더하거나 빼려면 이 등록을
함께 고칩니다.

CLI 인자를 하나라도 주면 canonical artifact checker에 위임합니다.
`--root <export된 artifact 경로>`는 artifact의 `docs/template/TEMPLATE_GUIDE.md` 이력을
검사하고 source 제외 범위나 root↔ko 의존성을 사용하지 않습니다.
`--root .`도 artifact 의미이므로 source 검사를 대신하지 않습니다.

root [`.gitattributes`](../.gitattributes)의 `* text=auto eol=lf`는 Windows를
포함한 maintainer checkout에서 텍스트를 LF로 유지합니다. payload source의
UTF-8·LF·최종 newline은 locale 검사로도 확인합니다. 이 attribute 파일은
artifact inventory에 포함되지 않으며 적용 프로젝트의 Git 설정을 바꾸지 않습니다.
배포하는 `.gitattributes`는 이 파일이 아니라 템플릿 파일의 경로별 규칙만 담은
[`template/common/.gitattributes`](../template/common/.gitattributes)입니다(D-046).

템플릿을 적용한 직후 실제 변경 폴더와 프로젝트 소유 문서에 남은
placeholder를 확인합니다. 검색 선언·rg/grep 명령의 정본은
[영문 가이드](../locales/en/docs/template/DOCS_GUIDE.md)와
[한국어 가이드](../locales/ko/docs/template/DOCS_GUIDE.md)의 placeholder 검색 절입니다.
해당 locale의 Bash·동일 shell 실행 순서를 따릅니다. DOCS_GUIDE는 지울 수 없는
문서라 TEMPLATE_GUIDE를 지운 적용 저장소에도 선언과 명령이 남습니다.
source locale 검사는 이 선언·참조·sentinel과 root 안내의 정본 위임을 확인합니다.
이 절의 코드 블록에는 위 세 source 검사 명령과 `#` 주석만 둘 수 있고(인용 블록 안의
코드 블록도 같습니다), 코드 블록 밖에도 locale 검색식에 걸리는 어휘를 옮겨 적지 않습니다. 검색 도구와 관계없이
적용됩니다.
locale 검색은 `docs/template/`을 통째로 제외하므로 안내 문서와 변경 양식의
설명·복사용 placeholder는 걸리지 않고, 프로젝트 기록 `docs/TEMPLATE_RECORD.md`의
미작성 칸은 걸립니다. 검색 0건을 적용 완료로 해석하지 않습니다. 전체
체크리스트는 locale `docs/template/DOCS_GUIDE.md`가 소유합니다.

## 4. 문서·도구 소유권

- root [AGENTS.md](../AGENTS.md)는 source 저장소 작업 규칙,
  locale `AGENTS.md`는 export되는 프로젝트 규칙입니다.
- 이 문서는 maintainer 상태·ID·release 기록 방식을, locale `DOCS_GUIDE.md`는 적용
  프로젝트 문서 체계를 소유합니다. root의 [DOCS_GUIDE.md](./template/DOCS_GUIDE.md)는
  ko 판의 사본이며 이 저장소에도 그대로 적용합니다.
- locale `TEMPLATE_GUIDE.md`와 `DOCS_GUIDE.md`는 적용 프로젝트가 읽는 정본이며
  en·ko 의미 parity를 유지합니다. 이 문서는 locale의 적용 절차, checklist 또는
  version history를 수동 복제하지 않습니다.
- locale `CHANGELOG_GUIDE.md`는 적용 프로젝트의 선택형 release note 규칙을
  소유합니다. 실제 changelog는 프로젝트 소유이므로 artifact inventory에
  포함하지 않습니다.
- `Template version`은 각 locale의 두 guide에서 release 대상 version을 맞춥니다.
  root `docs/template/`의 두 guide는 ko 사본이라 따로 맞추지 않습니다. exact source
  revision은 release gate에서 검증합니다.
- 문서 Metadata는 그 문서의 상태·책임만 나타냅니다. 독립적으로 배포되는
  runtime skill에는 프로젝트별 Owner·검토일 placeholder를 넣지 않습니다.
- `design-docs`와 `review-round` skill은 locale의 정본 절차를 가리키는 adapter이고,
  그 문서가 없을 때 쓰는 줄인 대체 절차를 각 skill의 `references/fallback.md`에 둡니다(D-032).
  `scripts/check_locales.py`의 `SKILL_FALLBACK_SOURCES`는 대체 절차를 마지막으로
  대조한 locale 정본의 sha256을 고정하고, 정본이 바뀌면 검사가 실패합니다(D-033).
  그때는 정본에서 바뀐 부분을 대체 절차와 대조해 필요하면 고친 뒤 hash를 갱신합니다.
  hash는 정본이 바뀌었다는 것만 알려 주므로, 대체 절차가 정본과 맞는지는 리뷰로
  확인합니다.
  `project-analysis`, `bugfix`, `refactor`, `pr-review`는 필수 절차를 같은 skill
  디렉터리의 본문과 reference에 둡니다.
- `bugfix`·`refactor`·`project-analysis`가 함께 쓰는 규칙은 공통 문서로 빼지 않고
  각 skill에 같은 글로 둡니다(D-027). skill 디렉터리 하나만 복사해도 동작해야 하기
  때문입니다. 그 절을 고칠 때는 등록된 skill 모두에서 똑같이 고치고, 한 skill에만
  맞는 문장은 marker가 없는 절에 씁니다.
- 외부 리뷰어의 동작처럼 release와 무관하게 낡는 관찰 기록은 root
  [REVIEWER_NOTES.md](../REVIEWER_NOTES.md)와
  [REVIEWER_NOTES.ko.md](../REVIEWER_NOTES.ko.md)에 같은 내용으로 두고, locale
  가이드에는 확인할 항목과 GitHub의 그 문서 링크만 둡니다(D-029).
- 외부 방법론 도구를 함께 쓰면 같은 역할의 정본을 하나만 지정합니다.
  PROJECT는 결정·정본 인덱스, TODO는 전역 변경 단위, 외부 산출물은 합의한
  상세 설계 또는 실행 상태만 소유하도록 경계를 기록합니다.
- 도구별 지침은 공통 규칙을 복제하지 않습니다. OMP 등 실제 consumer가
  요구하는 우선순위와 import 동작은 사용하는 version에서 확인합니다.

## 5. Release와 consumer 검증

release candidate는 clean exact source commit에서 package하고 tag·manifest·draft
asset provenance를 대조한 뒤, draft와 byte가 같은 asset을 loopback release
root로 제공해 공개 전에 latest·exact 설치, export와 adopt를 확인합니다.
`--base-version`에 직전 release를 주면 그 공개 asset도 같은 root로 제공해
base-aware adopt까지 확인하며, report의 base hash와 분류는 그 asset의 파일과 대조합니다. candidate는 draft가 prerelease로 표시되지 않았는지도
확인하고, source gate의 `git diff --check`는 commit 전체를 빈 tree와 비교합니다
(T-101). 공개 후에는 published verifier로 immutable
asset, latest·exact 설치, export와 지원 locale 경로를 확인합니다. published
검증은 Linux와 native Windows에서 모두 실행하며, 둘 다 Buildkite
`coding-agent-docs-template-linux-ci`·`coding-agent-docs-template-windows-ci`의
수동 build로 실행합니다([CI.md](./CI.md) §6). 검증기는 대상 판이
GitHub Latest여야 통과하므로 다음 판을 공개하기 전에 마칩니다. 그 release로 새
`complete` locale을 처음 공개했으면 공개 기록 PR에서 root `README.md`·
`README.ko.md`의 locale 표에 넣습니다. 무인자 문서 검사는 표에 없는 locale을
잡지 못합니다(§3).

source 변경을 적용 프로젝트에 이관할 때는 기록된 이전 revision과 새 revision을
원본 저장소에서 비교하고 프로젝트가 의도적으로 바꾼 내용을 보존합니다.
적용 프로젝트는 실제 복사 기준을 프로젝트 기록 `docs/TEMPLATE_RECORD.md`의
`Template source`·`Template revision`·`Template release`에 적고, 미커밋 또는
일부 반영을 exact release처럼 표시하지 않습니다. locale 가이드의
`Template version`은 `docs/template/` 내용의 판이며 프로젝트가 고치지 않습니다.

### 원격 저장소와 통합

개발 MR·리뷰·필수 CI는 private GitLab 저장소
`jaff2836-group/coding-agent-docs-template`([CI.md](./CI.md) §6)에서, 공개
`main`·release tag·GitHub Release는 `jaff2836/coding-agent-docs-template`에서
관리합니다. 두 저장소는 mirror가 아니며 release verifier의 기본 remote 이름은
각각 `origin`과 `github`입니다. 2026-10-28까지 개발 host였던 Cursor Origin은
비활성화했습니다. 그 전 기록의 `PR #N`은 Origin PR이고, GitLab MR은 `MR !N`으로
적습니다.

- MR은 GitLab에서 merge commit 방식으로 merge한 뒤 같은 merge commit을 GitHub
  `main`에 non-force fast-forward로 push합니다
  (`git push github <merge-commit>:refs/heads/main`). push 전에 GitHub `main`이
  그 commit의 조상인지 확인하고, push 뒤 두 remote의 `main`을
  `git ls-remote`로 대조합니다.
- GitLab 프로젝트는 MR의 source branch 삭제를 기본으로 켭니다. branch 삭제를
  맡기지 않은 merge에서는 merge 전에 그 MR의 source branch 삭제를 끕니다.
- GitHub에는 두 ruleset을 active로 유지합니다. `refs/heads/main` 대상은
  `non_fast_forward`·`deletion`으로 force push와 삭제를 막고 fast-forward push는
  허용합니다. `refs/tags/v*` 대상은 `update`·`deletion`으로 tag 갱신과 삭제를
  막으며 게시 전 candidate tag도 이 ruleset이 보호합니다. 설정을 바꾼 뒤와
  release candidate 전에 두 ruleset을 확인합니다. 목록 API
  `gh api repos/jaff2836/coding-agent-docs-template/rulesets`는 id와
  `enforcement`만 주므로, 각 id를
  `gh api repos/jaff2836/coding-agent-docs-template/rulesets/<id>`로 조회해
  `enforcement`·`conditions.ref_name`·`rules`·`bypass_actors`를 확인합니다.
- release tag의 정본은 GitHub의 annotated `v<SemVer>` tag입니다. candidate
  verifier는 원격에서 두 `main`의 일치와 GitHub annotated tag를 확인하고,
  실행하는 checkout의 로컬 annotated tag도 같은 source commit을 가리키며
  source가 동기화된 `main`의 조상이어야 합니다. GitLab 원격 tag는 verifier
  입력이 아니므로 GitLab에는 release tag를 동기화하지 않습니다. 비활성화한
  Origin에 남은 과거 tag도 release 근거로 쓰지 않습니다.
- stack된 MR은 부모를 merge한 뒤 target branch를 `main`으로 옮기고, 새 target에
  부모 외의 변경이 있으면 head를 갱신해 필수 CI를 다시 받습니다.

### 앱용 skill ZIP

release에는 complete locale마다 ChatGPT·Claude 묶음 ZIP이 하나씩 있습니다(D-042).
묶음을 푼 뒤 그 안의 skill ZIP을 앱에 하나씩 등록합니다. 두 앱의 ZIP 모두 plugin
형식이고 `SKILL.md`는 source와 같습니다. Claude용은 `agents/openai.yaml`만 뺍니다.

- 기본 skill을 더하거나 빼면 `scripts/package_release.py`의 `SKILLS`도 고칩니다. 다르면
  packaging이 실패합니다.
- 선택 skill은 `scripts/check_locales.py`의 `OPTIONAL_SKILLS`에 이름, fixture ID와
  assertion을, `OPTIONAL_SKILL_REFERENCES`에 `references/` 파일 이름을 등록합니다. 묶음에는
  등록한 파일만 들어갑니다. 모든 locale에 `SKILL.md`, `references/`,
  `agents/openai.yaml`이 있어야 하고 명시 호출 전용이어야 합니다. 등록하지 않은
  폴더가 있거나 규칙에 어긋나면 `scripts/check-locales.py`가 실패합니다.
- candidate 검증은 ZIP의 내용과 checksum만 확인합니다. 앱 등록과 호출 제한은 대상
  앱에서 직접 확인하고, 확인하지 않은 앱은 지원한다고 적지 않습니다.
  확인 범위가 바뀌면 `_app_bundle`이 만드는 `README.md`의 문구도 고칩니다.
- 앱에 등록한 skill은 저장소와 자동으로 맞춰지지 않습니다. skill이 바뀐 release를
  공개한 뒤에는 새 ZIP으로 다시 등록하고 이전 등록본을 제거합니다. root 작업도 등록한
  skill을 쓰므로(§1) 등록본과 `locales/ko/`의 skill이 같은지 확인합니다.

## 6. 릴리스 노트 소유권

- source 저장소의 공개 이력 정본은 [CHANGELOG.md](../CHANGELOG.md)와
  [CHANGELOG.ko.md](../CHANGELOG.ko.md)입니다.
- README는 현재 공개 동작만 설명하고 미래 작업은 [02-TODO.md](./02-TODO.md)
  또는 변경별 PLAN에 둡니다.
- 적용 프로젝트의 changelog 규칙은 locale
  `docs/template/CHANGELOG_GUIDE.md`가 소유합니다. artifact는 안내를 제공하지만 실제
  root `CHANGELOG.md`를 만들거나 기존 형식을 덮어쓰지 않습니다.
- 두 changelog에는 모든 판을 적습니다. 판마다 release 요약 아래 「적용 저장소용
  상세」(바뀐 것과 적용 저장소에서 확인할 것)를 둡니다(D-026).
- locale `docs/template/TEMPLATE_GUIDE.md` §6에는 현재 major의 판만 두고, 그 내용은 같은 판의
  「적용 저장소용 상세」와 같게 씁니다. 새 major를 낼 때 이전 major의 판을 §6에서
  지웁니다. 이 문서에는 이력을 복제하지 않습니다.

**Maintainer source의 공개 준비 예외:** version을 올리는 준비 commit에서는
현재 version의 plain heading에 `미공개 후보` 또는 `unpublished candidate`를
명시해 entry를 만들 수 있습니다. 공개 전에는 실제 release 링크나 공개 완료로
표시하지 않습니다. 공개 후 실제 release 링크와 검증 결과를 반영합니다.
빈 `Unreleased` 절을 기본으로 만들지 않습니다. 이 예외는 source 공개 준비에만
적용하며, 적용 프로젝트의 locale `CHANGELOG_GUIDE.md`가 정한 공개 후 기록
원칙은 유지합니다. 문서 checker의 heading 통과는 구조 확인이며 게시 완료
근거는 candidate·published release gate에서 확인합니다.

## 7. 식별자와 정보의 정본

- 전역 결정은 PROJECT §8의 `D-nnn`, 전역 작업은 TODO의 `T-nnn`, 변경 내부
  요구·작업은 해당 변경 폴더의 `R-nnn`·`W-nnn` 등으로 구분합니다.
- 병렬 branch가 같은 전역 번호를 사용하면 먼저 통합된 번호를 유지하고 다른
  branch만 재번호합니다. 변경-ID는 재번호하지 않습니다.
- 제품 현재 기준과 결정 위치는 PROJECT, 변경 요청·계약은 변경 문서, 상세
  실행 상태는 PLAN(없으면 TODO 항목), 공개 이력은 CHANGELOG가 소유합니다.
- README는 현재 사용법, TODO·PLAN은 미래 작업을 소유합니다. 같은 체크리스트나
  릴리스 이력을 여러 문서에 복제하지 않습니다.
- 리뷰 finding ID는 `C<PR>-<슬롯>-<nnn>` 형식이며(예: `C57-A-001`), 슬롯은
  [REVIEW_ROUND.md](./REVIEW_ROUND.md) §2.1에 등록된 것만 씁니다. Cursor `A`와 Codex `B`는
  2026-10-01부터 쓰다가 2026-10-29에 중단했고, 같은 날부터 pr-reviewer가 `C`였습니다.
  2026-11-25부터는 pr-reviewer를 대체하는 prview가 같은 역할로 `C`를 이어 씁니다. 중단한
  라벨은 다른 리뷰어에게 다시 주지 않고, 이미 발급한 ID도 고치지 않습니다. 등록되지 않은
  리뷰어의 finding은 `<플랫폼 게시 식별자>/<항목 번호>`로 가리킵니다(D-014). 등록된
  리뷰어라도 게시물에 슬롯 ID를 붙이지 않으면 같은 형식을 쓰고, 덮어쓰는 게시물이면
  `<플랫폼 게시 식별자>@<head 12자리>/<항목 번호>`로 씁니다([REVIEW_ROUND.md](./REVIEW_ROUND.md) §7). pr-reviewer는
  슬롯 ID를 붙이지 않고 head마다 note를 따로 남겼으므로 `<GitLab note id>/<항목 번호>`로 씁니다.
  prview도 슬롯 ID를 붙이지 않습니다. MR !11까지는 요약 note 하나를 덮어써 요약의 지적을
  `<GitLab note id>@<head 12자리>/<항목 번호>`로 썼고, MR !12부터는 head마다 요약 note를
  따로 남기므로 `<GitLab note id>/<항목 번호>`로 씁니다. 이미 발급한
  `@<head 12자리>` ID는 고치지 않습니다.

## 8. 실행·통합·인계

- 설계 승인, branch 구현·검증, PR 통합, release 공개와 consumer 지원 검증을
  별도 상태로 기록합니다.
- PLAN 완료는 해당 branch의 구현·검증 완료입니다. 전역 TODO 완료는 지정한
  integration target에 실제 반영됐는지도 확인합니다.
- 문서 작성이나 check 완료는 commit·push·merge·배포 권한을 만들지 않습니다.
- 다른 branch가 먼저 통합됐으면 파일 충돌뿐 아니라 공유 계약과 검증 전제를
  대조합니다. 관련 없는 사용자 변경을 덮어쓰지 않습니다.
- 리뷰 라운드 통과 후 tracked head는 동결하고, 후속 기록은 다음 관련 작업의
  인계 절차에 따라 반영합니다.
- 기록 시점은 [DOCS_GUIDE.md](./template/DOCS_GUIDE.md)의 로컬 Git과 병렬 브랜치 절을
  따릅니다(D-013). 이 저장소의 통합 대상은 GitLab `main`입니다(§5).
  GitHub `main` 동기화와 release 공개는 통합 뒤 사건이므로, 끝난 뒤 해당 작업이
  기록합니다.
- MR의 CI build·리뷰 판정·merge SHA는 GitLab MR을 원장으로 두고, TODO에는 MR
  참조(`MR !N`)만 둡니다. 2026-10-28 전 기록의 `PR #N`은 Origin PR입니다.

## 9. Maintainer 체크리스트

- [ ] 사용자 승인 범위와 관련 change 문서·TODO만 갱신했다.
- [ ] manifest inventory와 adoption policy가 모든 locale에 닫혀 있다.
- [ ] en·ko 가이드 의미와 locale 안 skill 사본 byte identity를 확인했다.
- [ ] 무인자 source 문서 검사로 root `docs/template/`과 ko source의 일치, root 리뷰
  사본 두 개, README locale 표를 확인했다.
- [ ] 이 문서가 locale 적용 안내를 복제하지 않는다.
- [ ] README·CHANGELOG·TODO/PLAN의 현재·과거·미래 경계를 유지했다.
- [ ] `python3 scripts/check-docs.py`와 checker 회귀 테스트를 통과했다.
- [ ] `python3 scripts/check-locales.py --require-stable`을 통과했다.
- [ ] en·ko artifact를 export하고 artifact 자체 checker·tests를 실행했다.
- [ ] release라면 clean exact commit의 candidate·published gate와 asset
  provenance를 각각 확인했다.

문서 이동·이름 변경 시 들어오는 링크와 코드·테스트·도구 참조를 함께
갱신합니다. source revision 비교와 비파괴 이관은 §5를, source CLI·LF 범위와 공개
준비 entry의 예외는 §3·§6을 따릅니다.
