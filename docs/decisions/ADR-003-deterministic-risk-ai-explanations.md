# ADR-003: Deterministic risk decisions; AI for explanation

- **Status:** Accepted
- **Context:** LLM output is probabilistic and unsuitable as the sole authority for release policy.
- **Decision:** Versioned deterministic rules determine findings, severity and CI policy. LLMs may explain bounded evidence and suggest investigation steps.
- **Consequences:** Findings are reproducible and testable. AI explanations remain optional and clearly labeled.
