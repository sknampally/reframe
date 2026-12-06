# Implementation plan: Edit account and customer details (APPA-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 80 of 152, money, security and audit. Money, security or audit, so last: it touches money, personal data; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. APPA-C07-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: APPA-REQ-F-040, APPA-REQ-F-041_
- [ ] 2. APPA-C07-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: APPA-REQ-F-040, APPA-REQ-F-041_
  - _Rules: APPA-BR-068, APPA-BR-069_
  - _After: APPA-C07-T1_
- [ ] 3. APPA-C07-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: APPA-REQ-F-040, APPA-REQ-F-041_
  - _Rules: APPA-BR-068, APPA-BR-069_
  - _After: APPA-C07-T1, APPA-C07-T2_
- [ ] 4. APPA-C07-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - form "Account and customer details"
  - display "Customer ID"
  - display "Country"
  - _Requirements: APPA-REQ-F-040, APPA-REQ-F-041_
  - _Rules: APPA-BR-068, APPA-BR-069_
  - _After: APPA-C07-T2, APPA-C07-T3_
- [ ] 5. APPA-C07-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 4 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C07.json: 4 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-040, APPA-REQ-F-041_
  - _Criteria: APPA-C07-AC-01, APPA-C07-AC-02, APPA-C07-AC-03, APPA-C07-AC-04_
  - _Golden cases: APPA-C07-GD-01, APPA-C07-GD-02, APPA-C07-GD-03, APPA-C07-GD-04_
  - _After: APPA-C07-T1, APPA-C07-T2, APPA-C07-T3, APPA-C07-T4_
- [ ] 6. APPA-C07-T6 [compliance] Review the handling of money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-040, APPA-REQ-F-041_
  - _After: APPA-C07-T1, APPA-C07-T2, APPA-C07-T3, APPA-C07-T4_
