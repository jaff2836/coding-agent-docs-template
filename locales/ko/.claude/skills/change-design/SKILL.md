---
name: change-design
description: 구조·기술 스택·공개 계약·스키마·마이그레이션·대안 간 트레이드오프가 있는 변경, 또는 요구가 모호하거나 여러 세션에 걸쳐 의도를 보존할 기능 변경의 설계를 진행합니다. Intent 확인 → Spec·대안·설계 → 실행 계획 → 사용자 합의. 작은 변경에는 최소 문서를 쓰고, 승인된 설계의 구현에는 전체 절차를 반복하지 않습니다. 명시 호출 시에는 적용합니다.
argument-hint: "[변경 요약]"
---

# Change Design

<!-- template-skill-contract:change-design:v1 -->

아래 `[template-contract:v1]` assertion은 정본 행동 계약입니다. 현지화 prose는 이 계약을 거스르면 안 됩니다.

<!-- template-skill-fixture:change-design-minimal-artifact -->
> [template-contract:v1] MUST_USE_MINIMUM_REQUIRED_DESIGN_ARTIFACTS
<!-- template-skill-fixture:change-design-requires-approval -->
> [template-contract:v1] MUST_NOT_IMPLEMENT_BEFORE_USER_AGREEMENT
<!-- template-skill-fixture:change-design-reuses-accepted-spec -->
> [template-contract:v1] MUST_REUSE_ACCEPTED_SCOPE_WITHOUT_REAPPROVAL

1. [docs/template/DESIGN.md](../../../docs/template/DESIGN.md) §1 적용 조건을 확인합니다. 전체 절차 대상이 아니면 관련 상위 설계와 필요한 실행 계획만 확인하고 요청을 수행합니다. 이 문서가 저장소에 없으면 이 절차를 적용하지 않고 그 사실을 알립니다. 아래 단계의 §번호는 이 문서의 절을 가리킵니다.
2. 대상이면 §2의 최소 산출물 형식을 고르고 §3을 진행합니다. 맥락은 [docs/00-PROJECT.md](../../../docs/00-PROJECT.md)와 연결된 제품·확장 설계, 불변조건은 [docs/REVIEW.md](../../../docs/REVIEW.md) §6입니다.
3. 합의 전에는 구현하지 않습니다. 기존 대화에서 승인한 범위는 재승인 없이 진행합니다. §4에 따라 의도·명세·결정 근거와 [docs/02-TODO.md](../../../docs/02-TODO.md)를 연결합니다.
4. 변경별 PLAN이 있으면 상세 작업·검증 상태는 그곳에만 기록합니다. 승인된 단계 구현에 INTENT·SPEC을 재작성하거나 모든 변경에 세 파일을 강제하지 않습니다.

이 파일은 어댑터입니다. 절차와 문서 수명은 `docs/template/DESIGN.md`, 소유권·브랜치 운영은 [docs/template/DOCS_GUIDE.md](../../../docs/template/DOCS_GUIDE.md)가 기준입니다.
