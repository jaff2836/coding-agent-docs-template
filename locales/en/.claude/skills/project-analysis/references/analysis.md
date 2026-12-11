## 5. Analysis Procedure

### 5.1 Confirm the Repository Baseline

Check the following first.

- The repository root and major subprojects
- The current branch or target state for the analysis
- Existing changes in the worktree
- `AGENTS.md` and instructions in subdirectories
- `docs/00-PROJECT.md`, `docs/02-TODO.md`, linked product and long-term designs, actual change-specific INTENT, SPEC, and PLAN documents, and ADRs
- README files, the license, contribution guides, and the security policy

Keep existing user changes separate from the analysis target; do not modify or revert them. Do not count copy templates in `docs/template/changes/` as actual designs or active work.

### 5.2 Build a Project Inventory

Explore the following files first to identify the technical composition.

- Package and dependency declarations
- Lockfiles and workspace configuration
- Build, test, lint, and type-check configuration
- Container, IaC, CI/CD, and release configuration
- Application entry points and primary library entry points
- Environment-variable examples and configuration schemas
- Database schemas and migrations
- API specifications, event schemas, and protocol definitions

Read low-analysis-value areas such as generated output, caches, vendored code, and complete lockfile contents in detail only when necessary.

### 5.3 Verify the Product Purpose and Features

Do not merely repeat the documentation. Verify implementation through actual entry points, routes, commands, public APIs, and major UI flows.

Summarize the following.

- The problem being solved and primary use cases
- Target users and operators
- Implemented core features
- Features described in documentation but lacking implementation evidence
- Experimental features, features behind flags, and incomplete paths
- Explicitly unsupported scope

### 5.4 Analyze the Technology Stack and Execution Model

Check the following.

- Languages, runtimes, frameworks, and core libraries
- Minimum or pinned versions and compatibility ranges
- Package managers and build systems
- Whether the architecture is a single application, monolith, modular monolith, separated services, or a library
- Synchronous and asynchronous execution models and background work
- Boundaries among processes, threads, queues, schedulers, and external services
- Use of data stores, caches, message brokers, and file systems

Do not merely list technology names. Explain what responsibility each technology serves.

### 5.5 Trace Architecture and Data Flow

Select at least one representative user or system flow and trace it end-to-end.

For example:

1. Where does input enter?
2. Where is it authenticated, validated, and normalized?
3. Which layers and modules does it pass through?
4. Where is state stored or cached?
5. Under what contracts does it communicate with external systems?
6. How are success, failure, retry, and cancellation results returned?

Check the following structural properties.

- Separation of responsibilities among layers and modules
- Dependency direction and circular dependencies
- Coupling between domain logic and framework code
- Boundaries between public interfaces and internal implementations
- Duplicate implementations and de facto single points of failure
- Extension points, plugins, or adapter structures

Use a simple Mermaid diagram or directory tree only when the relationships are complex. Do not add relationships to the diagram that are not verified in code.

### 5.6 Evaluate Code Quality and Design

Examine representative and high-risk modules from the following perspectives.

- Clarity of names and responsibilities
- Function and module size and cohesion
- Duplicate logic and the scope of change propagation
- Error classification, propagation, recovery, and logging
- Input validation and handling of null, empty, false, and zero values
- State management, concurrency, transactions, and idempotency
- Resource lifetime and cleanup paths
- Configuration defaults and precedence
- Stability and backward compatibility of public APIs
- Architectural and design patterns in use and their actual consistency

Prioritize structural problems that affect failure risk and change cost over stylistic preferences.

### 5.7 Evaluate Tests and Quality Gates

Check the following.

- The presence and role of unit, integration, contract, E2E, and regression tests
- Coverage of critical success and failure paths
- Test isolation, determinism, and external dependencies
- Realism of fixtures, mocks, and test data
- Checks actually run in CI
- Steps whose failures are ignored or which do not run because of conditions
- Agreement between local and CI commands
- If coverage figures exist, their meaning and limitations

