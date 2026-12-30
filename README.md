# Coding Agent Docs Template

A documentation template for people and AI coding agents to collaborate with the **same document structure, design process, and review criteria**. It provides project documentation and agent instructions, not an application framework.

It supports Claude, Codex, Grok Build (formerly Cursor), and [Oh My Pi](https://github.com/can1357/oh-my-pi).

[한국어](./README.ko.md)

## Installation

### Prerequisites

- Python 3.12 or newer
- `curl` (`curl.exe` on Windows)
- Network access to GitHub
- Optional: GitHub CLI (`gh`) for the attestation check in step 2

### 1. Download the installer

Linux or macOS:

```sh
curl -fL --proto-redir '=https' -o installer.py.part \
  https://github.com/jaff2836/coding-agent-docs-template/releases/latest/download/installer.py &&
mv installer.py.part installer.py
```

Windows PowerShell:

```powershell
curl.exe -fL --proto-redir "=https" -o installer.py.part `
  https://github.com/jaff2836/coding-agent-docs-template/releases/latest/download/installer.py
if ($LASTEXITCODE -ne 0) { throw "Failed to download installer.py" }
Move-Item -Force -ErrorAction Stop installer.py.part installer.py
```

Continue only if the download succeeds. On Windows, use `python` instead of `python3` and Windows paths in the commands below.

### 2. Check (optional)

If you check the attestation, do it before you first run the installer; a check after running it cannot undo what a tampered file already did.

```sh
gh release verify-asset installer.py --repo jaff2836/coding-agent-docs-template
```

`gh release verify-asset` checks the installer against the attestation that GitHub signs for the latest release; put a tag such as `v2.5.0` before the file name to check a specific release. The attestation does not protect against a compromised publishing account.

Locales in the current release:

| Locale | Language | Status |
| --- | --- | --- |
| `en` | English | complete |
| `ko` | Korean | complete |

```sh
python3 installer.py list-locales --version latest
```

`list-locales` lists the locales of a release.

### 3. Apply the template

Choose one option and set `--locale` to a supported locale.

#### Option A: Existing project (`adopt`)

```sh
python3 installer.py adopt --version latest --locale en --repo-root /path/to/existing-project --output /path/to/empty-directory
```

| Option | Value | Description |
| --- | --- | --- |
| `--version` | `latest` or an exact SemVer such as `8.0.0` | Release to adopt |
| `--locale` | `en`, `ko` | Locale of the artifact; `list-locales` shows the locales of a release |
| `--repo-root` | Path to the existing project | Project to compare against; never modified |
| `--output` | Path to an empty directory | Where `artifact/` and `adoption-plan.json` go; must be outside the project |
| `--base-version` | An exact SemVer such as `5.0.0` | Optional. The release the project was adopted from; adds the upgrade classification to the report |
| `--skills` | `all` (default), `agents`, `none` | Optional. `agents` leaves `.claude/skills/` out of the plan, and `none` leaves out both skill paths; `artifact/` always has every skill |
| `--release-url` | GitHub Releases root | Optional. Defaults to `https://github.com/jaff2836/coding-agent-docs-template/releases` |

`adopt` does not write to the project. In an output directory outside the project, it creates `artifact/` with the verified files and `adoption-plan.json`, which classifies each path as `missing`, `identical`, `merge`, `decision`, or `blocked`. Merge the files by following `artifact/docs/template/TEMPLATE_GUIDE.md`. To upgrade a project adopted from an exact earlier release, add `--base-version <older-exact-semver>`; the report then classifies paths as `unchanged`, `template-only`, `project-only`, `converged`, `diverged`, or `blocked`. The plan format is experimental.

#### Option B: New project (`install`)

```sh
python3 installer.py install --version latest --locale en --repo-root /path/to/new-project
```

| Option | Value | Description |
| --- | --- | --- |
| `--version` | `latest` or an exact SemVer such as `8.0.0` | Release to install |
| `--locale` | `en`, `ko` | Locale to install; `list-locales` shows the locales of a release |
| `--repo-root` | A new path or an empty directory | Where the files are written |
| `--skills` | `all` (default), `agents`, `none` | Optional. `agents` does not install `.claude/skills/`, and `none` installs neither skill path |
| `--release-url` | GitHub Releases root | Optional. Defaults to `https://github.com/jaff2836/coding-agent-docs-template/releases` |

The target must be a new path or an empty directory. If it does not exist yet, its parent must be an existing directory that is not a symlink or junction. Run `git init` after installing; a directory that already contains `.git` is not empty, so use Option A for it.

Only the installing user should be able to modify the target and its parent directory. The installer checks paths before it writes files, so if another user replaces a directory inside the target with a symlink or similar link in between, files can be created outside the target. Check this especially when installing with administrator privileges.

#### Option C: Files only (`export`)

```sh
python3 installer.py export --version latest --locale en --output /path/to/empty-directory
```

| Option | Value | Description |
| --- | --- | --- |
| `--version` | `latest` or an exact SemVer such as `8.0.0` | Release to export |
| `--locale` | `en`, `ko` | Locale to export; `list-locales` shows the locales of a release |
| `--output` | Path to an empty directory | Where the files are written |
| `--release-url` | GitHub Releases root | Optional. Defaults to `https://github.com/jaff2836/coding-agent-docs-template/releases` |

`export` writes the verified files to an empty directory without a plan.

The installer verifies the release manifest, checksums, and its own bytes before writing, and never overwrites existing files. It has no `--force`, automatic update, or locale switching. For another language, localize the English artifact; the result is not an officially verified locale.

## After installation

1. Replace the placeholders, project information, and commands in `README.md` and `AGENTS.md`.
2. Record the product baseline in `docs/00-PROJECT.md` and current work in `docs/02-TODO.md`.
3. Use the `design-docs` process for new product design drafts and for changes to architecture or public contracts.
4. Follow `docs/REVIEW.md` for PR reviews; invoke `review-round` only for an iterative fix-and-rereview cycle.

Each tool reads the same contract through fixed paths in `AGENTS.md`, `CLAUDE.md`, `.agents/skills/`, and `.claude/skills/`. Bugbot (Grok Build PR review) and the OMP advisor read `.cursor/BUGBOT.md` and `.omp/WATCHDOG.md`, which you copy from `docs/template/tools/` when you use those tools.

## Verifying the template

Repository development and release tooling use only the Python 3 standard library.

```text
python3 scripts/check-docs.py
python3 scripts/check-locales.py --require-stable
python3 -m unittest discover -s tests -v
python3 scripts/export-template.py --locale en --output /path/to/empty-directory
```

- `check-docs.py`: links, imports, skill copies, invariants, and document version metadata
- `check-locales.py`: locale inventories, placeholders, markers, and skill contracts
- `export-template.py`: writes a locale artifact from the source checkout into an empty directory
- Tests: success and failure paths of the exporter, the deterministic packager, and the installer's `install`, `export`, and read-only `adopt`

Maintainers verify a human-prepared draft before publication and the immutable Latest release afterwards, from a clean exact-source checkout. Both commands are read-only with respect to remotes and require `git` and `gh`.

```text
python3 scripts/verify-release.py candidate --version {{VERSION}} --source-commit {{EXACT_COMMIT}} --repository {{OWNER/NAME}}
python3 scripts/verify-release.py published --version {{VERSION}} --source-commit {{EXACT_COMMIT}} --repository {{OWNER/NAME}} --release-url https://github.com/{{OWNER/NAME}}/releases
```

## What's included

- **Shared instructions:** `AGENTS.md`, `CLAUDE.md`, and tool-specific integration files
- **Document system:** project baseline, design, TODO, review, and CI guidance
- **Skills:** `design-docs`, `project-analysis`, `review-round`, `bugfix`, `refactor`, and `pr-review`
- **Multilingual delivery:** `template/common/`, `locales/en/`, `locales/ko/`, the manifest, and the schema
- **Tools:** documentation and locale checks, export, release packaging and verification, and installation

Structure and adoption checklists: [English Template Guide](./locales/en/docs/template/TEMPLATE_GUIDE.md) and [Documentation Guide](./locales/en/docs/template/DOCS_GUIDE.md), or [Korean Template Guide](./locales/ko/docs/template/TEMPLATE_GUIDE.md) and [Documentation Guide](./locales/ko/docs/template/DOCS_GUIDE.md). These links show the latest source, which may include changes that are not released yet; check the structure of the version you installed in its own `docs/template/TEMPLATE_GUIDE.md`. This repository applies the Korean template to itself without project-scope skills; its maintainer rules are in the [Maintainer Guide](./docs/MAINTAINER.md). The template artifact contains no application code and no pipelines for a specific CI product; this repository runs its own quality gates on Buildkite (`.buildkite/`, [CI guide](./docs/CI.md)).

## Bundled skills

- **`design-docs`:** covers a new product's base design draft and turns structural or public-contract changes into the minimum necessary intent, specification, and execution plan before implementation.
- **`project-analysis`:** performs an explicitly requested, evidence-based whole-project assessment, read-only by default, and reaches a GO, conditional, no-go, or insufficient-evidence decision.
- **`review-round`:** runs an explicitly invoked review/fix cycle against the exact PR head and merges only after the configured gate passes and the user confirms.
- **`bugfix`:** when explicitly invoked, finds bugs and quality improvements in the repository and records them in a single report file; it does not fix code.
- **`refactor`:** when explicitly invoked, diagnoses structural problems and writes a single refactoring design-proposal draft file; it does not change code.
- **`pr-review`:** when explicitly invoked, reviews the named PR statically and publishes the review on that PR.

Codex, OMP, and the Grok Build Agents Window load the `.agents/skills/` copies; Claude Code loads the byte-identical `.claude/skills/` copies. The Grok Build Terminal UI (`grok`) does not read a project `.agents/skills/`. If you register the same skills in your tools (an app, a plugin, or a personal skill folder), pass `--skills agents` to `install` to leave out `.claude/skills/`, or `--skills none` to leave out both paths; the default `all` keeps both. With `adopt`, the same value moves those paths to `excluded` in `adoption-plan.json`, but `artifact/` still contains every skill and the installer does not delete skill files already in the project, so leave those paths out when you merge. Record the value in `docs/TEMPLATE_RECORD.md` and pass it again when you upgrade.

## Registering skills in apps (optional)

From `v7.0.0`, [GitHub Releases](https://github.com/jaff2836/coding-agent-docs-template/releases) has a ZIP bundle per app and locale for registering the skills one by one in the ChatGPT and Claude apps (`coding-agent-skills-<app>-<locale>-v<version>.zip`, where `<app>` is `chatgpt` or `claude`). From `v8.0.0`, each bundle also includes the optional skills `visual-design` and `game-quality`, which are not installed in repositories. Follow the `README.md` inside the bundle. These are not files to install in a repository. In the apps, only registration was checked; behavior in chats and the limit on automatic invocation are unverified. Registered skills are not updated by a new release. A `change-design` registration is not renamed automatically: add `design-docs` from the `v8.0.0` bundle and remove `change-design` after moving your repositories to `v8.0.0`.

## Release notes

Version-specific changes are in the [release notes](./CHANGELOG.md) ([Korean](./CHANGELOG.ko.md)).

## License

This template is distributed under the [MIT License](./LICENSE). Projects that adopt it should define their own license and security reporting process.
