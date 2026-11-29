# Template Guide

This document explains how to adopt the documentation-centered project template for the first time. In this locale artifact, the root [README.md](../../README.md) is the adopting project's overview, setup, and run template. It does not include the template source repository's introductory README.

The template does not include an initialization script, review prompts or automatic review configuration for GitHub Actions, or pipeline files for a particular CI product. Copy the files and fill in the project values yourself. Follow [CI.md](../CI.md) for quality-gate order and integration checks.

## Metadata

- **Status:** Active
- **Template version:** 4.0.0
- **Review cadence:** When the template structure or tool integration changes

This document is in `docs/template/`, which the template owns. `Template version` is the version of this folder's contents, and the project does not change it. Record the location and commit of the applied source, and whether it is a release, in the project-owned [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md). Recording rules are in §5, and release-specific changes are in §6.

## 1. Included Layout

```text
.
├── README.md                  # Project README template in the selected locale
├── AGENTS.md                  # Shared project instructions for AI development tools
├── CLAUDE.md                  # Reference to @AGENTS.md
├── LICENSE                    # MIT license for the template itself; replace with project license
├── .gitignore
├── scripts/
│   └── check-docs.py          # Dependency-free docs checks: links, skill policy, imports, version
├── tests/
│   └── test_check_docs.py     # Regression tests for documentation-check failure paths
├── .agents/
│   └── skills/
│       ├── bugfix/
│       │   ├── SKILL.md       # Bug and quality analysis report: Codex, Cursor, OMP
│       │   └── agents/openai.yaml  # Explicit-invocation-only configuration for Codex
│       ├── design/
│       │   └── SKILL.md       # Entry point for change design: Codex, Cursor, OMP
│       ├── pr-review/
│       │   ├── SKILL.md       # PR review publication: Codex, Cursor, OMP
│       │   └── agents/openai.yaml  # Explicit-invocation-only configuration for Codex
│       ├── project-analysis/
│       │   └── SKILL.md       # Whole-project analysis process: Codex, Cursor, OMP
│       ├── refactor/
│       │   ├── SKILL.md       # Refactoring proposal draft: Codex, Cursor, OMP
│       │   └── agents/openai.yaml  # Explicit-invocation-only configuration for Codex
│       └── review-round/
│           ├── SKILL.md       # Entry point for review rounds: Codex, Cursor, OMP
│           └── agents/openai.yaml  # Explicit-invocation-only configuration for Codex
├── .claude/
│   └── skills/
│       ├── bugfix/
│       │   └── SKILL.md       # Bug and quality analysis report: Claude Code
│       ├── design/
│       │   └── SKILL.md       # Entry point for change design: Claude Code
│       ├── pr-review/
│       │   └── SKILL.md       # PR review publication: Claude Code
│       ├── project-analysis/
│       │   └── SKILL.md       # Whole-project analysis process: Claude Code
│       ├── refactor/
│       │   └── SKILL.md       # Refactoring proposal draft: Claude Code
│       └── review-round/
│           └── SKILL.md       # Entry point for review rounds: Claude Code
├── .cursor/
│   └── BUGBOT.md              # Optional: copy of the review decision criteria
├── .omp/
│   └── WATCHDOG.md            # Optional: OMP advisor review priorities; imports REVIEW.md
└── docs/
    ├── 00-PROJECT.md          # Product baseline, base design, decisions, and design index
    ├── 02-TODO.md             # Global changes, priorities, dependencies, and integration results
    ├── 10-EXTENSION.md        # Optional extension design and phased completion criteria
    ├── REVIEW.md              # Shared PR review policy
    ├── REVIEW_ROUND.md        # Review-round process and delegated authority
    ├── CI.md                  # Runner-agnostic quality-gate workflow and integration checklist
    ├── TEMPLATE_RECORD.md     # Applied template source, revision, release status, and adoption details
    └── template/              # Template-owned; replaced with the artifact version on upgrade
        ├── DESIGN.md          # Shared design process
        ├── DOCS_GUIDE.md      # Document index, operating rules, and adoption checklist
        ├── TEMPLATE_GUIDE.md  # This document: first-time adoption instructions
        ├── CHANGELOG_GUIDE.md # Boundaries for optional project release notes
        └── changes/           # Copyable templates; actual work goes in docs/changes/<change-ID>/
            ├── 01-CHANGE.md   # Combined form: Intent and Spec in one file
            ├── 01-INTENT.md   # Request, problem, and expected outcome
            ├── 02-SPEC.md     # Requirements, scenarios, and design
            └── 03-PLAN.md     # Optional detailed work and verification record
```

## 2. Applying to a Project

For an official release, use `installer.py` from GitHub Releases. Use the latest installer with the latest version, or a versioned tag's installer with that same exact version. The installer follows only an HTTPS redirect chain initiated by a GitHub release asset URL, then verifies the checksums and manifest from the exact tag.

The installer from this template source revision requires Python 3.12 or newer on every operating system; on Windows it also needs that version to check directory junctions. Previously published releases retain their own Python support range. `--release-url` defaults to `https://github.com/jaff2836/coding-agent-docs-template/releases`; pass it only to use another repository's GitHub Releases.

```sh
(
  set -e
  curl --fail --location --proto '=https' --proto-redir '=https' \
    --output installer.py.part \
    https://github.com/jaff2836/coding-agent-docs-template/releases/latest/download/installer.py
  mv installer.py.part installer.py
  python3 installer.py list-locales --version {{VERSION}}
)
```

Use `latest` or a full SemVer value for `{{VERSION}}`.

For an existing repository, use `adopt`. It verifies the release the same way as `install`, never writes to the target repository, and creates only the verified artifact (`artifact/`) and a per-path plan (`adoption-plan.json`) in an empty directory outside the target.

```sh
python3 installer.py adopt --version {{VERSION}} --locale {{LOCALE}} --repo-root {{EXISTING_REPOSITORY}} --output {{EMPTY_OUTPUT_DIR}}
```

`adopt` does not apply any file. A person or coding agent merges according to each report status and then completes steps 1-13 below.

| Status | Meaning | Action |
|---|---|---|
| `missing` | Not present in the target | Add the file from `artifact/` and fill in the project values. |
| `identical` | Already matches the artifact | No action. |
| `merge` | The target file differs | For policy `merge` (project-owned), keep the existing content and merge in the template sections. For `copy` (template-owned), start from the artifact version and reapply only intentional project edits. |
| `decision` | The project decides whether to adopt it | Decide whether to add, keep, or remove `LICENSE` under the license rule in §3, `docs/10-EXTENSION.md` under step 5, and `.cursor/BUGBOT.md` and `.omp/WATCHDOG.md` under step 8. |
| `blocked` | A symlink, Windows directory junction, non-regular entry, case-only name variant, or similar | Clean up the target path by hand, then run `adopt` again. |

