# ADR-004: Tenant-aware architecture from the beginning

- **Status:** Accepted
- **Context:** Product direction includes teams and organizations, not only a single local user.
- **Decision:** Model organizations, memberships and tenant-owned resources in the initial domain. Enforce authorization in every access path.
- **Consequences:** More initial design work, but avoids unsafe retrofitting. Consider PostgreSQL RLS as defense in depth after application-level tests.
