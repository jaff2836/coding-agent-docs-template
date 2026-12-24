## 5. Procedure

### 5.1 Context and Baseline State

<!-- template-skill-shared:baseline-checks -->

- Gather context from the sources in §3.
- Run the checks that can run, in the order **lint → type check → tests → build → documentation check**, and record the exact commands and results (pass and failure counts, skips, and coverage when it can be measured).
- Do not run a command that still contains a `{{...}}` placeholder or is `N/A`; record it as "not configured".
- For a check that could not run because a tool or dependency is missing, do not assume it would pass; record why it did not run.

### 5.2 Current Structure

- Summarize module-level dependencies, the layering, a representative data flow (input → processing → result), the external boundaries, and state ownership (where state lives and who changes it).
- Record where the documented structure and the actual code differ. When `docs/00-PROJECT.md` has a Current Architecture section, compare against it.
- From "planned work" (§3.1) and "changes in progress" (§3.2), pick out the items that affect structure. When long-term design documents exist, also pick out their contracts and remaining phases that fall within the analysis scope; when there are none, skip this. When an item is ambiguous or looks already implemented, put it in the questions chapter ("Questions That Need a Decision" in §8.2).
- Name the areas you did not read as "not reviewed". Do not claim a full analysis from a sample.

### 5.3 Evidence

Confirm the following in fact. Without a measurement tool, count or read directly, write down the evidence, and say how you confirmed it.

- Hotspots: files with high size (line count), function length, branching and nesting complexity, inbound reference count (change blast radius), and outbound dependency count. When Git history exists, also check whether they overlap the files that change most often in `git log`.
- Circular dependencies, and layer inversions in which a lower module refers to a higher one
- Multiple responsibilities concentrated in one file or function, and one concept or duplicated rule scattered over several places
- Structure that is hard to test: global state, I/O, time, or randomness embedded in core logic, hidden coupling

### 5.4 Problem Definition

- Group the evidence into 3–6 structural problems. When the evidence supports fewer than three, do not pad; record what you found.
- For each problem, record the cost it actually creates (bugs, spreading change scope, untestability, performance loss) and the evidence status (§6.2).
- When it is unclear whether a design is intended, do not assert; put it in the questions chapter.

### 5.5 Comparing Alternatives

- Consider in order *can it be omitted → does the codebase already have it → standard library → platform built-in → an installed dependency*, then propose the minimum structural change needed.
- Present 2–3 candidate target structures. One of them must be **"keep the current structure + local improvements"**.

### 5.6 Recommendation and Migration Plan

Choose a recommendation and lay out a staged migration plan. When the evidence points to "keep the current structure + local improvements", recommend that.

- Give the stages of the migration plan stage IDs such as `S0` and `S1`, used only within this proposal.
- When a long-term design document overlaps in scope, state for each stage how it connects to that document's phases (refines the same phase, adds a new phase, or changes the order or completion criteria). When there is none, leave this out.
- Decide where the approved design goes with the table in §9 and write it in chapter 9 of the proposal.