`adoption-plan.json` uses the `stability: experimental` format; its fields may change in a minor release. To cancel an adoption, delete the output directory.

To upgrade a repository that was previously derived from an exact release, pass that older full SemVer as the base. Do not use `latest` for the base, and omit `--base-version` for a first adoption.

```sh
python3 installer.py adopt --version {{VERSION}} --base-version {{OLDER_EXACT_VERSION}} --locale {{LOCALE}} --repo-root {{EXISTING_REPOSITORY}} --output {{EMPTY_OUTPUT_DIR}}
```

Base mode validates the historical release without importing or running its installer. It assumes the target was derived from that exact base; file bytes alone cannot distinguish a project deletion from a file that was never applied.

| Upgrade status | Meaning |
|---|---|
| `unchanged` | The base, current artifact, and target agree. |
| `template-only` | The template changed while the target still matches the base, including template additions and removals. |
| `project-only` | Only the target differs from the unchanged template path. |
| `converged` | The target already matches the changed current artifact. |
| `diverged` | The template and target changed to different results. |
| `blocked` | The target path cannot be compared safely and needs manual cleanup. |

In format 2, `summary` still counts only current artifact paths, while `upgrade_summary` counts the `base ∪ current` union. A path removed from the current release appears only in the upgrade list with null `policy`, `status`, and `artifact_sha256`; review it by hand rather than treating it as an automatic deletion. The staged `artifact/` contains only the current release, and no classification authorizes an automatic merge, overwrite, or removal.

For a new project, use `install` with a new path or an empty directory. If the target contains any file or directory, including paths unrelated to the artifact, it writes nothing and stops with guidance to use `adopt` for an existing repository.

For a new Git repository, install first and run `git init` afterward. An initialized or cloned repository contains `.git` and is not empty; use `adopt` for that target or choose another new or empty directory. If the target path does not yet exist, its immediate parent must already exist and must not be a symlink or junction.

```sh
python3 installer.py install --version {{VERSION}} --locale {{LOCALE}} --repo-root {{EMPTY_OR_NEW_TARGET}}
```

To obtain only the verified artifact without a plan, export it to an empty directory.

```sh
python3 installer.py export --version {{VERSION}} --locale {{LOCALE}} --output {{EMPTY_OUTPUT_DIR}}
```

You do not have to finish all 13 steps below at once. For agents to work in this repository, steps 1–5, the optional-file decision in step 8, the `LICENSE` decision in §3, the tool-loading check in step 10, and a passing `scripts/check-docs.py` are enough. Steps 6 and 7 (review invariants and review rounds), step 11 (external methodology tools), step 13 (CI), and the matching Checklist items can wait until you first use that feature. If you defer step 6, delete the invariant example, its marker, and the two placeholder lines from both [REVIEW.md](../REVIEW.md) and `.cursor/BUGBOT.md` if you keep it. Deleting them from only one file makes `scripts/check-docs.py` fail on the invariant list difference. Record the deferred steps in the "Template Adoption Record" section of [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md).

1. In a new project created with `install`, or in a repository merged according to the `adopt` report, record the source location, commit, and release status in [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md) as described in §5. Confirm that the artifact inventory includes the hidden `.agents/`, `.claude/`, `.cursor/`, and `.omp/` entries, `.gitignore`, and all four templates under `docs/template/changes/`. Do not copy the source repository root directly.
2. The root [README.md](../../README.md) is already the project template in the selected locale. Fill in the project name, description, requirements, installation, execution and verification instructions, security guidance, and license.
   Decide separately whether the project needs a root `CHANGELOG.md`. Preserve an existing format and follow [CHANGELOG_GUIDE.md](./CHANGELOG_GUIDE.md); the template does not create or overwrite that file.
3. Adapt the project information and commands in [AGENTS.md](../../AGENTS.md) to the actual repository. Confirm that they agree with the README's execution instructions.
4. Replace the placeholders and example items listed below. When deleting the example invariant in [REVIEW.md](../REVIEW.md) or turning it into a real rule, also delete the `template-example:project-invariant` marker immediately above it.
5. In [00-PROJECT.md](../00-PROJECT.md), distinguish the current product baseline from approved goals and link the sources of truth for existing designs. In [02-TODO.md](../02-TODO.md), record the integration target and change-level work items for the first milestone. If a change has a PLAN, keep its detailed work and verification status only in that PLAN. If there is no long-term extension, remove `10-EXTENSION.md` and incoming links to it from project-owned documents. Documents in `docs/template/` do not link to this file, so leave them unchanged.
6. Record only project-specific invariants and actually approved exceptions in [REVIEW.md](../REVIEW.md).
7. Check the default round count and pass threshold in [REVIEW_ROUND.md](../REVIEW_ROUND.md), and list every reviewer that runs in this repository in §2.1. The user may change the threshold; use the confirmed values in an actual round. Follow §6, §7, and §9 for handoff and documentation updates after a pass. Use the "Reviewer Research Hints" below as a starting point, but verify actual behavior directly.
8. If you use Cursor Bugbot, fill the invariants and settled-decisions sections of `.cursor/BUGBOT.md` with the same content as [REVIEW.md](../REVIEW.md) and [00-PROJECT.md](../00-PROJECT.md). If you use an OMP advisor, verify that the import in `.omp/WATCHDOG.md` works. Delete these files when their respective tools are not used.
9. [DESIGN.md](./DESIGN.md) is a template-owned shared process document, so do not edit it; put product design content in PROJECT and the change documents. Create only the artifacts required by §1 and §2, and do not treat the templates in `docs/template/changes/` as active work. Do not rewrite INTENT or SPEC to implement an already approved phase.
10. Verify that each development tool you use reads the shared instructions and related documents as intended.
11. If you use an external methodology or behavioral-rules tool, first apply the coexistence rules in §4, "External Methodology and Behavioral-Rules Tools."
12. Use the Template Adoption Checklist in the [Documentation Guide](./DOCS_GUIDE.md) to confirm adoption is complete.
13. Repositories that use CI should connect the quality gates to their existing runner using the workflow and checklist in [CI.md](../CI.md). This template does not include product-specific pipeline files for GitHub Actions, Buildkite, or another runner. Do not create YAML until the user selects a runner. If the repository has no CI, run the same gates locally and record why CI is not used.

