# Implementation plan: Decide card authorization requests (CAPAM-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 103 of 152, money, security and audit. Money, security or audit, so last: it touches audit, card data, money, personal data; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. CAPAM-C01-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CCPAUERY, CCPAURQY, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CCPAURLY, CIPAUDTY, CIPAUSMY.
  - _Requirements: CAPAM-REQ-F-001, CAPAM-REQ-F-002, CAPAM-REQ-F-003, CAPAM-REQ-F-004, CAPAM-REQ-F-005, CAPAM-REQ-F-006, CAPAM-REQ-F-007, CAPAM-REQ-F-008, CAPAM-REQ-F-009, CAPAM-REQ-F-010, CAPAM-REQ-N-001, CAPAM-REQ-F-011_
- [ ] 2. CAPAM-C01-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CAPAM-REQ-F-003, CAPAM-REQ-F-004, CAPAM-REQ-F-007, CAPAM-REQ-F-008, CAPAM-REQ-F-009, CAPAM-REQ-F-010, CAPAM-REQ-N-001_
  - _Rules: CAPAM-BR-003, CAPAM-BR-004, CAPAM-BR-007, CAPAM-BR-008, CAPAM-BR-009, CAPAM-BR-010, CAPAM-BR-011_
  - _After: CAPAM-C01-T1_
- [ ] 3. CAPAM-C01-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CAPAM-REQ-F-006, CAPAM-REQ-F-011_
  - _Rules: CAPAM-BR-006, CAPAM-BR-012_
  - _After: CAPAM-C01-T1_
- [ ] 4. CAPAM-C01-T4 [api] Build the services behind the screens
  - CAPAM-BR-001: A message consumer on the authorization request channel that takes requests one at a time and stops a processing cycle after the 500-request limit, so a new cycle or instance picks up the rest.
  - CAPAM-BR-002: A typed request contract: map the 18 comma-delimited fields into named fields and convert the amount text to a decimal amount before the decision runs.
  - CAPAM-BR-005: A keyed lookup of the account's pending-authorization summary by the account id from the card cross-reference. 'Not found' is a normal outcome, not an error.
  - _Requirements: CAPAM-REQ-F-001, CAPAM-REQ-F-002, CAPAM-REQ-F-005_
  - _Rules: CAPAM-BR-001, CAPAM-BR-002, CAPAM-BR-005_
  - _After: CAPAM-C01-T1, CAPAM-C01-T2, CAPAM-C01-T3_
- [ ] 5. CAPAM-C01-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 20 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C01.json: 20 cases, 11 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CAPAM-REQ-F-001, CAPAM-REQ-F-002, CAPAM-REQ-F-003, CAPAM-REQ-F-004, CAPAM-REQ-F-005, CAPAM-REQ-F-006, CAPAM-REQ-F-007, CAPAM-REQ-F-008, CAPAM-REQ-F-009, CAPAM-REQ-F-010, CAPAM-REQ-N-001, CAPAM-REQ-F-011_
  - _Criteria: CAPAM-C01-AC-01, CAPAM-C01-AC-02, CAPAM-C01-AC-03, CAPAM-C01-AC-04, CAPAM-C01-AC-05, CAPAM-C01-AC-06, CAPAM-C01-AC-07, CAPAM-C01-AC-08, CAPAM-C01-AC-09, CAPAM-C01-AC-10, CAPAM-C01-AC-11, CAPAM-C01-AC-12, CAPAM-C01-AC-13, CAPAM-C01-AC-14, CAPAM-C01-AC-15, CAPAM-C01-AC-16, CAPAM-C01-AC-17, CAPAM-C01-AC-18, CAPAM-C01-AC-19, CAPAM-C01-AC-20_
  - _Golden cases: CAPAM-C01-GD-01, CAPAM-C01-GD-02, CAPAM-C01-GD-03, CAPAM-C01-GD-04, CAPAM-C01-GD-05, CAPAM-C01-GD-06, CAPAM-C01-GD-07, CAPAM-C01-GD-08, CAPAM-C01-GD-09, CAPAM-C01-GD-10, CAPAM-C01-GD-11, CAPAM-C01-GD-12, CAPAM-C01-GD-13, CAPAM-C01-GD-14, CAPAM-C01-GD-15, CAPAM-C01-GD-16, CAPAM-C01-GD-17, CAPAM-C01-GD-18, CAPAM-C01-GD-19, CAPAM-C01-GD-20_
  - _After: CAPAM-C01-T1, CAPAM-C01-T2, CAPAM-C01-T3, CAPAM-C01-T4_
- [ ] 6. CAPAM-C01-T6 [compliance] Review the handling of audit, card data, money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CAPAM-REQ-F-001, CAPAM-REQ-F-002, CAPAM-REQ-F-003, CAPAM-REQ-F-004, CAPAM-REQ-F-005, CAPAM-REQ-F-006, CAPAM-REQ-F-007, CAPAM-REQ-F-008, CAPAM-REQ-F-009, CAPAM-REQ-F-010, CAPAM-REQ-N-001, CAPAM-REQ-F-011_
  - _After: CAPAM-C01-T1, CAPAM-C01-T2, CAPAM-C01-T3, CAPAM-C01-T4_
