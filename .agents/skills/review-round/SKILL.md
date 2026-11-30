---
name: review-round
description: 리뷰 라운드를 실행합니다. 리뷰 대기 → 리뷰 확인 → 수정 → commit을 반복하고, 통과 시 on_pass 기본값(PR은 사용자 확인 후 merge, PR이 없으면 merge 안 함)에 따라 종료합니다. 일반적인 PR·diff 리뷰 요청에는 쓰지 않습니다. 사용자가 명시적으로 호출한 경우에만 실행합니다.
argument-hint: "[라운드 수]"
disable-model-invocation: true
---

# Review Round

<!-- template-skill-contract:review-round:v1 -->

아래 `[template-contract:v1]` assertion은 정본 행동 계약입니다. 현지화 prose는 이 계약을 거스르면 안 됩니다.

<!-- template-skill-fixture:review-round-explicit-only -->
> [template-contract:v1] MUST_REQUIRE_EXPLICIT_USER_INVOCATION
<!-- template-skill-fixture:review-round-exact-head-gate -->
> [template-contract:v1] MUST_GATE_ON_EXACT_HEAD_AND_BASE
<!-- template-skill-fixture:review-round-user-confirmed-merge -->
> [template-contract:v1] MUST_REQUIRE_USER_CONFIRMATION_BEFORE_MERGE

**사용자가 이 스킬을 명시적으로 호출한 경우에만 실행하세요.** 이 절차는 commit과 merge를 수행합니다. 일반적인 PR·diff 리뷰 요청에는 적용하지 않고 `docs/REVIEW.md`만 적용합니다.

1. [docs/REVIEW_ROUND.md](../../../docs/REVIEW_ROUND.md)를 읽고 그 절차를 그대로 적용합니다. 이 문서나 `docs/REVIEW.md`가 저장소에 없으면 시작하지 않고 그 사실을 보고합니다. 문서 없이 절차를 짐작해 commit이나 merge를 하지 않습니다. 아래 단계의 §번호는 이 문서의 절을 가리킵니다.
2. 판정 기준은 [docs/REVIEW.md](../../../docs/REVIEW.md)입니다.
3. 사용자가 별도 지정하지 않은 파라미터에만 `docs/REVIEW_ROUND.md` §2 표의 기본값을 사용합니다. 기본값은 그 표가 정본이며 이 파일에 옮겨 적지 않습니다. 외부 리뷰어를 사용하는데 리뷰어 표(§2.1)가 비어 있으면 시작하지 않고 등록을 요청합니다. `reviewers = self`는 등록 없이 시작하며 외부 리뷰를 요청하거나 기다리지 않습니다. PR이 없으면 `on_pass = merge 안 함`을 기본으로 합니다.
4. 사용자가 지정한 임계값을 포함해 확정한 파라미터를 사용자에게 되읽어 준 뒤 시작합니다. 진행 중 사용자가 명시적으로 바꾸면 §2에 따라 기록하고 재평가하며, 임의로 기본값을 강제하거나 완화하지 않습니다.
5. 통과하면 head를 동결하고 남은 항목은 세션 인계 목록에 기록합니다. 현재 PR에 기록용 commit·push를 추가하지 않으며, 저장소 문서 반영은 §9에 따라 다음 작업에서 수행합니다.

이 파일은 어댑터입니다. 절차와 정책은 위 두 문서가 canonical이며, 충돌하면 문서를 우선합니다.
