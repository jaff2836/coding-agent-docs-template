# Long-Term Design: {{DESIGN_TITLE}}

> This is a template for copying, not an actual design or approval record. Copy it to `docs/designs/<name>.md` when multiple changes share one contract and phase-specific completion criteria. Extensions (widening features or support in phases) and structural transitions (changing structure in phases while keeping behavior) use the same template. For a design that one change completes, use the change templates in `docs/template/changes/` instead. Link the copied document from the design document index in [00-PROJECT.md](../00-PROJECT.md). If a document already serves the same role, link that document instead of creating a new one.
>
> Design approval does not mean implementation, integration, release, or support verification is complete. Manage work status in [02-TODO.md](../02-TODO.md) and the designated change-specific PLAN.

## Metadata

- **Status:** Draft
- **Kind:** One of extension, structural transition, or both
- **Owner:** Describe as appropriate for the project
- **Last reviewed:** YYYY-MM-DD
- **Review cadence:** When scope, contracts, or completion criteria change
- **Parent:** Path, revision, and applicable sections of the parent design
- **Source:** The request, conversation, or proposal this design is based on. If it came from a refactoring proposal, where that proposal is kept
- **Approval:** Approved scope and verifiable evidence, or Not approved
- **Decisions:** Related decision IDs from PROJECT §8

## 1. Purpose and Scope

Describe why the design is needed, its expected outcomes, non-goals, and constraints. For an extension, describe the feature or support scope to widen; for a structural transition, describe the structural problem to solve and its evidence.

## 2. Relationship to the Parent Design

| Parent Decision/Section | Preserve / Extend / Replace | Change and Rationale | Applicability |
|---|---|---|---|
| Example | Preserve | Existing contract | Applicability condition |

Do not replace the entire parent document merely because this document has a higher number or was written later.

## 3. Requirements and Design

Describe requirements and verification scenarios, components and responsibilities, data flow, contracts, error handling, and alternatives. Distinguish the current implementation from the approved target. For a structural transition, also describe the behavior that must be kept and where each part of the current structure moves in the target structure.

## 4. Compatibility and Transition

Describe compatibility, migration and deployment order, rollback for each phase, parallel operation, and removal conditions. Describe temporary code and dual paths that remain during the transition together with their removal conditions.

## 5. Phase-Specific Completion Criteria

| Phase ID | Scope | Prerequisites | Completion Criteria and Verification | Canonical Execution Source |
|---|---|---|---|---|
| Example | Extension or transition unit | Prior phase | Observable result | TODO item or change-specific PLAN link |

Keep phase definitions and completion criteria here. Manage current progress and execution checkboxes only in the canonical execution source. Implementation of an approved phase may reference this section without creating a new INTENT or SPEC. For a structural transition, put first the phase that adds checks fixing the current behavior.

## 6. Risks and Open Decisions

Describe risks, owners, mitigations, observable signals, and reevaluation conditions. Distinguish items requiring measurement from design choices that have not yet been agreed.

## 7. Verification Criteria

For an extension, describe the targets, environments, revisions, and evidence required before declaring an implemented feature supported, and link actual support status and its evidence from PROJECT's current state. For a structural transition, describe the evidence that behavior was kept: the checks that must give the same results before and after the transition, and the conditions for running them. Do not reuse success in one environment as evidence for another environment or revision.
