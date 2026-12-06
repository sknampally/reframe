# Tasks: Print sorted transaction category balance report (ADER-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 146 of 152, money, security and audit. Money, security or audit, so last: it touches money, reporting only; high risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] ADER-C04-T1 [business-rules] Implement error handling and messages. Requirements: ADER-REQ-F-017, ADER-REQ-F-018. Rules: ADER-BR-017, ADER-BR-018.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] ADER-C04-T2 [api] Build the scheduled job. Requirements: ADER-REQ-F-016. Rules: ADER-BR-016. After: ADER-C04-T1.
  - ADER-BR-016: A scheduled job that first takes a full, versioned snapshot of the category balances (a new backup generation each run, with earlier ones kept) and builds the report from that snapshot, replacing the previous report.
- [ ] ADER-C04-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: ADER-REQ-F-016, ADER-REQ-F-017, ADER-REQ-F-018. Criteria: ADER-C04-AC-01, ADER-C04-AC-02, ADER-C04-AC-03, ADER-C04-AC-04. Golden cases: ADER-C04-GD-01. After: ADER-C04-T1, ADER-C04-T2.
  - 4 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ADER-C04.json: 1 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] ADER-C04-T4 [compliance] Review the handling of money. Requirements: ADER-REQ-F-016, ADER-REQ-F-017, ADER-REQ-F-018. After: ADER-C04-T1, ADER-C04-T2.
  - Check storage, logs, screens and audit against the rules.
