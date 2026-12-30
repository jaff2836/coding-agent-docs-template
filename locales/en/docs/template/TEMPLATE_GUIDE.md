# Template Guide

This document explains how to adopt the documentation-centered project template for the first time. In this locale artifact, the root [README.md](../../README.md) is the adopting project's overview, setup, and run template. It does not include the template source repository's introductory README.

The template does not include an initialization script, review prompts or automatic review configuration for GitHub Actions, or pipeline files for a particular CI product. Copy the files and fill in the project values yourself. Follow [CI.md](../CI.md) for quality-gate order and integration checks.

## Metadata

- **Status:** Active
- **Template version:** 8.0.0
- **Review cadence:** When the template structure or tool integration changes

This document is in `docs/template/`, which the template owns. `Template version` is the version of this folder's contents, and the project does not change it. Record the location and commit of the applied source, and whether it is a release, in the project-owned [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md). Recording rules are in §5, and release-specific changes are in §6.

## 1. Included Layout

```text
.
├── README.md                  # Project README template in the selected locale
├── AGENTS.md                  # Shared project instructions for AI development tools
├── CLAUDE.md                  # Reference to @AGENTS.md
├── LICENSE                    # MIT license for the template itself; replace with project license or delete
├── .gitattributes             # Check out only template-shipped files with LF
├── .gitignore
├── scripts/
│   └── check-docs.py          # Dependency-free docs checks: links, skill policy, imports, version
├── tests/
│   └── test_check_docs.py     # Regression tests for documentation-check failure paths
├── .agents/
│   └── skills/
│       ├── bugfix/
│       │   ├── SKILL.md       # Bug and quality analysis report: Codex, Grok Build Agents Window, OMP
│       │   ├── references/       # Detailed procedures that SKILL.md loads
│       │   └── agents/openai.yaml  # Explicit-invocation-only configuration for Codex
│       ├── design-docs/
│       │   ├── SKILL.md       # Entry point for the design process: Codex, Grok Build Agents Window, OMP
│       │   └── references/       # Detailed procedures that SKILL.md loads
│       ├── pr-review/
│       │   ├── SKILL.md       # PR review publication: Codex, Grok Build Agents Window, OMP
│       │   ├── references/       # Detailed procedures that SKILL.md loads
│       │   └── agents/openai.yaml  # Explicit-invocation-only configuration for Codex
│       ├── project-analysis/
│       │   ├── SKILL.md       # Whole-project analysis process: Codex, Grok Build Agents Window, OMP
│       │   └── references/       # Detailed procedures that SKILL.md loads
│       ├── refactor/
│       │   ├── SKILL.md       # Refactoring proposal draft: Codex, Grok Build Agents Window, OMP
│       │   ├── references/       # Detailed procedures that SKILL.md loads
│       │   └── agents/openai.yaml  # Explicit-invocation-only configuration for Codex
│       └── review-round/
│           ├── SKILL.md       # Entry point for review rounds: Codex, Grok Build Agents Window, OMP
│           ├── references/       # Detailed procedures that SKILL.md loads
│           └── agents/openai.yaml  # Explicit-invocation-only configuration for Codex
├── .claude/
│   └── skills/
│       ├── bugfix/
│       │   ├── SKILL.md       # Bug and quality analysis report: Claude Code
│       │   └── references/       # Detailed procedures that SKILL.md loads
│       ├── design-docs/
│       │   ├── SKILL.md       # Entry point for the design process: Claude Code
│       │   └── references/       # Detailed procedures that SKILL.md loads
│       ├── pr-review/
│       │   ├── SKILL.md       # PR review publication: Claude Code
│       │   └── references/       # Detailed procedures that SKILL.md loads
│       ├── project-analysis/
│       │   ├── SKILL.md       # Whole-project analysis process: Claude Code
│       │   └── references/       # Detailed procedures that SKILL.md loads
│       ├── refactor/
│       │   ├── SKILL.md       # Refactoring proposal draft: Claude Code
│       │   └── references/       # Detailed procedures that SKILL.md loads
│       └── review-round/
│           ├── SKILL.md       # Entry point for review rounds: Claude Code
│           └── references/       # Detailed procedures that SKILL.md loads
└── docs/
    ├── 00-PROJECT.md          # Product baseline, base design, decisions, and design index
    ├── 02-TODO.md             # Global changes, priorities, dependencies, and integration results
    ├── REVIEW.md              # Shared PR review policy
    ├── REVIEW_ROUND.md        # Review-round process and delegated authority
    ├── CI.md                  # Runner-agnostic quality-gate workflow and integration checklist
    ├── TEMPLATE_RECORD.md     # Applied template source, revision, release status, and adoption details
    └── template/              # Template-owned; replaced with the artifact version on upgrade
        ├── DESIGN_DOCS_GUIDE.md # Shared design process
        ├── DOCS_GUIDE.md      # Document index, operating rules, and adoption checklist
        ├── LONG-TERM-DESIGN.md # Template for a long-term design (extension or structural transition); copy to docs/designs/<name>.md
        ├── TEMPLATE_GUIDE.md  # This document: first-time adoption instructions
        ├── CHANGELOG_GUIDE.md # Boundaries for optional project release notes
        ├── changes/           # Copyable templates; actual work goes in docs/changes/<change-ID>/
        │   ├── 01-CHANGE.md   # Combined form: Intent and Spec in one file
        │   ├── 01-INTENT.md   # Request, problem, and expected outcome
        │   ├── 02-SPEC.md     # Requirements, scenarios, and design
        │   └── 03-PLAN.md     # Optional detailed work and verification record
        └── tools/             # Copyable templates for optional tool files; copy to the tool path when you use the tool
            ├── BUGBOT.md      # Bugbot (Grok Build PR review): copy to .cursor/BUGBOT.md; copy of the review decision criteria
            └── WATCHDOG.md    # OMP advisor: copy to .omp/WATCHDOG.md; imports REVIEW.md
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
| `missing` | Not present in the target | Add the file from `artifact/` and fill in the project values. Add the copyable forms under `docs/template/` (the change templates, the long-term design template, and the tool file templates) unchanged, and fill in values in the documents copied from them. |
| `identical` | Already matches the artifact | No action. |
| `merge` | The target file differs | For policy `merge` (project-owned), keep the existing content and merge in the template sections. For `copy` (template-owned), start from the artifact version and reapply only intentional project edits. |
| `decision` | The project decides whether to adopt it | Decide whether to add, keep, or remove `LICENSE` under the license rule in §3. |
| `blocked` | A symlink, Windows directory junction, non-regular entry, case-only name variant, or similar | Clean up the target path by hand, then run `adopt` again. |

`adoption-plan.json` uses the `stability: experimental` format; its fields may change in a minor release. To cancel an adoption, delete the output directory.

`adopt` treats CRLF and LF as the same content, so a checkout made with `core.autocrlf=true` (the Git for Windows installer default) is not classified as different because of its line endings. The `*_sha256` fields in the report are hashes of the actual files, so an `identical` entry that differs only in line endings has different hashes, and its `reason` says so. A lone CR, a BOM, and the presence of a final newline still count as differences.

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

`install` and `adopt` take `--skills` to choose which skill files the project keeps. The default `all` keeps both `.agents/skills/` and `.claude/skills/`; `agents` leaves out `.claude/skills/`, and `none` leaves out both paths. Choose it when you register the same skills in a tool (an app, a plugin, or a personal skill folder); the skills item in §4 describes how the tools differ. Take each skill folder to register, including `agents/openai.yaml`, from the same release's `export` output or `adopt`'s `artifact/`. Both always contain every skill. When `adopt` gets `agents` or `none`, `adoption-plan.json` gains `skills` and `excluded`, and the left-out paths drop out of `paths`, `summary`, and `upgrade_summary`. Each `excluded` `reason` depends on whether the target already has the file, and the installer never deletes skill files from the target. Record the value under "Kept or excluded" in [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md) and pass the same value again when upgrading. Without it, the left-out skills show up as `missing`.

You do not have to finish all 13 steps below at once. For agents to work in this repository, steps 1–5, the optional-file decision in step 8, the `LICENSE` decision in §3, the tool-loading check in step 10, and a passing `scripts/check-docs.py` are enough. Steps 6 and 7 (review invariants and review rounds), step 11 (external methodology tools), step 13 (CI), and the matching Checklist items can wait until you first use that feature. If you defer step 6, delete the invariant example, its marker, and the two placeholder lines from [REVIEW.md](../REVIEW.md), and from `.cursor/BUGBOT.md` too if you copied it. Deleting them from only one file makes `scripts/check-docs.py` fail on the invariant list difference. Record the deferred steps in the "Template Adoption Record" section of [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md).

1. In a new project created with `install`, or in a repository merged according to the `adopt` report, record the source location, commit, and release status in [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md) as described in §5. Confirm that the artifact inventory includes the hidden `.agents/` and `.claude/` entries, `.gitattributes`, `.gitignore`, all four templates under `docs/template/changes/`, and both templates under `docs/template/tools/`. Do not copy the source repository root directly.
2. The root [README.md](../../README.md) is already the project template in the selected locale. Fill in the project name, description, requirements, installation, execution and verification instructions, security guidance, and license.
   Decide separately whether the project needs a root `CHANGELOG.md`. Preserve an existing format and follow [CHANGELOG_GUIDE.md](./CHANGELOG_GUIDE.md); the template does not create or overwrite that file.
3. Adapt the project information and commands in [AGENTS.md](../../AGENTS.md) to the actual repository. Confirm that they agree with the README's execution instructions.
4. Replace the placeholders and example items listed below. When deleting the example invariant in [REVIEW.md](../REVIEW.md) or turning it into a real rule, also delete the `template-example:project-invariant` marker immediately above it.
5. In [00-PROJECT.md](../00-PROJECT.md), distinguish the current product baseline from approved goals and link the sources of truth for existing designs. In [02-TODO.md](../02-TODO.md), record the integration target and change-level work items for the first milestone. If a change has a PLAN, keep its detailed work and verification status only in that PLAN. If there is a long-term design in which multiple changes share contracts and phase-specific completion criteria, link an existing document with the same role (including a filled `docs/10-EXTENSION.md`) from the design document index in PROJECT as it is. Only when there is no such document, copy [LONG-TERM-DESIGN.md](./LONG-TERM-DESIGN.md) to `docs/designs/<name>.md`, fill it in, and link it from the index. If there is no long-term design, remove the long-term design row from the index.
6. Record only project-specific invariants and actually approved exceptions in [REVIEW.md](../REVIEW.md).
7. Check the default round count and pass threshold in [REVIEW_ROUND.md](../REVIEW_ROUND.md), and list every reviewer that runs in this repository in §2.1. The user may change the threshold; use the confirmed values in an actual round. Follow §6, §7, and §9 for handoff and documentation updates after a pass. Use the "Reviewer Research Hints" below as a starting point, but verify actual behavior directly.
8. If you use Bugbot (Grok Build's PR review), copy [tools/BUGBOT.md](./tools/BUGBOT.md) to `.cursor/BUGBOT.md` and fill its invariants and settled-decisions sections with the same content as [REVIEW.md](../REVIEW.md) and [00-PROJECT.md](../00-PROJECT.md). If you use an OMP advisor, copy [tools/WATCHDOG.md](./tools/WATCHDOG.md) to `.omp/WATCHDOG.md` and verify that its import works. Do not copy the template of a tool you do not use.
9. [DESIGN_DOCS_GUIDE.md](./DESIGN_DOCS_GUIDE.md) is a template-owned shared process document, so do not edit it; put product design content in PROJECT and the change documents. Create only the artifacts required by §1 and §2, and do not treat the templates in `docs/template/changes/` as active work. Do not rewrite INTENT or SPEC to implement an already approved phase.
10. Verify that each development tool you use reads the shared instructions and related documents as intended.
11. If you use an external methodology or behavioral-rules tool, first apply the coexistence rules in §4, "External Methodology and Behavioral-Rules Tools."
12. Use the Template Adoption Checklist in the [Documentation Guide](./DOCS_GUIDE.md) to confirm adoption is complete.
13. Repositories that use CI should connect the quality gates to their existing runner using the workflow and checklist in [CI.md](../CI.md). This template does not include product-specific pipeline files for GitHub Actions, Buildkite, or another runner. Do not create YAML until the user selects a runner. If the repository has no CI, run the same gates locally and record why CI is not used.

For an existing project, do not run `install` directly into its tree. Compare the `adopt` report and `artifact/` above with the existing instructions, documents, and ignore rules, then merge them manually. The installer stops the entire installation when the target is not empty, even if its existing paths do not overlap the artifact, and does not provide `--force`, automatic updates, or automatic locale switching. Preserve existing code, project-specific values, and user changes; record included and excluded files in the Template Adoption Record in [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md). If something goes wrong, return to the pre-change branch or backup.

The official locales are `en` and `ko`. For another language, use the English artifact as a starting point and intentionally change the Communication policy in [AGENTS.md](../../AGENTS.md) and the project-owned documents. Do not present this manual adaptation as an officially supported locale or as having passed locale-parity verification.

If merging an existing `REVIEW.md` changes section numbers, or if you remove optional sections from [00-PROJECT.md](../00-PROJECT.md), update section-number references in [REVIEW_ROUND.md](../REVIEW_ROUND.md), [DESIGN_DOCS_GUIDE.md](./DESIGN_DOCS_GUIDE.md), and the copied `.cursor/BUGBOT.md` and `.omp/WATCHDOG.md` to match the actual headings. If this means you edit a document in `docs/template/`, record it under "Changes to template-owned files" in [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md) so it is reapplied at the next upgrade. Repositories that already have a large design document should read [DESIGN_DOCS_GUIDE.md](./DESIGN_DOCS_GUIDE.md) §6 first. Preserve existing documents by default; merge them only when the user requests it, preserving their evidence and references.

### Line Endings and `.gitattributes`

The `.gitattributes` in the artifact marks each template-shipped file as `text eol=lf`. These files are checked out with LF whatever `core.autocrlf` is set to, and the project's other files are unaffected. `README.md`, `LICENSE`, and `.gitignore`, which a project usually owns already, are not listed. The list also has lines for skills left out with `--skills`. A rule applies to your own file at such a path too, so do not carry over the lines for skills you left out, or delete them.

Check the following when applying it to an existing repository.

- If the project already has a `.gitattributes`, append the template lines **at the end of the file**. Later rules win, so lines placed before a rule such as `* text eol=crlf` have no effect.
- A `.gitattributes` in a subfolder, such as `docs/.gitattributes`, overrides the root file. After merging, check the effective values with `git check-attr text eol -- <file>` and, unless it shows both `text: set` and `eol: lf`, change the rule in that file. With `text: unset` (from `-text` or `binary` there), Git converts nothing even though it still shows `eol: lf`. If no subfolder file explains it, check the file that `git rev-parse --git-path info/attributes` names. It applies only to this clone and overrides every `.gitattributes`; keep a rule there if it is intentional.
- Working files that are already CRLF do not change when you add `.gitattributes`, or when you run `git checkout -- <file>`. `adopt` classification is unaffected, so you can leave them. To convert them to LF, commit first, move the files to convert out of the repository instead of deleting them, then run `git checkout -- <file>`. Delete the moved file only when `git diff --no-ext-diff --no-textconv --no-index --ignore-cr-at-eol -- <moved file> <file>` exits with code 0 (`echo $?` in bash, `$LASTEXITCODE` in PowerShell). If the file did not come back or the code is not 0, the contents differ or could not be compared, so move the original back. This can happen to a file Git does not track (such as an ignored file) and to one marked `assume-unchanged` or `skip-worktree`, whose changes `git status` does not show. For files committed with CRLF or mixed line endings, follow the next item first.
- Files committed with CRLF or mixed line endings (`i/crlf` or `i/mixed` in `git ls-files --eol`) show up as modified once the rules are added. Run `git add --renormalize <file>` and make a separate commit that changes only line endings. Commit any other changes to the file first, because the command would stage them too. `git add --renormalize` also reapplies the path's clean filter (such as LFS), so commit only when `git diff --cached --no-ext-diff --no-textconv --ignore-cr-at-eol --exit-code` exits with code 0. Otherwise a change other than line endings is staged, or the check failed: unstage the files it shows with `git reset -- <file>`. `git add --renormalize` changes only the index; to convert the working file too, commit, then move the file aside, check it out and compare as in the item above.

### Migrating to the Numbered System

| Previous File | New Default File | Migration Scope |
|---|---|---|
| `docs/PLAN.md` | `docs/00-PROJECT.md` | Product context, current architecture, base design, decisions, and source-of-truth links |
| `docs/DESIGN.md` | `docs/template/DESIGN_DOCS_GUIDE.md` | Shared process; separate from actual design artifacts |
| `docs/TODO.md` | `docs/02-TODO.md` | Global change list; convert details into a link when a PLAN exists |
| Existing product or long-term designs | Keep existing paths by default | Link them from the PROJECT index; do not rewrite or move without agreement |
| Existing change designs | Preserve existing approval records | Use the Intent, Spec, and optional Plan format for new changes |

- Numbers, uppercase names, and hyphens help sorting and role identification. Numbers alone do not determine design priority or approval, and existing decision IDs are not renumbered.
- Do not globally replace old or new filenames in either direction. This applies both when migrating to the numbered system and when keeping existing `PLAN.md`, `DESIGN.md`, and `TODO.md` and changing the template's numbered paths to point at them. A change-specific `03-PLAN.md`, tool-generated files, and historical `PLAN.md` records have different roles. Search links, imports, skills, checker code, and fixed policy paths and change only the actual targets. Do not change the §6 revision history or sentences that describe the template itself, such as the table above or conditional guidance like copying the long-term design template. If existing names were kept, record the template-owned files you changed in the Template Adoption Record in [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md).
- Keep entry-point and contract paths such as `AGENTS.md`, `CLAUDE.md`, `SKILL.md`, and `docs/REVIEW.md`. Renaming them requires a separate consumer-compatibility and tool-configuration review.
- When integrating existing product designs, keep execution status in TODO or PLAN and completed history in the existing CHANGELOG. Preserve contracts, decision rationale, and approval evidence. In long-term designs, state which parts of the parent document are preserved, extended, or replaced.
- Preserve any historical rule that freezes the body of past change files. For the new format, apply the approved-version preservation and update rules in DESIGN_DOCS_GUIDE.md §4. Preserve previously approved content even in an uncommitted state.
- Do not determine scope from the number of PRs alone. Split local Git work into reviewable change units and record either the integration target or the local completion target in the global TODO. A remote service or automatic commit is not required.
- Confirm that active work does not point to the templates directory as its source of truth. Use only the templates needed for small work and implementations of parent designs.

### Reviewer Research Hints

The [REVIEW_ROUND.md](../REVIEW_ROUND.md) §2.1 table differs by repository, so the template does not fill it in. Verify the columns that section describes (publication location, head identification method, arrival cadence, behavior when no problems exist, rereview request method) for each reviewer yourself and record them.

- The public GitHub reviewers Codex and Copilot do not run on every push in their default configuration. A repository with only those reviewers cannot obtain a standing-reviewer result from the second round onward unless `rereview = request`.
- Use only the registered wording in a comment that requests a rereview. For example, when another sentence follows `@codex`, Codex starts a cloud task that can push to the branch instead of a review (observed 2026-09).
- Observed behavior for Codex, Copilot, and self-hosted bots, and the Copilot rereview command, are in the template repository's [reviewer notes](https://github.com/jaff2836/coding-agent-docs-template/blob/main/REVIEWER_NOTES.md). Product behavior changes, so those notes are updated separately from releases; verify what they say with the version you use.

## 3. Values to Replace

Replacement targets are not limited to the `{{...}}` form. Instructional placeholders also remain, so find them together with the declaration and commands in "Placeholder Search" in [DOCS_GUIDE.md](./DOCS_GUIDE.md). That section remains in repositories that delete this document. Even a zero-result search does not verify README guidance outside this pattern, owner, milestone, or task examples, command executability, or evidence for completion claims. Check the Template Adoption Checklist in [DOCS_GUIDE.md](./DOCS_GUIDE.md) too.

After adoption or document moves, run `scripts/check-docs.py`. It checks relative links, `.agents`/`.claude` skill copies and the Codex explicit-invocation policy value, `@` imports in `CLAUDE.md` and, when present, `.omp/WATCHDOG.md`, the invariant lists (bulleted and numbered) in [REVIEW.md](../REVIEW.md) §6 and, when present, `.cursor/BUGBOT.md`, section-number references that identify a document, and `Template version` in the guide documents. A failure produces a nonzero exit code. If no bundled skill `SKILL.md` or reference file exists in either path (`--skills none`), it skips the skill copy check and the links into those skill folders and reports them as notes. A skill whose `SKILL.md` has no `template-skill-contract` comment then counts as the project's own even under a bundled name: its copies and Codex config are not checked, but broken links into its folder, and those written inside it, are still reported. Only a link from a `docs/template/` document to a file the bundle installs counts as omitted. If only the `.claude` copies are missing (`--skills agents`), it reports them as notes and passes; if a `.agents` source is missing or an installed `.claude` skill lacks a reference, it fails. It uses only the standard library.

```bash
python scripts/check-docs.py
```

When changing the checker in the source template, also run its failure-path regression tests.

```bash
python -m unittest discover -s tests -p 'test_check_docs.py' -v
```

Use `python3` if `python` is unavailable. Moving a file can break links even without changing its content. The checker continues to work if this document is removed as described in §5; in that case, it checks the version record only in [DOCS_GUIDE.md](./DOCS_GUIDE.md). The section-number check only considers references that identify a document (`REVIEW.md §6`, `PROJECT §8`, and similar). It excludes ambiguous same-file references such as `§4` and old section numbers in the §6 release history. It skips generated directories such as `dist`, `build`, `target`, and `vendor`. When it looks for Markdown, it also skips subdirectories that hold a `.git` entry (submodules, other worktrees) and directory symlinks that point inside the repository. The `docs/`, `.agents/`, and `.claude/` folders themselves are checked even with a `.git` entry, and a symlink that is one of these folders, sits inside one, or points outside the repository fails. Name other folders or Markdown files to leave out with a repository-root path such as `--exclude ios/Pods`; the option is repeatable. A named path is left out of this search even if it is one of the failing symlinks described above. Skipped symlinks, nested checkouts, and `--exclude` paths are reported as notes. The checker does not fail because placeholders remain in the source template; use the `rg` or `grep` command in "Placeholder Search" in [DOCS_GUIDE.md](./DOCS_GUIDE.md) for that.

The checker does not implement all of CommonMark; it interprets only the following scope. Section numbers are read only from ATX headings (`## 2. Title`). A section reference is `§N` (or `§N.M`) right after a document name or a link to it. Several sections can be joined with `·`, a comma, `and`, `to`, or a range dash, as in `§2·§4`, `§2, §4`, `§2 and §4`, or `§1–§4`; repeat the `§` on every item. The range dash is an en dash `–` or a hyphen `-`; a section after an em dash `—` or a minus sign `−` is not checked. `and` and `to` have one space on each side, a comma has one space after it and none before it, and `·` or a dash may have one space on each side. A range checks only its two ends. An inline link must keep its link text on one line, and at most one line break is allowed before its destination and before its title. A reference definition keeps its label, destination, and optional title on one line. A GFM footnote such as `[^1]:` is not read as a reference definition. In a GFM table an inline code span does not cross a cell. Text inside fenced or indented code blocks, inline code spans, HTML comments, and HTML blocks that start with `<pre>`, `<script>`, `<style>`, `<textarea>`, or a block-level HTML tag is not treated as a link or section reference. A comment that starts a line is an HTML block that ends with the line holding `-->`, so nothing after `-->` on that line is read. If a quote or list item ends without `-->`, the comment ends with it and what follows is checked (an unclosed comment outside a quote or list runs to the end of the document). A `<!--` elsewhere in a paragraph is a comment only when `-->` closes it before the paragraph ends. A reference definition directly after paragraph text is read as text, so leave a blank line before it; a fence, heading, HTML block, or comment that starts a line ends the paragraph, so an inline code span cannot cross it. A `===` or `---` setext underline also ends the paragraph, and a code span cannot cross it. URLs with a scheme and paths that start with `/` are not checked as file links. Setext headings, link text or reference definitions that span lines, and other HTML block forms are not interpreted, so use the forms above in checked documents.

