# ShiftGuard

**Cross-Layer Release & Database Migration Safety Platform**

ShiftGuard helps engineering teams identify risks in software changes before they reach production.

A code change can affect more than the files modified in a pull request. It can introduce database migration problems, break API contracts, change dependencies, invalidate configuration assumptions, or impact other parts of an application.

ShiftGuard analyzes these changes across multiple layers and produces evidence-backed findings that help teams understand potential risks before release.

## The problem

Traditional code reviews and isolated migration checks can miss risks that emerge from interactions between different application layers.

For example:
- A code change may depend on a database column that does not exist yet.
- A migration may remove or rename a column still used by application code.
- An API change may break existing consumers.
- A dependency or configuration change may affect application behavior.
- A change in one component may have consequences for other components.

ShiftGuard aims to connect these signals into a unified release-risk analysis.

## Core capabilities

The platform is being developed around these capabilities:

- **Repository analysis:** Inspect relevant source code and project structure.
- **Database migration analysis:** Identify potentially dangerous schema changes and migration patterns.
- **API contract analysis:** Detect potentially incompatible API changes.
- **Dependency analysis:** Identify relevant dependency changes and risks.
- **Configuration analysis:** Examine changes that may affect application behavior.
- **Cross-layer impact analysis:** Correlate findings across application components.
- **Evidence-backed risk findings:** Explain what was detected and identify the supporting evidence.
- **AI-assisted explanations:** Make technical findings easier to understand without allowing AI to determine the underlying risk outcome.
- **CI integration:** Surface findings during the software development and review workflow.

## Design principles

- Deterministic analysis rules are responsible for risk findings.
- Every finding should include traceable evidence and analyzer provenance.
- AI assists with explanations, not authoritative risk decisions.
- Repository content is treated as untrusted input.
- Repository analysis runs within isolated execution boundaries.
- Consequential release decisions remain under human control.
- Tenant data and repository access must be isolated.

## Intended workflow

1. Connect a repository or submit a proposed change.
2. Analyze relevant source code, migrations, API contracts and configuration.
3. Correlate potential cross-layer impacts.
4. Review findings, severity and supporting evidence.
5. Use the results in engineering review and CI workflows.

## Current development scope

ShiftGuard is under active development. Its initial supported analysis scope focuses on Python applications using FastAPI, PostgreSQL and Alembic. Capabilities and supported technologies will expand as the platform evolves.

ShiftGuard initially provides advisory findings and CI checks. It does not autonomously approve or deploy production changes.

## Documentation

- [Product brief](docs/PRODUCT_BRIEF.md)
- [Architecture](docs/ARCHITECTURE.md)
- [MVP acceptance criteria](docs/MVP_ACCEPTANCE.md)
- [Implementation plan](docs/IMPLEMENTATION_PLAN.md)
- [Architecture decisions](docs/decisions/)
