# Implementation plan: List the card's transactions and total expenses (ASGD-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Also builds ASGD-C01 Prepare card-ordered transactions for statements**, which only move or prepare data for this capability: their business needs are built here.

**Order of replacement:** 101 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, reporting only; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. ASGD-C03-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: COSTM01, CUSTREC, CVACT01Y, CVACT03Y.
  - _Requirements: ASGD-REQ-F-017, ASGD-REQ-F-018, ASGD-REQ-F-019, ASGD-REQ-F-020, ASGD-REQ-F-021_
- [ ] 2. ASGD-C03-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ASGD-REQ-F-017, ASGD-REQ-F-019_
  - _Rules: ASGD-BR-018, ASGD-BR-019, ASGD-BR-020, ASGD-BR-021_
  - _After: ASGD-C03-T1_
- [ ] 3. ASGD-C03-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ASGD-REQ-F-018, ASGD-REQ-F-020, ASGD-REQ-F-021_
  - _Rules: ASGD-BR-018, ASGD-BR-020, ASGD-BR-022_
  - _After: ASGD-C03-T1_
- [ ] 4. ASGD-C03-T4 [api] Build the scheduled job
  - Build the scheduled job: CBSTM03A in the legacy source.
  - _Requirements: ASGD-REQ-F-017, ASGD-REQ-F-018, ASGD-REQ-F-019, ASGD-REQ-F-020, ASGD-REQ-F-021_
  - _Rules: ASGD-BR-018, ASGD-BR-019, ASGD-BR-020, ASGD-BR-021, ASGD-BR-022_
  - _After: ASGD-C03-T1, ASGD-C03-T2, ASGD-C03-T3_
- [ ] 5. ASGD-C03-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ASGD-C03.json: 5 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ASGD-REQ-F-017, ASGD-REQ-F-018, ASGD-REQ-F-019, ASGD-REQ-F-020, ASGD-REQ-F-021_
  - _Criteria: ASGD-C03-AC-01, ASGD-C03-AC-02, ASGD-C03-AC-03, ASGD-C03-AC-04, ASGD-C03-AC-05, ASGD-C03-AC-06, ASGD-C03-AC-07_
  - _Golden cases: ASGD-C03-GD-01, ASGD-C03-GD-02, ASGD-C03-GD-03, ASGD-C03-GD-04, ASGD-C03-GD-05_
  - _After: ASGD-C03-T1, ASGD-C03-T2, ASGD-C03-T3, ASGD-C03-T4_
- [ ] 6. ASGD-C03-T6 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ASGD-REQ-F-017, ASGD-REQ-F-018, ASGD-REQ-F-019, ASGD-REQ-F-020, ASGD-REQ-F-021_
  - _After: ASGD-C03-T1, ASGD-C03-T2, ASGD-C03-T3, ASGD-C03-T4_
