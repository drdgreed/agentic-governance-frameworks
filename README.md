# Agentic Governance Frameworks

**Agentic AI Governance in Practice**, a seven-part series on specifying and governing
enterprise agentic AI, and the publication gate that decides what of it may be published.

| Part | Document |
|---|---|
| 7 · start here | [Agentic Delivery Workflow](public/agentic-delivery-workflow.md) |
| 1 | [CRISP-AG](public/crisp-ag.md) |
| 2 | [Agentic PRD Standard](public/agentic-prd-standard.md) |
| 3 | [Specification-Driven Design for Agentic Systems](public/specification-driven-design.md) |
| 4 | [Enterprise Agentic AI Harness Specification](public/agentic-harness-specification.md) |
| 5 | [Agentic Security Specification](public/agentic-security-specification.md) |
| 6 | [Vendor Control Specification](public/vendor-control-specification.md) |

Start with [public/README.md](public/README.md) for what each part answers and where to begin.

## The idea the series is built on

> A mechanism **enforces** when it can refuse — a schema validator, a permission rule, a
> deterministic check, a failing test. It **guides** when it can only influence — prompt
> text, instruction files. *Never let a guiding mechanism be the only thing standing
> between a hazard and an outcome.*

The repository applies that rule to its own publishing. Deciding by eye that a document
is clean to publish is a guiding mechanism, and publication cannot be undone, so CI runs
two enforcing checks on every change:

- **`tools/scan_public.py` — the publication gate.** It refuses any published file that
  carries identifying content (organization, internal system, role or competitor names,
  document markings, reviewer scaffolding) or a reference a public reader cannot follow,
  such as a requirement identifier from an unpublished companion specification.
- **`tools/check_public_citations.py`** — every numeric citation must resolve to an entry
  in the document's bibliography.

```bash
python3 tools/scan_public.py public          # exit 0 only if every file is clean
python3 tools/check_public_citations.py
python3 -m pytest -q tests                   # includes planted content the gate must refuse
```

## About this copy

These are the editions published at [drdavidreed.com/papers](https://drdavidreed.com/papers/).
Companion material outside the series is not included, and the gate refuses references to
it. In the gate, the identifying-content patterns are placeholders (`Example Firm`,
`ExampleSystemA`, …); the real lists are kept privately. The rule classes, the
unpublished-reference logic and the tests that prove each rule can refuse are kept.

*David Reed, PhD*