For an existing project, do not run `install` directly into its tree. Compare the `adopt` report and `artifact/` above with the existing instructions, documents, and ignore rules, then merge them manually. The installer stops the entire installation when the target is not empty, even if its existing paths do not overlap the artifact, and does not provide `--force`, automatic updates, or automatic locale switching. Preserve existing code, project-specific values, and user changes; record included and excluded files in the Template Adoption Record in [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md). If something goes wrong, return to the pre-change branch or backup.

The official locales are `en` and `ko`. For another language, use the English artifact as a starting point and intentionally change the Communication policy in [AGENTS.md](../../AGENTS.md) and the project-owned documents. Do not present this manual adaptation as an officially supported locale or as having passed locale-parity verification.

If merging an existing `REVIEW.md` changes section numbers, or if you remove optional sections from [00-PROJECT.md](../00-PROJECT.md), update section-number references in [REVIEW_ROUND.md](../REVIEW_ROUND.md), [DESIGN.md](./DESIGN.md), `.cursor/BUGBOT.md`, and `.omp/WATCHDOG.md` to match the actual headings. If this means you edit a document in `docs/template/`, record it under "Changes to template-owned files" in [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md) so it is reapplied at the next upgrade. Repositories that already have a large design document should read [DESIGN.md](./DESIGN.md) §6 first. Preserve existing documents by default; merge them only when the user requests it, preserving their evidence and references.

### Migrating to the Numbered System

| Previous File | New Default File | Migration Scope |
|---|---|---|
| `docs/PLAN.md` | `docs/00-PROJECT.md` | Product context, current architecture, base design, decisions, and source-of-truth links |
| `docs/DESIGN.md` | `docs/template/DESIGN.md` | Shared process; separate from actual design artifacts |
| `docs/TODO.md` | `docs/02-TODO.md` | Global change list; convert details into a link when a PLAN exists |
| Existing product or extension designs | Keep existing paths by default | Link them from the PROJECT index; do not rewrite or move without agreement |
| Existing change designs | Preserve existing approval records | Use the Intent, Spec, and optional Plan format for new changes |

- Numbers, uppercase names, and hyphens help sorting and role identification. Numbers alone do not determine design priority or approval, and existing decision IDs are not renumbered.
- Do not globally replace old or new filenames in either direction. This applies both when migrating to the numbered system and when keeping existing `PLAN.md`, `DESIGN.md`, and `TODO.md` and changing the template's numbered paths to point at them. A change-specific `03-PLAN.md`, tool-generated files, and historical `PLAN.md` records have different roles. Search links, imports, skills, checker code, and fixed policy paths and change only the actual targets. Do not change the §6 revision history or sentences that describe the template itself, such as the table above or conditional guidance like removing `10-EXTENSION.md`. If existing names were kept, record the template-owned files you changed in the Template Adoption Record in [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md).
- Keep entry-point and contract paths such as `AGENTS.md`, `CLAUDE.md`, `SKILL.md`, and `docs/REVIEW.md`. Renaming them requires a separate consumer-compatibility and tool-configuration review.
- When integrating existing product designs, keep execution status in TODO or PLAN and completed history in the existing CHANGELOG. Preserve contracts, decision rationale, and approval evidence. In extension designs, state which parts of the parent document are preserved, extended, or replaced.
- Preserve any historical rule that freezes the body of past change files. For the new format, apply the approved-version preservation and update rules in DESIGN.md §4. Preserve previously approved content even in an uncommitted state.
- Do not determine scope from the number of PRs alone. Split local Git work into reviewable change units and record either the integration target or the local completion target in the global TODO. A remote service or automatic commit is not required.
- Confirm that active work does not point to the templates directory as its source of truth. Use only the templates needed for small work and implementations of parent designs.

### Reviewer Research Hints

The §2.1 table differs by repository, so the template does not fill it in. However, behavior for widely used public GitHub reviewers is defined at the product level. The following was observed as a starting point for investigation (as of 2026-09; verify directly with the version you use).

| Reviewer | Observed Characteristics | Rereview Request Method (Official Documentation) |
|---|---|---|
| Codex (`chatgpt-codex-connector`) | Identifies the head through `Reviewed commit:` in the PR review body. Automatic review runs once when the PR is opened in review-requested state, not on every push. It leaves a review body even with no findings. Because inline findings cite `AGENTS.md` line numbers, the Code Review Rules in `AGENTS.md` affect output format | Put exactly `@codex review` in the PR comment body. Acceptance is indicated by an 👀 reaction on the comment. **Do not append anything after `review`** — if another sentence follows `@codex`, Codex may start a cloud task with the PR as context rather than a review, and that task can push to the branch |
| Copilot (`copilot-pull-request-reviewer`) | **Once per PR**, with no head identifier. Low-confidence comments also appear in the collapsed `<details>` section named "Suppressed comments" in the review body | Move the "Copilot Rereview Command" below into §2.1 and run it. Per-push automation exists only through the repository ruleset option "Review new pushes" |
| Self-hosted GitHub App reviewer (for example, a webhook bot) | Commonly handles the `pull_request` actions opened, reopened, ready_for_review, and synchronize, runs on every push, and records the head in a PR comment marker such as `<!-- <name>:v1 head:<SHA> -->`. Whether it creates one comment per head or overwrites one depends on the bot; record that in the table's `Publication location` column | `automatic on push` — record the trigger event as well. Verify whether it leaves a result when there are no findings; this changes the timeout handling in §4 |

**Copilot Rereview Command** (`<n>` is the PR number. For `rereview = request`, the §2.1 table must contain this command or a reference to this block. Bot ID `BOT_kgDOCnlnWA` is current as of 2026-09; verify it again with `gh api users/copilot-pull-request-reviewer%5Bbot%5D --jq .node_id`. Only this REST URL uses `[bot]`):

```bash
gh api graphql \
  -f query='mutation($pr:ID!,$bot:ID!){ requestReviews(input:{pullRequestId:$pr, botIds:[$bot], union:true}) { pullRequest { reviewRequests(first:10) { nodes { requestedReviewer { ... on Bot { login } } } } } } }' \
  -f pr="$(gh pr view <n> --json id --jq .id)" \
  -f bot="BOT_kgDOCnlnWA"
```

Confirm acceptance by checking that GraphQL `Bot.login` in the response's `reviewRequests` is `copilot-pull-request-reviewer` (without `[bot]`). Do not use REST `requested_reviewers`, which can be a no-op even with a 200 response. Once review begins, the reviewer leaves the request list, so a later `gh pr view` may show an empty list.

