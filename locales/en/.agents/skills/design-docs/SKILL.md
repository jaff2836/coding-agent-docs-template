---
name: design-docs
description: Write and agree on design documents: the draft design of a new product, a long-term design that multiple changes share, or a change to an existing design. Use for changes involving structure, the technology stack, public contracts, schemas, migrations, or trade-offs between alternatives, and for feature changes whose requirements are ambiguous or whose intent must be preserved across sessions. Use minimal documentation for small changes, and do not repeat the full procedure when implementing an approved design. Apply when explicitly invoked. Not for visual design such as screens, color, or motion.
argument-hint: "[product or change to design]"
---

# Design Docs

<!-- template-skill-contract:design-docs:v1 -->

The following `[template-contract:v1]` assertions are normative. Localized prose must not contradict them.

<!-- template-skill-fixture:design-docs-minimal-artifact -->
> [template-contract:v1] MUST_USE_MINIMUM_REQUIRED_DESIGN_ARTIFACTS
<!-- template-skill-fixture:design-docs-requires-approval -->
> [template-contract:v1] MUST_NOT_IMPLEMENT_BEFORE_USER_AGREEMENT
<!-- template-skill-fixture:design-docs-reuses-accepted-spec -->
> [template-contract:v1] MUST_REUSE_ACCEPTED_SCOPE_WITHOUT_REAPPROVAL
<!-- template-skill-fixture:design-docs-draft-until-agreement -->
> [template-contract:v1] MUST_KEEP_UNAGREED_DESIGN_AS_DRAFT

Before starting, verify that this environment can access the target and perform the file, version-control, and verification operations required by the requested workflow. If a required capability is missing, stop the dependent work and report the limitation.

If `docs/template/DESIGN_DOCS_GUIDE.md` exists at the repository root, follow it through steps 1–4 below; otherwise follow the procedure in "Without DESIGN_DOCS_GUIDE.md". Judge whether it exists from the repository root. State which path you are taking in your first report.

1. Check the applicability criteria in `docs/template/DESIGN_DOCS_GUIDE.md` §1. If the change does not require the full procedure, review only the relevant parent design and necessary execution plan, then carry out the request. The § numbers in steps 1–4 refer to sections of this document.
2. If it does, select the minimum deliverable format in §2 and proceed with §3. Write a new product design in `docs/00-PROJECT.md`, with the document as `Draft` and its decisions as `Proposed`. Use `docs/00-PROJECT.md` and its linked product and long-term designs for context, and `docs/REVIEW.md` §6 for invariants.
3. Do not implement before agreement. Proceed without renewed approval for a scope already approved in the existing conversation. Connect the intent, specification, and decision rationale to `docs/02-TODO.md` as described in §4.
4. When a change-specific PLAN exists, record detailed task and validation status only there. Do not rewrite INTENT or SPEC while implementing an approved stage, and do not require all three files for every change.

When that document exists, this file is an adapter. `docs/template/DESIGN_DOCS_GUIDE.md` is canonical for the procedure and document lifecycle, while `docs/template/DOCS_GUIDE.md` is canonical for ownership and branch operations.

When the canonical document is absent, read [the fallback procedure](references/fallback.md) before proceeding. If the required reference cannot be read, stop and report; do not guess the procedure.
