# 완료 작업 보관

> [전역 TODO](./02-TODO.md)에서 옮긴 완료 작업의 상세 기록입니다. 현재 상태와 우선순위는 TODO, 제품 기준은 [00-PROJECT.md](./00-PROJECT.md)가 소유합니다. 이 문서는 과거 기록이므로 새 작업 상태를 추가하지 않습니다.

## Metadata

- **Status:** Archive
- **Owner:** Chae Sangwon
- **Last reviewed:** 2026-11-27
- **Review cadence:** TODO의 완료 이력을 옮길 때

T-033(2026-10-01)에서 TODO의 Completed 상세와 통합된 Backlog 행을 원문 그대로 옮겼습니다. 기록 안의 상대 링크는 같은 `docs/` 폴더 기준이라 그대로 유효합니다. 이후 완료 작업은 TODO에 한 줄로 남기고, 상세 근거는 각 PR(원장)과 변경 문서에 둡니다.

## 완료 작업 상세

- [x] **T-088 `v5.0.0` release**
  - 범위: `v4.0.0` 뒤 GitLab `main`에 통합된 미공개 payload 변경 T-080~T-087을 D-007 단계로 공개합니다. T-079는 root·maintainer 변경이라 release와 무관합니다. 2026-12-07 사용자 요청("이제 배포하자")입니다.
  - version 판단: 2026-12-07 사용자 결정(제안한 "v5.0.0 (Recommended)" 선택)으로 `v5.0.0`(major)입니다. T-083이 skill 폴더 경로(`.agents`·`.claude`의 `skills/design/` → `skills/change-design/`)와 호출 이름을 바꿔 적용 저장소의 링크와 호출이 깨질 수 있습니다(`v4.0.0`과 같은 기준). Python 3.12 하한, 기존 installer 명령, release manifest `schema_version` 2는 그대로이고 `installer.py`는 `--skills`만 더해졌습니다.
  - [x] 준비: root·en·ko `docs/template/`의 `DOCS_GUIDE`·`TEMPLATE_GUIDE` Template version을 5.0.0으로 올렸습니다. root `CHANGELOG` 영·한에 `unpublished candidate`·`미공개 후보`를 표시한 v5.0.0 항목(공개 시 표시를 release 링크로 교체)을 더했고, en·ko `TEMPLATE_GUIDE` §6은 D-026에 따라 v4.0.0 항목을 지우고 같은 글의 v5.0.0 항목만 두었습니다. release note에는 T-083 「남은 일」의 요점과 T-080·T-082·T-084·T-086·T-087이 남긴 `merge` 정책 파일 재병합 안내를 넣었습니다. `v4.0.0` 대비 artifact는 locale마다 40개로 같고, 이름과 내용이 바뀐 skill 경로 2개와 내용이 바뀐 파일 19개(skill 10개, `AGENTS.md`, `README.md`, `docs/REVIEW_ROUND.md`, `docs/TEMPLATE_RECORD.md`, `docs/template/`의 `DESIGN.md`·`DOCS_GUIDE.md`·`TEMPLATE_GUIDE.md`, 공통 `scripts/check-docs.py`·`tests/test_check_docs.py`)입니다. 통합: MR !28(merge `df0152b`). 리뷰 라운드 5회에서 prview의 blocking P2 6건(업그레이드 절차 5건, `skills`·`excluded` 필드 조건 1건)을 고쳤고, 남은 P3 1건(F-007)은 T-090으로 넘겼습니다.
  - [x] tag·draft candidate: 준비 MR !28의 GitLab merge `df0152b`를 GitHub `main`에 fast-forward했습니다(`1a5693a..df0152b`). agent가 GitHub clean clone의 exact source에서 package를 먼저 만들었고, 사용자가 tag 전 확인(GitHub `main`, root·en·ko guide 6곳의 판 번호, asset hash와 manifest, tag 부재)을 거치는 스크립트로 annotated `v5.0.0` tag(`b78702d`)와 draft(asset 5개, 영·한 release notes)를 만들었습니다. 같은 clean clone에서 `verify-release.py candidate --base-version 4.0.0`(이 checkout의 remote 이름에 맞춰 `--origin-remote gitlab --github-remote origin`)이 통과했습니다.
  - [x] 공개·published: 사용자가 2026-12-07(KST 16:55) draft를 immutable Latest로 공개했습니다. Buildkite `coding-agent-docs-template-linux-ci` Build #256과 `coding-agent-docs-template-windows-ci` Build #275(`main` `df0152b`, `RELEASE_VERIFY_BASE_VERSION=4.0.0`)의 published 검증 step이 통과했습니다. 로컬 checkout의 published 검증은 돌리지 않았습니다.
  - [x] 공개 기록: root `CHANGELOG`(영·한) v5.0.0 제목의 미공개 후보 표시를 release 링크로 바꾸고 공개 검증 문장을 더했으며, PROJECT의 공개 기준·상태, T-080~T-087 공개 표시, 원격 E2E 목록과 release 검증 변경 기록을 고쳤습니다. root `README.md`·`README.ko.md`의 `design` 세 곳을 `change-design`으로 바꾸고(T-083) `--skills` 안내를 더했습니다(T-087). MR !28 리뷰 라운드의 인계 항목 F-007을 Backlog T-090으로 등록했습니다(REVIEW_ROUND §9). 통합: 이 변경의 MR.
- [x] **T-077 `v4.0.0` release**
  - 범위: T-075(D-023, MR !15)의 템플릿 소유 문서 분리를 D-007 단계로 공개합니다. 2026-11-26 사용자 요청("release 준비 시작")입니다.
  - version 판단: D-023 Q5에 따라 `v4.0.0`(major)입니다. artifact 경로와 adoption plan의 `guide` 값이 바뀌고 적용 저장소의 링크가 깨질 수 있습니다. Python 3.12 하한, installer 명령, release manifest `schema_version` 2는 그대로이고, `installer.py`는 `guide` 값만 바뀝니다.
  - [x] 준비: root·en·ko `docs/template/`의 `DOCS_GUIDE`·`TEMPLATE_GUIDE` Template version을 4.0.0으로 올렸습니다. en·ko `TEMPLATE_GUIDE` §6에 v4.0.0 이력(옛 경로→새 경로 표와 업그레이드 절차, T-075 PLAN §5)을, root `CHANGELOG` 영·한에 `unpublished candidate`·`미공개 후보`를 표시한 v4.0.0 항목(공개 시 표시를 release 링크로 교체)을 더했습니다. MR !15 리뷰 인계 `4329053365/2`(P3, 같은 지적 `4329614784/1`)에 따라 root `docs/template/TEMPLATE_GUIDE.md` §5의 적용 기준 기록 위치를 `docs/TEMPLATE_RECORD.md`로 고쳤습니다. `v3.3.1` 대비 artifact는 locale마다 39개에서 40개가 됐습니다. 이동 8개, 새 파일 `docs/TEMPLATE_RECORD.md`, 내용이 바뀐 파일 16개(skill 8개, `.omp/WATCHDOG.md`, `AGENTS.md`, `README.md`, `docs/02-TODO.md`, `docs/CI.md`, `docs/REVIEW_ROUND.md`, 공통 `scripts/check-docs.py`·`tests/test_check_docs.py`)입니다. 통합: MR !16(`77c62d5`).
  - [x] tag·draft candidate: 준비 MR !16의 GitLab merge `77c62d5`가 GitHub `main`에 fast-forward됐습니다. 사용자가 annotated `v4.0.0` tag(`129620f`)와 draft(asset 5개, 영·한 release notes)를 만들었고, clean exact checkout에서 `verify-release.py candidate --base-version 3.3.1`(이 checkout의 remote 이름에 맞춰 `--origin-remote gitlab --github-remote origin`)이 통과했습니다(두 `main` 동기화, 5 assets, loopback installer E2E). locale마다 artifact member는 40개이고, release manifest `schema_version` 2는 `v3.3.1`과 같으며 `installer.py`는 adoption plan의 `guide` 값만 바뀌었습니다.
  - [x] 공개·published: 사용자가 2026-11-27(KST 02:19) draft를 immutable Latest로 공개했습니다. Windows 로컬 checkout(Python 3.14)에서 tag source의 verifier로 `published --base-version 3.3.1`이 통과해 공개 asset 5개가 candidate를 통과한 package와 같음을 확인했습니다. Buildkite에서는 `coding-agent-docs-template-windows-ci` Build #230(`main` `77c62d5`, Python 3.12-CI)과 `coding-agent-docs-template-linux-ci` Build #212(T-078 branch의 pipeline)의 published 검증 step이 `RELEASE_VERIFY_BASE_VERSION=3.3.1`로 통과했습니다. 그 앞의 Windows Build #229는 `RELEASE_VERIFY_VERSION` 값 형식 오류로, Linux의 첫 실행은 agent에 `gh`·`GH_TOKEN`이 없어 검증 전에 멈췄습니다(T-078).
  - [x] 공개 기록: root `CHANGELOG`(영·한)의 v4.0.0 제목에서 미공개 후보 표시를 release 링크로 바꾸고 공개 검증 문장을 더했으며, PROJECT의 공개 기준·상태, §6 목표 구조와 release 검증 변경 기록을 고쳤습니다. root `README.md`·`README.ko.md`의 병합 안내를 `artifact/docs/template/TEMPLATE_GUIDE.md`로 바꿨습니다(T-075 PLAN §5). 통합: 이 변경의 MR.
- [x] **T-076 `v3.3.1` release (`v3.3.0` 건너뜀)**
  - 범위: `v3.2.0` 뒤 `main`에 통합된 미공개 payload 변경 T-071·T-072(검사기의 참조 정의 처리)와 T-073·T-074(skill 세 개 추가, 리뷰 라운드·skill 보강)를 D-007 단계로 공개합니다. 2026-11-25 사용자 요청("release 준비 시작")입니다.
  - version 판단: D-023 Q5의 `v3.3.0`(minor)을 아래 tag 사고 때문에 `v3.3.1`로 냅니다. artifact inventory에 skill 파일 9개가 늘고 검사기 판정이 엄격해졌습니다. `installer.py`, Python 3.12 하한, installer 명령, release manifest `schema_version` 2는 그대로입니다.
  - tag 사고: 2026-11-25(KST 17:31) 준비 MR !13을 merge하기 전에 tag 단계를 실행해, annotated `v3.3.0` tag(`c03d452`)가 판 번호를 올리기 전 commit `7576b94`에 만들어져 GitHub에 push됐습니다. 이어서 돌린 `package-release.py`는 판 번호가 3.2.0이라 멈췄고, draft와 release는 만들지 않았습니다. ruleset이 tag의 갱신·삭제를 막으므로 이 tag는 그대로 두고, 사용자 결정("v3.3.1로 내기")으로 `v3.3.0`을 건너뜁니다. `7576b94`와 준비 head의 차이는 판 번호와 이력 문서뿐입니다. 같은 때 GitHub `main`은 `7576b94`로 fast-forward됐고, 이것은 정상 단계였습니다. tag 단계의 명령에는 준비 merge commit과 판 번호를 확인하는 검사를 넣습니다.
  - [x] 준비: root·en·ko `DOCS_GUIDE`·`TEMPLATE_GUIDE`의 Template version을 3.3.1로 올렸습니다. en·ko `TEMPLATE_GUIDE` §6에 v3.3.1 이력(건너뛴 `v3.3.0` tag 안내 포함)을, root `CHANGELOG` 영·한에 `unpublished candidate`·`미공개 후보`를 표시한 v3.3.1 항목(공개 시 표시를 release 링크로 교체)을 더했습니다. `v3.2.0` 대비 바뀐 artifact 파일은 locale마다 18개(새 skill 6개, 기존 skill 6개, `AGENTS.md`, `README.md`, `docs/CI.md`, `docs/DOCS_GUIDE.md`, `docs/REVIEW_ROUND.md`, `docs/TEMPLATE_GUIDE.md`)와 공통 5개(새 Codex 설정 3개, `scripts/check-docs.py`, `tests/test_check_docs.py`)입니다. 통합: MR !13(`90747da`).
  - [x] tag·draft candidate: 준비 MR !13의 GitLab merge `90747da`를 GitHub `main`에 fast-forward했습니다. 사용자가 package를 먼저 만든 뒤 annotated `v3.3.1` tag(`30c7c4e`)와 draft(asset 5개, 영·한 release notes)를 만들었고, clean exact checkout에서 `verify-release.py candidate --base-version 3.2.0`(이 checkout의 remote 이름에 맞춰 `--origin-remote gitlab --github-remote origin`)이 통과했습니다(두 `main` 동기화, 5 assets, loopback installer E2E). locale마다 artifact member는 39개이고, release manifest `schema_version` 2와 `installer.py`는 `v3.2.0`과 같습니다.
  - [x] 공개·native Windows published: 사용자가 2026-11-25(KST 18:02) draft를 immutable Latest로 공개했습니다. Windows 로컬 checkout(Python 3.14)에서 tag source의 verifier로 `published --base-version 3.2.0`이 통과해 공개 asset 5개가 candidate를 통과한 package와 같음을 확인했습니다. native Windows에서는 Buildkite `coding-agent-docs-template-windows-ci` Build #220(`main` `90747da`, Python 3.12-CI)의 published 검증 step이 `v3.3.1` 검증을 통과했습니다.
  - [ ] Linux published (불가, 사용자 결정으로 종료): TEMPLATE_GUIDE §5는 published 검증을 Linux와 native Windows 모두에서 요구합니다. T-078로 Linux pipeline에 검증 step을 더한 2026-11-27에는 `v4.0.0`이 이미 Latest라, 검증기가 "published release is not the current GitHub latest release"로 거부했습니다. 검증기는 대상 판이 GitHub Latest여야 통과합니다. 2026-11-27 사용자 결정("불가로 기록하고 닫기")으로 Linux 검증 없이 닫았고, 같은 일이 없도록 CI.md §6에 다음 판 공개 전에 두 pipeline 검증을 마친다고 적었습니다.
  - [x] 공개 기록: root `CHANGELOG`(영·한)의 v3.3.1 제목에서 미공개 후보 표시를 release 링크로 바꾸고 공개 검증 문장을 더했으며, PROJECT의 공개 기준·상태와 release 검증 변경 기록을 고쳤습니다. prview가 head마다 요약 note를 따로 남기는 것(MR !12의 note `4318332978`·`4318404335`)을 root `docs/REVIEW_ROUND.md` §2.1과 당시 root DOCS_GUIDE의 식별자 절(현 `docs/MAINTAINER.md` §7)에 반영했습니다. 통합: MR !14.
- [x] **T-066 `v3.2.0` release**
  - 범위: 이 문서 「완료된 Backlog 항목의 등록 당시 설명」의 T-066 항목. D-007에 따라 준비, tag·draft candidate, 공개·published, 기록 단계를 나눕니다.
  - version 판단: `v3.2.0`(minor), D-020 [설계](./changes/2026-10-28-adopter-feedback-v3.1.0/01-CHANGE.md) §1.5 Q1입니다. `installer.py`, Python 3.12 하한, installer 명령, release manifest `schema_version`, artifact inventory는 그대로입니다.
  - [x] 준비: root·en·ko `DOCS_GUIDE`·`TEMPLATE_GUIDE`의 Template version을 3.2.0으로 올렸습니다. en·ko `TEMPLATE_GUIDE` §6에 v3.2.0 이력을, root `CHANGELOG` 영·한에 `unpublished candidate`·`미공개 후보`를 표시한 v3.2.0 항목(공개 시 표시를 release 링크로 교체)을 추가했습니다. 설계대로 검사기 판정이 엄격해진 점과 업그레이드 때 「템플릿 적용 기록」 절로 옮기는 점을 함께 적었습니다. `v3.1.0` 대비 바뀐 artifact 파일은 locale마다 `AGENTS.md`, `.cursor/BUGBOT.md`, `docs/DOCS_GUIDE.md`, `docs/REVIEW.md`, `docs/REVIEW_ROUND.md`, `docs/TEMPLATE_GUIDE.md`, `scripts/check-docs.py`, `tests/test_check_docs.py`이고, `installer.py`는 같습니다. 통합: MR !5.
  - [x] tag·draft candidate: 준비 MR !5의 GitLab merge `48c52a8`을 GitHub `main`에 fast-forward했습니다. 사용자가 annotated `v3.2.0` tag와 draft(asset 5개, 영·한 release notes)를 만들었고, clean exact checkout에서 `verify-release.py candidate --base-version 3.1.0`이 통과했습니다(두 `main` 동기화, 5 assets, loopback installer E2E). release manifest의 member 수(locale마다 30개)와 `schema_version` 2는 `v3.1.0`과 같고, `installer.py`는 byte까지 같습니다.
  - [x] 공개·published: 사용자가 2026-10-31(KST) draft를 immutable Latest로 공개했습니다. 공개 asset 5개의 digest는 candidate를 통과한 package와 같습니다. Linux에서 tag source 자신의 verifier로 `published --base-version 3.1.0`이 통과했습니다. native Windows에서는 Buildkite `coding-agent-docs-template-windows-ci` Build #190(`main` `48c52a8`, `RELEASE_VERIFY_VERSION=3.2.0`, `RELEASE_VERIFY_BASE_VERSION=3.1.0`)의 published 검증 step이 통과했습니다.
  - [x] 기록: root `CHANGELOG`(영·한)의 v3.2.0 제목에서 미공개 후보 표시를 release 링크로 바꾸고 공개 검증 문장을 더했으며, PROJECT의 공개 기준과 "`v3.2.0`으로 공개합니다" 표시, release 검증 변경 기록을 고쳤습니다. pr-reviewer가 head별 note로 되돌아간 것(MR !5의 note `4129855307`·`4130257682`)을 root `docs/REVIEW_ROUND.md` §2.1과 당시 root DOCS_GUIDE의 식별자 절(현 `docs/MAINTAINER.md` §7)에 반영했습니다. 통합: MR !6.