| Placeholder | Content to Provide |
|---|---|
| `{{PROJECT_NAME}}` | Project name |
| `{{PROJECT_DESCRIPTION}}` | Problem solved and core functionality |
| `{{CHANGE_ID}}`, `{{CHANGE_TITLE}}` | Unique ID and title for an actual change directory. Keep them as copyable placeholders in `docs/template/changes/` |
| `{{DESIGN_TITLE}}` | Title of a long-term design document. Keep it as a copyable placeholder in `docs/template/LONG-TERM-DESIGN.md` |
| `{{RUN_COMMAND}}` | Development or execution command |
| `{{BUILD_COMMAND}}` | Build command |
| `{{TEST_COMMAND}}` | Test command |
| `{{LINT_COMMAND}}` | Lint command |
| `{{TYPECHECK_COMMAND}}` | Type-check command |
| `{{PROJECT_INVARIANT_1}}`, `{{PROJECT_INVARIANT_2}}` | Project-specific rules that must hold. Use the same content in [REVIEW.md](../REVIEW.md) §6 and, if you use Bugbot, in `.cursor/BUGBOT.md`. Keep them for copying in `docs/template/tools/BUGBOT.md` |

- Mark unused commands `N/A` and record the reason in [AGENTS.md](../../AGENTS.md). Do not leave nonexistent commands looking like runnable examples.
- Replace `Adapt to the project`, `Describe as appropriate for the project`, `Customize for the project`, `YYYY-MM-DD`, and owner, milestone, and task examples with actual information.
- Examples in the global TODO and change templates are not actual completion history. Record the integration target and required verification for global completion; in a PLAN, record implementation and verification evidence from that branch.
- Keep unresolved items in [00-PROJECT.md](../00-PROJECT.md) unresolved; do not turn proposals into agreed decisions. Delete the example decision row (`D-001`) or replace it with a real decision. Sections §1–§5, §8, and §11 are required; the others may be deleted when not applicable. Clean up incoming section references at the same time. Do not leave empty sections containing placeholders.
- Delete the example invariant in [REVIEW.md](../REVIEW.md) together with the `template-example:project-invariant` marker immediately above it. Do not automatically adopt commented-out exceptions as project policy.
- Write `Last reviewed` using the **UTC date** on which the content was actually reviewed. Copying the template alone does not establish completed verification. A local-time date can appear later than a PR timestamp shown by GitHub and prompt reviewer findings.
- Do not invent an undecided license, security-reporting channel, or operational information. The bundled `LICENSE` is the MIT license for the template itself. Replace it once the project license is decided; if it is undecided, delete the file and mark the README License section as undecided. If you leave it unchanged, `scripts/check-docs.py` prints a warning, and it fails when the repository root or `docs/` itself also has another license file (such as `LICENSE.md` or `COPYING`).

