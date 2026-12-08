---
name: change-design
description: Design changes involving structure, the technology stack, public contracts, schemas, migrations, or trade-offs between alternatives, as well as feature changes whose requirements are ambiguous or whose intent must be preserved across sessions. Confirm Intent → define the Spec, alternatives, and design → create an execution plan → reach user agreement. Use minimal documentation for small changes, and do not repeat the full procedure when implementing an approved design. Apply when explicitly invoked.
argument-hint: "[change summary]"
---

# Change Design

<!-- template-skill-contract:change-design:v1 -->

The following `[template-contract:v1]` assertions are normative. Localized prose must not contradict them.

<!-- template-skill-fixture:change-design-minimal-artifact -->
> [template-contract:v1] MUST_USE_MINIMUM_REQUIRED_DESIGN_ARTIFACTS
<!-- template-skill-fixture:change-design-requires-approval -->
> [template-contract:v1] MUST_NOT_IMPLEMENT_BEFORE_USER_AGREEMENT
<!-- template-skill-fixture:change-design-reuses-accepted-spec -->
> [template-contract:v1] MUST_REUSE_ACCEPTED_SCOPE_WITHOUT_REAPPROVAL

If `docs/template/DESIGN.md` exists at the repository root, follow it through steps 1–4 below; otherwise follow the procedure in "Without DESIGN.md". Judge whether it exists from the repository root, not from the links in this file. State which path you are taking in your first report.

1. Check the applicability criteria in [docs/template/DESIGN.md](../../../docs/template/DESIGN.md) §1. If the change does not require the full procedure, review only the relevant parent design and necessary execution plan, then carry out the request. The § numbers in steps 1–4 refer to sections of this document.
2. If it does, select the minimum deliverable format in §2 and proceed with §3. Use [docs/00-PROJECT.md](../../../docs/00-PROJECT.md) and its linked product and long-term designs for context, and [docs/REVIEW.md](../../../docs/REVIEW.md) §6 for invariants.
3. Do not implement before agreement. Proceed without renewed approval for a scope already approved in the existing conversation. Connect the intent, specification, and decision rationale to [docs/02-TODO.md](../../../docs/02-TODO.md) as described in §4.
4. When a change-specific PLAN exists, record detailed task and validation status only there. Do not rewrite INTENT or SPEC while implementing an approved stage, and do not require all three files for every change.

When that document exists, this file is an adapter. `docs/template/DESIGN.md` is canonical for the procedure and document lifecycle, while [docs/template/DOCS_GUIDE.md](../../../docs/template/DOCS_GUIDE.md) is canonical for ownership and branch operations.

## Without DESIGN.md

This section condenses the procedure in `docs/template/DESIGN.md`. Follow this section without any other procedure document. If the repository has a project baseline (for example `docs/00-PROJECT.md`), a task list (for example `docs/02-TODO.md`), or a review policy (for example `docs/REVIEW.md`), use it for context and as the place to record; otherwise skip that part.

**When to apply.** Use it for these changes:

- Changes to structure, the technology stack, public contracts, or data schemas, or changes that need a migration
- Changes with two or more reasonable alternatives that need a trade-off decision
- New features or user-visible behavior changes whose requirements are ambiguous or whose intent must be preserved across sessions
- An explicit invocation of this skill by the user

Do not repeat the full procedure for a clear bug fix whose cause is not structural, a clear change within one module that does not alter an external contract, a clear change limited to documentation, tests, or comments, or the implementation of an already approved design. When implementing an approved design, link its requirements and completion criteria and write only the execution plan you need. If an approved requirement, contract, or completion criterion has to change during implementation, apply this procedure to that change and reach agreement with the user before implementing it; do not use the execution plan to change requirements or completion criteria. An explicit invocation applies the procedure even when one of these exceptions fits, but use the minimum deliverables in "Size of the deliverables" for a small request, and do not seek approval again for an already approved design, even one approved in an earlier session.

**Size of the deliverables.** Match the number of files to the size of the work.

| Change | Deliverables |
|---|---|
| A clear, small task | A work report, or its entry in the task list if there is one. No new design file |
| A typical design change | One change document with Intent and Spec sections. The execution plan goes in the task list or the same file |
| A change that spans sessions, components, or contracts | Separate Intent and Spec files, plus a Plan file when a detailed execution plan is needed |
| A design in which multiple changes share contracts and phase-specific completion criteria | One long-term design document. Phase implementation goes in the task list or a change-specific Plan file |

