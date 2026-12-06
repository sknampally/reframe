# Tasks: Produce the catalog listing report (UP-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 21 of 152, read-only. Read-only, so first: it touches reporting only; low risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] UP-C09-T1 [business-rules] Implement error handling and messages. Requirements: UP-REQ-F-050. Rules: UP-BR-056.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] UP-C09-T2 [api] Build the scheduled job. Requirements: UP-REQ-F-049. Rules: UP-BR-055. After: UP-C09-T1.
  - UP-BR-055: Delete or overwrite the previous inventory report before generating a new one; in the new application this is an inventory query over the data platform's catalog or infrastructure state, written atomically.
- [ ] UP-C09-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: UP-REQ-F-049, UP-REQ-F-050. Criteria: UP-C09-AC-01, UP-C09-AC-02, UP-C09-AC-03. Golden cases: UP-C09-GD-01, UP-C09-GD-02. After: UP-C09-T1, UP-C09-T2.
  - 3 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/UP-C09.json: 2 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
