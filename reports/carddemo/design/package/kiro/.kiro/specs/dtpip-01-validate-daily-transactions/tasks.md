# Implementation plan: Validate daily transactions (DTPIP-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 111 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. DTPIP-C01-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA01Y, CVTRA05Y, CVTRA06Y (see data-contracts.md).
  - _Requirements: DTPIP-REQ-F-001, DTPIP-REQ-F-002, DTPIP-REQ-F-003, DTPIP-REQ-F-004, DTPIP-REQ-F-005, DTPIP-REQ-F-006_
- [ ] 2. DTPIP-C01-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: DTPIP-REQ-F-001, DTPIP-REQ-F-002, DTPIP-REQ-F-003, DTPIP-REQ-F-004, DTPIP-REQ-F-005, DTPIP-REQ-F-006_
  - _Rules: DTPIP-BR-001, DTPIP-BR-002, DTPIP-BR-003, DTPIP-BR-004, DTPIP-BR-005, DTPIP-BR-006, DTPIP-BR-007, DTPIP-BR-008, DTPIP-BR-009_
  - _After: DTPIP-C01-T1_
- [ ] 3. DTPIP-C01-T3 [api] Build the scheduled job
  - Build the scheduled job: CBTRN02C in the legacy source.
  - _Requirements: DTPIP-REQ-F-001, DTPIP-REQ-F-002, DTPIP-REQ-F-003, DTPIP-REQ-F-004, DTPIP-REQ-F-005, DTPIP-REQ-F-006_
  - _Rules: DTPIP-BR-001, DTPIP-BR-002, DTPIP-BR-003, DTPIP-BR-004, DTPIP-BR-005, DTPIP-BR-006, DTPIP-BR-007, DTPIP-BR-008, DTPIP-BR-009_
  - _After: DTPIP-C01-T1, DTPIP-C01-T2_
- [ ] 4. DTPIP-C01-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 17 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/DTPIP-C01.json: 23 cases, 20 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: DTPIP-REQ-F-001, DTPIP-REQ-F-002, DTPIP-REQ-F-003, DTPIP-REQ-F-004, DTPIP-REQ-F-005, DTPIP-REQ-F-006_
  - _Criteria: DTPIP-C01-AC-01, DTPIP-C01-AC-02, DTPIP-C01-AC-03, DTPIP-C01-AC-04, DTPIP-C01-AC-05, DTPIP-C01-AC-06, DTPIP-C01-AC-07, DTPIP-C01-AC-08, DTPIP-C01-AC-09, DTPIP-C01-AC-10, DTPIP-C01-AC-11, DTPIP-C01-AC-12, DTPIP-C01-AC-13, DTPIP-C01-AC-14, DTPIP-C01-AC-15, DTPIP-C01-AC-16, DTPIP-C01-AC-17_
  - _Golden cases: DTPIP-C01-GD-01, DTPIP-C01-GD-02, DTPIP-C01-GD-03, DTPIP-C01-GD-04, DTPIP-C01-GD-05, DTPIP-C01-GD-06, DTPIP-C01-GD-07, DTPIP-C01-GD-08, DTPIP-C01-GD-09, DTPIP-C01-GD-10, DTPIP-C01-GD-11, DTPIP-C01-GD-12, DTPIP-C01-GD-13, DTPIP-C01-GD-14, DTPIP-C01-GD-15, DTPIP-C01-GD-16, DTPIP-C01-GD-17, DTPIP-C01-GD-18, DTPIP-C01-GD-19, DTPIP-C01-GD-20, DTPIP-C01-GD-21, DTPIP-C01-GD-22, DTPIP-C01-GD-23_
  - _After: DTPIP-C01-T1, DTPIP-C01-T2, DTPIP-C01-T3_
- [ ] 5. DTPIP-C01-T5 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: DTPIP-REQ-F-001, DTPIP-REQ-F-002, DTPIP-REQ-F-003, DTPIP-REQ-F-004, DTPIP-REQ-F-005, DTPIP-REQ-F-006_
  - _After: DTPIP-C01-T1, DTPIP-C01-T2, DTPIP-C01-T3_