**Steps.**

1. **Intent:** Record the request source, the current pain, the expected result, the target users, scope and non-scope, constraints, and open questions. Keep an implementation approach the user specified as a constraint, and do not turn an implementation method that has not been chosen into a requirement. Without the original conversation, record only what existing material confirms and mark it `reconstructed from existing material` with the evidence.
2. **Spec — requirements:** Give each requirement an identifier, a verifiable condition, and at least one situation, input, and observable result. Cover failure and boundary conditions. Read the real callers and consumers of the code and contracts to surface conflicting requirements, and keep requirements and implementation methods in separate sections.
3. **Compare alternatives:** Check in this order: is it needed at all, does the codebase already have it, the standard library, a platform feature, an installed dependency. Compare at least two alternatives; if there is only one, include not changing anything. Record the scope of change, risks, compatibility, rollback, new dependencies, and reasons for rejection. A new production dependency needs the user's consent.
4. **Spec — design:** Record components, responsibilities and boundaries, data flow, public contracts, error handling, migration and deployment order, rollback, and how each requirement is verified. If the project has documents for its invariants or current structure, check the design against them.
5. **Plan:** Record the files and components to change, the order, prerequisites, and verification, split into pieces that one PR or one local review can confirm.
6. **User agreement:** Present the problem and scope, requirements, alternatives and the reason for the choice, the design, risks and rollback, the task and verification plan, and where the deliverables go. **Do not implement before agreement.** Do not ask again about scope approved in the existing conversation or in an approval record (`Accepted`); confirm only newly surfaced decisions that have not been agreed. For a stage of an approved design, confirming that approval and its completion criteria is enough.

**Location and format of the deliverables.** If the repository has a place for design documents, use it; otherwise propose `docs/changes/<change-ID>/` and settle it at agreement. Keep existing design documents as they are, and name the sections of them that this change extends or replaces; do not rewrite past records as a new Intent or manage the same design in two places. Choose a change ID that does not collide within the repository, such as `<UTC date>-<unique slug>`. A single-file change document has three sections: Metadata (change ID, approval status and evidence, parent design, decisions, and where the execution tasks live), Intent, and Spec. When split, the Intent, Spec, and Plan files share the same content between them. Keep a long-term design document separate from change documents. If the repository has a place for long-term designs, use it; otherwise propose `docs/designs/<name>.md` and settle it at agreement. Use the long-term design template if there is one; otherwise give it Metadata (approval status and evidence, kind, parent design, decisions) and the sections Purpose and Scope, Relationship to the Parent Design, Requirements and Design, Compatibility and Transition, Phase-Specific Completion Criteria, Risks and Open Decisions, and Verification Criteria. When you copy the template somewhere other than `docs/designs/`, rewrite its relative links for that location. Wherever you copy it, remove a link whose target does not exist. Implement each phase through a change document or task entry that references that phase's completion criteria. Do not delete change documents that are completed or cancelled. When a long-term design itself is cancelled or replaced by another design, change that document's approval status to `Rejected` or `Superseded`, and name the replacing document when there is one. Read the current contract from the document where the repository keeps it; if the repository keeps it in a separate document, a completed Spec is a record of a past agreement, not the current contract.

**Approval and records.** If you write the files before agreement, set their approval status to `Draft` and change it once agreed. A proposal you were asked only to record is not agreed either, so keep it `Draft`, and do not write unagreed content into the project's baseline documents or decision record as if it were the settled current structure. New content added to an `Accepted` document is not covered by the earlier approval, so mark it as unagreed; do not overwrite the original request or the approved content, and record why it changed and what needs agreement again. In Intent and Spec, record the approval status as one of `Draft`, `Accepted`, `Superseded`, or `Rejected`, with who approved it, the scope, and the evidence. If the project keeps a decision record or a task list, link the decisions and tasks there; otherwise keep them in the change document. When you write only a long-term design document and no change document, keep the decisions in that document's Metadata, and the work of each phase in the change document or execution plan written when that phase starts. Manage the detailed status of the execution plan in one place only. Writing a file or getting approval is not a delegation to commit, push, merge, or deploy. Do not infer user approval from the Git author or the existence of a commit.
