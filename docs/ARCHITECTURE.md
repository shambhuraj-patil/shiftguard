# ShiftGuard — Architecture Specification

**Version:** 0.2
**Architecture decision:** Modular monolith control plane + isolated analysis workers

## 1. Architecture overview

ShiftGuard has two trust zones:

1. **Control plane:** trusted application services that manage users, tenants, repositories, analysis requests, findings and reports.
2. **Analysis plane:** isolated workers that process untrusted repository content under strict resource and network restrictions.

The control plane must never execute arbitrary repository code.

## 2. Logical components

### API / control plane
- FastAPI application.
- Authentication and authorization.
- Tenant, project and repository management.
- Analysis submission and status endpoints.
- Report and finding retrieval.
- GitHub webhook verification.
- Audit event recording.

### Domain layer
- Organization / tenant.
- User and membership.
- Project.
- Repository connection.
- Pull request / commit snapshot.
- Analysis run.
- Analyzer execution.
- Finding and evidence.
- Policy result.
- AI explanation.

### Orchestration service
- Validates analysis requests.
- Creates immutable analysis-run records.
- Resolves the permitted repository snapshot.
- Schedules analyzer jobs.
- Tracks job lifecycle and retries.
- Aggregates analyzer outputs.
- Invokes risk policy evaluation.
- Requests optional AI explanations.
- Publishes a completed report.

### Analyzer modules
- Python AST analyzer.
- Alembic migration analyzer.
- OpenAPI compatibility analyzer.
- Python dependency manifest analyzer.
- Later: configuration and test-impact analyzers.

Each analyzer should implement a stable interface and return normalized findings. Analyzer failures must be isolated and visible in the report.

### Risk engine
- Applies versioned deterministic rules.
- Normalizes severity and category.
- Preserves rule provenance.
- Aggregates findings without hiding individual results.
- Produces CI status according to explicit policy configuration.

### AI explanation service
- Receives only selected findings and bounded evidence.
- Uses provider adapters.
- Validates structured outputs.
- Applies timeouts, retries, token limits and cost controls.
- Stores model/provider metadata.
- Does not modify deterministic findings.

### Worker runtime
- Downloads a specific commit snapshot through controlled integration.
- Verifies repository and commit identity.
- Uses a disposable workspace/container.
- Runs analyzers without executing project code.
- Applies CPU, memory, disk and wall-clock limits.
- Uses read-only input where practical.
- Denies outbound network access by default.
- Deletes workspace data after processing, subject to documented retention policy.

## 3. Deployment topology

Initial deployment:
- One FastAPI control-plane service.
- PostgreSQL.
- A separate worker process/container.
- React frontend.
- Optional object storage for permitted report artifacts.
- GitHub integration.

Local development may use Docker Compose. Production deployment can later use AWS managed services, but cloud-specific services must remain behind interfaces where practical.

Potential AWS evolution:
- ECS/Fargate for API and isolated worker tasks.
- RDS PostgreSQL.
- S3 for approved artifacts.
- SQS for job dispatch.
- Secrets Manager for credentials.
- CloudWatch for logs and metrics.
- WAF / load balancer as deployment requirements mature.

Do not introduce all AWS services in the MVP before workload and cost needs are known.

## 4. Data model (initial logical entities)

- `organizations`
- `users`
- `organization_memberships`
- `projects`
- `repositories`
- `repository_credentials` (secret references only; never raw secrets in ordinary rows/logs)
- `analysis_runs`
- `analysis_jobs`
- `analyzer_results`
- `findings`
- `finding_evidence`
- `risk_policies`
- `policy_evaluations`
- `ai_explanations`
- `audit_events`

Every tenant-owned record must carry an organization/tenant ownership relationship. Authorization must be enforced server-side on every access path. PostgreSQL row-level security may be evaluated as defense in depth; it does not replace application authorization.

## 5. Analysis lifecycle

1. User or verified GitHub event requests analysis.
2. API authenticates the actor and resolves tenant/project/repository permissions.
3. API creates an immutable analysis run referencing base and head commits.
4. Orchestrator schedules jobs.
5. Worker obtains the exact repository snapshot through controlled retrieval.
6. Worker inventories supported files and runs analyzers.
7. Each analyzer emits normalized findings and evidence.
8. Orchestrator validates and persists results.
9. Risk engine applies versioned deterministic rules.
10. Optional AI service explains selected findings.
11. Report is finalized and CI status is returned.
12. Audit and operational metrics are recorded.

## 6. API surface (proposed MVP)

- `POST /api/v1/organizations`
- `GET /api/v1/organizations/{organization_id}`
- `POST /api/v1/projects`
- `POST /api/v1/repositories`
- `GET /api/v1/repositories/{repository_id}`
- `POST /api/v1/analysis-runs`
- `GET /api/v1/analysis-runs/{analysis_run_id}`
- `GET /api/v1/analysis-runs/{analysis_run_id}/findings`
- `GET /api/v1/analysis-runs/{analysis_run_id}/report`
- `POST /api/v1/webhooks/github`

Exact request/response contracts will be defined before implementation. Authentication mechanism and GitHub App installation flow will be selected in an ADR before credentials are handled.

## 7. Security boundaries

- Repository files are untrusted data.
- No `pip install` or build scripts from analyzed repositories in the MVP worker.
- No execution of tests from an untrusted repository in the initial analysis worker.
- No privileged Docker socket mounted into workers.
- No host filesystem mounts beyond a dedicated disposable workspace.
- Network egress denied by default.
- Worker receives only the repository snapshot and scoped job metadata required.
- Credentials are short-lived/scoped where supported and never included in prompts.
- Secrets are redacted from logs and AI context.
- Webhooks require signature verification and replay protection.
- Tenant authorization is checked on reads, writes, job dispatch and report retrieval.
- Retention and deletion behavior must be documented.

## 8. Reliability and operations

- Idempotency key for analysis submission.
- Explicit job states: queued, running, succeeded, partially_succeeded, failed, cancelled.
- Bounded retries for transient failures.
- No retry for invalid or unauthorized requests.
- Analyzer timeouts and per-analyzer failure reporting.
- Structured logs with correlation IDs.
- Metrics: queue delay, analysis duration, analyzer failure rate, findings count, token usage and provider cost.
- Health and readiness endpoints.
- Database migrations tested against supported PostgreSQL versions.

## 9. Testing strategy

- Unit tests for every risk rule and analyzer fixture.
- Integration tests for API, database and job lifecycle.
- Contract tests for GitHub and LLM adapters.
- Security tests for tenant isolation, webhook validation and secret redaction.
- Worker isolation tests for timeout, resource limits and denied network access.
- Golden repository fixtures with expected findings.
- Regression tests for false positives and false negatives.

## 10. Known MVP limitations

- Static analysis cannot prove runtime behavior.
- Python AST cannot fully resolve reflection or dynamic imports.
- A textual schema reference may be ambiguous.
- OpenAPI comparison depends on accurate baseline and proposed specifications.
- Migration risk depends on database engine/version, table size, workload and deployment strategy.
- Absence of a finding does not prove a release is safe.

All reports must communicate relevant limitations.
