# Agentic Governance Frameworks

Two frameworks for specifying and governing agentic AI systems, and the publication gate
that decides what of them may be published.

| | Document | It answers |
|---|---|---|
| 🏛️ | [CRISP-AG](public/CRISP-AG.md) | *What is this agent allowed to do, and who approves it?* |
| 📐 | [Specification-Driven Design for Agentic Systems](public/SDD-Method.md) | *How do I write a specification that actually constrains what gets built?* |

Start with [public/README.md](public/README.md) for how the two fit together and where to begin.

## The idea both are built on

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

These are the brand-neutral public editions of a larger, private specification set. The
companion specifications, their vocabulary register and the tooling that operates on them
are not included. In the gate, the identifying-content patterns are placeholders
(`Example Firm`, `ExampleSystemA`, …); the real lists are kept privately. The rule classes,
the unpublished-reference logic and the tests that prove each rule can refuse are unchanged.

*David Reed, PhD*
