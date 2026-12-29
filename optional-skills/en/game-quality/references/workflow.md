# Context and Baseline

Read this before starting the analysis. It settles what counts as evidence and which state is analyzed.

## 1. Context Sources

For each item, use the document if there is one; otherwise check the code and data directly. If a document exists but is empty or still a blank template, record "not filled in" and use what you confirm in code. If code cannot confirm it either, record "unverified".

| Item | When a document exists | When there is none |
|---|---|---|
| Game identity (genre, core fantasy, pillars, core loop, target players, platform, input device, session length) | Game design document or pitch, Project Overview in `AGENTS.md`, the Context section of `docs/00-PROJECT.md` | `README.md`, store page draft, code and data for the title screen, tutorial, and first stage |
| Engine, rendering, and audio setup | Technical design document | `ProjectSettings/`, `project.godot`, `*.uproject` and `Config/*.ini`, `Cargo.toml` features, render pipeline settings, FMOD or Wwise projects, audio bus and mixer settings |
| Tuning data | Balance or level design documents | Level, enemy, weapon, and drop tables (CSV, JSON, YAML, ScriptableObject, `.tres`, DataTable, and so on), magic numbers in code |
| Input handling | Control specification | Input maps (Input Actions, `[input]` in `project.godot`, Enhanced Input, and so on), where input is read (render frame or fixed tick), whether buffering and remapping exist |
| Performance targets and measurements | Performance budget document | Target FPS, resolution, and platform, existing profiler captures, benchmark scenes |
| Player evidence | Playtest records, telemetry, review and feedback summaries | Only what the user provides. Otherwise "unverified" |
| Check commands | Commands in `AGENTS.md` | Lint, typecheck, test, and build commands defined in configuration files, scripts, and CI settings, and the engine's headless test command |
| External contracts to keep | The Constraints section of `docs/00-PROJECT.md`, External Boundaries and Contracts and Core Design in the Current Architecture section, Compatibility Requirements in the Target Architecture section (unless it has a line starting with `**Status:** Proposed`) | Save data format, network protocol, replay and lockstep determinism, mod and script APIs, leaderboard rules, platform certification requirements |
| Invariants | The Project-specific Invariants section of `docs/REVIEW.md` | Core rules confirmed in code whose violation corrupts saves, blocks progress, enables cheating, or breaks synchronization |
| Things decided against | The Non-goals section of `docs/00-PROJECT.md` | Non-goals stated in the design document or `README.md` |
| Structure and decisions already agreed | The Target Architecture section (unless it has a line starting with `**Status:** Proposed`) and the Transition Plan section of `docs/00-PROJECT.md`, `Accepted` decisions in its Decisions section, its design document index, and long-term design documents whose Status is `Accepted` | Design document, existing design documents or ADRs, structure and design decisions confirmed in code comments |
| Not yet agreed | The Open Questions section of `docs/00-PROJECT.md`, a Target Architecture section that has a line starting with `**Status:** Proposed`, `Proposed` decisions in its Decisions section, and long-term design documents whose Status is not `Accepted`, `Rejected`, or `Superseded` | None |
| Rejected or deferred directions | The Rejected or Deferred Ideas section of `docs/00-PROJECT.md`, and long-term design documents whose Status is `Rejected` or `Superseded` | Rejections and deferrals confirmed in documents or comments |
| What is planned | In Progress, Next, Blocked, and Backlog in `docs/02-TODO.md`, and, when present, the phases of long-term design documents whose Status is `Accepted` that their execution source (a TODO item or change-specific PLAN) does not mark as completed or cancelled | Roadmap or content plan, and `TODO`, `FIXME`, and `HACK` comments that affect the structure |
| Changes in progress | Change folders under `docs/changes/` that are not completed or cancelled | None |
| Quality gates | `docs/CI.md` | Lint, typecheck, test, and build criteria already configured in the project |

- Do not run commands that still contain a `{{...}}` placeholder or are `N/A`; record them as "not configured".
- Do not count Completed or Cancelled items in `docs/02-TODO.md`, the copy templates under `docs/template/`, or placeholder examples such as `T-001` and `D-001` as plans or decisions.
- Long-term design documents are the documents that PROJECT's design document index links as long-term designs, the documents under `docs/designs/`, and the former path `docs/10-EXTENSION.md`. Even when the index lists a document, its Status decides whether it is agreed.
- Find document sections by heading name. If the number differs but the name matches, use that section.

## 2. Analysis Baseline

### 2.1 Choosing the Baseline

1. If the arguments name a baseline, follow it. For "the current working tree", follow §2.3; for "planning stage", follow §2.4; for a specific branch, tag, or commit, put that ref in place of the integration target and follow §2.2.
2. If none is named and there is practically no game code, use the **planning stage** (§2.4). If the current directory has no code but the integration target in 3 does, follow 3.
3. If none is named and the Git repository has `docs/02-TODO.md`, use the **integration target**. That is the ref named by `Integration target` in the document's Metadata; if the value is empty or still a placeholder, it is the remote's default branch (`refs/remotes/<remote>/HEAD`). If neither settles a ref, go to 4.
4. Otherwise, use the **current working tree**, whether or not it is a Git repository.

Before starting the analysis, state the baseline (path, ref, and commit, or the list of planning materials) and the proposal path in one line.

### 2.2 Integration Target Baseline

1. If the integration target is a remote ref, fetch only that remote with `git fetch <remote>`. `SKILL.md` §2 allows this fetch as an exception to its ban on external calls. If it fails, use the local ref as it is and record the failure in the proposal.
2. Create an analysis worktree with `git worktree add --detach <path> <ref>`. If the repository uses Git LFS, set the environment variable `GIT_LFS_SKIP_SMUDGE=1` for this command so that it does not download assets. Do not create a branch. The path is `<repository folder name>-game-quality-<YYYYMMDD-HHMM>` in the parent of the current working tree's top folder.
3. If that path already exists, do not delete it; stop and report.
4. Do all later reading and commands inside that worktree. Uncommitted changes in the original working tree are not analyzed.
5. The new worktree may lack untracked or unfetched files such as virtual environments, `node_modules`, engine caches, build output, and Git LFS assets. LFS assets may be pointer files instead of the content. Do not install or fetch them; record why something was not run or checked.

### 2.3 Current Working Tree Baseline

- Analyze the files in the current directory as they are. In a Git repository, record the branch, the `HEAD` commit, and whether there are uncommitted changes, and state in the proposal that uncommitted changes were included.
- Outside a Git repository, record the target directory path and the time of the analysis as the baseline.

### 2.4 Planning Stage Baseline

- Use the design document, description, video, screenshots, and request the user provided as evidence, and list them in the proposal.
- Everything about the implementation is "unverified". Skip the baseline checks ([analysis procedure](analysis.md) §1) and the collection of code evidence, and replace the structural proposal ([analysis procedure](analysis.md) §5) with the smallest skeleton that would be easy to polish if the game were started that way.
- Write the proposal in the current directory ([proposal format](proposal.md) §1).
