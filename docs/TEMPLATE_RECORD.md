# 템플릿 적용 기록

> 이 프로젝트가 적용한 템플릿 원본과 적용 내역을 기록하는 프로젝트 소유 문서입니다. 업그레이드 때는 기존 내용을 보존하고 템플릿 절만 병합합니다. 템플릿이 소유하는 문서와 양식은 `docs/template/`에 있고, 그 소유 규칙은 [DOCS_GUIDE.md](./template/DOCS_GUIDE.md)의 「템플릿 소유 폴더」를 따릅니다.

## Metadata

- **Status:** Active
- **Owner:** Chae Sangwon
- **Last reviewed:** 2026-12-09
- **Review cadence:** 템플릿을 처음 적용하거나 새 판으로 업그레이드할 때

## 적용 기준

`docs/template/`의 `Template version`은 그 폴더 내용의 판이므로 여기에 다시 적지 않습니다. 값을 확인하는 방법은 TEMPLATE_GUIDE §5의 「Git으로 복사 기준 기록하기」를 따릅니다.

이 저장소는 템플릿 원본이면서 ko locale을 자기 자신에 적용합니다(D-039). 처음 적용한 뒤에는 release를 기다리지 않고 같은 commit의 `locales/ko`를 따릅니다. payload를 고치는 MR이 root `docs/template/`도 함께 고치고, 무인자 `python3 scripts/check-docs.py`가 root `docs/template/`과 `locales/ko/docs/template/`이 byte 단위로 같은지 확인합니다. 아래 세 값은 처음 적용한 기준입니다.

- **Template source:** https://github.com/jaff2836/coding-agent-docs-template (이 저장소)
- **Template revision:** `9aca2c4e5b21425459758d4358b380308233f94c`
- **Template release:** `release` (`v6.0.0`)

## 템플릿 적용 기록

처음 적용할 때와 새 판으로 업그레이드할 때 채웁니다. 해당 없는 항목은 `없음`으로 둡니다.

- **이전 기준:** 없음. 처음 자기 적용입니다. 그 전에는 root를 템플릿 적용 결과로 보지 않고, skill 여섯 개와 `docs/template/`의 일부를 ko payload의 사본으로만 두었습니다(D-021, D-023, D-024).
- **적용 시작 revision:** `2b1857c572a15792e4df37d3cdb73b3e27fe6151`. 이 commit의 `locales/ko`를 export한 결과는 `v6.0.0` release의 ko artifact와 byte 단위로 같았습니다. 적용 계획은 `installer.py adopt --version latest --locale ko --skills none`으로 만들었습니다.
- **경로 적응:** root `docs/template/`에 있던 maintainer 보충 안내 두 개(`DOCS_GUIDE.md`, `TEMPLATE_GUIDE.md`)는 [MAINTAINER.md](./MAINTAINER.md)로 합쳐 옮기고, 그 자리에 artifact 판을 두었습니다.
- **보존·제외:** 설치기 `--skills none`입니다. root `.agents/skills/`와 `.claude/skills/`를 지웠고, skill은 각 도구에 등록한 것을 씁니다. 2026-12-09 사용자 요청으로 `.cursor/BUGBOT.md`와 `.omp/WATCHDOG.md`를 지웠고, 양식은 `docs/template/tools/`에만 있습니다. `README.md`(템플릿 저장소 소개), `LICENSE`(이 저장소의 라이선스이자 artifact `LICENSE`의 원본), `scripts/check-docs.py`(`template/common/scripts/check-docs.py`에 위임하는 maintainer wrapper), `tests/test_check_docs.py`(artifact 테스트를 다시 내보내고 wrapper 테스트를 더한 maintainer 테스트)는 프로젝트 판을 유지합니다. `AGENTS.md`, `docs/00-PROJECT.md`, `docs/02-TODO.md`, `docs/CI.md`, `docs/REVIEW.md`, `docs/REVIEW_ROUND.md`는 이 저장소의 내용을 채운 판입니다. 그 가운데 `docs/REVIEW.md`, `docs/REVIEW_ROUND.md`는 프로젝트 소유 절 밖에서 ko 원본과 같아야 합니다(D-019).
- **템플릿 소유 파일의 수정:** 없음.
- **미검증:** Codex·Cursor·OMP에 번들 skill이 등록됐는지는 확인하지 않았습니다. 2026-12-09 Claude Code에는 여섯 skill 모두 plugin으로 등록돼 있었습니다.
