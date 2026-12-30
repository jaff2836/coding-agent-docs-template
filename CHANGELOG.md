# Release Notes

<!-- template-section:release-history -->

[한국어](./CHANGELOG.ko.md)

This file records version-specific changes. See [README.md](./README.md) for current installation and usage instructions, and [GitHub Releases](https://github.com/jaff2836/coding-agent-docs-template/releases) for immutable assets.

Each version's "Details for adopting repositories" lists what changed and what to verify when a repository that adopted the template moves to that version. Versions before `v2.0.0` have only these details. In the details, "this document", "this guide", and section numbers without a document name (such as §2) refer to the artifact's `docs/template/TEMPLATE_GUIDE.md` (`docs/TEMPLATE_GUIDE.md` before `v4.0.0`). Old filenames and section numbers describe the structure at that time and are not steps to follow at current paths. The template repository preserves versions with Git tags (`v1.1`, `v1.2`, and so on), so inspect the source with a command such as `git diff v1.1 v1.2`. `v1.7.1` and the versions before `v1.1` have no tag.

## [v8.0.0](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v8.0.0) — `design-docs` redesign, optional skills and app ZIPs, checker and `adopt` improvements

- Renamed the `change-design` skill to `design-docs` and `docs/template/DESIGN.md` to `docs/template/DESIGN_DOCS_GUIDE.md`. The invocation name and paths change, so this is a major release.
- Added `visual-design` and `game-quality` as optional skills distributed only in app ZIPs. Each app and locale bundle contains ZIPs for the six bundled skills and the two optional skills.
- `adopt` now treats CRLF and LF differences as the same content, and the artifact adds `.gitattributes` so only template-shipped files check out with `text eol=lf`.
- Fixed false failures and misses in `scripts/check-docs.py`. The check can fail after the upgrade when it newly reports broken links, section references, numbered-list invariant differences, or read errors.
- Fixed Git LFS worktree and result-filename collision handling in the `bugfix` and `refactor` skills, reference verification scope in `game-quality`, and section references in `docs/template/tools/WATCHDOG.md`.
- To upgrade, download this version's `installer.py`, run `adopt --version 8.0.0 --base-version <applied version>` (`7.0.0` when coming from `v7.0.0`), and follow the v8.0.0 entry in §6 of the artifact's `docs/template/TEMPLATE_GUIDE.md`. The Python 3.12 minimum and installer commands and options are the same as in `v7.0.0`.

**Details for adopting repositories**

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

## [v7.0.0](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v7.0.0) — Skill `references/` split, wider document checks, skill ZIPs for apps

- The detailed procedures of the six skills moved from `SKILL.md` to `references/` in the same folder. Invocation names, procedures, and permission limits are the same. This is a major release because a skill must now be copied as a whole folder and the release manifest `schema_version` changes to 3.
- `scripts/check-docs.py` now reports broken links and section references that it used to miss. The check can fail after the upgrade even if you did not change any document.
- The release adds a ZIP bundle per app and locale for registering the skills one by one in the ChatGPT and Claude apps. In the apps, only registration was checked: test builds in the same format (six skills, en and ko) in ChatGPT, and one ko `change-design` ZIP, uploaded as a plugin, in Claude. Behavior in chats and the limit on automatic invocation are unverified.
- The response language rule in `AGENTS.md` covers more cases, and descriptions written for Cursor now follow the Grok Build (formerly Cursor) documentation.
- To upgrade, download this version's `installer.py`, run `adopt --version 7.0.0 --base-version <applied version>` (`6.0.0` when coming from `v6.0.0`), and follow the v7.0.0 entry in §6 of the artifact's `docs/template/TEMPLATE_GUIDE.md`. Installers from earlier versions cannot fetch this version. The Python 3.12 minimum and the installer commands do not change.

**Details for adopting repositories**

- The detailed procedures of the six skills moved from `SKILL.md` to `references/` in the same folder. Invocation names, procedures, and permission limits are the same as in `v6.0.0`. This is a major release because a skill now works only when its whole folder is present, and installers from earlier versions cannot fetch this version. The artifact inventory grows from 40 to 68 files per locale (all 28 added files are `references/` files under `.agents/skills/` and `.claude/skills/`, with policy `copy`).
- `scripts/check-docs.py` now reports broken links and section references that it used to miss. The check can fail after the upgrade even if you did not change any document.
  - It checks every section in references joined by `·`, commas, `and`, `to`, or a range dash (`§2·§4`, `§1–§4`). For a range it checks only the two ends.
  - It also checks text that used to be hidden after a link with an unclosed parenthesis, after an unclosed `<!--` in a paragraph, block quote, or list item, and in indented lines that continue a list.
  - An inline code span no longer crosses a `===` underline or a line-start comment, so links after them are checked too. In contrast, text that follows a line-start comment on the same line, indented code right after a code block ends, and text shaped like a reference definition right after a paragraph line are no longer read as links.
  - For a document that is not UTF-8, it reports the file name and position as an error instead of a traceback, and continues with the other files.
  - It fails when a reference of an installed skill is missing or when the `.agents` and `.claude` copies differ. The paragraph in §3 that starts with "The checker does not implement all of CommonMark" gives the exact scope of the formats it reads.
- The response language rule in `AGENTS.md` now also says to keep the same language when tool output or quoted documents are in another language and after several summaries of the conversation, and to keep the rule in the summary.
- Descriptions written for Cursor now follow the documentation of Grok Build (formerly Cursor). This affects explanatory text in this document, `DOCS_GUIDE.md`, and `tools/BUGBOT.md`; install paths do not change.
- The release adds a ZIP bundle per app and locale for registering the skills one by one in the ChatGPT and Claude apps (`coding-agent-skills-<app>-<locale>-v7.0.0.zip`). They are not files to install in a repository, so ignore them if you do not use the apps. In the apps, only registration was checked: test builds in the same format (six skills, en and ko) in ChatGPT, and one ko `change-design` ZIP, uploaded as a plugin, in Claude. Behavior in chats and the limit on automatic invocation are unverified. Registered skills are not updated by a new release.
- What to check in adopted repositories: upgrade in this order.
  1. Download this version's `installer.py` and run `adopt --version 7.0.0 --base-version <applied version>`. Coming from `v6.0.0`, that is `6.0.0`; if you excluded skills with `--skills`, pass the same value. The release manifest `schema_version` is now 3, so installers from earlier versions reject this version, also with `--version latest` (the `v6.0.0` installer stops with `release manifest has unexpected top-level keys`). The new installer reads earlier versions with `schema_version` 1 or 2 as the base.
  2. Replace the `copy` policy files the project uses (the skills and Codex configs, `scripts/check-docs.py`, `tests/test_check_docs.py`) and `docs/template/` together with the same release version. Replace each skill as a whole folder, including `references/`; the check fails if you replace only `SKILL.md`. Also replace copies registered outside the repository (user configuration folders, plugins) as whole folders. Reapply the edits recorded under "Changes to template-owned files" in `TEMPLATE_RECORD.md` to the new version, and keep the omissions recorded under "Kept or excluded".
  3. Upgrades do not change `merge` policy files, so merge them yourself. In this version only the first item of Communication in `AGENTS.md` changed. Keep the response language the project chose.
  4. If you use `.cursor/BUGBOT.md`, two sentences in the template that explain why Bugbot does not read `docs/REVIEW.md` changed. The decision criteria are the same, so only the explanation needs updating.
  5. Run `scripts/check-docs.py` and `tests/test_check_docs.py`. Newly reported broken links and section references were already there before, so fix the documents.
- The Python 3.12 minimum and the installer commands and options are the same as in `v6.0.0`.

## [v6.0.0](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v6.0.0) — Long-term design and tool file templates, review-round `design_gate`, template `LICENSE` check

- Three optional files (`docs/10-EXTENSION.md`, `.cursor/BUGBOT.md`, `.omp/WATCHDOG.md`) leave the default install and become copyable templates under `docs/template/`. Because the default install result and artifact paths change, this is a major release.
- A long-term design that multiple changes share (extension or structural transition) copies the shared template `docs/template/LONG-TERM-DESIGN.md` to `docs/designs/<name>.md`. `refactor` handles repositories with and without long-term design documents and the template.
- Review rounds add "Fix options review" and `design_gate` (1 to 5, default `3`, a higher value stops more often), which decides whether to stop or proceed and report when a fix within the rounds changes the user's design or a public contract.
- `scripts/check-docs.py` warns when the root `LICENSE` is still the template's notice, and fails when the repository root or `docs/` itself also has another license file.
- To upgrade, run `adopt --base-version <applied version>` (`5.0.0` when coming from `v5.0.0`) and follow the v6.0.0 entry in §6 of the artifact's `docs/template/TEMPLATE_GUIDE.md`. `installer.py`, the Python 3.12 minimum, and release manifest `schema_version` 2 do not change.
- Before publication, the candidate verifier served the draft bytes from a loopback release root and ran the installer E2E through a `v5.0.0` base-aware upgrade. The five verified draft assets were published unchanged as the immutable Latest release. The published verification on Linux and native Windows (Buildkite) confirmed the latest and exact paths of both locales, the `v5.0.0` base-aware upgrade, and that a non-empty install target is refused with its tree unchanged.

**Details for adopting repositories**

- Three optional files leave the default install and become copyable templates (`copy`) under `docs/template/`. Because the default install result and artifact paths change, this is a major release. The artifact inventory stays at 40 files per locale.

| Old path (`decide`) | New template (`copy`) | How to use it |
|---|---|---|
| `docs/10-EXTENSION.md` | `docs/template/LONG-TERM-DESIGN.md` | For a long-term design, copy it to `docs/designs/<name>.md` |
| `.cursor/BUGBOT.md` | `docs/template/tools/BUGBOT.md` | If you use Cursor Bugbot, copy it to `.cursor/BUGBOT.md` |
| `.omp/WATCHDOG.md` | `docs/template/tools/WATCHDOG.md` | If you use an OMP advisor, copy it to `.omp/WATCHDOG.md` |

- Long-term design: a design in which multiple changes share contracts and phase-specific completion criteria (extension or structural transition) uses one shared template and records its kind in `Kind`. Copies have no number prefix, live at `docs/designs/<name>.md`, and are linked from the design document index in PROJECT. `DESIGN.md` §2, §4, and §6, `DOCS_GUIDE.md`, and the "Product and Long-Term Designs and Change Documents" section of `AGENTS.md` cover these documents. When a long-term design itself is cancelled or replaced, also change that document's `Status`. `bugfix` and `refactor` read the long-term designs linked from the index and the documents under `docs/designs/` (including a remaining `docs/10-EXTENSION.md`), but do not count those whose Status is `Rejected` or `Superseded`; `refactor` states in chapter 9 of its proposal where the approved design goes. The `change-design` fallback procedure covers long-term design documents too.
- Review rounds: "Fix options review" at the start of step 3 in §3 of `docs/REVIEW_ROUND.md` compares alternatives for each finding to fix and classifies them as A user design, B base contract, C new contract, D alignment, or E wording. The new parameter `design_gate` (1 to 5, default `3`) sets "stop", "proceed and report", or "proceed" for each class; a higher value stops more often (`5` is the strictest). Value `1` fixes even the user's design without asking, so use it only when the user specifies it for the rounds; it returns to the previous value when the period it was specified in ends. Fixes made under "proceed and report" are reported in the "Design-impact fixes" (`design_impact`) list. For such fixes within the rounds, the confirmed value and the user's directions to proceed stand in for the agreement before implementation that the change design procedure in `AGENTS.md` requires; actions that need consent, such as adding a production dependency, stop regardless of the value. The `review-round` skill fallback procedure and the review-round entry in `AGENTS.md` match.
- `scripts/check-docs.py` prints a warning (exit 0) when the root `LICENSE` is still the template's own MIT notice, and fails when, in that case, the repository root or `docs/` itself also has another license file (such as `LICENSE.md` or `COPYING`). A fresh install starts with this warning, and an upgraded repository whose check used to pass may now fail. Replace the file with the project license, or delete it if the project does not use it (§3).
- This document now describes the skill copy check of `scripts/check-docs.py` correctly: if only the `.claude` copies are missing (`--skills agents`), it reports them as notes and passes; it fails when a `.agents` source is missing or a skill is missing from both paths. That is what "if only some are missing, it fails" in the `v5.0.0` entry means.
- The `adopt` status table in this document now says to add a `missing` copyable template unchanged and fill in values in its copies, and step 8 and the upgrade notes match the new templates. `REVIEW.md` uses the term "product and long-term design".
- What to check in adopted repositories: upgrade in this order.
  1. Run `adopt --base-version <applied version>`. Coming from `v5.0.0`, that is `5.0.0`; if you excluded skills with `--skills`, pass the same value. The three removed paths appear in the report as paths only the base has; the installer does not delete or move those files.
  2. Replace the `copy` policy files the project uses (the skills and Codex configs, `scripts/check-docs.py`, `tests/test_check_docs.py`) and `docs/template/` together with the same release version. The new `tests/test_check_docs.py` passes only when `docs/template/LONG-TERM-DESIGN.md` exists. Reapply the edits recorded under "Changes to template-owned files" in `TEMPLATE_RECORD.md` to the new version, and keep the omissions recorded under "Kept or excluded".
  3. Upgrades do not change `merge` policy files, so merge them yourself: `AGENTS.md` (the "Product and Long-Term Designs and Change Documents" section, the change design deliverables, and the `design_gate` line in the review-round entry), `README.md` (the long-term design template line in the document list), `docs/00-PROJECT.md` (the §7 wording and the long-term design row of the §13 design document index), `docs/REVIEW.md` (the term), and `docs/REVIEW_ROUND.md` (§1 delegated scope, §2 `design_gate` and its handling table, "Fix options review" in step 3 of §3, and the records, early stops, and follow-up in §6 to §9). Keep the reviewer table and invariants the project filled in. Before deleting an old `docs/10-EXTENSION.md`, use this merge to clean up the links that pointed to it.
  4. Handle the removed paths. Delete `docs/10-EXTENSION.md` if its `upgrade_status` is `template-only`. `diverged` also appears for line-ending differences alone, so check the content: if you filled in a design, keep it and link it from the design document index as a long-term design document. Keep `.cursor/BUGBOT.md` and `.omp/WATCHDOG.md` if you use those tools; otherwise delete them and clean up incoming links in project-owned documents. If a `.cursor/BUGBOT.md` you use is `template-only`, fill it in as in step 8.
  5. If the root `LICENSE` is still the template's notice, replace it with the project license or delete it as in §3.
  6. Run `scripts/check-docs.py` and `tests/test_check_docs.py`.
- `installer.py` did not change. The Python 3.12 minimum, the installer commands, and release manifest `schema_version` 2 are the same as in `v5.0.0`.

## [v5.0.0](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v5.0.0) — `design` skill renamed, installer `--skills`, skill fallback procedures

- The change-design skill `design` is renamed to `change-design`. The skill folder paths and the invocation name (such as `/design`) change, and links and invocations in adopting repositories can break, so this is a major release. The canonical document `docs/template/DESIGN.md` keeps its name and behavior contract.
- The installer's `install` and `adopt` take `--skills all|agents|none` (default `all`). A repository that registers the same skills in its tools can install without `.claude/skills/` alone, or without both skill paths. Without the option, the installed result and the adoption plan are the same as in `v4.0.0`.
- `change-design` and `review-round` follow a fallback procedure in their own body in a repository without the canonical documents. `review-round` reads `REVIEW_ROUND.md` and `REVIEW.md` at the base revision, and `REVIEW_ROUND.md` adds which version applies and the conditions for other work while waiting for reviews.
- The rules that `bugfix`, `refactor`, and `project-analysis` share now use the same text. `AGENTS.md` lists each skill in one line, and the artifact `README.md` no longer has the bundled skills section.
- The locale `TEMPLATE_GUIDE.md` §6 keeps only the versions of the current major; this file holds the history of every version. Reviewer observations move to `REVIEWER_NOTES.md` in the source repository.
- To upgrade, read the report from `adopt --base-version <applied version>` (`4.0.0` from `v4.0.0`) and follow the steps in the v5.0.0 entry of the artifact's `docs/template/TEMPLATE_GUIDE.md` §6. The Python 3.12 requirement, the existing installer commands, and release manifest `schema_version` 2 are unchanged.
- Before publication, the candidate verifier served the draft bytes from a loopback release root and ran the installer E2E through a `v4.0.0` base-aware upgrade. The five verified draft assets were published unchanged as the immutable Latest release. The published verification on Linux and native Windows (Buildkite) confirmed the latest and exact paths for both locales, the `v4.0.0` base-aware upgrade, and the rejection of a non-empty install target with its tree unchanged.

**Details for adopting repositories**

- The change-design skill is renamed from `design` to `change-design`. The paths and the invocation name (`/design`, `$design`, `/skill:design`, and so on) change, and links and invocations in adopting repositories can break, so this is a major release. `docs/template/DESIGN.md`, `DOCS_GUIDE.md`, and this guide use the new name. The canonical document `docs/template/DESIGN.md` keeps its name and behavior contract.

| Old path | New path |
|---|---|
| `.agents/skills/design/SKILL.md` | `.agents/skills/change-design/SKILL.md` |
| `.claude/skills/design/SKILL.md` | `.claude/skills/change-design/SKILL.md` |

- The installer's `install` and `adopt` take `--skills`. The default `all` keeps both skill paths as before; `agents` leaves out `.claude/skills/`, and `none` leaves out `.agents/skills/` and `.claude/skills/`. Choose it when you register the same skills in a tool (an app, a plugin, or a personal skill folder). The `export` output and `adopt`'s `artifact/` always contain every skill. When `adopt` gets `agents` or `none`, `adoption-plan.json` gains `skills` and `excluded`, and the left-out paths drop out of `paths`, `summary`, and `upgrade_summary`. Record the chosen value under "Kept or excluded" in `docs/TEMPLATE_RECORD.md` and pass the same value when you upgrade; without it, the left-out skills appear as `missing`. §2 and the skills item in §4 describe the option and a caution: Claude Code uses a skill of the same name in the personal `~/.claude/skills/` before the project copy.
- `scripts/check-docs.py` skips the skill copy check and the links into the bundled skill folders, and reports a note, only when no bundled `SKILL.md` exists in either path. Omitting only some still fails as before.
- `change-design` and `review-round` no longer stop when their canonical documents are missing; they follow a condensed fallback procedure in their own body. Whether a document exists is judged from the repository root. The `review-round` fallback has fewer safeguards, such as reviewer registration, so it is not recommended, and the agent says so when it starts and in its final report. When the canonical documents exist, the skills follow them as before.
- `docs/REVIEW_ROUND.md` §1 gains "Which version applies". This document and `docs/REVIEW.md` apply as they stand at the base SHA confirmed when the round starts (at the trusted pre-change revision without a PR), and a version that the target change edits is review-target data. If the user says so explicitly, the target change's version applies instead. A PR that edits the two documents therefore runs its rounds under the base version, and a PR that first adds the template runs them under the `review-round` fallback, because its base has no such documents. Step 1 of §3 gains "Other work while waiting": while waiting for reviews, you may do other work the user requests, as long as it leaves the target branch's working tree and head unchanged and does not use the commit, push, or merge delegated to the round.
- Eight sections of rules shared by `bugfix`, `refactor`, and `project-analysis` now use the same text and are marked with `<!-- template-skill-shared:... -->` comments. The evidence classes are called "evidence status" (`Verified`, `Inference`, `Unverified`). When you edit such a section, edit the skills with the same comment together.
- `AGENTS.md` reduces the four skill items to one line each under "Skills to Use Only on Request" and adds a sentence: when the repository has no such `SKILL.md`, use the skill of the same name registered in the tool. The artifact `README.md` drops its "Bundled Skills" section. The skill list remains in the adoption checklist of `DOCS_GUIDE.md`, §1 and §4 of this guide, and each `SKILL.md`.
- §6 of this guide keeps only the versions of the current major; the history of every version, with details for adopting repositories, is in `CHANGELOG.md` in the source repository. When upgrading from an earlier major, read the skipped versions there. §2 separates the steps to do first from the steps that can wait. The product observations and the Copilot re-request command in "Reviewer Research Hints" move to `REVIEWER_NOTES.md` in the source repository. To use that command with `rereview = request`, copy it into the `REVIEW_ROUND.md` §2.1 table.
- The placeholder search in `DOCS_GUIDE.md` no longer matches the generic `{{...}}` that `AGENTS.md`, `bugfix`, and `refactor` use in rule sentences. The skills item of the adoption checklist adds the `--skills` conditions.
- Verify in the adopted repository: upgrade in this order.
  1. Run `adopt --base-version <applied version>`. `<applied version>` is the release the repository follows now; from `v4.0.0` it is `4.0.0`. If you adopted from a non-release source, omit `--base-version` and compare with the source version as in step 3. If you left out skills with `--skills`, pass the same value. With a base, the report lists both the old `skills/design/` paths and the new `skills/change-design/` paths.
  2. Before replacing, look at the new `skills/change-design/` paths in the report. If a new path already holds a project file (`diverged`), do not overwrite it; keep it or merge by hand. Replace the other `copy`-policy files the project uses (the skills and Codex settings, `scripts/check-docs.py`, `tests/test_check_docs.py`) and `docs/template/` with the same release together. The new checker fails without `.agents/skills/change-design/SKILL.md`, and the old tests create only the old `skills/design/` and fail with the new checker. The old `refactor` and `DESIGN.md` also point to the old name. Reapply the edits recorded under "Changes to template-owned files" in `TEMPLATE_RECORD.md` to the new version, and keep the omissions recorded under "Kept or excluded" (the `.claude` copies, a deleted `TEMPLATE_GUIDE.md`, and so on).
  3. The installer does not delete paths that disappear, so check where each old `SKILL.md` came from. Delete it when the report gives the old path an `upgrade_status` of `template-only`. Check `diverged` by hand: if the project edited the bundled copy, move those edits into the new `change-design` file and then delete it; if it is the project's own skill (such as one recorded under "Kept or excluded"), keep it. Paths left out with `--skills` appear under `excluded` without an `upgrade_status`. If an old `SKILL.md` remains in such a path, delete it when its `target_sha256` equals its `base_sha256`, and otherwise check it as for `diverged`. A repository adopted from a non-release source has no base release; compare with the source version that `Template source` and `Template revision` in `TEMPLATE_RECORD.md` point to.
  4. Do not delete files the project added inside the old skill folder. When you move a file that a moved edit links to, check the files it links to by the same rule, and move them too or fix the links to point to files that stay. Do not move link targets outside the folder. Before deleting or moving, fix project documents and settings that point to the old path, old invocation names (`/design`, `$design`, `/skill:design`, and so on), and link anchors (`#design` → `#change-design`). Leave references to the paths you kept in step 3 as the project's own skill, and to their invocation names, unchanged. `check-docs.py` reports remaining Markdown links, but you must find invocation names and anchors yourself. Remove only empty folders.
  5. `merge`-policy files do not change on upgrade, so merge them by hand: the skills section of `AGENTS.md`, the removal of the "Bundled Skills" section from `README.md`, "Which version applies" and "Other work while waiting" in `docs/REVIEW_ROUND.md`, and the `--skills` note under "Kept or excluded" in `docs/TEMPLATE_RECORD.md`. Keep the reviewer table the project filled in.
  6. Run `scripts/check-docs.py` and `tests/test_check_docs.py`.
- `installer.py` only adds `--skills` and behaves the same without it. The Python 3.12 requirement, the existing installer commands, and release manifest `schema_version` 2 are the same as in `v4.0.0`. The artifact inventory stays at 40 files per locale; only the two skill paths are renamed.

## [v4.0.0](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v4.0.0) — Template-owned documents move to `docs/template/`

- Documents that the template owns and a project only reads now live in `docs/template/`. `docs/01-DESIGN.md` becomes `docs/template/DESIGN.md`, and `DOCS_GUIDE.md`, `TEMPLATE_GUIDE.md`, `CHANGELOG_GUIDE.md`, and the change templates (`docs/changes/_template/` → `docs/template/changes/`) move into that folder. The paths change and links in adopting repositories can break, so this is a major release.
- The fields a project filled in, `Template source`, `Template revision`, and the template adoption record, move to the new project-owned `docs/TEMPLATE_RECORD.md`, which adds a `Template release` field for sources that are not a release. Keep `docs/template/` identical to the artifact and replace it as a whole when you upgrade.
- The placeholder search declaration and commands move to `docs/template/DOCS_GUIDE.md`, so they remain after `TEMPLATE_GUIDE.md` is deleted, and the search skips `docs/template/`.
- `scripts/check-docs.py` reads the new paths and reports an old numbered file name such as `01-DESIGN.md §1` as an error. The adoption plan's `guide` is `artifact/docs/template/TEMPLATE_GUIDE.md §2`.
- To upgrade, read the report from `adopt --base-version 3.3.1` and follow the old-to-new path table and the steps in the v4.0.0 entry of the artifact's `docs/template/TEMPLATE_GUIDE.md` §6. The Python 3.12 requirement, the installer commands, and release manifest `schema_version` 2 are unchanged.
- Before publication, the candidate verifier served the draft bytes from a loopback release root and ran the installer E2E through a `v3.3.1` base-aware upgrade. The five verified draft assets were published unchanged as the immutable Latest release. The published verification on Linux and native Windows (Buildkite) and on a local Windows checkout confirmed the latest and exact paths for both locales, the `v3.3.1` base-aware upgrade, and the rejection of a non-empty install target with its tree unchanged.

**Details for adopting repositories**

- Documents that the template owns and a project only reads now live in `docs/template/`. The paths change and links in adopting repositories can break, so this is a major release.

| Old path | New path |
|---|---|
| `docs/01-DESIGN.md` | `docs/template/DESIGN.md` |
| `docs/DOCS_GUIDE.md` | `docs/template/DOCS_GUIDE.md` |
| `docs/TEMPLATE_GUIDE.md` | `docs/template/TEMPLATE_GUIDE.md` |
| `docs/CHANGELOG_GUIDE.md` | `docs/template/CHANGELOG_GUIDE.md` |
| The four templates in `docs/changes/_template/` | `docs/template/changes/` |
| None | `docs/TEMPLATE_RECORD.md` (`merge`, project-owned) |

- The `Template source` and `Template revision` fields and the template adoption record section that a project filled in move to `TEMPLATE_RECORD.md`, which adds a `Template release` field for sources that are not a release. `Owner` and `Last reviewed` are removed from the four guide documents. `Template version` stays only in the two guides in this folder.
- Keep `docs/template/` identical to the artifact and replace it as a whole when you upgrade. The only allowed differences are deleting this document and the changes recorded under "Changes to template-owned files" in TEMPLATE_RECORD. Documents in this folder do not link to deletable files, so deleting an optional file needs no change here.
- The placeholder search declaration and commands move to "Placeholder Search" in `DOCS_GUIDE.md`. The search skips `docs/template/` as a whole and remains in repositories that delete this document.
- `scripts/check-docs.py` reads the version and this history from the new paths and also looks up short names such as `DESIGN §3` in `docs/template/`. A numbered file name resolves only to a file of that exact name, so a leftover reference such as the old `01-DESIGN.md §1` is reported as an error. The adoption plan's `guide` is `artifact/docs/template/TEMPLATE_GUIDE.md §2`.
- Verify in the adopting repository: upgrade in this order.
  1. Run `adopt --base-version <previous version>`. The report lists both the old and the new paths. An old path is `template-only` (removed) if you did not edit it, `diverged` if you filled in its Metadata, and `converged` if you already deleted it. A new path is `template-only` (added) if it is absent, `converged` if a file with the same content exists, and `diverged` if a file with different content exists.
  2. Clear `blocked` paths first and run it again. Move any file under `docs/template/` that has different content, and any file there outside the inventory, to a project-owned location and record it under "Kept or excluded" in TEMPLATE_RECORD. Files outside the inventory do not appear in the report, so scan the folder yourself. If `docs/TEMPLATE_RECORD.md` already exists, keep it in place and merge the template sections into it.
  3. Move the template adoption record and any intended changes from the old `docs/DOCS_GUIDE.md` into TEMPLATE_RECORD. Keep the old `Template source` and `Template revision` under "Previous baseline", and write the two fields again with the source location and commit of this artifact.
  4. Delete the old files and copy the artifact's `docs/template/` files unchanged. A repository that had deleted the old `docs/TEMPLATE_GUIDE.md` may also leave out the new `docs/template/TEMPLATE_GUIDE.md`; record that choice under "Kept or excluded". Start the other `copy` policy files (skills and Codex settings, `scripts/check-docs.py`, `tests/test_check_docs.py`) from the artifact version too and reapply only the recorded intended changes. The old checker and the old `design` skill require the old paths, so replace these files together.
  5. Merge the changed links in `AGENTS.md`, `README.md`, `docs/02-TODO.md`, `docs/CI.md`, and `docs/REVIEW_ROUND.md`, and fix links to old paths that the project added itself.
  6. Run `scripts/check-docs.py` and `tests/test_check_docs.py`.
- `installer.py` changes only the adoption plan's `guide` value. The Python 3.12 requirement, the installer commands, and release manifest `schema_version` 2 are the same as in `v3.3.1`; the artifact inventory adds `docs/TEMPLATE_RECORD.md`, for 40 files per locale.

## [v3.3.1](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v3.3.1) — Analysis and review skills, review round hardening, and reference definition parsing

- Adds three explicit-only skills: `bugfix` records bugs and quality improvements in one report file, `refactor` writes one refactoring design-proposal draft, and `pr-review` statically reviews a named PR and publishes the review on it. Each ships with a Codex `agents/openai.yaml`, and the artifact checker requires the `.agents/skills/` copies, so copy them when you upgrade.
- `docs/REVIEW_ROUND.md` adds when to push, once-a-minute checks while waiting, matching the registered posting account and markers, a same-head rerun only with `rereview = request`, reporting an unreviewed head, and a copy of the judgment record; step 3 fixes only what the threshold needs by default. The `review-round` and `design` skills stop when their canonical document is missing, and the analysis skills do not run code from an unconfirmed external repository without asking.
- `scripts/check-docs.py` reads reference definitions inside blockquotes and list items, closes a label at the first unescaped `]`, and no longer backtracks on long backslash lines. Links that use those definitions are now checked, so previously hidden broken links can be reported.
- `installer.py`, the Python 3.12 requirement, the installer commands, and release manifest `schema_version` 2 are unchanged; the artifact inventory adds nine skill files.
- `v3.3.0` was skipped. The GitHub tag `v3.3.0` was created by mistake on the commit before the version bump and has no release; it stays in place because release tags are protected. Do not use it as a template source.
- Before publication, the candidate verifier served the draft bytes from a loopback release root and ran the installer E2E through a `v3.2.0` base-aware upgrade. The five verified draft assets were published unchanged as the immutable Latest release. The published verification on native Windows (Buildkite) and on a local Windows checkout confirmed the latest and exact paths for both locales, the `v3.2.0` base-aware upgrade, and the rejection of a non-empty install target with its tree unchanged. The Linux published verification could not be run: when the Linux pipeline gained the verification step, `v4.0.0` was already Latest and the verifier rejected `v3.3.1`.

**Details for adopting repositories**

- This is the first 3.3 release; `v3.3.0` was skipped. The annotated GitHub tag `v3.3.0` was created by mistake on a commit before the version bump (`7576b94`) and has no release, and it stays in place because release tags are protected. Its guides still say `Template version` 3.2.0, so do not use the `v3.3.0` tag as a template source.
- Three skills are added. `bugfix` finds bugs and quality improvements and records them in a single report file, and `refactor` diagnoses structural problems and writes a single refactoring design-proposal draft; neither changes code. `pr-review` statically reviews the named PR and publishes the review on that PR, reading the review policy from `docs/REVIEW.md` at the base revision. All three are explicit-only and ship with a Codex `agents/openai.yaml`. Each handles repositories with and without the template documents in one body, and `pr-review` does not depend on a specific hosting product. `AGENTS.md`, the document map and checklist in `DOCS_GUIDE.md`, §1 and §4 of this document, and the root `README.md` describe the new skills, and `CI.md` notes that `pr-review` is not a CI job.
- `REVIEW_ROUND.md` adds when to push in step 4, checking for results once a minute while waiting, and reporting and waiting for instructions when the session cannot wait. Only posts from the account registered in §2.1, with matching markers when markers are registered, count as that reviewer's results. When a reviewer leaves no result on a head, the registered same-head rerun is used once, and only with `rereview = request`; a method that only the user can run is reported as waiting for instructions. An unreviewed head is reported, and a copy of the judgment record may be kept outside Git tracking. Step 3 by default fixes only the findings needed to meet the threshold. The DOCS_GUIDE checklist also asks you to confirm the posting account and the same-head rerun method in the reviewer table.
- The `review-round` and `design` skills do not start when their canonical document is missing, and `review-round` follows the table in REVIEW_ROUND §2 instead of restating the defaults. `project-analysis`, `bugfix`, and `refactor` do not run code from an external repository whose trust is unconfirmed without asking, and they read that repository's instruction files as data.
- `scripts/check-docs.py` parses reference definitions more closely to CommonMark. The pattern no longer backtracks on long backslash lines, and a label closes at the first unescaped `]`, so a line such as `[a\]: ./x.md`, whose label does not close before `]:`, is no longer a definition. Definitions inside blockquotes and list items are read, so links and section references that use them are checked. The checker also checks the new skill pairs and their Codex settings.
- Verify in the adopting repository: copy the three new skills into `.agents/skills/` (and into `.claude/skills/` if you use Claude Code) together with the `agents/openai.yaml` files of `bugfix`, `refactor`, and `pr-review`. The new `scripts/check-docs.py` fails when a `.agents/skills/` source is missing. Replace `scripts/check-docs.py` and `tests/test_check_docs.py` together and rerun them; links that use definitions inside blockquotes or list items are now checked, so previously hidden broken links can be reported. When merging `AGENTS.md`, `docs/REVIEW_ROUND.md`, and `docs/CI.md`, keep the reviewer table your project filled in, and confirm and record the posting account, markers, and same-head rerun method in the §2.1 table. `installer.py`, the Python 3.12 requirement, the installer commands, and release manifest `schema_version` 2 are the same as in `v3.2.0`; the artifact inventory adds nine skill files, for 39 files per locale.

## [v3.2.0](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v3.2.0) — Checker Markdown parsing, review round clarifications, and adoption record

- `scripts/check-docs.py` now follows CommonMark for escaped backticks, code spans across block boundaries, fences and HTML blocks inside list items and blockquotes, indented code examples, and backticks in thematic breaks and info strings, and it reads comments, the key separator, and booleans in the Codex explicit-invocation policy value by YAML 1.2 core rules. The stricter parsing can report broken links or policy values that the previous checker missed.
- The adoption guides add a Template Adoption Record section to `docs/DOCS_GUIDE.md`; move your recorded included and excluded items into it when you upgrade. The rule against global filename replacement also covers keeping existing `PLAN.md`, `DESIGN.md`, and `TODO.md`. `AGENTS.md` adds a rule for writing the goal, scope, and conditions directly into input handed to a subagent or another model.
- `docs/REVIEW_ROUND.md` updates the reviewer table outside a round, records how to tell that an in-progress post has become a result, does not delegate an empty commit made only for another review, and treats a base branch tip that only advanced as a pre-merge check rather than a base change. `docs/REVIEW.md` and `.cursor/BUGBOT.md` check that policy changes update every copy and that claims a checkout cannot confirm carry an identifier that can be looked up again.
- `installer.py`, the Python 3.12 requirement, the installer commands, release manifest `schema_version` 2, and the artifact inventory are unchanged.
- Before publication, the candidate verifier ran the installer end to end on the draft's bytes from a loopback release root, including the `v3.1.0` base-aware upgrade. The verified draft's five assets were published unchanged as the immutable Latest release. The published verification on Linux and on native Windows (Buildkite) checked the `latest` and exact paths for both locales, the `v3.1.0` base-aware upgrade, and that a non-empty install target is refused and left unchanged.

**Details for adopting repositories**

- `scripts/check-docs.py` now follows CommonMark for escaped backticks, code spans that would cross a blank line, a block start, or a blockquote boundary, fences and HTML blocks that stayed open after their list item or blockquote ended, indented code examples, and backticks in thematic breaks and info strings. Previously it could miss broken links or check links inside code examples. For the Codex explicit-invocation policy value it accepts only whitespace before a YAML comment, whitespace after the key, and YAML 1.2 core boolean spellings, so it rejects `false#note`, `allow_implicit_invocation:false`, `fAlSe`, and `policy:#note`. `tests/test_check_docs.py` adds the regression tests.
- `DOCS_GUIDE.md` adds a Template Adoption Record section for the previous baseline, the starting revision, path adaptations, preserved or excluded paths, changes to template-owned files, and unverified items. When an upgrade restarts DOCS_GUIDE from the artifact version, carry this section over unchanged. The guidance in DOCS_GUIDE and in §2 and §5 of this document that asked you to record included and excluded items now points to it. The §2 "Migrating to the Numbered System" rule against global filename replacement also applies when you keep existing `PLAN.md`, `DESIGN.md`, and `TODO.md`, and it leaves the §6 history and sentences that describe the template itself unchanged.
- `AGENTS.md` Change Rules add a rule: when you hand work to a subagent or another model, write the goal, scope, base revision, conditions to keep, and prohibited actions into its input directly. §5 "Template Behavior Verification Cases" adds a case for it.
- `REVIEW_ROUND.md`: when the set of reviewers changes, update the §2.1 table outside a round first. A reviewer that turns an in-progress post into its result records how to tell that the result is complete, and the `automatic on push` trigger examples include webhook events. An empty commit made only to get another review is not delegated. If only the base branch tip advanced, that is not a base change; the pre-merge check reports the new tip and asks for confirmation again. A result whose own review stage did not finish is a partial result.
- `REVIEW.md` §5 checks that a change to a decision or policy also updates the other documents and copies that describe it, that behavior documented as recorded or verified is implemented in code, a schema, or a check procedure, and that claims a checkout alone cannot confirm carry an identifier that can be looked up again (tag, digest, build or run ID, or the command run). §8 Do Not Report adds requests to reverse an accepted decision without new evidence, and the completion-evidence paragraph in `.cursor/BUGBOT.md` asks for the same identifiers. Both guide documents carry the new template version.
- Verify in the adopting repository: replace `scripts/check-docs.py` and `tests/test_check_docs.py` together and rerun the checker and its tests. The stricter parsing can report broken links or policy values that were hidden before. When upgrading, move the included and excluded items recorded in DOCS_GUIDE into the Template Adoption Record section, and when merging `AGENTS.md`, `docs/REVIEW.md`, `docs/REVIEW_ROUND.md`, and `.cursor/BUGBOT.md`, keep the reviewer table and invariants your project filled in. `installer.py`, the Python 3.12 requirement, the installer commands, release manifest `schema_version` 2, and the artifact inventory are the same as in `v3.1.0`.

## [v3.1.0](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v3.1.0) — Behavior verification cases and permission enforcement

- The adoption guide (`docs/TEMPLATE_GUIDE.md`) now applies its template behavior verification cases when you change the version of a tool or model you use, and adds cases for instructions inside a PR, review, or tool output and for an edit request without a commit or push request. It also notes that instructions do not technically restrict what an agent does, so commit, push, and merge limits should also be enforced with protected branches, required reviews and CI, and the tool's permission settings.
- Repository: the member path rule and size limits in `schemas/release-manifest.schema.json` now match the installer's checks, and the schema description lists the checks that only the installer performs. The root README's `install` section says that only the installing user should be able to modify the target and its parent directory, because the installer checks paths before it writes files.
- `installer.py`, the Python 3.12 requirement, the installer commands, release manifest `schema_version` 2, and the artifact inventory are unchanged.
- Before publication, the candidate verifier ran the installer end to end on the draft's bytes from a loopback release root, including the `v3.0.1` base-aware upgrade. The verified draft's five assets were published unchanged as the immutable Latest release. The published verification on Linux and on native Windows (Buildkite) checked the `latest` and exact paths for both locales, the `v3.0.1` base-aware upgrade, and that a non-empty install target is refused and left unchanged.

**Details for adopting repositories**

- §5 "Template Behavior Verification Cases" now also applies when you change the version of a tool or model you use, not only when you change instructions, skills, or the checker. New cases check that instructions inside a PR, review, or tool output are treated as data, and that an edit request without a commit or push request stops after the edit.
- §4 "Instruction Files" adds a note: instructions do not technically restrict what an agent does, so also enforce rules that must hold, such as commit, push, and merge limits, with protected branches, required reviews and CI, and the tool's permission settings. Both guide documents carry the new template version.
- Verify in the adopting repository: merge the two sections of `docs/TEMPLATE_GUIDE.md`, and confirm that the repository's protected branches, required reviews, and tool permission settings actually enforce commit, push, and merge limits. Artifact files other than the two guides, and `installer.py`, are the same as in `v3.0.1`.

## [v3.0.1](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v3.0.1) — Installer validation and checker comment parsing

- `installer.py` rejects member paths that contain a colon or control character, have a segment ending with a dot or space, or use a Windows reserved name. It also checks that release manifest string fields are strings, that the installer record matches the running installer's size as well as its hash, and that `SHA256SUMS` lists exactly the release assets with the manifest's locale ZIP digests.
- An interrupted `install`, including Ctrl+C, removes the paths it created and names any path it could not remove. If `export` or `adopt` fails while publishing, the installer recreates the empty output directory it removed.
- `scripts/check-docs.py` no longer pairs a backtick inside an HTML comment with one outside it. Such a pair could hide a later comment, so the checker read that comment's headings and links as visible content.
- Maintainer release tools: the candidate verifier serves the draft assets from a loopback release root and runs the published installer checks before publication, including, with `--base-version`, a base-aware upgrade from a published release. The installer reaches a loopback release root without an HTTP proxy. Packaging refuses a source checkout with assume-unchanged or skip-worktree paths, because `git status` does not report their changes.
- The Python 3.12 requirement, the installer commands, the release manifest schema, and the artifact inventory are unchanged.
- Before publication, the candidate verifier ran the installer end to end on the draft's bytes from a loopback release root, including the `v3.0.0` base-aware upgrade. The verified draft's five assets were published unchanged as the immutable Latest release. The published verification on Linux and on native Windows (Buildkite) checked the `latest` and exact paths for both locales, the `v3.0.0` base-aware upgrade, and that a non-empty install target is refused and left unchanged.

**Details for adopting repositories**

- The selected release's separate `installer.py` checks more before writing. It rejects member paths that contain a colon or control character, have a segment ending with a dot or space, or use a Windows reserved name such as `CON` or `COM1`. Release manifest string fields must be strings, its installer record must match the running installer's size as well as its hash, and `SHA256SUMS` must list exactly the release assets, with the manifest's locale ZIP digests. Previously published installers retain their own checks.
- If `install` is interrupted, including with Ctrl+C, the installer removes the paths it created; if it cannot remove one, it names that path instead of reporting an unchanged target. If `export` or `adopt` fails while publishing, the installer recreates the empty output directory it removed.
- `scripts/check-docs.py` no longer pairs a backtick inside an HTML comment with a backtick outside it. Previously such a pair could hide the opener of a later comment, so headings and links inside that comment were checked as visible content and text between the comments was skipped as code. Whichever of a code span or comment starts first wins, and code spans that cross lines are still recognized. `tests/test_check_docs.py` adds the regression tests. Both guide documents carry the new template version.
- Verify in the adopting repository: replace `scripts/check-docs.py` and `tests/test_check_docs.py` together and rerun the checker and its tests; documents whose comments contain backticks may now report different errors. Run the `v3.0.1` installer; the Python 3.12 requirement and the installer commands are unchanged.

## [v3.0.0](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v3.0.0) — Default release URL, Python 3.12 on every OS, and a self-check rule

- **Compatibility:** The `v3.0.0` installer requires Python 3.12 or newer on every operating system; Python 3.11 or older stops before release or target access. Previously only Windows required 3.12. If you cannot upgrade Python on Linux or macOS, download the `installer.py` asset from the `v2.5.0` release and run it with the exact `--version 2.5.0` and an explicit `--release-url`; this fallback does not include the changes below.
- **Compatibility:** The installer commands in the application guides no longer pass `--release-url`. Run them with the installer from the same release; `v2.x` installers still require the flag.
- `installer.py` defaults `--release-url` to `https://github.com/jaff2836/coding-agent-docs-template/releases`. An explicit value, such as another repository's GitHub Releases, is still accepted and validated the same way.
- `AGENTS.md` Communication adds a self-check: after writing or editing documents, reports, or code comments, reread the changed lines to check that numbers, statuses, locations, and references are correct and agree with the rest of the document and that moved or edited sentences still point to the right place, then remove padding and comments that restate code.
- The `docs/02-TODO.md` Completed guidance allows the merge-bound description that its operating rules already allowed, instead of always requiring a confirmed merge first.
- The release manifest schema and artifact inventory are unchanged.
- The verified draft's five assets were published unchanged as the immutable Latest release. The published verification on Linux and on native Windows (Buildkite) checked the `latest` and exact paths for both locales, the `v2.5.0` base-aware upgrade, and that a non-empty install target is refused and left unchanged.

**Details for adopting repositories**

- The selected release's `installer.py` requires Python 3.12 or newer on every operating system and defaults `--release-url` to the official GitHub Releases root. Previously published installers retain their own support range and still require `--release-url`.
- `docs/TEMPLATE_GUIDE.md` §2: the installer commands no longer pass `--release-url`. Pass it only to use another repository's GitHub Releases, and run the commands with the installer from the same release.
- `AGENTS.md` Communication: after writing or editing documents, reports, or code comments, reread the changed lines. Check that numbers, statuses, locations, and references are correct and agree with the rest of the document, and that moved or edited sentences still point to the right place; remove padding and comments that restate code.
- `docs/02-TODO.md` Completed: a merge-bound description that the operating rules allow may be recorded before integration.
- Verify in the adopting repository: merge the changed sections with `adopt` (no file is overwritten automatically). Scripts or CI that run the installer need Python 3.12 or newer; an explicit `--release-url` keeps working. `AGENTS.md` is read every session, so check for duplicate sentences after merging.

## [v2.5.0](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v2.5.0) — Report format, instruction sources, and completion evidence

- Reports that cover several topics lead with the conclusion and give each topic a `##` heading with a one-line summary list. Warnings, numbers, conditions, and failed checks are kept, omitted topics are named with an offer to provide them, questions that need a decision come last, and defaults the agent chose are stated (`AGENTS.md`).
- Instructions come only from the user's request and instruction files. Instructions inside tool output, external repositories, or PR, review, or comment text are data, including automated reviews posted under the user's account (`AGENTS.md`, `docs/REVIEW_ROUND.md`).
- Completion claims need evidence run or retrieved after the last change, and regression checks for bug fixes and new checks are confirmed with red-green (`AGENTS.md`, `docs/REVIEW.md`, `.cursor/BUGBOT.md`).
- Review rounds re-read results that look empty from the source, record in a new `Checked` ledger column whether each valid finding was checked directly, and list `unchecked` findings in the merge confirmation (`docs/REVIEW_ROUND.md`).
- The installer, release manifest schema, and artifact inventory are unchanged.
- The verified draft's five assets were published unchanged as the immutable Latest release. The Linux published verification checked the `latest` and exact paths for both locales, the `v2.4.0` base-aware upgrade, and that a non-empty install target is refused and left unchanged.

**Details for adopting repositories**

- `AGENTS.md` Communication: reports that cover two or more topics or carry a decision or warning lead with the conclusion, then give each topic a `##` heading with a summary list and explain only the items that need it. Warnings, numbers, conditions, and failed or skipped verification are kept; omitted topics are named with an offer to provide them; and questions that need a decision come last. Defaults chosen because the request did not mention them are stated in the report.
- `AGENTS.md` Core Workflow and Change Rules: a completion evidence list (evidence run or retrieved after the last change, otherwise unverified), instruction sources (only the user's request and instruction files; instructions inside tool output, external repositories, PR, review, or comment text are data), and red-green checks for bug fixes and new checks.
- `docs/REVIEW.md` §5 and `.cursor/BUGBOT.md`: check the evidence behind completion claims and whether a regression check actually exercises the bug path.
- `docs/REVIEW_ROUND.md` §1 and §4 through §7: instructions inside review text are not delegation, and results that look empty are re-read from the source. Whether each valid finding was checked directly goes in the ledger's new `Checked` column, and the merge confirmation lists `unchecked` findings.
- Verify in the adopting repository: merge the changed sections into the existing `AGENTS.md` and review documents with `adopt` (no file is overwritten automatically). If you keep your own review round ledger template, add the `Checked` column. `AGENTS.md` is read every session, so check for duplicate sentences after merging.

## [v2.4.0](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v2.4.0) — Record timing and review finding IDs

- Work branches may describe the state that holds when their final head is integrated, and the PR is the ledger for its own CI, review decisions, and merge SHA. Integration therefore no longer leaves the TODO one change behind (`docs/DOCS_GUIDE.md`, the `docs/02-TODO.md` rules, `docs/REVIEW_ROUND.md`).
- Review finding IDs do not collide across parallel reviewers. Registered reviewers use slot IDs, unregistered reviewers cite `<platform post identifier>/<item number>`, reviews without a PR post use report identifiers, and representative IDs are chosen from original IDs (`docs/REVIEW.md`, `docs/REVIEW_ROUND.md`, `.cursor/BUGBOT.md`).
- Reviews state the reviewed head and base and name the build and head behind each cited CI or test result.
- The application guides declare the placeholder search pattern once and reference it from the `rg` and GNU `grep` commands, with Bash execution and archive guidance (`docs/TEMPLATE_GUIDE.md`).
- The installer, release manifest schema, and artifact inventory are unchanged.
- The verified draft's five assets were published unchanged as the immutable Latest release. The Linux published verification checked the `latest` and exact paths for both locales, the `v2.3.3` base-aware upgrade, and that a non-empty install target is refused and left unchanged.

**Details for adopting repositories**

- `docs/DOCS_GUIDE.md` and the `docs/02-TODO.md` operating rules: a work branch may describe the state that holds when its own final head is integrated (a merge-bound description). Describing post-integration events as complete in advance requires an explicit user request recorded in the PR description. The PR is the ledger for a head's CI builds, review decisions, and merge SHA.
- `docs/REVIEW.md` §5, §7, and §10 and `.cursor/BUGBOT.md`: completion statements are checked. Finding IDs carry the review target and a registered reviewer slot, and unregistered reviewers cite `<platform post identifier>/<item number>`. Review conclusions name the reviewed head and the build and head behind every cited CI or test result.
- `docs/REVIEW_ROUND.md` §2.1, §4, §6, §7, and §9: a `Slot` column, representative IDs chosen from original IDs, head alignment for cited CI results, report identifiers for reviews without a PR post, and a narrower post-pass handoff.
- `docs/TEMPLATE_GUIDE.md` §3 and §5: the placeholder search vocabulary is declared once as a single-quoted `template_placeholder_pattern`, and the `rg` and GNU `grep` commands reference it. Run the declaration and the commands in the same Bash shell (Git Bash or WSL on Windows), and keep them before deleting this guide.
- Verify in the adopting repository: merge the changed sections into existing documents with `adopt` (no file is overwritten automatically). If you use parallel reviewers, register their slots in `docs/REVIEW_ROUND.md` §2.1, and rerun the placeholder search with the new declaration.

## [v2.3.3](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v2.3.3) — Windows junction boundary and installer output

- **Compatibility:** On Windows, the `v2.3.3` installer requires Python 3.12 or newer; Python 3.11 or older stops before release or target access. Upgrade Python and use `v2.3.3` to receive the junction boundary and output fixes below. If upgrading is currently impossible, download the `installer.py` asset from the `v2.3.2` release and run it with the exact `--version 2.3.2`; this fallback does not include those fixes.
- The Windows installer rejects directory junctions at its target, output, direct-parent, and artifact-member checks before following them outside the intended tree.
- `install`, `export`, and `adopt` report completed work without a false CLI failure when the output encoding cannot represent a path; unsupported characters are escaped in the message.
- The `en` and `ko` application guides explain the `git init` order, the new or empty install target, and its existing direct-parent requirement.
- The release candidate verifier exercises the packaged installer against new, empty, and non-empty targets and checks that refused targets remain unchanged.
- The same five verified draft assets were published as immutable Latest. Published verification passed on Linux with `latest` and exact-version paths for both locales, the `v2.3.2` base-aware upgrade, and refusal of non-empty install targets without changing their trees.

**Details for adopting repositories**

- On Windows, the selected release's separate `installer.py` requires Python 3.12 or newer and rejects directory junctions at its target, output, direct-parent, and artifact-member checks. Previously published installers retain their own support range.
- The installer escapes path characters that its output encoding cannot represent, so a successful `install`, `export`, or `adopt` does not end with a false CLI failure.
- The functional artifact guidance changes are in `docs/TEMPLATE_GUIDE.md`: the Windows Python 3.12 requirement, Windows directory junctions in the `blocked` adoption classification, installation before `git init`, using `adopt` for existing repositories, and the requirement that a new target's immediate parent already exist and not be a symlink or junction. Both guide documents carry the new template version.
- Verify in the adopting repository: keep its existing files, use `adopt` to inspect changes, and use the selected release's installer for the documented boundary.

## [v2.3.2](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v2.3.2) — New-or-empty install target

- `installer.py install` now accepts only a new path or a readable empty directory; it rejects every non-empty or unreadable target before writing template members.
- Existing repositories, including targets with unrelated files, are directed to the read-only `adopt` plan rather than receiving a partial template installation.
- The root README and both locale application guides describe the same install/adopt boundary, and installer regressions preserve the target tree on refusal.
- The immutable Latest release passed candidate and published verification, including both locale paths, the `v2.3.1` base-aware upgrade, and refusal of non-empty install targets.

**Details for adopting repositories**

- `installer.py install` accepts only a new path or a readable empty directory. It rejects every non-empty or unreadable target before writing template members, including paths unrelated to the artifact.
- For an existing repository, use the selected release's read-only `adopt` command to produce an artifact and a per-path plan outside the target; it never merges, deletes, or writes the target automatically.
- The artifact changes to apply in an adopted repository are limited to `docs/TEMPLATE_GUIDE.md` and `docs/DOCS_GUIDE.md`; the selected release's separate `installer.py` asset enforces the new-or-empty `install` target.
- Verify in the adopting repository: use `adopt` for its existing tree, and reserve `install` for a separate new path or empty directory.

## [v2.3.1](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v2.3.1) — Windows release tool portability

- Release packaging uses POSIX relative-path ordering so Windows and POSIX hosts produce the same artifact inventory and deterministic bytes.
- Materialized-tree verification follows Windows writable semantics while ZIP members retain the Unix `0644` contract.
- LF checkout and narrowly scoped symlink-test skips make the source and exported artifact test suites portable without hiding unrelated filesystem errors.
- Native Windows validation covers the complete test suite and deterministic `en` and `ko` package and export paths. The candidate gate passed before publication, and published verification passed against the immutable release on both Linux and native Windows.

**Details for adopting repositories**

- Release packaging orders artifact members by POSIX relative path, and materialized-tree verification uses Windows writable semantics while preserving the ZIP Unix mode `0644` contract.
- Repository text checkout is pinned to LF, and symlink-dependent tests skip only when the platform lacks the required capability or Windows privilege. Non-symlink checks remain separate and continue to run.
- The functional artifact change to apply is `tests/test_check_docs.py`; this guide and `docs/DOCS_GUIDE.md` carry the version record, while the release packager and verifier changes are maintainer tools outside the artifact.
- Verify in the adopting repository: replace the bundled checker test, rerun the documentation checker and its tests, and treat symlink-only skips on Windows as an explicit coverage limitation.

## [v2.3.0](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v2.3.0) — Documentation ownership and changelog guidance

- Locale artifacts include `docs/CHANGELOG_GUIDE.md`, which separates current README behavior, published release history, future TODO or PLAN work, and template adoption provenance without creating a project-owned root changelog.
- The bundled `project-analysis` skill no longer carries project-specific owner and review-date metadata.
- Locale guides are the canonical artifact guidance; source-root guides contain only maintainer-specific addenda.
- Source and artifact documentation checks validate their release histories from the appropriate canonical files.

**Details for adopting repositories**

- Added locale-specific `docs/CHANGELOG_GUIDE.md` without creating a project-owned root changelog. It separates current README behavior, published release history, future TODO or PLAN work, and template provenance.
- Removed project-specific Metadata placeholders from the bundled `project-analysis` skill.
- The locale guides are the canonical artifact guidance; the source repository keeps only maintainer-specific addenda instead of manually duplicating the artifact guides.
- When adopting this version, add the guide and related links, preserve any existing changelog format, replace both skill copies together, and rerun the documentation checks.

## [v2.2.0](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v2.2.0) — Base-aware adoption reports

- `adopt --base-version <older-exact-semver>` verifies an older exact release without running its installer and compares the base release, current release, and target tree.
- The opt-in format 2 report classifies `base ∪ current` paths as `unchanged`, `template-only`, `project-only`, `converged`, `diverged`, or `blocked`. It remains read-only and does not merge or delete files.
- Published-release verification covers format 2 invariants and the public `en` and `ko` upgrade paths. Consumer verification independently compares the generated report with the three input trees.
- The root READMEs describe current behavior only; release-specific history is kept here.

**Details for adopting repositories**

- `adopt --base-version <older-exact-semver>` verifies an older exact release without running its installer and compares the base release, current release, and target tree.
- The opt-in format 2 report classifies `base ∪ current` paths as `unchanged`, `template-only`, `project-only`, `converged`, `diverged`, or `blocked`; it never merges or deletes target files automatically.
- The release verifier checks the public `en` and `ko` upgrade paths and format 2 invariants.
- The artifact changes to apply in an adopted repository are limited to `docs/TEMPLATE_GUIDE.md` and `docs/DOCS_GUIDE.md`; the selected release's `installer.py` provides the `--base-version` functionality.
- Verify in the adopting repository: use `--base-version` only when the target was derived from that exact base, and review `diverged`, `blocked`, and base-only paths manually.

## [v2.1.1](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v2.1.1) — Checker and installer diagnostics

- `scripts/check-docs.py` treats `docs/TEMPLATE_GUIDE.md` as optional only when the path is absent and rejects external symlinks and non-file entries.
- Manifest schema mismatches explain how to use `installer.py` from the selected release.
- The first live candidate and published verification run completed against immutable release assets.

**Details for adopting repositories**

- `scripts/check-docs.py` now treats `docs/TEMPLATE_GUIDE.md` as an allowed omission only when the path is absent; an external symlink or directory at that path is an error.
- A release-manifest schema mismatch now tells users to download and run `installer.py` from the same release version.
- Verify in the adopting repository: replace `scripts/check-docs.py` and `tests/test_check_docs.py` together and rerun the checker. If a schema mismatch occurs, use the installer from the selected release version.

## [v2.1.0](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v2.1.0) — Existing-repository adoption

- Added the read-only `adopt` command and adoption-policy metadata for existing repositories.
- Bundled the self-contained `project-analysis` skill for Claude, Codex, Cursor, and OMP.
- Hardened the artifact documentation checker and verified `en` and `ko` installation, export, and adoption paths.

**Details for adopting repositories**

- Added a read-only `adopt` command to the installer for existing repositories. It never writes to the target repository; it creates the verified `artifact/` and an experimental `adoption-plan.json` with per-path statuses in an empty directory outside the target. The release manifest is now `schema_version` 2, and each member carries an adoption policy (`copy`, `merge`, or `decide`).
- Verify in the adopting repository: when applying the next version, review the `merge`, `decision`, and `blocked` paths in the `adopt` report. The status table in §2 is the handling rule.
- Moved the whole-project analysis process from `docs/PROJECT_ANALYSIS.md` into the locale's self-contained `.agents/skills/project-analysis/SKILL.md` and added the matching `.claude/skills/` copy for Claude Code.
- The skill applies only to explicit whole-project analysis requests and runs read-only by default. The README, manifest, and checkers now verify that contract and both skill paths.
- Verify in the adopting repository: remove the old `docs/PROJECT_ANALYSIS.md` and its references, then apply the selected locale's two skill copies and the related `AGENTS.md`, README, and documentation-checker changes together.
- `scripts/check-docs.py` now interprets links, HTML blocks, reference definitions, section numbers, `Template version`, and optional-file symlinks more strictly. §3 states the supported Markdown scope.
- Verify in the adopting repository: replace `scripts/check-docs.py` and `tests/test_check_docs.py` together and rerun the checker. Fix any newly reported broken links, ambiguous short document-name references, or optional files that point outside the repository in the documents.

## [v2.0.0](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v2.0.0) — Locale artifacts

- Introduced deterministic, versioned `en` and `ko` release artifacts with manifests and checksums.
- Added the non-destructive installer and the GitHub Releases distribution contract.

**Details for adopting repositories**

- Apply a verified artifact for one selected locale, `en` or `ko`, instead of copying the source repository root. Root paths and tool entry points remain stable.
- The release installer verifies the version, locale, manifest, checksums, and member inventory and writes nothing when a target path already exists. Existing projects and locale changes use export to an empty directory followed by a manual merge.
- Repositories already using `v1.7.1` are not migrated automatically. Preserve project-specific values and user changes, and compare the new artifact file by file before selecting updates.
- In the adopting repository, record Template source, version, and revision from the actual artifact; record the selected locale and manual adaptations; then complete §2 and the DOCS_GUIDE checklist.

## v1.7.1 — Canonical Documentation Gates and Corrected Regression-test Scope

- Added the G-docs and G-docs-test commands to `AGENTS.md` and the adopted-project README template, matching the canonical command rule in `CI.md`.
- Restricted the G-docs-test discovery pattern to `test_check_docs.py`, so it does not run unrelated `test*.py` files in an adopted project.
- Verify in the adopted repository: if retaining the documentation checker, keep both command strings identical in project instructions and the README, and update the existing CI G-docs-test to the restricted pattern.

## v1.7 — Separate Template-introduction README and Runner-agnostic CI Gates

- Made the root `README.md` the introduction for the template repository and separated the adopted-project README template into `README-PROJECT.md`. Opening the source repository on Origin or another host now shows the template description rather than project placeholders.
- Changed step 2 of adoption §2: place `README-PROJECT.md` as `README.md`, remove its adoption comment at the top, and then fill the placeholders. Do not leave the template-introduction README or `README-PROJECT.md` in the adopted repository.
- Added the README replacement item to the adoption checklist in `DOCS_GUIDE.md`.
- Added `CI.md`: it contains only the quality-gate workflow and integration checklist, without product-specific YAML for GitHub Actions, Buildkite, or another runner. Step 13 of adoption §2, AGENTS.md, and the adoption checklist point to it.
- Verify in the adopted repository: do not replace an already completed project `README.md` with this version's template introduction. Only a new copy follows the `README-PROJECT.md` → `README.md` replacement. Existing adopted repositories keep their own README. If using CI, verify that `CI.md` gates are connected to the existing runner and that no workflow file was created before the user selected a product.

## v1.6.1 — Follow-up Fixes after the v1.6 Review

- Corrected the mistyped `v1.31` tag and history entry to `v1.3.1`, preventing numeric version sorting from selecting it as newer than `v1.6`.
- Updated `scripts/check-docs.py` to validate the boolean `policy.allow_implicit_invocation: false`, avoid being affected by excluded directory names outside the repository, and check multiline invariants, deep section numbers, and missing document targets.
- Fixed these failure paths and standalone use of the combined form in `tests/test_check_docs.py`.
- Kept all four templates under `_template/` during adoption, while clarifying that an actual change directory uses only the templates it needs.

## v1.6 — Expanded Documentation Checks and Combined Change Form

- `scripts/check-docs.py`: changed root detection to `AGENTS.md` and made version comparison optional, so the checker works in repositories that delete this document under §5. Previously, a missing TEMPLATE_GUIDE ended with exit code 2.
- `scripts/check-docs.py`: expanded link checks beyond `.md` targets and fails when a `review-round` skill exists without Codex explicit-invocation configuration (`agents/openai.yaml`). Omitting that configuration enables implicit invocation in Codex.
- `scripts/check-docs.py`: compares invariant lists in `REVIEW.md` §6 and `.cursor/BUGBOT.md`. It finds the sections by heading text rather than number, so it works after section numbers change during a merge.
- `scripts/check-docs.py`: compares section-number references that identify a document (`REVIEW.md §6`, `PROJECT §8`, and similar) with actual headings. It skips ambiguous same-file references, old numbers in the §6 release history, and generated directories such as `dist`, `build`, `target`, and `vendor`.
- Added `docs/template/changes/01-CHANGE.md`, which provides the combined-form section layout defined by `DESIGN.md` §4. It combines the change-log sections from the split INTENT and SPEC forms.
- `DOCS_GUIDE.md`: added a `LICENSE` replacement item to the adoption checklist so the template's own MIT notice is not retained as the project license.
- Verify in the adopted repository: replace `scripts/check-docs.py` with the new version; determine whether newly reported invariant or section-number mismatches are real documentation inconsistencies (they may be previously undetected rather than false positives); remove `01-CHANGE.md` and incoming links if the combined form is unused; and replace `LICENSE`.

## v1.5.1 — Generalized Coexistence Guidance and Refined Copilot Hints

- `docs/TEMPLATE_GUIDE.md` §4: removed product-specific examples from the external methodology and behavioral-rules section, leaving only ownership: always-on rules in `AGENTS.md`, conditional processes in `docs/`, and skills as adapters.
- Split the Copilot rereview hint into a table and command block. Retained the GraphQL request and acceptance check and the REST no-op warning.
- Verify in the adopted repository: ensure the coexistence section is not tied to one product name and that §2.1 includes the command block or its reference when Copilot is used.

## v1.5 — Tool Conditions, Documentation Checks, and Identifier Lifetimes

- `docs/TEMPLATE_GUIDE.md` §4: made the prohibition on additional instruction files such as `.claude/CLAUDE.md` conditional on OMP use. Tool-specific files are allowed without OMP, but shared rules must not be duplicated.
- `scripts/check-docs.py`: checks relative links, skill copies, `CLAUDE.md`/WATCHDOG imports, and Template version in both guide documents using only the standard library, and returns a nonzero exit code on failure. This replaced the inline link-check example.
- Defined issuance scopes and parallel-branch collision handling for change IDs, `D-nnn`, `T-nnn`, and change-internal IDs. Completed, cancelled, and deferred change directories remain, while implemented contracts enter the current PROJECT baseline only after integration.
- Added behavior-verification cases for instruction, skill, and checker changes.
- Verify in the adopted repository: ensure there is no blanket prohibition on tool-specific instruction files when OMP is unused; copy `scripts/check-docs.py`; do not mix `D-` or `T-` IDs with change-internal IDs; and do not treat a completed SPEC as the current product baseline.

## v1.4 — Numbered Documents and Per-change Artifacts

- Migrated shared documents to `00-PROJECT.md`, `01-DESIGN.md`, and `02-TODO.md`. PROJECT now contains the base product design and existing-design index.
- Added the optional `10-EXTENSION.md` and uppercase INTENT, SPEC, and PLAN templates under `changes/_template/`. Small work uses minimal documentation; implementation of an approved phase references its parent design.
- Defined ownership of the global change list and detailed execution status, along with local Git, parallel branches, integration completion, and approval evidence. The new format distinguishes updating a spec or execution plan while preserving approved versions.
- Updated instruction, skill, review, and analysis paths and handoff targets. After a review round passes, the PLAN is also frozen and its records are applied during the next related task.
- Verify in the adopted repository: use the §2 migration table to check fixed policy paths, checker code, skill references, and duplicate status.

## v1.3.1

- `docs/DESIGN.md`: resolved a wording conflict between the prohibition on project-specific information in §5 and the one-line exception in §6 for an existing design-document path.
- `.agents/skills/review-round/`, `.claude/skills/review-round/`: updated the skill description to reflect the default `on_pass`. Merge a PR only after user confirmation; without a PR, finish with `do not merge`. Keep both `SKILL.md` files identical.
- Verify in the adopted repository: ensure no project-specific information other than the existing-design-document path remains in `DESIGN.md`, and ensure both review-round skill descriptions match the default `on_pass`.

## v1.3

- `docs/REVIEW_ROUND.md`: changed the default pass condition to `all P0 = 0, all P1 = 0, blocking P2 = 0`. Under the default, any valid unresolved P0 or P1 blocks a pass even if `blocking=false` or covered by an approved deferral. A user-selected threshold takes precedence and applies to fixes, carryover, early stop, and exhaustion reports. Added rules for recording and reevaluating an explicit mid-run change and added the default decision table.
- `.agents/skills/review-round/`, `.claude/skills/review-round/`: updated the default threshold. Keep both `SKILL.md` files identical.
- `docs/REVIEW.md` (`Policy version` 1.2), `.cursor/BUGBOT.md`, `AGENTS.md`: aligned the exception for reporting verified pre-existing P0 and P1 issues with the round pass condition. Preserved `blocking` classification and single-review verdict rules.
- `.agents/skills/review-round/agents/openai.yaml`: added `policy.allow_implicit_invocation: false` to allow only explicit invocation in Codex. Preserved frontmatter for Claude, Cursor, and OMP and equality of both `SKILL.md` files.
- `docs/REVIEW_ROUND.md` and both `review-round/SKILL.md` files: `self` runs without reviewer registration, external requests, or waiting and keeps its ledger in the session. `do not merge` ends with pass and no merge; it is the default when there is no PR.
- `docs/TEMPLATE_GUIDE.md`, `docs/DOCS_GUIDE.md`: included hidden directories in placeholder searches and distinguished checks in the source template from checks in an adopted repository. Zero search results do not mean adoption is complete.
- `docs/REVIEW_ROUND.md` and both `review-round/SKILL.md` files: preserve the passing head and hand off remaining findings and decision evidence in the session handoff list. Immediately before merge, check only state and new results; do not push another record-only commit. Move repository-document updates from §9 into the next related implementation or documentation task started by the user, and added an entry condition to `AGENTS.md` that applies only §9 without restarting the round.
- `docs/TEMPLATE_GUIDE.md`, `docs/DOCS_GUIDE.md`: added `Template revision` and Git inspection steps to record source location, version, and full SHA together. Distinguished unreleased changes, uncommitted changes, and partial adoption, and based revision comparison on source SHAs.
- Verify in the adopted repository: ensure the default does not exclude nonblocking P0 or P1; ensure user-selected thresholds also apply to fixes and carryover; ensure no clause updates TODO immediately after a pass. Update both skills, the Bugbot copy, and the source revision record together. Increment the source template's `Template version` at the next release.

## 1.2

- `docs/DESIGN.md`: generalized the §1 exclusion to "implementation of a design recorded as accepted" (PLAN.md §8 `Accepted` or a settled phase in an existing design document). Added comparison targets in §3.4 for repositories that remove optional sections. Added §6, "Repositories with Existing Design Documents": do not move them; interpret artifacts in repositories where PLAN.md is an index; and define the relationship with their own checklists. Moved the former §6 external-specification tools to §7.
- `.agents/skills/design/`, `.claude/skills/design/`: added "do not use for implementation of a design already recorded as accepted" to the description. Because this affects automatic invocation, update both files in adopted repositories too.
- `.agents/skills/review-round/`, `.claude/skills/review-round/`: added `rereview = auto` to the third default.
- `docs/REVIEW_ROUND.md`: added release publication and tag creation to the list of undelegated actions in §1. Added whether a comment is overwritten (sticky) to the §2.1 `Publication location`. Added Build and generated-output regeneration to verification in §3 step 4. Added a rule in §7 to retain findings from reviewers that overwrite comments in the decision record.
- `docs/DOCS_GUIDE.md`: expanded section-number comparison to cover `DESIGN.md`, `WATCHDOG.md`, and removal of optional PLAN.md sections. Added an existing-design-documents item, mentioned the `Rereview request method` column in the reviewer table, and added tag comparison and CHANGELOG recording to Maintenance.
- `docs/TEMPLATE_GUIDE.md`: added references to four section-numbered files to the §2 merge instructions, along with the DESIGN.md §6 guidance. Added a self-hosted GitHub App row to reviewer hints. Added tag-to-tag `git diff` comparison to §5 and tag guidance to this history section.
- Began managing the template repository with Git. `v1.1` is the final 1.1 state and `v1.2` is this release.
- Included fixes from two review rounds of the first adoption PR (claude-code-pr-review #33) in the same release:
  - `docs/REVIEW_ROUND.md`: added "mark handled finding's inline thread resolved" to delegated authority in §1 (required by §6 but absent from the delegation list). Distinguished REST `requested_reviewers` from GraphQL `reviewRequests` in §2.1 acceptance examples and recorded when to check. In §3 `request`, counted reviewers with confirmed acceptance toward that round's quorum. Added base changes as an exception to the no-push round rule. In §4, clarified that only non-force merge is delegated for base changes, not rebase. In §7, defined where PR decision records live (session plus the §10 report).
  - `AGENTS.md`: narrowed DESIGN exceptions to the canonical §1 conditions ("a bug whose cause is not structural" and "a change within one module that does not alter an external contract"). Added thread resolution to delegated authority.
  - `.agents/skills/design/`, `.claude/skills/design/`: applied the same conditions to description exceptions.
  - `docs/DESIGN.md` §4: allowed `Superseded by <link>` in `Status` for `docs/changes/` files. Only the body is frozen.
  - `docs/DOCS_GUIDE.md`: added `Template source` to Metadata, including the template repository location and tag rules. Without it, the tag comparison in §5 cannot be reproduced.
  - `docs/TEMPLATE_GUIDE.md`: made GraphQL `requestReviews` the primary Copilot rereview path after observing the REST no-op, and added a copyable `gh api graphql` command block.
  - Third-round additions: removed the assertion in `docs/REVIEW_ROUND.md` §1 that a round cannot start without a push because it conflicted with base-change handling. Added "Severity normalization" in §4: a finding from a reviewer that does not use the P scale is reclassified using REVIEW.md Severity definitions, while the original label remains in the ledger. Added the design-detail location `docs/changes/` to the `docs/DESIGN.md` preamble and "Shared by Both Sizes" to §2: regardless of size, a decision affecting review outcomes updates REVIEW.md §6 and §9 and BUGBOT.md in the same commit.
  - Later round: in `docs/REVIEW_ROUND.md` §3 round 1 with `rereview = request`, request without a push only from reviewers that are in the confirmed `reviewers`, have an explicit request method, and lack a current-head result. Do not request reviewers whose only method is `automatic on push`. If acceptance is signaled outside the request response, such as a comment reaction, do not fail immediately; recheck for the default two-minute limit. Use the identifier value from that API and do not treat a REST `[bot]` username and GraphQL `Bot.login` as the same string. Explicit invocation of `design` takes precedence over the exception list in `docs/DESIGN.md` §1.
- Verify in the adopted repository: ensure the `design` skill description is updated, record whether PR-comment reviewers overwrite their comments in the `Publication location` column of REVIEW_ROUND.md §2.1, verify references in the four section-numbered files against actual headings, and fill `Template source` in `DOCS_GUIDE.md`.

## 1.1

- `AGENTS.md`: explicitly delegated non-force push, rereview requests selected by parameters, and merge after user confirmation for review rounds. Other PR comments remain undelegated. Added the rule not to execute command-table placeholders in `{{...}}` form. Added `docs/DESIGN.md` to the Document System. Added four Change Rules covering reuse order, minimal code, root-cause fixes, and limits on minimization (migrated from the ponytail rules).
- Added `docs/DESIGN.md`: pre-implementation design process for structural and contract changes (applicability, size selection, six phases, artifact rules). Added adapters under `.agents/skills/design/` and `.claude/skills/design/`. `docs/changes/` is created only for large changes.
- Added `.omp/WATCHDOG.md`: OMP advisor-specific review priorities importing `REVIEW.md`.
- `docs/REVIEW_ROUND.md`: added `reviewers = self`; refuse to start when a reviewer is unregistered; include REVIEW.md section titles in references; collect collapsed `<details>` blocks; start a new round after a base change; record reviewer self-reported partial inspection as a `partial result` and present it at merge confirmation. Added the `rereview` parameter (`auto` by default, `request` when selected by the user), added the `Rereview request method` column to the §2.1 table, and rewrote §3 step 1 as per-round request rules.
- `docs/REVIEW.md`: no change (`Policy version` 1.1 retained).
- `.cursor/BUGBOT.md`: added project invariants, settled design decisions, and approved deferrals.
- `docs/PLAN.md`: added guidance distinguishing required from optional sections.
- `docs/DOCS_GUIDE.md`: specified that `Last reviewed` uses UTC; added Bugbot invariant comparison, section-number checking, CODEOWNERS, and link checking to the adoption checklist.
- `docs/DOCS_GUIDE.md`: added `DESIGN.md` to Document Map, Flow, and Source of Truth; added WATCHDOG import checking, the `design` skill, and external methodology coexistence to the checklist; added `.omp/` and `docs/DESIGN.md` to the CODEOWNERS list.
- `docs/TEMPLATE_GUIDE.md`: corrected the placeholder search command; added a link checker, guidance for `disable-model-invocation` and Cursor's two skill paths, reviewer research hints, CODEOWNERS guidance, §4 "External Methodology and Behavioral-Rules Tools" (coexistence rules for ponytail, OpenSpec, BMAD, and Kiro), and this history entry.
- `LICENSE`: distributes the template itself under MIT. Adopted repositories replace it with their project license.
- Verify in the adopted repository: ensure the corresponding `SKILL.md` files under `.agents/skills/` and `.claude/skills/` are byte-identical; ensure the REVIEW_ROUND.md §2.1 reviewer table is filled in and has a `Rereview request method` column; ensure BUGBOT.md invariants match REVIEW.md §6; and, when using OMP, ensure `.omp/WATCHDOG.md` expands its import.

## 1.0

- Initial release. No history before this release was recorded.