- [x] **T-064 `v3.1.0` release**
  - 범위: 이 문서 「완료된 Backlog 항목의 등록 당시 설명」의 T-064 항목. D-007에 따라 준비, tag·draft candidate, 공개·published, 기록 단계를 나눕니다.
  - version 판단: `v3.1.0`(minor), 2026-10-13 사용자 결정입니다. 지침 내용을 더한 이전 release(`v2.3.0`·`v2.4.0`·`v2.5.0`)처럼 minor로 냅니다. `installer.py`, Python 3.12 하한, installer 명령, release manifest `schema_version`, artifact inventory는 그대로입니다.
  - [x] 준비: root·en·ko `DOCS_GUIDE`·`TEMPLATE_GUIDE`의 Template version을 3.1.0으로 올렸습니다. en·ko `TEMPLATE_GUIDE` §6에 v3.1.0 이력을, root `CHANGELOG`에 링크 없는 v3.1.0 항목(공개 시 release 링크로 교체)을 추가했습니다. `v3.0.1` 대비 바뀐 artifact 파일은 locale마다 `docs/TEMPLATE_GUIDE.md`와 `docs/DOCS_GUIDE.md`(version만)이고, `installer.py`는 같습니다. 통합: PR #84.
  - [x] tag·draft candidate: 준비 PR #84의 Origin merge `3c5b13f`를 GitHub `main`에 fast-forward했습니다. 사용자가 annotated `v3.1.0` tag와 draft(asset 5개, 영·한 release notes)를 만들었고, clean exact checkout에서 `verify-release.py candidate --base-version 3.0.1`이 통과했습니다(두 `main` 동기화, 5 assets, loopback installer E2E). release manifest의 member 수(60)와 `schema_version` 2는 `v3.0.1`과 같고, `installer.py`는 byte까지 같습니다.
  - [x] 공개·published: 사용자가 2026-10-14(KST) draft를 immutable Latest로 공개했습니다. Linux에서 tag source 자신의 verifier로 `published --base-version 3.0.1`이 통과했습니다. native Windows에서는 Buildkite `coding-agent-docs-template-windows-ci` Build #163(`main` `3c5b13f`, `RELEASE_VERIFY_VERSION=3.1.0`, `RELEASE_VERIFY_BASE_VERSION=3.0.1`)의 published 검증 step이 통과했습니다. 사용자 확인을 agent가 Buildkite API의 build 상태와 step 로그로 대조했습니다.
  - [x] 기록: root `CHANGELOG`(영·한)의 v3.1.0 제목에 release 링크와 공개 검증 문장을 더했고, PROJECT의 공개 기준과 "`v3.1.0`으로 공개합니다" 표시, release 검증 변경 기록을 고쳤습니다. 같은 날 사용자가 `windows-ci`·`linux-ci`에서 바꾼 Buildkite pipeline 이름을 CI.md §6과 root TEMPLATE_GUIDE에 반영했습니다. TODO Completed와 이 문서의 T-059 기록에 PR #82를 적었습니다. 통합: PR #85.
- [x] **T-059 `v3.0.1` release**
  - 범위: 이 문서 「완료된 Backlog 항목의 등록 당시 설명」의 T-059 항목. D-007에 따라 준비, tag·draft candidate, 공개·published, 기록 단계를 나눕니다.
  - version 판단: `v3.0.1`(patch). installer 검사 보강(T-055)과 artifact checker 수정(T-060)은 결함 수정이고, Python 3.12 하한·installer 명령·release manifest schema·artifact inventory는 그대로입니다.
  - [x] 준비: root·en·ko `DOCS_GUIDE`·`TEMPLATE_GUIDE`의 Template version을 3.0.1로 올렸습니다. en·ko `TEMPLATE_GUIDE` §6에 v3.0.1 이력을, root `CHANGELOG`에 링크 없는 v3.0.1 항목(공개 시 release 링크로 교체)을 추가했습니다. `v3.0.0` 대비 바뀐 artifact 파일은 locale마다 `scripts/check-docs.py`, `tests/test_check_docs.py`, `docs/TEMPLATE_GUIDE.md`, `docs/DOCS_GUIDE.md`(version만)이고, `installer.py`도 바뀝니다. 통합: PR #81.
  - [x] tag·draft candidate: 준비 PR #81의 Origin merge `820cdc0`를 GitHub `main`에 fast-forward했습니다. 사용자가 annotated `v3.0.1` tag와 draft(asset 5개, 영·한 release notes)를 만들었고, clean exact checkout에서 `verify-release.py candidate --base-version 3.0.0`이 통과했습니다(두 `main` 동기화, 5 assets, loopback installer E2E). T-058의 첫 운영 적용입니다. release manifest의 member 수(60)와 `schema_version` 2는 `v3.0.0`과 같습니다.
  - [x] 공개·published: 사용자가 2026-10-13(KST) draft를 immutable Latest로 공개했습니다. Linux에서 tag source 자신의 verifier로 `published --base-version 3.0.0`이 통과했습니다. native Windows에서는 Buildkite `windows-ci` Build #156(`main` `820cdc0`, `RELEASE_VERIFY_VERSION=3.0.1`, `RELEASE_VERIFY_BASE_VERSION=3.0.0`)의 published 검증 step이 통과했습니다. 사용자 확인을 agent가 Buildkite API의 build 상태와 step 로그로 대조했습니다.
  - [x] 기록: root `CHANGELOG`(영·한)의 v3.0.1 제목에 release 링크와 공개 검증 문장을 더했고, PROJECT의 공개 기준과 "`v3.0.1`로 공개 예정" 표시, release 검증 변경 기록을 고쳤습니다. PR #81 리뷰의 C81-A-001에 따라 TODO Completed의 T-054·T-051·T-033 줄에 PR 번호를 적었습니다. 통합: PR #82.
- [x] **T-051 `v3.0.0` release**
  - 범위: 이 문서 「완료된 Backlog 항목의 등록 당시 설명」의 T-051 항목. D-007에 따라 준비, tag·draft candidate, 공개·published, 기록 단계를 나눕니다.
  - version 판단: `v3.0.0`(major, D-018 Q3 사용자 선택). Linux·macOS의 Python 3.11 이하 지원을 끊고, payload의 installer 명령 계약(`required_commands`)에서 `--release-url`을 뺍니다. release manifest schema와 artifact inventory는 그대로입니다.
  - [x] 준비: root·en·ko `DOCS_GUIDE`·`TEMPLATE_GUIDE`의 Template version을 3.0.0으로 올렸습니다. en·ko `TEMPLATE_GUIDE` §6에 v3.0.0 이력을, root `CHANGELOG`에 호환성 안내를 담은 링크 없는 v3.0.0 항목(공개 시 release 링크로 교체)을 추가했습니다. `v2.5.0` 대비 바뀐 artifact 파일은 locale마다 `AGENTS.md`, `docs/02-TODO.md`, `docs/TEMPLATE_GUIDE.md`, `docs/DOCS_GUIDE.md`(version만)이고, `installer.py`도 바뀝니다. 통합: PR #74.
  - [x] tag·draft candidate: 준비 PR #74의 Origin merge `2c27a4d`를 GitHub `main`에 fast-forward했습니다. 사용자가 annotated `v3.0.0` tag와 draft(asset 5개, 영·한 release notes)를 만들었고, clean exact checkout에서 `verify-release.py candidate`가 통과했습니다(두 `main` 동기화, 5 assets). release manifest의 member 수(60)와 `schema_version` 2는 `v2.5.0`과 같습니다.
  - [x] 공개·published: 사용자가 2026-10-12(KST) draft를 immutable Latest로 공개했습니다. Linux에서 tag source 자신의 verifier로 `published --base-version 2.5.0`이 통과했습니다. native Windows에서는 Buildkite `windows-ci` Build #135(`main` `2c27a4d`, `RELEASE_VERIFY_VERSION=3.0.0`, `RELEASE_VERIFY_BASE_VERSION=2.5.0`)의 published 검증 step이 통과했다는 사용자 확인을 받았고, Origin check(`windows-ci` Build #135 success)로 대조했습니다.
  - [x] 기록: root `CHANGELOG`(영·한)의 v3.0.0 제목에 release 링크와 공개 검증 문장을 더했습니다. root README(영·한)의 installer 명령에서 `--release-url`을 빼고 Prerequisites를 Python 3.12 이상으로 고쳤고, PROJECT의 공개 기준과 "`v3.0.0`으로 공개 예정" 표시를 고쳤습니다. 통합 근거: PR #75.
- [x] **T-047 자기 점검 규칙 root 시범**
  - 출처: 2026-10-08 T-040 평가 뒤 사용자 결정("일단 root에서 시범을 조금 더 해보자")
  - [x] 도입: root `AGENTS.md` Communication에 바뀐 줄을 다시 읽어 수치·상태·위치·참조와 문체를 점검하는 규칙 한 줄을 넣었습니다. 통합: PR #68.
  - [x] 시범: 이 저장소의 다음 PR 5개에서 작성자가 규칙을 적용하고, PR 본문에 `자기 점검: 고친 것 N`과 고친 내용을 한 줄씩 남기기로 했습니다. 리뷰어가 같은 종류의 결함을 찾으면 함께 적습니다. 4/5에서 마쳤습니다.
    - #69: 고친 것 2, 리뷰어가 찾은 같은 종류 2
    - #70: 고친 것 1, 리뷰어가 찾은 같은 종류 1
    - #71: 고친 것 3, 리뷰어가 찾은 같은 종류 0
    - #72: 고친 것 0
  - [x] 평가와 결정: 평가 완료(4 PR, 사용자 결정으로 단축). 2026-10-09 사용자가 다섯 번째 PR 없이 평가를 마치고 규칙을 en·ko payload `AGENTS.md`에 넣기로 정했습니다. 반영은 T-053이고, 공개는 이미 등록된 T-051(`v3.0.0`)에 포함하므로 release 항목을 새로 등록하지 않았습니다. 통합 근거: T-053 PR.
- [x] **T-040 문서·주석 필터 root 시범**
  - 출처: 2026-10-07 외부 자료 분석(anti-slop)과 2026-10-08 사용자 선택. 방향은 root 시범이고 대상은 추적 문서와 코드 주석입니다. 채팅 보고·PR 본문·리뷰 prose는 대상이 아닙니다.
  - 측정 근거: 2026-10-08 추적 문서(ko 116k자, en 210k자, root 171k자)에서 상투 표현 패턴 검사에서 걸린 것은 `다음과 같습니다` 4회(ko·root)와 `ensure` 12회(en)였고(함께 걸린 일반 서술 `할 수 있습니다` 33회는 상투 표현으로 보지 않음) 코드 주석의 장식 구분선·단계 나레이션은 0건이었습니다. `—`와 굵게 표시는 이 저장소의 관례라 필터 대상에서 뺐습니다.
  - [x] 도입: root `docs/DOC_FILTER.md`(문서 규칙 D1~D7, 주석 규칙 C1~C6, 적용 절차, 평가 기준. 삭제 전 마지막 revision `31458c0`)를 추가하고 root `AGENTS.md`·당시 root DOCS_GUIDE의 문서 지도(현 [MAINTAINER.md](./MAINTAINER.md) §1)에 연결했습니다. locale artifact는 바꾸지 않습니다. 통합: PR #63.
  - [x] PR #63 인계 C63-B-001(Codex, P3): 필터 대상이 `docs/`·`locales/`·`template/`·root README·CHANGELOG로 열거돼 root `AGENTS.md`·`CLAUDE.md`·스킬·`.cursor/BUGBOT.md`·`.omp/WATCHDOG.md`가 빠졌습니다. 대상을 추적 Markdown 전체(`git ls-files '*.md'`)로 고쳤습니다. 통합: PR #64.
  - [x] 시범 1/5 결과 정정과 절차 보완: PR #64의 "후보 0"은 패턴 검색 0건을 줄 단위로 읽은 결과처럼 적은 과소 보고였습니다. 다시 읽으니 후보 1건(D6)이 있었습니다. `docs/DOC_FILTER.md`(삭제 전 마지막 revision `31458c0`) §4에 줄 단위 읽기, 방법 기록, 실질·문장 채택 구분을, §5에 측정할 수 있는 이관 기준과 조기 중단 조건을 넣었고, §1의 보관 문서 제외 범위를 좁혔습니다. 통합: PR #65.
  - [x] 시범 적용: PR 5개에 적용했습니다. 결과는 각 PR 본문에 있습니다.
    - #64: 후보 1, 채택 1(문장). 처음 "후보 0"으로 과소 보고했다가 정정했습니다.
    - #65: 후보 2, 채택 2(실질 1, 문장 1). 규칙 밖 1건(§4·§5 위치 오기)
    - #66: 후보 1, 채택 1(문장). 리뷰어가 필터로 읽은 줄 안에서 C66-A-001(`docs/02-TODO.md` 76행, 상태 불일치)과 C66-A-002(78행, 파일 수 오기)를 찾았고 필터는 놓쳤습니다.
    - #67: 후보 0. 규칙 밖 1건(보관 문서의 근거 위치)
    - #68: 결과는 PR 본문에 있습니다.
    - #64 정정 때 다시 읽으며 Backlog 행의 상태와 설명이 어긋난 것도 찾았습니다(규칙 밖).

  - [x] 평가와 결정: 2026-10-08 사용자가 문체 필터 중단을 정했습니다. 문체 규칙(D2~D7)의 채택은 대부분 표현 다듬기였고, 효과가 보인 것은 사실·일관성 확인이었습니다. 이에 따라 짧은 자기 점검 규칙을 root `AGENTS.md` Communication에 넣고 필터 문서와 연결(`AGENTS.md`, 당시 root DOCS_GUIDE의 문서 지도)을 지웠습니다. T-044·T-046은 취소했습니다. 사용자 결정에 따라 새 규칙은 root에서 T-047로 더 시범합니다. 통합 근거: T-040 평가 PR.
- [x] **T-041 native Windows published 검증**
  - [x] `v2.5.0` 수동 검증: 2026-10-08 사용자가 native Windows 10(NT 10.0.19045)에서 tag source로 `published --base-version 2.4.0`을 실행했고 통과했습니다(exit 0, 동기화된 `main` `3bbf8b9`). Python 버전은 출력에 없지만, installer가 Windows에서 3.12 미만이면 중단하므로 3.12 이상으로 추론합니다.
  - [x] Buildkite 경로: 사용자 결정(2026-10-08)에 따라 `windows-ci`에 수동 build 전용 published 검증 step과 [`verify_published_release.py`](../.buildkite/verify_published_release.py)를 추가했습니다. 입력 검증 회귀는 red-green으로 확인했습니다. [CI.md](./CI.md) §6과 당시 root TEMPLATE_GUIDE(현 [MAINTAINER.md](./MAINTAINER.md)) §5에 절차를 적었습니다. 통합: PR #66.
  - [x] Buildkite 실환경 확인: 2026-10-08 사용자가 Windows agent에 `gh` 2.101.0과 권한 없는 fine-grained `GH_TOKEN`을 두었습니다(agent `environment` hook이 SYSTEM·Administrators 전용 파일에서 읽어 job 환경에만 넣음). `windows-ci` Build #112(`main` `e105412`, `RELEASE_VERIFY_VERSION=2.5.0`, `RELEASE_VERIFY_BASE_VERSION=2.4.0`)의 published 검증 step이 exit 0으로 끝났다는 사용자 보고를 받았고, Origin check(`windows-ci` Build #112 success)로 대조했습니다. hook이 없으면 SYSTEM의 `gh auth status`가 실패한다는 것도 사용자가 확인했습니다.
- [x] **T-039 `v2.5.0` locale release**
  - 범위: 이 문서 「완료된 Backlog 항목의 등록 당시 설명」의 T-039 항목. D-007에 따라 준비, tag·draft candidate, 공개·published 단계를 나눕니다.
  - version 판단: `v2.5.0`(minor). installer CLI, release manifest schema, artifact inventory는 그대로이고, 적용 프로젝트가 따를 새 규범(D-015~D-017)이 들어갑니다. `v2.4.0`과 같은 성격이라 minor로 둡니다.
  - [x] 준비: root·en·ko `DOCS_GUIDE`·`TEMPLATE_GUIDE`의 Template version을 2.5.0으로 올렸습니다. en·ko `TEMPLATE_GUIDE` §6에 v2.5.0 이력을, root `CHANGELOG`에 링크 없는 v2.5.0 항목(공개 시 release 링크로 교체)을 추가했습니다. `v2.4.0` 대비 규범이 바뀐 artifact 파일은 locale마다 `AGENTS.md`, `.cursor/BUGBOT.md`, `docs/REVIEW.md`, `docs/REVIEW_ROUND.md`이고, `docs/DOCS_GUIDE.md`·`docs/TEMPLATE_GUIDE.md`는 version과 이력이 바뀌었습니다(locale마다 6개). 통합 근거: PR #61.
  - [x] PR #60 인계 C60-B-001(Codex `C60-B-001`, Cursor `C60-A-001`과 같은 원인, P3): 설계 R-002대로 생략한 주제에 요청 안내를 root·en·ko `AGENTS.md`에 더했습니다. 통합 근거: PR #61.
  - [x] tag·draft candidate: 준비 PR #61의 Origin merge `6d04b97`를 GitHub `main`에 fast-forward했습니다. 사용자가 annotated `v2.5.0` tag와 draft(asset 5개, 영·한 release notes)를 만들었고, clean exact checkout에서 `verify-release.py candidate`가 통과했습니다(두 `main` 동기화, 5 assets). `installer.py`의 SHA-256은 `v2.4.0`과 같습니다.
  - [x] 공개·published: 사용자가 2026-10-07 draft를 immutable Latest로 공개했습니다. tag source 자신의 verifier로 `published --base-version 2.4.0`이 통과했습니다. 기록은 공개 기록 PR에 담았습니다.
