# Implementation plan: List the card master (UP-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 142 of 152, money, security and audit. Money, security or audit, so last: it touches card data, personal data, reporting only; high risk. Follows Navigate the Account View screen: they share CVACT02Y.

- [ ] 1. UP-C02-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT02Y (see data-contracts.md).
  - _Requirements: UP-REQ-F-005, UP-REQ-F-006, UP-REQ-F-007, UP-REQ-N-001, UP-REQ-F-008, UP-REQ-F-009, UP-REQ-F-010_
- [ ] 2. UP-C02-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: UP-REQ-N-001_
  - _Rules: UP-BR-008_
  - _After: UP-C02-T1_
- [ ] 3. UP-C02-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: UP-REQ-F-008, UP-REQ-F-009, UP-REQ-F-006, UP-REQ-F-007, UP-REQ-F-010_
  - _Rules: UP-BR-006, UP-BR-007, UP-BR-009, UP-BR-010, UP-BR-011_
  - _After: UP-C02-T1_
- [ ] 4. UP-C02-T4 [api] Build the scheduled job
  - UP-BR-005: An on-demand or scheduled read-only report over the card store, run without parameters; it must not lock cards against online use, and its output (which includes CVVs) goes to a restricted report destination.
  - _Requirements: UP-REQ-F-005_
  - _Rules: UP-BR-005_
  - _After: UP-C02-T1, UP-C02-T2, UP-C02-T3_
- [ ] 5. UP-C02-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 11 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/UP-C02.json: 9 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: UP-REQ-F-005, UP-REQ-F-006, UP-REQ-F-007, UP-REQ-N-001, UP-REQ-F-008, UP-REQ-F-009, UP-REQ-F-010_
  - _Criteria: UP-C02-AC-01, UP-C02-AC-02, UP-C02-AC-03, UP-C02-AC-04, UP-C02-AC-05, UP-C02-AC-06, UP-C02-AC-07, UP-C02-AC-08, UP-C02-AC-09, UP-C02-AC-10, UP-C02-AC-11_
  - _Golden cases: UP-C02-GD-01, UP-C02-GD-02, UP-C02-GD-03, UP-C02-GD-04, UP-C02-GD-05, UP-C02-GD-06, UP-C02-GD-07, UP-C02-GD-08, UP-C02-GD-09_
  - _After: UP-C02-T1, UP-C02-T2, UP-C02-T3, UP-C02-T4_
- [ ] 6. UP-C02-T6 [compliance] Review the handling of card data, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: UP-REQ-F-005, UP-REQ-F-006, UP-REQ-F-007, UP-REQ-N-001, UP-REQ-F-008, UP-REQ-F-009, UP-REQ-F-010_
  - _After: UP-C02-T1, UP-C02-T2, UP-C02-T3, UP-C02-T4_
