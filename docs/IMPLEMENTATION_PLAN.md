# ShiftGuard — Implementation Plan

## Delivery strategy

Build a modular monolith control plane and a separate isolated worker. Implement a vertical slice early: submit a repository snapshot, run one deterministic analyzer, persist a finding, and retrieve a report. Add analyzers incrementally.

## Milestone 0 — Foundation
- [ ] Confirm Python 3.12 environment and Git identity.
- [ ] Add `.gitignore`, pinned dependency strategy and project configuration.
- [ ] Add FastAPI application factory and health endpoint.
- [ ] Add settings and structured logging.
- [ ] Add pytest configuration and first CI workflow.
- [ ] Add Docker Compose for API and PostgreSQL.
- [ ] Document local setup.

**Exit:** clean startup, health test, CI green.

## Milestone 1 — Persistence and tenant boundary
- [ ] Define organization, user, membership and project entities.
- [ ] Configure SQLAlchemy 2.0 session lifecycle.
- [ ] Add Alembic migrations.
- [ ] Implement tenant-aware repository access patterns.
- [ ] Add cross-tenant denial tests.

**Exit:** clean database migration and tenant-isolation integration tests.

## Milestone 2 — Analysis job vertical slice
- [ ] Define analysis run and job domain models.
- [ ] Add submission/status/report endpoints.
- [ ] Add a local worker interface and job lifecycle.
- [ ] Create a safe fixture-based repository snapshot input.
- [ ] Persist analyzer output and evidence.

**Exit:** one submitted fixture analysis produces a retrievable report.

## Milestone 3 — First deterministic analyzers
- [ ] Python file inventory and AST parse analyzer.
- [ ] Alembic migration operation analyzer.
- [ ] Rule registry and normalized finding schema.
- [ ] Golden fixtures and regression tests.

**Exit:** known fixture risks are detected with correct evidence.

## Milestone 4 — API and dependency checks
- [ ] OpenAPI baseline/head comparison.
- [ ] Supported Python dependency manifest parser.
- [ ] Compatibility rule tests.
- [ ] Analyzer failure isolation.

**Exit:** reports combine multiple analyzer results.

## Milestone 5 — GitHub and isolated worker
- [ ] Select and document GitHub integration model.
- [ ] Verify webhook signatures.
- [ ] Retrieve immutable commit snapshots.
- [ ] Implement disposable isolated worker execution.
- [ ] Add timeout, resource and network restrictions.
- [ ] Add integration tests.

**Exit:** a real test repository can be analyzed without executing repository code.

## Milestone 6 — Risk report and AI explanations
- [ ] Deterministic risk policy.
- [ ] Evidence aggregation.
- [ ] LLM provider adapter.
- [ ] Pydantic structured explanation schema.
- [ ] Secret filtering, timeout, retry and token limits.
- [ ] Verify AI cannot alter rule severity.

**Exit:** report contains deterministic findings and optional bounded explanations.

## Milestone 7 — CI, UI and deployment
- [ ] GitHub Actions example.
- [ ] Machine-readable CI output and advisory status.
- [ ] Minimal React dashboard.
- [ ] Docker deployment.
- [ ] Operational metrics and cost tracking.
- [ ] Demo repository, documentation and video.

**Exit:** reproducible end-to-end MVP demonstration.

## Working agreement
- Implement one vertical slice at a time.
- No arbitrary repository code execution.
- Every analyzer rule requires positive and negative fixtures.
- No secrets in source control.
- No production deployment without explicit verification.
- Keep changes small and reviewable.
