# ShiftGuard

**Cross-Layer Release & Database Migration Safety Platform**

ShiftGuard analyzes proposed software changes across source code, database migrations, API contracts, dependencies, configuration and tests. It produces deterministic, evidence-backed risk findings and AI-assisted explanations to help engineering teams make safer release decisions.

## Product status

- Stage: 60-day MVP
- Initial stack: Python 3.12, FastAPI, Pydantic v2, PostgreSQL, SQLAlchemy 2.0, Alembic, React, Docker, GitHub Actions
- Initial analysis target: Python repositories using FastAPI, PostgreSQL and Alembic
- Release posture: advisory findings and configurable CI checks; no autonomous production deployment approval

## Core capabilities

1. GitHub repository and pull-request intake.
2. Python source and dependency analysis.
3. Alembic migration risk analysis.
4. OpenAPI compatibility analysis.
5. Cross-layer impact correlation.
6. Deterministic risk scoring with evidence.
7. AI-assisted finding explanations.
8. Analysis history and GitHub Actions reporting.

## Architectural principles

- Modular monolith for the control plane.
- Isolated workers for repository analysis.
- Tenant-aware authorization and data access.
- Deterministic rules control risk outcomes; LLMs explain findings.
- Repository content is untrusted input.
- Every finding should identify evidence and analyzer provenance.
- Human review remains required for consequential actions.

## Documentation

- [Product brief](docs/PRODUCT_BRIEF.md)
- [Architecture](docs/ARCHITECTURE.md)
- [MVP acceptance criteria](docs/MVP_ACCEPTANCE.md)
- [Implementation plan](docs/IMPLEMENTATION_PLAN.md)
- [Architecture decisions](docs/decisions/)

## Local development

The initial development environment targets Python 3.12.10 and Docker. Frontend setup will be added after Node.js is installed and the backend foundation is verified.

No production credentials, repository secrets or customer documents belong in Git.