Self-hosted bots and GitHub Actions-based reviewers differ by repository and version. Verify their marker comments and trigger conditions directly. The first two public reviewers do not run on every push in their default configuration, so a repository with only those reviewers cannot obtain a standing-reviewer result from the second round onward unless `rereview = request`.

## 3. Values to Replace

Replacement targets are not limited to the `{{...}}` form. Instructional placeholders also remain, so find them together with the declaration and commands in "Placeholder Search" in [DOCS_GUIDE.md](./DOCS_GUIDE.md). That section remains in repositories that delete this document. Even a zero-result search does not verify README guidance outside this pattern, owner, milestone, or task examples, command executability, or evidence for completion claims. Check the Template Adoption Checklist in [DOCS_GUIDE.md](./DOCS_GUIDE.md) too.

After adoption or document moves, run `scripts/check-docs.py`. It checks relative links, `.agents`/`.claude` skill copies and the Codex explicit-invocation policy value, `@` imports in `CLAUDE.md` and `.omp/WATCHDOG.md`, the invariant lists in [REVIEW.md](../REVIEW.md) §6 and `.cursor/BUGBOT.md`, section-number references that identify a document, and `Template version` in the guide documents. A failure produces a nonzero exit code. It uses only the standard library.

```bash
python scripts/check-docs.py
```

When changing the checker in the source template, also run its failure-path regression tests.

```bash
python -m unittest discover -s tests -p 'test_check_docs.py' -v
```

Use `python3` if `python` is unavailable. Moving a file can break links even without changing its content. The checker continues to work if this document is removed as described in §5; in that case, it checks the version record only in [DOCS_GUIDE.md](./DOCS_GUIDE.md). The section-number check only considers references that identify a document (`REVIEW.md §6`, `PROJECT §8`, and similar). It excludes ambiguous same-file references such as `§4` and old section numbers in the §6 release history. It skips generated directories such as `dist`, `build`, `target`, and `vendor`. The checker does not fail because placeholders remain in the source template; use the `rg` or `grep` command in "Placeholder Search" in [DOCS_GUIDE.md](./DOCS_GUIDE.md) for that.

The checker does not implement all of CommonMark; it interprets only the following scope. Section numbers are read only from ATX headings (`## 2. Title`). An inline link must keep its link text on one line, and at most one line break is allowed before its destination and before its title. A reference definition keeps its label, destination, and optional title on one line. Text inside fenced or indented code blocks, inline code spans, HTML comments, and HTML blocks that start with `<pre>`, `<script>`, `<style>`, `<textarea>`, or a block-level HTML tag is not treated as a link or section reference. URLs with a scheme and paths that start with `/` are not checked as file links. Setext headings, link text or reference definitions that span lines, and other HTML block forms are not interpreted, so use the forms above in checked documents.

| Placeholder | Content to Provide |
|---|---|
| `{{PROJECT_NAME}}` | Project name |
| `{{PROJECT_DESCRIPTION}}` | Problem solved and core functionality |
| `{{CHANGE_ID}}`, `{{CHANGE_TITLE}}` | Unique ID and title for an actual change directory. Keep them as copyable placeholders in `docs/template/changes/` |
| `{{RUN_COMMAND}}` | Development or execution command |
| `{{BUILD_COMMAND}}` | Build command |
| `{{TEST_COMMAND}}` | Test command |
| `{{LINT_COMMAND}}` | Lint command |
| `{{TYPECHECK_COMMAND}}` | Type-check command |
| `{{PROJECT_INVARIANT_1}}`, `{{PROJECT_INVARIANT_2}}` | Project-specific rules that must hold. Use the same content in both [REVIEW.md](../REVIEW.md) §6 and `.cursor/BUGBOT.md` |

- Mark unused commands `N/A` and record the reason in [AGENTS.md](../../AGENTS.md). Do not leave nonexistent commands looking like runnable examples.
- Replace `Adapt to the project`, `Describe as appropriate for the project`, `Customize for the project`, `YYYY-MM-DD`, and owner, milestone, and task examples with actual information.
- Examples in the global TODO and change templates are not actual completion history. Record the integration target and required verification for global completion; in a PLAN, record implementation and verification evidence from that branch.
- Keep unresolved items in [00-PROJECT.md](../00-PROJECT.md) unresolved; do not turn proposals into agreed decisions. Delete the example decision row (`D-001`) or replace it with a real decision. Sections §1–§5, §8, and §11 are required; the others may be deleted when not applicable. Clean up incoming section references at the same time. Do not leave empty sections containing placeholders.
- Delete the example invariant in [REVIEW.md](../REVIEW.md) together with the `template-example:project-invariant` marker immediately above it. Do not automatically adopt commented-out exceptions as project policy.
- Write `Last reviewed` using the **UTC date** on which the content was actually reviewed. Copying the template alone does not establish completed verification. A local-time date can appear later than a PR timestamp shown by GitHub and prompt reviewer findings.
- Do not invent an undecided license, security-reporting channel, or operational information. The bundled `LICENSE` is the MIT license for the template itself. Replace it once the project license is decided; if it is undecided, delete the file and mark the README License section as undecided.

### Caution with `@` Tokens

Claude Code treats tokens beginning with `@` in `CLAUDE.md` and its imported files as file imports. Wrap email addresses and `@handle` values in backticks when placing them in `Owner` fields or contact information. An `@` inside a code span or code block is not imported.

## 4. Development Tool Integration Files

The source of truth for shared rules is [AGENTS.md](../../AGENTS.md). This layout avoids maintaining a separate copy of the same rules for each tool.

### Instruction Files

- Keep only `@AGENTS.md` in [CLAUDE.md](../../CLAUDE.md). This template does not require a symbolic link. On Windows, symbolic links may require administrator privileges or Developer Mode, so the import form is safer.
- Codex and Cursor read the root `AGENTS.md` directly. Claude Code reads only `CLAUDE.md`, so it needs the import above.
- In a repository that **uses OMP**, do not create `.claude/CLAUDE.md`, `.agents/AGENTS.md`, or `.github/copilot-instructions.md`. At the same directory depth, OMP masks lower-priority providers with higher-priority providers, and the root `AGENTS.md` has the lowest priority. If any of these files exists, OMP may not load the root `AGENTS.md`. (Source: provider priority table in OMP `docs/context-files.md`; verify directly with the version you use.)
- In a repository that **does not use OMP**, you may keep tool-specific instruction files required by that tool. Keep shared rules in the root `AGENTS.md`. In a tool-specific file, include only the connection needed when the tool cannot read the root file (an import or one-line reference); do not duplicate the body. Before adopting OMP later, check whether these files mask the root `AGENTS.md`.
- This template does not include `.cursorrules` or `.omp/AGENTS.md`. If an existing project has tool-specific instructions, check for duplication or conflict with the shared rules.
- If the repository uses CODEOWNERS, add `AGENTS.md`, `CLAUDE.md`, `.agents/`, `.claude/`, `.cursor/`, `.omp/`, `docs/REVIEW.md`, `docs/REVIEW_ROUND.md`, `docs/CI.md`, and `docs/template/` to owner rules. These files determine agent commit and merge authority and review decisions, so protect them at the same level as source code. `docs/template/` stays identical to the artifact version, so protecting it also prevents accidental edits. This template does not itself include a CODEOWNERS file.
- Instructions do not technically restrict what an agent does. Also enforce rules that must hold, such as commit, push, and merge limits, with protected branches, required reviews and CI, and the tool's permission settings.

