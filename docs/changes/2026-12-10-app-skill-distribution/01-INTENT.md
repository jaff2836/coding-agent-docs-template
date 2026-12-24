# 앱용 스킬 배포: Intent

- **Status:** Accepted — 2026-12-11 사용자 동의, 2026-12-24 Claude front matter 유지로 변경 승인
- **Global task:** [T-099](../../02-TODO.md)
- **기준:** T-102 branch `claude/t102-skill-references` 위. 통합 대상은 GitLab `main`(MR !44).
- **상위 계약:** [PROJECT](../../00-PROJECT.md), [T-102 SPEC](../2026-12-09-portable-skill-references/02-SPEC.md), 기존 release·installer 계약.

## 문제와 목표

ChatGPT와 Claude 앱에 같은 여섯 스킬을 개별 등록할 수 있는 재현 가능한 배포물을 제공한다. EN·KO의 각 스킬은 본문과 모든 reference를 함께 갖고, 필요한 스킬만 설치하거나 제거할 수 있어야 한다. 현재 `tmp/`의 실험 ZIP은 최신 reference를 포함하지 않아 release source가 아니다.

앱에서 자동 호출 금지의 강제 여부가 확인되지 않았다. 그래서 등록물에도 CLI와 같은 `disable-model-invocation`을 남긴다. 앱이 이 필드를 따르지 않을 수 있고, 본문 지침은 차단을 보장하지 않는다. 외부 게시·merge 등은 별도 권한이 필요하며, 사용자가 원치 않는 스킬을 설치하지 않도록 이 위험을 배포 전에 알린다.

## 범위와 비목표

- ChatGPT와 Claude의 앱 등록물, release inventory·검증·안내 및 필요한 실제 등록 시험을 설계한다. 로컬 CLI 템플릿과 기존 installer 동작은 유지한다.
- 일괄 설치한 플러그인 내부의 스킬별 토글은 확인하지 못했으므로 보장하지 않는다. 각 스킬을 별도 등록하는 방식을 제안한다.
- Grok Build marketplace는 기존 T-099 조사 기록은 유지하되 이번 앱 배포 지원 범위에는 넣지 않는다. OMP 웹 배포는 범위 밖이다.
- 구현·업로드·공개 배포는 이 초안만으로 승인되지 않는다.
