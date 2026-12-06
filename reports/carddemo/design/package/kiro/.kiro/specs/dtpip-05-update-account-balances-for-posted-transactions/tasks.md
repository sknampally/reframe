# Implementation plan: Update account balances for posted transactions (DTPIP-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 115 of 152, money, security and audit. Money, security or audit, so last: it touches money, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. DTPIP-C05-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA01Y, CVTRA05Y, CVTRA06Y (see data-contracts.md).
  - _Requirements: DTPIP-REQ-F-023, DTPIP-REQ-F-024, DTPIP-REQ-F-025, DTPIP-REQ-F-026_
- [ ] 2. DTPIP-C05-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: DTPIP-BR-032.
  - _Requirements: DTPIP-REQ-F-023, DTPIP-REQ-F-024, DTPIP-REQ-F-026_
  - _Rules: DTPIP-BR-029, DTPIP-BR-030, DTPIP-BR-032_
  - _After: DTPIP-C05-T1_
- [ ] 3. DTPIP-C05-T3 [api] Build the scheduled job
  - DTPIP-BR-031: Update the account by its account id in the same unit of work as the validation read, so the balances saved are the ones the credit-limit check saw (optimistic locking or a row lock).
  - _Requirements: DTPIP-REQ-F-025_
  - _Rules: DTPIP-BR-031_
  - _After: DTPIP-C05-T1, DTPIP-C05-T2_
- [ ] 4. DTPIP-C05-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/DTPIP-C05.json: 5 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: DTPIP-REQ-F-023, DTPIP-REQ-F-024, DTPIP-REQ-F-025, DTPIP-REQ-F-026_
  - _Criteria: DTPIP-C05-AC-01, DTPIP-C05-AC-02, DTPIP-C05-AC-03, DTPIP-C05-AC-04, DTPIP-C05-AC-05, DTPIP-C05-AC-06_
  - _Golden cases: DTPIP-C05-GD-01, DTPIP-C05-GD-02, DTPIP-C05-GD-03, DTPIP-C05-GD-04, DTPIP-C05-GD-05_
  - _After: DTPIP-C05-T1, DTPIP-C05-T2, DTPIP-C05-T3_
- [ ] 5. DTPIP-C05-T5 [compliance] Review the handling of money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: DTPIP-REQ-F-023, DTPIP-REQ-F-024, DTPIP-REQ-F-025, DTPIP-REQ-F-026_
  - _After: DTPIP-C05-T1, DTPIP-C05-T2, DTPIP-C05-T3_
