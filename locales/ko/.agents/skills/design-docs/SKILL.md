---
name: design-docs
description: 새 제품의 설계 초안, 여러 변경이 공유하는 장기 설계, 기존 설계를 바꾸는 변경 설계를 문서로 쓰고 사용자와 합의합니다. 구조·기술 스택·공개 계약·스키마·마이그레이션·대안 간 트레이드오프가 있는 변경, 또는 요구가 모호하거나 여러 세션에 걸쳐 의도를 보존할 기능 변경에 씁니다. 작은 변경에는 최소 문서를 쓰고, 승인된 설계의 구현에는 전체 절차를 반복하지 않습니다. 명시 호출 시에는 적용합니다. 화면·색·모션 같은 시각 디자인에는 쓰지 않습니다.
argument-hint: "[설계할 제품 또는 변경]"
---

# Design Docs

<!-- template-skill-contract:design-docs:v1 -->

아래 `[template-contract:v1]` assertion은 정본 행동 계약입니다. 현지화 prose는 이 계약을 거스르면 안 됩니다.

<!-- template-skill-fixture:design-docs-minimal-artifact -->
> [template-contract:v1] MUST_USE_MINIMUM_REQUIRED_DESIGN_ARTIFACTS
<!-- template-skill-fixture:design-docs-requires-approval -->
> [template-contract:v1] MUST_NOT_IMPLEMENT_BEFORE_USER_AGREEMENT
<!-- template-skill-fixture:design-docs-reuses-accepted-spec -->
> [template-contract:v1] MUST_REUSE_ACCEPTED_SCOPE_WITHOUT_REAPPROVAL
<!-- template-skill-fixture:design-docs-draft-until-agreement -->
> [template-contract:v1] MUST_KEEP_UNAGREED_DESIGN_AS_DRAFT

시작 전에 대상 접근과 요청한 절차에 필요한 파일·버전 관리·검증 작업을 이 환경에서 수행할 수 있는지 확인합니다. 필수 기능이 없으면 해당 작업을 중단하고 한계를 보고합니다.

저장소 루트에 `docs/template/DESIGN_DOCS_GUIDE.md`가 있으면 아래 1~4단계로 그 문서를 따르고, 없으면 「DESIGN_DOCS_GUIDE.md가 없을 때」의 절차를 따릅니다. 존재 여부는 저장소 루트를 기준으로 판단합니다. 어느 쪽으로 진행하는지 첫 보고에 밝힙니다.

1. `docs/template/DESIGN_DOCS_GUIDE.md` §1 적용 조건을 확인합니다. 전체 절차 대상이 아니면 관련 상위 설계와 필요한 실행 계획만 확인하고 요청을 수행합니다. 1~4단계의 §번호는 이 문서의 절을 가리킵니다.
2. 대상이면 §2의 최소 산출물 형식을 고르고 §3을 진행합니다. 새 제품 설계는 `docs/00-PROJECT.md`에 문서는 `Draft`, 결정은 `Proposed`로 씁니다. 맥락은 `docs/00-PROJECT.md`와 연결된 제품·장기 설계, 불변조건은 `docs/REVIEW.md` §6입니다.
3. 합의 전에는 구현하지 않습니다. 기존 대화에서 승인한 범위는 재승인 없이 진행합니다. §4에 따라 의도·명세·결정 근거와 `docs/02-TODO.md`를 연결합니다.
4. 변경별 PLAN이 있으면 상세 작업·검증 상태는 그곳에만 기록합니다. 승인된 단계 구현에 INTENT·SPEC을 재작성하거나 모든 변경에 세 파일을 강제하지 않습니다.

이 문서가 있을 때 이 파일은 어댑터입니다. 절차와 문서 수명은 `docs/template/DESIGN_DOCS_GUIDE.md`, 소유권·브랜치 운영은 `docs/template/DOCS_GUIDE.md`가 기준입니다.

정본 문서가 없을 때는 진행 전에 [대체 절차](references/fallback.md)를 읽습니다. 필수 reference를 읽을 수 없으면 절차를 짐작하지 말고 중단해 보고합니다.
