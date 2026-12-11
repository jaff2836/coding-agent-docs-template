### 9.2 Format

```markdown
## 1. Current State
- Summary of the main conclusion (first paragraph): counts by severity and the one or two most important items
- Analysis baseline: path, baseline kind (integration target / named ref / current working tree), ref and commit hash, whether uncommitted changes are included, fetch result
- Commands run and results for lint, type check, tests, build, and documentation check (pass and failure counts, skips, coverage), and reasons for anything not configured or not run
- Structure summary (10 lines or fewer)
- Areas not reviewed

## 2. Findings (by severity, all listed)
List bugs (behavior changes) and quality improvements (behavior-preserving) separately. For each item:
- ID / category (bug, security, performance, maintainability) / severity (P0–P3) / evidence status (verified, inference, unverified)
- Location: `file:line`
- Problem and evidence: trigger or execution sequence, the code quotation that proves it, user and system impact
- Minimal safe fix direction (one or two lines)
- Risk and verification: the test that confirms it, or the red-green regression test to add first
- Related plans and exceptions: overlapping `T-nnn`, deferral ID, long-term design document path and phase ID, `TODO`/`FIXME` location (omit when none)

## 3. Recommended First Work
The 3–5 items to handle first, and why

## 4. Questions That Need a Decision
What the user must answer before work can proceed, such as whether a behavior is intended
```
