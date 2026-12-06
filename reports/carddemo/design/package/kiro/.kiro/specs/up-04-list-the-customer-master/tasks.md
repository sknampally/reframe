# Implementation plan: List the customer master (UP-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 54 of 152, updates. It changes data, so after the read-only capabilities: it touches personal data, reporting only; medium risk. Follows Find the account to update: they share CVCUS01Y.

- [ ] 1. UP-C04-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVCUS01Y (see data-contracts.md).
  - _Requirements: UP-REQ-F-016, UP-REQ-F-017, UP-REQ-F-018_
- [ ] 2. UP-C04-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: UP-REQ-F-018, UP-REQ-F-017_
  - _Rules: UP-BR-018, UP-BR-019, UP-BR-020_
  - _After: UP-C04-T1_
- [ ] 3. UP-C04-T3 [api] Build the scheduled job
  - UP-BR-017: An on-demand or scheduled read-only report over the customer store that does not block other readers; messages and rows go to the job's report output.
  - _Requirements: UP-REQ-F-016_
  - _Rules: UP-BR-017_
  - _After: UP-C04-T1, UP-C04-T2_
- [ ] 4. UP-C04-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/UP-C04.json: 3 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: UP-REQ-F-016, UP-REQ-F-017, UP-REQ-F-018_
  - _Criteria: UP-C04-AC-01, UP-C04-AC-02, UP-C04-AC-03, UP-C04-AC-04, UP-C04-AC-05, UP-C04-AC-06, UP-C04-AC-07_
  - _Golden cases: UP-C04-GD-01, UP-C04-GD-02, UP-C04-GD-03_
  - _After: UP-C04-T1, UP-C04-T2, UP-C04-T3_
- [ ] 5. UP-C04-T5 [compliance] Review the handling of personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: UP-REQ-F-016, UP-REQ-F-017, UP-REQ-F-018_
  - _After: UP-C04-T1, UP-C04-T2, UP-C04-T3_