- [x] **T-034 `v2.4.0` locale release**
  - 범위: 이 문서 「완료된 Backlog 항목의 등록 당시 설명」의 T-034 항목. D-007에 따라 준비, tag·draft candidate, 공개·published 단계를 나눕니다.
  - version 판단: `v2.4.0`(minor). installer CLI, release manifest schema, artifact inventory는 그대로입니다. 적용 프로젝트가 따를 새 규범(D-013 기록 시점, D-014 리뷰 ID·근거)과 placeholder 검색 선언이 들어가므로 같은 성격이던 `v2.3.0`처럼 minor로 둡니다.
  - [x] 준비: root·en·ko `DOCS_GUIDE`·`TEMPLATE_GUIDE`의 Template version을 2.4.0으로 올렸습니다. en·ko `TEMPLATE_GUIDE` §6에 v2.4.0 이력을, root `CHANGELOG`에 링크 없는 v2.4.0 항목(공개 시 release 링크로 교체)을 추가했습니다. PR #50 인계대로 검색 선언 단일화·Bash 전제·삭제 전 보관과 바뀐 artifact 파일을 기록했습니다. 통합 근거: PR #58.
  - [x] PR #57 인계 C57-B-001(Codex `C57-B-001`, P3): 보관 표에 빠진 18번 T-033 행을 [완료 작업 보관](./TODO_ARCHIVE.md)에 추가했습니다. 통합 근거: PR #58.
  - [x] tag·draft candidate: 준비 PR #58의 Origin merge `4fe3f76`를 GitHub `main`에 fast-forward했습니다. agent의 tag push가 권한 분류기에서 거부돼(D-007의 사람 소유 경계) 사용자가 annotated `v2.4.0` tag와 draft(asset 5개, 영·한 release notes)를 만들었습니다. clean exact checkout에서 `verify-release.py candidate`가 통과했습니다(두 `main` 동기화, 5 assets).
  - [x] 공개·published: 사용자가 2026-10-07 draft를 immutable Latest로 공개했습니다. tag source 자신의 verifier로 `published --base-version 2.3.3`이 통과했습니다. 기록은 T-036~T-038 설계 PR(#59)에 담았습니다.
- [x] **T-030·T-014 기록 시점·리뷰 finding ID 계약 구현**
  - 정본·범위: [승인 설계](./changes/2026-09-30-record-timing-and-review-ids/01-CHANGE.md) R-001~R-009와 PROJECT §8의 D-013·D-014를 구현합니다. 승인된 설계의 구현이므로 설계 절차를 반복하지 않고, 실행 상태는 이 항목에서 관리합니다.
  - [x] en·ko locale `docs/DOCS_GUIDE.md`(결합 서술, 통합 뒤 사건의 사용자 요청 예외와 근거 기록, PR 원장), `docs/02-TODO.md` 운영 규칙(`Completed` 조건과 PR 원장), `docs/REVIEW.md` §5·§7·§10(완료 서술 점검, finding ID, 결론의 head·CI 근거), `docs/REVIEW_ROUND.md` §2.1·§4·§6·§7·§9(슬롯 열, 대표 ID, CI 주장의 head 결합, 원 ID 열과 인계), `.cursor/BUGBOT.md`를 같은 내용으로 고쳤습니다. review-round skill 문구는 새 규칙에서도 그대로 유효해 바꾸지 않았습니다.
  - [x] root maintainer 사본을 맞췄습니다. `docs/REVIEW_ROUND.md`(ko와 같은 계약에 이 저장소의 리뷰어 등록 두 행을 더함), `docs/REVIEW.md`, `.cursor/BUGBOT.md`, 이 문서의 운영 규칙, 당시 root DOCS_GUIDE의 식별자·실행 절(이 저장소의 finding ID 형식, 통합 대상과 PR 원장. 현 `docs/MAINTAINER.md` §7·§8)입니다.
  - [x] 설계의 구현 위치 두 곳을 정정해 변경 기록에 남겼습니다. R-002 점검 항목은 `REVIEW.md` §5에 둡니다. 실행 주체·작성자 슬롯은 처음에 §2.1 표 아래 한 줄로 적었으나, version 5에서 대표 ID 발급 단계와 함께 삭제했습니다.
  - 적용 시점: 이 PR은 base 정책으로 리뷰하므로 새 규칙을 자신에게 적용하지 않습니다. 다음 PR부터 적용합니다.
  - [x] 리뷰어 슬롯 등록: 2026-10-01 사용자 결정에 따라 root `docs/REVIEW_ROUND.md` §2.1에 Cursor(`A`, 제목에 `(Cursor)`와 모델명 표기)와 Codex(`B`)를 등록했습니다. OMP Luna는 등록하지 않아 `<플랫폼 게시 식별자>/<항목 번호>`를 씁니다. 당시 root DOCS_GUIDE의 식별자 절(현 `docs/MAINTAINER.md` §7)에 `C57-A-001` 형식 예와 배정을 적었습니다. locale artifact의 표는 빈 양식 그대로입니다.
  - [x] 기준 `a608627`에서 시작한 작업 트리의 source docs(328 links/46 files·절 참조 115개·invariant 5개)·stable locale·전체 unittest 212건(Linux에서 Windows 전용 3건 skip)·diff 검사가 통과했습니다. en·ko export는 기준과 같은 30-member이고 locale마다 `.cursor/BUGBOT.md`·`docs/02-TODO.md`·`docs/DOCS_GUIDE.md`·`docs/REVIEW.md`·`docs/REVIEW_ROUND.md` 다섯 파일만 바뀌었으며, 각 artifact의 자체 checker가 통과했습니다.
  - [x] PR #56 version 1 리뷰: 사용자 review `rev_01m3rm714afajs2y14gqnewvdp`와 Codex review `rev_01m3rmcrpgebtsdrpph29rrkz3`(스레드 `cth_01m3rmcrpsec09fjkn54h3ca8r`)가 서로 다른 finding에 같은 `C56-001`을 붙였습니다. 세 건 모두 유효해 수용했습니다.
    - 사용자 review의 C56-001(P2): #55 version 4 사용자 계정 review 기록을 정정하고, 그 review의 C55-004(설계 §1.1 순서)를 고쳤습니다.
    - 사용자 review의 C56-002(P3)와 C55-005: 한 건짜리 게시물도 원 ID를 `/1`로 통일했습니다.
    - Codex의 C56-001(P2): PR 없는 리뷰는 세션 종료 보고를 게시물로 보고 `<branch>@<head 12자리>/<항목 번호>`를 원 ID로 쓰도록(version 3에서 보고 UTC 시각 추가) en·ko `REVIEW.md` §7·`REVIEW_ROUND.md` §7·BUGBOT과 root 사본, 설계 R-006과 D-014에 반영했습니다.
  - [x] version 2 작업 트리의 source docs(331 links/46 files·절 참조 120개·invariant 5개)·stable locale·전체 unittest 212건(Linux에서 Windows 전용 3건 skip)·diff 검사가 통과했습니다. en·ko export는 30-member이고 기준 대비 바뀐 파일은 같은 다섯 파일이며, 각 artifact의 자체 checker가 통과했습니다.
  - [x] PR #56 version 2 리뷰: 사용자 review `rev_01m3tmj3nyf7ct24jt2rarmx4g`는 version 1의 세 finding과 C55-004·C55-005 해소를 확인했습니다. 앞선 충돌을 피하려고 번호를 건너뛰어 **C56-003**(P3·confidence 0.82·blocking=true)을 보고했습니다. Codex review `rev_01m3tn29k9fpdt4875a2xz1799`는 항목 번호 방식으로 Finding 1(P2·confidence 0.97·blocking=true)을 보고했습니다. 두 finding은 같은 원인입니다. 로컬 보고 식별자 `<branch>@<head>`가 같은 head 재리뷰·미커밋 변경·다른 세션에서 보고마다 유일하지 않다는 점입니다. 이를 수용해 보고 식별자에 보고 UTC 시각(초 단위)을 넣고, 인계받은 원 ID는 유지하도록 en·ko·root `REVIEW_ROUND.md` §7, 설계 R-006, D-014를 고쳤습니다.
  - [x] version 3 작업 트리의 source docs(332 links/46 files·절 참조 122개·invariant 5개)·stable locale·전체 unittest 212건(Linux에서 Windows 전용 3건 skip)·diff 검사가 통과했습니다. en·ko export는 30-member이고 바뀐 파일은 같은 다섯 파일이며, 각 artifact의 자체 checker가 통과했습니다.
  - [x] PR #56 version 3 리뷰: 사용자 review `rev_01m3ttw7zxfgktgpr7p7g8f7xs`는 finding이 없고 C56-003 해소를 확인했습니다. Codex review `rev_01m3tv6t2pfk4s6v7e5mxn1sc8`는 Finding 1(P2·confidence 0.98·blocking=true)을 보고했습니다. 두 로컬 세션이 같은 UTC 초에 보고를 만들면 식별자가 겹친다는 내용이고, 수용했습니다. 보고 식별자에 보고별 무작위 16진수 8자리를 붙이도록 en·ko·root `REVIEW_ROUND.md` §7, 설계 R-006, D-014를 고쳤습니다.
  - [x] version 4 작업 트리의 source docs(333 links/46 files·절 참조 124개·invariant 5개)·stable locale·전체 unittest 212건(Linux에서 Windows 전용 3건 skip)·diff 검사가 통과했습니다. en·ko export는 30-member이고 바뀐 파일은 같은 다섯 파일이며, 각 artifact의 자체 checker가 통과했습니다.
  - [x] PR #56 version 4 리뷰: 사용자 review `rev_01m3tzb8ndfmva74y4r1209kbc`는 finding이 없고 같은 초 충돌 해소를 확인했습니다. Codex review `rev_01m3tzqb7re6yv8r62artz61wp`는 Finding 1(P2·confidence 0.96·blocking=true)을 보고했습니다. 슬롯이 없는 `reviewers = self` 인계는 대표 ID를 발급할 슬롯이 없다는 내용이고, 수용했습니다. 대표 ID를 원 ID 중에서 고르게 바꾸고 실행 주체 슬롯을 삭제해 en·ko·root `REVIEW_ROUND.md` §2.1·§4·§7, 설계 R-007, D-014를 맞췄습니다.
  - [x] version 5 작업 트리의 source docs(334 links/46 files·절 참조 126개·invariant 5개)·stable locale·전체 unittest 212건(Linux에서 Windows 전용 3건 skip)·diff 검사가 통과했습니다. en·ko export는 30-member이고 바뀐 파일은 같은 다섯 파일이며, 각 artifact의 자체 checker가 통과했습니다. 실행 주체 슬롯 문구가 en·ko·root에 남지 않았음을 확인했습니다.
  - [x] PR #56 version 5 리뷰: 두 리뷰 모두 대표 ID 누락의 해소를 확인했습니다. 사용자 review `rev_01m3v5sjwrfkrvtnyvk26sk2v9`의 C56-004(P3: 같은 시각의 대표 ID 선택 기준 없음)와 Codex review `rev_01m3v6kv4dfmm9jphxn12kmzmk`의 Finding 1(P2: sticky 게시물의 원 ID 재사용)을 수용했습니다. 사전순 동점 기준과 sticky 게시물의 `@<head 12자리>`를 en·ko·root `REVIEW.md`·`REVIEW_ROUND.md`·BUGBOT, 설계 R-006·R-007, D-014에 반영했습니다.
  - [x] version 6 작업 트리의 source docs·stable locale·전체 unittest 212건(Linux에서 Windows 전용 3건 skip)·diff 검사가 통과했습니다. en·ko export는 30-member이고 바뀐 파일은 같은 다섯 파일이며, 각 artifact의 자체 checker가 통과했습니다.
  - 통합 결과: PR #56 version 7 head `e4a9b5838c396dd81bbed2abaf2be031fbb51a95`을 Origin merge `379c0f04929be6ff0d24546e32d1f828d90b3a33`에 통합했습니다. version 7의 Cursor(A) 리뷰는 C56-005(P3) 한 건을 보고했고 Codex(B) 리뷰는 finding이 없어, 기본 임계값을 충족했습니다. C56-005는 T-033에서 해소합니다. 공개는 T-034가 소유합니다.

- [x] **T-030·T-014 기록 시점·리뷰 finding ID 계약 설계**
  - 정본·범위: [2026-09-30-record-timing-and-review-ids](./changes/2026-09-30-record-timing-and-review-ids/01-CHANGE.md)가 Intent·요구사항 R-001~R-009·대안·PR 순서를 소유합니다. 실행 상태는 이 항목에서 관리합니다. 2026-09-29 사용자 결정(merge 결합 서술 범위와 사용자 요청 예외)은 승인된 제약이고, 2026-09-30 사용자가 Q1~Q4 모두 권고안을 선택해 D-013·D-014로 승인됐습니다.
  - [x] 근거를 정리했습니다. merge된 `main`의 상태 지연(#50→#51, #51→#52, #53→#54), 기록 전용 commit(#54 version 3), finding ID 충돌(#28·#29), exact head와 다른 리뷰 근거(#53)입니다. locale `DOCS_GUIDE`·`02-TODO`·`REVIEW`·`REVIEW_ROUND`·`BUGBOT`에서 바뀔 절도 특정했습니다.
  - [x] 2026-09-30 사용자 선택 응답(PR #55 version 1 head `150ebc9`: Q1 채택, Q2 PR 본문, Q3 슬롯 ID+대표 ID, Q4 채택)을 근거로 설계를 `Accepted`로 바꾸고 PROJECT §8에 D-013·D-014를 등재했습니다. §11의 미해결 판단을 정리했습니다.
  - [x] PR #55 version 2 리뷰: 사용자 review `rev_01m3r4bzxxez4aq8cfmvtdmye1`는 finding이 없었습니다. Codex review `rev_01m3r4c4fqegmvmv22trdc8pw9`(inline `cmt_01m3r4c4g8edzaw7tmp6kenbp5`)는 **C55-001**(P2·confidence 0.94·blocking=true)을 보고했고, 같은 사용자 review의 후속 댓글 `cmt_01m3r4dfysfeh9e8kvew23s507`가 같은 조건을 재현하고 그 approve의 누락을 정정했습니다. 미등록 리뷰어 두 명이 같은 라벨을 고르면 슬롯 ID가 겹치는 문제입니다. 수용해 등록 슬롯만 ID를 발급하고 미등록 리뷰어는 플랫폼 식별자로 가리키도록 설계 R-006·R-007과 D-014를 보완했습니다. Q3 선택은 유지합니다.
  - [x] PR #55 version 3 리뷰: 사용자 review `rev_01m3rcyqd7fh99b3f86sgtp9db`와 Codex review `rev_01m3rd1vm9exsa8ha5qvfpgd2f`(inline `cmt_01m3rd1vmfeb9s6j974tca27ea`의 스레드)는 C55-001 해소를 확인했습니다. 그런데 두 리뷰가 서로 다른 finding에 같은 `C55-002`를 붙여 설계의 ID 충돌 근거에 추가했습니다. Codex의 C55-002(P2·confidence 0.96·blocking=true: 한 본문의 여러 finding이 플랫폼 식별자만으로 구별되지 않음)를 수용해 미등록 리뷰어의 원 ID를 `<플랫폼 게시 식별자>/<항목 번호>`로 정했습니다. 사용자 review의 C55-002(P3, 재현 댓글 작성자 표기)와 C55-003(P3, `REVIEW_ROUND` §7 목록의 원 ID 형식)도 수용해 고쳤습니다.
  - 통합 결과: PR #55 version 4 head `420e506bb3bb4d6e99eb11f271884c90e18de93f`을 Origin merge `a6086270bc2e31d8c2b6a8ed81d0084d741274dc`에 통합하고 GitHub·로컬 `main`에도 non-force fast-forward했습니다. merge tree는 CI가 검증한 head tree와 같습니다. version 4의 Codex review `rev_01m3rh9437fq2rr4x2z4fv2qqs`는 새 finding이 없고 C55-001, Codex의 C55-002, 사용자 review의 C55-002·C55-003 해소를 확인했습니다. 같은 version의 사용자 계정 review `rev_01m3rh5yptfmrt3v5ncg5bzf11`은 C55-004(P3·confidence 0.96·blocking=true, 설계 §1.1 충돌 근거의 시간 순서)와 C55-005(P3·confidence 0.86·blocking=true, 한 건짜리 게시물의 원 ID 두 형식)를 보고했습니다. 통합 직전 조회 결과에서는 본문이 보이지 않아 finding 없음으로 잘못 기록했고, PR #56 리뷰가 이를 바로잡았습니다. 두 P3은 기본 임계값에서 통과를 막지 않으며 T-030·T-014 구현 PR #56에서 해소했습니다. exact head의 Windows #78·Linux #63 CI가 통과했고 세 리뷰 스레드를 정리했습니다.

- [x] **T-032 원격 운영: GitHub `main` 보호·동기화 절차·tag 정책**
  - 정본·범위: 아래 Backlog의 T-032 항목이 출처를 소유하고 실행 상태는 이 항목에서 관리합니다. 외부 계약을 바꾸지 않는 maintainer 운영 문서와 저장소 설정이므로 DESIGN §1 예외로 설계 문서를 만들지 않습니다.
  - [x] root TEMPLATE_GUIDE(현 [MAINTAINER.md](./MAINTAINER.md)) §5에 원격 통합 절차를 기록했습니다. Origin merge → GitHub `main` non-force fast-forward, push 전 조상 확인과 push 뒤 `git ls-remote` 대조, stack된 PR의 base 이동과 CI 재확인 조건을 담았습니다.
  - [x] Origin tag 정책: GitHub의 annotated `v<SemVer>` tag를 정본으로 두고 Origin에는 release tag를 동기화하지 않습니다. candidate verifier의 `_verify_remote_refs`는 원격에서 두 `main`과 GitHub annotated tag만 대조하고, 로컬 annotated tag와 source의 조상 관계는 실행 checkout에서 확인합니다. Origin 원격 tag는 입력이 아니므로 맞추면 release마다 수동 단계만 늘어납니다. 기존 Origin tag는 삭제하지 않고 release 근거로 쓰지 않습니다.
  - [x] GitHub `main` branch ruleset: 사용자가 2026-09-29에 적용했습니다. `gh api repos/jaff2836/coding-agent-docs-template/rules/branches/main`에서 `Protect main history`(id `24168373`, active, bypass 없음)의 `deletion`·`non_fast_forward` 두 규칙만 확인했습니다. 앞서 Claude의 API 적용 시도는 실행 권한 확인에서 거부됐습니다.
  - [x] PR #54 version 1 리뷰: 사용자 review `rev_01m3p69w6se7rbyvpfj7nn4ac7`는 **C54-001**(P3·confidence 0.95·blocking=false, `main` ruleset 적용 상태 미반영)과 **C54-002**(P3·confidence 0.92·blocking=true, verifier가 로컬 annotated tag와 조상 관계도 확인)를 보고했습니다. Codex review `rev_01m3p6ftz6fr3smseyy2k5tj9g`(inline `cmt_01m3p6ftzkf04a1zr3kn0mf63y`)는 **C54-003**(P2·confidence 0.98·blocking=true)을 보고했습니다. `refs/tags/v*` 대상 ruleset이 없는데 §5가 tag 보호를 사실로 서술했다는 내용입니다. 세 건 모두 재현했고 수용합니다.
  - [x] C54-002·C54-003: §5를 두 ruleset(`main`의 `non_fast_forward`·`deletion`, `refs/tags/v*`의 `update`·`deletion`)을 유지·확인해야 하는 운영 요구로 고쳤습니다. 설정 변경 뒤와 release candidate 전에 ruleset API로 확인하도록 했고, verifier 입력은 두 `main`, GitHub annotated tag, 로컬 annotated tag와 조상 관계로 정확히 적었습니다.
  - [x] tag ruleset 복원: 같은 날 Claude가 조회한 `Protect release tags`(id `23636438`, `refs/tags/v*`, `update`·`deletion`, bypass 없음)가 `main` ruleset 적용 뒤 404였습니다. 그 사이 GitHub의 tag 18개(`git ls-remote` 29줄, annotated tag의 peel 포함)는 로컬 tag와 같아 바뀐 tag는 없었습니다. 사용자가 2026-09-30에 같은 설정으로 복원했습니다. ruleset API에서 `Protect release tags`(id `24222109`, active, `refs/tags/v*`, `update`·`deletion`, bypass 없음)와 `Protect main history`(id `24168373`)가 함께 active인 것과 tag ref 불변을 다시 확인했습니다.
  - [x] PR #54 version 3 리뷰: Codex review `rev_01m3r4bhctekyrb57tkqe034vr`는 finding이 없고 C54-001~C54-003 해소를 확인했습니다. 사용자 review `rev_01m3r4bz36edvvkahrhwme69ah`는 같은 해소와 **C54-004**(P2·confidence 0.97·blocking=true)를 보고했습니다. §5의 목록 API가 `rules`·`bypass_actors`·`conditions`를 주지 않는다는 내용으로, 응답 key를 확인해 수용했습니다. §5 확인 절차를 id별 조회와 확인 필드로 고쳤고, tag 수 표기(18개, `ls-remote` 29줄)도 바로잡았습니다.
  - 통합 결과: PR #54 version 4 head `f77c94f4a589c1d3725fc25c9426cc9919846439`을 Origin merge `e55fcd991d5cf368d6467d842f02f35ff707107c`에 통합했습니다. GitHub `main`은 `Protect main history` ruleset 아래에서 non-force fast-forward push(`291ad30..e55fcd9`)가 성공했고, 로컬 `main`도 같은 commit으로 맞췄습니다. merge tree는 CI가 검증한 head tree와 같습니다. version 4의 사용자 review `rev_01m3rcypmpe6gtkq08g1arm705`와 Codex review `rev_01m3rd0n3meg4ahztw5tcq6mkn` 모두 finding이 없고 C54-001~C54-004 해소를 확인했습니다. exact head의 Windows #75·Linux #60 CI가 통과했습니다.

- [x] **T-031 CI 검색 도구 gate**
  - 정본·범위: 아래 Backlog의 T-031 항목이 출처와 완료 조건을 소유합니다. 실행 상태는 이 항목에서 관리합니다. 외부 계약을 바꾸지 않는 maintainer CI 변경이므로 DESIGN §1 예외로 설계 문서를 만들지 않습니다.
  - [x] `.buildkite/linux.yml`은 unittest 전에 `rg --version`과 `grep --version | grep 'GNU grep'`을 실행합니다. `set -eu`에서 도구가 없으면 build가 실패합니다.
  - [x] `.buildkite/pipeline.yml`은 PATH 뒤쪽에 `C:\Program Files\Git\usr\bin`을 붙인 뒤 `rg --version`과 `(grep --version | findstr /C:"GNU grep")`을 확인합니다. System32의 `find`·`sort`는 가리지 않습니다.
  - [x] [CI.md](./CI.md) §6에 도구 요구, 로컬 skip과 CI 실패의 구분, 테스트 전용 범위를 기록했습니다. 테스트 코드와 artifact는 바꾸지 않았습니다.
  - [x] Linux 명령 블록을 로컬 `sh`로 실행해 두 확인과 전체 gate가 통과하고, `rg`가 없는 PATH에서는 확인 단계가 실패함을 확인했습니다. Windows 명령은 로컬에서 실행할 수 없어 exact head의 Windows CI로 확인합니다.
  - CI 확인: exact head `69b18091fca1e6a35b4f7403c3886b82d427ed2f`의 Linux #52·Windows #67 로그에서 사전 확인이 ripgrep 14.1.1·GNU grep 3.11(Linux)과 ripgrep 15.2.0·GNU grep 3.0(Windows)을 출력했고, 두 search 회귀가 모두 `ok`였습니다. 전체 212건 중 Linux는 Windows 전용 3건을 skip했고 Windows는 skip이 없었습니다. Windows 첫 실행(#66·#67)은 worker의 git·ssh 설정 변경으로 checkout 단계에서 `Host key verification failed`로 실패했고, 사용자가 worker를 고친 뒤 rebuild가 통과했습니다.
  - 통합 결과: Backlog 등록 PR #52를 Origin merge `05dbe8016f361810817cdadc12a8c169ee2af9d0`로 통합한 뒤 PR #53의 base를 `main`으로 옮겼고, head `69b1809`를 Origin merge `291ad30ecabc21623187da60f6dbf7619a0ae0df`에 통합했습니다. merge tree는 CI가 검증한 head tree와 같습니다. GitHub·로컬 `main`도 두 merge에 non-force fast-forward했습니다. 사용자 review `rev_01m3p4ex7xfk3sezsn97kaykfj`, Codex review `rev_01m3p4qt3cfe7s9dgs6vf1ph99`, Luna `cmt_01m3p51k6kem29zzf5wxprz7df` 모두 finding이 없었습니다.
  - 리뷰 관찰: 일부 리뷰 agent는 Windows rebuild 이전의 CI 상태나 exact head와 다른 테스트 수(210건)를 근거로 적었습니다. 결론에는 영향이 없었으며, exact head 확인 절차는 T-014 설계에서 함께 검토합니다.

- [x] **T-029 root 검색식 gate 보강 (C50-002·C51-001·C51-002)**
  - 출처·판정: PR #50 version 2 head `61e730ff36f276b6a805d0c5ce240b61889c5456` / base `f9df2fac4554ef8997695122b200df576133410f`의 **C50-002**(P3·confidence 0.95·blocking=false). Claude 댓글 `cmt_01m3nnjh7afqbaqbmnfqegktsh`은 `egrep`·`fgrep`·경로·`.exe` 표기 우회를, Luna 댓글 `cmt_01m3nnv319ezy99582103nzzt8`은 같은 원인의 shell `-c` 우회를 추가 재현했습니다. 중복 finding ID나 영구 deferral은 만들지 않습니다.
  - 우선순위·권한: 2026-09-29 사용자의 리뷰 확인 후 다음 작업 진행 요청에서 남은 인계를 우선 처리합니다. PR #50은 기본 통과 임계값을 충족해 먼저 통합했으며, 범위가 작은 같은 checker의 후속 수정을 T-014 정책 설계보다 앞에 둡니다.
  - 상위 계약·범위: [D-012 설계](./changes/2026-09-28-operation-contract-regression/01-CHANGE.md) R-005·R-007과 C48-001의 root 정본 위임을 보강합니다. 구조 원인이 아닌 재현된 private 모듈 버그이므로 DESIGN §1의 예외에 따라 새 설계·승인 절차를 반복하지 않습니다. 상세 실행 상태는 이 항목만 소유합니다.
  - [x] 통합 기준 `8d56698033fd40a982c6cf0d6bad6dbdeaee94c1`의 임시 source fixture에서 두 별칭·POSIX 경로·`.exe`·`sh -c` 다섯 조건이 오류 없이 통과함을 재현했습니다. 실제 source gate가 호출되는 exporter·packager 경로도 대조했습니다.
  - [x] version 1(`8b9d1b092f439b2f336a8ca580a64cc1bee7c27a`)은 root §3 코드 토큰의 basename·`.exe` 정규화와 Bourne shell literal `-c` 재토큰화로 다섯 조건을 거부했습니다. 이 도구 판별 방식은 아래 C51-001 수정으로 대체했습니다.
  - [x] 기준 `8d56698`에서 시작한 작업 트리의 source docs(304 links/45 files·절 참조 77개·invariant 5개)·stable locale·문서 회귀 65건(Linux Windows 전용 1건 skip)·locale 회귀 59건·전체 unittest 210건(Linux Windows 전용 3건 skip)이 통과했습니다. rg/GNU grep 실명령 회귀도 모두 실행했습니다. en·ko의 각 30-member export inventory·byte를 기준 commit의 payload와 대조해 동일함을 확인했고 wrapper `--root`·artifact 자체 checker·tests 53건씩, maintainer 파일 미포함·diff 검사도 통과했습니다. 로컬 작업 트리 검증과 후속 exact head의 원격 CI·리뷰는 구분합니다.
  - [x] PR #51 version 1 리뷰: 사용자 review `rev_01m3nxa3m3f5qbmhqez1x0waz6`와 Luna `cmt_01m3nxjg5ke64r5p1n0nhtkz8x`는 finding이 없고, Claude `cmt_01m3nyhpd4ewet66f1b04s77pw`는 **C51-001**(P3·confidence 0.95·blocking=false)을 보고했습니다. exact head에서 `sed`·`awk`·`python3 -c`·`ugrep`·`Select-String`·`pwsh -c`와 inline `sed` 검색식이 gate를 통과했습니다. 원인이 C50-002와 같은 도구 denylist이므로 2026-09-29 사용자 요청에 따라 이 PR에서 수용합니다.
  - [x] C51-001: 도구 판별을 제거하고 root §3을 닫힌 문법으로 검사합니다. fenced code의 비어 있지 않은 비주석 줄은 AGENTS.md의 Docs·Docs test·Locale source 세 명령과 정확히 같아야 하고, fenced 밖 visible text는 version 2에서 모든 locale 검색식이 공유하는 `{{`·`YYYY-MM-DD`·`template-example`만 대조했습니다(아래 C51-002에서 교체). `template_placeholder_pattern=` 선언 거부는 유지하며 shell·Markdown 코드를 토큰화·실행하지 않습니다. root §3에 이 제약을 안내했습니다.
  - [x] 회귀: C51-001 12건(fenced 다른 도구·wrapper·허용 명령 변형, inline·들여쓴 줄·본문 어휘)을 추가해 수정 전 실패·수정 후 통과를 확인했습니다. C50-001·C50-002 조건은 새 문법에서도 거부되고, 도구 이름 언급·HTML 주석·`#` 주석·다른 절 예시는 통과합니다. 잘못된 quotation은 별도 진단 대신 허용되지 않은 코드 줄로 거부합니다.
  - [x] version 1 head에서 시작한 version 2 작업 트리의 source docs(304 links/45 files·절 참조 77개·invariant 5개)·stable locale·문서 회귀 65건(Linux Windows 전용 1건 skip)·locale 회귀 60건·전체 unittest 211건(Linux Windows 전용 3건 skip)과 diff 검사가 통과했습니다. ripgrep 14.1.1·GNU grep 실명령 회귀도 실행했습니다. en·ko의 각 30-member export는 version 1 export와 byte-identical이고 wrapper `--root` 검사가 통과했습니다. 로컬 작업 트리 검증과 version 2 exact head의 원격 CI·리뷰는 구분합니다.
  - [x] PR #51 version 2 리뷰: 사용자 review `rev_01m3nzyt1met4amk0jtex9gpaq`는 finding이 없고, Codex review `rev_01m3p0263ee2mbjrp7bx1xa8gf`(inline `cmt_01m3p0263yfr0bt8b7y4yqynv2`)는 **C51-002**(P3·confidence 0.99·blocking=true)를, Luna 재리뷰 `cmt_01m3p0dk24fm5b46a8hh0ahe5p`는 같은 조건을 확인했습니다. version 2가 코드 밖 text를 공통 세 토큰으로만 대조해 `Customize for the project`·`프로젝트에 맞게 작성`·`Adapt to the project`만 쓴 inline 검색식이 version 1과 달리 통과했습니다. 이번 변경이 만든 회귀이므로 수용합니다.
  - [x] C51-002: root 전용 어휘 목록을 두지 않고, locale 검사가 검증한 각 locale의 `template_placeholder_pattern` 선언을 그대로 root §3 fenced 밖 visible text에 대조합니다. 선언이 없거나 잘못된 locale은 기존 locale 오류로 실패합니다. root §3 안내 문구도 이에 맞췄습니다.
  - [x] 회귀: C51-002의 세 inline 사례와 ko 예시 어휘 본문 사례, locale 선언에 새 대안을 추가하면 root 본문에서도 거부되는 단일 출처 회귀를 추가했습니다. 새 C51-002 사례 4건과 단일 출처 회귀는 version 2 checker에서 실패하고 수정 후 통과합니다.
  - 검증 경계: root §3 코드 줄은 허용 목록, 코드 밖 text는 각 locale의 선언 패턴과 비교합니다. §3에 다른 명령을 두려면 이 checker 목록을 함께 갱신합니다. locale 선언 패턴에 걸리지 않는 텍스트는 placeholder 검색으로 보지 않으며, fenced 안 `#` 주석은 기존처럼 허용합니다. root §3 범위·source 전용 의존성과 artifact 공개 CLI·inventory·payload 계약은 상위 설계 그대로입니다.
  - [x] version 2 head에서 시작한 version 3 작업 트리의 source docs(304 links/45 files·절 참조 77개·invariant 5개)·stable locale·문서 회귀 65건(Linux Windows 전용 1건 skip)·locale 회귀 61건·전체 unittest 212건(Linux Windows 전용 3건 skip)과 diff 검사가 통과했습니다. ripgrep·GNU grep 실명령 회귀도 실행했습니다. en·ko의 각 30-member export는 version 1 export와 byte-identical이고 wrapper `--root` 검사가 통과했습니다. version 2 exact head의 Windows #63·Linux #48 성공은 version 3 통과 근거로 쓰지 않습니다.
  - 통합 결과: PR #51 version 3 head `d7a9f94912ac185cc8f248ff9528b99de55ce75a`을 Origin merge `f066978fb78a1712d67ab2fd97d0a3f823079f4a`에 통합하고 GitHub·로컬 `main`에도 non-force fast-forward했습니다. version 3의 사용자 review `rev_01m3p2547jevqv57eb12gc2c3e`, Codex review `rev_01m3p26k6qfwnrh5ahxem0cwx4`, Luna `cmt_01m3p28r5je3tvdt3zbsdc948k` 모두 새 finding이 없고 C50-002·C51-001·C51-002 해소를 확인했습니다. exact head의 Windows #64·Linux #49 CI가 통과했고 다섯 리뷰 스레드를 정리했습니다. Windows CI의 GNU grep 회귀 skip은 T-031이 소유합니다.

- [x] **T-013 D-009 운영 계약 회귀 방지**
  - 정본·범위: [2026-09-28-operation-contract-regression](./changes/2026-09-28-operation-contract-regression/01-CHANGE.md)가 Intent·대안·R-001~R-007·호환성·PR 순서를 소유합니다. 실행 상태는 이 항목에서 관리합니다. A안이 D-012로 승인됐으며 D-005·D-009와 기존 CLI·schema·inventory를 유지합니다. 설계 승인과 구현·통합을 구분합니다.
  - [x] PR #47 version 2 head `fc186b1` / base `4c743f1`의 세 리뷰와 exact CI 통과·실제 통합을 확인하고 T-021 완료를 아래에 기록했습니다. 선택 권고인 `SHA256SUMS` 404 표기는 정본에 반영했습니다.
  - [x] PR #28 version 2의 권고 `cmt_01m33dxsvpenytt4nndy29hwz9`와 D-009를 대조했습니다. 분석 스킬 source 연결·CLI 경계·placeholder 정본·source 이력 예외·LF 목적을 이번 설계에 포함하며 finding ID 정책은 T-014에 유지합니다.
  - [x] `ed3438f45977167390fd44aeddc6227d774fbccd` 임시 source에서 root 분석 pair의 동시 drift와 en grep 어휘 누락이 기존 검사를 통과함을 재현했습니다. 실제 en/ko export·wrapper 경계·실패 전달·반복 호출·준비 heading도 관찰했고 Git의 LF attribute를 확인했습니다. 제안 검사·Windows probe는 구현 전입니다.
  - [x] T-013 A 검사·회귀 강화(권고)와 B 설명 보강을 비교한 Draft를 준비했습니다. `design`·`review-round`의 root↔ko 차이는 강제 동등성 범위에서 제외했습니다.
  - [x] version 1 head `7af3e86c1e6d82a556c3b82efdef9d376133934e`에서 로컬 root docs·stable locale·docs 회귀 55건·diff 검사가 통과했습니다. 새 설계의 링크·절 참조와 기존 두 불변조건 5개 항목 동등성을 확인했습니다. exact head의 Windows #54·Linux #39 CI도 통과했습니다.
  - [x] 2026-09-28 사용자 선택 응답 “A: 검사·회귀 강화 (권고)”를 근거로 설계 Metadata를 Accepted로 바꾸고 PROJECT §8의 D-012에 승인 범위를 기록했습니다. B는 미선택 비교 근거입니다.
  - [x] 승인 기록을 반영한 작업 트리의 로컬 문서·stable locale·docs 회귀 55건·diff 검사가 통과했습니다.
  - [x] 설계 PR #48 version 2 head `8980c5ba685e175f751a5f61d6ba9e59618560c2` / base `ed3438f`의 세 수동 리뷰와 Windows #55·Linux #40 CI 통과를 확인했습니다. 차단 finding은 없고, Origin merge `4b8ccc1fae789b9555fc80a8fa90727a15b6830d`를 GitHub·로컬 `main`에도 non-force fast-forward했습니다. 통과 head는 동결하고 후속 인계만 이번 브랜치에 기록합니다.
  - [x] 구현 1: source 분석 스킬 연결·실제 wrapper 회귀와 CLI·LF·준비 entry 안내를 별도 PR로 구현·검증·통합했습니다.
    - [x] 무인자 wrapper에 고정된 `project-analysis` 네 사본 byte 검사와 missing·unreadable·영역 밖 경로 진단을 추가했습니다. 인자 경로와 배포 checker는 기존 계약을 유지합니다.
    - [x] 기존 mock 회귀 2건을 보존하고 실제 checker fixture·Git attribute 회귀 10건을 추가했습니다. pair 동시 drift, 파일 실패·외부 symlink/junction, source/artifact 교차 호출·제외·history·실패 코드와 미공개 후보 heading을 검증합니다. canonical 중첩 `docs/locales/` 회귀도 그대로 재사용합니다.
    - [x] maintainer CLI·LF·공개 준비 entry 안내와 체크리스트를 보강했습니다. `.gitattributes`·common·locale payload·manifest·version은 변경하지 않습니다.
    - [x] 기준 `4b8ccc1`에서 시작한 현재 브랜치 작업 트리의 source docs·stable locale·전체 unittest 194건(Linux에서 Windows 전용 3건 skip)이 통과했습니다. 문서 회귀 65건을 포함하며 en/ko의 30-member export는 기준 payload와 byte-identical합니다. 각 export에서 wrapper `--root`·artifact 자체 checker·tests 53건과 `.gitattributes` 미포함을 확인했습니다. 로컬 검증과 미확인 PR exact head의 원격 Windows/Linux CI는 구분합니다.
    - [x] PR #49 version 1 head `589eb9b431b77f37dcb7264c2d4826c5a6b4686e` / base `4b8ccc1`의 세 리뷰 모두 finding이 없고 Windows #57·Linux #42 CI가 통과했습니다. Origin merge `f9df2fac4554ef8997695122b200df576133410f`를 GitHub·로컬 `main`에도 non-force fast-forward했습니다. 비finding 참고(`cmt_01m3kk9zbyf17v4ea0tga11zmg`)인 fail-fast 진단 방식·저장소 안 symlink 동등성은 승인 계약과 맞아 현재 범위를 유지합니다.
  - [x] 구현 2: locale별 검색 선언·참조·보관 안내, source locale 검사·독립 sentinel 회귀를 별도 PR로 구현·검증·통합합니다.
    - PR #48 인계 **C48-001** (`cmt_01m3kgn45be4at0kt1q6tz0z1h`, head `8980c5b`, P2·confidence 0.92·blocking=false)를 수용합니다. R-005·R-007의 완료 조건에 root 검색 안내의 locale 정본 위임과 별도 검색식 부재를 확인하는 source gate·회귀를 포함합니다. 현재 브랜치에서 구현했고 PR 검증·통합 후 해소를 확정합니다.
    - PR #48의 비finding 권고(`cmt_01m3kgq9h0epssrvksdyqzw2zp`)도 구현 2에 인계합니다. rg·GNU grep-E·Python `re`에서 같은 의미를 유지하고 Bash(Windows에서는 Git Bash/WSL)·동일 shell에서 선언부터 실행하는 전제를 명시합니다.
    - [x] en·ko 가이드 §3에 단일 single-quoted literal 선언과 두 quoted 참조를 두고 §5에 TG 삭제 전 선언·명령 보관을 안내했습니다. root §3은 locale 정본에 위임합니다.
    - [x] 기존 locale 검사에 선언·순서·regex operand·독립 sentinel과 root 정본 위임 검사를 연결했습니다. 전체 regex 복제나 shell 실행 없이 확인하며 source export·package에도 같은 gate가 적용됩니다. source fixture에 필요한 root 안내를 포함했습니다.
    - [x] 회귀 11건을 추가해 어휘 누락·missing/duplicate/dynamic 선언·잘못된 참조·주석/fence decoy·root 독립 검색식·missing guide를 거부합니다. 실제 rg/GNU grep 명령을 인자 배열로 실행해 Owner 교체 후 남은 날짜·숨김 Markdown·Git 내부 제외·guide 제외·복사용 `_template` 결과를 확인합니다. 도구가 없는 환경은 명시적으로 skip하며 설치하거나 다른 도구로 통과를 가정하지 않습니다.
    - [x] 기준 `f9df2fa`에서 시작한 현재 브랜치 작업 트리의 source docs(303 links/45 files·절 참조 76개·invariant 5개)·stable locale·문서 회귀 65건·locale 회귀 54건·전체 unittest 205건이 통과했습니다. Linux에서는 Windows 전용 3건 skip이며 rg/GNU grep 실제 명령 회귀는 모두 실행했습니다. en/ko의 30-member export는 기준과 같은 inventory이고 `docs/TEMPLATE_GUIDE.md`만 byte가 달라졌습니다. 각 export에서 wrapper `--root`·artifact 자체 checker·tests 53건, maintainer 파일 미포함과 diff 검사를 확인했습니다. PR exact head의 원격 Windows/Linux CI·수동 리뷰·통합은 후속 확인합니다.
    - [x] PR #50 version 1 head `9bb68d2c786195e23cb25a13e772c01d76eb058d` / base `f9df2fa`의 세 수동 리뷰와 Windows #59·Linux #44 CI를 확인했습니다. 두 리뷰는 finding이 없고 Luna 댓글 `cmt_01m3nb0mf6f9f9zq9zbdy7pcm8`은 **C50-001**(P2·confidence 0.98·blocking=true)을 보고했습니다. root 검색 절에 `git grep`을 추가해도 통과하는 조건을 재현했으므로 병합하지 않고 수정합니다.
    - [x] C50-001: root 독립 검색 검사를 실제 §3으로 한정하고 shell 코드를 실행하지 않는 토큰 검사로 바꿨습니다. fenced·inline의 `git grep`, Git 옵션·줄 이어짐·wrapper·shell separator 형태를 거부하며 주석·단순 도구 이름 언급·다른 절의 무관한 검색 예시는 허용합니다. 잘못된 quotation은 오류로 진단합니다. 추가 회귀 2건은 수정 전 실패·수정 후 통과를 확인했습니다.
    - [x] 수정 작업 트리의 source docs·stable locale·문서 회귀 65건(Linux Windows 전용 1건 skip)·locale 회귀 56건·전체 unittest 207건(Linux Windows 전용 3건 skip)이 통과했습니다. rg/GNU grep 실명령 회귀는 모두 실행했으며 version 1 이후 locale·common payload byte와 inventory는 변경하지 않았습니다. 새 head의 원격 CI·재리뷰 결과는 이전 head의 성공과 구분합니다.
    - PR #50 Claude의 비finding 인계(`cmt_01m3nar359fxebfbewtjep1f39`): root 검사 범위 권고는 C50-001 수정에 반영합니다. 다음 release-prep의 locale guide 이력에 검색 선언 단일화·Bash 전제·TG 삭제 전 보관을 기록하고 artifact 변경 파일이 locale별 `docs/TEMPLATE_GUIDE.md`뿐임을 명시합니다. 공개 version·시점은 아직 확정하지 않았습니다.
    - [x] PR #50 version 2 head `61e730ff36f276b6a805d0c5ce240b61889c5456` / base `f9df2fa`의 세 수동 재리뷰가 C50-001 해소를 확인했습니다. P0·P1·Blocking P2는 없고 Windows #60·Linux #45 CI가 통과했습니다. 통과 head를 변경하지 않고 Origin merge `8d56698033fd40a982c6cf0d6bad6dbdeaee94c1`에 통합한 뒤 GitHub·로컬 `main`에도 non-force fast-forward했습니다. C48-001·C50-001의 구현·통합 해소를 확정하며 비차단 C50-002는 T-029에 인계합니다.
  - 완료 경계: 두 구현 PR의 검증과 Origin/GitHub 통합을 확인해 T-013의 구현·통합을 완료했습니다. locale payload 변경을 공개하는 후속 release·version·게시 시점은 별도 작업이며 설계 승인으로 완료 처리하지 않습니다.

- [x] **T-021 install preflight 순서 설계**
  - 정본·선택: [2026-09-28-install-preflight-order](./changes/2026-09-28-install-preflight-order/01-CHANGE.md). 2026-09-28 사용자가 PR #47 version 1 head `978be1788fd3e2fc15c72ac823b8c04815e5fc0e`의 A안을 선택해 D-010 §2.3의 현재 순서·오류 우선순위를 유지했습니다. 별도 구현·release 없이 설계 판단을 기록했으며 B는 미선택 비교 근거입니다.
  - 초기 근거: PR #46 merge `4c743f149d726c692684f8f626e31fd74db34a73`의 호출자·Linux fixture 6개와 PR #46의 C46-001 인계를 대조했습니다. version 1의 로컬 docs·stable locale·docs 회귀 55건·diff 검사와 Windows #51·Linux #36 CI가 통과했습니다.
  - 통합 결과: 승인 기록을 반영한 PR #47 version 2 head `fc186b11fb71236a26d64aecea4cdaf6b91bb435`을 Origin merge `ed3438f45977167390fd44aeddc6227d774fbccd`에 통합하고 GitHub `main`에도 non-force fast-forward했습니다. 세 리뷰 모두 새 finding이 없고 exact Windows #52·Linux #37 CI가 통과했습니다. 로컬 docs·stable locale·docs 회귀 55건·diff 검사와 두 독립 리뷰의 전체 unittest 184건(Linux에서 Windows 전용 2건 skip)·fixture 재현도 확인했습니다.
  - 인계 처리: PR #47의 선택 권고였던 “asset 404”를 `SHA256SUMS` 404로 명시해 HTTP 1회 표의 재현 조건을 고정했습니다. 원 코멘트 `cmt_01m3kcyck2ftf8hjwb5x33w05p`, 재확인 `cmt_01m3kdarb0e3br1njt1w8ybffa`는 finding이 아닌 표기 권고이며 T-013 문서 변경에서 반영합니다. 향후 순서 변경 시 REVIEW·BUGBOT 두 불변조건을 같은 구현 PR에서 갱신한다는 R-005도 비교 근거로 보존합니다.

- [x] **T-022 install 대상 불변조건 등록**
  - 출처·범위: 기존 T-022와 2026-09-28 사용자의 리뷰 후 다음 작업 진행 요청에 따라 승인된 D-010을 maintainer 리뷰 불변조건으로 등록합니다. 상위 계약은 [install 대상 설계](./changes/2026-09-22-install-target-contract/01-CHANGE.md) R-001·R-002·§2.3이며 D-011의 기존 symlink·junction 경계도 유지합니다.
  - 평가·선택: REVIEW의 일반 정확성·문서 계약 검사만으로 둘 수도 있지만, BUGBOT은 자신의 단일 파일에서 판단하므로 install 대상 보호를 두 불변조건 목록에 명시하는 안을 채택합니다. 기존 파일과 겹치지 않아도 비어 있지 않으면 거부하고, emptiness를 확인할 수 없으면 fail-closed합니다. 대상 검사 거부 시 tree를 보존하며, 빈 대상·읽기 전용 `adopt` 안내는 비어 있음 검사에서 거부한 경우로 한정합니다.
  - 설계 범위: 이미 승인·구현된 계약의 문서 등록이므로 DESIGN §1의 작은 문서 변경 예외를 적용하고 새 제품 결정·설계를 만들지 않습니다. 대상 preflight의 release·archive 검증 뒤 순서와 오류 우선순위는 D-010 그대로이며, 순서 재설계는 별도 T-021입니다.
  - 변경·검사: `docs/REVIEW.md` §6과 `.cursor/BUGBOT.md`의 `Install 대상 보존` 항목을 같은 문장으로 추가합니다. 기존 checker는 example을 제외한 전체 bullet 목록의 동등성을 검사하므로 코드·규칙 변경 없이 두 목록을 비교합니다. locale payload와 공개 asset은 이 maintainer 정책 변경에 포함되지 않습니다.
  - 최초 등록 검증: PR #46 version 1 head `dc571d9677de44bc72635a8eec7e2a4b6fa08bc4`에서 전체 unittest 184건(Linux의 Windows 전용 2건 skip), root docs의 두 목록 5개 항목 동등성, stable locale·diff 검사가 통과했습니다. 새·빈 대상 성공, 비어 있지 않은 대상과 `.git` 대상 거부·tree 보존, unreadable·uninspectable 대상 fail-closed 회귀를 포함합니다. 정책 문장과 `install` → `_resolve_target_root`·`_require_empty_install_target` → `_write_members`의 실제 순서를 대조했습니다. exact head의 Windows #48·Linux #33 CI도 통과했습니다.
  - C46-001 판정·수정: PR #46 version 1 head `dc571d9` / base `9a7764b`의 자동 리뷰와 Luna가 P3·confidence 0.90·blocking=true로 보고한 안내 범위 모호성을 수용했습니다. `_resolve_target_root`·`_link_kind`의 root·부모·검사 실패 메시지에는 `adopt` 안내가 없으므로, 두 불변조건에서 tree 보존은 대상 검사 거부에 적용하고 안내는 `_require_empty_install_target`의 비어 있음 검사 거부로 한정합니다. version 1은 기본 통과 기준을 충족했지만 같은 PR에서 문구를 수정했고, version 2의 세 재리뷰가 해소와 새 finding 없음을 확인했습니다.
  - 후속 문구 검증: root docs의 두 목록 5개 항목 일치, stable locale·docs 회귀 55건·diff 검사가 통과했습니다. installer 코드·locale payload는 수정하지 않았으며, version 2 exact head의 필수 CI와 두 독립 리뷰에서 전체 unittest 184건을 확인했습니다(Linux의 Windows 전용 2건 skip).
  - PR #45 인계: version 1 head `3281f0b` / base `b423c12`의 세 리뷰가 C44-001 해소와 새 finding 없음을 확인했습니다. T-026의 실제 Origin·GitHub 통합 완료는 아래 완료 항목에 반영합니다. 다음 release 기록에서는 PROJECT Metadata Status와 Current State의 공개 기준을 함께 확인하라는 권고를 유지합니다.
  - 통합 결과: PR #46 version 2 head `e113dd159a986633a87544866b164bbec6b2e7e5`을 Origin merge `4c743f149d726c692684f8f626e31fd74db34a73`에 통합하고 GitHub `main`에도 non-force fast-forward했습니다. exact head의 Windows #49·Linux #34 CI가 통과했습니다. C46-001은 해소됐으며 순서 변경 시 두 불변조건을 함께 갱신한다는 인계는 T-021 설계 범위에 연결합니다.

- [x] **T-026 문서 상태 중복 정리**
  - 출처·범위: PR #41 version 1 head `d86bee8`의 C41-001에서 파생한 기존 T-026과 PR #44 version 1 head `2165887a43aef91455cf7f493edc7d43282c41d3` / base `da4d6aef4b817e396cf1400e912b233a66b58601`의 C44-001을 함께 처리합니다. PROJECT §11과 T-017 설계 Metadata를 기존 root DOCS_GUIDE의 식별자·소유권 절(현 [MAINTAINER.md](./MAINTAINER.md) §7·§4)에 맞추는 maintainer 문서 변경입니다.
  - C44-001 판정·이관: T-017 설계 Status의 `다음 release 반영 전`은 공개 후 잘못된 현재 상태입니다. 세 리뷰가 같은 P3를 확인했고 confidence는 0.90~0.95, blocking 판정은 서로 달랐습니다. P0·P1·Blocking P2가 없어 PR #44를 통과시켰으며 T-026에서 해소했습니다. 영구 review deferral은 추가하지 않았습니다.
  - PR #45 정리 결과: 당시 PROJECT §11을 T-021·T-022·T-013·T-014의 미해결 판단과 TODO 링크로 줄였습니다. 완료·통합·CI 상세를 반복하는 방식은 상태 변경 시 동기화 지점을 늘리므로 채택하지 않았으며, 이미 지정된 실행·공개 기록과 확정된 제품 결정은 각 정본에서 보존했습니다.
  - 설계 Metadata: T-017 Status를 승인 상태 `Accepted`만 표시하도록 바꿉니다. D-011의 요구·승인·결정과 날짜별 변경 기록은 유지합니다. 공개 상태는 PROJECT의 현재 기준·CHANGELOG·T-028 기록에서 확인하며, Metadata를 release마다 고치는 사본으로 쓰지 않습니다.
  - 근거 보존: §11의 제품 결정은 PROJECT §1·§5·§8에, PR #37 final head `cc67e31`과 native CI 근거는 T-017 변경 기록·CI 문서에, T-020·T-023 등의 실제 통합은 해당 TODO 완료 항목에 이미 있습니다. 중복 문장을 제거해도 이 근거와 연결은 유지합니다.
  - 통합 결과: PR #45 version 1 head `3281f0b75b30138747e7d350704bf988b61fe056`을 Origin merge `9a7764bca550f828edad757b45150f735cb3d3f7`에 통합하고 GitHub `main`에도 non-force fast-forward했습니다. 세 리뷰 모두 새 finding이 없고 C44-001 해소를 확인했습니다. exact head의 Windows #46·Linux #31 CI가 통과했으며 root docs·stable locale·docs 회귀 55건·diff 검사도 통과했습니다. 전체 unittest 184건은 CI와 두 독립 리뷰에서 확인했습니다(Linux의 Windows 전용 2건 skip).

- [x] **T-028 `v2.3.3` 공개와 published 검증**
  - 범위·위임: 2026-09-28 사용자가 `v2.3.3` 공개부터 다음 기록 PR 게시까지 명시적으로 위임했습니다. D-007의 수동 게시 단계로 기존 draft를 공개하고, tag source의 읽기 전용 verifier로 published gate를 실행했습니다.
  - 공개 결과: [immutable Latest `v2.3.3`](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v2.3.3)을 2026-09-28 03:01:47 UTC(12:01:47 KST)에 공개했습니다. `isDraft=false`, `isImmutable=true`, `isPrerelease=false`이며 GitHub Latest identity도 일치합니다. 기존 draft asset 5개의 ID·SHA-256은 게시 전후 동일합니다.
  - source·ref: annotated tag의 exact source는 `989698d4070d7a9596117cf410362fea0b7f28bb`입니다. 공개·published 실행 시 Origin·GitHub `main`은 `da4d6aef4b817e396cf1400e912b233a66b58601`로 같았고 source는 그 조상이었습니다. 기록 PR의 source와 release의 source를 구분합니다.
  - published 검증: clean exact tag source에서 `python3 scripts/verify-release.py published --version 2.3.3 --source-commit 989698d4070d7a9596117cf410362fea0b7f28bb --repository jaff2836/coding-agent-docs-template --release-url https://github.com/jaff2836/coding-agent-docs-template/releases --base-version 2.3.2`가 exit 0으로 통과했습니다. Linux에서 tag source 자신의 verifier로 5개 asset byte·immutable Latest, latest·exact의 en·ko list/install/export/adopt, source export와의 동등성, `v2.3.2` base-aware upgrade 및 비어 있지 않은 install 대상의 거부·tree 불변을 확인했습니다.
  - 검증 범위: 이번 원격 published E2E는 Linux에서 실행했습니다. Windows는 tag source와 같은 tree의 PR #42 head에서 Windows #40 CI·native junction 회귀가 통과한 근거를 유지하며, native Windows published E2E를 실행했다고 표시하지 않습니다.
  - PR #43 version 1 인계: head `cb4bd84`의 세 리뷰 모두 새 finding이 없었고 Windows #42·Linux #27 CI가 통과했습니다. PROJECT Status·현재 공개 기준·D-011 공개 범위·§11과 en·ko README·changelog를 갱신합니다. 선택 제안인 draft target 변경은 기존 annotated tag와 exact-source 검증으로 게시 대상을 확인할 수 있어 현 상태를 유지했습니다.
  - 통합 결과: PR #44 head `2165887a43aef91455cf7f493edc7d43282c41d3`을 Origin merge `b423c12db3a4d0771272736a81b5e67789a38293`에 통합하고 GitHub `main`에도 non-force fast-forward했습니다. exact head의 Windows #44·Linux #29 CI가 통과했습니다. 리뷰의 유일한 P3 C44-001은 T-026에서 해소하며 공개·published 성공 근거는 유지합니다.

- [x] **T-027 `v2.3.3` draft candidate 검증과 기록**
  - 범위·위임: 2026-09-28 사용자 대화의 다음 작업 진행 요청에 따라 D-007의 수동 release 준비 단계로 annotated tag·draft asset을 준비하고 candidate gate를 실행했습니다. PR #43은 source changelog·TODO만 변경했고, 공개와 published 검증은 T-028이 소유합니다.
  - 확인한 source·ref: exact clean source `989698d4070d7a9596117cf410362fea0b7f28bb`에 local·GitHub annotated `v2.3.3` tag를 결합했습니다. candidate 실행 시 Origin·GitHub `main`도 같은 commit이었습니다. source tree는 리뷰를 통과한 PR #42 head `cdbe374465f6b676416a4ce73d29631b11ebcaf1`과 같습니다.
  - candidate 검증: `python3 scripts/verify-release.py candidate --version 2.3.3 --source-commit 989698d4070d7a9596117cf410362fea0b7f28bb --repository jaff2836/coding-agent-docs-template`가 exit 0으로 통과했습니다. 전체 unittest·root docs·stable locale·diff 검사, 반복 package byte 동등성, 두 remote·annotated tag와 [당시 GitHub draft](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v2.3.3)의 5개 asset 동등성을 확인했습니다. candidate 당시 draft는 `isDraft=true`, `isImmutable=false`, `isPrerelease=false`, `publishedAt=null`입니다.
  - version 선택 근거: PR #42가 준비한 `v2.3.3` patch를 유지합니다. 명령 집합·manifest schema 2·locale artifact inventory는 유지하고, D-011 경계 강제와 출력 실패·안내·검증 회귀를 묶습니다. Windows Python 3.12 미만의 실행 중단은 호환성 변화이므로 changelog와 draft notes에 명시합니다. patch 선택을 모든 기존 환경의 호환성 보장으로 해석하지 않습니다.
  - PR #42 version 2 인계: C42-001·C42-002는 해소됐고 새 finding은 없습니다. 별도 비차단 권고였던 version 선택 근거는 이 항목에, Python 업그레이드 우선 안내와 구버전 대안의 수정 누락은 en·ko source changelog 및 draft notes에 반영했습니다. T-026은 release 완료 후의 다음 문서 정리 후보로 우선순위를 올립니다.
  - 통합 결과: PR #43 head `cb4bd842d52f1f62b065793e2d85c2df7ad01020`을 Origin merge `da4d6aef4b817e396cf1400e912b233a66b58601`에 통합하고 GitHub `main`에도 non-force fast-forward했습니다. 세 리뷰에서 새 finding이 없었고 exact head의 Windows #42·Linux #27 CI가 통과했습니다. 공개·published 검증은 T-028이 소유합니다.

- [x] **T-025 `v2.3.3` release 후보 준비**
  - 통합 결과: en·ko artifact version·release history와 source changelog를 정렬한 PR #42 head `cdbe374465f6b676416a4ce73d29631b11ebcaf1`을 Origin merge `989698d4070d7a9596117cf410362fea0b7f28bb`에 통합하고 GitHub `main`에도 non-force fast-forward했습니다. tag·draft candidate 검증은 후속 T-027, 공개·published 검증은 T-028이 소유합니다.
  - 검증 근거: exact PR head의 Buildkite Windows #40·Linux #25가 통과했고, root docs·stable locale·docs test 55건·en/ko export와 artifact docs 검사를 확인했습니다. 같은 source의 package 2회가 5개 asset 모두 byte-identical했고, version 2 리뷰에서 C42-001·C42-002 해소와 새 finding 없음이 확인됐습니다.

- [x] **T-024 installer stdout 인코딩 후속**
  - 통합 결과: 비-UTF-8 stdout에서 `install`·`export`·`adopt` 완료 메시지가 `UnicodeEncodeError`로 거짓 실패를 일으키지 않도록 한 PR #41 head `e06e823dd5d7401c9c6a6853096a788d24afb184`을 Origin merge `2901f1a545d40a14ea95ed243231acb7f3bfab34`에 통합하고 GitHub `main`에도 non-force fast-forward했습니다. 공개 `v2.3.2` asset은 변경하지 않았습니다.
  - 검증 근거: 정확한 PR head의 Buildkite Windows #37·Linux #22가 통과했고, 전체 unittest 184건(Linux에서 Windows 전용 2건 skip), root docs·stable locale·`git diff --check`가 통과했습니다. PR #41 version 3 재리뷰에서 C41-001·C41-002 해소와 새 finding 없음이 확인됐습니다.

- [x] **T-020 install onboarding 진단·안내 평가**
  - 통합 결과: `.git`만 있는 대상의 거부 안내, 새 프로젝트의 `git init` 순서와 직접 부모 조건을 Origin PR #40 merge `f236bf2278fcde83fe0c08ae1d9aa8e422d09a32`에 통합하고 GitHub `main`에도 반영했습니다. D-010의 새·빈 대상 계약과 공개 `v2.3.2` asset은 변경하지 않았습니다.
  - 검증 근거: PR #40 exact head `cd3608f`의 Buildkite Windows #33·Linux #18이 통과했습니다. 전체 unittest 183건, root docs·stable locale, en·ko export와 artifact docs 검사 결과는 PR #40에 기록됐습니다.

- [x] **T-023 release 후보의 verifier·installer 계약 회귀**
  - 통합 결과: 실제 installer와 verifier의 새·빈 대상 허용, 겹치거나 무관한 파일이 있는 대상 거부·tree 불변을 같은 local fixture로 대조하는 회귀를 Origin PR #39 head `930e393`에서 `b40630a`로 병합하고 GitHub `main`에도 non-force fast-forward했습니다. 공개 `v2.3.2` asset은 변경하지 않았습니다.
  - 검증 근거: PR #39 exact head의 Buildkite Windows #30·Linux #15가 통과했습니다. 두 환경에서 전체 unittest 181개와 실제 installer subprocess 회귀를 실행했고, Windows native junction 테스트와 probe도 통과했습니다. 다음 release candidate는 별도 준비·검증 작업입니다.

- [x] **T-017 Windows junction 경계 검증**
  - 통합 결과: 승인된 [D-011 경계](./changes/2026-09-23-windows-junction-boundary/01-CHANGE.md)를 구현한 Origin PR #38 head `42d9923`을 `b5a9c4e`에 병합하고 GitHub `main`에도 non-force fast-forward로 반영했습니다. 공개 `v2.3.2` asset은 변경하지 않았습니다.
  - 검증 근거: PR #38 exact head의 Buildkite Windows #27·Linux #12가 통과했고, Windows native junction probe와 전체 unittest 180개, root docs·stable locale gate를 확인했습니다. 다음 release 후보의 installer·verifier 계약 회귀는 T-023이 소유합니다.

- [x] **T-019 `v2.3.2` 공개 기록과 지원 검증**
  - 통합 결과: T-018 exact source `4c6a798885404fdf5170769e271f7d06f4959234`의 candidate가 통과한 5개 asset을 교체 없이 [immutable Latest `v2.3.2`](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v2.3.2)로 공개했습니다. verifier의 새 install 거부 문구 대응과 공개 기록은 Origin PR #36 merge `cc791be2370e76930184e473061312518d5fe221`에 통합하고 GitHub `main`에도 non-force fast-forward로 반영했습니다.
  - 검증 근거: clean exact source를 `--root`로 지정한 보완 verifier의 `published --base-version 2.3.1`이 통과했습니다. Latest·immutable metadata와 게시 전과 같은 5개 asset, latest·exact의 en·ko list/install/export/adopt, base-aware upgrade, artifact와 겹치거나 무관한 파일이 있는 install 대상의 거부·tree 불변을 확인했습니다. 두 remote `main`이 merge commit을 가리킵니다.

- [x] **T-001 다국어 템플릿 source와 선택형 배포 도입**
  - 변경-ID: `2026-09-09-multilingual-template`
  - 통합 결과: W-001~W-006이 PR #3~#8로 `main`에 통합됐고 W-007 exact-head consumer probe와 bilingual release README가 `9cea178`에 반영됐습니다.
  - 검증 근거: [PLAN](./changes/2026-09-09-multilingual-template/03-PLAN.md)의 W-001~W-007과 검증 기록. tag·GitHub release는 T-002가 소유합니다.

- [x] **T-002 GitHub Releases 기반 v2.0.0 공개**
  - 변경-ID: `2026-09-18-github-releases-publication`
  - 통합 결과: `v2.0.0` tag commit `8bc8b1b`에서 생성한 기존 5개 draft asset을 재패키징·교체하지 않고 [immutable GitHub Release](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v2.0.0)로 공개했습니다. 게시 시 Origin·GitHub `main`은 `5eefc11`로 같았고 tag commit은 그 조상이었습니다.
  - 검증 근거: [PLAN](./changes/2026-09-18-github-releases-publication/03-PLAN.md)의 W-003·W-004 및 검증 기록. latest·exact-version의 en·ko install/export와 충돌 tree 불변 검증이 통과했습니다.

- [x] **T-003 프로젝트 전체 분석 skill 이관**
  - 변경-ID: `2026-09-18-project-analysis-skill`
  - 통합 결과: locale별 self-contained `project-analysis` skill과 README·manifest·checker 계약이 Origin PR #12 merge commit `5eefc11`에 통합됐습니다. 고정된 `v2.0.0` artifact는 변경하지 않았고 이 skill은 다음 release inventory에 포함됩니다.
  - 검증 근거: PR #12 exact-head 리뷰와 `main`의 root docs, stable locale, 전체 unittest 및 en·ko artifact 검사.

- [x] **T-004 기존 저장소 adoption 계약**
  - 변경-ID: `2026-09-18-existing-repository-adoption`
  - 통합 결과: 설계는 PR #14, adoption policy·release manifest schema 2·`adopt`는 PR #15, 기존 저장소 우선 문서는 PR #16, release 준비는 PR #18로 Origin `main`에 통합됐습니다. tag commit `36a123ff3bd939a99148e0f804f9e20924f6be0b`의 immutable GitHub Release `v2.1.0`으로 공개했습니다.
  - 검증 근거: [PLAN](./changes/2026-09-18-existing-repository-adoption/03-PLAN.md) W-004와 검증 기록. 원격 latest·exact의 install·export·adopt가 통과했습니다. `claude-review-e2e` baseline에서 대상 불변, PR #28과 같은 분류, report 반영 후 checker 통과를 확인했고, Claude·Codex·Cursor·OMP 로딩 probe가 통과했습니다.

- [x] **T-005 artifact `check-docs.py` 강화 반영**
  - 변경-ID: 없음 — 외부 계약을 바꾸지 않는 checker 결함 수정 묶음
  - 통합 결과: `claude-review-e2e` PR #28 head `719696f`의 강화분을 `template/common/`에 3-way merge로 반영했습니다. 미해결 P2 8건 중 7건을 수정하고 회귀 테스트 7개를 추가했습니다. Setext heading은 지원 범위 밖으로 명시하고 DFR-001로 기록했습니다. Origin PR #17 merge commit `6e664c374f87d26002124fa155c8345a121ba51f`에 통합됐습니다.
  - 검증 근거: 통합 후 `main`에서 전체 unittest 140개와 root docs·stable locale 검사가 통과했습니다. 공개된 `v2.1.0` ko artifact의 `scripts/check-docs.py`·`tests/test_check_docs.py`는 tag commit의 `template/common/` 파일과 byte-identical이고, 설치 tree에서 checker와 테스트 48개가 통과했습니다.

- [x] **T-006 consumer PR #28 마무리 (외부 저장소 `jaff2836/claude-review-e2e`)**
  - 통합 결과: `v2.1.0` `adopt` report를 반영한 PR #28 exact head `4b3987dad933142a192ebee08aea7c525a7681da`를 GitHub `main` merge commit `26c531beb65eaef8f524a00bcf8f06c52445c3d8`에 통합했습니다. 처리된 7개 review thread를 모두 해소했고 template 저장소로 이관한 P3는 T-009에 반영했습니다.
  - 검증 근거: exact head에서 Claude workflow #8과 jaff2836-pr-reviewer가 approve했고 네 job이 통과했습니다. 통합 `main`에서 checker test 48개, docs checker, Python compile과 `git diff --check`가 통과했으며 기존 `.github/`·`src/`는 PR에서 변경되지 않았습니다. 로컬 `.env`는 존재하지 않았고 통합된 `.gitignore`가 `.env`를 제외합니다.

- [x] **T-007 이미 적용한 저장소의 업그레이드를 위한 `adopt` 분류 개선**
  - 변경-ID: `2026-09-20-adopt-upgrade-classification`
  - 통합·공개 결과: base 전용 schema 1·2 검증, 3-way upgrade 분류, format 2 report와 공개 검증은 Origin PR #24, review 후속은 PR #25, release 준비는 PR #26 merge `70a5a7a9e97fa5a89609a120ad69bced7e8ae1ac`에 통합됐습니다. 같은 exact source를 annotated tag와 [immutable `v2.2.0` release](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v2.2.0)로 공개했습니다.
  - 검증 근거: [PLAN](./changes/2026-09-20-adopt-upgrade-classification/03-PLAN.md) W-001~W-005. candidate·published gate와 en·ko `v2.1.0` base-aware 원격 E2E가 통과했습니다. `claude-review-e2e@26c531beb65eaef8f524a00bcf8f06c52445c3d8`에서 생성 report와 base·current·target byte를 독립 대조했고 format 1 `missing 0`·`identical 10`·`merge 15`·`decision 4`·`blocked 0`이 format 2 `unchanged 11`·`template-only 2`·`project-only 14`·`converged 0`·`diverged 2`·`blocked 0`으로 분해되며 target tree는 불변임을 확인했습니다.

- [x] **T-008 release 검증 절차 스크립트화**
  - 변경-ID: `2026-09-20-release-verification`
  - 통합·운영 결과: Origin PR #20 merge `40306b65fe211402090d7a11b5c3ffafcb3689eb`의 검증 CLI로 `v2.1.1`부터 `v2.3.3`까지 실제 draft candidate·immutable published 경로를 반복 확인했습니다. 각 release에서 검증한 5개 asset을 게시 전후 교체하지 않았으며 exact source는 [변경 기록](./changes/2026-09-20-release-verification/01-CHANGE.md)에 남겼습니다.
  - 검증 근거: 최신 `v2.3.3` published는 Linux에서 tag source 자신의 verifier로 latest·exact의 en·ko `list-locales`·`install`·`export`·`adopt`, `v2.3.2` base-aware upgrade, source export와 비어 있지 않은 target 불변을 확인했습니다. release는 `isDraft=false`, `isImmutable=true`, Latest입니다.

- [x] **T-009 checker·installer 확정 결함 수정**
  - 통합·공개 결과: checker의 선택 파일 경계와 installer schema mismatch 복구 진단을 포함한 exact source `0cfcc896ee92ec018d12c88f3f2638a154b35720`을 annotated tag `v2.1.1`과 immutable GitHub Release로 공개했습니다.
  - 검증 근거: exact source의 전체 unittest 154개, root docs, stable locale, Python compile, `git diff --check`, 두 번 생성한 5개 package byte 동일성과 T-008 candidate·published gate가 통과했습니다.

- [x] **T-010 문서 소유권·skill Metadata·changelog 안내 정리**
  - 변경-ID: `2026-09-22-documentation-ownership`, 결정 D-009
  - 통합·공개 결과: locale artifact 가이드 정본화, root maintainer addendum, source root 두 사본과 locale 네 사본의 `project-analysis` Metadata 제거, en·ko `docs/CHANGELOG_GUIDE.md`와 source/artifact별 release history 검사를 Origin PR #28 merge `5066d821084545554588182f5250cc9dea12e444`에 통합했습니다. 같은 exact source를 annotated tag와 [immutable `v2.3.0` release](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v2.3.0)로 공개했습니다.
  - 검증 근거: exact source의 전체 unittest 167개, root docs, stable locale, 두 package와 draft 5개 asset byte 동일성, candidate와 `published --base-version 2.2.0`이 통과했습니다. published gate는 latest·exact의 en·ko `list-locales`·`install`·`export`·`adopt`, source export와 target 불변을 확인했습니다.

- [x] **DFR-001 `v2.2.0` 준비 재검토**
  - 결과: 공식 locale source는 적용 가이드 §3의 지원 Markdown 범위만 사용하고 full CommonMark parser가 필요한 새 결함 근거가 없어 현재 범위를 유지합니다. 범위 밖 구문이 공식 source에 들어가거나 적용 consumer에서 검증된 P1/P2 결함으로 재현되면 다시 검토합니다.

- [x] **T-011 release verifier adoption plan 진단 강화**
  - 통합 결과: malformed `adoption-plan.json`을 일관된 `VerificationError`로 진단하고 공개 plan v1의 status 계약을 verifier checkout의 installer와 분리한 구현을 Origin PR #22 merge commit `62d1de45d9eb9c8c0387b3f2c4007fcc17480a21`에 통합했습니다. 리뷰에서 확인한 기존 ancestry 진단 결함은 T-012로 분리했습니다.
  - 검증 근거: PR #22 exact code head `c2bf788288c4ad1b61d69597614b3918e537dae6`에서 verifier test 14개와 전체 unittest 156개, root docs, stable locale, Python compile, `git diff --check`, 공개 `v2.1.0` `published` 검증이 통과했습니다. 최종 문서 증분 `7721962976ac80a276398e2ce993b80dfe411c9b`은 T-012 추적만 추가했습니다. 이 구현 작업의 완료 범위는 Origin·GitHub 통합이며 다음 candidate·published 운영 검증은 T-008이 소유합니다.

- [x] **T-012 release verifier의 remote `main` 객체·history 진단**
  - 통합 결과: remote `main` 객체 부재, shallow history 부족, 충분한 shallow history와 실제 비조상 관계를 구분하는 진단을 Origin PR #25 merge `d821dec23b0e34295b96f9af0690ba15f2d33edb`에 통합했습니다.
  - 검증 근거: PR #25 head의 verifier test 16개와 전체 unittest 166개가 통과했고, 후속 exact source `70a5a7a9e97fa5a89609a120ad69bced7e8ae1ac`의 `v2.2.0` candidate·published 성공 경로에서 동기화된 두 remote `main`과 tag ancestry를 추가 fetch 없이 확인했습니다.

- [x] **T-015 Windows release 도구 호환성 수정**
  - 통합·공개 결과: POSIX 상대 경로 정렬, Windows materialized mode 의미, LF checkout과 제한된 symlink fixture skip을 Origin PR #30 merge `3b4bf674da8f7e8c13b2a69c45b2cf1f8ce54756`에 통합했습니다. release 준비 PR #31 merge `3460e4ccd0065bcd8a24fd64a6cd7135293926a0`의 5개 asset을 교체 없이 [immutable Latest `v2.3.1`](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v2.3.1)로 공개했습니다.
  - 검증 근거: PR head `a64a8897673924abe1c110baad3b2a6ecc8aa811`의 native Windows·Python 3.14.7에서 전체 unittest 174개(실패·오류 0, symlink 관련 skip 16)와 en·ko package·export artifact 검증이 통과했습니다. `v2.3.1` exact source의 `published --base-version 2.3.0`은 Linux와 native Windows 10.0.28000에서 모두 통과했고, Windows 실행은 synchronized `main` `969d1ed48414cee30e698067417d40122a1b8f59`과 5개 asset을 확인한 뒤 exit code 0으로 끝났습니다.

- [x] **T-016 새 프로젝트 `install` 대상 계약 정합화**
  - 변경-ID: `2026-09-22-install-target-contract`, 결정 D-010. Origin PR #34의 `f4004b727fc6e54ce40e7a05877ce74c20695aa4`은 merge commit `a105740ca16ea3e0b6092a7331bf60b89b06f4a3`으로 Origin `main`에 통합됐습니다.
  - 통합 근거: PR #34는 exact head의 installer 회귀 44개·전체 unittest 176개·root docs·stable locale·en/ko export artifact checker와 각 artifact test 53개·Python compile·`git diff --check`를 통과했습니다. 원격 CI runner는 이 템플릿이 제공하지 않아 `No checks reported`였고, 같은 gate를 로컬에서 실행했습니다.
  - release 경계: 공개 `v2.3.1` asset은 변경하지 않았습니다. D-010 계약을 포함한 `v2.3.2` 공개와 candidate·published 검증은 T-018·T-019가 소유합니다.

- [x] **T-018 `v2.3.2` release 준비**
  - 통합 결과: D-010·T-016이 포함된 source의 version·release history를 Origin PR #35 merge `4c6a798885404fdf5170769e271f7d06f4959234`에 통합하고 GitHub `main`에도 non-force fast-forward로 반영했습니다. 양쪽 `main`과 annotated `v2.3.2` tag가 같은 exact source를 가리킵니다.
  - 검증 근거: clean exact checkout의 root docs·stable locale·전체 unittest 176개, 2회 package byte 동일성, 같은 5개 asset의 GitHub draft와 candidate gate가 통과했습니다. 공개와 published 검증·기록은 T-019가 소유합니다.

## 완료된 Backlog 항목의 등록 당시 설명

2026-09-29에 위험 목록을 등록할 때 쓴 범위·완료 조건 설명입니다. 체크 표시는 보관 시점에 완료로 바꿨고, 본문은 등록 당시 그대로입니다.

- [x] **T-030 TODO·PLAN 기록 시점 계약 (merge 결합 서술·PR 원장)**
  - 출처: 2026-09-29 전체 분석과 후속 논의. merge된 `main`의 TODO가 한 PR씩 늦게 완료를 반영합니다. 원인은 통합 확인 뒤에만 Completed로 옮기는 규칙, 리뷰를 통과한 head의 동결, merge 뒤 기록 commit 금지(당시 root DOCS_GUIDE의 실행·통합 절, 현 [MAINTAINER.md](./MAINTAINER.md) §8과 [REVIEW_ROUND.md](./REVIEW_ROUND.md) §9)와, 자기 PR의 CI·리뷰 결과를 그 PR 안에 기록하는 관행이 겹친 것입니다.
  - 사용자 결정(2026-09-29): branch 문서는 그 branch의 최종 head가 merge되는 시점까지의 상태를 결합 서술할 수 있습니다. merge 이후 사건(release 공개, GitHub 동기화, 다른 PR, 외부 검증)을 서술하는 것은 기본적으로 위반이며, 사용자가 명시적으로 요청한 경우에만 허용합니다.
  - 설계 제안(미승인): 자기 head의 CI 번호·리뷰 판정·merge SHA는 TODO에 쓰지 않고 PR을 원장으로 삼아 기록 전용 commit을 없앱니다. 최종 head 리뷰에서 새로 나온 finding은 `문서 반영 대기`로 다음 PR이 받습니다. 예외 요청의 근거를 PR 본문에 남기는 방식과 release candidate·공개 기록 PR 통합도 설계에서 검토합니다.
  - 경계: locale `DOCS_GUIDE.md`·`02-TODO.md`·`REVIEW_ROUND.md` §9와 review-round skill은 artifact이므로 DESIGN 절차·사용자 승인·release가 필요합니다. 결정 ID는 승인 때 발급합니다.
- [x] **T-031 CI 검색 도구 gate**
  - 출처: 2026-09-29 분석과 사용자 제공 CI 로그. 사용자가 두 Buildkite worker에 rg를 설치한 뒤 Linux #48·Windows #63에서 ripgrep 회귀가 실행됐습니다. Windows #63의 GNU grep 회귀는 `grep is unavailable`로 skip됐습니다. Windows worker에는 전체 Git for Windows가 설치돼 있습니다.
  - 범위: Linux·Windows pipeline에서 unittest 전에 `rg`와 GNU grep을 확인해 없으면 build를 실패시킵니다. Windows는 Git for Windows의 `usr\bin`을 그 단계 PATH 뒤에 붙여 Git Bash와 같은 GNU grep을 쓰며 System32 도구를 가리지 않게 합니다. [CI.md](./CI.md) §6에 도구 요구를 기록하고 테스트 코드와 artifact는 바꾸지 않습니다.
  - 완료 조건: exact head의 Windows·Linux 로그에서 ripgrep·GNU grep 회귀가 모두 실행·통과하고 통합됩니다.
- [x] **T-032 원격 운영: GitHub `main` 보호·동기화 절차·tag 정책**
  - 출처: 2026-09-29 분석. GitHub에는 `v*` tag ruleset만 있고 `main` branch protection이 없습니다(branch protection API 404 확인). Origin→GitHub `main` non-force fast-forward 절차는 TODO 기록에만 있고 maintainer 문서에 없습니다. Origin에는 v2.2.0~v2.3.2 tag만 있으며, release verifier는 GitHub tag만 사용합니다.
  - 범위: GitHub `main`의 force push·삭제를 막고 fast-forward push는 허용하는 ruleset(사용자 실행), root maintainer 문서의 동기화 절차와 tag 정본 명시, Origin tag 동기화 여부 결정.
- [x] **T-033 TODO 완료 이력 보관** — Completed에 PR별 검증 로그가 누적돼 이 문서가 커졌습니다. Completed 규칙의 "완료 이력이 길어지면 보관 문서로 연결"을 적용해 요약·링크만 남기며, T-030·T-014 구현 PR의 diff가 커서 그 다음 PR로 나눠 진행합니다.
- [x] **T-014 병렬 리뷰 finding ID 충돌 방지 방식 검토** — reviewer-qualified ID와 종합 단계 canonical ID 부여를 우선 검토하고, 반복 근거와 사용자 승인 없이 `REVIEW.md`·`REVIEW_ROUND.md` 계약을 바꾸지 않습니다. T-030과 같은 문서를 바꾸므로 한 설계 PR에서 다룹니다. 2026-09-29부터 Claude가 개발, Codex가 리뷰를 맡는 등 리뷰어 구성이 바뀔 수 있으므로 모델명이 아닌 고정 리뷰어 슬롯 라벨을 기준으로 검토합니다. PR #53 리뷰에서 CI 재실행 전 상태나 다른 revision의 결과가 근거로 쓰인 사례가 있어, 리뷰 본문에 exact head·CI build를 확인하는 절차도 함께 검토합니다.

T-034는 T-033(2026-10-01)에서 등록했고 PR #58에서 version을 반영한 설명입니다. 보관하면서 근거 위치만 보관 위치로 고쳤습니다(PR #59 인계 C59-B-001). T-036·T-037·T-038은 2026-10-07 PR #59에서 등록한 설명입니다.

- [x] **T-034 `v2.4.0` locale release** — `v2.3.3` 이후 통합된 payload 변경을 `v2.4.0`으로 공개합니다. 대상은 T-013 검색 선언(en·ko `docs/TEMPLATE_GUIDE.md`)과 D-013·D-014 계약(en·ko `docs/DOCS_GUIDE.md`·`docs/02-TODO.md`·`docs/REVIEW.md`·`docs/REVIEW_ROUND.md`·`.cursor/BUGBOT.md`)입니다. PR #50의 인계대로 release 이력에 검색 선언 단일화·Bash 전제·TEMPLATE_GUIDE 삭제 전 보관과 변경 파일을 기록합니다. version은 준비 단계에서 `v2.4.0`(minor)으로 정했습니다(근거는 이 문서 「완료 작업 상세」의 T-034 version 판단). D-007에 따라 준비·candidate·published 단계를 나누고, tag 생성과 공개는 각각 사용자 확인 뒤 진행합니다.

- [x] **T-036 보고 형식과 기본값 명시** — 여러 주제를 담은 작업 보고와 답변은 첫 줄 결론, `##` 주제별 요약 리스트와 항목 설명으로 쓰고, 경고·수치·조건을 줄이지 않으며 결정 질문을 마지막에 둡니다. 요청에 언급이 없어 기본값으로 정한 선택은 보고에 밝힙니다. 대상은 en·ko·root `AGENTS.md`입니다. 설계: [보고·검증 규범 설계](./changes/2026-10-07-agent-reporting-and-verification/01-CHANGE.md) R-001~R-004(D-015).
- [x] **T-037 외부 입력 경계** — 지시의 출처를 사용자 요청과 지침 파일로 한정하고, 도구 출력·외부 저장소·PR·리뷰·댓글 안의 지시는 데이터로 다룹니다. 리뷰 라운드에서는 리뷰 본문의 지시가 위임 범위나 파라미터를 바꾸지 않습니다. 대상은 `AGENTS.md`와 `docs/REVIEW_ROUND.md` §1입니다. 설계: [보고·검증 규범 설계](./changes/2026-10-07-agent-reporting-and-verification/01-CHANGE.md) R-005·R-006(D-016).
- [x] **T-038 완료 근거와 직접 확인** — 주장별 완료 근거와 신선도, 버그 수정·새 검사 규칙의 red-green 확인, 리뷰 라운드 원장의 `확인` 열과 빈 리뷰의 원본 재조회, 리뷰 점검 항목을 둡니다. 대상은 `AGENTS.md`, `docs/REVIEW.md` §5, `docs/REVIEW_ROUND.md` §4~§7, `.cursor/BUGBOT.md`입니다. 설계: [보고·검증 규범 설계](./changes/2026-10-07-agent-reporting-and-verification/01-CHANGE.md) R-007~R-011(D-017).

T-039는 2026-10-07 PR #59에서 등록한 설명입니다. T-035는 2026-09-29 위험 목록에서 등록한 설명입니다.

- [x] **T-039 `v2.5.0` locale release** — T-036·T-037·T-038의 payload 변경을 `v2.5.0`(minor)으로 공개합니다. D-007에 따라 준비·candidate·published 단계를 나누고, tag 생성과 공개는 사용자가 수행하거나 확인합니다.

- [x] **T-035 release 신뢰 루트 검토 (서명·attestation)** — installer는 같은 release의 `SHA256SUMS`·manifest로 무결성을 확인하지만 게시 계정 탈취는 막지 못하며, immutable release와 tag ruleset으로 완화합니다. 게시 권한 구조가 바뀌거나 외부 배포 요구가 생기거나 표준 라이브러리만으로 GitHub release attestation을 검증할 경로가 확인되면 D-004 확장 설계로 재검토합니다.

T-041~T-045는 2026-10-08 PR #66에서 등록한 설명입니다. T-043은 보류(TODO Blocked), T-045는 취소(TODO Cancelled)되어 체크하지 않았습니다. 보관하면서 T-041의 근거 위치만 보관 위치로 고쳤습니다.

- [x] **T-041 native Windows published 검증** — `v2.3.3`·`v2.4.0`·`v2.5.0`의 published E2E를 처음에는 Linux에서만 실행했습니다(그전 마지막 native 실행은 `v2.3.1`). 2026-10-08 사용자가 Windows에서 `v2.5.0` 검증을 실행해 통과했고, 사용자 결정에 따라 이후 release의 Windows 검증은 Buildkite 수동 build로 실행합니다. 남은 일은 그 Buildkite 경로의 실환경 확인입니다(이 문서 「완료 작업 상세」의 T-041 항목).
- [x] **T-042 Origin 원격 branch 정리** — merge가 끝난 `claude/*`·`codex/*` 원격 branch 60여 개를 정리합니다. branch 삭제는 명시 요청이 있어야 하므로 사용자 승인 뒤 merge 여부를 확인한 branch만 지웁니다.
- [ ] **T-043 community locale 설계** — `en`·`ko` 외 locale을 추가하는 설계입니다. 기존 보류 항목(두 공식 locale 지원 검증 뒤 재검토)의 조건은 `v2.0.0`~`v2.5.0` 공개로 충족된 것으로 봅니다. locale 선택, `experimental`·`complete` 상태 정책(안정판에는 `complete`만 포함), 번역 검수자, 번역 단위를 정합니다. en source는 추적 파일 24개, Markdown 약 264k자입니다.
- [ ] **T-045 community locale 구현** — T-043 설계에 따라 manifest·상태·검사 PR과 번역 묶음별 PR로 나눠 구현합니다. 번역마다 사람의 검수가 필요합니다.

T-044·T-046은 2026-10-08 PR #66에서 등록했고 같은 날 취소했습니다(TODO Cancelled).

- [ ] **T-044 문서 필터 payload 이관 (조건부)** — T-040 평가에서 이관을 정하면 en·ko 문서 필터의 설계와 구현을 진행합니다.
- [ ] **T-046 `v2.6.0` release** — T-044의 payload 변경을 D-007 단계로 공개합니다(T-045는 취소). 바뀐 payload가 없으면 생략합니다.

T-051은 2026-10-08 PR #70에서 등록했고 PR #73에서 T-052·T-053을 범위에 더한 설명입니다.

- [x] **T-051 `v3.0.0` release** — T-050의 installer·payload 변경과 T-052·T-053의 payload 변경을 major release로 D-007 단계에 따라 공개합니다. Linux·macOS의 Python 3.11 이하 사용자에게 이전 installer 대안을 안내합니다. 공개 뒤 기록 PR에서 root README 명령의 `--release-url`을 빼고 Prerequisites를 고칩니다.

T-059는 2026-10-12 PR #77에서 등록했고 PR #80에서 T-060 공개를 범위에 더한 설명입니다.

- [x] **T-059 `v3.0.1` release** — T-055의 installer 변경과 T-060의 artifact checker 수정을 D-007 단계에 따라 patch release로 공개합니다. candidate는 T-058을 포함해 실행합니다.

T-064는 2026-10-13 PR #83에서 등록했고 PR #84에서 version을 `v3.1.0`(minor)으로 정한 설명입니다.

- [x] **T-064 `v3.1.0` release** — T-063의 en·ko TEMPLATE_GUIDE 변경을 D-007 단계에 따라 minor release로 공개합니다.

T-066은 2026-10-14 PR #86에서 등록했고 MR !1에서 T-067·T-068을 묶어 `v3.2.0`으로 정했으며, MR !5에서 다듬은 설명입니다.

- [x] **T-066 `v3.2.0` release** — T-065·T-067·T-068의 payload 변경을 D-007 단계에 따라 minor release로 공개합니다. candidate·published 검증은 `--base-version 3.1.0`으로 합니다.

T-069는 2026-10-28 MR !2에서 등록했고 MR !3에서 리뷰어 구성을 더한 설명입니다. 등록 당시에는 Linux pipeline을 Buildkite integration으로 연결했다고 적었지만, 2026-10-30 조회에서 그 integration은 꺼져 있었고(마지막 변경 2026-10-28 07:41Z) 두 pipeline 모두 push webhook(Linux는 07:51Z 생성)으로 연결돼 있었습니다. 리뷰어 구성의 덮어쓰는 note 설명도 당시 기준입니다. 2026-10-31 MR !5에서 앞 head의 note `4129855307`가 남은 채 새 head의 note `4130257682`가 달려 head별 게시를 확인했고, 현재 게시 위치와 finding 인용은 root `docs/REVIEW_ROUND.md` §2.1과 당시 root DOCS_GUIDE의 식별자 절(현 `docs/MAINTAINER.md` §7)를 따릅니다.

- [x] **T-069 GitLab 이전 반영** — 2026-10-28 사용자 결정으로 Origin(Cursor)을 비활성화하고 개발·MR·필수 CI를 GitLab으로 옮겼습니다. 이미 바꾼 것은 로컬 remote(`origin`=GitLab, `cursor-origin`=이전 Origin), Buildkite 두 pipeline의 저장소(GitLab SSH, agent deploy key), GitLab push 연결(Linux는 Buildkite integration, Windows는 webhook), Buildkite commit status와 GitLab "Pipelines must succeed"입니다. 이 작업은 그 상태를 root 문서와 maintainer 도구에 반영합니다.
  - 대상: `docs/CI.md` §6(필수 check, 저장소 URL, 연결 방식), root `docs/template/TEMPLATE_GUIDE.md` §5(개발 host, remote 이름, GitLab merge 뒤 GitHub fast-forward, tag 정책), root `docs/DOCS_GUIDE.md`의 통합 대상·원장, 이 문서의 Integration target, PROJECT의 현재 운영 서술, `scripts/verify_release.py`의 `--origin-remote` 도움말과 오류 메시지
  - 유지: 과거 Origin PR 번호·merge SHA 기록과 Cursor Bugbot 어댑터(`.cursor/BUGBOT.md`)는 바꾸지 않습니다.
  - 리뷰어 구성(2026-10-29 사용자 결정): Cursor `A`와 Codex `B`를 중단하고 pr-reviewer를 상시 리뷰어 `C`로 root `docs/REVIEW_ROUND.md` §2.1에 등록했습니다. 슬롯 배정은 당시 root DOCS_GUIDE의 식별자 절(현 `docs/MAINTAINER.md` §7)에 적었습니다. MR !3으로 반영합니다. 이 프로젝트는 2026-10-29 pr-reviewer에 연결됐습니다(05:43Z project webhook, merge request 이벤트). 같은 날 운영 서비스가 MR !3에 리뷰를 게시했고, 게시 계정은 사용자 계정에서 group 서비스 계정으로 바뀌었습니다. push 뒤 같은 note를 갱신하는 것이 pr-reviewer 설계의 의도이고(2026-10-29 사용자 확인), 운영도 그렇게 동작합니다. 2026-10-30 02:01:58Z에 MR !3에 `ac96e85`를 push하자 02:02:01Z에 서비스 계정이 앞 head의 note를 새 head의 진행 중 표시로 고쳤습니다. 그래서 `REVIEW_ROUND.md` §2.1 게시 위치를 덮어쓰기(sticky)로 적었고, 이 리뷰어에는 `REVIEW_ROUND.md` §7의 덮어쓰는 리뷰어 원장 규칙이 적용됩니다. note가 finding에 슬롯 ID를 붙이지 않아, finding은 당시 root DOCS_GUIDE의 식별자 절(현 `docs/MAINTAINER.md` §7)에 따라 `<note id>@<head 12자리>/<항목 번호>`로 가리킵니다. 같은 note는 02:10:14Z에 `**판정: 의견**`으로 바뀌었지만 LLM 응답 파싱에 실패해 "이 PR은 리뷰되지 않았습니다" 경고가 함께 붙었습니다. 그래서 `REVIEW_ROUND.md` §2.1 완료 판별에 이 경고를 넣었습니다.
  - 완료 조건: root 문서·도구 검사와 관련 테스트 통과, 남은 Origin 언급이 과거 기록뿐인지 대조. payload는 바뀌지 않아 release가 필요 없습니다.

2026-09-29 분석의 root §3 검색식 allowlist 권고는 T-029에서 해소됐고, 작업 트리의 로컬 `.swp` 파일은 저장소 작업이 아니어서 등록하지 않았습니다.

## 통합된 Backlog PR 순서

| 순서 | PR 단위 | 작업 | 선행조건·통합 경계 |
| --- | --- | --- | --- |
| 1 | `codex/t017-windows-junction-design` | T-017: native Windows에서 junction을 재현·설계 | **Integrated** — Origin PR #37 merge `9d53913`과 GitHub `main` fast-forward를 확인했습니다. Windows·Linux 전체 gate와 native 재현을 통과했고, 경계 범위는 D-011로 확정했습니다. |
| 2 | `codex/t017-junction-boundary-implementation` | T-017: 승인된 경계와 native 회귀를 구현 | **Integrated** — Origin PR #38 merge `b5a9c4e`와 GitHub `main` fast-forward를 확인했습니다. 정확한 head의 Windows #27·Linux #12 CI가 통과했습니다. |
| 3 | `codex/t023-release-verifier-contract-regression` | T-023: 실제 installer와 verifier의 설치 거부 계약을 release 전 회귀로 연결 | **Integrated** — Origin PR #39 merge `b40630a`와 GitHub `main` fast-forward를 확인했습니다. Windows #30·Linux #15 CI가 통과했습니다. |
| 4 | `codex/t020-install-onboarding-guidance` | T-020: C34-001과 parent-directory 안내 권고를 진단·문서·회귀로 평가 | **Integrated** — Origin PR #40 merge `f236bf2`와 GitHub `main` 반영 확인; `v2.3.3` asset에 포함 |
| 5 | `codex/t024-installer-stdout-encoding` | T-024: 비-UTF-8 stdout에서 설치 후 거짓 실패 방지 | **Integrated** — Origin PR #41 merge `2901f1a`와 GitHub `main` fast-forward 확인; `v2.3.3` asset에 포함 |
| 6 | `codex/v233-release-prep` | T-025: `v2.3.3` version·이력·package 후보 준비 | **Integrated** — Origin PR #42 merge `989698d`와 GitHub `main` fast-forward 확인 |
| 7 | `codex/v233-candidate-record` | T-027: tag·draft candidate 검증과 인계 기록 | **Integrated** — Origin PR #43 merge `da4d6ae`와 GitHub `main` fast-forward 확인 |
| 8 | `codex/v233-publication-record` | T-028: `v2.3.3` 공개·published 검증 | **Integrated** — Origin PR #44 merge `b423c12`와 GitHub `main` fast-forward 확인; immutable Latest·Linux published 통과 |
| 9 | `codex/t026-document-status-ownership` | T-026: PROJECT §11·설계 Status 중복 정리 | **Integrated** — Origin PR #45 merge `9a7764b`와 GitHub `main` fast-forward 확인; C44-001 해소 |
| 10 | `codex/t022-install-target-invariant` | T-022: 승인된 install 대상 계약을 REVIEW/BUGBOT 불변조건으로 등록 | **Integrated** — Origin PR #46 merge `4c743f1`와 GitHub `main` fast-forward 확인; C46-001 해소 |
| 11 | `codex/t021-install-preflight-order-design` | T-021: preflight 순서 유지·변경을 비교·합의 | **Integrated** — Origin PR #47 merge `ed3438f`와 GitHub `main` fast-forward 확인; A 유지·별도 구현 없음 |
| 12 | `codex/t013-operation-contract-design` | T-013: source/artifact checker·LF·placeholder 회귀 방지 범위를 설계 | **Integrated** — Accepted A(D-012), Origin PR #48 merge `4b8ccc1`·GitHub fast-forward 확인. 구현 1 PR #49 merge `f9df2fa`, 구현 2 PR #50 merge `8d56698`·Windows #60·Linux #45 통과; T-013 구현·통합 완료 |
| 13 | `codex/t029-root-search-command-forms` | T-029: C50-002·C51-001·C51-002 root 검색식 gate 보강 | **Integrated** — Origin PR #51 merge `f066978`·GitHub fast-forward 확인; Windows #64·Linux #49 통과 |
| 14 | `claude/t031-ci-search-tools` | T-031: CI 검색 도구 gate | **Integrated** — #52 merge `05dbe80` 뒤 Origin PR #53 merge `291ad30`·GitHub fast-forward 확인; Windows #67·Linux #52 통과 |
| 15 | `claude/t032-remote-operations` | T-032: GitHub `main` 보호·Origin→GitHub 동기화 절차·tag 정책 | **Integrated** — Origin PR #54 merge `e55fcd9`·ruleset 아래 GitHub fast-forward 확인; Windows #75·Linux #60 통과 |
| 16 | `claude/t030-t014-contract-design` | T-030·T-014: 기록 시점·리뷰 finding ID 계약 설계 | **Integrated** — Accepted D-013·D-014, Origin PR #55 merge `a608627`·GitHub fast-forward 확인; Windows #78·Linux #63 통과 |
| 17 | `claude/t030-t014-contract` | T-030·T-014: 승인 계약 구현 | **Integrated** — Origin PR #56 merge `379c0f0`·GitHub fast-forward 확인 |
| 18 | `claude/t033-todo-history-archive` | T-033: TODO 완료 이력 보관 | **Integrated** — Origin PR #57 merge `0f947b5`·GitHub fast-forward 확인; 새 기록 규칙의 첫 적용 |
| 19 | `claude/v2.4.0-release-prep` | T-034: `v2.4.0` locale release | **Integrated·Published** — 준비 Origin PR #58 merge `4fe3f76`·GitHub fast-forward 확인; 2026-10-07 annotated tag·immutable Latest 공개, candidate·published(`--base-version 2.3.3`) 통과 |
| 20 | `claude/t036-t038-reporting-verification-design` | T-036·T-037·T-038: 보고·검증 규범 설계 | **Integrated** — Accepted D-015~D-017, Origin PR #59 merge `3ddc35c`·GitHub fast-forward 확인; `v2.4.0` 공개 기록 포함 |
| 21 | `claude/t036-t038-reporting-verification` | T-036·T-037·T-038: 승인 계약 구현 | **Integrated** — Origin PR #60 merge `e2aca32`·GitHub fast-forward 확인 |
| 22 | `claude/v2.5.0-release-prep` | T-039: `v2.5.0` locale release | **Integrated·Published** — 준비 Origin PR #61 merge `6d04b97`·GitHub fast-forward 확인; 2026-10-07 annotated tag·immutable Latest 공개, candidate·published(`--base-version 2.4.0`) 통과 |
| 23 | `claude/t035-t040-attestation-guide-doc-filter` | T-035 README 검증 안내, T-040 필터 시범 도입 | **Integrated** — Origin PR #63 merge `b442caf`·GitHub fast-forward 확인; T-035 완료 |
| 24 | `claude/t040-filter-scope` | T-040: 필터 대상 범위 수정(C63-B-001), 시범 1/5 | **Integrated** — Origin PR #64 merge `e4e8c2d`·GitHub fast-forward 확인 |
| 25 | `claude/t040-filter-procedure` | T-040: 필터 절차·평가 기준 보완, 시범 2/5 | **Integrated** — Origin PR #65 merge `3bbf8b9`·GitHub fast-forward 확인 |
| 26 | `claude/t041-windows-published-and-plan` | T-041 native Windows published 검증 기록, T-041~T-046 등록, 기록 정리 | **Integrated** — Origin PR #66 merge `e105412`·GitHub fast-forward 확인 |
| 27 | (PR 없음) | T-042 Origin의 merge된 원격 branch 정리 | **완료** — 2026-10-08 원격 branch 66개 삭제, `main`만 남음. 기록은 28행 PR |
| 28 | `claude/t041-t043-records` | T-041 완료, T-042 결과, T-043 보류·T-045 취소 기록 | **Integrated** — Origin PR #67 merge `31458c0`·GitHub fast-forward 확인 |
| 29 | `claude/t040-stop-filter-self-check` | T-040 시범 평가와 결정: 문체 필터 중단, 자기 점검 규칙 추가 | **Integrated** — Origin PR #68 merge `e9a6820`·GitHub fast-forward 확인 |
| 30 | `claude/readme-install-restructure` | T-048 root README 설치 절 정리 | **Integrated** — Origin PR #69 merge `220188d`·GitHub fast-forward 확인 |
| 31 | `claude/t049-t051-installer-checks-design` | T-049·T-050·T-051 설계(D-018·D-019) | **Integrated** — Origin PR #70 merge `7013011`·GitHub fast-forward 확인 |
| 32 | `claude/t049-maintainer-checks` | T-049 root 사본·README locale 표 검사 | **Integrated** — Origin PR #71 merge `05b7007`·GitHub fast-forward 확인 |
| 33 | `claude/t050-installer-defaults` | T-050 installer 기본 URL과 Python 3.12 하한, T-052 Completed 안내문 | **Integrated** — Origin PR #72 merge `9579191`·GitHub fast-forward 확인(2026-10-11) |
| 34 | `claude/t053-self-check-payload` | T-053 자기 점검 규칙 payload 반영, T-047 종료 | **Integrated** — Origin PR #73 merge `74ea56b`·GitHub fast-forward 확인 |
| 35 | `claude/v3.0.0-release-prep` | T-051 `v3.0.0` release | **Integrated·Published** — 준비 Origin PR #74 merge `2c27a4d`·GitHub fast-forward 확인; 2026-10-12(KST) annotated tag·immutable Latest 공개, candidate·published(`--base-version 2.5.0`, Linux·Windows) 통과; 공개 기록은 PR #75 |
| 36 | `claude/installer-hardening` | T-055 installer 경로·복구·manifest 검사 보강 | **Integrated** — Origin PR #77 merge `de6e666`·GitHub fast-forward 확인. 공개는 T-059 |
| 37 | `claude/t056-t057-maintainer-and-readme` | T-056 package source 대조와 locale 주석 해석 | **Integrated** — Origin PR #79 merge `56b2cf9`·GitHub fast-forward 확인(38과 함께). release 불필요 |
| 38 | `claude/t056-t057-maintainer-and-readme` | T-057 root README attestation 순서와 CI 문구 | **Integrated** — Origin PR #79 merge `56b2cf9`·GitHub fast-forward 확인(37과 함께). release 불필요 |
| 39 | `claude/t058-candidate-e2e` | T-058 candidate 실제 package E2E | **Integrated** — Origin PR #78 merge `6b3d5da`·GitHub fast-forward 확인. T-059 candidate부터 적용 |
| 40 | `claude/t060-artifact-comment-backticks` | T-060 artifact checker의 주석 안 backtick 해석 | **Integrated** — Origin PR #80 merge `9568803`·GitHub fast-forward 확인. 공개는 T-059 |
| 41 | `claude/v3.0.1-release-prep` | T-059 `v3.0.1` release | **Integrated·Published** — 준비 Origin PR #81 merge `820cdc0`·GitHub fast-forward 확인; 2026-10-13(KST) annotated tag·immutable Latest 공개, candidate·published(`--base-version 3.0.0`, Linux·Windows) 통과; 공개 기록은 PR #82 |
| 42 | `claude/t061-t063-schema-install-guidance` | T-061 release manifest schema 정합 | **Integrated** — Origin PR #83 merge `36138e2`·GitHub fast-forward 확인(43·44와 함께). release 불필요 |
| 43 | `claude/t061-t063-schema-install-guidance` | T-062 install 대상 경로 조건 안내 | **Integrated** — Origin PR #83 merge `36138e2`·GitHub fast-forward 확인(42·44와 함께). release 불필요 |
| 44 | `claude/t061-t063-schema-install-guidance` | T-063 템플릿 행동 검증 사례 보강 | **Integrated** — Origin PR #83 merge `36138e2`·GitHub fast-forward 확인(42·43과 함께). 공개는 T-064 |
| 45 | `claude/v3.1.0-release-prep` | T-064 `v3.1.0` release | **Integrated·Published** — 준비 Origin PR #84 merge `3c5b13f`·GitHub fast-forward 확인; 2026-10-14(KST) annotated tag·immutable Latest 공개, candidate·published(`--base-version 3.0.1`, Linux·Windows) 통과; 공개 기록은 PR #85 |
| 46 | `claude/t065-delegation-input-rule` | T-065 위임 입력 규칙 | **Integrated** — Origin PR #86 merge `9326c1e`(merge commit 기준)·2026-10-28 GitHub `main` 일치 확인. 공개는 T-066 |
| 47 | `claude/t067-checker-markdown-fixes` | T-067 검사기 Markdown·정책 판정 수정 | **Integrated** — GitLab MR !1 merge `7551c22`·GitHub fast-forward 확인(48의 `7d23741`과 함께). 공개는 T-066 |
| 48 | `claude/t068-review-adoption-wording` | T-068 리뷰 라운드·적용 기록 문구 | **Integrated** — 47 위에 쌓은 GitLab MR !2를 47 통합 뒤 target `main`으로 바꿔 merge `7d23741`·GitHub fast-forward 확인. 공개는 T-066 |
| 49 | `claude/t069-gitlab-migration-docs` | T-069 GitLab 이전 반영 | **Integrated** — GitLab MR !4 merge `4b0e734`·GitHub fast-forward 확인. 리뷰어 구성은 `claude/t069-reviewer-roster`(MR !3 merge `018ce5c`)로 먼저 통합. release 불필요 |
| 50 | `claude/v3.2.0-release-prep` | T-066 `v3.2.0` release | **Integrated·Published** — 준비 GitLab MR !5 merge `48c52a8`·GitHub fast-forward 확인; 2026-10-31(KST) annotated tag·immutable Latest 공개, candidate·published(`--base-version 3.1.0`, Linux·Windows) 통과; 공개 기록은 MR !6 |
| 51 | `claude/t071-check-docs-reference-fix` | T-071 `check-docs.py` 참조 정의 처리 결함 수정 | **Integrated** — GitLab MR !9 merge `1a4a8fe`·GitHub fast-forward 확인. 등록은 MR !8(merge `f3c500e`). payload를 바꾸므로 release와 적용 저장소 업그레이드는 따로 등록합니다 |
