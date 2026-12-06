# Implementation plan: Read master data read-only and stop on file errors (ASGD-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 102 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, personal data, security; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. ASGD-C04-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: COSTM01, CUSTREC, CVACT01Y, CVACT03Y.
  - _Requirements: ASGD-REQ-N-002, ASGD-REQ-F-022, ASGD-REQ-F-023, ASGD-REQ-F-024, ASGD-REQ-F-025, ASGD-REQ-F-026, ASGD-REQ-F-027, ASGD-REQ-F-028_
- [ ] 2. ASGD-C04-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ASGD-REQ-N-002_
  - _Rules: ASGD-BR-023_
  - _After: ASGD-C04-T1_
- [ ] 3. ASGD-C04-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ASGD-REQ-F-024, ASGD-REQ-F-026, ASGD-REQ-F-027, ASGD-REQ-F-028_
  - _Rules: ASGD-BR-026, ASGD-BR-027, ASGD-BR-029, ASGD-BR-030, ASGD-BR-031, ASGD-BR-032_
  - _After: ASGD-C04-T1_
- [ ] 4. ASGD-C04-T4 [api] Build the scheduled job
  - ASGD-BR-024: Read transactions and card cross-references through read-only, ordered queries (by key), e.g. a read-only connection or repository with no write methods.
  - ASGD-BR-025: Look up customers by customer ID and accounts by account ID with read-only keyed lookups returning a typed record, not a fixed 1,000-byte data area.
  - _Requirements: ASGD-REQ-F-022, ASGD-REQ-F-023, ASGD-REQ-F-025_
  - _Rules: ASGD-BR-024, ASGD-BR-025_
  - _After: ASGD-C04-T1, ASGD-C04-T2, ASGD-C04-T3_
- [ ] 5. ASGD-C04-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 12 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ASGD-C04.json: 8 cases, 5 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ASGD-REQ-N-002, ASGD-REQ-F-022, ASGD-REQ-F-023, ASGD-REQ-F-024, ASGD-REQ-F-025, ASGD-REQ-F-026, ASGD-REQ-F-027, ASGD-REQ-F-028_
  - _Criteria: ASGD-C04-AC-01, ASGD-C04-AC-02, ASGD-C04-AC-03, ASGD-C04-AC-04, ASGD-C04-AC-05, ASGD-C04-AC-06, ASGD-C04-AC-07, ASGD-C04-AC-08, ASGD-C04-AC-09, ASGD-C04-AC-10, ASGD-C04-AC-11, ASGD-C04-AC-12_
  - _Golden cases: ASGD-C04-GD-01, ASGD-C04-GD-02, ASGD-C04-GD-03, ASGD-C04-GD-04, ASGD-C04-GD-05, ASGD-C04-GD-06, ASGD-C04-GD-07, ASGD-C04-GD-08_
  - _After: ASGD-C04-T1, ASGD-C04-T2, ASGD-C04-T3, ASGD-C04-T4_
- [ ] 6. ASGD-C04-T6 [compliance] Review the handling of card data, money, personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ASGD-REQ-N-002, ASGD-REQ-F-022, ASGD-REQ-F-023, ASGD-REQ-F-024, ASGD-REQ-F-025, ASGD-REQ-F-026, ASGD-REQ-F-027, ASGD-REQ-F-028_
  - _After: ASGD-C04-T1, ASGD-C04-T2, ASGD-C04-T3, ASGD-C04-T4_
