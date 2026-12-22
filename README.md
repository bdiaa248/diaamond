<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/diaamond-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="assets/diaamond-light.png">
    <img alt="Diaamond — Hardened AI Agent Engineering Toolkit" src="assets/diaamond-light.png" width="300">
  </picture>
</div>

## What is Diaamond?

Production engineering templates, agent skills, launch-gate checklists, and reference implementations for shipping secure AI agents.

## Why This Exists

- **Architecture-First:** Every pattern starts with platform-agnostic engineering boundaries (contracts, isolation, determinism, idempotency) before mapping to cloud services.
- **Guardrails in Code, Not Prompts:** Pricing, privileges, data visibility, and approval workflows belong in deterministic backend code and database policies rather than LLM system prompts.
- **Cloud-Native Production Reference:** Grounded in battle-tested reference architectures across Google Cloud (`ADK`, `Model Armor`, Private Cloud Run `MCP`, `BigQuery RLS`, `Cloud Trace`), `MCP`, `A2A`, `OpenTelemetry`, and `OWASP`.

## What's Inside

| Module | Contents |
| :--- | :--- |
| [`skills/`](./skills/) | Drop-in `SKILL.md` agent skills for Claude Code, Cursor, Codex, and Antigravity (`sdd-spec-writer`, `rpi-workflow`, `vibe-to-live-auditor`, `agent-governance-reviewer`). |
| [`templates/`](./templates/) | Token-efficient engineering templates: [`SPEC.md`](./templates/SPEC.md), [`AGENTS.md`](./templates/AGENTS.md), [`RPI_PROMPTS.md`](./templates/RPI_PROMPTS.md), and [`GOLDEN_EVAL.template.json`](./templates/GOLDEN_EVAL.template.json). |
| [`checklists/`](./checklists/) | Prioritized launch and governance gates: [`VIBE_TO_LIVE_LAUNCH_GATE.md`](./checklists/VIBE_TO_LIVE_LAUNCH_GATE.md) (`P0/P1/P2` + 5-Minute Audit) and [`ENTERPRISE_GOVERNANCE.md`](./checklists/ENTERPRISE_GOVERNANCE.md). |
| [`patterns/`](./patterns/) | Concise production architecture guides covering Model Armor, Private MCP + Agent Identity, BigQuery RLS + Safe Views, Out-of-Band HITL + Atomic Idempotency, and OpenTelemetry + Golden Evals. |
| [`examples/`](./examples/) | Runnable Python 3.10+ references: [`minimal-mcp-server/`](./examples/minimal-mcp-server/) (FastMCP + SQLite + unit tests) and [`vulnerable-vs-hardened-agent/`](./examples/vulnerable-vs-hardened-agent/) (zero-dependency Vibe vs Live guard demo). |
| [`resources/`](./resources/) | Verified official documentation index ([`SOURCES.md`](./resources/SOURCES.md)). |

## Quickstart (60 Seconds)

1. **Clone Diaamond:**

```bash
git clone https://github.com/bdiaa248/diaamond.git
cd diaamond
```

2. **Install an Agent Skill:** Copy any folder from `skills/` into `.claude/skills/` (Claude Code), `.cursor/rules/` (Cursor), or your coding agent's skills directory.

```bash
cp -r skills/sdd-spec-writer /path/to/your-repo/.claude/skills/
cp -r skills/vibe-to-live-auditor /path/to/your-repo/.claude/skills/
```

3. **Bootstrap Your Repository:** Copy the spec and agent constitution templates into your project root before writing application code.

```bash
cp templates/SPEC.md /path/to/your-repo/SPEC.md
cp templates/AGENTS.md /path/to/your-repo/AGENTS.md
```

4. **Run the Reference Examples (Python 3.10+):**

```bash
# Run the minimal production-safe MCP server unit tests
python -m unittest discover -s examples/minimal-mcp-server -v

# Run the zero-dependency vulnerable-vs-hardened agent guard demo
python examples/vulnerable-vs-hardened-agent/idempotency_and_guard_demo.py
```

## Repository Layout

```text
.
├── README.md
├── LICENSE
├── ATTRIBUTION.md
├── .gitignore
├── assets/
│   ├── icon.png
│   ├── diaamond-dark.png
│   ├── diaamond-light.png
│   └── social-preview.png
├── skills/
│   ├── sdd-spec-writer/
│   │   └── SKILL.md
│   ├── rpi-workflow/
│   │   └── SKILL.md
│   ├── vibe-to-live-auditor/
│   │   └── SKILL.md
│   └── agent-governance-reviewer/
│       └── SKILL.md
├── templates/
│   ├── SPEC.md
│   ├── AGENTS.md
│   ├── RPI_PROMPTS.md
│   └── GOLDEN_EVAL.template.json
├── checklists/
│   ├── VIBE_TO_LIVE_LAUNCH_GATE.md
│   └── ENTERPRISE_GOVERNANCE.md
├── patterns/
│   ├── model-armor-safety-templates.md
│   ├── private-mcp-and-agent-identity.md
│   ├── bigquery-rls-and-safe-views.md
│   ├── hitl-and-atomic-idempotency.md
│   └── otel-tracing-and-golden-evals.md
├── examples/
│   ├── minimal-mcp-server/
│   └── vulnerable-vs-hardened-agent/
└── resources/
    └── SOURCES.md
```

---

**Diaamond** is maintained by [Abdelrahman Diaa](https://diaashousha.dev) ([`@DiaaShousha`](https://www.youtube.com/@DiaaShousha)). Open-source references and Google Cloud DevRel inspirations are credited in [`ATTRIBUTION.md`](./ATTRIBUTION.md) under the [Apache 2.0 License](./LICENSE).
Arabic video walkthroughs covering these patterns are available on YouTube ([`@DiaaShousha`](https://www.youtube.com/@DiaaShousha)) and at [diaashousha.dev/academy](https://diaashousha.dev/academy).
