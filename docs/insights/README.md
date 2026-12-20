# Industry Insights & Market Benchmarks

This directory tracks external industry releases, research papers, and emerging tooling in AI engineering, formal verification, and QA. Each note evaluates an external signal against the `spanskikh` neuro-symbolic architecture—documenting where approaches converge, where they diverge, and why specific trade-offs are made.

Insights serve as **non-binding analytical evidence** that informs and validates the portfolio's Architecture Decision Records (ADRs).

---

## Index

| Date | Insight | Focus Area | Related ADRs | Status |
| :--- | :--- | :--- | :--- | :--- |
| 2026-12-20 | [Anthropic's Rattle vs. Pragmatic Neuro-Symbolic QA](./2026-12-rattle-vs-neuro-symbolic-qa.md) | Formal Verification, TCB, SMT | `TBD` | Published |

---

## Naming & Storage Conventions

* **File naming:** `YYYY-MM-<short-kebab-slug>.md` (e.g., `2026-12-rattle-vs-neuro-symbolic-qa.md`).
* **Tone:** Neutral, third-person engineering analysis suitable for public review.
* **Depth:** High-signal architectural comparison (trade-offs, TCB, failure modes, compute/adoption cost). Avoid news recaps or tutorial-level explanations.

---

## ADR Linkage Rules

Insights and ADRs serve distinct governance roles:
* **Insights (`docs/insights/`)** capture *external market context* and comparative benchmarks.
* **ADRs (`docs/adr/`)** record *binding architectural decisions* for this repository cluster.

**Linking protocol:**
1. **Insight → ADR:** Add relevant ADR IDs (e.g., `ADR-0004`) to the `related_adrs` frontmatter field and the Index table once a decision is formalized or reinforced by the insight. Use `[]` / `TBD` if exploratory.
2. **ADR → Insight:** When an external benchmark justifies rejecting an alternative or adopting a pattern, cite the insight file directly in the ADR's `## Context` or `## Considered Options` section using a relative link (`../insights/YYYY-MM-slug.md`).
3. **Immutability:** Insights are point-in-time snapshots. If an external tool changes significantly later, append a dated `## Update` note or create a new insight rather than rewriting history.

---

## Template for New Insights

```markdown
---
title: "Industry Insight: <External Tool/Concept> vs. <spanskikh Approach>"
date: YYYY-MM-DD
category: "Market & Architecture Analysis"
tags: [neuro-symbolic, ai-qa, adr-context]
related_adrs: []
status: "Draft"
---

# <External Tool/Concept> vs. <spanskikh Approach>

## 1. Industry Signal
*Concise summary of the external release, paper, or trend: what it is, core technical claims, and any immediate caveats or known failure modes.*

---

## 2. Architectural Convergence
*Where the external approach and `spanskikh` address the same underlying problem or share core engineering premises.*

---

## 3. Divergent Vectors
*Side-by-side comparison across target domain, stack, resource/adoption cost, and primary failure modes.*

| Dimension | <External Approach> | `spanskikh` Architecture |
| :--- | :--- | :--- |
| **Target Domain** | | |
| **Core Stack** | | |
| **Adoption & Compute Cost** | | |
| **Primary Failure Modes** | | |

---

## 4. Risk, TCB, and Trade-off Analysis
*Deep dive into the critical engineering trade-off (e.g., Trusted Computing Base, operational overhead, verification boundary, or determinism vs. flexibility).*

---

## 5. Architectural Takeaway (ADR Alignment)
*Clear verdict: what this signal validates, what (if anything) should be adopted into the portfolio, and why the current architectural boundary holds.*
```
