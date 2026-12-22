# Attribution and Open-Source Acknowledgments

**Diaamond** (`https://github.com/bdiaa248/diaamond`) contains original engineering templates, agent skills, architecture guides, and educational code examples maintained by Abdelrahman Diaa (`@DiaaShousha`). Several production checklists and cloud-native reference patterns draw inspiration from open-source work published by Google Cloud Developer Relations and open industry standards bodies.

No proprietary or verbatim third-party code is copied without attribution. All primary references are listed below.

## Google Cloud Developer Relations (Apache License 2.0)

- **Vibe-to-Live Launch-Gate Checklist and Demo (`agents/vibe-to-live`):**
  - Repository: https://github.com/GoogleCloudPlatform/devrel-demos/tree/main/agents/vibe-to-live
  - Checklist: https://github.com/GoogleCloudPlatform/devrel-demos/blob/main/agents/vibe-to-live/CHECKLIST.md
  - Origin: Companion demo and checklist for *"From Vibe to Live: What Breaks When Vibecoded Apps and Agents Meet Real Users"* (DevFest Cairo 2026, Amina Mansour / Google Cloud Developer Relations).
  - License: Apache License 2.0 (`Copyright 2026 Google LLC`).
  - Reference usage: Inspired the `P0 / P1 / P2` launch-gate matrix, 5-minute pre-flight audit workflow, and educational side-by-side vulnerable-vs-hardened comparison pattern.

- **Google Cloud Codelabs — Building AI Agents 3 Ways:**
  - Foundation lab: https://codelabs.developers.google.com/build-ai-agents-3-ways
  - Production security lab: https://codelabs.developers.google.com/build-ai-agents-3-ways-prod
  - Reference usage: Informed the architectural patterns for Private Cloud Run MCP servers, least-privilege Agent Identity, Model Armor safety templates, BigQuery Row-Level Security and Safe Views, Agent Registry, and fail-closed human approval routing.

- **Additional `GoogleCloudPlatform/devrel-demos/agents/` References:**
  - `command-z`, `safety-gate`, `governed-model-routing`, `gemini-agent-sre-governance`, `mcp-v2-gke`, `declared-subagents-demo`, `local-mcp-demo-plugin`, and `tenkai`.

## Open Standards and Security Frameworks

- **Model Context Protocol (MCP):** https://modelcontextprotocol.io/specification
- **Agent2Agent Protocol (A2A):** https://a2a-protocol.org/
- **Google Agent Development Kit (ADK):** https://adk.dev/ and https://github.com/google/adk-python (Apache 2.0)
- **OpenTelemetry GenAI Semantic Conventions:** https://opentelemetry.io/docs/specs/semconv/gen-ai/ (CNCF / Apache 2.0)
- **OWASP GenAI Security Project:** https://genai.owasp.org/llm-top-10/ and https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/ (CC BY-SA 4.0)
- **Software Engineering Foundations:** Brian W. Kernighan and P. J. Plauger, *The Elements of Programming Style* (1978).

---

All opinions, templates, agent skills, and educational code examples in this repository are maintained independently and do not represent official products of Google LLC or any cited organization.
