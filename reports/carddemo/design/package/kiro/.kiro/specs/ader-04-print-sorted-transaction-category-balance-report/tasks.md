# Implementation plan: Print sorted transaction category balance report (ADER-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 146 of 152, money, security and audit. Money, security or audit, so last: it touches money, reporting only; high risk.

- [ ] 1. ADER-C04-T1 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ADER-REQ-F-017, ADER-REQ-F-018_
  - _Rules: ADER-BR-017, ADER-BR-018_
- [ ] 2. ADER-C04-T2 [api] Build the scheduled job
  - ADER-BR-016: A scheduled job that first takes a full, versioned snapshot of the category balances (a new backup generation each run, with earlier ones kept) and builds the report from that snapshot, replacing the previous report.
  - _Requirements: ADER-REQ-F-016_
  - _Rules: ADER-BR-016_
  - _After: ADER-C04-T1_
- [ ] 3. ADER-C04-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 4 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ADER-C04.json: 1 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ADER-REQ-F-016, ADER-REQ-F-017, ADER-REQ-F-018_
  - _Criteria: ADER-C04-AC-01, ADER-C04-AC-02, ADER-C04-AC-03, ADER-C04-AC-04_
  - _Golden cases: ADER-C04-GD-01_
  - _After: ADER-C04-T1, ADER-C04-T2_
- [ ] 4. ADER-C04-T4 [compliance] Review the handling of money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ADER-REQ-F-016, ADER-REQ-F-017, ADER-REQ-F-018_
  - _After: ADER-C04-T1, ADER-C04-T2_
