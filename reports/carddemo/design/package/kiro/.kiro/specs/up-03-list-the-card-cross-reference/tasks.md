# Implementation plan: List the card cross-reference (UP-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 53 of 152, updates. It changes data, so after the read-only capabilities: it touches card data, reporting only; medium risk. Follows Find the account to update: they share CVACT03Y.

- [ ] 1. UP-C03-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT03Y (see data-contracts.md).
  - _Requirements: UP-REQ-F-011, UP-REQ-F-012, UP-REQ-F-013, UP-REQ-F-014, UP-REQ-F-015_
- [ ] 2. UP-C03-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: UP-REQ-F-015, UP-REQ-F-013, UP-REQ-F-014_
  - _Rules: UP-BR-014, UP-BR-015, UP-BR-016_
  - _After: UP-C03-T1_
- [ ] 3. UP-C03-T3 [api] Build the scheduled job
  - UP-BR-012: An on-demand or scheduled read-only report over the card cross-reference store that does not block other readers; messages and rows go to the job's report output.
  - UP-BR-013: A full sequential scan of the cross-reference ordered by card number (an ordered query or keyed range read), with no filter and no updates.
  - _Requirements: UP-REQ-F-011, UP-REQ-F-012_
  - _Rules: UP-BR-012, UP-BR-013_
  - _After: UP-C03-T1, UP-C03-T2_
- [ ] 4. UP-C03-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/UP-C03.json: 4 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: UP-REQ-F-011, UP-REQ-F-012, UP-REQ-F-013, UP-REQ-F-014, UP-REQ-F-015_
  - _Criteria: UP-C03-AC-01, UP-C03-AC-02, UP-C03-AC-03, UP-C03-AC-04, UP-C03-AC-05, UP-C03-AC-06_
  - _Golden cases: UP-C03-GD-01, UP-C03-GD-02, UP-C03-GD-03, UP-C03-GD-04_
  - _After: UP-C03-T1, UP-C03-T2, UP-C03-T3_
- [ ] 5. UP-C03-T5 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: UP-REQ-F-011, UP-REQ-F-012, UP-REQ-F-013, UP-REQ-F-014, UP-REQ-F-015_
  - _After: UP-C03-T1, UP-C03-T2, UP-C03-T3_
