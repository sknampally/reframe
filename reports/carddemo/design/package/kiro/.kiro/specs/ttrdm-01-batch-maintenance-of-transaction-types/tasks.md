# Implementation plan: Batch maintenance of transaction types (TTRDM-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 58 of 152, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Update or delete a transaction type from the list: they share TRANSACTION_TYPE.

- [ ] 1. TTRDM-C01-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): TRANSACTION_TYPE (see data-contracts.md).
  - _Requirements: TTRDM-REQ-F-001, TTRDM-REQ-F-002, TTRDM-REQ-F-003, TTRDM-REQ-F-004, TTRDM-REQ-F-005, TTRDM-REQ-F-006, TTRDM-REQ-F-007, TTRDM-REQ-F-008, TTRDM-REQ-F-009, TTRDM-REQ-F-010, TTRDM-REQ-N-001_
- [ ] 2. TTRDM-C01-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-001, TTRDM-REQ-F-002, TTRDM-REQ-F-003, TTRDM-REQ-F-004, TTRDM-REQ-F-006, TTRDM-REQ-F-007, TTRDM-REQ-F-009_
  - _Rules: TTRDM-BR-001, TTRDM-BR-002, TTRDM-BR-003, TTRDM-BR-004, TTRDM-BR-006, TTRDM-BR-007, TTRDM-BR-008, TTRDM-BR-010_
  - _After: TTRDM-C01-T1_
- [ ] 3. TTRDM-C01-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-005, TTRDM-REQ-F-008, TTRDM-REQ-F-010, TTRDM-REQ-N-001_
  - _Rules: TTRDM-BR-005, TTRDM-BR-009, TTRDM-BR-011, TTRDM-BR-012_
  - _After: TTRDM-C01-T1_
- [ ] 4. TTRDM-C01-T4 [api] Build the scheduled job
  - Build the scheduled job: COBTUPDT in the legacy source.
  - _Requirements: TTRDM-REQ-F-001, TTRDM-REQ-F-002, TTRDM-REQ-F-003, TTRDM-REQ-F-004, TTRDM-REQ-F-005, TTRDM-REQ-F-006, TTRDM-REQ-F-007, TTRDM-REQ-F-008, TTRDM-REQ-F-009, TTRDM-REQ-F-010, TTRDM-REQ-N-001_
  - _Rules: TTRDM-BR-001, TTRDM-BR-002, TTRDM-BR-003, TTRDM-BR-004, TTRDM-BR-005, TTRDM-BR-006, TTRDM-BR-007, TTRDM-BR-008, TTRDM-BR-009, TTRDM-BR-010, TTRDM-BR-011, TTRDM-BR-012_
  - _After: TTRDM-C01-T1, TTRDM-C01-T2, TTRDM-C01-T3_
- [ ] 5. TTRDM-C01-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 14 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C01.json: 19 cases, 9 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-001, TTRDM-REQ-F-002, TTRDM-REQ-F-003, TTRDM-REQ-F-004, TTRDM-REQ-F-005, TTRDM-REQ-F-006, TTRDM-REQ-F-007, TTRDM-REQ-F-008, TTRDM-REQ-F-009, TTRDM-REQ-F-010, TTRDM-REQ-N-001_
  - _Criteria: TTRDM-C01-AC-01, TTRDM-C01-AC-02, TTRDM-C01-AC-03, TTRDM-C01-AC-04, TTRDM-C01-AC-05, TTRDM-C01-AC-06, TTRDM-C01-AC-07, TTRDM-C01-AC-08, TTRDM-C01-AC-09, TTRDM-C01-AC-10, TTRDM-C01-AC-11, TTRDM-C01-AC-12, TTRDM-C01-AC-13, TTRDM-C01-AC-14_
  - _Golden cases: TTRDM-C01-GD-01, TTRDM-C01-GD-02, TTRDM-C01-GD-03, TTRDM-C01-GD-04, TTRDM-C01-GD-05, TTRDM-C01-GD-06, TTRDM-C01-GD-07, TTRDM-C01-GD-08, TTRDM-C01-GD-09, TTRDM-C01-GD-10, TTRDM-C01-GD-11, TTRDM-C01-GD-12, TTRDM-C01-GD-13, TTRDM-C01-GD-14, TTRDM-C01-GD-15, TTRDM-C01-GD-16, TTRDM-C01-GD-17, TTRDM-C01-GD-18, TTRDM-C01-GD-19_
  - _After: TTRDM-C01-T1, TTRDM-C01-T2, TTRDM-C01-T3, TTRDM-C01-T4_
