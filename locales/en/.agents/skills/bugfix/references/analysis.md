## 5. Procedure

### 5.1 Context and Baseline State

<!-- template-skill-shared:baseline-checks -->

- Gather context from the sources in §3.
- Run the checks that can run, in the order **lint → type check → tests → build → documentation check**, and record the exact commands and results (pass and failure counts, skips, and coverage when it can be measured).
- Do not run a command that still contains a `{{...}}` placeholder or is `N/A`; record it as "not configured".
- For a check that could not run because a tool or dependency is missing, do not assume it would pass; record why it did not run.

### 5.2 Structure

- Summarize each module's responsibility and dependencies, the layering, a representative data flow (input → processing → result), the external boundaries, and state ownership (where state lives and who changes it).
- In a large repository, read entry points, authentication and authorization, data storage, and external communication first, then core domain logic, build and deployment, and tests.
- Name any file or directory you did not read as "not reviewed". Do not claim a full analysis from a sample.

### 5.3 Search

Search against the criteria below. When `docs/REVIEW.md` has a Required Checks section, apply that list as well, and check each invariant from §3.1 one by one.

- **Correctness and contracts:** mismatches between documents or comments and actual behavior, violations of caller, implementor, or serialization contracts, confusion among `null`, empty, `false`, `0`, and missing values, errors in ranges, pagination, truncation, and aggregation
- **State, concurrency, and persistence:** shared state and leakage between invocations, missing `await`, cancellation, or retry handling in asynchronous work, non-atomic read-modify-write, weak transaction, idempotency, or partial-failure handling
- **Error and resource handling:** swallowed or undelivered errors from fallible operations, unhandled timeouts and non-zero exits, leaked files, locks, transactions, subprocesses, or temporary resources, paths that report success after failing
- **Security and trust boundaries:** authentication or authorization bypass, command, SQL, template, path, URL, and prompt injection, exposure of secrets, tokens, or personal data, missing validation of external or automation-generated input
- **Quality and performance:** duplicated logic, excessive concentration of responsibility and branching complexity, unclear names and hidden coupling, unnecessary I/O and computation bottlenecks

### 5.4 Verification and Judgment

- For each candidate, re-open the file and confirm that the problem actually holds and that no other path already handles it. Do not estimate line numbers.
- Give every item a severity (§6.1) and an evidence status (§6.2).
- When it is unclear whether a behavior is intended, do not assert; put it in the questions that need a decision.
- Do not drop an item that overlaps "already-known exceptions" (§3.2) or "planned work" (§3.1); cite the deferral ID, the `T-nnn`, or the path and phase ID of the long-term design document with it.
