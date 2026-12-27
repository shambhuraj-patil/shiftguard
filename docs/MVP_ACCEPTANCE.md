# ShiftGuard — MVP Acceptance Criteria

**Release target:** Day 60
**Acceptance style:** Evidence-based; every criterion must have a test, demo or recorded verification.

## A. Repository intake
- [ ] A user can register a supported GitHub repository through the approved integration flow.
- [ ] Repository identity and selected commit SHA are stored.
- [ ] Pull request base and head SHAs are validated.
- [ ] Invalid or unauthorized repository requests are rejected.
- [ ] Webhook signatures are verified before processing.

## B. Analysis lifecycle
- [ ] A user can submit an analysis run.
- [ ] The API returns an analysis-run identifier.
- [ ] Job states are persisted and observable.
- [ ] Duplicate submissions can be handled idempotently.
- [ ] Partial analyzer failure is represented accurately.
- [ ] The report references the exact analyzed commit.

## C. Python analyzer
- [ ] Python files are inventoried.
- [ ] AST parsing identifies supported syntax structures.
- [ ] Parse failures are reported with file references.
- [ ] Supported imports/references can be linked to changed files.
- [ ] Dynamic-analysis limitations are documented.

## D. Alembic analyzer
- [ ] Migration revisions and parent relationships are inspected.
- [ ] Seeded table/column drop operations are detected.
- [ ] Seeded risky type/constraint changes are detected where supported.
- [ ] Findings include migration file and operation evidence.
- [ ] Rule tests include expected positives and negatives.

## E. OpenAPI analyzer
- [ ] Baseline and proposed specifications can be loaded.
- [ ] Removed paths/operations are detected.
- [ ] Selected breaking request/response changes are detected.
- [ ] Compatible changes do not trigger known false-positive rules.
- [ ] Findings identify the affected operation/schema.

## F. Dependency analyzer
- [ ] Supported Python dependency manifests are parsed.
- [ ] Added, removed and changed versions are reported.
- [ ] Version changes are not misrepresented as confirmed vulnerabilities.
- [ ] Unsupported manifest formats fail clearly.

## G. Risk and evidence
- [ ] Findings follow a versioned schema.
- [ ] Severity comes from deterministic rules.
- [ ] Each finding identifies rule and analyzer versions.
- [ ] Evidence includes file path and line/range where available.
- [ ] Unknown or incomplete evidence is explicitly represented.
- [ ] Aggregate report does not hide individual findings.

## H. AI explanations
- [ ] AI explanations are optional.
- [ ] Only bounded, approved evidence is sent to the provider.
- [ ] Repository secrets and credentials are excluded.
- [ ] Structured outputs are validated.
- [ ] Provider errors/timeouts do not erase deterministic findings.
- [ ] AI cannot change severity or CI policy result.
- [ ] Generated explanations are labeled as AI-generated.

## I. CI integration
- [ ] A documented GitHub Actions example can submit or retrieve analysis.
- [ ] CI receives a machine-readable result.
- [ ] Configured policy maps findings to pass/warn/fail.
- [ ] Advisory mode is the default.
- [ ] Blocking behavior is explicit and configurable.

## J. Security and tenancy
- [ ] Tenant-owned records are isolated.
- [ ] Cross-tenant read/write attempts are rejected.
- [ ] Repository content is not executed in the API process.
- [ ] Worker execution is isolated and resource-limited.
- [ ] Worker network access is denied by default.
- [ ] Secrets are not written to logs or AI prompts.
- [ ] Webhook validation and replay protections are tested.

## K. Operations and delivery
- [ ] Docker-based local startup is documented.
- [ ] Database migrations run from a clean database.
- [ ] Unit and integration tests run in CI.
- [ ] Structured logs include correlation IDs.
- [ ] Analysis duration and AI usage/cost are observable.
- [ ] README explains setup, supported checks and limitations.
- [ ] A reproducible demo repository and demo video are available.

## Release gate

The MVP is not accepted solely because the UI works. All security-critical criteria, core analyzer tests, tenant-isolation tests and report-evidence checks must pass. Any deferred criterion must be explicitly documented with rationale and owner.
