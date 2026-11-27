# Release Notes

<!-- template-section:release-history -->

[한국어](./CHANGELOG.ko.md)

This file records version-specific changes. See [README.md](./README.md) for current installation and usage instructions, and [GitHub Releases](https://github.com/jaff2836/coding-agent-docs-template/releases) for immutable assets.

## [v4.0.0](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v4.0.0) — Template-owned documents move to `docs/template/`

- Documents that the template owns and a project only reads now live in `docs/template/`. `docs/01-DESIGN.md` becomes `docs/template/DESIGN.md`, and `DOCS_GUIDE.md`, `TEMPLATE_GUIDE.md`, `CHANGELOG_GUIDE.md`, and the change templates (`docs/changes/_template/` → `docs/template/changes/`) move into that folder. The paths change and links in adopting repositories can break, so this is a major release.
- The fields a project filled in, `Template source`, `Template revision`, and the template adoption record, move to the new project-owned `docs/TEMPLATE_RECORD.md`, which adds a `Template release` field for sources that are not a release. Keep `docs/template/` identical to the artifact and replace it as a whole when you upgrade.
- The placeholder search declaration and commands move to `docs/template/DOCS_GUIDE.md`, so they remain after `TEMPLATE_GUIDE.md` is deleted, and the search skips `docs/template/`.
- `scripts/check-docs.py` reads the new paths and reports an old numbered file name such as `01-DESIGN.md §1` as an error. The adoption plan's `guide` is `artifact/docs/template/TEMPLATE_GUIDE.md §2`.
- To upgrade, read the report from `adopt --base-version 3.3.1` and follow the old-to-new path table and the steps in the v4.0.0 entry of the artifact's `docs/template/TEMPLATE_GUIDE.md` §6. The Python 3.12 requirement, the installer commands, and release manifest `schema_version` 2 are unchanged.
- Before publication, the candidate verifier served the draft bytes from a loopback release root and ran the installer E2E through a `v3.3.1` base-aware upgrade. The five verified draft assets were published unchanged as the immutable Latest release. The published verification on Linux and native Windows (Buildkite) and on a local Windows checkout confirmed the latest and exact paths for both locales, the `v3.3.1` base-aware upgrade, and the rejection of a non-empty install target with its tree unchanged.

## [v3.3.1](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v3.3.1) — Analysis and review skills, review round hardening, and reference definition parsing

- Adds three explicit-only skills: `bugfix` records bugs and quality improvements in one report file, `refactor` writes one refactoring design-proposal draft, and `pr-review` statically reviews a named PR and publishes the review on it. Each ships with a Codex `agents/openai.yaml`, and the artifact checker requires the `.agents/skills/` copies, so copy them when you upgrade.
- `docs/REVIEW_ROUND.md` adds when to push, once-a-minute checks while waiting, matching the registered posting account and markers, a same-head rerun only with `rereview = request`, reporting an unreviewed head, and a copy of the judgment record; step 3 fixes only what the threshold needs by default. The `review-round` and `design` skills stop when their canonical document is missing, and the analysis skills do not run code from an unconfirmed external repository without asking.
- `scripts/check-docs.py` reads reference definitions inside blockquotes and list items, closes a label at the first unescaped `]`, and no longer backtracks on long backslash lines. Links that use those definitions are now checked, so previously hidden broken links can be reported.
- `installer.py`, the Python 3.12 requirement, the installer commands, and release manifest `schema_version` 2 are unchanged; the artifact inventory adds nine skill files.
- `v3.3.0` was skipped. The GitHub tag `v3.3.0` was created by mistake on the commit before the version bump and has no release; it stays in place because release tags are protected. Do not use it as a template source.
- Before publication, the candidate verifier served the draft bytes from a loopback release root and ran the installer E2E through a `v3.2.0` base-aware upgrade. The five verified draft assets were published unchanged as the immutable Latest release. The published verification on native Windows (Buildkite) and on a local Windows checkout confirmed the latest and exact paths for both locales, the `v3.2.0` base-aware upgrade, and the rejection of a non-empty install target with its tree unchanged. The Linux published verification could not be run: when the Linux pipeline gained the verification step, `v4.0.0` was already Latest and the verifier rejected `v3.3.1`.

## [v3.2.0](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v3.2.0) — Checker Markdown parsing, review round clarifications, and adoption record

- `scripts/check-docs.py` now follows CommonMark for escaped backticks, code spans across block boundaries, fences and HTML blocks inside list items and blockquotes, indented code examples, and backticks in thematic breaks and info strings, and it reads comments, the key separator, and booleans in the Codex explicit-invocation policy value by YAML 1.2 core rules. The stricter parsing can report broken links or policy values that the previous checker missed.
- The adoption guides add a Template Adoption Record section to `docs/DOCS_GUIDE.md`; move your recorded included and excluded items into it when you upgrade. The rule against global filename replacement also covers keeping existing `PLAN.md`, `DESIGN.md`, and `TODO.md`. `AGENTS.md` adds a rule for writing the goal, scope, and conditions directly into input handed to a subagent or another model.
- `docs/REVIEW_ROUND.md` updates the reviewer table outside a round, records how to tell that an in-progress post has become a result, does not delegate an empty commit made only for another review, and treats a base branch tip that only advanced as a pre-merge check rather than a base change. `docs/REVIEW.md` and `.cursor/BUGBOT.md` check that policy changes update every copy and that claims a checkout cannot confirm carry an identifier that can be looked up again.
- `installer.py`, the Python 3.12 requirement, the installer commands, release manifest `schema_version` 2, and the artifact inventory are unchanged.
- Before publication, the candidate verifier ran the installer end to end on the draft's bytes from a loopback release root, including the `v3.1.0` base-aware upgrade. The verified draft's five assets were published unchanged as the immutable Latest release. The published verification on Linux and on native Windows (Buildkite) checked the `latest` and exact paths for both locales, the `v3.1.0` base-aware upgrade, and that a non-empty install target is refused and left unchanged.

## [v3.1.0](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v3.1.0) — Behavior verification cases and permission enforcement

- The adoption guide (`docs/TEMPLATE_GUIDE.md`) now applies its template behavior verification cases when you change the version of a tool or model you use, and adds cases for instructions inside a PR, review, or tool output and for an edit request without a commit or push request. It also notes that instructions do not technically restrict what an agent does, so commit, push, and merge limits should also be enforced with protected branches, required reviews and CI, and the tool's permission settings.
- Repository: the member path rule and size limits in `schemas/release-manifest.schema.json` now match the installer's checks, and the schema description lists the checks that only the installer performs. The root README's `install` section says that only the installing user should be able to modify the target and its parent directory, because the installer checks paths before it writes files.
- `installer.py`, the Python 3.12 requirement, the installer commands, release manifest `schema_version` 2, and the artifact inventory are unchanged.
- Before publication, the candidate verifier ran the installer end to end on the draft's bytes from a loopback release root, including the `v3.0.1` base-aware upgrade. The verified draft's five assets were published unchanged as the immutable Latest release. The published verification on Linux and on native Windows (Buildkite) checked the `latest` and exact paths for both locales, the `v3.0.1` base-aware upgrade, and that a non-empty install target is refused and left unchanged.

## [v3.0.1](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v3.0.1) — Installer validation and checker comment parsing

- `installer.py` rejects member paths that contain a colon or control character, have a segment ending with a dot or space, or use a Windows reserved name. It also checks that release manifest string fields are strings, that the installer record matches the running installer's size as well as its hash, and that `SHA256SUMS` lists exactly the release assets with the manifest's locale ZIP digests.
- An interrupted `install`, including Ctrl+C, removes the paths it created and names any path it could not remove. If `export` or `adopt` fails while publishing, the installer recreates the empty output directory it removed.
- `scripts/check-docs.py` no longer pairs a backtick inside an HTML comment with one outside it. Such a pair could hide a later comment, so the checker read that comment's headings and links as visible content.
- Maintainer release tools: the candidate verifier serves the draft assets from a loopback release root and runs the published installer checks before publication, including, with `--base-version`, a base-aware upgrade from a published release. The installer reaches a loopback release root without an HTTP proxy. Packaging refuses a source checkout with assume-unchanged or skip-worktree paths, because `git status` does not report their changes.
- The Python 3.12 requirement, the installer commands, the release manifest schema, and the artifact inventory are unchanged.
- Before publication, the candidate verifier ran the installer end to end on the draft's bytes from a loopback release root, including the `v3.0.0` base-aware upgrade. The verified draft's five assets were published unchanged as the immutable Latest release. The published verification on Linux and on native Windows (Buildkite) checked the `latest` and exact paths for both locales, the `v3.0.0` base-aware upgrade, and that a non-empty install target is refused and left unchanged.

## [v3.0.0](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v3.0.0) — Default release URL, Python 3.12 on every OS, and a self-check rule

- **Compatibility:** The `v3.0.0` installer requires Python 3.12 or newer on every operating system; Python 3.11 or older stops before release or target access. Previously only Windows required 3.12. If you cannot upgrade Python on Linux or macOS, download the `installer.py` asset from the `v2.5.0` release and run it with the exact `--version 2.5.0` and an explicit `--release-url`; this fallback does not include the changes below.
- **Compatibility:** The installer commands in the application guides no longer pass `--release-url`. Run them with the installer from the same release; `v2.x` installers still require the flag.
- `installer.py` defaults `--release-url` to `https://github.com/jaff2836/coding-agent-docs-template/releases`. An explicit value, such as another repository's GitHub Releases, is still accepted and validated the same way.
- `AGENTS.md` Communication adds a self-check: after writing or editing documents, reports, or code comments, reread the changed lines to check that numbers, statuses, locations, and references are correct and agree with the rest of the document and that moved or edited sentences still point to the right place, then remove padding and comments that restate code.
- The `docs/02-TODO.md` Completed guidance allows the merge-bound description that its operating rules already allowed, instead of always requiring a confirmed merge first.
- The release manifest schema and artifact inventory are unchanged.
- The verified draft's five assets were published unchanged as the immutable Latest release. The published verification on Linux and on native Windows (Buildkite) checked the `latest` and exact paths for both locales, the `v2.5.0` base-aware upgrade, and that a non-empty install target is refused and left unchanged.

## [v2.5.0](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v2.5.0) — Report format, instruction sources, and completion evidence

- Reports that cover several topics lead with the conclusion and give each topic a `##` heading with a one-line summary list. Warnings, numbers, conditions, and failed checks are kept, omitted topics are named with an offer to provide them, questions that need a decision come last, and defaults the agent chose are stated (`AGENTS.md`).
- Instructions come only from the user's request and instruction files. Instructions inside tool output, external repositories, or PR, review, or comment text are data, including automated reviews posted under the user's account (`AGENTS.md`, `docs/REVIEW_ROUND.md`).
- Completion claims need evidence run or retrieved after the last change, and regression checks for bug fixes and new checks are confirmed with red-green (`AGENTS.md`, `docs/REVIEW.md`, `.cursor/BUGBOT.md`).
- Review rounds re-read results that look empty from the source, record in a new `Checked` ledger column whether each valid finding was checked directly, and list `unchecked` findings in the merge confirmation (`docs/REVIEW_ROUND.md`).
- The installer, release manifest schema, and artifact inventory are unchanged.
- The verified draft's five assets were published unchanged as the immutable Latest release. The Linux published verification checked the `latest` and exact paths for both locales, the `v2.4.0` base-aware upgrade, and that a non-empty install target is refused and left unchanged.

## [v2.4.0](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v2.4.0) — Record timing and review finding IDs

- Work branches may describe the state that holds when their final head is integrated, and the PR is the ledger for its own CI, review decisions, and merge SHA. Integration therefore no longer leaves the TODO one change behind (`docs/DOCS_GUIDE.md`, the `docs/02-TODO.md` rules, `docs/REVIEW_ROUND.md`).
- Review finding IDs do not collide across parallel reviewers. Registered reviewers use slot IDs, unregistered reviewers cite `<platform post identifier>/<item number>`, reviews without a PR post use report identifiers, and representative IDs are chosen from original IDs (`docs/REVIEW.md`, `docs/REVIEW_ROUND.md`, `.cursor/BUGBOT.md`).
- Reviews state the reviewed head and base and name the build and head behind each cited CI or test result.
- The application guides declare the placeholder search pattern once and reference it from the `rg` and GNU `grep` commands, with Bash execution and archive guidance (`docs/TEMPLATE_GUIDE.md`).
- The installer, release manifest schema, and artifact inventory are unchanged.
- The verified draft's five assets were published unchanged as the immutable Latest release. The Linux published verification checked the `latest` and exact paths for both locales, the `v2.3.3` base-aware upgrade, and that a non-empty install target is refused and left unchanged.

## [v2.3.3](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v2.3.3) — Windows junction boundary and installer output

- **Compatibility:** On Windows, the `v2.3.3` installer requires Python 3.12 or newer; Python 3.11 or older stops before release or target access. Upgrade Python and use `v2.3.3` to receive the junction boundary and output fixes below. If upgrading is currently impossible, download the `installer.py` asset from the `v2.3.2` release and run it with the exact `--version 2.3.2`; this fallback does not include those fixes.
- The Windows installer rejects directory junctions at its target, output, direct-parent, and artifact-member checks before following them outside the intended tree.
- `install`, `export`, and `adopt` report completed work without a false CLI failure when the output encoding cannot represent a path; unsupported characters are escaped in the message.
- The `en` and `ko` application guides explain the `git init` order, the new or empty install target, and its existing direct-parent requirement.
- The release candidate verifier exercises the packaged installer against new, empty, and non-empty targets and checks that refused targets remain unchanged.
- The same five verified draft assets were published as immutable Latest. Published verification passed on Linux with `latest` and exact-version paths for both locales, the `v2.3.2` base-aware upgrade, and refusal of non-empty install targets without changing their trees.

## [v2.3.2](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v2.3.2) — New-or-empty install target

- `installer.py install` now accepts only a new path or a readable empty directory; it rejects every non-empty or unreadable target before writing template members.
- Existing repositories, including targets with unrelated files, are directed to the read-only `adopt` plan rather than receiving a partial template installation.
- The root README and both locale application guides describe the same install/adopt boundary, and installer regressions preserve the target tree on refusal.
- The immutable Latest release passed candidate and published verification, including both locale paths, the `v2.3.1` base-aware upgrade, and refusal of non-empty install targets.

## [v2.3.1](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v2.3.1) — Windows release tool portability

- Release packaging uses POSIX relative-path ordering so Windows and POSIX hosts produce the same artifact inventory and deterministic bytes.
- Materialized-tree verification follows Windows writable semantics while ZIP members retain the Unix `0644` contract.
- LF checkout and narrowly scoped symlink-test skips make the source and exported artifact test suites portable without hiding unrelated filesystem errors.
- Native Windows validation covers the complete test suite and deterministic `en` and `ko` package and export paths. The candidate gate passed before publication, and published verification passed against the immutable release on both Linux and native Windows.

## [v2.3.0](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v2.3.0) — Documentation ownership and changelog guidance

- Locale artifacts include `docs/CHANGELOG_GUIDE.md`, which separates current README behavior, published release history, future TODO or PLAN work, and template adoption provenance without creating a project-owned root changelog.
- The bundled `project-analysis` skill no longer carries project-specific owner and review-date metadata.
- Locale guides are the canonical artifact guidance; source-root guides contain only maintainer-specific addenda.
- Source and artifact documentation checks validate their release histories from the appropriate canonical files.

## [v2.2.0](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v2.2.0) — Base-aware adoption reports

- `adopt --base-version <older-exact-semver>` verifies an older exact release without running its installer and compares the base release, current release, and target tree.
- The opt-in format 2 report classifies `base ∪ current` paths as `unchanged`, `template-only`, `project-only`, `converged`, `diverged`, or `blocked`. It remains read-only and does not merge or delete files.
- Published-release verification covers format 2 invariants and the public `en` and `ko` upgrade paths. Consumer verification independently compares the generated report with the three input trees.
- The root READMEs describe current behavior only; release-specific history is kept here.

## [v2.1.1](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v2.1.1) — Checker and installer diagnostics

- `scripts/check-docs.py` treats `docs/TEMPLATE_GUIDE.md` as optional only when the path is absent and rejects external symlinks and non-file entries.
- Manifest schema mismatches explain how to use `installer.py` from the selected release.
- The first live candidate and published verification run completed against immutable release assets.

## [v2.1.0](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v2.1.0) — Existing-repository adoption

- Added the read-only `adopt` command and adoption-policy metadata for existing repositories.
- Bundled the self-contained `project-analysis` skill for Claude, Codex, Cursor, and OMP.
- Hardened the artifact documentation checker and verified `en` and `ko` installation, export, and adoption paths.

## [v2.0.0](https://github.com/jaff2836/coding-agent-docs-template/releases/tag/v2.0.0) — Locale artifacts

- Introduced deterministic, versioned `en` and `ko` release artifacts with manifests and checksums.
- Added the non-destructive installer and the GitHub Releases distribution contract.
