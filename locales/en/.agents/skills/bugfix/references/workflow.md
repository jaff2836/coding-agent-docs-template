## 3. Context Sources

### 3.1 Common Sources

<!-- template-skill-shared:context-sources -->

For each item, use the document when it exists and confirm from the code when it does not. When a document exists but is empty or still the unfilled form, write "not recorded" and substitute what you confirmed from the code. When the code cannot settle it either, write "unverified".

| Item | When the document exists | When it does not |
|---|---|---|
| Purpose, scale, structure | Project Overview in `AGENTS.md`, the Context section of `docs/00-PROJECT.md` | `README.md`, the directory layout, configuration files (`package.json`, `pyproject.toml`, `Cargo.toml`, `go.mod`, `CMakeLists.txt`, `Makefile`, CI configuration, and so on), entry points |
| Check commands | Commands in `AGENTS.md` | Lint, Typecheck, Test, and Build commands defined in configuration files and scripts |
| External contracts to keep | The Constraints section of `docs/00-PROJECT.md`, External Boundaries and Contracts and Core Design under its Current Architecture section, Compatibility Requirements under its Target Architecture section (unless that section has a line starting with `**Status:** Proposed`) | External boundaries confirmed in the code (database, external APIs, queues and schedulers, file and object storage, authentication and authorization) and public contracts (API signatures, CLI options and I/O, data models and serialization schemas, error-handling rules, trust boundaries, backward compatibility) |
| Invariants | The Project-specific Invariants section of `docs/REVIEW.md` | Core rules, confirmed in the code, whose violation causes data corruption, a security incident, or inconsistent state |
| Planned work | In Progress, Next, Blocked, and Backlog in `docs/02-TODO.md`, and, when present, the phases of long-term design documents whose Status is `Accepted` that their execution source (a TODO item or change-specific PLAN) does not mark as completed or cancelled | Roadmap documents, `TODO`, `FIXME`, and `HACK` comments in the code |

- Locate document sections by heading name. When the numbering has changed, use the section with the same name.
- Long-term design documents are the documents that the design document index section of `docs/00-PROJECT.md` links as long-term designs (extension or structural transition) and the documents under `docs/designs/`. When the older path `docs/10-EXTENSION.md` remains, read it as the same kind of document. Do not count a document whose Status is `Rejected` or `Superseded` as a long-term design document: its phases are not planned work, and read it only as history of a rejected or replaced direction. When there are none, proceed without them.
- Do not count Completed or Cancelled items in `docs/02-TODO.md`, the copyable forms under `docs/template/` (the change templates, the long-term design template, and the tool file templates), or placeholder examples such as `T-001` and `D-001` as plans or decisions.

### 3.2 Sources This Skill Adds

Handle them the same way as §3.1.

| Item | When the document exists | When it does not |
|---|---|---|
| Already-known exceptions | The Accepted Deferrals section of `docs/REVIEW.md`, `Accepted` decisions in the Decisions section of `docs/00-PROJECT.md` | None |

## 4. Analysis Baseline

<!-- template-skill-shared:analysis-baseline -->

### 4.1 Choosing the Baseline

1. When the arguments name a baseline, follow them. For "the current working tree", follow §4.3; for a specific branch, tag, or commit, put that ref in place of the integration target and follow §4.2.
2. Otherwise, when the Git repository has `docs/02-TODO.md`, use the **integration target**. The integration target is the ref named by `Integration target` in that document's Metadata; when the value is empty or still the unfilled form, it is the remote default branch (`refs/remotes/<remote>/HEAD`). When neither yields a ref, go to step 3.
3. Otherwise, use the **current working tree**.

Before starting the analysis, state the chosen baseline (path, ref, commit) and the output path in one line.

### 4.2 Integration-Target Baseline

1. When the integration target is a remote ref, fetch only that remote with `git fetch <remote>`. This fetch is the only external call that §2 allows. If the fetch fails, use the ref as it exists locally and record the failed fetch in the output.
2. Create the analysis worktree with `git worktree add --detach <path> <ref>`. If the repository uses Git LFS, set the environment variable `GIT_LFS_SKIP_SMUDGE=1` for this command so that it does not download LFS files. In that case also run `git lfs checkout` inside the new worktree, which restores only the LFS objects the repository already has and downloads nothing. If it cannot run or fails, record why and continue the analysis. Do not create a branch. The path is `<repository folder name>-<skill name>-<YYYYMMDD-HHMM>` under the parent of the current working tree's top-level folder; the skill name is the `name` value in the skill's `SKILL.md` front matter.
3. If that path already exists, do not delete it; stop and report. If `git worktree add` fails (for example, the LFS filter is configured but `git lfs` cannot run), stop and report instead of analyzing.
4. Do all later reading and run all later commands inside that worktree. Uncommitted changes in the original working tree are not under analysis.
5. A new worktree may lack untracked or unfetched files such as a virtual environment, `node_modules`, build output, or Git LFS files. LFS files remain pointer files instead of the content when their objects were never fetched, Git LFS is not set up on the machine, or `git lfs checkout` fails. Do not install or fetch them; record why something was not run or checked. Keep a check that failed for one of these reasons `Unverified` instead of reporting a defect. Even when a check passes, keep any part of it that needs the content of a file left as a pointer `Unverified`. Investigate a pointer file left for any other reason as usual.

