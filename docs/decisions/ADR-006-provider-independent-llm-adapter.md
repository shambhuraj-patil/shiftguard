# ADR-006: Provider-independent LLM adapter

- **Status:** Accepted
- **Context:** Model/provider costs, availability and capabilities change.
- **Decision:** Define an internal provider interface and validated request/response schemas. Keep provider-specific code behind adapters.
- **Consequences:** Easier provider substitution and testing. Avoid building a complex routing framework before there is evidence it is needed.