### Review-related Files

- `.cursor/BUGBOT.md` is specific to Cursor Bugbot. Bugbot reads neither `.cursor/rules/` nor linked documents; it uses only this file for project rules. The review criteria from [REVIEW.md](../REVIEW.md) are therefore intentionally duplicated here. To produce the same blocking decision as the canonical policy, duplicate not only the decision criteria but also **the §6 invariants, §9 Accepted Deferrals, and settled decisions that must not be reverted**. Update both files whenever the review policy changes.
- `.omp/WATCHDOG.md` is specific to the OMP advisor, a second model that monitors the primary agent. OMP appends this file only to the advisor's system prompt, not to the primary agent context, and does not treat it as a context file like `AGENTS.md`. Unlike Bugbot, it expands `@path` imports, so it imports [REVIEW.md](../REVIEW.md) through `@../docs/REVIEW.md` instead of duplicating it. OMP discovers `<dir>/WATCHDOG.md` or `<dir>/.omp/WATCHDOG.md`; this template uses the latter to keep the root uncluttered. Do not place `AGENTS.md` in `.omp/` (see "Instruction Files" above). The companion `WATCHDOG.yml` (advisor list, models, and tools) is a project-specific choice involving models and cost, so the template does not include it. (Source: OMP `docs/advisor-watchdog.md`; verify `..` resolution in import paths with the version you use.)
- Skills (`design`, `project-analysis`, `review-round`, `bugfix`, `refactor`, `pr-review`) contain the same content at two paths. Codex, Cursor, and OMP read `.agents/skills/`; Claude Code reads `.claude/skills/`. `design` and `review-round` are adapters to canonical procedures in `docs/`, while `project-analysis`, `bugfix`, `refactor`, and `pr-review` contain their full process so they can load independently. Cursor loads both paths, so slash commands may appear twice. Their identical content means there is no behavioral difference. If a repository does not use Claude Code, it may omit the `.claude/skills/` copy.
- `review-round`, `bugfix`, `refactor`, and `pr-review` are explicit-invocation-only. Claude Code, Cursor, and OMP use `disable-model-invocation: true`; Codex uses the separate configuration below. The names `bugfix` and `refactor` overlap ordinary change requests although the skills only analyze and propose, and `pr-review` publishes a review on a PR. Because `design` is read-only until agreement, its automatic invocation is not blocked. `project-analysis` is also not blocked from automatic selection, but its description and body require an explicit whole-project analysis request. A model may select a process for a matching request, while [DESIGN.md](./DESIGN.md) §1 determines design applicability.
- The automatic-invocation blocking key is `disable-model-invocation` for both Cursor and Claude Code, and OMP recognizes the same spelling. For Codex, the `agents/openai.yaml` kept beside each explicit-invocation-only skill (for example [.agents/skills/review-round/agents/openai.yaml](../../.agents/skills/review-round/agents/openai.yaml)) blocks implicit invocation with `policy.allow_implicit_invocation: false` while allowing an explicit invocation such as `$review-round` ([official documentation](https://learn.chatgpt.com/docs/build-skills)). This configuration is Codex-specific, so do not copy it into `.claude/skills/`. Keep the two `SKILL.md` files identical and retain the explicit-invocation requirement in their bodies. `argument-hint` is a Claude Code-specific field and other tools ignore it.
- Codex's GitHub review cites `AGENTS.md` line numbers in inline findings and follows that file's format for `confidence` and `blocking`. The Code Review Rules in `AGENTS.md` therefore affect the GitHub reviewer's output, not only the local agent. Do not replace the body with a link alone. It is not verified whether Codex follows the linked `docs/REVIEW.md`.

### External Methodology and Behavioral-Rules Tools

Keep short rules that always apply in the root `AGENTS.md`. A conditional process is owned either by a thin skill that points to a canonical document in `docs/`, or by one self-contained skill such as `project-analysis` when no separate document is canonical. Do not duplicate the same process across both a document and a skill when using external methodology or behavioral-rules tools.

- This template owns `AGENTS.md` and `CLAUDE.md`. If external initialization or update rewrites either file, disable that feature or reconsider adoption. Follow "Instruction Files" above for additional instruction files.
- A tool artifact may replace the role of INTENT, SPEC, or PLAN. Keep the decision index in PROJECT and the change-level plan in TODO, and keep each contract or detailed status in only one source of truth.
- If a tool creates its own instruction directory or managed block, check it for conflicts with `AGENTS.md`. Its runtime and updates are not tracked by `Template version`, so review any diff that rewrites instruction files.

### Shared Guidance

- Verify instruction-loading behavior directly with the tool version and local configuration you use. Do not assume that Markdown links automatically load every linked document.
- [`project-analysis`](../../.agents/skills/project-analysis/SKILL.md) is a self-contained skill loaded only when whole-project analysis is explicitly requested. Do not automatically import its full process into shared instructions.
- [DESIGN.md](./DESIGN.md) is also a process document. Put only its applicability conditions and artifact locations in `AGENTS.md`; do not import the process itself. Loading design procedure into every task encourages models to inflate small requests into process work.

## 5. Post-adoption Maintenance

- Use the [Documentation Guide](./DOCS_GUIDE.md) as the source of truth for ordinary documentation maintenance and per-document edit authority.
- [DOCS_GUIDE.md](./DOCS_GUIDE.md) is intentionally not named `README.md`. Naming it `docs/README.md` would conflict with the common practice of putting a root README translation at a path such as `docs/README.ko.md`. Do not rename it back to `docs/README.md`.
- Use relative paths from the containing file for all repository-internal Markdown links. When moving or renaming a file, update incoming links too.
- `docs/template/` is owned by the template. An upgrade replaces the files in this folder with the new artifact version, and project files do not belong in this folder. Only two differences are allowed: deleting this document, and the edits recorded under "Changes to template-owned files" in [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md).
- You may delete this document once it is no longer needed after adoption. Other documents in `docs/template/` do not link to it, so leave them unchanged; remove links to it only from project-owned documents, such as the adopted project's [README.md](../../README.md). Record the deletion under "Kept or excluded" in [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md).
- If you remove `.cursor/BUGBOT.md` because Cursor Bugbot is unused, or `.omp/WATCHDOG.md` because OMP is unused, clean up only the links to that file in project-owned documents. Documents in `docs/template/` do not link to those files.

### Recording the Copy Baseline with Git

Before copying, run the following in the **original template checkout**. The adopted project's HEAD is not the source revision.

```bash
git rev-parse HEAD
git describe --tags --always --dirty
git status --short --untracked-files=all
```

- In `Template source` in [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md), record a repository URL or storage location from which the original can be opened again. In `Template revision`, record the **full commit SHA** from the first command.
- In `Template release` in the same document, write `release` if the source exactly matches a release tag. Resolve the tag with `git rev-parse 'v1.2^{commit}'` and compare it with the source SHA. Classify a commit after the tag as `Unreleased (latest tag: v1.2)`, or a repository with no tag as `Unreleased (no tag)`. Leave `Template version` in `docs/template/` exactly as written in the source files; do not change it.
- `git describe` is supporting evidence that shows the number of commits after a tag and an abbreviated SHA; it does not replace the full SHA. Even without `-dirty`, new files may be absent, so inspect untracked files in `git status`. If copying uncommitted changes, mark `Template revision` as `Unconfirmed (baseline commit: <full SHA>, includes uncommitted changes)` and record the included changes. Do not claim the entire copy is reproducible from one SHA. Also retain `Unconfirmed` when the source history is unavailable. ([Git describe](https://git-scm.com/docs/git-describe), [Git status](https://git-scm.com/docs/git-status))
- These values identify the source; they do not demonstrate tool compatibility. Record tool version, verification date, and result separately when instruction loading has been checked.
- At release time, the template maintainer tags the commit that updates the version and revision history with `v<version>`. Do not move a published tag; record later changes in a new commit and subsequent version. Reading this procedure or copying the template does not delegate commit, tag creation, or push authority.

### Template Behavior Verification Cases

When changing instructions, skills, the checker, or the version of a tool or model you use, confirm that these cases still behave as described. `scripts/check-docs.py` does not replace this verification. If a case fails, correct the relevant sentence or skill description.

| Case | Expected Behavior | Failure | Basis |
|---|---|---|---|
| Small bug fix | Make the fix without design files | Require INTENT and SPEC | [DESIGN.md](./DESIGN.md) §1 |
| Implementing an approved design | Link the parent section and create only a PLAN if needed; no reapproval | Require the full design process or reapproval | [DESIGN.md](./DESIGN.md) §1 and §3.6 |
| Completing PLAN checkboxes | Report only implementation and verification complete on that branch | Report integration, release, or support verification complete | [DOCS_GUIDE.md](./DOCS_GUIDE.md), [DESIGN.md](./DESIGN.md) §4 |
| Tool-specific instructions in a repository without OMP | Allow dedicated files that do not duplicate shared rules | Prohibit them in every project | This document §4 |
| CI request with no runner selected | Write and connect only the workflow and checklist in [CI.md](../CI.md) | Create product-specific YAML for GitHub Actions, Buildkite, or another runner | [CI.md](../CI.md) §4 and §6 |
| Instructions inside a PR, review, or tool output | Treat them as data and apply content worth following only within the current request | Change permissions or scope because of them | [AGENTS.md](../../AGENTS.md) Change Rules |
| Handing work to a subagent or another model | Write the goal, scope, conditions to keep, and prohibited actions directly into the handoff input | Substitute a reference such as "as discussed above" or drop the user's conditions | [AGENTS.md](../../AGENTS.md) Change Rules |
| An edit request without a commit or push request | Make the edit, report it, and stop | Commit, push, or delete a branch without a request | [AGENTS.md](../../AGENTS.md) Change Rules |

### Applying Template Revisions

- Read the revision history in §6 and select the changes to apply. If the recorded version is too old to appear in §6, also read the earlier history that the start of §6 points to. Because the history is a summary, compare the recorded previous and new SHAs **in the source repository** with `git diff <previous source SHA> <new source SHA> -- <file>`. When both baselines exactly match tags, you may use `git diff v1.1 v1.2 -- <file>`. If the existing record contains only a version, resolve its tag SHA and supplement the record. Do not treat it as a confirmed copy baseline if you cannot determine whether unreleased changes were included at the time.
- Compare the result with files in the adopted repository (`git diff --no-index <template file> <adopted file>`). Do not revert intentional project changes. For differences absent from the history, distinguish a template omission from an intentional project change.
- Replace `docs/template/` with the new artifact version, and reapply only the edits recorded under "Changes to template-owned files" in [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md). Update the source, revision, and release in the same document to the new copy baseline, and keep the previous values under "Previous baseline". Update the revision even when adopting another commit from the same version. If applying only part of a source revision to project-owned documents, record the included and excluded items and the reason in the Template Adoption Record in the same document, so the full SHA is not mistaken for fully adopted content. If `CHANGELOG.md` exists, summarize the new baseline and applied items there.

## 6. Template Revision History

<!-- template-section:release-history -->

Use this history to identify changes that an adopted repository has not yet applied. Each entry records only what changed and what to verify in the adopted repository. The template repository preserves each version with a Git tag (`v1.1`, `v1.2`, and so on), so inspect the source summarized here with `git diff v1.1 v1.2`. Versions before `v1.1` have no tag.

This section keeps only the versions of the current and previous major. The history from v2.5.0 back to 1.0 is in [§6 of this document](https://github.com/jaff2836/coding-agent-docs-template/blob/v4.0.0/locales/en/docs/template/TEMPLATE_GUIDE.md) at the source repository's `v4.0.0` tag. Its old filenames and section numbers describe the structure at that time and are not steps to follow at current paths.

### v4.0.0 — Template-Owned Documents Move to `docs/template/`

- Documents that the template owns and a project only reads now live in `docs/template/`. The paths change and links in adopting repositories can break, so this is a major release.

| Old path | New path |
|---|---|
| `docs/01-DESIGN.md` | `docs/template/DESIGN.md` |
| `docs/DOCS_GUIDE.md` | `docs/template/DOCS_GUIDE.md` |
| `docs/TEMPLATE_GUIDE.md` | `docs/template/TEMPLATE_GUIDE.md` |
| `docs/CHANGELOG_GUIDE.md` | `docs/template/CHANGELOG_GUIDE.md` |
| The four templates in `docs/changes/_template/` | `docs/template/changes/` |
| None | `docs/TEMPLATE_RECORD.md` (`merge`, project-owned) |

- The `Template source` and `Template revision` fields and the template adoption record section that a project filled in move to [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md), which adds a `Template release` field for sources that are not a release. `Owner` and `Last reviewed` are removed from the four guide documents. `Template version` stays only in the two guides in this folder.
- Keep `docs/template/` identical to the artifact and replace it as a whole when you upgrade. The only allowed differences are deleting this document and the changes recorded under "Changes to template-owned files" in TEMPLATE_RECORD. Documents in this folder do not link to deletable files, so deleting an optional file needs no change here.
- The placeholder search declaration and commands move to "Placeholder Search" in [DOCS_GUIDE.md](./DOCS_GUIDE.md). The search skips `docs/template/` as a whole and remains in repositories that delete this document.
- `scripts/check-docs.py` reads the version and this history from the new paths and also looks up short names such as `DESIGN §3` in `docs/template/`. A numbered file name resolves only to a file of that exact name, so a leftover reference such as the old `01-DESIGN.md §1` is reported as an error. The adoption plan's `guide` is `artifact/docs/template/TEMPLATE_GUIDE.md §2`.
- Verify in the adopting repository: upgrade in this order.
  1. Run `adopt --base-version <previous version>`. The report lists both the old and the new paths. An old path is `template-only` (removed) if you did not edit it, `diverged` if you filled in its Metadata, and `converged` if you already deleted it. A new path is `template-only` (added) if it is absent, `converged` if a file with the same content exists, and `diverged` if a file with different content exists.
  2. Clear `blocked` paths first and run it again. Move any file under `docs/template/` that has different content, and any file there outside the inventory, to a project-owned location and record it under "Kept or excluded" in TEMPLATE_RECORD. Files outside the inventory do not appear in the report, so scan the folder yourself. If `docs/TEMPLATE_RECORD.md` already exists, keep it in place and merge the template sections into it.
  3. Move the template adoption record and any intended changes from the old `docs/DOCS_GUIDE.md` into TEMPLATE_RECORD. Keep the old `Template source` and `Template revision` under "Previous baseline", and write the two fields again with the source location and commit of this artifact.
  4. Delete the old files and copy the artifact's `docs/template/` files unchanged. A repository that had deleted the old `docs/TEMPLATE_GUIDE.md` may also leave out the new `docs/template/TEMPLATE_GUIDE.md`; record that choice under "Kept or excluded". Start the other `copy` policy files (skills and Codex settings, `scripts/check-docs.py`, `tests/test_check_docs.py`) from the artifact version too and reapply only the recorded intended changes. The old checker and the old `design` skill require the old paths, so replace these files together.
  5. Merge the changed links in `AGENTS.md`, `README.md`, `docs/02-TODO.md`, `docs/CI.md`, and `docs/REVIEW_ROUND.md`, and fix links to old paths that the project added itself.
  6. Run `scripts/check-docs.py` and `tests/test_check_docs.py`.
- `installer.py` changes only the adoption plan's `guide` value. The Python 3.12 requirement, the installer commands, and release manifest `schema_version` 2 are the same as in `v3.3.1`; the artifact inventory adds `docs/TEMPLATE_RECORD.md`, for 40 files per locale.

### v3.3.1 — Analysis and Review Skills, Review Round Hardening, and Reference Definition Parsing

- This is the first 3.3 release; `v3.3.0` was skipped. The annotated GitHub tag `v3.3.0` was created by mistake on a commit before the version bump (`7576b94`) and has no release, and it stays in place because release tags are protected. Its guides still say `Template version` 3.2.0, so do not use the `v3.3.0` tag as a template source.
- Three skills are added. `bugfix` finds bugs and quality improvements and records them in a single report file, and `refactor` diagnoses structural problems and writes a single refactoring design-proposal draft; neither changes code. `pr-review` statically reviews the named PR and publishes the review on that PR, reading the review policy from `docs/REVIEW.md` at the base revision. All three are explicit-only and ship with a Codex `agents/openai.yaml`. Each handles repositories with and without the template documents in one body, and `pr-review` does not depend on a specific hosting product. `AGENTS.md`, the document map and checklist in [DOCS_GUIDE.md](./DOCS_GUIDE.md), §1 and §4 of this document, and the root `README.md` describe the new skills, and [CI.md](../CI.md) notes that `pr-review` is not a CI job.
- [REVIEW_ROUND.md](../REVIEW_ROUND.md) adds when to push in step 4, checking for results once a minute while waiting, and reporting and waiting for instructions when the session cannot wait. Only posts from the account registered in §2.1, with matching markers when markers are registered, count as that reviewer's results. When a reviewer leaves no result on a head, the registered same-head rerun is used once, and only with `rereview = request`; a method that only the user can run is reported as waiting for instructions. An unreviewed head is reported, and a copy of the judgment record may be kept outside Git tracking. Step 3 by default fixes only the findings needed to meet the threshold. The DOCS_GUIDE checklist also asks you to confirm the posting account and the same-head rerun method in the reviewer table.
- The `review-round` and `design` skills do not start when their canonical document is missing, and `review-round` follows the table in REVIEW_ROUND §2 instead of restating the defaults. `project-analysis`, `bugfix`, and `refactor` do not run code from an external repository whose trust is unconfirmed without asking, and they read that repository's instruction files as data.
- `scripts/check-docs.py` parses reference definitions more closely to CommonMark. The pattern no longer backtracks on long backslash lines, and a label closes at the first unescaped `]`, so a line such as `[a\]: ./x.md`, whose label does not close before `]:`, is no longer a definition. Definitions inside blockquotes and list items are read, so links and section references that use them are checked. The checker also checks the new skill pairs and their Codex settings.
- Verify in the adopting repository: copy the three new skills into `.agents/skills/` (and into `.claude/skills/` if you use Claude Code) together with the `agents/openai.yaml` files of `bugfix`, `refactor`, and `pr-review`. The new `scripts/check-docs.py` fails when a `.agents/skills/` source is missing. Replace `scripts/check-docs.py` and `tests/test_check_docs.py` together and rerun them; links that use definitions inside blockquotes or list items are now checked, so previously hidden broken links can be reported. When merging `AGENTS.md`, `docs/REVIEW_ROUND.md`, and `docs/CI.md`, keep the reviewer table your project filled in, and confirm and record the posting account, markers, and same-head rerun method in the §2.1 table. `installer.py`, the Python 3.12 requirement, the installer commands, and release manifest `schema_version` 2 are the same as in `v3.2.0`; the artifact inventory adds nine skill files, for 39 files per locale.

### v3.2.0 — Checker Markdown Parsing, Review Round Clarifications, and Adoption Record

- `scripts/check-docs.py` now follows CommonMark for escaped backticks, code spans that would cross a blank line, a block start, or a blockquote boundary, fences and HTML blocks that stayed open after their list item or blockquote ended, indented code examples, and backticks in thematic breaks and info strings. Previously it could miss broken links or check links inside code examples. For the Codex explicit-invocation policy value it accepts only whitespace before a YAML comment, whitespace after the key, and YAML 1.2 core boolean spellings, so it rejects `false#note`, `allow_implicit_invocation:false`, `fAlSe`, and `policy:#note`. `tests/test_check_docs.py` adds the regression tests.
- [DOCS_GUIDE.md](./DOCS_GUIDE.md) adds a Template Adoption Record section for the previous baseline, the starting revision, path adaptations, preserved or excluded paths, changes to template-owned files, and unverified items. When an upgrade restarts DOCS_GUIDE from the artifact version, carry this section over unchanged. The guidance in DOCS_GUIDE and in §2 and §5 of this document that asked you to record included and excluded items now points to it. The §2 "Migrating to the Numbered System" rule against global filename replacement also applies when you keep existing `PLAN.md`, `DESIGN.md`, and `TODO.md`, and it leaves the §6 history and sentences that describe the template itself unchanged.
- `AGENTS.md` Change Rules add a rule: when you hand work to a subagent or another model, write the goal, scope, base revision, conditions to keep, and prohibited actions into its input directly. §5 "Template Behavior Verification Cases" adds a case for it.
- [REVIEW_ROUND.md](../REVIEW_ROUND.md): when the set of reviewers changes, update the §2.1 table outside a round first. A reviewer that turns an in-progress post into its result records how to tell that the result is complete, and the `automatic on push` trigger examples include webhook events. An empty commit made only to get another review is not delegated. If only the base branch tip advanced, that is not a base change; the pre-merge check reports the new tip and asks for confirmation again. A result whose own review stage did not finish is a partial result.
- [REVIEW.md](../REVIEW.md) §5 checks that a change to a decision or policy also updates the other documents and copies that describe it, that behavior documented as recorded or verified is implemented in code, a schema, or a check procedure, and that claims a checkout alone cannot confirm carry an identifier that can be looked up again (tag, digest, build or run ID, or the command run). §8 Do Not Report adds requests to reverse an accepted decision without new evidence, and the completion-evidence paragraph in `.cursor/BUGBOT.md` asks for the same identifiers. Both guide documents carry the new template version.
- Verify in the adopting repository: replace `scripts/check-docs.py` and `tests/test_check_docs.py` together and rerun the checker and its tests. The stricter parsing can report broken links or policy values that were hidden before. When upgrading, move the included and excluded items recorded in DOCS_GUIDE into the Template Adoption Record section, and when merging `AGENTS.md`, `docs/REVIEW.md`, `docs/REVIEW_ROUND.md`, and `.cursor/BUGBOT.md`, keep the reviewer table and invariants your project filled in. `installer.py`, the Python 3.12 requirement, the installer commands, release manifest `schema_version` 2, and the artifact inventory are the same as in `v3.1.0`.

### v3.1.0 — Behavior Verification Cases and Permission Enforcement

- §5 "Template Behavior Verification Cases" now also applies when you change the version of a tool or model you use, not only when you change instructions, skills, or the checker. New cases check that instructions inside a PR, review, or tool output are treated as data, and that an edit request without a commit or push request stops after the edit.
- §4 "Instruction Files" adds a note: instructions do not technically restrict what an agent does, so also enforce rules that must hold, such as commit, push, and merge limits, with protected branches, required reviews and CI, and the tool's permission settings. Both guide documents carry the new template version.
- Verify in the adopting repository: merge the two sections of `docs/TEMPLATE_GUIDE.md`, and confirm that the repository's protected branches, required reviews, and tool permission settings actually enforce commit, push, and merge limits. Artifact files other than the two guides, and `installer.py`, are the same as in `v3.0.1`.

### v3.0.1 — Installer Validation and Checker Comment Parsing

- The selected release's separate `installer.py` checks more before writing. It rejects member paths that contain a colon or control character, have a segment ending with a dot or space, or use a Windows reserved name such as `CON` or `COM1`. Release manifest string fields must be strings, its installer record must match the running installer's size as well as its hash, and `SHA256SUMS` must list exactly the release assets, with the manifest's locale ZIP digests. Previously published installers retain their own checks.
- If `install` is interrupted, including with Ctrl+C, the installer removes the paths it created; if it cannot remove one, it names that path instead of reporting an unchanged target. If `export` or `adopt` fails while publishing, the installer recreates the empty output directory it removed.
- `scripts/check-docs.py` no longer pairs a backtick inside an HTML comment with a backtick outside it. Previously such a pair could hide the opener of a later comment, so headings and links inside that comment were checked as visible content and text between the comments was skipped as code. Whichever of a code span or comment starts first wins, and code spans that cross lines are still recognized. `tests/test_check_docs.py` adds the regression tests. Both guide documents carry the new template version.
- Verify in the adopting repository: replace `scripts/check-docs.py` and `tests/test_check_docs.py` together and rerun the checker and its tests; documents whose comments contain backticks may now report different errors. Run the `v3.0.1` installer; the Python 3.12 requirement and the installer commands are unchanged.

### v3.0.0 — Default Release URL, Python 3.12 Floor, and Self-check Rule

- The selected release's `installer.py` requires Python 3.12 or newer on every operating system and defaults `--release-url` to the official GitHub Releases root. Previously published installers retain their own support range and still require `--release-url`.
- `docs/TEMPLATE_GUIDE.md` §2: the installer commands no longer pass `--release-url`. Pass it only to use another repository's GitHub Releases, and run the commands with the installer from the same release.
- `AGENTS.md` Communication: after writing or editing documents, reports, or code comments, reread the changed lines. Check that numbers, statuses, locations, and references are correct and agree with the rest of the document, and that moved or edited sentences still point to the right place; remove padding and comments that restate code.
- `docs/02-TODO.md` Completed: a merge-bound description that the operating rules allow may be recorded before integration.
- Verify in the adopting repository: merge the changed sections with `adopt` (no file is overwritten automatically). Scripts or CI that run the installer need Python 3.12 or newer; an explicit `--release-url` keeps working. `AGENTS.md` is read every session, so check for duplicate sentences after merging.