Do not treat the absence of tests as a defect by itself. Explain specifically that risky behavior lacks a validation mechanism and what impact that has.

### 5.8 Evaluate Security and Trust Boundaries

Prioritize the following.

- Where authentication and authorization are applied
- Validation and encoding of user-controlled and external input
- Possibilities for command, SQL, template, path, URL, and prompt injection
- File access and path traversal
- SSRF and external-request restrictions
- Exposure of secrets in storage, transit, logs, and build artifacts
- Deserialization and upload handling
- Session, token, cookie, and CORS configuration
- Dependency and supply-chain trust boundaries
- CI workflow permissions and pinning of external Actions
- Validation when model or automation output leads to privileged actions

Do not state an assumption as a security vulnerability unless an attack path and impact have been confirmed; classify it as an unverified risk instead.

### 5.9 Evaluate Performance and Scalability

Check the following.

- Time and space complexity per request or task
- Repeated I/O, N+1 queries, and unnecessary serial execution
- Large inputs, pagination, batching, and backpressure
- Cache keys, invalidation, and consistency
- Connection pools, queues, workers, and rate limits
- Timeouts, retries, exponential backoff, and duplicate execution
- Memory leaks and unbounded collection or log growth

If benchmarks or operational metrics are unavailable, do not state performance problems conclusively. Distinguish bottleneck candidates visible in the code from methods for validating them.

### 5.10 Evaluate Run and Deployment Readiness

Check the following.

- Required runtimes, tools, and external services
- Required and optional environment variables and their defaults
- Differences among development, test, staging, and production configurations
- Initialization, seed, migration, and rollback procedures
- Health checks, readiness, and graceful shutdown
- Logs, metrics, tracing, and alerting
- Backup, recovery, and incident-response procedures
- Container images, deployment artifacts, and files that must be included
- Operational permissions and network requirements

State when actual operating procedures are undocumented or differ from the automation.

### 5.11 Check Documentation-Code Alignment

When `docs/00-PROJECT.md`, linked product and long-term designs, approved change specifications, `docs/02-TODO.md`, or a change-specific PLAN that owns detailed execution state exists, compare the following.

- Goals and current implementation
- The accepted architecture and actual dependency structure
- Items marked complete and supporting code and test evidence, including the revision or worktree to which that evidence applies
- Completion of branch implementation and validation versus completion of integration, release, and support validation for the designated target
- Duplication of detailed task and validation state between the global TODO and a change-specific PLAN
- Planned items versus already deployed implementations
- Whether rejected or deferred designs remain presented as current work
- Run and deployment documentation versus actual commands and configuration

If documentation is missing, you may propose a draft in the analysis result, but do not create files unless the user requested it.

### 5.12 Prioritize Risks and Technical Debt

Include the following information for each risk.

- Severity: Critical, High, Medium, Low
- Evidence status: Verified, Inference, Unverified
- Evidence: file, symbol, configuration, or execution result
- Triggering condition
- Impact
- Recommended action
- Timing: Immediate, Before adoption, Next release, Long-term improvement

Do not inflate the list with multiple symptoms that derive from the same root cause.

Risk severity and defect severity (P0–P3) rest on different criteria, so do not convert one into the other. When both scales appear in one report, say which scale each value uses.

### 5.13 Make an Adoption Decision

Conclude with one of the following.

- **GO:** Suitable for the current purpose with no critical prerequisites
- **CONDITIONAL GO:** Suitable after the stated prerequisites are met
- **NO-GO:** Too risky to adopt in its current state and requires structural improvements
- **INSUFFICIENT EVIDENCE:** The decision must be deferred because critical evidence is unavailable

The conclusion must include all of the following.

- Rationale for the decision
- Applicable use scope
- Required actions before adoption
- Acceptable residual risks
- Conditions for reevaluation
