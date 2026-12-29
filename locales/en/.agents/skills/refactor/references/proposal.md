### 8.2 Format

State directly under the title that the status is `Draft`.

```markdown
## 1. Summary
- Summary of the main conclusion (first paragraph): the recommendation, the expected scale (number of stages, number of affected modules), and the single largest risk
- Analysis baseline: path, baseline kind (integration target / named ref / current working tree), ref and commit hash, whether uncommitted changes are included, fetch result

## 2. Current Structure
- Module dependency diagram (Mermaid)
- Layers, representative data flow, external boundaries, state ownership
- Differences between the documents and the actual code
- Baseline state: commands run and results for lint, type check, tests, build, and documentation check, coverage, and reasons for anything not configured or not run
- Areas not reviewed

## 3. Structural Problems
For each problem: description / evidence (`file:line`, measurements and how they were confirmed) / cost it creates / evidence status (verified, inference, unverified)

## 4. Alternatives
| Alternative | Problems it solves | Cost and scale | Risk and rollback | Affected scope | Relation to existing decisions and design |
Below the table: pros and cons of each alternative, reasons for rejection, reason for the recommendation

## 5. Target Structure
- Target dependency diagram (Mermaid)
- Each module's responsibility and public interface
- Target data flow and the boundaries that change from the current structure
- Current → target mapping: what moves where
- Plan mapping: where the planned items and in-progress changes that affect structure land in the target structure
- Relation to existing decisions and external contracts: the decisions kept, extended, or replaced, the sections and phases of a long-term design document when there is one, and the compatibility conditions

## 6. Migration Plan
Start with stage 0, the safety net (adding characterization tests, tightening the existing quality gates). For each stage:
- Stage ID (`S0`, `S1`, …), goal and change scope (modules and files)
- Preconditions (including overlapping planned items and in-progress changes)
- How compatibility is kept and how to roll back
- Completion criteria: which tests and checks must pass
- Relative size (S/M/L)
- Temporary code that remains after this stage (adapters, dual paths) and when it is removed
- When a long-term design document overlaps in scope: which of its phases this stage connects to, and how

## 7. What Will Not Be Done
Changes considered and excluded (non-goals, rejected alternatives), and why

## 8. Bugs Found During the Analysis
ID, location (`file:line`), symptom and trigger, evidence, severity (P0–P3), evidence status (verified, inference, unverified)

## 9. Updates After Approval
Propose, without creating files, what must be updated together before implementation once this is approved.
- Existing documents and sections that need updating
- Checklist for external contracts, data migration, and backward compatibility
- Effect on the invariants
- Where the approved design goes and why: whether an overlapping long-term design document and the long-term design template exist, whether the migration stages split into separate changes, and the location chosen from that
- Where each chapter of this proposal moves
- In a repository with `docs/template/DESIGN_DOCS_GUIDE.md`: drafts of the `docs/00-PROJECT.md` sections and `docs/02-TODO.md` items that need updating. When the approved design goes into a change document, also a candidate change ID (`<UTC date>-<slug>`) and form (combined `01-CHANGE.md` or separate INTENT, SPEC, and PLAN)

## 10. Questions That Need a Decision
What the user must answer before work can proceed, such as whether a design is intended or whether to introduce a new dependency
```
