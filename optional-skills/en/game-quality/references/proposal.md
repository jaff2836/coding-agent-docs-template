# Proposal Format

## 1. Location and Name

If the top folder of the analysis baseline has `docs/`, write `docs/game-quality-rfc.md`; otherwise write `game-quality-rfc.md` at the top. With the integration target or a named ref as the baseline, write it inside the analysis worktree; with the planning stage as the baseline, write it in the current directory. If a file with that name exists, do not overwrite it; append `-<YYYYMMDD-HHMM>` to the name. If that name exists too, append `-2`, `-3`, and so on until the name is free.

## 2. Body

Write the proposal in English in the format below. Under the first line, state that the status is `Draft`. Keep code identifiers, file paths, configuration keys, commands, code quotes, and the original titles of games and talks verbatim.

````markdown
## 1. Summary
- Main conclusion (first paragraph): the three changes that would improve this game most
- Analysis baseline: path, kind (integration target / named ref / current working tree / planning stage), ref and commit hash, whether uncommitted changes are included, fetch result, and the list of materials for the planning stage
- Summary of the recommendation, expected size (number of phases and affected modules), the biggest risk, the most promising idea

## 2. Game Identity
- Core fantasy, pillars, core loop (second, minute, session, long term), target players, platform, input, session length, genre and the genre criteria applied, with a confidence for each
- Three pillar filter questions

## 3. Current State
- Structure diagram (Mermaid): input → gameplay → feedback (VFX, SFX, camera, vibration) → rendering and audio, and where tuning data lives
- Quality scorecard
  | Axis | Score (1-5, not applicable, not built, unverified) | Evidence and method | Biggest gap | Confidence |
- Baseline state: commands and results for lint, typecheck, tests, build, documentation check, and frame time measurement, with reasons for anything not configured or not run
- Areas not reviewed

## 4. Reference Board
| Reference (work or talk) | What it does (behavior, numbers) | Why it works | What to carry over | What not to carry over | Source link | Reference status | What was checked |

## 5. Quality Diagnosis
For each problem, by axis: description / evidence (`file:line`, measured value and how it was obtained) / what the player feels / perceived impact / confidence

## 6. Difficulty Curve
- Breakdown of the challenge and skill chain (order of introduction)
- For a game without stages, the horizontal axis chosen (number of games, progress within one game, opponent level)
- Current curve (estimated) and target curve. Example:
  ```mermaid
  xychart-beta
      title "Intensity curve (first line: current estimate, second line: target)"
      x-axis ["1-1", "1-2", "1-3", "1-Boss", "2-1", "2-2", "2-3", "2-Boss"]
      y-axis "Intensity" 0 --> 10
      line [3, 3, 6, 9, 4, 8, 8, 10]
      line [2, 4, 5, 7, 3, 5, 7, 8]
  ```
- Section table
  | Section | New element | Structure (introduction, development, twist, combination) | Intensity (1-10) | Knob raised | Rest section | Cost of failure (retry time, checkpoint) | Target attempts |
- Hidden forgiveness devices and starting values
- Range of difficulty: optional easier and harder modes, policy for automatic adjustment (metric, knobs, limits, damping, disclosure)
- Measurement plan: metrics, how they are collected, hypothesized values

## 7. Inventive Ideas ("Can a Game Do That?")
For each idea:
- One-line pitch
- The moment the player first meets it and the expected reaction
- The pillar or diagnosed problem it connects to
- Precedent or technical basis (source, reference status, what was checked) and feasibility (`proven`, `plausible`, `moonshot`)
- Implementation sketch: systems, data, and engine features needed, and the effect on the frame budget
- Cost (S/M/L) and risk (performance, accessibility, IP, patents, platform policy)
- A prototype experiment of one to three days, with success and stopping criteria
At the end, one line for each rejected candidate, with the reason

## 8. Structural Proposal and Alternatives
| Alternative | Problems solved | Ideas made possible | Cost and size | Risk and rollback | Affected area | Relationship to existing decisions and designs |
Below the table: strengths and weaknesses of each alternative, reasons for rejection, reason for the recommendation
- Target structure diagram (Mermaid)
- Responsibilities and public interface of each module
- Current → target mapping: what moves where
- Fit with plans: where planned items and changes in progress that affect the structure land in the target structure
- Relationship to existing decisions and external contracts: decisions kept, extended, or replaced, and compatibility conditions

## 9. Delivery Plan
Start with phase 0, measurement and safety net. For each phase:
- Goal and scope of change (modules, files, data)
- Kind: structure (behavior preserved) / feel and balance (intended change) / prototype
- Prerequisites, including overlapping planned items and changes in progress
- How compatibility is kept and how to roll back, including toggles
- Completion criteria: tests and checks that must pass, plus playtest questions or metrics for changes to feel
- Relative size (S/M/L)
- Temporary code left after the phase (adapters, dual paths, comparison toggles) and when it is removed

## 10. Not Doing
Changes and ideas considered but excluded (non-goals, pillar mismatch, rejected alternatives), with reasons

## 11. Bugs Found During the Analysis
ID, location (`file:line`), symptom and conditions, evidence, severity (P0-P3), confidence (verified, inference, unverified)

## 12. After Approval
Only propose the items to update together before implementation once approved. Do not create files.
- Existing documents and sections that need an update, including the game design document
- Checklist for external contracts, save migration, and backward compatibility
- Effect on invariants
- In a repository with `docs/template/DESIGN_DOCS_GUIDE.md` (`docs/template/DESIGN.md` in older versions): a candidate change ID (`<UTC date>-<slug>`) and format (combined `01-CHANGE.md` or separate INTENT, SPEC, and PLAN), where each chapter of this proposal would go, and drafts of the `docs/00-PROJECT.md` sections and `docs/02-TODO.md` items to update

## 13. Questions That Need a Decision
What the user must answer before work can continue, such as whether a design is intentional, confirmation of an inferred identity, adopting a new dependency or middleware, and IP or patent checks. Add nothing after this chapter.
````
