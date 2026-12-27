# ADR-001: Modular monolith control plane with isolated analysis workers

- **Status:** Accepted
- **Context:** The MVP needs cohesive domain development without premature microservice complexity, while repository analysis requires a separate trust boundary.
- **Decision:** Implement a modular monolith for API, domain, orchestration and persistence. Run repository analyzers in separately isolated worker processes/containers.
- **Consequences:** Faster development and simpler transactions; worker interface must be stable. Scale API and workers independently later.
