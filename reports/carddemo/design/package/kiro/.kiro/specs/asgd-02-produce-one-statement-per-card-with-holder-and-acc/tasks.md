# Implementation plan: Produce one statement per card with holder and account details (ASGD-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 100 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, personal data, reporting only; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. ASGD-C02-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: COSTM01, CUSTREC, CVACT01Y, CVACT03Y.
  - _Requirements: ASGD-REQ-F-008, ASGD-REQ-F-009, ASGD-REQ-F-010, ASGD-REQ-F-011, ASGD-REQ-F-012, ASGD-REQ-F-013, ASGD-REQ-F-014, ASGD-REQ-F-015, ASGD-REQ-F-016_
- [ ] 2. ASGD-C02-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ASGD-REQ-F-008_
  - _Rules: ASGD-BR-009_
  - _After: ASGD-C02-T1_
- [ ] 3. ASGD-C02-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ASGD-REQ-F-009, ASGD-REQ-F-010, ASGD-REQ-F-011, ASGD-REQ-F-012, ASGD-REQ-F-013, ASGD-REQ-F-014, ASGD-REQ-F-015, ASGD-REQ-F-016_
  - _Rules: ASGD-BR-010, ASGD-BR-011, ASGD-BR-012, ASGD-BR-013, ASGD-BR-014, ASGD-BR-015, ASGD-BR-016, ASGD-BR-017_
  - _After: ASGD-C02-T1_
- [ ] 4. ASGD-C02-T4 [api] Build the scheduled job
  - Build the scheduled job: CBSTM03A in the legacy source.
  - _Requirements: ASGD-REQ-F-008, ASGD-REQ-F-009, ASGD-REQ-F-010, ASGD-REQ-F-011, ASGD-REQ-F-012, ASGD-REQ-F-013, ASGD-REQ-F-014, ASGD-REQ-F-015, ASGD-REQ-F-016_
  - _Rules: ASGD-BR-009, ASGD-BR-010, ASGD-BR-011, ASGD-BR-012, ASGD-BR-013, ASGD-BR-014, ASGD-BR-015, ASGD-BR-016, ASGD-BR-017_
  - _After: ASGD-C02-T1, ASGD-C02-T2, ASGD-C02-T3_
- [ ] 5. ASGD-C02-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 10 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ASGD-C02.json: 2 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ASGD-REQ-F-008, ASGD-REQ-F-009, ASGD-REQ-F-010, ASGD-REQ-F-011, ASGD-REQ-F-012, ASGD-REQ-F-013, ASGD-REQ-F-014, ASGD-REQ-F-015, ASGD-REQ-F-016_
  - _Criteria: ASGD-C02-AC-01, ASGD-C02-AC-02, ASGD-C02-AC-03, ASGD-C02-AC-04, ASGD-C02-AC-05, ASGD-C02-AC-06, ASGD-C02-AC-07, ASGD-C02-AC-08, ASGD-C02-AC-09, ASGD-C02-AC-10_
  - _Golden cases: ASGD-C02-GD-01, ASGD-C02-GD-02_
  - _After: ASGD-C02-T1, ASGD-C02-T2, ASGD-C02-T3, ASGD-C02-T4_
- [ ] 6. ASGD-C02-T6 [compliance] Review the handling of card data, money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ASGD-REQ-F-008, ASGD-REQ-F-009, ASGD-REQ-F-010, ASGD-REQ-F-011, ASGD-REQ-F-012, ASGD-REQ-F-013, ASGD-REQ-F-014, ASGD-REQ-F-015, ASGD-REQ-F-016_
  - _After: ASGD-C02-T1, ASGD-C02-T2, ASGD-C02-T3, ASGD-C02-T4_