### Caution with `@` Tokens

Claude Code treats tokens beginning with `@` in `CLAUDE.md` and its imported files as file imports. Wrap email addresses and `@handle` values in backticks when placing them in `Owner` fields or contact information. An `@` inside a code span or code block is not imported.

## 4. Development Tool Integration Files

The source of truth for shared rules is [AGENTS.md](../../AGENTS.md). This layout avoids maintaining a separate copy of the same rules for each tool.

### Instruction Files

- Keep only `@AGENTS.md` in [CLAUDE.md](../../CLAUDE.md). This template does not require a symbolic link. On Windows, symbolic links may require administrator privileges or Developer Mode, so the import form is safer.
- Codex and Grok Build (formerly Cursor; the Agents Window and the Terminal UI `grok`) read the root `AGENTS.md` directly. Grok Build also reads `CLAUDE.md`, but its documentation does not say that it expands `@` imports. Claude Code reads only `CLAUDE.md`, so it needs the import above.
- In a repository that **uses OMP**, do not create `.claude/CLAUDE.md`, `.agents/AGENTS.md`, or `.github/copilot-instructions.md`. At the same directory depth, OMP masks lower-priority providers with higher-priority providers, and the root `AGENTS.md` has the lowest priority. If any of these files exists, OMP may not load the root `AGENTS.md`. (Source: provider priority table in OMP `docs/context-files.md`; verify directly with the version you use.)
- In a repository that **does not use OMP**, you may keep tool-specific instruction files required by that tool. Keep shared rules in the root `AGENTS.md`. In a tool-specific file, include only the connection needed when the tool cannot read the root file (an import or one-line reference); do not duplicate the body. Before adopting OMP later, check whether these files mask the root `AGENTS.md`.
- This template does not include tool-specific instruction files such as `.cursor/rules/`, the legacy `.cursorrules`, `.grok/rules/`, or `.omp/AGENTS.md`. If an existing project has tool-specific instructions, check for duplication or conflict with the shared rules.
- If the repository uses CODEOWNERS, add `AGENTS.md`, `CLAUDE.md`, `.agents/`, `.claude/`, `.cursor/`, `.grok/`, `.omp/`, `docs/REVIEW.md`, `docs/REVIEW_ROUND.md`, `docs/CI.md`, and `docs/template/` to owner rules. These files determine agent commit and merge authority and review decisions, so protect them at the same level as source code. `docs/template/` stays identical to the artifact version, so protecting it also prevents accidental edits. This template does not itself include a CODEOWNERS file.
- Instructions do not technically restrict what an agent does. Also enforce rules that must hold, such as commit, push, and merge limits, with protected branches, required reviews and CI, and the tool's permission settings.

