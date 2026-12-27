# ADR-005: Isolated processing for untrusted repository content

- **Status:** Accepted
- **Context:** Repositories may contain malicious files, build scripts, dependencies or prompt-injection content.
- **Decision:** Do not execute repository code in the API process. Use disposable, resource-limited workers; deny network egress by default; do not install repository dependencies in the MVP.
- **Consequences:** Worker infrastructure is required earlier. Security tests are release-blocking.
