<div align="center">

# Agentic AI Governance in Practice

**A seven-part series that takes an enterprise agentic AI system from governance concept
to monitored production.**

![docs](https://img.shields.io/badge/documents-7-1f6feb?style=for-the-badge)
![words](https://img.shields.io/badge/~182,000%20words-3fb950?style=for-the-badge)
![status](https://img.shields.io/badge/brand--neutral-8957e5?style=for-the-badge)

*David Reed, PhD*

</div>

---

## The series

| Part | Document | It answers |
|---|---|---|
| 7 · **start here** | **[Agentic Delivery Workflow](agentic-delivery-workflow.md)** | *What path does a request take to monitored production, and which gate closes each step?* |
| 1 | **[CRISP-AG](crisp-ag.md)** | *What is this agent allowed to do, and who approves it?* |
| 2 | **[Agentic PRD Standard](agentic-prd-standard.md)** | *What must a requirements document hold, and what evidence proves it?* |
| 3 | **[Specification-Driven Design for Agentic Systems](specification-driven-design.md)** | *How do I write a specification that actually constrains what gets built?* |
| 4 | **[Enterprise Agentic AI Harness Specification](agentic-harness-specification.md)** | *Which controls must sit outside the model, on every agent stack?* |
| 5 | **[Agentic Security Specification](agentic-security-specification.md)** | *Which runtime and record controls must an agent have, and how is each demonstrated?* |
| 6 | **[Vendor Control Specification](vendor-control-specification.md)** | *How do I govern the vendor services the agents run on?* |

The Delivery Workflow ties the other six together, so it is the entry point. Each
document defines its own requirement identifiers (HRN-01 in the Harness Specification,
SEC-01 in the Security Specification, VC-01 in Vendor Control, W0–W7 in the Workflow),
and the others cite them, so every cross-reference resolves inside this folder.

---

## The idea the series is built on

> A mechanism **enforces** when it can refuse — a schema validator, a permission rule, a
> deterministic check, a failing test, a blocking hook. It **guides** when it can only
> influence — prompt text, instruction files. *Never let a guiding mechanism be the only
> thing standing between a hazard and an outcome.*

**In a hurry?** Read Specification-Driven Design **§A2** and CRISP-AG **§4**. Between
them they give the two distinctions everything else hangs on: what can refuse versus
what can only suggest, and how much damage this agent could do.

---

## What these documents are, and are not

**They are** a method, a governance framework and the specifications that apply them,
written to be used. Their worked examples are set in commercial real estate (a lease
agent set, a portfolio coordination engine), concrete enough to argue with, and they
cite their sources.

**They are not** a compliance product or legal advice. They treat regulatory instruments
as inputs that generate requirements; what any instrument requires of *your* system is a
question for your own counsel.

**On the evidence.** The empirical record on agentic delivery is young (small studies,
preprints, practitioner reports), and the text says so where it matters. Numeric
thresholds are defensible defaults with citations, meant to be replaced by measured ones.

---

## Editions

These are the editions published at
[drdavidreed.com/papers](https://drdavidreed.com/papers/), with links to the site made
absolute. Companion material that is not part of the series (a Responsible AI standard,
an adoption plan, change records) is not included, and the publication gate refuses any
reference to it.

---

## Citing

> Reed, D. (2026). *Agentic AI Governance in Practice*, Parts 1–7.
> https://drdavidreed.com/papers/

---

<div align="center">

Questions, corrections and disagreements are welcome — open an issue.

</div>
