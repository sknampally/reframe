# Implementation plan: Post accumulated interest to accounts (DTPIP-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 117 of 152, money, security and audit. Money, security or audit, so last: it touches money, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. DTPIP-C07-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA01Y, CVTRA02Y, CVTRA05Y (see data-contracts.md).
  - _Requirements: DTPIP-REQ-F-038, DTPIP-REQ-F-039, DTPIP-REQ-F-040, DTPIP-REQ-F-041, DTPIP-REQ-F-042, DTPIP-REQ-F-043_
- [ ] 2. DTPIP-C07-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: DTPIP-REQ-F-039, DTPIP-REQ-F-043_
  - _Rules: DTPIP-BR-043, DTPIP-BR-044, DTPIP-BR-048_
  - _After: DTPIP-C07-T1_
- [ ] 3. DTPIP-C07-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: DTPIP-REQ-F-040, DTPIP-REQ-F-041, DTPIP-REQ-F-042_
  - _Rules: DTPIP-BR-045, DTPIP-BR-046, DTPIP-BR-047_
  - _After: DTPIP-C07-T1_
- [ ] 4. DTPIP-C07-T4 [api] Build the scheduled job
  - DTPIP-BR-043: Process category balances grouped by account (a control break on account id). On each new account, reset its interest total to 0 and look up the account and its card by account id. Post the previous account's total only when there was a previous account.
  - _Requirements: DTPIP-REQ-F-038_
  - _Rules: DTPIP-BR-043_
  - _After: DTPIP-C07-T1, DTPIP-C07-T2, DTPIP-C07-T3_
- [ ] 5. DTPIP-C07-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/DTPIP-C07.json: 4 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: DTPIP-REQ-F-038, DTPIP-REQ-F-039, DTPIP-REQ-F-040, DTPIP-REQ-F-041, DTPIP-REQ-F-042, DTPIP-REQ-F-043_
  - _Criteria: DTPIP-C07-AC-01, DTPIP-C07-AC-02, DTPIP-C07-AC-03, DTPIP-C07-AC-04, DTPIP-C07-AC-05, DTPIP-C07-AC-06, DTPIP-C07-AC-07_
  - _Golden cases: DTPIP-C07-GD-01, DTPIP-C07-GD-02, DTPIP-C07-GD-03, DTPIP-C07-GD-04_
  - _After: DTPIP-C07-T1, DTPIP-C07-T2, DTPIP-C07-T3, DTPIP-C07-T4_
- [ ] 6. DTPIP-C07-T6 [compliance] Review the handling of money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: DTPIP-REQ-F-038, DTPIP-REQ-F-039, DTPIP-REQ-F-040, DTPIP-REQ-F-041, DTPIP-REQ-F-042, DTPIP-REQ-F-043_
  - _After: DTPIP-C07-T1, DTPIP-C07-T2, DTPIP-C07-T3, DTPIP-C07-T4_
