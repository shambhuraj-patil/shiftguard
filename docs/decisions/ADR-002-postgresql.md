# ADR-002: PostgreSQL as primary persistence

- **Status:** Accepted
- **Context:** ShiftGuard needs relational integrity for tenants, repositories, runs, findings and evidence.
- **Decision:** Use PostgreSQL with SQLAlchemy 2.0 and Alembic.
- **Consequences:** Strong relational querying and transaction support. Schema changes must be migration-tested. Do not add vector search until a concrete retrieval requirement exists.
