## 3. Evidence Priority

When information conflicts, use the following priority order.

1. Current code and actual configuration
2. Automated tests and CI configuration
3. Schemas, API specifications, migrations, and deployment configuration
4. `docs/00-PROJECT.md`, linked product and long-term designs, approved INTENT and SPEC documents, and ADRs
5. README files, operations documentation, examples, and comments
6. `docs/02-TODO.md`, change-specific PLANs, and other planning checklists

When a lower-priority document differs from stronger evidence, record it as a documentation-code mismatch. Determine separately whether the code violates the document's intent or the document is outdated.

## 4. Establish the Analysis Scope

At the start of the analysis, establish the following scope internally.

- Whether the target is the entire repository or a particular service, package, or directory
- Whether this is an analysis of the current state or a comparison against a particular branch, commit, or release
- Which perspectives matter most: architecture, security, operations, or adoption
- Whether runtime validation is required or static analysis is sufficient
- Whether the intended reader is a developer, manager, security specialist, or adoption decision-maker

Even if the scope is not fully explicit, proceed using safe and reasonable defaults. Ask the user only when required information is missing and would substantially change the result.

## 6. Rules for Analyzing Large Repositories

Do not attempt to read every file to the same depth. Allocate depth in this order.

1. Entry points, authentication and authorization, data storage, and external communication
2. Core domain logic and public APIs
3. Build, deployment, CI, and migrations
4. Tests and shared libraries
5. Examples, auxiliary scripts, and generated output

If you sample only representative files, state the sampling criteria and unreviewed areas. Do not claim to have analyzed the whole repository merely because the repository is large.

## 8. Completion Conditions

Finish the analysis when all of the following are true.

- You can explain the project's purpose and primary users
- You traced at least one execution path or major data flow
- You identified the core technologies and the role of each
- You examined test, CI, and deployment configuration
- You prioritized security, correctness, and operational risks with evidence
- You identified the major mismatches between documentation and code
- You stated the areas that could not be validated
- You provided an adoption decision and its prerequisites

If further exploration would not change the conclusion or risk priorities, finish the analysis and write the result.
