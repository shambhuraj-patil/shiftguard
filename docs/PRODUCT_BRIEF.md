# ShiftGuard — Product Brief

**Version:** 0.2
**Status:** Baseline approved for MVP planning
**Product category:** Developer infrastructure / release safety
**Initial users:** Backend engineers, platform engineers, QA engineers and release managers

## 1. Vision

Help engineering teams understand the consequences of proposed software changes before those changes are released.

ShiftGuard connects evidence from source code, database migrations, API contracts, dependencies and tests. It identifies selected compatibility and operational risks, explains why they matter, and presents actionable, traceable findings.

## 2. Problem

Modern applications are cross-layer systems. A change in one layer can invalidate assumptions in another:

- A database column is removed while application code still reads it.
- A response field or endpoint changes and breaks a client.
- A dependency upgrade introduces an incompatible interface.
- A configuration change invalidates an integration.
- A workflow is affected but relevant tests are absent or insufficient.
- A migration includes a potentially destructive or expensive operation.

Existing tools often provide focused checks. Teams still need to interpret results across tools and understand the combined impact of a change.

ShiftGuard's MVP focuses on a narrow, testable set of cross-layer checks rather than claiming universal code understanding.

## 3. Product promise

For a supported repository and pull request, ShiftGuard will:
1. Identify changed files and relevant code/schema/API artifacts.
2. Run supported deterministic analyzers.
3. connect findings to source evidence and affected components where possible.
4. classify findings using documented rules.
5. optionally generate an LLM explanation from bounded evidence.
6. provide a report that engineers can review and use in CI.

It will not guarantee that a release is safe or that every defect can be detected.

## 4. Users and jobs-to-be-done

### Backend engineer
"When I change an application, show me whether related database or API assumptions may have been broken."

### Platform / DevOps engineer
"When a pull request is proposed, give me consistent, machine-readable risk checks I can include in CI."

### QA engineer
"Show me which components and contracts changed so I can focus regression testing."

### Engineering lead / release manager
"Give me a traceable summary of unresolved risks and evidence before release."

## 5. MVP scope

### In scope
- GitHub repository and pull-request intake.
- Python source inventory and selected reference analysis.
- Alembic migration inspection.
- OpenAPI specification comparison.
- Dependency manifest change detection for supported Python formats.
- Deterministic rule-based findings and severity.
- Evidence references: file path, line/range where available, rule ID and analyzer version.
- Optional AI explanation of already-generated findings.
- Analysis status, history and report retrieval.
- GitHub Actions integration using a documented CLI or API contract.
- Tenant-aware organizations, projects and repository connections.
- Isolated worker execution for untrusted repository content.

### Out of scope for the first 60 days
- Universal multi-language static analysis.
- Guaranteed semantic understanding of arbitrary applications.
- Autonomous code modification or merging.
- Autonomous production deployment or release approval.
- Full Kubernetes orchestration.
- Enterprise SSO and complex policy administration.
- Full runtime tracing or production telemetry ingestion.
- Automatic remediation without human review.

## 6. Initial supported analysis

### Python
- Parse Python files using the standard-library AST.
- Inventory modules, imports, selected symbols and references.
- Report parse failures instead of silently skipping files.
- Treat dynamic imports, reflection and generated code as known limitations.

### Alembic
- Inspect migration operations and revision relationships.
- Flag selected destructive operations such as column/table drops and potentially risky type changes.
- Detect selected non-null additions or constraint changes requiring careful rollout.
- Identify application references to affected schema names where supported.
- Do not claim to prove lock duration or runtime impact from static migration text alone.

### OpenAPI
- Compare baseline and proposed OpenAPI documents.
- Detect selected breaking changes: removed paths/operations, removed parameters, required request fields, incompatible schema changes and response contract removals.
- Report uncertainty for unsupported or ambiguous schema constructs.

### Dependencies
- Detect added, removed and version-changed dependencies in supported Python manifests.
- Flag major-version changes as review signals, not proof of incompatibility.
- Vulnerability intelligence is a later integration unless a reliable source is explicitly selected.

## 7. Finding model

Every finding should include:
- `finding_id`
- `rule_id`
- `category`
- `severity`
- `title`
- `summary`
- `evidence[]`
- `affected_components[]` (possibly empty)
- `confidence`
- `limitations`
- `recommendation`
- `analyzer_name`
- `analyzer_version`

Evidence should include repository-relative path and line numbers when available. Missing evidence must be explicit.

## 8. Risk model

Initial severities: `critical`, `high`, `medium`, `low`, `info`.

Risk classification is deterministic and rule-driven. Each rule documents:
- trigger condition
- severity
- evidence required
- known false-positive cases
- test fixtures
- rule version

An aggregate report may summarize findings, but a single opaque AI-generated score must not replace individual findings.

## 9. AI responsibilities and restrictions

AI may:
- Explain a deterministic finding in plain language.
- Summarize multiple related findings.
- Suggest investigation steps and candidate tests.
- Produce structured output validated by Pydantic.

AI must not:
- Invent evidence or line numbers.
- silently change severity.
- override deterministic policy results.
- receive repository secrets or credentials.
- execute repository code or arbitrary tools.
- autonomously approve or deploy a release.

AI explanations must retain links to the underlying findings and be labeled as generated.

## 10. Success measures

MVP success is measured using a labeled fixture corpus:
- Precision and recall per implemented rule.
- Correct evidence path and line range for supported rules.
- Correct detection of seeded breaking OpenAPI changes.
- Correct detection of seeded risky migration patterns.
- Repeatability for identical repository inputs and analyzer versions.
- Tenant isolation tests passing.
- Worker isolation and timeout tests passing.
- CI output is actionable and machine-readable.
- Analysis duration and LLM cost are measured.

No accuracy percentage will be advertised until measured against a documented dataset.

## 11. Long-term evolution

- Phase 1: supported Python/Alembic/OpenAPI MVP.
- Phase 2: dependency graphs, configuration analysis, test-impact analysis and broader language support.
- Phase 3: multi-step engineering investigations, agent workflows, MCP integrations and human-approved remediation.
- Phase 4: organizational policies, multi-repository intelligence, integrations, audit features and scalable enterprise deployment.