### 4.3 Current-Working-Tree Baseline

- Analyze the files in the current directory as they are. In a Git repository, record the branch, the `HEAD` commit, and whether there are uncommitted changes, and state in the output that uncommitted changes were part of the analysis.
- Outside a Git repository, record the target directory path and the time of analysis as the baseline.

## 6. Severity and Evidence Status

### 6.1 Severity

<!-- template-skill-shared:severity -->

When `docs/REVIEW.md` has a Severity section, follow that document's P0–P3 definitions for a defect's severity. Use the definitions below in a repository without that section and for quality items that are not defects.

- **P0:** data loss, data corruption, a security hole, or an immediate crash on a common path
- **P1:** a defect that actually affects users under ordinary use — a wrong result, hang, resource leak, stuck state machine, or a feature that cannot work as configured
- **P2:** a defect with a narrow blast radius or an unlikely trigger, a meaningful robustness gap, or complexity or duplication that seriously harms maintainability
- **P3:** a minor defect, readability improvement, or small optimization worth knowing with low behavioral risk

Assign P0 or P1 only after tracing the code path end to end, from the trigger to the impact. A quality item is P2 or P3.

### 6.2 Evidence Status

<!-- template-skill-shared:evidence-status -->

Mark each judgment and finding as one of the following three.

- **Verified:** confirmed directly in the code, the configuration, or an execution result.
- **Inference:** reasonably derived from several pieces of evidence but not verified by execution.
- **Unverified:** could not be confirmed because a required file, environment, credential, or execution result is missing. Say what would settle it.

## 7. What Not to Report

- style and formatting problems that a formatter or linter detects deterministically
- speculation with no concrete trigger or code evidence
- personal architecture or naming preferences, and praise
- duplicates of one root cause; merge them and list the affected locations
- proposals for a large rewrite, a new abstraction layer, or a taste-level style change

## 8. Principles

- **Separate bugs from quality:** Report bug fixes (behavior changes) and quality improvements (behavior-preserving) separately; do not mix them.
- **Preserve behavior:** A quality improvement must not change externally observable behavior (inputs and outputs, public API, error behavior) or the external contracts and invariants from §3.1.
- **Small changes first:** Prefer small, low-risk improvements.
- **Fix the cause:** Aim the fix direction at the cause, not the symptom. Check every caller of the function to be changed and propose fixing once at the shared point. When new code is needed, consider in order *can it be omitted → does the codebase already have it → standard library → platform built-in → an installed dependency*.
- **Verification:** For non-obvious logic, propose as the verification method a test that fails when that logic breaks. Describe a bug fix's regression test concretely enough to confirm failure before the fix and success after it (red-green).

## 9. Report

### 9.1 Location and Language

<!-- template-skill-shared:output-file -->

- When the top-level folder of the baseline has `docs/`, write the file there; otherwise write it at the top level. Use the file name from §1. When an analysis worktree was created, write it inside that worktree.
- When a file with that name already exists, do not overwrite it; append `-<YYYYMMDD-HHMM>` to the name. If that name exists too, append `-2`, `-3`, and so on until the name is free.
- Write it in English. Keep code identifiers, file paths, configuration keys, commands, and code quotations verbatim.
- Put the questions that need a decision in the last section and add nothing after it.

## 10. Closing Report

<!-- template-skill-shared:closing-report -->

After writing the output, put only the following in the reply, briefly. Do not repeat the output's body.

1. The analysis baseline and the absolute path of the output. Also say that the output is an uncommitted file, so the user decides where to keep it.
2. The summary of the main conclusion from the output's first paragraph
3. Checks that could not run and areas not reviewed
4. When an analysis worktree was created, its path and the cleanup command the user runs after moving the output (`git worktree remove <path>`). Do not run that command yourself.
5. Questions that need a decision. Put them last and add nothing after them.
