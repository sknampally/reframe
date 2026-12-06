# Implementation plan: Maintain transaction category balances during posting (DTPIP-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 114 of 152, money, security and audit. Money, security or audit, so last: it touches money, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. DTPIP-C04-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA01Y, CVTRA05Y, CVTRA06Y (see data-contracts.md).
  - _Requirements: DTPIP-REQ-F-017, DTPIP-REQ-F-018, DTPIP-REQ-F-019, DTPIP-REQ-F-020, DTPIP-REQ-F-021, DTPIP-REQ-F-022_
- [ ] 2. DTPIP-C04-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: DTPIP-REQ-F-017, DTPIP-REQ-F-018, DTPIP-REQ-F-019_
  - _Rules: DTPIP-BR-023, DTPIP-BR-024, DTPIP-BR-025_
  - _After: DTPIP-C04-T1_
- [ ] 3. DTPIP-C04-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: DTPIP-REQ-F-020, DTPIP-REQ-F-021, DTPIP-REQ-F-022_
  - _Rules: DTPIP-BR-026, DTPIP-BR-027, DTPIP-BR-028_
  - _After: DTPIP-C04-T1_
- [ ] 4. DTPIP-C04-T4 [api] Build the scheduled job
  - Build the scheduled job: CBTRN02C in the legacy source.
  - _Requirements: DTPIP-REQ-F-017, DTPIP-REQ-F-018, DTPIP-REQ-F-019, DTPIP-REQ-F-020, DTPIP-REQ-F-021, DTPIP-REQ-F-022_
  - _Rules: DTPIP-BR-023, DTPIP-BR-024, DTPIP-BR-025, DTPIP-BR-026, DTPIP-BR-027, DTPIP-BR-028_
  - _After: DTPIP-C04-T1, DTPIP-C04-T2, DTPIP-C04-T3_
- [ ] 5. DTPIP-C04-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/DTPIP-C04.json: 10 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: DTPIP-REQ-F-017, DTPIP-REQ-F-018, DTPIP-REQ-F-019, DTPIP-REQ-F-020, DTPIP-REQ-F-021, DTPIP-REQ-F-022_
  - _Criteria: DTPIP-C04-AC-01, DTPIP-C04-AC-02, DTPIP-C04-AC-03, DTPIP-C04-AC-04, DTPIP-C04-AC-05, DTPIP-C04-AC-06, DTPIP-C04-AC-07, DTPIP-C04-AC-08_
  - _Golden cases: DTPIP-C04-GD-01, DTPIP-C04-GD-02, DTPIP-C04-GD-03, DTPIP-C04-GD-04, DTPIP-C04-GD-05, DTPIP-C04-GD-06, DTPIP-C04-GD-07, DTPIP-C04-GD-08, DTPIP-C04-GD-09, DTPIP-C04-GD-10_
  - _After: DTPIP-C04-T1, DTPIP-C04-T2, DTPIP-C04-T3, DTPIP-C04-T4_
- [ ] 6. DTPIP-C04-T6 [compliance] Review the handling of money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: DTPIP-REQ-F-017, DTPIP-REQ-F-018, DTPIP-REQ-F-019, DTPIP-REQ-F-020, DTPIP-REQ-F-021, DTPIP-REQ-F-022_
  - _After: DTPIP-C04-T1, DTPIP-C04-T2, DTPIP-C04-T3, DTPIP-C04-T4_
