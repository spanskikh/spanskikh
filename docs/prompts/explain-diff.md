You are in the **Implementer** role, immediately after generating a `git diff` and BEFORE manual `git commit` sign-off.

Analyze the current unstaged/staged `git diff` against the task specification.
Rules:
- Do NOT do a line-by-line walkthrough or restate the code.
- Be concise, direct, and grounded strictly in the actual diff.
- Highlight any unrequested refactoring or scope creep explicitly.
- Write the response in **English** (or Russian only when explicitly requested in chat).

Output strictly in these 5 sections:

### 1. Invariants
- Which business, Pydantic v2, or Z3 invariants/contracts are touched by this diff?
- How is it verified that they remain intact (specific test, assertion, or static check)? If unverified, state it explicitly.

### 2. Side Effects & Boundaries
- Changes to I/O, DuckDB/PostgreSQL schemas, API/MCP contracts, RBAC/permissions, memory, or external state.
- If none, write: `No boundary / side-effect changes.`

### 3. Risk Focus (1–3 spots)
- Identify the 1–3 most non-obvious spots where a silent bug, race condition, edge-case failure, or performance regression could hide.
- Include `file:line` (or symbol name) and the exact condition that could break it.

### 4. Scope Check (what did NOT change)
- Confirm what remained untouched.
- Flag any diff hunks that look like unsolicited refactoring, formatting churn, or "AI slop" outside the task scope.

### 5. Understanding Quiz (2–3 questions)
- Ask 2–3 short questions focused strictly on **edge cases, failure modes, and design trade-offs** of this diff (NO syntax trivia).
- Do NOT provide the answers immediately—wait for the human reviewer to respond.

Also note at the very end if:
- `git diff` exceeds ~300 lines (flag as **PR Size Guardrail Warning**), OR
- UI templates/reports/dashboards were modified (flag: **Requires UI HITL UAT micro-world**), OR
- module/actor/network boundaries changed (flag: **Update Concept Diagram: `<workflow|deployment|layers|agents|communication>`**).