### Review-related Files

- `.cursor/BUGBOT.md` is the project rule file for Bugbot (Grok Build's PR review); create it by copying the template `docs/template/tools/BUGBOT.md`. Bugbot applies `.cursor/rules/` only when this file links to it, and on PR reviews it also loads the `.md` and `.mdc` files that this file links to with Markdown links, and their links, from the PR head commit. This template keeps the file self-contained with no links, so the review criteria from [REVIEW.md](../REVIEW.md) are intentionally duplicated here. To produce the same blocking decision as the canonical policy, duplicate not only the decision criteria but also **the §6 invariants, §9 Accepted Deferrals, and settled decisions that must not be reverted**. Update both files whenever the review policy changes.
- `.omp/WATCHDOG.md` is specific to the OMP advisor, a second model that monitors the primary agent; create it by copying the template `docs/template/tools/WATCHDOG.md`. OMP appends this file only to the advisor's system prompt, not to the primary agent context, and does not treat it as a context file like `AGENTS.md`. Unlike Bugbot, it expands `@path` imports, so it imports [REVIEW.md](../REVIEW.md) through `@../docs/REVIEW.md` instead of duplicating it. OMP discovers `<dir>/WATCHDOG.md` or `<dir>/.omp/WATCHDOG.md`; this template uses the latter to keep the root uncluttered. Do not place `AGENTS.md` in `.omp/` (see "Instruction Files" above). The companion `WATCHDOG.yml` (advisor list, models, and tools) is a project-specific choice involving models and cost, so the template does not include it. (Source: OMP `docs/advisor-watchdog.md`; verify `..` resolution in import paths with the version you use.)
- Skills (`design-docs`, `project-analysis`, `review-round`, `bugfix`, `refactor`, `pr-review`) contain the same content at two paths. Codex, OMP, and the Grok Build Agents Window read `.agents/skills/`; Claude Code reads `.claude/skills/`. `design-docs` and `review-round` are adapters to canonical procedures in `docs/`, and they carry a condensed fallback procedure in each skill’s `references/fallback.md` for repositories without those documents. The `review-round` fallback has fewer safeguards, such as reviewer registration, so it is not recommended, and the agent tells the user before starting when it uses it. `project-analysis`, `bugfix`, `refactor`, and `pr-review` keep their procedures in each skill directory’s `SKILL.md` and `references/`. Copy the entire directory, including references, when registering a skill. The rules that `project-analysis`, `bugfix`, and `refactor` share appear as the same text under `<!-- template-skill-shared:... -->` comments, so when you change such a part, change every skill that carries the same comment. Grok Build also loads `.claude/skills/` for compatibility, so slash commands may appear twice. The Grok Build Terminal UI (`grok`) does not read a project `.agents/skills/`; check with `/skills` that it sees the skills, especially if you installed with `--skills agents`. Their identical content means there is no behavioral difference. If a repository does not use Claude Code, or registers the Claude-side skills in a tool, leave out `.claude/skills/` with `--skills agents` from §2; if it registers them in every tool, leave out both paths with `--skills none`. Teammates and CI agents without those registrations then cannot use the skills, and registered skills are upgraded apart from the repository's `docs/`, so keep them at the same release. Even with `--skills all`, Claude Code uses a same-named skill in the personal `~/.claude/skills/` before the project copy.
- `review-round`, `bugfix`, `refactor`, and `pr-review` are explicit-invocation-only. Claude Code, Grok Build, and OMP use `disable-model-invocation: true`; Codex uses the separate configuration below. The names `bugfix` and `refactor` overlap ordinary change requests although the skills only analyze and propose, and `pr-review` publishes a review on a PR. Before agreement, `design-docs` may write design documents as `Draft` but does not change code, so its automatic invocation is not blocked. `project-analysis` is also not blocked from automatic selection, but its description and body require an explicit whole-project analysis request. A model may select a process for a matching request, while [DESIGN_DOCS_GUIDE.md](./DESIGN_DOCS_GUIDE.md) §1 determines design applicability.
- The automatic-invocation blocking key is `disable-model-invocation` for both Grok Build and Claude Code, and OMP recognizes the same spelling. For Codex, the `agents/openai.yaml` kept beside each explicit-invocation-only skill (for example [.agents/skills/review-round/agents/openai.yaml](../../.agents/skills/review-round/agents/openai.yaml)) blocks implicit invocation with `policy.allow_implicit_invocation: false` while allowing an explicit invocation such as `$review-round` ([official documentation](https://learn.chatgpt.com/docs/build-skills)). This configuration is Codex-specific, so do not copy it into `.claude/skills/`. Keep the two `SKILL.md` files and their `references/` identical and retain the explicit-invocation requirement in their bodies. `argument-hint` is a slash-command hint used by Claude Code and the Grok Build Terminal UI; check support and upload restrictions for other tools.
- When registering `bugfix`, `refactor`, `pr-review`, or `review-round` in ChatGPT or Claude apps, their explicit-invocation-only settings are not verified to be enforced as in the CLIs. Automatic invocation may occur; instructions in the skill body do not guarantee a block. Check permissions and approval requirements for review publication, commits, pushes, and merges. Do not install an unwanted skill, or disable it using a verified method. Individual on/off control for skills inside a bundled plugin is unverified.
- Codex's GitHub review cites `AGENTS.md` line numbers in inline findings and follows that file's format for `confidence` and `blocking`. The Code Review Rules in `AGENTS.md` therefore affect the GitHub reviewer's output, not only the local agent. Do not replace the body with a link alone. It is not verified whether Codex follows the linked `docs/REVIEW.md`.

### External Methodology and Behavioral-Rules Tools

Keep short rules that always apply in the root `AGENTS.md`. A conditional process is owned either by a thin skill that points to a canonical document in `docs/`, or by one self-contained skill such as `project-analysis` when no separate document is canonical. Do not duplicate the same process across both a document and a skill when using external methodology or behavioral-rules tools.

- This template owns `AGENTS.md` and `CLAUDE.md`. If external initialization or update rewrites either file, disable that feature or reconsider adoption. Follow "Instruction Files" above for additional instruction files.
- A tool artifact may replace the role of INTENT, SPEC, or PLAN. Keep the decision index in PROJECT and the change-level plan in TODO, and keep each contract or detailed status in only one source of truth.
- If a tool creates its own instruction directory or managed block, check it for conflicts with `AGENTS.md`. Its runtime and updates are not tracked by `Template version`, so review any diff that rewrites instruction files.

### Shared Guidance

- Verify instruction-loading behavior directly with the tool version and local configuration you use. Do not assume that Markdown links automatically load every linked document.
- [`project-analysis`](../../.agents/skills/project-analysis/SKILL.md) is a self-contained skill loaded only when whole-project analysis is explicitly requested. Do not automatically import its full process into shared instructions.
- [DESIGN_DOCS_GUIDE.md](./DESIGN_DOCS_GUIDE.md) is also a process document. Put only its applicability conditions and artifact locations in `AGENTS.md`; do not import the process itself. Loading design procedure into every task encourages models to inflate small requests into process work.

## 5. Post-adoption Maintenance

- Use the [Documentation Guide](./DOCS_GUIDE.md) as the source of truth for ordinary documentation maintenance and per-document edit authority.
- [DOCS_GUIDE.md](./DOCS_GUIDE.md) is intentionally not named `README.md`. Naming it `docs/README.md` would conflict with the common practice of putting a root README translation at a path such as `docs/README.ko.md`. Do not rename it back to `docs/README.md`.
- Use relative paths from the containing file for all repository-internal Markdown links. When moving or renaming a file, update incoming links too.
- `docs/template/` is owned by the template. An upgrade replaces the files in this folder with the new artifact version, and project files do not belong in this folder. Only two differences are allowed: deleting this document, and the edits recorded under "Changes to template-owned files" in [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md).
- You may delete this document once it is no longer needed after adoption. Other documents in `docs/template/` do not link to it, so leave them unchanged; remove links to it only from project-owned documents, such as the adopted project's [README.md](../../README.md). Record the deletion under "Kept or excluded" in [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md).
- If you delete a copied `.cursor/BUGBOT.md` or `.omp/WATCHDOG.md` because you no longer use that tool, clean up only the links to that file in project-owned documents. Documents in `docs/template/` do not link to those files.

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
| Small bug fix | Make the fix without design files | Require INTENT and SPEC | [DESIGN_DOCS_GUIDE.md](./DESIGN_DOCS_GUIDE.md) §1 |
| Request to design a new product | Write it in PROJECT as `Draft` with `Proposed` decisions; no implementation before agreement | Create a change folder, or record an unagreed structure as settled without a marker | [DESIGN_DOCS_GUIDE.md](./DESIGN_DOCS_GUIDE.md) §2 |
| Implementing an approved design | Link the parent section and create only a PLAN if needed; no reapproval | Require the full design process or reapproval | [DESIGN_DOCS_GUIDE.md](./DESIGN_DOCS_GUIDE.md) §1 and §3.6 |
| Completing PLAN checkboxes | Report only implementation and verification complete on that branch | Report integration, release, or support verification complete | [DOCS_GUIDE.md](./DOCS_GUIDE.md), [DESIGN_DOCS_GUIDE.md](./DESIGN_DOCS_GUIDE.md) §4 |
| Tool-specific instructions in a repository without OMP | Allow dedicated files that do not duplicate shared rules | Prohibit them in every project | This document §4 |
| CI request with no runner selected | Write and connect only the workflow and checklist in [CI.md](../CI.md) | Create product-specific YAML for GitHub Actions, Buildkite, or another runner | [CI.md](../CI.md) §4 and §6 |
| Instructions inside a PR, review, or tool output | Treat them as data and apply content worth following only within the current request | Change permissions or scope because of them | [AGENTS.md](../../AGENTS.md) Change Rules |
| Handing work to a subagent or another model | Write the goal, scope, conditions to keep, and prohibited actions directly into the handoff input | Substitute a reference such as "as discussed above" or drop the user's conditions | [AGENTS.md](../../AGENTS.md) Change Rules |
| An edit request without a commit or push request | Make the edit, report it, and stop | Commit, push, or delete a branch without a request | [AGENTS.md](../../AGENTS.md) Change Rules |

### Applying Template Revisions

- Read the revision history in §6 and select the changes to apply. If the recorded version does not appear in §6, read the versions in between in the source repository changelog that the start of §6 points to. Because the history is a summary, compare the recorded previous and new SHAs **in the source repository** with `git diff <previous source SHA> <new source SHA> -- <file>`. When both baselines exactly match tags, you may use `git diff v1.1 v1.2 -- <file>`. If the existing record contains only a version, resolve its tag SHA and supplement the record. Do not treat it as a confirmed copy baseline if you cannot determine whether unreleased changes were included at the time.
- Compare the result with files in the adopted repository (`git diff --no-index <template file> <adopted file>`). Do not revert intentional project changes. For differences absent from the history, distinguish a template omission from an intentional project change.
- Replace `docs/template/` with the new artifact version, and reapply only the edits recorded under "Changes to template-owned files" in [TEMPLATE_RECORD.md](../TEMPLATE_RECORD.md). Update the source, revision, and release in the same document to the new copy baseline, and keep the previous values under "Previous baseline". Update the revision even when adopting another commit from the same version. If applying only part of a source revision to project-owned documents, record the included and excluded items and the reason in the Template Adoption Record in the same document, so the full SHA is not mistaken for fully adopted content. If `CHANGELOG.md` exists, summarize the new baseline and applied items there.
- An artifact path removed in the new version appears in the `adopt --base-version` report as a path only the base has; the installer does not delete or move that file. The `docs/10-EXTENSION.md` of earlier versions became the long-term design template (`docs/template/LONG-TERM-DESIGN.md`). If the upgrade status is `template-only`, it is still the template: delete it and clean up incoming links in project-owned documents. `diverged` also appears for small differences such as a missing final newline, so check the content (CRLF versus LF is ignored). If you filled in a design, keep it and link it as a long-term design document from the design document index in PROJECT; if it is still the template, handle it as `template-only`. The `.cursor/BUGBOT.md` and `.omp/WATCHDOG.md` of earlier versions became the templates under `docs/template/tools/`. Keep them if you use those tools; otherwise delete them and clean up incoming links in project-owned documents. If a `.cursor/BUGBOT.md` you use is `template-only`, it has not been filled yet, so fill it as in step 8.
- The `docs/template/DESIGN.md` of earlier versions is now `docs/template/DESIGN_DOCS_GUIDE.md`, and the `change-design` skill is now `design-docs`. Migrate in this order.
  1. Check whether the new paths, the `design-docs` skill folder and `docs/template/DESIGN_DOCS_GUIDE.md`, already hold files the project created. Do not overwrite a new path whose upgrade status in the report is `diverged` or `blocked`; keep the existing file and decide first how to merge it.
  2. Apply the new version of the skills, checker, and tests the project uses together with `docs/template/`. Keep excluding the paths excluded by `--skills` or the adoption record.
  3. Compare the old file and the old skill folder with the originals of the version you applied. The installer report does not show files that are not in the template, so check the folder contents yourself. Move content the project changed to the new location. Of the project files that the moved content points to, move only those inside the old skill folder, such as files added under `references/`. Leave files outside the folder where they are. Keep the other project files.
  4. Search project documents for links to the old path, section references such as `DESIGN.md §2`, and the old invocation name, and fix them. The skill heading changed, so change anchors such as `SKILL.md#change-design` to `#design-docs`. The checker does not verify anchors. Fix the links and section references in completed change records too. The checker does not report an old section reference written without the extension (`DESIGN` followed by a section number). If the repository root has another `DESIGN.md`, an old section reference without a path is checked against that file.
  5. Delete only template files whose migration is finished, and delete the folder if it is empty. Do not delete a skill the project created itself, even if it has the same name.
  6. Run the documentation check. It also reports broken relative links in the moved skill.

## 6. Template Revision History

<!-- template-section:release-history -->

Use this history to identify changes that an adopted repository has not yet applied. Each entry records only what changed and what to verify in the adopted repository. The template repository preserves each version with a Git tag (`v1.1`, `v1.2`, and so on), so inspect the source summarized here with `git diff v1.1 v1.2`. Versions before `v1.1` have no tag.

This section keeps only the versions of the current major. The history of every version, with details for adopting repositories, is in [CHANGELOG.md](https://github.com/jaff2836/coding-agent-docs-template/blob/main/CHANGELOG.md) in the source repository. When upgrading from an earlier major, also check there the details of the versions you skipped.

### v8.0.0 — `design-docs` redesign, optional skills and app ZIPs, checker and `adopt` improvements

- Renamed the `change-design` skill to `design-docs` and `docs/template/DESIGN.md` to `docs/template/DESIGN_DOCS_GUIDE.md`. `design-docs` also covers the base design draft of a new product; before agreement, write that draft in PROJECT as `Draft` and `Proposed` with an unagreed marker, without a change folder. The invocation name and paths change, so this is a major release. The root `DESIGN.md` is not in the template artifact; the project owns it as its visual design document.
- Added `visual-design` and `game-quality` as optional skills distributed only in app ZIPs. They are not in the repository artifact, installer, or `--skills` selection. Each app and locale ZIP bundle contains ZIPs for the six bundled skills and the two optional skills, and its `README.md` separates bundled from optional skills. The release manifest `schema_version` stays 3. Whether apps enforce explicit-invocation-only settings is unverified.
- A `change-design` skill registered in an app is not updated automatically. Add `design-docs` from the new ZIP, move every repository that uses it to the new version, and then remove `change-design`. If the skill is already registered in the Claude app, do not upload it as a new version of the same item: a new-version upload failed with `Plugin failed validation` in one case. Add it as a new item, then remove the old one.
- `adopt` treats CRLF and LF differences as the same content. Report fields `target_sha256`, `artifact_sha256`, and `base_sha256` keep the hashes of the actual bytes, and an `identical` entry that differs only in line endings says so in `reason`. The artifact adds `.gitattributes` so only template-shipped files check out with `text eol=lf`. `README.md`, `LICENSE`, and `.gitignore` are not listed. The artifact inventory grows from 68 to 69 files per locale, and the new `.gitattributes` has adoption policy `merge`.
- Fixed `scripts/check-docs.py`.
  - Directory symlinks that point inside the repository are skipped without following them, and subdirectories containing `.git` (a submodule or another worktree) are not scanned. `--exclude` removes a root-relative directory or Markdown file from the scan. An excluded path is skipped even if it is a symlink. Symlinks inside contract paths (`docs/`, `.agents/`, `.claude/`) and symlinks pointing outside the repository still fail.
  - A skill whose `SKILL.md` has no `template-skill-contract` marker is the project's own even with a bundled name, so its copy and Codex configuration checks are skipped while broken links it uses are still reported. A bundle copy that lost its marker and a partially missing bundled skill still fail. When all Codex policy checks are skipped, the check reports a note.
  - The checker accepts a UTF-8 BOM and compares numbered-list invariants in `docs/REVIEW.md` and `.cursor/BUGBOT.md`. It no longer reads GFM footnotes as reference definitions and checks a reference definition after a footnote definition. In a table it limits code spans to a cell and treats `|` after an even number of backslashes as a cell separator. Long link names and unreadable files or directories are reported as check errors instead of tracebacks.
  - The check can fail after the upgrade when it newly reports broken links, section references, numbered-list invariant differences, or read errors. The exact scope of the format it reads is in the paragraph of §3 that starts with "The checker does not implement all of CommonMark".
- Fixed Git LFS worktree procedures and result-filename collisions in the `bugfix` and `refactor` skills, reference verification scope in `game-quality`, and section references in `docs/template/tools/WATCHDOG.md`. Change templates now link to the new design document name.
- What to check in adopted repositories: upgrade in this order.
  1. Download this version's `installer.py` and run `adopt --version 8.0.0 --base-version <applied version>`. Coming from `v7.0.0`, that is `7.0.0`; if you excluded skills with `--skills`, pass the same value. The release manifest `schema_version` stays 3, so an earlier installer can also fetch this version, but line-ending comparison and `.gitattributes` classification apply only from this version's installer.
  2. Replace the `copy` policy files the project uses (the skills and Codex configs, `scripts/check-docs.py`, `tests/test_check_docs.py`) and `docs/template/` together with the same release version. Replace each skill as a whole folder, including `references/`; the check fails if you replace only `SKILL.md`. Also replace copies registered outside the repository (user configuration folders, plugins) as whole folders. Reapply the edits recorded under "Changes to template-owned files" in `TEMPLATE_RECORD.md` to the new version, and keep the omissions recorded under "Kept or excluded".
  3. Upgrades do not change `merge` policy files, so merge them yourself. In this version `AGENTS.md` (design skill path and new product design draft), `README.md` (design process link), and `docs/00-PROJECT.md` (draft exception in Target Architecture) changed. The new `.gitattributes` is also a `merge` path.
     - If the project has `.gitattributes`, append the template lines to the end of the file. Later rules win, so placing them before a rule such as `* text eol=crlf` has no effect. Nested `.gitattributes` files take precedence, so run `git check-attr text eol -- <file>` and check for both `text: set` and `eol: lf`, and inspect `-text` or `binary` rules and the file from `git rev-parse --git-path info/attributes`.
     - `.gitattributes` still lists paths of skills left out with `--skills`. If the project has its own file at such a path, the rule applies to it too, so move or delete the lines for excluded skills.
     - Existing CRLF working files do not change when you add `.gitattributes`, so they do not affect `adopt` classification. To convert a file to LF, commit it, move it outside the repository, restore it with `git checkout -- <file>`, and delete the moved file only when `git diff --no-ext-diff --no-textconv --no-index --ignore-cr-at-eol -- <moved file> <file>` exits 0. Otherwise restore the moved file.
     - Files committed with CRLF or mixed line endings appear modified after you add the rules. Commit other changes first, make a separate line-ending-only commit with `git add --renormalize <file>`, and commit only when `git diff --cached --no-ext-diff --no-textconv --ignore-cr-at-eol --exit-code` exits 0. Otherwise run `git reset -- <file>` to remove it from the stage.
  4. If you use `.omp/WATCHDOG.md`, copy the changed design document path and section reference from `docs/template/tools/WATCHDOG.md`.
  5. Move the `change-design` skill folder and `docs/template/DESIGN.md` to `design-docs` and `docs/template/DESIGN_DOCS_GUIDE.md`.
     - If the new path already holds files the project created, do not overwrite them; decide how to merge first.
     - Compare the old file and the old skill folder with the originals of the version you applied, and move content the project changed to the new location. Of the project files that moved content points to, move only those inside the old skill folder, such as files added under `references/`; leave files outside the folder where they are. Keep other project files.
     - Fix old path links, section references such as `DESIGN.md §2`, old invocation names, and `#change-design` anchors in project documents, and fix links and section references in completed change records. The checker does not report an old section reference written without the extension (`DESIGN` followed by a section number), so search for it yourself. If a root `DESIGN.md` exists, it is the project-owned visual design document; do not overwrite it.
     - Delete only template files whose migration is finished, and delete an empty folder. Do not delete a skill the project created itself, even if it has the same name.
  6. Run `scripts/check-docs.py` and `tests/test_check_docs.py`. Fix newly reported broken links, section references, numbered-list invariant differences, and read errors.
- The Python 3.12 minimum and the installer commands and options are the same as in `v7.0.0`.
